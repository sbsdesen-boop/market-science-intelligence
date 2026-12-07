$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

if (-not (Test-Path ".venv")) {
    py -3.12 -m venv .venv
}

$Python = Join-Path $RepoRoot ".venv\Scripts\python.exe"
& $Python -m pip install --upgrade pip
& $Python -m pip install -r requirements-dev.txt

New-Item -ItemType Directory -Force -Path "runtime_state" | Out-Null
if (-not (Test-Path "config/worker-identities.local.json")) {
    Copy-Item "config/worker-identities.example.json" "config/worker-identities.local.json"
}

Write-Host "MSI local supervised runtime prepared."
Write-Host "Edit config/worker-identities.local.json if you change local worker IDs."
Write-Host "No background service or scheduler has been installed."
