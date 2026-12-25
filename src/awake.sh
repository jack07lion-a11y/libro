#!/bin/bash
# keeps the machine awake while the film renders; run as a tracked background task. ends after ~1h55 or when the render is complete
cd "$(dirname "$0")"; F=$(realpath ../frames)
for i in $(seq 230); do
  python3 progress.py "$F" | grep -q "^2676/2676" && { echo TAYYOR; break; }
  pgrep -f "bash guard.sh" > /dev/null || (setsid nohup bash guard.sh > "$F/guard.out" 2>&1 < /dev/null &)
  sleep 30
done
python3 progress.py "$F"
