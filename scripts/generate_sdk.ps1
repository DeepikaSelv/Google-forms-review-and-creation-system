Param(
  [string]$ApiUrl = "http://localhost:8000/openapi.json"
)

$RootDir = Split-Path -Parent $PSScriptRoot
$OutDir = Join-Path $RootDir "sdk/python"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

if (-not (Get-Command npx -ErrorAction SilentlyContinue)) {
  Write-Error "npx is required. Please install Node.js >= 16."
  exit 1
}

npx --yes @openapitools/openapi-generator-cli generate `
  -g python `
  -i $ApiUrl `
  -o $OutDir `
  --additional-properties packageName=forms_review_sdk

Write-Host "SDK generated at $OutDir"


