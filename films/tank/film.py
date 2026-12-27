"""Танк чӣ тавр кор мекунад (2-nashr): bitta uzluksiz kamera, to'liq detalli 2D T-72. 1080x1920."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parts import *
import t72; from arm2d import arm, wrap, TANKER
from scipy.interpolate import PchipInterpolator as PCH
HERE = os.path.dirname(os.path.abspath(__file__)); load_subs(HERE+'/audio/subs.json')
T = timemap([]); LEAD = .25; END = T(79.92)+1.1; N = int(END*FPS); FIRE = 62.72   # hamma vaqtlar ovoz vaqti (v)
seg = lambda v, a, b: smooth((v-a)/(b-a))
bump = lambda v, a, b, d=.35: seg(v, a, a+d)*(1-seg(v, b-d, b))
# ---------- yurish: tezlik sm/s
SP = PCH([-1, 2.2, 2.75, 4.1, 4.5, 5.6, 6.1, 8.2, 8.8, 23.2, 23.6, 25.7, 26.1, 37.0, 37.3, 40.9, 41.4, 53.2, 53.7, 60.9, 61.3, 99], [380, 380, 0, 0, 330, 330, 760, 760, 0, 0, 230, 230, 0, 0, 120, 120, 0, 0, 640, 640, 0, 0]); _g = np.arange(-1, 90, .01); _o = np.cumsum(SP(_g))*.01; OFF = lambda v: float(np.interp(v, _g, _o))
AMP = PCH([-1, 2.3, 2.7, 4.4, 5.6, 6.2, 8.2, 8.8, 53.2, 53.8, 60.8, 61.2, 99], [.22, .22, 0, .3, .3, 1, 1, 0, 0, 1, 1, 0, 0])
def susp(v):
    a = float(AMP(v)); o = OFF(v); p = a*(2.6*math.sin(o*.0135)+1.5*math.sin(o*.031+1)); b = a*(5*math.sin(o*.017+.6)+3*math.sin(o*.037)); dy = np.array([a*7*max(0, math.sin((o+x)*.021)+.35*math.sin((o+x)*.053+1)) for x in WX]); q = v-2.62
    if q > 0: p -= 3.2*math.exp(-q/.28)*math.sin(q*9); b -= 7*math.exp(-q/.3)*math.sin(q*10)
    q = v-FIRE
    if q > 0: p += 3.4*math.exp(-q/.28)*math.cos(q*9)*min(1, q*30); b += 3*math.exp(-q/.3)*math.sin(q*12)
    return p, b, dy
# ---------- bitta kamera yo'li: v, burchak, ko'z balandligi, zum, nishon, og'ish
CK = np.array([(-.5, 70, 215, .98, 150, 95, 0, -2), (1.2, 58, 240, 1.02, 125, 95, 0, 0), (2.4, 47, 190, 1.12, 130, 90, 20, 1), (3.2, 58, 135, 1.30, 170, 80, 40, -1), (4.1, 60, 140, 1.32, 175, 78, 40, -1), (4.7, 36, 165, 1.95, 170, 60, 130, 1), (5.6, 30, 175, 1.85, 130, 62, 120, 1), (6.4, 20, 215, 1.02, 110, 115, 0, 0), (8.2, 15, 215, 1.06, 120, 115, 0, 0), (9.0, 14, 225, 1.45, 40, 125, 0, 0), (9.9, 15, 230, 1.55, 20, 125, 0, 0), (10.6, 30, 245, 1.05, 90, 110, 0, 1), (11.5, 50, 250, 1.05, 120, 100, 0, 0), (12.3, 15, 228, 1.85, 40, 132, 0, 0), (13.8, 11, 225, 2.12, 58, 134, 0, 0), (14.5, 25, 400, 1.55, -190, 170, 0, -1), (16.3, 32, 390, 1.75, -205, 185, 0, 0), (17.1, 50, 390, 3.0, -230, 285, 0, 1), (19.9, 66, 380, 2.7, -230, 295, 0, -2), (20.7, 52, 200, 2.0, 300, 100, 120, 1), (22.1, 56, 190, 2.15, 310, 98, 130, 0), (23.0, 50, 190, 2.0, 310, 125, 130, -1), (23.6, 24, 120, 2.2, 150, 42, 168, 0), (25.6, 18, 110, 2.2, 60, 42, 168, 0), (26.4, 14, 150, 1.12, 20, 80, 100, 0), (27.9, 12, 150, 1.15, 10, 80, 100, 0), (28.6, 62, 170, 1.9, 240, 60, 120, 1), (29.7, 66, 200, 1.75, 240, 62, 100, 0), (30.5, 68, 820, 1.02, 40, 80, 0, 0), (33.9, 18, 900, 1.05, 40, 80, 0, 0), (34.7, 36, 190, 2.0, 60, 62, 170, -1), (36.7, 44, 190, 1.9, 60, 62, 190, 0), (37.6, 40, 175, 2.25, 45, 58, 150, 1), (41.0, 52, 185, 2.15, 45, 60, 140, 0), (42.0, 44, 420, 1.35, 20, 170, 0, -1), (42.9, 38, 420, 2.1, 12, 170, 0, 0), (43.8, 34, 330, 1.95, 8, 128, 0, 0), (45.3, 36, 335, 2.0, 8, 122, 0, 0), (46.4, 42, 360, 2.75, 12, 82, 0, 0), (48.7, 32, 380, 2.6, 12, 80, 0, 1), (49.6, 16, 260, 3.1, -14, 148, 0, 0), (51.6, 11, 235, 3.35, -6, 166, 0, 0), (53.0, 10, 230, 2.4, 40, 165, 0, 0), (54.0, 34, 225, .9, 230, 115, 0, 1), (55.6, 30, 215, 1.0, 270, 120, 0, 0), (56.6, 34, 250, 3.1, 60, 192, 145, 0), (59.4, 26, 240, 3.2, 62, 194, 145, 0), (60.2, 32, 230, 2.1, 440, 178, 0, 0), (61.0, 38, 230, 2.4, 490, 180, 0, 0)])
_C = [PCH(CK[:, 0], CK[:, k] if k != 3 else np.log(CK[:, 3])) for k in range(1, 8)]
def camv(cv, v, sx=0, sy=0): q = [float(f(v)) for f in _C]; cam(cv, q[0], q[1], math.exp(q[2]), tuple(q[3:6]), q[6], ax=540+sx, ay=830+sy); return q[0], math.exp(q[2])
HEAD = lambda v: 0. if v < 29.6 else float(_C[0](min(v, 33.95))-_C[0](29.6))
def shk(v, L): a = sum(k*math.exp(-(v-b)/.13) for b, k in L if 0 <= v-b < 1.); return a*math.sin(v*97), a*math.cos(v*83)
def lab(cv, s, x, y, z, size, k, c='#ffb23e', r=-4):
    """yozuv sahna ichida: kamera bilan birga yuradi"""
    if k <= 0: return
    cv.save(); cv.translate(float(x), float(y)); cv.scale(1/z*1., 1/z); cv.rotate(r); e = back(k, 2.); cv.scale(max(.01, e), max(.01, e)); text(cv, s, 0, size*.36, size, c, 900, a=cl(k*3), out=INK, ow=size*.17); cv.restore()
MUDC = ('#4a321d', '#6d4c2f', '#93704c')
def trail(cv, v, z0=140, n=9, front=False):
    """zanjir orqasidan chang (loyda loy)"""
    mud = MUDK(v); st = .13; k0 = math.floor(v/st)
    for j in range(n, -1, -1):
        te = (k0-j)*st; sp_ = float(SP(te))
        if sp_ < 120: continue
        age = v-te; x = -270-(OFF(v)-OFF(te))*.62; X, Y = R(x, 4, z0); dust2(cv, float(X), float(Y), age, (24+sp_*.05)*(1+.5*rnd(k0-j, 3)), k0-j, .95, MUDC if mud > .5 else ('#a68a5e', '#cdb387', '#ecd9ae'), .8, 8)
MUDK = lambda v: bump(v, 4.05, 5.95, .3)
def splash(cv, v):
    """loy sachrashi: g'ildirak oldidan"""
    k = MUDK(v)
    if k < .2: return
    for i in range(46):
        p = .55+.3*rnd(i, 3); q = ((v+rnd(i, 1)*p) % p); n = int((v+rnd(i, 1)*p)/p); x0 = (210, -230, 80)[i % 3]; vx = -120-260*rnd(i+n, 4)+(260 if i % 3 == 0 else 0); vy = 150+260*rnd(i+n*3, 5); y = vy*q-620*q*q
        if y < 0: continue
        X, Y = R(x0+vx*q, 6+y, 168+40*rnd(i, 6)); r = 2.5+7*rnd(i+n, 7); cv.drawPath(sp(cat([(X+r*math.cos(a)*(1+.5*rnd(j, i)), Y+r*math.sin(a)*(1.1+.5*rnd(j, i+2))) for j, a in enumerate(np.linspace(0, 6.28, 7)[:-1])], n=4)), pt('#1d1209')); cv.drawCircle(float(X), float(Y), r*.8, pt(MUDC[(i+n) % 3]))
