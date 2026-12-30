"""Joylar: saroy devori tagi (hamma fasl), bozor, bog', orzu. Umumiy buyumlar: non, mahofa, fonar, tosh, qabr."""
from yuz import *
import qum
WZ = -62.                        # devor tekisligi
FAS = dict(tong=('8fb8c8', 'f3cfa6', 'fbe6c0', 'dfb78c', 'cfa374', (1.02, .99, .93)), bahor=('5fb4cf', 'bfe2d8', 'fdf1cc', 'e8bb86', 'd6a66e', (1.05, 1.02, .93)), yoz=('74b9c4', 'f2dfae', 'fff1c8', 'f1c88c', 'e3b479', (1.10, 1.02, .86)),
 kuz=('b0785c', 'e8a468', 'ffd796', 'd9a070', 'c08552', (1.05, .88, .74)), qish=('7f97b0', 'b9c8d4', 'e2e8ec', 'cdb69a', 'eef3f6', (.80, .92, 1.10)), yomgir=('55606c', '7f8a90', 'a5aaa6', 'c49c74', '8d7558', (.72, .80, .90)),
 tun=('101a3c', '1f2f5c', '3c4a78', 'd0a57c', 'b48a62', (.46, .53, .86)), qishtun=('0e1838', '223460', '4a5c86', 'c0aa94', 'dfe8f0', (.44, .55, .92)), oltin=('e8a050', 'ffd488', 'fff0c0', 'f4c88a', 'e6b170', (1.16, 1.02, .78)), kul=('8c9296', 'b4b4ac', 'd0ccc0', 'c6a886', 'ab8f70', (.88, .88, .86)), shom=('4a3f6c', 'c86c62', 'ffbf78', 'd39a74', 'b67f5a', (1.02, .82, .82)))
def blur_layer(cv, f, b):
    if not b: return f(cv)
    S = skia.Surface(1920, 1080); c = S.getCanvas(); f(c); cv.drawImage(S.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(b, b, skia.TileMode.kClamp)))
def osmon(cv, F, yulduz=0):
    a, b, c = [hx(q) for q in F[:3]]; h = float(np.clip(G.cam.hor(), -900, 2600)); cv.drawPaint(shp(grad((0, h-1100), (0, h+30), [a, b, c], [0, .62, 1])))
    if yulduz:
        r = np.random.default_rng(2)
        for _ in range(150): cv.drawPath(circ((r.uniform(0, 1920), r.uniform(0, 1080)), r.uniform(.8, 2.8)), paint((255, 246, 214), r.uniform(.3, 1)))
def quti(cv, x0, x1, h, z0, z1, col, k=1., win=0):
    """oddiy uy: old, yon yuz"""
    c = G.cam.pos; zf = z1 if c[2] > z1 else z0; K = float(G.cam.k(V((x0+x1)/2, h/2, zf))[0]) if -G.cam.v(V((x0+x1)/2, h/2, zf))[0, 2] > 10 else 1.
    if c[0] < x0 or c[0] > x1:
        X = x0 if c[0] < x0 else x1; g = face([V(X, 0, z0), V(X, h, z0), V(X, h, z1), V(X, 0, z1)])
        if g is not None: fill(cv, g, dk(col, .80), min(4, K), .9)
    g = face([V(x0, 0, zf), V(x0, h, zf), V(x1, h, zf), V(x1, 0, zf)])
    if g is None: return
    fill(cv, g, col, min(4, K), .9); dabs(cv, g, col, 26, int(abs(x0))+3, 60, .14); s_ = 1 if zf == z1 else -1
    for i in range(win): x = x0+(i+.5)*(x1-x0)/win; A = arch(x, h*.42, (x1-x0)/win*.34, h*.26, zf+s_); flat(cv, A, dk(col, .45)); seg(cv, A, 5, dk(col, .72), st=True)
    seg(cv, [V(x0, h, zf), V(x1, h, zf)], 7, lt(col, .3))
