"""Olam: osmon, barxanlar, qum, quduq, arqon, suv, soya va yakuniy ishlov."""
from tana import *
def mk(top, mid, bot, sand, sand2, d1, d2, d3, shc, rimc, sun, disc, **q): return dict(top=hx(top), mid=hx(mid), bot=hx(bot), sand=hx(sand), sand2=hx(sand2), d=[hx(d1), hx(d2), hx(d3)], shc=hx(shc), rimc=hx(rimc), sun=nz(V(*sun)), disc=nz(V(*disc)), **q)
NOON = mk('3f97ad', '9fd0c4', 'f8e8bd', 'f3d093', 'dfa765', 'ecd0a0', 'e9bf84', 'e2ab69', '7a4a78', 'fff0b8', (-.5, .8, .32), (.25, .42, -1), glow=.55, sh=.36, amb=1.)
LATE = mk('356f96', '8fb3b0', 'fbd58f', 'eebd7c', 'cf8d52', 'e9c090', 'e0a267', 'd08a50', '6a3f7a', 'ffe29a', (-.72, .55, .30), (-1.4, .30, -1), glow=.6, sh=.42, amb=.97)
EVE = mk('2f2a63', 'c4567a', 'ffb35c', 'd98a62', '9c4f58', 'c9707a', 'a8506c', '7f3d60', '3a2a70', 'ffc07a', (-.36, .20, -.92), (-.30, .085, -1), glow=.9, sh=.55, amb=.88)
def grad(p0, p1, cols, pos=None): return skia.GradientShader.MakeLinear([skia.Point(*map(float, p0)), skia.Point(*map(float, p1))], [C(c) for c in cols], pos)
def rad(c, r, col, a): return skia.GradientShader.MakeRadial(skia.Point(float(c[0]), float(c[1])), float(r), [C(col, a), C(col, a * .35), C(col, 0)], [0, .35, 1])
def shp(sh, a=1., mode=None): p = skia.Paint(AntiAlias=True, Shader=sh); p.setAlphaf(a); (p.setBlendMode(mode) if mode else 0); return p
RG = np.random.default_rng(5); _r = np.random.default_rng(11)
def azim(xs): c = G.cam; d = -c.b[None] + c.r[None] * ((xs - 960) / c.f)[:, None]; return np.arctan2(d[:, 0], -d[:, 2])
def dune(cv, D, h, col, pal, seed, sharp=1.):
    c = G.cam; xs = np.arange(-40, 1981, 14.); a = azim(xs) * D / 900 + seed * 1.7; H = np.zeros(len(xs))
    for f, m, q in ((1.1, .6, seed), (2.3, .3, seed * 2.1), (4.7, .1, seed * 3.3)): H += m * (1 - np.abs(np.sin(a * f + q)) ** 1.15)
    hor = c.hor(); base = hor + c.f * c.pos[1] / D; y = base - c.f * h * H / D; 
    if base < -50 or y.min() > 1130: return
    P = np.c_[xs, y]; path = None; gy = lambda y: tuple(np.array([np.interp((y - hor) / max(c.f * c.pos[1] / 260, 60), [0, .3, 1], [pal['bot'][i], pal['sand'][i], pal['sand2'][i]]) for i in range(3)])); B_ = base + 26; lo = gy(B_)
    path = poly(np.r_[P, [[1980, B_], [-40, B_]]]); cv.save(); cv.clipPath(path, skia.ClipOp.kIntersect, True); cv.drawPaint(shp(grad((0, y.min()), (0, B_), [col, lerp(np.array(col), np.array(lo), .45), lo], [0, .6, 1])))
    pk = [i for i in range(3, len(xs) - 3) if y[i] == y[i - 3:i + 4].min()]; sc = tuple(.62 * x + .38 * z for x, z in zip(col, pal['shc'])); k = c.f * h / D
    for i in pk:      # soyali yon: qirradan egri tushadi
        j = i
        while j < len(xs) - 1 and y[j + 1] >= y[j] - .01: j += 1
        w = xs[j] - xs[i]; t = np.linspace(0, 1, 14); cx = xs[i] + w * (.10 * np.sin(t * 5) + .30 * t); cy = y[i] + (base + 30 - y[i]) * t; cv.drawPath(poly(np.r_[np.c_[cx, cy], [[xs[j] + 30, B_]], P[i:j + 1][::-1]]), shp(grad((0, y[i]), (0, B_ - 4), [sc, lerp(np.array(sc), np.array(lo), .6), lo], [0, .6, 1]), .85))
        for q in range(4): cv.drawPath(poly(np.c_[cx - 12 - q * k * .10 - t * k * .3 * (q + 1) * .3, cy + 6 + q * k * .06], False), paint(tuple(.8 * u for u in col), .16, w=max(1, k * .012)))
    cv.restore(); cv.drawPath(poly(P, False), paint(tuple(.72 * x for x in col), .55, w=max(1.2, 1.2)))
