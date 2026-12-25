#!/bin/bash
# Renders the source frames of all ten shots (two at a time). Slow shots use every 2nd-4th frame; assemble.py fills in between with optical flow. usage: render.sh <out dir> [scale%] [samples]
cd "$(dirname "$0")"; O=$1; C=${2:-70}; P=${3:-12}; PY=${PYTHON:-python3}
printf '%s\n' "watch 0-47:2" "car 0-47:2" "enter 0-31" "card 0-31" "window 0-122:4" "office 0-61:3" "bags 0-31:2" "notes 0-31:2" "book 0-31:2" "charts 0-31:2" | xargs -P2 -L1 bash -c 'THR=2 '"$PY"' shots.py $0 '"$O"' '"$C"' '"$P"' $1 > '"$O"'/$0.log 2>&1 || echo FAILED $0'; echo RENDERED
