"""From rendered frames to the finished print: temporal clean-up, shutter blur, 1440p, rain and sparks with real trajectories, grade, chameleon signature.
python3 print.py <framesdir> <shot> <out.mp4> [w]      python3 print.py <framesdir> <shot> still <frame> out.jpg"""
import sys, os, json, glob, subprocess as sp, numpy as np, cv2, sign
from rig import ss
D = os.path.dirname(os.path.abspath(__file__)); CUE = json.load(open(D + '/../audio/cues.json')); T0 = CUE['shots']; FPS = 24; LW = np.array([.114, .587, .299], np.float32); cv2.setNumThreads(1)
DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
rd = lambda p: cv2.imread(p, cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float32) / (65535. if cv2.imread(p, cv2.IMREAD_UNCHANGED).dtype == np.uint16 else 255.)
g8 = lambda x: np.clip((x @ LW) ** .6 * 255, 0, 255).astype(np.uint8)
def warp(x, fl, k=1.): h, w = fl.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); k = np.float32(k); return cv2.remap(x, xx + fl[..., 0] * k, yy + fl[..., 1] * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def clean(P, i, C):
    """neighbours moved onto this frame and averaged where they agree, then a 180-degree shutter along the motion"""
    get = lambda j: C.setdefault(j, rd(P[j])) if 0 <= j < len(P) else None
    x = get(i); g = g8(x); acc, W = x.copy(), np.ones(x.shape[:2] + (1,), np.float32); F = {}
    for d in (-1, 1):
        y = get(i + d)
        if y is None: continue
        f = DIS.calc(g, g8(y), None); F[d] = f; z = warp(y, f); e = cv2.GaussianBlur(np.abs(z - x).max(2), (0, 0), 1.6) / (.012 + .10 * cv2.GaussianBlur((x @ LW), (0, 0), 2)); w = (.9 * np.exp(-e * e))[..., None]; acc += z * w; W += w
    x = acc / W; v = (F[1] - F[-1]) / 2 if len(F) == 2 else (F.get(1) if 1 in F else -F[-1] if -1 in F else None)
    if v is not None:
        v = cv2.GaussianBlur(v, (0, 0), 2.); m = np.linalg.norm(v, axis=2); v = v * np.minimum(1, 60 / (m + 1e-6))[..., None]; n = 9; x = sum(warp(x, v, k) for k in np.linspace(-.24, .24, n)) / n if m.max() > 1.2 else x
    for j in list(C):
        if j < i - 1: del C[j]
    return x
def rain(x, loc, t, a):
    """three depths of falling water; every drop keeps its own path from frame to frame"""
    h, w = x.shape[:2]; r = np.random.default_rng(3); k_ = w / 1200
    for n, ln, th, k, bl, sp_ in ((900, .035, 1, .15, .4, 1.9), (260, .075, 1, .20, .7, 3.4), (40, .17, 2, .10, 2.6, 6.5)):
        E = np.zeros((h, w), np.float32); n = int(n * a); X0, Y0, c = r.random((3, n)); v = sp_ * (1 + .3 * c); y = Y0 + v * t; cy = np.floor(y); X = (X0 + .618 * cy + .07 * np.sin(cy * 9 + X0 * 40)) % 1.; y = (y - cy) * 1.4 - .2; gust = .20 + .05 * np.sin(1.3 * t)
        for p, q, b in zip(X * 1.25 - .02, y, c): px = p * w - q * h * gust; py = q * h; l = ln * h * (1 + b) * 1.5; cv2.line(E, (int(px * 16), int(py * 16)), (int((px - l * gust) * 16), int((py + l) * 16)), .5 + .5 * float(b), max(1, int(round(th * k_ * .7))), cv2.LINE_AA, 4)
        x = x + cv2.GaussianBlur(E, (0, 0), bl * k_)[..., None] * k * (.10 + 1.5 * loc) * np.array([1.1, 1., .88], np.float32)
    return x
def embers(x, t, n, burst=None):
    h, w = x.shape[:2]; r = np.random.default_rng(5); E = np.zeros_like(x); k_ = w / 1200; a, b, c, d, p = r.random((5, n)); L = 1.6 + 2.6 * c; u = t / L + p; cy = np.floor(u); u = u - cy; X = (a + .37 * cy + .10 * u * (d - .2) + .022 * np.sin(5 * u + 9 * d + 2.2 * t)) % 1.; Y = 1.02 - (.30 + .75 * d) * u ** .9 - .02 * np.sin(3 * t + 20 * c); fade = np.sin(np.pi * u) ** .6 * (.65 + .35 * np.sin(19 * t * (1 + c) + 40 * a)); s = (.35 + 1.7 * c ** 4) * k_
    vx = (.10 * (d - .2) + .11 * np.cos(5 * u + 9 * d + 2.2 * t) * .2) / L; vy = -(.30 + .75 * d) / L
    for i in range(n): px, py = X[i] * w, Y[i] * h; cv2.line(E, (int(px * 16), int(py * 16)), (int((px - vx[i] * w * .022) * 16), int((py - vy[i] * h * .022) * 16)), tuple(float(q) * float(fade[i]) * (.35 + .65 * float(d[i])) for q in (.10, .42, 1.)), max(1, int(round(s[i]))), cv2.LINE_AA, 4)
    E += 1.8 * cv2.GaussianBlur(E, (0, 0), w * .004); return 1 - (1 - np.clip(x, 0, 1)) * (1 - np.clip(E, 0, 1))
def sparks(x, t, c):
    """steel on steel"""
    if t < 0 or t > .8: return x
    h, w = x.shape[:2]; r = np.random.default_rng(2); E = np.zeros_like(x); n = 170; a = r.normal(-.9, 1.0, n); v = r.gamma(2., .28, n); l = r.uniform(.15, .75, n)
    pos = lambda q: (c[0] * w + v * np.cos(a) * q * w * .75 * (1 - .5 * q), c[1] * h + v * np.sin(a) * q * w * .75 * (1 - .5 * q) + .5 * 1.4 * h * q * q); X, Y = pos(t); U, V = pos(max(t - .022, 0))
    for i in range(n):
        f = float(np.clip(1 - t / l[i], 0, 1))
        if f > 0: cv2.line(E, (int(X[i] * 16), int(Y[i] * 16)), (int(U[i] * 16), int(V[i] * 16)), (.35 * f, .75 * f, 1. * f), max(1, int(w / 900)), cv2.LINE_AA, 4)
    E += 2.2 * cv2.GaussianBlur(E, (0, 0), w * .006); return 1 - (1 - np.clip(x, 0, 1)) * (1 - np.clip(E, 0, 1))
_v = {}
def grade(x, f):
    h, w = x.shape[:2]; x = np.clip((x - .020) / .95, 0, 1); c = x * x * (3 - 2 * x); x = .55 * x + .45 * c; y = (x @ LW)[..., None]; x = y + (x - y) * 1.06; x += (1 - np.clip(y * 3, 0, 1)) * y * np.array([.22, .05, -.10], np.float32); s = cv2.resize(x * np.clip((y - .5) / .4, 0, 1), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); b = cv2.resize(cv2.GaussianBlur(s, (0, 0), w * .018 / 4), (w, h)); x = 1 - (1 - np.clip(x, 0, 1)) * (1 - b * np.array([.25, .32, .55], np.float32))
    if (h, w) not in _v: yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); _v[h, w] = (1 - .6 * np.clip(np.hypot(xx / w - .5, (yy / h - .5) * .7) - .30, 0, 1) ** 1.3 * 1.6)[..., None]
    x *= _v[h, w]; r = np.random.default_rng(f + 11); g = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), .7) * 1.9; y = (x @ LW); return x + (g * (.0045 + .010 * np.sqrt(np.clip(y, 0, 1)) * (1 - y)))[..., None]
