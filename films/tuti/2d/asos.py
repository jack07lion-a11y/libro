"""Umumiy asboblar: metr -> sm, yaqin tekislikdan qirqish, yorug'lik, guash dog'lari."""
from tana import *
import tana
def M(p): return V(p[0]*100, p[2]*100, -p[1]*100)             # eski kadr koordinatasi (metr, z tepa) -> sahna
def cam_from(c, roll=0):
    pos, tgt, lens = c[:3]; k = Cam(M(pos), M(tgt), 30, roll); k.f = 1920*lens/36; return k
def clipnear(P, d=6.):
    """3D ko'pburchakni kamera oldi tekisligidan qirqadi"""
    P = np.asarray(P, float); z = -G.cam.v(P)[:, 2]; o = []; n = len(P)
    for i in range(n):
        a, b, za, zb = P[i], P[(i+1) % n], z[i], z[(i+1) % n]
        if za >= d: o.append(a)
        if (za >= d) != (zb >= d): o.append(a+(b-a)*(d-za)/(zb-za))
    return np.array(o)
def face(P): q = clipnear(P); return poly(np.clip(P2(q), -20000, 20000)) if len(q) > 2 else None
def flat(cv, P, col, a=1., mode=None, shader=None):
    p = face(P)
    if p is not None: cv.drawPath(p, paint(col, a, mode=mode) if shader is None else shader)
    return p
def seg(cv, P, w, col=INK, a=1., taper=False, st=False):
    """3D chiziq, qalinligi sm da"""
    P = np.asarray(P, float); z = -G.cam.v(P)[:, 2]
    if len(P) == 2 and (z < 6).any():
        if (z < 6).all(): return
        i = int(z[0] >= 6); a_, b_ = P[1-i], P[i]; P = np.array([a_+(b_-a_)*(6-z[1-i])/(z[i]-z[1-i]), b_])
    elif (z < 6).any(): return
    k = float(np.mean(G.cam.k(P))); q = P2(P)
    if q[:, 0].max() < -300 or q[:, 0].min() > 2220 or q[:, 1].max() < -300 or q[:, 1].min() > 1380: return
    pw = max(1., w*k)
    if taper: stroke(cv, q, pw/LW[0], col, True, a)
    else: cv.drawPath(poly(cr(q) if len(q) > 2 and not st else q, False), paint(col, a, w=pw))
def grad(p0, p1, cols, pos=None): return skia.GradientShader.MakeLinear([skia.Point(*map(float, p0)), skia.Point(*map(float, p1))], [skia.Color(*[int(v) for v in c[:3]], int(255*(c[3] if len(c) > 3 else 1))) for c in cols], pos)
def shp(sh, a=1., mode=None):
    p = skia.Paint(AntiAlias=True, Shader=sh); p.setAlphaf(a)
    if mode: p.setBlendMode(mode)
    return p
def rad(c, r, col, a): return skia.GradientShader.MakeRadial(skia.Point(float(c[0]), float(c[1])), float(r), [C(col, a), C(col, a*.4), C(col, 0)], [0, .4, 1])
def mix(a, b, u): return tuple(x+(y-x)*u for x, y in zip(a, b))
def dk(c, u=.7): return tuple(x*u for x in c)
def lt(c, u=.25): return mix(c, (255, 246, 214), u)
def hatch(cv, path, col=INK, a=.16, gap=9, ang=52, w=1.4, seed=0):
    """soya joyida qo'lda tortilgan shtrix"""
    b = path.getBounds(); r = np.random.default_rng(seed); cv.save(); cv.clipPath(path, skia.ClipOp.kIntersect, True); L = b.width()+b.height(); t = math.radians(ang); d = np.array([math.cos(t), -math.sin(t)]); n = np.array([-d[1], d[0]]); c = np.array([b.centerX(), b.centerY()])
    for i in np.arange(-L/2, L/2, gap):
        m = c+n*(i+r.normal()*gap*.2); l = L*.5; cv.drawPath(poly([m-d*l, m+d*l], False), paint(col, a*r.uniform(.6, 1.2), w=w*r.uniform(.7, 1.2)))
    cv.restore()
def glow(cv, c, r, col, a, mode=SCR): cv.drawRect(skia.Rect(0, 0, 1920, 1080), shp(rad(c, r, col, a), 1, mode))
class It:
    """chuqurligi bor chizma buyrug'i"""
    def __init__(s, d, f): s.d, s.f = d, f
