# FPP3 Chapters 5–7 — Integrated Forecast Evaluation Framework v0.1

**Date:** 2026-12-10  
**Status:** Method-design synthesis; not accepted doctrine and not empirically tested.  
**Sources:** Existing targeted reviews 007 (Chapter 5), 011 (Chapter 6), 012 (Chapter 7). Coverage is targeted, not a full-book review.

## 1. Purpose and governing distinction
This synthesis combines forecast evaluation, judgment governance and regression/predictor discipline into one auditable framework. It does not select a model or declare any feature predictive.

Keep three questions separate:
1. **Description:** what was observable at a defined market cutoff?
2. **Forecasting:** did information available at that cutoff improve a defined future forecast?
3. **Causal/mechanistic explanation:** did a variable or event generate the movement through a supported mechanism?

A positive answer to one does not imply a positive answer to the others.

## 2. Define the forecast task before examining results
Freeze the asset, venue, pair, quote currency, target variable/transformation, forecast issue timestamp, UTC decision cutoff, horizon, target interval, eligible universe, inclusion/exclusion rules, evaluation metrics and benchmark set. Mark whether the task is a forecast, event classification, scenario or causal study.

The historical event label (UTC daily close-to-close >=20%) is a separate archive classification. It is not the minimum threshold for early movement detection and must not silently become the target for every task.

## 3. Point-in-time information set and leakage control
A feature is not defined by formula/lookback alone. Record:
- event/observation timestamp;
- first public or system-available timestamp;
- ingestion/recording timestamp;
- calculation cutoff and forecast issue time;
- target horizon/interval;
- preliminary, revised, finalized or retrospectively reconstructed status;
- source, venue, quote, unit, revision lineage and quality flag.

Only values available by the forecast cutoff may enter an ex-ante forecast. Final daily close/volume cannot be used before the UTC candle closes. Later revised news, future high/low/close and later order-book states cannot be backfilled. Ex-post analysis may use later-known values but cannot substantiate a real-time alert claim.

## 4. Baselines and incremental forecast value
Compare every candidate with predeclared baselines using the same universe, forecast origins, horizon, target and chronological test windows.

Candidate baseline ladder, to be specified before any run:
- B0: no-change / naïve reference where meaningful;
- B1: historical average or drift reference where meaningful;
- B2: simple autoregressive/recent-return reference;
- B3: market-context reference (e.g. BTC/broad market) only where the target question warrants it;
- candidate: baseline plus one defined predictor family or model.

The candidate's value is its incremental out-of-sample contribution, not in-sample fit. R² is not a forecast score; adding predictors mechanically raises ordinary training R². P-values, stepwise selection, SSE or AIC alone do not prove useful early warning. Separate selection from final evaluation to avoid test-set reuse and post-selection inference errors.

## 5. Chronological evaluation and uncertainty
Use chronological holdout and/or rolling-origin time-series cross-validation. At each origin: construct the information set using only data available by cutoff; fit/select only on permitted training history; issue forecasts for the fixed horizon; score after the target interval completes; advance the origin.

Report performance by asset, venue, quote, horizon, regime and sample period where sample size permits. Include sample counts, missingness, uncertainty intervals, calibration/coverage for probabilistic forecasts and stability across origins. Avoid random shuffling that destroys time order. Report aggregate performance and dispersion; pooled averages can hide failures.

## 6. Residual and model diagnostics
Inspect residuals/one-step errors for non-zero mean/systematic bias, autocorrelation and remaining time structure, changing variance, outliers, structural breaks, regime instability, non-stationarity/spurious relationships, predictor dependence/multicollinearity and extrapolation beyond historical predictor support.

A model that leaves autocorrelation may be missing time structure. Trending non-stationary series can create spurious fit. Residual diagnostics do not establish causal correctness.

