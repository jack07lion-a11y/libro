"""Finishing: temporal clean-up, 1080p, bloom, sun shafts, snow and dust with real parallax, grade, title, fades.
python3 post.py frames out.mp4 [first last]      python3 post.py frames still f out.png"""
import sys, os, subprocess as sp, numpy as np, cv2, re
from concurrent.futures import ProcessPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1920, 1080, 24; LW = np.array([.114, .587, .299], np.float32); cv2.setNumThreads(1)
ss = lambda x: (lambda t: t * t * (3 - 2 * t))(np.clip(x, 0, 1))
def film():                                       # shot list and cameras without starting Blender's scene
    import film as F; return F
def rd(p): x = cv2.imread(p, cv2.IMREAD_UNCHANGED); return x[..., :3].astype(np.float32) / (65535. if x.dtype == np.uint16 else 255.)
DIS = None
def warp(x, f): h, w = f.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); return cv2.remap(x, xx + f[..., 0], yy + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def clean(d, f, a, b):
    """neighbouring frames are moved onto this one and averaged only where they agree: grain goes, detail stays"""
    global DIS
    if DIS is None: DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    x = rd(f'{d}/{f:04d}.png'); g = lambda q: np.clip((q @ LW) * 255, 0, 255).astype(np.uint8); acc = x.copy(); wt = np.ones(x.shape[:2] + (1,), np.float32); gx = g(x)
    for j in (f - 1, f + 1):
        if j < a or j >= b or not os.path.exists(f'{d}/{j:04d}.png'): continue
        y = rd(f'{d}/{j:04d}.png'); fl = DIS.calc(gx, g(y), None); z = warp(y, fl); e = cv2.GaussianBlur(np.abs(z - x).max(2), (0, 0), 1.2) / (.010 + .035 * cv2.GaussianBlur(x @ LW, (0, 0), 2)); m = np.linalg.norm(fl, axis=2); k = (.85 * np.exp(-e * e) * np.exp(-(m / 14) ** 2))[..., None].astype(np.float32); acc += z * k; wt += k
    return acc / wt
def up(x):
    y = cv2.resize(x, (W, H), interpolation=cv2.INTER_LANCZOS4); return np.clip(y + .55 * (y - cv2.GaussianBlur(y, (0, 0), 1.3)) + .22 * (y - cv2.GaussianBlur(y, (0, 0), 3.2)), 0, 1)
def view(F, k, t):
    p, q, l, _, z = F.cam(k, t); f = (q - p) / np.linalg.norm(q - p); r = np.cross(f, [0, 0, 1.]); r /= np.linalg.norm(r); u = np.cross(r, f); return p, np.stack([r, u, f]), l / 36. * W, z
def project(F, k, t, P): p, R, fx, z = view(F, k, t); c = (P - p) @ R.T; return W / 2 + fx * c[:, 0] / c[:, 2], H / 2 - fx * c[:, 1] / c[:, 2], c[:, 2], fx, z
SHAPE = {}
def sprites(E, F, k, t, n, box, vel, size, col, seed, swirl=.12, gain=1.):
    """particles live in world space; near ones go out of focus by the lens' own circle"""
    r = np.random.default_rng(seed); B = np.array(box, float); L = B[1] - B[0]; P0 = r.random((n, 3)) * L; c = r.random((n, 3)); tt = t + F.T0[k] / FPS
    def pos(t): P = P0 + np.array(vel) * (.6 + .8 * c[:, :1]) * t + swirl * np.stack([np.sin(t * (1 + c[:, 1]) + c[:, 0] * 6), np.cos(t * (1.2 + c[:, 2]) + c[:, 1] * 6), np.sin(t * 1.4 + c[:, 2] * 6)], 1); return P % L + B[0]
    x, y, d, fx, z = project(F, k, t, pos(tt)); x2, y2, d2, _, _ = project(F, k, t + .015, pos(tt + .015)); ap = F.cam(k, t)[2] / 36. / F.cam(k, t)[3] * .036
    for i in np.where((d > .35) & (d2 > .35) & (x > -60) & (x < W + 60) & (y > -60) & (y < H + 60))[0]:
        s = size * (.5 + c[i, 0]) * fx / d[i]; coc = min(abs(1 / d[i] - 1 / z) * ap * W * .55 * 26, 34.); R = np.hypot(max(s, .7), coc); a = gain * float(min(1, (max(s, .8) / R) ** 2 * 1.6)) * (.4 + .6 * c[i, 1]) * float(min(1, (d[i] - .35) / .5)) * float(np.exp(-d[i] / 14)); 
        if abs(x2[i] - x[i]) + abs(y2[i] - y[i]) > 200: continue
        cv2.line(E, (int(x[i] * 16), int(y[i] * 16)), (int(x2[i] * 16), int(y2[i] * 16)), tuple(float(q * a) for q in col), max(1, int(round(2 * R))), cv2.LINE_AA, 4)
def shafts(x, sx, sy, amt):
    h, w = H // 4, W // 4; s = cv2.resize(x, (w, h), interpolation=cv2.INTER_AREA); b = np.clip((s @ LW - .72) / .28, 0, 1)[..., None] * s; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cx, cy = sx / 4, sy / 4; o = b.copy()
    for i in range(4): k = 1 - .16 * (i + 1) / 4 * 1.2; M = np.float32([[k, 0, cx * (1 - k)], [0, k, cy * (1 - k)]]); o = .5 * o + .5 * cv2.warpAffine(o, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) if False else np.maximum(o * .55, 0) + .45 * cv2.warpAffine(o, cv2.invertAffineTransform(M), (w, h), flags=cv2.INTER_LINEAR)
    return cv2.resize(cv2.GaussianBlur(o, (0, 0), 5), (W, H), interpolation=cv2.INTER_CUBIC) * amt
_T = {}
def title():
    if 't' not in _T:
        from PIL import Image, ImageDraw, ImageFont; im = Image.new('L', (W, H)); d = ImageDraw.Draw(im); f = ImageFont.truetype(D + '/../../src/fonts/title.ttf', 118); s = 'SADO'; sp_ = 46; w = sum(d.textlength(c, font=f) for c in s) + sp_ * 3; x = 390 - w / 2
        for c in s: d.text((x, 175), c, 255, font=f); x += d.textlength(c, font=f) + sp_
        _T['t'] = np.asarray(im, np.float32) / 255
    return _T['t']
def finish(d, f):
    F = film(); k = [n for n, _ in F.SHOTS if F.T0[n] <= f][-1]; a = F.T0[k]; t = (f - a) / FPS; x = up(clean(d, f, a, a + F.LEN[k])); warm = F.sky(k, t)[0]; E = np.zeros((H, W, 3), np.float32)
    if warm < .9 and k != 'C': wd = F.WIND[k]; sprites(E, F, k, t, 420, ((-4.5, -4.5, 0), (7.5, 3.5, 4.2)), (-.30 - .55 * wd, .10 * wd, -.42), .0062, (1., .94, .88), 3, gain=.85 * (1 - warm))
    if k == 'C': sprites(E, F, k, t, 500, ((2.6, -5, -4), (13, 6, 5)), (-1.2, .3, -.45), .007, (.9, .85, .8), 3, gain=.6)
    if warm > .3: sprites(E, F, k, t, 260, ((-4.5, -4.5, 0), (5.5, 4.5, 3.6)), (-.05, .03, .05), .0046, (.38, .72, 1.), 9, .16, gain=.75 * warm)
    x = 1 - (1 - x) * (1 - np.clip(E, 0, 1) * .8)
    xx0 = np.arange(W)[None]
    if k == 'C':                                   # the far lantern: its halo drowns with it
        v = x @ LW; m = ss((v - np.median(v) - .16) / .25) * (np.abs(xx0 - W * .5) < W * .3); m = m[..., None].astype(np.float32); g = sum(cv2.GaussianBlur(m, (0, 0), s)[..., None] * q for s, q in ((10, 3.5), (32, 9.), (95, 26.))); x = 1 - (1 - x) * (1 - np.clip(g * np.array([.10, .40, .95], np.float32) * .60, 0, 1))
    s = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = s * np.clip((s @ LW - .62) / .38, 0, 1)[..., None]; bl = sum(cv2.GaussianBlur(b, (0, 0), q) * w for q, w in ((3, .35), (10, .35), (30, .45))); x = 1 - (1 - x) * (1 - np.clip(cv2.resize(bl, (W, H), interpolation=cv2.INTER_CUBIC) * np.array([.55, .75, .95], np.float32) * (.38 + .25 * warm), 0, 1))
    if warm > .4:
        p, R, fx, _ = view(F, k, t); c = R @ np.array(F.wd.norm([.93, .30, .165]))
        if c[2] > .2: x = 1 - (1 - x) * (1 - np.clip(shafts(x, W / 2 + fx * c[0] / c[2], H / 2 - fx * c[1] / c[2], np.array([.22, .36, .50], np.float32) * (warm - .4) / .6), 0, 1))
    if k == 'I' and t > F.STRIKE: x = x * (1 + .16 * np.exp(-(t - F.STRIKE) * 7))
    if k == 'J':                                   # the sound itself: a thin lens of air running outwards
        u = t / 1.25
        if 0 < u < 1: P, Q, _, _, _ = project(F, k, t, np.array([[-2.5, 0, 2.2]])); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = (xx - P[0]), (yy - Q[0]) * 1.25; r = np.hypot(dx, dy) + 1e-3; q = np.exp(-((r - u * W * 1.15) / (50 + 60 * u)) ** 2) * (1 - u) ** .8 * 15; x = cv2.remap(x.astype(np.float32), (xx - dx / r * q).astype(np.float32), (yy - dy / r * q).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); x = x * (1 + (q / 15 * .10)[..., None])
    # grade: a gentle curve, cool or warm split, richer mids, vignette, whisper of grain
    x = np.clip(x, 0, 1); x = x + .22 * (x * x * (3 - 2 * x) - x); y = (x @ LW)[..., None]; x = y + (x - y) * (1.12 + .06 * warm); sh = (1 - y) ** 2 * y * 4; x = x + sh * np.array([.012, .002, -.010], np.float32) * (1 - warm) + sh * np.array([-.010, .001, .012], np.float32) * warm
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); v = np.hypot(xx / W - .5, (yy / H - .5) * .75); x = x * (1 - .55 * np.clip(v - .28, 0, 1) ** 1.4 * 1.8)[..., None]
    g = f / FPS; END = F.TOTAL / FPS
    if k == 'M':
        T = title(); al = float(ss((t - 2.75) / 1.0)); glow = cv2.GaussianBlur(T, (0, 0), 16); sh_ = cv2.GaussianBlur(T, (0, 0), 7); x = x * (1 - (.38 * sh_ * al)[..., None]); x = 1 - (1 - np.clip(x, 0, 1)) * (1 - (glow * .30 * al)[..., None] * np.array([.35, .65, 1.], np.float32)); m = (T * al)[..., None]; x = x * (1 - m) + np.array([.80, .93, 1.], np.float32) * m
    x = np.clip(x, 0, 1) * float(ss(g / .7)) * float(ss((END - g) / .85)); r = np.random.default_rng(f); n = r.normal(0, 1, (H, W)).astype(np.float32); x = x + (cv2.GaussianBlur(n, (0, 0), .7) * .0055 * np.sqrt(np.clip(x @ LW, 0, 1)))[..., None] + r.uniform(-.5, .5, (H, W, 1)).astype(np.float32) / 255
    return (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)
def job(a): return finish(*a).tobytes()
if __name__ == '__main__':
    d = sys.argv[1]
    if sys.argv[2] == 'still': cv2.imwrite(sys.argv[4], finish(d, int(sys.argv[3]))); sys.exit()
    F = film(); a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, F.TOTAL - 1); fr = [f for f in range(a, b + 1) if os.path.exists(f'{d}/{f:04d}.png')]
    ff = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', sys.argv[2]], stdin=sp.PIPE)
    with ProcessPoolExecutor(int(os.environ.get('PW', 4))) as ex:
        for i in range(0, len(fr), 16):
            for q in ex.map(job, [(d, f) for f in fr[i:i + 16]]): ff.stdin.write(q)
    ff.stdin.close(); print('done', len(fr), ff.wait())
