#!/bin/bash
# kadrlar tayyor: effekt, rang, musiqa, 1080p asl fayl, 360p nusxa, sahifa.  finish.sh post | enc
cd "$(dirname "$0")"; W=${GUNCHA_WORK:-/tmp/claude-0/s/885913855134/scratchpad/work}; P=$W/final_p; O=$W/out; mkdir -p $O; export OMP_NUM_THREADS=1
if [ "$1" = post ]; then python3 post.py $W/final $P; exit; fi
ffmpeg -v error -y -framerate 30 -i $P/%04d.png -i musiqa.mp3 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -profile:v high -r 30 -g 30 -b:v 25M -minrate 25M -maxrate 25M -bufsize 25M -x264-params nal-hrd=cbr:force-cfr=1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 320k -ar 48000 -t 12.0667 -movflags +faststart $O/full.mp4 &
ffmpeg -v error -y -framerate 30 -i $P/%04d.png -i musiqa.mp3 -vf "scale=360:640:flags=lanczos:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset slow -crf 21 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 160k -t 12.0667 -movflags +faststart $O/prev.mp4 & wait
ffmpeg -v error -y -i $P/0266.png -vf scale=540:-1 -q:v 3 $O/poster.jpg
python3 page/build.py $O/full.mp4 $O/prev.mp4 $O/poster.jpg $O/site g1_; ls -la $O $O/site
