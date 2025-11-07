#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

python3 -m venv .venv || python -m venv .venv
source .venv/bin/activate || source .venv/Scripts/activate

pip install --upgrade pip
pip install -r backend/requirements.txt

pushd backend > /dev/null
export PYTHONPATH="$PWD"
nohup uvicorn app.main:app --host 0.0.0.0 --port 8000 > backend.log 2>&1 &
BACKEND_PID=$!
popd > /dev/null

pushd frontend > /dev/null
if ! command -v npm >/dev/null 2>&1; then
  echo "npm is required to run the frontend. Install Node.js." >&2
  kill $BACKEND_PID || true
  exit 1
fi
npm install
nohup npm run dev > frontend.log 2>&1 &
FRONTEND_PID=$!
popd > /dev/null

echo "Backend running on http://localhost:8000 (PID $BACKEND_PID)"
echo "Frontend running on http://localhost:5173 (PID $FRONTEND_PID)"
echo "Tail logs: tail -f backend/backend.log frontend/frontend.log"


