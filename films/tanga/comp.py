"""CG over footage.  python3 comp.py work_dir cg_dir out_dir frames [width]"""
import sys, os, cv2, numpy as np
import plate, OpenEXR, motion
def exr(f):   # -> BGRA
    c = OpenEXR.File(f).channels(); k = {n.split('.')[-1]: v.pixels for n, v in c.items()}
    if 'RGBA' in k: return k['RGBA'][..., [2, 1, 0, 3]].astype(np.float32)
    return np.stack([k[q] for q in 'BGRA'], -1).astype(np.float32)
lin = lambda s: np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4).astype(np.float32); srgb = lambda l: np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-6) ** (1 / 2.4) - .055)
OV = 1.05; K = plate.K; f = K[0, 0]; F0 = 264; IN = 219
def shoulder(l): return np.where(l < .72, l, .72 + .28 * (1 - np.exp(-(np.maximum(l, .72) - .72) / .28)))
P2 = os.environ.get('PLATES2'); SC = 2 if P2 else 1      # sharpened footage at twice the size (tiniq.py)
def foot(p, x, y): return np.clip(rm(cv2.imread(f'{P2 or plate.P}/{p:04d}.png').astype(np.float32), x * SC - .5, y * SC - .5), 0, 255)
_m = {}
def undist_map(w, zoom, cx, cy):
    """for each output pixel: place in the footage frame and in the straight-lens frame (720 wide units)"""
    key = (w, round(zoom, 5), round(cx, 3), round(cy, 3)); h = w * 16 // 9; x, y = np.meshgrid((np.arange(w) + .5) * 720 / w, (np.arange(h) + .5) * 720 / w); x = cx + (x - 360) / zoom; y = cy + (y - 640) / zoom
    s = cv2.undistortPoints(np.stack([x, y], -1).reshape(-1, 1, 2), K, plate.DC)[:, 0]; return x, y, (s[:, 0] * f + 360).reshape(h, w), (s[:, 1] * f + 640).reshape(h, w)
def cam(p):     # slow push towards the bucket and a kick at every blast
    t = (p - F0) / 30; u = np.clip((p - 150) / 330, 0, 1); z = 1 + .14 * u * u * (3 - 2 * u); k = sum(a * np.exp(-(t - b) / .16) * (t > b) for a, b in ((2., .02), (4.5, 1.53), (7., 4.3), (8., 6.08)))
    return z, 360 + 6 * (z - 1) / .14 + k * np.sin(t * 61), 640 + 28 * (z - 1) / .14 + k * np.cos(t * 53 + 1)
