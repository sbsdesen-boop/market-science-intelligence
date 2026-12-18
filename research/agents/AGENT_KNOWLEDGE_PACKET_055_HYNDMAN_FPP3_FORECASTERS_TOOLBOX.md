# Agent Knowledge Packet 055 — Hyndman & Athanasopoulos: The Forecaster’s Toolbox

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition (2021), OTexts, Chapter 5, “The forecaster’s toolbox”.  
**Archive:** Not separately identified in the review; the review cites the chapter page below.  
**Git blob SHA-1:** `fa3f9720a7f279c8ed091d08f90ff6f1c6b901a6`  
**Review:** `FULLTEXT_REVIEW_010_HYNDMAN_ATHANASOPOULOS_2021_CH5.md` — 6,626 bytes (task-supplied source size).  
**Chapter URL recorded in review:** https://otexts.robjhyndman.com/fpp3/toolbox.html

## Provenance

This packet uses only the repository review, dated 2026-12-10. Its scope is Chapter 5, sections 5.1–5.10; it is not a full-book review. The source is forecasting methodology, not a cryptocurrency market study. The review separates chapter-derived material from Momentum Radar interpretations and proposed tests; this packet preserves that boundary. No printed page numbers, equations, sample sizes or empirical result values are supplied.

## Concepts and Candidate Mappings

- **Forecasting workflow (5.1):** Data preparation, visualisation, model specification, estimation, residual checking and forecast evaluation form a sequence; forecasting is not merely formula selection.
- **Benchmark methods:** Mean, naïve, seasonal naïve and drift methods establish reference performance. A complex method must improve on an appropriate simple benchmark.
- **Residual diagnostics (5.4):** Innovation residuals should be uncorrelated and have zero mean; remaining correlation may indicate unused information and non-zero mean indicates bias. Constant variance and normality help some interval calculations but are not necessary for useful point forecasts. Passing diagnostics does not select the most accurate method.
- **Distributional forecasts and prediction intervals (5.5):** Point forecasts omit uncertainty. Prediction intervals state uncertainty for a horizon and coverage level. Normal-based intervals depend on distributional assumptions; alternatives such as bootstrap approaches may be needed. Interval width generally increases with horizon.
- **Genuine forecast evaluation (5.8):** Training residual size does not reliably estimate future error. Evaluate on data not used to fit or select the model; good in-sample fit does not guarantee future accuracy, and overfitting is a risk.
- **Time-series cross-validation (5.10):** Rolling-origin evaluation trains only on observations earlier than each test observation. Inspect accuracy by horizon; one-step performance need not represent multi-step performance.
- **Momentum Radar mapping in the review:** Compare candidate precursor/lifecycle models with simple baselines and a no-skill/base-rate reference. Separate residual checks from out-of-sample accuracy; calibrate probabilities and interval coverage on unseen data; use chronological rolling origins. Distinguish continuation, weakening, reversal, pullback, failed move and no-material-move rather than one up/down label.

## HYN-FPP3-CH5 — OPEN / NOT TESTED

The review supplies methodology, not completed Momentum Radar experiments. These remain open:

1. Benchmark comparison for candidate precursor and lifecycle models.
2. Separate checks of residual dependence/bias and genuine out-of-sample accuracy.
3. Horizon-specific evaluation at **5m, 15m, 1h, 6h and 24h** (proposed horizons in the review, not measured results).
4. Empirical calibration and prediction-interval coverage for probabilistic outputs.
5. Chronological rolling-origin evaluation with protection against leakage from overlapping forward outcome windows.
6. Separate evaluation of continuation, weakening, reversal, pullback, failed move and no-material-move outcomes.

No feature, model, interval, probability, trading edge, threshold, live rule or composite score is validated by this review.

## Evidence and Action Boundary

**Chapter-derived methodology:** Workflow, benchmarks, residual diagnostics, prediction intervals, genuine forecast evaluation and rolling-origin cross-validation (sections 5.1, 5.4, 5.5, 5.8 and 5.10).

**Momentum Radar interpretation / proposed design:** Crypto cautions, lifecycle targets, horizons, benchmark comparisons and test steps are review recommendations, not findings from a Momentum Radar dataset.

**Not evidenced:** No Momentum Radar OHLCV was analysed; no feature, model, interval, probability or trading edge was validated. No crypto effect size, predictive performance or profitability claim is supported.

## Scientific Audit Addendum — 2026-12-18

### Agent-safe interpretation

- Follow the workflow: prepare/visualise data, specify/estimate the model, inspect residuals and evaluate on data not used in fitting or selection.
- Compare with an appropriate predeclared benchmark: mean, naïve, seasonal naïve or drift, as appropriate.
- Residual diagnostics are adequacy checks, not proof of out-of-sample superiority or a tradable edge.
- Distinguish point from distributional forecasts; state horizon and coverage/calibration basis for intervals or probabilities.
- Preserve chronology: random shuffling can leak future regimes into training.
- Respect label horizons and overlapping events; purge/embargo or equivalent separation may prevent outcome-window leakage.
- Evaluate horizons separately; 5m, 15m, 1h, 6h and 24h are proposals, not results.
- Forecast error is not economic value. Later economic evaluation needs fees, spread, slippage, latency, market impact and executable liquidity; without reliable execution data, make no profitability claim.

### Evidence labels

- **Verified from the review:** The listed forecasting and evaluation methods are attributed to FPP3 Chapter 5.
- **Research design / interpretation:** Crypto cautions and Momentum Radar test steps are recommendations, not empirical findings.
- **Not established:** Predictive superiority, calibrated probabilities, crypto interval coverage, lifecycle relationships, tradable edge, profitability or threshold.
- **Data status:** No Momentum Radar OHLCV analysis or validation is reported.

### Test contract (prospective only)

The review proposes this future evaluation sequence:

1. Freeze the target definition, decision timestamp and feature-availability cutoff.
2. Construct chronological rolling-origin folds; training data must precede each test origin.
3. Prevent overlapping forward outcome windows from leaking across train/test boundaries.
4. Compare with predeclared simple baselines and event base rates.
5. Report horizon-specific effect sizes, confidence intervals, and precision/recall or proper probability scores as relevant.
6. Check residual dependence and bias separately from out-of-sample accuracy.
7. For probabilistic outputs, report calibration and interval coverage, including regime-stratified results.
8. Correct for multiple tested features, horizons, assets and model variants.
9. Report execution costs only where reliable execution data exist; otherwise make no profitability claim.

This contract is proposed, not executed. The review also recommends adding Chapter 5 hypotheses/falsification requirements to the validation backlog, assigning bounded literature-to-test-design reviews without implying a persistent agent runtime, and blocking data-dependent calculations until source-rights, cohort-manifest and raw-OHLCV integrity gates are met.

