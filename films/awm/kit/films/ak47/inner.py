"""AK-47 ichki mexanizmi (kesma ko'rinish). Birlik: gun.py bilan bir xil. Stvol o'qi y=110, og'iz chapda."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE+'/../../src']
import skia, sk2d, gun as G
from sk2d import *
from gun import STEEL, COVER, DARK, MAG, WOOD, INK, WINK
G.Art = SkArt
GA, GP = G.gun(); EXT = GA.parts
CUT = dict(deep='#4d0d17', shadow='#7d1a22', base='#b3302f', light='#df5a48', spec='#ffb59a')
BR = dict(deep='#6b3a12', shadow='#a8681c', base='#dfa236', light='#ffd56b', spec='#fffbe0')
CU = dict(deep='#5b2013', shadow='#94401f', base='#cf6c38', light='#f6a267', spec='#ffe6c8')
SPR = dict(deep='#0f3a3c', shadow='#1c6063', base='#38a09a', light='#86dcc9', spec='#eafff2')
BOLT = dict(deep='#2b2a3c', shadow='#575a72', base='#98a2b6', light='#cdd8e2', spec='#ffffff')
CARR = dict(deep='#1d2740', shadow='#34476b', base='#5877a3', light='#8fb0d2', spec='#e6f6ff')
HAM = dict(deep='#4a2a08', shadow='#8a5210', base='#d08a1e', light='#f8c04e', spec='#fff2c0')
AX = 110.
# ---------- kesma oynasi va bo'shliqlar
barrelW = rect(36.5, 103.4, 432, 117.0)
gasW = shape('M 146 118 L 146 99 L 159 80 L 164 77.6 L 402 77.6 L 402 98 L 380 98 L 380 118', .6)
recvW = shape('M 378 97 L 398 97 L 398 79 L 595 79.6 L 602 83 L 610 93 L 619 97 L 621 106 L 624 112 L 624 127 L 614.5 145 L 487 141.8 L 430 140 L 380 135.6', .8)
WIN = unary_union([barrelW, gasW, recvW])
bore = rect(30, 106.3, 396, 113.7)
chamber = shape('M 431 104.3 L 428 104.3 L 402 105.0 L 397 106.3 L 392 106.3 L 392 113.7 L 397 113.7 L 402 115 L 428 115.7 L 431 115.7')
gascyl = rect(163.5, 81, 404, 95, .5); port = shape('M 145.6 107 L 160.6 91.4 L 165 91.4 L 165 94.4 L 150.8 107')
cav = shape('M 402 83 L 594 83 L 600 86.5 L 607 96 L 614 100 L 616 108 L 618.5 126 L 611 139.4 L 488 137.4 L 488 143 L 427.5 143 L 427.5 134 Q 431 126 431 119.5 L 431 104 L 402 100', .6)
shoulder = shape('M 440.5 94 L 447.5 94 L 447.5 103 L 440.5 103', .5)
CAVALL = unary_union([bore, chamber, gascyl, port, cav]).difference(shoulder)
METAL = WIN.difference(CAVALL)

@rec(3, .55)
def P_BACK(A):   # ichkarining orqa devori
    A.fill(WIN.buffer(1), '#0b0f18'); g = CAVALL; A.fill(g, '#1a2233'); A.clip(g)
    A.fill(rect(400, 80, 625, 88), '#0f1420'); A.fill(rect(400, 104, 625, 107), '#0f1420'); A.fill(rect(488, 107, 625, 128), '#232e44'); A.fill(rect(488, 107, 625, 109), '#33425e')
    A.scuffs(rect(488, 107, 615, 136), 46, '#3a4a66', (2, 9), .6, .7, 2); A.fill(rect(488, 130, 625, 141), '#121826')
    A.fill(rect(160, 80, 405, 84), '#0f1420'); A.fill(rect(160, 90, 405, 92.4), '#2b3850')
    # oluklar (narezlar): naychaning uzoq devorida qiya yo'llar
    A.fill(rect(30, 106, 396, 114), '#5d6d85'); A.fill(rect(30, 106, 396, 107.5), '#2a3446'); A.fill(rect(30, 108.4, 396, 110), '#93a6ba'); A.fill(rect(30, 112, 396, 114), '#333f54')
    for k in range(0, 48):
        x = 22+k*8; q = np.array([[x+4.6*s_-1.4*math.sin(s_*math.pi), 106+8*s_] for s_ in np.linspace(0, 1, 14)]); w = 2.7
        b = Polygon(np.r_[q, (q+[w, 0])[::-1]]).buffer(0); A.fill(b, '#222b3c'); A.fill(b.difference(translate(b, .55, 0)), '#0d121c'); A.fill(b.difference(translate(b, -.45, 0)), '#c5d6e2')
    A.fill(chamber, '#39465c'); A.fill(rect(392, 104, 431, 106.6).intersection(chamber), '#151b28'); A.end()

@rec(4, .55)
def P_METAL(A):  # kesilgan metall: qirmizi
    A.cel(METAL, CUT, .55, 1.0, .4); A.clip(METAL)
    for k in range(-20, 170):
        x = 30+k*4.2; A.stroke(f'M {x} 150 L {x+72} 74', .55, CUT['deep'], .9, .9, op=.32)
    A.end(); A.ink(CAVALL, 1.7, INK); A.clip(box(0, 0, 900, 400).difference(box(428.6, 137, 487, 150))); A.ink(WIN, 2.6, INK)
    A.stroke(np.array(WIN.buffer(-.75).exterior.coords), .7, CUT['spec'], 1, 1, op=.85); A.end()

def cyl(A, g, pal, y0, y1, ink=1.6, c=INK):
    h = y1-y0; x0, _, x1, _ = g.bounds; A.fill(g, pal['base']); A.clip(g)
    A.fill(box(x0-1, y0-1, x1+1, y0+h*.12), pal['shadow']); A.fill(box(x0-1, y0+h*.18, x1+1, y0+h*.46), pal['light']); A.fill(box(x0-1, y0+h*.62, x1+1, y1+1), pal['shadow']); A.fill(box(x0-1, y0+h*.84, x1+1, y1+1), pal['deep'])
    L = x1-x0; m = y0+h*.29; k = h*.12/A.u
    A.stroke(f'M {x0+L*.05} {m} L {x0+L*.6} {m}', k, pal['spec']); A.stroke(f'M {x0+L*.68} {m} L {x0+L*.8} {m}', k*.8, pal['spec']); A.stroke(f'M {x0+L*.86} {m} L {x0+L*.91} {m}', k*.7, pal['spec']); A.end(); A.ink(g, ink, c)

# ---------- patron: taglik x=0, uchi x=-52 (chapga)
S_CASE = shape('M 0 -5.3 L -1.3 -5.3 L -1.7 -4.5 L -3 -4.5 L -3.6 -5.2 L -28 -4.55 L -32 -3.9 L -36 -3.9 L -36 3.9 L -32 3.9 L -28 4.55 L -3.6 5.2 L -3 4.5 L -1.7 4.5 L -1.3 5.3 L 0 5.3', .15)
S_BUL = shape('M -31 -3.6 L -39.5 -3.6 Q -47.5 -2.9 -52 -.35 L -52 .35 Q -47.5 2.9 -39.5 3.6 L -31 3.6', .12)
CI = '#2c1109'
def bullet(A):
    cyl(A, S_BUL, CU, -3.6, 3.6, 1.6, CI); A.stroke('M -39.6 -3.3 Q -39 0 -39.6 3.3', .8, CU['deep'], .7, .7); A.stroke('M -38.6 -3.3 Q -38 0 -38.6 3.3', .5, CU['light'], .7, .7)
def case(A):
    cyl(A, S_CASE, BR, -5, 5, 1.7, CI); A.stroke('M -32 -3.8 L -32 3.8', .7, BR['deep'], .6, .6, op=.8); A.stroke('M -28 -4.4 L -28 4.4', .7, BR['deep'], .6, .6, op=.8); A.stroke('M -1.5 -4.3 L -1.5 4.3', .9, CI, 1, 1); A.stroke('M -3.3 -4.3 L -3.3 4.3', .8, CI, 1, 1)
@rec(5, .42)
def P_BUL(A): bullet(A)
@rec(6, .42)
def P_CASE(A): case(A)
@rec(7, .42)
def P_ROUND(A): bullet(A); case(A)
CASEIN = shape('M -4.4 -4.1 L -27.6 -3.55 L -31.8 -2.95 L -37 -2.95 L -37 2.95 L -31.8 2.95 L -27.6 3.55 L -4.4 4.1', .3)
@rec(8, .3)
def P_CASEIN(A):   # gilza ichi (orqa devor)
    A.fill(CASEIN, '#5a3410'); A.clip(CASEIN); A.fill(box(-40, -5, 0, -2.2), '#331a0a'); A.fill(box(-40, -.6, 0, 1), '#7a4a18'); A.scuffs(box(-34, -3, -5, 3), 30, '#9a6424', (1, 4), .5, .7); A.end()
@rec(9, .3)
def P_CASECUT(A):  # gilza devori kesimi + kapsul
    g = S_CASE.difference(CASEIN).difference(box(-37.2, -2.95, -31, 2.95)); A.cel(g, BR, .35, .5, .22); A.clip(g)
    for k in range(-4, 30): A.stroke(f'M {-38+k*1.5} 6 L {-30+k*1.5} -6', .5, BR['deep'], .9, .9, op=.4)
    A.end(); A.ink(g, 2, CI)
    fl = box(-4.8, -.45, -2.4, .45); A.fill(fl, '#2a1408'); A.ink(fl, 1.1, CI); pr = rect(-2.5, -1.55, .05, 1.55, .3); A.cel(pr, CU, .35, .6); A.ink(pr, 1.7, CI)
    pb = CASEIN.intersection(box(-37.2, -5, -36, 5)); A.fill(pb, BR['deep'])
_r = random.Random(12)
GRAINS = []
for _ in range(1500):
    x, y = _r.uniform(-30.6, -5), _r.uniform(-4, 4)
    if CASEIN.buffer(-.42).contains(Point(x, y)) and all((x-a)**2+(y-b)**2 > .62 for a, b, *_ in GRAINS): GRAINS.append((x, y, _r.uniform(0, 180), _r.uniform(.85, 1.15), _r.randrange(3)))
GRAINS.sort(key=lambda g: g[1])
def grain_pic(p):
    @rec(3, .14)
    def f(A): g = rect(-.62, -.36, .62, .36, .2); A.cel(g, p, .12, .24); A.stroke('M -.35 -.16 L .3 -.16', .7, p['spec']); A.ink(g, 1.2, '#0f120c')
    return f
P_GR = [grain_pic(dict(deep='#1c2216', shadow='#2f3a24', base='#53623a', light='#7d8f55', spec='#c8d69a')), grain_pic(dict(deep='#1c2216', shadow='#3a3a22', base='#6a6636', light='#948e52', spec='#e0d8a0')), grain_pic(dict(deep='#1c2216', shadow='#27342c', base='#455a4a', light='#6e8a70', spec='#b8d2b4'))]

# ---------- zatvor (o'z joyida: yuzi x=430)
@rec(10, .5)
def P_BOLT(A):
    b = shape('M 430 104 L 446 104 L 449 105 L 498 105 L 498 107.2 L 505 107.2 L 505 112.8 L 498 112.8 L 498 115 L 449 115 L 446 116 L 430 116', .5); cyl(A, b, BOLT, 104, 116, 1.7)
    A.fill(rect(430.4, 105.6, 433, 114.4), BOLT['deep']); A.stroke('M 433.6 104.6 L 433.6 115.4', .9, INK, 1, 1); A.stroke('M 446.6 104.4 L 446.6 115.6', .8, INK, 1, 1); A.stroke('M 449.4 105.2 L 449.4 114.8', .6, INK, 1, 1)
    ex = shape('M 428.2 114.4 L 430.6 115 L 431.6 115.4 L 445 115.4 L 445 117.4 L 431 117.4 L 428.6 116.4', .2); A.cel(ex, COVER, .4, .7); A.ink(ex, 1.1, INK)
    s = rect(431, 108.7, 505, 111.3); A.fill(s, '#141927'); A.ink(s, .9, INK)
@rec(11, .45)
def P_PIN(A): g = shape('M 431.4 109.6 L 436 109.1 L 502 109.1 L 502 108.2 L 506.6 108.2 L 506.6 111.8 L 502 111.8 L 502 110.9 L 436 110.9 L 431.4 110.4', .15); A.cel(g, HAM, .5, .8); A.ink(g, 1.1, INK)
def lug_pic(top):
    @rec(12, .5)
    def f(A):
        g = rect(432.6, -9.4, 439.6, 3, .7) if top else rect(432.6, -3, 439.6, 9, .7); A.cel(g, BOLT, .9, 2.2 if top else 3, 1); A.stroke(f'M 434 {-8.2 if top else 7.4} L 438 {-8.2 if top else 7.4}', .9, BOLT['spec']); A.ink(g, 1.7, INK)
    return f
P_LUGT, P_LUGB = lug_pic(1), lug_pic(0)
# ---------- zatvor ramasi + porshen
S_ROD = shape('M 456 84.4 L 191 84.4 L 188 83.4 L 188 92.6 L 191 91.6 L 456 91.6', .3)
S_HEAD = unary_union([rect(171, 81.9, 188.4, 94.1, .9)])
S_CARR = shape('M 449.5 84.2 L 453 82.6 L 516 82.6 L 520 84 L 520 104.6 L 505 104.6 L 503 106.2 L 474 106.2 L 470 104.6 L 449.5 104.6', .6)
SLOT = rect(468, 86.6, 522, 97.4, 1)
@rec(13, .5)
def P_PISTON(A):
    cyl(A, S_ROD, CARR, 84.4, 91.6, 1.7); cyl(A, S_HEAD, CARR, 82, 94, 1.9)
    for x in (174.6, 178, 181.4, 184.8): A.stroke(f'M {x} 82.4 L {x} 93.6', 1.5, INK, 1, 1); A.stroke(f'M {x+.8} 83 L {x+.8} 88', .7, CARR['spec'], 1, 1)
    A.scuffs(rect(200, 86, 440, 90.6), 50, CARR['spec'], (2, 9), .5, .55, 0)
@rec(14, .5)
def P_CARR(A):
    g = S_CARR.difference(SLOT); A.cel(S_CARR, CARR, 1.1, 2.4, 1); A.stroke('M 454 84.9 L 498 84.9', 1.6, CARR['spec']); A.stroke('M 504 84.9 L 512 84.9', 1.2, CARR['spec']); A.fill(rect(452, 99, 518, 100.2), CARR['light']); A.scuffs(rect(452, 98, 515, 104), 18, CARR['spec'], (2, 7), .5, .5, 0)
    A.fill(SLOT.intersection(S_CARR), '#101623'); A.ink(SLOT.intersection(S_CARR), 1.3, INK); A.ink(S_CARR, 2, INK)
    cam = shape('M 455 99.4 L 463 99.4 L 467 104.4 L 459 104.4', .5); A.fill(cam, CARR['deep']); A.ink(cam, 1, INK)
# ---------- kurok (o'qi 512,134), tepki tishi (o'qi 545,139)
HPV = (512, 134); TPV = (544.8, 139)
@rec(15, .5)
def P_HAM(A):   # zarba holatida (tik)
    g = soft(unary_union([circ(512, 134, 5.6), shape('M 507.4 135 L 516.4 135 L 514.4 121 L 516 118 L 516 108.6 Q 511 106 506.8 106.6 L 506.8 113.4 L 505.8 119 Z'), ]), .7); A.cel(g, HAM, 1, 0); A.fill(g.difference(translate(g, -2.6, 0)), HAM['shadow']); A.fill(g.difference(translate(g, -1.2, -.8)), HAM['deep']); A.stroke('M 508.2 109 L 508 117', 1.6, HAM['spec']); A.stroke('M 509.4 123 L 509.8 129', 1.2, HAM['spec']); A.ink(g, 2, INK)
    A.fill(circ(512, 134, 3.1), STEEL['light']); A.fill(circ(511.2, 133.1, 1), STEEL['spec']); A.ink(circ(512, 134, 3.1), 1.2, INK)
@rec(16, .5)
def P_SEAR(A):
    g = soft(unary_union([circ(544.8, 139, 4.6), shape('M 548 141 L 541 141 L 531 133.6 L 525.6 126 L 523.4 116.8 L 531 115.4 L 531.4 119 L 528 120 L 530 125 L 535.6 130.4 L 545 134.6')]), .6); A.cel(g, STEEL, .9, 1.8, .7); A.stroke('M 527 124 Q 530 131 538 136.6', 1.1, STEEL['spec']); A.ink(g, 1.8, INK); A.fill(circ(544.8, 139, 2.5), COVER['light']); A.fill(circ(544.2, 138.3, .9), COVER['spec']); A.ink(circ(544.8, 139, 2.5), 1.1, INK)
# ---------- magazin kesmasi
_inn = pts('M 429.5 140 C 426 180 398 226 352.5 253', 80); _out = pts('M 487 142 C 482 200 448 262 381 299', 80)
def mgp(f, t):
    i = cl(t)*79; k = int(i); k2 = min(79, k+1); w = i-k; return (_inn[k]*(1-w)+_inn[k2]*w)*(1-f)+(_out[k]*(1-w)+_out[k2]*w)*f
MAGW = soft(Polygon(np.r_[[mgp(.0, t) for t in np.linspace(0, .955, 50)], [mgp(1, t) for t in np.linspace(0, .955, 50)][::-1]]).buffer(0), .6)
MAGC = soft(Polygon(np.r_[[mgp(.055, t) for t in np.linspace(-.0, .93, 50)], [mgp(.945, t) for t in np.linspace(0, .93, 50)][::-1]]).buffer(0), .6)
@rec(17, .55)
def P_MAGB(A): A.fill(MAGW, '#0b0f18'); A.fill(MAGC, '#1b2032'); A.clip(MAGC); A.fill(MAGC.difference(translate(MAGC, 9, 4)), '#0e1220'); A.fill(MAGC.difference(translate(MAGC, -8, -2)), '#2a3148'); A.end()
@rec(18, .55)
def P_MAGF(A):
    g = MAGW.difference(MAGC.union(rect(420, 132, 492, 141))); A.cel(g, CUT, .5, 1, .5); A.ink(g, 1.9, INK); A.stroke(np.array([mgp(.985, t) for t in np.linspace(.04, .94, 50)]), .7, CUT['spec'], 1, 1)
NECK = shape('M 429.6 145 L 431 121 L 434 118.6 L 484 118.6 L 486.6 121 L 487.6 145', .8)
@rec(21, .6)
def P_NECK(A): A.cel(NECK, MAG, 1.2, 0); A.fill(NECK.difference(translate(NECK, -9, 0)), MAG['shadow']); A.stroke('M 437 124 L 437 141', 1.2, MAG['spec']); A.fill(rect(446, 124, 474, 128, 1.6), MAG['deep']); A.ink(NECK, 1.8, INK)
NECKC = NECK.buffer(-3).union(box(433, 105, 484, 125)).union(box(433, 138, 484, 146))
@rec(22, .6)
def P_NECKB(A): A.fill(NECK, '#1b2032'); A.ink(NECK, 1.6, INK)
@rec(23, .6)
def P_NECKF(A): g = NECK.difference(NECKC); A.cel(g, CUT, .5, 1, .5); A.ink(g, 1.6, INK)
def mag_slot(s):
    """s: ustundagi o'rin (0 = eng tepada) -> (x, y, burchak) patron tagligi uchun"""
    t = -.098+s*.0555; a, b = mgp(.1, max(t, 0)), mgp(.93, max(t, 0))
    if t < 0: d = mgp(.5, 0)-mgp(.5, .05); d = d/np.hypot(*d); a = a+d*(-t)*200; b = b+d*(-t)*200
    d = b-a; return b[0], b[1], math.degrees(math.atan2(d[1], d[0]))
