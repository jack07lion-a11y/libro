import sys, cv2, numpy as np, grade2 as g
from grade import load; from lib import W
IN = dict(fog=0., rays=0., expo=1.); L = []
for k in sys.argv[2].split(','):
    p = f'{W}/{k}.exr'; I, z = load(p); o = g.grade(I, z, g.cam_of(p), **(IN if k.startswith('zal') else {})); o = (o[..., ::-1] * 255).round().astype('u1'); cv2.imwrite(f'{W}/{k}.jpg', o, [1, 95]); L.append(cv2.resize(o, (960, 540)))
while len(L) % 2: L.append(L[-1] * 0)
cv2.imwrite(f'{W}/{sys.argv[1]}.jpg', np.vstack([np.hstack(L[i:i + 2]) for i in range(0, len(L), 2)]))
