$ErrorActionPreference = 'Stop'

$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Test-Path ".venv")) {
  python -m venv .venv
}
& .\.venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install -r .\backend\requirements.txt

Push-Location backend
$env:PYTHONPATH = (Get-Location).Path
Start-Process -FilePath python -ArgumentList "-m","uvicorn","app.main:app","--host","0.0.0.0","--port","8000" -NoNewWindow
Pop-Location

Push-Location frontend
if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
  Write-Error "npm is required to run the frontend. Install Node.js."
  exit 1
}
npm install
Start-Process -FilePath npm -ArgumentList "run","dev" -NoNewWindow
Pop-Location

Write-Host "Backend running on http://localhost:8000"
Write-Host "Frontend running on http://localhost:5173"