# ---------- tashqi ko'rinish
STX = 175.   # tosh joyi
def stone_dy(v):
    o = OFF(v)-OFF(37.05); xs = np.array([STX-o, STX+250-o]); return np.array([sum(24*math.exp(-((x-q)/30)**2) for q in xs) for x in WX])*seg(v, 36.9, 37.3)*(1-seg(v, 41.2, 41.7)), xs
ENG = (15.2, [15.45, 15.9], 16.38); TRK = (21.05, [21.3, 21.75], 22.2); TOR = (35.5, [35.75, 36.12], 36.5)
def outside(cv, v, t, W_=1.):
    p, b, dy = susp(v); o = OFF(v); el = -p*float(AMP(v)); rec = 44*(max(0, 1-abs(v-FIRE-.05)/.05) if v < FIRE+.05 else math.exp(-(v-FIRE-.05)/.17)) if v > FIRE else 0
    L = [(2.62, 7), (ENG[2], 9), (TRK[2], 9), (TOR[2], 8), (FIRE, 46)]; sx, sy = shk(v, L); th, z = camv(cv, v, sx, sy); head = HEAD(v); offL = None; no = set(); hide = (); glow = 0; mids = []; post_ = []; skirt = 1.
    if 29.6 < v < 34.4: a = seg(v, 29.9, 33.95); offL = o+a*40; o += a*330   # joyida burilish
    # ----- motor
    if 14.0 < v < 20.45:
        up = seg(v, 14.35, 15.1); d, k = pull(v, 0, ENG[1], ENG[2]); ey = 104+min(d, 178)+3*math.sin(t*2)*(v > 17); rk = 2.4*k; p += rk*.5; b += 2.2*k
        def eng(c):
            plate(c, F((-292, 151.6, -78), (-180, 151.6, -78), (-180, 151.6, 78), (-292, 151.6, 78)), dict(d='#050604', s='#0a0b08', b='#14160f', l='#20241a', h='#30362a'), 0, ol=3, rough=.3, wear=0); weld(c, F((-292, 152, -78), (-292, 152, 78), (-180, 152, 78), (-180, 152, -78), (-292, 152, -78)), 3)
            q = seg(v, 14.3, 14.75); plate(c, F((-292-0*q, 153+4*q, -78-150*q), (-180, 153+4*q, -78-150*q), (-180, 153+4*q, 78-150*q), (-292, 153+4*q, 78-150*q)), OL, .4, seed=71) if q < .98 else None
            if q < .98: [ink(c, F((-284, 153.6+4*q, zz-150*q), (-188, 153.6+4*q, zz-150*q)), 2.4) for zz in range(-66, 70, 12)]
        mids.append(eng)
        def ec(c):
            c.save()
            if ey < 185: c.clipPath(sp(np.vstack([F((-292, 152, 78), (-180, 152, 78), (-180, 152, -78), (-292, 152, -78))[[0, 1]], [(R(-180, 152, 78)[0]+400, R(-180, 152, 78)[1]), (R(-180, 152, 78)[0]+400, -4000), (R(-292, 152, 78)[0]-400, -4000), (R(-292, 152, 78)[0]-400, R(-292, 152, 78)[1])]])), True)
            f = (v-16.68)/1.08*12.4 if v > 16.66 else -1; run_ = seg(v, 17.6, 18.)*1.3
            with R.at(Mt(-236, ey, 0)): engine(c, t, run_, f if f >= 0 else -1, .9*seg(v, 17.8, 18.1)); tp_ = R(0, 88, 0); sl = [(R(0, 34, zz), 0) for zz in (-50, 0, 52)]
            if v > 15.1: [(ink(c, [tp_+[0, 4], q_], 7, v=0), ink(c, [tp_+[0, 4], q_], 3.6, CR['b'], v=0), bolt2(c, q_[0], q_[1], 4)) for q_, _ in sl]; bolt2(c, tp_[0], tp_[1]+5, 9)
            cy = -(1-up)*560; claw(c, tp_[0], tp_[1]+cy+6-8*(1-seg(v, 15.05, 15.2)), 1.25, .85*(1-seg(v, 15.05, 15.22))+.06, 1.3*math.sin(t*31)*k); c.restore(); X, Y = R(-236, 156, 40); debris(c, float(X), float(Y), v-ENG[2], .7, 18, 5)
            if v > 17.8: n = int(39*min(1, (v-17.8)/1.0))*20; X, Y = R(-236, ey+70, 0); lab(c, str(n), X+318/z, Y-40/z, z, 178, (v-17.8)/.3, r=-5); [dust2(c, float(R(-206, ey+20, -50+i*20)[0])+30, float(R(-206, ey+20, -50+i*20)[1])-10*rnd(i, 3), (t*1.7+rnd(i, 1)) % 1, 17, i+int(t*1.7+rnd(i, 1))*7, 1., ('#3a3a3c', '#5a5a5c', '#858583'), .7, 6) for i in range(6)]
        post_.append(ec)
    # ----- zanjir
    if 20.3 < v < 23.32:
        dn = seg(v, 20.45, 21.0); d, k = pull(v, 0, TRK[1], TRK[2], 3.); d = min(d, 118); free = v >= TRK[2]; p += .8*k; hide = (lambda x, y: x > 262 and y > 50,) if v > TRK[1][0]-.02 else ()
        def tc(c):
            tip = np.array([330+d*.35, 96+d*.62]); X, Y = R(tip[0], tip[1]+4, 139)
            if hide:
                sw = 9*math.sin((v-TRK[2])*7)*math.exp(-(v-TRK[2])/.8) if free else 0
                P = [(254, 107), (290, 109+d*.3), tip, (322+d*.1, 66+d*.2), (285, 45)] if not free else [tip+[-52+sw*.4, -64], tip+[-34, -20], tip, tip+[14+sw*.4, -34], tip+[8+sw, -78]]
                strip(c, P, 110, 168, 1. if 1 else -1)
            claw(c, X, Y-(1-dn)*520, 1.15, .7*(1-seg(v, 21.0, 21.18))+.1, 14+1.2*math.sin(t*33)*k); X, Y = R(300, 70, 150); debris(c, float(X), float(Y), v-TRK[2], .7, 16, 8)
        post_.append(tc)
    if 23.3 < v < 29.: glow = bump(v, 23.7, 27.9, .5)
    # ----- torsion
    if 34. < v < 41.9:
        skirt = 1-seg(v, 34.1, 34.6)+seg(v, 41.3, 41.7); sd, xs = stone_dy(v); dy = dy+sd; b += sd.mean()*.5; d, k = pull(v, 0, TOR[1], TOR[2], 5.); d = min(d, 128); ret = seg(v, 36.98, 37.35); d *= 1-ret; TW = sd*4.6
        def bars(c):
            c.save(); a = seg(v, 34.4, 34.9)*(1-seg(v, 41.2, 41.5)); c.saveLayerAlpha(None, int(235*a)); [torsion(c, x+24, 52, -96, 106, TW[i], 4.6, min(1, sd[i]/22)) for i, x in enumerate(WX) if i != 3 or v > 37.3]; c.restore(); c.restore()
        mids.append(bars)
        def tb(c):
            if v < 37.35:
                torsion(c, 76, 52, 60+d, 178+d, 260*k, 5.4); X, Y = R(76, 52, 182+d); cm = seg(v, 34.75, 35.35)*(1-seg(v, 36.95, 37.2)); claw(c, X-(1-cm)*420, Y-(1-cm)*250+6, .85, .6*(1-seg(v, 35.35, 35.5))+.04, -58+1.5*math.sin(t*34)*k); X, Y = R(76, 52, 165); debris(c, float(X), float(Y), v-TOR[2], .55, 14, 11)
        post_.append(tb)
        def st(c, fr_):
            for i, x in enumerate(xs):
                if v < 36.9 or abs(x) > 420: continue
                q = [(x-44, 0), (x-34, 12), (x-14, 24), (x+8, 25), (x+30, 15), (x+46, 0)]
                if fr_: plate(c, np.array([R(a_, h_, 176) for a_, h_ in q]), dict(d='#2a241c', s='#5a5042', b='#8a7d68', l='#b3a58a', h='#e0d4b8'), .1, ol=3, rough=1.4, seed=i+3); ink(c, F((x-12, 23, 176), (x-6, 13, 176), (x-14, 4, 176)), 2.2, a=.8)
                else: plate(c, np.array([R(a_, h_, 176) for a_, h_ in q[1:5]]+[R(a_, h_, 108) for a_, h_ in q[1:5]][::-1]), dict(d='#2a241c', s='#5a5042', b='#8a7d68', l='#b3a58a', h='#e0d4b8'), .5, ol=2., rough=1.4, seed=i+5)
        pre = st; ga = 1-.62*seg(v, 37.7, 38.3)*(1-seg(v, 40.6, 41.2))
    else: pre = None; ga = 1.
    scene(cv, th, z, OFF(v), head, MUDK(v)); cast(cv)
    if pre: pre(cv, 0)
    if v < 9.5 or 53 < v < 61.5: trail(cv, v, -140)
    tank34(cv, o, dy, p, b, el, rec, offL, no, (lambda c: [m(c) for m in mids]) if mids else None, hide, glow, 0, skirt, ga); pre and pre(cv, 1); splash(cv, v)
    if v < 9.5 or 53 < v < 61.5: trail(cv, v)
    [q(cv) for q in post_]
    if 2.5 < v < 4.3:   # vazni
        for zz, i in ((150, 0), (-150, 9)): X, Y = R(150-200*(i > 0), 2, zz); dust2(cv, float(X), float(Y), v-2.62, 150, i, 1.5, n=14)
        X, Y = R(60, 330, 0); lab(cv, '41 ТОННА', X, Y, z, 150, (v-2.85)/.3 if v < 4.05 else 1-(v-4.05)/.15)
    if 10.0 < v < 11.9: X, Y = R(20, 330, 0); lab(cv, 'Т-72', X, Y, z, 210, (v-10.35)/.3 if v < 11.65 else 1-(v-11.65)/.12)
    if 25.8 < v < 28.2:   # vazn yerga yoyiladi
        k = bump(v, 26.1, 28.05, .3)
        for i in range(12): x = -215+i*38; q = (v*1.6+i*.12) % 1; X, Y = R(x, -4-26*q, 180); arrow(cv, float(X), float(Y)+14, 90, 52, 20, '#ffb23e', k*(1-q), 2.4)
    if 53 < v < 56.4 or 59.6 < v < 61.2:   # stvoldagi piyola
        with R.at(body(p, b)@Mr('z', el, (105, 180, 0))): X, Y = R(552, 191, 0)
        cup(cv, X, Y, 1.15*seg(v, 53.35, 53.7) if v < 58 else .95, t*3)
    if 55.9 < v < 60.3:
        with R.at(body(p, b)): X, Y = R(54, 178, 146); U = R(54, 157, 146)
        H0 = R(54, 178, 146); hen(cv, float(X)/.36, float(Y)/.36, -p*2.4, float(H0[0])/.36+82, float(H0[1])/.36-122, t, .36)
    return th, z