## 7. Judgmental evidence governance
Human interpretation may contribute context, especially for novel assets or sparse histories, but must be governed:
- state the task and terms precisely;
- preserve a checklist and explicit assumptions;
- record analyst, timestamp, information set, rationale and alternatives;
- capture independent first-pass judgments before group discussion;
- use multiple analogies and record similarities/differences;
- keep scenarios separate from calibrated probabilities;
- retain the unadjusted statistical forecast and document every judgmental adjustment;
- evaluate adjustments against realized outcomes;
- separate forecaster from user/position/desired strategy where practical.

A shared model draft labelled with multiple role names is not independent review. Consensus is not corroboration. BK-009 independent PASS requires a genuinely separate reviewer with inspectable evidence.

## 8. Association, forecast value and causality
A variable can improve prediction without causing the target. Common market regime, reverse causality, omitted variables and joint responses can create association. News timing near a price move is not causal proof. Event, publication, revision, ingestion and market-response timestamps must be distinct.

Mechanism claims require separate evidence: temporal ordering, plausible transmission, competing explanations, appropriate controls and evidence at the layer where the mechanism operates. OHLCV alone cannot identify beneficial owners, hidden liquidity, passive absorption or intermediary inventory.

## 9. False positives, negative cases and selection
Preserve successful events, failed/weak signals, matched-control periods, non-event periods and overlapping-event rules. Where rights and provenance permit, include delisted/failed assets. Do not build a case list only from dramatic winners. Track base rates, multiple testing and researcher degrees of freedom. Do not tune thresholds on the same observations used to claim success.

## 10. Unified evidence and audit record
Each candidate record links task/version; source/rights status and data manifest; target/cutoff contract; feature/model version and parameters; training/test origins; baseline and metrics; residual/robustness diagnostics; failed cases and alternatives; judgmental inputs and reviewer independence; evidence grade (CONFIRMED / SUPPORTED / WEAK_EVIDENCE / REJECTED / NOT_TESTED / INSUFFICIENT_DATA); execution status (DESIGN_ONLY / BLOCKED / RUNNING / COMPLETE); reviewer, artifacts, limitations and next action. UNKNOWN is preferable to an invented value.

## 11. Candidate doctrine — not accepted
- **EVAL-H1:** A candidate feature must add chronological out-of-sample value beyond an appropriate simple baseline.
- **EVAL-H2:** Availability timestamps and cutoff enforcement reduce hindsight/data-leakage risk.
- **EVAL-H3:** Residual and regime diagnostics expose unstable relationships or missing time structure.
- **EVAL-H4:** Independent first-pass judgment and documented adjustments improve auditability and may reduce group anchoring.
- **EVAL-H5:** Predictive association and causal mechanism require separate evidence standards.
- **EVAL-H6:** Negative cases, matched controls and base-rate accounting reduce winner-selection bias.

All EVAL-H1–H6 are OPEN / NOT TESTED. They are framework propositions, not empirical conclusions.

## 12. Dependencies and stop conditions
No empirical run until target/horizon/cutoff/baseline are frozen; permitted source/endpoint/purpose and retention rights are verified; raw data manifest, UTC continuity, duplicates/gaps/OHLC/volume semantics and provenance pass; feature availability is point-in-time reproducible; chronological evaluation and negative/control selection are specified; and an independent review path is defined.

Phase 0.3 CLOSED remains closed. Its closure grants no new data rights. OKX CryptoScalp Pro remains separate and untouched.

## 13. Scope and non-actions
This synthesis combines targeted FPP3 Chapter 5, 6 and 7 review records: Chapter 5 benchmark forecasts, residuals, prediction intervals, test sets and time-series cross-validation; Chapter 6 judgmental forecasting safeguards; Chapter 7 regression, predictor selection, ex-ante/ex-post, residual autocorrelation, spurious regression, confounding and multicollinearity. This is not a full-book review or crypto-market validation.

**Not performed:** no OHLCV calculation, model fit, forecast, event study, backtest, threshold optimization, causal identification or strategy test.
