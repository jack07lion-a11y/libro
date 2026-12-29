#!/bin/bash
# bash build.sh <chiqish papkasi> <tovushlar papkasi> [ovoz]: "ovoz" bo'lsa rasm qayta chizilmaydi
set -e; O=$1; mkdir -p $O; cd "$(dirname "$0")"; P=4
if [ "$3" != ovoz ]; then for ((k=0;k<P;k++)); do OMP_NUM_THREADS=1 python3 film.py $k $P $O & done; wait; fi
python3 sound.py $O $2
rm -f $O/l.txt; for f in $O/p0*.mp4; do echo "file $f" >> $O/l.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i $O/l.txt -i $O/mix.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest $O/quduq_1080p.mp4
ffmpeg -y -loglevel error -i $O/quduq_1080p.mp4 -vf scale=640:360 -c:v libx264 -preset medium -crf 24 -c:a aac -b:a 128k -movflags +faststart $O/quduq_360p.mp4
