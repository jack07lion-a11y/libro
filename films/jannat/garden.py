"""Bog': yer, daryo, sharshara, oltin tanali daraxtlar, gullar, o't, marvarid toshlar, qushlar."""
import numpy as np
from lib import *
from jmats import GOLD
rng = np.random.default_rng
def sm(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def wav(x, y, s, sd=0, o=4):
    r = rng(sd); z = 0 * x; a = 1.
    for i in range(o):
        for _ in range(3): t = r.uniform(0, TAU); z = z + a / 3 ** .5 * np.sin((x * np.cos(t) + y * np.sin(t)) / s * TAU + r.uniform(0, TAU)); 
        a *= .5; s *= .47
    return z
STEP = [(-338, 40.), (-392, 31.), (-446, 22.), (-500, 13.), (-552, 0.)]   # daryo pog'onalari: y chegarasi, sath
def river(y):
    """Daryo markazi va yarim kengligi."""
    k = np.clip((-552 - y) / 500, 0, 1.4); return 34 * np.sin(k * 3.0) * k, 26 + 10 * sm(-y, 330, 552) + 62 * sm(-y, 552, 760) - 34 * sm(-y, 850, 1010)
def level(y): z = np.full(np.shape(y), 40.); 
def lev(y):
    z = np.full(np.shape(y), 40.)
    for a, h in STEP[1:]: z = np.where(np.asarray(y) < a, h, z)
    return z
def ground(x, y):
    c, w = river(y); d = np.abs(x - c) - w; L = lev(y); bank = L + 1.0 + 1.6 * sm(d, 0, 14) + 5 * sm(d, 14, 90) * sm(-y, 540, 640) + .5 * wav(x, y, 60, 1); r = np.hypot(x, y)
    hill = 46.; bank = np.where(r < 300, hill - .5, bank); far = np.abs(x); bank = bank + 42 * sm(far, 230, 620) * (1 + .5 * wav(x, y, 420, 2)) * sm(r, 330, 520) + 260 * sm(r, 1300, 4200) * (1 + .75 * wav(x, y, 1900, 3, 6)) * sm(np.hypot(x, np.minimum(y, 0) * .0 + y), 900, 3500) * (y > -900)
    bed = L - 3.2 * sm(-d, 0, 16) - .5; return np.where(d > 0, bank, np.maximum(bed, L - 3.6) + 1.5 * sm(d, -3, 0) * 1.0)
def terrain(cam):
    def grid(xs, ys): X, Y = np.meshgrid(xs, ys); return np.stack([X, Y, ground(X, Y)], -1)
    m = M(); near = grid(np.arange(-330, 331, 1.5), np.arange(cam[1] - 60, -290, 1.5)); m.grid(near, near[..., :2] / 10, 0)
    s = np.sinh(np.linspace(-5, 5, 520)); xs = s / s.max() * 9000; ys = np.concatenate([[-3000, -2000, -1400], np.linspace(cam[1] - 60, 400, 260), 400 + 9000 * np.linspace(0, 1, 180)[1:] ** 2]); far = grid(xs, ys); X, Y = far[..., 0], far[..., 1]; far[..., 2] -= 2.5 * ((np.abs(X) < 325) & (Y < -292) & (Y > cam[1] - 58)); m.grid(far, far[..., :2] / 10, 0); return m
def m_ground(rk=((.80, .74, .66), (.55, .50, .46)), lim=(.72, .55)):
    g = G('yer'); p = g.n('NewGeometry', 0); xyz = g.n('SeparateXYZ', None, None, Vector=p).outputs; nz = g.n('SeparateXYZ', 2, None, Vector=g.n('NewGeometry', 1)); n = g.noise(p, .05, 6); n2 = g.noise(p, .9, 5); grass = g.mix(n, (.030, .115, .012), (.10, .22, .025)); grass = g.mix(g.ramp(g.noise(p, .021, 5), .52, .62, 0, .55), grass, (.62, .22, .30)); grass = g.mix(g.ramp(g.noise(p, .034, 5, .6), .56, .64, 0, .6), grass, (.80, .62, .22)); rock = g.mix(n2, *rk); c = g.mix(g.ramp(nz, *lim), grass, rock); at = g.attr('wet', 'Fac'); bed = g.mix(n2, (.05, .42, .42), (.35, .72, .62)); c = g.mix(at, c, bed); g.bsdf(Base_Color=c, Roughness=.7, Normal=g.bump(n2, .6, .5)); return g.m
def water():
    m = M(); ys = [-306] + [a for a, _ in STEP[1:]] + [-1200]; lv = [h for _, h in STEP]
    for i, L in enumerate(lv):
        y = np.linspace(ys[i], ys[i + 1], 60 if i < 4 else 260); c, w = river(np.minimum(y, ys[i] - .01) if i else y); t = np.linspace(-1, 1, 40); P = np.stack([c[:, None] + t * (w[:, None] + 2), np.repeat(y[:, None], 40, 1), np.full((len(y), 40), L)], -1); m.grid(P, P[..., :2], 0, True, True)
    return m
def m_water(tint=(.42, .86, .84), b=.13):
    g = G('suv'); p = g.n('NewGeometry', 0); q = g.n('Mapping', 0, None, Vector=p, Scale=(1., .45, 1.)); q.node.name = 'oqim'; h = g.math('ADD', g.math('MULTIPLY', g.noise(q, .22, 3, .5), 1.), g.math('MULTIPLY', g.noise(q, 1.1, 3, .5), .22)); nm = g.bump(h, b, .8); fr = g.n('Fresnel', 0, None, IOR=1.33, Normal=nm); fr = g.math('ADD', g.math('MULTIPLY', fr, .92), .05); gl = g.n('BsdfGlossy', 0, None, Color=(1., 1., 1.), Roughness=.03, Normal=nm); tr = g.n('BsdfTransparent', 0, None, Color=tint); lp = g.n('LightPath', 1); tr2 = g.n('BsdfTransparent', 0, None, Color=(.85, .97, .95)); g.surf(g.n('MixShader', 0, None, i0=lp, i1=g.n('MixShader', 0, None, i0=fr, i1=tr, i2=gl), i2=tr2)); return g.m
def falls():
    """Sharsharalar: pog'onalar va yon bog'lardan tushadigan ingichka suvlar."""
    m = M()
    def sheet(cx, w, y, z0, z1, out, seed, dirv=(0, -1)):
        u = np.linspace(-1, 1, 60); v = np.linspace(0, 1, 40); U, V = np.meshgrid(u, v); drop = (z0 - z1); o = out * (.12 + V ** .55) * (1 + .10 * wav(U * w, V * 0, 9, seed)) + .5 * wav(U * w, V * drop * .3, 5, seed + 1); z = z0 + .25 - (drop + .6) * V ** 1.25; P = np.stack([cx + U * w, y - o + .8, z], -1); m.grid(P, np.stack([U * w, V * drop], -1), 0, True, True)
    for i, (y, L) in enumerate(STEP[1:]): c, w = river(np.array(STEP[i][0] - 1. if i == 0 else y + 1.)); sheet(float(c), float(w) + 1, y, STEP[i][1], L, 3.5, i)
    return m
def m_falls():
    g = G('sharshara'); u = g.n('UVMap', 0, dict(uv_map='uv')); q = g.n('Mapping', 0, None, Vector=u, Scale=(1.6, .10, 1.)); q.node.name = 'tushish'; n = g.noise(q, 1., 5, .62); q2 = g.n('Mapping', 0, None, Vector=u, Scale=(.35, .06, 1.)); q2.node.name = 'tushish2'; k = g.math('ADD', g.math('MULTIPLY', n, .65), g.math('MULTIPLY', g.noise(q2, 1., 3), .5)); a = g.ramp(k, .36, .60, .35, 1.); d = g.bsdf(False, Base_Color=(.90, .96, 1.), Roughness=.25, Subsurface_Weight=0., Normal=g.bump(n, .6, .4)); tl = g.n('BsdfTranslucent', 0, None, Color=(.85, .95, 1.)); b = g.n('MixShader', 0, None, i0=.45, i1=d, i2=tl); g.surf(g.n('MixShader', 0, None, i0=a, i1=g.n('BsdfTransparent', 0, None, Color=(.8, .97, .95)), i2=b)); return g.m
def tube(m, P, R, n=9, mat=0):
    P = np.asarray(P); D = np.gradient(P, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9; a = np.where(np.abs(D[:, 2:]) < .95, [[0, 0, 1.]], [[1., 0, 0]]); X = np.cross(D, a); X /= np.linalg.norm(X, axis=1, keepdims=True); Y = np.cross(D, X); t = np.linspace(0, TAU, n + 1); R = np.asarray(R)[:, None, None]; Q = P[:, None] + R * (np.cos(t)[None, :, None] * X[:, None] + np.sin(t)[None, :, None] * Y[:, None]); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); m.grid(Q, np.stack(np.broadcast_arrays(t[None] / TAU, L[:, None]), -1), mat, True, True)
def leaves(m, C, D, S, mat, r, wd=.42, fold=.25):
    """Har barg: o'rtasidan bukilgan 4 uchburchakli romb."""
    n = len(C); D = D / (np.linalg.norm(D, axis=1, keepdims=True) + 1e-9); a = r.normal(size=(n, 3)); X = np.cross(D, a); X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-9; N = np.cross(X, D); S = np.asarray(S)[:, None]; v = np.stack([C, C + S * (D * .42 + X * wd * .5 + N * fold * .3), C + S * (D - N * fold * .35), C + S * (D * .42 - X * wd * .5 + N * fold * .3)], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 4; f = np.concatenate([i + [0, 1, 2], i + [0, 2, 3]]); h = np.repeat(r.random(n), 4); uv = np.stack([h, np.tile([0, .5, 1, .5], n)], -1); m.raw(v, f, uv, mat, True)
def tree(seed, H=16., spread=.62, nl=26000, leaf=.42, blossom=.0, tall=1., fruit=0, up=.25, depth=5):
    """Tanasi oltin daraxt. 0 tana, 1 barg, 2 gul, 3 meva."""
    r = rng(seed); m = M(); tips = []
    def grow(p, d, L, R, k):
        n = 7; P = [p]; dd = d.copy()
        for i in range(n): dd = dd + r.normal(0, .13, 3) + [0, 0, up * .14]; dd /= np.linalg.norm(dd); P.append(P[-1] + dd * L / n)
        P = np.array(P); q = np.linspace(1, .66, n + 1); q[0] *= 1.12 if k else 1.; rr = R * q
        if k == 0: rr = R * (q + .75 * np.exp(-np.linspace(0, 1, n + 1) * 7))
        tube(m, P, rr, 14 if k < 2 else (8 if k < 3 else 5))
        if k >= depth - 2: tips.extend([(P[j], dd, L) for j in range(2, n + 1)])
        if k == depth: return
        for j in range(r.integers(3, 5) if k < 2 else r.integers(2, 4)):
            at = P[-1] if j < 2 else P[r.integers(3, n)]; a = r.normal(size=3); a -= dd * (a @ dd); a /= np.linalg.norm(a); s = spread * r.uniform(.75, 1.35) * (1.15 if j else .6); e = dd * np.cos(s) + a * np.sin(s); grow(at, e, L * r.uniform(.66, .86), rr[-1] * r.uniform(.62, .8), k + 1)
    grow(np.zeros(3), np.array([.05, 0, 1.]), H * .27 * tall, H * .032, 0); Q = np.array([t[0] for t in tips]); D = np.array([t[1] for t in tips]); L = np.array([t[2] for t in tips]); 
    def pick(n, sp): i = r.integers(0, len(Q), n); o = r.normal(size=(n, 3)) * L[i, None] * sp; return Q[i] + o, D[i] * .5 + o / (np.linalg.norm(o, axis=1, keepdims=True) + 1e-6) + [0, 0, -.35]
    nb = int(nl * blossom)
    if nl - nb: C, d = pick(nl - nb, .36); leaves(m, C, d, leaf * r.uniform(.6, 1.25, len(C)), 1, r)
    if nb: C, d = pick(nb // 5, .40); C = np.repeat(C, 5, 0) + r.normal(0, leaf * .05, (nb // 5 * 5, 3)); leaves(m, C, r.normal(size=C.shape) + [0, 0, .3], leaf * .55 * r.uniform(.7, 1.2, len(C)), 2, r, .85, .5)
    for _ in range(fruit):
        c, _d = pick(1, .3); s = leaf * r.uniform(.42, .6); t = np.linspace(0, np.pi, 10); m.lathe([(s * np.sin(x) * (1 + .1 * np.cos(x)), -s * np.cos(x)) for x in t], 14, 3, c[0] - [0, 0, s])
    return m
def cypress(seed, H=22, nl=15000):
    r = rng(seed); m = M(); z = np.linspace(0, H, 10); tube(m, np.stack([0 * z, 0 * z, z], -1), H * .018 * (1.1 - z / H)); v = r.random(nl) ** .8; a = r.uniform(0, TAU, nl); R = H * .105 * np.sin(np.pi * np.clip(v * .93 + .06, 0, 1)) ** .7 * (1 - .55 * v) * (1 + .15 * np.sin(a * 3 + v * 9)) * r.uniform(.75, 1.05, nl); C = np.stack([R * np.cos(a), R * np.sin(a), H * (.07 + .93 * v)], -1); leaves(m, C, np.stack([np.cos(a), np.sin(a), 0 * a + 1.8], -1), r.uniform(.35, .75, nl) * H / 22, 1, r, .3); return m
def m_leaf(name, c1, c2, tr=.5, rough=.35):
    g = G(name); u = g.n('SeparateXYZ', None, None, Vector=g.n('UVMap', 0, dict(uv_map='uv'))).outputs; ob = g.n('ObjectInfo', 5 if False else None, None).outputs['Random']; c = g.mix(g.math('ADD', g.math('MULTIPLY', u[0], .75), g.math('MULTIPLY', ob, .25)), c1, c2); b = g.bsdf(False, Base_Color=c, Roughness=rough, Specular_IOR_Level=.5); t = g.n('BsdfTranslucent', 0, None, Color=g.mix(.35, c, (1., .95, .55), 'SCREEN')); g.surf(g.n('MixShader', 0, None, i0=tr, i1=b, i2=t)); return g.m
def m_bark():
    g = G('oltin_tana'); p = g.n('TexCoord', 3); q = g.n('Mapping', 0, None, Vector=p, Scale=(3., 3., .7)); n = g.noise(q, 1.6, 6, .6, dist=.8); g.bsdf(Base_Color=g.mix(n, (.55, .26, .06), (1., .70, .28)), Metallic=1., Roughness=g.ramp(n, .3, .7, .42, .22), Normal=g.bump(n, .8, .12)); return g.m
def m_fruit(c1, c2):
    g = G('meva'); p = g.n('TexCoord', 3); g.bsdf(Base_Color=g.mix(g.noise(p, .8, 3), c1, c2), Roughness=.16, Coat_Weight=1., Coat_Roughness=.04, Subsurface_Weight=.15, Subsurface_Radius=(.2, .06, .02)); return g.m
def tuft(seed, n=46, h=.42):
    r = rng(seed); m = M(); 
    for _ in range(n):
        a = r.uniform(0, TAU); q = r.random() ** .5 * .5; L = h * r.uniform(.5, 1.2); b = r.uniform(.15, .7); w = r.uniform(.008, .016); t = np.linspace(0, 1, 5); c = np.stack([q * np.cos(a * 3) + b * L * t ** 2 * np.cos(a), q * np.sin(a * 3) + b * L * t ** 2 * np.sin(a), L * (t - .25 * b * t ** 2)], -1); s = np.array([-np.sin(a), np.cos(a), 0]) * w; ww = (1 - t ** 1.7)[:, None]; m.grid(np.stack([c - s * ww, c + s * ww], 1), np.stack([np.full((5, 2), r.random()), np.stack([t, t], -1)], -1), 0, True)
    return m
def flower(seed, kind):
    """Uch xil gul: atirgul (0), nilufar/lola (1), yulduz-gul (2). 0 poya, 1 gulbarg, 2 o'rtasi."""
    r = rng(seed); m = M(); H = (.62, .78, .5)[kind]; t = np.linspace(0, 1, 7); st = np.stack([.05 * t ** 2, .03 * t, H * t], -1); tube(m, st, np.full(7, .007), 5, 0); a = r.uniform(0, TAU, 7); leaves(m, st[r.integers(1, 5, 7)], np.stack([np.cos(a), np.sin(a), 0 * a + .5], -1), r.uniform(.16, .26, 7), 0, r, .4); c = st[-1]
    def petal(az, op, L, W, cup):
        u, v = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 7)); w = W * np.sin(np.pi * np.clip(v, 0, 1) ** .75 * .86 + .12) * u; ang = op * v + .12; R = L * v * np.sin(ang) + .012; z = L * v * np.cos(ang * .92) + cup * u * u * W + .012 * np.sin(5 * u + 7 * v) * v; X = R * np.cos(az) - w * np.sin(az); Y = R * np.sin(az) + w * np.cos(az); m.grid(np.stack([X + c[0], Y + c[1], z + c[2]], -1), np.stack([v * 0 + v, v], -1), 1, True)
    if kind == 0:
        for k in range(5):
            for i in range(5 + k): petal(i * TAU / (5 + k) + k * 1.1 + r.normal(0, .08), .25 + k * .34, .085 + .017 * k, .04 + .008 * k, .35)
    elif kind == 1:
        for i in range(6): petal(i * TAU / 6 + (i % 2) * .05, .62 + .1 * (i % 2), .17, .055, .5)
    else:
        for k in range(2):
            for i in range(9): petal(i * TAU / 9 + k * .35, 1.25 + .15 * k, .13 - .02 * k, .026, .2)
    m.lathe([(.022 * np.sin(x), -.018 * np.cos(x)) for x in np.linspace(0, np.pi, 6)], 9, 2, c + [0, 0, .03]); return m
def m_petal(name, c1, c2):
    g = G(name); u = g.n('SeparateXYZ', None, None, Vector=g.n('UVMap', 0, dict(uv_map='uv'))).outputs; c = g.mix(g.ramp(u[1], .05, .8), c1, c2); b = g.bsdf(False, Base_Color=c, Roughness=.45, Sheen_Weight=.3); g.surf(g.n('MixShader', 0, None, i0=.4, i1=b, i2=g.n('BsdfTranslucent', 0, None, Color=c))); return g.m
def bird(seed, flap):
    m = M(); t = np.linspace(0, 1, 9); m.lathe([(.09 * np.sin(np.pi * x) ** .7 * (1 - .3 * x), x - .5) for x in t], 8, 0); v = np.concatenate(m.v)[:, [2, 0, 1]]; m = M(); m.lathe([(.09 * np.sin(np.pi * x) ** .7 * (1 - .3 * x), x - .5) for x in t], 8, 0); m.v = [v.astype('f4')]
    for sg in (-1, 1):
        s = np.linspace(0, 1, 9); z = np.sin(flap) * s * .55 - .25 * s ** 2 * np.sin(flap - .7); y = sg * s * .95; ch = .26 * (1 - s ** 2.2) + .02; sw = -.28 * s ** 2; P = np.stack([np.stack([sw + ch * .5, y, z], -1), np.stack([sw - ch * .5, y, z - .02], -1)], 1); m.grid(P, P[..., :2], 0, True)
    return m
