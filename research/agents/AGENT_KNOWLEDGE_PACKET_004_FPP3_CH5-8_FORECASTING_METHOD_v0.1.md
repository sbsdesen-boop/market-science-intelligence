# Agent Knowledge Packet 004 — FPP3 Chapters 5–8 Integrated Forecasting Method

**Date:** 2026-12-10  
**Status:** Staged role context; not evidence of autonomous agent execution.  
**Prior packet:** AGENT_KNOWLEDGE_PACKET_003_v0.1.md  
**Primary references:** Reviews 007 (FPP3 Ch.5), 011 (Ch.6), 012 (Ch.7), 013 (Ch.8), and FPP3_CH5-7_INTEGRATED_FORECAST_EVALUATION_FRAMEWORK_v0.1.md.

## Purpose
Transfer the incremental integrated evaluation framework and Chapter 8 candidate-method map to relevant specialist roles. Do not resend the whole historical-source archive. Use prior packets and primary source-review files for source scope.

## Core framework
1. Define target, horizon, issue time, UTC cutoff, asset/venue/quote universe and metrics before inspecting test outcomes.
2. Features require point-in-time availability, ingestion, calculation cutoff and revision status. No future/finalized information may leak into an earlier forecast.
3. Compare candidates against predeclared simple baselines using identical chronological rolling origins and target horizons.
4. Evaluate incremental out-of-sample value; training R², p-values, AIC or SSE alone are not proof of forecasting skill.
5. Inspect residual autocorrelation, bias, heteroskedasticity, non-stationarity, structural breaks, multicollinearity and extrapolation.
6. Preserve human judgments, assumptions, independent first-pass reviews, analogies, scenarios and adjustments with timestamps and rationale.
7. Separate description, forecasting and causal/mechanistic explanation.
8. Include failed signals, non-events, matched controls, base rates and multiple-testing safeguards.
9. Record evidence grade and execution status separately. Unknown remains UNKNOWN/NOT TESTED.

## Chapter 8 candidate family
- SES / level-only;
- Holt linear / level + trend;
- damped Holt / attenuated trend;
- Holt-Winters additive or multiplicative seasonality;
- ETS state-space versions with additive/multiplicative error, forecast distributions and prediction intervals.

These are candidates, not accepted methods. Suitability depends on target support, frequency, horizon, regime and assumptions. Multiplicative-error forms require strictly positive data. Seasonal structure must be demonstrated, not assumed. AICc model selection does not replace outer chronological evaluation. Univariate ETS does not establish market mechanism or use external drivers.

## Role-specific incremental assignments
- **BK-001 Orchestrator:** maintain dependency order; ensure target/cutoff/baseline contract precedes any run; keep empirical work blocked until source-rights and data-quality gates pass.
- **BK-002 Knowledge & Data Provenance:** map claims in Reviews 007/011/012/013 to exact section/paragraph locator and source version; preserve review scope. Do not infer permissions.
- **BK-003 Market Universe & OHLCV:** specify whether target series are price, log-price, return, absolute return, volatility, volume or normalized volume; document units, positivity, gaps and frequency suitability. No data acquisition.
- **BK-004 Technical & Lifecycle Science:** map candidate state features to target/horizon/cutoff definitions; compare SES/Holt/damped trend conceptually; do not set thresholds or trade rules.
- **BK-005 Behavioral & Cross-Disciplinary Science:** separate forecast association from latent mechanism; identify confounding/reverse-causality alternatives for volume, attention, trend and event predictors.
- **BK-006 News & Catalyst Intelligence:** enforce event/publication/revision/ingestion timestamps and ex-ante availability; no causal claim from temporal coincidence.
- **BK-007 Social & Attention Intelligence:** document point-in-time collection and revision/deletion bias; distinguish attention measures from executed participation.
- **BK-008 Case Autopsy & Archive Curator:** ensure positive, failed, non-event and matched-control cases; no winner-only case selection.
- **BK-009 Independent Validation:** adversarially review leakage, baseline fairness, selection, regime stability, multiple testing, residuals and reviewer independence. No PASS without a genuinely separate reviewer.
- **BK-010 Research Advisor:** integrate outputs into a readiness memo; keep ETS candidates and EVAL/ETS hypotheses OPEN until evidence exists.

## Required task output
Use the shared task schema in BOOK_DERIVED_HYPOTHESIS_TASK_QUEUE_v0.1.md: task_id, parent_task_id, role, source_refs, hypotheses, scope in/out, required data, rights status, quality gate, operational definition, cutoff, target, controls, evaluation, multiple-testing plan, falsification, alternatives, evidence grade, execution status, artifacts, reviewer independence, limitations and next action.

## Status
Packet 004 is staged GitHub context only. All EVAL-H1–H6 and ETS-H1–H6 are OPEN / NOT TESTED. No role is marked RUNNING/COMPLETE absent a committed role output. No data acquisition or empirical run is authorized by this packet. BK-009 remains NOT TESTED absent a separate reviewer.
