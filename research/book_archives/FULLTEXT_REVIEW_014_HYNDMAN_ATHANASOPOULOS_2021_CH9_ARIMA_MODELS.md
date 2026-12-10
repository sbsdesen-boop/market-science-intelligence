# Targeted Full-Text Review 014 — FPP3 Chapter 9: ARIMA Models
**Authors:** Rob J. Hyndman and George Athanasopoulos  
**Edition:** Forecasting: Principles and Practice, 3rd edition  
**Review date:** 2026-12-10  
**Scope:** Targeted review of Chapter 9, sections 9.1–9.10  
**Status:** SOURCE REVIEW / PROJECT INTERPRETATION / NOT TESTED

## 1. Scope and source
Reviewed the official online Chapter 9, “ARIMA models”, including stationarity/differencing, backshift notation, autoregressive and moving-average models, non-seasonal ARIMA, estimation/order selection, automatic modelling, forecasting, seasonal ARIMA, and ARIMA-vs-ETS comparison.

Primary source: https://otexts.com/fpp3/arima.html  
Official book page / edition context: https://otexts.com/fpp3/  
The online text is maintained by the authors; the current site reports updates in December 2026. This is a targeted chapter review, not a full-book review or independent reproduction of the textbook examples.

## 2. Source-derived concepts

### 2.1 ARIMA and ETS describe different structures
The chapter presents ARIMA and exponential smoothing as complementary forecasting approaches:
- ETS describes trend and seasonal components.
- ARIMA describes autocorrelation structure.
Neither family is universally superior or universally more general.

### 2.2 Stationarity and differencing
- Stationarity means statistical properties do not depend on observation time.
- Trends and seasonality generally violate stationarity.
- Transformations such as logarithms can stabilise variance; differencing can stabilise the mean by removing level changes.
- First differences, second differences and seasonal differences are distinct operations with different interpretations.
- The text warns that over-differencing can induce artificial dynamics/autocorrelation; use as few differences as necessary.
- Differencing should be interpretable. Arbitrary lags should not be selected without substantive meaning.
- ACF behaviour can help diagnose slow decay associated with non-stationarity, but graphical and formal evidence must be interpreted rather than treated as a mechanical oracle.

### 2.3 AR and MA components
- AR(p) uses lagged values of the target series.
- MA(q) uses past forecast errors; it is not the same thing as moving-average smoothing of a historical series.
- AR and MA parameter restrictions support stationarity and invertibility respectively.
- Software may enforce parameter constraints during estimation.

### 2.4 ARIMA(p,d,q)
- ARIMA combines autoregression, differencing and moving-average error terms.
- The order parameters represent AR order p, differencing degree d and MA order q.
- White noise, random walk, random walk with drift, AR and MA models are special cases.
- Parameter estimation in the reviewed text uses maximum likelihood.
- AIC/AICc/BIC can support selection among models with comparable likelihood construction; the chapter cautions that information criteria are not reliable for choosing differencing order d because differencing changes the likelihood data basis.

### 2.5 Automatic order selection is not complete validation
The described Hyndman–Khandakar procedure combines KPSS-based differencing selection, AICc-based p/q search and maximum-likelihood estimation. The chapter explicitly says automatic selection does not remove the need to:
- inspect unusual observations;
- transform if justified;
- assess stationarity/differencing;
- inspect ACF/PACF;
- inspect residual ACF and perform portmanteau diagnostics;
- modify the model if residuals are not adequately white-noise-like.

Automatic order selection is therefore a candidate-generation/selection aid, not an evidence-free model acceptance mechanism.

### 2.6 Forecast distributions and intervals
- ARIMA point forecasts are generated recursively using forecasts for future observations and zero for future errors.
- Prediction intervals generally widen with horizon; for stationary models they may converge, while differenced/non-stationary models can continue widening.
- The chapter notes that conventional intervals can be too narrow because parameter and model-order uncertainty are not fully included and because future patterns may differ from historical ones.
- If residuals are uncorrelated but non-normal, bootstrap intervals are discussed as an alternative.

### 2.7 Seasonal ARIMA
Seasonal differencing and seasonal AR/MA terms are additional structures, not a license to assume calendar periodicity. The period m must be justified by the data frequency and a defensible recurring seasonal mechanism. Over-differencing warnings also apply.

### 2.8 ARIMA versus ETS
- Some additive ETS models have ARIMA equivalents; the model classes overlap but are not identical.
- Some ARIMA models have no ETS equivalent, and nonlinear ETS models do not all have ARIMA counterparts.
- AICc should not be used directly to compare ETS and ARIMA model classes because their likelihoods are computed differently.
- The chapter illustrates cross-validation or held-out comparisons to compare forecast accuracy across classes.

## 3. Project interpretation — target-specific candidate map

