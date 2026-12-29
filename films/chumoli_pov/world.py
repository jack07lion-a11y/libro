"""Uya: bitta uzluksiz yo'l (kesilmaydi, qaytmaydi), atrofidagi tuproq, xonalar va buyumlar.
1 birlik = chumoli miqyosida 1 sm. Hamma joylashuv yo'l uzunligi s bo'yicha."""
import os, sys, numpy as np, bpy, numba as nb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src'))
import preview as pv, coat
from nodes import G
from sdf import norm
from scipy.interpolate import CubicSpline, PchipInterpolator
from mathutils import Matrix, Vector
A = lambda *a: np.array(a, float)

# ---------------------------------------------------------------- yo'l
CTRL = A((-6, 0, 0), (0, 0, 0), (7, 1.0, 0), (14, -.5, 0), (21, -2.5, 0), (29, -1.0, 0), (37, 2.0, 0), (45, 3.0, 0), (53, 1.0, 0), (61, -1.5, 0), (68, -1.0, .2), (73, 0, 1.6), (77, .5, 3.6), (81, .8, 4.6), (90, 1.0, 4.6))
_cs = CubicSpline(np.r_[0, np.cumsum(np.linalg.norm(np.diff(CTRL, axis=0), axis=1))], CTRL)
_u = np.linspace(0, _cs.x[-1], 4000); _p = _cs(_u); _l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_p, axis=0), axis=1))]; _l -= np.interp(0, _p[:, 0], _l)
S0, S1 = _l[0], _l[-1]
def path(s): s = np.asarray(s, float); return np.stack([np.interp(s, _l, _p[:, k]) for k in range(3)], -1)
def frame(s):
    """(oldinga, o'ngga, tepaga)"""
    T = norm(path(np.asarray(s) + .3) - path(np.asarray(s) - .3)); R = norm(np.cross(T, [0, 0, 1.])); return T, R, np.cross(R, T)
# xonalar: s, yarim kenglik, balandlik
_W = A((-6, .3, .3), (-2.4, 2.0, 1.9), (0, 2.1, 2.0), (4, 1.9, 1.7), (8, 2.1, 1.8), (13, 4.4, 3.2), (17, 4.2, 3.0), (20.5, 1.9, 1.7), (24, 2.2, 2.0), (30, 6.8, 5.0), (34, 6.6, 4.8), (38.5, 2.0, 1.8), (41, 2.3, 2.0), (45, 4.2, 3.0), (49, 4.0, 2.9), (52, 2.3, 2.3), (56, 2.5, 2.6), (64, 2.4, 2.5), (68, 2.0, 2.2), (70.5, 1.35, 1.7), (73, 1.9, 2.1), (78, 2.0, 2.2), (95, 2.0, 2.2))
_wf = PchipInterpolator(_W[:, 0], _W[:, 1]); _hf = PchipInterpolator(_W[:, 0], _W[:, 2])
def WH(s): s = np.clip(s, _W[0, 0], _W[-1, 0]); return _wf(s), _hf(s)
def surf(s, th):
    """devor nuqtasi (shovqinsiz) va ichkariga qaragan normal; th = -90 daraja: pol"""
    T, R, U = frame(s); W, H = WH(s); W = np.asarray(W)[..., None]; H = np.asarray(H)[..., None]; th = np.asarray(th, float)[..., None]
    x = W * np.cos(th); y = H * np.sin(th) + .55 * H; y = .5 * (y + np.sqrt(y * y + .10)) - .05
    nx = np.cos(th) / W; ny = np.sin(th) / H; n = norm(-(R * nx + U * ny)); floor = np.clip(-(np.sin(th) + .55) * 6, 0, 1)
    return path(s) + R * x + U * y, norm(n * (1 - floor) + U * floor)

# ---------------------------------------------------------------- shovqin
@nb.njit(fastmath=True)
def _h(i, j, k):
    n = (i * 73856093) ^ (j * 19349663) ^ (k * 83492791); n = (n ^ (n >> 13)) * 1274126177; return ((n ^ (n >> 16)) & 0xffffff) / float(0xffffff)