# ---------- ichkari
def inside(cv, v, t):
    sx, sy = shk(v, [(50.05, 5), (51.0, 5), (51.95, 9)]); th, z = camv(cv, v, sx, sy); az = v > 40; scene(cv, th, z, OFF(v), HEAD(v), dark=.35*(az)); full = az and v < 49.4+.3
    rot = 360*.0+ (smooth((v-45.3)/3.05)*196 if az else 8); br = seg(v, 48.9, 49.25)*(1-seg(v, 51.85, 51.98)) if az else 0; crew = 3 if v < 44 and not az else (1 if az else 0)
    cr = (v > 12.35)+(v > 12.75)+(v > 13.12) if v < 20 else 0; cr = 3 if v < 11 else cr
    def mid(c):
        for a, b_, fn in ((49.3, 50.05, sabot), (50.2, 50.98, charge)):
            if a-.05 < v < b_+.35: up = seg(v, a, a+.38); ra = ein((v-a-.42)/(b_-a-.42)); x = -78+(112 if fn is sabot else 92)*ra-(0 if fn is sabot else 6); y = 78+102*up; bx(c, x-24, x+20, y-10, y-7, -9, 9, ST_, w=1.7) if ra < .05 else None; c.save(); ctx = R.at(Mt(x, y, 0)); ctx.__enter__(); fn(c); ctx.__exit__(); c.restore(); ram = x-(30 if fn is sabot else 21); tub(c, (min(-104, ram-4), y, 0), (ram, y, 0), 3.2, C=CR, w=1.6) if ra > 0 else None; bx(c, ram-4, ram, y-6, y+6, -6, 6, RED, w=1.7) if ra > 0 else None
    if not az: cutaway(cv, t, cr, rot=rot, breech=br)
    else:   # ekipaj bilan charxpalak -> o'qlash ko'rinishi: silliq o'tish
        q = seg(v, 49.0, 49.4); A = lambda: cutaway(cv, t, 3, rot=rot, breech=br, full=True, azo=False, lit=int(max(0, (v-47.9)/1.1*22))); B = lambda: cutaway(cv, t, 1, rot=rot, breech=br, mid=mid)
        if q < 1: A()
        if q > 0: cv.saveLayerAlpha(None, int(255*q)); B(); cv.restore()
    if v > 51.9 and v < 52.6: X, Y = R(24, 180, 4); sparks(cv, float(X), float(Y), v-51.97, 40, 14, 4, '#ffe08a', 2.2)
