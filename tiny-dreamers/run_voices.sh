#!/bin/bash
# usage: run_voices.sh <work dir>   (needs <work dir>/v venv and <work dir>/tts models)
cd "$(dirname "$0")"; for k in 0 1 2 3; do "$1/v/bin/python" voices.py "$1/tts" "$1/vo" $k 4 > "$1/vo$k.log" 2>&1 & done; wait
