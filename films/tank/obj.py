"""Т-72: yon ko'rinish (chapga qarab), kesma, dvigatel, karusel, fon (Pomir etagidagi dasht). Birlik 1 u = 1 sm, yer y=0."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from arm2d import *
from arm2d import _cel as cel_
ARM = dict(deep='#3a2f18', shadow='#6a5a30', base='#a8935a', light='#d6c386', spec='#fbf0c2'); ARM2 = dict(deep='#2c3018', shadow='#4c5630', base='#7c8a4e', light='#aebb74', spec='#e6eeb4')
IRN = dict(deep='#15181e', shadow='#2c323c', base='#525c68', light='#8a97a2', spec='#dfe9ec'); RUB = dict(deep='#0c0d10', shadow='#191c21', base='#2d3138', light='#4d535c', spec='#8b939c'); ALU = dict(deep='#20242c', shadow='#4a5562', base='#8a97a4', light='#c4d0d6', spec='#f8fdfa')
BRASS = dict(deep='#4e2f0c', shadow='#8a5a1c', base='#cf9836', light='#f2cb66', spec='#fff3c0'); RED = dict(deep='#4f0f0c', shadow='#8f221a', base='#cf3a2a', light='#f27a54', spec='#ffd0b0'); I = '#17110c'; ST = TANKER
def htube(A, g, p, sp=True):
    x0, y0, x1, y1 = g.bounds; h = y1-y0; A.fill(g, p['base']); A.clip(g); A.fill(rect(x0-3, y0+h*.60, x1+3, y1+3), p['shadow']); A.fill(rect(x0-3, y0+h*.84, x1+3, y1+3), p['deep']); A.fill(rect(x0-3, y0-3, x1+3, y0+h*.13), p['shadow']); A.fill(rect(x0-3, y0+h*.18, x1+3, y0+h*.42), p['light'])
    if sp: A.stroke(f'M {x0+(x1-x0)*.05} {y0+h*.29} L {x0+(x1-x0)*.8} {y0+h*.29}', h*.10/A.u, p['spec'], .2, .2)
    A.end()
WX = [-222, -136, -50, 36, 122, 208]; IDL = (-305, -70, 29); SPR = (300, -74, 32); RET = [(-160, -101, 11), (0, -101, 11), (160, -101, 11)]; WR = 38
@rec(2, .9)
def P_WHEEL(A):
    A.cel(circ(0, 0, WR), RUB, 1.6, 3, 1); A.ink(circ(0, 0, WR), 2, I); g = circ(0, 0, 29); A.cel(g, ARM2, 1.6, 4, 1.6); A.ink(g, 1.4, I); A.cel(g.difference(circ(0, 0, 25)), ARM2, .8, 1.4)
    for i in range(6): a = i*60; h = rotate(soft(Polygon([(-5, -24), (5, -24), (3.4, -13), (-3.4, -13)]), 1.4), a, origin=(0, 0)); A.fill(h, '#14170d'); A.ink(h, .7, I)
    A.cel(circ(0, 0, 10), ARM2, 1, 2.4, 1); A.ink(circ(0, 0, 10), 1.2, I); [A.fill(circ(6.6*math.cos(i*1.047), 6.6*math.sin(i*1.047), 1.3), I) for i in range(6)]; A.fill(circ(-.8, -1, 3), ARM2['spec'])
@rec(3, .9)
def P_IDL(A):
    A.cel(circ(0, 0, 27), IRN, 1.4, 3, 1); A.ink(circ(0, 0, 27), 1.7, I)
    for i in range(8): h = rotate(rect(-4, -22, 4, -11, 2), i*45, origin=(0, 0)); A.fill(h, '#0d0f12')
    A.cel(circ(0, 0, 8), ARM2, 1, 2); A.ink(circ(0, 0, 8), 1.1, I)
@rec(4, .9)
def P_SPR(A):
    g = UU([circ(0, 0, 27)]+[rotate(Polygon([(-5, -25), (-3, -35), (3, -35), (5, -25)]), i*360/14, origin=(0, 0)) for i in range(14)]); A.cel(g, IRN, 1.4, 3, 1); A.ink(g, 1.5, I)
    for i in range(7): A.fill(rotate(circ(0, -17, 4.4), i*360/7, origin=(0, 0)), '#0d0f12')
    A.cel(circ(0, 0, 9), ARM2, 1, 2); A.ink(circ(0, 0, 9), 1.1, I)
@rec(5, .8)
def P_LINK(A): g = soft(Polygon([(-6.6, -4), (6.6, -4), (6.6, 4.4), (3, 4.4), (2, 7), (-2, 7), (-3, 4.4), (-6.6, 4.4)]), .6); A.cel(g, IRN, 1, 2); A.ink(g, 1.0, I); A.fill(circ(-6.4, 0, 1.6), I); A.fill(rect(-2, -9, 2, -4), IRN['shadow'])
HULL = shape('M -352 -92 L -326 -124 L -196 -142 L 318 -142 L 346 -128 L 350 -88 L 318 -62 L -318 -62 Z', 3); TUR = shape('M -132 -140 Q -138 -172 -110 -190 Q -70 -222 0 -224 Q 78 -224 112 -196 Q 130 -180 128 -140 Z', 4)
@rec(6, 1.1)
def P_HULL(A):
    A.cel(HULL, ARM, 4, 14, 6, 1.4); A.clip(HULL); A.fill(rect(-360, -104, 360, -50), ARM['deep'], .75); A.scuffs(HULL, 50, ARM['spec'], (2, 10), .5, .5); A.stroke('M -326 -124 L 346 -124', 1, I, .2, .2, op=.6); A.end(); A.ink(HULL, 2.2, I)
    g = shape('M -356 -106 L -330 -126 L 344 -126 L 356 -112 L 356 -100 L 330 -108 L -322 -108 L -350 -92 Z', 1); A.cel(g, ARM2, 1.6, 5); A.ink(g, 1.6, I)
    for i, x in enumerate((-262, -186, -110, 110, 186, 262)): g = rect(x-33, -158+(abs(x) > 200)*4, x+33, -127, 3); A.cel(g, ARM2 if i % 2 else ARM, 2, 7, 3, .9); A.ink(g, 1.4, I); A.stroke(f'M {x-26} -146 L {x+26} -146', .8, I, .3, .3); A.fill(rect(x-4, -149, x+4, -143), IRN['light']); A.ink(rect(x-4, -149, x+4, -143), .7, I)
    for i in range(5): g = shape(f'M {-318+i*66} -122 L {-258+i*66} -122 L {-264+i*66} -84 L {-312+i*66} -84 Z', 2); A.cel(g, dict(ARM2, base=hexmix(ARM2['base'], ARM2['shadow'], .25)), 1.6, 6); A.ink(g, 1.4, I); A.stroke(f'M {-308+i*66} -112 L {-268+i*66} -112', .7, I, .3, .3)
    g = circ(-334, -132, 11); A.cel(g, ALU, 1, 2); A.ink(g, 1.4, I); A.fill(circ(-336, -133, 6), '#fff3c0'); g = rect(302, -164, 350, -138, 8); htube(A, g, ARM2); A.ink(g, 1.4, I)
@rec(7, 1.1)
def P_TUR(A):
    g = rect(-40, -250, -8, -212, 3); A.cel(g, ARM2, 2, 5); A.ink(g, 1.4, I); A.fill(rect(-38, -244, -28, -226), '#7fd0e0'); A.ink(rect(-38, -244, -28, -226), .8, I)
    A.cel(TUR, ARM, 5, 20, 9, 1.8, dx=3); A.clip(TUR); A.scuffs(TUR, 30, ARM['spec'], (2, 10), .5, .5); A.stroke('M -130 -156 Q 0 -148 130 -156', 1, I, .3, .3, op=.6); A.end(); A.ink(TUR, 2.3, I)
    for i in range(5): x = -96+i*26; g = shape(f'M {x-13} {-184+i*1.5} L {x+11} {-188+i*1.2} L {x+13} -158 L {x-13} -156 Z', 2); A.cel(g, ARM2, 1.8, 6, 2); A.ink(g, 1.3, I)
    for i in range(4): g = rotate(rect(44+i*15, -196, 55+i*15, -170, 2), -28, origin=(50+i*15, -178)); htube(A, rect(44+i*15, -192, 55+i*15, -170, 2), IRN, False); A.ink(rect(44+i*15, -192, 55+i*15, -170, 2), 1.1, I)
    g = shape('M 22 -238 L 84 -238 L 90 -214 L 16 -214 Z', 3); A.cel(g, ARM2, 2, 6, 2); A.ink(g, 1.5, I); g = rect(98, -206, 150, -166, 4); A.cel(g, ARM2, 2, 8, 3); A.ink(g, 1.5, I); htube(A, rect(-60, -262, 40, -256), IRN); A.ink(rect(-60, -262, 40, -256), 1.2, I); g = rect(26, -270, 66, -250, 3); A.cel(g, IRN, 1.6, 5); A.ink(g, 1.4, I); A.stroke('M 46 -250 L 50 -236', 3, I, .8, .8)
    A.cv.save(); text(A.cv, '72', 124, -177, 26, '#fff6d8', 900, out=I, ow=3); A.cv.restore()
MUZ = -520; GP = (-112, -172)
@rec(8, 1.1)
def P_GUN(A):   # (0,0) - og'iz o'qi o'rnatilgan joy; chapga
    for x0, x1, r, p in ((-470, -20, 9.5, ARM), (-496, -468, 10.6, ARM2), (-330, -238, 15, ARM2)): htube(A, rect(x0, -r, x1, r, 1.5), p); A.ink(rect(x0, -r, x1, r, 1.5), 1.7, I)
    for x in (-440, -400, -360, -200, -150, -100): A.fill(rect(x, -10.6, x+7, 10.6), ARM2['shadow']); A.ink(rect(x, -10.6, x+7, 10.6), .9, I)
    g = shape('M -46 -18 L 14 -28 L 14 28 L -46 18 Z', 3); A.cel(g, ARM2, 2.4, 10, 4); A.ink(g, 1.8, I)
_TC = {}
def trackpoly(dy):
    k = tuple(round(v, 1) for v in dy)
    if k not in _TC:
        C = [IDL]+[(x, -WR-3+d, WR) for x, d in zip(WX, k)]+[SPR]+RET[::-1]; C.append(C[0]); _TC.clear(); _TC[k] = np.array(Polygon(UU([UU([Point(a[0], a[1]).buffer(a[2]+3, 10), Point(b[0], b[1]).buffer(b[2]+3, 10)]).convex_hull for a, b in zip(C, C[1:])]).exterior).exterior.coords)[::-1]
    return _TC[k]
def track(cv, off, dy=(0,)*6):
    q = trackpoly(dy); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; n = int(s[-1]/14.2); st = s[-1]/n; u = (np.arange(n)*st+off) % s[-1]; X, Y = np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1]); v = (u+2) % s[-1]; X2, Y2 = np.interp(v, s, q[:, 0]), np.interp(v, s, q[:, 1])
    for x, y, a in zip(X, Y, np.degrees(np.arctan2(Y2-Y, X2-X))): put(cv, P_LINK, x, y, a+180)
def tank(cv, t=0, off=0., dy=(0,)*6, body=(0, 0, 0), gun=0., rec=0., cut=None, inner=None, skirt=True):
    """off: yurgan yo'l (sm, chapga musbat); body: (dx, dy, burchak); gun: stvol burchagi (+ yuqoriga), korpusga nisbatan"""
    bx, by, br = body; r = -off/WR*57.3; cv.drawOval(skia.Rect.MakeLTRB(-350, -10, 360, 18), pt('#1a120a', .5, 0, 9))
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-330, -110, 330, 4)); cv.drawPath(pathof(rect(-300, -100, 300, -34, 20)), pt('#15120c')); cv.restore()
    for (x, y, _), p in ((IDL, P_IDL), (SPR, P_SPR)): put(cv, p, x, y, r*1.3)
    for x, y, q in RET: cv.drawCircle(x, y, q, pt(I)); cv.drawCircle(x, y, q-2.4, pt('#525c68'))
    for x, d in zip(WX, dy): put(cv, P_WHEEL, x, -WR-3+d, r)
    track(cv, off, dy); cv.save(); cv.translate(bx, by); cv.rotate(br, 0, -80); cv.save(); cv.translate(*GP); cv.rotate(gun); cv.translate(rec, 0); cv.drawPicture(P_GUN); cv.restore(); cv.drawPicture(P_HULL); cv.drawPicture(P_TUR)
    if cut and cut[2] > 1: cv.save(); cv.clipPath(pathof(UU([HULL, TUR]).buffer(1)), True); cv.clipPath(skia.Path().addCircle(*cut), True); inner(cv); cv.drawCircle(*cut, pt(I, 1, 9)); cv.drawCircle(cut[0], cut[1], cut[2]-3, pt('#ffd27a', 1, 3)); cv.restore()
    cv.restore()
