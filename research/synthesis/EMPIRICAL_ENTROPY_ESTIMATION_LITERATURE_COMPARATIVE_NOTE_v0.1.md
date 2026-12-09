# EMPIRICAL ENTROPY ESTIMATION LITERATURE — FIRST COMPARATIVE NOTE v0.1

Date: 2026-12-10
Project: Momentum Radar
Status: literature review only; no crypto-market empirical test performed.

## Scope and evidence boundary

This note records a small external literature pass on empirical estimation of entropy and information measures. It does not replace, summarize, or claim to have inspected the project's separate archived empirical publications. Those archive items must be reopened and reviewed individually before their findings are integrated.

## Sources reviewed from search abstracts and accessible metadata

### 1. Sergio Verdú (2019) — Empirical Estimation of Information Measures: A Literature Guide
Entropy 21(8), 720. DOI: 10.3390/e21080720.

The survey covers empirical estimation of entropy, differential entropy, relative entropy and mutual information. Its framing explicitly distinguishes the ideal IID setting, where estimator theory is more developed, from empirical applications that often rely on stationary and ergodic assumptions so time averages can approximate statistical averages.

Research implication: for market time series, we must state the dependence and stationarity/ergodicity assumptions rather than silently applying IID estimator guarantees.

Source: https://www.mdpi.com/1099-4300/21/8/720

### 2. Feutrill & Roughan (2021) — A Review of Shannon and Differential Entropy Rate Estimation
Entropy 23(8), 1046. DOI: 10.3390/e23081046.

The review covers entropy-rate estimation for discrete and continuous data, discrete and continuous time, and separates parametric from non-parametric approaches. It notes that non-parametric methods can still rely on assumptions such as stationarity.

Research implication: the estimator comparison must be organized by data type, time representation, process assumptions, and target quantity. “Non-parametric” must not be treated as “assumption-free.”

Source: https://www.mdpi.com/1099-4300/23/8/1046

### 3. Montalto et al. (2017) — Entropy measures, entropy estimators, and their performance in quantifying complex dynamics
Physical Review E 95, 062114. DOI: 10.1103/PhysRevE.95.062114.

The study compares linear, kernel and nearest-neighbour estimators for entropy, conditional entropy and information storage. It investigates estimator- and process-specific parameter sensitivity, artifacts/nonstationarities (including trends, spikes and local variance changes), and long-range correlations, using simulations and empirical physiological time series.

Research implication: estimator performance and interpretation can change with artifacts, preprocessing, nonstationarity and long-range dependence. These must be explicit stress dimensions in any future market-specific methodology assessment.

Source: https://doi.org/10.1103/PhysRevE.95.062114

### 4. De Gregorio, Sánchez & Toral (2024) — Entropy Estimators for Markovian Sequences: A Comparative Analysis
Entropy 26(1), 79. DOI: 10.3390/e26010079.

The abstract frames finite-sample estimation for discrete Markovian sequences and emphasizes that many estimators are designed for independent events even though the target sequence has dependence.

Research implication: Markov sequence performance is a useful controlled benchmark, but it cannot be generalized to crypto without testing whether the assumed memory structure is adequate.

Source: https://www.mdpi.com/1099-4300/26/1/79

### 5. Calcagnile, Di Garbo & Galatolo (2026) — A Benchmark for Entropy Estimators
Entropy 28(3), 311. Published 10 March 2026. DOI: 10.3390/e28030311.

The study benchmarks estimators on numerical and symbolic trajectories from selected one-dimensional dynamical systems with certified entropy values. Its abstract reports non-negligible biases and parameter sensitivity even with long, noise-free trajectories; performance differs by estimator and system. It also lists Markov/variable-memory, hidden Markov, Lempel–Ziv, k-nearest-neighbour and Bayesian families as alternative approaches.

Research implication: long samples alone do not guarantee accurate estimates; estimator family, parameters and underlying process class matter. These results are bounded to the studied dynamical systems, not direct evidence about financial markets.

Source: https://www.mdpi.com/1099-4300/28/3/311

### 6. Paninski (2003) — Estimation of Entropy and Mutual Information
Neural Computation 15, 1191–1253. DOI: 10.1162/089976603321780272.

The paper derives consistency and central-limit results for common discretized estimators under its formal setup, and demonstrates that misapplication can produce arbitrarily poor estimates even with unlimited data. This reinforces that estimator conditions and discretization design are not optional details.

Source: https://www.cns.nyu.edu/pub/lcv/paninski-infoEst-2003.pdf

## Preliminary method map — not a recommendation

| Family | Typical target/use | Key assumptions or risks to inspect |
|---|---|---|
| Plug-in / empirical frequencies | Discrete entropy, conditional entropy, MI | State-space sparsity, sample size, discretization, dependence |
| Bias corrections (e.g. Miller–Madow), jackknife | Discrete finite-sample bias handling | Correction assumptions; not universal under dependence or sparse/high-dimensional states |
| Parametric / Markov models | Entropy rate from fitted transition structure | Model order, memory adequacy, regime changes, model misspecification |
| Kernel / density-based | Continuous distributions and conditional quantities | Bandwidth, dimensionality, scaling, sample size |
| k-nearest-neighbour | Differential entropy / MI and related measures | Metric, dimension, ties, temporal dependence, local density |
| Lempel–Ziv / compression | Entropy-rate approximation for symbolic sequences | Symbolization, sequence length, stationarity/ergodicity class, convergence speed |
| Bayesian discrete estimators | Undersampled discrete distributions | Prior sensitivity, state-space assumptions, dependence |
| Ordinal / permutation methods | Rank-pattern complexity | Embedding dimension/delay, ties, sampling interval, amplitude information loss |

This table is a taxonomy for further review, not a claim that all methods have been equally assessed by the cited papers.

## Research controls to preserve

1. Define the estimand first: marginal entropy, conditional entropy, entropy rate, MI, conditional MI, or another quantity.
2. Specify the data representation and symbolization before estimating.
3. Record sample interval, window, sample count, missingness, ties, outlier treatment and regime segmentation.
4. Distinguish process dependence from estimator uncertainty.
5. Test sensitivity to estimator family and tuning parameters.
6. Use null models that preserve the property being controlled; IID shuffling is not a universal null for dependent sequences.
7. Do not infer direction, causality, forecast value or trading profitability from entropy/MI estimates alone.
8. Treat nonstationarity, volatility clustering, jumps and long memory as explicit challenges, not nuisance details to be silently removed.

## Open questions

- Which estimator families remain reliable under short, dependent and regime-mixed samples?
- How should uncertainty intervals be estimated under temporal dependence?
- How much do discretization and embedding choices change conclusions?
- When do compression-based and model-based entropy-rate estimates disagree, and what does disagreement reveal?
- Can conditional information estimates add stable out-of-sample information beyond simple price/volume baselines?
- Which conclusions in the project's archived empirical publications are supported by simulation, which by real-world data, and which by theoretical argument?

## Project boundary

No cryptocurrency OHLCV data were queried or analyzed for this note. No signal, threshold, trading rule, or profitability claim is proposed. Phase 0.3 remains closed; Phase 1 scope and data-rights gates are unchanged; OKX CryptoScalp Pro remains separate and untouched.
