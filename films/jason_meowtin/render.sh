#!/bin/bash
# bash render.sh <outdir>: full 1080p render, restarts itself, skips finished frames
cd "$(dirname "$0")"; for try in 1 2 3 4; do for k in D B C A; do python3 film.py $k $1 1920 1080 16; done; [ $(ls $1/[0-9]*.png | wc -l) -ge 120 ] && break; done; echo RENDER_DONE
