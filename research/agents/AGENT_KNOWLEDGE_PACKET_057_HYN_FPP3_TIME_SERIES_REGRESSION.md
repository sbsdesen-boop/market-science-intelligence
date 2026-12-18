# Agent Knowledge Packet 057 — Hyndman & Athanasopoulos — Time Series Regression Models

**Source:** Rob J. Hyndman & George Athanasopoulos, Forecasting: Principles and Practice, 3rd edition (2021), OTexts, Chapter 7.  
**Archive:** `https://otexts.com/fpp3/regression.html`  
**Git blob SHA-1:** See source review.  
**Review:** `FULLTEXT_REVIEW_012_HYNDMAN_ATHANASOPOULOS_2021_CH7_TIME_SERIES_REGRESSION.md` (15,559 bytes; task-supplied review size).

## Provenance

The review is dated 2026-12-10 and covers Chapter 7 §§7.1–7.11 from the online third-edition text. It is a targeted review, not a full-book review. It also cites https://otexts.com/fpptr/regression-evaluation.html. The review addresses whether observable variables contain information about later price movement and whether that information is available early enough; it does not resolve these questions empirically.

## Concepts and Candidate Mappings

- **Linear model and least squares (7.1–7.2):** The review gives (y_t=\beta_0+\beta_1x_{1,t}+\cdots+\beta_kx_{k,t}+\varepsilon_t), with coefficients estimated by minimizing squared residuals. Assumptions include zero-mean errors, no autocorrelation and errors unrelated to predictors; constant variance and normality aid straightforward intervals. Market observations are not randomized interventions.
- **R²:** Describes in-sample variation, not out-of-sample forecast skill. Adding predictors cannot lower ordinary R², encouraging overfit. The review says test-data forecast validation is preferable when forecasting is the objective.
- **Residuals and spurious regression (7.3):** Residual plots check assumptions and remaining structure. Autocorrelation indicates time-dependent information remains. Non-stationary series sharing trends can appear related without meaningful connection; high R² with autocorrelated residuals is a warning.
- **Predictors (7.4):** The chapter examples include trend/time index, seasonal/calendar structure, categorical dummies and domain predictors. Market regime, time-of-day, listing age, venue and scheduled events are project translations only and need timestamped definitions and proof of availability.
- **Selection (7.5):** The review warns against selection solely by scatterplots, p-values such as 0.05, SSE or ordinary R². Adjusted R², cross-validation, information criteria and subset/stepwise methods are discussed. Forecast-oriented selection does not automatically justify post-selection significance claims.
- **Ex-ante/ex-post (7.6):** Ex-ante uses information available in advance; future predictor values must themselves be forecast or legitimately known. Ex-post uses later-observed predictors and is not a genuine advance forecast. Lagged predictors and scenario assumptions are discussed.
- **Nonlinear regression (7.7):** Transformations such as logarithms can represent nonlinear relationships while retaining linearity in parameters. Transformation alone does not solve confounding, leakage, non-stationarity or regime instability.
- **Correlation, causation and forecasting (7.8):** They are distinct. A predictor can improve forecasts without causing the target; confounding and reverse direction are alternatives. Multicollinearity destabilizes individual coefficient interpretation; extrapolation outside historical predictor ranges is unreliable.
- **Matrix form and further reading (7.9–7.11):** The review notes an advanced/optional matrix formulation and coefficient/forecast-variance expressions. No regression was fitted and the algebra was not operationalized.

The review says feature definition must include observation/event time, first public/system-available time, ingestion time, calculation cutoff, forecast issue time, target horizon and whether the value is preliminary, revised, final or reconstructed. Final daily close/volume cannot be treated as available before the UTC day closes.

## HYN-FPP3-CH7 — OPEN / NOT TESTED

REG-H1 as-of availability; REG-H2 baseline increment; REG-H3 common-trend challenge; REG-H4 predictive/causal separation; REG-H5 correlated-feature caution; REG-H6 extrapolation warning; REG-H7 selection audit. All are OPEN / NOT TESTED, not validated crypto findings.

## Evidence and Action Boundary

**Source-derived:** Regression model, least squares, R² limitations, residual diagnostics, spurious regression, predictor selection, ex-ante/ex-post forecasts, lagged predictors, correlation/causation/forecasting and multicollinearity cautions.

**Project interpretation:** As-of timestamps, baseline-increment evaluation, separate predictive and causal claims, and common-trend/feature-redundancy controls.

**Not established:** Crypto predictive value, causality of coefficients, stable market laws or profitability. No model fitting, OHLCV analysis, feature calculation, event study, backtest, threshold optimization or live strategy work is reported. No OKX changes are authorized.

## Scientific Audit Addendum — 2026-12-18

### Agent-safe interpretation

A coefficient is conditional on model specification and context; it is not automatically causal or stable. High training R² is not an early-warning result. Evaluate incremental performance on untouched future observations against a baseline with the same origins, target and horizon.

Treat predictor availability as part of the feature definition. Do not use revised news, finalized daily volume, future candle values or later order-book states in an earlier forecast. Keep event, publication, ingestion and market-response times distinct. Correlated predictors can destabilize coefficients; common regimes can create apparent relationships. Transformations alone do not cure leakage or confounding.

### Evidence labels

- **Verified from review:** Chapter 7 model, estimation, R², residual, selection, timing and correlation/causation distinctions.
- **Interpretation:** Timestamp contracts, crypto examples, baseline comparisons and REG-H1–H7.
- **Not established:** Any predictor’s crypto value, causal role, stability or profitability.
- **Not performed:** No regression or crypto dataset analysis.

### Test contract (prospective only)

Freeze target, decision time, horizon and feature-availability cutoff. Reconstruct predictors as known at issue time. Use chronological folds and predeclared baselines; select predictors only within training data. Report out-of-sample results by horizon/regime. Inspect residual dependence, non-stationarity and multicollinearity. Preserve the full candidate set and selection procedure. Test common-trend alternatives. A causal claim requires a separate identification design. This contract is proposed, not executed.
