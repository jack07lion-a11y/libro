#!/bin/bash
# render qilingan bo'laklar -> 1080x1920 60 fps 15 Mbit CBR + 360p
cd "$(dirname "$0")"; for k in 0 1 2 3; do echo "file 'p$k.mp4'"; done > out/frames/l.txt
ffmpeg -v error -y -f concat -safe 0 -i out/frames/l.txt -c copy out/v.mp4
F="-i out/v.mp4 -i audio/mix.wav -map 0:v -map 1:a -shortest -movflags +faststart"
ffmpeg -v error -y $F -c:v libx264 -preset medium -pix_fmt yuv420p -r 60 -b:v 15M -minrate 15M -maxrate 15M -bufsize 15M -x264-params nal-hrd=cbr -c:a aac -b:a 320k -ar 48000 out/Kompyuter_1080p.mp4
ffmpeg -v error -y -i out/Kompyuter_1080p.mp4 -vf scale=360:640:flags=lanczos -r 30 -c:v libx264 -preset medium -crf 25 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart out/prev360.mp4
ffmpeg -v error -y -ss 1.7 -i out/prev360.mp4 -frames:v 1 -vf scale=720:1280 out/poster.jpg
cp out/muqova.jpg out/Kompyuter_muqova.jpg
