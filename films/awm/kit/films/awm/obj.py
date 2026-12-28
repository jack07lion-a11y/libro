"""AW (Arctic Warfare): yon ko'rinish (og'zi o'ngda), kesma, fon (qishki tog' tongi). Stvol o'qi y=0."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from arm2d import *
from arm2d import _cel as cel_
I = '#0d1210'
# qishki qo'l: oq-kulrang kamuflyaj yeng, to'q qo'lqop
WINTER = dict(SOLDIER, cloth=dict(deep='#56627a', shadow='#8d99b0', base='#cfd8e8', light='#f4f8ff', spec='#ffffff'), blot='#7d8aa3', ink='#160f12')
GRN = dict(deep='#22301f', shadow='#3b4c30', base='#5d6f45', light='#849763', spec='#c5d3a0')
OLV = dict(deep='#2f2a17', shadow='#534b29', base='#7c7040', light='#aa9d63', spec='#efe4ae')
BLK = dict(deep='#07090d', shadow='#151a22', base='#2a3240', light='#4c596c', spec='#b9cbe0')
STL = dict(deep='#252b35', shadow='#48525f', base='#76828f', light='#aab6c0', spec='#f2fbff')
BRASS = dict(deep='#4e2f0c', shadow='#94601c', base='#d9a23c', light='#f6d272', spec='#fff6cc')
COPP = dict(deep='#5a200e', shadow='#97421f', base='#d5713a', light='#f7a867', spec='#ffe0b8')
RED = dict(deep='#4f0f0c', shadow='#8f221a', base='#cf3a2a', light='#f27a54', spec='#ffd0b0')
BLU = dict(deep='#10234a', shadow='#1f4384', base='#3a72c8', light='#76aaf0', spec='#e2f3fb')
TEA = dict(deep='#0e3440', shadow='#1b5e70', base='#339ab0', light='#7fd6e0', spec='#e6fdff')
PUR = dict(deep='#2c1650', shadow='#4b2a82', base='#7a4cc0', light='#ab83e6', spec='#f0e2ff')

def htube(A, g, p, sp=True):
    x0, y0, x1, y1 = g.bounds; h = y1-y0; A.fill(g, p['base']); A.clip(g); A.fill(rect(x0-3, y0+h*.60, x1+3, y1+3), p['shadow']); A.fill(rect(x0-3, y0+h*.84, x1+3, y1+3), p['deep']); A.fill(rect(x0-3, y0+h*.16, x1+3, y0+h*.42), p['light'])
    if sp: A.stroke(f'M {x0+(x1-x0)*.04} {y0+h*.28} L {x0+(x1-x0)*.86} {y0+h*.28}', h*.09/A.u, p['spec'], .2, .2)
    A.end()
def part(A, g, p, ink=1.8, top=3, low=8, deep=3): A.cel(g, p, top, low, deep, 1.2); A.ink(g, ink, I)
def screw(A, x, y, r=5.5): part(A, circ(x, y, r), BLK, 1.1, .8, 2, 0); A.stroke(f'M {x-r*.6} {y-r*.3} L {x+r*.6} {y+r*.3}', .9, '#000000')

# ---------- korpus (yashil), bosh barmoq teshigi bilan
HOLE = shape('M -318 46 Q -300 30 -262 32 Q -232 38 -234 62 Q -244 92 -290 96 Q -326 94 -318 46 Z', 8)
STOCK = shape('M -484 4 L -330 2 Q -300 -2 -276 6 L -214 14 L -186 -8 L -150 -16 L 250 -12 L 262 -2 L 262 26 L 244 40 L 40 46 L 20 54 L -96 56 L -112 50 L -172 50 Q -190 62 -188 92 L -206 132 L -262 138 Q -276 122 -300 118 L -372 120 L -484 150 Z', 6).difference(HOLE)
@rec(2, .8)
def P_STOCK(A):
    part(A, STOCK, GRN, 2.2, 4, 14, 5); A.clip(STOCK); A.scuffs(STOCK, 90, GRN['shadow'], (3, 12), .5, .5, 20); A.stroke('M -140 6 L 246 8', 1.2, GRN['deep'], .2, .2); A.stroke('M -470 40 L -352 34', 1.2, GRN['deep'], .2, .2); A.end(); A.ink(STOCK, 2.2, I)
    part(A, shape('M -484 -2 L -512 2 L -516 150 L -484 154 Z', 5), BLK, 2); part(A, rect(-448, -16, -330, 4, 7), BLK, 1.6)
    for x, y in ((-452, 30), (-420, 112), (-360, 62), (-132, 24), (-40, 34), (60, 24), (168, 16), (230, 16)): screw(A, x, y)
    g = shape('M -206 56 Q -196 112 -128 108 Q -100 98 -96 56 L -106 56 Q -114 94 -134 97 Q -184 102 -194 56 Z', 2); part(A, g, BLK, 1.4, 1.5, 4, 0)
@rec(3, .8)
def P_TRIG(A): part(A, shape('M -160 48 L -146 48 Q -142 74 -156 92 Q -164 94 -161 84 Q -154 70 -160 48 Z', 2), STL, 1.4, 1.2, 3, 0)
@rec(4, .8)
def P_MAG(A): part(A, shape('M -92 50 L 6 46 L 14 116 Q 14 126 4 126 L -82 130 Q -92 130 -92 120 Z', 4), BLK, 2); [A.stroke(f'M {x} 62 L {x+5} 116', 1, BLK['light'], .2, .2) for x in (-60, -34, -10)]; part(A, rect(-96, 120, 18, 134, 5), BLK, 1.4)
@rec(5, .8)
def P_ACT(A):   # quti (harakat qismi)
    g = rect(-186, -34, 60, 2, 7); htube(A, g, BLK); A.ink(g, 1.9, I); g = rect(-96, -26, -2, -6, 6); A.fill(g, '#05070a'); A.ink(g, 1.2, I); htube(A, rect(-92, -22, -6, -10, 4), STL, False)
@rec(6, .8)
def P_BARREL(A):
    g = shape('M 56 -26 L 330 -20 L 604 -12 L 604 12 L 330 18 L 56 22 Z', 2); htube(A, g, BLK); A.ink(g, 1.9, I); g = rect(58, -29, 82, 25, 3); htube(A, g, BLK, False); A.ink(g, 1.3, I)
@rec(7, .8)
def P_BRAKE(A):   # og'iz tormozi: (0,0) = stvol uchi
    g = rect(-4, -20, 68, 20, 5); htube(A, g, GRN); A.ink(g, 1.8, I); [part(A, rect(x, -12, x+11, 12, 5), BLK, 1.1, 1, 3, 0) for x in (10, 30, 50)]
@rec(8, .8)
def P_SCOPE(A):
    for x in (-140, -20): part(A, rect(x, -62, x+24, -34, 3), BLK, 1.5)
    part(A, rect(-164, -44, 26, -32, 3), BLK, 1.3)
    g = rect(-170, -100, 88, -62, 5); htube(A, g, OLV); A.ink(g, 1.9, I)
    g = shape('M 80 -100 L 128 -112 L 190 -112 L 190 -50 L 128 -50 L 80 -62 Z', 3); htube(A, g, OLV); A.ink(g, 1.9, I); g = rect(186, -116, 214, -46, 6); htube(A, g, BLK); A.ink(g, 1.7, I)
    g = shape('M -168 -100 L -214 -108 L -250 -108 L -250 -54 L -214 -54 L -168 -62 Z', 3); htube(A, g, OLV); A.ink(g, 1.8, I); g = rect(-272, -112, -246, -50, 6); htube(A, g, BLK); A.ink(g, 1.7, I)
    g = rect(-98, -108, -44, -58, 8); part(A, g, OLV, 1.7); g = rect(-90, -132, -52, -106, 4); part(A, g, BLK, 1.5); [A.stroke(f'M {x} -128 L {x} -110', .9, BLK['light'], .3, .3) for x in range(-84, -54, 7)]; part(A, circ(-71, -82, 16), OLV, 1.5, 1.5, 4, 0); screw(A, -71, -82, 6)
    for x in (-236, -220, 96, 176): htube(A, rect(x, -110 if x < 0 else -112, x+9, -52 if x < 0 else -50), BLK, False)
@rec(9, .8)
def P_HANDLE(A):   # zatvor dastasi: (0,0) = o'q (stvol o'qi), pastga osilgan
    g = shape('M -10 -6 L 10 -6 L -10 54 L -26 50 Z', 2); part(A, g, STL, 1.5, 1.5, 3, 0); part(A, circ(-21, 58, 17), BLK, 1.8)
def handle(cv, lift=0., pull=0., x=-112): put(cv, P_HANDLE, x-96*pull, -14, lift*112)
def rifle(cv, lift=0., pull=0., trig=0., brake=True, mag=(0, 0), scope=True, stock=True):
    put(cv, P_MAG, *mag); put(cv, P_BARREL); (put(cv, P_BRAKE, 602, 0) if brake else None); put(cv, P_ACT)
    if pull: g = pathof(rect(-186-96*pull, -30, -180, -2, 6)); cv.drawPath(g, pt(I, 1, 6)); cv.drawPath(g, pt(STL['base']))
    put(cv, P_TRIG, -6*trig, 0, trig*6)
    if stock: put(cv, P_STOCK)
    if scope: put(cv, P_SCOPE)
    handle(cv, lift, pull)

# ---------- patron, (0,0) = gilza orqasi, o'ngga
@rec(10, .7)
def P_CASE(A):
    g = shape('M 0 -14 L 70 -13 L 82 -9 L 94 -9 L 94 9 L 82 9 L 70 13 L 0 14 Z', 1); htube(A, g, BRASS); A.ink(g, 1.5, I); g = rect(-5, -15, 3, 15, 1); htube(A, g, BRASS, False); A.ink(g, 1.2, I)
@rec(11, .7)
def P_BULLET(A):
    g = shape('M 92 -8.5 L 112 -8.5 Q 134 -7 144 0 Q 134 7 112 8.5 L 92 8.5 Z', 1); htube(A, g, COPP); A.ink(g, 1.4, I)
def cart(cv, x, y, s=1., bullet=True): put(cv, P_CASE, x, y, 0, s); (put(cv, P_BULLET, x, y, 0, s) if bullet else None)

# ---------- KESMA (yaqin plan). Koordinata: qulfak o'qi y=0, patron xonasi x=0..150
def steel(cv, g, c='#8b97a3', h='#4b5663'):
    P = pathof(g); cv.drawPath(P, pt(I, 1, 9)); cv.drawPath(P, pt(c)); cv.save(); cv.clipPath(P, True); x0, y0, x1, y1 = g.bounds
    for x in np.arange(x0-(y1-y0), x1, 13): cv.drawLine(float(x), float(y1), float(x+(y1-y0)), float(y0), pt(h, 1, 3))
    cv.restore(); cv.drawPath(P, pt(I, 1, 3.5))
def cel(cv, g, p, w=3.4): cel_(cv, g, p, I, w, 1., 7, 3.4, 3)
def coilh(cv, x0, x1, y, r, n=9, p=RED): coil(cv, y, x0, x1, r, n, 5.5, (I, p['base'], p['spec']), horiz=True)
def cut(cv, t=0., lift=0., pull=0., cock=0., pin=0., sear=0., fed=1., spent=False, empty=None, mag=4, follow=0., gas=0., bul=0., lock=None):
    """kesma: miltiqning markazi. lift 0..1 dasta, pull 0..1 qulfak orqada, cock: sim-prujina siqilgan, pin: zarbdor oldinga"""
    lock = 1-lift if lock is None else lock
    # quti va stvol devorlari
    steel(cv, UU([rect(-430, -78, 176, -44, 4), rect(120, -78, 460, -24, 4)]), '#7f8b99')
    steel(cv, UU([rect(-430, 44, -130, 62, 4), rect(120, 24, 460, 70, 4)]), '#7f8b99')
    cv.drawRect(skia.Rect.MakeLTRB(-430, -44, 150, 44), pt('#141922'))
    cv.drawRect(skia.Rect.MakeLTRB(146, -24, 462, 24), pt('#141922'))
    cv.drawRect(skia.Rect.MakeLTRB(236, -10, 462, 10), pt('#232b38'))
    for x in range(250, 460, 40): cv.drawLine(x, -10, x+22, 10, pt('#6d7d92', 1, 4))
    # qulflash halqasi
    for y in (-44, 30): steel(cv, rect(100, y, 120, y+14, 2), '#c3a24a', '#7a5f1d')
    # tirdon
    well = rect(-24, 44, 160, 196, 8); cv.drawPath(pathof(well), pt(I, 1, 10)); cv.drawPath(pathof(well), pt('#1c222d'))
    n = mag; top = 56+follow
    for i in range(n): cart(cv, -6+i % 2*4, top+i*27, 1., True)
    fy = top+n*27-6; fol = rect(-14, fy, 148, fy+13, 4); cel(cv, fol, GRN, 2.8)
    z = [(20 if i % 2 else 128, fy+13+(188-fy-13)*i/5) for i in range(6)]
    for a, b in zip(z, z[1:]): cv.drawLine(*a, *b, pt(I, 1, 13)); cv.drawLine(*a, *b, pt(TEA['base'], 1, 7)); cv.drawLine(a[0], a[1]-2, b[0], b[1]-2, pt(TEA['spec'], .8, 2))
    cel(cv, rect(-24, 186, 160, 200, 4), BLK)
    # patron xonada
    dx = 0 if fed >= 1 else -150*(1-fed)
    if empty is not None: put(cv, P_CASE, -172*pull-4+empty[0], empty[1], empty[2])
    elif fed > 0: cart(cv, 6+dx+(bul*0), 0 if fed > .6 else 44*(1-fed/.6), 1., bul <= 0 and not spent)
    if bul > 0: put(cv, P_BULLET, 6+bul, 0)
    if gas > 0: gasfill(cv, 100, min(460, 100+bul+20), -9, 9, t, 1, gas, 30, 24); gasfill(cv, 12, 96, -10, 10, t, 1, gas, 20, 14)
    # qulfak (korpusi ko'k), orqaga pull*190
    bx = -190*pull
    cv.save(); cv.translate(bx, 0)
    body = rect(-262, -30, 2, 30, 6); cel(cv, body, BLU)
    cv.drawRect(skia.Rect.MakeLTRB(-236, -17, -6, 17), pt('#0c1018'))
    # tishlar: burilganda ko'rinishi o'zgaradi
    for sg in (-1, 1):
        h = 6+22*lock
        for j in range(3): x = -52+j*18; cel(cv, rect(x, min(sg*29, sg*(29+h*.5)), x+13, max(sg*29, sg*(29+h*.5)), 2), PUR if lock < .5 else BRASS, 2.4)
    # zarbdor va fanar
    tail = -212-34*cock+34*pin
    cel(cv, rect(tail, -7, tail+40, 7, 3), STL, 2.6)
    cel(cv, rect(tail+40, -4, -12+10*pin, 4, 2), STL, 2.2)
    coilh(cv, tail+42, -40, 0, 12, 11)
    cel(cv, rect(-44, -15, -34, 15, 3), STL, 2.2)
    # dasta
    ang = math.radians(20+70*(1-lift)); hx, hy = -196, 0; ex, ey = hx-26*math.cos(ang), hy+(118*(1-lift)+16)
    cv.drawLine(hx, hy+22, ex, ey, pt(I, 1, 26)); cv.drawLine(hx, hy+22, ex, ey, pt(STL['base'], 1, 16)); cel(cv, circ(ex, ey+10, 25), BLK)
    cv.restore()
    # spusk va shoptalo
    sy = 24*sear
    cel(cv, shape(f'M {-254+bx*0} {32+sy} L -228 {32+sy} L -232 {50+sy} L -262 {52+sy} Z', 1), PUR)
    cv.save(); cv.translate(-236, 74); cv.rotate(18*sear)
    cel(cv, shape('M -26 -22 L 20 -22 L 14 -6 L -20 -6 Z', 1), TEA); cel(cv, shape('M -8 -8 L 10 -8 Q 18 36 -8 70 Q -20 72 -14 60 Q 0 32 -8 -8 Z', 3), TEA); cv.drawCircle(0, -10, 6, pt(I)); cv.drawCircle(0, -10, 3.4, pt('#ffd27a')); cv.restore()

# ---------- fon: qishki tong
@rec(31, 4.)
def SKY(A):
    for i in range(100): u = i/99; c = hexmix('#101c3d', '#4a6da6', min(1, u/.5)) if u < .5 else hexmix('#4a6da6', '#ffc9a0', min(1, (u-.5)/.32)); A.fill(rect(-300, -100+i*14, 1800, -83+i*14), c)
    A.cv.drawCircle(720, 900, 330, pt('#ffd9a8', .6, 0, 100)); A.fill(circ(720, 900, 120), '#fff0d2'); rg = random.Random(4)
    for i in range(70): A.cv.drawCircle(rg.uniform(-200, 1600), rg.uniform(0, 620), rg.uniform(1, 3), pt('#ffffff', rg.uniform(.3, .8)))
@rec(32, 3.)
def MNT(A):
    for base, amp, c, s, seed in ((1010, 330, '#3f5688', '#cfdcf5', 2), (1130, 250, '#2b3f6c', '#a9bde6', 7)):
        rg = random.Random(seed); xs = list(range(-300, 1900, 190)); ys = [base-(amp*rg.uniform(.45, 1) if i % 2 else amp*rg.uniform(0, .2)) for i in range(len(xs))]; g = Polygon(list(zip(xs, ys))+[(1900, 2400), (-300, 2400)]); A.fill(g, c)
        for i in range(1, len(xs)-1, 2): x, y = xs[i], ys[i]; cap = Polygon([(x, y), (x+70, y+70), (x+34, y+60), (x+12, y+92), (x-20, y+56), (x-62, y+74)]); A.fill(cap.intersection(g), s)
@rec(33, 3.)
def PINE(A):
    A.fill(rect(-300, 1250, 1800, 2400), '#c4d4ee'); [A.fill(ell(100+k*330, 1262+(k % 2)*24, 300, 36), '#e6eefc') for k in range(6)]; rg = random.Random(9)
    for x, h in ((-60, 520), (60, 380), (190, 270), (900, 300), (1020, 470), (1150, 350), (1290, 560), (-200, 420)):
        A.fill(rect(x-9, 1240-h*.25, x+9, 1290), '#20262f')
        for k in range(5): y = 1240-h+k*h*.18; w = h*.09+k*h*.045; g = Polygon([(x, y-h*.12), (x+w, y+h*.11), (x+w*.35, y+h*.08), (x, y+h*.13), (x-w*.35, y+h*.08), (x-w, y+h*.11)]); A.fill(g, '#173042' if k % 2 else '#1d3a4e'); A.fill(g.difference(translate(g, 6, 10)), '#dce8fa')
@rec(34, 3.)
def TBL(A):   # qor bosgan yog'och stol
    p = dict(deep='#1f130f', shadow='#3c2419', base='#62402a', light='#94653f', spec='#ffc27a'); g = rect(-300, 1350, 1800, 2500, 6); A.cel(g, p, 5, 0, 0); A.ink(g, 2, I)
    for i in range(7): A.stroke(f'M -300 {1440+i*110} L 1800 {1446+i*110}', 2, p['deep'], .6, .6)
    for i in range(26): A.stroke(f'M {-300+i*90} {1390+(i*67) % 500} L {-150+i*90} {1394+(i*67) % 500}', .9, p['shadow'], .1, .1)
    s = UU([rect(-300, 1334, 1800, 1366, 14)]+[ell(-220+i*150, 1366+(i % 3)*7, 70, 16) for i in range(14)]); A.cel(s, dict(deep='#8ca3c8', shadow='#b7c9e6', base='#e8f0fd', light='#ffffff', spec='#ffffff'), 4, 12, 0); A.ink(s, 1.4, I)
BW, BH = 1400, 2100
def _r(p, b=0): return raster(p, BW, BH, 1, b)
L_ = [(p, _r(p), _r(p, 9)) for p in (SKY, MNT, PINE, TBL)]
def bg(cv, t, x=0, y=0, z=1., blur=False, dark=0., sx=0, sy=0):
    for i, (p, a, b) in enumerate(L_):
        k = (.15, .35, .65, 1.)[i]; layer(cv, b if blur and i < 3 else a, BW, BH, 60*k*(i < 3)-x*k+sx*k, -y*k+sy*k, 1+(z-1)*k+.02)
    for i in range(70): u = (t*.06*(1+rnd(i, 1))+rnd(i, 2)) % 1; cv.drawCircle(1100*rnd(i, 3)+40*math.sin(t*.7+i), -20+1500*u, 2+4*rnd(i, 4), pt('#ffffff', .35+.4*rnd(i, 5)))
    if dark: cv.drawColor(col('#0a1224', dark))
