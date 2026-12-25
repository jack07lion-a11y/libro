"""Ornament painter: every pattern is drawn here from splines and rosettes (nothing downloaded)."""
import numpy as np, cv2, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache')
class Tile:
    def __init__(s, n, h=None): s.n = n; s.h = h or n; s.m = np.zeros((s.h, n), np.uint8)
    def poly(s, P, val=255):
        P = np.asarray(P, float)
        for ox in (-s.n, 0, s.n):
            for oy in (-s.h, 0, s.h):
                q = P + [ox, oy]
                if q[:, 0].max() < 0 or q[:, 0].min() > s.n or q[:, 1].max() < 0 or q[:, 1].min() > s.h: continue
                cv2.fillPoly(s.m, [np.round(q * 16).astype(np.int32)], int(val), cv2.LINE_AA, 4)
    def stroke(s, P, w, val=255):
        P = np.asarray(P, float); w = np.broadcast_to(w, len(P)); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9; n = np.c_[-t[:, 1], t[:, 0]] * w[:, None] / 2
        s.poly(np.r_[P + n, (P - n)[::-1]], val)
    def leaf(s, p, a, L, W, val=255, vein=True):
        t = np.linspace(0, 1, 20); w = W * np.sin(np.pi * t ** .8) * (1 - .25 * t); c = .18 * L * np.sin(np.pi * t); d = np.array([np.cos(a), np.sin(a)]); n = np.array([-d[1], d[0]]); C = p + np.outer(t * L, d) + np.outer(c, n)
        s.poly(np.r_[C + np.outer(w, n) / 2, (C - np.outer(w, n) / 2)[::-1]], val)
        if vein: s.stroke(C[2:16], max(1.5, W * .09), 70)
    def flower(s, p, r, a=0, k=6, val=255, inner=True):
        for i in range(k):
            b = a + 2 * np.pi * i / k; t = np.linspace(0, 2 * np.pi, 40); w = np.pi * r * .40 / k * 2.1; x = r * .56 + r * .44 * np.cos(t); y = w * .62 * np.sin(t) * (1 + .35 * np.cos(t)); x -= r * .07 * (np.abs(y) < w * .12) * (np.cos(t) > 0)
            s.poly(p + np.c_[x * np.cos(b) - y * np.sin(b), x * np.sin(b) + y * np.cos(b)], val)
            for q in (-.16, 0, .16): s.stroke(p + np.outer(np.linspace(.3, .72 - abs(q), 6) * r, [np.cos(b + q), np.sin(b + q)]), max(1.2, r * .025), 120)
        if inner:
            t = np.linspace(0, 6.3, 30); c = lambda q: p + q * np.c_[np.cos(t), np.sin(t)]; s.poly(c(r * .25), 60); s.poly(c(r * .18), 255); s.poly(c(r * .08), 90)
    def scroll(s, p, a, R, sgn, w, turns=1.5, leaves=6):
        t = np.linspace(0, 1, 90); th = a + sgn * t * turns * 2 * np.pi; r = R * (1 - t) ** .75; c = p + R * np.array([np.cos(a + np.pi), np.sin(a + np.pi)]) * 0
        P = c + np.c_[r * np.cos(th), r * np.sin(th)]; s.stroke(P, w * (1 - .6 * t)); 
        for i in np.linspace(4, 58, leaves).astype(int):
            d = P[i + 1] - P[i]; b = np.arctan2(d[1], d[0]); s.leaf(P[i], b - sgn * .8, R * .42 * (1 - .4 * t[i]), R * .17); 
        s.flower(p, R * .27, a, 5)
