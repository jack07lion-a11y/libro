"""Muhit: uy (kun, tun, sovuq), qafas, hovli, cho'l, tuya, Hindiston, osmon. Hammasi 3D nuqtadan proyeksiya qilingan yassi siyoh shakl."""
from asos import *
from qush import Parrot, lone, pat
from savdo import Merchant, GLD, GLDD, bnd
import qum
WOOD, WOODD, BRASS, BRASSD, TEAL, TEALD, CREAM, BRICK = hx('8a5230'), hx('54301f'), hx('e3b04e'), hx('9a6426'), hx('23808a'), hx('155560'), hx('f2e6c6'), hx('a8433a')
W_ = {}                                      # sahna yorug'lik palitrasi
def lum(c): return tuple(min(255, x*m) for x, m in zip(c, W_.get('amb', (1, 1, 1))))
def rng(*s): return np.random.default_rng(abs(hash(s)) % (2**31) if not all(isinstance(q, int) for q in s) else list(map(abs, s)))
def lathe(cv, c, prof, col, w=1., deco=None, k=None):
    k = k or float(G.cam.k(c)[0]); R = [P2(ring(c+UP*h, V(max(r, .1), 0, 0), V(0, 0, max(r, .1)))) for r, h in prof]; p = U(*[hull(np.r_[a, b]) for a, b in zip(R, R[1:])]); fill(cv, p, lum(col), k, w, deco=deco, am=1.6); return p
def hoop(c, r, h, n=40): a = np.linspace(-math.pi, math.pi, n+1); return np.c_[c[0]+np.sin(a)*r, np.full(n+1, c[1]+h), c[2]+np.cos(a)*r]
def band(cv, c, r, h, w, col, front=True):
    P = [q for q in hoop(c, r, h) if (np.dot(q-c-UP*h, G.cam.b) > -r*.05) == front]; P.sort(key=lambda q: P2(q)[0][0]); bnd(cv, P, w, lum(col)) if len(P) > 3 else None
def cshadow(cv, x, z, rx, rz, a=.42, dx=14, y=.4):
    p = face(ring(V(x+dx, y, z), V(rx, 0, 0), V(0, 0, rz)))
    if p is not None: b = max(1., 4*float(G.cam.k(V(x, 0, z))[0])); cv.drawPath(p, paint(W_.get('shc', (70, 36, 70)), a, blur=min(40, b), mode=MUL))
def star(cv, c, ux, uy, r, col, a=1., n=8):
    t = np.arange(n*2)*math.pi/n; q = np.where(np.arange(n*2) % 2, .62, 1.)*r; flat(cv, c+np.outer(np.cos(t)*q, ux)+np.outer(np.sin(t)*q, uy), lum(col), a)
def arch(cx, y0, w, h, z, n=16):
    """uchli sharqona ravoq: ikki markazli yoy"""
    R = w*.86; top = math.sqrt(R*R-(R-w/2)**2); t = np.linspace(0, math.acos((R-w/2)/R), n); L = [(cx-w/2, y0)]+[(cx-w/2+R-R*math.cos(u), y0+h*.62+h*.38*R*math.sin(u)/top) for u in t]; r = [(2*cx-x, y) for x, y in L[::-1]][1:]; return np.array([(x, y, z) for x, y in L+r], float)
def pl(cv, P, w, col, a=1.): seg(cv, P, w, col, a, st=True)
def dabs(cv, path, col, n, seed, s=60, a=.10):
    """guash mo'yqalam izlari"""
    b = path.getBounds(); b.intersect(skia.Rect(0, 0, 1920, 1080)); r = np.random.default_rng(seed); cv.save(); cv.clipPath(path, skia.ClipOp.kIntersect, True)
    for i in range(n):
        x, y = r.uniform(b.left(), b.right()), r.uniform(b.top(), b.bottom()); l = r.uniform(.4, 1.6)*s; t = r.normal()*.25; c = lt(col, .35) if i % 2 else dk(col, .6); cv.drawPath(limb([(x-l, y-l*t), (x, y+r.normal()*4), (x+l, y+l*t)], [1, s*.10*r.uniform(.5, 1.4), 1], 5), paint(c, a*r.uniform(.4, 1.2), blur=1.2))
    cv.restore()
# ============================ UY ============================
WX, WY, WW, WH0, BZ = -135, 75, 172, 232, -220
PH = dict(warm=dict(wall=hx('dba36c'), floor=hx('9c623a'), sky=('6cb8d6', 'cfe9dc', 'fdebbd'), amb=(1, 1, 1), shc=(98, 52, 88), beam=(255, 214, 138), ba=.50, tint=(1.03, 1, .95)),
          night=dict(wall=hx('7e6078'), floor=hx('5a3d4c'), sky=('10183c', '24356a', '4a5c90'), amb=(.72, .62, .78), shc=(36, 26, 84), beam=(150, 180, 255), ba=.22, tint=(1.0, .95, 1.02)),
          cold=dict(wall=hx('8e98a4'), floor=hx('626a78'), sky=('8fa0b0', 'b8c4cb', 'dbe0de'), amb=(.74, .80, .90), shc=(52, 56, 98), beam=(214, 228, 244), ba=.30, tint=(.93, .98, 1.06)))
