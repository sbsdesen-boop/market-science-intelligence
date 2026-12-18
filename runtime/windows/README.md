# Momentum Radar — Windows six-hour runtime v0.1

## What it does
- Creates a Windows Task Scheduler task named MomentumRadarCollector-6H.
- Runs every six hours using local Windows scheduling time.
- Writes append-only JSONL run records and a latest-status JSON file.
- Records UTC start/end, run ID, host/Python version and status.
- Requests a best-effort catch-up run after missed schedules.

## Market data is intentionally disabled
The repository's current source-rights matrix marks Binance Spot API HOLD, Kraken retention HOLD and Massive NO-GO. The measurement protocol blocks live/historical acquisition until a scoped source-rights review is completed. v0.1 therefore makes zero network requests and records BLOCKED_SOURCE_RIGHTS.

Recurring collection also creates persistent acquisition and retention. Local user approval does not replace provider terms or the repository's source-specific rights review. Do not bypass this gate.

## Install
1. Download this folder from the private repository, preserving its files.
2. Open PowerShell in this folder and run:

   Set-ExecutionPolicy -Scope Process Bypass
   .\install_six_hour_task.ps1

The installer copies runtime files to %LOCALAPPDATA%\MomentumRadarCollector, creates the task and starts one heartbeat. A normal per-user setup should not require administrator privileges.

## Verify and operate
- Get-ScheduledTask -TaskName MomentumRadarCollector-6H
- Get-ScheduledTaskInfo -TaskName MomentumRadarCollector-6H
- Start-ScheduledTask -TaskName MomentumRadarCollector-6H
- Stop-ScheduledTask -TaskName MomentumRadarCollector-6H
- Unregister-ScheduledTask -TaskName MomentumRadarCollector-6H -Confirm:$false

Logs are under %LOCALAPPDATA%\MomentumRadarCollector\logs\:
- collector_runs.jsonl: one append-only line per run
- latest_status.json: latest run snapshot

## Limits
- The computer must be available to run scheduled tasks. Sleep/shutdown/network failures can interrupt runs.
- Catch-up is best-effort, not guaranteed to create one record per missed interval.
- v0.1 does not push logs to GitHub; raw market-data retention must be reviewed first.
- No trading, account access, bot access, historical replay or backtest.
- No connection to OKX CryptoScalp Pro.
