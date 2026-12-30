"""Colt Single Action Army: yon ko'rinish (og'zi chapda), kesma, baraban, fon (shom paytidagi kovboy shaharchasi). 1 u = 0.4 mm; baraban o'qi y=0, stvol o'qi y=-29."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from arm2d import *
from arm2d import _cel as cel_
ST = COWBOY; I = '#1c0d12'
BLU = dict(deep='#0e1626', shadow='#1f3150', base='#3a5479', light='#6f92b8', spec='#e2f3fb'); NIK = dict(deep='#4a3a40', shadow='#83757a', base='#bdb2ab', light='#ece4d6', spec='#ffffff'); IVO = dict(deep='#7a5230', shadow='#c29a66', base='#f0dcb0', light='#fff6dd', spec='#ffffff')
BRASS = dict(deep='#4e2f0c', shadow='#94601c', base='#d9a23c', light='#f6d272', spec='#fff6cc'); LEAD = dict(deep='#2c2f38', shadow='#555b66', base='#8b929b', light='#c2c8cc', spec='#f8fbf8'); COPP = dict(deep='#5a200e', shadow='#97421f', base='#d5713a', light='#f7a867', spec='#ffe0b8'); RED = dict(deep='#4f0f0c', shadow='#8f221a', base='#cf3a2a', light='#f27a54', spec='#ffd0b0'); GRN = dict(deep='#0f3a2c', shadow='#1c6a4c', base='#33a873', light='#7fdca4', spec='#e0ffe8'); TEA = dict(deep='#0e3440', shadow='#1b5e70', base='#339ab0', light='#7fd6e0', spec='#e6fdff')
def htube(A, g, p, sp=True):
    x0, y0, x1, y1 = g.bounds; h = y1-y0; A.fill(g, p['base']); A.clip(g); A.fill(rect(x0-3, y0+h*.60, x1+3, y1+3), p['shadow']); A.fill(rect(x0-3, y0+h*.84, x1+3, y1+3), p['deep']); A.fill(rect(x0-3, y0-3, x1+3, y0+h*.13), p['shadow']); A.fill(rect(x0-3, y0+h*.18, x1+3, y0+h*.42), p['light'])
    if sp: A.stroke(f'M {x0+(x1-x0)*.04} {y0+h*.29} L {x0+(x1-x0)*.82} {y0+h*.29}', h*.10/A.u, p['spec'], .2, .2)
    A.end()
BY = -29; HP = (158, 40); HAM = 38.
def flour(A, x, y, s, a, c, c2, sg=1):
    """o'yma naqsh: spiral novda"""
    for k in range(3): q = np.array([[x+s*(10+k*9)*math.cos(u+a)*(1-u*.12)*1.0, y+sg*s*(10+k*9)*math.sin(u+a)*(1-u*.12)] for u in np.linspace(0, 4.4, 26)]); A.stroke(q, .75*s, c, .3, .2, op=.75); A.stroke(q+[.7, .8], .4*s, c2, .3, .2, op=.7)
@rec(2, .8)
def P_BARREL(A):
    g = rect(-306, BY-21, -4, BY+21, 2); htube(A, g, BLU); A.ink(g, 1.9, I); g = rect(-309, BY-19, -302, BY+19, 2); htube(A, g, BLU, False); A.ink(g, 1.3, I); g = shape(f'M -298 {BY-20} Q -290 {BY-40} -276 {BY-41} Q -266 {BY-38} -254 {BY-20} Z', 1.5); A.cel(g, BLU, 1.6, 4); A.ink(g, 1.5, I)
    g = rect(-250, BY+20, -14, BY+42, 8); htube(A, g, BLU); A.ink(g, 1.7, I); g = shape(f'M -236 {BY+34} Q -238 {BY+58} -220 {BY+58} Q -204 {BY+57} -206 {BY+36} Z', 2); A.cel(g, NIK, 1.4, 5); A.ink(g, 1.4, I); A.fill(rect(-196, BY+28, -40, BY+33, 2), BLU['deep'])