def yer(cv, col, z0=WZ, z1=1500, qor=0, seed=4):
    q = [V(-3000, 0, z0), V(3000, 0, z0), V(3000, 0, z1), V(-3000, 0, z1)]; g = face(q)
    if g is None: return
    h = float(np.clip(G.cam.hor(), -200, 1080)); cv.drawPath(g, shp(grad((0, h), (0, 1080), [lt(col, .25), dk(col, .86)]))); dabs(cv, g, col, 90, seed, 90, .18); r = np.random.default_rng(seed)
    for _ in range(170):
        x, z = r.uniform(-700, 700), r.uniform(max(z0+4, -60), 700); w = r.uniform(3, 9)
        if qor: seg(cv, [V(x-w*3, .1, z), V(x, .1, z+w*.5), V(x+w*3, .1, z)], .8, (150, 176, 204), .45)
        else: seg(cv, [V(x-w, .1, z), V(x, .1, z+w*.35), V(x+w, .1, z-.5)], .7, dk(col, .55), .5)
def deraza(cv, x, y, w, h, yoniq, F):
    A = arch(x, y, w, h, WZ+1); g = face(A)
    if g is None: return
    cv.drawPath(g, paint(hx('ffcf6e') if yoniq else hx('3a3040')))
    cv.save(); cv.clipPath(g, skia.ClipOp.kIntersect, True)
    if yoniq: q = P2(V(x, y+h*.45, WZ+1))[0]; cv.drawPath(circ(q, w*.5*float(G.cam.k(V(x, y, WZ))[0])), paint((255, 244, 190), .9, blur=22))
    if yoniq == 2: q = [V(x-12, y, WZ+1.5), V(x-11, y+42, WZ+1.5), V(x-6, y+62, WZ+1.5), V(x+6, y+62, WZ+1.5), V(x+11, y+42, WZ+1.5), V(x+12, y, WZ+1.5)]; flat(cv, q, hx('7a3a30'))
    for i in range(-5, 8):
        for s in (-1, 1): seg(cv, [V(x+i*14-s*h*.5, y, WZ+2), V(x+i*14+s*h*.5, y+h, WZ+2)], 1.7, hx('6b4028'))
    cv.restore(); seg(cv, A, 11, INK, st=True); seg(cv, A, 9, TEALD, st=True); seg(cv, A, 3, BRASS, st=True); fill(cv, face([V(x-w*.75, y-9, WZ), V(x-w*.75, y, WZ+10), V(x+w*.75, y, WZ+10), V(x+w*.75, y-9, WZ+10)]) or g, hx('c08a58'), 1, .8)
def chiziqlar(cv, n, x0=-150, x1=150, y0=18, y1=118):
    """kunlar: devorga tirnalgan chiziqlar"""
    r = np.random.default_rng(8); per = 6.2; cols = int((x1-x0)/per); i = 0; rows = int((y1-y0)/13)
    for R in range(rows):
        for c in range(cols):
            if i >= n: return
            i += 1
            if c % 6 == 5: a = V(x0+(c-5)*per, y0+R*13+1.5, WZ+1); b = V(x0+(c-1)*per+3, y0+R*13+8.5, WZ+1)
            else: x = x0+c*per+r.normal()*.5; a = V(x, y0+R*13+r.uniform(0, 1.5), WZ+1); b = V(x+r.normal()*.7, y0+R*13+9+r.uniform(-1, 1.5), WZ+1)
            seg(cv, [a+V(.5, -.4, 0), b+V(.5, -.4, 0)], 1.1, (255, 236, 200), .55); seg(cv, [a, b], 1.1, hx('5a3426'), .95)
