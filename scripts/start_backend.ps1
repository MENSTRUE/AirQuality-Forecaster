$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $root
if (-not (Test-Path '.venv\Scripts\python.exe')) { throw 'Venv missing. Run INSTALL_DAY45_FULLSTACK.ps1 first.' }
& '.\.venv\Scripts\python.exe' -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
