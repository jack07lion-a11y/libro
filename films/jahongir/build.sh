#!/bin/sh
# bash build.sh <ish_papkasi> : video + 360p
set -e
cd "$(dirname "$0")"
W="$1"; rm -rf "$W"; mkdir -p "$W"
python3 animate.py "$W/f"
node frames.js "$W/f"
python3 audio.py "$W/mix.wav"
ffmpeg -v error -y -framerate 30 -i "$W/f/%05d.jpg" -i "$W/mix.wav" -c:v libx264 -preset slow -crf 17 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$W/jahongir_1080.mp4"
ffmpeg -v error -y -i "$W/jahongir_1080.mp4" -vf scale=360:640 -c:v libx264 -crf 24 -c:a aac -b:a 96k -movflags +faststart "$W/jahongir_360.mp4"