@nb.njit(parallel=True, fastmath=True)
def vnoise(P):
    out = np.empty(len(P))
    for q in nb.prange(len(P)):
        x, y, z = P[q]; i = int(np.floor(x)); j = int(np.floor(y)); k = int(np.floor(z)); u = x - i; v = y - j; w = z - k
        u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); w = w * w * (3 - 2 * w)
        a = _h(i, j, k) * (1 - u) + _h(i + 1, j, k) * u; b = _h(i, j + 1, k) * (1 - u) + _h(i + 1, j + 1, k) * u
        c = _h(i, j, k + 1) * (1 - u) + _h(i + 1, j, k + 1) * u; d = _h(i, j + 1, k + 1) * (1 - u) + _h(i + 1, j + 1, k + 1) * u
        out[q] = (a * (1 - v) + b * v) * (1 - w) + (c * (1 - v) + d * v) * w
    return out
def fbm(P, sc, oct=4): return sum(vnoise(P * sc * 2 ** i + 7.3 * i) * .5 ** i for i in range(oct)) / (2 - .5 ** (oct - 1)) - .5

# ---------------------------------------------------------------- materiallar
def soil(name='soil', a=(.050, .022, .009), b=(.23, .115, .045), wet=.0):
    g = G(name); p = g.n('NewGeometry', 0); big = g.noise(p, .55, 5, .65); mid = g.noise(p, 3.2, 6, .65); fine = g.noise(p, 17, 4, .6)
    v = g.n('TexVoronoi', 0, None, Vector=p, Scale=7.5); v2 = g.n('TexVoronoi', 0, None, Vector=p, Scale=26.)
    col = g.mix(g.ramp(mid, .36, .66), a, b); col = g.mix(g.math('MULTIPLY', g.ramp(big, .40, .62), .6), col, (.09, .040, .018)); col = g.mix(g.ramp(fine, .62, .74), col, (.36, .23, .11))
    h = g.math('ADD', g.math('MULTIPLY', g.math('SUBTRACT', 1., v), .9), g.math('ADD', g.math('MULTIPLY', g.math('SUBTRACT', 1., v2), .5), g.math('MULTIPLY', fine, .7)))
    g.bsdf(Base_Color=col, Roughness=g.ramp(big, .35, .65, .55 - wet, .92), Normal=g.bump(h, .55, .06)); return g.m
def simple(name, col, rough=.5, sss=0., sssr=(1, .5, .3), sssd=.08, coat_=0., var=.25, sc=4., emit=None, estr=0., trans=0., ior=1.45, bump=.0):
    g = G(name); o = g.n('TexCoord', 3); n = g.noise(o, sc, 5); c = g.mix(g.ramp(n, .3, .7), tuple(x * (1 - var) for x in col), tuple(min(1, x * (1 + var)) for x in col))
    k = dict(Base_Color=c, Roughness=rough, Subsurface_Weight=sss, Subsurface_Radius=sssr, Subsurface_Scale=sssd, Coat_Weight=coat_, Coat_Roughness=.1, Transmission_Weight=trans, IOR=ior)
    if emit: k.update(Emission_Color=emit, Emission_Strength=estr)
    if bump: k['Normal'] = g.bump(g.noise(o, sc * 7, 4), .6, bump)
    g.bsdf(**k); return g.m

# ---------------------------------------------------------------- shakllar
def tube(pts, rad, n=10, caps=True):
    """nuqtalar bo'ylab quvur: (v, f) to'rtburchaklar"""
    P = np.asarray(pts, float); m = len(P); rad = np.broadcast_to(np.asarray(rad, float), m); T = norm(np.gradient(P, axis=0)); N = norm(np.cross(T, [0.21, .13, .97])); B = np.cross(T, N); a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    V = P[:, None] + rad[:, None, None] * (N[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]); V = V.reshape(-1, 3)
    i, j = np.meshgrid(np.arange(m - 1), np.arange(n), indexing='ij'); q = i * n + j; q2 = i * n + (j + 1) % n; F = np.stack([q, q2, q2 + n, q + n], -1).reshape(-1, 4)
    return V, F
