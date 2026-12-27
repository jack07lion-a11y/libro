"""CG over footage.  python3 comp.py work_dir cg_dir out_dir frames [width]"""
import sys, os, cv2, numpy as np
import plate, OpenEXR
def exr(f):   # -> BGRA
    c = OpenEXR.File(f).channels(); k = {n.split('.')[-1]: v.pixels for n, v in c.items()}
    if 'RGBA' in k: return k['RGBA'][..., [2, 1, 0, 3]].astype(np.float32)
    return np.stack([k[q] for q in 'BGRA'], -1).astype(np.float32)
lin = lambda s: np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4).astype(np.float32); srgb = lambda l: np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-6) ** (1 / 2.4) - .055)
OV = 1.05; K = plate.K; f = K[0, 0]; F0 = 264; IN = 219
def shoulder(l): return np.where(l < .72, l, .72 + .28 * (1 - np.exp(-(np.maximum(l, .72) - .72) / .28)))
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
def frame(p, cgd, w):
    z, cx, cy = cam(p); x, y, u, v = undist_map(w, z, cx, cy); pl = np.clip(rm(cv2.imread(f'{plate.P}/{p:04d}.png').astype(np.float32), x - .5, y - .5), 0, 255); fn = f'{cgd}/{p:04d}.exr'
    if p >= IN and os.path.exists(fn):
        H = plate.floorH(p); q = np.linalg.inv(H); o = q[2, 0] * u + q[2, 1] * v + q[2, 2]; tx = (q[0, 0] * u + q[0, 1] * v + q[0, 2]) / o; ty = (q[1, 0] * u + q[1, 1] * v + q[1, 2]) / o; T = rm(plate.clean.T, tx, ty, cv2.INTER_CUBIC); m = rm(plate.clean.m, tx, ty, cv2.INTER_LINEAR, cv2.BORDER_CONSTANT) * (o * q[2, 2] > -9)
        r = (m > .01) & (m < .3); g = (pl[r].mean(0) / T[r].mean(0)) if r.sum() > 99 else 1.; m = m[..., None]; pl = pl * (1 - m) + np.clip(T * g, 0, 255) * m
        c = exr(fn); s = c.shape[1] / (720 * OV); X = (u - 360) * s + c.shape[1] / 2 - .5; Y = (v - 640) * s + c.shape[0] / 2 - .5; c = np.maximum(rm(c, X, Y, cv2.INTER_CUBIC), 0); a = np.clip(c[..., 3:], 0, 1); a = held(p, a, c[..., :3], u, v); C = cv2.GaussianBlur(c[..., :3], (0, 0), .55 * w / 720)
        a = cv2.GaussianBlur(a, (0, 0), .55 * w / 720)[..., None]; L = shoulder(C) + lin(pl / 255) * (1 - a); gl = np.maximum(C - .75, 0); L = L + .05 * cv2.GaussianBlur(gl, (0, 0), 9 * w / 720)
        n = np.random.default_rng(p).normal(0, 1, (w * 16 // 9 // 2, w // 2, 1)).astype(np.float32); n = cv2.resize(n, (w, w * 16 // 9), interpolation=cv2.INTER_CUBIC)[..., None]; pl = np.clip(srgb(L), 0, 1) * 255 + n * 1.3 * a
    return np.clip(pl + .5, 0, 255).astype(np.uint8)
W = sys.argv[1] if len(sys.argv) > 1 else ''
if __name__ == '__main__':
    W, cg, O, fr = sys.argv[1:5]; w = int(sys.argv[5]) if len(sys.argv) > 5 else 1080; os.makedirs(O, exist_ok=True); plate.init(W); i, _, j = fr.partition('-'); L = [int(q) for q in fr.split(',')] if not j else range(int(i), int(j) + 1)
    for p in L: cv2.imwrite(f'{O}/{p:04d}.png', frame(p, cg, w), [cv2.IMWRITE_PNG_COMPRESSION, 2])
