# Agent Knowledge Packet 006 — FPP3 Chapter 9 ARIMA
**Date:** 2026-12-10  
**Status:** STAGED CONTEXT / SOURCE REVIEW / NOT TESTED

## Core source review
`research/book_archives/FULLTEXT_REVIEW_014_HYNDMAN_ATHANASOPOULOS_2021_CH9_ARIMA_MODELS.md`

## Shared framing
ARIMA and ETS are complementary model families: ARIMA describes autocorrelation structure; ETS describes trend/seasonal components. Neither is universally superior. The target contract must precede model choice.

## Mandatory cautions
- Differencing must be minimal and interpretable; over-differencing can induce artificial autocorrelation.
- AICc is not a reliable selector of differencing order d and cannot be used directly to compare ETS and ARIMA likelihood classes.
- Automatic ARIMA selection does not replace residual ACF/portmanteau diagnostics, unusual-observation review or chronological outer evaluation.
- Residual whiteness is not proof of forecast value or causality.
- ARIMA prediction intervals can be too narrow; validate coverage out of sample.
- Seasonal ARIMA requires justified recurring seasonality; do not assume it in crypto.
- Univariate ARIMA does not automatically model BTC context, breadth, flow, liquidity, news, attention or cross-asset dependence.
- Consider conditional-volatility families separately for volatility targets.
- No empirical run, data acquisition, forecast, backtest, threshold tuning or strategy design is authorized.
- No OKX CryptoScalp Pro changes.
- This packet is staged context only; no autonomous agent execution or persistent runtime injection is claimed.

## Role assignments
- **BK-001:** sequence ARIMA review with target contract, baseline ladder and chronological evaluation; prevent model-first selection.
- **BK-002:** map data/source/rights and venue/quote definitions for any future ARIMA target.
- **BK-003:** identify stationarity, transformation, differencing, gap and structural-break observability requirements; no tests on live/historical crypto data.
- **BK-004:** map lifecycle and proxy series to possible differencing interpretation; avoid hindsight labels and arbitrary lags.
- **BK-005:** challenge predictive association versus mechanism and confounding.
- **BK-006:** preserve event-time and point-in-time availability for any exogenous/event covariates.
- **BK-007:** document point-in-time social/attention series and revision/deletion biases.
- **BK-008:** identify positive, failed, non-event and matched-control examples; no winner-only sample.
- **BK-009:** adversarially review over-differencing, model selection, residual diagnostics, interval calibration, leakage, regime stability and independence.
- **BK-010:** synthesize readiness; keep ARIMA-H1–H7 OPEN / NOT TESTED.

Use the shared task schema in `BOOK_DERIVED_HYPOTHESIS_TASK_QUEUE_v0.1.md`. A role is not COMPLETE without a committed output. BK-009 is not PASS without a genuinely separate reviewer.
