"""Ф-1: tashqi ko'rinish, kesma, fon. Birlik u = 0.5 mm, markaz - tana o'rtasi."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from arm2d import *
IRON = dict(deep='#141c14', shadow='#29382a', base='#48603f', light='#7f9a63', spec='#cfe0a2'); ALU = dict(deep='#20242c', shadow='#454f5c', base='#7f8c98', light='#b9c5ca', spec='#f6fbf6')
PAINT = dict(deep='#1c2416', shadow='#35452a', base='#5d7443', light='#92aa66', spec='#dcebad'); BRASS = dict(deep='#4e2f0c', shadow='#8a5a1c', base='#cf9836', light='#f2cb66', spec='#fff3c0'); COPP = dict(deep='#4a1a0e', shadow='#8a3a1e', base='#c8683a', light='#f0a06a', spec='#ffe0bf')
WOODP = dict(deep='#2b170d', shadow='#543019', base='#8a5630', light='#b98049', spec='#eec98d'); BAG = dict(deep='#2c2a1e', shadow='#545036', base='#8b8258', light='#bdb27d', spec='#eae0ae')
def vtube(A, g, p, sp=True):
    x0, y0, x1, y1 = g.bounds; L = x1-x0; A.fill(g, p['base']); A.clip(g); A.fill(rect(x0+L*.62, y0-2, x1+2, y1+2), p['shadow']); A.fill(rect(x0+L*.85, y0-2, x1+2, y1+2), p['deep']); A.fill(rect(x0-2, y0-2, x0+L*.10, y1+2), p['shadow']); A.fill(rect(x0+L*.18, y0-2, x0+L*.42, y1+2), p['light'])
    if sp: A.stroke(f'M {x0+L*.29} {y0+(y1-y0)*.08} L {x0+L*.29} {y0+(y1-y0)*.9}', L*.09, p['spec'], .2, .2)
    A.fill(rect(x0-2, y1-(y1-y0)*.10, x1+2, y1+2), p['deep'], .35); A.end()
BODY = soft(Polygon([(55*math.copysign(abs(math.cos(a))**.86, math.cos(a)), max(-80, min(78, 86*math.sin(a)))) for a in np.linspace(0, 2*math.pi, 90)[:-1]]), 3)
def pad(th0, th1, ph0, ph1, g=.035):
    q = []; f = lambda th, ph: (55*math.cos(ph)**.8*math.sin(th), 86*math.sin(ph))
    for a, b, c, d in ((th0+g, ph0+g, th1-g, ph0+g), (th1-g, ph0+g, th1-g, ph1-g), (th1-g, ph1-g, th0+g, ph1-g), (th0+g, ph1-g, th0+g, ph0+g)): q += [f(a+(c-a)*k, b+(d-b)*k) for k in np.linspace(0, 1, 8)[:-1]]
    return soft(Polygon(q).buffer(0), 1.6)
PH = [-1.12, -.74, -.37, 0, .37, .74, 1.12]; TH = [-1.57, -1.02, -.36, .36, 1.02, 1.57]
@rec(4, 1.)
def P_BODY(A):
    A.fill(BODY, '#0f160f'); A.clip(BODY); A.cel(BODY, dict(IRON, base='#22301f', light='#33452c', shadow='#141d13'), 3, 8, 3); A.end()
    for i, (a, b) in enumerate(zip(PH, PH[1:])):
        for j, (c, d) in enumerate(zip(TH, TH[1:])):
            g = pad(c, d, a, b)
            if g.area < 14: continue
            dk = j == 4 or i == 5; p = dict(IRON, base=hexmix(IRON['base'], IRON['shadow'], .75 if j == 4 else .45 if i == 5 else .12*(j == 3)), light=hexmix(IRON['light'], IRON['base'], .6 if dk else 0)); A.cel(g, p, 2.6, 4.2, 1.8, 0 if dk else 1.1, dx=1.2); A.ink(g, 1.0, '#0b120b')
            A.scuffs(g, 5 if not dk else 2, IRON['deep'], (1, 5), .45, .55, 20); A.scuffs(g, 3 if not dk else 0, IRON['spec'], (1, 4), .4, .55, -30)
    A.ink(BODY, 2.3, INK); A.stroke('M 41 -50 Q 54 -10 46 42', 1.6, '#9fc3a8', .1, .1, op=.55)
@rec(5, 1.)
def P_FUZE(A):
    for g in (rect(-20, -94, 20, -78, 2), rect(-15.5, -118, 15.5, -93, 1.5), rect(-11.5, -149, 11.5, -117, 2)): vtube(A, g, ALU); A.ink(g, 1.6, INK)
    for x in range(-18, 20, 4): A.stroke(f'M {x} -92 L {x} -80', .8, INK, .3, .3, op=.6)
    A.stroke('M -15 -112 L 15 -112', .8, INK, .3, .3); A.stroke('M -15 -98 L 15 -98', .8, INK, .3, .3)
LEV = soft(Polygon([(-9, -157), (17, -157), (30, -153), (38, -140), (41, -96), (46, -84), (62, -62), (72, -34), (73, -2), (69, 24), (61, 23), (63, 0), (62, -30), (53, -54), (36, -76), (31, -94), (28, -136), (22, -145), (15, -148), (-9, -148)]), 1.2)
@rec(6, 1.)
def P_LEVER(A):
    A.cel(LEV, PAINT, 1.8, 3, 0, .8, dx=2.2); A.clip(LEV); A.stroke('M 33 -132 L 36 -94 Q 42 -76 56 -58 Q 68 -30 67 16', 1.2, PAINT['deep'], .1, .1); A.scuffs(LEV, 16, PAINT['spec'], (1, 5), .5, .6, 80); A.end(); A.ink(LEV, 1.7, INK); g = rect(12, -140, 33, -124, 2); A.cel(g, PAINT, 1.4, 2.4, dx=1); A.ink(g, 1.4, INK)
@rec(7, 1.)
def P_RING(A):
    g = circ(0, 0, 20).difference(circ(0, 0, 15.4)); A.cel(g, ALU, 1, 1.4, dx=.6, rim=.5); A.ink(g, 1.1, INK)
CAV = rect(-11, -146, 11, -96, 1); PRIM = shape('M -8 -96 L 8 -96 L 8 -88 L -8 -88 Z', 1); DEL = rect(-6.5, -86, 6.5, -34); DET = shape('M -8.5 -33 L 8.5 -33 L 8.5 8 Q 8.5 16 0 16 Q -8.5 16 -8.5 8 Z')
TUBE = UU([rect(-15.5, -149, 15.5, -78, 2), rect(-13, -80, 13, 19, 6)]); HOL = UU([CAV, PRIM, rect(-3, -90, 3, -84), DEL, DET.buffer(.6)])
@rec(8, .55)
def P_IN(A):   # kesma: qobiq, ichki to'ldirgich (umumiy), nay
    A.fill(BODY, '#0b0f12'); inn = BODY.buffer(-10); A.fill(inn, '#c69a45'); A.clip(inn); A.cel(inn, dict(base='#c69a45', light='#e2bd68', shadow='#97702a', deep='#6a4a18', spec='#fff0b8'), 6, 14, 6)
    for i in range(420): x, y = -46+92*A.rng.random(), -74+148*A.rng.random(); A.fill(circ(x, y, .7+1.2*A.rng.random()), ('#f0d58a', '#8a6424', '#a97f35')[i % 3], .75)
    A.end(); W_ = BODY.difference(inn); A.fill(W_, '#6f8398'); A.clip(W_); [A.stroke(f'M {x} -90 L {x+60} 90', .9, '#2b3648', .5, .5) for x in range(-130, 80, 5)]; A.fill(W_.difference(translate(W_, 1.4, 1.8)), '#b5c6d2', .7); A.end(); A.ink(W_, 1.8, INK)
    M = TUBE.difference(HOL); A.fill(rect(-20, -94, 20, -78, 2), '#7f8c98'); A.ink(rect(-20, -94, 20, -78, 2), 1.4, INK); A.fill(HOL, '#101722'); A.fill(M, '#9aa8b4'); A.clip(M); [A.stroke(f'M {x} -155 L {x+70} 25', .6, '#46546b', .5, .5) for x in np.arange(-110, 40, 3.2)]; A.fill(M.difference(translate(M, 1, 1)), '#dfe9ec', .8); A.end(); A.ink(TUBE, 1.7, INK); A.ink(HOL, 1.3, INK)
    vtube(A, PRIM, COPP, False); A.ink(PRIM, 1.2, INK); A.fill(rect(-5, -95.4, 5, -92.6, .8), '#e8d9b8'); A.ink(rect(-5, -95.4, 5, -92.6, .8), .7, INK)
    vtube(A, DET, BRASS, True); A.fill(rect(-7.5, -30, 7.5, -12), '#c9382a'); A.fill(rect(-7.5, -30, -2, -12), '#f0705a'); A.fill(rect(-7.5, -11, 7.5, 12, 4), '#e9d8a8'); A.stroke('M -8 -11.5 L 8 -11.5', 1, INK, .4, .4); A.ink(DET, 1.3, INK)
@rec(9, .5)
def P_STR(A):   # udarnik; nuqta (0,0) = uchi
    g = UU([shape('M -2.6 -14 L 2.6 -14 L 2.2 -5 L 0 0 L -2.2 -5 Z'), rect(-9.4, -20, 9.4, -13, 1), rect(-3.6, -50, 3.6, -19, 1)]); vtube(A, rect(-3.6, -50, 3.6, -19, 1), ALU); vtube(A, rect(-9.4, -20, 9.4, -13, 1), ALU); A.cel(shape('M -2.6 -14 L 2.6 -14 L 2.2 -5 L 0 0 L -2.2 -5 Z'), ALU, .4, .8, dx=1.6); A.ink(g, 1.3, INK)
GRN = [(rnd(i, 1)*12-6, -85+51*rnd(i, 2), .8+rnd(i, 3)*.9, i % 3) for i in range(150)]
def inner(cv, t, o):
    cv.drawPicture(P_IN); tip = o.get('tip', -112); coil(cv, 0, -145.5, tip-20, 8.6, 7, 1.7); put(cv, P_STR, 0, tip); b = o.get('burn', 0)
    cv.save(); cv.clipPath(pathof(DEL), True); cv.drawRect(skia.Rect.MakeLTRB(-7, -87, 7, -33), pt('#3b3f4a')); fy = -86+52*b
    for x, y, r, k in GRN:
        if y > fy: cv.drawCircle(x, y, r, pt(INK)); cv.drawCircle(x-.1, y-.15, r*.78, pt(('#6d7382', '#565c6c', '#8a8f9c')[k]))
    if b > 0:
        cv.drawRect(skia.Rect.MakeLTRB(-7, -87, 7, fy), pt('#2a2228')); gasfill(cv, -6.6, 6.6, max(-86, fy-15), fy, t, 1, .9, 0, 16)
        for i in range(12): x = -6+12*rnd(i, 4); q = (t*2.2+rnd(i, 5)) % 1; cv.drawCircle(x+.8*math.sin(t*20+i), fy-13*q, 1.4*(1-q), pt('#ffd25a', 1-q))
        for k, (c, d) in enumerate((('#e8481c', 1.6), ('#ffa12e', .4), ('#fff3b4', -1.))):
            P = skia.Path(); P.moveTo(-8, fy-5); [P.lineTo(-8+16*i/10, fy+d+1.1*math.sin(i*2.1+t*23+k)) for i in range(11)]; P.lineTo(8, fy-5); P.close(); cv.drawPath(P, pt(c))
    cv.restore()
    if 0 < b < 1: cv.drawCircle(0, fy, 17+2*math.sin(t*31), pt('#ff9a3a', .42, 0, 7))
    if o.get('spark', 0) > 0: q = o['spark']; cv.drawCircle(0, -92, 22*q, pt('#ffcf5a', .7*q, 0, 8)); star(cv, 0, -90, 15*q, 9, int(t*15), '#e8481c', '#3a0d06', .7); star(cv, 0, -90, 11*q, 9, int(t*15), '#ffa12e'); star(cv, 0, -90, 7*q, 8, 3, '#fff3b4')
    if o.get('det', 0) > 0: q = o['det']; cv.drawCircle(0, -10, 60*q, pt('#ffcf5a', .8*min(1, q), 0, 14)); [star(cv, 0, -10, 34*q*z, 11, int(t*15)+k, c, '#3a0d06' if k == 0 else None, 1) for k, (z, c) in enumerate(((1, '#e8481c'), (.75, '#ffa12e'), (.5, '#fff3b4')))]
def gren(cv, t=0, pin=0., bend=1., lever=True, cut=0., cy=-60, o=None, ringa=0., head=True):
    """pin: chapga chiqish (0..), None - yo'q; bend: 1 = uchlari qayrilgan; cut: kesma oynasi radiusi"""
    def cotter():
        if pin is None: return
        x = -pin; cv.save(); cv.translate(x, -132)
        for sg in (-1, 1):
            q = bez((14, sg*1.2), (20, sg*1.6), (30-4*bend, sg*(1.6+10*bend))); P = skia.Path(); P.moveTo(-26, sg*1.2); [P.lineTo(*map(float, z)) for z in q]; cv.drawPath(P, pt(INK, 1, 5)); cv.drawPath(P, pt('#aab6c0', 1, 2.7)); cv.drawPath(P, pt('#f4faf6', .9, .8))
        cv.restore(); put(cv, P_RING, x-42, -126+2*math.sin(ringa), ringa*14)
    cv.drawPicture(P_FUZE); cv.drawPicture(P_BODY)
    if lever: cv.drawPicture(P_LEVER)
    cotter()
    if cut > 1:
        cv.save(); cv.clipPath(pathof(UU([BODY, TUBE.buffer(1), rect(-20, -94, 20, -78)]).buffer(1.4)), True); cv.clipPath(skia.Path().addCircle(0, cy, cut), True); inner(cv, t, o or {}); cv.drawCircle(0, cy, cut, pt(INK, 1, 5)); cv.drawCircle(0, cy, cut-2, pt('#ffd27a', 1, 1.6)); cv.restore()
