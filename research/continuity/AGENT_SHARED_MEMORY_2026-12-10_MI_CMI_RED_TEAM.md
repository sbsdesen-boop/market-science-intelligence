# Momentum Radar — Agent Continuity / Shared Research Memory
Date: 2026-12-10
Session: MI/CMI red-team — high-dimensional estimation, confounding, multiple testing

## New shared knowledge for all research roles
Read together with:
- research/synthesis/ENTROPY_ESTIMATION_DEPENDENCE_UNCERTAINTY_AND_NULL_MODELS_v0.1.md
- research/synthesis/ENTROPY_RATE_CONDITIONAL_ENTROPY_AND_MUTUAL_INFORMATION_v0.1.md
- research/synthesis/ENTROPY_AS_UNCERTAINTY_GUARDRAIL_AND_RESEARCH_COMPASS_v0.1.md

### Key additions
1. CMI is conditional statistical dependence, not causal direction. Positive CMI does not prove X causes Y, nor that it predicts future returns.
2. High-dimensional conditioning makes CMI estimation materially harder. kNN/kernel estimators face curse-of-dimensionality issues; estimator choice, dimension, sample size, metric, k, and dependence all matter.
3. Conditioning on an incomplete proxy does not guarantee confounding control. Common causes, omitted variables, collider conditioning, measurement error, and post-event variables can distort interpretation.
4. Repeated search across features, symbols, horizons, windows, embeddings, estimators, and hyperparameters creates selection bias. Log every attempt, including failures and nulls.
5. Random IID splits are not suitable as a default for dependent financial time series. Future predictive work must define label information intervals, chronological evaluation, purge overlapping labels, justify embargo, freeze selection inside training, and reserve untouched evaluation data.
6. CPCV and Deflated Sharpe Ratio are not magic fixes: CPCV does not automatically remove trial-selection bias; DSR is a performance-statistic adjustment, not a direct MI/CMI estimator correction.

## Role-specific instructions
- Literature/Methodology role: keep estimator assumptions, dimensionality, null calibration, and causal limits explicit.
- Data/Validation role: before any empirical MI/CMI work, require sample-size/dimension assessment, temporal dependence diagnostics, null design, and parameter sensitivity.
- Research Synthesis/Doctrine role: keep descriptive dependence, predictive incremental value, and causal interpretation in separate evidence classes.
- Any role proposing a new feature/horizon/estimator must append it to the trial ledger before result inspection.
- Do not silently drop null or unstable results.

## Research status
Confirmed methodological points are recorded in the corresponding synthesis note.
Research hypothesis only: selected flow/volume measures may contain incremental information about future returns after conditioning on prior price and market context.
Not established: crypto MI/CMI edge, causal mechanism, signal threshold, or trading rule.
No crypto OHLCV tests were performed in this session.

## Project guardrails unchanged
- Phase 0.3 closed.
- Phase 1 remains a bounded Binance Spot USDT cohort; no full-market claim.
- Data rights and raw OHLCV quality gates must pass before empirical testing.
- OKX CryptoScalp Pro remains separate; no code, parameters, thresholds, logs, or integration changes.
- User's epistemic principle: preserve unproven hypotheses without protecting them from scrutiny; evidence must carry every claim.