def smooth_curve(P, n):
    P = np.asarray(P, float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return PchipInterpolator(t, P)(np.linspace(0, t[-1], n))
def ico(sub=3):
    import bmesh
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1.); v = A(*[x.co[:] for x in b.verts]); f = np.array([[x.index for x in p.verts] for p in b.faces]); b.free(); return v, f
def mdata(name, v, f, mat, smooth=True):
    o = pv.mesh(name, v, f, mat, smooth); me = o.data; bpy.data.objects.remove(o); return me
def inst(me, M, name='i'):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.matrix_world = Matrix(np.asarray(M, float)); return o
def TRS(p, X=(1, 0, 0), up=(0, 0, 1), sc=1.):
    Z = norm(up); X = np.asarray(X, float); X = norm(X - Z * (X @ Z)); Y = np.cross(Z, X); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2] = X, Y, Z; M[:3, :3] *= sc; M[:3, 3] = p; return M
def rnd_rot(r):
    q = norm(r.normal(0, 1, 4)); w, x, y, z = q
    return A((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)), (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)), (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)))
def rmat(r, p, s):
    M = np.eye(4); M[:3, :3] = rnd_rot(r) * s; M[:3, 3] = p; return M

# ---------------------------------------------------------------- tuproq g'ori
END = 76.2                                                            # g'or og'zi (tashqarida yer shu yerdan)
def nest():
    ss_ = np.arange(-5.6, END + .01, .075); na = 190; th = np.linspace(-np.pi / 2, 1.5 * np.pi, na, endpoint=False)
    S, TH = np.meshgrid(ss_, th, indexing='ij'); P, N = surf(S, TH); P = P.reshape(-1, 3); N = N.reshape(-1, 3)
    floor = np.clip(-(np.sin(TH.ravel()) + .5) * 4, 0, 1)
    d = fbm(P, .55, 4) * 1.0 + fbm(P + 31, 2.1, 3) * .42 + (np.abs(fbm(P + 91, 1.3, 3)) * -.8 + .10)
    P = P + N * (d * (1 - .82 * floor))[:, None]
    i, j = np.meshgrid(np.arange(len(ss_) - 1), np.arange(na), indexing='ij'); q = i * na + j; q2 = i * na + (j + 1) % na; F = np.stack([q, q + na, q2 + na, q2], -1).reshape(-1, 4)
    pv.mesh('nest', P, F, soil())
    cap = P[:na]; c = cap.mean(0) - [.6, 0, 0]; pv.mesh('cap', np.r_[cap, [c]], np.c_[np.arange(na), (np.arange(na) + 1) % na, np.full(na, na)], soil('cap'))
    r = np.random.default_rng(5); v, f = ico(3); mats = [soil('peb0'), soil('peb1', (.09, .045, .02), (.34, .20, .09)), soil('peb2', (.025, .012, .006), (.12, .06, .028), .2), soil('peb3', (.16, .11, .07), (.45, .34, .22))]
    peb = [mdata(f'peb{k}', v * (1 + 1.1 * fbm(v + 9 * k, 1.3, 3))[:, None] * [1, .8, .62], f, mats[k % 4], k % 2 == 0) for k in range(8)]
    def scatter(n, lo, hi, a0, a1, smin, smax, sink=.3, bias=2.2):
        s = r.uniform(lo, hi, n); t = r.uniform(a0, a1, n); P, N = surf(s, t); sz = smin + (smax - smin) * r.random(n) ** bias
        fl = np.clip(-(np.sin(t) + .5) * 4, 0, 1); d = fbm(P, .55, 4) * .85 + fbm(P + 31, 2.1, 3) * .28 + (np.abs(fbm(P + 91, 1.3, 3)) * -.45 + .06); P = P + N * (d * (1 - .82 * fl))[:, None]
        for k in range(n): inst(peb[r.integers(8)], rmat(r, P[k] - N[k] * sz[k] * sink, sz[k]))
    scatter(17000, -4, END - 1, -np.pi / 2, 1.5 * np.pi, .03, .24, .3, 2.6)                      # devor donachalari
    scatter(9000, -3, END - 1, -2.5, -.65, .015, .10, .5)                             # pol
    scatter(1500, -3, END - 1, -2.9, -2.2, .06, .28, .35); scatter(1500, -3, END - 1, -.95, -.25, .06, .28, .35)   # chetdagi kesaklar
    # ildizlar
    rm = simple('root', (.30, .19, .09), .65, .25, var=.45, sc=9, bump=.02)
    for k in range(230):
        s = r.uniform(-3, END - 3); t = r.uniform(.1, np.pi - .1); P0, N = surf(s, t); T, R, U = frame(s); d = norm(r.normal(0, 1, 3) * [1, 1, .4])
        L = r.uniform(.7, 3.2); pts = [P0 - N * .15]; q = P0.copy()
        for i in range(5): q = q + d * L / 5 + r.normal(0, .12, 3); pts.append(q + N * r.uniform(.0, .28) * np.sin(np.pi * (i + 1) / 6))
        c = smooth_curve(pts, 30); rr = r.uniform(.012, .055); v, f = tube(c, rr * np.linspace(1, .12, 30), 7); pv.mesh('root', v, f, rm)

