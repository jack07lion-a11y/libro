"""To'ti: suyakli, har rakursdan yangidan chiziladi; har pat alohida siyoh shakl."""
from asos import *
GR, GRD, GRL, YG = hx('4fa63a'), hx('2c7a35'), hx('8fcf4a'), hx('b7d957'); BLU, TIP = hx('2f7fa0'), hx('235c86'); RED = hx('c8323a'); ROSE = hx('e06a72'); BK = hx('d8372c'); BKD = hx('8e1f26'); FOOT = hx('b08d86'); BLKN = hx('26231f')
def pat(cv, b, d, s, L, W, col, k, w=.7, rach=1, tip=None, n=None):
    """bitta pat: b asos, d yo'nalish, s yon o'qi"""
    x = [0, .10, .30, .55, .80, .94, 1.]; y = [.16, .50, .86, 1., .84, .48, 0]; a = np.r_[np.c_[x, y], np.c_[x[::-1], -np.array(y[::-1])][1:]]
    P = b+np.outer(a[:, 0]*L, d)+np.outer(a[:, 1]*W*.5, s)
    if (-G.cam.v(P)[:, 2]).min() < 5: return
    q = poly(cr(P2(P), True, 4))
    def dc(v):
        if tip is not None: u = b+np.outer(.45+a[:, 0]*.62, d)*L*np.array(1.)+np.outer(a[:, 1]*W*.62, s); v.drawPath(poly(cr(P2(u), True, 4)), paint(tip, .85, blur=max(.5, k*L*.05)))
        if rach and k*W > 5:
            for u in np.linspace(.2, .85, 5):
                for g in (-1, 1): m = b+d*L*u; v.drawPath(poly(P2(np.array([m, m+d*L*.10+s*g*W*.36])), False), paint(dk(col, .6), .30, w=max(.8, k*.07)))
    fill(cv, q, col, k, w, deco=dc, am=.5)
    if rach and k*W > 3.5: ln(cv, [b+d*L*.05, b+d*L*.5, b+d*L*.93], .34*w, lt(col, .35), .75)