def devor(cv, fas, yoniq=0, kun=0, W=(95, 285, 62, 92)):
    F = FAS[fas]; col = hx(F[3]); g = face([V(-2600, 0, WZ), V(-2600, 520, WZ), V(2600, 520, WZ), V(2600, 0, WZ)])
    if g is None: return
    fill(cv, g, col, 2, 1.); dabs(cv, g, col, 150, 6, 80, .17); r = np.random.default_rng(3)
    for i in range(120):
        x, y = r.uniform(-900, 900), r.uniform(8, 420)
        for dx, dy in ((0, 0), (25, 0), (12, 11), (37, 11))[:int(r.integers(1, 5))]: seg(cv, [V(x+dx, y+dy, WZ+.5), V(x+dx+23, y+dy, WZ+.5), V(x+dx+23, y+dy+9.5, WZ+.5), V(x+dx, y+dy+9.5, WZ+.5), V(x+dx, y+dy, WZ+.5)], .6, dk(col, .55), .65, st=True)
    for i in range(12): x = r.uniform(-700, 700); y = r.uniform(120, 400); P = [V(x, y, WZ+.6)]; [P.append(P[-1]+V(r.uniform(-12, 12), -r.uniform(8, 20), 0)) for _ in range(5)]; seg(cv, P, .9, dk(col, .5), .7, st=True)
    q = [V(-2600, 0, WZ+.5), V(-2600, 13, WZ+.5), V(2600, 13, WZ+.5), V(2600, 0, WZ+.5)]; flat(cv, q, dk(col, .74))
    for y0, y1, cc in ((436, 486, TEALD), (431, 437, BRASS), (485, 491, BRASS)): flat(cv, [V(-2600, y0, WZ+1), V(-2600, y1, WZ+1), V(2600, y1, WZ+1), V(2600, y0, WZ+1)], cc)
    for x in range(-1200, 1240, 46): star(cv, V(x, 461, WZ+2), V(1, 0, 0), UP, 18, BRASS); star(cv, V(x, 461, WZ+2), V(1, 0, 0), UP, 8, BRICK)
    for x in range(-1200, 1240, 44): fill(cv, face([V(x, 520, WZ), V(x, 548, WZ), V(x+8, 560, WZ), V(x+20, 560, WZ), V(x+28, 548, WZ), V(x+28, 520, WZ)]) or g, col, 1.5, .8) if face([V(x, 520, WZ), V(x, 560, WZ), V(x+28, 560, WZ)]) is not None else 0
    for x in (-330, 420):
        for a, b, c_ in ((-26, 26, lt(col, .15)), (-26, -20, TEALD), (20, 26, TEALD)): flat(cv, [V(x+a, 0, WZ+3), V(x+a, 436, WZ+3), V(x+b, 436, WZ+3), V(x+b, 0, WZ+3)], c_)
        seg(cv, [V(x-26, 0, WZ+3), V(x-26, 436, WZ+3)], 1.4); seg(cv, [V(x+26, 0, WZ+3), V(x+26, 436, WZ+3)], 1.4); [star(cv, V(x, y, WZ+4), V(1, 0, 0), UP, 12, TEAL) for y in range(40, 430, 52)]
    # bog' eshigi
    A = arch(-560, 0, 110, 210, WZ+2); fill(cv, face(A) or g, hx('6b4028'), 1.5, 1.) if face(A) is not None else 0; seg(cv, A, 9, TEALD, st=True); seg(cv, [V(-560, 0, WZ+3), V(-560, 205, WZ+3)], 1.6)
    deraza(cv, *W, yoniq, F); chiziqlar(cv, kun)
    if fas.startswith('qish') and G.cam.b[1] < .8:
        for x in range(-900, 900, 60): fill(cv, circ(P2(V(x, 2, WZ+10))[0], *(np.array([52, 12+6*math.sin(x)])*float(G.cam.k(V(x, 2, WZ+10))[0]))), hx('eef4f8'), 1, 0, shade=.12) if -G.cam.v(V(x, 2, WZ+10))[0, 2] > 20 else 0
