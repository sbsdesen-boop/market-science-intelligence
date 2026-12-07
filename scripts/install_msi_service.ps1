param([string]$TaskName = "MSI-Research-Worker-Supervisor", [int]$PollSeconds = 5)
$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot
$Python = Join-Path $RepoRoot ".venv\Scripts\python.exe"
$Config = Join-Path $RepoRoot "config\worker-identities.local.json"
$Database = Join-Path $RepoRoot "runtime_state\msi.sqlite"
$StateDir = Join-Path $RepoRoot "runtime_state"
if (-not (Test-Path $Python)) { throw "Python environment missing. Run scripts\bootstrap_local_runtime.ps1 first." }
if (-not (Test-Path $Config)) { throw "Local worker config missing. Run bootstrap and review the config first." }
New-Item -ItemType Directory -Force -Path $StateDir | Out-Null
$Arguments = "-m runtime.supervisor --db `"$Database`" --config `"$Config`" --state-dir `"$StateDir`" --poll-seconds $PollSeconds"
$Action = New-ScheduledTaskAction -Execute $Python -Argument $Arguments -WorkingDirectory $RepoRoot
$Trigger = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
$Settings = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -ExecutionTimeLimit ([TimeSpan]::Zero) -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 1) -StartWhenAvailable
$Principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Principal $Principal -Description "MSI local research queue supervisor; no trading capability." -Force | Out-Null
Start-ScheduledTask -TaskName $TaskName
Write-Host "MSI background supervisor registered and start requested."
Write-Host "Starts at this Windows user's logon and restarts after process failure."
Write-Host "Status: runtime_state\service-status.json"
Write-Host "Logs: runtime_state\logs\supervisor.log"
