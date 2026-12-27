#!/bin/bash
# bash build.sh [nom]  -> nom.mp4 + cover.png
set -e; cd "$(dirname "$0")"; export OUT=${OUT:-$PWD/.frames}; N=${1:-film}
python3 sound.py & a=$!; python3 film.py all; wait $a; python3 cover.py
ffmpeg -v error -y -framerate 30 -i "$OUT/%04d.png" -i audio/mix.wav -c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 256k -shortest -movflags +faststart "$N.mp4"
ffmpeg -hide_banner -nostats -i "$N.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" ; ffprobe -v error -show_entries format=duration,size -of csv "$N.mp4"
