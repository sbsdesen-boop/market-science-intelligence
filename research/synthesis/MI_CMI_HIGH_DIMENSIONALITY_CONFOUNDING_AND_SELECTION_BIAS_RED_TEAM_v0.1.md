# MI / CMI Red-Team: High Dimensions, Confounding, and Selection Bias
Version: v0.1
Date: 2026-12-10
Status: methodological literature synthesis / research guardrails; no crypto OHLCV empirical test performed.

## 1. Purpose
This note stress-tests the use of mutual information (MI) and conditional mutual information (CMI) in Momentum Radar. It addresses estimator dimensionality, confounding, common causes, repeated searches, and validation leakage. It does not establish a market signal, causal mechanism, threshold, or trading rule.

## 2. Confirmed methodological findings

### 2.1 CMI estimation becomes harder as conditioning dimension grows
CMI asks how much additional statistical information X carries about Y when Z is known:
I(X;Y|Z) = H(Y|Z) - H(Y|X,Z).
It is a conditional-dependence quantity, not a causal-direction label.

- kNN and kernel CMI estimators can suffer from the curse of dimensionality. The conditioning vector Z increases the joint space in which local neighborhoods or densities must be estimated.
- More conditioning variables do not automatically mean better control. With finite data, high-dimensional conditioning can make estimates unstable, biased, low-power, or dominated by estimator settings.
- Runge (2018) studies nearest-neighbor CMI with local permutation testing; reported simulations cover sample sizes 50–2,000 and dimensions up to 10. This is a method-specific result, not a guarantee for crypto market data.
- Mukherjee, Asnani & Kannan (2020) explicitly motivate classifier-based CMI estimators by the dimensionality limitations of common kNN/kernel methods. Their results are method- and experiment-specific; they do not license assuming classifier estimators solve all finite-sample or time-dependence problems.

### 2.2 Conditioning is not causal identification
A positive I(X;Y|Z) supports only a statement about conditional statistical dependence under the estimated joint distribution and chosen variables.
It does not establish:
- X causes Y;
- X temporally leads Y in a causal sense;
- Z contains all common causes;
- the relationship survives unobserved confounding, measurement error, or regime changes;
- the information yields incremental out-of-sample prediction or economic value.

A common cause U can generate dependence between X and Y. Conditioning on an incomplete proxy for U may leave residual dependence. Conditioning on a collider or an inappropriate post-treatment variable can also induce or distort associations. Causal interpretation requires an explicit causal structure and assumptions beyond MI/CMI estimation.

### 2.3 Repeated feature/horizon search creates selection bias
Trying many feature definitions, lags, horizons, windows, symbols, estimators, k values, embeddings, and conditioning sets, then reporting only the largest MI/CMI or best-performing result, inflates false discoveries.
The full trial family matters, including manual and abandoned experiments. A final selected result cannot be interpreted as if it were the only test.

Bailey & López de Prado (2014) describe selection bias and backtest overfitting, and propose the Deflated Sharpe Ratio for performance statistics under multiple testing and non-normal returns. This is not a direct correction for MI/CMI estimates; the transferable lesson is to disclose the search process and account for selection. Harvey & Liu (2020) discuss false and missed discoveries in financial economics and calibrating multiple-testing errors.

### 2.4 Time-series validation must respect time and label intervals
Random IID splits can leak information when observations are serially dependent or target labels overlap in time.
For any later predictive evaluation:
- use chronological walk-forward evaluation as a primary historical simulation;
- define each label's information interval and purge training observations whose label windows overlap test windows;
- consider embargo only where the feature/label construction creates a leakage path across the boundary; specify its rationale and duration;
- freeze feature selection, transformations, estimator settings, and thresholds inside training/validation folds;
- reserve untouched final or prospective data for the frozen research procedure.
CPCV can provide multiple paths under a defined split design, but it does not erase multiple-testing bias or replace a genuinely untouched holdout.

## 3. Momentum Radar red-team questions
1. What is the exact estimand: MI, CMI, conditional independence test statistic, or predictive score?
2. What is X, Y, and every component of Z? Are variables measured before the target interval?
3. Could BTC return, broad market breadth, volatility, liquidity, venue effects, or a shared news shock be common causes?
4. Does Z contain redundant, noisy, post-event, or collider-like variables?
5. How many features × horizons × windows × symbols × estimators × parameter settings were tried?
6. Are all attempts, including null and failed results, in the experiment ledger?
7. Does the result survive a smaller, predeclared conditioning set and alternative estimators?
8. Does it survive dependence-aware nulls and regime-specific checks?
9. Does any predictive claim survive a chronological, purged, leakage-audited out-of-sample test?
10. Is the effect practically meaningful after costs and market microstructure, not merely statistically nonzero?