# ---------- fon: blindaj ichi va tumanli dala
def bagrow(A, y, x0, x1, n, h, seed):
    for i in range(n):
        w = (x1-x0)/n; x = x0+w*i; g = soft(Polygon([(x+4, y+h*.2), (x+w*.2, y+2), (x+w*.8, y+4), (x+w-3, y+h*.22), (x+w-1, y+h*.72), (x+w*.82, y+h), (x+w*.18, y+h-2), (x+1, y+h*.75)]), h*.16); p = dict(BAG, base=hexmix(BAG['base'], ('#6f7350', '#a08a5c', '#7a7a5e')[(i*7+seed) % 3], .5)); A.cel(g, p, 6, 16, 7, 0, dx=3); A.clip(g)
        for k in range(12): q = y+h*k/11; A.stroke(f'M {x} {q} Q {x+w/2} {q+7} {x+w} {q}', .35, p['deep'], .4, .4, op=.35)
        A.stroke(f'M {x+w*.86} {y+h*.15} Q {x+w*.80} {y+h*.5} {x+w*.88} {y+h*.85}', .9, p['deep'], .2, .2); A.end(); A.ink(g, 1.25, '#17160f')
@rec(21, 4.)
def FAR(A):
    for i in range(110): A.fill(rect(-100, -100+i*13, 1500, -84+i*13), hexmix('#1b4046', '#d8b98a', min(1, i/98)))
    A.fill(circ(880, 860, 96), '#ffe9b8'); A.cv.drawCircle(880, 860, 210, pt('#ffd899', .5, 0, 70))
    for k, (y, c, a) in enumerate(((930, '#8fa58c', 46), (1010, '#6b8a78', 58), (1090, '#47685c', 60))):
        q = [(x, y+a*noise1(60, A.rng, 7)[i]) for i, x in enumerate(np.linspace(-60, 1460, 60))]; A.fill(Polygon(q+[(1500, 2400), (-60, 2400)]), c)
        for i in range(16+k*4):   # archa siluetlari
            x = -40+1480*A.rng.random(); h = (60+70*A.rng.random())*(1+k*.5); y0 = y+8; A.fill(UU([Polygon([(x-h*(.30-.05*j), y0-h*.24*j), (x+h*(.30-.05*j), y0-h*.24*j), (x, y0-h*(.45+.27*j))]) for j in range(3)]), hexmix(c, '#1d3834', .35+.15*k))
        A.cv.drawRect(skia.Rect.MakeLTRB(-60, y+20, 1500, y+110), pt('#e9d9ae', .22, 0, 30))
    for i in range(7): x = 120+i*190; A.stroke(f'M {x} 1100 L {x+12} 1250', 1.6, '#1c2a26', .8, .8); A.stroke(f'M {x+4} 1140 Q {x+95} {1168} {x+194} 1140', .5, '#1c2a26', 1, 1); A.stroke(f'M {x+7} 1190 Q {x+95} {1160} {x+198} 1190', .5, '#1c2a26', 1, 1)