# ---------- ichni ochish: zirh ustidan chiziq o'tadi
WIPE = [(8.95, 9.75, 1), (10.05, 10.5, 0), (11.75, 12.25, 1), (13.9, 14.35, 0), (42.45, 43.1, 1), (53.12, 53.5, 0)]
def tankscene(cv, v, t):
    u = 0.
    for a, b, s in WIPE:
        if v >= a: q = seg(v, a, b); u = q if s else 1-q
    if u <= .001: outside(cv, v, t); return
    if u >= .999: inside(cv, v, t); return
    e = 1180-1280*u; e2 = e-150; L = skia.Path(); L.addPoly([skia.Point(e, -10), skia.Point(1300, -10), skia.Point(1300, 1930), skia.Point(e2, 1930)], True)
    cv.save(); outside(cv, v, t); cv.restore(); cv.save(); cv.clipPath(L, True); cv.save(); inside(cv, v, t); cv.restore(); cv.restore()
    for w, c, a, bl in ((46, '#ff9a2e', .5, 16), (12, '#ffc65a', 1, 0), (4, '#fffbe6', 1, 0)): cv.drawLine(e, -10, e2, 1930, pt(c, a, w, bl))
    for i in range(26): q = (t*2.3+rnd(i, 1)) % 1; y = 1920*rnd(i, 2); x = e-150*y/1920; X, Y = x+(rnd(i, 3)-.3)*190*q, y+150*q*q-60*q*rnd(i, 4); cv.drawLine(X, Y, X-(rnd(i, 3)-.3)*30, Y-14, pt('#ffd98a', 1-q, 4))
