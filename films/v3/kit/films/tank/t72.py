"""T-72 to'liq detal bilan, toza 2D vektor rasm (tush + bo'yoq). R(x,y,z) - rassom perspektiva chizg'ichi: x oldinga, y tepaga, z ko'rinadigan yonga (sm)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../src')
from reel2d import *
from shapely.geometry import Polygon, MultiPoint, Point as skPoint
from shapely.ops import unary_union as UU
OL = dict(d='#17190d', s='#343a1f', b='#5b6135', l='#7f8650', h='#b9be84'); ST_ = dict(d='#0d0f12', s='#25292e', b='#4a4f54', l='#7d8286', h='#d3d6d2'); RU = dict(d='#0b0b0d', s='#1b1c1f', b='#323437', l='#55575a', h='#8a8b88'); RST = dict(d='#1f0e07', s='#40210f', b='#6d3d1e', l='#96603a', h='#c99767'); GLS = dict(d='#0a1218', s='#1b3340', b='#3f6d7c', l='#8fbfc6', h='#f2fbf5'); WD = dict(d='#2a190c', s='#533519', b='#86602f', l='#b48a50', h='#dcb980')
class Ruler:
    def __init__(s, th=48, D=1500, eye=265, f=1.62, ox=500, oy=1010, tgt=(20, 95, 0)):
        c, n = math.cos(math.radians(th)), math.sin(math.radians(th)); s.r = np.array([c, 0, -n]); w = np.array([n, 0, c]); s.t = np.array(tgt, float); s.e = s.t+w*D; s.e[1] = eye; fw = s.t-s.e; fw /= np.linalg.norm(fw); s.fw = fw; s.u = np.cross(s.r, fw)*1.; s.u = s.u if s.u[1] > 0 else -s.u; s.f = f*D; s.o = ox, oy; s.w = w; s.M = getattr(s, 'M', None)
    def __call__(s, *p):
        q = np.asarray(p, float).reshape(-1, 3); q = (q if s.M is None else q@s.M[:3, :3].T+s.M[:3, 3])-s.e; z = q@s.fw; o = np.c_[s.o[0]+s.f*(q@s.r)/z, s.o[1]-s.f*(q@s.u)/z]; return o[0] if len(o) == 1 else o
    def z(s, *p): p = np.asarray(p, float); return ((p if s.M is None else s.M[:3, :3]@p+s.M[:3, 3])-s.e)@s.fw
    def at(s, M): return _At(s, M)
    def sees(s, p, n): return np.dot(np.asarray(n, float), s.e-np.asarray(p, float)) > 0
class _At:
    def __init__(s, r, M): s.r, s.m = r, M
    def __enter__(s): s.o = s.r.M; s.r.M = s.m if s.o is None else s.o@s.m
    def __exit__(s, *a): s.r.M = s.o
def Mt(x=0, y=0, z=0, k=1.): M = np.eye(4); M[:3, :3] *= k; M[:3, 3] = x, y, z; return M
def Mr(ax, deg, p=(0, 0, 0)):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); M = np.eye(4); i, j = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[ax]; M[i, i] = M[j, j] = c; M[i, j] = -s; M[j, i] = s; p = np.array(p, float); M[:3, 3] = p-M[:3, :3]@p; return M
R = Ruler(); LW = 1.; ANC = [0., 0.]
def sp(pts, close=True):
    P = skia.Path(); P.addPoly([skia.Point(float(a), float(b)) for a, b in pts], close); return P
def cat(pts, close=True, n=8):
    """silliq qo'l chizig'i (Catmull-Rom)"""
    p = np.asarray(pts, float); m = len(p); o = []
    for i in range(m if close else m-1):
        g = lambda k: p[(i+k) % m] if close else p[min(max(i+k, 0), m-1)]
        a, b, c, d = g(-1), g(0), g(1), g(2)
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not close: o.append(p[-1])
    return np.array(o)
_N = {}
def _tile(seed, oct):
    k = (seed % 6, oct)
    if k not in _N:
        n = 512; u = skia.Surface(n, n); u.getCanvas().drawPaint(skia.Paint(Shader=skia.PerlinNoiseShader.MakeFractalNoise(.1, .1, oct, seed % 6+1, skia.ISize(n, n)))); a = u.makeImageSnapshot().toarray(alphaType=skia.kUnpremul_AlphaType)[..., 3].astype(np.float32)/255; v = np.uint8(np.clip(7*a-3.75, 0, 1)*255); _N[k] = skia.Image.fromarray(np.dstack([v]*4), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
    return _N[k]
def grain(cv, c, a, fx, fy, seed, oct=3, mode=None):
    """bo'yoq donasi: tayyor shovqin rasmi, qism bilan birga siljiydi"""
    m = skia.Matrix(); m.setScale(.1/fx, .1/fy); m.postTranslate(float(ANC[0]), float(ANC[1])); cv.drawPaint(skia.Paint(Shader=_tile(seed, oct).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LINS, m), ColorFilter=skia.ColorFilters.Blend(col(c), skia.BlendMode.kSrcIn), Alphaf=min(1, a)))
def lg(a, b, cs, ps=None): return skia.GradientShader.MakeLinear([skia.Point(*map(float, a)), skia.Point(*map(float, b))], [col(c) if isinstance(c, str) else col(*c) for c in cs], ps)
def ink(cv, pts, w=2.2, c='#0c0e0a', a=1., close=False, v=.35):
    """bosimi o'zgaradigan tush chiziq"""
    p = np.asarray(pts, float); p = np.vstack([p, p[:1]]) if close else p; d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; L = d[-1]
    if L < .5: return
    n = max(24 if close else 5, int(L/1.6)); s = np.linspace(0, L, n); q = np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]; g = np.gradient(q, axis=0); g /= np.hypot(*g.T)[:, None]+1e-9; k = len(p)*1.7+w*9; ww = w*LW*.5*(1-v+v*(.5+.5*np.sin(s*.021+k))+v*.3*np.sin(s*.13+k*2))
    if not close: ww = ww*np.clip(np.minimum(s, L-s)/(w*2.5)+.35, 0, 1)
    m = np.c_[-g[:, 1], g[:, 0]]*ww[:, None]; cv.drawPath(sp(np.vstack([q+m, (q-m)[::-1]])), pt(c, a))
def plate(cv, pts, C=OL, k=0., g=None, ol=2.4, rough=.5, wear=.5, streak=0., seed=1, top=True, shade=None):
    """bir tekislik: bo'yoq + dona + eskirish + qirra yorug'i + tush. k: -1 soya .. 1 yorug'"""
    pts = np.asarray(pts, float); P = sp(pts); x0, y0 = pts.min(0); x1, y1 = pts.max(0); m = lambda k: hx(C['s'], C['b'], k+1) if k < 0 else hx(C['b'], C['l'], k); a, b = g if g else ((x0, y0), (x0+(x1-x0)*.25, y1)); S = max(x1-x0, y1-y0)
    cv.save(); cv.clipPath(P, True); cv.drawPaint(skia.Paint(Shader=lg(a, b, [m(min(1, k+.22)), m(k), m(max(-1, k-.30))], [0, .45, 1])))
    ANC[:] = pts.mean(0)
    if rough: grain(cv, C['d'], .30*rough, .020, .026, seed, 3); grain(cv, C['h'], .20*rough, .034, .03, seed+7, 3); grain(cv, C['d'], .30*rough, .30, .32, seed+3, 2); grain(cv, C['h'], .16*rough, .42, .40, seed+5, 2)
    if streak:
        for i in range(int((x1-x0)/9)+1):
            if rnd(i, seed) < .55*streak: x = x0+(x1-x0)*rnd(i, seed+1); y = y0+(y1-y0)*rnd(i, seed+2)*.5; L = (y1-y0)*(.25+.6*rnd(i, seed+3)); cv.drawPath(sp([(x-1.6-2*rnd(i, 4), y), (x+1.6+2*rnd(i, 5), y), (x+.5, y+L), (x-.4, y+L)]), pt(RST['s'] if rnd(i, 6) > .6 else C['d'], .20+.14*rnd(i, 7), 0, .7))
    if shade is not None: cv.drawPath(sp(shade), pt(C['d'], .5))
    if wear:
        n = len(pts)
        for i in range(n):   # qirradagi yorug' va ko'chgan bo'yoq
            p, q = pts[i], pts[(i+1) % n]; L = np.hypot(*(q-p)); nn = np.array([-(q-p)[1], (q-p)[0]])/(L+1e-9); up = nn[1]*np.sign(nn@(pts.mean(0)-p))
            if up > .15 and top: cv.drawLine(*map(float, p), *map(float, q), pt(C['h'], .55, 3.2*LW)); 
            if up < -.5: cv.drawLine(*map(float, p), *map(float, q), pt(C['d'], .45, 7*LW, 1.2))
            if up > -.2 and L > 26:
                for j in range(int(L/24*wear)+1): t = rnd(j, seed+i*3); l = 2+7*rnd(j, seed+i+9); c_ = p+(q-p)*t; d = (q-p)/L; cv.drawPath(sp([c_-d*l, c_+d*l, c_+d*l*.4+nn*np.sign(up or 1)*(1+2.5*rnd(j, 3)), c_-d*l*.6+nn*np.sign(up or 1)*(.6+2*rnd(j, 8))]), pt(ST_['l'] if rnd(j, 2) > .4 else RST['l'], .8))
    cv.restore()
    if ol: ink(cv, pts, ol, close=True)
