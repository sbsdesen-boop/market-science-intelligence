# Agent Knowledge Packet 007 — Conditional Volatility / ARCH-GARCH
**Date:** 2026-12-10 UTC  
**Status:** STAGED CONTEXT / DESIGN ONLY. Not an independent agent execution record.

## 1. Read first
- `research/book_archives/FULLTEXT_REVIEW_015_CONDITIONAL_VOLATILITY_ARCH_GARCH.md`
- `research/book_archives/FULLTEXT_REVIEW_014_HYNDMAN_ATHANASOPOULOS_2021_CH9_ARIMA_MODELS.md`
- `research/synthesis/CH8_TARGET_SERIES_AND_SMOOTHING_SUITABILITY_MAP_v0.1.md`
- `research/synthesis/BK003_OBSERVABILITY_AND_SOURCE_RIGHTS_MATRIX_v0.1.md`
- `research/synthesis/BK002_CLAIM_TO_SOURCE_TRACEABILITY_REGISTER_v0.1.md`
- `research/synthesis/OPERATIONAL_CONCEPTS_LIFECYCLE_AND_MARGINAL_IMPACT_v0.1.md`

## 2. Core distinctions
- ARCH models conditional variance using past innovations; GARCH also includes past conditional variance.
- Signed-return autocorrelation and dependence in squared/absolute returns are different objects.
- Conditional variance/standard deviation, absolute return, squared return, realized variance, range-based volatility and event probability are not interchangeable.
- Volatility magnitude is not direction. A high variance forecast does not imply a positive return or event.
- GARCH/EGARCH/GJR/HAR/realized-volatility are candidate families only; no winner is selected.
- Structural breaks, regime mixture and data construction can mimic persistence.
- Daily OHLCV cannot reconstruct high-frequency realized variance.
- Model diagnostics and in-sample fit do not establish forecast utility or causal mechanism.

## 3. Incremental role assignments
- **BK-001 Orchestrator:** connect VOL-H1–H8 to target contracts, dependency graph and doctrine-readiness sequence; do not initiate tests.
- **BK-002 Provenance:** trace Engle/Bollerslev/GJR and crypto-review claims to primary passages, record exact editions/locators and preserve source scope; reconcile any rights statements only against existing ledger.
- **BK-003 Market data/observability:** map each volatility target to required frequency, fields, units, venue and quality checks; daily OHLCV vs intraday realized measures must remain distinct.
- **BK-004 Technical/lifecycle:** distinguish volatility state descriptions from directional momentum and future event labels; define candidate past-only measurements without thresholds.
- **BK-005 Behavioral/mechanism:** identify where volatility clustering/asymmetry is statistical description versus economic mechanism; list alternative explanations.
- **BK-006 News/events:** map event timestamps to volatility innovations without inferring causality from coincidence.
- **BK-007 Social attention:** identify whether any social-attention hypothesis is separable from volatility/price response; no collection without source rights.
- **BK-008 Case archive:** identify positive, failed, non-event and matched-control cases needed for volatility-state interpretation; no new empirical test by default.
- **BK-009 Independent validation:** adversarially inspect target leakage, distribution assumptions, breaks, persistence interpretation, calibration and reviewer independence. Remains NOT TESTED until genuinely separate reviewer evidence exists.
- **BK-010 Synthesis:** integrate ARCH/GARCH with ARIMA/ETS/HAR candidates and unresolved contradictions; no doctrine acceptance.

## 4. Task record schema
Use the shared schema in `BOOK_DERIVED_HYPOTHESIS_TASK_QUEUE_v0.1.md`: task_id, parent_task_id, role, source_refs, doctrine/hypothesis IDs, scope, required_data, source_rights_status, data_quality_gate, cutoff, target, controls, evaluation, multiple-testing plan, falsification, alternatives, evidence_grade, execution_status, artifacts, reviewer and limitations. Unknown values remain UNKNOWN/NOT TESTED.

## 5. Hypotheses
VOL-H1–H8 are OPEN / NOT TESTED. Do not promote any to accepted doctrine or signal. Do not infer that the 2026 paper's sample ranking transfers to our universe.

## 6. Rights and execution boundary
Existing GitHub rights ledger is authoritative for current project decisions. This packet grants no permission and changes no STOP/HOLD/NO-GO status. No data acquisition, fitting, forecasting, backtesting or strategy design. No OKX changes.

## 7. Agent execution honesty
Packet storage is staged context only. Do not report a role as RUNNING or COMPLETE without a real, separately inspectable execution artifact. BK-009 cannot self-review its own originating work.