def up(x, w):
    h = w * 9 // 16; y = cv2.resize(x, (w, h), interpolation=cv2.INTER_LANCZOS4 if x.shape[1] < w else cv2.INTER_AREA); 
    if x.shape[1] < w: y = y + .55 * (y - cv2.GaussianBlur(y, (0, 0), 1.5)) + .20 * (y - cv2.GaussianBlur(y, (0, 0), 4.))
    return np.clip(y, 0, 1)
def finish(x, k, f, o, w, spark=None):
    t = f / FPS; x = up(x, w); T = T0[k] + t; h = x.shape[0]; s = cv2.resize(x @ LW, (w // 8, h // 8), interpolation=cv2.INTER_AREA); loc = cv2.resize(cv2.GaussianBlur(s, (0, 0), w * .03 / 8), (w, h))[..., None]
    if o.get('rain'): x = rain(x, loc, T, o['rain'])
    if o.get('embers'): x = embers(x, T, int(o['embers'] * 1.3))
    if k == 's25': x = sparks(x, t - .32, (.50, .37)); x = x * float(1 - ss((t - .80) / .18))
    if k == 's29': x = x * float(np.clip((CUE['title'] - .2 - t) / .7, 0, 1))
    if k == 's26': x = x * float(ss(t / .5))
    x = grade(x, int(T * FPS)); return sign.sign((np.clip(x, 0, 1) * 255 + np.random.default_rng(f).random(x.shape, np.float32)).clip(0, 255).astype(np.uint8), .75)
if __name__ == '__main__':
    fd, k, out = sys.argv[1:4]; P = sorted(glob.glob(f'{fd}/{k}/????.png')); o = json.load(open(f'{fd}/{k}/post.json')); C = {}
    if out == 'still': i = int(sys.argv[4]); i = [os.path.basename(p) for p in P].index(f'{i:04d}.png') if len(P) else 0; f = int(os.path.basename(P[i])[:4]); cv2.imwrite(sys.argv[5], finish(clean(P, i, C) if len(sys.argv) < 7 else rd(P[i]), k, f, o, 2560), [1, 94]); sys.exit()
    w = int(sys.argv[4]) if len(sys.argv) > 4 else 2560; ff = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{w * 9 // 16}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '11', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', out + '.part.mp4'], stdin=sp.PIPE)
    for i in range(len(P)): ff.stdin.write(finish(clean(P, i, C), k, int(os.path.basename(P[i])[:4]), o, w).tobytes())
    ff.stdin.close(); assert ff.wait() == 0; os.replace(out + '.part.mp4', out)
