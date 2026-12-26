#!/bin/bash
# full render, resumable: one chain only, restarts itself if Blender dies.   run.sh <spp>
W=/tmp/claude-0/s/480294628634/scratchpad; cd "$(dirname "$0")"; exec 9>$W/run.lock; flock -n 9 || { echo busy; exit; }
for try in $(seq 40); do
  n=$(ls $W/fr/0*.exr 2>/dev/null | wc -l); [ "$n" -ge 432 ] && break
  python3 scene.py 0:432:1 100 ${1:-5} $W/fr >> $W/fr.log 2>&1; sleep 3
done
