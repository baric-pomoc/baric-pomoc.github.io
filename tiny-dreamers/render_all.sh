#!/bin/bash
# usage: render_all.sh <work dir>  - renders all 5760 frames (1080p24) in 16 resumable chunks, 4 at a time, then muxes audio.
set -e; W=$1; D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$W/chunks"
seq 0 15 | xargs -P4 -I{} bash -c 'i={}; o=$(printf "%s/chunks/%02d.mp4" "'"$W"'" $i); [ -f "$o" ] || node "'"$D"'/render.js" "'"$W"'" video 1080 "$o" $((i*360)) $((i*360+360))'
ls "$W"/chunks/??.mp4 | sed "s/.*/file '&'/" > "$W/list.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/list.txt" -i "$W/mix.wav" -map 0:v -map 1:a -af loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset medium -crf 21 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 192k -t 240 -movflags +faststart "$W/tiny-dreamers-ep1.mp4"
echo DONE
