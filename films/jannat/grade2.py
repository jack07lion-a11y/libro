"""Tong rangi: balandlikka bog'liq tuman, haqiqiy nur ustunlari, yumshoq porlash."""
import numpy as np, cv2, sys
from grade import load
def ray(w, h, p, q, l):
    f = (q - p) / np.linalg.norm(q - p); r = np.cross(f, [0, 0, 1.]); r /= np.linalg.norm(r); u = np.cross(r, f); k = 18. / l; X, Y = np.meshgrid(((np.arange(w) + .5) / w * 2 - 1) * k, (1 - (np.arange(h) + .5) / h * 2) * k * h / w); return f + X[..., None] * r + Y[..., None] * u
def grade(I, z, cam, expo=.8, fog=.42, sun=(0, 9000, 2300), rays=.6, H=95., seed=0):
    p, q, l = cam; h, w = z.shape; D = ray(w, h, p, q, l); sky = z > 5e4; d = np.where(sky, 14000., z); dz = D[..., 2]; P = p + D * d[..., None]; z0, z1 = p[2], P[..., 2]; k = np.where(np.abs(dz) < 1e-4, np.exp(-z0 / H), (np.exp(-np.clip(z0, 0, None) / H) - np.exp(-np.clip(z1, 0, None) / H)) * H / np.where(np.abs(dz) < 1e-4, 1, dz) / d); n = 1 + .5 * np.sin(P[..., 0] / 310 + 1.7 * np.sin(P[..., 1] / 420)) * np.sin(P[..., 2] / 75 + P[..., 0] / 530); od = np.maximum(k, 0) * np.maximum(d - 350, 0) * n / 2600. + np.maximum(d - 350, 0) / 21000.; a = (1 - np.exp(-od * fog))[..., None] * np.where(sky, .55, 1.)[..., None]
    f = (q - p) / np.linalg.norm(q - p); S = np.array(sun, float) - p; S /= np.linalg.norm(S); L = D / np.linalg.norm(D, axis=-1, keepdims=True); mu = np.clip(L @ S, 0, 1)[..., None]; hz = np.array([.50, .36, .40]) + np.array([1.05, .62, .28]) * mu ** 14 + np.array([.42, .22, .10]) * mu ** 4; I = np.clip(I, 0, 40) * (1 - a) + hz * a
    r = np.cross(f, [0, 0, 1.]); r /= np.linalg.norm(r); u = np.cross(r, f); kx = 18. / l; sx, sy = (S @ r) / (S @ f) / kx * .5 + .5, .5 - (S @ u) / (S @ f) / kx * w / h * .5
    if rays and S @ f > .3:
        g = cv2.resize(np.where(sky[..., None], np.clip(I - .55, 0, 3), 0).astype('f4'), (w // 2, h // 2), interpolation=cv2.INTER_AREA); hh, ww = g.shape[:2]; X, Y = np.meshgrid(np.arange(ww, dtype='f4'), np.arange(hh, dtype='f4')); acc = np.zeros_like(g); N = 60
        for i in range(N): s = 1 - .85 * i / N; acc += cv2.remap(g, (sx * ww + (X - sx * ww) * s).astype('f4'), (sy * hh + (Y - sy * hh) * s).astype('f4'), 1, borderMode=cv2.BORDER_REPLICATE) * .965 ** i
        I = I + cv2.resize(cv2.GaussianBlur(acc / N, (0, 0), 1.5), (w, h)) * .55 * rays
    b = np.clip(I - 1.0, 0, 10).astype('f4'); I = I + sum(cv2.GaussianBlur(b, (0, 0), w * s) * c for s, c in ((.002, .22), (.008, .16), (.03, .13), (.09, .06))); k = I * expo * .9; o = np.clip((k * (2.51 * k + .03)) / (k * (2.43 * k + .59) + .14), 0, 1); o = .72 * o + .28 * o * o * (3 - 2 * o); lu = o @ np.array([.21, .72, .07]); o = lu[..., None] + (o - lu[..., None]) * 1.18
    X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h)); o = o * (1 - .20 * (X ** 2 * .8 + Y ** 2 * .6) ** 1.4)[..., None]; return np.clip(o, 0, 1) ** (1 / 2.2)
def cam_of(p): c = np.load(p[:-4] + '.npz'); return c['p'], c['q'], float(c['l'])
if __name__ == '__main__': I, z = load(sys.argv[1]); o = grade(I, z, cam_of(sys.argv[1]), *map(float, sys.argv[3:])); cv2.imwrite(sys.argv[2], (o[..., ::-1] * 255).round().astype('u1'), [cv2.IMWRITE_JPEG_QUALITY, 95])
