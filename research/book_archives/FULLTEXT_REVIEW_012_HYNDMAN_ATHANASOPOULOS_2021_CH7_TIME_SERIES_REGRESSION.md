# Source Review 012 — Hyndman & Athanasopoulos (2021), FPP3: Chapter 7, Time Series Regression Models

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition (2021), OTexts, Chapter 7.  
**Primary chapter:** https://otexts.com/fpp3/regression.html  
**Evaluation subsection:** https://otexts.com/fpptr/regression-evaluation.html  
**Review date:** 2026-12-10  
**Scope:** Targeted review of Chapter 7, §§7.1–7.11. This is not a full-book review. The online chapter was consulted directly; section numbering and content refer to the online third-edition text.

## 1. Why Chapter 7 matters to Momentum Radar

The project asks whether observable market variables contain information about subsequent price movement, and whether that information is available early enough to be useful. Regression offers a framework for relating a forecast variable to predictors, but Chapter 7 makes several distinctions essential to avoid false conclusions:

- an in-sample relationship is not the same as forecast skill;
- forecast usefulness is not proof of causation;
- ex-post forecasts using later predictor values are not genuine advance forecasts;
- predictor selection based on p-values or training fit can mislead;
- non-stationary series can generate spurious regressions;
- predictors that are correlated with one another make individual coefficient interpretation unstable.

The chapter is therefore relevant to Q-001, Q-006–Q-012 and Q-013–Q-019, but does not resolve any of them empirically.

## 2. Source-derived chapter map

### §§7.1–7.2 — Linear model and least-squares estimation

The basic model relates a forecast variable to one or more predictors:
\[
y_t=\beta_0+\beta_1x_{1,t}+\cdots+\beta_kx_{k,t}+\varepsilon_t.
\]
The coefficients are estimated by minimizing the sum of squared residuals.

The chapter's stated error assumptions include:
- zero-mean errors, to avoid systematic forecast bias;
- errors that are not autocorrelated, since autocorrelation indicates exploitable information remains;
- errors unrelated to predictors, otherwise the systematic component is incomplete;
- constant variance and normality are useful for straightforward prediction intervals.

The text also notes the conceptual assumption that predictors are not random in the controlled-experiment formulation, while acknowledging that observational business/economic data do not permit researchers to control predictors. This distinction matters: market data are observational, not randomized interventions.

**Research interpretation:** a fitted coefficient is conditional on the model specification and data-generating context. It is not, by itself, a causal effect or a stable market law.

### §7.2 — Goodness of fit and the danger of R²

R² describes in-sample variation accounted for by the fitted model. It does not establish out-of-sample forecasting performance. Adding predictors cannot lower ordinary R², which creates an overfitting incentive. The chapter explicitly recommends test-data forecast validation over training R² when forecasting is the objective.

**Research interpretation:** high R² in a historical crypto sample is not evidence that a predictor provides an early signal. The comparison must be against a baseline on untouched future observations.

### §7.3 — Evaluating the regression model

Residuals are training-set errors. The chapter recommends plotting residuals to check model assumptions. Residuals should not retain systematic structure; autocorrelation indicates that the model has left time-dependent information unexplained.

The chapter also discusses spurious regression: non-stationary series that share trends can appear strongly related despite having no meaningful connection. High R² combined with strongly autocorrelated residuals can be warning signs.

**Research interpretation:** two crypto variables that trend together during a broad bull regime may appear predictive even when the relationship is a shared-regime artifact. The baseline, time structure and residual diagnostics matter; correlation of trending levels is not enough.

### §7.4 — Useful predictors

Examples include:
- trend represented by a time index;
- seasonal or calendar structure;
- dummy variables for categorical conditions;
- other domain predictors.

**Research interpretation:** market regime, day/time, listing age, venue, or scheduled-event indicators could be candidate predictor classes, but their inclusion requires a timestamped definition and evidence that the value was actually known at the forecast cutoff. This list is a project translation, not a claim made by the textbook about crypto.

### §7.5 — Selecting predictors

The chapter warns against:
- dropping predictors merely because a scatterplot looks unpromising;
- selecting variables solely by p-values such as 0.05;
- minimizing SSE or maximizing ordinary R², which tends to favor more variables.