# ---------- ichki kesma (rentgen)
def man(A, x, y, s, c, face=-1):
    """tankchi: dubulg'a, kombinezon"""
    q = lambda g: translate(sscale(g, s*face, s, origin=(0, 0)), x, y); C = dict(deep='#10202e', shadow='#1d3a50', base='#2f5a78', light='#5a8aa8', spec='#b9dcec') if c == 0 else dict(deep='#2c2010', shadow='#54401f', base='#86693a', light='#b8965c', spec='#f0d8a0') if c == 1 else dict(deep='#1c2a14', shadow='#34502a', base='#577d40', light='#86aa62', spec='#d2eca0')
    for g, p in ((shape('M -16 34 L 30 30 L 34 44 L -14 52 Z', 5), C), (shape('M -20 -2 Q 0 -12 18 0 L 20 44 L -22 46 Z', 6), C), (shape('M 6 8 L 40 20 L 38 30 L 4 24 Z', 4), C), (ell(1, -20, 14, 15), TANKER['skin'])): g = q(g); A.cel(g, p, 1.2, 4, 1.6); A.ink(g, 1.2, I)
    g = q(shape('M -17 -16 Q -20 -42 2 -42 Q 20 -40 17 -26 L 6 -26 L 4 -12 L -6 -6 Z', 2)); HB = dict(deep='#2e1a0c', shadow='#5a3819', base='#94602e', light='#cf9552', spec='#ffd9a0'); A.cel(g, HB, 1.4, 3.4); A.ink(g, 1.2, I); [A.stroke(np.array(q(LineString([(k, -41), (k-3, -24)])).coords), 1.6, HB['deep'], .5, .5) for k in (-10, -3, 4, 10)]; ea = q(ell(-5, -17, 7, 9)); A.cel(ea, HB, 1, 2.4); A.ink(ea, 1, I); go = q(rect(4, -36, 21, -29, 3)); A.fill(go, '#8fe0ea'); A.ink(go, 1, I); e = q(circ(9, -20, 2)); A.fill(e, I)