def hx(a, b, k): k = cl(k); return '#'+''.join('%02x' % int(int(a[i:i+2], 16)*(1-k)+int(b[i:i+2], 16)*k) for i in (1, 3, 5))
def F(*p): return R(*[q for q in p])
def circ(c, r, ax='z', n=40, a0=0, a1=360):
    a = np.radians(np.linspace(a0, a1, n, endpoint=(a1-a0) < 360)); c = np.array(c, float); u, v = {'z': ((1, 0, 0), (0, 1, 0)), 'x': ((0, 0, 1), (0, 1, 0)), 'y': ((1, 0, 0), (0, 0, 1))}[ax]; return R(c+r*np.cos(a)[:, None]*np.array(u)+r*np.sin(a)[:, None]*np.array(v))
def hull(*L): return np.array(MultiPoint(np.vstack(L)).convex_hull.exterior.coords)[:-1]
def disc(cv, c, r, ax='z', C=OL, k=0, w=1.8, **q): plate(cv, circ(c, r, ax), C, k, ol=w, **q)
def tub(cv, a, b, ra, rb=None, C=OL, w=2.2, n=26, cap=True, seed=1, rough=.5, k=0.):
    """dumaloq quvur: soya, asos, yorug' va yaltiroq tasmalar"""
    rb = ra if rb is None else rb; a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.linalg.norm(b-a); u = np.array([0, 1., 0]) if abs(d[1]) < .9 else np.array([1., 0, 0]); x = np.cross(u, d); x /= np.linalg.norm(x); y = np.cross(d, x)
    ea = R.e-a if R.M is None else np.linalg.solve(R.M, np.r_[R.e, 1])[:3]-a
    if x@ea < 0: x = -x
    ring = lambda c, r, t0=0, t1=360, n=n: R(c+r*np.cos(np.radians(np.linspace(t0, t1, n)))[:, None]*x+r*np.sin(np.radians(np.linspace(t0, t1, n)))[:, None]*y)
    H_ = hull(ring(a, ra), ring(b, rb)); st = lambda t0, t1: np.vstack([ring(a, ra, t0, t1, 7), ring(b, rb, t0, t1, 7)[::-1]])
    ANC[:] = R(*a); cv.save(); cv.clipPath(sp(H_), True); cv.drawPaint(pt(hx(C['s'], C['b'], .25+k))); cv.drawPath(sp(st(-28, 130)), pt(hx(C['b'], C['l'], .1+k))); cv.drawPath(sp(st(12, 88)), pt(hx(C['b'], C['l'], .75+k))); cv.drawPath(sp(st(38, 58)), pt(C['h'], .85)); cv.drawPath(sp(st(-90, -52)), pt(C['d'], .75))
    if rough: grain(cv, C['d'], .34*rough, .05, .05, seed, 3); grain(cv, C['d'], .3*rough, .3, .3, seed+2, 2)
    cv.restore(); ink(cv, H_, w, close=True); e, r_, s = (b, rb, 1) if d@(ea-(b-a)) > 0 else (a, ra, -1)
    if cap: plate(cv, ring(e, r_), C, -.1+k, ol=w*.8, rough=rough, wear=0)
    return ring(e, r_)
def bolt(cv, p, ax, r=1.6, C=OL, w=1.1):
    o = np.array({'z': (0, 0, 1), 'x': (1, 0, 0), 'y': (0, 1, 0)}[ax] if isinstance(ax, str) else ax, float); q = R(p); s = r*R.f/R.z(*p); cv.drawCircle(float(q[0]+s*.25), float(q[1]+s*.45), s*1.25, pt('#0c0e0a', .55)); cv.drawCircle(*map(float, q), s*1.05, pt('#0c0e0a')); cv.drawCircle(*map(float, q), s*.78, pt(C['b'])); cv.drawCircle(float(q[0]-s*.2), float(q[1]-s*.28), s*.42, pt(C['h'], .9))
def weld(cv, pts, w=4, C=OL, seed=0):
    """payvand choki: mayda baliq tangasi"""
    p = np.asarray(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; s = np.arange(0, d[-1], w*.62); q = np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]
    ink(cv, p, w*1.5, a=.8, v=.1)
    for i, (x, y) in enumerate(q): cv.drawCircle(x, y-.2*w, w*.42, pt(hx(C['b'], C['l'], .3+.6*rnd(i, seed)))); cv.drawArc(skia.Rect.MakeLTRB(x-w*.45, y-w*.6, x+w*.45, y+w*.4), -60, 150, False, pt(C['d'], .8, .9))
def bx(cv, x0, x1, y0, y1, z0, z1, C=OL, ks=(.55, .0, -.35), w=2.2, **q):
    """quti: tepa, yon (z), old (x) tomoni"""
    plate(cv, F((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)), C, ks[0], ol=w, **q); plate(cv, F((x0, y1, z1), (x1, y1, z1), (x1, y0, z1), (x0, y0, z1)), C, ks[1], ol=w, **q); plate(cv, F((x1, y1, z1), (x1, y1, z0), (x1, y0, z0), (x1, y0, z1)), C, ks[2], ol=w, **q)
# ---------- yurish qismi
WX = [-222, -137, -52, 33, 118, 203]; WR, WY = 37.5, 43.; IDL, SPR = (288, 76, 27.), (-296, 72, 30.)
def path_track(n=96):
    c = [(SPR[0], SPR[1], SPR[2]), (WX[0], WY, WR), (WX[-1], WY, WR), IDL]; P = []
    from shapely.geometry import Point
    g = UU([Point(a, b).buffer(r+1.2, 40) for a, b, r in c]).convex_hull; q = np.array(g.exterior.coords)[::-1]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; return q, d
TQ, TD = path_track(); TN = 100; TL = TD[-1]/TN
BUMP = np.zeros(6); PATH = [None]
def tpt(s):
    if PATH[0] is not None: q, d = PATH[0]; return np.array([np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])])
    s = s % TD[-1]; x, y = np.interp(s, TD, TQ[:, 0]), np.interp(s, TD, TQ[:, 1]); return np.array([x, y+np.interp(x, WX, BUMP)*(1-smooth((y-8)/60))])
