import sys, numpy as np, cv2
import render
from film import build
S = {s.name: s for s in build()}; render.SHOTS = list(S.values())
cells = []
for a in sys.argv[1:]:
    n, t = a.split(':'); q = cv2.resize(render.frame(S[n], float(t)), (640, 360), interpolation=cv2.INTER_AREA)
    cv2.putText(q, a, (6, 352), 0, .5, (0, 255, 255), 1); cells.append(q)
while len(cells) % 3: cells.append(np.zeros_like(cells[0]))
cv2.imwrite(render.OUT + '/st.png', np.vstack([np.hstack(cells[i:i + 3]) for i in range(0, len(cells), 3)]))