@rec(9, 1.)
def P_XRAY(A):
    H = UU([HULL, TUR]); A.fill(H, '#0d1a24'); W_ = H.difference(H.buffer(-9)); A.clip(H); [A.stroke(f'M {x} -260 L {x} -50', .35, '#2d5468', .5, .5) for x in range(-360, 360, 24)]; [A.stroke(f'M -360 {y} L 360 {y}', .35, '#2d5468', .5, .5) for y in range(-250, -50, 24)]; A.end(); A.fill(W_, '#6d8796'); A.clip(W_); [A.stroke(f'M {x} -250 L {x+120} -50', .8, '#26404e', .5, .5) for x in range(-480, 360, 8)]; A.end(); A.ink(W_, 1.7, I)
    g = shape('M 150 -128 L 308 -128 L 312 -76 L 150 -76 Z', 3); A.cel(g, IRN, 2, 9); A.ink(g, 1.4, I)
    for i in range(6): g = rect(160+i*24, -124, 178+i*24, -98, 2); A.cel(g, RED if i % 2 else dict(RED, base='#e07a3a'), 1.6, 5); A.ink(g, 1.1, I)
    A.stroke('M 154 -88 L 306 -88', 4, ALU['light'], .8, .8); A.fill(rect(-112, -96, 124, -76), '#2a3f4c'); A.ink(rect(-112, -96, 124, -76), 1.2, I)
    for i in range(11): x = -102+i*21; htube(A, rect(x, -93, x+17, -86), BRASS, False); htube(A, rect(x, -85, x+17, -79), RED, False); A.ink(rect(x, -93, x+17, -79), .8, I)
    A.fill(rect(-116, -100, 128, -96), ALU['base']); A.ink(rect(-116, -100, 128, -96), 1, I); g = rect(-104, -188, 30, -168, 2); htube(A, g, ALU); A.ink(g, 1.4, I); g = rect(-6, -194, 36, -162, 3); A.cel(g, IRN, 1.6, 6); A.ink(g, 1.3, I)
    man(A, -206, -108, .78, 1, -1); man(A, -48, -144, .86, 0, -1); man(A, 78, -146, .92, 2, -1)
