# Momentum Radar — FPP3 Chapter 4 Feature Families: Cross-Source Synthesis
**Version:** v0.1  
**Date:** 2026-12-10  
**Status:** Archive synthesis / conceptual research note. No crypto feature test or signal claim.

## 1. Purpose and source boundary
This note deepens the existing FPP3 Chapter 4 review by connecting its feature families to the historical market, finance, psychology and supply-demand sources already reviewed. It is a synthesis of the existing review records and the official online FPP3 Chapter 4 text, not a claim that every original historical source has now been reread line by line.

Primary method source: Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed. (2021), Chapter 4, especially §§4.1–4.4. The online edition may be updated; access/review date is 2026-12-10. Existing review record: `FULLTEXT_REVIEW_009_HYNDMAN_ATHANASOPOULOS_2021_CH4_DEEPER.md`.

Historical comparison records: Kahn (1917), Selden (1912), Straker (1904/1920), Gibson (1907), Withers (1916), Henderson (1922), as represented in review records 001–006 and the comparative registers. Scope limitations in those records remain in force: Withers is a first-pass survey; Henderson is a structured partial survey; the historical comparisons are not modern empirical validation.

## 2. What FPP3 Chapter 4 actually contributes
FPP3 treats a feature as a numerical summary computed from a time series. Its chapter groups include:
- **Simple statistics:** minimum, quartiles, median, maximum and other summaries.
- **ACF/PACF family:** autocorrelation patterns in levels and transformed/differenced series; aggregate summaries such as squared autocorrelation sums.
- **STL family:** trend and seasonal strength, seasonal peak/trough timing, remainder spikiness, trend linearity/curvature, and autocorrelation in the remainder.
- **Other statistical features:** Hurst coefficient, spectral entropy, white-noise diagnostics, unit-root/stationarity tests, stability/lumpiness, level/variance/distribution shifts, median crossings, flat spots, ARCH-LM and Box-Cox transformation parameter.
- **Cross-series exploration:** feature relationships, dimension reduction and identifying unusual series.

The book's examples concern time-series exploration and characterization. A feature profile can tell us that a series is unusual or has particular structure; that does not mean it is a precursor to a future price move.

## 3. Cross-source connections — where the ideas meet

### 3.1 The observed series is a partial description of a hidden process
- **FPP3:** features summarize observed numerical series; they do not reveal the economic mechanism by themselves.
- **Selden / Henderson:** visible price, volume or averages can conceal marginal demand, absorption, and the identity or strength of the marginal participant.
- **Withers / Straker:** quoted activity and apparent liquidity may depend on intermediaries, credit, confidence, settlement and institutional arrangements.
- **Momentum Radar implication:** a statistical feature of candles must not be renamed as a latent economic fact. For example, price progress per quote-volume is a measurable proxy, not a direct measurement of marginal demand or market impact.

### 3.2 Structure, persistence and cycles are different claims
- **FPP3:** ACF, Hurst, spectral entropy and STL features describe dependence, structure, trend/seasonality or complexity under particular transformations and windows.
- **Gibson:** historical cycle narratives describe recurring speculative phases and group behavior.
- **Kahn / Selden:** crowd attention, expectation and imitation may synchronize behavior, but psychological narrative alone does not establish a stable statistical period.
- **Tension:** an observed periodic pattern may arise from calendar effects, market microstructure, regime mixtures, or chance. A cycle narrative and a statistically stable periodic component are not interchangeable.
- **Implication:** never infer a deterministic crypto cycle from a high autocorrelation, Hurst estimate or spectral feature. First identify the exact input series, lag scale, window and regime.

### 3.3 Change detection is not the same as early detection
- **FPP3:** level, variance and distribution-shift features can characterize changes; their location and magnitude depend on the method and window.
- **Gibson / Straker / Withers:** stress, credit/liquidity conditions and speculative phases may change the environment in which price movements occur.
- **Implication:** a detected change may be a consequence of a move already underway, a broad market shock, or a data-quality break. Retrospective identification is not proof that the change was observable early enough to be useful.

### 3.4 Noise, stability and apparent regularity
- **FPP3:** entropy, remainder behavior, ACF and variance-stability features characterize different aspects of series structure.
- **Selden / Kahn:** attention and public narratives can amplify activity, but the same visible excitement may coexist with weak underlying support or unstable participation.
- **Implication:** “more structured” does not automatically mean “more bullish”; “less noisy” does not automatically mean “more predictable”; and a volatility/variance change is direction-neutral unless direction is separately defined.

## 4. Important distinctions that must not be collapsed
1. **Persistence vs direction:** positive dependence can describe continuation in returns, volatility, volume or absolute returns; these are different objects.
2. **Trend strength vs future return:** STL trend strength describes the decomposition of a past window, not the sign or size of the next return.
3. **Seasonality vs event precursor:** a recurring hour/day pattern can explain baseline activity without predicting an exceptional movement.
4. **Entropy vs profitability:** spectral entropy is a structural summary, not an estimate of fees-adjusted opportunity.
5. **Change point vs causal catalyst:** a statistical shift does not identify the news, actor or mechanism that caused it.
6. **Unusual asset vs actionable asset:** cross-sectional outlier status is a research lead, not a buy/sell conclusion.
7. **Diagnostic significance vs practical importance:** a statistically detectable autocorrelation or shift may be economically negligible, unstable or too late.

## 5. Unresolved questions for the eventual doctrine
- Which observed series deserve separate treatment: log price, returns, absolute returns, squared returns, base volume, quote volume, trade count, taker-buy volume, spread/depth and cross-asset breadth?
- Which features are meaningful at each time scale, and how should window length relate to the lifecycle phase being described?
- How should intraday periodicity be separated from genuine asset-specific activity changes?
- When do venue, listing age, liquidity, quote currency and market regime alter the meaning of a feature?
- Can a feature be interpreted consistently across assets with very different liquidity and history lengths?
- How do we distinguish a genuine market transition from an exchange/feed anomaly or a one-off news shock?
- Which historical economic concepts are actually observable in available market data, and which must remain unmeasured latent explanations?

These are research questions, not a request to start testing them immediately.

## 6. Current working synthesis
The strongest methodological lesson is not “use Hurst/entropy/ACF/STL.” It is: **describe the series from several non-equivalent angles, preserve the meaning and limitations of each measurement, and do not confuse a description of the past with an explanation or prediction of the future.**

The historical sources contribute economic and behavioral questions about marginal participation, liquidity, confidence, crowd behavior and regime. FPP3 contributes a disciplined vocabulary for describing time-series structure. Neither source family alone supplies a complete market-movement doctrine. The eventual doctrine must connect observable data to carefully bounded interpretations without pretending that a proxy directly measures an unobserved mechanism.

## 7. Evidence status
- **Source-derived:** definitions and feature families described in FPP3 Chapter 4.
- **Historical-source-derived:** conceptual claims as recorded in review records 001–006, with their stated scope limitations.
- **Our synthesis:** the cross-source connections, distinctions and open questions in this document.
- **Not established:** any crypto-specific precursor, threshold, score, predictive edge, or trading rule.
- **Not performed:** OHLCV feature computation, backtest, or empirical validation in this work item.

## 8. Next reading direction
Continue with the wider archive before turning these concepts into a test program. The next useful pass is to revisit the historical authors' treatment of crowd behavior, marginal participation, liquidity and speculative phases against the FPP3 feature vocabulary, then proceed through the remaining relevant FPP3 material. Keep a source-by-source ledger of what has actually been read, what remains partial, and where two authors use similar words for different mechanisms.
