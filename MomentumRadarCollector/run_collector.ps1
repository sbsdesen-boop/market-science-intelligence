$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
if (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 .\collector.py
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    & python .\collector.py
} else {
    throw "Python 3 bulunamadi."
}
if ($LASTEXITCODE -ne 0) { throw "Collector hata koduyla sonlandi: $LASTEXITCODE" }

& py -3 .\forecast_loop.py
if ($LASTEXITCODE -ne 0) { throw "Forecast loop hata koduyla sonlandi: $LASTEXITCODE" }