def house(cv, mood='warm', open_=False, birds=0, pal=None):
    p = PH[mood]; c = G.cam; W_.clear(); W_.update(p); G.shc, G.rimc = p['shc'], p['beam']; G.sun = nz(V(-.55, .55, .10)); G.shade = .40; G.rim = .30
    wall, fl = p['wall'], p['floor']; cv.clear(C(dk(wall, .55))); K = float(c.k(V(0, 120, BZ))[0]) if c.v(V(0, 120, BZ))[0, 2] < 0 else 2.
    H = 400
    # yon va old devorlar
    for x, s in ((-430, 1), (440, -1)):
        q = [V(x, 0, BZ), V(x, H, BZ), V(x, H, 520), V(x, 0, 520)]
        if (c.pos[0]-x)*s > 0:
            pt_ = flat(cv, q, dk(wall, .80 if s > 0 else .72))
            if pt_ is not None: dabs(cv, pt_, dk(wall, .8), 60, 3, 80); 
            flat(cv, [V(x+s, 0, BZ), V(x+s, 60, BZ), V(x+s, 60, 520), V(x+s, 0, 520)], dk(lum(TEALD), .9)); 
            for i in range(18): star(cv, V(x+s*1.5, 31, BZ+20+i*40), V(0, 0, 1), UP, 15, CREAM, .75)
            for z in (-90, 90, 270): P = arch(0, 90, 90, 160, 0); P = np.c_[np.full(len(P), x+s), P[:, 1], P[:, 0]+z]; flat(cv, P, dk(wall, .55)); pl(cv, P, 5, lum(dk(WOOD, .8)))
    if c.b[2] < .3:      # kamera orqadan qaraydi: eshikli old devor
        z = 500; f = flat(cv, [V(-430, 0, z), V(-430, H, z), V(440, H, z), V(440, 0, z)], dk(wall, .82)); dabs(cv, f, wall, 70, 9, 90) if f is not None else 0
        flat(cv, [V(-430, 0, z-1), V(-430, 60, z-1), V(440, 60, z-1), V(440, 0, z-1)], dk(lum(TEALD), .95)); [star(cv, V(x, 31, z-2), V(1, 0, 0), UP, 15, CREAM, .75) for x in range(-420, 440, 40)]
        A = arch(-130, 0, 190, 300, z-2); flat(cv, A, (255, 236, 186)); a2 = P2(A) if (-c.v(A)[:, 2]).min() > 5 else None
        if a2 is not None:
            cv.save(); cv.clipPath(poly(a2), skia.ClipOp.kIntersect, True); y0, y1 = a2[:, 1].min(), a2[:, 1].max(); cv.drawPaint(shp(grad((0, y0), (0, y1), [hx('8fd0dc'), hx('fff0c4'), hx('e6b87a')]))); q = P2(np.array([V(-300, 60, z+900), V(100, 60, z+900)])); 
            for i in range(7): cv.drawPath(circ((a2[:, 0].min()+i*60, y1-90-20*(i % 3)), 60, 46), paint(hx('7fae6a'), .8, blur=5))
            cv.restore()
        seg(cv, A, 14, lum(WOODD), st=True); seg(cv, A, 9, lum(TEAL), st=True); 
        for s in (-1, 1): D_ = np.array([V(-130+s*95, 4, z-3), V(-130+s*95, 190, z-3), V(-130+s*150, 190, z-70), V(-130+s*150, 4, z-70)]); g = face(D_); fill(cv, g, lum(WOOD), K, 1.) if g is not None else 0
    # orqa devor
    if c.pos[2] > BZ+2 and c.b[2] > -.6:
        q = face([V(-430, 0, BZ), V(-430, H, BZ), V(440, H, BZ), V(440, 0, BZ)])
        if q is not None:
            wl = c.p(V(WX, 190, BZ))[0]; cv.drawPath(q, paint(wall)); dabs(cv, q, wall, 130, 5, 46*K**.6, .14); cv.save(); cv.clipPath(q, skia.ClipOp.kIntersect, True); cv.drawRect(skia.Rect(0, 0, 1920, 1080), shp(rad(wl, 330*K, p['beam'], .55), 1, skia.BlendMode.kSoftLight)); cv.drawRect(skia.Rect(0, 0, 1920, 1080), shp(grad(P2(V(0, H, BZ))[0], P2(V(0, 230, BZ))[0], [(*p['shc'], .6), (*p['shc'], 0)]), 1, MUL)); cv.restore()
            r = np.random.default_rng(8)
            for i in range(9):      # suvoq yoriqlari
                x, y = r.uniform(-400, 420), r.uniform(90, 320); P = [V(x, y, BZ+.5)]
                for j in range(5): P.append(P[-1]+V(r.normal()*7, -r.uniform(3, 10), 0))
                seg(cv, np.array(P), .5, dk(wall, .6), .55)
        def strip(y0, y1, col, a=1.): flat(cv, [V(-430, y0, BZ+.6), V(-430, y1, BZ+.6), V(440, y1, BZ+.6), V(440, y0, BZ+.6)], lum(col), a)
        strip(330, 372, TEALD); strip(326, 331, BRASS); strip(371, 376, BRASS)
        for x in range(-420, 440, 42): star(cv, V(x, 351, BZ+1), V(1, 0, 0), UP, 15, BRASS, .95); star(cv, V(x, 351, BZ+1.1), V(1, 0, 0), UP, 8, BRICK); star(cv, V(x+21, 351, BZ+1), V(1, 0, 0), UP, 6, CREAM, .9, 4)
        strip(0, 62, TEAL); strip(60, 66, BRASS); strip(0, 6, WOODD)
        for x in range(-430, 440, 32):
            seg(cv, [V(x, 6, BZ+1), V(x, 60, BZ+1)], .8, lum(TEALD), .9); star(cv, V(x+16, 33, BZ+1), V(1, 0, 0), UP, 13, CREAM); star(cv, V(x+16, 33, BZ+1.1), V(1, 0, 0), UP, 7.5, TEALD); star(cv, V(x+16, 33, BZ+1.2), V(1, 0, 0), UP, 3.5, BRASS)
        for cx in (70, 235):    # tokchalar
            A = arch(cx, 88, 112, 190, BZ+1); g = flat(cv, A, dk(lum(wall) if 0 else wall, .62))
            if g is not None: cv.save(); cv.clipPath(g, skia.ClipOp.kIntersect, True); flat(cv, A+V(12, -10, 0), dk(wall, .78)); cv.restore()
            seg(cv, A, 7, lum(WOODD), st=True); seg(cv, A, 4.4, lum(BRASS), st=True); 
            for y in (108, 178):
                b = face([V(cx-54, y, BZ+2), V(cx+54, y, BZ+2), V(cx+54, y+6, BZ+2), V(cx-54, y+6, BZ+2)]); fill(cv, b, lum(WOOD), K, .8) if b is not None else 0
            for i, (dx, col, pr) in enumerate(((-32, TEAL, [(8, 0), (13, 10), (12, 20), (5, 28), (6, 34)]), (2, BRICK, [(6, 0), (11, 7), (8, 18), (4, 26), (7, 31)]), (32, hx('d8a13c'), [(9, 0), (14, 8), (12, 16), (9, 20)]))): lathe(cv, V(cx+dx, 114, BZ+10), pr, col, .8, deco=lambda v, cx=cx, dx=dx: band(v, V(cx+dx, 114, BZ+10), 12, 11, 1.6, CREAM), k=K)
            for i in range(9): b = face([V(cx-44+i*8.5, 184, BZ+4), V(cx-44+i*8.5+7, 184, BZ+4), V(cx-44+i*8.5+7+(i == 6)*3, 184+24+(i*7 % 9), BZ+4), V(cx-44+i*8.5+(i == 6)*3, 184+24+(i*7 % 9), BZ+4)]); fill(cv, b, lum([BRICK, TEAL, hx('6b7a3a'), hx('d8a13c')][i*5 % 4]), K, .65) if b is not None else 0
        # deraza
        A = arch(WX, WY, WW, WH0, BZ+1); a2 = P2(A); g = poly(a2); cv.save(); cv.clipPath(g, skia.ClipOp.kIntersect, True); y0, y1 = a2[:, 1].min(), a2[:, 1].max(); cv.drawPaint(shp(grad((0, y0), (0, y1), [hx(q) for q in p['sky']])))
        far = lambda x, y, d=2200: P2(V(x, y, BZ-d))[0]; kf = float(c.k(V(0, 0, BZ-2200))[0]); base = far(0, 60)[1]; cc = mix(hx(p['sky'][2]), wall, .35 if mood != 'night' else .2)
        for i in range(-16, 14):    # uzoq shahar: gumbaz va terak
            x = i*150+60*math.sin(i*5.); q = far(x, 60); h = (55+75*abs(math.sin(i*2.3)))*kf; w = 66*kf; col = mix(cc, hx('6d8a86') if i % 2 else hx('b98a62'), .45)
            cv.drawPath(U(poly([(q[0]-w, y1+400), (q[0]-w, base-h), (q[0]+w, base-h), (q[0]+w, y1+400)]), *([circ((q[0], base-h), w*.8, w*1.0)] if i % 3 == 0 else [])), paint(col))
            [cv.drawPath(circ((q[0]+a*w, base-h*b), w*.12, w*.2), paint(dk(col, .72), .7)) for a in (-.5, 0, .5) for b in (.35, .7) if h > w*1.2]
            if i % 3 == 1: cv.drawPath(circ((q[0]+w, base-h*.9), w*.32, h*1.0), paint(mix(cc, hx('4d7a4a'), .6)))
        gb = far(0, 0, 900)[1]; kg = float(c.k(V(0, 0, BZ-900))[0]); gc = mix(cc, hx('4f8a46'), .62)      # deraza osti: bog'
        for q_, sh in ((0, 1.), (1, .82)):
            cv.drawRect(skia.Rect(0, float(gb+(q_*26-8)*kg), 1920, 2400), paint(dk(gc, sh)))
            for i in range(-14, 13): q = far(i*62+q_*30, 0, 900); cv.drawPath(circ((q[0], gb+(q_*30-6)*kg), 44*kg, (34+14*math.sin(i*2.1))*kg), paint(dk(gc, sh))); cv.drawPath(circ((q[0]-10*kg, gb+(q_*30-18)*kg), 24*kg, 15*kg), paint(lt(dk(gc, sh), .22), .7))
        if mood == 'night':
            for i in range(40): r = np.random.default_rng(i); cv.drawPath(circ((r.uniform(a2[:, 0].min(), a2[:, 0].max()), r.uniform(y0, y1)), r.uniform(.6, 2.2)), paint((255, 250, 220), .9))
        else: glow(cv, far(-900, 1300), 420*max(kf*3, .5), (255, 246, 205), .8)
        for i in range(birds):
            Parrot((WX-60+i*42, 185+26*(i % 2)+i*8, BZ-110-i*30), 70, .42, wing=1).draw(cv)
        cv.restore()
        if not open_:
            for i in range(-7, 9):
                for s in (-1, 1):
                    x0 = WX+i*27; P = [V(x0-s*120, WY, BZ+2), V(x0+s*120, WY+240, BZ+2)]; cv.save(); cv.clipPath(g, skia.ClipOp.kIntersect, True); seg(cv, P, 3.6, lum(dk(WOODD, .75))); seg(cv, P, 2.0, lum(WOOD)); cv.restore()
        else:
            for s in (-1, 1):   # ochilgan tavaqalar
                h_ = V(WX+s*WW/2, 0, BZ+4); e = h_+V(s*22, 0, 72); b = face([h_+UP*WY, h_+UP*(WY+150), e+UP*(WY+150), e+UP*WY])
                if b is None: continue
                cv.drawPath(b, paint(lum(WOODD), .25)); cv.save(); cv.clipPath(b, skia.ClipOp.kIntersect, True)
                for i in range(-6, 8):
                    for q in (-1, 1): m = h_+(e-h_)*(i/4)+UP*WY; seg(cv, [m, m+(e-h_)*q*1.4+UP*150], 2.6, lum(WOOD))
                cv.restore(); [seg(cv, [q0, q1], 5, lum(WOODD)) for q0, q1 in ((h_+UP*WY, h_+UP*(WY+150)), (h_+UP*(WY+150), e+UP*(WY+150)), (e+UP*(WY+150), e+UP*WY), (e+UP*WY, h_+UP*WY))]
        seg(cv, A, 17, INK, st=True); seg(cv, A, 15, lum(TEAL), st=True); seg(cv, A, 6, lum(BRASS), st=True); seg(cv, A, 1.4, lum(BRASSD), st=True)
        sl = [V(WX-100, WY, BZ), V(WX+100, WY, BZ), V(WX+100, WY, BZ+36), V(WX-100, WY, BZ+36)]
        for b, col in ((face(sl), WOOD), (face([q-UP*o for q, o in ((sl[3], 0), (sl[2], 0), (sl[2], 8), (sl[3], 8))]), dk(WOOD, .75))): fill(cv, b, lum(col), K, .9) if b is not None else 0
    # shift
    if c.b[1] < .75:
        q = flat(cv, [V(-430, H, BZ), V(440, H, BZ), V(440, H, 520), V(-430, H, 520)], dk(lum(WOODD), .75))
        for x in range(-400, 440, 70):
            b = face([V(x-9, H-14, BZ), V(x+9, H-14, BZ), V(x+9, H-14, 520), V(x-9, H-14, 520)]); fill(cv, b, lum(dk(WOOD, .8)), K, .8) if b is not None else 0
    # pol
    q = face([V(-430, 0, BZ), V(440, 0, BZ), V(440, 0, 520), V(-430, 0, 520)])
    if q is not None and c.pos[1] > 0:
        cv.drawPath(q, paint(fl)); dabs(cv, q, fl, 70, 21, 110, .16)
        for i, x in enumerate(range(-430, 441, 29)):
            [flat(cv, [V(x+o-w/2, .1, BZ), V(x+o+w/2, .1, BZ), V(x+o+w/2, .1, 519), V(x+o-w/2, .1, 519)], cc, a) for o, w, cc, a in ((0, .9, dk(fl, .45), .85), (1.2, .6, lt(fl, .3), .4))]
            for z in range(BZ+((i*97) % 180), 520, 180): seg(cv, [V(x, .1, z), V(x+29, .1, z)], .8, dk(fl, .45), .8)
        rug(cv, 0, 20, 172, 118); 
        # deraza nuri polda
        d = V(.78, -1., .92); A = arch(WX, WY, WW, WH0, BZ); L_ = np.array([a+d*(a[1]/-d[1]) for a in A]); f = face(L_+V(0, .5, 0))
        if f is not None:
            cv.save(); cv.clipPath(f, skia.ClipOp.kIntersect, True); cv.drawPaint(paint(p['beam'], p['ba']*.95, mode=skia.BlendMode.kSoftLight)); cv.drawPaint(paint(p['beam'], p['ba']*.42, mode=SCR))
            if not open_:
                for i in range(-7, 9):
                    for s in (-1, 1): a, b = V(WX+i*27-s*120, WY, BZ), V(WX+i*27+s*120, WY+240, BZ); seg(cv, [a+d*(a[1]/-d[1]), b+d*(b[1]/-d[1])], 4, dk(fl, .55), .55)
            cv.restore()
