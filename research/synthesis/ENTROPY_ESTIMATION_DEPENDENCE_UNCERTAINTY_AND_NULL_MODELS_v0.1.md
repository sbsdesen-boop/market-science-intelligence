# Entropy Estimation Under Dependence: Methods, Uncertainty, and Failure Modes
Version: v0.1
Date: 2026-12-10
Status: literature synthesis / methodology candidate register; no crypto-market empirical test performed.

## 1. Purpose and scope
This note extends the entropy-estimation literature comparison. It focuses on finite samples, serial dependence, estimator choice, uncertainty quantification, and the risk of mistaking estimator behavior for market structure. It does not establish a trading signal, threshold, predictive edge, or causal mechanism.

## 2. Estimator families and what they actually estimate

| Family | Basic idea | Useful properties | Main cautions for time series |
|---|---|---|---|
| Plug-in / empirical frequencies | Estimate symbol probabilities from observed counts, then compute Shannon entropy | Transparent, easy to audit, useful baseline | Sparse states, finite-sample bias, binning/symbolization dependence; marginal entropy ignores order unless blocks/embeddings are counted |
| Miller–Madow / jackknife corrections | Adjust plug-in bias under specified sampling assumptions | Useful finite-sample sensitivity checks | Corrections do not magically remove serial dependence, nonstationarity, or poor state definitions |
| Bayesian smoothing | Put a prior on probabilities or sequence models | Stabilizes sparse counts; prior assumptions are explicit | Prior and state-space choices matter; posterior uncertainty is not a substitute for model checking |
| Parametric / Markov | Fit a probability model and derive entropy or entropy rate | Can exploit structure and improve efficiency when model is adequate | Misspecification and unmodeled regime changes can dominate; Markov order selection matters |
| k-nearest-neighbor | Infer local density from neighbor distances; commonly used for continuous entropy/MI | Adaptive resolution; avoids fixed histogram bins | Dimension, metric, k, ties, sample size and dependence matter; IID derivations cannot be transferred without checking |
| Kernel / Gaussian / linear | Estimate density or dependence through smoothing or a parametric covariance structure | Interpretable baselines; computationally convenient | Bandwidth/model assumptions; nonlinear dependencies may be missed; trends and heteroskedasticity can distort results |
| Context-tree weighting (CTW), Lempel–Ziv and compression | Estimate sequence probability or code length from past contexts/repeated substrings | Naturally sequence-aware; can target entropy rate | Symbolization and memory depth matter; convergence can be slow; theoretical guarantees depend on process assumptions |
| Permutation / ordinal entropy | Count ordinal patterns in embedded vectors | Scale/range independent; captures ordering structure | Discards amplitude magnitude; embedding dimension/delay and ties matter; finite records may not contain all patterns |

## 3. Dependence changes the information content of the sample
A time series with N rows is not generally equivalent to N independent observations. Positive serial dependence can make uncertainty much larger than an IID calculation suggests. Effective sample size is one diagnostic way to express the independent-sample equivalent for a particular estimator/statistic; it is not a universal replacement for N and depends on the autocorrelation structure and target quantity.

For a weakly stationary scalar series, a common long-run approximation is:
N_eff = N / (1 + 2 * sum_{k>=1} rho_k)
where rho_k is lag-k autocorrelation. In practice the infinite sum must be estimated/truncated, and this expression is not a universal correction for every nonlinear entropy or MI estimator. Report the target statistic, dependence diagnostic, truncation/estimation rule, and uncertainty method.

## 4. Resampling and null-model discipline
- IID bootstrap/shuffle destroys serial ordering. It may be a useful null for a specific independence question, but is not a neutral uncertainty method for dependent observations.
- Moving-block and stationary bootstrap resample blocks to retain some local dependence. Block length is consequential: too short breaks dependence; too long leaves too few effective blocks and may understate variability.
- Block-length choice must be reported and sensitivity-tested. Data-driven selection exists, but no single length is correct for every statistic or regime.
- Surrogate methods answer different questions. A phase/spectral surrogate may preserve selected linear spectral properties while disrupting nonlinear phase structure; a block shuffle preserves local segments but disrupts longer ordering. The preserved and destroyed properties must be stated.
- Regime-conditioned resampling can reduce the mixing of unlike periods, but regime labels are themselves estimated and can introduce selection uncertainty.
- No null model is assumption-free. The null must correspond to the scientific question.

## 5. Permutation entropy-specific controls
Permutation entropy is based on ordinal pattern frequencies. It can be useful as a complementary view of ordering, not as a replacement for amplitude-aware returns, volatility, or flow measures. Required metadata: embedding dimension m, delay tau, record length N, tie-handling policy, normalization, missing-value policy, and sampling interval. Equal values can create spurious ordinal structure; repeated-price ticks and discretized data make this especially relevant. Report sensitivity across plausible m/tau and tie policies.

