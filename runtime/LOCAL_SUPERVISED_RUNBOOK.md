# MSI Local Supervised Runtime — Windows Runbook v0.1

Date: 2026-12-07
Status: prototype instructions; execute only after the PR stack is reviewed and merged or checked out locally.

## 1. Prepare

From the repository root in PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\bootstrap_local_runtime.ps1
```

The bootstrap creates a Python 3.12 virtual environment, installs development dependencies, creates `runtime_state`, and copies the worker identity example to a local config file. The local identity file is not committed.

## 2. Create a task

Save a task envelope as a JSON file that conforms to `schemas/agent-task.schema.json`. For example:

```powershell
.\.venv\Scripts\python.exe scripts\enqueue_task.py `
  --db runtime_state\msi.sqlite `
  --task tasks\example-source-retrieval.json `
  --idempotency-key MSI-SOURCE-RETRIEVAL-001
```

The enqueue command validates the task against the canonical JSON Schema before inserting it. Reusing an idempotency key is rejected by SQLite.

## 3. Run exactly one task

```powershell
.\scripts\run_worker_once.ps1 -WorkerId knowledge-worker
.\scripts\run_worker_once.ps1 -WorkerId validation-worker
.\scripts\run_worker_once.ps1 -WorkerId market-worker
```

Each invocation claims at most one eligible task. A worker only claims tasks assigned to its configured role. Artifacts are stored in SQLite with SHA-256 and provenance. Research outputs move to `review_required`; Validation review is a separate task and a distinct identity.

## 4. Handoff

A child task must specify the next role. Use the handoff command only after the parent task is completed with a latest independent PASS review:

```powershell
.\.venv\Scripts\python.exe scripts\enqueue_handoff.py `
  --db runtime_state\msi.sqlite `
  --parent-task-id TASK-PARENT-001 `
  --child-task tasks\market-followup.json `
  --idempotency-key MSI-HANDOFF-001
```

The helper adds `parent_task_id` as lineage and `depends_on_task_ids` as an execution dependency. A parent that is still pending, rejected, blocked, or missing a PASS review cannot be handed off.

## 5. Current limits

- One task per process invocation; no scheduler, daemon, persistent background worker, or real-time monitoring.
- Worker roles are read from an operator-controlled local JSON config. This is not cryptographic authentication or OS-level isolation.
- Run each role under a separate OS account/container if stronger local separation is required.
- No model adapter, external source fetcher, credentials manager, or automatic web ingestion is enabled.
- The Knowledge library currently searches local source metadata only; it does not download full text.
- Validation currently checks artifact integrity, provenance structure, acceptance-criteria coverage and evidence-reference presence. It does not authenticate external sources or establish semantic truth.
- No live trading, order generation, or OKX bot integration.

## 6. Operator sequence

1. Inspect the task envelope and its allowed source classes.
2. Enqueue with a unique idempotency key.
3. Run the assigned worker once.
4. Inspect the artifact and audit events.
5. Enqueue a Validation task with exact criteria and evidence references.
6. Run the Validation worker under a different worker identity.
7. Only after PASS, create the next role task with the handoff command.
8. Stop and investigate any FAIL, NOT_TESTED, blocked, or missing-evidence outcome.

Do not describe this prototype as continuously autonomous. It is a locally supervised, one-task-at-a-time runtime.
