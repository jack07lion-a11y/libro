#!/bin/bash
# yakuniy render: o'chib qolsa davom etadi, tugagan sahnalarni siqib store/ ga saqlaydi va push qiladi
cd "$(dirname "$0")"; F=${1:-${GUNCHA_WORK:-/tmp/claude-0/s/885913855134/scratchpad/work}/final}; mkdir -p $F store
B=$(git branch --show-current); CUT=(0 55 73 91 109 128 146 156 165 174 183 201 220 238 257 275 294 312 330 349 362)
( while :; do
  for k in $(seq 0 19); do a=${CUT[$k]}; n=$((${CUT[$((k+1))]}-a)); o=store/s$(printf %02d $k).mkv; [ -f $o ] && continue
    c=0; for i in $(seq $a $((a+n-1))); do [ -f $F/$(printf %04d $i).png ] && c=$((c+1)); done; [ $c -eq $n ] || continue
    nice -n 10 ffmpeg -v error -y -framerate 30 -start_number $a -i $F/%04d.png -frames:v $n -c:v libx265 -x265-params log-level=error:pools=1 -preset fast -crf 9 -pix_fmt yuv444p10le $o.tmp.mkv </dev/null && mv $o.tmp.mkv $o && git add $o && git commit -qm "G'uncha edit: $k-sahna kadrlari

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01H8Vz1RaPbErzeuBBQd13nW" -- $o && git push -q origin $B
  done; [ -f $F/DONE ] && [ $(ls store/s??.mkv | wc -l) -eq 20 ] && break; sleep 30; done ) &
until python3 r.py 0:362:1 $F 10 1080 200000 x >> $F/log.txt 2>&1; do echo "QAYTA $(date)" >> $F/log.txt; sleep 5; done
touch $F/DONE; wait
