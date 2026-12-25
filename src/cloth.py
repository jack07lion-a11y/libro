"""XPBD cloth for the cloak, colliding with the sculpted implicit bodies themselves."""
import numpy as np, numba as nb, rider as R, horse as H
from sdf import Sculpt, eval_pts, norm
NU, NV = 121, 141
def rest():
    top = np.array([(.030, .222, 2.180), (-.030, .205, 2.212), (-.080, .145, 2.236), (-.112, .07, 2.246), (-.120, 0, 2.250)]); top = np.r_[top, top[:-1][::-1] * [1, -1, 1]]
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(top, axis=0), axis=1))]; W0 = t[-1]; t /= W0; u = np.linspace(0, 1, NU); pin = np.stack([np.interp(u, t, top[:, i]) for i in range(3)], 1)
    v = np.linspace(0, 1, NV); L = 1.86; wd = W0 * 1.04 + (1.80 - W0 * 1.04) * v ** .8; X = (u - .5)[None] * wd[:, None]; Y = (v[:, None] * L) * np.ones(NU) - .10 * v[:, None] * (2 * u - 1) ** 2 * 0
    corner = 1 - .10 * (np.abs(2 * u - 1) ** 6)[None] * v[:, None] ** 3; Y = Y * corner
    return pin, np.stack([X, Y], -1)
def collider():
    s = Sculpt(); q = lambda a, o: np.asarray(a) + o
    s.tube(R.TP[1:], q([.165, .178, .200, .190, .125, .070], .016), q([.115, .12, .125, .112, .085, .060], .016), q([.125, .135, .142, .118, .078, .058], .016), k=.02, n=10)
    for S, E, W in ((R.SH, R.LE, R.LW), (R.RS, R.RE, R.RW)): s.tube([S, E], [.090, .108], k=.05, n=5); s.tube([E, W], [.075, .05], k=.03, n=5)
    s.tube([R.HIP, R.KNE, R.CAL], [.145, .125, .11], k=.03, n=9, mir=True)
    x = [-.80, -.72, -.60, -.42, -.22, 0, .20, .38]; tp = np.array([1.36, 1.48, 1.55, 1.56, 1.53, 1.52, 1.54, 1.60]); bt = np.array([1.14, 1.08, 1.0, .95, .875, .825, .80, .81]); z = np.full(8, 1.2)
    s.tube(np.c_[x, np.zeros(8), z], q([.10, .19, .255, .275, .30, .31, .29, .24], .012), tp - z + .012, z - bt + .01, k=.02, n=16); s.ell((-.52, .115, 1.32), (.265, .16, .215), ((1, 0, -.12), (0, 0, 1)), k=.07); s.ell((-.66, .12, 1.15), (.23, .13, .19), k=.06)
    s.tube([(-.78, 0, 1.40), (-.92, 0, 1.36), (-1.05, 0, 1.10), (-1.08, 0, .80), (-1.08, 0, .55)], [.05, .06, .10, .12, .10], k=.05, n=9)
    s.tube([(-.20, 0, 1.70), (-.18, 0, 1.62), (.0, 0, 1.60)], [.13, .16, .17], .04, k=.03, n=8)
    return s
@nb.njit(fastmath=True)
def solve(x, w, idx, L, cp, lam, dt):
    for c in range(len(idx)):
        i, j = idx[c]; a, b = w[i], w[j]
        if a + b == 0: continue
        dx = x[i, 0] - x[j, 0]; dy = x[i, 1] - x[j, 1]; dz = x[i, 2] - x[j, 2]; l = np.sqrt(dx*dx + dy*dy + dz*dz) + 1e-12; al = cp[c] / (dt * dt)
        g = (l - L[c]) / (a + b + al); g /= l; x[i, 0] -= a*g*dx; x[i, 1] -= a*g*dy; x[i, 2] -= a*g*dz; x[j, 0] += b*g*dx; x[j, 1] += b*g*dy; x[j, 2] += b*g*dz
