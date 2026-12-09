# Momentum Radar — Phase 1 Unified Science Feature Catalog v0.1

**Created:** 2026-12-07  
**Status:** DRAFT — definitions and hypotheses only; no predictive claims  
**Scope:** Initial Binance Spot USDT cohort; research-only  
**Governance:** Master Research Roadmap v2.1 controls labels and lifecycle scope; v2.0 MR-01–MR-18 and Reaction Chain v2 remain in force.

## 1. Purpose and boundary

This catalog defines a small, versioned, testable starting set of market-state, momentum, activity, compression/expansion and lifecycle features. It is a Phase 1 definition artifact, not evidence that Phase 0.3's rights/data exit gate has passed. No bulk acquisition, persistent dataset build, trading signal, composite score or OKX integration is authorized by this document.

Initial cohort candidate (Binance Spot, quote=USDT): BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT. This is a bounded starting cohort, not a full-market universe. Instrument status and exact observation date must be snapshotted before any acquisition.

## 2. Common calculation contract

- All event and candle times are UTC. Daily candles are aligned to 00:00:00 UTC; use closed candles only for retrospective daily features.
- Preserve exchange, market_type, symbol, base_asset, quote_asset, interval, source, retrieval time, raw timestamp and raw volume fields.
- Binance Spot kline field semantics: open time, open, high, low, close, base volume, close time, quote volume, trade count, taker-buy base volume, taker-buy quote volume, unused field. Do not interchange base and quote volume.
- Return: r_t = close_t / close_(t-1) - 1. Log return: ln(close_t / close_(t-1)).
- Range: (high_t - low_t) / close_(t-1). True range and ATR definitions must be versioned before implementation.
- Missing candles are missing observations unless source documentation proves otherwise. Never silently forward-fill OHLCV or turn missing into zero volume.
- Every feature records input window, availability timestamp, warm-up requirement, formula version, null policy and source lineage.
- Features must be computed using information available no later than the feature timestamp. Outcome labels and future windows are stored separately.

## 3. Initial feature families

| ID | Feature | Operational definition | Window / inputs | Primary module | Caveat |
|---|---|---|---|---|---|
| F-001 | Close-to-close return | C_t / C_(t-1) - 1 | 1d; closed UTC candles | MR-03 | Venue/quote-specific |
| F-002 | Log return | ln(C_t / C_(t-1)) | 1d, 1h, 15m, 5m | MR-03 | Requires positive prices |
| F-003 | Realized volatility | sqrt(sum of squared log returns) over fixed window; annualization separately specified | 1d returns; 7/14/30 observations | MR-02/MR-07 | Window and annualization must be fixed |
| F-004 | True range | max(H-L, abs(H-prevC), abs(L-prevC)) | Candle series | MR-02/MR-03 | ATR smoothing method versioned |
| F-005 | ATR percentage | ATR_n / close | n=14 initial candidate | MR-02/MR-04 | Candidate parameter, sensitivity required |
| F-006 | Relative volume (RVOL) | current quote volume / median prior same-interval quote volume | 20 prior closed intervals; exclude current | MR-03/MR-04 | Base and quote RVOL kept separate |
| F-007 | Trade-count relative activity | current trade count / median prior same-interval trade count | 20 prior intervals | MR-14 | Count is not unique participants |
| F-008 | EMA distance | close / EMA_n - 1 | n=20, 50; closed candles | MR-03 | Descriptive, not directional guarantee |
| F-009 | EMA slope | EMA_n(t) / EMA_n(t-k) - 1 | n=20; k=3 initial | MR-03 | Parameter sensitivity |
| F-010 | RSI | Wilder RSI from close changes | n=14 initial | MR-03 | Not a standalone signal |
| F-011 | MACD state | EMA12 - EMA26; signal EMA9; histogram difference | Closed candles | MR-03 | Parameter convention fixed |
| F-012 | Rolling range compression | rolling high-low width / rolling midpoint | 20 intervals; compare with prior 20 | MR-04 | Compression threshold not set |
| F-013 | Bollinger bandwidth | (upper band - lower band) / middle band | 20-period, 2 std initial | MR-04 | Distribution assumptions and alternatives |
| F-014 | Close location value | (2C-H-L)/(H-L) | Per candle | MR-03/MR-08 | Undefined if H=L; null policy |
| F-015 | Quote-volume price progress | absolute return / quote volume, with robust scaling | 1d and intraday | MR-08 | Not literal market impact; liquidity confounding |
| F-016 | Taker-buy quote share | taker-buy quote volume / total quote volume | Per candle | MR-08 | Exchange-defined aggressor proxy |
| F-017 | Gap / missingness flag | expected interval absent from observed timestamps | Per symbol/interval | MR-01 | No inference of zero trading |
| F-018 | Candle integrity flag | OHLC ordering, nonnegative volume, close time, timestamp uniqueness | Every raw row | MR-01 | Quarantine; do not auto-correct |
| F-019 | BTC-relative return | asset return minus BTC return over same venue/time window | 1d/1h/15m | MR-02/MR-09 | Same quote/time boundary required |
| F-020 | Cross-cohort breadth | fraction of cohort assets with positive return over same interval | Fixed cohort snapshot | MR-02/MR-14 | Cohort membership/version matters |
| F-021 | Drawdown from rolling peak | close / prior rolling maximum close - 1 | 7/30 intervals | MR-03/MR-06 | Rolling window fixed |
| F-022 | Recovery from rolling trough | close / prior rolling minimum close - 1 | 7/30 intervals | MR-03 | Not equivalent to trend reversal |
| F-023 | Momentum persistence | fraction of positive returns in preceding n intervals | n=6/12/24 | MR-03 | Overlapping windows |
| F-024 | Return acceleration proxy | r_t - r_(t-1) | Same interval | MR-03/MR-04 | No physical acceleration claim |

