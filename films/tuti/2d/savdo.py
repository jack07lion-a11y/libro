"""Savdogar: yangi qahramon. Uzun zarhoshiyali chopon, keng yeng, belbog', katta salla, oqargan soqol. Suyak tizimi tana.py dan."""
from asos import *
ROB = hx('8c2f3b'); ROBD_ = hx('611f2e'); GLD = hx('e0a94a'); GLDD = hx('a86f2a'); SHT = hx('efe4c8'); SSH = hx('1f7f86'); TRB = hx('f1e6cc'); CAP = hx('9a3140'); SKN = hx('c98d64'); SKNL = hx('dca27c'); BRD = hx('5a4a46'); BRG = hx('d9d2c6'); BOOT = hx('6d3f28')
def bnd(cv, P, w, col, a=1.):
    q = P2(np.array(P)); k = float(np.mean(G.cam.k(np.array(P)))); cv.drawPath(poly(cr(q) if len(q) > 2 else q, False), paint(col, a, w=max(1, w*k)))
class Merchant(Man):
    def __init__(s, at, rz=0, lh=None, rh=None, head=(0, 0, 0), mood=0., eye=1., sit=0, mouth=0., lean=0, tear=False, look=(0, 0), walk=0., ph=0., curl=.28, lcurl=None, rcurl=None, wx=0., palm=0):
        s.sit = sit; s.tear = tear; s.mood = m = mood; x, y, z = at; neg = max(0, -m); pos = max(0, m)
        p = dict(x=x, z=z, h=36 if sit else 91, yaw=rz, bp=lean+(9 if sit else 3)+neg*4, hy=0, hp=head[0], hr=head[1], walk=walk, ph=ph, st=30, lift=5, wx=wx,
                 sm=.95*pos-.75*neg, bi=2+8*neg+2.5*pos+mouth*3, bo=1-5*neg+2*pos+mouth*4, bb=5+3*mouth, sadl=.9*neg, lu=float(np.clip(.24+(1-eye)*.8+.10*neg-.12*mouth, 0, 1.0)), ll=.10+.25*pos+.12*neg, gx=look[0], gy_=-look[1], ps_=1.0-.15*mouth, es=1+.10*mouth, mo=mouth, dry=0, wet=1. if tear else 0, lc=curl if lcurl is None else lcurl, rc=curl if rcurl is None else rcurl, lth=.3, rth=.3,
                 ru=-50, rs=20, rf=6, lu_=-50, ls=20, lf=6, rel=.15, lel=.15)
        if sit: p.update(ru=-46, lu_=-46, rf=24, lf=24, rs=2, ls=2)
        for h, k in ((lh, 'l'), (rh, 'r')):
            if h is not None: p.update({k+'w': 1., k+'X': h[0], k+'Y': h[1], k+'Z': h[2]})
        if palm: p.update(lwr=palm, rwr=palm)
        super().__init__(p); q = head[2]; s.hf = rot(s.hf, UP, q); s.O = V(x, 0, z)
        A = s.A
        if not sit:
            for i, (yy, rx, rz_) in ((5, (56, 19.5, 17.5)), (6, (11, 27, 25))):
                c = lerp(s.pel, s.O, 1-(yy/91)); c = V(c[0], yy, c[2])+s.F*(1.5 if i == 5 else 3)+s.lag*(.6 if i == 5 else 1.8); s.rings[i] = (c, s.L*rx, s.F*rz_)
        c, a, b = s.rings[4]; s.rings[4] = (c, a*1.12, b*1.15)
        s.rings[1] = (s.rings[1][0], s.rings[1][1]*1.02, s.rings[1][2]*1.05); s.rings[2] = (s.rings[2][0], s.rings[2][1]*1.12, s.rings[2][2]*1.22); s.rings[3] = (s.rings[3][0], s.rings[3][1]*1.18, s.rings[3][2]*1.30)
    def hand(s, g): return s.arm[g]['W']+s.arm[g]['d']*9.5
    def depth(s): return G.cam.d(s.ch)
    def tail(s, cv):
        a = s.hc-s.hf*12+s.hu*7+nz(np.cross(s.hu, s.hf))*4; g = s.lag; k = float(G.cam.k(a)[0]); P = [a, a-UP*10-s.hf*4+g*.3, a-UP*24-s.hf*3+g, a-UP*40-s.hf*1+g*1.6]
        def dc(v): [ln(v, [q+s.L*o for q in P], .5, a=.5) for o in (-1.6, 1.2)]
        fill(cv, tube(P, [2.6, 4.2, 4.8, 5.6]), TRB, k, .9, deco=dc)
    def dleg(s, cv, sg):
        if s.sit: return
        l = s.leg[sg]; a, b, fd, sd = l['ank'], l['ball'], l['fd'], l['side']; k = float(G.cam.k(a)[0]); t = b+fd*8+UP*1.5
        so = hull(np.concatenate([cir2(q, 1.4) for q in (a-fd*5-UP*7+sd*2, a-fd*5-UP*7-sd*2, b+sd*4-UP*1, b-sd*4-UP*1, t-UP*2)])); fill(cv, so, dk(BOOT, .5), k, .8)
        def dc(v): ln(v, [b+sd*4+UP*2, b+fd*3+UP*4, b-sd*4+UP*2], .7, GLD, .9)
        fill(cv, U(tube([a+UP*9, a+UP*3, a-UP*2], [6, 5, 5]), tube([a-UP*3-fd*2, b+UP*1.5, t, t+UP*4-fd*.5], [4.6, 4.2, 2.4, .5])), BOOT, k, .95, deco=dc)
    def dtorso(s, cv):
        k = float(G.cam.k(s.ch)[0]); R = [P2(ring(*r)) for r in s.rings]; sit = s.sit
        if sit:
            c = s.O; F, L = s.F, s.L; kn = [c+F*34+L*13+UP*11, c+F*34-L*13+UP*11]; base = [c-F*20, c-F*8+L*24, c-F*8-L*24, c+F*30+L*22, c+F*30-L*22, c+F*44+L*8, c+F*44-L*8]
            sk = U(hull(np.r_[R[4], *[cir2(q, 11) for q in kn], *[cir2(q+UP*2, 2.5) for q in base[1:3]], cir2(base[0]+UP*8, 9)]), hull(np.concatenate([cir2(q+UP*2.5, 2.6) for q in base]+[cir2(q, 10) for q in kn])))
            def d0(v):
                for g in (-1, 1):
                    q = kn[(1-g)//2]
                    for i in range(5): u = i/4; ln(v, [lerp(s.pel+L*g*13+F*6, q, .3+.16*i), lerp(s.pel+L*g*17, q, .3+.18*i)+L*g*8-UP*8, c+F*(-2+34*u)+L*g*23+UP*3], .75, a=.45)
                bnd(v, [base[1]+UP*4, base[3]+UP*4, base[5]+UP*4, base[6]+UP*4, base[4]+UP*4, base[2]+UP*4], 3.0, GLD); bnd(v, [base[1]+UP*4, base[3]+UP*4, base[5]+UP*4, base[6]+UP*4, base[4]+UP*4, base[2]+UP*4], .7, GLDD)
                if np.dot(F, G.cam.b) > -.3: v.drawPath(poly(P2(np.array([s.pel+F*13+L*2, s.pel+F*13-L*2, c+F*45-L*7+UP*2, c+F*45+L*7+UP*2]))), paint(SHT)); bnd(v, [s.pel+F*13+L*3, c+F*45+L*8+UP*2], 2.6, GLD); bnd(v, [s.pel+F*13-L*3, c+F*45-L*8+UP*2], 2.6, GLD)
                s.motif(v, k, [(lerp(s.pel+L*g*15, kn[(1-g)//2]+UP*6, u)+L*g*w) for g in (-1, 1) for u, w in ((.35, 2), (.75, 3), (1.05, 9), (.6, 10))])
            fill(cv, sk, ROB, k, 1.1, deco=d0, am=2.2)
        n = 5 if sit else 7; path = U(*[hull(np.r_[R[i], R[i+1]]) for i in range(n-1)])
        hm = 3.95 if sit else 6
        def dc(v):
            def L_(pts, w, c=INK, a=1., tp=True):
                q = [s.see(h, z) for h, z in pts if h <= hm]
                q = [x[1] for x in q if x[0]]
                if len(q) >= 2: ln(v, q, w, c, a, tp)
            # ochiq old: oq ko'ylak
            op = [(h, w) for h, w in ((.15, .55), (.8, .42), (1.6, .27), (2.5, .16), (3.1, .10), (4, .13), (5, .20), (6, .30)) if h <= hm]; A_ = [s.surf(h, w)[0] for h, w in op]; B_ = [s.surf(h, -w)[0] for h, w in op]
            if np.dot(s.C[0], G.cam.b) > .05:
                v.drawPath(poly(P2(np.array(A_+B_[::-1]))), paint(SHT))
                for u in (-.4, .35): ln(v, [lerp(a, b, .5+u*.6) for a, b in zip(A_, B_)], .5, hx('8f7f6a'), .6)
                vn = [s.surf(.05, .40)[0], s.surf(1.0, 0)[0], s.surf(.05, -.40)[0]]; v.drawPath(poly(P2(np.array(vn))), paint(SKN)); ln(v, vn, .9, hx('7d6a58'), 1, False)
            for sd in (1, -1):
                vis = [s.surf(h, w*sd)[0] for h, w in op if s.see(h, w*sd)[0]]
                if len(vis) > 2: bnd(v, vis, 4.4, dk(INK, 1)); bnd(v, vis, 3.6, GLD); bnd(v, vis, .55, GLDD); [v.drawPath(circ(P2(q)[0], max(1, .55*k)), paint(ROB)) for q in cr(np.array(vis), False, 4)]
            P = [(h, a) for i, h in enumerate((.75, 1.5, 2.3, 3.55, 4.15, 4.7, 5.25)) for a in np.arange(-3.0+(i % 2)*.3, 3.1, .60) if h < hm and abs(a) > .42+.02*h*h]; s.motif(v, k, [s.see(h, a)[1] for h, a in P if s.see(h, a)[0]])
            for z in np.arange(-3.0, 3.1, .42): L_([(4.0, z), (4.5, z+.05), (5.2, z+.11), (6, z+.14)], 1.0, a=.48)
            for z in (-2.5, -1.7, -.9, .9, 1.7, 2.5): L_([(3.0, z), (2.6, z*.93), (2.1, z*.80)], .8, a=.5); L_([(3.05, z*1.05), (3.5, z), (3.95, z*.95)], .7, a=.45)
            if not sit:
                h_ = [s.surf(5.87, z)[0] for z in np.arange(-3.1, 3.2, .15) if s.see(5.87, z)[0]]
                if len(h_) > 3: h_.sort(key=lambda q: P2(q)[0][0]); bnd(v, h_, 6.4, INK); bnd(v, h_, 5.4, GLD); bnd(v, h_, .8, GLDD); [v.drawPath(circ(P2(q)[0], max(1, .9*k)), paint(ROB)) for q in h_[::2]]
        fill(cv, path, ROB, k, 1.1, deco=dc, am=2.0)
        if np.dot(s.C[0], G.cam.b) > -.5: pass
        c, a, b = s.rings[3]; r1 = [P2(ring(c+s.B[2]*o, a*q, b*q)) for o, q in ((-5, 1.05), (0, 1.09), (5, 1.05))]
        def ds(v):
            for o in (-3.6, -1.8, .2, 2.1, 3.8):
                q = ring(c+s.B[2]*o, a*1.07, b*1.07); f = sorted([x for x in q if np.dot(x-c, G.cam.b) > 0], key=lambda x: P2(x)[0][0]); ln(v, [x+s.B[2]*math.sin(i*1.3+o)*.7 for i, x in enumerate(f[::3])], .7, a=.55); ln(v, [x+s.B[2]*(.7+math.sin(i*1.3+o)*.7) for i, x in enumerate(f[::3])], .5, lt(SSH, .5), .5)
        fill(cv, U(hull(np.r_[r1[0], r1[1]]), hull(np.r_[r1[1], r1[2]])), SSH, k, .95, deco=ds)
        ok, kn = s.see(3.15, .62)
        if ok:
            g = s.lag*.8; kn = kn+s.F*1.5
            for o, L_ in ((-3, 27), (3.5, 21)):
                P = [kn, kn-UP*L_*.45+s.L*o*.6+g*.4+s.F*2, kn-UP*L_+s.L*o+g+s.F*2.5]; fill(cv, tube(P, [2, 3, 4.2]), SSH, k, .85, deco=lambda v, P=P: ln(v, P, .6, a=.5)); e = P[2]-UP*3.6; bnd(cv, [e-s.L*3.4, e+s.L*3.4], 1.6, GLD); [ln(cv, [e+s.L*q, e+s.L*q-UP*3.6], .6, GLD, taper=False) for q in np.arange(-3, 3.2, 1.2)]
            fill(cv, ball3(kn, 3.6), SSH, k, .85); ln(cv, [kn-s.L*2+UP*1.4, kn+s.L*1.6-UP*1], .7, a=.6)
    def motif(s, v, k, Q):
        """zar gul: 4 bargli naqsh"""
        r = max(1.2, 1.35*k)
        for q in Q:
            c = P2(q)[0]
            for i in range(4): a = i*math.pi/2+.78; v.drawPath(circ(c+r*.95*np.array([math.cos(a), math.sin(a)]), r*.72, r*.46, a), paint(GLD, .82))
            v.drawPath(circ(c, r*.42), paint(SHT, .95))
    def dupper(s, cv, sg):
        a = s.arm[sg]; S, E, W = a['S'], a['E'], a['W']; k = float(G.cam.k(E)[0]); u, f = nz(E-S), a['u']; bend = 1-np.dot(u, f); wd = np.array([6.6, 7.7, 7.3, 7.0+bend*.8, 7.0, 7.6, 8.6]); dr = UP*-1
        P = [S+(s.nk-S)*.12, S+u*6, S+u*18, E-u*1, E+f*9, W-f*8+dr*1.2, W-f*1.0+dr*2.2]; pt = tube(P, wd, end=False)
        def dc(v):
            o = nz(np.cross(u, G.cam.b)); o2 = nz(np.cross(f, G.cam.b))
            for z in (.3, .5, .72, .9): c = S+(E-S)*z; ln(v, [c-o*7, c+u*2, c+o*5.5-u*1], .75, a=.5)
            for z in (.08, .24, .42, .60): c = E+(W-E)*z; ln(v, [c-o2*7.5, c+f*2.2, c+o2*6-f*1], .75, a=.5)
            s.motif(v, k, [S+u*9+o*2, S+u*19-o*2.5, E+f*7+o2*2, E+f*15-o2*3]); 
        o1 = nz(np.cross(f, UP+V(.1, 0, .2))); o2 = np.cross(f, o1); cf = W-f*1.0+dr*2.2; mouth = np.dot(f, G.cam.b) > .15
        def hnd():
            p = s.p; k_ = 'r' if sg < 0 else 'l'; c = [min(1, max(0, p[k_+'c']*(1+(i-1.5)*.12))) for i in range(4)]; w = p[k_+'wr']; hand3(cv, W, a['d'], a['n'], a['t'], c, p[k_+'sp'], p[k_+'th'], SKN, s=1.08, back=1)
        far = G.cam.d(W+a['d']*8) > G.cam.d(E)+4 
        if far: hnd()
        fill(cv, pt, ROB, k, 1.05, deco=dc, am=1.4)
        if G.sil is None: cv.save(); cv.clipPath(pt, skia.ClipOp.kIntersect, True); cv.drawPath(tube([S+(s.nk-S)*.35, S+u*2+(s.nk-S)*.12], [5.6, 4.8]), paint(ROB)); cv.restore()
        cu = hull(np.r_[P2(ring(cf-f*4.4, o1*8.3, o2*8.3)), P2(ring(cf+f*.6, o1*9.0, o2*9.0))])
        def d3(v):
            for z, w_, c_ in ((-4.0, .7, GLDD), (0, .7, GLDD)): bnd(v, sorted([q for q in ring(cf+f*z, o1*8.7, o2*8.7) if np.dot(q-cf, G.cam.b) > -1], key=lambda q: float(np.dot(q-cf, np.cross(f, G.cam.b)))), w_, c_)
            s.motif(v, k*.7, [q for q in ring(cf-f*2, o1*8.6, o2*8.6)[::4] if np.dot(q-cf, G.cam.b) > 0])
        fill(cv, cu, GLD, k, .95, deco=d3)
        if mouth: fill(cv, hull(P2(ring(cf+f*.6, o1*8.2, o2*8.2))), ROBD_, k, .8, rim=0); 
        if not far:
            if mouth: fill(cv, tube([cf-f*2, W], [3.4, 2.8]), SKN, k, .8)
            hnd()
    def dfore(s, cv, sg): pass
    def dneck(s, cv):
        k = float(G.cam.k(s.nk)[0]); a, b = s.nk-s.C[2]*1+s.C[0]*1, s.hc-s.hu*5-s.hf*1.5; fill(cv, tube([a, lerp(a, b, .5), b], [6.0, 5.4, 5.6]), SKN, k, .9, shade=.45)
    def dhead(s, cv):
        p = s.p; k = float(G.cam.k(s.hc)[0]); s.dneck(cv); sm, neg = p['sm'], max(0, -s.mood)
        if G.sil is not None: G.sil.append(hull(P2(np.r_[SPH*13+s.hc, SPH*15+s.hc+UP*12]))); return
        v = headvol(s.hc, s.hf, s.hu, .270, 1, 1.0); s.v = v; F = v.z((0, 0, 1)); K = v.k; jd = p['mo']*15; f = lambda path, col, w=1., **q: fill(cv, path, col, k, w, **q)
        def ear(q):
            f(v.e((q*42, 6, -4), (7, 14, 10)), SKN, .85)
            if abs(v.z((q, 0, 0))) > .3: ln2(cv, v.p([(q*47, -3, -2), (q*49, 4, -8), (q*46, 14, -3)]), .6)
        es = [q for q in (-1, 1) if v.z((q*41, 4, -5)) < 12]; [ear(q) for q in es]; back = v.z((0, -55, 0)) < -14
        if back: s.salla(cv, v, k)
        H = U(v.e((0, -20, -4), (41, 40, 46)), v.e((0, 12, 6), (37, 36, 37)), v.e((0, 34+jd*.7, 10), (27, 25, 28)), v.e((25, 12, 22), (14, 13, 15)), v.e((-25, 12, 22), (14, 13, 15)))
        def dh(c2):
            for q in (-1, 1): c2.drawPath(v.e((q*28, 15, 30), (13, 10, 9)), paint(hx('d9695a'), .32, blur=5*K))
            c2.drawPath(v.e((0, -14, 40), (30, 9, 8)), paint(SKNL, .6, blur=5*K)); c2.drawPath(v.e((0, -44, 20), (46, 12, 34)), paint(hx('5b2f3a'), .35, blur=6*K))
        HOLD = lambda: f(H, SKN, 1.05, am=1.5, deco=dh)
        def beard():
            sway = s.lag[0]*.6; tp = 92-6*sm
            B = U(v.e((0, 46+jd, 12), (30, 25, 28)), *[v.e((q*32, 26+jd*.3, 3), (10, 27, 17)) for q in (-1, 1)], v.e((0, 38+jd*.8, 24), (28, 21, 19)), limb(v.p([(0, 56+jd, 24), (sway, 78+jd, 22), (sway*2, tp+jd+8, 14)]), [24*K, 15*K, 2*K]))
            B = D(B, U(v.e((0, 6, 34), (29, 22, 34)), v.e((0, 24, 40), (12, 9, 20))))
            def db(c2):
                r = np.random.default_rng(4)
                for i in range(120):
                    a = r.uniform(-1.45, 1.45); y0 = r.uniform(22, 66); x = math.sin(a)*(31-(y0-22)*.22); z = math.cos(a)*(38-(y0-22)*.2); L_ = r.uniform(12, 24); e = 1-(y0-22)/90
                    if v.z((x, y0, z)) < 0: continue
                    ln2(c2, v.p([(x, y0+jd, z), (x*.86+sway*.4, y0+jd+L_*.55, z*.95), (x*.62+sway, y0+jd+L_, z*.84)]), r.uniform(.5, 1.0), [BRG, BRG, dk(BRD, .55), hx('a39a92')][i % 4], .85)
            f(B, BRD, .95, rim=.18, deco=db)
        def hair():
            hp = U(v.e((0, -6, -20), (43, 46, 34)), v.e((0, 24, -24), (33, 20, 22)))
            def dh2(c2):
                r = np.random.default_rng(9)
                for i in range(110):
                    a = r.uniform(1.2, 5.08); x, z = math.sin(a)*42, -20+math.cos(a)*-0+math.cos(a)*34; y = r.uniform(-34, 24)
                    if v.z((x, y, z)) < 0: continue
                    ln2(c2, v.p([(x, y, z), (x*.97, y+9, z*.99), (x*.86, y+18, z*.95)]), r.uniform(.5, .95), [BRG, dk(BRD, .55), dk(BRD, .6), hx('8d847c')][i % 4], .8)
            f(hp, BRD, .9, rim=.15, deco=dh2)
        if F <= -.1:
            if F > -.92: beard()
            if F > -.8: f(U(v.e((0, 5, 50), (7.8, 14, 12)), v.e((0, 14, 52), (9, 8.5, 12))), hx('c07f58'), .9, am=.8)
        if F > .15: hair()
        HOLD()
        if F <= .15: hair()
        if F > -.1: beard()
        [ear(q) for q in (-1, 1) if q not in es]
        if F > -.1:
            s.mouth2(cv, v, k, jd); side = F < .5
            def nose():
                f(U(v.e((0, -8, 42), (6.0, 17, 8)), v.e((0, 5, 50), (7.8, 14, 12)), v.e((0, 14, 52), (9.2, 8.5, 12)), v.e((8, 17, 44), (6, 5.5, 8)), v.e((-8, 17, 44), (6, 5.5, 8))), hx('c07f58'), .9, am=.8); 
                for q in (-1, 1):
                    if v.z((q*8, 18, 50)) > 20: ln2(cv, v.p([(q*3, 21, 56), (q*8, 21.5, 52), (q*12, 17, 47)]), .6)
            E_ = lambda o=0: eyes(cv, v, 16, -7, 35, 11.6, 10.8, dict(p, gy=p['gy_'], ps=p['ps_'], only=o), SKN, 5.0, iris=hx('6b4326'), w=.8)
            if F < .72: nr = 1 if v.z((1, 0, 0)) > v.z((-1, 0, 0)) else -1; (E_(-nr) if F > .35 else 0); nose(); E_(nr); side = 1
            else: E_()
            for q in (-1, 1):
                if v.z((q*16, 6, 40)) > 12:
                    ln2(cv, v.p([(q*8, 6, 43), (q*17, 9, 42), (q*27, 3, 34)]), .6, a=.8); ln2(cv, v.p([(q*10, 10, 43), (q*18, 13, 41), (q*25, 9, 36)]), .4, a=.5)
                    for a, b in ((-9, -13), (-5, -5), (-1, 3)): ln2(cv, v.p([(q*30, a, 31), (q*37, b-sm*3, 22)]), .45, a=.7)
                if v.z((q*18, 20, 44)) > 12: ln2(cv, v.p([(q*12, 15, 47), (q*(21+sm*3), 21-sm*3, 43), (q*(26+sm*3), 30-sm*4, 36)]), .75)
            for q in ((0, 5.5) if p['bi'] < 5 else (0, 5, 10)): ln2(cv, v.p([(-19, -33-q, 40), (-7, -36-q-p['bi']*.3, 44), (7, -36-q-p['bi']*.3, 44), (19, -33-q, 40)]), .5, a=.6)
            if neg: [ln2(cv, v.p([(q, -25, 45), (q*.7, -15, 48)]), .65, a=.8) for q in (-3.5, 3.5)]
            if not side: nose()
            for q in (-1, 1):
                brow(cv, v, q, 6, 31, -23, 43, p['bi'], p['bo'], p['bb'], 5.4, mix(BRD, BRG, .35), p['ba'])
                r = np.random.default_rng(7)
                if v.z((q*18, -23, 43)) > 8:
                    for i in range(12): u = i/11; x = 7+23*u; y = -23-lerp(p['bi'], p['bo'], u)-p['bb']*math.sin(math.pi*u)*.9; ln2(cv, v.p([(q*x, y+3, 44-10*u), (q*(x+3), y-1.5, 44-11*u), (q*(x+7), y-3.5, 43-13*u)]), .55, [BRG, dk(BRD, .6), hx('a39a92')][i % 3], .9)
            if s.tear:
                for q, y in ((-1, 14), (-1, 27), (1, 19)) if s.tear != 2 else ((-1, 21),):
                    P = (q*(19+y*.10), y, 41-y*.12)
                    if v.z(P) > 10: ln2(cv, v.p([(q*17, 4, 42), P]), 1.6, hx('bfe4f0'), .55); c = v.p(P)[0]; h = blob([c+[0, -7*K], c+[3.4*K, 0], c+[0, 4.2*K], c+[-3.4*K, 0]]); cv.drawPath(h, paint(hx('9fdcf0'))); cv.drawPath(h, paint(INK, .7, w=max(1, LW[0]*.45))); cv.drawPath(circ(c+[-1.2*K, 0], 1.1*K), paint((255, 255, 255)))
        if not back: s.salla(cv, v, k)
    def mouth2(s, cv, v, k, jd):
        p = s.p; K = v.k; sm = p['sm']; mw = 12+p['sm']*4; my = 33+jd*.25; o = p['mo']*18
        if o > 1 or sm > .45:
            o2 = o+max(0, sm)*4.5; q = blob(v.p([(-mw, my-sm*5, 38), (0, my-2, 45), (mw, my-sm*5, 38), (mw*.7, my+o2*.75, 42), (0, my+o2+1, 44), (-mw*.7, my+o2*.75, 42)])); fill(cv, q, (84, 26, 34), k, .8, shade=0, rim=0); cv.save(); cv.clipPath(q, skia.ClipOp.kIntersect, True)
            cv.drawPath(blob(v.p([(-mw, my-9, 40), (0, my-6, 45), (mw, my-9, 40), (mw*.8, my+2.2, 43), (0, my+3.2, 45), (-mw*.8, my+2.2, 43)])), paint(WH2)); cv.drawPath(circ(v.p((0, my+o2+3, 43))[0], 8*K, 6*K), paint((206, 104, 100))); cv.restore(); lo = my+o2
        else: ln2(cv, v.p([(-mw, my+1-sm*5, 39), (0, my, 45), (mw, my+1-sm*5, 39)]), 1.); lo = my
        cv.drawPath(limb(v.p([(-mw*.5, lo+2, 43), (0, lo+3, 45.5), (mw*.5, lo+2, 43)]), [1.2*K, 2.4*K, 1.2*K]), paint(hx('b9705c')))
        hs = [q for q in (-1, 1) if v.z((q*14, 27, 46)) > 4]
        if hs:
            def dm(c2):
                for q in hs:
                    for i in range(9): u = i/8; ln2(c2, v.p([(q*(2+6*u), 22+4*u, 52), (q*(13+6*u), 25+4*u-sm*2, 49-3*u), (q*(26+5*u), 33+7*u-sm*8, 38-4*u)]), .55, [BRG, hx('a39a92'), dk(BRD, .55)][i % 3], .9)
            fill(cv, U(*[limb(v.p([(q*1, 24, 51), (q*13, 26.5-sm*2, 48), (q*25, 34-sm*7, 39), (q*(33+sm*3), 43-sm*12, 28)]), [5.5*K, 7.2*K, 5.5*K, 1.2*K]) for q in hs]), BRD, k, .85, rim=.18, deco=dm)
    def salla(s, cv, v, k):
        K = v.k; ink = lambda P, w, a=.6, c=INK: ln2(cv, v.p(P), w, c, a) if v.z(P[len(P)//2]) > 0 else None
        fill(cv, U(v.e((0, -84, -6), (27, 22, 27)), v.e((0, -104, -6), (5, 7, 5))), CAP, k, .95, deco=lambda c2: [ln2(c2, v.p([(x*.5, -106, -4), (x, -92, 14), (x*1.15, -72, 20)]), 1.0, GLD, .9) for x in (-22, -8, 8, 22)])
        for q, (c, r) in enumerate((((0, -66, -5), (46, 17, 48)), ((-3, -54, -3), (53, 17, 54)), ((2, -42, -1), (50, 13.5, 52)))):
            def dc(c2, c=c, r=r, q=q):
                for i in range(6):
                    t = (-1, 1)[q % 2]*.30; y = -r[1]*.75+i*r[1]*.30; P = [(c[0]+math.sin(a)*r[0]*.985, c[1]+y+math.sin(a)*r[1]*t*1.6+math.sin(a*3+i)*1.2, c[2]+math.cos(a)*r[2]*.985) for a in np.linspace(-1.9, 1.9, 9)]; P = [x for x in P if v.z((x[0], 0, x[2])) > -4]
                    if len(P) > 2: ln2(c2, v.p(P), .8, hx('7b6a5c'), .75); ln2(c2, v.p(np.array(P)+[0, 2.2, 0]), .5, (255, 252, 240), .8)
            fill(cv, v.e(c, r), TRB if q != 1 else mix(TRB, hx('e2cfa6'), .35), k, .95, deco=dc, am=1.2)
        P = [(-46, -40, 22), (-20, -62, 44), (16, -58, 48), (44, -44, 28)]
        if v.z((0, -55, 45)) > 5: fill(cv, limb(v.p(P), [5*K, 10*K, 10*K, 5*K]), TRB, k, .85, deco=lambda c2: [ln2(c2, v.p([(a, b+o, c) for a, b, c in P]), .6, hx('7b6a5c'), .7) for o in (-4, 0, 4)]); f_ = v.p((2, -61, 53))[0]; cv.drawPath(circ(f_, 5.4*K), paint(INK)); cv.drawPath(circ(f_, 4.6*K), paint(GLD)); cv.drawPath(circ(f_, 2.7*K), paint(hx('1f8f8a'))); cv.drawPath(circ(f_+[-.9*K, -.9*K], .9*K), paint((255, 255, 255), .9))
from tana import WH2

_md = Man.draw
def _draw(s, cv, extra=()):
    lw = LW[0]; k = float(G.cam.k(s.ch)[0]); LW[0] = min(5., max(1.2, 1.3*k**.5)); _md(s, cv, extra); LW[0] = lw
Merchant.draw = _draw
