#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
API_URL="http://localhost:8000/openapi.json"
OUT_DIR="$ROOT_DIR/sdk/python"

mkdir -p "$OUT_DIR"

if ! command -v npx >/dev/null 2>&1; then
  echo "npx is required to run openapi-generator. Please install Node.js >= 16." >&2
  exit 1
fi

npx --yes @openapitools/openapi-generator-cli generate \
  -g python \
  -i "$API_URL" \
  -o "$OUT_DIR" \
  --additional-properties=packageName=forms_review_sdk

echo "SDK generated at $OUT_DIR"


