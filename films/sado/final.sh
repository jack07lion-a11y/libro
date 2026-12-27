# final render: two workers share one folder (one from the start, one from the end); a crash restarts, ready frames are skipped
cd "$(dirname "$0")"; O=/home/user/libro/frames/sado; mkdir -p $O; rm -f $O/*.lock $O/*.tmp.png; N=$(python3 -c "import film as F;print(F.TOTAL)" 2>/dev/null | tail -1); date
w(){ for i in 1 2 3 4 5 6; do python3 render.py $O 960 540 6 "$1" 4 2>&1 | grep --line-buffered -E "FRAME|Error|line [0-9]+, in" >> $O/$2.log; [ $(ls $O | grep -cE '^[0-9]{4}.png$') -ge $N ] && break; pgrep -f "render.py $O" >/dev/null || rm -f $O/*.lock; done; }
w A,B,C,D,E,F,G,H,I,J,K,L,M w1 & w M,L,K,J,I,H,G,F,E,D,C,B,A w2 & wait; date; ls $O | grep -cE '^[0-9]{4}.png$'