## 6. MI / CMI and high-dimensional risks
kNN estimators such as Kraskov–Stögbauer–Grassberger provide an important continuous-variable alternative to fixed-bin MI. But estimator performance still depends on sample size, dimension, metric, k, and sampling assumptions. Conditional MI adds conditioning dimensions and can become much harder to estimate reliably. A positive estimate is not proof of causal direction, useful prediction, or trading edge. Use shuffled/block/surrogate baselines appropriate to the question, out-of-sample checks, and correction or control for repeated feature/horizon searches.

## 7. Minimum reporting contract for any future empirical estimate
1. Exact estimand: marginal H, differential h, entropy rate, H(Y|X), MI, CMI, permutation entropy, or another named quantity.
2. Series and transformation: close-to-close return, absolute/squared return, volume, trade count, order-flow proxy, spread/depth, or cross-sectional breadth.
3. Venue, market type, symbol, quote currency, data source, interval, UTC bounds, and data-quality record.
4. Symbolization/binning or embedding/tie rules; estimator, parameters, software/version.
5. Sample count N and dependence diagnostics; effective sample size only with its definition and estimator-specific caveat.
6. Uncertainty procedure and null model, including exactly what structure each preserves/destroys.
7. Sensitivity to window length, estimator parameters, regime segmentation, and alternative representations.
8. Separate descriptive, predictive, and causal claims. No inference should silently cross these categories.

## 8. Research implications for Momentum Radar
- Keep entropy measures separate from S0–S8 state labels and from the F-001–F-024 feature catalogue until empirical evidence justifies a mapping.
- Compare at least one transparent symbolic plug-in baseline, one sequence-aware estimator (e.g. CTW/Lempel–Ziv), and one ordinal measure where appropriate; use kNN MI only when sample size/dimension support it.
- Evaluate each estimate against more than one null model, chosen for the question rather than convenience.
- Use rolling and regime-aware sensitivity checks; do not assume stationarity across the full 2016–2026 period.
- Preserve failed estimates, unstable parameter regions, and null-like results as research evidence.
- Phase 0.3 remains closed. Phase 1 cohort and rights gates are unchanged. No empirical OHLCV calculations have been run in this work.
- OKX CryptoScalp Pro remains separate and untouched.

## 9. Selected literature
- Kraskov, Stögbauer & Grassberger (2004), “Estimating mutual information,” Physical Review E 69, 066138. https://doi.org/10.1103/PhysRevE.69.066138
- “Estimating the Entropy of Binary Time Series: Methodology, Some Theory and a Simulation Study” (2008), Entropy 10(2), 71. https://doi.org/10.3390/entropy-e10020071
- Montalto et al. (2017), “Entropy measures, entropy estimators, and their performance in quantifying complex dynamics: Effects of artifacts, nonstationarity, and long-range correlations,” Physical Review E 95, 062114. https://pmc.ncbi.nlm.nih.gov/articles/PMC6117159/
- “Permutation entropy based time series analysis: Equalities in the input signal can lead to false conclusions” (2017), Physics Letters A 381, 1883–1892. https://doi.org/10.1016/j.physleta.2017.03.052
- “Embedded Dimension and Time Series Length. Practical Influence on Permutation Entropy and Its Applications” (2019). https://pmc.ncbi.nlm.nih.gov/articles/PMC7514869/
- Bühlmann & Künsch (1999), “Block length selection in the bootstrap for time series,” Computational Statistics & Data Analysis 31, 295–310. https://doi.org/10.1016/S0167-9473(99)00014-6
- Kreiss & Paparoditis (2011), “Bootstrap methods for dependent data: A review,” Journal of the Korean Statistical Society 40, 357–378. https://doi.org/10.1016/j.jkss.2011.08.009
- Verdú (2019), “Empirical Estimation of Information Measures: A Literature Guide,” Entropy 21(8), 720. https://doi.org/10.3390/e21080720
- Stan Reference Manual, “Effective sample size.” https://mc-stan.org/docs/2_33/reference-manual/effective-sample-size.html (used for the general autocorrelation/ESS explanation; MCMC context, not a crypto-specific estimator prescription).

## 10. Evidence status
Confirmed from cited methodological literature: estimator families differ in assumptions and information retained; serial dependence affects uncertainty; block length and ordinal tie/embedding choices matter.
Research hypotheses: entropy/ordinal/MI measures may add complementary descriptions of market-state changes when combined with price, volume, and participation features.
Not established: any entropy threshold, predictive edge, causal interpretation, or trading rule for crypto assets.