# ---------------------------------------------------------------- bolaxona: tuxum va qurtlar
def brood():
    r = np.random.default_rng(11); v, f = ico(3)
    egg = mdata('egg', v * [.21, .125, .125], f, simple('egg', (.86, .78, .62), .22, .9, (1, .75, .5), .10, .6, .06))
    lm = simple('larva', (.88, .74, .50), .34, .9, (1, .62, .35), .14, .35, .10, 9)
    def larva(k):
        t = np.linspace(0, 1, 40); c = np.c_[.75 * np.sin(2.4 * t) * .62, .75 * (1 - np.cos(2.4 * t)) * .62, np.zeros(40)]; rad = .17 * np.sin(np.pi * (t * .9 + .05)) ** .6 * (1 + .13 * np.abs(np.sin(t * 34)))
        v_, f_ = tube(c - c.mean(0), rad, 14); return mdata(f'larva{k}', v_, f_, lm)
    lv = [larva(0)]
    piles = [(10.2, -1.7), (11.6, -1.35), (13.0, -1.85), (14.2, -1.25), (15.6, -1.8), (12.2, 1.75), (13.8, 2.1), (15.2, 1.65), (17.0, -1.5), (16.4, 2.0)]
    for s, side in piles:
        T, R, U = frame(s); c = path(s) + R * side * 1.5; big = r.integers(3) > 0
        for k in range(int(r.uniform(20, 42))):
            o = r.normal(0, 1, 3) * [.38, .38, 0]; h = max(0, .55 - np.linalg.norm(o)) * r.random(); p = c + o + [0, 0, .11 + h]
            M = TRS(p, r.normal(0, 1, 3) * [1, 1, .25], (r.normal(0, .25), r.normal(0, .25), 1), r.uniform(.8, 1.15)); M[:3, :3] *= 1.25; inst(egg if big or k % 3 else lv[0], M)
    return lv[0]

# ---------------------------------------------------------------- ombor: don va qo'ziqorin
def grain_mesh():
    import ant
    u, f = ico(5); v = u * [.40, .115, .105]; n = norm(u / [.40, .115, .105]); groove = np.exp(-(u[:, 1] / .16) ** 2) * (u[:, 2] > 0); v = v - n * (.038 * groove)[:, None] + n * (.004 * np.sin(np.arctan2(u[:, 2], u[:, 1]) * 22))[:, None]
    v[:, 0] *= 1 + .12 * u[:, 0] ** 6
    return [mdata(f'seed{k}', v, f, simple(f'seed{k}', c, .4, .35, (1, .6, .25), .08, .25, .35, 7, bump=.008)) for k, c in enumerate(((.55, .30, .045), (.36, .17, .025), (.66, .42, .09)))]