# ---------- snaryad qo'lda
def cam2(cv, th, eye, z, roll=0, ax=540, ay=800): cam(cv, th, eye, z, (0, 95, 0), roll, ax, ay)
def s_shell(cv, v, t):
    plate(cv, np.array([(-80, -80), (1160, -80), (1160, 2000), (-80, 2000)], float), IV, -.55, ol=0, rough=1., wear=0, streak=.8); [(ink(cv, [(x-(v-61)*30, -20), (x-(v-61)*30, 1950)], 7, v=0), ink(cv, [(x+6-(v-61)*30, -20), (x+6-(v-61)*30, 1950)], 2.5, IV['l'], .5, v=0), [bolt2(cv, x+30-(v-61)*30, 60+j*120, 8, IV) for j in range(17)]) for x in (210, 640, 1070)]; cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(560, 760), 1100, [col('#000000', 0), col('#000000', .78)]))); cv.save(); cam(cv, 38-4*(v-61), 350, 3.6, (12, 60, 30)); azring(cv, 12+(v-61)*4, full=True); cv.restore(); cv.drawPaint(pt('#0a0e12', .3*seg(v, 61.3, 61.8)))
    d, k = pull(v, 0, [61.12, 61.38], 61.62, 5.); u = seg(v, 61.62, 62.1); X = 520+1.2*k*math.sin(t*60)*4; Y = 1080-d*.0-26*k-(330)*u+7*math.sin(t*2.4)*u; r = -30+22*u+1.6*math.sin(t*1.7)*u; s = 2.5; cv.save(); cv.translate(X, Y); cv.rotate(r)
    arm(cv, TANKER, (230, 250), -128, (500, 640), (740, 1300), 'open', s, 1, .65+.35*k, 'base')
    cv.save(); t72.LW = .42; cam2(cv, 10, 150, 9.6, 0, 0, 0)
    with R.at(Mt(0, 95, 0)): sabot(cv)
    cv.restore(); t72.LW = 1.; wrap(cv, TANKER, [(52+i*62, -78, 86, 9, .78, i, 1) for i in range(4)], s); wrap(cv, TANKER, [(226, 78, -158, -8, .95, 4, 1)], s); cv.restore(); debris(cv, 520, 1090, v-61.62, 1.1, 12, 5)