def rug(cv, cx, cz, a, b):
    for i, (o, col) in enumerate(((0, INK), (1.2, hx('7e2230')), (9, BRASS), (12, hx('1c5560')), (30, BRASS), (33, hx('a02c38')))): flat(cv, [V(cx-a+o, .2+i*.01, cz-b+o), V(cx+a-o, .2+i*.01, cz-b+o), V(cx+a-o, .2+i*.01, cz+b-o), V(cx-a+o, .2+i*.01, cz+b-o)], lum(col))
    X, Z = V(1, 0, 0), V(0, 0, 1)
    for i in range(17):
        x = cx-a+21+i*(2*a-42)/16
        for s in (-1, 1): star(cv, V(x, .35, cz+s*(b-21)), X, Z, 8, CREAM if i % 2 else hx('d8683c')); star(cv, V(x, .36, cz+s*(b-21)), X, Z, 3.5, hx('7e2230'))
    for i in range(1, 11):
        z = cz-b+21+i*(2*b-42)/11
        for s in (-1, 1): star(cv, V(cx+s*(a-21), .35, z), X, Z, 8, CREAM if i % 2 else hx('d8683c')); star(cv, V(cx+s*(a-21), .36, z), X, Z, 3.5, hx('7e2230'))
    for r, col in ((62, BRASS), (58, hx('1c5560')), (46, CREAM), (42, hx('a02c38')), (28, BRASS), (24, hx('1c5560')), (12, CREAM)): star(cv, V(cx, .4, cz), X*1.35, Z, r, col, 1, 12)
    for s in (-1, 1):
        for t in (-1, 1):
            for r, col in ((30, BRASS), (26, hx('1c5560')), (15, CREAM), (8, BRICK)): star(cv, V(cx+s*(a-48), .4, cz+t*(b-46)), X, Z, r, col, 1, 8)
        for j in range(5): star(cv, V(cx+s*(88+j*5), .4, cz+(j-2)*17), X, Z, 5, BRASS, .9, 4)
        for z in np.arange(cz-b+2, cz+b, 5): seg(cv, [V(cx+s*a, .3, z), V(cx+s*(a+9), .3, z+1)], 1.1, lum(CREAM), .9)
def beams(cv, mood, open_=False):
    """deraza nuri havoda"""
    p = PH[mood]; c = G.cam
    if c.b[2] < .2 or -c.v(V(WX, 180, BZ))[0, 2] < 10: return
    d = V(.78, -1., .92); k = float(c.k(V(WX, 180, BZ))[0])
    for i, (x0, x1) in enumerate(((-80, -48), (-34, -8), (8, 30), (46, 80))):
        a, b = V(WX+x0, 285-abs(x0+x1)*.45, BZ), V(WX+x1, 285-abs(x0+x1)*.45, BZ); e, f = V(WX+x0, WY, BZ), V(WX+x1, WY, BZ); T = 200; q = face([a, b, b+d*285*.8, f+d*WY*.9, e+d*WY*.9]); 
        if q is None or (-c.v(np.array([a, b, b+d*228, e+d*WY*.9]))[:, 2]).min() < 40: continue
        s = c.p(V(WX, 200, BZ))[0]; t = c.p(V(WX, 200, BZ)+d*190)[0] if -c.v(V(WX, 200, BZ)+d*190)[0, 2] > 20 else s+[600, 600]; P = skia.Paint(AntiAlias=True, Shader=grad(s, t, [(*p['beam'], p['ba']*.62), (*p['beam'], 0)]), BlendMode=SCR, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(2, min(60, 7*k)))); cv.drawPath(q, P)
    r = np.random.default_rng(12)
    for i in range(60): q = V(WX, 170, BZ)+d*r.uniform(10, 170)+r.normal(size=3)*30; z = -c.v(q)[0, 2]; (cv.drawPath(circ(P2(q)[0], max(.8, .35*c.f/z)), paint((255, 244, 208), r.uniform(.2, .75))) if z > 20 else 0)
def lamp(cv, at, on=1.):
    k = float(G.cam.k(at)[0]); seg(cv, [at+UP*26, V(at[0], 398, at[2])], .9, lum(BRASSD)); lathe(cv, at, [(1, -4), (8, 0), (11, 8), (9, 17), (5, 22), (2, 27)], BRASS, .8, deco=lambda v: v.drawPath(circ(P2(at+UP*9)[0], 6.5*k, 7*k), paint((255, 236, 160))))
    if on: glow(cv, P2(at+UP*9)[0], 120*k, (255, 180, 84), .55*on)
