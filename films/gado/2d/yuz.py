"""Gado, Malika, odamlar va it. Yuz: qosh, qovoq, ko'z, og'iz, yosh alohida boshqariladi. HIS = tayyor holatlar."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../tuti/2d')
from olam import *
import tana, savdo, contextlib
from savdo import Merchant
from tana import WH2, Dog
# bi/bo ichki-tashqi qosh ko'tarilishi, bb egilish, lu/ll qovoq, sad tashqi burchak, c lab burchagi, o ochilish, t tish, w kenglik, q qiyshiq, ps qorachiq, br qizarish
import asos, olam
def face(P):
    """3D ko'pburchak -> 2D, ekran atrofidagi katta quti bo'yicha to'g'ri qirqilgan (buzilmaydi)"""
    q = clipnear(P)
    if len(q) < 3: return None
    q = P2(q)
    for ax, lim, sg in ((0, -5000, 1), (0, 7000, -1), (1, -5000, 1), (1, 6000, -1)):
        o = []
        for i in range(len(q)):
            a, b = q[i], q[(i+1) % len(q)]; da, db = (a[ax]-lim)*sg, (b[ax]-lim)*sg
            if da >= 0: o.append(a)
            if (da >= 0) != (db >= 0): o.append(a+(b-a)*da/(da-db))
        q = o
        if len(q) < 3: return None
    return poly(np.array(q))
asos.face = face; olam.face = face
_bnd = savdo.bnd
savdo.bnd = lambda cv, P, w, col, a=1.: _bnd(cv, P, w, col, a) if len(P) > 1 else None      # kamera yaqin bo'lsa zar chiziq ko'rinmasligi mumkin
N0 = dict(bi=1, bo=2, bb=4, lu=.20, ll=.10, sad=0, es=1, ps=1, c=0, o=0, t=0, w=1, q=0, br=.15, tear=0, wet=0, fr=0, sq=0, up=0)
HIS = dict(
 oddiy=dict(), charchoq=dict(bi=5, bo=-3, lu=.46, ll=.18, sad=.5, c=-.35), och=dict(bi=8, bo=-1, lu=.24, c=-.2, o=.12, w=.8, es=1.06),
 hidlash=dict(bi=9, bo=2, bb=6, lu=1, ll=.1, c=.35, br=.4), mehr=dict(bi=7, bo=1, bb=6, lu=.32, ll=.26, sad=.3, c=.6, br=.4),
 zerikish=dict(bi=0, bo=0, bb=3, lu=.52, c=-.35), qiziqish=dict(bi=5, bo=6, bb=6, lu=.10, c=.12, br=.3),
 hayrat=dict(bi=12, bo=10, bb=7, lu=0, ll=0, es=1.2, ps=1.25, o=.42, w=.62, br=.35), oshiq=dict(bi=12, bo=4, bb=8, lu=.16, ll=.16, sad=.35, es=1.12, ps=1.35, c=.75, br=1., wet=.8),
 quvonch=dict(bi=9, bo=8, bb=8, lu=.12, ll=.34, es=1.06, ps=1.2, c=1.15, o=.62, t=1, w=1.25, br=.9), kulgu=dict(bi=7, bo=8, bb=8, lu=.30, ll=.42, c=1.1, o=.42, t=1, w=1.15, br=.8),
 qahqaha=dict(bi=10, bo=8, bb=9, lu=.92, ll=.3, c=1.15, o=.85, t=1, w=1.2, br=.9), xayol=dict(bi=11, bo=4, bb=8, lu=.44, ll=.18, sad=.4, ps=1.35, c=.8, br=.9, wet=.4),
 ayyor=dict(bi=-1, bo=9, bb=7, lu=.34, ll=.32, c=.85, q=.6, br=.8), umid=dict(bi=13, bo=3, bb=6, lu=.06, es=1.1, ps=1.15, c=.2, o=.12, w=.8, wet=.9, br=.4),
 rashk=dict(bi=-7, bo=5, bb=2, lu=.30, ll=.34, c=-.75, w=.85, fr=1, ps=.85), jirkanish=dict(bi=5, bo=-5, lu=.40, ll=.30, sad=.6, c=-.9, fr=.5, up=.4),
 yigkulgi=dict(bi=15, bo=-3, bb=4, lu=.26, ll=.34, sad=.7, c=1., o=.42, t=1, w=1.2, tear=2, wet=1, br=.7, fr=.5), ogriq=dict(bi=13, bo=-4, bb=3, lu=.30, ll=.22, sad=.8, c=-.5, w=.85, wet=.8, fr=.6),
 soxta=dict(bi=13, bo=-3, bb=3, lu=.26, ll=.24, sad=.8, c=.7, w=1.1, wet=.8, fr=.4), muz=dict(bi=9, bo=-3, lu=.74, sad=.6, c=-.3, o=.14, w=.75, br=0),
 gazab=dict(bi=-10, bo=7, bb=1, lu=.10, ll=.26, es=1.12, ps=.62, c=-.7, o=1.1, t=2, w=1.15, fr=1, up=.8, br=.6, tear=1), iltijo=dict(bi=16, bo=-3, bb=4, lu=.04, ll=.10, sad=.6, es=1.15, c=-.7, o=.7, t=1, w=.95, tear=2, wet=1, fr=.7),
 yigi=dict(bi=16, bo=-6, bb=2, lu=.86, ll=.36, sad=.9, c=-1.05, o=.5, t=1, w=1.15, tear=3, fr=.8, br=.5, up=.4), ikkilanish=dict(bi=12, bo=0, lu=.12, sad=.4, c=-.1, o=.18, w=.7, wet=.9, q=.4),
 vahima=dict(bi=13, bo=8, bb=4, lu=0, es=1.24, ps=.6, c=-.6, o=.45, t=1, w=.9, fr=.6), bosh=dict(bi=3, bo=-2, bb=2, lu=.42, ll=.12, sad=.4, c=-.2, br=0),
 motam=dict(bi=12, bo=-5, bb=2, lu=.52, ll=.2, sad=.9, c=-.55, wet=.6, br=0, fr=.3), savol=dict(bi=14, bo=1, bb=5, lu=.10, ll=.12, sad=.5, es=1.1, ps=1.1, c=.05, o=.22, w=.72, wet=1, br=.2),
 sinish=dict(bi=9, bo=-1, bb=3, lu=.24, ll=.10, sad=.5, es=1.04, ps=.8, c=0, wet=1, br=0), jilmayish=dict(bi=15, bo=-4, bb=4, lu=.36, ll=.26, sad=.9, c=.55, tear=1, wet=1, br=.1, fr=.3),
 eslash=dict(bi=6, bo=3, bb=3, lu=.18, c=-.25, o=.1, w=.7, q=-.3), rahm=dict(bi=13, bo=0, bb=5, lu=.30, sad=.6, c=-.45, wet=.7, br=.2), sovuq=dict(bi=-4, bo=2, bb=1, lu=.46, ll=.16, c=-.45, br=0), qorquv=dict(bi=12, bo=6, lu=.02, es=1.16, ps=.75, c=-.4, o=.25, w=.8, br=.1),
 lol=dict(bi=13, bo=11, bb=7, lu=0, es=1.2, ps=.8, c=0, o=.95, w=.8, br=.3, q=.3))
@contextlib.contextmanager
def scaled(P, s):
    """P nuqta atrofida s marta kattalik: kamerani teskari suramiz"""
    c = G.cam; k = Cam.__new__(Cam); k.__dict__.update(c.__dict__); k.pos = P+(c.pos-P)/s; G.cam = k
    try: yield
    finally: G.cam = c
@contextlib.contextmanager
def ranglar(mod, d):
    o = {k: getattr(mod, k) for k in d}; [setattr(mod, k, v) for k, v in d.items()]
    try: yield
    finally: [setattr(mod, k, v) for k, v in o.items()]
def his(e, u=None):
    d = dict(N0)
    for x in e.split('+'): d.update(HIS[x])
    d.update(u or {}); return d
def eyeset(cv, v, e, look, skin, iris, F, ex=16, rx=13, ry=12.6, pup=5.2, lash=0, ref=None):
    p = dict(gx=look[0], gy=-look[1], lu=e['lu'], ll=e['ll'], sadl=e['sad'], es=e['es'], ps=e['ps'], wet=e['wet'])
    def one(o=0):
        eyes(cv, v, ex, -6, 35, rx, ry, dict(p, only=o), skin, pup, iris=iris, w=.85)
        for q in ((o,) if o else (-1, 1)):
            if v.z((q*ex, -6, 35)) < 12: continue
            y = -6-ry*e['es']*(1-2*min(1, e['lu']))*.98
            if lash: ln2(cv, v.p([(q*(ex-rx*1.0), y+4*(1-e['lu'])+1, 38), (q*ex, y-1.5, 41), (q*(ex+rx*.8), y+3, 34), (q*(ex+rx*1.35), y-1.5, 27)]), 2.3, (36, 20, 28))
            if e['lu'] > .8: ln2(cv, v.p([(q*(ex-rx*.9), -4+e['c']*0, 38), (q*ex, 1.5 if e['c'] < .5 else -8, 41), (q*(ex+rx*.95), -4+4*e['sad'], 33)]), 1.5)
            else: ln2(cv, v.p([(q*(ex-9), y-5, 39), (q*(ex+2), y-7.5, 39), (q*(ex+13), y-3+3*e['sad'], 30)]), .5, a=.55)
            if ref is not None and e['lu'] < .7:
                c = v.p((q*ex+look[0]*6, -6-look[1]*5, 41))[0]; ref(cv, c, pup*v.k*e['ps']*1.05)
    return one
class Sur:
    def __init__(s, v, d): s.v, s.d, s.k = v, d, v.k
    def p(s, q): q = np.atleast_2d(np.asarray(q, float)); return s.v.p(q+[0, 0, s.d])
    def z(s, q): return s.v.z(np.asarray(q, float)+[0, 0, s.d])
def lab(cv, v, e, k, jd, lip, w0=13, my=33, dark=(84, 26, 34), dz=-5):
    """og'iz: burchak c, ochilish o, tish t (1 yuqori, 2 ikkalasi), qiyshiq q, yuqori lab up"""
    v0 = v; v = Sur(v0, dz); K = v.k; w = w0*e['w']*(1+.18*max(0, e['c'])); c = e['c']; q_ = e['q']; cy = lambda g: my-c*7.5-g*q_*3+max(0, -c)*1.5; o = e['o']*17; mid = my+c*1.6*(o < 1)-e['up']*3; zc = 38-abs(c)*1.5
    if o > .8:
        P = [(-w, cy(-1), zc), (-w*.5, lerp(cy(-1), mid, .7)-1, 43), (0, mid-1, 45), (w*.5, lerp(cy(1), mid, .7)-1, 43), (w, cy(1), zc), (w*.72, lerp(cy(1), mid+o, .72), 41), (0, mid+o+2, 43), (-w*.72, lerp(cy(-1), mid+o, .72), 41)]
        m = blob(v.p(P)); fill(cv, m, dark, k, .8, shade=0, rim=0); cv.save(); cv.clipPath(m, skia.ClipOp.kIntersect, True); cv.drawPath(circ(v.p((0, mid+o+3, 43))[0], w*.62*K, o*.55*K), paint((198, 92, 92)))
        if e['t']: h = min(5.5, 2+o*.35); cv.drawPath(blob(v.p([(-w, cy(-1)-6, 40), (0, mid-7, 45), (w, cy(1)-6, 40), (w*.86, lerp(cy(1), mid, .5)+h, 42), (0, mid+h, 45), (-w*.86, lerp(cy(-1), mid, .5)+h, 42)])), paint(WH2))
        if e['t'] == 2: cv.drawPath(blob(v.p([(-w*.7, mid+o-2, 41), (0, mid+o-1.5, 44), (w*.7, mid+o-2, 41), (0, mid+o+6, 43)])), paint(WH2))
        cv.restore(); lo = mid+o+1
    else: ln2(cv, v.p([(-w, cy(-1), zc), (-w*.45, lerp(cy(-1), mid, .82), 43), (0, mid, 45), (w*.45, lerp(cy(1), mid, .82), 43), (w, cy(1), zc)]), 1.15); lo = mid
    lw = 2.6 if lip[1] else 1.7; cv.drawPath(limb(v.p([(-w*.55, lo+1.6-c*1.6, 42), (0, lo+2.4, 45.5), (w*.55, lo+1.6-c*1.6, 42)]), [1.*K, lw*K, 1.*K]), paint(lip[0]))
    if lip[1]: cv.drawPath(blob(v.p([(-w*.8, lerp(cy(-1), mid, .4)-.6, 41), (-w*.25, mid-4.2, 45), (0, mid-3, 46), (w*.25, mid-4.2, 45), (w*.8, lerp(cy(1), mid, .4)-.6, 41), (0, mid-.4, 45.5)])), paint(lip[0]))
    if abs(c) > .3: [ln2(cv, v.p([(g*(w+1.5), cy(g)-3.5, zc-2), (g*(w+3.4), cy(g), zc-4), (g*(w+2.2), cy(g)+3.5, zc-3)]), .7, a=.8) for g in (-1, 1) if v.z((g*w, my, 38)) > 6]
    return lo
