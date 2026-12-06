# Workflow Crosswalk — WF-MR-001 and WF-2026-001 v0.2

**Status:** Scope-level relationship established from Operating Pack v0.2; original WF-MR-001 pilot coverage report still not inspected.
**Prepared:** 2026-12-07 UTC

## Source evidence reviewed

### Momentum_Radar_Ozel_Ajanlar_Operating_Pack_v0.2.docx
The accessible Operating Pack defines the first pilot, WF-MR-001, as a **read-only Binance Vision file-level audit** covering:
- File-level availability.
- Checksum and correction history.
- Historical symbol and delisting coverage.
- Terms/use-condition review.
- No large/bulk data download.

The same document sets an intended workflow sequence: Orchestrator scope/dependencies; Knowledge & Data Provenance source/terms state; Market Universe & OHLCV limited date-file and instrument-lifecycle audit; Independent Validation; Orchestrator report/decision. If a separate reviewer is unavailable, the validation block remains.

This establishes the documented intended scope and guardrails, not the pilot's actual execution results.

### WF-2026-001 repository records
WF-2026-001 is a separate feasibility workflow pairing permitted public-attention observations with crypto market data. Its hypothesis/experiment references are HYP-2026-001 and EXP-2026-001. Its task ledger is human-supervised role emulation; production agents are not running. Its market contract is a draft, with only a limited one-asset/four-day BTC provider smoke test documented. It does not authorize modeling or a whole-market scan.

## Original WF-MR-001 execution report: still missing
A prior archive inventory mentions a WF-MR-001 pilot coverage report, but the actual report body, canonical record ID, artifact hash, execution dates, file-level results, row counts, checksum outcomes, correction history and reviewer outcome are not available in the currently readable repository or uploaded documents. No execution result or completion status is inferred from the Operating Pack's planned scope.

## Relationship decision
Keep WF-MR-001 and WF-2026-001 as **separate workflow records**.

- WF-MR-001: Binance Vision source/file coverage, historical instrument lifecycle, checksums/corrections and terms audit; read-only; no bulk download.
- WF-2026-001: public-attention/market-data pairing feasibility; separate hypothesis, experiment, market contract and task ledger.
- Possible shared layer: normalized, provenance-preserving OHLCV evidence artifacts, only where source rights and acquisition authorization permit.

Shared data does not merge workflow ownership, objectives, hypotheses, acceptance criteria, status or task IDs.

## Required reconciliation fields when the original WF-MR-001 report is available
Canonical workflow ID/title; source artifact path/version/date/SHA-256; execution dates; objective/scope/universe/interval/UTC conventions; Binance Vision file paths and periods; source/provider IDs, venue, market type, instrument and quote currency; terms state and acquisition authorization; file availability; expected/observed checksums; correction/revision history; symbol/delist coverage; sample dates/row counts/missingness/quality checks; outputs/archive IDs; status/acceptance criteria; overlaps/conflicts/non-overlaps with WF-2026-001.

## Linking rule
Use explicit related_workflow_ids and shared_artifact_ids; never reuse one workflow's task IDs as another's. Each workflow retains its own ledger and review gate. Shared OHLCV artifacts are referenced by immutable artifact ID, SHA-256 and source manifest.

## Current decision
- WF-MR-001: documented scope known; execution outcome **NOT VERIFIED**; relationship status `scope_known_execution_report_pending`.
- WF-2026-001: remains its own feasibility workflow.
- No merge and no status transfer.
- Reopen this crosswalk only when the original WF-MR-001 execution report is ingested and hashed.