def mix(a, b, u): return tuple(x+(y-x)*u for x, y in zip(a, b))
def sky(cv, pal, t):
    c = G.cam; hor = c.hor(); top = hor - 900; cv.drawPaint(shp(grad((0, top), (0, hor), [pal['top'], pal['mid'], pal['bot']], [0, .55, 1])))
    d = c.v(c.pos + pal['disc'] * 1e5)[0]
    if d[2] < 0:
        q = P2(c.pos + pal['disc'] * 1e5)[0]; R = 46 if pal is not EVE else 120
        cv.drawRect(skia.Rect(0, 0, 1920, 1080), shp(rad(q, 900, (255, 244, 200), pal['glow']))); cv.drawPath(rough(circ(q, R), 1.2), paint((255, 252, 230) if pal is not EVE else (255, 226, 150)))
        for i in range(3): cv.drawPath(circ(q, R * (1.35 + .42 * i) * (1 + .015 * math.sin(t * 3 + i))), paint((255, 250, 215), .16 - .04 * i))
    r = np.random.default_rng(8)
    for i in range(7):      # yupqa bulut izlari
        az = r.uniform(-1.4, 1.4); e = r.uniform(.12, .42); L = r.uniform(.12, .3); P = []
        for u in np.linspace(-1, 1, 7): b = az + u * L + t * .002; P.append(c.pos + 1e5 * V(math.sin(b), e + .012 * math.sin(u * 3 + i), -math.cos(b)))
        if (-c.v(np.array(P))[:, 2]).min() > 0: 
            q = P2(np.array(P)); cv.drawPath(limb(q, [1, 7, 11, 8, 1]), paint((255, 250, 232) if pal is not EVE else (255, 170, 140), .42, blur=3))
RIP = [(_r.uniform(-900, 900), _r.uniform(-900, 620), _r.uniform(22, 70), _r.uniform(-.12, .12), _r.uniform(.5, 1)) for _ in range(620)]
PEB = [(_r.uniform(-700, 700), _r.uniform(-500, 400), _r.uniform(.8, 2.8)) for _ in range(95)]
TUFT = [(-230, -150, 1.), (260, -190, 1.2), (330, 60, .8), (-420, 40, 1.1), (150, -330, 1.3), (-640, -120, 1), (-90, -260, .9)]
def ground(cv, pal, t, prints=()):
    c = G.cam; hor = c.hor(); y0 = max(hor, -2000); f = lambda D: hor + c.f * c.pos[1] / D
    if hor < 1085: cv.drawRect(skia.Rect(0, float(max(0, hor)), 1920, 1080), shp(skia.GradientShader.MakeLinear([skia.Point(0, float(hor)), skia.Point(0, float(max(f(260), hor + 60)))], [C(pal['bot'], 0), C(mix(pal['bot'], pal['sand'], .4), 1), C(pal['sand'], 1), C(pal['sand2'], 1)], [0, .14, .30, 1])))
    for D, h, i in ((5200, 520, 0), (2900, 300, 1), (1700, 120, 2)): dune(cv, D, h, pal['d'][i], pal, i * 1.3 + .4)