def store():
    r = np.random.default_rng(21); sd = grain_mesh()
    for s, side, n in ((45.0, -2.1, 420), (47.6, -2.4, 520), (49.6, -1.9, 260), (44.2, 2.3, 180)):
        T, R, U = frame(s); c = path(s) + R * side
        for k in range(n):
            o = r.normal(0, 1, 3) * [.62, .62, 0]; h = max(0, 1.5 - 1.15 * np.linalg.norm(o)) * r.uniform(.6, 1); p = c + o + [0, 0, .12 + h * .8]
            inst(sd[r.integers(3)], TRS(p, r.normal(0, 1, 3), (r.normal(0, .5), r.normal(0, .5), 1), r.uniform(.8, 1.1)))
    stem = simple('stem', (.70, .66, .50), .5, .7, (1, .8, .5), .1, var=.15)
    cap = simple('fcap', (.45, .75, .62), .35, .6, (.6, 1, .8), .1, .3, .2, 5, emit=(.20, .95, .65, 1), estr=.7)
    v, f = ico(3); cm = mdata('fcapm', v * [1, 1, .55] * np.where(v[:, 2:] < 0, A(1, 1, .25), 1), f, cap)
    for s, side, n in ((46.0, 2.6, 34), (48.3, 2.4, 26), (44.6, -3.0, 14)):
        T, R, U = frame(s); c = path(s) + R * side
        for k in range(n):
            p = c + r.normal(0, 1, 3) * [.5, .45, 0]; h = r.uniform(.2, 1.1) * (1 - .4 * r.random()); top = p + [r.normal(0, .15), r.normal(0, .15), h]
            v_, f_ = tube(smooth_curve([p, (p + top) / 2 + r.normal(0, .08, 3), top], 12), np.linspace(.045, .028, 12), 8); pv.mesh('stem', v_, f_, stem); inst(cm, TRS(top, (1, 0, 0), (r.normal(0, .2), r.normal(0, .2), 1), r.uniform(.12, .34)))