def yosh(cv, v, e, ex=16):
    K = v.k; n = int(e['tear'])
    for q, y in ((-1, 20), (1, 34), (-1, 44))[:n]:
        P = (q*(ex+4+y*.06), y, 40-y*.10)
        if v.z(P) > 10: ln2(cv, v.p([(q*(ex+1), 5, 42), (q*(ex+4), (5+y)/2, 41), P]), 1.9, hx('cfeaf4'), .6); c = v.p(P)[0]; h = blob([c+[0, -8*K], c+[3.6*K, 0], c+[0, 4.4*K], c+[-3.6*K, 0]]); cv.drawPath(h, paint(hx('a6e0f2'))); cv.drawPath(h, paint(INK, .7, w=max(1, LW[0]*.45))); cv.drawPath(circ(c+[-1.2*K, .4*K], 1.1*K), paint((255, 255, 255)))
def aks(cv, c, r):
    """qorachiqdagi aks: kulib turgan yuz"""
    cv.save(); cv.clipPath(circ(c, r*1.15), skia.ClipOp.kIntersect, True); cv.drawPath(circ(c, r*1.2), paint(hx('7a3f1c'))); cv.drawPath(circ(c+[0, r*.25], r*.95), paint(hx('f0a94a'), .9, blur=r*.18))
    cv.drawPath(circ(c+[0, r*.10], r*.62, r*.72), paint(hx('5b2430'))); cv.drawPath(circ(c+[0, r*.20], r*.40, r*.50), paint(hx('f4c79c')))
    for q in (-1, 1): cv.drawPath(poly(cr(np.array([c+[q*r*.26, r*.08], c+[q*r*.17, r*.02], c+[q*r*.08, r*.08]])), False), paint(INK, 1, w=r*.05))
    cv.drawPath(blob([c+[-r*.20, r*.34], c+[0, r*.40], c+[r*.20, r*.34], c+[0, r*.58]]), paint(hx('b8324a'))); cv.drawPath(poly([c+[-r*.42, -r*.42], c+[-r*.30, -r*.74], c+[-r*.12, -r*.52], c+[0, -r*.90], c+[r*.12, -r*.52], c+[r*.30, -r*.74], c+[r*.42, -r*.42]]), paint(hx('ffd873'))); cv.restore()