FR = shape('M -36 -58 L -30 -66 L 118 -68 Q 140 -66 146 -46 L 152 -30 Q 166 -20 178 0 Q 196 18 190 34 L 172 70 L 160 78 L 30 78 L -18 66 Q -34 60 -36 40 Z', 4); WIN = rect(-15, -54, 107, 57, 2)
GRIP = shape('M 172 6 Q 192 8 204 26 Q 226 66 238 120 Q 252 176 266 214 Q 272 236 254 246 Q 224 262 184 252 Q 172 248 174 234 Q 184 170 160 118 Q 150 96 152 74 Z', 4)
@rec(3, .8)
def P_FRAME(A):
    g = FR.difference(WIN); A.cel(g, NIK, 3, 9, 4, 1.2); A.clip(g); flour(A, 130, 20, 1.0, .5, NIK['deep'], NIK['spec']); flour(A, -20, 10, .7, 2, NIK['deep'], NIK['spec'], -1); [flour(A, x, 68, .32, i, NIK['deep'], NIK['spec'], (-1)**i) for i, x in enumerate(range(10, 110, 22))]; flour(A, 150, 56, .6, 3, NIK['deep'], NIK['spec'], -1); A.end(); A.ink(FR, 2.1, I); A.ink(WIN, 1.6, I)
    for x, y in ((-18, 48), (122, 60), (160, 40)): A.cel(circ(x, y, 6), BLU, .8, 1.6); A.ink(circ(x, y, 6), 1.1, I); A.stroke(f'M {x-4} {y-2} L {x+4} {y+2}', .9, I)
    g = shape('M 106 -46 Q 128 -50 134 -20 Q 138 20 124 44 L 106 46 Z', 3); A.cel(g, NIK, 2.4, 7, 3); A.ink(g, 1.6, I); flour(A, 119, 2, .42, 1, NIK['deep'], NIK['spec'])
@rec(15, .8)
def P_STUB(A): g = rect(-16, BY-20, -5, BY+20, 1); htube(A, g, BLU, False); A.ink(g, 1.4, I); A.fill(rect(-15, -5, 0, 5), NIK['base']); A.fill(rect(-15, -4, 0, -1), NIK['spec'])
@rec(4, .8)
def P_GRIP(A):
    A.cel(GRIP, BRASS, 3, 9, 4); A.ink(GRIP, 2.1, I); g = GRIP.buffer(-9); A.cel(g, IVO, 4, 12, 5, 1.4); A.clip(g); [A.stroke(f'M {165+i*13} 40 Q {196+i*11} 130 {190+i*12} 250', .6, IVO['shadow'], .2, .2, op=.7) for i in range(7)]; A.end(); A.ink(g, 1.4, I); A.fill(circ(212, 122, 15), IVO['shadow']); A.ink(circ(212, 122, 15), 1.1, I); s_ = Polygon([(212+r*math.cos(a), 122+r*math.sin(a)) for i in range(10) for a, r in [(i*math.pi/5-math.pi/2, 12 if i % 2 == 0 else 5)]]); A.cel(s_, BRASS, .8, 2); A.ink(s_, .9, I)
@rec(5, .8)
def P_GUARD(A): g = shape('M 70 76 L 166 76 L 170 90 Q 172 146 122 148 Q 72 146 70 90 Z', 3).difference(shape('M 80 80 L 158 80 Q 162 138 122 139 Q 82 138 80 90 Z', 3)); A.cel(g, BRASS, 1.6, 3); A.ink(g, 1.7, I)
@rec(6, .8)
def P_TRIG(A): g = shape('M -7 -6 L 9 -6 Q 8 22 -9 47 Q -14 50 -13 42 Q -4 20 -7 -6 Z', 2); A.cel(g, NIK, 1.2, 3); A.ink(g, 1.5, I)
@rec(7, .8)
def P_HAM(A):   # (0,0) = o'q; old tomoni chapda
    pin = shape('M -40 -74 L -55 -70 L -55 -67 L -40 -61 Z', .6); A.cel(pin, NIK, .6, 2); A.ink(pin, 1.3, I); g = shape('M -40 -80 L -40 -52 L -20 -42 Q -18 -20 -20 8 Q -16 30 0 32 Q 20 30 21 6 Q 20 -30 4 -58 Q 6 -74 24 -84 L 52 -100 Q 58 -110 48 -112 Q 20 -112 2 -98 Q -14 -86 -40 -80 Z', 2.5); A.cel(g, NIK, 2.4, 7, 3); A.ink(g, 1.9, I); [A.stroke(f'M {22+i*6} {-105+i*.5} L {27+i*6} {-99+i*-.6}', 1, I, .4, .4) for i in range(5)]; flour(A, 0, -20, .5, 1, NIK['deep'], NIK['spec']); A.cel(circ(0, 0, 7), BLU, .8, 2); A.ink(circ(0, 0, 7), 1.2, I)
