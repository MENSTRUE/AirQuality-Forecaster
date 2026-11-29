$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$be = Join-Path $PSScriptRoot 'start_backend.ps1'
$fe = Join-Path $PSScriptRoot 'start_frontend.ps1'
Start-Process powershell.exe -ArgumentList @('-NoExit','-ExecutionPolicy','Bypass','-File',"`"$be`"") -WorkingDirectory $root
Start-Process powershell.exe -ArgumentList @('-NoExit','-ExecutionPolicy','Bypass','-File',"`"$fe`"") -WorkingDirectory $root
Write-Host 'Frontend: http://127.0.0.1:5173  Backend docs: http://127.0.0.1:8000/docs'
