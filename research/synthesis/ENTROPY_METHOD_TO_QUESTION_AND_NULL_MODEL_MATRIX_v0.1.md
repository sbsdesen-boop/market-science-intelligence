# Entropy Methods → Research Questions → Null Models
**Version:** v0.1  
**Date:** 2026-12-10  
**Status:** Research-design synthesis; no OHLCV calculation, market test, or signal validation performed.

## 1. Why this document exists
The repository already contains an entropy estimator survey in `ENTROPY_ESTIMATION_DEPENDENCE_UNCERTAINTY_AND_NULL_MODELS_v0.1.md`. This document does **not** repeat estimator definitions. It adds the missing decision layer: which estimand can address which open Momentum Radar question, what data representation is needed, what a defensible null must preserve or destroy, and what a result cannot establish.

The open-question register remains Q-001–Q-019. In particular, entropy work is relevant to Q-001 (trend strength), Q-002 (persistence), Q-003 (spectral organization), Q-005 (cycles), Q-008 (pre-move vs post-move structure), Q-011 (feature redundancy), Q-013 (movement sequence), and Q-017 (speculative phases). It does not independently answer Q-004 (event attribution), Q-016 (organic participation), or Q-019 (provider intent/funding).

## 2. Estimand-to-question decision matrix

| Candidate quantity | Question it can help describe | Minimum representation | Plausible estimator family | Main confound / failure mode | What it cannot establish |
|---|---|---|---|---|---|
| Marginal Shannon entropy H(X) | Q-003, Q-008, Q-011: concentration/dispersion of a defined symbolic state or return distribution | Explicitly defined return/activity symbols or bins; report bin edges and window | Plug-in baseline; Miller–Madow sensitivity; Bayesian smoothing sensitivity | Binning changes the answer; marginal entropy discards temporal order; sparse states | Direction, temporal order, cause, future move |
| Block entropy H(X_t,…,X_{t+k}) | Q-002, Q-008, Q-013: how multi-step pattern diversity changes with block length | Symbol sequence, block length k, overlap policy, sample count | Plug-in with bias sensitivity; CTW / sequence model as comparator | State-space grows exponentially; overlapping blocks are dependent; short samples | A stable phase sequence or predictive edge by itself |
| Entropy rate h(X) | Q-002, Q-008, Q-013, Q-017: uncertainty per step after conditioning on past | Ordered symbolic sequence; explicit memory/context depth | Markov estimates; CTW; Lempel–Ziv as complementary sequence estimator | Model order, nonstationarity, convergence, symbolization | Causal mechanism or universal market phase |
| Conditional entropy H(Y|X) | Q-001, Q-008, Q-011: residual uncertainty in a predeclared future target given past-known features | Target Y and feature X with strict as-of cutoff; horizon fixed before analysis | Discrete plug-in/bias checks; parametric or nonparametric conditional models | Conditioning can overfit; feature leakage; apparent reduction from selection | Useful prediction unless tested out of sample against baseline |
| Mutual information I(X;Y) | Q-001, Q-003, Q-011: dependence between a feature and a future target, without assuming linearity | X observed by time t; Y strictly after t; fixed horizon and sampling | Plug-in for low-dimensional discretized baseline; KSG/kNN where sample/dimension permit | Finite-sample positive bias, dimension, k/metric, repeated searches | Direction, causality, incremental predictive value after controls |
| Conditional MI I(X;Y|Z) | Q-007, Q-009, Q-011: whether X contains information about Y conditional on specified context Z (e.g. BTC regime/liquidity stratum) | X, Y, Z with timing and conditioning set frozen; sufficient support in strata | KSG/conditional estimators; carefully specified discrete baseline | Curse of dimensionality, poor overlap, collider/overconditioning, estimated Z | Causal effect; safe adjustment without causal graph |
| Transfer entropy T_{X→Y} | Q-013, Q-015, Q-016: directional predictive dependence from X's past to Y beyond Y's own past | Synchronized X/Y histories, lag set, sampling/latency audit | Discrete conditional MI; kNN TE; model-based conditional likelihood | Common drivers, lag selection, nonstationarity, synchronization errors | Structural causality or participant intent |
| Permutation / ordinal entropy | Q-002, Q-003, Q-008: regularity of local ordinal patterns | Return/price increments, embedding dimension m, delay τ, tie policy | Bandt–Pompe ordinal pattern frequencies | Amplitude discarded; ties, jumps, embedding/window sensitivity | Magnitude of pressure, volume quality, direction |
| Spectral entropy | Q-003, Q-005: concentration of power across a specified frequency band | Detrended/defined series, window, spectral estimator, frequency range | Periodogram/Welch-based normalized spectral entropy | Leakage, window choice, nonstationarity, trend, multiple peaks | Genuine cycle, future timing, causal oscillator |

**Rule:** Never report a generic “entropy score.” Name the estimand, series, transformation, time window, estimator, parameters, and null.

## 3. Null-model selection: match the null to the question

