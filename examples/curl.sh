#!/usr/bin/env bash
# Save a memory, search for it, and list your memory tags with the Postaira REST API.
#
# Usage:
#   export POSTAIRA_API_KEY=PASTE_YOUR_KEY_HERE   # from Settings > Connected AI tools > Create API key
#   bash examples/curl.sh
#
# The key needs memory write access that covers the tag below (the default, "All memories", does).
set -euo pipefail

: "${POSTAIRA_API_KEY:?Set POSTAIRA_API_KEY to an API key from Settings > Connected AI tools}"
BASE="${POSTAIRA_BASE_URL:-https://member.postaira.com/api/agent/v1}"
AUTH="Authorization: Bearer ${POSTAIRA_API_KEY}"

echo "== Save a memory"
curl -sS --fail-with-body "$BASE/memories" \
  -H "$AUTH" \
  -H "Content-Type: application/json" \
  -d '{"content": "Prefers status updates as three bullet points.", "tags": ["#work#updates"], "stage": "long"}'
echo

echo "== Search (keyword and meaning)"
# -G with --data-urlencode puts the parameters in the query string and encodes "#" as %23.
curl -sS --fail-with-body -G "$BASE/search" \
  -H "$AUTH" \
  --data-urlencode "q=how should status updates look" \
  --data-urlencode "tags=#work" \
  --data-urlencode "limit=5"
echo

echo "== List memory tags"
curl -sS --fail-with-body "$BASE/tags" -H "$AUTH"
echo