# ---------- otish
def s_fire(cv, v, t):
    p, b, dy = susp(v); q = v-FIRE; sx, sy = shk(v, [(FIRE, 46), (FIRE+.1, 26)]); rec = 0 if q < 0 else 44*(min(1, q/.05) if q < .05 else math.exp(-(q-.05)/.17)); u = (v-62.5)
    th = 58-7*u; z = .90+.08*u; cam(cv, th, 170, z, (345, 128, 0), -1+2*u, ax=540+sx, ay=850+sy); scene(cv, th, z, OFF(v)); cast(cv, rec); 
    tank34(cv, OFF(v), dy, p, b, 0, rec)
    if q > 0:
        for i, (x, zz) in enumerate(((560, 0), (480, 150), (330, 210), (620, -120), (120, 230), (-120, 220))): X, Y = R(x, 0, zz); dust2(cv, float(X), float(Y), q-.02*i, 120+20*i, i+3, 1.5, n=14)
        X, Y = R(596-rec, 180, 0); X, Y = float(X), float(Y); f = q/.34
        if f < 1:
            m = 1-f*.55; cv.drawCircle(X, Y, 330*m, pt('#ffb23e', .55*(1-f), 0, 60)); cv.save(); cv.translate(X, Y); cv.rotate(14); cv.scale(1.45, 1)
            for R_, c in ((215, '#c8380e'), (165, '#f47a1c'), (112, '#ffc04a'), (66, '#fff6cf')): star(cv, 50*m, 0, R_*m, 11, int(v*30)+R_, c, '#3a0d06' if R_ == 215 else None, 5, .5)
            cv.restore()
        for i in range(5): dust2(cv, X+40+i*46, Y+10-14*i, q-.03*i, 110-9*i, 20+i, 1.1, ('#6c6a68', '#a5a29c', '#d8d3c6'), .9, 12)
    if 0 <= q < .07: cv.resetMatrix(); cv.drawColor(col('#fff6dc', .85*(1-q/.07)))
# ---------- parvoz
def fly(cv, th, eye, z, v, y=250, sp_=9000, blur=True):
    cam(cv, th, eye, z, (0, y, 0), 0, 540, 800); hy = horizon(); sky(cv, (45-th)*16-(v-62)*90, False)
def streaks(cv, t, ang, n=44, a=1.):
    cv.save(); cv.rotate(ang, 540, 960)
    for i in range(n): L = 160+520*rnd(i, 2); s = 2600+2600*rnd(i, 4); x = 1700-((t*s+rnd(i, 3)*3000) % 3000); y = -200+2300*rnd(i, 1); w = 2+7*rnd(i, 6)**2; P = [(x, y-w/2), (x+L, y), (x, y+w/2), (x-14, y)]; cv.drawPath(sp(P), pt('#ffffff' if i % 3 else '#fff0c8', a*(.18+.5*rnd(i, 5))))
    cv.restore()
