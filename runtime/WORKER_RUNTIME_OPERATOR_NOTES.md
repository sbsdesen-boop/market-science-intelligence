# Supervised Worker Runtime — Operator Notes

Status: prototype / supervised execution only.

## Current implementation
- SQLite task queue uses transactional claiming, dependency checks, leases, bounded attempts and append-only events.
- claim_next(db, worker_id, worker_role) filters the queue by assigned role. Role names are checked against runtime/role_contracts.py.
- runtime/worker.py provides a one-task execution engine. A deployment must inject an explicit allowlisted handler registry into run_once.
- Worker output is stored as an immutable artifact with SHA-256 and provenance, then moves to review_required.
- accept_review requires the validation role, a separate reviewer identity, a decision and evidence before a task can become completed.
- Direct transition to completed is prohibited.

## Important security boundary
This is not yet a production identity system. The worker_id and role supplied to the Python API are trusted only when the process is launched under an operator-controlled local configuration and OS account. The repository code does not yet provide cryptographic worker authentication, process/container isolation, secret management, or a remotely hosted model adapter. Do not expose the SQLite database or worker process to untrusted callers.

The CLI currently registers no handlers by default. It will not execute arbitrary task instructions. To enable a task type, a maintainer must review and register a deterministic handler in the deployment layer, then test the task against the role contract. A language-model adapter is a separate integration and must have prompt-injection boundaries, tool allowlists, budget limits and audit logs before use.

## Local supervised test
1. Use Python 3.12.
2. Run python -m unittest discover -s tests -v.
3. Create a local SQLite DB and enqueue a task with agent_role, task_type, as_of_utc, expected artifact and acceptance criteria.
4. Launch a worker only with an operator-controlled worker identity config.
5. Inspect task events, artifact hash and provenance.
6. Run independent validation with a distinct worker identity and role validation.
7. Only PASS may produce completed; FAIL becomes rejected; NOT_TESTED remains blocked.

No task may access or modify OKX CryptoScalp Pro. No trading or order execution is implemented.