MEN = [(-206, -118), (-48, -160), (78, -164)]
# ---------- V12 kesimi
def vtwin(cv, t, a, s=1.):
    """V dvigatel ko'ndalang kesimi: ikki porshen, tirsakli val. a - val burchagi (rad)"""
    cv.save(); cv.scale(s, s); body = UU([shape('M -150 40 Q -170 190 0 200 Q 170 190 150 40 Z', 10)]+[rotate(rect(-72, -330, 72, 0, 6), sg*30, origin=(0, 40)) for sg in (-1, 1)]); cel_(cv, body, IRN, I, 8, 1., 18, 8, 9); cv.drawCircle(0, 70, 108, pt(I)); cv.drawCircle(0, 70, 100, pt('#171c24')); R = 46; cx, cy = R*math.sin(a), 70-R*math.cos(a)
    for sg in (-1, 1):
        cv.save(); cv.rotate(sg*30, 0, 40); b = a-sg*math.radians(30); px = 0; L = 150; hx, hy = R*math.sin(b), 70-R*math.cos(b)
        g = rect(-54, -318, 54, 10); cv.drawPath(pathof(g), pt(I, 1, 10)); cv.drawPath(pathof(g), pt('#1b222c')); top = hy-math.sqrt(L*L-hx*hx)-34; ph = ((b+(math.pi*2 if sg > 0 else 0))/(4*math.pi)) % 1   # 4 takt
        fire = max(0, 1-ph/.22) if ph < .22 else 0
        if fire > 0: gasfill(cv, -53, 53, -317, top, t, 1, min(1, fire*1.6), 0, 26); cv.drawCircle(0, -300, 90*fire, pt('#ffd25a', .6*fire, 0, 22))
        elif .22 <= ph < .5: gasfill(cv, -53, 53, -317, top, t, .2, .45, 0, 18)
        cv.drawLine(0, top+34, hx, hy, pt(I, 1, 34)); cv.drawLine(0, top+34, hx, hy, pt('#8a97a4', 1, 23)); cv.drawLine(-4, top+34, hx-4, hy, pt('#e4edf0', 1, 6)); g = rect(-50, top, 50, top+62, 5); cel_(cv, g, ALU, I, 6, 1., 14, 6); [cv.drawLine(-50, top+12+9*i, 50, top+12+9*i, pt(I, 1, 3)) for i in range(3)]; cv.drawCircle(0, top+40, 10, pt(I))
        g = rect(-84, -352, 84, -314, 6); cel_(cv, g, dict(RED), I, 7, 1., 12, 5); [cv.drawCircle(x, -333, 7, pt(I)) for x in (-62, 62)]
        for v, x in (((.5, .75), -28), ((.75, 1.), 28)): o = 16*max(0, math.sin((ph-v[0])/.25*math.pi)) if v[0] < ph < v[1] else 0; cv.drawLine(x, -372+o, x, -318+o, pt(I, 1, 13)); cv.drawLine(x, -372+o, x, -318+o, pt('#dfe9ec', 1, 6)); cv.drawPath(pathof(shape(f'M {x-17} {-306+o} L {x+17} {-306+o} L {x+5} {-322+o} L {x-5} {-322+o} Z')), pt('#dfe9ec'))
        cv.restore()
    cv.save(); cv.rotate(math.degrees(a), 0, 70); cel_(cv, shape('M -30 0 Q 0 -14 30 0 L 40 80 Q 70 100 60 140 Q 0 176 -60 140 Q -70 100 -40 80 Z', 8), ALU, I, 7, 1., 12, 6); cv.restore(); cv.drawCircle(cx, cy, 24, pt(I)); cv.drawCircle(cx, cy, 17, pt('#cf9836')); cv.drawCircle(0, 70, 22, pt(I)); cv.drawCircle(0, 70, 15, pt('#e4edf0')); cv.restore()
