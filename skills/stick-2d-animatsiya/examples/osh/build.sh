#!/bin/bash
# Bitta buyruq bilan butun film: kadrlar, tovush, muqova, video. ~2 daqiqa, GPU kerak emas.
set -e; cd "$(dirname "$0")"; export OUT=${OUT:-/tmp/osh_out}; mkdir -p "$OUT"; rm -f "$OUT"/plate*.png "$OUT"/0*.png
python3 film.py ev
p=(); for g in "1 6" "2 5" "3 7" "4 8"; do python3 film.py plates $g & p+=($!); done; for i in "${p[@]}"; do wait $i; done
python3 sound.py; p=(); for k in 0 1 2 3; do python3 film.py $k 4 & p+=($!); done; for i in "${p[@]}"; do wait $i; done
python3 cover.py
ffmpeg -v error -y -framerate 30 -i "$OUT/%04d.png" -i audio/mix.wav -c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 256k -shortest -movflags +faststart tuzi_sal_kam.mp4
