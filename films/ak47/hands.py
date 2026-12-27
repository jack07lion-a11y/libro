"""Klassik multfilm qo'llari: tapered barmoqlar + kaft + shimarilgan yeng."""
from inner import *
SK = dict(deep='#7a3420', shadow='#b9603c', base='#e79a68', light='#f9c08f', spec='#ffe9cc'); SI = '#35100c'
SLV = dict(deep='#0f1f33', shadow='#1c3552', base='#30567d', light='#5583ab', spec='#a9cbe2'); CUF = dict(deep='#274766', shadow='#4a7193', base='#7ea5c0', light='#b0cfdf', spec='#eef8fb')
def cap(*q):
    """(x,y,r) zanjiri -> silliq barmoq"""
    g = unary_union([unary_union([circ(*a), circ(*b)]).convex_hull for a, b in zip(q, q[1:])]); return soft(g, .8)
def limb(A, g, w=1.9, p=SK, low=3.2, dx=0): A.cel(g, p, 1.5, low, low*.42, dx=dx); A.ink(g, w, SI)
def nail(A, x, y, a, b, r): n = ell(x, y, a, b, r); A.fill(n, '#ffd9bd'); A.fill(n.difference(translate(n, .4, 1)), '#fff3e4'); A.ink(n, .8, '#8a3f2a')
def sleeve(A, x0, y0, x1, y1, w0, w1):
    """bilak (x0,y0) dan (x1,y1) gacha, uchida qaytarilgan yeng"""
    d = np.array([x1-x0, y1-y0]); L = np.hypot(*d); d = d/L; m = np.array([-d[1], d[0]]); P = lambda s, v: tuple(np.array([x0, y0])+d*s+m*v)
    arm = Polygon([P(0, -w0), P(L*.45, -w0*1.12), P(L, -w1), P(L, w1), P(L*.45, w0*1.1), P(0, w0)]); limb(A, soft(arm, 2), 2.1, low=6)
    s = soft(Polygon([P(L*.52, -w1*1.12), P(L+1500, -w1*1.55), P(L+1500, w1*1.55), P(L*.52, w1*1.12)]), 3); A.cel(s, SLV, 3, 11, 5, dx=-3)
    A.clip(s)
    for k, (a, b) in enumerate(((.75, -.5), (1.0, .3), (1.35, -.2), (1.6, .5), (1.95, -.6), (2.3, .1), (2.7, -.4), (3.2, .4))): q = np.array([P(L*a+14*math.sin(t*2.6)-16*t, w1*(b+t*.9)) for t in np.linspace(0, 1, 16)]); A.stroke(q, 2.6, SLV['deep'], op=.8); A.stroke(q+[2.4, 1.6], 1.6, SLV['light'], op=.8)
    A.end(); A.ink(s, 2.2, INK)
    c = soft(Polygon([P(L*.42, -w1*1.2), P(L*.42+24, -w1*1.3), P(L*.42+24, w1*1.3), P(L*.42, w1*1.2)]), 3); A.cel(c, CUF, 2.4, 9, 4, dx=-3); A.ink(c, 2.1, INK); q = np.array([P(L*.42+20, v*w1) for v in np.linspace(-1.2, 1.2, 12)]); A.stroke(q, .9, CUF['deep'], .8, .8)

@rec(31, 1.05)
def H_SUP(A):     # tayanch qo'l: kaft pastda, bosh barmoq oldinda. Kaft markazi (0,0), ushlangan narsa yuqorida
    sleeve(A, 34, 26, 128, 108, 21, 25)
    for q in (((-34, -4, 9.5), (-39, 8, 9.5), (-28, 20, 9)), ((-22, 2, 9.8), (-24, 15, 9.8), (-12, 26, 9))): limb(A, cap(*q))
    pal_ = soft(unary_union([shape('M -30 -9 Q 0 -4 34 -12 Q 52 -4 54 14 Q 52 36 38 44 Q 14 44 -6 30 Q -26 20 -30 -9'), cap((-14, 8, 11), (6, 26, 13), (36, 28, 17))]), 3); limb(A, pal_, 2.1, low=6)
    th = cap((34, 6, 14), (14, -8, 11.5), (-8, -21, 9.6), (-27, -26, 7.8)); A.cel(th, SK, 1.8, 4.6, 2); A.ink(th, 2, SI); A.fill(soft(cap((34, 6, 12.6), (24, 1, 12)), 2), SK['base']); A.fill(cap((40, 9, 12), (26, 8, 7)), SK['base'])
    nail(A, -28, -28.4, 5.2, 3.3, 10); A.stroke('M 1 -23.6 Q 4 -17 2 -12', 1, SI, op=.8); A.stroke('M -3 -25 Q -.6 -19 -2 -14.6', .8, SI, op=.7); A.stroke('M 14 20 Q 26 26 40 20', 1.2, SI, op=.7); A.stroke('M 20 -9 Q 8 -17 -8 -24', 2.4, SK['spec'], op=.8)