# ---------- snaryad: sabot + bolador tir; uzunligi ~ 560
@rec(12, 2.2)
def P_DART(A):   # chapga uchadi, markaz (0,0)
    for sg in (-1, 1): g = shape(f'M 150 {sg*8} L 246 {sg*52} L 268 {sg*52} L 262 {sg*6} Z', 2); A.cel(g, IRN, 2, 7); A.ink(g, 1.4, I)
    g = shape('M -270 0 L -220 -13 L 262 -13 L 262 13 L -220 13 Z', 1.5); htube(A, g, IRN); A.ink(g, 1.6, I); g = shape('M -270 0 L -220 -13 L -196 -13 L -196 13 L -220 13 Z', 1); htube(A, g, BRASS, False); A.ink(g, 1.4, I); A.fill(rect(140, -5, 270, 5, 2), IRN['light']); A.ink(rect(140, -5, 270, 5, 2), 1, I); [A.stroke(f'M {x} -12 L {x} 12', .6, I, .3, .3) for x in range(-70, 90, 12)]
def _petal(A, sg): g = shape(f'M -96 {sg*13} L -128 {sg*60} L -70 {sg*62} L -44 {sg*34} L 40 {sg*36} L 66 {sg*64} L 104 {sg*64} L 92 {sg*13} Z', 4); A.cel(g, ALU, 4, 13, 5, 1.4); A.ink(g, 1.7, I); [A.stroke(f'M {x} {sg*14} L {x} {sg*24}', .8, I, .3, .3) for x in range(-70, 84, 12)]; h = rect(68, min(sg*58, sg*70), 98, max(sg*58, sg*70), 2); A.cel(h, RED, 1.5, 4); A.ink(h, 1.2, I)
P_PET = [rec(13, 2.2)(lambda A, sg=sg: _petal(A, sg)) for sg in (-1, 1)]
def shell(cv, op=0., t=0):
    """op: sabotning ochilishi"""
    cv.drawPicture(P_DART)
    for sg, p in zip((-1, 1), P_PET): put(cv, p, 260*op+60*op*op, sg*230*op, sg*-46*min(op, 1.6))
