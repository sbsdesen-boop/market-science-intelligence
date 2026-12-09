# Withers-to-Data Test Plan v0.1 — Momentum Radar Phase 1

**Created:** 2026-12-09  
**Status:** DESIGN ONLY — no new acquisition, no predictive claim, no threshold approval.  
**Source inspiration:** Hartley Withers (1916), *International Finance*, first-pass review FULLTEXT_REVIEW_005_WITHERS_1916.md.  
**Controlling methodology:** PHASE_1_UNIFIED_SCIENCE_FEATURE_CATALOG_v0.1.md and the current project continuity record.

## 1. Purpose

Translate selected Withers propositions into falsifiable questions using the bounded Phase 1 Binance Spot USDT cohort. The aim is to test whether early price movement and subsequent weakening are accompanied by broad, persistent activity—or whether apparent strength is concentrated and fragile.

This plan does **not** treat the book as empirical evidence. Withers' historical arguments only motivate the hypotheses below.

## 2. What the currently defined Phase 1 feature set can test

Available in the current feature catalog:
- F-006 quote-volume RVOL (base- and quote-volume versions kept separate);
- F-007 trade-count relative activity;
- F-014 close location value;
- F-015 quote-volume price-progress proxy;
- F-016 taker-buy quote share;
- F-019 BTC-relative return;
- F-020 cross-cohort breadth;
- F-021 drawdown from rolling peak;
- F-023 momentum persistence;
- F-024 return-acceleration proxy;
- F-017/F-018 missingness and candle-integrity controls.

These features permit a limited test of activity breadth and price-progress quality. They do **not** directly measure executable depth, spread, order-book replenishment, beneficial ownership, market-maker inventory or independent counterparties.

## 3. Priority hypotheses

### WTP-H1 — Activity breadth around early movement
**Question:** Before and during UP_EARLY events, does quote-volume RVOL and trade-count relative activity rise together with cross-cohort breadth more often than in matched ordinary intervals?

- **Primary features:** F-006, F-007, F-020.
- **Comparison:** UP_EARLY vs matched ordinary intervals and FAILED_MOVE events.
- **Controls:** asset, UTC time-of-day, BTC return/volatility regime, rolling ATR/realized-volatility band, missingness.
- **Null:** no difference in the joint distribution after matching/controls.
- **Interpretation limit:** trade count is not unique participants; breadth is cohort-dependent.

### WTP-H2 — Price progress per unit of activity
**Question:** Does price progress per quote-volume unit differ between moves that continue and moves that fail?

- **Primary features:** F-015, F-014, F-016, F-023.
- **Outcomes:** subsequent continuation, UP_DECAY, FAILED_MOVE.
- **Controls:** asset, volatility band, BTC regime, prior impulse size, quote-volume RVOL.
- **Null:** no out-of-sample difference in distributions or incremental explanatory value.
- **Interpretation limit:** F-015 is not literal market impact and cannot establish executable liquidity.

### WTP-H3 — Weakening and exit/re-entry churn
**Question:** When a previously advancing asset enters UP_DECAY or PROFIT_PROTECTION_RISK, do activity breadth, trade-count activity, taker-buy share and price-progress proxies deteriorate before or alongside price weakening? After an exit boundary, does a fresh UP_EARLY/RE-ENTRY_CANDIDATE episode occur, and how often?

- **Primary features:** F-006, F-007, F-014, F-016, F-020, F-021, F-023, F-024.
- **Metrics:** time from first weakening evidence to label boundary; maximum adverse excursion; post-exit continuation; re-entry delay; number of re-entry cycles; fees/slippage only if separately measured.
- **Null:** feature deterioration does not precede or distinguish weakening beyond price-only baselines.
- **Interpretation limit:** this is a retrospective event study, not an executable trading strategy. No fixed sell/buy rule is inferred.

## 4. Event and control construction

1. Freeze cohort membership, symbol status, observation interval and data-source terms before computing outcomes.
2. Use closed UTC candles only; intraday intervals must be labelled separately from daily close-to-close events.
3. Retain the legacy >=20% UTC daily close-to-close event label, but do not use it as the only discovery label or as a trading threshold.
4. Define UP_EARLY, UP_CONTINUATION, UP_DECAY, FAILED_MOVE and RE-ENTRY_CANDIDATE using pre-registered boundaries from the governing roadmap/catalog. Do not tune boundaries to maximize the result.
5. Match ordinary/control intervals by asset, UTC time-of-day, BTC regime and volatility band.
6. Keep overlapping event windows grouped so adjacent windows cannot leak across train/test splits.
7. Use chronological walk-forward splits and a frozen holdout; normalize using training data only.
8. Report sample counts, base rates, missingness, effect sizes and uncertainty intervals. Correct for multiple testing.

## 5. Minimum data contract

For every observation preserve:
- exchange, market_type, symbol, base_asset, quote_asset, interval;
- source and documented permitted-use basis;
- retrieval timestamp and raw timestamp;
- raw OHLC, base volume, quote volume, trade count, taker-buy base and quote volume;
- instrument status and cohort version;
- candle-integrity and missingness flags;
- feature formula/version, input window, availability timestamp and null policy;
- event label version and outcome window, stored separately from predictors.

Do not combine base and quote volume, different exchanges, different quote currencies or spot and derivatives into one series.

## 6. Explicit data gaps and claims not permitted

With the bounded Binance Spot candle feature set alone, the following cannot be established:
- executable liquidity or depth resilience;
- bid-ask spread and order-book replenishment;
- whether volume comes from independent beneficial owners;
- market-maker inventory or undisclosed bilateral flows;
- whether a venue's reported activity is organic;
- cross-exchange concentration or liquidity migration;
- causal impact of news, listing announcements or regulatory events.

If L2/order-book or additional venue data are later considered, they require a separate documented source/permission review and a versioned extension to the data contract. No new bulk acquisition is authorized by this plan.

## 7. Decision gates

- **Gate A — Data readiness:** cohort and source terms documented; raw candle integrity, coverage and missingness audited.
- **Gate B — Label readiness:** lifecycle/event rules frozen; control matching and leakage safeguards reproducible.
- **Gate C — Descriptive result:** report whether the distributions differ; do not use predictive language.
- **Gate D — Incremental validation:** compare with price-only baselines on walk-forward and frozen holdout; independent reviewer reproduces results.
- **Gate E — Strategy relevance:** only after the above, separately assess execution costs, slippage, false exits, missed continuation and re-entry churn. This does not authorize automatic execution or OKX integration.

## 8. Current conclusion

The first feasible empirical tests are WTP-H1 and WTP-H2, because their candidate features already exist in the Phase 1 catalog. WTP-H3 is also important to the user's movement-detection objective, but depends on frozen lifecycle labels and chronological replay.

The first dataset review surfaced the feature catalog and bounded cohort definition, but did not surface a verified raw OHLCV cohort artifact in the repository search performed for this plan. Therefore **no calculation has yet been run and no result is claimed**.

**Recommended next action:** verify the permitted raw Binance Spot candle inputs and the frozen cohort manifest, then run data-quality/coverage checks before calculating WTP-H1. If the required inputs are not present or permitted, record the blocker rather than substituting another source silently.

## 9. Separation from other systems

This plan is research-only. It does not modify OKX CryptoScalp Pro, its code, parameters, thresholds, logs or execution behaviour. No Momentum Radar result is automatically transferred to that bot.
