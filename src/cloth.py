"""XPBD cloak: tailored to the shoulders, collides with the implicit bodies, with itself and with the live tail."""
import numpy as np, numba as nb, rider as R
from sdf import Sculpt, eval_pts, norm
NU, NV, LEN = 141, 161, 1.72
def collider():
    s = Sculpt(); q = lambda a, o: np.asarray(a) + o; o = .033
    s.tube(R.TP, q(R.TW, o), q(R.TB, o), q(R.TF, o), k=.02, n=12); s.ell(R.SH + [0, -.014, -.008], q([.084, .080, .092], o), k=.055); s.tube([(-.03, 0, 2.20), (-.04, 0, 2.30)], .095, k=.03, n=4)
    for S, E, W in ((R.SH, R.LE, R.LW), (R.RS, R.RE, R.RW)): s.tube([S, S + (E - S) * .4, S + (E - S) * .82], [.108, .124, .132], k=.05, n=6); s.tube([E, W], [.085, .058], k=.03, n=5)
    s.tube([R.HIP, R.KNE, R.CAL], [.150, .130, .115], k=.03, n=9, mir=True)
    x = [-.80, -.72, -.60, -.42, -.22, 0, .20, .38]; tp = np.array([1.36, 1.48, 1.55, 1.56, 1.53, 1.52, 1.54, 1.60]); bt = np.array([1.14, 1.08, 1.0, .95, .875, .825, .80, .81]); z = np.full(8, 1.2)
    s.tube(np.c_[x, np.zeros(8), z], q([.10, .19, .255, .275, .305, .315, .295, .24], np.array([.026, .030, .030, .026, .024, .02, .014, .014])), tp - z + np.array([.026, .030, .030, .028, .026, .022, .016, .016]), z - bt + .01, k=.02, n=16); s.ell((-.52, .115, 1.33), (.27, .165, .222), ((1, 0, -.12), (0, 0, 1)), k=.07); s.ell((-.66, .12, 1.15), (.24, .14, .20), k=.06)
    s.ell((-.61, .262, 1.42), (.052, .046, .052), k=.02); s.ell((-.52, .115, 1.33), (.29, .188, .245), ((1, 0, -.12), (0, 0, 1)), k=.05)       # crupper rosettes and straps
    s.tube([(-.285, 0, 1.69), (-.22, 0, 1.64), (-.05, 0, 1.60)], [.13, .185, .20], .05, k=.03, n=8)
    return s
def layout():
    """pins round the neck plus the sewn shoulder edge; per-row widths"""
    top = np.array([(.062, .118, 2.190), (.022, .128, 2.212), (-.040, .122, 2.232), (-.098, .075, 2.246), (-.118, 0, 2.250)]); top = np.r_[top, top[:-1][::-1] * [1, -1, 1]]
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(top, axis=0), axis=1))]; W0 = t[-1]; u = np.linspace(0, 1, NU); pin = np.stack([np.interp(u, t / W0, top[:, i]) for i in range(3)], 1)
    v = np.linspace(0, 1, NV) * LEN; w = np.interp(v, [0, .10, .22, .60, LEN], [W0 * 1.02, .66, .92, 1.22, 1.86]); return pin, u, v, w
@nb.njit(fastmath=True)
def solve(x, w, idx, L, cp, dt):
    for c in range(len(idx)):
        i, j = idx[c]; a, b = w[i], w[j]
        if a + b == 0: continue
        dx = x[i, 0] - x[j, 0]; dy = x[i, 1] - x[j, 1]; dz = x[i, 2] - x[j, 2]; l = np.sqrt(dx*dx + dy*dy + dz*dz) + 1e-12; g = (l - L[c]) / (a + b + cp[c] / (dt * dt)) / l
        x[i, 0] -= a*g*dx; x[i, 1] -= a*g*dy; x[i, 2] -= a*g*dz; x[j, 0] += b*g*dx; x[j, 1] += b*g*dy; x[j, 2] += b*g*dz
