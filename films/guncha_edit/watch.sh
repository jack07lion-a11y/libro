#!/bin/bash
# mashinani uyg'oq tutadi: watch.sh nechta_kadr
F=${GUNCHA_WORK:-/tmp/claude-0/s/885913855134/scratchpad/work}/final
for i in $(seq 230); do n=$(ls $F | grep -c '^[ae]*[0-9]*\.png$'); [ $n -ge ${1:-379} ] && break
 pgrep -f "bash guard.sh" >/dev/null || [ -f $F/DONE ] || (setsid nohup bash guard.sh >> $F/guard.out 2>&1 </dev/null &); sleep 30; done
echo "$n/379"; grep '^F' $F/log.txt | tail -20 | awk '{s+=$3+$4}END{print s/NR" s/kadr"}'; tail -3 $F/guard.out
