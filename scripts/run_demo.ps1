param([int]$Port = 8080)
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location "$projectRoot/backend"
python -m uvicorn app.main:app --reload --port $Port