def coil(cv, a, b, R, n, w, u=1., pal=SPR, ph=0):
    """yon ko'rinishdagi prujina: orqa va old o'ramlar"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b-a)); d = (b-a)/max(L, 1e-6); m = np.array([-d[1], d[0]]); p = L/n
    def seg(k, front):
        q = np.linspace(0, 1, 9); s0 = (k+(0 if front else .5))*p; along = s0+q*p*.5; ac = R*np.cos(q*math.pi)*(1 if front else -1); return a+np.outer(along, d)+np.outer(ac, m)
    for front in (0, 1):
        for k in range(n):
            q = seg(k, front); P = skia.Path(); P.moveTo(*map(float, q[0])); [P.lineTo(float(x), float(y)) for x, y in q[1:]]
            cv.drawPath(P, pt(INK, 1, w+.9*u)); cv.drawPath(P, pt(pal['base'] if front else pal['shadow'], 1, w))
            if front: Q = skia.Path(); Q.moveTo(*map(float, q[2])); [Q.lineTo(float(x), float(y)) for x, y in q[3:6]]; cv.drawPath(Q, pt(pal['spec'], 1, w*.34))
@rec(19, .5)
def P_FOLL(A): g = shape('M -46 -3 L -4 -4 L -2 4 L -44 5 L -48 1', 1); A.cel(g, HAM, 1, 2.4, 1); A.ink(g, 1.8, INK)
@rec(20, .5)
def P_GUIDE(A):
    g = rect(500, 90.6, 606, 93.4, .5); A.cel(g, STEEL, .5, 1); A.ink(g, 1.2, INK); k = shape('M 603 86 L 609 90 L 611 99 L 604 100', .6); A.cel(k, STEEL, .9, 2); A.ink(k, 1.7, INK)

def at(cv, x=0, y=0, r=0, sx=1, sy=None):
    cv.translate(x, y); cv.rotate(r) if r else None
    if sx != 1 or sy: cv.scale(sx, sx if sy is None else sy)
def put(cv, pic, x=0, y=0, r=0, sx=1, sy=None):
    cv.save(); at(cv, x, y, r, sx, sy); cv.drawPicture(pic); cv.restore()
def halo(cv, g, a, c='#ffe27a', w=5, dx=0, dy=0):
    if a > .01: cv.save(); cv.translate(dx, dy); p = pathof(g); cv.drawPath(p, pt(c, .75*a, w*2, w*.9)); cv.drawPath(p, pt('#fff6cf', a, w*.45)); cv.restore()

def magazine(cv, st, win=0.):
    """magazin o'z joyida; win: ichini ochish 0..1; st: feed (surilish), load"""
    if win < 1: cv.drawPicture(EXT['magazine'])
    if win <= 0: return
    cv.save(); c = mgp(.5, .45); cv.clipPath(skia.Path().addCircle(float(c[0]), float(c[1]), 110*win), True); cv.drawPicture(P_MAGB)
    cv.save(); cv.clipPath(pathof(MAGC.union(rect(424, 60, 492, 146))), True); f = st.get('feed', 0.); n = st.get('n', 11); sq = st.get('squash', 0.)
    rs = [mag_slot((i-f)*(1-.10*sq*(1 if i else 0))+sq*.8) for i in range(n+1)]
    fx, fy, fr = rs[-1]; ba = mgp(.5, .915); mid = np.array([fx, fy])-np.array([math.cos(math.radians(fr)), math.sin(math.radians(fr))])*24
    if st.get('mh'): cv.drawCircle(float(mid[0]), float(mid[1]+16), 34, pt('#ffd766', .35*st['mh'], 0, 12))
    coil(cv, mid, ba, 17, 7, 2.3)
    for i in range(n-1, -1, -1):
        if i == 0 and st.get('top_gone'): continue
        x, y, r = rs[i]; put(cv, P_ROUND, x, y, r)
    put(cv, P_FOLL, fx, fy, fr); cv.restore(); cv.drawPicture(P_MAGF); cv.restore()

