# Source Review 010 — Hyndman & Athanasopoulos (2021), FPP 3e: Chapter 5, forecaster's toolbox

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition (2021), OTexts, https://otexts.robjhyndman.com/fpp3/toolbox.html  
**Review date:** 2026-12-10  
**Scope:** Targeted review of Chapter 5 sections 5.1–5.10. This is not a full-book review.

## 1. Source-derived content

### 5.1 Forecasting workflow
The chapter frames forecasting as a sequence: data preparation, visualisation, model specification, estimation, residual checking, and forecast evaluation. Workflow discipline matters; a model should not be treated as an isolated formula detached from data preparation and evaluation.

### 5.2 Benchmark methods
The chapter presents simple benchmarks including mean, naïve, seasonal naïve and drift methods. These are not sophisticated competitors to dismiss; they establish reference performance. A more complex method needs to demonstrate improvement over an appropriate simple benchmark.

### 5.4 Residual diagnostics
Innovation residuals should be uncorrelated and have zero mean. Remaining correlation indicates potentially unused information; non-zero mean indicates bias. Constant variance and normality are useful for some interval calculations, but are not necessary properties for a useful point-forecasting method. Crucially, passing residual diagnostics is not a sufficient way to select a forecasting method: multiple methods may pass and still differ in genuine forecast accuracy.

### 5.5 Distributional forecasts and prediction intervals
A point forecast alone omits uncertainty. Prediction intervals communicate uncertainty for a stated horizon and coverage level. Normal-based intervals rely on distributional assumptions; when those assumptions are unsuitable, alternative interval methods (including bootstrap approaches discussed in the chapter) may be needed. Interval width generally increases with forecast horizon.

### 5.8 Genuine forecast evaluation
Training residual size is not a reliable estimate of future forecast error. Forecast accuracy must be assessed on data not used to fit or select the model. Good in-sample fit does not guarantee good future performance; overfitting can be as damaging as failing to capture a real pattern.

### 5.10 Time-series cross-validation
Rolling-origin evaluation repeatedly trains on observations strictly earlier than each test observation and evaluates forecasts at successive origins. Forecast accuracy should be examined by horizon; one-step performance need not represent multi-step performance.

## 2. Momentum Radar interpretation — hypotheses, not findings

1. **Benchmark discipline:** Every candidate precursor or lifecycle model must be compared with simple baselines and a no-skill/base-rate reference.
2. **Residual diagnostic boundary:** Residual cleanliness is a model adequacy diagnostic, not proof of predictive superiority and not proof of a tradable edge.
3. **Uncertainty calibration:** If the research produces continuation/weakening/reversal probabilities or forecast intervals, empirical calibration and coverage must be checked on later unseen data.
4. **Rolling-origin robustness:** Candidate relationships must be tested over successive chronological origins, not one convenient train/test split.
5. **Horizon separation:** Performance at 5m, 15m, 1h, 6h and 24h must be evaluated separately; no horizon may inherit another horizon's result.
6. **Lifecycle targets:** The target should distinguish continuation, weakening, reversal, pullback, failed move and no-material-move outcomes rather than collapsing all outcomes into a single “up/down” label.

## 3. Crypto-specific cautions

- Crypto returns can exhibit heavy tails, volatility clustering, regime shifts, jumps and changing liquidity. Do not assume Gaussian residuals or iid errors.
- Random shuffling of time observations is inappropriate for the primary evaluation because it can leak future regimes into training.
- Rolling-origin splits must respect label horizons and overlapping events; purge/embargo or equivalent separation may be needed to prevent outcome-window leakage.
- Baselines must be defined per target: naïve/random-walk for price levels, zero-return/base-rate or simple persistence baselines for event/lifecycle labels as appropriate.
- Prediction interval coverage and probability calibration must be measured by horizon, asset/liquidity stratum and regime.
- Forecast error metrics alone do not establish economic value. Any later economic evaluation must separately include fees, spread, slippage, latency, market impact and executable liquidity.
- Residual tests and model-selection tests are distinct. Passing one does not imply passing the other.

## 4. Proposed empirical test design

For each candidate feature family and lifecycle target:
1. Freeze the target definition, decision timestamp and feature-availability cutoff.
2. Construct chronological rolling-origin folds; ensure training data precedes each test origin.
3. Prevent overlapping forward outcome windows from leaking across train/test boundaries.
4. Compare against predeclared simple baselines and event base rates.
5. Report horizon-specific effect sizes, confidence intervals, precision/recall or proper probability scores as relevant.
6. Check residual dependence/bias separately from out-of-sample accuracy.
7. For probabilistic outputs, report calibration and interval coverage, including regime-stratified results.
8. Correct for multiple tested features, horizons, assets and model variants.
9. Report costs only where sufficiently reliable execution data exist; otherwise make no profitability claim.

## 5. Evidence boundaries

- Sections 5.1–5.10 are source-derived methodological content.
- Crypto applications and proposed tests are Momentum Radar interpretations.
- No Momentum Radar OHLCV dataset was analysed in this review.
- No feature, model, interval, probability or trading edge was validated.
- No live trading rule, threshold or composite score is proposed.

## 6. Next steps

1. Add Chapter 5 hypotheses and falsification requirements to the validation backlog and doctrine notebook.
2. Assign bounded literature-to-test-design reviews to the specialist roles in the agent operating model; do not imply a persistent agent runtime exists unless execution evidence exists.
3. Keep data-dependent calculations blocked until source rights, cohort manifest and raw OHLCV integrity gates are met.
4. Continue with relevant FPP3 model chapters only after the benchmark/evaluation framework is frozen.
