"""Tana: ichida 3D suyak va bo'g'im, ustida har kadr yangidan chizilgan 2D siyoh rasm.
O'lchov: sm. X o'ngga, Y tepaga, Z tomoshabinga. Hamma narsa `CAM` orqali ko'rinadi, shuning uchun rakurs erkin."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'eshik'))
from ink import *
from ink import _noise
import cast as _c
eyes, brow = _c.eyes, _c.brow
V = lambda *a: np.array(a, float)
UP = V(0, 1, 0)
def nz(v): return v / max(np.linalg.norm(v), 1e-9)
def lerp(a, b, u): return a + (b - a) * u
def rot(v, ax, deg):
    a = math.radians(deg); ax = nz(ax); return v * math.cos(a) + np.cross(ax, v) * math.sin(a) + ax * np.dot(ax, v) * (1 - math.cos(a))
class Cam:
    def __init__(s, pos, tgt, fov=32, roll=0):
        s.pos = np.array(pos, float); s.b = nz(s.pos - np.array(tgt, float)); r = np.cross(UP, s.b)
        s.r = nz(r) if np.linalg.norm(r) > 1e-3 else V(1, 0, 0); s.u = np.cross(s.b, s.r); s.R = np.array([s.r, s.u, s.b]); s.f = 540 / math.tan(math.radians(fov / 2)); s.roll = roll; s.flat = None; s.tg = np.array(tgt, float)
    def v(s, P):
        P = np.atleast_2d(np.asarray(P, float))
        if s.flat is not None: P = P - s.flat * (np.maximum(P[:, 1:2], 0) / s.flat[1])
        return (P - s.pos) @ s.R.T
    def p(s, P): q = s.v(P); d = np.maximum(-q[:, 2:], 4); return np.c_[960 + s.f * q[:, :1] / d, 540 - s.f * q[:, 1:2] / d]
    def k(s, P): return s.f / np.maximum(-s.v(P)[:, 2], 4)
    def d(s, P): return float(np.mean(-s.v(P)[:, 2]))
    def hor(s): return 540 + s.f * math.tan(math.asin(np.clip(s.b[1], -.99, .99))) * -1
class G: cam = None; sun = nz(V(-.55, .75, .35)); shc = (104, 62, 110); rimc = (255, 232, 170); shade = .34; rim = .32; sil = None
def P2(P): return G.cam.p(P)
def fill(cv, path, col, s, w=1., shade=None, rim=None, deco=None, soft=1., am=1.):
    """siyoh shakl: s = 1 sm necha piksel"""
    if G.sil is not None: G.sil.append(path); return path
    st = min(6, max(1.6, s * .9)); p = rough(path, min(.9, .16 * s), st, s * .9 * soft); lw = LW[0] * w
    ink = tuple(.66 * a + .22 * b for a, b in zip(INK, col)); sx, sy = float(G.sun @ G.cam.r), float(G.sun @ G.cam.u); a_ = s * 1.7 * am
    if w: q = skia.Path(p); q.offset(-sx * lw * .5, sy * lw * .5); cv.drawPath(q, paint(ink, w=lw * .85))
    cv.drawPath(p, paint(col)); cv.save(); cv.clipPath(p, skia.ClipOp.kIntersect, True)
    if deco: deco(cv)
    sd = G.shade if shade is None else shade; rm = G.rim if rim is None else rim
    if sd: q = skia.Path(p); q.offset(sx * a_ * 1.5, -sy * a_ * 1.1); cv.save(); cv.clipPath(q, skia.ClipOp.kDifference, True); cv.drawPaint(paint(G.shc, sd, mode=MUL)); cv.restore()
    if rm: q = skia.Path(p); q.offset(-sx * a_ * .55, sy * a_ * .45); cv.save(); cv.clipPath(q, skia.ClipOp.kDifference, True); cv.drawPaint(paint(G.rimc, rm)); cv.restore()
    cv.restore()
    if w: cv.drawPath(p, paint(ink, w=lw * .8))
    return p
def ln(cv, P3, w=.7, c=INK, a=1., taper=True):
    if G.sil is None: stroke(cv, P2(P3), w, c, taper, a)
def ln2(cv, P, w=.7, c=INK, a=1.):
    if G.sil is None: stroke(cv, P, w, c, True, a)
def tube(P3, W, n=7, end=True):
    """o'zgaruvchan qalinlikdagi a'zo: nuqta + yarim qalinlik (sm)"""
    P3 = np.asarray(P3, float); q = np.c_[P2(P3), G.cam.k(P3) * np.asarray(W, float)]; fs = fsh(P3); q[:, 1] /= fs; c = cr(q, False, n); w = np.maximum(c[:, 2], .3); c = c[:, :2]
    d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True).clip(1e-6); N = np.c_[-d[:, 1], d[:, 0]]
    b = poly(np.r_[c + N * w[:, None], (c - N * w[:, None])[::-1]]); b = skia.Simplify(b) or b
    b = U(b, *[circ(a[:2], a[2]) for a in (q if end else q[:-1]) if a[2] > .5])
    if fs < 1: b.transform(skia.Matrix.Scale(1, fs))
    return b
def fsh(P):
    """soya yerda yotadi: qalinligi rakursga qarab yassilanadi"""
    if G.cam.flat is None: return 1.
    return float(np.clip(G.cam.pos[1] / max(np.mean(-G.cam.v(P)[:, 2]), 1), .06, 1))
def ball3(C, r): C = np.asarray(C, float); a = float(G.cam.k(C)[0]) * r; return circ(P2(C)[0], a, a * fsh(C))
def hull(P):
    h = cv2.convexHull(np.asarray(P, np.float32))[:, 0]; return poly(h)
AN = np.linspace(0, 2 * math.pi, 28, endpoint=False)
def ring(c, a, b): return c + np.cos(AN)[:, None] * a + np.sin(AN)[:, None] * b
SPH = np.array([(math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b)) for a in np.linspace(0, 6.28, 9) for b in (-1.2, -.5, .3, 1., 1.5)])
def cir2(C, r, n=16): p = P2(C)[0]; k = float(G.cam.k(C)[0]) * r; a = np.linspace(0, 6.283, n, endpoint=False); return np.c_[p[0] + np.cos(a) * k, p[1] + np.sin(a) * k * fsh(C)]
def ik3(S, H, a, b, pole):
    d = H - S; L = np.linalg.norm(d); u = nz(d)
    if L > a + b - .3: L = a + b - .3; H = S + u * L
    L = max(L, abs(a - b) + 1); x = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(a * a - x * x, 0)); m = pole - u * np.dot(pole, u); return S + u * x + nz(m) * h, H
def headvol(c, F, Uh, k, sx=1, sy=1):
    F = nz(F); L = nz(np.cross(Uh, F)); Uh = np.cross(F, L); A = np.array([L, -Uh, F]).T; cam = G.cam
    R = np.diag([1., -1, 1]) @ cam.R @ A; th = math.atan2(-R[0, 1], R[1, 1]) if np.hypot(R[0, 1], R[1, 1]) > .25 else 0
    c_, s_ = math.cos(th), math.sin(th); Q = np.array([[c_, s_, 0], [-s_, c_, 0], [0, 0, 1]]); v = Vol.__new__(Vol); v.R = Q @ R
    kk = float(cam.k(c)[0]) * k; v.M = np.array([[c_, -s_], [s_, c_]]) @ np.diag([sx * kk, sy * kk]); v.c = P2(c)[0]; v.k = kk; return v

# ============================ QO'L PANJASI ============================
FB = [(9.4, 3.3, 8.6), (9.9, 1.1, 9.6), (9.5, -1.1, 8.8), (8.6, -3.2, 6.9)]   # ko'rsatkich..jimjiloq: asosi (uzunasi, eni), uzunligi
def hand3(cv, W, d, n, t, curl, sp=.3, th=.3, col=None, s=1.16, back=None, nail=True):
    """W bilak, d barmoq yo'nalishi, n qo'l orqasi, t bosh barmoq tomoni. curl: 4 ta barmoq 0..1; sp yoyilish; th bosh barmoq 0 ochiq..1 yopiq"""
    k = float(G.cam.k(W)[0]); T = lambda a, b, c=0: W + (d * a + t * b + n * c) * s; it = []
    pal = [T(0, 1.9), T(0, -1.9), T(4, 3.6), T(4, -3.5), T(9.4, 3.7), T(9.9, 1.2), T(9.4, -1.4), T(8.4, -3.6)]; R = [2.1, 2.1, 2., 2., 1.75, 1.8, 1.75, 1.6]
    pp = hull(np.concatenate([cir2(q, r * s) for q, r in zip(pal, R)])); pd = G.cam.d(np.array(pal))
    vis = float(np.dot(n, G.cam.b))   # >0: qo'l orqasi ko'rinadi
    def palm():
        fill(cv, pp, col, k, .9)
        if G.sil is not None: return
        if vis > .2:
            for a, b, _ in FB: ln(cv, [T(a - 4.5, b * .75, 1.6), T(a - .8, b, 2)], .45, a=.55)
        elif vis < -.2:
            ln(cv, [T(8, 3, -1.5), T(6.6, 0, -1.8), T(7.2, -3, -1.5)], .5, a=.7); ln(cv, [T(6.5, 3.2, -1.5), T(4, 1.2, -2), T(1, 1.4, -1.6)], .5, a=.7)
    it.append((pd, palm))
    for i, (a, b, l) in enumerate(FB):
        c = curl[i]; an = b * sp * 5.2; base = T(a, b); D = nz(d * math.cos(math.radians(an)) + t * math.sin(math.radians(an))); P = [base - D * 1.2 * s, base]; q = base
        for f, g in ((.46, 82), (.30, 102), (.24, 62)): 
            D = rot(D, np.cross(n, D), 0) if 0 else nz(D * math.cos(math.radians(g * c)) - nz(np.cross(np.cross(D, n), D)) * math.sin(math.radians(g * c)))
            ax = nz(np.cross(np.cross(D, n), D)); q = q + D * l * f * s; P.append(q)
        P = np.array(P); w = np.array([1.75, 1.72, 1.55, 1.42, 1.05]) * s * (.9 if i == 3 else 1)
        def fin(P=P, w=w, c=c):
            fill(cv, tube(P, w, 5), col, k, .85, am=.55)
            if G.sil is None:
                cv.drawPath(ball3(P[1] + (P[0] - P[1]) * .5, 1.45 * s), paint(col))
                if vis > 0:
                    for j in (2, 3): 
                        o = nz(np.cross(P[j] - P[j - 1], G.cam.b)); ln(cv, [P[j] - o * .9 * s, P[j] + o * .9 * s], .42, a=.7)
        it.append((G.cam.d(P[2:]) , fin))
    a0 = T(2.2, 2.6); D = nz(d * lerp(.45, .80, th) + t * lerp(1.05, .12, th) - n * lerp(.1, .62, th)); a1 = a0 + D * 4.6 * s; D2 = nz(D + d * .35 - t * lerp(.0, .75, th) - n * .25 * th); a2 = a1 + D2 * 3.6 * s; D3 = nz(D2 - t * .5 * th + d * .1); a3 = a2 + D3 * 2.9 * s; TP = np.array([a0, a1, a2, a3])
    def thumb(): 
        fill(cv, tube(TP, np.array([2.3, 1.95, 1.75, 1.25]) * s, 5), col, k, .85, am=.55)
        if G.sil is None: cv.drawPath(ball3(a0 + (a1 - a0) * .1, 1.95 * s), paint(col))
    it.append((G.cam.d(TP[1:]), thumb))
    for _, f in sorted(it, key=lambda q: -q[0]): f()

# ============================ YO'LOVCHI ============================
SK = hx('b97a52'); SKL = hx('d39a70'); ROBE = hx('3f6f8a'); ROBD = hx('2f5670'); SASH = hx('a8412c'); PANT = hx('d8c39a'); CLO = hx('f3e8d0'); FELT = hx('a9713f'); BEARD = hx('3b2a2c'); LEA = hx('6b4028')
M0 = dict(x=0, z=0, h=91, yaw=0, pf=0, ps=0, pp=0, pr=0, pt=0, bp=4, br=0, bt=0, hy=0, hp=0, hr=0, brt=0, br_=0,
          rf=2, ru=-52, rs=25, lf=2, lu_=-52, ls=25, rsh=0, lsh=0, rsf=0, lsf=0, rw=0, rX=0, rY=0, rZ=0, lw=0, lX=0, lY=0, lZ=0,
          rwx=0, rwr=0, rwd=0, lwx=0, lwr=0, lwd=0, rc=.3, lc=.3, rsp=.3, lsp=.3, rth=.35, lth=.35, rel=0, lel=0,
          ff=0, fu=0, fs=9, fp=0, gf=0, gu=0, gs=9, gp=0, fy=8, gy=8, fko=.12, gko=.12, walk=0, ph=0, st=46, lift=9, arm=1, wx=0, wz=0,
          bi=0, bo=0, bb=4, lu=.22, ll=.12, lt=0, sadl=0, gx=0, gy_=0, ps_=1, es=1, mo=0, sm=0, mw=1, puck=0, ba=0, las=0, wet=0, dry=1, hat=1, sweat=0, sq=1, wetb=0, tl=0)
def gait(ph, st, lift):
    ph %= 1; s = .6
    if ph < s: u = ph / s; return st * (.5 - u), 0., lerp(-14, 0, min(1, u / .15)) if u < .15 else (38 * max(0, (u - .62) / .38) ** 1.6)
    u = (ph - s) / (1 - s); return st * (-.5 + u * u * (3 - 2 * u)), lift * math.sin(math.pi * u) ** .9, lerp(38, -14, u ** .8)
class Man:
    def __init__(s, p):
        p = {**M0, **p}; s.p = p; y = math.radians(p['yaw']); F = V(math.sin(y), 0, math.cos(y)); L = V(math.cos(y), 0, -math.sin(y)); s.F, s.L = F, L; O = V(p['x'], 0, p['z'])
        w = p['walk']; g = [gait(p['ph'] + o, p['st'], p['lift']) for o in (0, .5)]; c2 = math.cos(4 * math.pi * p['ph'] - .9); c1 = math.sin(2 * math.pi * (p['ph'] - .05))
        pel = O + F * p['pf'] + L * (p['ps'] - w * 2.6 * c1) + UP * (p['h'] - w * 2.2 * c2); pt = p['pt'] + w * 7 * math.cos(2 * math.pi * p['ph']); s.pel = pel
        def fr(yw, pit, rl):
            f = rot(F, UP, yw); l = rot(L, UP, yw); u = rot(UP, l, pit); f = rot(f, l, pit); u = rot(u, f, rl); l = rot(l, f, rl); return f, l, u
        A = fr(pt, p['pp'], p['pr'] + w * 3 * c1); B = fr((pt + p['bt']) * .5, lerp(p['pp'], p['bp'], .55), p['br'] * .5); C_ = fr(p['bt'] - w * 6 * math.cos(2 * math.pi * p['ph']), p['bp'] + w * 1.5 * c2, p['br'] - w * 2 * c1); s.A, s.B, s.C = A, B, C_
        br = 1 + .03 * p['br_']; wa = pel + A[2] * 13; ch = wa + B[2] * 20; nk = ch + C_[2] * 21; s.wa, s.ch, s.nk = wa, ch, nk
        s.rings = [(nk + C_[2] * 1, C_[1] * 7.5, C_[0] * 6.5), (nk - C_[2] * 5, C_[1] * 18.5, C_[0] * 8.5 * br), (nk - C_[2] * 17, C_[1] * 16.6, C_[0] * 11.5 * br), (wa + B[2] * 2, B[1] * 13.6, B[0] * 9.6), (pel - A[2] * 1, A[1] * 15.6, A[0] * 11)]
        # oyoqlar: o'ng (f), chap (g)
        s.leg = {}
        for sg, k, G_ in ((-1, 'f', g[0]), (1, 'g', g[1])):
            hip = pel + A[1] * sg * 8.8 - A[2] * 4; fo = lerp(p[k + 'f'], G_[0], w); fu = lerp(p[k + 'u'], G_[1], w); pit = lerp(p[k + 'p'], G_[2], w); a = math.radians(p[k + 'y'] * sg); fd = nz(F * math.cos(a) + L * math.sin(a))
            ball = O + F * fo + L * (sg * lerp(p[k + 's'], 6.5, w) + (0)) + UP * (fu + 2.2); q = math.radians(pit); back = nz(-fd * math.cos(q) + UP * math.sin(q)); nn = nz(fd * math.sin(q) + UP * math.cos(q)); ank = ball + back * 12.5 + nn * 6.2
            kn, a2 = ik3(hip, ank, 43, 42, F + L * sg * p[k + 'ko'] * 1.6 + UP * .05); ball = ball + (a2 - ank); s.leg[sg] = dict(hip=hip, kn=kn, ank=a2, ball=ball, back=back, nn=nn, fd=fd, pit=pit, side=nz(np.cross(UP, fd)))
        # etak
        T = lambda q: (s.leg[-1]['hip'] + (s.leg[-1]['kn'] - s.leg[-1]['hip']) * q, s.leg[1]['hip'] + (s.leg[1]['kn'] - s.leg[1]['hip']) * q)
        lag = V(p['wx'], 0, p['wz']); 
        for q, r, b, lg in ((.45, 10.8, 11.5, .4), (.93, 11.5, 13.5, 1.)):
            a_, b_ = T(q); td = nz((s.leg[-1]['kn'] - s.leg[-1]['hip']) + (s.leg[1]['kn'] - s.leg[1]['hip'])); sd = A[1]; f2 = nz(np.cross(sd, td)) * -1; f2 = f2 if np.dot(f2, A[0] + A[2] * .3) > 0 else -f2
            hw = abs(np.dot(b_ - a_, sd)) / 2 + r; hb = b + abs(np.dot(b_ - a_, f2)) / 2; s.rings.append(((a_ + b_) / 2 + lag * lg, sd * hw, f2 * hb))
        s.T = T; s.lag = lag
        # qo'llar
        sw = math.cos(2 * math.pi * p['ph']) * w * p['arm']; s.arm = {}
        for sg, k, sh, h in ((-1, 'r', p['rsh'], ('rf', 'ru', 'rs')), (1, 'l', p['lsh'], ('lf', 'lu_', 'ls'))):
            S = nk + C_[1] * sg * 17.2 - C_[2] * (6 - sh) + C_[0] * p[k + 'sf']; H = nk + F * (p[h[0]] - sg * sw * 15) + UP * (p[h[1]] + abs(sw) * 3) + L * sg * p[h[2]]
            if p[k + 'w'] > 0: Q = V(p[k + 'X'], p[k + 'Y'], p[k + 'Z']); H = lerp(H, Q - nz(Q - S) * p.get('gr', 8.5), p[k + 'w'])
            pole = nz(-UP * .75 - F * .55 + L * sg * (.35 + p[k + 'el'])); E, H = ik3(S, H, 29, 27, pole); u = nz(H - E); o = L * sg; n = o - u * np.dot(o, u); n = nz(n) if np.linalg.norm(n) > .12 else nz(UP * 1. - u * np.dot(UP, u))
            t = nz(np.cross(u, n)) * sg; n = rot(n, u, -sg * p[k + 'wr']); t = rot(t, u, -sg * p[k + 'wr']); ax = t; d = rot(u, ax, sg * -p[k + 'wx']); n = rot(n, ax, sg * -p[k + 'wx']); d2 = rot(d, n, p[k + 'wd'] * sg); t = rot(t, n, p[k + 'wd'] * sg)
            s.arm[sg] = dict(S=S, E=E, W=H, d=d2, n=n, t=t, u=u, pc=H + d2 * 8 - n * 3)
        hf = rot(F, UP, p['hy']); hl = rot(L, UP, p['hy']); hf = rot(hf, hl, p['hp']); hu = rot(rot(UP, hl, p['hp']), hf, p['hr']); s.hf, s.hu = hf, hu
        s.hc = nk + C_[2] * 7 + nz(C_[2] + UP * .8) * 4 + hu * 10 + hf * 2.5
        s.items = []
    def surf(s, h, a):
        """ko'ylak yuzasi: h halqa raqami (kasr), a burchak (0 = old)"""
        i = min(int(h), len(s.rings) - 2); u = h - i; q = [lerp(x, y, u) for x, y in zip(s.rings[i], s.rings[i + 1])]; return q[0] + q[1] * math.sin(a) + q[2] * math.cos(a), nz(q[1] * math.sin(a) + q[2] * math.cos(a))
    def see(s, h, a): P, n = s.surf(h, a); return np.dot(n, nz(G.cam.pos - P)) > .08, P
    def draw(s, cv, extra=()):
        """extra: [(chuqurlik, fn)]: qo'ldagi narsalar"""
        p, cam = s.p, G.cam; it = list(extra); k0 = float(cam.k(s.pel)[0])
        td = cam.d(np.array([s.pel, s.nk])); ld = {q: cam.d(np.array([s.leg[q]['hip'], s.leg[q]['kn'], s.leg[q]['ank']])) for q in (-1, 1)}
        for sg in (-1, 1): it.append((max(ld[sg], td + 1 + (ld[sg] > ld[-sg])), lambda sg=sg: s.dleg(cv, sg)))
        if p['hat'] == 1: it.append((cam.d(s.nk - s.C[0] * 14 + UP * 4) + (70 if np.dot(s.hf, cam.b) > .1 else -6), lambda: s.tail(cv)))
        it.append((td, lambda: s.dtorso(cv)))
        for sg in (-1, 1):
            a = s.arm[sg]; it.append((min(cam.d(np.array([a['S'], a['E']])), 1e9) - (3 if cam.d(a['S']) < cam.d(s.nk) else -6), lambda a=a, sg=sg: s.dupper(cv, sg))); dd = cam.d(np.array([a['E'], a['W'], a['W'] + a['d'] * 9])); it.append((dd - 5, lambda a=a, sg=sg: s.dfore(cv, sg)))
        it.append((cam.d(s.hc) - (2 if np.dot(s.hc - s.nk, cam.b) > -4 else -8), lambda: s.dhead(cv)))
        for _, f in sorted(it, key=lambda q: -q[0]): f()
    def dleg(s, cv, sg):
        l = s.leg[sg]; h, k, a = l['hip'], l['kn'], l['ank']; q = float(G.cam.k(k)[0]); b, bk, nn, fd, sd = l['ball'], l['back'], l['nn'], l['fd'], l['side']; toe = fd if l['pit'] > 0 else -bk
        # panja: tovon, oshiq, barmoqlar, sandal
        heel = a + bk * 3.6 - nn * 5.4; tip = b + toe * 6.2; near = cv
        sole = [heel - nn * 1.4, heel - nn * 1.4 + sd * 2.6, heel - nn * 1.4 - sd * 2.6, b - UP * 1.2 + sd * 4.4, b - UP * 1.2 - sd * 4.4]; so = U(hull(np.concatenate([cir2(x, 1.2) for x in sole])), hull(np.concatenate([cir2(x, 1.1) for x in (b - UP * 1.2 + sd * 4.2, b - UP * 1.2 - sd * 4.2, tip - UP * 1.2 + toe * 1.8 + sd * 2.5, tip - UP * 1.2 + toe * 1.8 - sd * 2.5)])))
        fill(cv, so, LEA, q, .9)
        for i in sorted(range(5), key=lambda i: -G.cam.d(b + sd * (i - 2) * 1.9)):
            z = (i - 2) * 1.9; c = b + toe * (6.1 - abs(i - (1.2 if sg > 0 else 2.8)) * .55 - .4) + sd * z + UP * .1; fill(cv, tube([b + sd * z * .9 + toe * 2, c], [1.5, 1.35 if abs(z) < 3 else 1.5]), SK, q, .7, am=.5)
        ft = U(hull(np.concatenate([cir2(x, r) for x, r in ((heel, 3.1), (a, 3.3), (b + sd * 2.6 - toe * 3, 2.2), (b - sd * 2.6 - toe * 3, 2.2))])), hull(np.concatenate([cir2(x, r) for x, r in ((a - nn * 2 - bk * 3, 2.6), (b + sd * 3 + toe * 1.5, 1.7), (b - sd * 3 + toe * 1.5, 1.7), (b - toe * 2, 2.6))]))); fill(cv, ft, SK, q, .9)
        for u in (.0, .45): ln(cv, [b + sd * 4 + toe * (.8 - u * 9), b + nn * (2.4 + u * 4) + toe * (1 - u * 9), b - sd * 4 + toe * (.8 - u * 9)], 2., LEA, taper=False)
        sh = nz(a - k); calf = -(l['fd'] - sh * np.dot(l['fd'], sh)); calf = nz(calf)
        fill(cv, tube([k, k + sh * 10 + calf * 1.6, k + sh * 19 + calf * 1.5, k + sh * 32, a, a - nn * 1.5], [5.2, 5.4, 4.7, 3.2, 3.2, 3.]), SK, q, .95)
        for o in (-1, 1): 
            m = a + sd * o * 2.7
            if np.dot(sd * o, G.cam.b) > .2: ln(cv, [m + UP * 1.4 + fd, m + fd * 1.6 - UP * .6, m - UP * 1.4], .55)
        ln(cv, [k + sh * 14 + calf * 4, k + sh * 22 + calf * 3, k + sh * 34 + calf * 1.8], .45, a=.5)
        # keng shim, tizzada buklanadi
        fu = 9.4 - 1.2 * s.p['walk']; e = k + sh * 21; w_ = s.lag * .5; bend = 1 - np.dot(nz(k - h), sh)
        def dc(v):
            f = nz(l['fd']); 
            for z in (.55, .75): ln(v, [h + (k - h) * z - f * 7, h + (k - h) * (z + .08), h + (k - h) * (z + .16) + f * 6], .5, a=.55)
            ln(v, [k - f * 6, k + sh * 3, k + sh * 5 + f * 7], .6, a=.7); ln(v, [k + sh * 14 - f * 7 + w_, k + sh * 17, k + sh * 15 + f * 6 + w_], .5, a=.5)
        o1 = nz(np.cross(sh, l['fd'])); o2 = np.cross(sh, o1); fill(cv, U(tube([h, h + (k - h) * .5, k - sh * 1, k + sh * 10 + w_ * .4, e - sh * 3 + w_], [10, 9.6, 8. + bend * .8, 8., 8.4], end=False), hull(np.r_[P2(ring(e - sh * 4 + w_, o1 * 8.3, o2 * 8.3)), P2(ring(e + w_, o1 * 8.8, o2 * 8.8))])), PANT, q, 1., deco=dc)
    def dtorso(s, cv):
        k = float(G.cam.k(s.ch)[0]); R = [P2(ring(*r)) for r in s.rings]; a1, b1 = s.T(.45); a2, b2 = s.T(.93)
        c1 = [cir2(a1 + s.lag * .3, 10.5), cir2(b1 + s.lag * .3, 10.5)]; c2 = [P2(ring(a2 + s.lag, s.rings[6][1] * .0 + nz(s.rings[6][1]) * 11.5, nz(s.rings[6][2]) * 12.5)), P2(ring(b2 + s.lag, nz(s.rings[6][1]) * 11.5, nz(s.rings[6][2]) * 12.5))]
        path = U(hull(np.r_[R[0], R[1]]), hull(np.r_[R[1], R[2]]), hull(np.r_[R[2], R[3]]), hull(np.r_[R[3], R[4]]), hull(np.r_[R[4], *c1]), hull(np.r_[c1[0], c1[1], c2[0], c2[1]]))
        def dc(v):
            def L_(pts, w, c=INK, a=1., tp=True):
                q = [s.see(h, z) for h, z in pts]
                if sum(x[0] for x in q) >= max(2, len(q) * .6): ln(v, [x[1] for x in q], w, c, a, tp)
            for z in np.arange(-3.0, 3.1, .5):           # etak qatlari
                L_([(4.1, z), (4.7, z + .05), (5.4, z + .12), (6, z + .14)], .9, a=.42)
            for z in (-2.4, -1.5, -.7, .7, 1.5, 2.4): L_([(3.0, z), (2.6, z * .9), (2.2, z * .75 + .15)], .7, a=.5); L_([(2.0, z), (1.6, z + .1), (1.25, z + .25)], .5, a=.3)
            for z in np.arange(-3.1, 3.2, .35): L_([(5.86, z), (5.86, z + .18), (5.86, z + .36)], 2.2, ROBD, .9, False)
            L_([(1.0, .05), (1.6, .04), (2.2, .02), (3, 0)], 1.1, a=.8); L_([(3.6, .25), (4.6, .22), (6, .3)], 1.2, a=.8)
            q = [s.see(h, z) for h, z in ((.2, -.75), (1.35, 0), (.2, .75))]   # yoqa ochig'i
            if all(x[0] for x in q[1:2]): v.drawPath(poly(P2([x[1] for x in q])), paint(SK)); ln(v, [q[0][1], q[1][1]], 1.3); ln(v, [q[2][1], q[1][1]], 1.3); 
            g = [s.see(h, z) for h, z in ((4.8, .9), (4.8, 1.4), (5.35, 1.4), (5.35, .9))]
            if all(x[0] for x in g): v.drawPath(poly(P2([x[1] for x in g])), paint(hx('7d93a0'))); [ln(v, [g[i][1], g[(i + 1) % 4][1]], .7) for i in range(4)]     # yamoq
            if s.p['wetb']: v.drawPath(ball3(s.surf(1.6, 0)[0], 15), paint(ROBD, .75 * s.p['wetb'], blur=k * 2))
        fill(cv, path, ROBE, k, 1.1, deco=dc, am=1.6)
        c, a, b = s.rings[3]; r1 = P2(ring(c - s.B[2] * 2.8, a * 1.07, b * 1.1)); r2 = P2(ring(c + s.B[2] * 2.8, a * 1.05, b * 1.08)); 
        def ds(v):
            for o in (-1.2, .9): 
                q = ring(c + s.B[2] * o, a * 1.09, b * 1.12); f = [x for x, y in zip(q, AN) if np.dot(x - c, G.cam.b) > 0]
                if len(f) > 5: f = sorted(f, key=lambda x: P2(x)[0][0]); ln(v, f[::3], .6, a=.6)
        fill(cv, hull(np.r_[r1, r2]), SASH, k, .95, deco=ds)
        ok, kn = s.see(3.3, .75)
        if ok:
            g = s.lag * .8; fill(cv, tube([kn, kn - UP * 9 + g * .5, kn - UP * 19 + g], [1.6, 2.4, 3.1]), SASH, k, .8); fill(cv, tube([kn, kn - UP * 7 + s.L * 3 + g * .4, kn - UP * 14 + s.L * 4 + g], [1.6, 2.2, 2.8]), SASH, k, .8); fill(cv, ball3(kn, 2.7), SASH, k, .8)
        # bo'yin
    def dneck(s, cv):
        k = float(G.cam.k(s.nk)[0]); a, b = s.nk - s.C[2] * 1 + s.C[0] * 1, s.hc - s.hu * 5 - s.hf * 1.5; fill(cv, tube([a, lerp(a, b, .5), b], [5.7, 5., 5.3]), SK, k, .9, shade=.42)
        if G.sil is None and np.dot(s.C[0], G.cam.b) > -.2:
            m = lerp(a, b, .45) + s.C[0] * 5; m = m + UP * s.p.get('adam', 0) * 2.2; ln(cv, [m + UP * 1.6 + s.L * .8, m + s.C[0] * .8, m - UP * 1.6 + s.L * .8], .8)
            for o in (-1, 1): ln(cv, [lerp(a, b, .9) + s.L * o * 4 + s.C[0] * 1, a + s.L * o * 2 + s.C[0] * 5.5], .5, a=.5)
    def dupper(s, cv, sg):
        a = s.arm[sg]; k = float(G.cam.k(a['E'])[0]); S, E, W = a['S'], a['E'], a['W']; u, f = nz(E - S), a['u']; bend = 1 - np.dot(u, f); o = nz(np.cross(u, G.cam.b))
        def dc(v):
            for z in (.35, .55, .75): c = S + (E - S) * z; ln(v, [c - o * 6, c + u * 1.6, c + o * 5 - u * 1], .5, a=.5)
            ln(v, [E - o * 6, E + u * 1.5, E + o * 6], .7, a=.7)
        fill(cv, tube([S + (s.nk - S) * .12, S + u * 6, S + u * 18, E - u * 1, E + f * 5], [6.4, 7.0, 6.5, 6.0 + bend * .5, 5.6], end=False), ROBE, k, 1.05, deco=dc)
        if G.sil is None: cv.drawPath(tube([S + s.C[2] * .5 + (s.nk - S) * .22, S + u * 3 + (s.nk - S) * .10], [5.2, 4.6]), paint(ROBE))
    def dfore(s, cv, sg):
        a = s.arm[sg]; p = s.p; k_ = 'r' if sg < 0 else 'l'; k = float(G.cam.k(a['W'])[0]); E, W, f, n, t = a['E'], a['W'], a['u'], a['n'], a['t']; c = p.get(k_ + 'cs') or [min(1, max(0, p[k_ + 'c'] * (1 + (i - 1.5) * .10))) for i in range(4)]
        def H(): hand3(cv, W, a['d'], a['n'], a['t'], c, p[k_ + 'sp'], p[k_ + 'th'], SK, back=1)
        def A():
            def dc(v): 
                o = nz(np.cross(f, G.cam.b)); ln(v, [E + f * 8 + o * 1.5, E + f * 14 + o * .5, E + f * 21], .5, a=.5); ln(v, [W - f * 6 - o * 1.2, W - f * 1 - o * .8], .4, a=.5)
            fill(cv, tube([E + f * 5, E + f * 8, E + f * 13, E + f * 21, W + f * .5], [4.2, 4.7, 4.4, 3.1, 2.75]), SK, k, .95, deco=dc)
            if G.sil is None: 
                b = W - f * 1.5 - t * 2.1
                if np.dot(-t, G.cam.b) > -.3: ln(cv, [b + f * 1.2, b - t * .5, b - f * 1.4], .5)
            o1 = nz(np.cross(f, UP + V(.1, 0, .2))); o2 = np.cross(f, o1); fill(cv, hull(np.r_[P2(ring(E + f * 1.6, o1 * 6.4, o2 * 6.4)), P2(ring(E + f * 7.6, o1 * 6.7, o2 * 6.7))]), ROBE, k, .95)
            if np.dot(f, G.cam.b) > .25: cv.drawPath(hull(P2(ring(E + f * 7.6, o1 * 5.6, o2 * 5.6))), paint(ROBD)); fill(cv, tube([E + f * 6, E + f * 13, E + f * 21, W + f * .5], [4.6, 4.4, 3.1, 2.75]), SK, k, .9)
        if G.cam.d(W + a['d'] * 8) > G.cam.d(E) + 6: H(); A()
        else: A(); H()
    # ---- bosh ----
    def dhead(s, cv):
        p = s.p; k = float(G.cam.k(s.hc)[0]); s.dneck(cv)
        if G.sil is not None: G.sil.append(hull(P2(np.r_[SPH * 12 + s.hc, SPH * (13 if p['hat'] == 1 else 9) + s.hc + UP * (13 if p['hat'] else 2)]))); return
        v = headvol(s.hc, s.hf, s.hu, .275, 1, p['sq']); s.v = v; F = v.z((0, 0, 1)); jd = p['mo'] * 17
        f = lambda path, col, w=1., **q: fill(cv, path, col, k, w, **q)
        def ear(q):
            f(v.e((q * 41, 4, -5), (8, 15, 11)), SK, .9)
            if abs(v.z((q, 0, 0))) > .3: ln2(cv, v.p([(q * 46, -5, -2), (q * 49, 3, -9), (q * 45, 13, -4)]), .6)
        es = [q for q in (-1, 1) if v.z((q * 41, 4, -5)) < 12]
        for q in es: ear(q)
        back = p['hat'] and v.z((0, -55, 0)) < -14
        if back: s.turban(cv, v, k)
        H = U(v.e((0, -22, -4), (40, 43, 47)), v.e((0, 10, 6), (35, 36, 36)), v.e((0, 34 + jd * .7, 10), (24, 26, 28)), v.e((25, 8, 22), (12, 11, 14)), v.e((-25, 8, 22), (12, 11, 14)))
        f(H, SK, 1.1, am=1.5)
        if not p['hat']:   # sallasiz: oqish tepa, qirilgan soch
            cv.save(); cv.clipPath(H, skia.ClipOp.kIntersect, True); cv.drawPath(v.e((0, -44, -10), (43, 25, 46)), paint(hx('dcae88'), .85, blur=k * .3)); r = np.random.default_rng(3)
            for _ in range(70):
                a, b = r.uniform(-3.1, 3.1), r.uniform(.15, 1.15); q = (math.sin(a) * math.cos(b) * 40, -22 - math.sin(b) * 43, -4 + math.cos(a) * math.cos(b) * 47)
                if v.z(q) > v.z((0, -22, -4)) and v.p(q)[0][1] < 1e9: cv.drawPath(circ(v.p(q)[0], v.k * .7), paint((92, 66, 64), .5))
            cv.restore()
        if F > -.5:
            B = U(v.e((0, 44 + jd, 12), (27, 23, 27)), *[v.e((q * 31, 24 + jd * .3, 4), (9, 25, 17)) for q in (-1, 1)], v.e((0, 36 + jd * .8, 24), (25, 20, 18)), limb(v.p([(0, 56 + jd, 26), (1, 68 + jd, 24), (3, 78 + jd, 19)]), [13 * v.k, 8 * v.k, 1.5 * v.k]))
            B = D(B, v.e((0, 8, 34), (27, 22, 34))); f(B, BEARD, .95, rim=.18)
            for a, b in ((-18, 50), (-9, 60), (2, 66), (11, 58), (20, 48)):
                if v.z((a, b, 30)) > 4: ln2(cv, v.p([(a, b - 9 + jd, 37), (a * .95, b + jd, 36), (a * .8, b + 9 + jd, 30)]), .6, (150, 132, 128))
        else: ln2(cv, v.p([(-22, 26, -34), (0, 30, -40), (22, 26, -34)]), .6)
        for q in (-1, 1):
            if q not in es: ear(q)
        if F > -.1:
            for q in (-1, 1):
                if v.z((q * 27, 16, 34)) > 12:
                    c = v.p((q * 27, 14 - p['sm'] * 4, 36))[0]; cv.save(); cv.clipPath(H, skia.ClipOp.kIntersect, True); cv.drawPath(circ(c, 11 * v.k), paint((206, 84, 60), .30, blur=5 * v.k)); cv.restore(); ln2(cv, v.p([(q * 32, 8, 34), (q * 29, 17, 36), (q * 24, 25, 38)]), .6, a=.6)
            s.mouth(cv, v, k, jd); side = F < .5
            def nose(): f(U(v.e((0, -7, 41), (6.5, 16, 8)), v.e((0, 5, 50), (8.5, 14, 12)), v.e((0, 15, 50), (9.5, 8, 12)), v.e((8, 16, 44), (6, 6, 8)), v.e((-8, 16, 44), (6, 6, 8))), hx('ad6a45'), 1., am=.8)
            E_ = lambda o=0: eyes(cv, v, 15.5, -8, 35, 13, 15.5, dict(p, gy=p['gy_'], ps=p['ps_'], only=o), SK, 5.1, iris=hx('6b4326'))
            if F < .72: nr = 1 if v.z((1, 0, 0)) > v.z((-1, 0, 0)) else -1; (E_(-nr) if F > .35 else 0); nose(); E_(nr); side = 1
            else: E_()
            for q in (-1, 1):
                if v.z((q * 16, 6, 40)) > 12: ln2(cv, v.p([(q * 7, 9 - p['ll'] * 5, 43), (q * 16, 12 - p['ll'] * 5, 42), (q * 26, 6 - p['ll'] * 5, 34)]), .65); ln2(cv, v.p([(q * 30, -9, 32), (q * 36, -10 - p['sm'] * 3, 24)]), .5); ln2(cv, v.p([(q * 30, -5, 32), (q * 36, -3 - p['sm'] * 2, 24)]), .5)
                if v.z((q * 18, 20, 44)) > 12: ln2(cv, v.p([(q * 12, 16, 46), (q * (20 + p['sm'] * 3), 22 - p['sm'] * 3, 43), (q * (25 + p['sm'] * 3), 31 - p['sm'] * 4, 36)]), .7)
            if not p['hat']:
                for q in ((0, 6, 12) if p['bi'] > 6 else (4,)): ln2(cv, v.p([(-18, -34 - q, 40), (0, -37 - q - p['bi'] * .2, 43), (18, -34 - q, 40)]), .5, a=.7)
            if p['lt'] > .25 or p['bi'] < -3:
                for q in (-3, 3): ln2(cv, v.p([(q, -24, 44), (q * .7, -15, 47)]), .7)
            if not side: nose()
            for q in (-1, 1): brow(cv, v, q, 5, 30, -26, 43, p['bi'], p['bo'], p['bb'], 6.6, BEARD, p['ba'])
            for i in range(int(p['sweat'])):
                q = [(-34, -14, 22), (30, 4, 32), (-26, 12, 36)][i % 3]
                if v.z(q) > 5: c = v.p(q)[0] + [0, (BOIL[0] * 1.3 + i * 5) % 12 * v.k]; cv.drawPath(circ(c, 2.2 * v.k, 3.4 * v.k), paint((226, 240, 244), .9)); cv.drawPath(circ(c, 2.2 * v.k, 3.4 * v.k), paint(INK, .5, w=1))
        if p['hat'] and not back: s.turban(cv, v, k)
    def mouth(s, cv, v, k, jd):
        p = s.p; mw = 13 * p['mw'] * (1 - .45 * p['puck']) + p['sm'] * 5; my = 33 + jd * .25; sm = p['sm']; o = p['mo'] * 22; lip = hx('9a5a48')
        def tash(q): return limb(v.p([(q * 1, 24, 50), (q * 13, 26 - sm * 2, 48), (q * 25, 34 - sm * 7, 38), (q * (31 + sm * 3), 43 - sm * 12, 28)]), [5.5 * v.k, 7.5 * v.k, 5.5 * v.k, 1.2 * v.k])
        if o > 1 or sm > .35:
            o2 = o + max(0, sm) * 4; M = [(-mw, my - sm * 6, 37), (0, my - 3, 45), (mw, my - sm * 6, 37), (mw * .7, my + o2 * .75, 41), (0, my + o2 + 1, 43), (-mw * .7, my + o2 * .75, 41)]; q = blob(v.p(M)); fill(cv, q, (84, 26, 34), k, .8, shade=0, rim=0)
            cv.save(); cv.clipPath(q, skia.ClipOp.kIntersect, True); cv.drawPath(blob(v.p([(-mw, my - 9, 40), (0, my - 6, 45), (mw, my - 9, 40), (mw * .8, my + 2.5, 43), (0, my + 3.5, 45), (-mw * .8, my + 2.5, 43)])), paint(WH2)); 
            cv.drawPath(circ(v.p((0, my + o2 + 3 - p['tl'] * 6, 43))[0], 9 * v.k, (7 + p['tl'] * 5) * v.k), paint((206, 104, 100))); cv.restore()
            if p['tl'] > .3: fill(cv, limb(v.p([(0, my + o2 * .5, 44), (0, my + o2 + 5 * p['tl'], 50)]), [6.5 * v.k, 6 * v.k]), (212, 112, 106), k, .7)
        else: ln2(cv, v.p([(-mw, my + 1 - sm * 5, 38), (0, my, 45), (mw, my + 1 - sm * 5, 38)]), 1.)
        lo = my + o + max(0, sm) * 4 * (o > 1 or sm > .35)
        P = [(-mw * .55, lo + 1.5, 42), (0, lo + 2.5, 45), (mw * .55, lo + 1.5, 42)]
        cv.drawPath(limb(v.p(P), [1.3 * v.k, 2.5 * v.k, 1.3 * v.k]), paint(hx('c98a74') if p['dry'] else lip)); 
        if p['dry']: 
            for a in (-4, 1, 5): ln2(cv, v.p([(a, lo + .5, 45), (a + .5, lo + 4, 45)]), .35)
        ln2(cv, v.p([(-6, lo + 6, 43), (0, lo + 7, 45), (6, lo + 6, 43)]), .5, a=.7)
        hs = [q for q in (-1, 1) if v.z((q * 14, 27, 46)) > 4]
        if hs: 
            fill(cv, U(*[tash(q) for q in hs]), BEARD, k, .9, rim=.18)
            for q in hs: ln2(cv, v.p([(q * 6, 25, 53), (q * 16, 29 - sm * 3, 48), (q * 25, 36 - sm * 7, 38)]), .5, (150, 132, 128))
    def tail(s, cv):
        if s.p['hat'] != 1: return
        a = s.hc - s.hf * 13 + s.hu * 8 + nz(np.cross(s.hu, s.hf)) * 3; g = s.lag * 1.3; k = float(G.cam.k(a)[0])
        s._tail = lambda: fill(cv, tube([a, a - UP * 9 - s.hf * 4 + g * .3, a - UP * 21 - s.hf * 4 + g, a - UP * 32 - s.hf * 2 + g * 1.8], [2.4, 3.6, 4.2, 4.8]), CLO, k, .9)
        s._tail()
    def turban(s, cv, v, k):
        a = AN; 
        if s.p['hat'] == 1:
            tp = np.c_[np.cos(a) * 30, np.full(28, -66), np.sin(a) * 32 - 3]; t2 = np.c_[np.cos(a) * 15, np.full(28, -98), np.sin(a) * 16 - 3]; fill(cv, U(v.hull(np.r_[tp, t2]), v.e((0, -96, -3), (15, 9, 16))), FELT, k, 1.)
            def dc(cv2):
                for y0, y1, z0, z1 in ((-40, -62, -1.5, 1.2), (-50, -70, -1.4, 1.4), (-36, -50, -1.2, 1.6), (-60, -46, -1.5, 1.3), (-68, -56, -1.2, 1.5)):
                    for off in (0, 3.14):
                        q = [(math.sin(z + off) * 54, lerp(y0, y1, (z - z0) / (z1 - z0)), math.cos(z + off) * 56 - 2) for z in np.linspace(z0, z1, 7)]; q = [w for w in q if v.z(w) > v.z((0, -52, -4))]
                        if len(q) > 3: ln2(cv2, v.p(q), .8, a=.6)
            f = U(v.e((0, -46, -4), (50, 13, 53)), v.e((0, -58, -4), (48, 14, 51)), v.e((3, -67, -5), (39, 11, 42))); fill(cv, f, CLO, k, 1.1, deco=dc, am=1.6)
        else: 
            tp = np.c_[np.cos(a) * 43, np.full(28, -36), np.sin(a) * 49 - 2]; t2 = np.c_[np.cos(a) * 17, np.full(28, -88), np.sin(a) * 18]; fill(cv, U(v.hull(np.r_[tp, t2]), v.e((0, -86, 0), (17, 9, 18))), FELT, k, 1.)