class Parrot:
    def __init__(s, at, rz=0, sc=.8, eye=1., look=(0, 0), head=(0, 0, 0), wing=0., lie=0., puff=0., beak=0., brow=0., dull=False, tilt=0., fly=None, col=None, blinkR=None, span=1., refl=False):
        s.refl = refl
        s.span = span
        s.__dict__.update(eye=eye, look=look, hd=head, wing=wing, lie=lie, puff=puff, beak=beak, brow=brow, dull=dull, sc=sc); s.at = V(*at) if len(at) == 3 else at; s.fly = wing >= .65 if fly is None else fly
        y = math.radians(rz+(78 if lie else 0)); F = V(math.sin(y), 0, math.cos(y)); L = V(math.cos(y), 0, -math.sin(y)); U_ = UP; pit = 52+tilt if s.fly else tilt-14
        if lie: pit = -88*lie
        s.L = L; s.F = rot(F, L, pit); s.U = rot(U_, L, pit); s.sh = V(0, 0, 0)
        s.O = s.at.copy(); 
        if lie: s.O = s.at+UP*8.4*sc*lie+F*17*sc*lie
        elif s.fly: s.O = s.at-(s.U*18-UP*18)*sc
        h = 0 if lie else (-36 if s.fly else 14); p, r, yw = head; hf = rot(rot(s.F, s.U, yw), s.L, h+p); hu = rot(rot(s.U, s.L, h+p), s.F, r)
        if lie: hf = rot(s.F, s.U, -52*lie); hu = s.U; hf = rot(hf, s.L, 14)
        s.hf, s.hu = hf, hu; s.hc = s.T(3.2, 0, 37.5); g = lambda c: mix(c, (112, 118, 116), .42) if dull else c; s.c = {k: g(v) for k, v in dict(gr=GR, grd=GRD, grl=GRL, yg=YG, blu=BLU, tip=TIP, red=RED, rose=ROSE, bk=BK, bkd=BKD, foot=FOOT).items()}
        if col: s.c['gr'] = hx(col)
    def T(s, f, l, u): return s.O+(s.F*f+s.L*l+s.U*u)*s.sc
    def D(s, f, l, u): return nz(s.F*f+s.L*l+s.U*u)
    def depth(s): return G.cam.d(s.T(0, 0, 20))
    def draw(s, cv):
        lw = LW[0]; s.k = k = float(G.cam.k(s.T(0, 0, 25))[0])*s.sc; LW[0] = min(5.2, max(1.3, 1.35*k**.5)); it = []; c = G.cam; body = c.d(s.T(0, 0, 22))
        it += [(c.d(s.T(-9, 0, 2)) if not s.lie else body+4, s.tail), (body, s.body), (c.d(s.T(6, 0, 4)) + (3 if s.fly else 0), s.feet), (min(c.d(s.hc), body)-4 if np.dot(s.hf, c.b) > -.4 else c.d(s.hc)+6, s.head)]
        for g in (-1, 1):
            vis = np.dot(s.L*g, c.b); q = c.d(s.T(-1, g*30, 22)) if s.wing > .3 else body-(4 if vis > -.12 else -5); it.append((q, lambda g=g: (s.wopen if s.wing > .12 else s.wfold)(cv, g)))
        for _, f in sorted(it, key=lambda a: -a[0]): f() if f.__name__ == '<lambda>' else f(cv)
        LW[0] = lw
    AX = np.array([(-6.5, 6), (-3, 13), (0, 20), (1.8, 27), (2.6, 33)], float); RD = np.array([4.2, 7.8, 9.2, 7.9, 6.3])
    def ax(s, t):
        t = t*4; i = min(3, int(t)); u = t-i; u = u*u*(3-2*u)*.4+u*.6; return lerp(s.AX[i], s.AX[i+1], u), lerp(s.RD[i], s.RD[i+1], u)*(1+.13*s.puff)
    def surf(s, t, a):
        (f, u), r = s.ax(t); n = s.D(math.cos(a), math.sin(a), 0); return s.T(f, 0, u)+n*r*s.sc, n
    def body(s, cv):
        k, c = s.k, s.c; P = [s.T(f, 0, u) for f, u in s.AX]; p = tube(P, s.RD*s.sc*(1+.13*s.puff), 7)
        if s.puff:      # hurpaygan patlar
            for i in range(26):
                t, a = (i*.618) % 1*.9+.05, i*2.4; q, n = s.surf(t, a)
                if abs(np.dot(n, G.cam.b)) < .55: p = U(p, poly(P2(np.array([q-s.U*2.2*s.sc-n*2*s.sc, q+n*2.6*s.sc-s.U*1.5*s.sc, q+s.U*2*s.sc-n*2*s.sc]))))
        def dc(v):
            b = tube([s.T(4, 0, 11), s.T(6.5, 0, 19), s.T(7.4, 0, 27)], np.array([5, 6.5, 5])*s.sc)
            if np.dot(s.F, G.cam.b) > -.35: v.drawPath(b, paint(c['yg'], .75, blur=k*1.6))
            r = np.random.default_rng(3)
            for j, t in enumerate(np.linspace(.03, .97, 17)):
                m = 26
                for i in range(m):
                    a = (i+(j % 2)*.5)*2*math.pi/m; q, n = s.surf(t, a); vz = float(np.dot(n, nz(G.cam.pos-q)))
                    if vz < .12: continue
                    si = nz(np.cross(n, s.U)); L_ = 2.0*s.sc; w_ = 1.05*s.sc; A = [q+si*w_*1.0+s.U*L_*.35, q+si*w_*.75-s.U*L_*.35, q-s.U*L_*.75, q-si*w_*.75-s.U*L_*.35, q-si*w_*1.0+s.U*L_*.35]; f_ = np.dot(n, s.F)
                    v.drawPath(poly(cr(P2(np.array(A)), False, 3), False), paint(dk(mix(c['gr'], c['yg'], max(0, f_)*.7), .55), .20+.42*vz*r.uniform(.5, 1), w=max(.8, k*.17)))
                    if (i+j) % 3 == 0: v.drawPath(poly(P2(np.array([q+s.U*L_*.2, q-s.U*L_*.4])), False), paint(lt(c['grl'], .3), .35, w=max(.8, k*.2)))
        fill(cv, p, c['gr'], k, 1.05, deco=dc, am=1.5)
        for g in (-1, 1):       # son patlari
            if s.fly: continue
            q = tube([s.T(1.0, g*4.0, 10.5), s.T(2.4, g*4.2, 6.5), s.T(2.4, g*4.1, 2.8)], np.array([3.5, 3.0, 1.6])*s.sc)
            def d2(v, g=g):
                for i in range(12): a = (i*.618) % 1; b = (i*.37) % 1; w = s.T(5.6-b, g*(2+5*a), 11-8*b); ln(v, [w, w-s.U*1.6*s.sc], .5, dk(c['yg'], .55), .6)
            if G.cam.d(s.T(2, g*4.4, 8)) < G.cam.d(s.T(0, 0, 14))+3*s.sc: fill(cv, q, mix(c['gr'], c['yg'], .45), k, .85, deco=d2)
    def feet(s, cv):
        c, k = s.c, s.k
        for g in (-1, 1):
            if s.lie:
                a = s.T(4, g*3.4, 5); b = a+s.F*4.5*s.sc-s.U*1.5*s.sc; kn = b
                for o in (-1, 0, 1): fill(cv, tube([kn, kn+(s.F*2.0+s.L*o*1.2-s.U*.6)*s.sc, kn+(s.F*1.6+s.L*o*1.5-s.U*2.6)*s.sc], np.array([.8, .7, .35])*s.sc), c['foot'], k, .7)
                fill(cv, tube([a-s.F*2*s.sc, b], np.array([1.4, .85])*s.sc), c['foot'], k, .7); continue
            if s.fly:
                a = s.T(4.5, g*3, 8); b = a+(-s.U*4.5+s.F*.5)*s.sc
                for o in (-.8, .8): fill(cv, tube([b, b+(-s.U*2+s.L*o)*s.sc, b+(-s.U*2.6-s.F*1.4+s.L*o)*s.sc], np.array([.8, .7, .3])*s.sc), c['foot'], k, .7)
                fill(cv, tube([a, b], np.array([1.2, .8])*s.sc), c['foot'], k, .7); continue
            a, b = s.at+(s.L*g*3.9+nz(V(s.F[0], 0, s.F[2]))*1.6+UP*3.6)*s.sc, None; f = nz(V(s.F[0], 0, s.F[2])); m = s.at+(s.L*g*3.9+f*.6+UP*1.1)*s.sc
            fill(cv, tube([a, m], np.array([1.2, 1.2])*s.sc), c['foot'], k, .75)
            for o in (-1, 1):
                P = [m+(f*.3+s.L*o*.3)*s.sc, m+(f*2.6+s.L*o*1.1-UP*.3)*s.sc, m+(f*3.6+s.L*o*1.3-UP*2.2)*s.sc]; fill(cv, tube(P, np.array([1.05, .95, .62])*s.sc), c['foot'], k, .75); fill(cv, tube([P[2], P[2]+(-UP*1.2-f*.7)*s.sc], np.array([.5, .12])*s.sc, 4), hx('4a3a3c'), k, .6)
                for u in (.35, .7): e = lerp(P[0], P[1], u); ln(cv, [e-s.L*.8*s.sc+UP*.5*s.sc, e+UP*.95*s.sc, e+s.L*.8*s.sc+UP*.5*s.sc], .4, a=.6)
    def tail(s, cv):
        k, c = s.k, s.c; sp = 1.0 if s.fly else .28; b = s.T(-6, 0, 8); dn = s.D(-.42, 0, -1) if not s.fly else s.D(-.12, 0, -1)
        for i in (4, -4, 3, -3, 2, -2, 1, -1, 0): L_ = 31-abs(i)*3.4; d = nz(dn+s.L*i*.085*sp*1.6+s.F*abs(i)*.012); pat(cv, b+s.L*i*.55*s.sc, d, nz(np.cross(d, s.F)), L_*s.sc, 3.9*s.sc, mix(c['grd'], c['blu'], .25+.12*(4-abs(i))), k, .8, tip=c['yg'] if abs(i) < 2 else c['tip'])
        for i in (-2, 2, -1, 1, 0): d = nz(dn+s.L*i*.10*sp); pat(cv, s.T(-6.5, i*1.3, 11), d, nz(np.cross(d, s.F)), 12*s.sc, 4.4*s.sc, c['gr'], k, .7)
    def wfold(s, cv, g):
        k, c = s.k, s.c; lf = s.D(-.40, -.17*g, -1); n = s.D(-.15, g, .05); si = nz(np.cross(lf, n))*g; vis = float(np.dot(n, G.cam.b)); o = 1.06+.10*s.puff
        if vis < -.45: return
        Q = lambda f, u, e=0: s.T(f, g*(math.sqrt(max(1, (s.ax(min(1, max(0, (u-6)/27)))[1]*o)**2-(f*.55)**2))+.5+e), u)
        for i in range(6): pat(cv, Q(-3.5-i*.5, 19-i*1.7), nz(lf+si*(.10-.05*i)), si, (23-i*.9)*s.sc, 3.8*s.sc, mix(c['blu'], c['grd'], .2+.12*i), k, .85, tip=c['tip'])
        for i in range(7): pat(cv, Q(-6.2+i*1.15, 20.5-i*.3), nz(lf+si*(-.02+.035*i)), si, (15-i*.7)*s.sc, 4.1*s.sc, mix(c['grd'], c['gr'], .25+.08*i), k, .85)
        for r_, (u0, L_, W_, m) in enumerate(((23.6, 8.6, 3.9, 6), (26.6, 6.2, 3.3, 6), (29.0, 4.6, 2.9, 5))):
            for i in range(m): f = -6+i*(10.5/(m-1)); pat(cv, Q(f, u0-abs(f+.5)*.32, .5+r_*.35), nz(lf+si*.03*i), si, L_*s.sc, W_*s.sc, mix(c['gr'], c['grl'], .12*r_+.05*i) if not (r_ == 1 and i in (3, 4)) else c['red'], k, .75, rach=r_ < 2)
        h = [Q(a, b, .9) for a, b in ((-3.2, 28.6), (-1, 30), (1.6, 29.8), (3.6, 28))]
        for i, q in enumerate(h): pat(cv, q+s.U*.6*s.sc, nz(lf+si*.08*(i-1)), si, 4.2*s.sc, 3.2*s.sc, mix(c['gr'], c['grl'], .35), k, .7, rach=0)
    def wopen(s, cv, g):
        k, c, w = s.k*s.span, s.c, s.wing; q_ = s.sc*s.span; th = math.radians(-18+50*w) if not s.fly else math.radians(34); out = nz(s.L*g*math.cos(th)+(s.U if not s.fly else nz(np.cross(s.L, s.F)*-1)*0+UP)*math.sin(th)); bk = -s.U if s.fly else nz(-s.U-s.F*.25); bk = nz(bk-out*np.dot(bk, out)); n = nz(np.cross(out, bk))*g; X = .5+.5*w
        S = s.T(1.5, g*6.3, 27); E = S+(out*13*X-bk*1.5)*q_; H = E+(out*13*X-bk*4.5+UP*1.2)*q_; top = np.dot(n, G.cam.b)*(1 if np.dot(n, s.F) < 0 else -1) > 0; sh_ = (lambda q: q) if top else (lambda q: mix(q, (190, 196, 120), .38))
        def P(q0, d, L_, W_, col, tip=None, w_=.85): pat(cv, q0, d, nz(np.cross(d, n)), L_*q_, W_*q_, sh_(col), k, w_, tip=None if tip is None else sh_(tip))
        for i in range(9): u = i/8; a = math.radians(lerp(8 if w > .6 else 30, 74, u)); P(H-out*u*2.5*q_, nz(out*math.cos(a)+bk*math.sin(a)+UP*.10*(1-u)), 25.5-7.5*u-1.5*(i == 0), 4.6, mix(c['blu'], c['grd'], .15+.5*u), c['tip'])
        for i in range(8): u = i/7; P(lerp(H, E, u)+bk*.8*q_, nz(bk+out*(.24-.16*u)), 16.5-u*1.0, 4.6, mix(c['grd'], c['blu'], .45-.35*u), c['grd'])
        for i in range(5): u = i/4; P(lerp(E, S, u)+bk*.8*q_, nz(bk+out*(.06-.16*u)), 14.5-u*3, 4.8, mix(c['grd'], c['gr'], .5))
        ch = [S, E, H, H+(out*5+bk*1.6)*q_]
        def at(u): u *= 3; i = min(2, int(u)); return lerp(ch[i], ch[i+1], u-i)
        for r_, (L_, W_, m) in enumerate(((9.6, 4.6, 12), (6.4, 3.9, 14), (4.0, 3.2, 16))):
            for i in range(m): u = 1-i/(m-1); P(at(u*.98)+bk*(.2-.2*r_)*q_, nz(bk+out*(.05+.75*max(0, u-.62)*2)), L_*(1-.22*u), W_, mix(c['gr'], c['grl'], .12+.2*r_) if not (r_ == 1 and .06 < u < .32) else c['red'], None, .7)
        fill(cv, tube([S-out*2*q_, lerp(S, E, .5), E, H, ch[3]], np.array([2.5, 1.9, 1.5, 1.2, .5])*q_), sh_(mix(c['gr'], c['grl'], .4)), k, .8)
        for i in range(15): u = i/14; q = at(u*.96)-bk*1.1*q_; P(q, nz(bk+out*.9), 3.0, 2.0, mix(c['gr'], c['grl'], .45), None, .5)
    def head(s, cv):
        k, c = s.k, s.c; v = headvol(s.hc, s.hf, s.hu, .122*s.sc); K = v.k; b = s.beak; F = v.z((0, 0, 1)); f = lambda p, col, w=1., **q: fill(cv, p, col, K*9.6, w, **q)
        H = U(v.e((0, -4, 0), (58, 56, 62)), v.e((0, 18, 16), (50, 40, 46)), v.e((0, 44, -8), (56, 34, 54)))
        def dc(cv2):
            cv2.drawPath(v.e((0, -46, 6), (50, 26, 56)), paint(c['grl'], .55, blur=9*K)); cv2.drawPath(v.e((0, -10, -52), (52, 50, 30)), paint(mix(c['blu'], c['gr'], .45), .5, blur=12*K))
            r = np.random.default_rng(5)
            for i in range(420):
                y = 1-2*(i+.5)/420; a = i*2.39996; h = math.sqrt(1-y*y); q = np.array([h*math.sin(a)*57, y*58, h*math.cos(a)*61])
                if v.z(q) < 6 or (q[2] > 34 and abs(q[0]) < 24 and q[1] > -16): continue
                d = np.array([q[0]*.10, 5+abs(q[1])*.04, -7.]); A = v.p([q-d*.5, q+d*.5+[2, 0, 0], q+d*1.0]); ln2(cv2, A, .42, dk(c['gr'], .50) if i % 4 else lt(c['grl'], .3), r.uniform(.35, .7))
        f(H, c['gr'], 1.05, deco=dc, am=1.2)
        # bo'yinbog': qora iyak chizig'i va pushti halqa
        cv.save(); cv.clipPath(H, skia.ClipOp.kIntersect, True)
        def band(y, z0, w, col, a0=-3.1, a1=3.1):
            P = [q for q in [(math.sin(a)*58, y+13*math.cos(a), math.cos(a)*56+z0) for a in np.linspace(a0, a1, 40)] if v.z((q[0], 0, q[2]-z0)) > -3]
            if len(P) > 3: P.sort(key=lambda q: v.p(q)[0][0]); cv.drawPath(limb(v.p(P[::2]), [w*K]*3, 4), paint(col))
        band(49, -4, 4.2, c['rose']); band(43, -4, 2.4, BLKN); cv.restore()
        for g in (-1, 1):
            if 0: ln2(cv, v.p([(g*26, 30, 47), (g*36, 35, 38), (g*47, 38, 22)]), 1.6, BLKN, .8)
        # ko'zlar: uzoqdagisi avval
        far = sorted((-1, 1), key=lambda g: v.z((g*44, -8, 34)))
        if F > -.75:
            for g in far: 
                if not (abs(F) < .75 and v.z((g, 0, 0)) < -.35): s.oko(cv, v, K, g) if g == far[0] else None
            j = b*24
            if b > .05: f(v.e((0, 22, 52), (15, 12+j*.5, 14)), hx('4a1c22'), .7, shade=0, rim=0); f(limb(v.p([(0, 26+j*.4, 52), (0, 27+j*.6, 68), (0, 23+j*.5, 76)]), [7*K, 6.5*K, 4*K]), hx('c97b78'), .6)
            f(U(limb(v.p([(0, 28+j*.5, 46), (0, 36+j, 60), (0, 32+j, 74)]), [17*K, 13*K, 6*K]), v.e((0, 26+j*.6, 48), (19, 11, 15))), c['bkd'], .85)
            up = U(limb(v.p([(0, -4, 48), (0, -5, 64), (0, 4, 78), (0, 19, 87), (0, 36, 87), (0, 49, 80)]), [18*K, 19.5*K, 18*K, 13.5*K, 8*K, 1.5*K], 9), v.e((0, 6, 54), (24, 17, 16)))
            def db(cv2):
                cv2.drawPath(limb(v.p([(6, -12, 62), (6, -2, 84), (4, 16, 96)]), [3*K, 4.5*K, 2*K]), paint((255, 214, 190), .75, blur=1.6*K)); cv2.drawPath(limb(v.p([(0, 30, 92), (0, 42, 88), (0, 52, 80)]), [10*K, 7*K, 4*K]), paint(c['bkd'], .6, blur=3*K))
                for g in (-1, 1): ln2(cv2, v.p([(g*21, 14, 58), (g*15, 19, 70), (g*8, 24, 80)]), .7, c['bkd'], .8)
            f(up, c['bk'], 1., deco=db)
            f(limb(v.p([(-17, -5, 57), (-8, -14, 60), (0, -16, 61), (8, -14, 60), (17, -5, 57)]), [5*K, 7.5*K, 7.5*K, 7.5*K, 5*K]), hx('d8b2a0'), .7)
            for g in (-1, 1):
                if v.z((g*9, -12, 66)) > 8: cv.drawPath(circ(v.p((g*9, -13, 67))[0], 2.2*K), paint((70, 36, 40)))
            s.oko(cv, v, K, far[1])
        else:
            for g in far:
                if v.z((g*.8, 0, .4)) > .12: s.oko(cv, v, K, g)
        for i, (x, h) in enumerate(((-6, 13), (4, 17), (12, 11))): 
            q = v.p([(x, -54, 16), (x*1.2, -60-h*.5, 6), (x*1.5, -60-h, -10)]); f(limb(q, [5*K, 4.5*K, .8*K], 5), c['grl'], .7)
    def oko(s, cv, v, K, g):
        n = np.array([g*.80, -.06, .60]); f = float((v.R@nz(n))[2])
        if f < .10: return
        c0 = v.p((g*45, -9, 34))[0]; r = 20.5*K; rx = r*min(1, .30+f*.80); ro = math.atan2(v.M[1, 0], v.M[0, 0]); ux, uy = v.M[:, 0]/K, v.M[:, 1]/K; sd = v.z((g, 0, 0)); c0 = c0+ux*g*3*K*(1-f)*0
        fill(cv, circ(c0, rx*1.28, r*1.22, ro), mix(hx('e9c3a2') if not s.dull else hx('b9aa9e'), s.c['grl'], .75 if s.eye < .1 else 0), K*9, .7, shade=.2, rim=0)
        E = circ(c0, rx, r, ro); cv.drawPath(E, paint(hx('fff6dc'))); cv.save(); cv.clipPath(E, skia.ClipOp.kIntersect, True)
        e = s.eye; go = c0+ux*(s.look[0]*rx*.42)-uy*(s.look[1]*r*.40); ps = .98 if e > .1 else .9
        cv.drawPath(circ(go, rx*.86, r*.86, ro), paint(hx('d98a2b'))); cv.drawPath(circ(go, rx*.86, r*.86, ro), paint(hx('6a3414'), .9, w=max(1, 1.6*K)))
        cv.drawPath(circ(go+uy*r*.25, rx*.6, r*.45, ro), paint(hx('f7c65a'), .8, blur=2.4*K)); cv.drawPath(circ(go, rx*.56*ps, r*.56*ps, ro), paint((24, 16, 22)))
        if s.refl:      # qorachiqdagi xotira: shox va yiqilayotgan to'ti
            cv.save(); cv.clipPath(circ(go, rx*.54, r*.54, ro), skia.ClipOp.kIntersect, True); cv.drawPath(circ(go, rx*.56, r*.56), paint(hx('2f7a5c'))); cv.drawPath(circ(go+uy*r*.62, rx*.8, r*.35), paint(hx('174f38')))
            cv.drawPath(limb([go+ux*rx*.3-uy*r*.6, go+ux*rx*.26+uy*r*.6], [r*.07, r*.09]), paint(hx('3a2618'))); cv.drawPath(limb([go-ux*rx*.6-uy*r*.10, go-uy*r*.17, go+ux*rx*.3-uy*r*.2], [r*.03, r*.05, r*.06]), paint(hx('3a2618')))
            m = go-ux*rx*.12+uy*r*.18; cv.drawPath(limb([m-ux*rx*.15-uy*r*.07, m, m+ux*rx*.17+uy*r*.12], [r*.06, r*.085, r*.015]), paint(hx('b6ea62'))); cv.drawPath(limb([m, m+ux*rx*.02-uy*r*.2], [r*.05, r*.01]), paint(hx('8fcf4a'))); cv.drawPath(circ(m-ux*rx*.2-uy*r*.09, r*.035), paint(hx('d8372c'))); cv.restore()
        cv.drawPath(circ(go+[-rx*.24, -r*.28], rx*.24, r*.24), paint((255, 255, 255))); cv.drawPath(circ(go+[rx*.24, r*.26], rx*.12, r*.12), paint((255, 244, 214), .85)); cv.drawPath(circ(c0-uy*r*1.05, rx*1.5, r*.55, ro), paint((40, 40, 70), .35, blur=2*K))
        gc = mix(s.c['gr'], s.c['yg'], .3); lu = 1-min(1, max(0, e)); inn = -g*s.brow*.34 if abs(sd) < .9 else 0
        if lu > .03 or s.brow:
            y = -1.05+(2.1 if lu < .7 else 2.1-.55*(lu-.7)/.3)*lu; a, b = c0-ux*rx*1.4+uy*r*(y-inn*(1)), c0+ux*rx*1.4+uy*r*(y+inn); m = (a+b)/2+uy*r*(.20 if lu > .6 else -.18); L = cr([a, m, b]); cv.drawPath(poly(np.r_[L, [b-uy*r*4, a-uy*r*4]]), paint(gc)); stroke(cv, L[::2], 1.0, taper=False)
            if lu > .85: [stroke(cv, [m+ux*rx*q+uy*r*.06, m+ux*rx*q*1.25+uy*r*.36], .8, a=.8) for q in (-.7, -.25, .25, .7)]
            if lu < .85: stroke(cv, L[::2]-uy*r*.28, .5, dk(gc, .6))
        elif 1: pass
        if e < .75: a, b = c0-ux*rx*1.4+uy*r*(1.0-.45*lu), c0+ux*rx*1.4+uy*r*(1.0-.45*lu); L = cr([a, (a+b)/2+uy*r*.12, b]); cv.drawPath(poly(np.r_[L, [b+uy*r*3, a+uy*r*3]]), paint(gc))
        cv.restore(); cv.drawPath(E, paint(INK, w=LW[0]*.85))
        if e > .3: stroke(cv, cr([c0-ux*rx*1.05-uy*r*.35, c0-uy*r*1.06, c0+ux*rx*1.05-uy*r*.35])[::2], 1.5)
        bi = s.brow; a, b = c0-ux*g*rx*1.0-uy*r*(1.34-bi*.34*1.0), c0+ux*g*rx*1.1-uy*r*(1.30+bi*.20); stroke(cv, [a, (a+b)/2-uy*r*.22, b], 2.0, dk(s.c['grd'], .75), a=.9)
