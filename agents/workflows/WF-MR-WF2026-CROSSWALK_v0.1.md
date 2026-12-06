# Workflow Crosswalk — WF-MR-001 and WF-2026-001 v0.1

**Status:** Provisional relationship map; WF-MR-001 source artifact not yet inspected.
**Prepared:** 2026-12-07 UTC

## Confirmed from accessible repository records
- WF-2026-001 is a feasibility workflow pairing authorized public-attention observations with crypto market data.
- Its hypothesis/experiment references are HYP-2026-001 and EXP-2026-001.
- Its task ledger is human-supervised role emulation; production agents are not running.
- Its market contract is a draft, with only a one-asset/four-day BTC provider smoke test documented.
- It does not authorize modeling or a whole-market scan.

## WF-MR-001 status
A prior archive inventory mentions a WF-MR-001 pilot coverage report, but its contents and canonical record ID are not available in currently readable repository materials. Scope, dates, source IDs, acceptance criteria and status remain unverified.

## Provisional relationship
Treat WF-MR-001 and WF-2026-001 as SEPARATE workflow records until the WF-MR-001 source report is ingested and reconciled. The only proposed shared layer is a normalized, provenance-preserving OHLCV evidence layer. Shared data does not merge ownership, objectives, hypotheses, acceptance criteria or completion status.

## Required reconciliation fields
Capture canonical workflow ID/title; source artifact path/version/date/SHA-256; objective/scope/universe/interval/UTC conventions; source/provider IDs, venue, market type, instrument and quote currency; rights state and acquisition authorization; sample dates, row counts, missingness and quality checks; outputs and archive IDs; status/acceptance criteria; overlaps, conflicts and explicit non-overlaps with WF-2026-001.

## Linking rule
Use explicit related_workflow_ids and shared_artifact_ids; never reuse one workflow's task IDs as another's. Each workflow retains its own ledger and review gate. Shared OHLCV artifacts are referenced by immutable artifact ID, SHA-256 and source manifest.

## Current decision
No merge and no status transfer. WF-MR-001 remains relationship_pending_source_inspection; WF-2026-001 remains its own feasibility workflow. Update only after WF-MR-001 source is inspected.