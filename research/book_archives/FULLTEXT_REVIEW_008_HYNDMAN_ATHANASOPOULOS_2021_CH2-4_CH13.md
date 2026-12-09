# Source Review 008 — Hyndman & Athanasopoulos (2021), FPP 3e: time-series exploration and practical issues

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition, OTexts. https://otexts.com/fpp3/  
**Review date:** 2026-12-10  
**Scope:** Targeted review of Chapters 2–4 and Chapter 13 from the current online edition. Not a full-book review.  
**Edition note:** The online edition is continuously updated; the site currently reports a 2026 update. Cite the 2021 third edition and record the access/review date separately.

## 1. Chapter 2 — Time series graphics
The chapter opens with a practical rule: plot the data first. Graphs help reveal patterns, unusual observations, changes over time and relationships between variables; observed features should inform the forecasting method. This supports exploratory analysis before model selection, not chart-pattern trading rules.

**Momentum Radar translation:** plot price returns, activity/volume, trade counts and market-relative series on aligned UTC axes. Inspect missing intervals, abrupt jumps and regime changes before feature engineering. Visual inspection is diagnostic and must not replace formal tests.

## 2. Chapter 3 — Time series decomposition
The book describes decomposing a series into trend-cycle, seasonal and remainder components. Daily-or-higher-frequency series may contain multiple seasonal components. Transformations/adjustments may be useful before decomposition; decomposition can aid understanding and sometimes forecast accuracy.

**Momentum Radar translation:** investigate intraday time-of-day and day-of-week patterns, but do not assume equity/business seasonality carries to crypto unchanged. Multiple periodicities may coexist. A decomposition is descriptive and does not prove a causal market mechanism or a predictive signal.

## 3. Chapter 4 — Time series features
Features are numerical summaries computed from time series. The book presents feature extraction as a way to compare and explore properties across many series; autocorrelation and transformation parameters are examples.

**Momentum Radar translation:** define feature calculations precisely, then compare distributions across assets, time periods, event windows and matched controls. Candidate features may include autocorrelation, volatility, trend strength, seasonal strength, skewness, kurtosis and other robust summaries. The book's feature set is not itself a validated crypto feature set. Avoid feature mining without multiplicity control and chronological validation.

## 4. Chapter 13 — Some practical forecasting issues
Relevant material reviewed:
- Daily and sub-daily data can contain multiple seasonal patterns, requiring methods that can handle complex seasonality.
- Count series are discrete; continuous-valued methods may be unsuitable when counts are small.
- Transformations can constrain forecasts to positive values or specified intervals.
- Forecast combinations can improve accuracy; simple averages can be hard to beat, but this must be tested in the target context.
- Aggregated forecast uncertainty depends on correlations among forecast errors; simulation is one approach.
- Outliers should not be removed automatically: they may be errors or meaningful events.
- Missingness can be informative and may induce bias; its cause matters.
- One-step and multi-step test errors have different forecast horizons and variances; they should not be pooled without care.

**Momentum Radar translation:**
- Intraday crypto data may have multiple seasonalities (hour-of-day, weekday, funding/session effects where applicable); verify them empirically.
- Trade counts are non-negative integers; whether count-specific modelling matters depends on count scale and sparsity.
- Extreme returns/volume bursts may be the event of interest, not bad data. First classify data error vs genuine market jump.
- A missing candle may indicate feed failure, exchange halt, listing/delisting, illiquidity or a true zero-trade interval; never silently interpolate before identifying cause.
- Compare fixed-horizon outcomes separately (e.g. 5m, 15m, 1h, 6h, 24h) rather than mixing horizons.
- Forecast combination is a candidate experiment only, not a default model choice.

## 5. Doctrine candidates — not yet binding
- **D-CAND-01:** Explore and visualise time series before selecting models/features.
- **D-CAND-02:** Distinguish trend-cycle, seasonality and remainder; allow multiple seasonalities only when supported by data.
- **D-CAND-03:** Treat features as measurable summaries, not signals until out-of-sample value is demonstrated.
- **D-CAND-04:** Never delete or smooth extreme observations until data error versus genuine market event is classified.
- **D-CAND-05:** Investigate the cause and pattern of missingness before imputation or exclusion.
- **D-CAND-06:** Evaluate each forecast horizon separately or explicitly model horizon effects.
- **D-CAND-07:** Test forecast combinations against individual and simple baseline models; do not presume an ensemble helps.

## 6. Evidence boundaries
- Source-supported methodological guidance is summarised above.
- Application to crypto is interpretation/hypothesis, not a result reported by the authors.
- No Momentum Radar OHLCV dataset was analysed for this review.
- No feature, seasonal pattern, threshold, or ensemble has been empirically validated here.
- This is a targeted review, not a full-book review or systematic literature review.

## 7. Next work
1. Add doctrine candidates to the doctrine notebook with status labels and falsification tests.
2. Extend the validation backlog with D-CAND and FPP-related empirical tests.
3. When source permissions and raw data are verified, inspect data quality and seasonal structure before running predictive models.
