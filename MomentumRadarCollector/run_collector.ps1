$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
New-Item -ItemType Directory -Path ".\logs" -Force | Out-Null
$log = Join-Path $PSScriptRoot "logs\collector_console.log"
"[$(Get-Date -Format o)] wrapper start" | Out-File -FilePath $log -Append -Encoding utf8
if (Get-Command py -ErrorAction SilentlyContinue) { $pyexe = "py" }
elseif (Get-Command python -ErrorAction SilentlyContinue) { $pyexe = "python" }
else { "PYTHON YOK" | Out-File $log -Append -Encoding utf8; exit 9009 }
& $pyexe -3 .\collector.py *>> $log
$rc1 = $LASTEXITCODE
"collector exit=$rc1" | Out-File $log -Append -Encoding utf8
if ($rc1 -ne 0) { exit $rc1 }
& $pyexe -3 .\forecast_loop.py *>> $log
$rc2 = $LASTEXITCODE
"forecast exit=$rc2" | Out-File $log -Append -Encoding utf8
if ($rc2 -ne 0) { exit $rc2 }
$ErrorActionPreference = "Continue"
$repo = "E:\Kripto_Projeleri\MSI"
& git -C $repo add MomentumRadarCollector/logs/ *>> $log
& git -C $repo commit -m "Motor1 auto-commit grid run" *>> $log
& git -C $repo rebase --abort *>> $log
& git -C $repo -c rebase.autostash=true pull origin main --rebase *>> $log
& git -C $repo push origin HEAD:main *>> $log
"git push exit=$LASTEXITCODE" | Out-File $log -Append -Encoding utf8
"[$(Get-Date -Format o)] wrapper end" | Out-File $log -Append -Encoding utf8
exit 0