"""toon: chizg'ich (t72.R) perspektivasida egri sirtlar - pog'onali (cel) soya, tush kontur, chok, parchin. Toza 2D chizma."""
from t72 import *
import t72
LIGHT = np.array([.15, .78, .55]); LIGHT = LIGHT/np.linalg.norm(LIGHT)
def view(th, eye, f, tgt, at=(540, 760), D=1500):
    """kamera: tgt nuqta ekranda 'at' ga tushadi"""
    R.__init__(th=th, D=D, eye=eye, f=f, ox=0, oy=0, tgt=tgt); R.M = None; q = R(*tgt); R.o = (at[0]-float(q[0]), at[1]-float(q[1]))
def tone(C, v):
    """0..1 yorug'lik -> pog'onali rang, chegaralari yumshoq"""
    st = ((0, C['d']), (.16, C['d']), (.22, C['s']), (.40, C['s']), (.48, C['b']), (.66, C['b']), (.74, C['l']), (.91, C['l']), (.97, C['h']), (1, C['h']))
    for (a, ca), (b, cb) in zip(st, st[1:]):
        if v <= b: return hx(ca, cb, (v-a)/(b-a))
    return C['h']
class Surf:
    """fn(u, v) -> (x,y,z); u: bo'ylama 0..1, v: aylana 0..1. M: joylash matritsasi"""
    def __init__(s, fn, nu=60, nv=48, C=OL, M=None, col_=None, shine=.35, flip=False):
        s.fn, s.M, s.C = fn, M, C; U = np.linspace(0, 1, nu+1); V = np.linspace(0, 1, nv+1); P = np.array([[fn(u, v) for v in V] for u in U], float)
        if M is not None: P = P@M[:3, :3].T+M[:3, 3]
        s.P = P; du = np.gradient(P, axis=0); dv = np.gradient(P, axis=1); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=2, keepdims=True)+1e-9
        cen = P.mean(axis=1, keepdims=True);
        if (N*(P-cen)).sum() < 0: N = -N
        if flip: N = -N
        s.N, s.U, s.V, s.col_, s.shine = N, U, V, col_, shine; s.S = R(*P.reshape(-1, 3)).reshape(nu+1, nv+1, 2); s.Z = (P-R.e)@R.fw
    def draw(s, cv, ol=3.2, grain_=.5, a=1.):
        nu, nv = s.Z.shape[0]-1, s.Z.shape[1]-1; zc = (s.Z[:-1, :-1]+s.Z[1:, :-1]+s.Z[:-1, 1:]+s.Z[1:, 1:])/4; polys_ = []
        for k in np.argsort(-zc.ravel()):
            i, j = divmod(int(k), nv); q = np.array([s.S[i, j], s.S[i+1, j], s.S[i+1, j+1], s.S[i, j+1]]); n = s.N[i:i+2, j:j+2].reshape(-1, 3).mean(0); n /= np.linalg.norm(n)+1e-9
            e = R.e-s.P[i, j]; e /= np.linalg.norm(e)
            if n@e < -.12: continue
            h = LIGHT+e; h /= np.linalg.norm(h); v = .18+.66*max(0, n@LIGHT)+.14*max(0, n[1])+s.shine*max(0, n@h)**18
            C = s.C if s.col_ is None else s.col_((s.U[i]+s.U[i+1])/2, (s.V[j]+s.V[j+1])/2)
            P = sp(q); c = tone(C, min(1, v)); cv.drawPath(P, pt(c, a)); cv.drawPath(P, pt(c, a, 1.3)); polys_.append(Polygon(q))
        s.outline = UU([p.buffer(.8) for p in polys_ if p.is_valid and p.area > .2]).buffer(-.6)
        if grain_:
            cv.save(); cv.clipPath(pathof(s.outline), True); ANC[:] = s.S.reshape(-1, 2).mean(0); grain(cv, s.C['d'], .2*grain_, .03, .034, 3, 3); grain(cv, s.C['h'], .14*grain_, .22, .24, 9, 2); cv.restore()
        if ol:
            for g in polys(s.outline): ink(cv, np.array(g.exterior.coords), ol, close=True, v=.25)
    def line(s, cv, u=None, v=None, w=2.0, c='#0c0e0a', a=.8, a0=0., a1=1., rivet=0., n=90):
        """sirt ustidagi chok: faqat ko'rinadigan tomoni"""
        T = np.linspace(a0, a1, n); pts_ = []; vis = []
        for t in T:
            uu, vv = (u, t) if u is not None else (t, v); p = np.array(s.fn(uu, vv), float); q = np.array(s.fn(min(1, uu+1e-3), vv), float); r = np.array(s.fn(uu, vv+1e-3), float); q0 = np.array(s.fn(max(0, uu-1e-3), vv), float)
            if s.M is not None: p, q, r, q0 = (x@s.M[:3, :3].T+s.M[:3, 3] for x in (p, q, r, q0))
            nn = np.cross(q-q0, r-p); i = int(round(uu*(s.Z.shape[0]-1))); j = int(round((vv % 1)*(s.Z.shape[1]-1)));
            if nn@s.N[i, j] < 0: nn = -nn
            pts_.append(R(*p)); vis.append(nn@(R.e-p) > 0)
        run = []
        for p, ok in zip(pts_+[None], vis+[False]):
            if ok: run.append(p); continue
            if len(run) > 2:
                q = np.array(run); ink(cv, q, w, c, a, v=.15)
                if rivet:
                    ink(cv, q+[1.2, 2.2], w*.6, s.C['h'], .45, v=0); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
                    for x in np.arange(rivet/2, d[-1], rivet):
                        X, Y = float(np.interp(x, d, q[:, 0])), float(np.interp(x, d, q[:, 1])); cv.drawCircle(X+4, Y+1.5, 2.3, pt('#0c0e0a', .75)); cv.drawCircle(X+3.4, Y+.8, 1.1, pt(s.C['h'], .8))
            run = []
