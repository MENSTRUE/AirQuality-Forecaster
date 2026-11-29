$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath (Join-Path $root 'frontend')
if (-not (Test-Path 'node_modules')) { throw 'node_modules missing. Run INSTALL_DAY45_FULLSTACK.ps1 first.' }
& npm.cmd run dev
