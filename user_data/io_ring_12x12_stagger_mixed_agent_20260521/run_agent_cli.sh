#!/usr/bin/env bash
set -euo pipefail

cd /home/jpwang/storage/galileo_bkp/Develop/Chip-IO-Automation/AMS-IO-Agent

RUN_DIR="user_data/io_ring_12x12_stagger_mixed_agent_20260521"
LOG_FILE="$RUN_DIR/io_ring.log"
PROMPT_FILE="$RUN_DIR/agent_prompt.txt"

source .env >/dev/null 2>&1 || true
export PYTHONPATH=.
export PROMPT_TEXT="$(cat "$PROMPT_FILE")"

mkdir -p "$RUN_DIR"
rm -f "$RUN_DIR/run.exit"

.venv-voyager/bin/python main.py > "$LOG_FILE" 2>&1
status=$?
echo "$status" > "$RUN_DIR/run.exit"
exit "$status"