# ---------------------------------------------------------------- tashqi dunyo
ZG = float(path(END)[2])
def outside():
    r = np.random.default_rng(31); hole = path(END + 1.0)[:2]; T, R, U = frame(END)
    nr, na = 260, 360; rr = 1.9 + (np.linspace(0, 1, nr) ** 2.2) * 130; a = np.linspace(0, 2 * np.pi, na, endpoint=False); Rr, Aa = np.meshgrid(rr, a, indexing='ij')
    X = hole[0] + Rr * np.cos(Aa); Y = hole[1] + Rr * np.sin(Aa); P = np.stack([X, Y, np.zeros_like(X)], -1).reshape(-1, 3)
    far = np.clip((Rr.ravel() - 6) / 20, 0, 1)
    P[:, 2] = ZG + fbm(P, .25, 4) * .9 * np.clip((Rr.ravel() - 2) / 3, 0, 1) + far * fbm(P + 3, .06, 3) * 5 + .55 * np.exp(-((Rr.ravel() - 2.6) / .8) ** 2) * np.clip(np.abs(np.angle(np.exp(1j * (Aa.ravel() - np.arctan2(-T[1], -T[0]))))) - .6, 0, 1)
    # g'or ustidan o'tgan joyda yer do'nglik bo'lib ko'tariladi (hech qachon ichini kesmaydi)
    sq = np.arange(60, END - .9, .25); C = path(sq); wq, hq = WH(sq); cr = hole
    near = np.where(np.hypot(P[:, 0] - cr[0], P[:, 1] - cr[1]) < 24)[0]
    for k in near:
        d2 = np.hypot(C[:, 0] - P[k, 0], C[:, 1] - P[k, 1]); m = d2 < wq + 1.6
        if m.any(): P[k, 2] = max(P[k, 2], (C[m, 2] + 1.55 * hq[m] + 1.0).max())
    i, j = np.meshgrid(np.arange(nr - 1), np.arange(na), indexing='ij'); q = i * na + j; q2 = i * na + (j + 1) % na; F = np.stack([q, q + na, q2 + na, q2], -1).reshape(-1, 4)
    pv.mesh('ground', P, F, soil('ground', (.13, .070, .030), (.46, .29, .14)))
    v, f = ico(3); mats = [soil('o0', (.16, .10, .055), (.55, .42, .26)), soil('o1', (.10, .08, .065), (.38, .33, .27)), soil('o2', (.08, .040, .018), (.30, .17, .08))]
    peb = [mdata(f'op{k}', v * (1 + 1.0 * fbm(v + 4 * k, 1.2, 3))[:, None] * [1, .85, .6], f, mats[k % 3], k % 2 == 0) for k in range(6)]
    front = np.arctan2(T[1], T[0])
    for k in range(4200):
        d = 1.9 + 28 * r.random() ** 2; an = front + r.normal(0, 1.1); p = A(hole[0] + d * np.cos(an), hole[1] + d * np.sin(an), ZG); sz = .03 + .34 * r.random() ** 4
        inst(peb[r.integers(6)], rmat(r, p + [0, 0, sz * .15], sz))
    # o'tlar
    blm = []
    for k, c in enumerate(((.10, .30, .015), (.20, .42, .02), (.34, .46, .04), (.55, .42, .10))):
        g = G(f'blade{k}'); o = g.n('TexCoord', 3); n = g.noise(o, 1.3, 5); w = g.n('TexWave', 'Fac', dict(bands_direction='Y'), Vector=o, Scale=7., Distortion=1.)
        col = g.mix(g.ramp(n, .35, .7), tuple(x * .6 for x in c), c); p = g.bsdf(False, Base_Color=col, Roughness=.34, Coat_Weight=.25, Normal=g.bump(w, .35, .04)); tr_ = g.n('BsdfTranslucent', 0, None, Color=g.mix(.5, col, (.55, .85, .06))); blm.append(g.surf(g.n('MixShader', 0, None, i0=.45, i1=p, i2=tr_)))
    def blade(k, H, bend, w0):
        n = 30; t = np.linspace(0, 1, n); c = np.c_[bend * H * t ** 2.3, np.zeros(n), H * (t - .25 * bend * t ** 3)]; w = w0 * (1 - t ** 2.4) + .01; cols = np.linspace(-1, 1, 7)
        V = np.concatenate([c + np.c_[-.18 * w * (1 - abs(u)), w * u, np.zeros(n)] for u in cols]); F = []
        for a_ in range(6):
            for i_ in range(n - 1): q = a_ * n + i_; F.append((q, q + n, q + n + 1, q + 1))
        return mdata(f'bl{k}', V, F, blm[k % 4])
    blades = [blade(k, r.uniform(6, 13), r.uniform(.1, .7), r.uniform(.22, .5)) for k in range(12)]
    for k in range(520):
        d = 3.4 + 45 * r.random() ** 1.5; an = front + r.uniform(-2.2, 2.2)
        if d < 14 and abs(an - front) < .22: continue
        p = A(hole[0] + d * np.cos(an), hole[1] + d * np.sin(an), ZG - .2)
        for q in range(r.integers(1, 5)):
            yaw = r.uniform(0, 6.28); inst(blades[r.integers(12)], TRS(p + r.normal(0, .3, 3) * [1, 1, 0], (np.cos(yaw), np.sin(yaw), 0), (0, 0, 1), r.uniform(.45, 1.15)))
    # shudring tomchilari
    water = simple('water', (.92, .97, 1.), .0, trans=1., ior=1.333, var=0.)
    v4, f4 = ico(5); drop = mdata('drop', v4 * np.where(v4[:, 2:] < -.5, A(1.05, 1.05, .8), 1), f4, water)
    for d, side, sz in ((5.6, -.7, .6), (6.0, 1.5, .5), (4.2, .9, .2), (10, -2.6, .7), (4.0, -1.2, .14)):
        p = A(hole[0], hole[1], ZG) + T * d + R * side; inst(drop, TRS(p + [0, 0, sz * .78], sc=sz))
    # quruq barg
    lf = simple('dleaf', (.42, .16, .030), .55, .2, var=.5, sc=1.5, bump=.05)
    for d, side, sc, yaw in ((9, -4.2, 3.2, .7), (6.0, 4.0, 2.2, 2.4), (16, 1.0, 4.0, 4.0)):
        n = 40; u = np.linspace(-1, 1, n); w = np.linspace(-1, 1, 21); U_, W_ = np.meshgrid(u, w, indexing='ij'); half = np.sqrt(np.clip(1 - U_ ** 2, 0, 1)) * .6 * (1 + .25 * np.abs(np.sin(U_ * 9)))
        V = np.stack([U_, W_ * half, .28 * (W_ * half) ** 2 + .10 * U_ ** 2 + .05 * np.sin(U_ * 14) * np.abs(W_)], -1).reshape(-1, 3); ii, jj = np.meshgrid(np.arange(n - 1), np.arange(20), indexing='ij'); q = ii * 21 + jj
        F = np.stack([q, q + 21, q + 22, q + 1], -1).reshape(-1, 4); p = A(hole[0], hole[1], ZG + .25) + T * d + R * side; o = inst(mdata('leafm', V, F, lf), TRS(p, (np.cos(yaw), np.sin(yaw), 0), (0, 0, 1), sc))
        vv, ff = tube(np.c_[u * 1.15, 0 * u, .10 * u ** 2 + .02], .022 * (1.3 - (u + 1) / 2), 7); o2 = inst(mdata('vein', vv, ff, lf), TRS(p, (np.cos(yaw), np.sin(yaw), 0), (0, 0, 1), sc))

