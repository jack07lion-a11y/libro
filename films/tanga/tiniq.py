"""Sharper footage: every 30 fps frame is rebuilt at twice the size from itself and its 60 fps neighbours (each shows the scene at a slightly different sub-pixel place).
python3 tiniq.py dir60 out frames(1-526)"""
import sys, os, cv2, numpy as np
A, O, fr = sys.argv[1:4]; i, _, j = fr.partition('-'); L = [int(q) for q in fr.split(',')] if not j else range(int(i), int(j) + 1); os.makedirs(O, exist_ok=True); cv2.setNumThreads(1); N = 1053; C = {}
def get(k):
    if k not in C:
        if len(C) > 12: C.pop(min(C))
        C[k] = cv2.imread(f'{A}/{k:05d}.png')
    return C[k]
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); g = lambda a: cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); X, Y = np.meshgrid((np.arange(1440) + .5) / 2 - .5, (np.arange(2560) + .5) / 2 - .5); X, Y = X.astype(np.float32), Y.astype(np.float32)
for p in L:
    r = 2 * p - 1; a = get(r); ga = g(a); base = cv2.remap(a, X, Y, cv2.INTER_LANCZOS4).astype(np.float32); S = base * 1.; W = np.ones((2560, 1440), np.float32); sb = cv2.GaussianBlur(base, (0, 0), 1.6)
    for d in (-4, -3, -2, -1, 1, 2, 3, 4):
        if not 1 <= r + d <= N: continue
        b = get(r + d); F = cv2.resize(dis.calc(ga, g(b), None), (1440, 2560), interpolation=cv2.INTER_LINEAR); w = cv2.remap(b, X + F[..., 0], Y + F[..., 1], cv2.INTER_LANCZOS4).astype(np.float32)
        e = cv2.GaussianBlur(np.abs(cv2.GaussianBlur(w, (0, 0), 1.6) - sb).max(-1), (0, 0), 3); q = np.exp(-(e / 5.) ** 2) * .9; S += w * q[..., None]; W += q
    S /= W[..., None]; y = S @ np.float32([.114, .587, .299]); h = 1.15 * (y - cv2.GaussianBlur(y, (0, 0), 1.7)) + .35 * (y - cv2.GaussianBlur(y, (0, 0), 4.5)); lo, hi = cv2.erode(y, np.ones((5, 5))), cv2.dilate(y, np.ones((5, 5))); m = .22 * (hi - lo) + 1.5; z = np.clip(y + h, lo - m, hi + m) - y      # crisper edges without halos
    cv2.imwrite(f'{O}/{p:04d}.png', np.clip(S + z[..., None] + .5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])