SGN = -1. if (lambda k: TQ[(k+1) % len(TQ), 0]-TQ[k-1, 0])(int(np.argmin(np.hypot(TQ[:, 0], TQ[:, 1]*3)))) > 0 else 1.
def link(cv, s, z0, z1, side=1, lod=1, i=0, sgn=None):
    a, b = tpt(s-TL*.46), tpt(s+TL*.46); d = (b-a)/np.hypot(*(b-a)); n = np.array([-d[1], d[0]]); c = (a+b)/2; n = (n if n@(c-np.array([0, 60])) > 0 or abs(c[0]) < 230 and (n[1] > 0) == (c[1] > 60) else -n) if sgn is None else n*sgn; T_ = 5.; A, B = a+n*T_, b+n*T_; v = lambda q, z: (q[0], q[1], z)
    see = R.sees(v((A+B)/2, (z0+z1)/2), (n[0], n[1], 0)); ze = z1 if side > 0 else z0
    if see:   # tashqi yuzi: ikki yostiq, o'rta qovurg'a, barmoqlar
        lt = n[0]*.35+n[1]*.8; plate(cv, F(v(A, z0), v(B, z0), v(B, z1), v(A, z1)), ST_, lt*.8-.25, ol=1.8, rough=1., wear=.6, seed=i % 7+20); m = (z0+z1)/2; e = lambda t, z, h=1.6: v(A+(B-A)*t+n*h, z)
        for za, zb in ((z0+7, m-4), (m+4, z1-7)): plate(cv, F(e(.2, za), e(.2, zb), e(.8, zb), e(.8, za)), dict(d='#1b120c', s='#33261d', b='#57463a', l='#7d6a58', h='#c4b199') if (i+int(za)) % 3 == 0 else ST_, lt*.8+.15, ol=1.5, rough=1., seed=i % 5+3); ink(cv, F(e(.5, za+2, 1.8), e(.5, zb-2, 1.8)), 1.4, a=.8)
        [ink(cv, F(e(t, z0+1, 0), e(t, z1-1, 0)), 1.3, ST_['h'], .5) for t in (.06,)]
        for z in (z0+3, z1-3): plate(cv, F(e(-.12, z-3, .6), e(-.12, z+3, .6), e(1.12, z+3, .6), e(1.12, z-3, .6)), ST_, lt*.8+.1, ol=1.3, rough=.6, wear=0)
    else: plate(cv, F(v(a, z0), v(b, z0), v(b, z1), v(a, z1)), ST_, -.75+.5*max(0, -n[1]), ol=1.4, rough=1., wear=.2, seed=i % 6+40)
    plate(cv, F(v(a, ze), v(b, ze), v(B, ze), v(A, ze)), ST_, .15, ol=1.7, rough=1., wear=.7, seed=i % 9)   # uchi va barmog'i
    for q in (a+(b-a)*.18+n*T_*.5, a+(b-a)*.82+n*T_*.5): bolt(cv, v(q, ze), 'z', 1.7, ST_)
def wheel(cv, x, y, z=164, a=0.):
    plate(cv, hull(circ((x, y, z-17), WR), circ((x, y, z), WR)), RU, -.2, ol=2.8, rough=.9, wear=0); ink(cv, circ((x, y, z-8), WR, a0=-70, a1=70), 1.6); disc(cv, (x, y, z), WR, C=RU, k=.12, w=2.4, rough=1.2, wear=0, seed=9)
    ink(cv, circ((x, y, z), WR-1.6, a0=30, a1=150), 2.4, RU['h'], .7); ink(cv, circ((x, y, z), WR-4.6), 1.1, close=True, a=.7); disc(cv, (x, y, z), 30.5, C=OL, k=.25, w=2.2, seed=4); ink(cv, circ((x, y, z), 29, a0=20, a1=165), 2.2, OL['h'], .8); disc(cv, (x, y, z-2.5), 27, C=OL, k=-.35, w=2., seed=5)
    for i in range(6):   # shtampovka botiqlari
        t = a+i*60; q = np.vstack([circ((x, y, z-2.5), 24.5, a0=t-20, a1=t+20, n=8), circ((x, y, z-2.5), 14.5, a0=t-13, a1=t+13, n=5)[::-1]]); plate(cv, cat(q, n=3), OL, .15, ol=1.6, rough=.6, wear=0, seed=i); ink(cv, circ((x, y, z-2.5), 23, a0=t-15, a1=t+15, n=8), 1.6, OL['h'], .55); cv.drawPath(sp(np.vstack([circ((x, y, z-2.5), 24.2, a0=t-20, a1=t+20, n=8), circ((x-1.4, y-2.4, z-2.5), 22.6, a0=t-19, a1=t+19, n=8)[::-1]])), pt(OL['d'], .65))
    [bolt(cv, (x+12.6*math.cos(math.radians(a+i*30+8)), y+12.6*math.sin(math.radians(a+i*30+8)), z-1.5), 'z', 1.0) for i in range(12)]
    plate(cv, hull(circ((x, y, z-2), 10), circ((x, y, z+4), 9)), OL, -.1, ol=2.); disc(cv, (x, y, z+4), 8.8, k=.4, w=1.8); disc(cv, (x, y, z+4.6), 4.6, C=ST_, k=.3, w=1.3); [bolt(cv, (x+6.9*math.cos(i*1.047), y+6.9*math.sin(i*1.047), z+4.4), 'z', .8) for i in range(6)]
    cv.save(); cv.clipPath(sp(circ((x, y, z), 30)), True); [cv.drawPath(sp(circ((x+18*math.cos(j*2.1+x), y-24+7*rnd(j, int(x)), z), 4+7*rnd(j, 3), n=9)), pt('#a08355', .16)) for j in range(12)]; cv.restore()
