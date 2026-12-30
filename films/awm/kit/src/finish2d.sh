#!/bin/bash
# bash src/finish2d.sh granata Granata : 1080p 10 Mbit CBR + 360p nusxa (parallel)
cd "$(dirname "$0")/../films/$1"; F="-i out/v.mp4 -i audio/mix.wav -map 0:v -map 1:a -shortest -movflags +faststart"
ffmpeg -v error -y $F -c:v libx264 -preset medium -pix_fmt yuv420p -r 30 -b:v 10M -minrate 10M -maxrate 10M -bufsize 10M -x264-params nal-hrd=cbr -c:a aac -b:a 192k out/$2_1080p.mp4 &
ffmpeg -v error -y $F -vf scale=360:640:flags=lanczos -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a aac -b:a 96k out/prev360.mp4 & wait