def mech(cv, st):
    """ichki mexanizm. st: c rama yo'li 0..84, ham burchak (0 zarba, 66 tarang), trig 0..1, pin 0..1, vib"""
    g = st.get; c = g('c', 0.); lk = cl((c-5)/6); b = max(0., c-11); H = g('h', {})
    cv.drawPicture(P_BACK)
    if g('under'): g('under')(cv)
    if g('mag', 1):     # magazin og'zidagi patronlar
        cv.save(); cv.clipPath(pathof(cav), True); f = g('feed', 0.)
        for i in (3, 2, 1, 0):
            if i == 0 and g('top_gone'): continue
            x, y, r = mag_slot(i-f); put(cv, P_ROUND, x, y+(0 if i-f > .6 else 0), r)
        cv.restore()
    if g('gasfx'): cv.save(); cv.clipPath(pathof(unary_union([bore, port, gascyl, chamber])), True); g('gasfx')(cv); cv.restore()
    # prujina (asosiy)
    cv.drawPicture(P_GUIDE); halo(cv, box(470+c, 86, 604, 98), H.get('spring', 0), w=3)
    # porshen va rama
    pa = g('piston', 1.); rk = g('kick', 0.)
    if pa > 0:
        if pa < 1: cv.saveLayerAlpha(BIG, int(255*pa))
        halo(cv, S_HEAD.union(S_ROD), H.get('piston', 0), w=3, dx=c); put(cv, P_PISTON, c, rk)
        if pa < 1: cv.restore()
    halo(cv, S_CARR, H.get('carr', 0), w=3, dx=c); put(cv, P_CARR, c, 0)
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(469+c, 70, 640, 120)); coil(cv, (470+c, 92), (603, 92), 4.7, 21, 1.25, .6); cv.restore()
    # patron / gilza
    if g('ammo'): g('ammo')(cv)
    # zatvor
    halo(cv, box(430, 104, 500, 116), H.get('bolt', 0), w=3, dx=b)
    a = math.radians(lk*62); put(cv, P_LUGT, b, 104.6, 0, 1, max(.02, math.cos(a)*(1-lk*.55))); put(cv, P_LUGB, b, 112.8, 0, 1, max(.02, 1-lk*.62))
    put(cv, P_BOLT, b); p = g('pin', 0.); put(cv, P_PIN, b-2.2*p+1.2)
    if H.get('pin', 0) > .01: halo(cv, box(432, 109, 506, 111), H['pin'], w=1.4, dx=b-2.2*p)
    if g('pinpulse') is not None:
        x = g('pinpulse'); cv.drawOval(skia.Rect.MakeLTRB(x-9, 107.4, x+9, 112.6), pt('#fff3b0', .9, 0, 1.6)); cv.drawOval(skia.Rect.MakeLTRB(x-5, 109, x+5, 111), pt('#ffffff', 1, 0, .4))
    # kurok va tepki tishi
    h = g('ham', 66.); cv.save(); cv.translate(*HPV); cv.rotate(h); cv.translate(-HPV[0], -HPV[1]); halo(cv, box(506, 107, 516, 134), H.get('ham', 0), w=3); cv.drawPicture(P_HAM); cv.restore()
    for k in range(4): cv.drawCircle(512, 134, 5.6+k*.0, pt(INK, 0, .1))
    cv.save(); cv.translate(*TPV); cv.rotate(-9*g('trig', 0.)); cv.translate(-TPV[0], -TPV[1]); cv.drawPicture(P_SEAR); cv.restore()
    cv.drawPicture(P_METAL)

def ham_for(c, rel):
    """rama orqaga yurganda kurokni bosib tarang qiladi"""
    return max(rel, 76*smooth((c-14)/38)) if rel < 66 else 66+10*smooth((c-30)/20)*smooth((84-c)/1 if c > 84 else 1)
