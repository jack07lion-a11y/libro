"""python3 sheet.py dir first last step cols out.png [width]"""
import sys, cv2, numpy as np
d, a, b, s, c, o = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]; w = int(sys.argv[7]) if len(sys.argv) > 7 else 320; T = []
for f in range(a, b + 1, s):
    x = cv2.imread(f'{d}/{f:04d}.png')
    if x is None: continue
    x = cv2.resize(x, (w, w * 9 // 16), interpolation=cv2.INTER_AREA); cv2.putText(x, str(f), (5, 16), 0, .45, (255, 255, 255), 1, cv2.LINE_AA); T.append(x)
while len(T) % c: T.append(T[0] * 0)
cv2.imwrite(o, np.vstack([np.hstack(T[i:i + c]) for i in range(0, len(T), c)]))
