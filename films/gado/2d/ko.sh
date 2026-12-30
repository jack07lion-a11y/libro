#!/bin/bash
# kadrlarni 4 yadroda chizadi va ko'rish varaqlarini yig'adi: ko.sh papka ko'rish_papkasi [raqamlar]
cd "$(dirname "$0")"; O=$1; Q=$2; shift 2; N=$(python3 -c "from sahna import SHOTS;print(len(SHOTS))"); L=(${@:-$(seq $N)}); for w in 0 1 2 3; do A=(); for ((i=w;i<${#L[@]};i+=4)); do A+=(${L[i]}); done; [ ${#A[@]} -gt 0 ] && python3 rasm.py $O ${A[@]} & done; wait
python3 - $O $Q ${L[@]} <<'P'
import cv2,numpy as np,sys
f=[f'{sys.argv[1]}/{int(i):02d}.jpg' for i in sys.argv[3:]]
for k in range(0,len(f),12):
    I=[]
    for q in f[k:k+12]:
        a=cv2.imread(q); a=np.zeros((360,640,3),'u1') if a is None else cv2.resize(a,(640,360),interpolation=3); cv2.putText(a,q[-6:-4],(8,30),0,1,(0,255,255),2); I.append(a)
    while len(I)%3: I.append(I[0]*0)
    cv2.imwrite(f'{sys.argv[2]}/v{k//12}.jpg',np.vstack([np.hstack(I[r:r+3]) for r in range(0,len(I),3)]))
P