## 4. Lifecycle label mapping (v2.1)

Feature values do not themselves assign lifecycle labels. Label definitions require separate event-boundary rules and future-outcome windows.

- UP_EARLY: early upward activity before a larger move; exploratory cohort labels only.
- UP_CONTINUATION: follow-through and persistence after initial movement.
- UP_DECAY: weakening price progress/activity after an advance.
- PROFIT_PROTECTION_RISK: observable structural deterioration after a prior advance; not a sell instruction.
- DOWN_BREAKDOWN: downside break with separately defined support/range rule.
- PULLBACK: correction within a prior directional move.
- RE-ACCUMULATION_CANDIDATE: stabilization/volatility contraction after decline; candidate label only.
- RE-ENTRY_CANDIDATE: renewed strength after pullback; not an entry instruction.
- FAILED_MOVE: initial move fails pre-registered continuation criteria.
- INTRADAY_ONLY: meaningful intraday event that does not satisfy the daily close label.

The historical UTC daily close-to-close >=20% label remains for continuity with the legacy event archive; it is not the only discovery cohort and not a trading threshold.

## 5. Hypothesis registry — first testable questions

| Hypothesis ID | Question | Null / comparison | Required controls |
|---|---|---|---|
| H-001 | Does quote-volume RVOL rise before UP_EARLY events? | No difference vs matched non-event intervals | BTC regime, liquidity tier, asset fixed effects |
| H-002 | Does compression precede expansion more often than in matched controls? | Same rate as controls | Volatility regime, trend, asset |
| H-003 | Does trade-count acceleration add information beyond quote-volume RVOL? | No incremental contribution | Nested baseline, multiple-testing correction |
| H-004 | Does BTC-relative strength distinguish asset-specific moves from broad-market moves? | No incremental difference | BTC volatility/return regime |
| H-005 | Does taker-buy quote share associate with subsequent price progress? | No conditional association | Quote volume, spread/liquidity when available |
| H-006 | Do pullback depth and recovery time differ between continuation and failed-move outcomes? | Same outcome distributions | Prior impulse size, volatility, liquidity |
| H-007 | Are feature relationships stable across assets and market regimes? | No material interaction/drift | Walk-forward, asset/time splits |

These are hypotheses, not findings. No thresholds, composite score, probability or predictive edge is established.

## 6. Validation and leakage safeguards

1. Freeze event/label rules before evaluating feature performance.
2. Build matched negative/control intervals from the same eligible universe and period.
3. Use time-ordered train/validation/test splits; keep a frozen holdout.
4. Group overlapping events and prevent adjacent windows from leaking across splits.
5. Fit normalization/scaling on training data only.
6. Report base rates, effect sizes, uncertainty intervals, missingness and sample counts.
7. Apply multiple-testing correction and feature-family ablation.
8. Stratify by asset, quote, liquidity, volatility and BTC regime.
9. Do not interpret CONFIRMED source facts as predictive validity.
10. Independent validation must be performed by a distinct reviewer; self-review is not independent.

## 7. Status and dependencies

- Catalog status: DRAFT / Phase 1 definition work started.
- Phase 0.3 exit: CLOSED (user-confirmed on 2026-12-09; see the current continuity record). This is a project-phase status, not a claim of complete 2016–2026 market coverage.
- Source-level permissions remain independent constraints and must be honored for each acquisition/use. Historical holds recorded for Binance Vision and Kraken are not silently lifted by the phase closure; Massive remains entitlement-limited for older periods and is not a continuous 2016–2026 primary source.
- Binance public Spot REST may be used only within applicable terms and the documented permitted scope; do not infer retention or redistribution rights from endpoint accessibility.
- OKX CryptoScalp Pro remains untouched and separate.

## 8. Next work

1. Freeze/reconfirm the bounded cohort manifest with observation timestamp, symbol status, base/quote and date-range evidence.
2. Use only source routes whose applicable terms and permitted use are documented; retain source-specific holds where unresolved.
3. Continue Phase 1 on matched ordinary-day, failed-move and control intervals in the existing cohort.
4. Normalize movement by rolling ATR/realized volatility and compare volume against time-of-day-matched baselines.
5. Replay candidate detection and weakening chronologically; quantify false alarms, missed moves, detection delay, adverse excursion, post-exit continuation and re-entry churn.
6. Obtain distinct-reviewer reproduction from preserved permitted inputs before making signal or predictive claims.
7. Extend features only when a measured need emerges; keep this catalog lean and versioned.
