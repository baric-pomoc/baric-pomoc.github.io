#!/bin/bash
# Facts and faults of a finished Short. usage: check.sh video.mp4
f=$1; ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,pix_fmt:format=duration,size -of compact "$f"
(ffmpeg -hide_banner -nostats -i "$f" -vf blackdetect=d=0.03:pix_th=0.04:pic_th=0.995,freezedetect=n=-60dB:d=0.2 -an -f null - 2>&1 | grep -E "black_start|freeze_start|freeze_end" || echo "no black, no frozen frames") &
ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^ +(I|Peak):" & wait
