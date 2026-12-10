# Chapter 8 Target-Series and Exponential-Smoothing Suitability Map
**Version:** v0.1  
**Date:** 2026-12-10  
**Status:** CONCEPTUAL DESIGN / NOT DOCTRINE / NOT TESTED

## 1. Purpose and boundary

This note connects the FPP3 Chapter 8 exponential-smoothing family to the operational market concepts already recorded in the project. Its purpose is to prevent a model from being selected before the forecast question and target series are defined.

This is a design map, not a model recommendation, accepted doctrine, empirical result, event label specification, or authorization to acquire data. No OHLCV data were read or calculated for this note. No model was fitted, scored, backtested, or compared empirically. No thresholds, weights, trading rules, or OKX changes were made.

## 2. The first separation: four different research jobs

The project must not collapse these questions into one generic “momentum prediction” task:

1. **State description / detection:** What state is the market in now (quiet, activation, expansion, decay, failed move, re-activation)? This is a measurement and state-classification problem. A smoother may help describe a series, but it does not by itself define or validate the state.
2. **Forecasting a measurable series:** What value or distribution of a specified variable is expected at a fixed future horizon? This is where statistical forecasting baselines such as SES, Holt, damped Holt, Holt-Winters and ETS may be relevant.
3. **Event probability / event timing:** What is the probability that a pre-defined event occurs within a future horizon, and when? This is a classification, survival/hazard, or event-time problem. Standard univariate ETS is not automatically an appropriate event-probability model.
4. **Mechanism / causal explanation:** Why did a move occur, and what role did flow, liquidity, attention, news or positioning play? Univariate smoothing does not identify a mechanism or causal effect.

A variable can be useful for one job and unsuitable for another. Descriptive smoothing must not be presented as event prediction; predictive association must not be presented as causal explanation.

## 3. Candidate target-series families

| Target family | Possible operational form (not frozen) | Main interpretive risk | Exponential-smoothing fit: conceptual only |
|---|---|---|---|
| Price level | Venue/quote-specific close; possibly log-price | Non-stationary level, splits/listing changes, scale differences; level forecast can look accurate while return forecast is poor | SES/Holt/ETS can be benchmarked as level-series methods, but naive/random-walk references are essential. Holt trend risks indefinite extrapolation; damped trend is a candidate comparator, not a presumed fix. |
| Return | UTC close-to-close simple or log return at a fixed interval | Signed values, zeros, heavy tails, volatility clustering; multiplicative-error ETS is not suitable for values that can be zero/negative | Additive-error candidates only if a well-defined forecasting question exists. SES may estimate a local mean, but a zero/naive or historical-mean benchmark must be included. Do not infer event probability from a return point forecast. |
| Absolute return / realized volatility | Absolute return or explicitly defined realized-volatility estimator over a fixed window | These are not interchangeable; nonnegative, skewed and clustered; aggregation/frequency changes meaning | Positive-valued smoothing candidates may be explored later, with scale-aware benchmarks and distribution/interval evaluation. ETS intervals may be poorly calibrated under clustering and regime shifts. |
| Volume / normalized volume | Base or quote volume by venue; or ratio to a past-only reference window | Venue/quote/currency methodology, wash activity, heavy tails, zero-volume periods, revisions; volume is not demand or unique participation | Smoothing may provide a univariate expected-volume baseline. Raw and normalized volume must remain separate targets. The normalization reference must be point-in-time and past-only. |
| Trade count / signed flow / OFI | Counts or signed/aggressor-flow proxies at defined venue and interval | Proxy semantics, classification errors, feed coverage; trade count is not participant count and flow is not beneficial ownership | Standard ETS is at most a univariate benchmark for aggregated series. Discrete/count or signed-flow distributions may need other model families. |
| Liquidity / depth / impact proxy | Spread, displayed depth, executable depth, replenishment, price-impact proxy | Snapshot versus executable liquidity; depth can disappear; proxy substitution and sampling bias | Smoothing can describe a single stable metric, but cannot establish executable liquidity or impact mechanism. Definitions and sampling must precede model choice. |
| Binary event / state label | Pre-registered event occurrence or state transition within horizon | Label leakage, hindsight state assignment, base-rate imbalance, overlapping events | Standard ETS is not the default model for a binary event target. Use classification/event-time frameworks later; compare to base-rate and simple hazard baselines. |
| Cross-sectional breadth / market context | Fraction of eligible assets meeting a defined condition; BTC or market benchmark series | Universe survivorship, changing listings, dependence, aggregation choices | Univariate smoothing can benchmark an aggregate series, but cannot represent cross-asset dependence or explain asset-specific moves. |