def rm(im, x, y, i=cv2.INTER_LANCZOS4, b=cv2.BORDER_REPLICATE): return cv2.remap(im, x.astype(np.float32), y.astype(np.float32), i, borderMode=b)
def held(p, a, C, u, v):      # things hidden behind the real bags come out black: give those pixels back to the footage
    R, t = plate.cam(p); m = np.zeros(a.shape[:2], np.uint8); h, w = m.shape
    z = np.load(W + '/cards.npz')
    for k in z.files:
        y = z[k] @ R.T + t; q = f * y[:, :2] / y[:, 2:] + [360, 640]; cv2.fillPoly(m, [np.int32([[(np.interp(a0, u[h // 2], np.arange(w))), np.interp(b0, v[:, w // 2], np.arange(h))] for a0, b0 in q])], 1)
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7))).astype(np.float32), (0, 0), 1.5)[..., None]; r = C.max(-1, keepdims=True) / (a + 1e-4); s = np.clip((r - .012) / .035, 0, 1); return a * (1 - m * (1 - s))
_s = {}
def shiver(p, x, y, w):      # the thin film of the real bags gives way where a coin lands and trembles for a moment
    if not _s:
        z = np.load(os.environ['SIM']); X, H = z['X'], z['hit']; t0 = float(z['t0']); L = []
        for f in range(1, len(X)):
            for i in np.where((H[f] > 50) & (H[f - 1] < 50) & ~((X[f, :, 1] > -24) & (X[f, :, 0] < -36)))[0]: L.append((t0 + f / 30, *X[f, i], min(H[f, i], 420) / 420))
        _s['h'] = np.array(L); _s['c'] = np.load(os.path.dirname(os.path.abspath(__file__)) + '/assets/qoplar.npz'); print('bag hits', len(L))
    t = (p - F0) / 30; h = _s['h']; dt = t - h[:, 0]; h = h[(dt >= 0) & (dt < .75)]
    if not len(h): return x, y
    R, T = plate.cam(p); pj = lambda P: (lambda q: cv2.projectPoints(q, np.zeros(3), np.zeros(3), K, plate.DC)[0][:, 0])(np.float64(P) @ R.T + T)
    m = np.zeros((1280, 720), np.uint8); [cv2.fillPoly(m, [np.int32(pj(_s['c'][k]))], 1) for k in _s['c'].files]; m = np.minimum(cv2.GaussianBlur(cv2.erode(m, np.ones((9, 9))).astype(np.float32), (0, 0), 5), 1); D = np.zeros((320, 180), np.float32); uv = pj(h[:, 1:4]) / 4; yy, xx = np.mgrid[0:320, 0:180]
    for (a, b), q in zip(uv, h):
        e = t - q[0]; A = 3.2 * q[4] * np.exp(-e / .16) * np.cos(2 * np.pi * 6.5 * e); i0, i1, j0, j1 = int(max(b - 18, 0)), int(min(b + 19, 320)), int(max(a - 18, 0)), int(min(a + 19, 180))
        if i1 > i0 and j1 > j0: D[i0:i1, j0:j1] += A * np.exp(-((xx[i0:i1, j0:j1] - a) ** 2 + (yy[i0:i1, j0:j1] - b) ** 2) / 60.)
    D = 4.5 * np.tanh(cv2.resize(D, (720, 1280), interpolation=cv2.INTER_CUBIC) / 4.5) * m; d = rm(D, x, y, cv2.INTER_LINEAR); return x + .35 * d, y - d
def real_bucket(p, u, v):     # the real bucket cut out of the footage and shaken; the model takes over inside the first gush
    R, T = plate.cam(p); A, o = motion.bmat((p - F0) / 30, float(np.interp(p, [219, 258, 263], [1.7, 1.7, 1.]))); h = np.array([R[0, 0], R[0, 1], 0]); h /= np.linalg.norm(h); pj = lambda P: (lambda q: f * q[:, :2] / q[:, 2:] + [360, 640])(P @ R.T + T)
    Q = np.array([-6 * h, 6 * h, 6 * h + [0, 0, 11.5], -6 * h + [0, 0, 11.5]]); H = cv2.getPerspectiveTransform(np.float32(pj(Q @ A.T + o)), np.float32(pj(Q))); d = H[2, 0] * u + H[2, 1] * v + H[2, 2]; a = (H[0, 0] * u + H[0, 1] * v + H[0, 2]) / d; b = (H[1, 0] * u + H[1, 1] * v + H[1, 2]) / d
    th = np.linspace(0, 2 * np.pi, 60); hull = cv2.convexHull(np.float32(np.r_[pj(np.c_[4.75 * np.cos(th), 4.75 * np.sin(th), 0 * th]), pj(np.c_[6.35 * np.cos(th), 6.35 * np.sin(th), 0 * th + 11.2])])); m = np.zeros((5120, 2880), np.uint8); cv2.fillPoly(m, [np.int32(hull * 4)], 255); m = cv2.GaussianBlur(m, (0, 0), 3.5).astype(np.float32) / 255
    n = np.stack([(a - 360) / f, (b - 640) / f, np.ones_like(a)], -1).reshape(-1, 3); q = cv2.projectPoints(n, np.zeros(3), np.zeros(3), K, plate.DC)[0].reshape(*a.shape, 2); return foot(p, q[..., 0] + .5, q[..., 1] + .5), rm(m, a * 4, b * 4, cv2.INTER_LINEAR, cv2.BORDER_CONSTANT)[..., None]
def frame(p, cgd, w):
    z, cx, cy = cam(p); x, y, u, v = undist_map(w, z, cx, cy); X1, Y1 = shiver(p, x, y, w) if p > F0 and 'SIM' in os.environ else (x, y); pl = foot(p, X1, Y1); fn = f'{cgd}/{p:04d}.exr'
    if p >= IN and (p < F0 or os.path.exists(fn)):
        H = plate.floorH(p); q = np.linalg.inv(H); o = q[2, 0] * u + q[2, 1] * v + q[2, 2]; tx = (q[0, 0] * u + q[0, 1] * v + q[0, 2]) / o; ty = (q[1, 0] * u + q[1, 1] * v + q[1, 2]) / o; T = rm(plate.clean.T, tx, ty, cv2.INTER_CUBIC); m = rm(plate.clean.m, tx, ty, cv2.INTER_LINEAR, cv2.BORDER_CONSTANT) * (o * q[2, 2] > -9)
        r = (m > .01) & (m < .3); g = (pl[r].mean(0) / T[r].mean(0)) if r.sum() > 99 else 1.; m = m[..., None]; pl = pl * (1 - m) + np.clip(T * g, 0, 255) * m
        k = float(p >= 264)
        if k < 1: rb, rmk = real_bucket(p, u, v)
        c = exr(fn if p >= F0 else f'{cgd}/{F0:04d}.exr'); on = c[..., 3] > 0; N = 48; e = np.ones(c.shape[:2], np.float32)      # only a part of the picture was traced: its far shadows fade out towards the edge of that part
        for ax in (0, 1):
            j = np.where(on.any(1 - ax))[0]; L_ = c.shape[ax]; i_ = np.arange(L_); d = np.minimum((i_ - j[0]) / N if j[0] > 3 else 9., (j[-1] - i_) / N if j[-1] < L_ - 4 else 9.) * np.ones(L_); d = np.clip(d, 0, 1); d = (d * d * (3 - 2 * d)).astype(np.float32); e *= d[:, None] if ax == 0 else d[None]
        c = c * e[..., None]; r_ = c[..., 2]; sat = np.clip(((r_ - c[..., 0]) / (r_ + 1e-3) - .3) / .3, 0, 1)[..., None]; gy = c[..., :3].mean(-1, keepdims=True); c[..., :3] = c[..., :3] * (1 - sat) + (c[..., :3] * .72 + gy * .28) * .66 * sat; s = c.shape[1] / (720 * OV); X = (u - 360) * s + c.shape[1] / 2 - .5; Y = (v - 640) * s + c.shape[0] / 2 - .5; c = np.maximum(rm(c, X, Y, cv2.INTER_CUBIC), 0); a = np.clip(c[..., 3:], 0, 1)
        if k < 1:      # under the coins: model fades in
            c = c * k; a = a * k; pl = pl * (1 - rmk * (1 - k)) + rb * rmk * (1 - k)
        C = cv2.GaussianBlur(c[..., :3], (0, 0), .24 * w / 720)
        a = cv2.GaussianBlur(a, (0, 0), .24 * w / 720)[..., None]; det = C - cv2.GaussianBlur(C, (0, 0), 1.1 * w / 1080); C = np.maximum(C + .55 * det, C * .6); L = shoulder(C) + lin(pl / 255) * (1 - a); gl = np.maximum(C - .75, 0); L = L + .05 * cv2.GaussianBlur(gl, (0, 0), 9 * w / 720)
        n = np.random.default_rng(p).normal(0, 1, (w * 16 // 9 // 2, w // 2, 1)).astype(np.float32); n = cv2.resize(n, (w, w * 16 // 9), interpolation=cv2.INTER_CUBIC)[..., None]; pl = np.clip(srgb(L), 0, 1) * 255 + n * 1.3 * a
    return np.clip(pl + .5, 0, 255).astype(np.uint8)
W = sys.argv[1] if len(sys.argv) > 1 else ''
if __name__ == '__main__':
    W, cg, O, fr = sys.argv[1:5]; w = int(sys.argv[5]) if len(sys.argv) > 5 else 1080; os.makedirs(O, exist_ok=True); plate.init(W); i, _, j = fr.partition('-'); L = [int(q) for q in fr.split(',')] if not j else range(int(i), int(j) + 1)
    for p in L: cv2.imwrite(f'{O}/{p:04d}.png', frame(p, cg, w), [cv2.IMWRITE_PNG_COMPRESSION, 2])