def rev(profile, axis='x', sy=1., sz=1., cy=0., cz=0.):
    """aylanma jism. profile: [(x, r)] -> fn(u, v); v=0 tepa, .25 ko'rinadigan yon (+z)"""
    X = np.array([p[0] for p in profile], float); Rr = np.array([p[1] for p in profile], float); d = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Rr)))]; d /= d[-1]
    from scipy.interpolate import PchipInterpolator as PI
    fx, fr = PI(d, X), PI(d, Rr)
    def fn(u, v): r = float(fr(cl(u))); a = v*2*math.pi; return (float(fx(cl(u))), cy+r*sy*math.cos(a), cz+r*sz*math.sin(a))
    return fn
def slab(cv, pts3, C, k=0., th=8, M=None, ol=3.0, rough=.35, wear=.25, down=(0, -1, 0)):
    """qalinlikli yassi qism (qanot, pat): pastki yuz, qirralar, ustki yuz"""
    P = np.array(pts3, float); Q = P+np.array(down, float)*th
    if M is not None: P = P@M[:3, :3].T+M[:3, 3]; Q = Q@M[:3, :3].T+M[:3, 3]
    a, b = R(*P), R(*Q); n = len(P); faces = [(b, ((Q-R.e)@R.fw).mean()+1, k-.5)]
    for i in range(n): j = (i+1) % n; faces.append((np.array([a[i], a[j], b[j], b[i]]), ((np.vstack([P[[i, j]], Q[[i, j]]])-R.e)@R.fw).mean(), k-.3))
    faces.append((a, ((P-R.e)@R.fw).mean()-th, k))
    for q, z, kk in sorted(faces, key=lambda f: -f[1]):
        if Polygon(q).area > 2: plate(cv, q, C, kk, ol=ol if len(q) > 4 or q is a else ol*.7, rough=rough, wear=wear if q is a else 0)
def seg(cv, a, b, r, C, M=None, cap=True):
    """sterjen / truba"""
    with R.at(M if M is not None else np.eye(4)): return tub(cv, a, b, r, C=C, w=2.4, cap=cap)
def ground_shadow(cv, cx, cz, rx, rz, a=.45, y=0.):
    q = R(*[(cx+rx*math.cos(t), y, cz+rz*math.sin(t)) for t in np.linspace(0, 6.283, 40)]); cv.drawPath(sp(q), pt('#05060a', a, 0, 18))
def line3(cv, pts3, w, c='#0c0e0a', a=1., M=None):
    P = np.array(pts3, float)
    if M is not None: P = P@M[:3, :3].T+M[:3, 3]
    ink(cv, R(*P), w, c, a, v=.15)
