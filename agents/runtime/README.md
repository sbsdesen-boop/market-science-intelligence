# MSI Supervised Agent Queue v1

**Status:** Initial supervised pilot queue. This is not a persistent autonomous multi-agent service.

## Purpose
Provide a durable, version-controlled task ledger so the documented MSI roles can begin bounded work with explicit ownership, dependencies, acceptance criteria, provenance, and review gates.

## Operating mode
- The orchestrator assigns tasks and records state transitions.
- Specialist roles are invoked as supervised work units; they are not independent persistent model processes.
- Every task has one accountable role and a stable task ID.
- Outputs must be committed as artifacts or recorded as blocked with a reason.
- A task cannot be marked completed until its acceptance criteria are evidenced.
- Validation must be performed by a role/person different from the originating analyst. If this cannot be arranged, record `NOT TESTED` and keep the gate blocked.
- No trading, paid access, credential changes, external publication, destructive writes, or bulk data acquisition.

## Queue layout
- `agents/runtime/queue/*.json`: task records
- `agents/runtime/EXECUTION_LOG.md`: append-only execution and handoff log
- `schemas/agent-queue.schema.json`: queue record contract

## Status lifecycle
`queued -> in_progress -> review_required -> completed`
Alternative terminal/blocking states: `blocked`, `rejected`.

Every state transition must record UTC timestamp, actor/role, reason, and evidence/artifact reference. Do not overwrite historical execution entries.

## First pilot: WF-MR-001
Read-only Binance Vision archive/source audit:
1. Orchestrator confirms scope and dependency graph.
2. Knowledge role records source identity, retrieval route, terms/rights status and evidence.
3. Market role checks file-level discoverability, symbol/date coverage metadata and correction/checksum signals without bulk downloading.
4. Independent validation checks reproducibility and claims.
5. Orchestrator records outcome and next gate.

## Boundaries
This queue does not merge MSI with Momentum Radar or OKX CryptoScalp Pro. Research outputs may be referenced across projects only through explicit, reviewed handoffs. No code, parameters, thresholds, logs, or execution workflows in those projects may be changed by this runtime.


## Parallel research pilot

See `PARALLEL_PILOT_V1.md` and `.github/workflows/msi-parallel-agent-pilot.yml`.
The workflow creates separate Knowledge and Technical Science draft jobs in parallel, then a dependent Validator draft job. It is manual-only and does not constitute persistent production workers. Do not run before confirming the `OPENAI_API_KEY` secret and provider-side spend controls.
