# Windows PowerShell setup. Usage:  powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
# Optional: pass -Python "py -3.11"
param([string]$Python = "py -3.11")
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

if (-not (Test-Path ".venv")) { Invoke-Expression "$Python -m venv .venv" }
& .\.venv\Scripts\python.exe -m pip install --upgrade pip wheel
& .\.venv\Scripts\pip.exe install -r requirements.txt
& .\.venv\Scripts\pip.exe check
& .\.venv\Scripts\python.exe scripts\verify_environment.py
Write-Host "Activate later with:  .\.venv\Scripts\Activate.ps1"