# ---------------------------------------------------------------- odam oyog'i (tagi)
def shoe():
    """qaytaradi: obyektlar. Mahalliy: x bo'ylab uzunlik 14, pastga qaragan tag z=0"""
    rub = simple('sole', (.030, .024, .020), .72, var=.5, sc=3, bump=.03); lea = simple('upper', (.10, .045, .018), .45, coat_=.2, var=.4, sc=2, bump=.04); mud = soil('smud', (.10, .055, .025), (.34, .21, .10))
    t = np.linspace(0, 2 * np.pi, 90, endpoint=False); x = 7 * np.cos(t); y = np.sin(t) * (2.9 + .7 * np.cos(t)) * (1 - .18 * np.exp(-((np.cos(t) + .15) / .3) ** 2))
    out = []
    def ring(z, k, dx=0): return np.c_[x * k + dx, y * k, np.full(90, z)]
    def band(levels, mat, name):
        V = np.concatenate([ring(*l) for l in levels]); F = []
        for a_ in range(len(levels) - 1):
            for i in range(90): q = a_ * 90 + i; q2 = a_ * 90 + (i + 1) % 90; F.append((q, q2, q2 + 90, q + 90))
        n = len(V); V = np.r_[V, [[levels[0][2] if len(levels[0]) > 2 else 0, 0, levels[0][0]], [0, 0, levels[-1][0]]]]
        o = pv.mesh(name, V, F, mat); return o
    out.append(band([(0, .93), (.08, .98), (.8, 1.0), (1.0, .97)], rub, 'sole')); out.append(band([(.95, .97), (2.4, .92), (3.8, .70), (4.6, .45)], lea, 'upper'))
    tg = np.r_[ring(0, .93), [[0, 0, 0]]]; out.append(pv.mesh('under', tg, [(i, (i + 1) % 90, 90) for i in range(90)], rub, False))
    r = np.random.default_rng(8)
    for ix in np.arange(-5.6, 5.8, 1.25):
        w = 2.5 * np.sqrt(max(0, 1 - (ix / 7) ** 2)); zz = np.linspace(-w, w, 24); pts = np.c_[ix + .45 * np.abs(((zz * 1.1) % 2) - 1), zz, np.full(24, -.08)]; v, f = tube(pts, .26, 8); out.append(pv.mesh('tread', v, f, rub))
    v, f = ico(2)
    for k in range(240):
        p = A(r.uniform(-6, 6), r.uniform(-2.4, 2.4), -.18); out.append(inst(mdata('m', v * r.uniform(.05, .2) * (1 + fbm(v + k, 1.5, 3))[:, None] * [1, 1, .5], f, mud, False), TRS(p)))
    return out