@rec(14, 1.6)
def P_CHG(A): g = rect(-120, -58, 120, 58, 10); htube(A, g, dict(deep='#4a2c12', shadow='#8a5a2a', base='#c68c4a', light='#eabf7c', spec='#fff0c6')); A.ink(g, 1.8, I); g = rect(86, -62, 132, 62, 5); htube(A, g, BRASS); A.ink(g, 1.7, I); [A.stroke(f'M {x} -56 L {x} 56', .8, I, .2, .2, op=.5) for x in (-60, 0, 50)]
# ---------- fon: dasht va Pomir
def ridge(A, y, a, c, hi, sh, n, seed, snow=0):
    rg = random.Random(seed); xs = np.linspace(-200, 1700, n); pk = [(x+rg.uniform(-30, 30), y-a*rg.uniform(.45, 1)*(1 if i % 2 else .45)) for i, x in enumerate(xs)]; g = Polygon(pk+[(1800, y+700), (-300, y+700)]); A.fill(g, c)
    for (x0, y0), (x1, y1), (x2, y2) in zip(pk, pk[1:], pk[2:]):
        if y1 < y0 and y1 < y2:
            A.fill(Polygon([(x1, y1), (x2, y2+30), (x2-30, y+260), (x1+8, y+200), (x1-12, y1+a*.45), (x1+14, y1+a*.2)]).intersection(g), sh)
            if snow: d = a*.34; A.fill(Polygon([(x1, y1-3), (x1+(x2-x1)*.42, y1+(y2-y1)*.42), (x1+30, y1+d*.8), (x1+10, y1+d*1.3), (x1-14, y1+d*.7), (x1-34, y1+d*1.15), (x1+(x0-x1)*.42, y1+(y0-y1)*.42)]).buffer(0), '#f6f4ea'); A.fill(Polygon([(x1, y1-3), (x1+(x2-x1)*.42, y1+(y2-y1)*.42), (x1+30, y1+d*.8), (x1+12, y1+d*.4)]).buffer(0), '#b7cbd8')
    A.stroke(np.array(pk), .8, '#3c4a5c', .4, .4, op=.5)
