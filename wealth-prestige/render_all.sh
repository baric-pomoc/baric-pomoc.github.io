#!/bin/bash
# usage: render_all.sh <work dir> - 5400 frames (225 s, 1080p24) in 15 resumable chunks, 4 at a time, then muxes audio and a subtitle track.
set -e; W=$1; D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$W/wp/chunks"
seq 0 14 | xargs -P4 -I{} bash -c 'i={}; o=$(printf "%s/wp/chunks/%02d.mp4" "'"$W"'" $i); [ -f "$o" ] || node "'"$D"'/render.js" "'"$W"'" video 1080 "$o" $((i*360)) $((i*360+360))'
ls "$W"/wp/chunks/??.mp4 | sed "s/.*/file '&'/" > "$W/wp/list.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/wp/list.txt" -i "$W/wp/mix.wav" -i "$W/wp/captions.srt" -map 0:v -map 1:a -map 2:s -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -c:s mov_text -metadata:s:s:0 language=eng -disposition:s:0 0 -t 225 -movflags +faststart "$W/wp/wealth-prestige-001.mp4"
echo DONE
