# Agent Knowledge Packet 055 — Hyndman & Athanasopoulos: The Forecaster’s Toolbox (FPP3, Chapter 5)

**Source:** Rob J. Hyndman & George Athanasopoulos, *Forecasting: Principles and Practice*, 3rd edition (2021), OTexts, Chapter 5, “The forecaster’s toolbox”.  
**Archive:** Not separately identified in the source review; the reviewed source is the chapter page cited below.  
**Git blob SHA-1:** `fa3f9720a7f279c8ed091d08f90ff6f1c6b901a6`  
**Review:** `FULLTEXT_REVIEW_010_HYNDMAN_ATHANASOPOULOS_2021_CH5.md` (6,626 bytes, as specified in the task)  
**Chapter source URL recorded in review:** https://otexts.robjhyndman.com/fpp3/toolbox.html

## Provenance

The packet is based only on the repository review file named above. That review describes its scope as a targeted review of Chapter 5, sections 5.1–5.10, and explicitly states that it is not a full-book review. The review date recorded there is 2026-12-10. The chapter is presented in the review as a forecasting-methodology source, rather than as a study of cryptocurrency markets.

The review separates chapter-derived forecasting principles from the Momentum Radar interpretations and proposed empirical test design. This packet preserves that distinction. No underlying book text beyond the statements captured in the review is added here, and no Momentum Radar market dataset or result is treated as evidence.

## Concepts and Candidate Mappings

- **Forecasting workflow (section 5.1):** The review reports a sequence of data preparation, visualisation, model specification, estimation, residual checking and forecast evaluation. The workflow is not reduced to selecting a formula: preparation and evaluation are part of the forecasting process.
- **Benchmark methods:** Mean, naïve, seasonal naïve and drift methods are identified as simple benchmarks. Their role is to establish reference performance. A more complex method should demonstrate improvement over an appropriate simple benchmark; simplicity alone is not a reason to dismiss a benchmark.
- **Residual diagnostics (section 5.4):** Innovation residuals should be uncorrelated and have zero mean. Remaining correlation can indicate unused information; a non-zero mean indicates bias. Constant variance and normality are useful for some interval calculations, but the review says they are not necessary properties for a useful point-forecasting method. Passing diagnostics does not by itself select the best forecasting method: several methods may pass while differing in genuine forecast accuracy.
- **Distributional forecasts and prediction intervals (section 5.5):** A point forecast does not express the uncertainty around the forecast. Prediction intervals communicate uncertainty for a stated forecast horizon and coverage level. Normal-based intervals depend on distributional assumptions; where those assumptions are unsuitable, alternative methods, including bootstrap approaches discussed in the chapter, may be needed. Interval width generally increases as the forecast horizon increases.
- **Genuine forecast evaluation (section 5.8):** Training residual size is not a reliable estimate of future forecast error. Accuracy must be evaluated on observations not used to fit or select the model. Good in-sample fit does not guarantee future accuracy; overfitting can be as damaging as failing to capture a real pattern.
- **Time-series cross-validation (section 5.10):** Rolling-origin evaluation repeatedly fits using observations strictly earlier than each test observation, then evaluates forecasts at successive origins. Accuracy should be inspected separately by forecast horizon; one-step performance does not necessarily represent multi-step performance.
- **Momentum Radar mapping recorded by the review:** Candidate precursor and lifecycle models should be compared with simple baselines and a no-skill/base-rate reference. Residual diagnostics must remain distinct from out-of-sample forecast evaluation. Probabilistic outputs require empirical calibration and interval-coverage checks on later unseen data. Evaluation should use chronological rolling origins, and lifecycle outcomes should not be collapsed into a single up/down label.

## HYN-FPP3-CH5 — OPEN / NOT TESTED

The review provides methodological principles and a proposed empirical test design; it does not report a completed Momentum Radar test. The following applications therefore remain open and unvalidated:

1. Benchmark discipline for candidate precursor and lifecycle models.
2. Separate evaluation of residual dependence/bias and genuine out-of-sample forecast accuracy.
3. Horizon-specific evaluation for 5m, 15m, 1h, 6h and 24h, as proposed in the review.
4. Calibration and prediction-interval coverage checks for probabilistic outputs.
5. Chronological rolling-origin evaluation with protection against leakage from overlapping forward outcome windows.
6. Separate lifecycle outcomes for continuation, weakening, reversal, pullback, failed move and no-material-move.

The review does not validate a feature, model, interval, probability, trading edge, threshold, live rule or composite score. No candidate mapping above is promoted to a confirmed market finding.

## Evidence and Action Boundary