@rec(8, .7)
def P_CART(A):   # patron: (0,0) = gardish orqasi, chapga
    g = shape('M -78 -13 L -88 -13 Q -98 -11 -103 -5 L -103 5 Q -98 11 -88 13 L -78 13 Z', 2); A.cel(g, LEAD, 2, 6, 3); A.ink(g, 1.5, I); g = rect(-82, -14.5, -5, 14.5, 1.5); htube(A, g, BRASS); A.ink(g, 1.6, I); g = rect(-5.5, -17, 0, 17, 1); htube(A, g, BRASS, False); A.ink(g, 1.3, I); A.stroke('M -72 -14 L -72 14', .7, I, .2, .2, op=.6)
@rec(9, .7)
def P_CCUT(A):   # patron kesimi: gilza, kapsyul; borut alohida
    g = shape('M -78 -13 L -88 -13 Q -98 -11 -103 -5 L -103 5 Q -98 11 -88 13 L -66 13 L -66 -13 Z', 2); A.cel(g, LEAD, 2, 6, 3); A.ink(g, 1.4, I)
@rec(10, .7)
def P_CASEC(A):
    g = UU([rect(-82, -14.5, -5, 14.5), rect(-5.5, -17, 0, 17)]).difference(rect(-83, -11.5, -12, 11.5)).difference(rect(-13, -2, -6, 2)).difference(rect(-7, -5.5, 1, 5.5)); A.cel(g, BRASS, 1, 2.4); A.ink(g, 1.3, I); h = rect(-6.5, -5.2, .3, 5.2, 1); A.cel(h, COPP, .8, 2); A.ink(h, 1.1, I)
def cyl(cv, ang, load=(1,)*6, spin=0.):
    """baraban yondan; ang - gradus. O'yiqlar y=R*sin"""
    g = rect(0, -52, 102, 52, 4); P = pathof(g); cv.drawPath(P, pt(I, 1, 7)); 
    for i in range(6):
        a = math.radians(ang+60*i-90); y = 29*math.sin(a)
        if load[i]: cv.drawRect(skia.Rect.MakeLTRB(98, y-17, 107, y+17), pt(I)); cv.drawRect(skia.Rect.MakeLTRB(98, y-15, 105.5, y+15), pt('#d9a23c')); cv.drawRect(skia.Rect.MakeLTRB(98, y-9, 105.5, y-3), pt('#fff6cc'))
    cv.save(); cv.clipPath(P, True); cv.drawPath(P, pt(BLU['base'])); [cv.drawRect(skia.Rect.MakeLTRB(-2, y0, 104, y1), pt(c, a)) for y0, y1, c, a in ((-54, -45, BLU['shadow'], 1), (-40, -14, BLU['light'], 1), (-33, -26, BLU['spec'], .9), (18, 40, BLU['shadow'], 1), (38, 54, BLU['deep'], 1))]
    for i in range(6):
        a = math.radians(ang+60*i-60); c = math.cos(a)
        if c > .06: y = round(52*math.sin(a), 3)+0.; h = round(15*c+1, 3); f = shape(f'M -4 {y-h} L 48 {y-h} Q 66 {y-h*.8} 68 {y} Q 66 {y+h*.8} 48 {y+h} L -4 {y+h} Z', 1); q = pathof(f); cv.drawPath(q, pt(I, 1, 4)); cv.drawPath(q, pt(BLU['deep'])); cv.save(); cv.clipPath(q, True); cv.drawRect(skia.Rect.MakeLTRB(-4, y+h*.1, 70, y+h*.8), pt(BLU['light'], .85)); cv.drawRect(skia.Rect.MakeLTRB(-4, y+h*.35, 70, y+h*.55), pt(BLU['spec'], .8)); cv.restore()
        a = math.radians(ang+60*i-90); c = math.cos(a)
        if c > .1: y = 52*math.sin(a); cv.drawRoundRect(skia.Rect.MakeLTRB(78, y-6*c, 90, y+6*c), 2, 2, pt(I)); cv.drawRect(skia.Rect.MakeLTRB(80, y+2*c, 89, y+5*c), pt(BLU['light']))
    if spin: [cv.drawRect(skia.Rect.MakeLTRB(0, -50+100*rnd(i, int(ang)), 102, -47+100*rnd(i, int(ang))), pt('#ffffff', .4*spin)) for i in range(9)]
    cv.restore(); cv.drawLine(94, -51, 94, 51, pt(I, .8, 2))