@rec(22, 4.)
def MID(A):   # qoplar, ustunlar, niqob to'ri
    for r, y in enumerate((1180, 1290, 1400, 1510)): bagrow(A, y, -120-60*(r % 2), 1420+60*(r % 2), 6, 122, r)
    for x0, x1 in ((-60, 96), (1184, 1340)):
        for r in range(12): bagrow(A, 210+r*108, x0-50+(r % 2)*24, x1+(r % 2)*14, 1, 120, r)
    for g in (shape('M 80 190 L 150 190 L 142 1500 L 66 1500 Z', 6), shape('M 1132 190 L 1204 190 L 1216 1500 L 1140 1500 Z', 6)): vtube(A, g, WOODP, False); A.clip(g); [A.stroke(f'M {x} 180 Q {x+14*A.rng.random()-7} 800 {x} 1520', .7, WOODP['deep'], .1, .1, wob=3) for x in np.arange(g.bounds[0], g.bounds[2], 13)]; A.end(); A.ink(g, 1.6, INK)
    g = shape('M -80 120 L 1360 90 L 1360 224 L -80 244 Z', 5); A.cel(g, WOODP, 8, 34, 14); A.clip(g); [A.stroke(f'M -80 {y} Q 640 {y-24} 1360 {y-30}', .7, WOODP['deep'], .1, .1, wob=4) for y in range(130, 260, 17)]; A.end(); A.ink(g, 1.7, INK)
    net = Polygon([(-80, -50), (1360, -50), (1360, 330)]+[(x, 270+70*math.sin(x*.011)+34*math.sin(x*.037)) for x in range(1300, -80, -40)]+[(-80, 380)]); A.clip(net)
    for i in range(330):
        x, y = -80+1440*A.rng.random(), -50+430*A.rng.random(); r = 14+22*A.rng.random(); a = 6.28*A.rng.random(); g = Polygon([(x+r*k*math.cos(a+j*1.05), y+r*k*math.sin(a+j*1.05)) for j, k in enumerate((1, .5, 1.1, .55, .95, .5))]); c = ('#3a5034', '#566b3e', '#2a3b2c', '#74804a', '#1e2c22')[i % 5]; A.fill(translate(g, 3, 7), '#0c120e', .6); A.fill(g, c)
    A.end()