class Cloak:
    def __init__(s):
        pin, r = rest(); s.pin = pin; s.r = r; I = np.arange(NU * NV).reshape(NV, NU); E = []; CP = []
        def add(a, b, c): E.append(np.c_[a.ravel(), b.ravel()]); CP.append(np.full(a.size, c))
        add(I[:, :-1], I[:, 1:], 1e-9); add(I[:-1], I[1:], 1e-9); add(I[:-1, :-1], I[1:, 1:], 4e-7); add(I[1:, :-1], I[:-1, 1:], 4e-7)
        for q, c in ((2, 1e-5), (6, 3e-5)): add(I[:, :-q], I[:, q:], c); add(I[:-q], I[q:], c)
        s.E = np.concatenate(E); s.cp = np.concatenate(CP); R2 = r.reshape(-1, 2); s.L = np.linalg.norm(R2[s.E[:, 0]] - R2[s.E[:, 1]], axis=1); pm = np.random.default_rng(0).permutation(len(s.E)); s.E, s.cp, s.L = s.E[pm], s.cp[pm], s.L[pm]
        s.w = np.ones(NU * NV); s.w[:NU] = 0; s.w[NU:2*NU] = .5; s.I = I; s.col = collider().arrays()
        u = np.linspace(-1, 1, NU); v = np.linspace(0, 1, NV)[:, None]
        # start fanned out behind the rider
        x = np.empty((NV, NU, 3)); x[:] = pin[None]; x[..., 0] -= v * 1.05; x[..., 1] += (r[..., 0] - r[:1, :, 0]) * -.80; x[..., 2] -= v * .62 + .30 * u ** 2 * v; x[..., 2] += .10 * np.sin(np.pi * v); s.x = x.reshape(-1, 3); s.vel = np.zeros_like(s.x)
    def step(s, M, dt, wind, t, sub=6, grav=9.8):
        """M: chest matrix (pins) and body matrix (collision frame)"""
        Mc, Mb = M; h = dt / sub; pin = s.pin @ Mc[:3, :3].T + Mc[:3, 3]; p0 = s.x[:NU].copy(); Bi = np.linalg.inv(Mb)
        for k in range(sub):
            x = s.x.reshape(NV, NU, 3); du = np.gradient(x, axis=1); dv = np.gradient(x, axis=0); n = np.cross(du, dv); A = np.linalg.norm(n, axis=-1, keepdims=True); n = n / (A + 1e-12); tt = t + k * h
            q = x * 2.1 - np.array([-1.9, 0, 0]) * tt; gust = np.stack([R.sn((q + o).reshape(-1, 3)).reshape(NV, NU) for o in (0, 17, 31)], -1); W = wind[None, None] * (1 + .35 * gust[..., :1]) + gust * 1.6 * np.array([.4, 1, .8])
            rv = W - s.vel.reshape(NV, NU, 3); f = n * (rv * n).sum(-1, keepdims=True) * np.abs((rv * n).sum(-1, keepdims=True)) ** .5 * 2.3 + rv * .22; a = f.reshape(-1, 3); a[:, 2] -= grav
            s.vel = (s.vel + a * h) * (1 - .9 * h); y = s.x + s.vel * h; y[:NU] = p0 + (pin - p0) * (k + 1) / sub
            for _ in range(14): solve(y, s.w, s.E, s.L, s.cp, 0, h)
            l = y @ Bi[:3, :3].T + Bi[:3, 3]; e = eval_pts(l, *s.col); b = np.where(e < .012)[0]; b = b[b >= NU]
            if len(b):
                g = np.stack([eval_pts(l[b] + np.eye(3)[c] * .003, *s.col) - e[b] for c in range(3)], 1); g = norm(g) @ Mb[:3, :3].T; y[b] += g * (.012 - e[b])[:, None]
            vn = (y - s.x) / h
            if len(b): vt = vn[b]; vn[b] = vt * .55
            s.vel = vn; sp = np.linalg.norm(vn, axis=1, keepdims=True); s.vel *= np.minimum(1, 9 / (sp + 1e-9)); s.x = y
        return s.x
    def faces(s): I = s.I; return np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
if __name__ == '__main__':
    import time; c = Cloak(); t = time.time(); M = np.eye(4)
    for i in range(70): c.step((M, M), 1 / 30, np.array([-4.6, -1.2, .5]), i / 30)
    print('T', (time.time() - t) / 70, c.x.min(0), c.x.max(0)); np.save(f'{R.C}/cloak_test.npy', c.x)
