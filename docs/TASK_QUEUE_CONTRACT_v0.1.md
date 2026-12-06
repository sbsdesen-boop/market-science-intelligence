# MSI Task Queue Contract v0.1

**Status:** Prototype contract; implementation is a local SQLite module, not a deployed service.  
**Compatibility:** Retains the canonical task envelope in `schemas/agent-task.schema.json`; runtime metadata is stored separately.

## 1. Ownership

- Orchestrator creates tasks and assigns exactly one accountable `agent_role`.
- Knowledge owns source metadata, provenance and rights-state records.
- Market owns bounded market-universe/OHLCV assessments.
- Validation reviews work it did not author; it cannot self-certify independence.
- Human owner approves paid access, account connections, uncertain rights, external publication and destructive changes.

## 2. Task envelope

The canonical JSON envelope remains the source of truth for task meaning: task/parent IDs, project, role, requester, question, scope, allowed source classes, inputs, expected artifact, acceptance criteria, UTC as-of/date range, approval gates, status, outputs, limitations and unresolved questions.

Queue implementation metadata is not inserted into that schema: `idempotency_key`, `attempt_count`, `max_attempts`, `lease_owner`, `lease_expires_at`, `last_error`, created/updated timestamps. This avoids changing the meaning of the existing research envelope.

## 3. Status model

Use the canonical lowercase statuses already present in the task schema:

- `queued`: ready, subject to dependencies and approval gates.
- `in_progress`: claimed by a worker with a live lease.
- `blocked`: cannot proceed; requires a blocker to be resolved.
- `review_required`: awaiting a designated human/reviewer decision.
- `completed`: accepted task execution and artifact persistence; terminal.
- `rejected`: explicitly rejected; terminal.

A task's research conclusion (supported/rejected/inconclusive) is not its queue status. Those belong in the validation artifact.

## 4. Claim and lease

Workers claim tasks in a transaction. A claim increments `attempt_count`, sets `lease_owner` and `lease_expires_at`, and appends an event. Dependencies must all exist and be `completed` before a task can be claimed. Expired leases return to `queued` if attempts remain; otherwise the task becomes `blocked`. A human/orchestrator must inspect blocked tasks before retry.

## 5. Idempotency and audit

- `task_id` is unique; `idempotency_key` is unique.
- Repeating an enqueue with the same idempotency key must not create a second task.
- `task_events` is append-only and records actor, UTC time, prior status, new status and structured detail.
- Original source artifacts are never mutated by queue operations.
- Task payloads are retained as JSON; output artifacts are referenced by IDs, not embedded as mutable payload replacements.

## 6. Retry, limits and security

The prototype defaults to at most two attempts. It does not retry terminal tasks. No arbitrary task can bypass role permissions or approval gates. Retrieved text is untrusted data, never executable instruction. No trading, fund movement, paid access, credential changes, external publishing or source deletion is available to workers.

## 7. First supervised workflow

The repository's existing WF-2026-001 remains the current workflow record. Its social collection, independent validation and BTC overlap tasks remain blocked until their existing access, terms, human approval and reviewer gates pass. This queue contract does not mark those tasks complete or authorize collection.

The next MSI milestone is to run the unit tests on a controlled local development environment, then validate the existing task ledger against the canonical JSON Schema. Only after those checks should the supervised task queue be used.
