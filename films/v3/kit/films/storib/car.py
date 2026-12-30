"""sedan: yon profil + eni (tank kabi tekis yuzlar), aniq tush chiziqlar"""
from toon import *
from parts import BLK, CR, ST_, RST, bolt2
from shapely.geometry import Polygon, box as sbox_
PNT = dict(d='#150206', s='#54070f', b='#a80f1d', l='#de2f31', h='#ffd9d2')
GL = ['#b4e2f0', '#3a6076', '#10222e']
WX, WY, WR = (-148, 152), 40, 40
W0 = 86
BELT = [(-240, 58), (-238, 94), (-224, 108), (-175, 114), (-112, 116), (86, 108), (160, 98), (212, 88), (236, 76), (244, 58), (244, 34), (232, 22)]
TOP = [(-150, 112), (-108, 140), (-70, 156), (-20, 160), (22, 155), (48, 140), (92, 108)]
def _w(x): return W0*(1-.16*max(0, (abs(x)-160)/85)**2)
def _side(sgn):
    p = list(cat(BELT, False, 6))+[(196, 22)]
    for wx in (WX[1], WX[0]):
        p += [(wx+50*math.cos(a), WY+50*math.sin(a)*1.02) for a in np.linspace(-.35, math.pi+.35, 26)]
    p += [(-214, 26), (-236, 34)]
    return [(x, y, sgn*_w(x)) for x, y in p]
def _strip(cv, F, prof, wfun, C, seed=2):
    """profil bo'ylab chapdan o'ngga tortilgan ust yuz"""
    q = np.asarray(cat(prof, False, 6)); order = []
    for i in range(len(q)-1):
        (x0, y0), (x1, y1) = q[i], q[i+1]; n = np.array([-(y1-y0), x1-x0, 0.]); n /= np.linalg.norm(n)+1e-9
        n = n if (n[1] > 0 or (abs(n[1]) < .5 and n[0]*(x0) > 0)) else -n
        zs = np.linspace(-1, 1, 9)
        for a, b in zip(zs, zs[1:]):
            m = (a+b)/2; nn = n+np.array([0, 0, .55*m**5]); nn /= np.linalg.norm(nn)
            p3 = [(x0, y0+3*(1-a*a), a*wfun(x0)), (x1, y1+3*(1-a*a), a*wfun(x1)), (x1, y1+3*(1-b*b), b*wfun(x1)), (x0, y0+3*(1-b*b), b*wfun(x0))]
            order.append((F.z(p3), F(p3), nn, np.mean(p3, axis=0)))
    for z, s, nn, c in sorted(order, key=lambda o: -o[0]):
        e = F.eye-c; e /= np.linalg.norm(e)
        if nn@e < -.05: continue
        h = LIGHT+e; h /= np.linalg.norm(h); v = .2+.62*max(0, nn@LIGHT)+.5*max(0, nn@h)**16
        k = tone(C, min(1, v)); P = sp(s); cv.drawPath(P, pt(k)); cv.drawPath(P, pt(k, 1, 1.4))
class _F:
    def __init__(s, M): s.M = M; s.eye = R.e
    def w(s, p): p = np.asarray(p, float).reshape(-1, 3); return p@s.M[:3, :3].T+s.M[:3, 3]
    def __call__(s, p): return np.atleast_2d(R(*s.w(p)))
    def z(s, p): return float(((s.w(p)-R.e)@R.fw).mean())
def wheel3(cv, x, y, z, side=1, spin=.3, k=1.):
    seg(cv, (x, y, z-15), (x, y, z+15), WR*k, BLK)
    f = z+15*side
    ring = lambda r, o=0, n=44: R(*[(x+r*k*math.cos(a), y+r*k*math.sin(a), f+o*side) for a in np.linspace(0, 6.283, n)])
    cv.drawPath(sp(ring(WR)), pt('#121316')); ink(cv, ring(WR), 3, close=True); ink(cv, ring(34), 1.6, '#4d535a', .9, close=True); plate(cv, ring(29), ST_, .45, ol=2.6, rough=0, wear=0); cv.drawPath(sp(ring(24)), pt('#15171b'))
    q = ring(19); plate(cv, q, ST_, -.35, ol=1.6, rough=0, wear=0)
    for i in range(5):
        a = spin+i*6.283/5
        for d in (-.17, .17):
            s = R(*[(x+r*k*math.cos(a+b), y+r*k*math.sin(a+b), f+2*side) for r, b in ((6, d*1.2-.1), (25, d-.055), (25, d+.055), (6, d*1.2+.1))]); plate(cv, s, CR, .35 if math.sin(a) > 0 else 0, ol=1.5, rough=0, wear=0)
    plate(cv, ring(8, 3), ST_, .3, ol=2.2, rough=0, wear=0)