# ------------------------------------------------ GADO
SKG = hx('c08a60'); HRD = hx('2c2024'); GRY = hx('b9b2ac')
class Gado(Man):
    """yil 0..7: soch-soqol, kir, ozish, oqarish"""
    def __init__(s, x=0, z=0, yaw=0, e='oddiy', u=None, look=(0, 0), head=(0, 0, 0), yil=0, sit=0, kir=None, rh=None, lh=None, ref=None, qor=0, kiyim=None, tarak=0, grip=8.5, **k):
        s.e = his(e, u); s.look = look; s.yil = yil; s.ref = ref; s.qor = qor; s.kir = min(1, yil/5) if kir is None else kir; s.kiyim = kiyim; s.tarak = tarak
        p = dict(x=x, z=z, yaw=yaw, hat=0, hy=head[0], hp=head[1], hr=head[2], ru=-50, rs=20, rf=4, lu_=-50, ls=20, lf=4, bp=6, gr=grip)
        if sit == 1: p.update(h=17, pp=-8, bp=14, ff=36, gf=40, fs=11, gs=11, fko=.25, gko=.3, rf=38, ru=-34, rs=7, lf=38, lu_=-36, ls=5, rc=.4, lc=.4)
        if sit == 2: p.update(h=30, pp=4, bp=12, ff=20, gf=-26, gp=55, fs=11, gs=10)     # bir tizzada
        for h, q in ((rh, 'r'), (lh, 'l')):
            if h is not None: p.update({q+'w': 1., q+'X': h[0], q+'Y': h[1], q+'Z': h[2]})
        p.update(k); super().__init__(p); s.O = V(x, 0, z)
    def depth(s): return G.cam.d(s.ch)
    def col(s):
        u = s.yil/7; 
        if s.kiyim == 'kuyov': return dict(ROBE=hx('b8893a'), ROBD=hx('8c2f3b'), SASH=hx('8c2f3b'), PANT=hx('efe4c8'), SK=SKG, LEA=BOOT_)
        return dict(ROBE=mix(hx('8a7350'), hx('5d5148'), u), ROBD=mix(hx('63503a'), hx('403832'), u), SASH=mix(hx('a8844c'), hx('7d6a50'), u), PANT=mix(hx('a99873'), hx('756a58'), u), SK=mix(SKG, hx('a4775a'), u*.7), LEA=hx('5f4030'))
    def draw(s, cv, extra=()):
        lw = LW[0]; k = float(G.cam.k(s.ch)[0]); LW[0] = min(5., max(1.2, 1.3*k**.5))
        with ranglar(tana, s.col()): super().draw(cv, extra)
        LW[0] = lw
    def dtorso(s, cv):
        super().dtorso(cv)
        if G.sil is not None or s.kiyim: return
        k = float(G.cam.k(s.ch)[0]); r = np.random.default_rng(5)
        for h, a, w, c in ((1.5, .75, .30, 'a7593c'), (2.4, -.8, .34, '6f7f78'), (4.4, -.7, .36, 'b08a52'), (1.4, 2.5, .4, 'a7593c'), (2.3, -2.7, .4, '6f7f78'), (5.2, .2, .3, '7a4a3c'))[:3+int(s.yil/2)]:
            q = [s.see(h+dh, a+da) for dh, da in ((-.28, -w), (-.22, w), (.34, w*.9), (.28, -w))]
            if all(x[0] for x in q):
                P = P2([x[1] for x in q]); cv.drawPath(poly(P), paint(mix(hx(c), tana.ROBE, .35))); ln2(cv, np.r_[P, P[:1]], .6, a=.8)
                for i in range(4):
                    for u in (.2, .5, .8): m = lerp(P[i], P[(i+1) % 4], u); n = P.mean(0)-m; n = n/max(1e-6, np.linalg.norm(n)); cv.drawPath(poly([m-n*1.3*k, m+n*1.3*k], False), paint(hx('e8dcc0'), .85, w=max(1, .35*k)))
    def dneck(s, cv):
        with ranglar(tana, dict(SK=s.col()['SK'])): super().dneck(cv)
    def dhead(s, cv):
        k = float(G.cam.k(s.hc)[0]); s.dneck(cv); e = s.e; y = s.yil; u = y/7; sk = s.col()['SK']
        if G.sil is not None: G.sil.append(hull(P2(np.r_[SPH*13+s.hc, SPH*8+s.hc-s.hu*8]))); return
        v = headvol(s.hc, s.hf, s.hu, .275, 1, 1.0); s.v = v; K = v.k; F = v.z((0, 0, 1)); jd = e['o']*15; f = lambda path, col, w=1., **q: fill(cv, path, col, k, w, **q); hc = mix(HRD, GRY, max(0, u-.55)*1.1); r = np.random.default_rng(3); Lh = 6+y*5-s.tarak*4
        def lock(P, w): f(limb(v.p(P), [w*K, w*.8*K, .8*K]), hc, .7, shade=.2, rim=.12, soft=.4)
        def ear(q):
            f(v.e((q*40, 6, -4), (7, 13, 10)), sk, .85)
            if abs(v.z((q, 0, 0))) > .3: ln2(cv, v.p([(q*45, -2, -2), (q*47, 5, -8), (q*44, 13, -3)]), .6)
        # orqa soch
        hs = [(math.sin(a)*40, 0, -10+math.cos(a)*34) for a in np.linspace(1.25, 5.03, 13)]
        def back():
            f(U(v.e((0, -22, -10), (46, 42, 45)), v.e((0, 6, -18), (41, 22+Lh*.3, 32))), hc, 1., rim=.16)
            for i, (a, _, c) in enumerate(hs): lock([(a*.98, 2, c), (a*1.04, 18+Lh*.6, c*1.02), (a*(.98+.1*math.sin(i*2.1)), 28+Lh*1.3+5*math.sin(i*1.7), c*.96)], 8)
        front = F > -.15
        if front: back()
        g = u*3; H = U(v.e((0, -20, -4), (39, 39, 44)), v.e((0, 12, 6), (34-g, 36, 35)), v.e((0, 34+jd*.7, 11), (23-g*.6, 25, 26)), v.e((24, 11, 22), (12, 10, 14)), v.e((-24, 11, 22), (12, 10, 14)))
        es = [q for q in (-1, 1) if v.z((q*40, 4, -5)) < 10]; [ear(q) for q in es]
        def dh(c2):
            for q in (-1, 1):
                c2.drawPath(v.e((q*27, 14, 30), (12, 9, 9)), paint(hx('e0604a'), .10+.42*e['br'], blur=5*K)); c2.drawPath(v.e((q*29, 27, 24), (8, 13, 10)), paint(hx('5b2f3a'), .16+.34*u, blur=4*K)); c2.drawPath(v.e((q*16, 5, 36), (12, 4.5, 6)), paint(hx('5b2f4a'), .14+.30*u, blur=3*K))
            c2.drawPath(v.e((0, -40, 20), (44, 14, 34)), paint(hx('5b2f3a'), .34, blur=6*K))
            if y < 1.6: c2.drawPath(U(v.e((0, 42+jd, 14), (25, 14, 24)), *[v.e((q*29, 28, 8), (8, 18, 16)) for q in (-1, 1)]), paint(hx('3b2a30'), .30, blur=5*K))
            for i in range(int(3+s.kir*9)): a, b = r.uniform(-.9, .9), r.uniform(-24, 36); c2.drawPath(v.e((math.sin(a)*33, b, math.cos(a)*36), (r.uniform(3, 8), r.uniform(1.5, 4), 5)), paint(hx('5a4034'), .22*s.kir+.05, blur=1.6*K))
        f(H, sk, 1.05, am=1.4, deco=dh)
        def beard():
            L = 4+y*6.5; w = 25-g*.5; B = U(v.e((0, 44+jd, 11), (w, 17, 25)), *[v.e((q*30, 26+jd*.3, 4), (7.5, 24, 16)) for q in (-1, 1)], limb(v.p([(0, 54+jd, 22), (1, 60+L*.5+jd, 20), (3, 60+L+jd, 14)]), [w*.86*K, w*.6*K, 1.5*K])); B = D(B, U(v.e((0, 5, 34), (28, 23, 34)), v.e((0, 34+jd*.4, 42), (15+max(0, e['c'])*4, 9+jd*.5, 18))))
            def db(c2):
                for i in range(70):
                    a = r.uniform(-1.3, 1.3); y0 = r.uniform(28, 60+L*.4); x = math.sin(a)*28; z = math.cos(a)*34; l = r.uniform(8, 16)
                    if v.z((x, y0, z)) > 0: ln2(c2, v.p([(x, y0+jd, z), (x*.8, y0+jd+l, z*.92)]), r.uniform(.5, .9), GRY if r.random() < u*.8 else dk(HRD, .6) if r.random() < .5 else hx('5b474a'), .8)
            f(B, hc, .9, rim=.16, deco=db); [lock([(x, 50+jd+L*.4, 24), (x*.8+2, 58+L*.8+jd, 20), (x*.6+4, 64+L+jd+abs(x)*-.4, 14)], 3.4) for x in (-13, 3, 12) if v.z((x, 50, 24)) > -6]
        if F > -.25 and y >= 1.6: beard()
        if front and y >= 1.6:
            for q in (-1, 1):
                if v.z((q*12, 26, 46)) > 4: f(limb(v.p([(q*1, 24-e['up']*2, 45), (q*12, 25.5-e['c']*3, 43), (q*(21+e['c']*2), 32-e['c']*7, 35)]), [3*K, (2.4+y*.35)*K, .8*K]), hc, .7, rim=.12)
        [ear(q) for q in (-1, 1) if q not in es]
        if front:
            lab(cv, v, e, k, jd, (hx('b0705c') if y < 4 else hx('a8806e'), 0)); side = F < .5
            def nose():
                f(U(v.e((0, -3, 41), (3.4, 13, 6)), v.e((0, 5, 47), (5.6, 11, 10)), v.e((0, 13, 51), (7.8, 7.5, 11)), v.e((7, 16, 44), (5.2, 5, 7)), v.e((-7, 16, 44), (5.2, 5, 7))), mix(sk, hx('c9604a'), .22+.35*(s.qor > 0)), .85, am=.8)
                [ln2(cv, v.p([(q*3, 20, 55), (q*7, 20.5, 51), (q*11, 16, 46)]), .6) for q in (-1, 1) if v.z((q*8, 18, 50)) > 20]
            E_ = eyeset(cv, v, e, s.look, sk, hx('7a4a24'), F, ref=s.ref)
            if F < .72: nr = 1 if v.z((1, 0, 0)) > v.z((-1, 0, 0)) else -1; (E_(-nr) if F > .35 else 0); nose(); E_(nr); side = 1
            else: E_()
            for q in (-1, 1):
                if v.z((q*16, 6, 40)) > 12:
                    b = 9-e['ll']*6; ln2(cv, v.p([(q*8, b, 43), (q*17, b+3, 42), (q*26, b-3, 34)]), .6, a=.45+.4*u)
                    if y > 3 or e['c'] > .8: [ln2(cv, v.p([(q*31, a, 30), (q*37, a-2+e['sad']*3, 21)]), .45, a=.7) for a in (-7, -2, 3)]
                if v.z((q*18, 20, 44)) > 12 and (abs(e['c']) > .4 or y > 3): ln2(cv, v.p([(q*11, 15, 47), (q*(20+max(0, e['c'])*3), 21, 43), (q*(24+max(0, e['c'])*4), 31-e['c']*3, 36)]), .75, a=.85)
            nw = (2 if y > 4 else 0)+(2 if e['bi'] > 8 else 0)
            for i in range(nw): ln2(cv, v.p([(-17, -32-i*5, 40), (-6, -35-i*5-e['bi']*.25, 44), (6, -35-i*5-e['bi']*.25, 44), (17, -32-i*5, 40)]), .55, a=.6)
            if e['fr']: [ln2(cv, v.p([(q, -24, 45), (q*.7, -14, 48)]), .8, a=.9*e['fr']) for q in (-3.5, 3.5)]
            if not side: nose()
        if front:   # old kokil
            cap = D(U(v.e((0, -32, -6), (45, 34, 47)), v.e((0, -48, -4), (36, 24, 38))), v.e((0, 5, 32), (39, 43, 44))); f(cap, hc, .95, rim=.2)
            LK = ((-30, -52, -40, -6), (-20, -58, -30, -20), (-8, -61, -15, -27), (5, -62, 4, -23), (17, -59, 24, -26), (29, -52, 38, -10), (38, -40, 43, 10), (-38, -40, -44, 12))
            for i, (a, b, c, d) in enumerate(LK):
                zz = 26 if abs(a) < 34 else 10; dd = d+(Lh-6)*(.12 if abs(a) < 28 else .95)-s.tarak*6-(7 if abs(a) < 28 else 0)
                if v.z((c, d, zz+10)) > -4: lock([(a*.7, b, zz-4), ((a+c)/2*1.05, (b+d)/2-4, zz+15), (c, dd, zz+(14 if abs(a) < 28 else 6))], 7.5)
            for i, (a, b) in enumerate(((-16, -8), (3, 4), (18, 10))): lock([(a, -62, 0), (a+b*.6, -69, 0), (a+b*1.7, -72+i*2, -3)], 4)
            for q in (-1, 1): brow(cv, v, q, 6, 30, -21, 43, e['bi']+q*e['q']*2, e['bo']+q*e['q']*3, e['bb'], 5.2, hc if not s.qor else mix(hc, (240, 246, 250), .7*s.qor))
            yosh(cv, v, e)
        else: 
            back()
            for i in range(16): a = 1.7+i*.2; x, z = math.sin(a)*41, -10+math.cos(a)*35; (ln2(cv, v.p([(x*.6, -56, z*.5), (x, -20, z), (x*1.02, 14+Lh*.5, z)]), .7, dk(HRD, .5) if i % 2 else GRY if u > .6 else hx('5b474a'), .6) if v.z((x, -10, z)) > 0 else 0)
        if s.qor:
            for i in range(int(60*s.qor)): a, b = r.uniform(-1.6, 1.6), r.uniform(-1.4, .1); q = (math.sin(a)*math.cos(b)*42, -20+math.sin(b)*46, math.cos(a)*math.cos(b)*42); cv.drawPath(circ(v.p(q)[0], r.uniform(1, 3.4)*K), paint((244, 249, 252), .9)) if v.z(q) > 0 and q[1] < -34 else 0
            f(U(v.e((0, -64, -4), (34, 9, 34)), v.e((-10, -70, -4), (18, 8, 20))), (240, 246, 251), .7)
