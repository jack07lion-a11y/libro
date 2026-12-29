#!/bin/bash
cd "$(dirname "$0")"; rm -rf out/frames; mkdir -p out/frames
for k in 0 1 2 3; do python3 film.py render 4 $k 2>&1 | grep -v Font & done; wait
for k in 0 1 2 3; do echo "file 'p$k.mp4'"; done > out/frames/l.txt; ffmpeg -v error -y -f concat -safe 0 -i out/frames/l.txt -c copy out/v.mp4; ffprobe -v error -show_entries stream=nb_frames,duration -of csv out/v.mp4
