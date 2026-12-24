#!/bin/bash
# usage: render_shorts.sh <work dir> - both vertical Shorts (360 frames each, 1080x1920, 24 fps), 4 parts at a time, then audio.
set -e; W=$1; D=$(cd "$(dirname "$0")" && pwd); O=$W/wp/shorts; rm -f "$O"/[12]_[01].mp4
printf '%s\n' "1 0" "1 1" "2 0" "2 1" | xargs -P4 -L1 bash -c 'SHORT=$3 node "$0/render.js" "$1" video 1920 "$2/$3_$4.mp4" $(($4*180)) $(($4*180+180))' "$D" "$W" "$O"
for n in 1 2; do printf "file '%s'\n" "$O/${n}_0.mp4" "$O/${n}_1.mp4" > "$O/l$n.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$O/l$n.txt" -i "$O/$n.wav" -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -t 15 -movflags +faststart "$O/wealth-prestige-short-$n.mp4"; done; echo DONE