BOOT_ = hx('6d3f28')
# ------------------------------------------------ MALIKA
SKM = hx('eebf95')
LIB = dict(malika=dict(ROB=hx('b5485e'), ROBD_=hx('74283f'), SHT=hx('f6e7cf'), SSH=hx('d9a441'), GLD=hx('e8b553'), GLDD=hx('a8742c'), SKN=SKM), kech=dict(ROB=hx('6f5aa0'), ROBD_=hx('43356a'), SHT=hx('ece4f2'), SSH=hx('c9b060'), GLD=hx('dcc478'), GLDD=hx('8c7440'), SKN=SKM), kanizak=dict(ROB=hx('6d8f7d'), ROBD_=hx('456154'), SHT=hx('ece2cc'), SSH=hx('b5835a'), GLD=hx('c8a878'), GLDD=hx('8a6a48'), SKN=hx('dca67c')),
 orzu=dict(ROB=hx('f0cf8e'), ROBD_=hx('b98a4a'), SHT=hx('fff6e0'), SSH=hx('e88f8a'), GLD=hx('ffe49a'), GLDD=hx('c89a4a'), SKN=hx('f6cba2')),
 posbon=dict(ROB=hx('3f4a5c'), ROBD_=hx('262e3b'), SHT=hx('8b8f98'), SSH=hx('6b3030'), GLD=hx('8f97a3'), GLDD=hx('5b626e'), TRB=hx('6d7683'), CAP=hx('59616e')), novvoy=dict(ROB=hx('c9b79a'), ROBD_=hx('8f7d62'), SHT=hx('f4ecda'), SSH=hx('efe6d2'), GLD=hx('b59a70'), GLDD=hx('8c744e'), TRB=hx('e9e0cc')),
 elchi=dict(ROB=hx('2f7a6a'), ROBD_=hx('1c5046'), SSH=hx('c0643a'), TRB=hx('e8c070')), shoh=dict(ROB=hx('5a2a5e'), ROBD_=hx('38183c'), SSH=hx('e0a94a'), TRB=hx('f6efe0'), CAP=hx('e0a94a')))