@rec(23, 4.)
def TAB(A):   # o'q-dori qutisidan stol
    g = shape('M -80 1450 L 1360 1450 L 1360 1610 L -80 1610 Z', 4); A.cel(g, dict(WOODP, base='#9a6236', light='#d59a5a'), 9, 40, 0, 4); A.clip(g)
    for y in np.arange(1456, 1612, 15): A.stroke(f'M -80 {y} Q 500 {y+16*A.rng.random()-8} 1360 {y+6}', .8, WOODP['deep'], .1, .1, wob=5, op=.7)
    A.end(); A.ink(g, 2, INK); g = rect(-80, 1606, 1360, 2350); A.cel(g, dict(WOODP, base='#5f3b20', light='#7d5230', shadow='#3b2212'), 10, 0); A.clip(g)
    for y in (1606, 1790, 1974, 2158): A.fill(rect(-80, y+172, 1360, y+190), '#1c0f08'); [A.stroke(f'M -80 {y+q} Q 600 {y+q+18*A.rng.random()-9} 1360 {y+q}', .8, '#2b170d', .1, .1, wob=5, op=.75) for q in range(16, 170, 20)]
    for x in (110, 1130): g = rect(x, 1590, x+66, 2350, 4); A.cel(g, dict(ALU, base='#4a525c', light='#77838e', shadow='#2a3038'), 4, 0, dx=8); A.ink(g, 1.4, INK); [(A.fill(circ(x+33, y, 11), INK), A.fill(circ(x+31, y-2, 8), '#9aa8b4'), A.fill(circ(x+28, y-5, 3), '#eef5f2')) for y in range(1640, 2300, 184)]
    A.end()
