#!/bin/bash
# Kadrlar + miks -> tayyor video, 360p nusxa
cd "$(dirname "$0")/.."; K=${OUT:-/tmp/kadr}; mkdir -p tayyor
ffmpeg -v error -y -framerate 30 -i $K/%05d.jpg -i ovoz/miks.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf ${CRF:-19} -maxrate 14M -bufsize 28M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 60 -c:a aac -b:a 192k -movflags +faststart -shortest tayyor/Bilolbek_vs_Ismoilov.mp4
ffmpeg -v error -y -i tayyor/Bilolbek_vs_Ismoilov.mp4 -vf scale=360:640 -c:v libx264 -preset slow -crf 25 -c:a aac -b:a 96k -movflags +faststart tayyor/360.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 tayyor/Bilolbek_vs_Ismoilov.mp4; ls -l tayyor