def stand(cv, x, z, h=80):
    k = float(G.cam.k(V(x, h, z))[0]); lathe(cv, V(x, 0, z), [(24, 0), (22, 3), (9, 10), (6, 20), (11, 32), (6, 46), (9, 60), (13, h-7)], WOOD, 1., deco=lambda v: [band(v, V(x, 0, z), r, y, 1.6, BRASS) for r, y in ((7, 20), (11.4, 32), (7, 46))])
    lathe(cv, V(x, 0, z), [(41, h-6), (44, h-3), (42, h)], WOOD, 1., deco=lambda v: band(v, V(x, 0, z), 43, h-3, 1.5, BRASS)); t = hull(P2(ring(V(x, h, z), V(42, 0, 0), V(0, 0, 42)))); fill(cv, t, lum(lt(WOOD, .18)), k, .8) if G.cam.pos[1] > h else 0
class Cage:
    R, HG = 34, 72
    def __init__(s, at, door=0.): s.at, s.door = V(*at), door; s.k = float(G.cam.k(s.at+UP*35)[0]); N = 28; R, h = s.R, s.HG; s.bars = []
        # eshik kameraga (0,0,1) qaraydi
    def bar(s, a):
        R, h = s.R, s.HG; d = V(math.sin(a), 0, math.cos(a)); return [s.at+d*R*q+UP*y for q, y in ((1, 0), (1, h*.33), (1, h*.66), (.84, h*.86), (.46, h*.985), (.05, h*1.03))]
    def wire(s, cv, P, w=.62):
        k = s.k; a = max(1.2, w*k); q = cr(P2(np.array(P))); p = poly(q, False); cv.drawPath(p, paint(mix(INK, BRASSD, .15), w=a+max(1.6, .9*k**.5))); cv.drawPath(p, paint(lum(BRASS), w=a)); cv.drawPath(poly(q+[-a*.22, -a*.1], False), paint(lum(hx('fff0b4')), .85, w=max(.7, a*.32)))
    def hoop(s, cv, r, h, w, front):
        c = s.at+UP*h; P = [q for q in hoop(s.at, r, h, 48) if (np.dot(q-c, G.cam.b*[1, 0, 1]) >= -.4) == front]; 
        if len(P) < 4: return
        rt = nz(np.cross(UP, nz(G.cam.b*[1, 0, 1]+V(1e-6, 0, 0)))); P.sort(key=lambda q: np.dot(q, rt)); s.wire(cv, P[::3]+[P[-1]], w)
    def part(s, cv, front):
        N = 28; dr = 2*math.pi*2/N; vb = nz((G.cam.pos-s.at)*[1, 0, 1])
        if not front:
            lathe(cv, s.at, [(33, -8), (37, -5), (36, 0)], BRASS, .95, deco=lambda v: [star(v, s.at+V(math.sin(a)*37, -4, math.cos(a)*37), V(math.cos(a), 0, -math.sin(a)), UP, 2.2, BRICK) for a in np.arange(0, 6.28, .2) if np.dot(V(math.sin(a), 0, math.cos(a)), vb) > .1]); t = hull(P2(ring(s.at, V(35, 0, 0), V(0, 0, 35)))); (fill(cv, t, lum(hx('b98238')), s.k, .8), [star(cv, s.at+V(0, .1, 0), V(1, 0, 0), V(0, 0, 1), r, c_, .8, 10) for r, c_ in ((24, BRASSD), (18, BRASS), (9, BRICK))]) if G.cam.pos[1] > s.at[1] else 0
        for i in range(N):
            a = 2*math.pi*i/N+.001
            if i in (N-1, 0, 1) : 
                if front == (np.dot(V(math.sin(a), 0, math.cos(a)), vb) > 0): s.wire(cv, s.bar(a)[2:] if 1 else 0)
                continue
            if (np.dot(V(math.sin(a), 0, math.cos(a)), vb) > 0) == front: s.wire(cv, s.bar(a))
        for h, w, r in ((3, 1.1, 34.4), (24, .8, 34.4), (s.HG*.66, 1.4, 34.4), (s.HG*.86, .9, 29)): s.hoop(cv, r, h, w, front)
        if (np.dot(V(0, 0, 1), vb) > 0) == front:
            dr = 2*math.pi*2/N; h0 = s.at+V(-math.sin(dr)*34.6, 0, math.cos(dr)*34.6); ang = -s.door*118; X = rot(V(1, 0, 0), UP, ang); w = 2*math.sin(dr)*34.6
            for i in range(4): e = h0+X*w*i/3; s.wire(cv, [e+UP*3, e+UP*24, e+UP*46], .7)
            for y in (3.5, 24, 46): s.wire(cv, [h0+UP*y, h0+X*w*.5+UP*y, h0+X*w+UP*y], .95)
            l = h0+X*(w-1)+UP*24; fill(cv, tube([l+UP*3, l-UP*3], [2.3, 2.9]), lum(BRASS), s.k, .8); cv.drawPath(circ(P2(l-UP*1)[0], .8*s.k), paint(INK))
        if front:
            t = s.at+UP*s.HG*1.03; lathe(cv, t, [(5, -1), (6, 2), (3, 5), (4, 8), (1, 12)], BRASS, .85, k=s.k); a = np.linspace(0, 6.28, 14); rt = G.cam.r; s.wire(cv, [t+UP*16+rt*math.cos(q)*4.4+UP*math.sin(q)*4.4 for q in a], .9)
    def inside(s, cv):
        z = s.at+UP*17; ax = V(1, 0, 0); fill(cv, tube([z-ax*32, z+ax*32], [1.8, 1.8]), lum(WOOD), s.k, .85, deco=lambda v: [ln(v, [z+ax*x-UP*.6, z+ax*(x+9)-UP*.4], .5, a=.5) for x in range(-30, 25, 11)])
        for x in (-20, 20):
            b = s.at+V(x, .5, -14); lathe(cv, b, [(4, 0), (6.5, 3), (6.5, 6)], TEAL, .8, k=s.k)
            if G.cam.pos[1] > b[1]+6: e = b+UP*6; fill(cv, hull(P2(ring(e, V(6, 0, 0), V(0, 0, 6)))), lum(dk(TEAL, .5)), s.k, .7, rim=0); fill(cv, hull(P2(ring(e-UP*1.5, V(4.6, 0, 0), V(0, 0, 4.6)))), lum(hx('e2b25a')), s.k, .5)