**Source-derived methodological content:** The workflow, benchmark methods, residual-diagnostic interpretation, prediction-interval principles, genuine forecast evaluation and rolling-origin cross-validation described in the review’s account of Chapter 5, sections 5.1–5.10.

**Momentum Radar interpretation / proposed design:** The crypto-specific cautions, lifecycle target distinctions, proposed horizons, benchmark comparisons and empirical test steps in the review. These are applications proposed by the review author, not reported findings from a Momentum Radar dataset.

**Not evidenced by this review:** Any analysis of Momentum Radar OHLCV, any cryptocurrency-specific effect size, any predictive performance, any profitability, or any validated operational signal. Do not represent a methodology recommendation as an observed market relationship. Do not infer that a model is useful merely because its residual diagnostics pass.

## Scientific Audit Addendum — 2026-12-18

### Agent-safe interpretation

- Preserve the sequence: prepare and visualise the data; specify and estimate the model; inspect residuals; evaluate forecasts on observations not used in fitting or selection.
- Keep benchmark comparison explicit. The review names mean, naïve, seasonal naïve and drift methods; choose an appropriate benchmark for the target rather than treating model complexity as evidence of value.
- Treat residual diagnostics as checks on model adequacy, not as a substitute for out-of-sample accuracy comparison.
- Keep point forecasts and distributional forecasts distinct. Where intervals or probabilities are reported, state the horizon and coverage/calibration basis; do not imply certainty from a point estimate.
- Preserve chronology in evaluation. Rolling-origin training observations must precede their corresponding test observations. The review warns that random shuffling of time observations is inappropriate for primary evaluation because future regimes can leak into training.
- Respect label horizons and overlapping events. The review says purge/embargo or equivalent separation may be needed to prevent outcome-window leakage.
- Report performance separately by horizon. The review specifically lists 5m, 15m, 1h, 6h and 24h as proposed evaluation horizons; these are proposed horizons, not measured results.
- Do not equate forecast error with economic value. The review says any later economic evaluation must separately account for fees, spread, slippage, latency, market impact and executable liquidity. If reliable execution data are absent, make no profitability claim.

### Evidence labels

- **Verified from the review:** The review attributes the forecasting workflow, benchmark methods, residual properties, prediction-interval discussion, genuine forecast evaluation and rolling-origin method to FPP3 Chapter 5 sections 5.1–5.10.
- **Research design / interpretation:** The crypto-specific cautions and the proposed Momentum Radar evaluation steps are interpretations and design recommendations recorded in the review.
- **Not established:** Predictive superiority, calibrated probabilities, interval coverage on crypto data, any lifecycle-feature relationship, tradable edge, profitability, or a validated threshold.
- **Data status:** The review explicitly states that no Momentum Radar OHLCV dataset was analysed and no feature, model, interval, probability or trading edge was validated.

### Test contract (prospective only)

The review proposes the following sequence for a future empirical evaluation:

1. Freeze the target definition, decision timestamp and feature-availability cutoff.
2. Construct chronological rolling-origin folds, ensuring that training data precede each test origin.
3. Prevent overlapping forward outcome windows from leaking across train/test boundaries.
4. Compare against predeclared simple baselines and event base rates.
5. Report horizon-specific effect sizes, confidence intervals, and precision/recall or proper probability scores as relevant.
6. Check residual dependence and bias separately from out-of-sample accuracy.
7. For probabilistic outputs, report calibration and interval coverage, including regime-stratified results.
8. Correct for multiple tested features, horizons, assets and model variants.
9. Report execution costs only where sufficiently reliable execution data exist; otherwise make no profitability claim.

This is a proposed evaluation contract, not evidence that these tests have been run. The review’s next steps also call for adding the Chapter 5 hypotheses and falsification requirements to the validation backlog and doctrine notebook, assigning bounded literature-to-test-design reviews without implying a persistent agent runtime, and keeping data-dependent calculations blocked until the stated source-rights, cohort-manifest and raw-OHLCV integrity gates are met.

## Source Numbers, Equations and Page References

- Chapter sections explicitly identified in the review: **5.1–5.10**; detailed topics are labelled **5.1, 5.4, 5.5, 5.8 and 5.10**.
- Proposed forecast horizons explicitly listed in the review: **5m, 15m, 1h, 6h and 24h**.
- Equations: **belirtilmedi** in the review.
- Printed page numbers: **belirtilmedi** in the review.
- Numerical empirical results or sample sizes: **belirtilmedi** in the review.

## Next Steps

1. Keep this packet as a source-grounded methodological handoff; do not convert its interpretations into verified crypto findings.
2. When a qualifying dataset and integrity gates are available, implement the prospective test contract with chronological, horizon-specific evaluation and explicit baselines.
3. Record results, including null and failed results, separately from this literature-derived packet.
