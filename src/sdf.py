"""Tiny implicit-surface sculpting engine (numba). Everything organic in the project is carved with it."""
import numpy as np, numba as nb
from scipy.interpolate import PchipInterpolator, CubicSpline
from skimage.measure import marching_cubes

UNION, SUB, RIDGE, INTER = 0, 1, 2, 3

def norm(v):
    v = np.asarray(v, float); return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)

class Sculpt:
    def __init__(s): s.meta = []; s.data = []; s.off = 0; s.M = None; s.sc = 1.; s.full = 0
    def _add(s, typ, op, k, amp, arr, n, c, rad):
        s.meta.append([typ, op, k, amp, s.off, n, *c, rad, s.full]); a = np.asarray(arr, float).ravel(); s.data.append(a); s.off += a.size
    def frame(s, M):            # 4x4 local->world used by following calls (None = world)
        s.M = None if M is None else np.asarray(M, float); s.sc = 1. if M is None else float(np.linalg.norm(s.M[:3, 0]))
    def _p(s, p):
        p = np.asarray(p, float); return p if s.M is None else p @ s.M[:3, :3].T + s.M[:3, 3]
    def _d(s, d):
        d = np.asarray(d, float); return d if s.M is None else d @ s.M[:3, :3].T
    def ell(s, c, r, axes=None, op=UNION, k=.02, amp=0, mir=True):
        """ellipsoid; axes = (x-dir, z-ish dir) of the ellipsoid frame"""
        c = s._p(c); r = np.broadcast_to(np.asarray(r, float), 3) * s.sc; k *= s.sc; amp *= s.sc
        if axes is None: axes = ((1, 0, 0), (0, 0, 1))
        X = norm(s._d(axes[0])); Z = s._d(axes[1]); Y = norm(np.cross(Z, X)); Z = np.cross(X, Y)
        for m in ((1, -1) if mir else (1,)):
            f = np.array([1, m, 1.]); s._add(0, op, k, amp, np.r_[c * f, X * f, Y * f, Z * f, r], 1, c * f, r.max())
    def tube(s, pts, w, hu=None, hd=None, lat=(0, 1, 0), op=UNION, k=.02, amp=0, mir=False, n=40, cap=None):
        """swept elliptical tube: w lateral half width, hu/hd half heights on the two normal sides"""
        P = s._p(pts); m = len(P); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t /= t[-1]
        n = int(n * 1.5); T = np.linspace(0, 1, n)
        f = lambda a: PchipInterpolator(t, np.broadcast_to(np.asarray(a, float), m))(T) * s.sc
        k *= s.sc; amp *= s.sc
        C = CubicSpline(t, P)(T) if m > 2 else P[0] + (P[-1] - P[0]) * T[:, None]
        tan = norm(np.gradient(C, axis=0)); L = norm(s._d(lat)); L = np.broadcast_to(L, C.shape)
        N = norm(np.cross(tan, L)); L = norm(np.cross(N, tan))
        w_ = f(w); hu_ = w_ if hu is None else f(hu); hd_ = hu_ if hd is None else f(hd)
        cp = np.minimum(w_, np.minimum(hu_, hd_)) if cap is None else np.interp(T, [0, 1], cap) * s.sc
        for g in ((1, -1) if mir else (1,)):
            q = np.array([1, g, 1.]); rows = np.c_[C * q, tan * q, L * q, N * q, w_, hu_, hd_, cp]
            c = rows[:, :3].mean(0); R = np.linalg.norm(rows[:, :3] - c, axis=1).max() + max(w_.max(), hu_.max(), hd_.max())
            s._add(1, op, k, amp, rows, n, c, R)
    def arrays(s): return np.array(s.meta, float), np.concatenate(s.data)
    def eval(s, P): return eval_pts(np.asarray(P, float).reshape(-1, 3), *s.arrays()).reshape(np.shape(P)[:-1])
    def mesh(s, lo, hi, h, half=False):
        """polygonise; half=True evaluates y>=0 only and mirrors"""
        lo = np.array(lo, float); hi = np.array(hi, float)
        if half: lo[1] = 0
        B = 12; nb_ = np.ceil((hi - lo) / (h * B)).astype(int)
        V = volume(lo, h, nb_, B, *s.arrays())
        v, f, _, _ = marching_cubes(V, 0.0); v = v * h + lo
        # weld to exact surface + drop slivers
        if half:
            on = v[:, 1] < h * 1e-3; v[on, 1] = 0
            idx = np.arange(len(v)); m = np.where(on, idx, 0); mv = v[~on] * [1, -1, 1]
            m[~on] = len(v) + np.arange((~on).sum()); v = np.r_[v, mv]; f = np.r_[f, m[f][:, ::-1]]
            a = f; good = (a[:, 0] != a[:, 1]) & (a[:, 1] != a[:, 2]) & (a[:, 0] != a[:, 2]); f = f[good]
        return v, f[:, ::-1] if signed_vol(v, f) < 0 else f