def narigi(cv, fas):
    """ko'chaning narigi tomoni: loy uylar"""
    F = FAS[fas]; r = np.random.default_rng(7); col = hx(F[3]); x = -2600
    for D in (1500, 780):
        x = -2600
        while x < 2600: w = r.uniform(170, 330); h = r.uniform(190, 330)*(1.35 if D > 1000 else 1); quti(cv, x, x+w-6, h, D, D+240, mix(col, (hx(F[2]) if D > 1000 else hx('b98a62')), .45 if D > 1000 else .22), win=int(w//95)); x += w
def olis(cv, fas):
    """ko'cha uchidagi gumbazlar"""
    F = FAS[fas]; col = mix(hx(F[3]), hx(F[2]), .4)
    for sx in (-1, 1):
        for i, (d, w, h) in enumerate(((2700, 130, 330), (2500, 90, 250), (2900, 60, 520))):
            z = (-120, 420, 60)[i]; p = V(sx*d, h, z)
            if -G.cam.v(p)[0, 2] < 60: continue
            k = float(G.cam.k(p)[0]); q = P2(p)[0]; b = P2(V(sx*d, 0, z))[0]; fill(cv, poly([q+[-w*k, 0], q+[w*k, 0], b+[w*k, 0], b+[-w*k, 0]]), col, 1.2, .8)
            if i < 2: fill(cv, limb([q, q+[0, -w*.6*k], q+[0, -w*1.3*k]], [w*.85*k, w*.8*k, 3*k]), mix(TEAL, hx(F[2]), .4), 1.2, .8)
def havo(cv, fas, seed=1, n=None):
    """zarralar: gulbarg, barg, qor, yomg'ir"""
    r = np.random.default_rng(seed)
    if fas == 'bahor': [cv.drawPath(circ((r.uniform(0, 1920), r.uniform(0, 1080)), z*1.5, z*.8, r.uniform(0, 3)), paint(hx('ffc9cc'), .9, blur=0 if z < 9 else 3)) for z in r.uniform(4, 13, n or 26)]
    if fas == 'kuz':
        for z in r.uniform(8, 24, n or 24): c = np.array([r.uniform(0, 1920), r.uniform(0, 1080)]); a = r.uniform(0, 6); u = np.array([math.cos(a), math.sin(a)])*z; m = np.array([-u[1], u[0]])*.45; cv.drawPath(blob([c-u, c+m, c+u, c-m]), paint([hx('c8502a'), hx('e08a30'), hx('a83c2a')][int(r.integers(3))], .95, blur=0 if z < 17 else 2.5))
    if fas.startswith('qish'): [cv.drawPath(circ((r.uniform(0, 1920), r.uniform(0, 1080)), z), paint((255, 255, 255), .85, blur=.6 if z < 6 else 4)) for z in r.exponential(3.4, n or 230)+1.2]
    if fas == 'yomgir':
        for _ in range(n or 330): x, y, l = r.uniform(-100, 2000), r.uniform(-80, 1080), r.uniform(26, 90); cv.drawPath(poly([(x, y), (x-l*.20, y+l)], False), paint((214, 228, 238), r.uniform(.18, .55), w=r.uniform(1, 3)))
def kocha(cv, fas, yoniq=0, kun=0, blur=0):
    F = FAS[fas]; q = fas.startswith('qish')
    def f(c):
        osmon(c, F, 'tun' in fas); (clouds(c, [((-900, 900, -3600), 260), ((800, 1100, -3900), 300)], (255, 250, 236), 0) if fas in ('bahor', 'yoz', 'tong') else 0); narigi(c, fas); olis(c, fas); yer(c, hx(F[4]), qor=q); devor(c, fas, yoniq, kun)
    G.shc, G.rimc = ((96, 56, 96), (255, 236, 178)) if not q else ((70, 80, 140), (236, 246, 255)); G.sun = nz(V(-.6, .7, .4)); G.shade, G.rim = (.36, .34) if fas not in ('yomgir', 'kul') else (.34, .12); blur_layer(cv, f, blur)
def bozor(cv, fas='tong', blur=0, olomon=1):
    def f(c):
        kocha(c, fas); r = np.random.default_rng(12)
        for x, col, w in ((-420, 'b5533c', 190), (-150, '2f7f86', 170), (330, 'c08a3a', 200), (600, '8c4a5e', 190)):
            z = WZ+70; K = float(G.cam.k(V(x, 150, z))[0]) if -G.cam.v(V(x, 150, z))[0, 2] > 10 else 1
            for s in (-1, 1): seg(c, [V(x+s*w*.48, 0, z), V(x+s*w*.48, 195, z)], 6, INK); seg(c, [V(x+s*w*.48, 0, z), V(x+s*w*.48, 195, z)], 4.6, WOOD)
            g = face([V(x-w*.5, 0, z-12), V(x-w*.5, 82, z-12), V(x+w*.5, 82, z-12), V(x+w*.5, 0, z-12)]); fill(c, g, hx('8a5a38'), K, .9) if g is not None else 0
            for i in range(7): non(c, V(x-w*.42+i*w*.14, 88+(i % 2)*5, z-8), 11, V(0, .5, 1)) if x < 0 else [fill(c, circ(P2(V(x-w*.42+i*w*.14, 90+j*9, z-8))[0], 8*K), hx(('d8552f', 'e8a030', '8fa83c')[(i+j) % 3]), K, .7) for j in range(2)]
            for i in range(6): a, b = x-w*.56+i*w*1.12/6, x-w*.56+(i+1)*w*1.12/6; g = face([V(a, 235, WZ+2), V(b, 235, WZ+2), V(b, 190, z+42), V((a+b)/2, 178, z+42), V(a, 190, z+42)]); fill(c, g, hx(col) if i % 2 else hx('f0e2c4'), K, .7, shade=.2) if g is not None else 0
    blur_layer(cv, f, blur)
def tandir(cv, x, z):
    k = float(G.cam.k(V(x, 50, z))[0]); R = [P2(ring(V(x, h, z), V(r, 0, 0), V(0, 0, r))) for r, h in ((46, 0), (56, 18), (57, 38), (50, 60), (40, 76), (33, 88))]; fill(cv, U(*[hull(np.r_[R[i], R[i+1]]) for i in range(5)]), hx('b8703e'), k, 1., deco=lambda v: [ln(v, [V(x+math.sin(a)*(r+.5), h, z+math.cos(a)*(r+.5)) for a in np.linspace(-1.3, 1.3, 9)], 1., a=.5) for r, h in ((57, 28), (54, 50), (42, 73))]); c = V(x, 88, z); g = hull(P2(ring(c, V(27, 0, 0), V(0, 0, 27)))); cv.drawPath(g, paint(hx('ff9a2e'))); q = P2(c)[0]; glow(cv, q, 420*float(G.cam.k(c)[0])/3, (255, 150, 50), .55)
def non(cv, c, r=13, n=UP, tish=0, col=None):
    """tandir noni"""
    n = nz(np.array(n, float)); a = nz(np.cross(n, V(.3, 0, 1) if abs(n[2]) < .9 else V(1, 0, 0))); b = np.cross(n, a); k = float(G.cam.k(c)[0]); m = hx('dca052') if col is None else col; Rg = lambda q, h=0: P2(ring(c+n*h, a*r*q, b*r*q))
    O = U(hull(np.r_[Rg(1), Rg(.94, r*.22)]))
    if tish: q = P2(c+a*r*.95)[0]; O = D(O, U(circ(q, r*.42*k), circ(P2(c+a*r*.7+b*r*.5)[0], r*.26*k)))
    def dc(v):
        v.drawPath(hull(Rg(.92, r*.22)), paint(lt(m, .25))); v.drawPath(hull(Rg(.62, r*.16)), paint(hx('b9742f'), .9)); v.drawPath(hull(Rg(.55, r*.14)), paint(lt(m, .42)))
        for i in range(8): t = i*math.pi/4; v.drawPath(circ(P2(c+n*r*.15+a*math.cos(t)*r*.34+b*math.sin(t)*r*.34)[0], r*.045*k), paint(hx('8a5020')))
        rr = np.random.default_rng(2); [v.drawPath(circ(P2(c+n*r*.23+a*math.cos(t)*r*q+b*math.sin(t)*r*q)[0], max(1, r*.022*k)), paint((255, 246, 214))) for t, q in zip(rr.uniform(0, 6.3, 30), rr.uniform(.66, .9, 30))]
    fill(cv, O, m, k, .95, deco=dc)
def mahofa(cv, x, z, yo=1., ichida=None):
    """taxtiravon; yo = parda ochiqligi; ichida = ichini chizuvchi"""
    k = float(G.cam.k(V(x, 150, z))[0]); y0, y1, w, d = 78, 232, 62, 40; R = hx('a83a48'); f = lambda P, c, w_=1., **q: fill(cv, face(P), c, k, w_, **q)
    for s in (-1, 1): seg(cv, [V(x-190, y0+6, z+s*d*.8), V(x+190, y0+6, z+s*d*.8)], 8, INK); seg(cv, [V(x-190, y0+6, z+s*d*.8), V(x+190, y0+6, z+s*d*.8)], 6.4, hx('a8642e'))
    f([V(x-w, y0, z-d), V(x-w, y1, z-d), V(x+w, y1, z-d), V(x+w, y0, z-d)], hx('5b2430'))
    for sx in (-1, 1):
        if (G.cam.pos[0]-x-sx*w)*sx > 0: f([V(x+sx*w, y0, z-d), V(x+sx*w, y1, z-d), V(x+sx*w, y1, z+d), V(x+sx*w, y0, z+d)], dk(R, .8), deco=lambda v, sx=sx: [ln(v, [V(x+sx*w, y1, z+u*d), V(x+sx*w, 150, z+u*d+3), V(x+sx*w, y0, z+u*d)], 1., a=.6) for u in (-.6, -.2, .2, .6)])
    if ichida: ichida()
    for s in (-1, 1):
        a = x+s*w; b = x+s*w*(1-.42*(1-.0)*yo-.0); b = x+s*w*(.42 if yo else .0); P = [V(a, y1, z+d), V(b, y1, z+d), V(x+s*w*(.80 if yo else .02), (y0+y1)/2-10, z+d+4), V(x+s*w*(.72 if yo else .02), y0+8, z+d), V(a, y0+8, z+d)]; f(P, R, deco=lambda v, P=P, a=a: [ln(v, [lerp(P[0], P[1], u), lerp(V(a, 140, z+d), P[2], u), lerp(P[4], P[3], u)], 1., a=.6) for u in (.25, .5, .75)]); seg(cv, P[1:4], 2.4, BRASS)
    f([V(x-w-5, y0-6, z+d+1), V(x-w-5, y0+12, z+d+1), V(x+w+5, y0+12, z+d+1), V(x+w+5, y0-6, z+d+1)], BRASS)
    for s in (-1, 1): f([V(x+s*w-4, y0, z+d+2), V(x+s*w-4, y1, z+d+2), V(x+s*w+4, y1, z+d+2), V(x+s*w+4, y0, z+d+2)], BRASS)
    P = [V(x-w-12, y1, z+d+2), V(x-w-12, y1+14, z+d+2), V(x+w+12, y1+14, z+d+2), V(x+w+12, y1, z+d+2)]; f(P, TEALD); [star(cv, V(x+i*15, y1+7, z+d+3), V(1, 0, 0), UP, 5, BRASS) for i in range(-4, 5)]
    Rr = [P2(ring(V(x, y1+h, z), V(w*q, 0, 0), V(0, 0, d*q))) for h, q in ((14, 1.05), (34, .92), (52, .62), (68, .30), (92, .04))]; fill(cv, U(*[hull(np.r_[Rr[i], Rr[i+1]]) for i in range(4)]), R, k, 1., deco=lambda v: [ln(v, [V(x+u*w, y1+16, z+d), V(x+u*w*.86, y1+36, z+d*.8), V(x+u*w*.5, y1+56, z+d*.5), V(x, y1+92, z)], 1.4, BRASS) for u in (-.75, -.35, 0, .35, .75)]); fill(cv, ball3(V(x, y1+98, z), 6), BRASS, k, .9)
def fonar(cv, c):
    k = float(G.cam.k(c)[0]); q = P2(c)[0]; glow(cv, q, 520*k/3+120, (255, 176, 84), .75); fill(cv, tube([c-UP*9, c, c+UP*9], [6, 7.5, 5]), hx('ffd27a'), k, .9, shade=0); cv.drawPath(circ(q, 4*k), paint((255, 252, 224), 1, blur=2*k))
    for s in (-1, 0, 1): seg(cv, [c+G.cam.r*s*6.5-UP*9, c+G.cam.r*s*7.6, c+G.cam.r*s*5-UP*-9], 1.1, hx('5b3a22'))
    for y, r in ((-10, 7.5), (10, 6)): fill(cv, hull(np.r_[P2(ring(c+UP*(y-1.6), V(r, 0, 0), V(0, 0, r))), P2(ring(c+UP*(y+1.6), V(r*.8, 0, 0), V(0, 0, r*.8)))]), hx('8a5a2c'), k, .8)
    seg(cv, [c+UP*11, c+UP*20], 1.2, INK)
def qabr(cv, x, z):
    k = float(G.cam.k(V(x, 0, z))[0]); fill(cv, hull(np.r_[P2(ring(V(x, 0, z), V(40, 0, 0), V(0, 0, 22))), P2(ring(V(x, 13, z), V(18, 0, 0), V(0, 0, 9)))]), hx('9a6c48'), k, 1.); r = np.random.default_rng(1)
    for i in range(11): a = i*.57; fill(cv, ball3(V(x+math.cos(a)*36, 3, z+math.sin(a)*20), r.uniform(4, 6.5)), hx('a9a094'), k, .8)
    non(cv, V(x, 16, z+4), 10, V(0, 1, .35), tish=1)
def sarv(cv, x, z, h, col=hx('2f5a44')):
    p = V(x, 0, z)
    if -G.cam.v(p)[0, 2] < 40: return
    k = float(G.cam.k(p)[0]); seg(cv, [p, p+UP*40], 9, dk(WOOD, .7)); fill(cv, tube([p+UP*24, p+UP*h*.35, p+UP*h*.7, p+UP*h], [h*.09, h*.13, h*.08, 1]), col, k, 1., deco=lambda v: [ln(v, [p+V(math.sin(i*2.4)*h*.07, 30+i*h*.055, 5), p+V(math.sin(i*2.4)*h*.04, 60+i*h*.055, 5)], .9, dk(col, .6), .7) for i in range(14)])
def bog(cv, blur=0, fonarli=1):
    """saroy bog'i, tun, hovuz"""
    F = FAS['tun']
    def f(c):
        osmon(c, F, 1); m = V(500, 1500, -3600); q = P2(m)[0]
        if -G.cam.v(m)[0, 2] > 0: glow(c, q, 620, (190, 210, 255), .8); c.drawPath(circ(q, 62), paint((250, 250, 232))); c.drawPath(circ(q+[18, -8], 9), paint((214, 218, 214))); c.drawPath(circ(q+[-20, 16], 13), paint((222, 224, 216)))
        for z, s in ((-620, 1), (900, -1)):
            g = face([V(-2000, 0, z), V(-2000, 330, z), V(2000, 330, z), V(2000, 0, z)])
            if g is None: continue
            fill(c, g, hx('d8b080'), 1.4, 1.); dabs(c, g, hx('d8b080'), 70, 3, 80, .15); flat(c, [V(-2000, 285, z+s), V(-2000, 318, z+s), V(2000, 318, z+s), V(2000, 285, z+s)], TEALD); [star(c, V(x, 301, z+2*s), V(1, 0, 0), UP, 13, BRASS) for x in range(-1200, 1200, 40)]
            for x in range(-900, 1000, 300): A = arch(x, 0, 150, 235, z+2*s); flat(c, A, dk(hx('d8b080'), .5)); seg(c, A, 8, TEAL, st=True)
        yer(c, hx('8fa088'), z0=-620, z1=900, seed=6)
        for s in (-1, 1): [sarv(c, s*x, z, h) for x, z, h in ((330, -520, 420), (470, -330, 460), (640, -480, 520))]
        for x in (-250, -150, 160, 270): [leafblob(c, V(x, 34, -470), 52, 40, 46, abs(int(x))+9, 0, 13)]; [fill(c, circ(P2(V(x+dx, 40+dy, -440))[0], 5*float(G.cam.k(V(x, 40, -440))[0])), hx('d8506a'), 1.5, .7) for dx, dy in ((-28, 10), (4, 24), (30, 4), (-8, -8))]
        P = [V(-230, .5, -330), V(230, .5, -330), V(230, .5, -110), V(-230, .5, -110)]; O_ = [V(-248, .3, -348), V(248, .3, -348), V(248, .3, -92), V(-248, .3, -92)]; flat(c, O_, hx('d9c6a4')); g = flat(c, P, hx('2f6fa0'))
        if g is not None: c.save(); c.clipPath(g, skia.ClipOp.kIntersect, True); q = P2(V(70, 0, -210))[0]; c.drawPath(circ(q, 70, 16), paint((250, 250, 226), .95, blur=2)); [seg(c, [V(x, .6, z), V(x+30, .6, z+2), V(x+60, .6, z)], 1.1, (190, 224, 240), .7) for x, z in ((-190, -290), (-90, -240), (120, -280), (-20, -170), (90, -150), (-160, -140))]; c.restore(); seg(c, np.r_[P, P[:1]], 3, INK, st=True); seg(c, np.r_[O_, O_[:1]], 2, INK, st=True)
    G.shc, G.rimc, G.sun, G.shade, G.rim = (50, 50, 120), (255, 214, 150) if fonarli else (190, 214, 255), nz(V(.3, .4, .7)), .42, .45; blur_layer(cv, f, blur)
def orzu(cv, blur=0, qizil=0, seed=5):
    """xayol olami: oltin-pushti bulutlar"""
    a = [hx(q) for q in (('f3a0a8', 'ffcfa0', 'fff0c4') if not qizil else ('5a1a3a', 'b0344a', 'f0785a'))]; cv.drawPaint(shp(grad((0, 0), (0, 1080), a))); glow(cv, (960, 380), 1100, (255, 246, 200) if not qizil else (255, 120, 80), .8); r = np.random.default_rng(seed)
    G.shc, G.rimc, G.sun, G.shade, G.rim = (190, 90, 110), (255, 250, 214), nz(V(-.2, .8, -.3)), .24, .6
    def bulut(x, y, s, c, al, b):
        B = [circ((x+i*s*.62, y-abs(math.cos(i*.9))*s*r.uniform(.2, .6)), s*r.uniform(.42, .7)) for i in range(-3, 4)]; p = U(*B, poly([(x-2.4*s, y), (x+2.4*s, y), (x+2.2*s, y+.5*s), (x-2.2*s, y+.5*s)])); cv.drawPath(p, paint(c, al, blur=b))
    cc = (255, 240, 216) if not qizil else (150, 40, 60)
    for i in range(7): bulut(r.uniform(-100, 2000), r.uniform(420, 860), r.uniform(80, 170), mix(cc, a[0], .25), .75, 5)
    for i in range(6): bulut(i*390, r.uniform(960, 1060), 210, cc, .95, 3)
def zarra(cv, n=60, seed=3, col=(255, 240, 180)):
    r = np.random.default_rng(seed)
    for _ in range(n): z = r.exponential(3)+1.5; c = (r.uniform(0, 1920), r.uniform(0, 1080)); cv.drawPath(circ(c, z*2.4), paint(col, .25, blur=z*1.6)); cv.drawPath(circ(c, z), paint((255, 252, 230), .9, blur=.6))