def flight(cv, v, t, th, z, op=None, cut=0., roll=0., base=330):
    cv.save(); cam(cv, th, base+20, 1.25, (0, base, 0), 0, 540, 800); M_ = (v-62)*70; sky(cv, (45-th)*16-M_, True); ground(cv, OFF(v)+(v-62)*5200, 0, ruts=False); cv.restore(); a = math.degrees(math.atan2(*(np.array([1, 1])*0+0,))) if 0 else 0
    cv.save(); cam(cv, th, base+60, z, (0, base, 0), roll, 540, 800+7*math.sin(t*21)); A = R(-20, base, 0); B = R(20, base, 0); ang = math.degrees(math.atan2(B[1]-A[1], B[0]-A[0])); cv.restore(); streaks(cv, t, ang+roll)
    cv.save(); cam(cv, th, base+60, z, (0, base, 0), roll+.8*math.sin(t*23), 540+5*math.sin(t*31), 800+7*math.sin(t*21))
    with R.at(Mt(0, base, 0)@Mr('x', t*60)):
        tl = [R(-29, 0, 0)]; X, Y = map(float, tl[0])
    with R.at(Mt(0, base, 0)):
        for i in range(3): cv.drawPath(sp([R(-28, 0, 0)+[0, -3.2+i], R(-28, 0, 0)+[0, 3.2-i], R(-210-60*i, 0, 0)+[0, 0]]), pt('#ffffff', .22))
        if op is None: dart(cv)
        else: sabot(cv, op)
        for k in range(3): P = [R(28-k*9, 0, 0)+[-9*j-3, s_*(3+7*j+2*k)] for s_ in (-1, 1) for j in ()]; 
        tipx = R(29, 0, 0); [ink(cv, cat([tipx+[1.5, 0], tipx+[-16, s_*9], tipx+[-52-10*k, s_*(26+9*k)]], False), 1.6, '#ffffff', .75-.2*k, v=0) for s_ in (-1, 1) for k in range(2)]
        if cut > 0:   # ichi yaxlit po'lat
            x1 = -15+33*cut; g = np.vstack([R(*[(x, 1.0, 1.42) for x in (-15, x1)]), R(*[(x, -1.0, 1.42) for x in (x1, -15)])]); cv.save(); cv.clipPath(sp(g), True); cv.drawPaint(pt('#dfe6ea')); [cv.drawPath(sp(F((x, -1.2, 1.42), (x+.45, -1.2, 1.42), (x+2.2, 1.2, 1.42), (x+1.75, 1.2, 1.42))), pt('#66727c')) for x in np.arange(-18, 20, 1.05)]; cv.restore(); ink(cv, g, 1.5, '#ffb23e', close=True)
    cv.restore()
def s_sabot(cv, v, t): flight(cv, v, t, 38-6*(v-63.5), 6.2+.5*(v-63.5), .0+2.1*ein((v-64.35)/1.1)+.12*seg(v, 64.1, 64.4))
def s_dart(cv, v, t): flight(cv, v, t, 27+11*(v-65.4), 9.4+.25*(v-65.4), None, seg(v, 68.0, 68.9), -1)
def s_speed(cv, v, t):
    u = (v-69.42); flight(cv, v, t, 14+3*u, 5.6-.35*u, None, 0, 0); k = seg(v, 69.7, 70.2)
    for i in range(6):   # tovush to'lqini orqada qoladi
        x = 430-150*i-(u*210); a = 150+46*i; cv.drawArc(skia.Rect.MakeLTRB(x-a, 830-a*1.5, x+a, 830+a*1.5), -52, 104, False, pt('#0c0e0a', .5*k, 17)); cv.drawArc(skia.Rect.MakeLTRB(x-a, 830-a*1.5, x+a, 830+a*1.5), -52, 104, False, pt(('#ffffff', '#9fd6e0')[i % 2], .85*k, 9))
    stamp(cv, '×5', 720, 520, 270, (v-70.7)/.25, '#ffb23e', -6)
# ---------- savol
def bore(cv, y, r, w, rif, t, C):
    """stvolning bo'ylama kesimi"""
    x0, x1 = 150, 1140
    for s in (-1, 1): g = np.array([(x0, y+s*r), (x1, y+s*r), (x1, y+s*(r+w)), (x0+22, y+s*(r+w)), (x0, y+s*(r+w-22))], float); cv.save(); cv.clipPath(sp(g), True); cv.drawPaint(pt('#c8ced0')); [cv.drawPath(sp([(x, y+s*r-90), (x+9, y+s*r-90), (x-171, y+s*r+90), (x-180, y+s*r+90)]), pt('#77828a', .85)) for x in range(60, 1400, 25)]; ANC[:] = x0, y; grain(cv, '#39424a', .35, .05, .05, 4, 3); cv.restore(); ink(cv, g, 6, close=True); cv.drawPath(sp([(x0+22, y+s*(r+w)), (x1, y+s*(r+w)), (x1, y+s*(r+w+13)), (x0+30, y+s*(r+w+13))]), pt(C['b'])); ink(cv, [(x0+30, y+s*(r+w+13)), (x1, y+s*(r+w+13))], 5)
    b = np.array([(x0, y-r), (x1, y-r), (x1, y+r), (x0, y+r)], float); plate(cv, b, ST_ if rif else CR, -.05 if rif else .1, ol=5, rough=.7, wear=0, g=((0, y-r), (0, y+r))); cv.save(); cv.clipPath(sp(b), True)
    if rif:
        for i in range(13): c = np.array([(x0-250+i*104+210*k/12, y+r*math.sin(-math.pi/2+math.pi*k/12)) for k in range(13)]); ink(cv, c, 27, '#14171a', v=0); ink(cv, c+[4, 0], 11, '#8d979c', v=0); ink(cv, c+[8, 0], 3, '#e8eeee', .9, v=0)
    else: cv.drawRect(skia.Rect.MakeLTRB(x0, y-r*.62, x1, y-r*.36), pt('#ffffff', .75)); cv.drawRect(skia.Rect.MakeLTRB(x0, y+r*.55, x1, y+r), pt('#59656e', .45))
    cv.drawPaint(skia.Paint(Shader=lg((0, y-r), (0, y+r), [('#000000', .45), ('#000000', 0), ('#000000', .35)], [0, .3, 1]))); return cv