def signed_vol(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; return np.einsum('ij,ij->', a, np.cross(b, c))

@nb.njit(fastmath=True, inline='always')
def _ell(t, u, n, a, b, c):
    k0 = np.sqrt((t / a) ** 2 + (u / b) ** 2 + (n / c) ** 2)
    k1 = np.sqrt((t / a ** 2) ** 2 + (u / b ** 2) ** 2 + (n / c ** 2) ** 2)
    if k1 < 1e-9: return -min(a, b, c)
    return k0 * (k0 - 1) / k1

@nb.njit(fastmath=True)
def _prim(m, D, x, y, z):
    o = int(m[4]); n = int(m[5])
    if m[0] == 0:
        dx = x - D[o]; dy = y - D[o + 1]; dz = z - D[o + 2]
        return _ell(dx * D[o+3] + dy * D[o+4] + dz * D[o+5], dx * D[o+6] + dy * D[o+7] + dz * D[o+8],
                    dx * D[o+9] + dy * D[o+10] + dz * D[o+11], D[o+12], D[o+13], D[o+14]), .5
    best = 1e18; bi = 0; bt = 0.0
    for i in range(n - 1):
        a = o + i * 16; b = a + 16
        ex = D[b] - D[a]; ey = D[b+1] - D[a+1]; ez = D[b+2] - D[a+2]
        px = x - D[a]; py = y - D[a+1]; pz = z - D[a+2]
        t = (px * ex + py * ey + pz * ez) / (ex * ex + ey * ey + ez * ez + 1e-18)
        t = 0. if t < 0 else (1. if t > 1 else t)
        d = (px - t * ex) ** 2 + (py - t * ey) ** 2 + (pz - t * ez) ** 2
        if d < best: best = d; bi = a; bt = t
    q = np.empty(16)
    for j in range(16): q[j] = D[bi + j] * (1 - bt) + D[bi + 16 + j] * bt
    dx = x - q[0]; dy = y - q[1]; dz = z - q[2]
    t = dx * q[3] + dy * q[4] + dz * q[5]; u = dx * q[6] + dy * q[7] + dz * q[8]; v = dx * q[9] + dy * q[10] + dz * q[11]
    if not ((bi == o and bt == 0) or (bi == o + (n - 2) * 16 and bt == 1)): t = 0.
    return _ell(t, u, v, max(q[15], 1e-4), max(q[12], 1e-4), max(q[13] if v > 0 else q[14], 1e-4)), ((bi - o) / 16 + bt) / (n - 1)

@nb.njit(fastmath=True)
def _field(M, D, ids, x, y, z):
    d = 1e3
    for i in ids:
        m = M[i]; e, sp = _prim(m, D, x, y, z); k = m[2]; op = m[1]
        if op == 0:
            h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
        elif op == 1:
            h = max(k - abs(d + e), 0.) / k; d = max(d, -e) + h * h * k * .25
        elif op == 3:
            h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
        else:
            e = max(e, 0.); f = min(min(sp, 1 - sp) / .30, 1.) if m[10] == 0 else (min((1 - sp) / .30, 1.)); f = f * f * (3 - 2 * f); d -= m[3] * f * np.exp(-(e / k) ** 2)
    return d

@nb.njit(parallel=True, fastmath=True)
def eval_pts(P, M, D):
    ids = np.arange(len(M)); out = np.empty(len(P))
    for i in nb.prange(len(P)): out[i] = _field(M, D, ids, P[i, 0], P[i, 1], P[i, 2])
    return out

@nb.njit(parallel=True, fastmath=True)
def volume(lo, h, nbk, B, M, D):
    nx, ny, nz = nbk[0] * B, nbk[1] * B, nbk[2] * B
    V = np.empty((nx, ny, nz), np.float32); R = h * B * .87; K = len(M)
    for bi in nb.prange(nbk[0] * nbk[1]):
        bx = bi // nbk[1]; by = bi % nbk[1]
        ids = np.empty(K, np.int64); al = np.arange(K)
        for bz in range(nbk[2]):
            cx = lo[0] + (bx * B + B / 2) * h; cy = lo[1] + (by * B + B / 2) * h; cz = lo[2] + (bz * B + B / 2) * h
            # keep only primitives whose bounding sphere can touch this block
            c = 0
            for i in range(K):
                g = np.sqrt((M[i, 6] - cx) ** 2 + (M[i, 7] - cy) ** 2 + (M[i, 8] - cz) ** 2)
                pad = R + max(3 * M[i, 2] if M[i, 1] == 2 else 1.5 * M[i, 2], .03)
                if M[i, 1] != 3:
                    if g > M[i, 9] + pad: continue
                    if M[i, 0] == 1:                      # tube: test the axis samples too
                        o = int(M[i, 4]); keep = False
                        for q in range(o, o + int(M[i, 5]) * 16, 16):
                            rr = max(D[q+12], D[q+13], D[q+14]) + pad + .03
                            if (D[q]-cx)**2 + (D[q+1]-cy)**2 + (D[q+2]-cz)**2 < rr * rr: keep = True; break
                        if not keep: continue
                ids[c] = i; c += 1
            d = _field(M, D, ids[:c], cx, cy, cz) if c else 1.
            x0, y0, z0 = bx * B, by * B, bz * B
            if abs(d) > R * 2.2 + .02:
                V[x0:x0+B, y0:y0+B, z0:z0+B] = min(max(d, -1), 1); continue
            for i in range(B):
                for j in range(B):
                    for l in range(B):
                        V[x0+i, y0+j, z0+l] = _field(M, D, ids[:c], lo[0] + (x0+i) * h, lo[1] + (y0+j) * h, lo[2] + (z0+l) * h)
    return V