def ripples(cv, pal, prints=(), t=0):
    c = G.cam; o = c.pos - c.b * 0; dk = tuple(.80 * a + .20 * b for a, b in zip(pal['sand2'], pal['shc'])); lt = tuple(min(255, a * 1.06 + 8) for a in pal['sand'])
    fx = float(c.tg[0]) if hasattr(c, 'tg') else 0; 
    for x, z, l, a, g in RIP:
        x = (x - fx + 900) % 1800 - 900 + fx; P = np.array([(x - l, .1, z - a * l), (x - l * .3, .1, z + 2.6), (x + l * .3, .1, z - 1.6), (x + l, .1, z + a * l)]); d = -c.v(P)[:, 2]
        if d.min() < 30: continue
        q = P2(P); k = c.f / d.mean()
        if q[:, 0].max() < -50 or q[:, 0].min() > 1970 or q[:, 1].min() > 1130 or q[:, 1].max() < 0 or k < .35: continue
        w = min(3.2, max(.9, k * .42)) * g; al = min(.5, .16 + k * .05); qq = cr(q); cv.drawPath(poly(qq, False), paint(dk, al, w=w)); cv.drawPath(poly(qq + [0, w * 1.1], False), paint(lt, al * .9, w=w * .9))
    for x, z, s in prints:      # iz
        u_ = 2.3 if c.k(V(x, 0, z))[0] < 1.4 else 1; P = ring(V(x, .1, z), V(9 * u_ ** .5, 0, 0), V(0, 0, 3.6 * u_ ** 2)); 
        if (-c.v(P)[:, 2]).min() < 30: continue
        q = P2(P); cv.drawPath(poly(q), paint(dk, .62)); cv.drawPath(poly(q + [0, max(1, .9 * float(c.k(P[0])[0]))]), paint(lt, .35)) 
    for x, z, r in PEB:
        x = (x - fx + 700) % 1400 - 700 + fx
        if abs(x) < 80 and abs(z) < 90 or -c.v(V(x, 0, z))[0, 2] < 60: continue
        k = float(c.k(V(x, 0, z))[0])
        if k * r > 1.4 and k > 1.2 and G.sil is None: q = P2(V(x, r * .4, z))[0]; cv.drawPath(circ(q + [k * r * .9, k * r * .25], k * r * 1.4, k * r * .5), paint(pal['shc'], .28)); fill(cv, circ(q, k * r, k * r * .72), tuple(.86 * u for u in pal['sand2']), k, .6)
def tuft(cv, x, z, s, t):
    k = float(G.cam.k(V(x, 0, z))[0])
    if -G.cam.v(V(x, 0, z))[0, 2] < 80 or k < .85: return
    r = np.random.default_rng(int(abs(x) * 7)); w = math.sin(t * 2.1 + x) * 2.5
    for i in range(13): a = r.uniform(-1, 1); h = r.uniform(14, 30) * s; cv.drawPath(tube([V(x + a * 5, 0, z), V(x + a * 11 + w * .4, h * .6, z + a * 3), V(x + a * 20 + w, h, z + a * 5)], [.9, .7, .15], 4), paint((128, 92, 58) if i % 3 else (92, 66, 52)))
# ---- quduq ----
RO, RI, WH_ = 60, 45, 54
MUD = [hx(q) for q in ('c8925e', 'bd8452', 'd09c68', 'b67c4c', 'c48b5a')]
def cyl(a, r, y): return V(math.sin(a) * r, y, math.cos(a) * r)
def well_back(cv, pal):
    c = G.cam; k = float(c.k(V(0, 40, 0))[0]); inn = P2(ring(V(0, WH_, 0), V(RI, 0, 0), V(0, 0, RI)))
    if c.pos[1] > WH_ + 3:
        h = hull(inn); fill(cv, h, (52, 34, 48), k, 1., shade=0, rim=0); cv.save(); cv.clipPath(h, skia.ClipOp.kIntersect, True); vb = math.atan2(-c.pos[0], -c.pos[2])
        for row in range(5):
            for i in range(9):
                a = vb + (i - 4 + (row % 2) * .5) * .36; y1 = WH_ - row * 11; q = P2(np.array([cyl(a, RI, y1), cyl(a + .34, RI, y1), cyl(a + .34, RI, y1 - 10), cyl(a, RI, y1 - 10)])); m = MUD[(i * 3 + row) % 5]; u = max(0, .85 - row * .2); cv.drawPath(poly(q), paint(tuple(x * u * .8 for x in m)))
        if c.b[1] > .55:      # tepadan: chuqur quduq
            cv.drawPaint(paint((34, 22, 40)))
            for row in range(16):
                y1 = WH_ - row * 25; u = .95 * .86 ** row
                for i in range(18):
                    a = (i + (row % 2) * .5) * 2 * math.pi / 18; q = P2(np.array([cyl(a, RI, y1), cyl(a + .335, RI, y1), cyl(a + .335, RI, y1 - 23.5), cyl(a, RI, y1 - 23.5)])); m = MUD[(i * 3 + row) % 5]; cv.drawPath(poly(q), paint(tuple(x * u + 14 * (1 - u) for x in m)))
            w = V(0, WH_ - 400, 0); cv.drawPath(hull(P2(ring(w, V(RI, 0, 0), V(0, 0, RI)))), paint(hx('2e7f92'))); cv.drawPath(hull(P2(ring(w + V(-6, 0, 5), V(24, 0, 0), V(0, 0, 20)))), paint((206, 238, 232), .9)); cv.drawPath(circ(P2(w + V(8, 0, -8))[0], 9), paint((40, 60, 80), .8))
        cv.restore()