WH2 = hx('f6f0e4')

# ============================ IT ============================
FUR = hx('8a5230'); FURD = hx('5e3524'); CRM = hx('ecd6b0')
D0 = dict(x=0, z=0, yaw=0, ch=47, ph=48, len=44, cs=0, cr_=0, hf=19, hu=17, hs=0, hy=0, hp=8, hr=0, a1f=2, a1u=0, a2f=2, a2u=0, b1f=0, b1u=0, b2f=0, b2u=0, spr=0, lie=0, walk=0, wph=0, st=34, tail=20, wag=0, wagp=0, ear=0, eas=0,
          bi=0, bo=0, bb=3, lu=.12, ll=.05, lt=0, sadl=0, gx=0, gy=0, ps=1, es=1, mo=0, ton=0, tonx=0, sm=0, br=0, wet=0, ba=0, las=0, ha=None)
class Dog:
    def __init__(s, p):
        p = {**D0, **p}; s.p = p; y = math.radians(p['yaw']); F = V(math.sin(y), 0, math.cos(y)); L = V(math.cos(y), 0, -math.sin(y)); s.F, s.L = F, L; O = V(p['x'], 0, p['z']); s.O = O; w = p['walk']; ph = p['wph']
        bob = w * 1.6 * math.cos(4 * math.pi * ph); s.c = O + F * p['len'] * .5 + UP * (p['ch'] + bob) + L * p['cs']; s.h = O - F * p['len'] * .5 + UP * (p['ph'] - bob); s.leg = {}
        g = lambda q: gait(q, p['st'], 7)
        for i, (sg, fr) in enumerate(((-1, 1), (1, 1), (-1, 0), (1, 0))):
            k = ('a' if fr else 'b') + ('1' if sg < 0 else '2'); q = g(ph + (0, .5, .5, 0)[i] + (0 if fr else .1)); ff, uu = lerp(p[k + 'f'], q[0], w), lerp(p[k + 'u'], q[1], w)
            top = (s.c - UP * 1 + F * 1 if fr else s.h + UP * 1) + L * sg * 6.; paw = O + F * ((p['len'] * .5 if fr else -p['len'] * .5 - 2) + ff) + L * sg * (7 + p['spr']) + UP * (uu + 2)
            if fr: wr = paw - F * 1.5 + UP * lerp(7, 2, p['lie']); e, wr = ik3(top, wr, 21, 21, -F * (1 - .7 * p['lie']) + UP * (.25 + .5 * p['lie']) + L * sg * (.15 + .5 * p['lie'])); e[1] = max(e[1], 5); s.leg[(sg, fr)] = [top, e, wr, paw]
            else: ho = paw - F * lerp(5, 13, p['lie']) + UP * lerp(13, 1, p['lie']); e, ho = ik3(top, ho, 21, 21, F + UP * (.35 - .3 * p['lie']) + L * sg * (.2 + .7 * p['lie'])); e[1] = max(e[1], 6); s.leg[(sg, fr)] = [top, e, ho, paw]
        hy = p['hy']; hf = rot(F, UP, hy); hl = rot(L, UP, hy); hf = rot(hf, hl, p['hp']); hu = rot(rot(UP, hl, p['hp']), hf, p['hr']); s.hf, s.hu = hf, hu
        s.hc = s.c + F * p['hf'] + UP * p['hu'] + L * p['hs']
        if p['ha'] is not None: s.hc = np.array(p['ha'], float)
        s.muz = s.hc + hf * 17 - hu * 4.5
    def draw(s, cv, extra=()):
        c = G.cam; it = list(extra); near = [k for k in s.leg]
        for k in near: it.append((c.d(np.array(s.leg[k][:3])) + (3 if np.dot(s.L * k[0], c.b) < 0 else -9), lambda k=k: s.dleg(cv, k)))
        it.append((c.d(np.array([s.c, s.h])), lambda: s.dbody(cv))); it.append((c.d(s.h - s.F * 18) , lambda: s.dtail(cv))); it.append((c.d(s.hc) - 4, lambda: s.dhead(cv)))
        for _, f in sorted(it, key=lambda q: -q[0]): f()
    def dleg(s, cv, key):
        a, e, w, p = s.leg[key]; k = float(G.cam.k(e)[0]); far = np.dot(s.L * key[0], G.cam.b) < -.15; col = FURD if far else FUR
        d = nz(p - w + s.F * .01) if s.p['lie'] < .5 else s.F; paw = hull(np.concatenate([cir2(p + s.F * 2.6, 2.3), cir2(p - s.F * 1.2, 2.2), cir2(p + UP * 1, 2.2)])); 
        up = tube([a + UP * 1, lerp(a, e, .5), e], [8 if key[1] else 9.5, 6.3 if key[1] else 7.8, 4.2]); lo = tube([e, lerp(e, w, .5), w, p - s.F * .8], [4., 3., 2.7, 2.5])
        fill(cv, U(lo, paw), col, k, .95); fill(cv, paw, CRM, k, .8, am=.5); 
        for o in (-.9, .9): ln(cv, [p + s.F * 4.4 + s.L * o + UP * .6, p + s.F * 3 + s.L * o + UP * 1.4], .5)
        fill(cv, up, col, k, .95)
        if not far and G.sil is None: cv.drawPath(tube([a + UP * 2.2, lerp(a, e, .28)], [7.6, 5.6] if key[1] else [8.8, 6.4]), paint(col)); o = s.F * (1 if key[1] else 1); ln(cv, [a + o * 6.4 + UP * 1, lerp(a, e, .4) + o * 5.2, lerp(a, e, .7) + o * 3.6], .7, a=.6)
        if G.sil is None: cv.save(); cv.clipPath(up, skia.ClipOp.kIntersect, True); cv.restore(); cv.drawPath(tube([lerp(a, e, .8), e, lerp(e, w, .25)], [4.2, 3.3, 2.9]), paint(col))
    def dbody(s, cv):
        k = float(G.cam.k(s.c)[0]); b = s.p['br']; c, h = s.c, s.h; m = lerp(c, h, .5); d = nz(c - h); u = nz(UP - d * np.dot(UP, d)); lie = s.p['lie']
        path = tube([c + d * 7 + u * 2, c - u * .5, lerp(c, h, .33) - u * .5, lerp(c, h, .68) + u * (2.4 - lie * 2), h + u * .5, h - d * 5], [7, 10.6 + b * .7, 9.8 + b, 6.9 + lie, 8.4, 6])
        tuft = [tube([c + d * 10 - u * (1 + i * 3), c + d * (14 - i * .8) - u * (6 + i * 3.2)], [3.2, .4]) for i in range(3)]
        def dc(v):
            v.drawPath(tube([c + d * 9 - u * 6, c - u * 10, lerp(c, h, .5) - u * 9], [5, 5, 3]), paint(CRM)); v.drawPath(tube([c + u * 9, m + u * 8, h + u * 8], [3, 3, 3.5]), paint(FURD, .55))
            sd = nz(G.cam.b - d * np.dot(G.cam.b, d))
            for i in range(5): q = lerp(c, h, .16 + i * .105); ln(v, [q + u * 5 + sd * 6, q + d * -.8 + sd * 9.5, q - u * (6.5 - i * .6) + sd * 6], .75, a=.7)     # qovurg'a
            ln(v, [h + u * 6 + sd * 5, h + d * 4 + u * 1 + sd * 7, h + d * 3 - u * 5 + sd * 6], .6, a=.6)
        fill(cv, U(path, *tuft), FUR, k, 1.05, deco=dc, am=1.3)
        s.dneck(cv)
    def dneck(s, cv):
        k = float(G.cam.k(s.c)[0]); a = s.c + s.F * 4 + UP * 2; b = s.hc - s.hf * 4 - s.hu * 1; m = lerp(a, b, .5) + UP * 1.5
        def dc(v): v.drawPath(tube([a + s.F * 6 - UP * 5, m + s.F * 4 - UP * 4, b + s.hf * 3 - s.hu * 6], [4, 3.5, 3]), paint(CRM))
        fill(cv, tube([a, m, b], [8.4, 6.6, 6.4]), FUR, k, .9, deco=dc)
    def dtail(s, cv):
        p = s.p; a = s.h - s.F * 11 + UP * 3; e = math.radians(p['tail']); P = [a + s.F * 4]; q = a; k = float(G.cam.k(a)[0])
        for i in range(5):
            w = math.sin(p['wagp'] - i * .6) * p['wag'] * (.35 + i * .16); d = nz(-s.F * math.cos(e + i * .17) + UP * math.sin(e + i * .17) + s.L * w); q = q + d * 6.4; q[1] = max(q[1], 2.2); P.append(q.copy())
        P = np.array(P); fill(cv, U(tube(P, [3, 2.9, 3.3, 3.9, 3.4, .6]), tube([P[3], P[4] - UP * 3.4 + (P[4] - P[3]) * .2], [3, .4]), tube([P[2], P[3] - UP * 3.2], [2.6, .4])), FUR, k, .95); 
        if G.sil is None: cv.drawPath(tube(P[4:], [2.4, .4]), paint(CRM))
    def dhead(s, cv):
        p = s.p; k = float(G.cam.k(s.hc)[0])
        if G.sil is not None: G.sil.append(hull(P2(np.r_[SPH * 8 + s.hc, SPH * 4 + s.hc + s.hf * 12]))); return
        v = headvol(s.hc, s.hf, s.hu, .32); s.v = v; f = lambda path, col, w=1., **q: fill(cv, path, col, k, w, **q); F = v.z((0, 0, 1)); jd = p['mo'] * 13
        def ear(q):
            r = p['ear']; g = p['eas']; b = (q * 19, -17, -6); P = [b, (q * (27 + r * 3), -20 - r * 14 + (1 - r) * 4, -9), (q * (33 + r * 4), -6 - r * 26 + (1 - r) * 8 + g * 3, -9 + g * 3), (q * (33 + r * 3), 12 - r * 46 + (1 - r) * 9, -6 + g * 8)]
            f(limb(v.p(P), [8 * v.k, 11 * v.k, 10 * v.k, 2 * v.k]), FURD, .95)
        es = [q for q in (-1, 1) if v.z((q * 24, -10, -6)) < 2]; 
        for q in es: ear(q)
        def jaw():
            f(U(v.e((0, 17 + jd * .8, 24), (8.5, 6, 20)), v.e((0, 12 + jd * .4, 6), (13, 9, 14))), CRM, .9)
            if p['ton'] > .02:
                t = p['ton']; x = p['tonx'] * 5; f(limb(v.p([(0, 13 + jd * .7, 26), (x * .4, 13 + jd * .8, 42), (x, 15 + jd * .8 + t * 14, 45 + t * 1), (x * 1.1, 15 + jd * .8 + t * 25, 43)]), [5 * v.k, 6.4 * v.k, 6.6 * v.k, 5.6 * v.k]), (222, 118, 116), .8, am=.6); ln2(cv, v.p([(x * .4, 12 + jd * .8, 44), (x, 15 + jd * .8 + t * 14, 48)]), .5)
        jaw()
        if p['mo'] > .15: cv.drawPath(blob(v.p([(-9, 11, 28), (0, 11, 44), (9, 11, 28), (7, 14 + jd * .6, 34), (0, 14 + jd * .7, 42), (-7, 14 + jd * .6, 34)])), paint((84, 26, 34)))
        H = U(v.e((0, -4, -2), (24, 22, 24)), v.e((0, 1, 12), (17, 16, 20)), v.e((0, 7, 28), (11.5, 9.5, 20)), v.e((9, 1, 6), (15, 13, 14)), v.e((-9, 1, 6), (15, 13, 14)))
        def dc(c2):
            c2.drawPath(U(v.e((0, 12, 30), (13, 9.5, 21)), v.e((0, 0, 24), (4.5, 26, 14))), paint(CRM)); 
            for q in (-1, 1): 
                for a, b in ((30, 12), (35, 14), (32, 16)):
                    if v.z((q * 9, b, a)) > 0: c2.drawPath(circ(v.p((q * 9.5, b, a))[0], .8 * v.k), paint((96, 60, 46)))
        f(H, FUR, 1.08, deco=dc)
        if G.sil is not None: return
        if F > -.2:
            for q in (-1, 1):
                if v.z((q * 10, 14, 34)) > 4: ln2(cv, v.p([(0, 13, 48), (q * 6, 17 - p['sm'] * 2, 43), (q * 12, 15 - p['sm'] * 5, 26)]), .8)
            eyes(cv, v, 11.5, -6, 17, 7.6, 8.4, p, FUR, 4.7, iris=hx('6b3d1c'), w=.8)
            for q in (-1, 1): brow(cv, v, q, 5, 17, -17, 20, p['bi'], p['bo'], p['bb'], 3.6, CRM, p['ba'])
        ln2(cv, v.p([(0, 7, 50), (0, 13, 48)]), .7)
        f(v.e((0, 1.5, 47), (6.4, 5, 5)), (44, 30, 36), .9, rim=0); cv.drawPath(circ(v.p((-2, -1.5, 51))[0], 1.6 * v.k, 1.1 * v.k), paint((255, 255, 255), .8))
        for q in (-1, 1):
            if q not in es: ear(q)
