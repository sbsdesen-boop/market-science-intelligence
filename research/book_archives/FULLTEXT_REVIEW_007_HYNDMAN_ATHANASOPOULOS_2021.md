# Source Review 007 — Hyndman & Athanasopoulos (2021), Forecasting: Principles and Practice, 3rd ed.

**Source:** Rob J. Hyndman and George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition, OTexts, online edition cited as 2021; official online text last updated 2026-12-05.  
**Access:** https://otexts.com/fpp3/  
**Reviewed on:** 2026-12-10  
**Scope label:** Targeted chapter review, not a full-book review.  
**Sections directly inspected:** Chapter 5, “The forecaster’s toolbox”, including workflow, benchmark forecasts, residual diagnostics, prediction intervals, point/distributional forecast evaluation and time-series cross-validation sections. This is not a claim that all chapters or every paragraph in the book were read.

## 1. Source-supported ideas
- Forecasting workflow begins with preparing and checking the data, visualising it, specifying and estimating a model, evaluating it, and only then producing forecasts.
- A simple benchmark (including naïve/random-walk forecasts) should be compared against more elaborate models; complexity is not automatically an improvement.
- Residual diagnostics and genuine forecast evaluation are different. In-sample residual size is not a reliable substitute for errors on data not used to fit the model.
- Time-series cross-validation must respect chronology: each forecast uses only observations available before its forecast origin. Multi-step horizons should be evaluated when those horizons matter.
- Forecast distributions and prediction intervals communicate uncertainty that a point forecast alone hides. Interval width generally grows with horizon under common models.
- When a normal error assumption is unsuitable, the chapter discusses bootstrap intervals based on resampling past residuals; the assumptions about residual dependence/variance still matter.
- The chapter warns that inspecting many individual autocorrelation lags amounts to multiple testing and can create false positives; portmanteau tests such as Box-Pierce and Ljung-Box test a group of autocorrelations.
- Forecast errors are test-set differences between observed and forecast values; residuals are in-sample quantities and may use parameter estimates influenced by later observations.

## 2. Momentum Radar transfer — interpretation, not direct proof
The book is about forecasting time series generally, with examples largely from non-crypto contexts. Its workflow and evaluation principles transfer methodologically, but it does not establish that any crypto momentum feature predicts returns.

Important application:
- A candidate early-movement detector must be evaluated as a chronological forecasting/detection task, not by fitting historical event examples and reporting in-sample fit.
- We should keep naïve/simple baselines, report event base rates, and evaluate on later unseen periods.
- If we estimate probabilities for follow-through, weakening, or reversal, we should evaluate calibration and empirical coverage of uncertainty intervals, not only direction accuracy.
- Multiple indicators, assets, horizons, and thresholds create multiplicity. Searching many combinations and reporting only the best result creates false-discovery risk.
- Crypto returns are heavy-tailed, volatility-clustered and regime-dependent in many datasets; normal prediction intervals and iid residual bootstrap assumptions must be tested rather than presumed.

## 3. New hypotheses / tests to track
- **FPP-H1 — Chronological generalisation:** Do candidate movement features add predictive/detection value on strictly later unseen periods versus simple baselines?
- **FPP-H2 — Rolling-origin stability:** Do feature relationships persist across successive chronological test windows, assets and market regimes?
- **FPP-H3 — Probability calibration:** If the system estimates probability of continuation/weakening/reversal, do predicted probabilities match observed frequencies? Evaluate calibration curves, Brier/log loss and reliability by horizon/regime.
- **FPP-H4 — Interval coverage:** Do empirical 80%/95% forecast intervals achieve approximately their nominal coverage out of sample, including during high-volatility regimes?
- **FPP-H5 — Residual dependence:** After candidate models, do residual autocorrelation and volatility clustering remain? Use suitable diagnostics; do not treat a single lag p-value as proof.
- **FPP-H6 — Baseline superiority:** Do candidate features outperform naïve/random-walk and simple rule baselines after costs and across multiple test windows?
- **FPP-H7 — Multiple testing:** How much apparent performance disappears after accounting for all tried assets, features, horizons, thresholds and model variants?

## 4. Limits and cautions
- The book’s examples and recommendations do not validate a Momentum Radar strategy.
- The chapter's generic 20% test-set rule is not adopted mechanically; our split must be chronological and sized to event counts, regimes and forecast horizons.
- Standard iid bootstrap is not automatically valid for clustered financial returns. Block/bootstrap variants or other dependence-aware methods may be required.
- Prediction interval coverage and probability calibration must be tested empirically on held-out data.
- Forecast accuracy metrics must match the task: rare event detection requires precision/recall and base-rate-aware measures in addition to generic point forecast metrics.

## 5. Evidence status
- **Source-supported methodological guidance:** as summarised above, from Chapter 5.
- **Momentum Radar hypotheses:** FPP-H1–H7, untested.
- **Empirical findings:** none. No crypto dataset was analysed in this review.
- **Coverage:** targeted Chapter 5 review only; not a full-book review or systematic literature review.

## 6. Next reading
Continue with the book’s chapters on time-series features, forecasting evaluation, and practical forecasting issues, then compare with specialist financial econometrics literature before adopting any method.