def powder(cv, x0, x1, y, r, burn, t):
    """borut donalari; burn 0..1 o'ngdan chapga yonadi"""
    xb = x1-(x1-x0)*burn; cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x0, y-r, x1, y+r)); cv.drawRect(skia.Rect.MakeLTRB(x0, y-r, xb, y+r), pt('#2b2d35'))
    for i in range(60):
        x = x0+(x1-x0)*rnd(i, 1)
        if x < xb: yy = y-r+2*r*rnd(i, 2); cv.drawCircle(x, yy, 2.6, pt('#0c0d12')); cv.drawCircle(x-.4, yy-.6, 1.7, pt(('#5a5f6b', '#7b808b', '#474b56')[i % 3]))
    if burn > 0: gasfill(cv, xb, x1, y-r, y+r, t, 1, 1, -20, 22)
    cv.restore()
def cylcut(cv, load=(1,)*6, o=None, t=0):
    """kesma: tepadagi va pastdagi xona. o: bul (o'q siljishi), burn, gas"""
    o = o or {}; g = rect(0, -52, 102, 52, 3); cv.drawPath(pathof(g), pt(I, 1, 7)); cv.drawPath(pathof(g), pt('#56729a')); cv.save(); cv.clipPath(pathof(g), True); [cv.drawLine(x, 54, x+60, -54, pt('#22395a', 1, 2.2)) for x in range(-70, 110, 9)]; cv.restore(); cv.drawRect(skia.Rect.MakeLTRB(-2, -6, 104, 6), pt(I)); cv.drawRect(skia.Rect.MakeLTRB(-2, -4, 104, 4), pt('#bdb2ab')); cv.drawRect(skia.Rect.MakeLTRB(-2, -3, 104, -1), pt('#ffffff', .8))
    for y, l, top in ((BY, load[0], 1), (29, load[3], 0)):
        cv.drawRect(skia.Rect.MakeLTRB(-1, y-16, 103, y+16), pt(I)); cv.drawRect(skia.Rect.MakeLTRB(-1, y-14.5, 103, y+14.5), pt('#1a1f2b'))
        if not l: continue
        b = o.get('burn', 0) if top else 0; bul = o.get('bul', 0) if top else 0
        if b >= 1 and o.get('gas', 1): cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-1, y-14, 103, y+14)); gasfill(cv, -1, 96, y-13, y+13, t, o.get('hot', 1), o.get('ga', 1), -30, 26); cv.restore()
        elif b < 1: powder(cv, 40, 92, y, 11.5, b, t)
        if bul < 90: put(cv, P_CCUT, 106-bul, y)
        put(cv, P_CASEC, 106, y)
SEC = UU([shape('M 108 -40 L 146 -40 Q 176 -14 182 14 L 182 34 L 164 74 L 74 74 L 74 60 L 108 60 Z', 3), GRIP.buffer(-10)])
@rec(11, .8)
def P_SEC(A):   # kesilgan korpus
    A.fill(SEC, '#1d1722'); A.clip(SEC); A.fill(translate(SEC, 5, 7).intersection(SEC), '#2b2230'); A.end(); w = SEC.buffer(5).difference(SEC); A.fill(w, '#cfc4ba'); A.clip(w); [A.stroke(f'M {x} -60 L {x+320} 260', .7, '#6d5d62', .5, .5) for x in range(-200, 300, 8)]; A.end(); A.ink(SEC.buffer(5), 1.4, I); A.ink(SEC, 1.4, I)