# ---------------------------------------------------------------- yorug'lik
LGAIN = 3.0
def light(typ, p, energy, col, size=.5, look=None, spot=None, blend=.6):
    if typ != 'SUN': energy *= LGAIN
    l = bpy.data.lights.new('l', typ); l.energy = energy; l.color = col
    if typ == 'AREA': l.size = size
    elif typ == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
    if typ == 'SPOT': l.spot_size = spot; l.spot_blend = blend
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = Vector(p)
    if look is not None: o.rotation_euler = (Vector(look) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    return o
def at(s, side=0., h=0.):
    T, R, U = frame(s); return path(s) + R * side + U * min(h, 1.15 * float(WH(s)[1]))
def lights():
    light('SPOT', at(1.8, -.7, 2.6), 90, (1, .66, .36), .12, at(2.0, .3, 0), 1.1); light('AREA', at(5.5, 0, 2.6), 16, (1, .55, .28), 1.2, at(5.5, 0, 0)); light('AREA', at(8.5, 1.0, 2.5), 20, (.55, .66, 1), 1.0, at(9, 0, 0))
    # bolaxona
    light('AREA', at(12.0, .2, 4.0), 150, (1, .72, .50), 1.8, at(12.5, -1, 0)); light('AREA', at(16, -.5, 3.8), 110, (1, .62, .42), 1.4, at(15, 1, 0)); light('POINT', at(13.5, -3.0, 1.6), 30, (1, .50, .35), .5)
    light('AREA', at(21.5, 0, 2.7), 20, (1, .50, .26), .9, at(22, 0, 0)); light('AREA', at(25, -.6, 2.8), 22, (.62, .70, 1), .9, at(25.5, 0, 0))
    # malika: tepadan oltin nur ustuni va orqa kontur
    light('SPOT', at(30.0, .5, 6.8), 1500, (1, .74, .38), .3, at(33.2, 3.1, 1.2), 1.0, .7); light('AREA', at(37.0, 5.0, 4.0), 320, (1, .55, .22), 1.2, at(32, 2.5, 1)); light('AREA', at(28, -3.5, 4.5), 170, (.48, .58, 1), 2.0, at(32, 2, 0)); light('AREA', at(33, -.5, 5.6), 190, (1, .66, .40), 2.0, at(32, 1, 0))
    light('AREA', at(39.5, .8, 2.5), 20, (1, .52, .28), .8, at(40, 0, 0))
    # ombor
    light('AREA', at(45.5, -.5, 3.9), 170, (1, .74, .46), 1.4, at(46.5, -1.0, 0)); light('POINT', at(47, 3.0, 2.0), 45, (.25, 1, .70), .5); light('POINT', at(44.5, -3.2, 1.6), 16, (.25, 1, .70), .4); light('AREA', at(49.5, 1.0, 3.5), 70, (1, .66, .40), 1.0, at(50, -.5, 0))
    # askarlar yo'lagi: ketma-ket yoriqlardan nur
    for s, side, col, e in ((53.5, .6, (1, .52, .28), 34), (57, -.8, (.62, .72, 1), 36), (60.5, .9, (1, .55, .30), 40), (64, -.5, (1, .60, .34), 40), (67, .4, (1, .55, .28), 30)): light('AREA', at(s, side, 3.5), e, col, .9, at(s + .8, -side * .4, .2))
    # eshik
    light('AREA', at(74.2, 0, 2.4), 90, (1, .90, .70), 1.2, at(69, 0, 0)); light('AREA', at(69.3, 0, 2.3), 16, (1, .70, .45), .6, at(71.2, 0, 0))
    sun = light('SUN', (0, 0, 30), 5.2, (1, .91, .74), .02); sun.rotation_euler = Vector((.45, .40, -.66)).to_track_quat('-Z', 'Y').to_euler()
def world():
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); g = G.__new__(G); g.m = w; g.t = t
    out = t.nodes.new('ShaderNodeOutputWorld'); tc = g.n('TexCoord', 0); z = g.n('SeparateXYZ', None, None, Vector=tc).outputs[2]
    col = g.mix(g.ramp(z, .0, .65), (.72, .82, .90), (.10, .30, .82)); cl = g.noise(g.n('Mapping', 0, None, Vector=tc, Scale=(1.6, 1.6, 4.5)), 1.3, 8, .68); col = g.mix(g.ramp(cl, .48, .72), col, (1., .97, .92)); col = g.mix(g.ramp(z, -.02, .03), (.16, .10, .05), col)
    bg = g.n('Background', 0, None, Color=col, Strength=1.05); t.links.new(bg, out.inputs[0])
