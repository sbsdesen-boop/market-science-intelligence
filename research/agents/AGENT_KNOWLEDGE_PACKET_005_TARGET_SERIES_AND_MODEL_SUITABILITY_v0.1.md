# Agent Knowledge Packet 005 — Target Series and Model Suitability
**Date:** 2026-12-10  
**Status:** STAGED CONTEXT / DESIGN ONLY / NOT TESTED

## Core document
`research/synthesis/CH8_TARGET_SERIES_AND_SMOOTHING_SUITABILITY_MAP_v0.1.md`

## Purpose
Prevent model-first research. Every role must distinguish state description, forecasting a measurable series, event-probability/timing, and causal/mechanism explanation. Do not treat these as interchangeable.

## Shared rules
- No empirical data acquisition, model fitting, forecast, event study, backtest, threshold tuning or trading-rule design is authorized by this packet.
- No model is accepted. SES, Holt, damped Holt, Holt-Winters and ETS remain candidates only.
- Keep target types separate: price/log-price, signed return, absolute return/realized volatility, venue/quote-specific volume, normalized activity, count/flow, liquidity proxies, binary event labels and cross-sectional breadth.
- Multiplicative-error ETS requires positive observations and must not be applied to signed returns that may be zero or negative.
- Do not assume crypto calendar seasonality.
- AICc/model selection does not replace chronological outer evaluation.
- Volume is not demand; trade count is not participant count; displayed depth is not executable depth; attention is not executed participation.
- Preserve point-in-time event/publication/ingestion/availability timestamps and feature cutoffs.
- No causal claim from temporal association.
- Preserve positive, failed, non-event and matched-control cases.
- No OKX CryptoScalp Pro code, parameter, threshold, log or test changes.
- Packet is staged GitHub context only; do not claim persistent runtime injection or autonomous agent execution.

## Incremental role assignments
- **BK-001 Research Architecture:** audit target-contract dependencies, forecast-task boundary, baseline ladder and stop gates; do not freeze a target without evidence.
- **BK-002 Data Provenance & Rights:** map each candidate target field to exact source/endpoint, venue, quote, units, rights, retention, timestamp and source locator; do not infer permissions.
- **BK-003 Observability & Data Quality:** test the conceptual measurability of each target family; list missingness, zero/negative support, frequency, units, volume semantics and quality checks; no data collection.
- **BK-004 Market Structure & Lifecycle:** map lifecycle stages and existing proxy families to observable variables; distinguish contemporaneous state features from future-defined labels; no thresholds.
- **BK-005 Behavioral & Cross-Disciplinary Science:** distinguish target forecast from mechanism and causal questions; enumerate confounding, reverse causality and selection alternatives.
- **BK-006 News & Catalyst Intelligence:** specify event-time/publication/revision/ingestion fields and ex-ante availability for news targets/features; no causal attribution.
- **BK-007 Social & Attention Intelligence:** specify point-in-time collection, revisions/deletions, sampling and the distinction between attention and executed participation.
- **BK-008 Case Autopsy & Archive Curator:** map positive, failed, non-event and matched-control cases to target definitions; identify label hindsight and survivorship risks.
- **BK-009 Independent Validation:** adversarially challenge target ambiguity, model mismatch, baseline fairness, leakage, seasonality assumptions, interval calibration and multiple testing. No PASS without genuinely separate reviewer evidence.
- **BK-010 Research Advisor:** integrate role outputs into a doctrine-readiness memo; keep all hypotheses OPEN until evidence and independent review exist.

## Required output schema
Use the shared task schema in `BOOK_DERIVED_HYPOTHESIS_TASK_QUEUE_v0.1.md`: task_id, parent_task_id, role, source_refs, hypotheses, scope in/out, required data, rights status, quality gate, operational definition, cutoff, target, controls, evaluation, multiple-testing plan, falsification, alternatives, evidence grade, execution status, artifacts, reviewer independence, limitations and next action.

## Status
All TSM-H1–H7 are OPEN / NOT TESTED. Existing EVAL-H1–H6 and ETS-H1–H6 remain OPEN / NOT TESTED. No role is marked RUNNING or COMPLETE absent a committed role output. BK-009 remains NOT TESTED absent genuinely separate review. No empirical work is authorized.
