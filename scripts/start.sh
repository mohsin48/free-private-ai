#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
command -v python3 >/dev/null || { echo "Python 3 is required."; exit 1; }
command -v ollama >/dev/null || { echo "Install Ollama from https://ollama.com/download"; exit 1; }
PHONE_MODE=0
PORT="${PORT:-8080}"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --phone) PHONE_MODE=1; shift ;;
    --port) PORT="$2"; shift 2 ;;
    *) echo "Unknown option: $1"; exit 2 ;;
  esac
done
if ! curl -fsS http://127.0.0.1:11434/api/tags >/dev/null 2>&1; then
  echo "Warning: Ollama is not responding. Start its service before chatting."
fi
export PHONE_MODE PORT
exec python3 app.py
