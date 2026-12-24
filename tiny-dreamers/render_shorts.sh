#!/bin/bash
# usage: render_shorts.sh <work dir> - both vertical Shorts (360 frames each, 1080x1920, 24 fps), 2 parts per Short, 4 at a time, then audio.
set -e; W=$1; D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$W/shorts"; rm -f "$W"/shorts/[12]_[01].mp4
printf '%s\n' "1 0" "1 1" "2 0" "2 1" | xargs -P4 -L1 bash -c 'SHORT=$2 node "$0/render.js" "$1" video 1920 "$1/shorts/$2_$3.mp4" $(($3*180)) $(($3*180+180))' "$D" "$W"
for n in 1 2; do printf "file '%s'\n" "$W/shorts/${n}_0.mp4" "$W/shorts/${n}_1.mp4" > "$W/shorts/l$n.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/shorts/l$n.txt" -i "$W/shorts/$n.wav" -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -t 15 -movflags +faststart "$W/shorts/tiny-dreamers-short-$n.mp4"; done; echo DONE