## 4. Candidate method suitability by target

### 4.1 SES (simple exponential smoothing)
- Conceptual role: local level baseline when a series has no clear trend or seasonality.
- Plausible target candidates: price-level baseline; local mean of returns; selected nonnegative aggregate metrics.
- Limit: multi-step point forecast is flat; it does not model a trend, volatility clustering, event hazard, or market mechanism.
- Required comparators: naïve/random-walk for levels; zero and historical mean for returns; past-only mean/median or scale-matched reference for activity metrics.

### 4.2 Holt linear trend
- Conceptual role: level plus linear trend.
- Plausible role: challenger baseline for level-like or slowly changing aggregate series.
- Main risk: projects trend forward; short-lived crypto acceleration can make extrapolation unstable.
- It must not be accepted solely because it tracks an in-sample rise.

### 4.3 Damped-trend Holt
- Conceptual role: trend contribution decays over the forecast horizon.
- Plausible role: direct comparator to undamped Holt when extrapolation risk matters.
- Hypothesis only: damping may reduce overextension in some regimes. No project evidence currently supports this as a general crypto advantage.

### 4.4 Holt-Winters / seasonal ETS
- Conceptual role: level, trend and seasonal component.
- Candidate only if the sampling frequency and season length are defined and a repeatable seasonal pattern is supported out of sample.
- Do not assume a seven-day pattern merely because data are daily. UTC calendar effects, venue schedules, asset lifecycle and regime changes can confound apparent seasonality.
- Additive versus multiplicative seasonality requires scale-consistent interpretation; multiplicative structures require strictly positive values.

### 4.5 ETS state-space family
- Conceptual role: explicit error, trend and seasonal components with a probabilistic state-space representation.
- Useful distinction: point forecasts may align with a smoothing method while forecast distributions and intervals differ.
- AIC/AICc/BIC can support within-training model selection; they do not replace a chronological outer evaluation.
- Multiplicative error forms require positive observations and are not suitable for signed returns that can be zero or negative.
- Prediction intervals require empirical coverage checks, especially under heavy tails, volatility clustering and structural breaks.

## 5. Candidate baseline ladder — not a frozen protocol

For every later forecasting task, the comparison set should be target-specific and fixed before examining the final test window:

1. **Persistence / naïve:** last observed value for levels or other appropriate state variables.
2. **Zero / unconditional reference:** especially for signed returns where zero is a meaningful benchmark.
3. **Historical mean or drift:** estimated only from the training window and appropriate to the target.
4. **Simple past-only rolling reference:** for activity/volatility/volume metrics, with window and update rule specified ex ante.
5. **SES:** local-level smoothing candidate.
6. **Holt and damped Holt:** trend challengers, evaluated side by side.
7. **Seasonal naïve and seasonal ETS/Holt-Winters:** only after seasonality is operationally justified.
8. **Non-ETS family:** later candidates for conditional volatility, event probability, count/flow or cross-sectional dependence tasks.

This ladder is not a command to fit all models. Each target needs a reasoned shortlist; simple baselines must not be omitted to make a complex method appear useful.

## 6. Target contract required before any model run

A future task specification must freeze, at minimum:

- asset universe and point-in-time eligibility rules;
- venue, market type and quote currency;
- exact source field and units (including volume denomination);
- sampling frequency, timezone and bar construction;
- target transformation (simple/log return, absolute return, realized volatility, raw/normalized volume, etc.);
- forecast issue time, information cutoff and feature-availability rule;
- forecast horizon(s), target aggregation and overlapping-window policy;
- missing data, zero values, delistings and market interruptions;
- training/validation/test chronology and rolling-origin design;
- target-appropriate loss, distribution score and interval-coverage metrics;
- baseline set and model-selection boundary;
- asset/regime/horizon stratification and negative/control cases;
- rights, retention, provenance and quality gates;
- independent review plan and falsification criteria.

The same label “daily” is insufficient unless the bar boundary, venue, quote and cutoff are fixed.

## 7. Link to the existing market lifecycle and feature ontology

The existing lifecycle vocabulary (quiet/compression, activation, expansion, decay, failed move, re-activation) is a descriptive/state layer. Candidate observed families include return/price structure, volatility, volume, trade count, aggressor flow, signed notional, OFI, spread, displayed/executable depth, replenishment, price-impact proxies, breadth, attention and event metadata.