@rec(31, 4.)
def SKY(A):
    for i in range(100): A.fill(rect(-300, -100+i*13, 1800, -84+i*13), hexmix('#2f8fb0', '#ffe3b0', min(1, i/86)**1.25))
    A.fill(circ(1010, 560, 74), '#fff8dc'); A.cv.drawCircle(1010, 560, 200, pt('#fff0c0', .6, 0, 70)); rg = random.Random(3)
    for x, y, s in ((250, 420, 1.2), (820, 330, .9), (1250, 700, .8), (520, 640, .7), (30, 720, .9)): L = [(x+rg.uniform(-150, 150)*s, y+rg.uniform(-22, 22)*s, rg.uniform(26, 62)*s) for _ in range(16)]; g = UU([Point(*q[:2]).buffer(q[2]) for q in L]).difference(rect(x-400, y+24*s, x+400, y+300)); A.fill(g, '#e9dcc0'); A.fill(translate(g, -4, -12).intersection(g), '#fffaea')
@rec(32, 4.)
def MNT(A): ridge(A, 1010, 420, '#8ea9bd', 0, '#6d8aa3', 11, 5, 1); A.cv.drawRect(skia.Rect.MakeLTRB(-300, 960, 1800, 1200), pt('#ffe3b0', .55, 0, 50)); ridge(A, 1130, 230, '#a88f74', 0, '#86705c', 13, 9); ridge(A, 1190, 120, '#b98f56', 0, '#987243', 17, 12); A.fill(rect(-300, 1180, 1800, 2400), '#c99a54')
BW, BH = 1400, 2100
def _r(p, b=0): return raster(p, BW, BH, 1, b)
ISKY, IMNT = _r(SKY), _r(MNT); BSKY, BMNT = _r(SKY, 9), _r(MNT, 9)
def land(cv, t, off=0., gy=1330, z=1., blur=False, sx=0, sy=0, mud=0., px=0):
    """dasht: off - yurgan yo'l (piksel), gy - yer chizig'i"""
    a, b = (BSKY, BMNT) if blur else (ISKY, IMNT); cv.save(); cv.translate(sx*.3, sy*.3); layer(cv, a, BW, BH, 0, max(-300, min(60, gy-1330)), 1.06+(z-1)*.2); layer(cv, b, BW, BH, 90*math.sin(off*.0004)+px, (gy-1330)+16, 1+(z-1)*.4); cv.restore(); cv.save(); cv.translate(sx, sy); G0 = ('#d8a85e', '#6b4a2c')[0]; c0 = hexmix('#d3a159', '#7a5636', mud); cv.drawRect(skia.Rect.MakeLTRB(-60, gy-14, 1140, 2000), pt(c0)); cv.drawRect(skia.Rect.MakeLTRB(-60, gy-14, 1140, gy-4), pt(hexmix('#f3cd86', '#a67c50', mud)))
    for i in range(70):
        d = rnd(i, 2); y = gy+6+(1950-gy)*d**1.3; k = .7+1.5*d; x = (rnd(i, 1)*1400+off*k) % 1400-160
        if i % 5 == 0: g = [(x+q*(26+20*rnd(i, 3))*k, y+p*13*k) for q, p in ((-1, .4), (-.7, -.5), (-.1, -1), (.6, -.7), (1, .3), (.3, .8))]; P = pathof(soft(Polygon(g), 3)); cv.drawPath(P, pt(I, 1, 6*k)); cv.drawPath(P, pt('#8f7a5c')); cv.save(); cv.clipPath(P, True); cv.drawCircle(x-12*k, y-10*k, 17*k, pt('#c9b48c')); cv.restore()
        elif i % 5 < 3 and mud < .5: [tap(cv, bez((x+j*7*k, y), (x+j*8*k, y-16*k), (x+j*14*k+4*math.sin(t*2+i), y-(26+12*rnd(i, j+5))*k)), 5*k, ('#6b6a30', '#8f8a3e', '#b0a552')[abs(j)], 1, .9, .02, .2) for j in (-2, -1, 0, 1, 2)]
        else: cv.drawOval(skia.Rect.MakeXYWH(x, y, 90*k, 9*k), pt(hexmix('#b5823f', '#543a22', mud), .7))
    cv.restore()