| Null / surrogate | Structure it approximately preserves | Structure it disrupts | Appropriate question | Important caveat |
|---|---|---|---|---|
| IID shuffle of observations | Empirical marginal distribution | All temporal ordering and serial dependence | Is observed ordering stronger than random ordering under exchangeability? | Usually an intentionally strong null; invalid as a neutral time-series bootstrap when dependence exists |
| Circular shift between series | Each series' internal sequence (except boundary treatment) | Their alignment / contemporaneous cross-dependence | Is X–Y alignment informative beyond each series' own autocorrelation? | Assumes relative shift is meaningful; trends/regimes can create misleading alignment |
| Moving-block permutation / block shuffle | Local within-block patterns and some short-range dependence | Ordering between blocks and longer memory | Does dependence extend beyond local blocks? | Block length controls the question; test multiple defensible lengths |
| Moving-block / stationary bootstrap | Local serial dependence in resampled blocks | Global chronology; may disrupt regime transitions | Sampling uncertainty for a statistic under approximate local stationarity | Not a universal fix for structural breaks; block length and boundary method matter |
| Fourier phase randomization | Approximate power spectrum / linear autocorrelation for suitable stationary series | Original phase relations and many nonlinear temporal structures | Is nonlinear organization beyond the linear spectrum present? | Marginal distribution may change; use IAAFT or other constrained surrogates if marginal preservation is required |
| IAAFT surrogate | Approximate marginal distribution and power spectrum | Higher-order phase organization | Is structure beyond marginal distribution + linear spectrum needed? | Iterative approximation, convergence and finite-sample artifacts must be checked |
| Regime-stratified shuffle/resampling | Chosen regime membership or local regime composition | Ordering within/between observations according to design | Is apparent information merely regime mixture? | Regime labels are estimated; uncertainty in segmentation must be acknowledged |
| Time-reversal surrogate | Selected marginal/spectral features | Directional time asymmetry | Is a statistic sensitive to temporal directionality? | Not a general null for predictive or causal direction |

No surrogate is “the correct null” in general. Each encodes a different counterfactual. Report the null hypothesis in plain language and list what the surrogate preserves and destroys.

## 4. Minimum staged analysis protocol (design only)

### Stage A — Freeze the question
- Choose one primary open question and one estimand; avoid fishing across all nine measures.
- Define the observable series and its economic interpretation separately.
- Set horizon(s) in advance: 5m, 15m, 1h, 6h, 24h are distinct targets, not interchangeable.
- Specify feature availability cutoff t and target interval strictly after t.

### Stage B — Establish a descriptive baseline
- Plot and summarize the raw series, missingness, duplicates, gaps, venue/quote identity and transformations.
- Use at least one transparent estimator and one method with materially different assumptions only when sample size supports it.
- Show parameter/window sensitivity rather than selecting the most attractive result.

### Stage C — Challenge the result
- Compare with at least two question-appropriate nulls, not a grab-bag of every surrogate.
- Quantify uncertainty with a dependence-aware procedure; do not substitute a single N_eff formula for estimator-specific uncertainty.
- Repeat across plausible windows, symbolizations, regimes and venues.
- Record negative, unstable and null-like findings.

### Stage D — Separate claim levels
1. **Description:** the statistic differs across observed windows.
2. **Association:** it is associated with a future target in the sampled data.
3. **Prediction:** it adds stable out-of-sample information beyond simple baselines.
4. **Economic value:** it survives realistic costs, slippage, capacity and execution assumptions.
5. **Causal mechanism:** requires a separate identification strategy and independent evidence.

Passing one level does not imply passing the next.

## 5. Specific safeguards for Momentum Radar
- Daily event label (UTC close-to-close ≥20%) remains a separate historical case class. It is not the only target and not a required trigger threshold.
- Do not use an event-day or post-event value to claim pre-event information. Freeze all features at the actual decision timestamp.
- BTC/common-market regime, asset liquidity, venue, quote currency, listing age and volatility can be confounders or effect modifiers; decide their role before conditioning.
- Do not infer wash trading, organic participation, intermediary support, funding stress, or provider intent from OHLCV or entropy alone.
- Entropy features must not be mapped to S0–S8 lifecycle labels until independent definitions and evidence justify the mapping.
- Multiple estimands × windows × symbols × horizons create a large search space. Maintain a complete search ledger and control multiplicity; do not report only the winning configuration.
- Phase 0.3 remains closed. This design note authorizes no new data acquisition, retention, or empirical OHLCV test.
- OKX CryptoScalp Pro remains separate and untouched.

## 6. Open decisions — deliberately not resolved here
1. Which one primary question should receive the first entropy-focused conceptual deep dive: Q-002 persistence, Q-003 spectral organization, or Q-013 sequence structure?
2. Which series are legitimately observable in the first permitted cohort: returns only, or returns plus volume/trade count/taker-buy fields?
3. Which null pair best represents each chosen question after the exact series and estimand are fixed?
4. What minimum sample and stability criteria are appropriate for each estimator? This cannot be settled by one universal row-count threshold.
5. Which entropy measures are genuinely complementary to FPP3 feature families rather than redundant transformations?

These decisions should be made after source/rights and cohort manifests are checked, not by selecting whichever metric gives the clearest chart.

## 7. Evidence status
- **Repository-confirmed:** the estimator survey, Q-001–Q-019 register, Withers review 005 and Henderson review 006 were read from the current default branch before preparing this synthesis.
- **Methodological synthesis:** the mappings and null-model comparisons above are design guidance derived from the existing method register; they are not empirical findings about crypto markets.
- **Hypotheses:** entropy-family statistics may provide complementary descriptions of persistence, organization, temporal dependence or conditional information.
- **Not established:** any early-warning threshold, predictive edge, causal direction, market phase detector, or net trading value.
- **Not performed:** no OHLCV calculation, no historical event test, no parameter optimization, no backtest.

## 8. Next handoff
First inspect the current source/rights and permitted-cohort manifest. Then choose one of Q-002/Q-003/Q-013 for a source-led conceptual packet. Do not start a market test until the user-approved archive-first doctrine stage is complete and the relevant data permissions and manifests are explicitly verified.