@nb.njit(fastmath=True)
def selfcol(x, xo, w, NU, th):
    """spatial hash; pairs that approach closer than th are separated along the side they were on last step"""
    n = len(x); H = 1 << 16; head = np.full(H, -1, np.int64); nxt = np.empty(n, np.int64); C = np.floor(x / th).astype(np.int64); hit = 0
    for i in range(n): h = (C[i, 0] * 73856093 ^ C[i, 1] * 19349663 ^ C[i, 2] * 83492791) & (H - 1); nxt[i] = head[h]; head[h] = i
    for i in range(n):
        ri, ci = i // NU, i % NU
        for a in range(-1, 2):
            for b in range(-1, 2):
                for c in range(-1, 2):
                    j = head[((C[i, 0]+a) * 73856093 ^ (C[i, 1]+b) * 19349663 ^ (C[i, 2]+c) * 83492791) & (H - 1)]
                    while j >= 0:
                        if j > i and (abs(j // NU - ri) > 3 or abs(j % NU - ci) > 3):
                            d = x[i] - x[j]; l = np.sqrt((d * d).sum())
                            if 1e-9 < l < th and w[i] + w[j] > 0:
                                o = xo[i] - xo[j]; s = 1. if (o * d).sum() >= 0 else -1.; g = s * d / l; k = (th - s * l) if s > 0 else (th + l); k = min(k, th) / (w[i] + w[j]) * .5
                                x[i] += w[i] * k * g; x[j] -= w[j] * k * g; hit += 1
                        j = nxt[j]
    return hit
@nb.njit(fastmath=True, parallel=True)
def tailcol(x, C, A, r, NU):
    """tail = chain of spheres; the cloak must stay on its outer (A) side"""
    for i in nb.prange(NU, len(x)):
        for _ in range(2):
            best = 1e9; b = 0
            for j in range(len(C)):
                d = np.sqrt((x[i, 0] - C[j, 0])**2 + (x[i, 1] - C[j, 1])**2 + (x[i, 2] - C[j, 2])**2) - r[j]
                if d < best: best = d; b = j
            if best >= 0: break
            n = x[i] - C[b]; a = n[0]*A[b, 0] + n[1]*A[b, 1] + n[2]*A[b, 2]
            if a < 0: n = n - 1.6 * a * A[b]
            n = n + .35 * r[b] * A[b]; l = np.sqrt((n * n).sum()) + 1e-9; x[i] += n / l * min(-best, .03)
class Cloak:
    def __init__(s):
        s.col = collider().arrays(); pin, u, v, w = layout(); I = np.arange(NU * NV).reshape(NV, NU); s.I = I; dv = v[1]; hu = w / (NU - 1); s.r = np.stack([(u - .5)[None] * w[:, None], np.repeat(v[:, None], NU, 1)], -1)
        # initial drape: over the shoulders, then back and down
        U = 2 * u - 1; side = np.sign(-U); c = np.abs(U) ** 1.3; D1 = norm(np.stack([-.55 * (1 - c) - .10 * c, side * c, -.40 - .45 * (1 - c)], 1)); D2 = norm(np.stack([0 * U - .62, side * .28 * np.abs(U), 0 * U - .78], 1)); d1 = np.minimum(v, .24)[:, None, None]; d2 = np.maximum(v - .24, 0)[:, None, None]; x = pin[None] + D1[None] * d1 + D2[None] * d2 * .97
        sh = np.array([(.062, .118, 2.190), (.052, .185, 2.182), (.022, .262, 2.150), (-.012, .318, 2.085)]); ts = np.r_[0, np.cumsum(np.linalg.norm(np.diff(sh, axis=0), axis=1))]; s.ns = int(ts[-1] / dv)            # sewn edge
        for k in range(s.ns + 1): p = np.array([np.interp(v[k], ts, sh[:, i]) for i in range(3)]); x[k, 0] = p; x[k, -1] = p * [1, -1, 1]
        x = x.reshape(-1, 3); s.w = np.ones(NU * NV); pins = np.r_[I[0], I[1:s.ns + 1, 0], I[1:s.ns + 1, -1]]; s.w[pins] = 0; s.pins = pins
        for _ in range(30):
            e = eval_pts(x, *s.col); b = e < .006; g = s.grad(x[b]); x[b] += g * (.006 - e[b])[:, None]
        s.pin = x[pins].copy(); s.x = x; s.vel = np.zeros_like(x)
        E, CP, L = [], [], []
        def add(a, b, l, c): E.append(np.c_[a.ravel(), b.ravel()]); CP.append(np.full(a.size, c)); L.append(np.broadcast_to(l, a.shape).ravel())
        H = hu[:, None]; add(I[:, :-1], I[:, 1:], H, 1e-9); add(I[:-1], I[1:], dv, 1e-9); hm = ((hu[1:] + hu[:-1]) / 2)[:, None]; add(I[:-1, :-1], I[1:, 1:], np.hypot(hm, dv), 4e-7); add(I[1:, :-1], I[:-1, 1:], np.hypot(hm, dv), 4e-7)
        for q, c in ((2, 1.2e-5), (6, 4e-5)): add(I[:, :-q], I[:, q:], H * q, c); add(I[:-q], I[q:], dv * q, c)
        s.E, s.cp, s.L = np.concatenate(E), np.concatenate(CP), np.concatenate(L).astype(float); pm = np.random.default_rng(0).permutation(len(s.E)); s.E, s.cp, s.L = s.E[pm], s.cp[pm], s.L[pm]
    def grad(s, p): e = eval_pts(p, *s.col); return norm(np.stack([eval_pts(p + np.eye(3)[c] * .003, *s.col) - e for c in range(3)], 1)) if len(p) else p
    def step(s, M, dt, wind, t, tail=None, sub=6):
        Mc, Mb = M; h = dt / sub; pin = s.pin @ Mc[:3, :3].T + Mc[:3, 3]; p0 = s.x[s.pins].copy(); Bi = np.linalg.inv(Mb)
        for k in range(sub):
            x = s.x.reshape(NV, NU, 3); du = np.gradient(x, axis=1); dv = np.gradient(x, axis=0); n = np.cross(du, dv); n = n / (np.linalg.norm(n, axis=-1, keepdims=True) + 1e-12); tt = t + k * h
            q = x * 1.9 - np.array([-2.4, 0, 0]) * tt; gust = np.stack([R.sn((q + o).reshape(-1, 3)).reshape(NV, NU) for o in (0, 17, 31)], -1); W = wind[None, None] * (1 + .35 * gust[..., :1]) + gust * 1.5 * np.array([.4, .8, .8])
            rv = W - s.vel.reshape(NV, NU, 3); rn = (rv * n).sum(-1, keepdims=True); f = n * rn * np.abs(rn) ** .5 * 1.9 + rv * .18; a = f.reshape(-1, 3); a[:, 2] -= 9.8; s.vel = (s.vel + a * h) * (1 - 1.1 * h); sp = np.linalg.norm(s.vel, axis=1, keepdims=True); s.vel *= np.minimum(1, 6 / (sp + 1e-9))
            y = s.x + s.vel * h; y[s.pins] = p0 + (pin - p0) * (k + 1) / sub
            for it in range(3):
                for _ in range(6): solve(y, s.w, s.E, s.L, s.cp, h)
                if it == 1: selfcol(y, s.x, s.w, NU, .0105)
                if tail is not None: tailcol(y, *tail, NU)
                l = y @ Bi[:3, :3].T + Bi[:3, 3]; e = eval_pts(l, *s.col); b = np.where((e < .004) & (s.w > 0))[0]
                if len(b): y[b] += (s.grad(l[b]) @ Mb[:3, :3].T) * (.004 - e[b])[:, None]
            vn = (y - s.x) / h
            if len(b): vn[b] *= .5
            s.vel = vn; s.x = y
        return s.x
    def faces(s): I = s.I; return np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
