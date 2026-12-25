#!/bin/bash
# Renders the whole film; safe to start again at any time: finished frames are skipped, a crashed shot is retried.
#   bash run_film.sh <framesdir> <worker 0/1> <workers> [w] [spp]
cd "$(dirname "$0")"; F=$1; N=$2; M=$3; W=${4:-1280}; S=${5:-8}; mkdir -p "$F"; exec 9>"$F/lock$N"; flock -n 9 || { echo "worker $N already runs"; exit; }
SHOTS=${SHOTS:-"s04 s29 s02 s16 s23 s28 s01 s03 s05 s07 s11 s13 s15 s17 s18 s19 s20 s21 s22 s24 s25 s26 s27 s06 s08 s09 s10 s12 s14 title"}
for pass in 1 2 3 4 5 6; do i=0
  for k in $SHOTS; do i=$((i+1)); [ $((i % M)) -eq $N ] || continue
    if [ $k = title ]; then nice -n 5 python3 title.py $W 24 "$F/title" 0 3.2 0.0416667 >> "$F/log$N" 2>&1; else
    # pieces of 60 frames keep memory flat
    for a in 0 60 120 180 240; do nice -n 5 python3 render.py $k $W $S "$F" $a $((a+60)) >> "$F/log$N" 2>&1; done; fi
  done
done