# ============================ TUYA ============================
def camel(cv, at, rz=0, sc=1., load=True, ph=0., seed=0):
    """oldi rz=0 da chapga (-X)"""
    a = math.radians(rz); F = V(-math.cos(a), 0, math.sin(a)); L = V(-F[2], 0, F[0])*-1; o = np.array(at, float); T = lambda f, l, u: o+(F*f+L*l+UP*u)*sc; k = float(G.cam.k(T(0, 0, 120))[0])*sc; lw = LW[0]; LW[0] = min(4.5, max(1., 1.15*k**.5)); c = lum((hx('c08a52'), hx('b57c48'), hx('cb9a62'))[seed % 3]); cd = dk(c, .62); it = []; dp = lambda *q: G.cam.d(T(*q)); W = lambda *w: np.array(w)*sc
    for i, (f, l, p) in enumerate(((44, 17, 0), (44, -17, .5), (-46, 17, .25), (-46, -17, .75))):
        u = (ph+p) % 1; sw = 26*math.cos(2*math.pi*u); up = max(0, -math.sin(2*math.pi*u))*13; fr = f > 0; kn = (f+sw*.45+(6 if fr else -5), l, 60+up*.7); ft = (f+sw, l, 6+up)
        def leg(kn=kn, ft=ft, f=f, l=l, near=l):
            q = c if dp(0, l, 90) < dp(0, 0, 90) else dk(c, .80); fill(cv, tube([T(f, l*.8, 118), T(lerp(f, kn[0], .5), l, 90), T(*kn), T(lerp(kn[0], ft[0], .5)+(0 if f > 0 else -4), l, 34), T(ft[0], l, ft[2]+3)], W(19, 13, 8, 6, 6.4)), q, k, .95); fill(cv, U(tube([T(ft[0]-4, l, ft[2]-1), T(ft[0]+9, l, ft[2]-2)], W(6.5, 6))), dk(q, .7), k, .8); ln(cv, [T(kn[0]-6, l, kn[2]+3), T(kn[0], l, kn[2]-2), T(kn[0]+6, l, kn[2]+3)], .7, a=.6)
        it.append((dp(f, l*1.3, 60)+8, leg))
    def tail(): fill(cv, tube([T(-74, 0, 142), T(-86, 0, 112), T(-84, 0, 84)], W(5, 2.6, 2)), c, k, .8); fill(cv, tube([T(-84, 0, 88), T(-83, 0, 70)], W(3.4, 1)), cd, k, .8)
    it.append((dp(-85, 0, 110)+4, tail))
    def neck():
        def dn(v): [ln(v, [T(92+i*3, 0, 118+i*11), T(98+i*3, 0, 108+i*11)], .8, cd, .7) for i in range(6)]
        fill(cv, tube([T(56, 0, 142), T(84, 0, 122), T(104, 0, 142), T(112, 0, 180), T(114, 0, 206)], W(25, 19, 14, 11, 10)), c, k, 1., deco=dn)
        fill(cv, U(tube([T(108, 0, 212), T(124, 0, 214), T(142, 0, 206), T(150, 0, 201)], W(11, 10, 7.6, 6.4))), c, k, 1.)
        for g in (-1, 1): fill(cv, tube([T(105, g*7, 219), T(99, g*12, 229)], W(4, 1)), c, k, .8)
        g = 1 if dp(120, 8, 210) < dp(120, -8, 210) else -1; e = T(121, g*9, 217); q = P2(e)[0]; cv.drawPath(circ(q, 3.1*k, 2.7*k), paint((34, 20, 24))); cv.drawPath(circ(q+[-k*.9, -k*.9], .9*k), paint((255, 255, 255))); ln(cv, [T(116, g*9.5, 219), T(121, g*10, 221.5), T(127, g*9, 218)], 1.6); ln(cv, [T(156, g*2, 199), T(148, g*7, 198), T(139, g*7, 200)], .9); cv.drawPath(circ(P2(T(153, g*3.5, 205))[0], 1.4*k, .8*k), paint(INK))
        for P, w in (([T(129, g*9, 222), T(131, g*9.6, 210), T(128, g*8, 198)], 1.9), ([T(110, g*10, 205), T(131, g*9.6, 210)], 1.9)): ln(cv, P, w, lum(BRICK), taper=False)
        for i in range(4): fill(cv, tube([T(127-i*.5, g*(9-i*1.), 197-i*.5), T(127-i*.5, g*(9-i), 188)], W(1.6, 2.2)), lum((BRASS, BRICK, TEAL, BRASS)[i]), k, .6) if i % 2 == 0 else 0
    it.append((dp(100, 0, 170), neck))
    def body():
        def d2(v):
            r = np.random.default_rng(2); 
            for i in range(26): f, u = r.uniform(-60, 60), r.uniform(105, 150); [ln(v, [T(f, g*30, u), T(f-3, g*30, u-6)], .6, cd, .5) for g in (-1, 1)]
        fill(cv, U(tube([T(-66, 0, 138), T(-30, 0, 135), T(20, 0, 132), T(62, 0, 138)], W(26, 34, 35, 27)), tube([T(-26, 0, 160), T(-4, 0, 186), T(14, 0, 160)], W(26, 15, 25))), c, k, 1.1, deco=d2, am=2.4)
        if not load: return
        for g in sorted((-1, 1), key=lambda g: -dp(0, g*40, 130)):
            if dp(0, g*40, 130) > dp(0, 0, 130)+2 : continue
            col = lum((TEAL, hx('d8963c'), BRICK)[(seed+(g > 0)) % 3]); P = np.array([T(-46, g*24, 176), T(34, g*24, 176), T(42, g*37, 116), T(-54, g*37, 116)]); q = poly(P2(P))
            def dd(v, P=P, g=g):
                for u, cc, w in ((.88, BRASS, 5), (.72, CREAM, 1.5), (.18, BRASS, 3)): seg(v, [lerp(P[0], P[3], u), lerp(P[1], P[2], u)], w*sc, lum(cc))
                for j in range(5): m = lerp(lerp(P[0], P[1], .1+.2*j), lerp(P[3], P[2], .1+.2*j), .48); star(v, m, F, UP, 7.5*sc, CREAM); star(v, m+L*g*.1, F, UP, 4.5*sc, BRICK)
            fill(cv, q, col, k, 1., deco=dd, am=1.5)
            for j in range(12): m = lerp(P[3], P[2], (j+.5)/12); fill(cv, tube([m, m-UP*8*sc], W(1.2, 2.)), lum(BRASS), k, .5)
            b = [T(-24, g*42, 150), T(20, g*42, 150)]; fill(cv, tube([T(-32, g*43, 146), T(-6, g*46, 143), T(24, g*43, 146)], W(17, 21, 17)), lum(hx('d9c08c') if (seed+g) % 2 else hx('a86a44')), k, 1., am=2.)
            for x in (-20, 10): ln(cv, [T(x, g*44, 167), T(x+1, g*66, 145), T(x, g*44, 123)], 1.8, lum(WOODD), taper=False)
    it.append((dp(0, 0, 130), body)); 
    if load:
        def top(): fill(cv, tube([T(-22, 0, 192), T(16, 0, 192)], W(15, 15)), lum(BRICK if seed % 2 else TEAL), k, .95, deco=lambda v: [ln(v, [T(x, 14, 185), T(x, 6, 206), T(x, -14, 190)], 1.6, lum(BRASS), taper=False) for x in (-20, -4, 12)])
        it.append((dp(0, 0, 130)-1, top))
    for _, f in sorted(it, key=lambda q: -q[0]): f()
    LW[0] = lw
def camshadow(cv, at, rz, sc, a=.40):
    cshadow(cv, at[0], at[2], (95*abs(math.cos(math.radians(rz)))+34)*sc, 30*sc, a, 20)
# ============================ HINDISTON ============================
LF = [hx(q) for q in ('1f6b3c', '2f8a3e', '57a83c', '8cc84a', '174f38')]
def leafblob(cv, c, rx, ry, n, seed, tone=0., size=16, rz=None):
    """barg to'dasi: quyuq asos, ustida alohida barglar"""
    if -G.cam.v(c)[0, 2] < 40: return
    k = float(G.cam.k(c)[0]); q = P2(c)[0]
    if q[0]+rx*k*1.4 < 0 or q[0]-rx*k*1.4 > 1920 or q[1]-ry*k*1.4 > 1080 or q[1]+ry*k*1.4 < 0: return
    r = np.random.default_rng(seed); hz = W_.get('haze', (190, 226, 190)); f = lambda x: lum(mix(x, hz, tone)); a = np.linspace(0, 6.283, 26, endpoint=False); rr = 1+.13*np.sin(a*5+seed)+.10*np.sin(a*9+seed*2); p = blob(np.c_[q[0]+np.cos(a)*rx*k*rr*.92, q[1]+np.sin(a)*ry*k*rr*.92], 4); fill(cv, p, f(dk(LF[4], .9)), k, .9*(1-tone), am=3)
    P = r.uniform(-1, 1, (n*2, 2)); P = P[(P**2).sum(1) < 1.12][:n]; P = P[np.argsort(P[:, 1]+r.normal(size=len(P))*.5)][::-1]*-1
    for i, (x, y) in enumerate(P):
        lit = -y*.62-x*.35+r.normal()*.28; col = f(LF[2] if lit > .25 else LF[1] if lit > -.25 else LF[0]) if lit < .75 else f(LF[3]); b = q+np.array([x*rx*k, y*ry*k]); t = math.atan2(y+.25, x)+r.normal()*.7; L = size*k*r.uniform(.7, 1.3); d = np.array([math.cos(t), math.sin(t)]); n_ = np.array([-d[1], d[0]]); w = L*.23; pp = blob([b, b+d*L*.35+n_*w, b+d*L*.75+n_*w*.7, b+d*L, b+d*L*.7-n_*w*.8, b+d*L*.3-n_*w], 3)
        cv.drawPath(pp, paint(col)); (cv.drawPath(pp, paint(mix(INK, col, .25), .75*(1-tone), w=max(.8, LW[0]*.42))), cv.drawPath(poly([b, b+d*L*.85], False), paint(lt(col, .3), .55, w=max(.7, k*.35)))) if L > 7 else 0
