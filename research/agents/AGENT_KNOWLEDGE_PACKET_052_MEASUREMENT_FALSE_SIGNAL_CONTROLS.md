# Agent Knowledge Packet 052 — Measurement & False-Signal Controls

**Authority:** Apply the full specification in research/methodology/MEASUREMENT_SPEC_AND_FALSE_SIGNAL_CONTROL_PROTOCOL_2026-12-15.md.
**Status:** Methods only. No empirical crypto-market findings, signal, or bot strategy.

## Six-source roles
- James: exposure ≠ attention ≠ interpretation ≠ action ≠ capital commitment.
- Gao: preserve directed edge semantics and cohorts; metadata does not reveal content or intent.
- Vidmer: predict future edges only when that is the declared target; edge prediction ≠ return prediction.
- Yura: order-level history requires stable order IDs and event semantics; associations ≠ causal impact; do not universalize sample-specific boundaries.
- Venn: every probability needs reference class, denominator, sampling frame, dependence treatment, and uncertainty.
- Mill: audit each step from observation to measurement, regularity, analogy, causality, prediction, and utility.

## Mandatory per-feature record
Feature ID; construct; operational definition/formula; unit; entity/population; numerator/denominator; event, published, received, and available UTC timestamps; source and reuse rights; missingness; quality checks; baseline; target/horizon/lead time; preregistration ID; split; metric; uncertainty; false-positive/false-negative examples; evidence level; version; reviewer.

## Mandatory false-signal checks
1. Look-ahead and label leakage.
2. Multiple testing and threshold mining.
3. Selection, survivorship, and missing-universe bias.
4. Base-rate neglect and non-independent samples.
5. Regime/common-cause confounding and reverse causality.
6. Timestamp/reporting delays and source/venue mismatch.
7. Identity/bot artifacts, duplicates, sequence gaps, and data quality.
8. Event overlap, model drift, narrative hindsight, and unreported abstentions.

## Validation discipline
- Freeze target, horizon, lead time, feature definitions, population, and primary metric before outcome inspection.
- Use simple baselines; select features only within training folds.
- Use chronological walk-forward validation, group dependent episodes/entities, purge overlap and embargo where justified.
- Keep final holdout untouched; report coverage, calibration, precision/recall, false alarms per exposure unit, lead-time distribution, and failures.
- Do not set pass thresholds after seeing results. ROC-AUC alone is inadequate for rare-event claims.
- No composite score until every component demonstrates independent incremental out-of-sample value and passes ablation/stability checks.

## Evidence ladder
L0 raw observation → L1 validated measurement → L2 descriptive regularity → L3 predictive association → L4 causal evidence → L5 operational utility. Never skip levels or describe L3 as causality.

## Current hard boundaries
- No live or historical crypto-market data queries, collection, OHLCV, order books, trades, social/news, derivatives, wallet/network market activity, replay, backtest, or paper trading unless explicitly re-authorized.
- Do not query Binance or Massive for market data under the current restriction. Connector availability is not authorization.
- No OKX CryptoScalp Pro code, parameter, log, runtime, test, or integration changes.
- No Gmail or Ads Manager access is needed for this methodology task.
- This packet is agent guidance, not evidence that an autonomous agent executed.

## Required handoff
Use the feature handoff fields in the full protocol. Any missing field is a blocker or explicitly unavailable, never an invented value.