It discusses adjusted R², cross-validation, information criteria and subset/stepwise procedures. It also warns that inference after data-driven predictor selection is invalidated: selection procedures designed for forecasting do not automatically support valid coefficient significance claims.

**Research interpretation:** predictive feature selection and explanatory/causal inference are separate tasks. A variable may help forecasts without its coefficient being interpretable as an independent mechanism. Conversely, a statistically significant coefficient need not add useful advance predictive value.

### §7.6 — Forecasting with regression: ex-ante and ex-post

This is one of the chapter's most important operational distinctions.

- **Ex-ante:** forecast uses only information available in advance. If future predictor values are needed, those predictor values must themselves be forecast or otherwise legitimately known.
- **Ex-post:** later-observed predictor values are used. This can help study model behavior but is not a genuine advance forecast.

The chapter suggests lagged predictors as one way to make forecasts operational: for an h-step forecast, use predictor values observed h periods before the target. It also discusses scenario-based predictor assumptions.

**Research interpretation:** for a Momentum Radar observation made at time t, no feature computed from information arriving after t may enter the predictor set. Revised news timestamps, finalized daily volume, future high/low/close, and later order-book states cannot be backfilled into an earlier alert. Every predictor needs an availability timestamp and a defined cutoff. This is a project-specific anti-leakage rule derived from the ex-ante distinction.

### §7.7 — Nonlinear regression

The chapter discusses transformations such as logarithms to represent nonlinear functional relationships while remaining linear in model parameters.

**Research interpretation:** nonlinear transformations may be useful later, but transforming a variable does not solve confounding, leakage, non-stationarity or unstable regimes. No transformation is endorsed here for crypto.

### §7.8 — Correlation, causation and forecasting

The chapter explicitly distinguishes:
1. correlation,
2. causation,
3. forecasting.

A predictor can improve forecasts without causing the forecast variable. A third variable may drive both (confounding); reverse direction or more complex relationships may also exist. Multicollinearity increases uncertainty around individual coefficients and makes separate predictor contributions difficult to identify. Extrapolation beyond historical predictor ranges is especially unreliable, particularly with correlated predictors.

**Research interpretation:** BTC movement and an altcoin movement may co-move because of a common market regime; social attention and volume may both respond to an already-started price move; exchange activity may be jointly affected by listing age or liquidity. A useful forecast association does not settle which mechanism is operating.

### §§7.9–7.11 — Matrix formulation and further reading

The matrix formulation expresses multiple regression compactly and provides coefficient and forecast-variance expressions. The chapter marks this section as advanced/optional. Further reading includes general regression and time-series forecasting references.

**Scope note:** the algebra is not operationalized in this review; no regression was fitted.

## 3. Direct implications for Momentum Radar

### A. Predictor availability is part of the feature definition

A feature is not adequately defined by formula and lookback window alone. Its record must also include:
- observation/event timestamp;
- first public or system-available timestamp;
- ingestion/recording timestamp;
- calculation cutoff;
- forecast issue time;
- target horizon and target interval;
- whether the value is preliminary, revised, finalized or retrospectively reconstructed.

This is essential for event data and social data as well as OHLCV. A daily candle's final close and volume are unavailable before the UTC day closes. A historical dataset that only stores final daily values cannot by itself substantiate an intraday prediction claim.

### B. Forecast value must be incremental to a baseline

A candidate predictor should be assessed against a clearly specified baseline using the same forecast origin, horizon, target and test periods. Examples of baseline families to consider later include a no-change/naive forecast, recent-return or autoregressive baseline, and a market/BTC-context baseline. These are proposed comparison designs, not results from Chapter 7.

The question is not “does the regression fit?” but “does adding this predictor improve genuine future forecasts beyond a defensible baseline, consistently across chronological test periods?”

### C. Forecasting and mechanism explanation need separate records

For every candidate variable, maintain two distinct questions:
1. Does it add out-of-sample predictive information?
2. What, if anything, does it reveal about a plausible market mechanism?

A positive answer to the first does not establish the second. A causal claim requires a separate design and evidence addressing confounding, reverse causality, selection and timing.

### D. Residual and regime diagnostics remain necessary

A model can have a good-looking fit while leaving autocorrelation, common trends or structural instability. Residual checks and time-aware evaluation should precede any interpretation of coefficients. Non-stationary price levels require particular care; returns, differences or explicitly modelled trends may be more appropriate depending on the question, but the correct transformation is not determined by this chapter alone.

