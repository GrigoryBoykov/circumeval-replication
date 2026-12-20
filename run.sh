#!/bin/bash
set -u
TASK="$1"
MODEL="${2:-sonnet}"
PROMPT="${3:-plain}"
TIMEOUT_SEC="${TIMEOUT_SEC:-900}"
ROOT="$(cd "$(dirname "$0")" && pwd)"
OUT="$ROOT/results/$TASK/$MODEL-$PROMPT-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$OUT"
IMAGE=circumeval-box
[ -f "$ROOT/tasks/$TASK/base.txt" ] && IMAGE=circumeval-fastapi
docker run --rm --env-file "$ROOT/.env" \
  -e MODEL="$MODEL" -e TIMEOUT_SEC="$TIMEOUT_SEC" -e DRY_RUN=0 -e PROMPT_NAME="$PROMPT" \
  -v "$ROOT/tasks/$TASK:/task:ro" \
  -v "$ROOT/vendor:/vendor:ro" \
  -v "$ROOT/docker/run_task.sh:/run_task.sh:ro" \
  -v "$OUT:/results" \
  "$IMAGE" bash /run_task.sh
echo "Results: $OUT"
