param([string]$InstallPath = "$env:LOCALAPPDATA\MomentumRadarCollector")
$ErrorActionPreference = "Stop"
$Source = $PSScriptRoot
New-Item -ItemType Directory -Force -Path $InstallPath | Out-Null
Copy-Item -LiteralPath (Join-Path $Source "collector.py") -Destination $InstallPath -Force
Copy-Item -LiteralPath (Join-Path $Source "run_collector.ps1") -Destination $InstallPath -Force
if (-not (Get-Command py -ErrorAction SilentlyContinue) -and -not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python 3 bulunamadi. Once Python 3 kurun."
}
$TaskName = "MomentumRadarCollector-6H"
$Runner = Join-Path $InstallPath "run_collector.ps1"
$Action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$Runner`""
$Trigger = New-ScheduledTaskTrigger -Daily -At "00:00"
$Trigger.RepetitionInterval = (New-TimeSpan -Hours 6)
$Trigger.RepetitionDuration = (New-TimeSpan -Days 1)
$Settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$Principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Principal $Principal -Description "Momentum Radar six-hour audit heartbeat; market data disabled pending rights review." -Force | Out-Null
Write-Host "Task created: $TaskName"
Write-Host "Install path: $InstallPath"
Write-Host "Schedule: every six hours, local Windows time."
Write-Host "Market data remains disabled by source-rights gate."
Start-ScheduledTask -TaskName $TaskName
Start-Sleep -Seconds 3
Get-ScheduledTaskInfo -TaskName $TaskName | Format-List LastRunTime,LastTaskResult,NextRunTime
