#!/bin/bash
# bash finish.sh <papka>: render tugashini kutadi (uzilsa davom ettiradi), keyin yig'adi: film.mp4, preview.mp4, poster.jpg
cd "$(dirname "$0")"; o=$1; mkdir -p "$o"; n() { ls frames/0*.png | wc -l; }
while [ $(n) -lt 240 ]; do pgrep -f "scene.py frames" >/dev/null || { sleep 8; pgrep -f "scene.py frames" >/dev/null || [ $(n) -ge 240 ] || python3 scene.py frames 1920 10 0:240 2>&1 | grep --line-buffered KADR >> frames/log.txt; }; sleep 5; done
python3 post.py frames film.wav "$o/film.mp4" 1920
ffmpeg -y -v error -i "$o/film.mp4" -vf scale=640:360 -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$o/preview.mp4"
ffmpeg -y -v error -ss 9.3 -i "$o/film.mp4" -frames:v 1 -q:v 2 "$o/poster.jpg"
ls -l "$o"; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv "$o/film.mp4"