@rec(32, 1.05)
def H_GRIP_B(A):  # dastadagi qo'l, dasta ORQASIDA: kaft cheti, bilak va ko'rsatkich barmoq ildizi
    sleeve(A, 640, 196, 726, 262, 24, 27); g = soft(unary_union([cap((606, 158, 13), (628, 172, 19), (640, 196, 23)), cap((622, 200, 20), (642, 212, 20))]), 3); limb(A, g, 2.1, low=7)
@rec(33, 1.05)
def H_GRIP_F(A):  # dasta OLDIDA: uchta barmoq uchi va bosh barmoq
    for x, y, L in ((568, 212, 34), (561.5, 195, 36), (557, 177.5, 35)):
        g = cap((x, y, 9.2), (x+L*.55, y+1.5, 8.8), (x+L, y+3, 7.4)); limb(A, g, 1.9, low=4); nail(A, x+L+.4, y+1.6, 4.6, 3.1, 5); A.stroke(f'M {x+L*.42} {y-7} Q {x+L*.5} {y} {x+L*.43} {y+6}', .9, SI, op=.7); A.stroke(f'M {x-2} {y-5.4} L {x+L*.35} {y-4.8}', 2, SK['spec'], op=.8)
    th = cap((634, 172, 13), (614, 162, 10.6), (592, 160.5, 8)); A.cel(th, SK, 1.7, 4, 1.8); A.ink(th, 1.9, SI); A.fill(cap((636, 174, 11.6), (630, 172, 10.6)), SK['base']); nail(A, 591, 158.6, 5, 3.1, 4); A.stroke('M 610 154.6 Q 612.6 160 611 166', .9, SI, op=.7); A.stroke('M 626 163 Q 612 156 600 156', 2.1, SK['spec'], op=.8)
@rec(34, 1.0)
def H_INDEX(A):   # tepkidagi ko'rsatkich barmoq (skoba ichida)
    g = cap((575, 157, 8), (556, 157.4, 7.4), (540, 158, 6.6)); limb(A, g, 1.8, low=3.4); nail(A, 537.6, 156.6, 3.4, 2.7, -4); A.stroke('M 556 150.8 Q 558 157 556.4 163', .9, SI, op=.7); A.stroke('M 544 154 L 566 153', 1.7, SK['spec'], op=.8)
@rec(35, 1.05)
def H_TOP(A):     # yuqoridan ushlaydigan qo'l: bosh barmoq oldinda pastga, bilak o'ngga-yuqoriga
    sleeve(A, 34, -34, 116, -132, 21, 25)
    for q in (((-32, -14, 9), (-40, -2, 8.6), (-37, 9, 7.6)), ((-20, -20, 10), (-26, -6, 9), (-23, 7, 8))): limb(A, cap(*q))
    p = soft(unary_union([cap((-14, -20, 13), (8, -32, 15), (34, -34, 19)), cap((0, -14, 12), (30, -20, 17))]), 3); limb(A, p, 2.1, low=6)
    th = cap((30, -18, 13), (14, -4, 11), (-2, 10, 8.6)); A.cel(th, SK, 1.7, 4.4, 2); A.ink(th, 2, SI); A.fill(cap((33, -22, 12), (27, -17, 11)), SK['base']); nail(A, -3.4, 10.6, 4.8, 3.3, -44); A.stroke('M 10 -8 Q 14 -2 20 2', .9, SI, op=.7); A.stroke('M -20 -30 Q 6 -44 30 -46', 2.6, SK['spec'], op=.8)
