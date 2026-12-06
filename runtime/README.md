# MSI SQLite Task Queue Prototype

This is a minimal, standard-library-only prototype for the MSI task envelope already defined in `schemas/agent-task.schema.json`.

## Scope

- Persists task envelope JSON and queue-managed metadata in SQLite.
- Enforces unique idempotency keys and task IDs.
- Claims queued tasks transactionally with a worker lease.
- Honors task dependencies (all dependencies must be completed).
- Records every status transition in append-only `task_events`.
- Recovers expired leases to `queued` while attempts remain, otherwise `blocked`.

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

No third-party dependencies are required.

## Important limitations

This is not a deployed multi-agent runtime. It has no worker process, scheduler, API, authentication, secret management, multi-host locking guarantee, metrics, or human approval UI. It does not call models or data providers. The caller must validate the task envelope against `schemas/agent-task.schema.json` before enqueueing. Human approval gates remain external and must be enforced by the orchestrator before any gated action.

SQLite WAL and `BEGIN IMMEDIATE` provide local-process coordination suitable for a single-host supervised pilot, not a distributed queue.
