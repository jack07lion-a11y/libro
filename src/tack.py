"""Saddle, cloth, bridle, breast collar, stirrups, crown: ornament geometry generated on top of the sculpted bodies."""
import bpy, numpy as np, horse as H, preview as pv, mats, rider as R
from sdf import Sculpt, SUB, norm
from scipy.interpolate import CubicSpline
from rig import ss
def grad(F, p, h=.003): return norm(np.stack([F(p + np.eye(3)[a] * h) - F(p - np.eye(3)[a] * h) for a in range(3)], 1))
def snap(F, p, off, it=6):
    for _ in range(it): p = p - grad(F, p) * (F(p) - off)[:, None] * .9
    return p
def grid_faces(n, m, cu=False, cv=False):
    I = np.arange(n * m).reshape(n, m)
    if cu: I = np.r_[I, I[:1]]
    if cv: I = np.c_[I, I[:, :1]]
    return np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
class Geo:
    """accumulates parts sharing one material"""
    def __init__(s): s.v = []; s.f = []; s.uv = []; s.td = []; s.n = 0
    def add(s, v, f, uv=None, td=None):
        v = np.asarray(v, float).reshape(-1, 3); s.v.append(v); s.f.append(np.asarray(f) + s.n); s.n += len(v); s.uv.append(np.zeros((len(v), 3)) if uv is None else uv); s.td.append(np.full(len(v), 1.) if td is None else td)
    def obj(s, name, mat): 
        v = np.concatenate(s.v); o = pv.mesh(name, v, np.concatenate(s.f), mat); pv.attr(o, 'uvm', np.concatenate(s.uv)); pv.attr(o, 'trimd', np.concatenate(s.td)); pv.attr(o, 'amt', np.ones(len(v))); o['n'] = len(v); return o, v
    def tube(s, P, r, k=10, closed=False):
        P = np.asarray(P, float); n = len(P); T = norm(np.gradient(P, axis=0) if not closed else np.roll(P, -1, 0) - np.roll(P, 1, 0)); U = np.array([.13, .31, .94]); A = norm(np.cross(T, U)); B = np.cross(T, A); a = np.linspace(0, 2 * np.pi, k, endpoint=False); r = np.broadcast_to(r, n)
        s.add(P[:, None] + r[:, None, None] * (np.cos(a)[None, :, None] * A[:, None] + np.sin(a)[None, :, None] * B[:, None]), grid_faces(n, k, closed, True))
    def ball(s, c, r, k=12, sq=(1, 1, 1), ax=None):
        a = np.linspace(0, np.pi, k // 2 + 1); b = np.linspace(0, 2 * np.pi, k, endpoint=False); p = np.stack([np.sin(a)[:, None] * np.cos(b), np.sin(a)[:, None] * np.sin(b), np.cos(a)[:, None] + 0 * b], -1) * r * np.asarray(sq)
        if ax is not None: p = p @ np.asarray(ax)
        s.add(np.asarray(c) + p, grid_faces(k // 2 + 1, k, False, True))
def frame(n):
    n = norm(n); a = norm(np.cross(n, [.1, .2, .97])); return np.stack([a, np.cross(n, a), n])
def strap(F, pts, width, geo, off=.006, thick=.005, closed=False, step=.008, studs=None, sk=.06, smooth=True):
    P = np.asarray(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; c = CubicSpline(d, P) if len(P) > 2 and smooth else (lambda t: np.stack([np.interp(t, d, P[:, i]) for i in range(3)], -1)); n = max(8, int(d[-1] / step)); t = np.linspace(0, d[-1], n); C = snap(F, c(t), off)
    for _ in range(4): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
    N = grad(F, C, .012); T = norm(np.gradient(C, axis=0)); B = norm(np.cross(N, T)); al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    m = 9; q = np.linspace(-1, 1, m); top = snap(F, (C[:, None] + B[:, None] * (q * width / 2)[None, :, None]).reshape(-1, 3), off, 3).reshape(n, m, 3); nn = grad(F, top.reshape(-1, 3), .012).reshape(n, m, 3); up = top + nn * (thick * (1 - q ** 8 * .8))[None, :, None]; lo = top - nn * .012
    V = np.concatenate([lo[:, :1], up, lo[:, -1:]], 1); K = m + 2; x = np.r_[-1, q, 1] * width / 2; geo.add(V, grid_faces(n, K), np.stack([np.repeat(al, K), np.tile(x + width / 2, n), np.zeros(n * K)], 1), np.tile(width / 2 - np.abs(x), n))
    if studs is not None:
        sg, r, gap = studs
        for a in np.arange(gap / 2, al[-1], gap): i = np.searchsorted(al, a); i = min(i, n - 1); sg.ball(up[i, m // 2], r, 10, (1, 1, .6), frame(N[i]))
    return C, N, B
def cloth_patch(F, geo, x0=-.36, x1=.36, drop=.60, off=.012, thick=.006):
    n, m = 150, 260; u = np.linspace(-1, 1, m); X = np.linspace(x0, x1, n); V = np.empty((n, m, 3)); S = np.empty((n, m)); ph = np.radians(np.linspace(-128, 128, 400)); r = np.linspace(.05, .62, 120)
    for i, x in enumerate(X):
        q = np.stack([np.full((400, 120), x), np.sin(ph)[:, None] * r, 1.20 + np.cos(ph)[:, None] * r], -1); e = F(q.reshape(-1, 3)).reshape(400, 120); k = np.argmax(e > off, 1); k = np.maximum(k, 1); a = np.arange(400); e0, e1 = e[a, k - 1], e[a, k]; rr = r[k - 1] + (off - e0) / (e1 - e0 + 1e-9) * (r[1] - r[0])
        # cloth bridges hollows: smooth radial profile, never inside
        rs = rr.copy()
        for _ in range(60): rs[1:-1] = np.maximum(rr[1:-1], (rs[:-2] + rs[2:]) / 2 * .999)
        p = np.stack([np.sin(ph) * rs, 1.20 + np.cos(ph) * rs], 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; s -= s[200]; dr = drop * (1 - .16 * ss((abs(2 * i / (n - 1) - 1) - .8) / .2) ** 2); S[i] = u * dr; V[i] = np.c_[np.full(m, x), np.interp(S[i], s, p[:, 0]), np.interp(S[i], s, p[:, 1])]
    N = grad(F, V.reshape(-1, 3), .02).reshape(n, m, 3); w = .004 * R.sn(np.stack([V[..., 0] * 9, S * 5, S * 0], -1).reshape(-1, 3)).reshape(n, m); V = V + N * (np.maximum(w, -.002) + thick)[..., None]
    td = np.minimum(np.minimum(np.arange(n), n - 1 - np.arange(n))[:, None] * (x1 - x0) / (n - 1), drop * (1 - np.abs(u))[None] * 1.); lo = V - N * (thick + .016); rim = lambda a, b: np.stack([a, b])
    uv = np.stack([S, np.repeat(X[:, None], m, 1), 0 * S], -1).reshape(-1, 3); geo.add(V, grid_faces(n, m), uv, td.ravel())
    for a, b in ((V[0], lo[0]), (lo[-1], V[-1]), (lo[:, 0], V[:, 0]), (V[:, -1], lo[:, -1])): geo.add(np.stack([a, b]), grid_faces(2, len(a)), None, np.zeros(2 * len(a)) + .003)
    return V
def horse_tack(F):
    """returns [(object, rest verts, bone or None)]; F = horse implicit field"""
    red, lea, gld, stl, lthr, sti, stl2 = [Geo() for _ in range(7)]; hl = lambda p: np.asarray(p, float) @ H.HM[:3, :3].T + H.POLL; st = (gld, .0055, .030)
    cloth_patch(F, red)
    for x in (-.36, .36): pass
    # breast collar with medallion and pendant
    b = [(.30, .27, 1.40), (.42, .26, 1.30), (.56, .24, 1.20), (.68, .17, 1.12), (.745, .06, 1.075), (.752, 0, 1.07)]; b = b + [(x, -y, z) for x, y, z in b[:-1][::-1]]; C, N, B = strap(F, b, .078, lea, .007, .008, studs=None)
    def medal(p, n, r, gemr=.4):
        A = frame(n); a = np.linspace(0, 2 * np.pi, 48, endpoint=False); ring = lambda q, z: p + (np.cos(a)[:, None] * A[0] + np.sin(a)[:, None] * A[1]) * q + A[2] * z
        prof = [(0.02, .010), (.35, .011), (.62, .007), (.70, .012), (.80, .012), (.90, .005), (1, .004), (1.02, -.012)]; gld.add(np.stack([ring(q * r, z * r / .045) for q, z in prof]), grid_faces(8, 48, False, True)); [gld.ball(ring(r * .80, .013 * r / .045)[i], r * .075, 8) for i in range(0, 48, 4)]; return p + A[2] * .010 * r / .045, A
    i = len(C) // 2; mg = Geo(); p, A = medal(C[i] + N[i] * .010, N[i], .058); mg.ball(p, .021, 20, (1, 1, .6), A)
    for sgn in (1, -1):
        j = np.argmin(np.linalg.norm(C - np.array([.60, .22 * sgn, 1.17]), axis=1)); p, A = medal(C[j] + N[j] * .009, N[j], .036); mg.ball(p, .012, 16, (1, 1, .6), A)
    a = np.linspace(0, 2 * np.pi, 40, endpoint=False); q = C[i] + N[i] * .024 + [0, 0, -.088]; gld.tube(q + np.c_[np.zeros(40), np.cos(a) * .026, np.sin(a) * .030], .0045, 10, True); gld.tube([q + [0, 0, -.03], q + [.002, 0, -.05], q + [.002, 0, -.075], q + [.002, 0, -.10]], [.004, .012, .010, .001], 12); mg.ball(q + [.010, 0, -.062], .007, 12)
    # martingale, girth, crupper
    strap(F, [(.15, .29, 1.32), (.15, .285, 1.05), (.15, .20, .86), (.15, 0, .81), (.15, -.20, .86), (.15, -.285, 1.05), (.15, -.29, 1.32)], .055, lthr, .007, .005)
    strap(F, [(-.34, 0, 1.55), (-.52, 0, 1.56), (-.70, 0, 1.49), (-.79, 0, 1.40)], .040, lea, .006, .006, studs=(gld, .007, .05))
    for g in (1, -1): Cc, Nc, _ = strap(F, [(-.35, .20 * g, 1.42), (-.52, .23 * g, 1.40), (-.68, .17 * g, 1.42), (-.76, .03 * g, 1.42)], .034, lea, .006, .005, studs=(gld, .006, .045)); k = len(Cc) // 2; p, A = medal(Cc[k] + Nc[k] * .007, Nc[k], .034); mg.ball(p, .011, 16, (1, 1, .6), A)
    # bridle (head-local coordinates)
    bit = [hl((.500, .056 * g, -.046)) for g in (1, -1)]; hd = dict(off=.004, thick=.0045)
    for g in (1, -1):
        strap(F, [hl(q) for q in ((-.030, .0, .060), (-.022, .050 * g, .035), (.02, .080 * g, .0), (.12, .088 * g, -.020), (.26, .078 * g, -.036), (.40, .056 * g, -.046), (.495, .052 * g, -.048))], .021, lthr, studs=(gld, .0042, .024), **hd)
        strap(F, [hl(q) for q in ((.035, .075 * g, -.005), (.055, .070 * g, .055), (.062, .035 * g, .075), (.064, 0, .078))], .024, lea, studs=(gld, .0045, .022), **hd)
        strap(F, [hl(q) for q in ((.015, .080 * g, .0), (.075, .086 * g, -.06), (.150, .070 * g, -.140), (.185, .030 * g, -.170), (.19, 0, -.172))], .016, lthr, **hd)
        strap(F, [hl(q) for q in ((.355, 0, .062), (.358, .042 * g, .045), (.362, .060 * g, -.005), (.366, .050 * g, -.055), (.370, 0, -.085))], .024, lea, studs=(gld, .0045, .024), **hd)
        c = bit[0 if g > 0 else 1]; X, Z = H.HA, H.HD; stl.tube(c + [0, .006 * g, 0] + np.cos(a)[:, None] * X * .034 + np.sin(a)[:, None] * Z * .034, .0048, 10, True)
        for s_, d_ in ((.10, -.018), (.358, -.012)): e = snap(F, hl((s_, .09 * g, d_))[None], .010); medal(e[0], grad(F, e)[0], .020)
    e = snap(F, hl((.064, 0, .1))[None], .009); p, A = medal(e[0], grad(F, e)[0], .022); mg.ball(p, .009, 14, (1, 1, .6), A)
    # saddle
    s = Sculpt(); s.tube([(-.27, 0, 1.68), (-.22, 0, 1.635), (-.05, 0, 1.590), (.15, 0, 1.600), (.28, 0, 1.67), (.315, 0, 1.735)], [.11, .165, .175, .150, .095, .050], [.020, .030, .035, .035, .030, .022], [.02, .05, .09, .09, .07, .03], k=.02, n=60, cap=(.02, .024))
    s.tube([(.02, .155, 1.60), (.05, .235, 1.47), (.08, .292, 1.30), (.09, .305, 1.16)], [.17, .165, .14, .10], .012, k=.03, mir=True, lat=(1, 0, 0), cap=(.01, .03)); sv, sf = s.mesh((-.36, 0, 1.0), (.40, .36, 1.88), .005, half=True); e = F(sv); bad = e < .020; sv[bad] += grad(F, sv[bad], .01) * (.020 - e[bad])[:, None]
    # stirrups
    for g in (1, -1):
        c = np.array([.385, .388 * g, .765]); q = np.linspace(-.62 * np.pi, .62 * np.pi, 40); sti.tube(c + np.c_[0 * q + .004, np.sin(q) * .066, .052 + np.cos(q) * .083 - .0], .0062, 10); w = np.linspace(-1, 1, 14)
        sti.add(np.stack([c + np.c_[np.full(14, dx), w * .062, np.full(14, dz)] for dx, dz in ((-.028, .018), (.034, .012), (.034, .005), (-.028, .010))]), grid_faces(4, 14, True)); lt = np.array([c + [.004, 0, .135], (.36, .335 * g, 1.02), (.25, .325 * g, 1.22), (.12, .30 * g, 1.45)]); t = CubicSpline([0, 1, 2, 3], lt)(np.linspace(0, 3, 40)); T = norm(np.gradient(t, axis=0)); S = norm(np.cross(T, [0, g, 0])); ww = np.array([-.013, .013, .013, -.013]); oo = np.array([0, 0, .004, .004])
        stl2.add(t[:, None] + S[:, None] * ww[None, :, None] + np.cross(S, T)[:, None] * oo[None, :, None], grid_faces(40, 4, False, True))
    M = dict(red=mats.fabric('saddlecloth', (.23, .010, .016), 'vine', .30, .9, trim=.055, trimtile=.16, weave=900), lea=mats.fabric('ornleather', (.13, .024, .012), 'vine', .10, .95, trim=.007, leather=True, rough=.5, sheen=.05), gld=mats.metal('gold', rough=.26), stl=mats.metal('brass', (.55, .40, .20), .28), lthr=mats.fabric('leather', (.085, .028, .012), 'vine', .2, 0., cords=0., trim=.0, leather=True, rough=.48, sheen=.05), gem=mats.gem('ruby', (.45, .004, .012)))
    out = [g.obj(n, M[dict(stirrup='stl', stirleather='lthr').get(n, n)]) for n, g in (('red', red), ('lea', lea), ('gld', gld), ('stl', stl), ('lthr', lthr), ('stirrup', sti), ('stirleather', stl2))] + [mg.obj('gems', M['gem'])]
    g = Geo(); uv = np.c_[sv[:, 0], sv[:, 1] + sv[:, 2], 0 * sv[:, 0]]; g.add(sv, sf, uv, np.minimum(np.abs(sv[:, 2] - 1.16) + .05, 1)); out.append(g.obj('saddle', mats.fabric('saddleleather', (.16, .050, .020), 'vine', .16, .35, trim=.0, leather=True, rough=.42, sheen=.05)))
    return out, bit
def crown():
    """head-local crown: jewelled band, eight flared leaves, ribbed dome, plume seat"""
    gd, pl, rb, bl = Geo(), Geo(), Geo(), Geo(); n = 360; a = np.linspace(0, 2 * np.pi, n, endpoint=False); cx = -.016; rx, ry = .1065, .0890; tilt = lambda p: p + np.stack([0 * p[..., 0], 0 * p[..., 0], -.10 * (p[..., 0] - cx)], -1) * -1
    E = lambda k, z, a=a: tilt(np.stack([cx + (rx * k) * np.cos(a), (ry * k) * np.sin(a), np.broadcast_to(z, a.shape)], -1)); z0 = .048
    prof = [(.99, 0), (1.0, -.002), (1.035, 0), (1.045, .004), (1.02, .008), (1.02, .030), (1.045, .034), (1.05, .038), (1.02, .042), (.985, .043)]; uv = np.stack([np.repeat([[p[1]] for p in prof], n, 1), np.tile(a * .1, (len(prof), 1)), np.zeros((len(prof), n))], -1).reshape(-1, 3); gd.add(np.stack([E(k, z0 + z) for k, z in prof]), grid_faces(len(prof), n, False, True), uv)
    # leaves: outline height varies with angle, flaring outwards
    N = 8; m = 14; f = (a * N / (2 * np.pi)) % 1; w = np.abs(f - .5) * 2; hgt = .012 + .060 * np.clip(1 - w ** 1.35, 0, 1) + .012 * np.exp(-((w) / .10) ** 2) + .010 * np.exp(-((w - .62) / .10) ** 2); front = 1 + .22 * np.exp(-(np.minimum(a, 2 * np.pi - a) / .3) ** 2); hgt = hgt * front; q = np.linspace(0, 1, m); rows = [E(1.015 + .16 * (t ** 2) * (hgt / .08) - .035 * t * (1 - t), z0 + .040 + hgt * t) for t in q]; back = [p - (p - [cx, 0, 0]) * [1, 1, 0] * .022 for p in rows[::-1]]
    al = np.concatenate([np.stack([hgt * t, a * .1, 0 * a], -1) for t in q]); gd.add(np.stack(rows + back), grid_faces(2 * m, n, False, True), np.r_[al, al[::-1]])
    top = rows[-1]; [pl.ball(top[int((i + .5) * n / N)] + [0, 0, .0035], .0058, 14) for i in range(N)]; [pl.ball(E(1.048, z0 + .004)[i], .0030, 8) for i in range(0, n, 9)]; [pl.ball(E(1.052, z0 + .038)[i], .0030, 8) for i in range(0, n, 9)]
    for i in range(2 * N):
        j = int((i + 0) * n / (2 * N)); p = E(1.035, z0 + .020)[j]; nn = norm(np.array([np.cos(a[j]) / rx, np.sin(a[j]) / ry, 0])); big = i % 2 == 1 or i == 0; A = frame(nn); r = .0098 if big else .0068; (rb if big else bl).ball(p, r, 18, (1, 1.15, .62), A); t = np.linspace(0, 2 * np.pi, 24, endpoint=False); gd.tube(p + np.outer(np.cos(t), A[0]) * r * 1.12 + np.outer(np.sin(t), A[1]) * r * 1.28, .0016, 6, True)
    for i in range(N):
        j = int((i + .5) * n / N); p = E(1.055, z0 + .068)[j]; A = frame(norm(np.array([np.cos(a[j]) / rx, np.sin(a[j]) / ry, -.2]))); rb.ball(p + A[2] * .002, .0062, 14, (1, 1.4, .6), A)
    # ribbed dome
    k = 40; t = np.linspace(0, 1, k); rr = .975 * np.sqrt(np.clip(1 - t ** 2.1, 0, 1)) * (1 + .05 * np.sin(np.pi * t)); rib = 1 + .028 * np.abs(np.sin(a * 8)) ** .6; V = np.stack([E(np.maximum(rr[i], .001) * (1 + (rib - 1) * (rr[i] > .1)), z0 + .030 + .105 * t[i]) for i in range(k)]); uv = np.stack([np.repeat(t[:, None] * .13, n, 1), np.tile(a * .1, (k, 1)), np.zeros((k, n))], -1).reshape(-1, 3); gd.add(V, grid_faces(k, n, False, True), uv); tp = E(0., z0 + .137)[0]; gd.ball(tp, .011, 20); gd.tube([tp, tp + [0, 0, .012], tp + [0, 0, .030]], [.007, .0045, .0055], 14)
    return [(g.obj(nm, mt)) for g, nm, mt in ((gd, 'crown', mats.metal('crowngold', (.86, .53, .15), .20, filigree=.045, bump=.5)), (pl, 'pearls', mats.pearl()), (rb, 'rubies', mats.gem('ruby2', (.50, .004, .012))), (bl, 'sapphires', mats.gem('sapphire', (.01, .05, .32))))], tp + [0, 0, .028]
