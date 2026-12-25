"""python3 sheet.py <dir> <out> <cols> shots.."""
import cv2, sys, numpy as np
d, o, c = sys.argv[1], sys.argv[2], int(sys.argv[3]); I = [cv2.resize(cv2.imread(f'{d}/{k}.jpg'), (840 if c == 2 else 640, 351 if c == 2 else 267), interpolation=cv2.INTER_AREA) for k in sys.argv[4:]]
while len(I) % c: I.append(I[0] * 0)
cv2.imwrite(o, np.vstack([np.hstack(I[i:i + c]) for i in range(0, len(I), c)]))