for i, (a, b, c) in enumerate((('7c6a8a', '4d5f3c', 'd8c8a0'), ('a0693c', '6a3f3f', 'e8e0cc'), ('4f7288', '8a5a34', 'c9b48c'), ('8d8468', '4a4f63', 'b8896a'), ('6e7f4c', '7a4632', 'efe6d0'))): LIB[f'xalq{i}'] = dict(ROB=hx(a), ROBD_=dk(hx(a), .65), SSH=hx(b), TRB=hx(c), GLD=mix(hx(a), hx('e0c890'), .35), GLDD=dk(hx(a), .6), CAP=hx(b))
class Odam(Merchant):
    """rangli libosdagi odam (Merchant asosida)"""
    def __init__(s, x=0, z=0, yaw=0, lib='xalq0', sc=1., **k): s.lib = lib; s.sc = sc; super().__init__(V(x, 0, z), yaw, **k)
    def draw(s, cv, extra=()):
        with scaled(s.O, s.sc), ranglar(savdo, LIB[s.lib]): super().draw(cv, extra)
class Malika(Merchant):
    def __init__(s, x=0, z=0, yaw=0, e='oddiy', u=None, look=(0, 0), head=(0, 0, 0), lib='malika', toj=1, sc=.94, yuzsiz=0, y=0, **k):
        s.e = his(e, u); s.lk = look; s.lib = lib; s.toj = toj; s.sc = sc; s.yuzsiz = yuzsiz; super().__init__(V(x, 0, z), yaw, head=(head[1], head[2], head[0]), **k); s.O = V(x, 0, z); s.up_ = y; s.hc = s.hc-UP*3.6
        for i in range(5 if s.sit else 7): c, a, b = s.rings[i]; q = (1, .82, .80, .74, .84, .92, .95)[i]; s.rings[i] = (c, a*q, b*(q if i != 1 else .85))
        for g in (-1, 1): a = s.arm[g]; d = -s.C[1]*g*2.6; a['S'] = a['S']+d
        if y:
            t = UP*y; s.rings = [(c+t, a, b) for c, a, b in s.rings]; s.hc = s.hc+t; s.nk = s.nk+t; s.ch = s.ch+t; s.pel = s.pel+t; s.O = s.O+t; s.wa = s.wa+t
            for g in (-1, 1):
                a = s.arm[g]
                for q in 'SEW': a[q] = a[q]+t
                for q in ('hip', 'kn', 'ank', 'ball'): s.leg[g][q] = s.leg[g][q]+t
    def draw(s, cv, extra=()):
        with scaled(s.O, s.sc), ranglar(savdo, LIB[s.lib]): super().draw(cv, extra)
    def tail(s, cv): pass
    def dhead(s, cv):
        e = s.e; k = float(G.cam.k(s.hc)[0]); sk = LIB[s.lib]['SKN']
        if G.sil is not None: s.dneck(cv); G.sil.append(hull(P2(np.r_[SPH*13+s.hc, SPH*7+s.hc+UP*9]))); return
        v = headvol(s.hc, s.hf, s.hu, .262, 1, 1.0); s.v = v; K = v.k; F = v.z((0, 0, 1)); jd = e['o']*13; f = lambda path, col, w=1., **q: fill(cv, path, col, k, w, **q); hr = hx('3a2028'); VE = mix(LIB[s.lib]['ROB'], (255, 246, 226), .62); gd = LIB[s.lib]['GLD']; front = F > -.1; lag = s.lag*.6
        # ro'mol orqada
        sh = [s.nk+s.C[1]*g*15-s.C[2]*7-s.C[0]*5+lag for g in (-1, 1)]; bk = [s.nk+s.C[1]*g*13-s.C[2]*34-s.C[0]*13+lag*2 for g in (-1, 1)]
        def veil():
            P = np.r_[v.p([(math.sin(a)*47, -22+math.cos(a)*44, -14) for a in np.linspace(1.6, 4.7, 12)]), v.p([(-48, 20, -16), (48, 20, -16)]), *[cir2(q, 4) for q in sh]]; Q = np.r_[*[cir2(q, 5) for q in sh], *[cir2(q, 5) for q in bk]]
            def dv(c2): [ln(c2, [s.hc-s.hf*8+s.hu*6+s.L*q*9, s.nk+s.C[1]*q*13-s.C[0]*7, s.nk+s.C[1]*q*13-s.C[2]*30-s.C[0]*13+lag*2], .8, dk(VE, .62), .7) for q in np.linspace(-1, 1, 6)]
            f(U(hull(P), hull(Q)) if not front else hull(P), VE, .95, deco=dv, am=1.5)
        if front: veil()
        s.dneck(cv)
        if front: f(U(v.e((0, -20, -6), (43, 40, 42)), *[v.e((q*33, 16, 0), (10, 30, 16)) for q in (-1, 1)]), hr, .9)
        H = U(v.e((0, -18, -4), (37, 38, 42)), v.e((0, 12, 6), (32, 33, 34)), v.e((0, 33+jd*.7, 12), (19, 20, 23)))
        def dh(c2):
            for q in (-1, 1): c2.drawPath(v.e((q*24, 15, 31), (12, 9, 9)), paint(hx('ee6a62'), .16+.40*e['br'], blur=5*K))
            c2.drawPath(v.e((0, -40, 20), (42, 12, 34)), paint(hx('7a3f4a'), .28, blur=6*K))
        f(H, sk, 1., am=1.2, deco=dh, shade=.26)
        if front:
            if s.yuzsiz:   # oltinchi yil: esda faqat kulgu qolgan
                cv.drawPath(U(v.e((0, -6, 34), (34, 26, 20))), paint(sk, .9, blur=4*K))
            lab(cv, v, e, k, jd, (hx('c8404e'), 1), w0=10.5, my=31, dz=-5 if F > .6 else -10); side = F < .5
            if not s.yuzsiz:
                def nose():
                    if F > .6: ln2(cv, v.p([(-4, 14, 47), (0, 17, 50), (4, 14, 47)]), .8); ln2(cv, v.p([(3.4, 0, 45), (3.2, 8, 48), (5.5, 13, 45)]), .5, a=.5); cv.drawPath(circ(v.p((-1, 9, 51))[0], 1.9*K, 2.6*K), paint((255, 244, 226), .5, blur=1.2*K))
                    else: f(U(v.e((0, -3, 37), (3.4, 12, 6)), v.e((0, 6, 41), (4, 9, 8)), v.e((0, 12, 43), (4.6, 4.6, 7))), sk, .8, am=.5)
                E_ = eyeset(cv, v, e, s.lk, sk, hx('5a3a20'), F, ex=15.5, rx=12.4, ry=12.4, pup=5.6, lash=1)
                if F < .72: nr = 1 if v.z((1, 0, 0)) > v.z((-1, 0, 0)) else -1; (E_(-nr) if F > .35 else 0); nose(); E_(nr); side = 1
                else: E_()
                if not side: nose()
                if e['fr']: [ln2(cv, v.p([(q, -23, 44), (q*.7, -15, 47)]), .6, a=.6) for q in (-3, 3)]
                yosh(cv, v, e, 15.5)
            # soch: o'rtadan ochilgan
            hp = D(U(v.e((0, -30, -4), (41, 32, 44))), v.e((0, 9, 34), (36, 47, 42))); f(hp, hr, .9, rim=.25); [f(limb(v.p([(q*2, -60, 12), (q*22, -46, 34), (q*36, -14, 26), (q*37, 16, 16), (q*34, 40, 12)]), [3*K, 8*K, 6.5*K, 5*K, 1.5*K]), hr, .8, rim=.25) for q in (-1, 1) if v.z((q*36, -10, 24)) > -14]
            for q in (-1, 1):
                if v.z((q*37, 22, 12)) > 2: c = v.p((q*37, 24, 14))[0]; [cv.drawPath(circ(c+[0, i*5.2*K], (3.4-i*.6)*K), paint(INK if j else (gd, hx('2f8f8a'), gd)[i])) if not j else cv.drawPath(circ(c+[0, i*5.2*K], (4.1-i*.6)*K), paint(INK)) for i in range(3) for j in (1, 0)]
            if not s.yuzsiz: [brow(cv, v, q, 6, 29, -21, 42, e['bi']+q*e['q']*2, e['bo']+q*e['q']*3, e['bb']+2, 3., hr) for q in (-1, 1)]
            # ro'mol qirrasi
            if F < .8:
                W2 = D(U(v.e((0, -20, -14), (46, 46, 36)), hull(np.r_[v.p([(q, y, -26) for q in (-40, 40) for y in (-20, 16)]), *[cir2(q, 5) for q in bk], *[cir2(q, 4) for q in sh]])), v.e((0, 4, 34), (60, 58, 40))); f(W2, VE, .95, am=1.5, deco=lambda c2: [ln2(c2, v.p([(g*44, -40+i*9, -16-i*3), (g*46, 0, -18-i*5), (g*40, 60, -22-i*7)]), .7, dk(VE, .62), .7) for g in (-1, 1) for i in range(5) if v.z((g*44, 0, -18)) > -5])
            for q in (-1, 1):
                if F >= .8 and v.z((q*44, -10, -2)) > -30: a = v.p([(0, -66, 2), (q*28, -56, 6), (q*46, -22, 2), (q*48, 18, -4)]); b = P2([sh[(q+1)//2]+s.C[0]*6-s.C[2]*3])[0:1]; f(limb(np.r_[a, b], [5*K, 7*K, 7*K, 7*K, 6*K]), VE, .85, am=.8); ln2(cv, np.r_[a, b]+[q*0, 1.5*K], .7, gd, .9)
        else: veil()
        if s.toj:
            f(v.hull([(math.sin(a)*43, y0, math.cos(a)*44-3) for a in np.linspace(0, 2*math.pi, 24) for y0 in (-50, -60)]), gd, .9)
            for a in np.linspace(-1.5, 1.5, 7) if front else np.linspace(1.64, 4.64, 7):
                h = 15+9*math.cos(a)**2 if front else 12; q = [(math.sin(a+d)*43, y0, math.cos(a+d)*44-3) for d, y0 in ((-.2, -57), (0, -60-h), (.2, -57))]
                if v.z(q[1]) > -6: f(poly(v.p(q)), gd, .8, am=.5); c = v.p(q[1])[0]; cv.drawPath(circ(c, 2.6*K), paint(INK)); cv.drawPath(circ(c, 2*K), paint(hx('fff3d8'))); c = v.p((math.sin(a)*44, -56, math.cos(a)*45-3))[0]; cv.drawPath(circ(c, 2.5*K), paint(hx('b8324a') if front else gd))
# ------------------------------------------------ IT
class It4(Dog):
    def __init__(s, x=0, z=0, yaw=0, sc=.55, yot=0, yil=0, y=0, **k):
        d = dict(x=x, z=z, yaw=yaw)
        if yot: d.update(ch=17, ph=15, lie=1, a1f=14, a2f=14, b1f=8, b2f=8, hu=4, hf=22, tail=-10)
        d.update(k); s.sc = sc; s.yil = yil; super().__init__(d); s.O = V(x, y, z); s.y = y
    def depth(s): return G.cam.d(s.O+UP*20*s.sc)
    def draw(s, cv, extra=()):
        u = s.yil/7; g = lambda c: mix(c, GRY, u*.45); lw = LW[0]; LW[0] = min(4.5, max(1.1, 1.25*float(G.cam.k(s.O)[0])**.5)); o = V(s.O[0], 0, s.O[2]); c0 = G.cam; k = Cam.__new__(Cam); k.__dict__.update(c0.__dict__); k.pos = o+(c0.pos-UP*s.y-o)/s.sc; G.cam = k
        with ranglar(tana, dict(FUR=g(hx('a8743f')), FURD=g(hx('6f4428')), CRM=g(hx('f0dcb8')))): super().draw(cv, extra)
        G.cam = c0; LW[0] = lw