def idler(cv, x, y, r, z=160, sprocket=False, rot=0.):
    plate(cv, hull(circ((x, y, z-34), r), circ((x, y, z), r)), ST_, -.6, ol=2.2)
    if sprocket: q = np.vstack([circ((x, y, z), r+(5 if (i//2) % 2 else 0), a0=rot+i*360/56, a1=rot+i*360/56+.1, n=1) for i in range(56)]); plate(cv, q, ST_, .1, ol=2.)
    else: disc(cv, (x, y, z), r, C=ST_, k=.1, w=2.2)
    disc(cv, (x, y, z), r-5, C=OL, k=.1, w=1.9)
    for i in range(8): t = rot+i*45; plate(cv, cat(np.vstack([circ((x, y, z), r-7, a0=t-13, a1=t+13, n=5), circ((x, y, z), r*.42, a0=t-8, a1=t+8, n=3)[::-1]]), n=3), dict(d='#050604', s='#0c0d09', b='#15170f', l='#22261a', h='#3a4028'), 0, ol=1.5, rough=0, wear=0); ink(cv, circ((x, y, z), r*.42, a0=t-9, a1=t+9, n=4), 1.6, OL['h'], .7)
    disc(cv, (x, y, z+3), r*.33, k=.35, w=1.8); [bolt(cv, (x+r*.24*math.cos(i*1.047), y+r*.24*math.sin(i*1.047), z+3.4), 'z', .9) for i in range(6)]
def run_gear(cv, z0, z1, near=True, off=0., dy=None, hide=(), wheels=True, glow=0.):
    """off: yurgan yo'l (sm, oldinga +); dy: 6 g'ildirak ko'tarilishi; hide: ko'rinmaydigan bo'g'inlar"""
    BUMP[:] = 0 if dy is None else dy; a = -math.degrees(off/WR); S = [((SGN*off+i*TL) % TD[-1], i) for i in range(TN)]; S = [q for q in S if not any(h(*tpt(q[0])) for h in hide)]; bt = lambda p: p[1]-np.interp(p[0], WX, BUMP) < 30 and -240 < p[0] < 222
    bot = [q for q in S if bt(tpt(q[0]))]; rest = [q for q in S if not bt(tpt(q[0]))]; dz = lambda q: -R.z(*tpt(q[0]), (z0+z1)/2); L = lambda Q: [link(cv, q[0], z0, z1, i=q[1]) for q in sorted(Q, key=dz)]
    top = [q for q in rest if tpt(q[0])[1] > 70 and -300 < tpt(q[0])[0] < 268]; fr = [q for q in rest if q not in top and tpt(q[0])[0] > 0]; rr_ = [q for q in rest if q not in top and tpt(q[0])[0] < 0]; L(rr_); L(top)
    if near:
        idler(cv, *SPR[:2], SPR[2]-3, z1-6, True, a); L(bot); cv.save(); cv.clipPath(sp(F((-250, 60, z0), (240, 60, z0), (240, 5, z1), (-250, 5, z1))), True); cv.drawPaint(pt('#07080a', .45)); cv.restore()
        if glow > 0: [cv.drawPath(sp(F((p[0]-6, p[1]-1, z1+.4), (p[0]+6, p[1]-1, z1+.4), (p[0]+6, p[1]+5, z1+.4), (p[0]-6, p[1]+5, z1+.4))), pt('#ffb23e', glow*.75)) for p in (tpt(q[0]) for q in bot)]
        if wheels: [wheel(cv, x, WY+BUMP[i], z1-3, a+i*17) for i, x in enumerate(WX)]; idler(cv, *IDL[:2], IDL[2]-1, z1-6, False, a)
        L(fr)
    else: L(fr+bot)
    BUMP[:] = 0
# ---------- korpus
DK = dict(d='#0b0c08', s='#14160e', b='#23271a', l='#31361f', h='#4a5030')
def rivets(cv, a, b, n, ax, r=1.5, C=OL): a, b = np.array(a, float), np.array(b, float); [bolt(cv, a+(b-a)*(i+.5)/n, ax, r, C) for i in range(n)]
def hulls(cv):
    G0, G1 = (335, 100), (208, 151); g = lambda t, z, h=0: (G0[0]+(G1[0]-G0[0])*t+h*.37, G0[1]+(G1[1]-G0[1])*t+h*.93, z); gn = (.37, .93, 0)
    plate(cv, F((-300, 151, 108.5), (208, 151, 108.5), (300, 114, 108.5), (300, 48, 108.5), (-290, 48, 108.5)), DK, .1, ol=1.5)
    # pastki zirh
    plate(cv, F((335, 100, -108), (335, 100, 108), (284, 47, 108), (284, 47, -108)), OL, -.45, seed=3, streak=.8, wear=.7); low = lambda t, z, h=0: (335-51*t+h*.72, 100-53*t-h*.69, z)
    plate(cv, F(low(.30, -86, 1.5), low(.30, 86, 1.5), low(.86, 86, 1.5), low(.86, -86, 1.5)), OL, -.25, seed=5, ol=1.8, streak=1); rivets(cv, low(.36, -82, 2), low(.36, 82, 2), 16, 'x', 1.5); rivets(cv, low(.80, -82, 2), low(.80, 82, 2), 16, 'x', 1.5)   # o'zi qazuvchi pichoq
    for z in (-66, 66):   # tortish ilgagi
        plate(cv, F(low(.02, z-11, 1), low(.02, z+11, 1), low(.30, z+8, 1), low(.30, z-8, 1)), OL, .1, ol=1.8); q = [(338, 97, z), (349, 97, z), (353, 89, z), (347, 81, z), (339, 82, z)]; c = R(*[tuple(a) for a in q]); ink(cv, cat(c, False), 13, v=0); ink(cv, cat(c, False), 8.6, ST_['b'], v=0); ink(cv, cat(c+[-1.5, -1.5], False), 2.4, ST_['h'], .8)
    # ustki qiya zirh
    plate(cv, F(g(0, -108), g(0, 108), g(1, 108), g(1, -108)), OL, .42, g=(R(*g(1, -60)), R(*g(0, 108))), seed=11, wear=.9, rough=.7); weld(cv, F(g(0, -107), g(0, 107)), 5); weld(cv, F(g(0, 106.5), g(1, 106.5)), 3.4)
    for sg in (-1, 1):   # to'lqin qaytargich (V taxta)
        a, b = g(.52, 0), g(.90, sg*82); plate(cv, F(a, b, (b[0], b[1]+9, b[2]), (a[0], a[1]+9, a[2])), OL, -.1 if sg > 0 else .15, ol=2., wear=.6, seed=17+sg); 
        for i in range(4): t = (i+.6)/4.4; q = np.array(a)+(np.array(b)-a)*t; ink(cv, F(tuple(q), (q[0]-9, q[1]+3.5, q[2])), 2.2)
        rivets(cv, np.array(a)+[1, 2.2, 0], np.array(b)+[1, 2.2, 0], 11, (.9, .4, 0), .9)
    for z in (-94, -52, 52, 94): [bolt(cv, g(t, z), gn, 1.7) for t in (.10, .28)]
    for i in range(5): z = -62+i*31; bx(cv, *(lambda p: (p[0]-5, p[0]+5, p[1], p[1]+4))(g(.16, z)), z-10, z+10, w=1.5, seed=i) if i in (1, 2, 3) else None   # zaxira bo'g'in tutqichi
    for z in (-37, 37): pass
    # faralar, panjarasi bilan
    for z in (-84, 84):
        p = np.array(g(.62, z)); tub(cv, p+[-14, 9, 0], p+[6, 9, 0], 8.5, 10, seed=2, w=2.); d = circ(p+[6.6, 9, 0], 8.3, 'x'); plate(cv, d, GLS, .1, ol=1.8, rough=0, wear=0); cv.save(); cv.clipPath(sp(d), True); c = d.mean(0); cv.drawPath(sp([(c[0]-9, c[1]+9), (c[0]-2, c[1]-13), (c[0]+3, c[1]-13), (c[0]-3, c[1]+9)]), pt('#ffffff', .75)); [cv.drawLine(float(c[0]-13+i*5), float(c[1]-14), float(c[0]-13+i*5), float(c[1]+14), pt(GLS['d'], .4, 1)) for i in range(6)]; cv.restore()
        for dz in (-12, 0, 12): q = F(tuple(p+[-14, 0, dz]), tuple(p+[-13, 21, dz*.8]), tuple(p+[7, 21, dz*.8]), tuple(p+[15, 12, dz]), tuple(p+[15, -5, dz])); q = cat(q, False); ink(cv, q, 5.2, v=0); ink(cv, q, 3, OL['l'], v=0)
        q = F(tuple(p+[13, 14, -12]), tuple(p+[13, 14, 12])); ink(cv, q, 5, v=0); ink(cv, q, 3, OL['l'], v=0)
    # tepa va mexanik lyuki
    plate(cv, F((208, 151, -108), (208, 151, 108), (-310, 151, 108), (-310, 151, -108)), OL, .25, seed=14, wear=.3); weld(cv, F((208, 151.5, -107), (208, 151.5, 107)), 4)
    plate(cv, hull(circ((172, 152, 0), 26, 'y'), circ((172, 156, 0), 25, 'y')), OL, -.1, ol=2.); disc(cv, (172, 156, 0), 24.5, 'y', k=.6, w=1.8, seed=8); [bx(cv, 196, 206, 152, 160, z-9, z+9, w=1.6) or plate(cv, F((206.3, 158.5, z+7), (206.3, 158.5, z-7), (206.3, 154, z-7), (206.3, 154, z+7)), GLS, .3, ol=1.2, rough=0, wear=0) for z in (-13, 13)]
def fender(cv, sg=1):
    a, b = 109, 178
    if sg < 0: a, b = -178, -109
    Z = b
    if sg > 0:   # yon to'siq (rezina-mato)
        cuts = [-300, -205, -110, -15, 80, 175, 258]
        for i, (x0, x1) in enumerate(zip(cuts, cuts[1:])):
            y0 = 90+(4 if i in (0, 5) else 0); q = F((x0, 134, Z), (x1, 134, Z), (x1+(-8 if i == 5 else 0), y0, Z+1.5), (x0+(10 if i == 0 else 0), y0, Z+1.5)); plate(cv, q, OL, .02+.1*(i % 2), seed=30+i, ol=2.2, streak=1., wear=.8, rough=.8); rivets(cv, (x0+4, 130, Z+.5), (x1-4, 130, Z+.5), 7, 'z', 1.35)
            ink(cv, F((x0+6, 123, Z+.6), (x1-6, 123, Z+.6)), 1.3, a=.7); ink(cv, F((x0+6, 121.6, Z+.6), (x1-6, 121.6, Z+.6)), 1.4, OL['h'], .5)
            cv.save(); cv.clipPath(sp(q), True); [cv.drawPath(sp(cat(F(*[(x0+(x1-x0)*rnd(j, i+3)+dx, y0+dy*(.4+rnd(j, i)), Z+2) for dx, dy in ((-7, -4), (-4, 13), (0, 7), (3, 16), (6, 5), (9, -4))]))), pt('#9a7d50', .42)) for j in range(9)]; cv.restore()
            plate(cv, F((x1-3, 128, Z+1.6), (x1+3, 128, Z+1.6), (x1+3, 98, Z+2), (x1-3, 98, Z+2)), OL, .2, ol=1.4, wear=.4); [bolt(cv, (x1, y, Z+2), 'z', 1.) for y in (124, 113, 102)]
    plate(cv, F((-305, 135, a), (262, 135, a), (262, 135, b), (-305, 135, b)), OL, .5, seed=21, wear=.6); ink(cv, F((-305, 134, b), (262, 134, b)), 3)
    # old qanot: egilgan
    pr = np.array([(262, 135), (285, 134), (305, 129), (322, 119), (332, 104)]); 
    for i in range(4): plate(cv, F((*pr[i], a), (*pr[i+1], a), (*pr[i+1], b), (*pr[i], b)), OL, .5-.28*i, ol=0, seed=24, wear=0, rough=.8)
    ink(cv, F(*[(*q, b) for q in pr]), 3); ink(cv, F(*[(*q, a) for q in pr]), 2.); ink(cv, F((*pr[-1], a), (*pr[-1], b)), 2.6); 
    for z in (a+20, b-20): q = F(*[(q_[0]+.3, q_[1]+1, z) for q_ in pr]); ink(cv, q, 3.4); ink(cv, q+[-1.2, -1.4], 1.5, OL['h'], .7)
    plate(cv, F((332, 105, a+2), (332, 105, b-2), (339, 84, b-4), (339, 84, a+4)), RU, .1, ol=2., rough=1., seed=8); rivets(cv, (333, 102, a+5), (333, 102, b-5), 7, 'x', 1.5)
    if sg > 0:
        plate(cv, cat(F((258, 134, b), (285, 133, b), (305, 128, b), (322, 118, b), (331, 104, b), (318, 108, b), (300, 116, b), (278, 120, b), (258, 121, b)), n=3), OL, -.05, ol=2., wear=.2, seed=26)
        bxs = [(-292, -196, 24), (-188, -98, 21), (-90, 6, 24), (14, 92, 20)]
        for i, (x0, x1, h) in enumerate(bxs):
            bx(cv, x0, x1, 136, 136+h, 119, 172, seed=50+i*3, streak=.7, wear=.9); n_ = 172.4
            ink(cv, F((x0, 136+h-5, n_), (x1, 136+h-5, n_)), 2.2); ink(cv, F((x0, 136+h-6.3, n_), (x1, 136+h-6.3, n_)), 1.4, OL['h'], .7)
            for t in (.22, .78): x = x0+(x1-x0)*t; plate(cv, F((x-3, 136+h-1, n_+1), (x+3, 136+h-1, n_+1), (x+3, 136+h-12, n_+1), (x-3, 136+h-12, n_+1)), ST_, .3, ol=1.4, wear=0); bolt(cv, (x, 136+h-9, n_+1.3), 'z', 1.)
            for t in (.0, .5, 1): x = x0+3+(x1-x0-6)*t; ink(cv, F((x, 136+h-7, n_), (x, 137, n_)), 1.5, a=.75)
            q = cat(F((x0+(x1-x0)*.42, 136+h*.45, n_), (x0+(x1-x0)*.42, 136+h*.28, n_+3), (x0+(x1-x0)*.58, 136+h*.28, n_+3), (x0+(x1-x0)*.58, 136+h*.45, n_)), False); ink(cv, q, 4.6, v=0); ink(cv, q, 2.4, ST_['l'], v=0)
        # po'lat arqon qutilar oldida
        q = cat(F((104, 138, 125), (150, 137, 170), (200, 137, 168), (240, 137, 140), (205, 137, 120), (150, 137, 128), (118, 137, 160)), False, 10); ink(cv, q, 9, v=0); ink(cv, q, 6, ST_['b'], v=0); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        for s_ in np.arange(0, d[-1], 4.2): x, y = np.interp(s_, d, q[:, 0]), np.interp(s_, d, q[:, 1]); cv.drawLine(x-1.8, y+2.4, x+1.8, y-2.4, pt(ST_['h'], .7, 1.2))
# ---------- bashnya
TC = 12.; PRO = [(150, .90), (155, .975), (163, 1.0), (173, .985), (183, .94), (193, .865), (202, .76), (209, .63), (214, .47), (216.5, .30)]
def tr(a, k=1.):
    c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); rx = np.where(c > 0, 138, 124); return np.stack([TC+rx*np.sign(c)*np.abs(c)**.92*k, np.sign(s)*np.abs(s)**.92*122*k], -1)
def tp(a, t):
    """bashnya yuzidagi nuqta: a - burchak (0 oldinga, 90 ko'rinadigan yon), t - profil 0..9"""
    i = min(int(t), 8); f = t-i; y = PRO[i][0]*(1-f)+PRO[i+1][0]*f; k = PRO[i][1]*(1-f)+PRO[i+1][1]*f; q = tr(np.array(float(a)), k); return np.array([q[0], y, q[1]])
def tn(a, t): p = tp(a, t); d1 = tp(a+2, t)-tp(a-2, t); d2 = tp(a, min(t+.3, 9))-tp(a, max(t-.3, 0)); n = np.cross(d1, d2); n /= np.linalg.norm(n)+1e-9; return n if n@(p-np.array([TC, 150, 0])) > 0 else -n
def turret(cv):
    A = np.arange(0, 360, 5); T_ = np.arange(0, 9.01, .5); Gd = np.array([[tp(a, t) for t in T_] for a in A]); G2 = R(Gd.reshape(-1, 3)).reshape(len(A), len(T_), 2) if 0 else np.array([[R(*p) for p in r] for r in Gd]); nr = np.array([[tn(a+2.5, min(t+.25, 8.9)) for t in T_[:-1]] for a in A]); L = np.array([.02, .62, .86]); L /= np.linalg.norm(L)
    sil = UU([Polygon(hull(*[G2[:, j]])) for j in range(len(T_))]+[Polygon(hull(G2[:, j], G2[:, j+1])) for j in range(len(T_)-1)]).buffer(3).buffer(-3); P = sp(np.array(sil.exterior.coords)); x0, y0, x1, y1 = sil.bounds
    def zone(th):
        q = []
        for i in range(len(A)):
            for j in range(len(T_)-1):
                c = Gd[i, j]
                if nr[i, j]@(R.e-c) > -20 and nr[i, j]@L > th: k = (i+1) % len(A); q.append(MultiPoint([G2[i, j], G2[k, j], G2[k, j+1], G2[i, j+1]]).convex_hull.buffer(.6))
        g = UU(q); g = g.buffer(7).buffer(-13).buffer(6) if not g.is_empty else g; return g
    cv.save(); cv.clipPath(P, True); cv.drawPaint(pt(hx(OL['s'], OL['b'], .1))); 
    for th, c, a in ((.12, hx(OL['s'], OL['b'], .55), 1), (.36, OL['b'], 1), (.60, hx(OL['b'], OL['l'], .45), 1), (.80, hx(OL['b'], OL['l'], .95), 1), (.945, OL['h'], .45)):
        g = zone(th); 
        if not g.is_empty: cv.drawPath(pathof(g), pt(c, a, 0, 2.2))
    # quyma zirh g'adir-budurligi
    ANC[:] = R(TC, 185, 100); grain(cv, OL['d'], .34, .055, .06, 5, 3); grain(cv, OL['h'], .22, .07, .07, 12, 3); grain(cv, OL['d'], .40, .22, .22, 6, 2); grain(cv, OL['h'], .22, .26, .26, 15, 2)
    for i in range(150):   # quyma chuqurchalari
        a, t = 360*rnd(i, 31), .6+7.4*rnd(i, 32); p = tp(a, t)
        if tn(a, t)@(R.e-p) > 60: x, y = R(*p); r = 1+1.7*rnd(i, 33); cv.drawCircle(float(x), float(y), r, pt(OL['d'], .55)); cv.drawCircle(float(x+.8), float(y+1), r*.7, pt(OL['h'], .5))
    for i in range(26):   # yomg'ir va zang izlari
        a = 5+130*rnd(i, 41); t = 4+3*rnd(i, 42); q = np.array([R(*tp(a, u)) for u in np.linspace(t, t-2.6-1.6*rnd(i, 43), 7)]); ink(cv, q, 2+3*rnd(i, 44), RST['s'] if i % 3 == 0 else OL['d'], .26)
    cv.restore(); ink(cv, np.array(sil.exterior.coords), 3.4, close=True)
    ink(cv, np.array([R(*tp(a, .9)) for a in range(-40, 140, 4)]), 1.8, a=.7); weld(cv, np.array([R(*tp(a, 8.)) for a in range(-70, 170, 4)]), 3.2)
    return sil
def onT(a, t, h=0): return tp(a, t)+tn(a, t)*h
def tdet(cv):
    for a in (62, 118): p, q, m = onT(a-4, 5.6), onT(a+4, 5.6), onT(a, 5.9, 9); c = cat(np.array([R(*p), R(*(p*.5+m*.5+tn(a, 5.6)*4)), R(*m), R(*(q*.5+m*.5+tn(a, 5.6)*4)), R(*q)]), False); ink(cv, c, 8, v=0); ink(cv, c, 5, OL['l'], v=0); ink(cv, c+[-1, -1], 1.6, OL['h'], v=0)   # ko'tarish halqalari
    # orqa qutilar va snorkel
    for a0, a1, h, sd in ((104, 128, 22, 3), (130, 152, 24, 4)):
        lo = [onT(a, 1.4, 1) for a in np.linspace(a0, a1, 4)]; o = [p+np.array([tn(a, 2)[0], 0, tn(a, 2)[2]])*22 for p, a in zip(lo, np.linspace(a0, a1, 4))]; up = np.array([0, h+8, 0]); plate(cv, np.array([R(*(p+up)) for p in lo]+[R(*(p+up)) for p in o[::-1]]), OL, .5, seed=sd); plate(cv, np.array([R(*(p+up)) for p in o]+[R(*p) for p in o[::-1]]), OL, -.05, seed=sd+4, streak=.8, wear=.9); plate(cv, np.array([R(*(lo[0]+up)), R(*(o[0]+up)), R(*o[0]), R(*lo[0])]), OL, -.4, seed=sd+6); ink(cv, np.array([R(*(p+up-np.array([0, 6, 0]))) for p in o]), 2.); [bolt(cv, o[k]*(1-f)+o[k+1]*f+np.array([0, h-2, 0]), 'z', 1.3) for k in range(3) for f in (.2, .7)]; ink(cv, np.array([R(*(o[1]+np.array([0, 12, 0]))), R(*(o[2]+np.array([0, 12, 0])))]), 4.4); ink(cv, np.array([R(*(o[1]+np.array([0, 12.4, 0]))), R(*(o[2]+np.array([0, 12.4, 0])))]), 2, ST_['l'])
    n = 'z'   # raqam
    q = np.array([R(*onT(a, t, .4)) for a, t in ((101, 4.3), (72, 4.3), (72, 1.7), (101, 1.7))]); M = skia.Matrix(); ok = M.setPolyToPoly([skia.Point(0, 0), skia.Point(260, 0), skia.Point(260, 100), skia.Point(0, 100)], [skia.Point(*map(float, v)) for v in q]); cv.save(); cv.concat(M); text(cv, '127', 130, 92, 122, '#0c0e0a', 900, a=.5); text(cv, '127', 128, 90, 122, '#e4e2d0', 900, a=.92); cv.restore()
    cv.save(); cv.clipPath(sp(q), True); grain(cv, OL['b'], .5, .12, .14, 77, 3); cv.restore()
    # tutun granatasi quvurlari
    for i, a in enumerate((31, 38, 45, 52, 59)):
        n_ = tn(a, 3.2); d = np.array([n_[0], .38, n_[2]]); d /= np.linalg.norm(d); p = onT(a, 3.2+.1*(i % 2), 1); plate(cv, np.array([R(*(onT(a-2.6, 4.2, .5))), R(*onT(a+2.6, 4.2, .5)), R(*onT(a+2.6, 2.5, .5)), R(*onT(a-2.6, 2.5, .5))]), OL, -.2, ol=1.5); r = tub(cv, p, p+d*19, 5, 5, w=1.9, seed=i, cap=False); e = p+d*19; u = np.cross(d, [0, 1, 0]); u /= np.linalg.norm(u); v = np.cross(u, d); th = np.radians(np.arange(0, 360, 12)); rg = lambda k: np.array([R(*(e+u*k*math.cos(x)+v*k*math.sin(x))) for x in th]); plate(cv, rg(5.), OL, .4, ol=1.5, rough=0, wear=0); plate(cv, rg(3.7), RU, -.5, ol=1.2, rough=0, wear=0)
def roof(cv):
    # nishonchi tomoni (uzoq): lyuk va priborlar
    plate(cv, hull(circ((8, 213, -42), 27, 'y'), circ((8, 218, -42), 26, 'y')), OL, -.1); disc(cv, (8, 218, -42), 25.5, 'y', k=.6, w=1.8, seed=6); bx(cv, 52, 78, 206, 224, -56, -32, w=1.9, seed=61); plate(cv, F((78.4, 221, -35), (78.4, 221, -53), (78.4, 211, -53), (78.4, 211, -35)), GLS, .3, ol=1.4, rough=0, wear=0)
    # komandir minorasi
    plate(cv, hull(circ((0, 210, 40), 36, 'y'), circ((0, 220, 40), 33, 'y')), OL, -.05, seed=62, ol=2.4, rough=1.); disc(cv, (0, 220, 40), 32.5, 'y', k=.45, w=1.9, seed=63); [bolt(cv, (33*math.cos(a), 217, 40+33*math.sin(a)), (math.cos(a), 0, math.sin(a)), 1.2) for a in np.radians(np.arange(-20, 150, 14))]
    for a in (0, 38, 76, 114): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); p = np.array([26*c, 220, 40+26*s]); u = np.array([-s, 0, c])*7; w = np.array([c, 0, s])*6; Y = np.array([0, 8, 0]); f = lambda *k: np.array([R(*q) for q in k]); plate(cv, f(p-u+Y-w, p+u+Y-w, p+u+Y+w, p-u+Y+w), OL, .5, ol=1.5, wear=0); plate(cv, f(p-u+Y+w, p+u+Y+w, p+u+w, p-u+w), OL, -.15, ol=1.5, wear=0); plate(cv, f(p-u*.75+Y*.85+w*1.05, p+u*.75+Y*.85+w*1.05, p+u*.75+Y*.3+w*1.05, p-u*.75+Y*.3+w*1.05), GLS, .4, ol=1.2, rough=0, wear=0)
    plate(cv, hull(circ((-8, 221, 40), 22, 'y'), circ((-8, 226, 40), 20, 'y')), OL, 0, ol=2.); disc(cv, (-8, 226, 40), 19.5, 'y', k=.7, w=1.6, seed=64); ink(cv, F((-16, 227, 34), (-16, 231, 36), (-4, 231, 46), (-2, 227, 48)), 3.4)
    # NSVT pulemyoti
    tub(cv, (22, 222, 62), (22, 238, 62), 4, seed=3, w=1.8); bx(cv, -18, 40, 238, 249, 57, 67, ST_, w=1.9, seed=70); bx(cv, -4, 26, 232, 250, 68, 84, OL, w=1.9, seed=71); tub(cv, (40, 244, 62), (128, 247, 62), 2.6, 2.1, ST_, w=1.7); tub(cv, (40, 244, 62), (70, 245, 62), 4., C=ST_, w=1.7); tub(cv, (124, 247, 62), (138, 247.5, 62), 3.6, 4.4, ST_, w=1.7); tub(cv, (-18, 244, 58), (-30, 242, 58), 2, C=ST_, w=1.4); tub(cv, (-18, 244, 66), (-30, 242, 66), 2, C=ST_, w=1.4)
    q = cat(F((-70, 205, -30), (-76, 290, -30), (-88, 370, -34)), False); ink(cv, q, 3.6, v=0); ink(cv, q, 1.2, ST_['l'], v=0)
def gun(cv, x0=132, x1=590, y=180, el=0., rec=0.):
    plate(cv, np.array([R(*onT(a, t, 1)) for a, t in ((-24, 5.4), (24, 5.4), (26, 1.8), (-26, 1.8))]), OL, -.35, ol=2.2, rough=1.4, seed=80); [bolt(cv, onT(a, t, 1.5), tn(a, t), 1.4) for a, t in ((-21, 5.1), (-7, 5.1), (7, 5.1), (21, 5.1), (22, 3.5), (22, 2.1), (-22, 3.5), (-22, 2.1))]
    CV = dict(d='#1b1b12', s='#3b3a27', b='#6a6745', l='#918d63', h='#c4bf92')
    with R.at(Mr('z', el, (105, y, 0))): _gun(cv, y, x1, CV, rec)
def _gun(cv, y, x1, CV, rec):
    tub(cv, (118, y, 0), (152, y, 0), 29, 20, CV, seed=81, rough=1.6, w=2.4, cap=False)
    for i in range(6): e = circ((122+i*6, y, 0), 28-1.5*i, 'x', a0=-40, a1=215); ink(cv, e, 2.4 if i % 2 else 1.4, a=.75)
    ctx = R.at(Mt(-rec)); ctx.__enter__()
    Q = [(150, 160, 17, 17, ST_)]
    for a, b in ((160, 222), (226, 288), (292, 354), (358, 392)): Q += [(a, b, 11.5, 11.3, OL)]+[(x-1.6, x+1.6, 12.6, 12.6, ST_) for x in (a+9, b-9)]+[(b, b+4, 10.2, 10.2, ST_)]
    Q += [(392, 400, 12, 16.5, OL), (400, 458, 16.5, 16.5, OL), (408, 411, 17.6, 17.6, ST_), (446, 449, 17.6, 17.6, ST_), (458, 468, 16.5, 11, OL), (468, 520, 10.9, 10.8, OL), (476, 479, 12, 12, ST_), (510, 513, 12, 12, ST_), (520, 524, 9.8, 9.8, ST_), (524, 574, 10.8, 10.7, OL), (532, 535, 11.9, 11.9, ST_), (563, 566, 11.9, 11.9, ST_)]
    E = []
    for a, b, r0, r1, C in Q:   # halqalar ostidagi quvur bo'laklarga bo'linadi
        cut = sorted(x for (c0, c1, *_) in Q if c1-c0 < 3.5 and a < c0 and c1 < b for x in (c0, c1)); e = [a]+cut+[b]; E += [(e[k], e[k+1], r0+(r1-r0)*(e[k]-a)/(b-a), r0+(r1-r0)*(e[k+1]-a)/(b-a), C) for k in range(0, len(e), 2)] if cut else [(a, b, r0, r1, C)]
    for k, (a, b, r0, r1, C) in enumerate(sorted(E)): tub(cv, (a, y, 0), (b, y, 0), r0, r1, C, seed=82+k, w=2.1, rough=.9)
    tub(cv, (574, y, 0), (x1, y, 0), 9.6, C=ST_, seed=95, w=2.4); disc(cv, (x1+.4, y, 0), 6.4, 'x', dict(d='#020203', s='#050506', b='#0b0c0e', l='#1a1c20', h='#2a2d33'), 0, w=2., rough=0, wear=0); ink(cv, circ((x1+.6, y, 0), 8.2, 'x', a0=60, a1=230), 2, ST_['h'], .9); ctx.__exit__()
def luna(cv):
    p = np.array([140., 184, 40]); bx(cv, 118, 140, 160, 168, 32, 50, w=1.8); tub(cv, p+[-12, 0, 0], p+[14, 0, 0], 17, 19, seed=101, w=2.4, rough=.8); d = circ(p+[14.6, 0, 0], 16.6, 'x'); plate(cv, d, dict(d='#1c0808', s='#3a1210', b='#6a201a', l='#a5463a', h='#f0b8a0'), 0, ol=2, rough=0, wear=0); c = d.mean(0); cv.save(); cv.clipPath(sp(d), True); cv.drawPath(sp([(c[0]-16, c[1]+16), (c[0]-3, c[1]-26), (c[0]+5, c[1]-26), (c[0]-5, c[1]+16)]), pt('#ffd9c4', .5)); cv.restore(); [bolt(cv, p+[14.6, 18*math.sin(a), 18*math.cos(a)], 'x', 1.) for a in np.radians(np.arange(0, 360, 45))]
def body(pitch=0., dy=0., dx=0.): return Mt(dx, dy)@Mr('z', pitch, (0, 60, 0))
def tank34(cv, off=0., dy=None, pitch=0., by=0., el=0., rec=0., offL=None, no=(), mid=None, hide=(), glow=0., dx=0., skirt=1., ga=1.):
    """to'liq tank. no: chizilmaydigan qismlar {'skirt','near','far'}; mid(cv): korpus ichidan chiqqan narsa"""
    B = body(pitch, by, dx)
    if 'far' not in no: run_gear(cv, -168, -110, False, off if offL is None else offL, dy)
    with R.at(B):
        if 'far' not in no: fender(cv, -1)
        hulls(cv)
        if mid: mid(cv)
        g = hull(circ((TC+4, 151.5, 4), 118, 'y')); cv.drawPath(sp(g), pt(OL['d'], .65, 0, 4)); turret(cv); roof(cv); tdet(cv); gun(cv, el=el, rec=rec); luna(cv)
    if 'near' not in no:
        if ga < 1: cv.saveLayerAlpha(None, int(255*ga))
        run_gear(cv, 110, 168, True, off, dy, hide, glow=glow)
        if ga < 1: cv.restore()
    if 'skirt' not in no and 'near' not in no and skirt > .01:
        with R.at(B):
            if skirt < 1: cv.saveLayerAlpha(None, int(255*skirt))
            fender(cv, 1)
            if skirt < 1: cv.restore()
# ---------- dunyo: yer, osmon
_r7 = np.random.default_rng(7); GW = _r7.random((900, 6)); GX = 2700.
def world(off=0., head=0.):
    w = GW[:, :2]*GX; w = (w-np.array([off, 0])+GX/2) % GX-GX/2; a = math.radians(head); c, s_ = math.cos(a), math.sin(a); return np.c_[w[:, 0]*c+w[:, 1]*s_, -w[:, 0]*s_+w[:, 1]*c]
def horizon(): v = R.e-R.w*1e7; q = v-R.e; return float(R.o[1]-R.f*((np.r_[q[0], 0, q[2]])@R.u)/((np.r_[q[0], 0, q[2]])@R.fw))
def ground(cv, off=0., head=0., mud=0., ruts=True, dark=0.):
    hy = horizon(); m = lambda a, b: hx(a, b, mud); BG = 3000; cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-BG, hy, BG, BG)); cv.drawPaint(skia.Paint(Shader=lg((0, hy), (0, hy+1150), [m('#d6bd90', '#b59a72'), m('#bd9a62', '#7d5a38'), m('#a67f49', '#634427'), m('#7c5a32', '#452e1a')], [0, .18, .5, 1]))); ANC[:] = 0, hy; grain(cv, '#5d4224', .24*LW**3, .10, .15, 4, 3); grain(cv, '#ecd4a2', .18*LW**3*(1-mud), .12, .18, 14, 3)
    P = world(off, head); q3 = np.c_[P[:, 0], np.zeros(len(P)), P[:, 1]]; dep = (q3-R.e)@R.fw; o = np.argsort(-dep); M = R.M; R.M = None
    for i in o:
        z = dep[i]
        if z < 260: continue
        x, y = R(*q3[i]); k = R.f/z; r = GW[i]; fl = max(.16, min(.95, (R.e[1])/z*1.1))
        if abs(x) > 1500: continue
        if i < 110:   # dog'
            a = 45+130*r[2]; b = cat([(x+a*k*math.cos(u)*(1+.35*math.sin(3*u+i)), y+a*k*fl*math.sin(u)*(1+.3*math.cos(2*u+i))) for u in np.linspace(0, 6.283, 9)[:-1]], n=4); cv.drawPath(sp(b), pt(m(('#8a6336', '#dcc08a', '#94703f')[i % 3], ('#3f2917', '#8a6a48', '#4c321c')[i % 3]), .30, 0, 5*k))
            if mud > .5 and i % 4 == 0: b = b*[.6, .6]+np.array([x, y])*.4; cv.drawPath(sp(b), pt('#2c1c10', .8)); cv.drawPath(sp(b*[.92, .82]+np.array([x*.08, y*.18-1.5])), pt('#8fa0a0', .4))
    for i in range(70):   # zanjir izi
        if not ruts: break
        x = -240-i*13.7+(off*1. % 13.7)*0
        for z0, z1 in ((-168, -110), (110, 168)): cv.drawPath(sp(F((x-(off % 13.7), .1, z0), (x-(off % 13.7), .1, z1), (x-(off % 13.7)-8, .1, z1), (x-(off % 13.7)-8, .1, z0))), pt(m('#5a3f22', '#28180c'), .55*(1-i/70)))
    for i in o:
        z = dep[i]
        if z < 260 or i < 110: continue
        x, y = R(*q3[i]); k = R.f/z; r = GW[i]
        if abs(x) > 1400: continue
        if i < 640:   # tosh
            a = (2+8*r[2]**4+1.6*r[3])*k; q = cat([(x+a*math.cos(u)*(1+.3*r[2+j % 4]), y-a*.3+a*.62*math.sin(u)*(1+.3*r[5-j % 4])) for j, u in enumerate(np.linspace(0, 6.283, 7)[:-1])], n=4); cv.drawPath(sp(q+[a*.5, a*.3]), pt('#3d2a16', .45)); cv.drawPath(sp(q), pt(m(('#7f6a4a', '#94805f', '#6b583e')[i % 3], '#4f3c28'))); cv.drawPath(sp(q*.55+np.array([x-a*.22, y-a*.5])*.45), pt(m('#cbb48a', '#8a7050'), .6)); ink(cv, q, 1.1*k, '#2a1c0f', .75, close=True)
        elif mud < .5:
            h = (13+17*r[2])*k
            for j in range(7): b = (r[2+j % 4]-.5)*h*1.1*(1 if j % 2 else -1); q = cat([(x+(j-3)*h*.06, y), (x+(j-3)*h*.06+b*.3, y-h*.55*(.6+r[3])), (x+b, y-h*(.6+.5*r[2+j % 3]))], False, 4); ink(cv, q, 2.1*k, '#4a4420', v=.6); ink(cv, q+[-.8, 0], 1.1*k, ('#a39a4d', '#c2b468')[j % 2], v=.6)
    R.M = M
    if dark: cv.drawPaint(pt('#0a0c12', dark))
    cv.restore()
def cast(cv, dx=0., gun_=True):
    v = np.array([.62, 0, -.30]); P = [Polygon(hull(F(*[(x+v[0]*y, 0, z+v[2]*y) for x, y, z in [(-300, 0, 176), (-300, 0, -170), (320, 0, 168), (320, 0, -168), (-300, 150, 176), (330, 100, 176), (330, 100, -176), (130, 215, 60), (130, 215, -90), (-60, 215, -110)]])))]
    if gun_: P.append(Polygon(hull(F((240-dx, 0, -60), (700-dx, 0, -54), (700-dx, 0, -42), (240-dx, 0, -44)))))
    cv.drawPath(pathof(UU(P).buffer(4)), pt('#2b1c12', .62, 0, 2.5)); cv.drawPath(sp(hull(F((-240, 0, 172), (225, 0, 172), (225, 0, -172), (-240, 0, -172)))), pt('#150d08', .7, 0, 5))
PANW, PANH = 3400, 1300; _PAN = {}
def _pan():
    s = skia.Surface(PANW, PANH); cv = s.getCanvas(); hy = PANH; cv.drawPaint(skia.Paint(Shader=lg((0, 0), (0, hy), ['#2a6796', '#5d9cbd', '#a9cbcb', '#ecdfb9'], [0, .45, .75, 1])))
    def cloud(x, y, w, sd):
        q = [(x+w*(j/11-.5), y-w*.05-w*.13*rnd(j, sd)*math.sin(j/11*3.14), w*(.05+.075*rnd(j, sd+1))*(.5+math.sin(j/11*3.14))) for j in range(12)]; cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-99, 0, PANW+99, y+w*.035)); 
        for c, d, k in (('#8fb4c6', 0, 1.), ('#cadcdd', .10, .92), ('#f3f0e2', .22, .72)): cv.drawPath(pathof(UU([skPoint(a-r*d, b-r*d*1.1).buffer(r*k, 20) for a, b, r in q]).buffer(3)), pt(c))
        cv.restore()
    for i in range(13): cloud(PANW*(i+.5)/13+60*rnd(i, 3), 330+520*rnd(i, 80), 260+330*rnd(i, 81), 90+i)
    def rng(base, amp, sd, n, cs, snow, hz):
        X = np.linspace(-20, PANW+20, 700); Y = sum(amp*(.62, .2, .1, .05, .025)[o]*np.abs(np.interp(X*(n*(1, 2.3, 5.1, 11, 23)[o])/W, np.arange(400), [rnd(k, sd+o) for k in range(400)])*2-1) for o in range(5)); Y = base-amp*.92+Y; P = sp(np.vstack([np.c_[X, Y], [(PANW+20, hy+9), (-20, hy+9)]])); cv.save(); cv.clipPath(P, True); cv.drawPaint(skia.Paint(Shader=lg((0, base-amp), (0, hy), cs)))
        for k in range(2, 698):
            if Y[k] < Y[k-1] and Y[k] <= Y[k+1]:
                d = min(200, (base-Y[k])*.95); q = [(X[k], Y[k]), (X[k]+d*.20, Y[k]+d*.35), (X[k]+d*.10, Y[k]+d*.6), (X[k]+d*.5, Y[k]+d), (X[k]+d*1.1, Y[k]+d), (X[k]+d*.55, Y[k]+d*.35)]; cv.drawPath(sp(q), pt('#24405a', .32*hz))
                if snow: cv.drawPath(sp([(X[k], Y[k]-3), (X[k]-d*.42, Y[k]+d*.36), (X[k]-d*.24, Y[k]+d*.30), (X[k]-d*.2, Y[k]+d*.46), (X[k]-d*.06, Y[k]+d*.30), (X[k]+d*.02, Y[k]+d*.5), (X[k]+d*.09, Y[k]+d*.28), (X[k]+d*.25, Y[k]+d*.34)]), pt('#fbfaf0', .95)); cv.drawPath(sp([(X[k], Y[k]-3), (X[k]+d*.02, Y[k]+d*.5), (X[k]+d*.09, Y[k]+d*.28), (X[k]+d*.25, Y[k]+d*.34)]), pt('#9fb9cc', .8))
        ANC[:] = 0, 0; grain(cv, '#1d3548', .22*hz, .03, .05, sd, 3); cv.restore(); ink(cv, np.c_[X, Y], 2.6*hz, '#1c2c3a', .8*hz)
    rng(hy-20, 300, 5, 5, ['#86a4b8', '#b9c4bd'], True, .75); rng(hy+2, 95, 23, 7, ['#8c8a72', '#c0a878'], False, .9); return s.makeImageSnapshot()