def hubb(cv, x, y, z):
    ring = lambda r, o: R(*[(x+r*math.cos(a), y+r*math.sin(a), z+o) for a in np.linspace(0, 6.283, 40)])
    plate(cv, ring(30, -4), ST_, -.05, ol=2.6, wear=.6, rough=.5); ink(cv, ring(24, -3), 1.4, '#2a2e33', close=True); plate(cv, ring(13, 2), BLK, .3, ol=2.4)
    q = R(*[(x+r*math.cos(a), y+r*math.sin(a), z+4) for r, a in ((33, .25), (36, .8), (33, 1.35), (20, 1.25), (20, .4))]); plate(cv, q, dict(d='#3a2206', s='#8a5510', b='#d8921e', l='#f4b944', h='#ffe7a0'), .2, ol=2.4)
    for i in range(5): p = R(x+8*math.cos(i*1.257), y+8*math.sin(i*1.257), z+8); bolt2(cv, *p, 7)
def car3(cv, M, near_rear=True, spin=.3):
    F = _F(M); cam = np.linalg.inv(M)@np.r_[R.e, 1]; near = 1 if cam[2] > 0 else -1; fwd = cam[0] > 0
    def arch(sg):
        for wx in WX:
            p = F([(wx+52*math.cos(a), WY+52*math.sin(a), sg*(_w(wx)-6)) for a in np.linspace(-.3, 3.44, 30)]); cv.drawPath(sp(p), pt('#07080a'))
    def wheels(sg):
        with R.at(M):
            for wx in WX:
                if wx == WX[0] and not near_rear and sg == near: hubb(cv, wx, WY, sg*(_w(wx)-6))
                else: wheel3(cv, wx, WY, sg*(_w(wx)-17), sg, spin)
    arch(-near); wheels(-near)
    # tag va ichki qora hajm
    P = F([(x, y, -near*_w(x)) for x, y in BELT]); cv.drawPath(sp(P), pt(PNT['d']))
    _strip(cv, F, [(x, y) for x, y in BELT if (x > 80 if fwd else x < -80)] , _w, PNT)
    _strip(cv, F, [(-240, 100), (-224, 108), (-175, 114), (-112, 116)], _w, PNT)
    # old/orqa yuz
    arch(near)
    s = F(_side(near)); plate(cv, s, PNT, -.02, g=((0, float(s[:, 1].min())), (0, float(s[:, 1].max()))), ol=4.2, rough=.06, wear=0)
    Fs = lambda pts_, o=1.012: F([(x, y, near*_w(x)*o) for x, y in pts_])
    def fill(pts_, c, a=1.): p = Fs(pts_); cv.drawPath(sp(p), pt(c, a))
    fill([(-232, 96), (-170, 106), (-60, 108), (80, 100), (180, 90), (232, 72), (170, 84), (60, 92), (-90, 98), (-214, 90)], '#ff6b62', .85)
    fill([(-226, 66), (-204, 66), (-200, 46), (-224, 40)], PNT['d'], .55); fill([(-96, 52), (96, 52), (104, 22), (-96, 22)], '#3a040a', .75)
    ink(cv, Fs(cat([(-232, 82), (-80, 80), (90, 76), (238, 62)], False, 8)), 3, '#ff9c93', .9)
    for x0, x1 in ((-108, -8), (-8, 92)): ink(cv, Fs([(x0, 112), (x0-4, 30), (x1-4, 28), (x1, 108)]), 2.6, '#1a0205')
    for x in (-86, 10): ink(cv, Fs([(x, 90), (x+26, 90)]), 9); ink(cv, Fs([(x, 90), (x+26, 90)]), 4.5, '#eef4f8')
    fill([(-232, 22+66), (-206, 92), (-202, 74), (-236, 72)], '#ff2a1a'); ink(cv, Fs([(-232, 88), (-206, 92), (-202, 74), (-236, 72), (-232, 88)]), 3)
    fill([(200, 84), (232, 74), (236, 62), (206, 68)], '#eef8ff'); ink(cv, Fs([(200, 84), (232, 74), (236, 62), (206, 68), (200, 84)]), 3)
    wheels(near)
    for wx in WX: ink(cv, Fs([(wx+51*math.cos(a), WY+51*math.sin(a)) for a in np.linspace(-.25, 3.4, 30)], 1.02), 6.5, '#12060a')
    # kabina
    wt = lambda x, y: 82-(y-108)*.42
    def cabface(x, front):
        pass
    _strip(cv, F, TOP, lambda x: float(np.interp(x, [-150, -70, 22, 92], [80, 60, 60, 78])), PNT)
    zc = lambda x, y: near*(84-(y-108)*.46)
    side = [(x, y, zc(x, y)) for x, y in cat(TOP, False, 8)]+[(x, y, zc(x, y)) for x, y in ((60, 106), (-120, 112))]
    plate(cv, F(side), PNT, .12, ol=3.8, rough=.06, wear=0)
    def glass(pts3, ol=4):
        q = F(pts3); cv.drawPath(sp(q), skia.Paint(AntiAlias=True, Shader=lg(q.min(0), q.max(0), GL))); ink(cv, q, ol, '#0b0d10', close=True)
        d = q.max(0)-q.min(0); cv.save(); cv.clipPath(sp(q), True)
        for off, w in ((.22, 13), (.36, 5)): cv.drawLine(float(q[:, 0].min()+d[0]*off), float(q[:, 1].max()), float(q[:, 0].min()+d[0]*(off+.28)), float(q[:, 1].min()), pt('#e8fbff', .35, w))
        cv.restore()
    Z = lambda p: [(x, y, zc(x, y)*1.015) for x, y in p]
    glass(Z([(-128, 115), (-100, 138), (-66, 149), (-56, 149), (-56, 113)])); glass(Z([(-46, 113), (-46, 150), (-18, 153), (18, 149), (40, 138), (72, 110)]))
    if fwd:
        glass([(92, 109, 75), (50, 138, 62), (30, 150, 55), (30, 150, -55), (50, 138, -62), (92, 109, -75)])
        for a, b in (((76, 116, 46), (66, 126, -6)), ((80, 114, 4), (70, 124, -48))): q = F([a, b]); ink(cv, q, 3.4)
    else: glass([(-146, 115, 70), (-112, 139, 60), (-84, 150, 52), (-84, 150, -52), (-112, 139, -60), (-146, 115, -70)])
    q = F([(72, 108, near*86), (88, 108, near*104), (80, 122, near*104), (66, 119, near*88)]); plate(cv, q, PNT, .35, ol=3.2, rough=0, wear=0)
    if fwd:   # old yuz: panjara, faralar
        X = lambda y: float(np.interp(y, [22, 34, 58, 76, 88], [234, 244.5, 244.5, 236.5, 213]))
        N = lambda pts_: F([(X(y)+1.5, y, z) for y, z in pts_])
        face = [(22, 74), (34, 72), (58, 72), (76, 72), (76, -72), (58, -72), (34, -72), (22, -74)]; plate(cv, N(face), PNT, -.18, ol=4, rough=0, wear=0)
        gr = [(72, 36), (72, -36), (52, -28), (52, 28)]; q = N(gr); cv.drawPath(sp(q), pt('#0e1014')); ink(cv, q, 5, '#d3dbe2', close=True)
        for i in range(1, 5): ink(cv, N([(52+i*4, 30+i*1.3), (52+i*4, -30-i*1.3)]), 2.6, '#aab4bd')
        for sg in (1, -1):
            q = N([(73, sg*68), (72, sg*42), (60, sg*40), (62, sg*66)]); cv.drawPath(sp(q), pt('#f2faff')); ink(cv, q, 3.4, close=True); c = q.mean(0); cv.drawCircle(*map(float, c), 7, pt('#ffcf3a')); halo(cv, float(c[0]), float(c[1]), 40, '#fff6c0', .5)
        q = N([(44, 58), (44, -58), (30, -46), (30, 46)]); cv.drawPath(sp(q), pt('#0c0d10')); ink(cv, q, 3, close=True)
def halo(cv, x, y, r, c, a=1.): cv.drawCircle(x, y, r, skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(c, a), col(c, a*.45), col(c, 0)], [0, .4, 1])))
