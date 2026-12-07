# Momentum Radar — Continuous Movement Detection and Position-Lifecycle Research Protocol

**Decision date:** 2026-12-07  
**Phase:** 1  
**Status:** Research protocol adopted; empirical validation pending  
**Scope:** Existing bounded Binance Spot candidate cohort; private, non-production research only

## 1. Strategic decision

The historical **UTC daily close-to-close >=20%** rule is retained as a label for large historical movement cases. It is **not** a minimum threshold for detecting movement, generating an alert candidate or evaluating a hypothetical entry.

Momentum Radar must study movement from its earlier stages. A movement of 1% may be informative in one asset/timeframe and meaningless noise in another. Therefore no universal fixed percentage is adopted as an entry rule. Candidate detection must be evaluated relative to asset, timeframe, volatility regime, liquidity and volume context.

The research objective changes from a one-time search for large green daily candles to a continuous observation and lifecycle model: detect, observe, assess, exit-risk, return to observation and evaluate a fresh re-entry candidate.

## 2. Lifecycle model

| State | Meaning | Required evidence |
|---|---|---|
| WATCH | Asset is monitored; no movement candidate currently qualifies | Baseline price, volatility, volume and market context |
| MOVEMENT_CANDIDATE | Early movement or structural change is detected | Timestamped price/volume/volatility features; no assumption that entry is justified |
| HYPOTHETICAL_IN_POSITION | A research replay assumes an entry under a versioned rule | Entry timestamp/price, spread and fee assumptions, signal version |
| WEAKENING_OR_EXIT_RISK | Evidence suggests momentum/structure is deteriorating | Separate exit features, invalidation conditions and observed delay |
| WATCH_AFTER_EXIT | Hypothetical position is closed; asset remains under observation | Exit timestamp/price, reason, realized gross/net result if costs are known |
| REENTRY_CANDIDATE | A new movement develops after exit | New evidence and new candidate timestamp; never automatic re-entry |

A lifecycle may revisit MOVEMENT_CANDIDATE and HYPOTHETICAL_IN_POSITION more than once. Each leg must be recorded separately. A pullback does not automatically imply a new entry, and a prior entry signal does not suppress a later exit-risk signal.

## 3. Separate entry and exit research

**Entry-side questions**
- Did price begin to move beyond its recent noise band?
- Did relative volume or trade activity expand?
- Did range compression resolve, or did price simply fluctuate inside a noisy range?
- Did the movement persist across adjacent bars and timeframes?
- Was the move already extended by the time the candidate became observable?

**Exit-side questions**
- Did momentum decelerate or reverse?
- Did price lose a relevant short-term structure or volatility-adjusted level?
- Did volume behavior change in a way associated with failed continuation?
- How much adverse movement occurred between the first exit-risk observation and the hypothetical exit?
- Did the rule exit too early, too late or repeatedly whipsaw?

Entry and exit thresholds must not be assumed to be symmetrical. They will be tested separately.

## 4. Measurement framework

Use 1d, 4h, 1h, 15m and 5m windows where source coverage permits. Preserve UTC timestamps and exact instrument identity.

Candidate features include:
- Absolute returns over multiple lookbacks
- ATR and realized-volatility-normalized returns
- Relative volume against a time-of-day/timeframe-matched baseline
- Candle range, body/wick structure and range expansion
- EMA distance/slope and momentum change
- Pullback depth, recovery strength and local swing structure
- BTC and broad-market context
- Liquidity/spread proxies where available

A raw +1% movement is an observation, not a universal signal. For example, +1% can be large relative to a quiet asset's normal 15m range and negligible for a highly volatile asset. The model must retain both the raw percentage and its volatility-normalized context.

## 5. Replay and evaluation

The first implementation is historical event-driven replay, not live execution.

For each hypothetical lifecycle, record:
- Signal observation time and decision time separately
- Entry/exit price convention and bar timing
- Fees, spread, slippage and latency assumptions
- Gross and net simulated return, with unknown costs explicitly marked
- Detection delay, missed moves and false alarms
- Premature exits, delayed exits, re-entry churn and post-exit continuation
- Performance against simple baselines and matched non-event periods

Use chronological replay and held-out or walk-forward periods. Do not tune and score a rule on the same dates. Compare at least:
1. Fixed-percentage movement baseline (diagnostic only)
2. Volatility-adjusted movement baseline
3. Range/volume expansion baseline
4. Momentum/structure baseline
5. Combined candidate model, only after individual features are understood

No predictive edge or profitable strategy may be claimed from the existing small case set.

## 6. Illustrative example supplied by the project owner

The following describes a desired observation cycle, not a verified market event or a recommendation for a real trade:

1. An early movement is detected, even if it is only around +1%.
2. A weakening/exit-risk condition appears; the hypothetical position is closed and the asset returns to WATCH.
3. Price retreats; the example mentions a move from +9.72% to +2.11%.
4. A fresh movement candidate appears and is evaluated independently.
5. If a new hypothetical position is considered, a later weakening condition can trigger another exit.
6. Observation continues after every exit.

The +9.72% and +2.11% figures are preserved as illustrative values only. No asset, venue, quote currency, timestamp, fee model or OHLCV evidence was supplied for them.

## 7. Current empirical basis and limits

The current ten-symbol Binance Spot sample contains 9,613 completed daily observations over bounded rolling windows, and 38 symbol-days meeting the historical >=20% daily close-to-close label. This is not a full-market scan and does not establish a predictive edge.

The 2025-03-02 ADA/SOL/XRP cluster shows large daily moves followed by substantial next-day givebacks. Other examined multi-asset dates show differing intraday paths. These observations support studying the complete movement lifecycle rather than treating the daily +20% label as the only relevant event.

No systematic 1d/4h/1h/15m/5m candidate-vs-false-positive replay has yet been completed. The new tasks MR-P1-010 through MR-P1-014 in the Phase 1 task ledger define that work.

## 8. Governance and boundaries

- Use the existing bounded cohort first; missing symbols or older history do not block work on data already available.
- Record data gaps without allowing them to halt analysis of verified observations.
- Preserve provider, venue, instrument, quote currency, volume semantics, terms version and local provenance.
- Kraken archive data may be used for the project owner's private research within the supplied support terms; do not redistribute or publish underlying data.
- Binance Vision use remains limited to private personal non-production/non-commercial research under its applicable terms; do not upload raw archives or restricted derivative historical feeds to GitHub.
- GitHub is for methodology, schemas, task contracts and appropriately aggregated research summaries, not restricted raw datasets.
- No live trading, order placement, investment advice or automated execution is part of this protocol.
- OKX CryptoScalp Pro remains a separate project. No code, parameters, thresholds, logs or workflows are to be changed or integrated.

## 9. Next execution sequence

1. Build multi-timeframe movement panels from the existing ten-symbol cohort.
2. Select both large-move cases and ordinary/noisy periods as comparison windows.
3. Compute volatility-normalized price movement and matched relative-volume features.
4. Replay entry-candidate and exit-risk hypotheses separately.
5. Measure false alarms, missed moves, detection delay, premature exits and re-entry churn.
6. Have a distinct reviewer reproduce and challenge the calculations.
7. Archive only after the first coherent milestone is complete.

**Conclusion:** Momentum Radar is now explicitly a movement-detection and lifecycle research project. The +20% daily rule remains useful for historical case classification, but it no longer defines the lower boundary of what the system is allowed to notice.
