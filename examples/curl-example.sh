#!/usr/bin/env bash
set -euo pipefail

: "${API_BASE_URL:?Set API_BASE_URL}"
: "${API_KEY:?Set API_KEY}"
: "${MODEL_ID_FROM_YOUR_CONSOLE:?Set MODEL_ID_FROM_YOUR_CONSOLE}"

curl --fail-with-body "${API_BASE_URL%/}/chat/completions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"${MODEL_ID_FROM_YOUR_CONSOLE}\",
    \"messages\": [
      {\"role\": \"user\", \"content\": \"Say hello in one sentence.\"}
    ]
  }"
