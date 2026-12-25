#!/bin/bash
# bash guard.sh: keeps the film render alive, saves finished pieces to the branch every 10 minutes
cd "$(dirname "$0")"; F=$(realpath ../frames 2>/dev/null || (mkdir -p ../frames; realpath ../frames)); exec 8>"$F/guard.lock"; flock -n 8 || exit 0
python3 keep.py load "$F"
while true; do
  (setsid nohup bash run_film.sh "$F" 0 1 1280 8 >> "$F/run.log" 2>&1 8>&- &)
  python3 keep.py save "$F" >> "$F/keep.log" 2>&1 8>&-
  if [ -n "$(git status --porcelain ../store)" ]; then git add ../store && git commit -qm "Tayyor kadrlar: $(python3 progress.py "$F" | cut -d'|' -f1)

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01H8Vz1RUXss3yq1CPTTgULs" -- ../store && git push -q; fi
  sleep 600 8>&-
done