These families must retain their measurement distinctions:
- volume is not demand;
- trade count is not participant count;
- displayed depth is not guaranteed executable liquidity;
- attention is not executed participation;
- a price-impact proxy is not a causal impact estimate;
- a future-defined lifecycle label cannot be used as a contemporaneous feature.

For any candidate feature, record event time, publication time (if relevant), ingestion/availability time, revision status, venue, units and calculation window. A feature must be reproducible using only information available at the forecast cutoff.

## 8. Research hypotheses to retain — all open

- **TSM-H1:** The ranking of smoothing methods depends materially on target-series family, horizon, asset and regime.
- **TSM-H2:** Damped trend may be less prone than undamped Holt to over-extrapolation in some short-lived momentum regimes.
- **TSM-H3:** A level forecast can be misleading as a proxy for future return or event probability.
- **TSM-H4:** Normalized activity metrics may be more comparable than raw volume only when their venue-specific denominator is point-in-time and stable.
- **TSM-H5:** Apparent calendar seasonality may fail to persist across assets, venues and regimes.
- **TSM-H6:** Standard ETS may be a weak fit for binary event, signed-flow, count or cross-sectional dependence targets compared with target-specific alternatives.
- **TSM-H7:** Interval calibration may degrade in heavy-tailed, volatility-clustered and regime-changing crypto series.

All TSM-H1–H7 are **OPEN / NOT TESTED**. They are questions for future evidence, not findings.

## 9. Decision gates and next research order

1. **Ontology gate:** settle what each state, feature and proxy means; retain unresolved definitions explicitly.
2. **Target gate:** choose a research question and target family before choosing a model.
3. **Source/rights gate:** establish source, endpoint, permitted purpose, retention and reproducibility for each field.
4. **Quality gate:** verify timestamps, UTC bar boundaries, gaps, duplicates, OHLC constraints, volume semantics and provenance.
5. **Cutoff gate:** demonstrate point-in-time feature availability and prevent future information leakage.
6. **Evaluation gate:** pre-register horizon, baselines, chronological splits, metrics, controls, multiple-testing treatment and falsification.
7. **Independent review gate:** require genuinely separate adversarial review before any PASS.
8. **Empirical authorization:** only after the above gates are documented and the project doctrine is approved.

Recommended reading/research sequence: finish the target/feature ontology and source-rights crosswalk; then review FPP3 Chapter 9 (ARIMA) as a distinct candidate family; then compare ETS and ARIMA conceptually against target-specific alternatives. No empirical work should be pulled forward merely because a model chapter has been read.

## 10. Evidence status and project boundaries

- **Source-derived:** Chapter 8 smoothing components, SES/Holt/damped trend/Holt-Winters taxonomy, ETS state-space framing, estimation/model selection and forecast intervals, as captured in Review 013.
- **Project-derived:** operational lifecycle and proxy distinctions in the existing concept note.
- **Design inference:** target suitability map, baseline ladder and decision gates in this document.
- **Unknown:** best target, model family, horizon, calibration, regime stability and predictive value.
- **Not performed:** data acquisition, OHLCV calculation, model fitting, forecast, cross-validation, event study, backtest, threshold optimization or strategy test.
- **Execution status:** conceptual design only; no agent runtime execution is claimed.
- **OKX boundary:** OKX CryptoScalp Pro remains separate and untouched.

## 11. Source records

- FPP3 Chapter 8 targeted review: `research/book_archives/FULLTEXT_REVIEW_013_HYNDMAN_ATHANASOPOULOS_2021_CH8_EXPONENTIAL_SMOOTHING.md`
- Chapters 5–7 evaluation framework: `research/synthesis/FPP3_CH5-7_INTEGRATED_FORECAST_EVALUATION_FRAMEWORK_v0.1.md`
- Operational lifecycle and marginal-impact concepts: `research/synthesis/OPERATIONAL_CONCEPTS_LIFECYCLE_AND_MARGINAL_IMPACT_v0.1.md`
- Historical market-mechanism comparison: `research/synthesis/SELDEN_STRAKER_WITHERS_GIBSON_HENDERSON_DEEP_COMPARISON_v0.1.md`
- Agent context: `research/agents/AGENT_KNOWLEDGE_PACKET_004_FPP3_CH5-8_FORECASTING_METHOD_v0.1.md`