def bark(cv, P, R, seed=1, tone=0., roots=0):
    hz = W_.get('haze', (190, 226, 190)); c = lum(mix(hx('8a6448'), hz, tone)); r = np.random.default_rng(seed); P = np.asarray(P, float); tr = abs(P[0][1]) < 1 and R[0] > 30; foot = P[0].copy()
    if tr and G.cam.b[1] > .7: return
    C_ = cr(P, False, 6); Rr = np.interp(np.linspace(0, 1, len(C_)), np.linspace(0, 1, len(R)), R); ok = -G.cam.v(C_)[:, 2] > 28
    if ok.sum() < 5: return
    if not ok.all():       # kamera ortidagi qismini kesamiz
        i = np.flatnonzero(ok); C_, Rr = C_[i], Rr[i]; j = np.linspace(0, len(C_)-1, 6).astype(int); P, R = C_[j], Rr[j]
    k = float(G.cam.k(P[len(P)//2])[0])
    def dc(v):
        for i in range(int(12+R[0]*.5)):
            o = r.uniform(-.9, .9); a = int(r.integers(0, max(1, len(C_)-6))); e = min(len(C_), a+int(r.integers(5, 14))); q = []
            for j in range(a, e, 2): d = nz(C_[min(j+1, len(C_)-1)]-C_[max(j-1, 0)]); s = nz(np.cross(d, G.cam.b)); q.append(C_[j]+s*Rr[j]*(o+.06*math.sin(j+i)))
            if len(q) > 1: ln(v, q, r.uniform(.5, 1.3), dk(c, .5) if i % 3 else lt(c, .3), .7)
        for i in range(int(R[0]/7)): j = int(r.integers(2, len(C_)-2)); d = nz(C_[j+1]-C_[j-1]); s = nz(np.cross(d, G.cam.b)); q = P2(C_[j]+s*Rr[j]*r.uniform(-.5, .5))[0]; v.drawPath(circ(q, Rr[j]*.16*k, Rr[j]*.26*k), paint(dk(c, .45), .8)); v.drawPath(circ(q, Rr[j]*.26*k, Rr[j]*.40*k), paint(dk(c, .5), .6, w=max(1, k*.5)))
    pt = tube(P, R, 7)
    if tr and -G.cam.v(foot)[0, 2] > 60:      # tanasi yerga o'tiradi, ildiz yoyiladi
        k0 = float(G.cam.k(foot)[0]); y0 = P2(foot)[0]; fr = hull(P2(ring(foot, V(R[0]*1.05, 0, 0), V(0, 0, R[0]*1.05)))); pt = U(D(pt, poly([y0+[-9000, 0], y0+[9000, 0], y0+[9000, 9000], y0+[-9000, 9000]])), fr)
        for a in (-1.2, -.5, .35, 1.1): e = foot+V(math.sin(a), 0, math.cos(a))*R[0]*1.75; pt = U(pt, tube([foot+UP*R[0]*.9, foot+(e-foot)*.6+UP*R[0]*.28, e], [R[0]*.45, R[0]*.30, 3]))
    fill(cv, pt, c, k, 1.05*(1-tone*.5), deco=dc, am=2.6)
    if tr: [grass(cv, foot[0]+R[0]*q*.32, foot[2]+R[0]*1.1, i+seed, 20) for i, q in enumerate(range(-5, 6))]
def flower(cv, x, z, seed):
    if -G.cam.v(V(x, 0, z))[0, 2] < 25: return
    r = np.random.default_rng(seed); h = r.uniform(12, 30); c = V(x, h, z); k = float(G.cam.k(c)[0]); 
    if k < .5: return
    col = lum([hx(q) for q in ('e8456b', 'f2a02e', 'f7dc4a', 'c25ad8', 'ff7048', 'fff2f0')][seed % 6]); ln(cv, [V(x, 0, z), V(x+r.normal()*2, h*.5, z), c], .9, lum(LF[1]), taper=False)
    for s in (-1, 1): pat(cv, V(x, h*.3, z), nz(V(s*.9, .5, 0)), nz(V(-.5, s*.9, 0)), 9, 3.4, lum(LF[2]), k, .55, 0)
    q = P2(c)[0]; R_ = r.uniform(3.4, 5.6)*k
    for i in range(6): a = i*1.047+r.uniform(0, .3); fill(cv, circ(q+R_*.62*np.array([math.cos(a), math.sin(a)*.8]), R_*.52, R_*.36, a), col, k, .55, rim=.4)
    fill(cv, circ(q, R_*.36, R_*.30), lum(hx('f9d04a')), k, .5)
def grass(cv, x, z, seed, h=26):
    c = V(x, 0, z)
    if -G.cam.v(c)[0, 2] < 25: return
    k = float(G.cam.k(c)[0]); r = np.random.default_rng(seed); q = P2(c)[0]
    if k < .7 or not -200 < q[0] < 2120: return
    for i in range(9): a = r.uniform(-1, 1); l = h*r.uniform(.5, 1.1); cv.drawPath(tube([V(x+a*5, 0, z), V(x+a*9, l*.6, z), V(x+a*17, l, z)], [1.1, .8, .1], 3), paint(lum(LF[int(r.integers(0, 4))])))
def india_back(cv):
    c = G.cam; W_.clear(); W_.update(amb=(1, 1, 1), shc=(30, 66, 92), haze=(196, 232, 196), beam=(255, 244, 176)); G.shc, G.rimc = (28, 60, 92), (255, 246, 170); G.sun = nz(V(-.5, .8, .3)); G.shade, G.rim = .38, .36
    hor = c.hor(); cv.drawPaint(shp(grad((0, hor-900), (0, hor+30), [hx('4fb6cf'), hx('a9e2cf'), hx('f6f6c8')], [0, .6, 1]))); hz = (196, 232, 196)
    for D, h, t, s in ((3000, 560, .72, 1), (1900, 430, .52, 2), (1150, 330, .30, 3)):     # uzoq o'rmon qatlamlari
        xs = np.arange(-60, 1990, 9.); a = c.pos[0]/D*2+xs/c.f*(3 if D > 2000 else 2.4); y0 = hor+c.f*c.pos[1]/D; y = y0-c.f*h/D*(.62+.26*np.abs(np.sin(a*2.6+s))+.14*np.abs(np.sin(a*7.3+s*2))+.05*np.abs(np.sin(a*19+s))); p = poly(np.r_[np.c_[xs, y], [[1990, 1100], [-60, 1100]]]); col = mix(LF[1], hz, t); cv.drawPath(p, shp(grad((0, y.min()), (0, max(y0+40, y.min()+10)), [lt(col, .15), mix(col, hz, .6)]))); cv.drawPath(poly(np.c_[xs, y], False), paint(dk(col, .75), .7, w=2)); r = np.random.default_rng(s)
        cv.save(); cv.clipPath(p, skia.ClipOp.kIntersect, True)
        for i in range(170): j = int(r.integers(0, len(xs))); q = np.array([xs[j], y[j]+r.uniform(5, 300)]); R_ = r.uniform(10, 34)*(1600/D)**.5; cv.drawPath(poly(np.c_[q[0]+np.cos(np.linspace(3.5, 5.9, 9))*R_, q[1]+np.sin(np.linspace(3.5, 5.9, 9))*R_*.7], False), paint(lt(col, .35) if i % 2 else dk(col, .8), .5, w=2.4))
        for i in range(5): x = r.uniform(0, 1920); hh = c.f*h/D*r.uniform(.7, 1.0); cv.drawPath(limb([(x, y0), (x+10, y0-hh*.5), (x+24, y0-hh)], [9*900/D, 6*900/D, 4*900/D]), paint(dk(col, .72), .7))
        cv.restore()
    if c.pos[1] > 0:
        zz = 9000 if c.b[1] > .3 else 0; g = face([V(-3000-zz, 0, -1150-zz), V(3000+zz, 0, -1150-zz), V(3000, 0, 1500), V(-3000, 0, 1500)])
        if c.hor() < -40: g = skia.Path(); g.addRect(skia.Rect(0, 0, 1920, 1080))
        if g is not None: y1 = min(1080, max(hor+80, P2(V(0, 0, 0))[0][1] if -c.v(V(0, 0, 0))[0, 2] > 10 else 1080)); cv.drawPath(g, shp(grad((0, hor), (0, y1+60), [hx('b8dc7c'), hx('6cae48'), hx('3d8038')], [0, .4, 1]))); dabs(cv, g, hx('55963e'), 130, 3, 60, .28)
    r = np.random.default_rng(31)
    for x, z in sorted([(r.uniform(-700, 700), -r.uniform(-40, 1000)) for _ in range(170)], key=lambda q: q[1]): grass(cv, x, z, int(abs(x*3)))
    glow(cv, (300, hor-520), 900, (255, 250, 200), .55)
BR = [(-235, 215, -200), (-120, 196, -70), (-20, 194.5, 0), (40, 196, 0), (120, 201.5, -5), (225, 236, -60)]
def india_items():
    """[(chuqurlik, chizish)]"""
    c = G.cam; I = []; dp = lambda *q: c.d(V(*q))
    for i, (x, z, R_) in enumerate(((-560, -560, 44), (600, -650, 54), (30, -880, 40), (330, -390, 40))):
        t = min(.5, abs(z)/1500); I.append((dp(x, 150, z), lambda x=x, z=z, R_=R_, i=i, t=t: (bark(cv_[0], [V(x, 0, z), V(x+14, 160, z), V(x-10, 330, z), V(x+14, 480, z)], [R_*1.45, R_, R_*.86, R_*.6], i+5, t), [leafblob(cv_[0], V(x+dx*150, 470+dy*50, z-10), 160, 85, 90, i*7+j, t, 26) for j, (dx, dy) in enumerate(((-1, 0), (1, .3), (0, 1.2)))])))
    def banyan():
        cv = cv_[0]
        if c.b[1] > .7: [leafblob(cv, V(-250+dx, 215, -215+dz), 95, 70, 90, dx, 0, 18) for dx, dz in ((-60, -40), (30, -60), (-10, 10))]; return
        bark(cv, [V(-262, 0, -215), V(-245, 130, -218), V(-250, 300, -220), V(-225, 450, -230)], [82, 52, 50, 34], 2)
        for i, (a, b) in enumerate(((-330, -190), (-190, -165), (-262, -150), (-140, -215))): bark(cv, [V(-250, 42, -210), V((a-250)/2, 16, (b-210)/2), V(a, 2, b)], [24, 15, 4], 20+i)
        for i in range(7): x = -330+i*34; y = 330+20*math.sin(i*2.); bark(cv, [V(x, y, -205), V(x+8*math.sin(i), y*.5, -200), V(x+4, 0 if i % 2 else 70, -198)], [4.5, 3.2, 1.6], 40+i)
    I.append((dp(-250, 150, -216), banyan))
    I.append((dp(-20, 195, 0)+6, lambda: (bark(cv_[0], [V(*q) for q in BR], [22, 13, 9, 8, 7, 4], 9), [leafblob(cv_[0], V(*q), rx, ry, n, s, 0, 13) for q, rx, ry, n, s in (((-150, 214, -100), 34, 19, 26, 3), ((190, 226, -48), 40, 24, 34, 5), ((236, 250, -64), 34, 24, 28, 6))])))
    for i, (x, y, z, rx, ry) in enumerate(((-250, 430, -190, 190, 92), (-60, 470, -230, 150, 74), (-420, 400, -240, 150, 90), (330, 440, -380, 190, 95))): I.append((dp(x, y, z)-110, lambda q=(x, y, z), rx=rx, ry=ry, i=i: leafblob(cv_[0], V(*q), rx, ry, 170, i+50, .05, 24)))
    r = np.random.default_rng(6)
    for i in range(74): x, z = r.uniform(-460, 460), r.uniform(-420, 130); I.append((dp(x, 10, z)+(40 if z > -40 and abs(x) < 150 else 0), lambda x=x, z=z, i=i: flower(cv_[0], x, z, i))) if not (z > -90 and abs(x) < 95) else 0
    return I
def india_front(cv, blur=1, sides=(1, 1), n=1):
    """oldingi, xira barglar: chuqurlik"""
    cv.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(7, 7)) if blur else None); r = np.random.default_rng(77)
    for s, on in ((-1, sides[0]), (1, sides[1])):
        if not on: continue
        for i in range(8*n): b = np.array([960+s*(1010-r.uniform(0, 90)), 40+i*150/n+r.uniform(-60, 60)]); t = math.atan2(r.uniform(-.7, .7), -s); L = r.uniform(170, 330); d = np.array([math.cos(t), math.sin(t)]); q = np.array([-d[1], d[0]]); w = L*.2; col = mix(LF[4], LF[1], r.uniform(0, .7)); cv.drawPath(blob([b, b+d*L*.3+q*w, b+d*L*.75+q*w*.7, b+d*L, b+d*L*.7-q*w*.7, b+d*L*.3-q*w], 6), paint(col)); cv.drawPath(poly([b, b+d*L*.9], False), paint(lt(col, .3), .6, w=5))
    cv.restore()
def rays(cv, col, a, x=300, n=6, ang=.62, y=-60):
    r = np.random.default_rng(4)
    for i in range(n): x0 = x+i*210+r.uniform(-50, 50); w = r.uniform(30, 90); L = 1300; d = L*ang; cv.drawPath(poly([(x0, y), (x0+w, y), (x0+w*2.6+d, y+L), (x0-w*.8+d, y+L)]), skia.Paint(AntiAlias=True, Shader=grad((x0, y), (x0+d*.8, y+L*.85), [(*col, a*r.uniform(.5, 1)), (*col, 0)]), BlendMode=SCR, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
cv_ = [None]
# ============================ HOVLI, OSMON ============================
def court(cv):
    c = G.cam; W_.clear(); W_.update(amb=(1, 1, 1), shc=(96, 56, 96)); G.shc, G.rimc = (96, 56, 96), (255, 236, 178); G.sun = nz(V(-.6, .7, .4)); G.shade, G.rim = .36, .34; hor = c.hor(); cv.drawPaint(shp(grad((0, 0), (0, hor), [hx('4aa3c4'), hx('a9dcd6'), hx('fdeec6')], [0, .6, 1]))); clouds(cv, [((-1250, 820, -3600), 200), ((900, 900, -3900), 230)], (255, 252, 240), 0); Z = -400; K = float(c.k(V(0, 150, Z))[0]); wl = hx('dba873')
    for x, w, h, dm in ((-640, 80, 390, 1), (-350, 50, 430, 0), (430, 105, 400, 1), (760, 60, 450, 0)):
        q = face([V(x-w, 0, Z-500), V(x-w, h, Z-500), V(x+w, h, Z-500), V(x+w, 0, Z-500)]); col = mix(dk(wl, .92), hx('fdeec6'), .12); fill(cv, U(q, *([circ(P2(V(x, h+4, Z-500))[0], w*.86*float(c.k(V(x, h, Z-500))[0]), w*1.15*float(c.k(V(x, h, Z-500))[0]))] if 0 else [])), col, K, .8)
        if dm: kk = float(c.k(V(x, h, Z-500))[0]); fill(cv, limb(P2(np.array([V(x, h, Z-500), V(x, h+w*.6, Z-500), V(x, h+w*1.25, Z-500)])), [w*.82*kk, w*.80*kk, 3*kk]), mix(TEAL, hx('cfe9dc'), .25), K, .9, deco=lambda v, x=x, h=h, w=w: [ln(v, [V(x+u*w*.8, h, Z-499), V(x+u*w*.7, h+w*.7, Z-499), V(x, h+w*1.4, Z-499)], .7, a=.45) for u in (-.8, -.4, 0, .4, .8)])
    q = face([V(-1100, 0, Z), V(-1100, 340, Z), V(1100, 340, Z), V(1100, 0, Z)]); fill(cv, q, wl, K, 1.); dabs(cv, q, wl, 120, 6, 60, .16)
    r = np.random.default_rng(3)
    for i in range(46): x, y = r.uniform(-900, 900), r.uniform(20, 300); [seg(cv, [V(x+dx, y+dy, Z+1), V(x+dx+22, y+dy, Z+1), V(x+dx+22, y+dy+9, Z+1), V(x+dx, y+dy+9, Z+1), V(x+dx, y+dy, Z+1)], .6, dk(wl, .6), .6) for dx, dy in ((0, 0), (25, 0), (12, 11))]
    for y0, y1, cc in ((300, 334, TEALD), (296, 301, BRASS), (333, 338, BRASS)): flat(cv, [V(-1100, y0, Z+1), V(-1100, y1, Z+1), V(1100, y1, Z+1), V(1100, y0, Z+1)], cc)
    for x in range(-1080, 1100, 36): star(cv, V(x, 317, Z+2), V(1, 0, 0), UP, 13, BRASS); star(cv, V(x, 317, Z+2), V(1, 0, 0), UP, 6, BRICK)
    for x in (-640, -400, 400, 640):
        A = arch(x, 20, 150, 235, Z+1); flat(cv, A, dk(wl, .72)); seg(cv, A, 9, INK, st=True); seg(cv, A, 7, TEAL, st=True); seg(cv, A, 2.4, BRASS, st=True); g = face(A)
        cv.save(); cv.clipPath(g, skia.ClipOp.kIntersect, True)
        for i in range(-6, 8):
            for s in (-1, 1): seg(cv, [V(x+i*24-s*120, 20, Z+2), V(x+i*24+s*120, 260, Z+2)], 2.4, WOOD)
        cv.restore()
    P_ = [V(-165, 0, Z+2), V(-165, 372, Z+2), V(165, 372, Z+2), V(165, 0, Z+2)]; fill(cv, face(P_), lt(wl, .15), K, 1.1); pl(cv, P_, 13, TEALD); [star(cv, V(-165+x, 365, Z+3), V(1, 0, 0), UP, 6, BRASS) for x in range(0, 340, 22)]; [star(cv, V(s*165, y, Z+3), V(1, 0, 0), UP, 6, BRASS) for s in (-1, 1) for y in range(10, 360, 22)]
    A = arch(0, 0, 240, 320, Z+3); a2 = P2(A); g = poly(a2); cv.save(); cv.clipPath(g, skia.ClipOp.kIntersect, True); cv.drawPaint(shp(grad((0, a2[:, 1].min()), (0, a2[:, 1].max()), [hx('7cc6d6'), hx('fff0c8'), hx('e8bd84')]))); [flat(cv, [V(x-w, 0, Z-900), V(x-w, h, Z-900), V(x+w, h, Z-900), V(x+w, 0, Z-900)], mix(hx('fdeec6'), hx('b98a62'), .4)) for x, w, h in ((-170, 60, 210), (150, 70, 170), (-40, 40, 120))]; [cv.drawPath(circ(P2(V(x, 110, Z-800))[0], 11, 62), paint(hx('6f9a5e'), .9)) for x in (-85, 70, 100)]; cv.restore(); seg(cv, A, 13, INK, st=True); seg(cv, A, 11, TEAL, st=True); seg(cv, A, 4, BRASS, st=True)
    q = face([V(-1100, 0, Z), V(1100, 0, Z), V(1100, 0, 700), V(-1100, 0, 700)]); cv.drawPath(q, shp(grad((0, P2(V(0, 0, Z))[0][1]), (0, 1080), [hx('eec592'), hx('cf965e')]))); dabs(cv, q, hx('d9a56e'), 80, 4, 90, .2)
    for z in range(-400, 700, 55): seg(cv, [V(-1100, .1, z), V(1100, .1, z)], .9, hx('8f5c3c'), .6); [seg(cv, [V(x+(z//55 % 2)*40, .1, z), V(x+(z//55 % 2)*40, .1, z+55)], .9, hx('8f5c3c'), .6) for x in range(-1000, 1000, 80)]
    bark(cv, [V(-470, 0, -270), V(-462, 90, -270), V(-480, 190, -270)], [15, 10, 7], 3); [leafblob(cv, V(-480+dx, 235+dy, -268), 92, 60, 110, i, 0, 17) for i, (dx, dy) in enumerate(((-50, 0), (45, 14), (0, 62)))]
    for x in (500, 575): lathe(cv, V(x, 0, -300), [(20, 0), (34, 22), (34, 50), (18, 74), (22, 82)], hx('b9683c'), 1.); [leafblob(cv, V(x, 106, -300), 38, 32, 40, int(x), 0, 14)]
def clouds(cv, L, col=(255, 255, 255), seed=0, warm=(214, 224, 240)):
    for i, (p, s) in enumerate(L):
        p = V(*p); z = -G.cam.v(p)[0, 2]
        if z < 50: continue
        q = P2(p)[0]; k = G.cam.f/z*s/100; r = np.random.default_rng(i+seed); B = [(x*62*k, -abs(math.cos(x*.42))*r.uniform(28, 70)*k, r.uniform(38, 66)*k*(1.1-abs(x)*.16)) for x in np.linspace(-3.4, 3.4, 10)]; pth = U(*[circ(q+[a, b], c) for a, b, c in B], poly([q+[-205*k, -34*k], q+[-90*k, -60*k], q+[90*k, -60*k], q+[205*k, -34*k], q+[190*k, 30*k], q+[-190*k, 30*k]])); pth = rough(pth, 1.5, 6, 14); cv.drawPath(pth, shp(grad(q+[0, -120*k], q+[0, 60*k], [col, mix(col, warm, .85)]))); cv.save(); cv.clipPath(pth, skia.ClipOp.kIntersect, True); [cv.drawPath(circ(q+[a+c*.25, b+c*.40], c*.95), paint(warm, .32, blur=c*.12)) for a, b, c in B]; [cv.drawPath(circ(q+[a-c*.25, b-c*.25], c*.62), paint(col, .8, blur=c*.2)) for a, b, c in B]; cv.restore(); cv.drawPath(pth, paint(mix(warm, INK, .35), .45, w=2.2))
def sky(cv, sunset=False):
    c = G.cam; W_.clear(); W_.update(amb=(1, 1, 1) if not sunset else (1.02, .86, .84), shc=(40, 70, 130) if not sunset else (90, 36, 90)); G.shc, G.rimc = W_['shc'], (255, 250, 214) if not sunset else (255, 190, 110); G.sun = nz(V(-.5, .8, .3)) if not sunset else nz(V(.6, .35, -.5)); G.shade, G.rim = .36, .42; hor = c.hor()
    cols = ('1f7fc0', '6cc0e0', 'dff4ea') if not sunset else ('34356f', 'd8617a', 'ffc470'); cv.drawPaint(shp(grad((0, hor-800), (0, hor+40), [hx(q) for q in cols], [0, .6, 1])))
    if sunset: q = P2(V(520, 330, -9000))[0]; glow(cv, q, 1000, (255, 214, 130), .9); cv.drawPath(circ(q, 92), paint((255, 244, 196))); [cv.drawPath(circ(q, 92*(1.3+.4*i)), paint((255, 230, 160), .14)) for i in range(3)]
    else: glow(cv, (330, 90), 900, (255, 252, 220), .7)
    a, b = ((255, 255, 255), (150, 190, 224)) if not sunset else ((255, 206, 160), (170, 84, 122))
    clouds(cv, [((-1500, 520, -5200), 620), ((900, 760, -5200), 700), ((2100, 300, -5600), 520), ((-300, 180, -6200), 460), ((-2300, 180, -6200), 520)], a, 3, b)
    # past yer: daryo, dalalar
    xs = np.arange(-40, 1981, 16.)
    for i, (D, h, cc) in enumerate(((9000, 560, '9cc4c4' if not sunset else 'b0567e'), (6500, 330, '7fb08a' if not sunset else '8c4470'), (4200, 100, '6aa45c' if not sunset else '6a3560'))): t = c.pos[0]/D+xs/c.f*2.4; y = hor+c.f*(420)/D-c.f*h/D*(.5+.3*np.abs(np.sin(t*2.1+i))+.2*np.sin(t*5+i)); cv.drawPath(poly(np.r_[np.c_[xs, y], [[1980, 1100], [-40, 1100]]]), shp(grad((0, y.min()), (0, y.max()+260), [hx(cc), lt(hx(cc), .3)]))); cv.drawPath(poly(np.c_[xs, y], False), paint(dk(hx(cc), .7), .5, w=2)); gp = poly(np.r_[np.c_[xs, y], [[1980, 1100], [-40, 1100]]]); cv.save(); cv.clipPath(gp, skia.ClipOp.kIntersect, True); r = np.random.default_rng(i+8); FD = [mix(hx(cc), q, .30) for q in (hx('d9c65a'), hx('4f9a4a'), hx('c79a52'), hx('8fc25a'))]; [cv.drawPath(blob([(x_-s_*2, y_), (x_-s_*.6, y_-s_*.30), (x_+s_*1.9, y_-s_*.20), (x_+s_*1.4, y_+s_*.32), (x_-s_*1.2, y_+s_*.36)]), paint(FD[n_ % 4], .55)) for n_, (x_, y_, s_) in enumerate([(r.uniform(0, 1920), y.mean()+u_*(120+90*i)+16, (34+70*u_)*(i+1)*.6) for u_ in np.linspace(.05, 1, 26)])]; [[cv.drawPath(circ((x_+o*s_*1.3, y_-abs(o % 2)*s_*.4), s_, s_*.8), paint(dk(hx(cc), .70 if o % 2 else .60), .8)) for o in range(-2, 3)] for x_, y_, s_ in [(r.uniform(0, 1920), y.mean()+u_*(110+90*i)+12, (2+6*u_)*(i+1)*.8) for u_ in np.linspace(.05, 1, 22)]]; (cv.drawPath(limb([(1500, y.mean()+6), (1180, y.mean()+46), (1330, y.mean()+110), (860, y.mean()+190), (700, y.mean()+420)], [2, 7, 13, 26, 60]), paint(lt(hx('8fd0dc') if not sunset else hx('ffb080'), .2), .75)) if i == 1 else 0); cv.restore()