def well_front(cv, pal):
    c = G.cam; k = float(c.k(V(0, 40, 0))[0]); o = ring(V(0, WH_, 0), V(RO, 0, 0), V(0, 0, RO)); body = hull(np.r_[P2(o), P2(ring(V(0, 0, 0), V(RO + 3, 0, 0), V(0, 0, RO + 3)))]); inn = P2(ring(V(0, WH_, 0), V(RI, 0, 0), V(0, 0, RI)))
    above = c.pos[1] > WH_; bd = D(body, hull(inn)) if above else body; va = math.atan2(c.pos[0], c.pos[2]); r = np.random.default_rng(4)
    def dc(v):
        for row in range(5):
            for i in range(-6, 7):
                a = round((va) / .42) * .42 + (i + (row % 2) * .5) * .42; y1 = WH_ - 7 - row * 10.4; g = r.normal(size=4) * .5; q = P2(np.array([cyl(a + .02, RO + .6, y1 + g[0]), cyl(a + .38, RO + .6, y1 + g[1]), cyl(a + .39, RO + 1.2, y1 - 9 + g[2]), cyl(a + .01, RO + 1.2, y1 - 9 + g[3])]))
                if math.cos(a + .2 - va) > .05: fill(v, poly(q), MUD[int(abs(a * 9.3) + row * 2) % 5], k, .62, am=.6)
    fill(cv, bd, MUD[3], k, 1.1, deco=dc, am=2.4)
    if above:
        top = D(hull(P2(o)), hull(inn))
        def dt(v):
            for i in range(22): a = i * 2 * math.pi / 22; q = P2(np.array([cyl(a, RI, WH_), cyl(a + .01, RO, WH_)])); v.drawPath(poly(q, False), paint(INK, .5, w=LW[0] * .6))
        fill(cv, top, hx('dcab74'), k, .95, deco=dt, am=.6)
WOOD = hx('8a6142')
BEAM = V(0, 172, 0)
def post(cv, stub=True, t=0):
    k = float(G.cam.k(V(0, 120, -60))[0]); p0 = V(0, 0, -68)
    def dc(v):
        for i in range(-2, 3): ln(v, [p0 + V(i * 1.9, 10 + i * 4, 3), p0 + V(i * 1.7 + 1, 80, 3), p0 + V(i * 1.6, 164, 3)], .5, a=.6)
    fill(cv, tube([p0, p0 + V(2, 60, 0), p0 + V(-1, 120, 0), p0 + V(1, 186, 0)], [7.5, 6.2, 6.4, 5.4]), WOOD, k, 1., deco=dc)
    fill(cv, tube([V(0, 128, -66), V(0, 164, -34)], [3.6, 3.4]), WOOD, k, .9); e = V(0, 169, 13); fill(cv, tube([V(0, 172, -74), V(0, 170, -20), e], [5.4, 5., 4.8]), WOOD, k, 1.)
    b = G.cam.b
    if b[2] > .15: r = ring(e + V(0, 0, 1.4), V(4.7, 0, 0), V(0, 4.7, 0)); fill(cv, hull(P2(r)), hx('c89a68'), k, .9); cv.drawPath(poly(P2(ring(e + V(0, 0, 1.4), V(2.4, 0, 0), V(0, 2.4, 0)))), paint(INK, .6, w=LW[0] * .5))
    for z in (-68, -64, -60): ln(cv, [V(-6, 166, z), V(0, 164, z + 6), V(6, 172, z)], 1.6, hx('d9bd8a'), taper=False)
def stubrope(cv, e=None, t=0):
    k = float(G.cam.k(BEAM)[0]); e = V(-7 + math.sin(t * 1.7) * 1.2, 143, 2) if e is None else np.array(e, float); a = V(-4.6, 170, 2); tw = [a + V(4, 5, 0), a, lerp(a, e, .5) + V(0, -.5, 0), e]
    rope(cv, tw, 1.5, hx('b98f58')); d = nz(e - a)
    for i in range(5): cv.drawPath(tube([e, e + d * 5 + V((i - 2) * 1.6, -1, (i % 2) * 2)], [.55, .12], 4), paint(hx('b98f58')))
    for z in (-2.5, 0, 2.5): ln(cv, [V(-4.6, 170, z), V(0, 176.5, z), V(4.8, 170, z)], 1.7, hx('b98f58'), taper=False)