BW, BH = 1280, 2300
def _r(p, b=0): q = skia.PictureRecorder(); c = q.beginRecording(BIG); c.translate(0, 0); c.drawPicture(p); return raster(q.finishRecordingAsPicture(), BW, BH, 1, b)
IFAR, IMID, ITAB = _r(FAR), _r(MID), _r(TAB); BFAR, BMID, BTAB = _r(FAR, 9), _r(MID, 9), _r(TAB, 9)
def bg(cv, t, x=0, y=0, z=1., blur=False, dark=0., tab=True, sx=0, sy=0):
    a, b, c = (BFAR, BMID, BTAB) if blur else (IFAR, IMID, ITAB); g = lambda im, k, zz: layer(cv, im, BW, BH, -x*k+sx*k, -y*k+sy*k+120, zz)
    g(a, .25, 1+(z-1)*.35)
    for i in range(5): px = (rnd(i)*1500+t*(14+10*i)) % 1700-300; cv.drawOval(skia.Rect.MakeXYWH(px, 760+90*i, 620, 90), pt('#efe0b6', .13, 0, 34))
    g(b, .6, 1+(z-1)*.7); lx, ly = 300+18*math.sin(t*1.1)-x*.6*z, 330-y*.6
    cv.drawCircle(lx, ly+80, 420, pt('#ffc566', .20+.02*math.sin(t*9), 0, 150))
    if not blur or z < 2.5: cv.save(); cv.translate(lx, ly-160); cv.rotate(4*math.sin(t*1.1)); cv.drawLine(0, -200, 0, 150, pt(INK, 1, 7)); P = pathof(shape('M -58 196 Q -50 146 0 140 Q 50 146 58 196 Z')); cv.drawPath(P, pt(INK, 1, 12)); cv.drawPath(P, pt('#4a5f3e')); cv.drawCircle(0, 204, 24, pt('#fff6cf')); cv.drawCircle(0, 204, 60, pt('#ffd98a', .7, 0, 22)); cv.restore()
    if tab: g(c, 1., z)
    for i in range(22): px = (rnd(i)*1200+t*(8+14*rnd(i, 2))+24*math.sin(t*.7+i)) % 1160-40; py = (rnd(i, 3)*1700-t*(9+12*rnd(i, 4))) % 1700; cv.drawCircle(px, py, 2+3*rnd(i, 5), pt('#fff0bf', .14+.34*abs(math.sin(t*1.3+i*2)), 0, 1.3))
    if dark: cv.drawColor(col('#07120f', dark))
if __name__ == '__main__':
    s = skia.Surface(W, H); cv = s.getCanvas(); bg(cv, 1); cv.save(); camera(cv, 0, -36, 3.1, 0, 330, 1000); gren(cv, 1); cv.restore(); cv.save(); camera(cv, 0, -36, 3.1, 0, 760, 1000); gren(cv, 1, cut=140, o=dict(burn=.4)); cv.restore()
    cv2.imwrite(sys.argv[1], cv2.resize(post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0), (810, 1440), interpolation=cv2.INTER_AREA))