def mech(cv, ham=0., trig=0., bolt=1., heat=0., hl=None):
    """kesmadagi mexanizm. hl: 'spring'|'hand'|'bolt'|'trig' - yoritiladigan qism"""
    a = math.radians(ham*HAM); R = lambda x, y: (HP[0]+x*math.cos(a)-y*math.sin(a), HP[1]+x*math.sin(a)+y*math.cos(a)); on = lambda k, p: p if hl in (None, k) else dict(deep='#2a2730', shadow='#454049', base='#6a646c', light='#8f8990', spec='#c9c4c4')
    # plastinka prujina
    r = R(20, 15); p = on('spring', RED); q = [(192, 238), (212, 190), (214-7*ham, 128+4*ham), (200+3*ham, 80+16*ham), (r[0], r[1])]; q = np.array(q, float); u = np.linspace(0, 1, 5); v = np.linspace(0, 1, 26); L = np.c_[PCH(u, q[:, 0])(v), PCH(u, q[:, 1])(v)]; pa = skia.Path(); pa.moveTo(*map(float, L[0])); [pa.lineTo(*map(float, c)) for c in L[1:]]; [cv.drawPath(pa, pt(c, 1, w)) for c, w in ((I, 15), (hexmix(p['base'], '#ffb23e', heat), 9))]; cv.save(); cv.translate(-1.6, -1); cv.drawPath(pa, pt(p['spec'], .9, 2.2)); cv.restore(); cv.drawCircle(192, 238, 8, pt(I)); cv.drawCircle(192, 238, 5, pt('#bdb2ab'))
    # tepki
    cv.save(); cv.translate(134, 84); cv.rotate(trig*16); put(cv, P_TRIG); g = shape('M -6 0 L 8 0 L 14 -20 L 6 -22 Z', 1); cel_(cv, g, on('trig', TEA), I, 3, 1., 3, 1.6); cv.restore()
    # qulfak
    dy = 11*(1-bolt); g = shape(f'M 78 {56+dy} L 90 {56+dy} L 91 {68+dy} L 124 74 L 124 82 L 84 {80+dy} L 77 {74+dy} Z', 1); cel_(cv, g, on('bolt', GRN), I, 3.2, 1., 3.4, 1.8)
    b = R(-26, 8); y0 = b[1]-62; g = shape(f'M {b[0]-6} {b[1]+6} L {b[0]+6} {b[1]+6} L {b[0]+3} {y0+22} L 113 {y0} L 106 {y0-1} L 108 {y0+12} Z', 1); put(cv, P_HAM, *HP, ham*HAM); cel_(cv, g, on('hand', TEA), I, 3.2, 1., 4, 2); cv.drawCircle(*b, 4.4, pt(I)); cv.drawCircle(*b, 2.6, pt('#ffd27a'))
def colt(cv, t=0, ang=0., ham=0., trig=0., load=(1,)*6, cut=False, hl=None, bolt=1., o=None, cy=(0, 0, 1), spin=0., heat=0., nocyl=False):
    """cy: baraban siljishi (dx, dy, masshtab)"""
    o = o or {}; put(cv, P_BARREL)
    if not cut: put(cv, P_HAM, *HP, ham*HAM)
    cv.save(); cv.translate(134, 84); cv.rotate(trig*16); put(cv, P_TRIG) if not cut else None; cv.restore(); cv.drawPath(pathof(WIN), pt('#160d14')); put(cv, P_FRAME); put(cv, P_STUB)
    if not nocyl and cy == (0, 0, 1):
        cylcut(cv, load, o, t) if cut else cyl(cv, ang, load, spin)
    put(cv, P_GRIP); put(cv, P_GUARD)
    if cut:
        # stvol kesimi
        g = rect(-306, BY-21, -4, BY+21, 2); cv.save(); cv.clipPath(pathof(g), True); cv.drawPath(pathof(g), pt('#56729a')); [cv.drawLine(x, BY+24, x+44, BY-24, pt('#22395a', 1, 2.2)) for x in range(-350, 0, 9)]; cv.drawRect(skia.Rect.MakeLTRB(-310, BY-14, 0, BY+14), pt(I)); cv.drawRect(skia.Rect.MakeLTRB(-310, BY-12.5, 0, BY+12.5), pt('#1a1f2b')); [cv.drawLine(x, BY+12, x+22, BY-12, pt('#35425a', 1, 2)) for x in range(-330, 0, 22)]; b = o.get('bul', 0)
        if b > 100: gasfill(cv, max(-310, 6-b), -2, BY-12, BY+12, t, o.get('hot', 1), o.get('ga', 1), -40, 40) if o.get('ga', 1) > .02 else None; put(cv, P_CCUT, 106-b, BY) if b < 420 else None
        cv.restore(); cv.drawPath(pathof(g), pt(I, 1, 3)); put(cv, P_SEC); mech(cv, ham, trig, bolt, heat, hl)
    if cy != (0, 0, 1) and not nocyl: cv.save(); cv.translate(51+cy[0], cy[1]); cv.scale(cy[2], cy[2]); cv.translate(-51, 0); cyl(cv, ang, load, spin); cv.restore()