def rope(cv, P, r=2., col=CLO, n=9, tw=1):
    P = np.asarray(P, float); k = float(G.cam.k(P[len(P) // 2])[0]); c = cr(P, False, n); 
    def dc(v):
        for i in (range(1, len(c) - 1, 2) if tw else ()): d = nz(c[i + 1] - c[i]); o = nz(np.cross(d, G.cam.b)); ln(v, [c[i] - o * r * 1.1 - d * r * .9, c[i] + o * r * 1.1 + d * r * .9], .55, a=.55)
    fill(cv, tube(P, [r] * len(P), n), col, k, .85, deco=dc)
def sag(a, b, s): a, b = np.array(a, float), np.array(b, float); return [a, lerp(a, b, .28) - UP * s * .8, lerp(a, b, .6) - UP * s, b]
def hatb(cv, c, up=UP, water=0., tied=1, drip=0., t=0, refl=None, s=1., side=None):
    """to'ntarilgan kuloh = chelak. c: og'iz markazi"""
    up = nz(np.array(up, float)); x = nz(np.cross(up, V(0, .01, 1))) if side is None else nz(np.array(side, float)); z = np.cross(x, up); k = float(G.cam.k(c)[0]); r = 12.6 * s; rm = ring(c, x * r, z * r); see = np.dot(up, nz(G.cam.pos - c)) > 0
    body = U(hull(np.r_[P2(rm), P2(ring(c - up * 13 * s, x * 6.6 * s, z * 6.6 * s))]), hull(np.r_[P2(ring(c - up * 12 * s, x * 7 * s, z * 7 * s)), cir2(c - up * 15.5 * s, 4.2 * s)]))
    def dc(v):
        for h in (3, 8): ln(v, [q for q in ring(c - up * h * s, x * (r - h * .45), z * (r - h * .45)) if np.dot(q - c, G.cam.b) > 0][::3] or [c, c + x], .55, a=.5)
        if water: v.drawPaint(paint((60, 44, 70), .18))
    fill(cv, body, FELT, k, 1.05, deco=dc)
    if see:
        fill(cv, hull(P2(rm)), hx('6b4329'), k, 1., shade=0, rim=0)
        if water > .02:
            wl = lerp(9, 2.0, water); wr = r - wl * .5 - .6; w = hull(P2(ring(c - up * wl, x * wr, z * wr))); cv.save(); cv.clipPath(hull(P2(rm)), skia.ClipOp.kIntersect, True); cv.drawPath(w, paint(hx('3f9fb0'))); cv.clipPath(w, skia.ClipOp.kIntersect, True)
            for i in range(3): q = (t * .8 + i / 3) % 1; cv.drawPath(poly(P2(ring(c - up * wl + x * 2, x * wr * q, z * wr * q))), paint((214, 244, 240), .6 * (1 - q), w=max(1.2, k * .22)))
            cv.drawPath(poly(P2(ring(c - up * wl - x * 3, x * wr * .4, z * wr * .14))), paint((240, 252, 244), .8)); cv.restore()
        cv.drawPath(poly(P2(rm)), paint(INK, w=LW[0] * .8))
    if tied == 2:      # tutqich bo'shab osilgan
        for q in (-1, 1): a = c + x * q * r * .97; fill(cv, ball3(a - up * .8, 2.1 * s), CLO, k, .8); rope(cv, [a, a + x * q * 3 - UP * 5, a + x * q * (2.5 + .8 * math.sin(t * 5 + q)) - UP * (14 if q > 0 else 24), a + x * q * (1 + 1.4 * math.sin(t * 5 + q - .6)) - UP * (21 if q > 0 else 40)], 1.5 * s, n=5)
    elif tied:
        for q in (-1, 1): a = c + x * q * r * .93; fill(cv, ball3(a - up * .6, 2.1 * s), CLO, k, .8); rope(cv, [a, a + up * 9 * s - x * q * 5 * s, c + up * 17 * s], 1.5 * s, n=5)
        fill(cv, ball3(c + up * 17.5 * s, 2.6 * s), CLO, k, .8)
    for i in range(int(drip)):
        a = (i * 2.4) % 6.28; u = (t * 1.6 + i * .37) % 1; q = c - up * (4 + 12 * ((i * .31) % 1)) + x * math.sin(a) * r * .8 + z * math.cos(a) * r * .8 - UP * 60 * u * u; drop(cv, q, .7 + .4 * ((i * .7) % 1), k)
def drop(cv, q, r, k=None, st=1.3):
    k = k or float(G.cam.k(q)[0]); p = P2(q)[0]; h = blob([p + [0, -r * k * 1.9 * st], p + [r * k * .8, 0], p + [0, r * k * 1.0], p + [-r * k * .8, 0]]); cv.drawPath(h, paint(hx('6fc3cf'))); cv.drawPath(h, paint(INK, .8, w=max(1, LW[0] * .5))); cv.drawPath(circ(p + [-r * k * .25, -r * k * .1], r * k * .28), paint((255, 255, 255), .95))
def dust(cv, c, r, a, seed=0, col=(238, 206, 152), n=9):
    if a <= 0: return
    g = np.random.default_rng(abs(int(seed)))
    for i in range(n): q = c + V(g.normal() * r * .9, min(abs(g.normal()), 1.1) * r * .34, g.normal() * r * .3); k = float(G.cam.k(q)[0]); R_ = r * g.uniform(.25, .55) * k; p = P2(q)[0]; cv.drawPath(rough(circ(p, R_, R_ * .8), 1.5), paint(col, a * .6, blur=R_ * .10)); cv.drawPath(circ(p + [-R_ * .2, -R_ * .25], R_ * .6), paint((255, 236, 196), a * .5, blur=R_ * .15))
def shadow(cv, pal, objs):
    c = G.cam; c.flat = pal['sun']; G.sil = []; dm = skia.Surface(4, 4).getCanvas()
    for o in objs: o.draw(dm)
    S = G.sil; G.sil = None; c.flat = None; cv.saveLayer(None, paint((0, 0, 0), pal['sh'] * 1.5, mode=MUL))
    for q in S: cv.drawPath(q, paint(tuple(.75 * x + 55 for x in pal['shc'])))
    cv.restore()
class Line:      # soya uchun oddiy narsa
    def __init__(s, P, W): s.P, s.W = P, W
    def draw(s, cv): fill(cv, tube(s.P, s.W), (0, 0, 0), 1)
class WellS:
    def draw(s, cv): fill(cv, hull(np.r_[P2(ring(V(0, WH_, 0), V(RO, 0, 0), V(0, 0, RO))), P2(ring(V(0, 0, 0), V(RO, 0, 0), V(0, 0, RO)))]), (0, 0, 0), 1); fill(cv, tube([V(0, 0, -68), V(0, 180, -68)], [6, 6]), (0, 0, 0), 1); fill(cv, tube([V(0, 170, -72), V(0, 170, 13)], [5, 5]), (0, 0, 0), 1)
# ---- yakuniy ishlov ----
_n = np.random.default_rng(2); _g = cv2.resize(_n.normal(size=(300, 540)).astype('f4'), (1920, 1080), interpolation=cv2.INTER_CUBIC) * .5 + cv2.resize(_n.normal(size=(90, 800)).astype('f4'), (1920, 1080), interpolation=cv2.INTER_CUBIC) * .6 + cv2.GaussianBlur(_n.normal(size=(1080, 1920)).astype('f4'), (0, 0), .8) * 1.1
_yy, _xx = np.mgrid[0:1080, 0:1920].astype('f4'); _vg = 1 - .26 * np.clip(((_xx - 960) / 1100) ** 2 + ((_yy - 540) / 720) ** 2, 0, 1.6) ** 1.4
def post_fx(a, t, heat=0., hor=540, bloom=.25, vig=1., tint=(1, 1, 1), blur=0., fade=1.):
    """a: RGB uint8"""
    if heat:
        w = np.exp(-((_yy - hor) / 150) ** 2) * heat; dx = w * (np.sin(_yy * .11 - t * 9) * 3.2 + np.sin(_yy * .047 + t * 6 + _xx * .004) * 3); dy = w * np.sin(_xx * .02 + _yy * .05 + t * 7) * 1.6; a = cv2.remap(a, _xx + dx, _yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
    x = a.astype('f4')
    if bloom: s = cv2.resize(a, (480, 270), interpolation=cv2.INTER_AREA).astype('f4'); s = cv2.GaussianBlur(np.clip(s - 178, 0, 255) * 1.7, (0, 0), 9); x += cv2.resize(s, (1920, 1080)) * bloom
    x *= (np.array(tint, 'f4') * ((1 - vig) + vig * _vg)[..., None]) * (1 + .020 * _g)[..., None] * fade
    return np.clip(x, 0, 255).astype('u1')