## 4. Method-selection and control matrix

| Research question | Candidate method | Required controls | What it cannot establish |
|---|---|---|---|
| Marginal dependence between two continuous variables | KSG/kNN MI; transparent discretized baseline | k/metric sensitivity, sample size, dependence-aware null, estimator comparison | Causality or useful forecast |
| Additional dependence given a small predeclared context | kNN CMI / local permutation; alternative estimator as sensitivity | Low-dimensional Z, local permutation validity, sample-size and parameter sensitivity | Complete confounding control |
| Conditional independence in nonlinear time series | CMI plus time-aware/local permutation or suitable surrogate test | Temporal structure, conditioning-set dimension, null calibration | Causal graph without assumptions |
| Incremental predictive value | Nested chronological validation with frozen feature pipeline | Purging for overlapping labels, justified embargo, untouched test, trial ledger | Causal mechanism |
| Strategy/performance claim | Walk-forward plus suitable multiple-testing/backtest-overfit diagnostics | All trials disclosed, costs, realistic execution, final holdout | Guarantee of future profitability |

## 5. Proposed research controls (not yet empirically validated)
- Pre-register a compact set of estimands, features, horizons, and conditioning variables before inspecting results.
- Start with small, interpretable Z sets; add dimensions only when a documented scientific reason exists.
- Maintain a trial ledger for every manual and automated attempt, including failed and null-like results.
- Compare at least two estimator families where sample size permits; report parameter sensitivity rather than selecting the most favorable setting.
- Use nulls that preserve the relevant temporal structure; ordinary row shuffling is not a universal null for dependent data.
- Separate descriptive MI/CMI, predictive incremental value, and causal claims into different evidence tracks.
- Treat all data-driven feature selection and hyperparameter tuning as part of the training procedure, not as harmless preprocessing.
- Preserve unstable, null, and contradictory findings.

## 6. Evidence status
**Confirmed from methodological literature:** high-dimensional CMI estimation is difficult; kNN/kernel approaches have dimensionality limitations; MI/CMI are dependence measures rather than causal proof; multiple testing and selective reporting inflate false discoveries; time-series validation must address serial dependence and overlapping labels.

**Research hypotheses:** a small number of carefully selected flow/volume features may contain incremental information about future returns conditional on past price and broad market context; this must be tested, not assumed.

**Not established:** any crypto-market MI/CMI signal, estimator superiority on our data, causal relation, predictive edge, threshold, or trading rule.

## 7. Selected sources
- Runge, J. (2018), “Conditional independence testing based on a nearest-neighbor estimator of conditional mutual information,” AISTATS / PMLR 84, 938–947. https://proceedings.mlr.press/v84/runge18a.html
- Mukherjee, S., Asnani, H. & Kannan, S. (2020), “CCMI: Classifier based Conditional Mutual Information Estimation,” UAI / PMLR 115, 1083–1093. https://proceedings.mlr.press/v115/mukherjee20a.html
- Witter, J. & Houghton, C. (2024), “Nearest-Neighbours Estimators for Conditional Mutual Information.” https://arxiv.org/abs/2403.00556
- Bailey, D. H. & López de Prado, M. (2014), “The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality,” Journal of Portfolio Management 40(5), 94–107. https://doi.org/10.3905/jpm.2014.40.5.094
- Harvey, C. R. & Liu, Y. (2020), “False (and Missed) Discoveries in Financial Economics,” Journal of Finance. https://people.duke.edu/~charvey/Research/Published_Papers/P143_False_and_missed_OL.pdf
- Arian, H., Norouzi Mobarakeh, D. & Seco, L. (2024), “Backtest overfitting in the machine learning era: A comparison of out-of-sample testing methods in a synthetic controlled environment,” Knowledge-Based Systems. https://doi.org/10.1016/j.knosys.2024.112477
- Bailey & López de Prado (2019), “A Data Science Solution to the Multiple-Testing Crisis in Financial Research,” Journal of Financial Data Science. https://www.aqr.com/Insights/Research/Journal-Article/A-Data-Science-Solution-to-the-Multiple-Testing-Crisis-in-Financial-Research

## 8. Project boundaries
- Phase 0.3 remains closed; Phase 1 cohort and data-rights/data-quality gates unchanged.
- No crypto OHLCV empirical test was run in this work.
- No threshold, composite score, profitability claim, or signal rule is introduced.
- OKX CryptoScalp Pro remains separate and untouched.
