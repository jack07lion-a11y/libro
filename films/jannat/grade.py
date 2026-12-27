"""Yakuniy rang: havo tumani (masofa bo'yicha), nur taralishi, kino rangi."""
import numpy as np, cv2, OpenEXR, sys
def load(p):
    f = OpenEXR.File(p); ch = {}
    for part in f.parts:
        for k, v in part.channels.items(): ch[k] = v.pixels
    rgb = z = None
    for k, v in ch.items():
        if 'Combined' in k and v.ndim == 3: rgb = v[..., :3]
        if 'Depth' in k: z = v if v.ndim == 2 else v[..., 0]
    if rgb is None: rgb = np.stack([ch[[k for k in ch if 'Combined' in k and k.endswith(e)][0]] for e in ('.R', '.G', '.B')], -1)
    return rgb.astype('f4'), z.astype('f4')
def grade(I, z, expo=.92):
    h, w = z.shape; Y = np.linspace(0, 1, h)[:, None]; sky = z > 5e4; d = np.where(sky, 0, z); f = 1 - np.exp(-np.clip(d - 250, 0, None) / 9500.); f = f * .92; X = np.linspace(-1, 1, w)[None]; hz = np.stack([0.78 + .30 * np.exp(-(X / .7) ** 2) + 0 * Y, .64 + .16 * np.exp(-(X / .7) ** 2) + 0 * Y, .60 + 0 * X + 0 * Y], -1); I = I * (1 - f[..., None]) + hz * f[..., None]; I = np.clip(I, 0, 40)
    b = np.clip(I - 1.15, 0, 12); g = sum(cv2.GaussianBlur(b, (0, 0), w * s) * a for s, a in ((.0025, .20), (.009, .13), (.035, .09))); I = I + g; I = I * expo
    k = I * .9; A = np.array([[.8424, .0784, .0792], [.0423, .8786, .0791], [.0424, .0784, .8791]]); 
    o = (k * (2.51 * k + .03)) / (k * (2.43 * k + .59) + .14); o = np.clip(o, 0, 1); o = o * (1 - .22) + .22 * (o * o * (3 - 2 * o)); l = o @ np.array([.21, .72, .07], 'f4'); o = l[..., None] + (o - l[..., None]) * 1.16; r = (X ** 2 + ((Y - .5) * 2) ** 2 * .7); o = o * (1 - .13 * r ** 1.5)[..., None]; o = np.clip(o, 0, 1) ** (1 / 2.2); return o
if __name__ == '__main__': I, z = load(sys.argv[1]); o = grade(I, z); cv2.imwrite(sys.argv[2], (o[..., ::-1] * 255).round().astype('u1'), [cv2.IMWRITE_JPEG_QUALITY, 95])
