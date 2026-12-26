#!/bin/bash
# keeps the machine awake while the film renders; run as a tracked background task (max 2 h).
# bash awake.sh [frames]: ends after ~1h58, or as soon as that many frames are ready
cd "$(dirname "$0")"; F=$(realpath ../frames); STOP=${1:-2676}
for i in $(seq 236); do
  n=$(python3 progress.py "$F" | cut -d/ -f1); [ "${n:-0}" -ge "$STOP" ] && { echo "YETDI $STOP"; break; }
  pgrep -f "bash guard.sh" > /dev/null || (setsid nohup bash guard.sh > "$F/guard.out" 2>&1 < /dev/null &)
  sleep 29
done
python3 progress.py "$F"