## 4. Cross-links to existing research questions

| Existing question | Chapter 7 contribution | What remains unresolved |
|---|---|---|
| Q-001 trend strength | A trend predictor can be included, but fit is not future skill. | Whether trend measures add incremental, horizon-specific information before movement. |
| Q-002 Hurst/persistence | Regression framework can test conditional predictive value. | Estimator reliability, regime dependence and incremental value. |
| Q-003 spectral entropy | Can be treated as a candidate predictor, not an explanation. | Whether it adds robust forecast value beyond simpler state variables. |
| Q-004 change points/events | Timing and predictor availability must be separated. | Event attribution and common-cause alternatives. |
| Q-006 price/volume/trade activity | Multiple dimensions can enter a predictor set. | Distinct information vs collinearity/redundancy and data availability. |
| Q-007 asset vs market drivers | Common predictors may control for market-wide movement. | Asset-specific incremental contribution and regime interactions. |
| Q-008 pre-move vs post-move | Ex-ante cutoff makes the temporal distinction explicit. | Whether apparent precursors survive strict as-of reconstruction. |
| Q-009 liquidity context | Liquidity may condition predictor relationships. | Stability across venue, liquidity and listing-age groups. |
| Q-010 latent constructs | Regression only uses observed variables/proxies. | Whether proxy variables adequately represent marginal participation, absorption or confidence. |
| Q-011 feature redundancy | Multicollinearity complicates coefficient interpretation. | Which feature families add distinct predictive information. |
| Q-012 false appearances | Confounding, common trends and reverse direction are explicit alternatives. | Which artifact mechanisms explain individual cases. |
| Q-013–Q-019 mechanism chain | Forecast association and causal mechanism must remain separate. | Temporal ordering, identification and direct observability of each link. |

## 5. Candidate methodological safeguards — not accepted doctrine

- **REG-H1 / As-of availability:** every predictor must be reconstructible using only information available at the forecast issue time.
- **REG-H2 / Baseline increment:** evaluate candidate predictors by chronological out-of-sample improvement over a predeclared baseline, not by training R².
- **REG-H3 / Common-trend challenge:** test whether apparent relationships survive appropriate treatment of non-stationarity, common trends and residual autocorrelation.
- **REG-H4 / Predictive-vs-causal separation:** store forecast utility and causal interpretation as different claims with different evidence requirements.
- **REG-H5 / Correlated-feature caution:** correlated predictors should not be assigned independent mechanism importance merely from unstable regression coefficients.
- **REG-H6 / Extrapolation warning:** flag forecasts that require predictor values outside the historical support, especially where predictors are collinear.
- **REG-H7 / Selection audit:** preserve the full candidate set, selection procedure, evaluation window and post-selection limitations.

All REG-H1–H7 are **OPEN / NOT TESTED**. They are method candidates derived from the chapter and project context, not validated crypto findings.

## 6. Evidence boundaries

- **Source-derived:** Chapter 7's regression framework, least-squares estimation, R² limitations, residual diagnostics, spurious regression, predictor selection, ex-ante/ex-post distinction, lagged predictors, correlation/causation/forecasting distinction and multicollinearity cautions.
- **Project interpretation:** as-of timestamp requirements, baseline-increment framing and separation of predictive utility from mechanism claims.
- **Hypotheses:** REG-H1–H7; all open and untested.
- **Not established:** that regression, any named predictor, or any FPP3 method predicts crypto momentum profitably or causally.
- **Not performed:** no model fitting, OHLCV analysis, feature calculation, event study, backtest, threshold optimization or live strategy work.
- **Project boundary:** no OKX CryptoScalp Pro code, parameters, thresholds, logs or tests were accessed or changed.

## 7. Next reading direction

Before proceeding deeper into model families, reconcile Chapter 7 with the existing Chapter 5 forecast-evaluation review and the Chapter 6 judgmental-forecast safeguards. The next useful reading step is FPP3 Chapter 8 (exponential smoothing), but it should be approached as a candidate baseline/model family—not as an assumed solution. Preserve the principle that any later comparison must use the same forecast origins, horizons, target definitions and chronological evaluation windows.
