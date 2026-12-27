#!/bin/bash
# 24 bo'lak, 4 tadan parallel; uzilsa qayta yoqish kifoya: tayyor bo'laklar (.ok) o'tkazib yuboriladi
cd "$(dirname "$0")"; mkdir -p out/frames; n=24
seq 0 $((n-1)) | xargs -P 4 -I{} sh -c "[ -f out/frames/{}.ok ] || (python3 film.py render $n {} 2>&1 | grep -v Font; ffprobe -v error out/frames/p{}.mp4 && touch out/frames/{}.ok)"
[ $(ls out/frames/*.ok | wc -l) = $n ] || { echo CHALA; exit 1; }
for k in $(seq 0 $((n-1))); do echo "file 'p$k.mp4'"; done > out/frames/l.txt; ffmpeg -v error -y -f concat -safe 0 -i out/frames/l.txt -c copy out/v.mp4; ffprobe -v error -show_entries stream=nb_frames,duration -of csv out/v.mp4