| Target family | ARIMA relevance (conceptual) | Important limitation / alternative |
|---|---|---|
| Price level / log-price | Differenced ARIMA can be a level-change benchmark; random walk is an essential baseline | Level non-stationarity and structural breaks; good level fit does not imply useful return/event prediction |
| Signed return | ARMA/ARIMA on a suitably stationary return series may benchmark linear autocorrelation | Crypto returns may be weakly autocorrelated, heavy-tailed and regime-dependent; zero/historical mean baselines remain essential |
| Absolute return / realized volatility | Linear ARMA structure may describe some autocorrelation in a transformed volatility proxy | Volatility clustering and conditional heteroskedasticity may call for ARCH/GARCH-family or other conditional-volatility models; Chapter 9 alone does not establish suitability |
| Volume / normalized volume | ARIMA may benchmark serial dependence after justified transformation/differencing | Heavy tails, zeros, venue/quote semantics and event-driven breaks; counts/positive-skew models may be more suitable |
| Signed flow / OFI | Linear autoregressive dependence can be explored as a baseline if measurement is stable | Signed, microstructure-noisy and venue-specific series; ARIMA does not identify causal impact or participant intent |
| Liquidity proxies | May describe autocorrelation in a well-defined spread/depth/impact series | Snapshot/executable distinction, missingness and discontinuities; smoothing or ARIMA does not prove executable liquidity |
| Binary event/state label | Standard Gaussian ARIMA is not the default for a binary outcome | Classification, hazard/event-time and base-rate models are more natural candidate families |
| Cross-sectional breadth | Aggregate breadth can be treated as a time series for a univariate benchmark | Cross-asset dependence and universe changes are not represented by univariate ARIMA |

This table is a project design interpretation, not a source claim or empirical result.

## 4. Crypto-specific cautions to preserve
1. Differencing a price series produces changes, but the choice between simple returns, log returns and absolute changes must follow the research target, not convenience.
2. A stationarity test result is not proof that a series is stable across assets, venues, quote currencies or market regimes.
3. Repeated unit-root testing and automatic model selection can create selection uncertainty; record the procedure and avoid treating one selected order as a universal market law.
4. Over-differencing can create artificial autocorrelation and distort the feature/target interpretation.
5. Structural breaks, token listing/delisting, redenomination, exchange outages and quote-market changes can invalidate a single stationary model over long samples.
6. Residual whiteness is a model adequacy diagnostic, not proof of forecast usefulness or causal mechanism.
7. Model intervals must be checked out of sample; crypto tails and regime shifts may make textbook assumptions unreliable.
8. ARIMA is primarily univariate in this chapter. It does not automatically integrate BTC context, breadth, liquidity, news, social attention or order-flow mechanisms.
9. Comparing ARIMA to ETS requires common forecast origins, target, horizon, information cutoff and out-of-sample scoring; do not compare their AICc values across classes.
10. The chapter's illustrative stock/economic series results are not evidence of crypto-market performance.

## 5. Relationship to Chapter 8 and project baseline doctrine
- Chapter 8 ETS candidates model trend/seasonal components and innovations.
- Chapter 9 ARIMA candidates model autocorrelation after a justified transformation/differencing.
- They are complementary candidate families and should be compared on the same frozen target contract and chronological test design.
- Include simple naïve/zero/historical baselines before either family.
- Do not decide the winner from in-sample fit, AICc alone, or one market regime.
- For volatility targets, preserve conditional-variance families (e.g. ARCH/GARCH) as separate later candidates rather than pretending ARIMA resolves heteroskedasticity.

## 6. Hypotheses to retain — all OPEN
- **ARIMA-H1:** ARIMA may add forecast value over simple baselines for selected target families, horizons and regimes.
- **ARIMA-H2:** Differencing order and transformation choice materially affect target interpretation and forecast stability.
- **ARIMA-H3:** Over-differencing can create spurious serial structure in selected crypto series.
- **ARIMA-H4:** ETS and ARIMA relative performance varies by target, asset, horizon and regime.
- **ARIMA-H5:** Conventional ARIMA prediction intervals may be under-calibrated under heavy tails, parameter/order uncertainty and structural breaks.
- **ARIMA-H6:** Univariate ARIMA will not adequately represent cross-asset, order-flow, news or attention mechanisms without additional model structures.
- **ARIMA-H7:** Conditional-volatility models may be more suitable than plain ARIMA for some volatility targets.

All ARIMA-H1–H7 are **OPEN / NOT TESTED**.

## 7. What was not done
- No crypto OHLCV or trade/order-book data were accessed or calculated.
- No stationarity tests, differencing, ACF/PACF calculation or model fit was run.
- No ARIMA/ETS cross-validation or forecast was run.
- No event study, backtest, threshold optimisation or strategy design was performed.
- No causal claim was made.
- No OKX CryptoScalp Pro code, parameters, logs or tests were accessed or changed.
- No independent agent execution is claimed.

## 8. Next questions
1. Which targets have interpretable differencing at the chosen frequency?
2. How will token lifecycle, listing/delisting and venue/quote changes be handled?
3. Which series require conditional-volatility models rather than ARIMA?
4. What is the minimum residual diagnostic set, and how will its results be reported?
5. How will model-order uncertainty and interval coverage be evaluated?
6. What target-specific model families beyond ETS/ARIMA must be reviewed before doctrine acceptance?

## 9. Source record
Hyndman, R.J. & Athanasopoulos, G. (2021; online text maintained by authors). *Forecasting: Principles and Practice*, 3rd ed., Chapter 9, “ARIMA models”. https://otexts.com/fpp3/arima.html