def sky(cv, shift=0., blur=False):
    if not _PAN: a = _pan(); b = skia.Surface(PANW, PANH); b.getCanvas().drawImage(a, 0, 0, LINS, skia.Paint(ImageFilter=skia.ImageFilters.Blur(4, 4, skia.TileMode.kClamp))); _PAN.update(a=a, b=b.makeImageSnapshot())
    hy = horizon(); cv.drawRect(skia.Rect.MakeLTRB(-3000, -4000, 3000, hy), pt('#2a6796'))
    if hy > -1500: cv.drawImageRect(_PAN['b' if blur else 'a'], skia.Rect.MakeXYWH(-PANW/2+shift, hy-PANH+2, PANW, PANH), LINS, None)
def cam(cv, th=61, eye=265, z=1., tgt=(20, 95, 0), roll=0., ax=540, ay=830, D=1350):
    """kamera: tank atrofida th burchak, eye balandlik, tgt nuqtaga z marta yaqinlashadi"""
    global LW
    M = R.M; R.__init__(th=th, D=D, eye=eye, f=1.36, ox=0, oy=0, tgt=(20, 95, 0)); R.M = None; q = R(*tgt); cv.translate(ax, ay); cv.rotate(roll); cv.scale(z, z); cv.translate(-float(q[0]), -float(q[1])); LW = max(1., z)**-.38
def scene(cv, th, z, off=0., head=0., mud=0., blur=None, dark=0.): sky(cv, (45-th+head)*16, z > 1.7 if blur is None else blur); ground(cv, off, head, mud, dark=dark)
if __name__ == '__main__':
    s = skia.Surface(W, H); c = s.getCanvas(); t = time.time(); cam(c, 61, 265, 1., (120, 95, 0), ay=1090); scene(c, 61, 1); cast(c); tank34(c); print(time.time()-t); a = s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]; cv2.imwrite(sys.argv[1], post(a, 0), [1, 95])
