"""python3 sheet.py papka chiqish.jpg ustun eni [kadrlar]"""
import sys, glob, cv2, numpy as np
d, o, c, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); fs = sorted(glob.glob(d + '/[0-9]*.png')); fs = [f for f in fs if len(sys.argv) < 6 or int(f[-8:-4]) in map(int, sys.argv[5].split(','))]; I = []
for f in fs: i = cv2.imread(f); i = cv2.resize(i, (w, w * i.shape[0] // i.shape[1]), interpolation=cv2.INTER_AREA); cv2.putText(i, f[-8:-4], (6, 18), 0, .5, (0, 255, 255), 1); I.append(i)
while len(I) % c: I.append(I[0] * 0)
cv2.imwrite(o, np.vstack([np.hstack(I[k:k + c]) for k in range(0, len(I), c)]))