def s_quest(cv, v, t):
    u = v-72.7; cv.save(); cam(cv, 40+u*1.5, 260, 1.15, (150, 110, 0)); scene(cv, 40+u*1.5, 1.8); cast(cv); tank34(cv, OFF(v)); cv.restore(); cv.drawPaint(pt('#0a0e14', .42)); k = back((v-73.9)/.45, 1.1); q = 1-seg(v, 78.0, 78.35)
    if v > 73.85:
        cv.save(); cv.translate(700*(1-k), -26*(1-q)); bore(cv, 620, 74, 62, True, t, ST_); X = 1010-((t*430) % 1250)+100; cv.save(); cv.translate(X, 620); g = cat([(-104, 0), (-62, -40), (-6, -66), (84, -68), (84, 68), (-6, 66), (-62, 40)], n=6); plate(cv, g, CU, .15, ol=4.5, rough=.5, wear=0, g=((0, -70), (0, 70))); cv.save(); cv.clipPath(sp(g), True); [ink(cv, cat([(-140+(i*44+t*300) % 264, -80), (-120+(i*44+t*300) % 264, 0), (-140+(i*44+t*300) % 264, 80)], False), 7, CU['s'], v=0) for i in range(6)]; cv.drawRect(skia.Rect.MakeLTRB(-60, -46, 84, -32), pt(CU['h'], .75)); cv.restore(); cv.restore(); bore_e(cv, 620, 74); cv.restore()
    k = back((v-76.55)/.45, 1.1)
    if v > 76.5:
        cv.save(); cv.translate(900*(1-k), 0); bore(cv, 1010, 112, 78, False, t, OL); X = 1100-((t*640) % 1700)+260; cv.save(); cv.clipRect(skia.Rect.MakeLTRB(150, 890, 1300, 1130)); cv.save(); cv.translate(X, 1010); cv.scale(-1, 1); cam2(cv, 4, 118, 8.4, 0, 0, 0)
        with R.at(Mt(0, 95, 0)): dart(cv, .5)
        cv.restore(); cv.restore(); cv.restore()
    if v > 78.05: e = back((v-78.05)/.3, 2.2)*(1-seg(v, 78.68, 78.82)); cv.save(); cv.translate(790, 800); cv.scale(max(e, .01), max(e, .01)); cv.rotate(6*math.sin(t*5)); text(cv, '?', 0, 150, 440, '#ffb23e', 900, out=INK, ow=46); cv.restore()
    if v > 78.75: e = back((v-78.75)/.35, 2); cv.save(); cv.translate(600, 815); cv.scale(e, e); cv.rotate(-4+1.5*math.sin(t*4)); g = cat([(-330, -110), (0, -138), (330, -110), (352, 0), (325, 108), (40, 130), (-110, 126), (-190, 214), (-196, 122), (-330, 104), (-352, 0)], n=6); cv.drawPath(sp(g+[8, 14]), pt('#05080e', .5)); plate(cv, g, dict(d='#b59a62', s='#d8c290', b='#f4e7c4', l='#fff8e2', h='#ffffff'), .2, ol=8, rough=.5, wear=0); L = 'НАВИС!'; n = int(cl((v-78.9)/.5)*len(L)); text(cv, L[:n]+('|' if int(t*4) % 2 else ''), 0, 46, 138, '#c22f1c', 900); cv.restore()
def bore_e(cv, y, r): pass
S = [(-9, tankscene), (61.02, s_shell), (62.55, s_fire), (63.6, s_sabot), (65.5, s_dart), (69.42, s_speed), (72.7, s_quest)]
def frame(cv, t):
    v = t-LEAD; i = max(k for k, s in enumerate(S) if v >= s[0]); lt = v-S[i][0]; cv.save()
    if i and lt < .3: z = 1+.08*(1-eout(lt/.3)); cv.translate(540, 830); cv.scale(z, z); cv.translate(-540, -830)
    t72.LW = 1.; S[i][1](cv, v, t); cv.restore(); t72.LW = 1.
    if i and lt < .09 and i != 2: cv.drawColor(col('#fff4dc', .32*(1-lt/.09)))
    karaoke(cv, t, T); ilmafzo(cv); f = smooth((t-(END-.3))/.3)
    if f > 0: cv.drawColor(col('#000000', f))
if __name__ == '__main__': run(frame, N, HERE, T)
