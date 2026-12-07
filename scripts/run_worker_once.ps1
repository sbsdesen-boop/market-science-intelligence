param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("knowledge-worker", "market-worker", "validation-worker")]
    [string]$WorkerId,
    [string]$Database = "runtime_state/msi.sqlite",
    [string]$Config = "config/worker-identities.local.json"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

$Python = Join-Path $RepoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    throw "Virtual environment missing. Run scripts/bootstrap_local_runtime.ps1 first."
}

& $Python -m runtime.worker --db $Database --worker-id $WorkerId --config $Config
if ($LASTEXITCODE -ne 0) {
    throw "Worker returned exit code $LASTEXITCODE"
}
