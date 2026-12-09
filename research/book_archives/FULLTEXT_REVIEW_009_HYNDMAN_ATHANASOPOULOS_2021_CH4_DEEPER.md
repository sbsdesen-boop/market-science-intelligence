# Source Review 009 — Hyndman & Athanasopoulos (2021), FPP 3e: deeper review of Chapter 4

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition, OTexts, https://otexts.com/fpp3/features.html  
**Review date:** 2026-12-10  
**Scope:** Targeted review of Chapter 4 sections 4.1–4.4, including the listed feature families and examples. This is not a full-book review and does not claim a complete line-by-line review of every later chapter.  
**Access note:** Online edition is maintained continuously; bibliographic reference remains the 2021 third edition and review/access date is recorded separately.

## 1. Source-derived content

### 4.1 Simple statistics
A feature is any numerical summary computed from a time series. The chapter illustrates summary statistics such as minimum, quartiles, median and maximum, and computing many features across many series to compare their properties.

### 4.2 ACF features
Autocorrelations can be treated as series features. The chapter describes summarising the first several autocorrelation coefficients (including a sum of squared coefficients), and examining autocorrelation in the original, differenced, twice-differenced and seasonally differenced series. These describe dependence at different transformations and lags; they do not by themselves establish forecastability or direction.

### 4.3 STL features
Using the decomposition y_t = T_t + S_t + R_t, the chapter defines trend strength and seasonal strength using variance ratios:
- F_T = max(0, 1 - Var(R_t)/Var(T_t + R_t))
- F_S = max(0, 1 - Var(R_t)/Var(S_t + R_t))

The chapter also lists seasonal peak/trough timing, spikiness of the remainder, linearity and curvature of the trend, and first/aggregate autocorrelation measures of the remainder. These are descriptive summaries of decomposition components.

### 4.4 Other features
The chapter lists further feature families:
- Hurst coefficient as a measure associated with long memory.
- Spectral entropy as a summary related to how structured/noisy a series is for forecasting.
- Box-Pierce and Ljung-Box tests for white-noise diagnostics.
- Partial autocorrelation summaries.
- KPSS and Phillips-Perron unit-root tests and differencing indicators.
- Stability via variance of tiled means; lumpiness via variance of tiled variances.
- Maximum/index of shifts in level, variance and distribution (including a KL-divergence-based shift measure).
- Median crossing count, longest flat spot, ARCH-LM statistic and Box-Cox transformation parameter.

The authors also illustrate comparing many series through feature relationships, principal components and identification of unusual series. An unusual feature profile is an exploratory finding, not automatically an event precursor.

## 2. Momentum Radar interpretation — hypotheses only

1. **Pre-movement structure:** A candidate precursor may appear as a change in dependence, volatility stability, distribution, flat-spot duration or remainder spikiness before a defined movement event.
2. **Noise discrimination:** Spectral entropy, ACF summaries and residual diagnostics may help describe whether a window is structured or noise-dominated; they must be evaluated against matched non-event windows.
3. **Regime awareness:** Level/variance/distribution shift features may identify regime transitions, but a shift may occur after the move begins or may be a false alarm.
4. **Feature interactions:** A single feature may be weak; combinations may separate event and control windows, but only if the gain survives chronological out-of-sample testing and multiple-testing correction.
5. **Cross-asset comparison:** Feature vectors can describe differences among assets/windows. Normalisation must be fitted on training data only; PCA or other dimension reduction must not leak future information.

## 3. Operational cautions for crypto data

- Compute features on explicitly defined inputs: log returns, absolute returns, volume/activity, trade counts and other available fields should not be mixed without naming the series and units.
- Price levels are generally nonstationary; ACF on levels can be misleading. Compare returns and appropriately differenced series, and document transformations.
- Intraday seasonality can distort ACF, volatility and activity features. Estimate time-of-day/day-of-week baselines only from past data available at the forecast origin.
- STL strength values depend on decomposition choices, seasonal period, window length and input series. Freeze these choices before evaluation.
- Short windows make ACF, Hurst and spectral estimates unstable; quantify minimum history and uncertainty.
- Change-point features can be retrospective if their windows use observations after the alleged detection time. Use strictly one-sided/causal windows for precursor testing.
- Multiple features, lags, windows, assets and thresholds create a large multiple-testing burden.
- A high Hurst estimate, low spectral entropy, strong trend strength or a shift statistic is not a buy/sell instruction and does not establish continuation.

## 4. Proposed empirical test design

For each eligible asset and each decision timestamp:
1. Build feature windows using only observations available by that timestamp.
2. Calculate feature families separately for 5m, 15m, 1h, 6h and 24h inputs where source quality permits.
3. Define outcomes independently at fixed future horizons; keep continuation, weakening, reversal and no-material-move labels distinct.
4. Select matched control timestamps by asset, liquidity/activity band and market regime, avoiding overlapping event contamination.
5. Compare distributions and effect sizes first; then test incremental predictive value against naïve/random-walk and simple baselines.
6. Use chronological rolling-origin evaluation, calibration and confidence intervals; adjust for multiple testing.
7. Record costs and execution limitations before making any economic-performance claim.

## 5. Evidence boundaries
- Sections 4.1–4.4 are source-derived methodological content.
- Crypto-specific applications and hypotheses above are our interpretation, not claims made by the authors.
- No Momentum Radar OHLCV data were analysed for this review.
- No Hurst, entropy, ACF, STL, shift or other feature has been validated as a precursor.
- No threshold, score, predictive edge or live trading rule is proposed.
- This review does not replace the earlier targeted review 008 of Chapters 2–4 and 13; it deepens Chapter 4 only.

## 6. Next steps
1. Add candidate doctrine and falsification tests to the doctrine notebook.
2. Add feature-family validation items to the validation backlog.
3. Continue with Chapter 5 practical forecasting tools and limitations, especially residual diagnostics, benchmark forecasts, prediction intervals and genuine out-of-sample evaluation.
4. Before empirical calculations, verify source permissions, cohort manifest and raw OHLCV integrity.
