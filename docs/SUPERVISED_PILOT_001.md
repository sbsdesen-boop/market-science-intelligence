# MSI Supervised Pilot 001 — Queue and Contract Dry Run

**Mode:** Metadata-only queue plumbing dry run.  
**Scientific status:** No market hypothesis tested; no OHLCV or social data collected.  
**Approval:** No paid access, account connection, bulk download or external publication.

## Objective

Verify that the common MSI task envelope can be validated, routed to Knowledge/Market/Validation role boundaries, persisted in SQLite, and held at a human review gate without representing a review as complete.

## Inputs

- Canonical schema: `schemas/agent-task.schema.json`
- Existing workflow ledger: `agents/workflows/WF-2026-001-task-ledger.json`
- Queue: `runtime/task_queue.py`
- Role boundaries: `runtime/role_contracts.py`

## Runbook

1. Validate all existing ledger tasks against the JSON Schema.
2. Run the SQLite and role-contract unit tests.
3. Enqueue one bounded metadata-only task for Knowledge and one bounded contract-review task for Market.
4. Complete those queue plumbing steps only after their artifact references are recorded.
5. Route the Validation task to `review_required`; do not mark it complete until a distinct reviewer identity records a signed review artifact.

## Acceptance criteria

- Existing ledger tasks pass Draft 2020-12 JSON Schema validation.
- All unit tests pass in CI.
- Role permissions reject data collection by Knowledge and self-validation by Market.
- Queue task state and canonical payload state remain synchronized.
- Validation cannot self-certify; same author/reviewer identity is rejected.
- No data collection or rights approval is inferred from a successful software test.

## Stop condition

The independent review gate remains open until a reviewer distinct from the author is assigned and records the review. A model/session cannot claim independence by switching role labels.
