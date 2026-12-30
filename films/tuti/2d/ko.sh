#!/bin/bash
# kadrlarni chizib, ko'rish varaqlarini yig'adi: ko.sh papka [raqamlar]
cd "$(dirname "$0")"; O=$1; shift; L=(${@:-$(seq 60)}); for w in 0 1 2 3; do A=(); for ((i=w;i<${#L[@]};i+=4)); do A+=(${L[i]}); done; [ ${#A[@]} -gt 0 ] && python3 kadr.py $O ${A[@]} & done; wait
python3 - $O ${L[@]} <<'P'
import cv2,numpy as np,sys
f=[f'{sys.argv[1]}/{int(i):02d}.jpg' for i in sys.argv[2:]]
for k in range(0,len(f),12):
    I=[cv2.resize(cv2.imread(q),(640,360),interpolation=3) for q in f[k:k+12]]
    while len(I)%3: I.append(I[0]*0)
    cv2.imwrite(f'/tmp/claude-0/s/420907477721/scratchpad/v{k//12}.jpg',np.vstack([np.hstack(I[r:r+3]) for r in range(0,len(I),3)]))
P
