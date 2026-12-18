# Agent Knowledge Packet 055 — Hyndman & Athanasopoulos: The Forecaster’s Toolbox

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition (2021), OTexts, Chapter 5, “The forecaster’s toolbox”.  
**Archive:** Not separately identified in the review; the review cites the chapter page below.  
**Git blob SHA-1:** `fa3f9720a7f279c8ed091d08f90ff6f1c6b901a6`  
**Review:** `FULLTEXT_REVIEW_010_HYNDMAN_ATHANASOPOULOS_2021_CH5.md` — 6,626 bytes (task-supplied source size).  
**Chapter URL recorded in review:** https://otexts.robjhyndman.com/fpp3/toolbox.html

## Provenance

This packet is derived only from the repository review identified above. The review is dated 2026-12-10 and defines its scope as a targeted review of Chapter 5, sections 5.1–5.10; it explicitly says this is not a full-book review. The source is forecasting methodology, not a cryptocurrency market study.

The review distinguishes material attributed to the chapter from Momentum Radar interpretations and proposed tests. This packet retains that boundary. No material from outside the review is added. The section numbers and proposed forecast horizons recorded in the review are preserved below. No printed page numbers, equations, sample sizes or empirical result values are supplied in the review.

## Concepts and Candidate Mappings

- **Forecasting workflow (5.1):** The review describes a sequence of data preparation, visualisation, model specification, estimation, residual checking and forecast evaluation. Forecasting is therefore treated as a workflow, not merely the selection of a formula.
- **Benchmark methods:** Mean, naïve, seasonal naïve and drift methods are presented as simple benchmarks. They establish reference performance. A more complex method must demonstrate improvement over an appropriate benchmark; simple methods should not be dismissed merely because they are simple.
- **Residual diagnostics (5.4):** Innovation residuals should be uncorrelated and have zero mean. Remaining correlation may indicate unused information; non-zero mean indicates bias. Constant variance and normality are useful for some interval calculations, but are not necessary properties for a useful point-forecasting method. Passing diagnostics is not sufficient to select a forecasting method: multiple methods may pass and still differ in genuine forecast accuracy.
- **Distributional forecasts and prediction intervals (5.5):** A point forecast alone omits uncertainty. Prediction intervals express uncertainty for a stated horizon and coverage level. Normal-based intervals depend on distributional assumptions; when those assumptions are unsuitable, alternative methods, including bootstrap approaches discussed in the chapter, may be needed. Interval width generally increases with forecast horizon.
- **Genuine forecast evaluation (5.8):** Training residual size is not a reliable estimate of future forecast error. Accuracy must be evaluated on observations not used to fit or select the model. Good in-sample fit does not guarantee future accuracy; overfitting can be as damaging as failing to capture a real pattern.
- **Time-series cross-validation (5.10):** Rolling-origin evaluation repeatedly trains on observations strictly earlier than each test observation and evaluates forecasts at successive origins. Accuracy should be inspected by horizon; one-step performance need not represent multi-step performance.
- **Momentum Radar mapping in the review:** Candidate precursor and lifecycle models should be compared with simple baselines and a no-skill/base-rate reference. Residual diagnostics must remain separate from out-of-sample accuracy. Probabilistic outputs require calibration and interval-coverage checks on later unseen data. Evaluation should use chronological rolling origins. Lifecycle targets should distinguish continuation, weakening, reversal, pullback, failed move and no-material-move rather than collapsing all outcomes into one up/down label.

## HYN-FPP3-CH5 — OPEN / NOT TESTED

The review supplies methodology and a proposed test design, not completed Momentum Radar experiments. The following remain open and unvalidated:

1. Benchmark comparison for candidate precursor and lifecycle models.
2. Separate checks of residual dependence/bias and genuine out-of-sample accuracy.
3. Horizon-specific evaluation at **5m, 15m, 1h, 6h and 24h** (proposed horizons in the review, not measured results).
4. Empirical calibration and prediction-interval coverage for probabilistic outputs.
5. Chronological rolling-origin evaluation with protection against leakage from overlapping forward outcome windows.
6. Separate evaluation of continuation, weakening, reversal, pullback, failed move and no-material-move outcomes.

No feature, model, interval, probability, trading edge, threshold, live rule or composite score is validated by this review.

## Evidence and Action Boundary

**Chapter-derived methodology:** The workflow, benchmark methods, residual-diagnostic interpretation, prediction-interval principles, genuine forecast evaluation and rolling-origin cross-validation are attributed by the review to FPP3 Chapter 5, particularly sections 5.1, 5.4, 5.5, 5.8 and 5.10.

**Momentum Radar interpretation / proposed design:** Crypto-specific cautions, lifecycle target distinctions, proposed horizons, benchmark comparisons and empirical test steps are interpretations and recommendations recorded in the review. They are not reported findings from a Momentum Radar dataset.

**Not evidenced:** The review states that no Momentum Radar OHLCV dataset was analysed and no feature, model, interval, probability or trading edge was validated. It provides no basis for a cryptocurrency-specific effect size, predictive-performance claim or profitability claim. Do not turn a methodological recommendation into an observed market relationship.

## Scientific Audit Addendum — 2026-12-18

### Agent-safe interpretation

- Follow the full workflow: prepare and visualise data; specify and estimate the model; inspect residuals; evaluate forecasts on observations not used in fitting or selection.
- Compare against an appropriate, predeclared benchmark. The review names mean, naïve, seasonal naïve and drift methods; benchmark choice must fit the target.
- Treat residual diagnostics as model-adequacy checks, not proof of out-of-sample superiority or a tradable edge.
- Keep point forecasts distinct from distributional forecasts. State horizon and coverage/calibration basis when reporting intervals or probabilities.
- Preserve time order. The review says random shuffling is inappropriate for primary time-series evaluation because future regimes can leak into training.
- Respect label horizons and overlapping events; the review says purge/embargo or equivalent separation may be needed to prevent outcome-window leakage.
- Evaluate horizons separately. The listed 5m, 15m, 1h, 6h and 24h are proposed evaluation horizons, not measured results.
- Forecast error does not establish economic value. Any later economic evaluation must separately account for fees, spread, slippage, latency, market impact and executable liquidity. If reliable execution data are unavailable, make no profitability claim.

### Evidence labels

- **Verified from the review:** The review attributes the forecasting workflow, benchmark methods, residual properties, prediction-interval discussion, genuine forecast evaluation and rolling-origin method to FPP3 Chapter 5.
- **Research design / interpretation:** Crypto-specific cautions and proposed Momentum Radar evaluation steps are interpretations and design recommendations recorded in the review.
- **Not established:** Predictive superiority, calibrated probabilities, crypto interval coverage, lifecycle-feature relationships, a tradable edge, profitability or a validated threshold.
- **Data status:** No Momentum Radar OHLCV dataset was analysed in the review; no feature, model, interval, probability or trading edge was validated.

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

This is a proposed contract, not evidence that tests have been run. The review’s next steps are to add Chapter 5 hypotheses and falsification requirements to the validation backlog and doctrine notebook; assign bounded literature-to-test-design reviews without implying a persistent agent runtime; and keep data-dependent calculations blocked until source-rights, cohort-manifest and raw-OHLCV integrity gates are met.