def face(cv, ang, load, R=52., prim=(0,)*6, blurk=0., gold=None):
    """baraban orqadan. load[i]: 1 - patron; tepadagi xona i=0 (ang=0)"""
    k = R/52; cv.save(); cv.scale(k, k); cv.rotate(ang); g = circ(0, 0, 52); [g := g.difference(Point(60*math.sin(a), -60*math.cos(a)).buffer(16, 16)) for a in [math.radians(30+60*i) for i in range(6)]]; g = g.buffer(-1.5).buffer(1.5); cv.save(); cv.rotate(-ang); cv.drawCircle(1, 5, 52, pt('#000000', .3, 0, 5)); cv.restore(); P = pathof(g); cv.drawPath(P, pt(I, 1, 5)); cv.drawPath(P, pt(BLU['base'])); cv.save(); cv.clipPath(P, True); cv.rotate(-ang); cv.drawCircle(-16, -22, 40, pt(BLU['light'], .55, 0, 12)); cv.drawCircle(26, 32, 34, pt(BLU['deep'], .7, 0, 12)); cv.restore(); cv.drawPath(pathof(g.buffer(-3)), pt(BLU['spec'], .35, 1))
    for i in range(6):
        a = math.radians(60*i); x, y = 29*math.sin(a), -29*math.cos(a); cv.drawCircle(x, y, 13.4, pt(I)); 
        if load[i] > 0:
            cv.save(); cv.translate(x, y); cv.rotate(-ang-0); s = load[i]; cv.scale(s, s); [cv.drawCircle(dx, dy, r, pt(c)) for dx, dy, r, c in ((0, 0, 12.6, I), (0, 0, 11.6, BRASS['shadow']), (-.6, -.8, 10.9, BRASS['base']), (-1.2, -1.6, 8.8, BRASS['light']), (0, 0, 8.2, BRASS['base']), (0, 0, 5.4, I), (0, 0, 4.6, COPP['base']), (-.8, -1, 2.4, COPP['spec']))]
            if prim[i]: cv.drawCircle(0, 0, 1.8, pt(I))
            cv.restore()
        else: cv.drawCircle(x, y, 12, pt('#0a0a10')); cv.drawArc(skia.Rect.MakeLTRB(x-11, y-11, x+11, y+11), 20-ang, 130, False, pt(BLU['light'], .8, 1.6)); (cv.drawCircle(x, y, 14.6, pt(gold, 1, 2.6)) if gold else None)
    tooth = Polygon([(r*math.sin(b), -r*math.cos(b)) for i in range(6) for b, r in ((math.radians(60*i-26), 13.5), (math.radians(60*i+26), 7.5))]); cel_(cv, soft(tooth, .6), NIK, I, 1.8, 1., 2.6, 1.2); cv.drawCircle(0, 0, 4, pt(I)); cv.drawCircle(0, 0, 2.8, pt(BLU['light'])); cv.restore()
# ---------- fon: shom, g'arbiy shaharcha
@rec(31, 4.)
def SKY(A):
    for i in range(100): u = i/99; c = hexmix('#3a1f4a', '#c0403c', min(1, u/.42)) if u < .42 else hexmix('#c0403c', '#ffb04a', min(1, (u-.42)/.4)); A.fill(rect(-300, -100+i*14, 1800, -83+i*14), c)
    A.cv.drawCircle(700, 860, 420, pt('#ffcf6a', .55, 0, 110)); A.fill(circ(700, 860, 210), '#ffe79a'); A.fill(circ(692, 850, 190), '#fff4c4'); rg = random.Random(4)
    for y, x0, x1, h in ((420, -80, 620, 26), (520, 560, 1500, 30), (650, -200, 520, 22), (760, 820, 1600, 20), (300, 700, 1300, 18)): g = UU([ell(x0+(x1-x0)*rg.random(), y+rg.uniform(-10, 10), (x1-x0)*rg.uniform(.16, .4), h*rg.uniform(.35, .8)) for _ in range(7)]); A.fill(g, '#7d2b4a', .85); A.fill(translate(g, 6, 10).intersection(g), '#f0784a', .85)
