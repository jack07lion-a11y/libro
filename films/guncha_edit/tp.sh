#!/bin/bash
# tp.sh poza:burchak:g/c ...  -> work/tp.png
cd "$(dirname "$0")"; python3 t_pose.py "$@" 2>&1 | grep -E "Error|error|line" | tail -8
cd ${GUNCHA_WORK:-/tmp/claude-0/s/885913855134/scratchpad/work}; L=(); for a in "$@"; do L+=("tp_${a//:/_}.png"); done; python3 -c "
import cv2,sys,numpy as np;I=[cv2.imread(f) for f in sys.argv[1:]];n=3
while len(I)%n: I.append(I[0]*0)
cv2.imwrite('tp.png',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))" "${L[@]}"
