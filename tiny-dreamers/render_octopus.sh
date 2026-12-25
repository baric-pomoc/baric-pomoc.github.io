#!/bin/bash
# Renders the 15 s octopus Short. usage: render_octopus.sh <work dir>   (needs octo/mix.wav and octo/voice.json from octopus_audio.py)
set -e; cd "$(dirname "$0")"; W=$1; export PAGE=octopus.html; O=$W/octo
printf '%s\n' "0 90" "90 180" "180 270" "270 360" | xargs -P4 -L1 bash -c 'node render.js '"$W"' video 1920 '"$O"'/p$0.mp4 $0 $1 > '"$O"'/p$0.log 2>&1'
for p in 0 90 180 270; do echo "file $O/p$p.mp4"; done > $O/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/list.txt -i $O/mix.wav -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -t 15 -movflags +faststart $O/why-do-octopuses-have-three-hearts.mp4
