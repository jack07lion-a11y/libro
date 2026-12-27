"""Naqshlar: girih yulduz, islimiy novda, g'isht, panjara. Takrorlanuvchi, noldan hisoblanadi."""
import numpy as np
def xy(n): a = (np.arange(n) + .5) / n; return np.meshgrid(a, a)
def ss(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def star(n=1024):
    X, Y = xy(n); d = np.full((n, n), 9.); fill = np.zeros((n, n)); ros = np.zeros((n, n))
    for cx in (0, 1, .5):
        for cy in (0, 1, .5):
            if (cx == .5) != (cy == .5): continue
            x, y = X - cx, Y - cy; q = .25; a = np.maximum(abs(x), abs(y)) - q; b = (abs(x) + abs(y)) / 2 ** .5 - q; k = np.minimum(a, b); d = np.minimum(d, abs(k)); d = np.minimum(d, abs(np.maximum(a, b) + .05))
            r, t = np.hypot(x, y), np.arctan2(y, x); p = r - .13 * (.62 + .38 * abs(np.cos(4 * t))); d = np.minimum(d, abs(p) * 1.1); fill = np.maximum(fill, ss(-k, 0, .01)); ros = np.maximum(ros, ss(-p, 0, .008))
    l = 1 - ss(d, .010, .018); return l, np.clip(1 - d / .03, 0, 1) ** .5, fill, ros
def vine(n=1024):
    """Islimiy: spiral novdalar, yaproq va gullar."""
    import cv2; S = 2; N = n * S; im = np.zeros((3 * N // 1, 3 * N), 'u1')[:N, :N]; big = np.zeros((N, N), 'u1')
    def dr(P, w):
        for ox in (-1, 0, 1):
            for oy in (-1, 0, 1): cv2.polylines(big, [((P + [ox, oy]) * N).astype('i4')], False, 255, max(1, int(w * N)), cv2.LINE_AA)
    def blob(c, a, L, w):
        t = np.linspace(0, 1, 24); s = np.sin(np.pi * t) ** .8 * w; e = np.array([np.cos(a), np.sin(a)]); f = np.array([-e[1], e[0]]); b = c + np.outer(t * L, e) + np.outer(.25 * L * t * t, f); p = np.concatenate([b + s[:, None] * f, (b - s[:, None] * f)[::-1]])
        for ox in (-1, 0, 1):
            for oy in (-1, 0, 1): cv2.fillPoly(big, [((p + [ox, oy]) * N).astype('i4')], 255, cv2.LINE_AA)
    for c0, sg in (((.25, .25), 1), ((.75, .25), -1), ((.25, .75), -1), ((.75, .75), 1)):
        c0 = np.array(c0)
        for arm in (0, np.pi):
            t = np.linspace(0, 1, 160); r = .02 + .25 * t ** .8; a = arm + sg * t * 6.6 + .4; P = c0 + np.stack([r * np.cos(a), r * np.sin(a)], -1); dr(P, .011)
            for j in range(22, 160, 17):
                q = P[j] - P[j - 1]; an = np.arctan2(q[1], q[0]); blob(P[j], an + sg * .9, .075, .014); blob(P[j], an - sg * .9, .055, .011)
        for k in range(8): blob(c0, k * np.pi / 4, .062, .017)
    for c in ((0, 0), (.5, .5), (0, .5), (.5, 0)):
        for k in range(10): blob(np.array(c, float), k * np.pi / 5, .085, .017)
    m = cv2.resize(big, (n, n), interpolation=cv2.INTER_AREA) / 255.; h = cv2.GaussianBlur(np.pad(m, 32, mode='wrap'), (0, 0), 4)[32:-32, 32:-32]; return m, h
def brick(n=1024, rows=8, cols=4):
    X, Y = xy(n); r = np.floor(Y * rows).astype(int); x = X * cols + .5 * (r % 2); c = np.floor(x).astype(int) % cols; fx, fy = x % 1, (Y * rows) % 1; e = np.minimum(np.minimum(fx, 1 - fx) * 2, np.minimum(fy, 1 - fy)); g = np.random.default_rng(3).random((rows, cols))
    return ss(e, .02, .06), ((r + c) % 2).astype(float), g[r, c]
def lattice(n=512):
    X, Y = xy(n); d = np.full((n, n), 9.)
    for a in (0, np.pi / 3, 2 * np.pi / 3): u = (X * np.cos(a) + Y * np.sin(a) * 1.1547 * .866) * 4; d = np.minimum(d, abs((u % 1) - .5) / 4)
    return ss(d, .018, .03)