def dust(cv, x, y, t, s=1., n=7, v=(70, -26), pal=('#b98f56', '#e2bd84', '#fbe6b8')):
    for i in range(n): f = (t*.9+i/n) % 1; blob(cv, [(x+v[0]*s*f*3+(rnd(i, k)-.5)*70*s*f, y+v[1]*s*f*3*(rnd(i, k+4)), (10+34*f)*s*(.6+.7*rnd(i, k+8))) for k in range(4)], pal, None, 1, a=.75*(1-f))
def rolling(t, spd, bump=1.):
    """yurayotgan tank: g'ildirak va korpus tebranishi"""
    dy = [-bump*7*max(0, math.sin(t*spd/46+x*.021))**2 for x in WX]; return dy, (0, -bump*2.6*math.sin(t*spd/60), bump*1.1*math.sin(t*spd/75+1))
if __name__ == '__main__':
    s = skia.Surface(W, H); cv = s.getCanvas(); land(cv, 1, 200); cv.save(); cv.translate(640, 1330); cv.scale(1.15, 1.15); tank(cv, 1, 30, gun=2, cut=(0, -120, 0)); cv.restore(); cv.save(); cv.translate(560, 700); cv.scale(1.3, 1.3); tank(cv, 1, 30, cut=(0, -120, 500), inner=lambda c: c.drawPicture(P_XRAY)); cv.restore(); cv.save(); cv.translate(260, 1680); vtwin(cv, 1, .5, .55); cv.restore(); cv.save(); cv.translate(760, 1600); cv.scale(.9, .9); shell(cv, .0); cv.translate(0, 180); cv.drawPicture(P_CHG); cv.restore()
    cv2.imwrite(sys.argv[1], cv2.resize(post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0), (900, 1600), interpolation=cv2.INTER_AREA))
