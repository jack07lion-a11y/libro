#!/bin/bash
# bash build.sh <chiqish papkasi> <tovushlar papkasi> [ovoz]: "ovoz" bo'lsa rasm qayta chizilmaydi
set -e; O=$1; mkdir -p $O; cd "$(dirname "$0")"
if [ "$3" != ovoz ]; then rm -f ${TMPDIR:-/tmp}/eshik_*.png; python3 -c "import sett;sett.load()"; for k in 0 1 2 3; do OMP_NUM_THREADS=1 python3 film.py $k 4 $O & done; wait; fi
python3 sound.py $O $2
for k in 0 1 2 3; do echo "file $O/p0$k.mp4"; done > $O/l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $O/l.txt -i $O/mix.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest $O/eshik_1080p.mp4