def lone(cv, at, sc=1, rt=(0, 0, 0)):
    """yolg'iz pat"""
    d = V(0, 1, 0); a = V(1, 0, 0); 
    for ax, q in ((V(1, 0, 0), rt[0]), (V(0, 0, 1), rt[1]), (V(0, 1, 0), rt[2])): d = rot(d, ax, -q); a = rot(a, ax, -q)
    if abs(np.dot(nz(np.cross(a, d)), G.cam.b)) < .5: a = nz(np.cross(d, G.cam.b))
    k = float(G.cam.k(at)[0])*sc; lw = LW[0]; LW[0] = min(5.5, max(1.3, 1.3*k**.5)); L = 26*sc; t = np.linspace(0, 1, 26); wd = np.sin(np.pi*np.clip(t*.93+.05, 0, 1))**.62*3.1*sc; bend = np.sin(t*2.2)*2.2*sc; ax_ = at+np.outer(t*L, d)+np.outer(bend, a)
    pl = np.outer(np.clip((t-.12)*9, 0, 1)*wd, a); P = np.r_[ax_-pl, (ax_+pl)[::-1]]; p = poly(P2(P))
    for u in (.34, .62): i = int(u*25); q = P2(np.array([ax_[i], ax_[i+2]+pl[i]*1.25, ax_[i]+pl[i]*1.25])); p = D(p, poly(q))
    def dc(v):
        v.drawPath(circ(P2(ax_[22])[0], k*6), paint(YG, .85, blur=k*2)); v.drawPath(circ(P2(ax_[6])[0], k*6), paint(GRD, .7, blur=k*2.4))
        for i in range(3, 26):
            for g in (-1, 1): ln(v, [ax_[i-1], ax_[i-1]+pl[i-1]*g*.5+d*1.0*sc, ax_[i-1]+pl[i-1]*g+d*2.2*sc], .42, dk(GR, .5) if i % 3 else lt(GRL, .4), .6)
    fill(cv, p, GR, k, .95, deco=dc); cv.drawPath(tube([ax_[0]-d*4*sc, ax_[4], ax_[14], ax_[25]], np.array([.42, .42, .28, .06])*sc, 6), paint(hx('f4ecc8'))); ln(cv, [ax_[0]-d*4*sc, ax_[8], ax_[20]], .4, a=.7)
    r = np.random.default_rng(2)
    for i in range(9): g = 1 if i % 2 else -1; b = ax_[1+i//4]; ln(cv, [b, b+a*g*r.uniform(1, 2.4)*sc-d*r.uniform(.2, 1.6)*sc, b+a*g*r.uniform(2, 3.6)*sc+d*r.uniform(-1, 1.2)*sc], .5, hx('dfe9bd'))
    LW[0] = lw
