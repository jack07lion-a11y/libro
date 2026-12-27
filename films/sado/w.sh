cd /home/user/libro/films/sado
run(){ python3 looks.py "$@" 2>&1 | grep -vE "CUEW|Deprec|use_nodes" | grep -E 'line [0-9]+, in|Error|build|render ' | cut -c1-300 | tail -9; }
run 0 "(6.5,-4.6,1.4)" "(-1.6,0,2.1)" 28 w1 &
run 1 "(-6.2,-2.6,3.0)" "(3,1.0,1.6)" 24 w2 & wait
cd /home/user/libro/cache/sado; ffmpeg -v error -y -i w1.png -i w2.png -filter_complex vstack=2 a.png