@rec(32, 4.)
def MES(A):
    for x, y, w, h, c, d in ((60, 1130, 420, 330, '#8c2f3c', '#6a2036'), (1130, 1130, 520, 400, '#8c2f3c', '#6a2036'), (560, 1140, 190, 210, '#a23c3c', '#7c2838')):
        g = shape(f'M {x-w*.62} {y+60} L {x-w*.46} {y-h*.36} L {x-w*.38} {y-h*.42} L {x-w*.34} {y-h} L {x+w*.30} {y-h*.97} L {x+w*.36} {y-h*.45} L {x+w*.48} {y-h*.34} L {x+w*.62} {y+60} Z', 6); A.fill(g, c); A.clip(g); [A.fill(rect(x-w, y-h*k, x+w, y-h*k+14), d, .6) for k in (.9, .74, .55, .3, .12)]; A.fill(Polygon([(x-w*.4, y-h*1.1), (x-w*.12, y-h*1.1), (x-w*.02, y+80), (x-w*.7, y+80)]), d, .75); A.end(); A.stroke(np.array(g.exterior.coords), .8, '#3f1428', .4, .4, op=.6)
    A.cv.drawRect(skia.Rect.MakeLTRB(-300, 1050, 1800, 1200), pt('#ffb04a', .4, 0, 40)); A.fill(rect(-300, 1140, 1800, 2400), '#b4552e')
def plank(A, g, p, n=9, vert=False):
    A.cel(g, p, 3, 10, 5); A.clip(g); x0, y0, x1, y1 = g.bounds; [A.stroke((f'M {x0} {y0+(y1-y0)*i/n} L {x1} {y0+(y1-y0)*i/n}' if not vert else f'M {x0+(x1-x0)*i/n} {y0} L {x0+(x1-x0)*i/n} {y1}'), .9, p['deep'], .3, .3) for i in range(1, n)]; A.end(); A.ink(g, 1.5, I)
W1 = dict(deep='#2c1018', shadow='#532028', base='#83382f', light='#b75e3c', spec='#ffb878'); W2 = dict(deep='#26141e', shadow='#472434', base='#6b3a44', light='#9a5a52', spec='#ffc49a')
@rec(33, 3.)
def TOWN(A):
    A.fill(rect(-300, 1236, 1800, 2400), '#9a4528'); [A.fill(ell(200+k*260, 1262+k*22, 260, 9), '#c26a38', .7) for k in range(5)]
    # salun chapda
    plank(A, rect(-190, 640, 458, 1240), W1, 15); plank(A, shape('M -210 560 L 230 560 L 230 500 L 340 500 L 340 560 L 482 560 L 482 700 L -210 700 Z', 3), W2, 5); A.cv.save(); text(A.cv, 'SALOON', 296, 652, 72, '#ffd98a', 900, out=I, ow=9); A.cv.restore()
    for x in (200, 360): g = rect(x-42, 770, x+42, 900, 4); A.fill(g, '#ffd07a'); A.cv.drawCircle(x, 835, 90, pt('#ffc860', .35, 0, 34)); A.ink(g, 2, I); A.stroke(f'M {x} 770 L {x} 900', 1.6, I, .8, .8); A.stroke(f'M {x-42} 835 L {x+42} 835', 1.6, I, .8, .8)
    g = shape('M -230 930 L 500 930 L 536 990 L -230 990 Z', 2); plank(A, g, W2, 3); [plank(A, rect(x, 985, x+18, 1250), W1, 1) for x in (170, 480, 330)]; g = rect(210, 1040, 320, 1250); A.fill(g, '#ffb95a'); A.ink(g, 2, I); [plank(A, rect(x, 1080, x+50, 1190, 6), W1, 6) for x in (214, 267)]
    # suv minorasi o'ngda
    [A.stroke(f'M {x} 900 L {x+d} 1250', 5, I, .9, .9) for x, d in ((910, -34), (1060, 34), (985, 0))]; [A.stroke(f'M {x} 900 L {x+d} 1250', 3, W1['base'], .9, .9) for x, d in ((910, -34), (1060, 34), (985, 0))]; A.stroke('M 890 1080 L 1080 1010', 2.4, I, .8, .8); A.stroke('M 890 1010 L 1080 1080', 2.4, I, .8, .8); plank(A, rect(886, 700, 1084, 910, 8), W2, 9, True); plank(A, shape('M 866 706 L 985 610 L 1104 706 Z', 3), W1, 3); [A.stroke(f'M 886 {y} L 1084 {y}', 2, I, .9, .9) for y in (740, 868)]
    # kaktus
    C = dict(deep='#12261f', shadow='#1f4433', base='#3c6e45', light='#7ea04e', spec='#f0d880'); g = UU([translate(q_, -66, 0) for q_ in [rect(1120, 940, 1170, 1270, 23), rect(1070, 1030, 1100, 1130, 13), rect(1070, 1105, 1140, 1135, 13), rect(1190, 990, 1222, 1100, 14), rect(1150, 1072, 1222, 1102, 13)]]); A.cel(g, C, 4, 12, 5); A.ink(g, 2, I)
