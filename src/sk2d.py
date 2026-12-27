"""sk2d: ink2d uslubining harakatli varianti. Art chizganini skia.Picture ga yozadi: istalgan yaqinlikda tiniq, qismlar alohida qimirlaydi."""
import math, numpy as np, skia
from ink2d import *

def col(c, a=1.0):
    c = c.lstrip('#'); c = c if len(c) == 6 else ''.join(x*2 for x in c); return skia.Color(int(c[:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(255*max(0, min(1, a))))
def pathof(g):
    P = skia.Path(); P.setFillType(skia.PathFillType.kEvenOdd)
    for p in polys(g):
        for r in [p.exterior, *p.interiors]: P.addPoly([skia.Point(float(x), float(y)) for x, y in list(r.coords)[:-1]], True)
    return P
def pt(c, a=1.0, w=0, blur=0, mode=None):
    p = skia.Paint(AntiAlias=True, Color=col(c, a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if mode: p.setBlendMode(mode)
    return p
BIG = skia.Rect.MakeLTRB(-6000, -6000, 6000, 6000)

class SkArt(Art):
    """Art bilan bir xil buyruqlar, lekin to'g'ridan-to'g'ri skia kanvasga (yoki alohida qismlarga) chizadi."""
    def __init__(s, seed=1, u=1.0, cv=None):
        super().__init__(seed, u); s.parts = {}; s.stack = []; s.cv = cv
        if cv is None: s.rec = skia.PictureRecorder(); s.cv = s.rec.beginRecording(BIG)
    def raw(s, t):
        n = re.search(r'id="([^"]+)"', t); s.stack.append((n.group(1), s.cv)); r = skia.PictureRecorder(); s.rc2 = r; s.cv = r.beginRecording(BIG)
    def fill(s, g, c, op=1, extra=''):
        if not g.is_empty: s.cv.drawPath(pathof(g), pt(c, op))
    def _runs(s, p, w, c, op=1, extra=''):
        q = np.maximum(np.round(w/(s.u*.11)).astype(int), 1); n = len(p); i = 0; D = {}
        while i < n-1:
            j = i+1
            while j < n-1 and q[j] == q[i]: j += 1
            P = D.setdefault(int(q[i]), skia.Path()); P.moveTo(float(p[i][0]), float(p[i][1]))
            for x, y in p[i+1:j+1]: P.lineTo(float(x), float(y))
            i = j
        for k, P in D.items(): s.cv.drawPath(P, pt(c, op, k*s.u*.11))
    def ink(s, g, w=1.3, c='#141823', light=(-.25, -.97)):
        if not g.is_empty: super().ink(g.simplify(.02*s.u), w, c, light)
    def stroke(s, d, w=1, c='#141823', a=.0, b=.0, wob=0, op=1, mid=.5, extra=''):
        q = resample(pts(d) if isinstance(d, str) else d, 1.2*s.u); n = len(q); t = np.linspace(0, 1, n)
        e = np.where(t < mid, a+(1-a)*np.sin(np.clip(t/mid, 0, 1)*math.pi/2), b+(1-b)*np.sin(np.clip((1-t)/(1-mid), 0, 1)*math.pi/2))
        if wob: q = q+np.c_[noise1(n, s.rng, 18), noise1(n, s.rng, 18)]*wob
        h = np.maximum(w*s.u*e*(1+.12*noise1(n, s.rng, 14)), .05*s.u)/2; d_ = np.gradient(q, axis=0); nr = np.c_[-d_[:, 1], d_[:, 0]]; nr /= np.hypot(*nr.T)[:, None]+1e-9
        o = np.r_[q+nr*h[:, None], (q-nr*h[:, None])[::-1]]; P = skia.Path(); P.addPoly([skia.Point(float(x), float(y)) for x, y in o], True); s.cv.drawPath(P, pt(c, op))
    def clip(s, g): s.stack.append(None); s.cv.save(); s.cv.clipPath(pathof(g), True)
    def end(s):
        e = s.stack.pop()
        if e is None: s.cv.restore()
        else: s.parts[e[0]] = s.rc2.finishRecordingAsPicture(); s.cv = e[1]
    def picture(s): return s.rec.finishRecordingAsPicture()

def rec(seed=1, u=1.0):
    """@rec(seed,u) def f(A): ...  ->  skia.Picture"""
    def w(f):
        A = SkArt(seed, u); f(A); return A.picture()
    return w

# ---- vaqt
def cl(x, a=0., b=1.): return a if x < a else b if x > b else x
def smooth(x): x = cl(x); return x*x*x*(x*(6*x-15)+10)
def eout(x): return 1-(1-cl(x))**3
def ein(x): return cl(x)**3
def back(x, k=1.7): x = cl(x)-1; return 1+x*x*((k+1)*x+k)
def lin(x): return cl(x)
def bounce(x): x = cl(x); return 1-abs(math.cos(x*math.pi*2.5))*(1-x)**2
def K(t, ks):
    """[(t, qiymat, tezlanish)] - tezlanish shu nuqtaga KELISH uchun"""
    if t <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if t < b[0]:
            f = (b[2] if len(b) > 2 else smooth)((t-a[0])/(b[0]-a[0])); va, vb = a[1], b[1]
            return tuple(p+(q-p)*f for p, q in zip(va, vb)) if isinstance(va, tuple) else va+(vb-va)*f
    return ks[-1][1]
def pulse(t, t0, d=.35): return math.exp(-max(0, t-t0)/d) if t >= t0 else 0.
def wn(t, s=0): return math.sin(t*1.7+s*2.1)*.5+math.sin(t*2.9+s*5.3)*.3+math.sin(t*4.7+s)*.2
