"""fast check of a simulation over the footage. python3 quick.py sim.npz plates_dir sheet.jpg [t0 t1 step]"""
import sys, numpy as np, cv2
D = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
z = np.load(sys.argv[1]); X, Q, S, V = z['X'], z['Q'], z['S'], z['V']; c = np.load(D + '/assets/camera.npz'); K, k = c['K'], float(c['k']); id0 = int(c['id'][0]); F0 = 264
a, b, st = [float(v) for v in sys.argv[4:7]] if len(sys.argv) > 4 else (-.3, 8.7, .15); th = np.arange(12) * np.pi / 6; out = []
for t in np.arange(a, b, st):
    f = int(round((t - float(z['t0'])) * 30)); f = min(max(f, 0), len(X) - 1); p = F0 + int(round(t * 30)); im = cv2.imread(f'{sys.argv[2]}/{p:04d}.png'); R, T = c['R'][p - id0], c['t'][p - id0]
    m = (S[f] > 0) | (X[f, :, 2] > .5); x, q = X[f, m], Q[f, m]; w, a1, b1, c1 = q.T; u = np.stack([1 - 2 * (b1 * b1 + c1 * c1), 2 * (a1 * b1 + w * c1), 2 * (a1 * c1 - w * b1)], 1); n = np.stack([2 * (a1 * c1 + w * b1), 2 * (b1 * c1 - w * a1), 1 - 2 * (a1 * a1 + b1 * b1)], 1); v = np.cross(n, u)
    P = x[:, None] + 1.35 * (np.cos(th)[None, :, None] * u[:, None] + np.sin(th)[None, :, None] * v[:, None]); Y = P @ R.T + T; dep = Y[..., 2].mean(1); o = np.argsort(-dep); uv = np.stack([K[0, 0] * Y[..., 0] / Y[..., 2] + K[0, 2], K[1, 1] * Y[..., 1] / Y[..., 2] + K[1, 2]], -1)
    cb = (np.array([0, 0, 5.]) @ R.T + T)[2]; done = False; th2 = np.linspace(0, 2 * np.pi, 40)
    def bucket():
        for r, h, col in ((4.6, 0, (200, 205, 205)), (5.5, 11.2, (225, 228, 228))):
            pass
        H = np.concatenate([np.c_[4.6 * np.cos(th2), 4.6 * np.sin(th2), 0 * th2], np.c_[5.6 * np.cos(th2), 5.6 * np.sin(th2), 0 * th2 + 11.2]]) @ R.T + T; h = np.stack([K[0, 0] * H[:, 0] / H[:, 2] + 360, K[1, 1] * H[:, 1] / H[:, 2] + 640], -1)[:, None]
        rim = h[40:].astype(np.int32); hull = cv2.convexHull(h.astype(np.float32)).astype(np.int32); mask = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(mask, [hull], 1); mi = np.zeros_like(mask); cv2.fillPoly(mi, [rim], 1); inside = (x[:, 0] ** 2 + x[:, 1] ** 2 < 28)
        return mask, mi
    mask, mi = bucket(); ins = (x[:, 0] ** 2 + x[:, 1] ** 2 < 5.2 ** 2)
    for i in o:
        if dep[i] < 5: continue
        g = abs(n[i] @ (R.T @ (Y[i].mean(0) / np.linalg.norm(Y[i].mean(0))))); col = int(70 + 170 * ((n[i, 1] * .5 + n[i, 2] * .5) ** 2)); pl = uv[i].astype(np.int32)
        if ins[i] and x[i, 2] < 10.8 or dep[i] > cb and x[i, 2] < 11:
            continue
        cv2.fillPoly(im, [pl], (col, col, col), cv2.LINE_AA)
    cv2.putText(im, f'{t:.2f}', (20, 60), 0, 2, (0, 0, 255), 4); out.append(cv2.resize(im[250:], (200, 286), interpolation=3))
W = 12; out += [out[0] * 0] * (-len(out) % W); cv2.imwrite(sys.argv[3], np.vstack([np.hstack(out[i:i + W]) for i in range(0, len(out), W)]))
