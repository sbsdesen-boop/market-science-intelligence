# MSI Continuous Local Worker Service — Windows

Status: continuous local supervisor implementation; deployment is operator-installed.

## What it does
- Starts at the configured Windows user's logon through Task Scheduler.
- Polls the durable SQLite queue and invokes the existing role-scoped worker engine.
- Runs only deterministic, explicitly registered handlers from runtime/handlers.py.
- Writes rotating logs to runtime_state/logs/supervisor.log and heartbeat/status to runtime_state/service-status.json.
- Uses Task Scheduler IgnoreNew to prevent overlapping instances and restarts after process failure.

## Install
From the repository root in PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\bootstrap_local_runtime.ps1
# Review config/worker-identities.local.json before enabling the service.
.\scripts\install_msi_service.ps1
```

This is a background supervisor registered in Windows Task Scheduler, not a Windows Service registered with the Service Control Manager. It starts when this Windows user logs on and stops when the user logs out. It is not running on the user's computer until the install script has been executed there.

## Inspect and stop
- Status: runtime_state\service-status.json
- Logs: runtime_state\logs\supervisor.log
- Stop/uninstall: .\scripts\stop_msi_service.ps1
- One-sweep smoke test: .\.venv\Scripts\python.exe -m runtime.supervisor --once

## Security and research boundaries
- One host and one local SQLite database; not a distributed queue.
- Three logical roles are configured locally. OS-level identity/process isolation is not proven.
- Current handlers are deterministic and metadata-focused. No LLM/model adapter, autonomous task planner, arbitrary web access, or external OHLCV ingestion is enabled.
- Tasks must already exist in the queue; the supervisor does not invent research tasks.
- Validation PASS is limited to the checks implemented by the Validation handler; it is not proof of semantic truth.
- No trading, order placement, exchange credentials, or OKX CryptoScalp Pro integration exists.

Keep the PC powered on and the configured Windows user logged in. Monitor heartbeat and logs. Investigate blocked, rejected, review_required, or missing-evidence outcomes; never bypass validation gates.