def vine(n=2048, c=4, seed=3):
    """dense scrolling arabesque, tileable"""
    T = Tile(n); g = n / c; rng = np.random.default_rng(seed)
    for i in range(c):
        for j in range(c):
            p = np.array([(i + .5) * g, (j + .5) * g]); s = 1 if (i + j) % 2 else -1; T.scroll(p, np.pi / 2 * ((i + 2 * j) % 4) + .3, g * .46, s, g * .045, 1.35, 6)
    for i in range(c):
        for j in range(c): p = np.array([i * g, j * g]); [T.leaf(p, k * np.pi / 2 + np.pi / 4, g * .17, g * .08) for k in range(4)]; T.flower(p, g * .07, 0, 4)
    return T.m
def sparse(n=2048, seed=4):
    """larger motifs with air between them (tunic field)"""
    T = Tile(n); g = n / 2
    for i in range(2):
        for j in range(2):
            p = np.array([(i + .25 + .5 * (j % 2)) * g, (j + .5) * g]); T.flower(p, g * .13, .2, 8)
            for k in range(4):
                a = k * np.pi / 2 + .5; q = p + g * .29 * np.array([np.cos(a), np.sin(a)]); T.scroll(q, a + np.pi, g * .13, 1 if k % 2 else -1, g * .018, 1.2, 4)
    return T.m
def border(w=2048, h=256):
    """running band: two rails, guilloche vine and rosettes"""
    T = Tile(w, h); k = 8; g = w / k; x = np.linspace(0, w, 800)
    for y, q in ((14, 14), (h - 14, 14), (34, 5), (h - 34, 5)): cv2.rectangle(T.m, (0, y - q // 2), (w, y + q // 2), 255, -1)
    y = h / 2 + h * .17 * np.sin(2 * np.pi * x / g); T.stroke(np.c_[x, y], 9)
    for i in range(k):
        for s, o in ((1, .25), (-1, .75)):
            p = np.array([(i + o) * g, h / 2 - s * h * .10]); T.flower(p, h * .125, .3, 6); T.leaf(p + [g * .12, s * 10], s * .9, g * .2, h * .10); T.leaf(p + [-g * .12, s * 10], np.pi - s * .9, g * .2, h * .10)
    return T.m
def cloak(n=4096, seed=11):
    """cream silk with scattered golden six-petal flowers: colour + height"""
    rng = np.random.default_rng(seed); T = Tile(n); pts = []; lv = Tile(n)
    for _ in range(6000):
        p = rng.random(2) * n
        if all(np.linalg.norm(p - q) > n * .100 for q, _ in pts) and (p > n * .055).all() and (p < n * .945).all(): pts.append((p, rng.uniform(.030, .049) * n))
    for p, r in pts:
        a = rng.random() * 6.28
        for k in range(rng.integers(1, 3)): b = a + rng.uniform(0, 6.28); lv.leaf(p + r * .75 * np.array([np.cos(b), np.sin(b)]), b, r * .95, r * .42)
        T.flower(p, r, a, 6)
    for _ in range(420):
        p = rng.random(2) * n
        if all(np.linalg.norm(p - q) > r * 1.6 for q, r in pts): (T if rng.random() < .5 else lv).leaf(p, rng.random() * 6.28, n * .012, n * .005, 255, False)
    lv.m[T.m > 0] = 0; return T.m, lv.m
def main():
    os.makedirs(D, exist_ok=True); blur = lambda m, s: cv2.GaussianBlur(m, (0, 0), s)
    for k, m in dict(vine=vine(), sparse=sparse(), border=border()).items(): cv2.imwrite(f'{D}/{k}.png', m)
    f, l = cloak(); cv2.imwrite(f'{D}/cloak.png', np.dstack([blur(np.maximum(f, l), 3), l, f]))
if __name__ == '__main__':
    main(); I = [cv2.resize(cv2.imread(f'{D}/{k}.png'), (640, 640 if k != 'border' else 80)) for k in ('vine', 'sparse', 'cloak', 'border')]
    cv2.imwrite('/tmp/claude-0/s/256761200258/scratchpad/w/tex.jpg', np.hstack(I[:3])); cv2.imwrite('/tmp/claude-0/s/256761200258/scratchpad/w/tex2.jpg', I[3])
