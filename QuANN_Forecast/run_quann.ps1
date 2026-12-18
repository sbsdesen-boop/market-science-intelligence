$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
New-Item -ItemType Directory -Path ".\logs" -Force | Out-Null
& py -3 .\main.py *>> ".\logs\quann_console.log"
exit $LASTEXITCODE
