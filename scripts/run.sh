#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."

if [[ ! -x .venv/bin/python || ! -x frontend/node_modules/.bin/next ]]; then
    echo "Run make setup first." >&2
    exit 1
fi

cleanup() {
    trap - INT TERM
    for pid in "${api:-}" "${web:-}"; do
        if [[ -n "$pid" ]]; then
            kill "$pid" 2>/dev/null || true
        fi
    done
    wait || true
}
trap cleanup EXIT
trap 'exit 0' INT TERM

(cd backend && export PYTHONPATH="../hackathon/code" && exec ../.venv/bin/python -m uvicorn app.main:app --env-file .env --port 8000) &
api=$!
(cd frontend && unset GEMINI_API_KEY GOOGLE_API_KEY && exec node_modules/.bin/next dev -H 127.0.0.1 -p 3000) &
web=$!
echo "UI http://localhost:3000   API http://localhost:8000   Ctrl+C stops both."
wait -n "$api" "$web"