@rec(34, 3.)
def BAR(A):   # old planda yog'och peshtaxta
    p = dict(deep='#2a0f0c', shadow='#5a2418', base='#8f4526', light='#c9743a', spec='#ffc27a'); g = rect(-300, 1380, 1800, 1460, 6); A.cel(g, p, 5, 16, 8); A.clip(g); [A.stroke(f'M {-300+i*150} {1392+7*(i%5)} Q {-160+i*150} {1386+9*(i%4)} {40+i*150} {1394+6*(i%6)}', .8, p['deep'], .1, .1, op=.7) for i in range(14)]; A.end(); A.ink(g, 2, I); g = rect(-300, 1460, 1800, 2500); A.fill(g, p['shadow']); A.fill(rect(-300, 1460, 1800, 1486), p['deep'])
    for i in range(9): x = -280+i*240; h = rect(x, 1520, x+212, 2300, 8); A.cel(h, dict(p, base='#6e3220', light='#a3532c'), 4, 12, 6); A.ink(h, 1.6, I); h = rect(x+30, 1560, x+182, 2280, 6); A.cel(h, dict(p, base='#5a2819', light='#84401f'), 3, 0, 4); A.ink(h, 1.2, I)
BW, BH = 1400, 2100
def _r(p, b=0): return raster(p, BW, BH, 1, b)
L_ = [(p, _r(p), _r(p, 10)) for p in (SKY, MES, TOWN, BAR)]
def bg(cv, t, x=0, y=0, z=1., blur=False, dark=0., bar=True, sx=0, sy=0):
    for i, (p, a, b) in enumerate(L_):
        if i == 3 and not bar: continue
        k = (.15, .35, .65, 1.)[i]; layer(cv, b if blur and i < 3 else a, BW, BH, 60*k*(i < 3)-x*k+sx*k, -y*k+sy*k, 1+(z-1)*k+.02)
    for i in range(16): u = (t*.05*(1+rnd(i, 1))+rnd(i, 2)) % 1; cv.drawCircle(1100*rnd(i, 3)+60*math.sin(t*.5+i), 1300-900*u, 3+4*rnd(i, 4), pt('#ffd98a', .5*math.sin(u*math.pi)))
    if dark: cv.drawColor(col('#1a0a18', dark))
if __name__ == '__main__':
    s = skia.Surface(W, H); cv = s.getCanvas(); bg(cv, 1)
    cv.save(); cv.translate(590, 420); cv.scale(1.6, 1.6); colt(cv, 1, 12); cv.restore(); cv.save(); cv.translate(590, 1000); cv.scale(1.7, 1.7); colt(cv, 1, 0, 1, cut=True); cv.restore(); cv.save(); cv.translate(260, 1620); face(cv, 0, (0, 1, 1, 1, 1, 1), 200, gold='#ffb23e'); cv.restore(); cv.save(); cv.translate(590, 1600); cv.scale(1.4, 1.4); put(cv, P_CART); cv.restore()
    cv2.imwrite(sys.argv[1], cv2.resize(post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0), (900, 1600), interpolation=cv2.INTER_AREA))
