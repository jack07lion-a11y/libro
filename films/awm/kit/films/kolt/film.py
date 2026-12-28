"""Колти ковбойҳо чӣ тавр кор мекунад: 1080x1920."""
from obj import *
load_subs(HERE+'/audio/subs.json')
G1, G2, G3 = 49.49, 64.93, 73.32; T = timemap([(G1, .55), (G2, 1.0), (G3, .55)]); END = T(81.69)+1.1; N = int(END*FPS)
SHOT = T(48.05); FAN = [T(63.02)+.30*i for i in range(6)]; DROP = T(72.62)
def KV(t, ks): return K(t, [(T(k[0]), *k[1:]) for k in ks])
def C(cv, x, y, z, t, r=0, **k): cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(z, z); colt(cv, t, **k); cv.restore()
def F(cv, x, y, ang, load, R, **k): cv.save(); cv.translate(x, y); face(cv, ang, load, R, **k); cv.restore()
def grab(cv, x, y, z, t, rot, draw, trig=0., thumb=None, flex=.5, s=None, idx=True):
    """to'pponchani dastasidan ushlagan qo'l: kaft orqada, barmoqlar old tomonda"""
    s = s or z*1.62; cv.save(); cv.translate(x, y); cv.rotate(rot); wr = (236*z+66*s, 104*z+30*s); el = (wr[0]+150*s*.55, wr[1]+330*s*.62); arm(cv, ST, wr, -158, el, (el[0]-60, el[1]+700), 'open', s, -1, flex, 'base'); cv.save(); cv.scale(z, z); draw(cv); cv.restore()
    L = [(166, 172, 6, 6, .82, 3), (158, 134, 7, 6, .90, 2), (154, 95, 8, 6, .90, 1)]; wrap(cv, ST, [(a*z, b*z, an, bn, ln, i, 1) for a, b, an, bn, ln, i in L], s)
    if idx: wrap(cv, ST, [((104+6*trig)*z, 106*z, 4, 10, .56, 0, 1)], s*.96)
    b_, an, bn, ln = thumb or ((246, 40), 186, -7, .84); wrap(cv, ST, [(b_[0]*z, b_[1]*z, an, bn, ln, 4, 1)], s); cv.restore()
def pinch_at(cv, P, ang, sh, s, mid, flex=.5, pose='pinch', side=1, L=(360, 330), flip=1):
    a = math.radians(ang); w = V(*P)-rotv(V(152, -14*flip)*s, a); el = ik(sh, w, L[0]*s, L[1]*s, side); arm(cv, ST, w, ang, el, sh, pose, s, flip, flex, 'under'); mid(cv); arm(cv, ST, w, ang, el, sh, pose, s, flip, flex, 'over')
def glow(cv, x=540, y=800, r=430, a=.25): cv.drawCircle(x, y, r, pt('#ffd98a', a, 0, 130))
def muzzle(cv, x, y, s, q, seed=0, n=3): flash(cv, x, y, s, cl(q/.22), seed+int(q*30)); [smoke(cv, x-30-i*46, y-10-i*12, q+.05, 9, i+seed, -22, -22, 9, 1.4) for i in range(n)]
def film_frame(cv, t, a=1.):
    for x0, x1 in ((0, 92), (988, 1080)):
        cv.drawRect(skia.Rect.MakeLTRB(x0, 0, x1, 1920), pt('#0b0a0a', a)); [rr(cv, x0+22, y, x1-22, y+88, 14, pt('#f1e3bd', a)) for y in [i*150+(t*260) % 150 for i in range(-1, 14)]]
    for i in range(5): x = 120+840*rnd(int(t*12)+i, 3); cv.drawLine(x, 0, x+6, 1920, pt('#fff3cf', .10, 2+3*rnd(i, int(t*12))))
def bigx(cv, x, y, r, k): [(cv.drawLine(x-r*k, y-r*s*k, x+r*k, y+r*s*k, pt(I, 1, 62)), cv.drawLine(x-r*k, y-r*s*k, x+r*k, y+r*s*k, pt('#f23a26', 1, 40))) for s in (1, -1)] if k > 0 else None
def qmark(cv, x, y, k, z=1.): cv.save(); cv.translate(x, y); cv.scale(max(.01, k*z), max(.01, k*z)); text(cv, '?', 0, 130, 370, '#ffb23e', 900, out=INK, ow=42); cv.restore()
# ---------- 1. sarlavha
def s_title(cv, t, lt):
    bg(cv, t, 0, -40-16*lt, 1.12+.03*lt, True); glow(cv); k = 1-back((t+.34)/.75, 1.1) if t < .8 else 0; ang = K(t, [(.4, 0.), (1.9, 1140., eout), (2.6, 1200.)]); sp = max(0, 1-abs(t-.8)/.7)
    grab(cv, 500+5*wn(t*.7, 1), 830+5*wn(t*.7, 2), 1.32+.02*lt, t, 5+1.6*wn(t*.7, 3)-k*30, lambda c: colt(c, t, ang=ang, spin=sp), flex=.5+.3*pulse(t, .5, .5)); tag(cv, 'РЕВОЛВЕР', 540, 390, t, .3, T(2.75), None, size=98)
@rec(41, 1.6)
def DOVE(A):
    p = dict(deep='#6d6a86', shadow='#b3b0c6', base='#efeaf0', light='#ffffff', spec='#ffffff'); g = UU([ell(0, 0, 74, 40, -8), circ(-62, -34, 27), shape('M 52 -10 L 142 -34 L 150 -4 L 138 20 L 56 18 Z', 4)]).buffer(-6).buffer(12).buffer(-6); A.cel(g, p, 3, 11, 5); A.ink(g, 2, I); [A.stroke(f'M {x} {y} L {x+44} {y+d}', 1, I, .4, .4) for x, y, d in ((92, -16, -6), (94, 2, 4))]; b = shape('M -86 -36 L -112 -28 L -86 -22 Z', 1); A.cel(b, BRASS, 1, 3); A.ink(b, 1.4, I); A.fill(circ(-68, -40, 5), I); A.fill(circ(-70, -42, 1.8), '#ffffff'); A.stroke('M -104 -28 Q -140 -10 -168 -26', 2.4, '#2f6b3c', .5, .3)
    for x, y, r in ((-122, -8, 40), (-136, -34, -30), (-150, -6, 30), (-160, -40, -20)): l = rotate(ell(x, y, 15, 7), r, origin=(x, y)); A.cel(l, GRN, 1, 3); A.ink(l, 1.2, I)
    [A.stroke(f'M {x} 36 L {x-3} 54', 2.6, '#d5713a', .8, .8) for x in (-8, 14)]
@rec(42, 1.6)
def WING(A): p = dict(deep='#6d6a86', shadow='#a9a6be', base='#dfdae6', light='#ffffff', spec='#ffffff'); g = shape('M -30 0 Q -10 -40 40 -36 L 128 -58 L 112 -36 L 124 -24 L 100 -14 L 104 2 L 74 6 Q 20 26 -30 0 Z', 4); A.cel(g, p, 3, 9, 4); A.ink(g, 1.8, I)
def s_peace(cv, t, lt):
    bg(cv, t, 0, 0, 1.06+.012*lt); glow(cv, 540, 850, 380, .2); z = 1.5; x, y = 530, 1170; cv.drawOval(skia.Rect.MakeLTRB(80, 1378, 1000, 1440), pt('#1a0808', .5, 0, 14)); C(cv, x, 1010, z, t, 0); tag(cv, 'КОЛТ', 540, 410, t, T(3.3), T(4.0), None, size=110); q = eout((t-T(4.5))/.8)
    if t > T(4.5): dx, dy = 330+500*(1-q), 860-600*(1-q)+4*math.sin(t*3); f = 40*math.sin(t*22)*(1-smooth((t-T(5.2))/.3))-6; cv.save(); cv.translate(dx, dy); cv.scale(1.18, 1.18); cv.drawPicture(DOVE); put(cv, WING, -4, -10, f-8*(q > .98)); cv.restore()
    tag(cv, 'МИРОТВОРЕЦ', 540, 400, t, T(4.6), T(5.55), None, size=84); tag(cv, 'СУЛҲОВАР', 540, 400, t, T(5.65), T(6.55), None, size=96)
def s_five(cv, t, lt):
    bg(cv, t, 0, 0, 1.2, True, .25); L = [0]+[0]*5; n = 0
    for i in range(5):
        q = (t-T(8.55)-.21*i)/.22
        if q > 0: L[(3, 2, 4, 1, 5)[i]] = back(q, 1.6); n += 1
    six = [back((t-T(6.95)-.09*i)/.2, 2) for i in range(6)]; F(cv, 540, 800, 0, L, 330*back((lt+.12)/.4, 1.1), gold='#ffb23e')
    if t < T(8.4):
        for i in range(6):
            if six[i] > 0: a = math.radians(60*i); cv.save(); cv.translate(540+184*math.sin(a), 800-184*math.cos(a)); cv.scale(six[i], six[i]); text(cv, str(i+1), 0, 28, 82, '#ffffff', 900, out=I, ow=16); cv.restore()
    stamp(cv, '6 ХОНА', 540, 440, 120, (t-T(7.3))/.25, '#ffffff', -4) if t < T(8.5) else stamp(cv, f'{max(1, n)} ТИР', 540, 440, 140, (t-T(8.55))/.25, '#ffb23e', -4)
    if t > T(10.1): qmark(cv, 540, 610, back((t-T(10.12))/.35, 2.2)*(1+.05*math.sin(t*9)), .45)
def s_later(cv, t, lt): bg(cv, t, -60, 0, 1.14); C(cv, 520, 960, 1.55, t, -3+1.2*math.sin(t*2)); qmark(cv, 700, 560, back(lt/.35, 2.2)*(1+.03*math.sin(t*7)), .9)
# ---------- 1: baraban
def s_out(cv, t, lt):
    bg(cv, t, 0, 0, 1.2, True, .12); z = 2.1; x, y = 560, 700; k = KV(t, [(12.9, 0.), (13.75, 1., smooth)]); a = smooth((t-T(12.35))/.4); C(cv, x, y, z, t, nocyl=k > 0, ang=0) if k > 0 else C(cv, x, y, z, t)
    px, py = x+51*z+30*k, y+(52+k*150)*z; gz = z*(1+.5*k)
    def mid(c): (c.save(), c.translate(x+(0-51*.5*k)*z+30*k, y+k*205*z), c.scale(gz, gz), cyl(c, 40*k+30*math.sin(t*2)*k), c.restore()) if k > 0 else None
    P = (x+(51)*z+30*k+500*(1-a), y+k*205*z+52*gz+500*(1-a)); pinch_at(cv, (P[0]+6, P[1]-10), -118, (1250, 2050), 2.55, mid, flip=1); tag(cv, 'БАРАБАН', 540, 420, t, T(12.8), T(15.0), None, 1, 92)
def s_six(cv, t, lt):
    bg(cv, t, 0, 0, 1.24, True, .25); L = [0]*6
    for i in range(6): q = (t-T(15.75)-.17*i)/.2; L[i] = back(q, 1.5) if q > 0 else 0
    F(cv, 540, 810, 10*lt, L, 345); n = sum(q > 0 for q in L)
    for i in range(6):   # uchib kirayotgan patronlar
        q = (t-T(15.55)-.17*i)/.2
        if 0 < q < 1: a = math.radians(60*i+10*lt); X, Y = 540+192*math.sin(a), 810-192*math.cos(a); cv.save(); cv.translate(X+(X-540)*2*(1-q), Y+(Y-810)*2*(1-q)); cv.rotate(60*i+90); cv.scale(3*(1-q)+.6, 3*(1-q)+.6); put(cv, P_CART); cv.restore()
    stamp(cv, f'{max(1, n)}', 850, 470, 200, (t-T(15.6))/.25, '#ffb23e', -4)
def s_revolve(cv, t, lt):
    bg(cv, t, 0, 0, 1.24, True, .25); w = KV(t, [(17.05, 0.), (19.4, 1500., smooth)]); F(cv, 540, 810, w, (1,)*6, 320); [cv.drawArc(skia.Rect.MakeLTRB(540-r, 810-r, 540+r, 810+r), w*.7+120*i, 60, False, pt(c, .9, wd)) for i in range(3) for r, c, wd in ((385, I, 26), (385, '#ffb23e', 14))]
    for i in range(3): a = math.radians(w*.7+120*i+66); cv.save(); cv.translate(540+385*math.cos(a), 810+385*math.sin(a)); cv.rotate(math.degrees(a)+90); cv.drawPath(pathof(Polygon([(-22, -34), (34, 0), (-22, 34)])), pt(I, 1, 12)); cv.drawPath(pathof(Polygon([(-22, -34), (34, 0), (-22, 34)])), pt('#ffb23e')); cv.restore()
    tag(cv, 'РЕВОЛВЕР', 540, 400, t, T(17.5), T(18.3), None, size=88); tag(cv, 'ЧАРХИДАН', 540, 400, t, T(18.4), T(19.6), None, size=88)
# ---------- 2: kurok
def cockk(t): return KV(t, [(22.2, 0.), (22.75, 1., smooth)])
def s_ham(cv, t, lt):
    bg(cv, t, 40, 0, 1.25, True, .1); h = 0 if t < T(21.9) else KV(t, [(22.3, 0.), (23.1, 1., smooth)]); z = KV(t, [(19.6, 2.0), (21.7, 2.35), (24.4, 2.45)]); x, y = 540-120*z, 900-10*z; pt_ = (HP[0]+(40*math.cos(math.radians(h*HAM))+104*math.sin(math.radians(h*HAM))), HP[1]+40*math.sin(math.radians(h*HAM))-104*math.cos(math.radians(h*HAM))); app = smooth((t-T(21.65))/.45)
    b0 = V(268, 62); tp = V(pt_[0]-10, pt_[1]-10)*app+V(150, 40)*(1-app); d = tp-b0; an = math.degrees(math.atan2(d[1], d[0])) % 360; ln = np.hypot(*d)/(88*1.62)
    grab(cv, x, y, z, t, 0, lambda c: colt(c, t, ang=60*h, ham=h), thumb=(b0, an+14*app, -14*app, ln), flex=.5+.4*h, idx=False)
    tag(cv, 'КУРОК', 480, 420, t, T(20.15), T(21.75), None, 2, 98); 
    if T(22.3) < t < T(23.2): arrow(cv, x+(pt_[0]+30)*z, y+(pt_[1]-60)*z, 25, 120, 34, '#ffb23e', smooth((t-T(22.3))/.2))
def s_three(cv, t, lt):
    bg(cv, t, 0, 0, 1.1, False, .1); h = .5+.5*math.sin(lt*4-1.57); C(cv, 520, 960, 1.6, t, 0, ham=h, ang=60*h)
    stamp(cv, 'СЕ КОР', 540, 440, 150, (t-T(25.4))/.25, '#ffb23e', -4)
    for i in range(3):
        q = back((t-T(25.6)-.22*i)/.3, 2)
        if q > 0: cv.save(); cv.translate(330+i*210, 640); cv.scale(q, q); cv.drawCircle(0, 0, 66, pt(I)); cv.drawCircle(0, 0, 56, pt(('#cf3a2a', '#339ab0', '#33a873')[i])); text(cv, str(i+1), 0, 28, 82, '#fff6dd', 900); cv.restore()
def num(cv, n, c, k, x=880, y=470):
    if k > 0: q = back(k, 2); cv.save(); cv.translate(x, y); cv.scale(q, q); cv.drawCircle(0, 0, 78, pt(I)); cv.drawCircle(0, 0, 66, pt(c)); text(cv, str(n), 0, 34, 98, '#fff6dd', 900); cv.restore()
def s_j1(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .35); h = KV(t, [(27.7, 0.), (29.1, 1., smooth)]); z = 2.7; C(cv, 540-170*z, 850-88*z, z, t, cut=True, ham=h, hl='spring', heat=h, ang=0); num(cv, 1, '#cf3a2a', lt/.3, 200, 1130); tag(cv, 'ФАНАР', 330, 480, t, T(27.7), T(29.6), None, size=70); x, y = 540+20*z, 830+(20-105+110)*z
    if h > .1: arrow(cv, 850, 860, 165, 100, 30, '#ffb23e', h); 
def s_j2(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .35); h = KV(t, [(30.4, 0.), (31.9, 1., smooth)]); z = 3.6
    if t < T(32.33): C(cv, 540-118*z, 860-10*z, z, t, cut=True, ham=h, hl='hand')
    else:
        k = KV(t, [(32.45, 0.), (33.4, 1., smooth)]); F(cv, 540, 830, 60*k, (1,)*6, 330); a = math.radians(-26+60*k); px, py = 540-330*13.5/52, 830+70-110*k; g = shape(f'M {px-34} {py+330} L {px+34} {py+330} L {px+26} {py+40} L {px+40} {py} L {px-16} {py-6} L {px-30} {py+60} Z', 4); cel_(cv, g, TEA, I, 11, 1., 16, 8); arrow(cv, px-90, py+120, -90, 120, 34, '#7fd6e0', math.sin(k*math.pi)); cv.drawPath(pathof(shape('M 500 390 L 580 390 L 540 450 Z', 3)), pt(I, 1, 14)); cv.drawPath(pathof(shape('M 500 390 L 580 390 L 540 450 Z', 3)), pt('#ffb23e')); stamp(cv, '+1', 860, 560, 170, (t-T(33.2))/.25, '#ffb23e', -4)
    num(cv, 2, '#339ab0', lt/.3, 200, 1130); tag(cv, 'ПАНҶА', 330, 480, t, T(30.3), T(32.3), None, size=70)
LOCK = T(36.52)
def s_j3(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .35); b = K(t, [(T(34.8), 0.), (LOCK-.05, .15), (LOCK, 1., ein)]); z = KV(t, [(34.1, 3.6), (36.5, 4.2)]); sx, sy = shake(t, [(LOCK, 14)]); C(cv, 540-88*z+sx, 850-40*z+sy, z, t, cut=True, ham=1, hl='bolt', bolt=b); num(cv, 3, '#33a873', lt/.3, 200, 1130)
    if t > LOCK: sparks(cv, 540, 850+12*z, t-LOCK, 100, 12, 3, '#fff0a8', 8); stamp(cv, 'ЧИҚ!', 700, 480, 190, (t-LOCK)/.2, '#7fdca4', -6)
def s_align(cv, t, lt):
    bg(cv, t, 0, 0, 1.2, True, .3); z = 2.25; x, y = 680, 860; C(cv, x, y, z, t, cut=True, ham=1); k = smooth((t-T(37.6))/.8); x1 = x+100*z; y1 = y+BY*z; L = (x1+30)*k
    for i in range(int(L/46)): cv.drawLine(x1-i*46, y1, x1-i*46-26, y1, pt(I, 1, 14)); cv.drawLine(x1-i*46, y1, x1-i*46-26, y1, pt('#ff5a36', 1, 7))
    tag(cv, 'РӮ БА РӮИ МИЛ', 540, 430, t, T(37.7), T(38.95), None, size=76)
# ---------- 3: spusk
REL = T(42.75)
def s_trig(cv, t, lt):
    bg(cv, t, 0, 0, 1.2, True, .1); q = KV(t, [(40.9, 0.), (41.8, .55, smooth)]); z = 2.3; x, y = 540-120*z, 800-40*z; j = q*3*math.sin(t*40); grab(cv, x, y, z, t, j*.1, lambda c: colt(c, t, ham=1, trig=q, ang=60), trig=q*2, flex=.5+.5*q); tag(cv, 'СПУСК', 540, 420, t, T(39.5), T(41.8), None, 3, 98); arrow(cv, x+40*z, y+112*z, 0, 110, 34, '#ffb23e', smooth((t-T(40.2))/.3))
def s_free(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .35); q = K(t, [(T(41.8), .4), (REL, 1., smooth)]); slow = K(t, [(REL, 1.), (T(43.95), .45, lin)]); z = 3.0; C(cv, 540-165*z, 830-20*z, z, t, cut=True, ham=slow if t > REL else 1, trig=q); 
    if t > REL: sparks(cv, 540-25*z, 830+48*z, t-REL, 60, 8, 3, '#fff0a8', 7); stamp(cv, 'ОЗОД!', 540, 450, 150, (t-REL)/.22, '#ffb23e', -4)
def s_pin(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .35); h = KV(t, [(43.95, .42), (45.75, .16, lin)]); z = KV(t, [(43.95, 4.6), (45.7, 5.2)]); C(cv, 540-118*z, 800+34*z, z, t, cut=True, ham=h); a = math.radians(h*HAM); px = HP[0]-55*math.cos(a)+68.5*math.sin(a); py = HP[1]-55*math.sin(a)-68.5*math.cos(a); tag(cv, 'СӮЗАН', 540, 430, t, T(44.85), T(45.75), (540-118*z+px*z, 800+34*z+py*z), size=88)
HIT = T(46.42)
def s_shot(cv, t, lt):
    h = K(t, [(T(45.75), .16), (HIT, 0., ein)]); burn = K(t, [(T(47.0), 0.), (T(47.95), 1., ein)]); q = t-SHOT; bul = 0 if q < 0 else (410*cl(q/.55)**1.7+(max(0, q-.55)*900)); z, fx, fy = KV(t, [(45.76, 4.8), (47.2, 4.6), (47.9, 4.2), (48.45, 1.8, smooth), (49.4, 1.7)]), KV(t, [(45.76, 100.), (47.2, 60.), (47.9, 40.), (48.5, -112., smooth)]), KV(t, [(45.76, -34.), (48.5, -20.)]); sx, sy = shake(t, [(HIT, 14), (SHOT, 12), (SHOT+.55, 34)]); bg(cv, t, 0, 0, 1.25, True, .3, sx=sx, sy=sy); ga = max(0, 1-max(0, q-.9)/.9); X, Y = 540-fx*z+sx, 820-fy*z+sy; C(cv, X, Y, z, t, cut=True, ham=h, o=dict(burn=burn, bul=bul, ga=ga, hot=max(.2, 1-max(0, q-.6)), gas=1))
    if HIT < t < HIT+.35: star(cv, X+100*z, Y+BY*z, 90*(1-(t-HIT)/.5), 11, 3, '#fff2b8', I, 6); 
    if t > HIT and t < T(46.98): tag(cv, 'ФИШАНГ', 540, 440, t, HIT-.1, T(46.98), None, size=72)
    if T(47) < t < SHOT: tag(cv, 'БОРУТ', 540, 440, t, T(47.0), SHOT, None, size=80)
    if q > .5: muzzle(cv, X-312*z, Y+BY*z, 150, q-.5)
    if q > .5: bx = X-312*z-(q-.5)*2600; cv.save(); cv.translate(bx+230, Y+BY*z); cv.scale(2, 2); put(cv, P_CCUT); cv.restore()
# ---------- 4: zazor
def s_think(cv, t, lt):
    bg(cv, t, 0, 0, 1.16, True, .1); z = 1.6; C(cv, 540, 900, z, t, 0); [smoke(cv, 54, 850, (t*.7+i/3) % 1*1.6, 9, i, -10, -30, 8, 1.6) for i in range(3)]; qmark(cv, 330, 600, back((t-T(50.1))/.35, 2.2)*(t < T(51.95)), .7); bigx(cv, 330, 600, 105, back((t-T(51.98))/.25, 2))
def s_gap(cv, t, lt):
    z = KV(t, [(52.65, 2.4), (54.2, 5.6, smooth), (56.2, 6.6)]); bg(cv, t, 0, 0, 1.3, True, .25); X, Y = 540+2*z, 820+30*z; C(cv, X, Y, z, t, ang=0); k = smooth((t-T(54.4))/.3); 
    if k > 0: gx = X-3.4*z; cv.drawLine(gx, Y-62*z, gx, Y+(0)*z, pt('#ffb23e', .55*k*(.6+.4*math.sin(t*9)), 5*z)); arrow(cv, gx-165, Y-30*z, 0, 120, 36, '#ffb23e', k) ; arrow(cv, gx+165, Y-30*z, 180, 120, 36, '#ffb23e', k)
    tag(cv, 'ЗАЗОР', 540, 420, t, T(53.25), T(56.2), None, 4, 98)
def jet(cv, x, y, t, s, a=1.):
    """tirqishdan yon tomonga (tepaga va pastga) otilgan gaz"""
    for sg in (-1, 1):
        for w, c, L in ((1., '#f0702a', 1.), (.66, '#ffb23e', .82), (.34, '#fff2b8', .6)): n = 9; P = [(x-14*w*s*.3, y)]+[(x+((i/n-.5)*2)*46*w*s*(.6+.4*math.sin(t*40+i*2)), y+sg*L*s*(150+60*math.sin(t*33+i*1.7+w*4))*(1-abs(i/n-.5)*.9)) for i in range(n+1)]+[(x+14*w*s*.3, y)]; g = pathof(soft(Polygon(P).buffer(0), 5)); (cv.drawPath(g, pt(I, a, 12)) if w == 1. else None); cv.drawPath(g, pt(c, a))
def s_gas(cv, t, lt):
    z = 3.4; p = (t-T(56.75)); on = p > 0; q = max(0, p) % .75; sx, sy = shake(t, [(T(56.75)+.75*i, 16) for i in range(2)]); bg(cv, t, 0, 0, 1.3, True, .35, sx=sx, sy=sy); X, Y = 540+3*z+sx, 820+30*z+sy; a = max(0, 1-q/.68) if on else 0; C(cv, X, Y, z, t, ang=0); jet(cv, X-3*z, Y-30*z, t, 2.3*(.5+.5*a), min(1, a*1.8)) if a > 0 else None; cv.drawCircle(X-3*z, Y-30*z, 240*a, pt('#ffb04a', .6*a, 0, 60)) if a > 0 else None
    if a > 0: cv.drawLine(X-3.4*z, Y-52*z, X-3.4*z, Y+5*z, pt('#fff2b8', a, 5*z))
    tag(cv, 'ГАЗИ СӮЗОН', 540, 420, t, T(56.75), T(58.3), None, size=80)
def s_finger(cv, t, lt):
    bg(cv, t, 0, 0, 1.25, True, .2); z = 1.8; x, y = 560, 720; C(cv, x, y, z, t); P = (x-3*z, y+20*z); jet(cv, P[0], y-30*z, t, 1.1, .9*max(0, math.sin(t*8))**.5) ; hx = 150*smooth((t-T(59.3))/.4); s = 2.3; w = (P[0]-70-hx, P[1]+380+hx); arm(cv, ST, w, -72, (w[0]-120, w[1]+520), (w[0]-300, w[1]+1100), 'point', s, 1, .5); bigx(cv, 470, 930, 190, back((t-T(59.05))/.25, 1.8)); stamp(cv, 'НЕ!', 780, 440, 170, (t-T(59.1))/.25, '#ff4a30', -5)
# ---------- kino: kaft bilan urish
def fan_gun(cv, t, lt, x, y, z, times, film=True):
    last = max([f for f in times if f <= t], default=None); nxt = min([f for f in times if f > t], default=None); q = t-last if last is not None else 9; n = sum(f <= t for f in times); h = 0 if q < .10 else smooth((q-.10)/.12) if nxt is not None or last is None else 0
    if last is None: h = smooth((t-(times[0]-.35))/.2) if t < times[0] else 0
    if n >= len(times): h = 0
    kick = max(0, 1-q/.16); ang = 60*(n+h); grab(cv, x+26*kick, y, z, t, 7*kick, lambda c: colt(c, t, ang=ang, ham=h, spin=.6*(0 < h < 1)), trig=1, flex=.8)
    if q < .5: muzzle(cv, x-312*z, y+BY*z-30*kick, 120, q, n*5, 2)
    # ikkinchi qo'l kafti: kurokni orqaga suradi
    a = math.radians(h*HAM); px, py = x+(HP[0]+(46*math.cos(a)+108*math.sin(a)))*z, y+(HP[1]+46*math.sin(a)-108*math.cos(a))*z; s = z*1.5; L = 1-smooth(cl((h if q > .08 else 0))); wx, wy = px+185*z+20*L, py-112*z-70*(1-h); arm(cv, ST, (wx, wy), 158, (wx+190*z, wy-190*z), (wx+420*z, wy-560*z), 'open', s, -1, .6)
def s_fan(cv, t, lt):
    sx, sy = shake(t, [(f, 24) for f in FAN]); bg(cv, t, -20, 0, 1.15, True, .1, sx=sx, sy=sy); film = t < FAN[0]-.05; tm = [T(61.05)+.38*i for i in range(5)] if film else FAN; tm = [T(99)] if film else FAN
    if film: # sekin namoyish: kaft bilan urish harakati
        h = .5-.5*math.cos(max(0, t-T(60.9))*5.2); x, y, z = 555, 900, 1.12; grab(cv, x, y, z, t, 0, lambda c: colt(c, t, ham=h, ang=60*h), flex=.6); a = math.radians(h*HAM); px, py = x+(HP[0]+(46*math.cos(a)+108*math.sin(a)))*z, y+(HP[1]+46*math.sin(a)-108*math.cos(a))*z; wx, wy = px+185*z+20*(1-h), py-112*z-60*(1-h); arm(cv, ST, (wx, wy), 158, (wx+190*z, wy-190*z), (wx+420*z, wy-560*z), 'open', z*1.5, -1, .6)
        film_frame(cv, t); tag(cv, 'ФИЛМ', 400, 420, t, T(60.15), T(62.95), None, size=84)
    else: fan_gun(cv, t, lt, 560+sx, 900+sy, 1.12, FAN); n = sum(f <= t for f in FAN); stamp(cv, f'{n}', 260, 560, 250, .3+(t-FAN[max(0, n-1)])*3, '#ffb23e', -5) if n else None; film_frame(cv, t)
def bottle(cv, x, y, s, c): p = dict(deep='#0f2c22', shadow='#1d5a40', base=c, light='#8fd9a0', spec='#ffffff'); g = shape('M -30 0 L -30 -96 Q -28 -118 -12 -130 L -12 -170 L 12 -170 L 12 -130 Q 28 -118 30 -96 L 30 0 Z', 4); g = translate(sscale(g, s, s, origin=(0, 0)), x, y); cel_(cv, g, p, I, 8, 1., 16, 8); cv.drawLine(x-14*s, y-88*s, x-14*s, y-20*s, pt('#ffffff', .7, 7)); q = translate(sscale(rect(-30, -76, 30, -30), s, s, origin=(0, 0)), x, y); cv.drawPath(pathof(q), pt('#f0dcb0')); cv.drawPath(pathof(q), pt(I, 1, 5)); cv.drawPath(pathof(translate(sscale(rect(-14, -186, 14, -168, 3), s, s, origin=(0, 0)), x, y)), pt('#7a4524'))
def s_miss(cv, t, lt):
    bg(cv, t, 80, 0, 1.12); [bottle(cv, x, 1390, 2.2, c) for x, c in ((330, '#33a873'), (560, '#b9772c'), (790, '#4a86a8'))]
    H = [(210, 820), (445, 1010), (680, 760), (905, 1010), (450, 700), (890, 690)]
    for i, (x, y) in enumerate(H):
        q = (t-T(65.75)-.16*i)/.12
        if q > 0: k = back(q, 2); cv.save(); cv.translate(x, y); cv.scale(k, k); star(cv, 0, 0, 62, 12, i, '#ffe3a0', I, 6); cv.drawCircle(0, 0, 24, pt(I)); cv.restore()
    stamp(cv, 'ЗЕБО', 400, 480, 130, (t-T(65.0))/.25, '#7fdca4', -4) if t < T(65.75) else stamp(cv, 'ВАЛЕ ДУШВОР', 540, 480, 110, (t-T(66.75))/.25, '#ff4a30', -4)
# ---------- 5 o'q siri
def s_secret(cv, t, lt): bg(cv, t, 0, 0, 1.24, True, .3); F(cv, 540, 830, 8*math.sin(t*2), (0, 1, 1, 1, 1, 1), 330, gold='#ffb23e'); qmark(cv, 540, 640, back(lt/.35, 2.2)*(1+.05*math.sin(t*9)), .45); stamp(cv, 'СИРРИ 5 ТИР', 540, 440, 110, (t-T(67.95))/.25, '#ffb23e', -4)
def s_rest(cv, t, lt): bg(cv, t, 0, 0, 1.3, True, .35); z = KV(t, [(69.1, 3.4), (71.2, 5.2)]); X, Y = 540-108*z, 800+32*z; C(cv, X, Y, z, t, cut=True); r = 80+14*math.sin(t*8); cv.drawCircle(X+103*z, Y+BY*z, r, pt(I, 1, 18)); cv.drawCircle(X+103*z, Y+BY*z, r, pt('#ff4a30', 1, 9)); stamp(cv, 'ХАТАР!', 540, 460, 140, (t-T(70.25))/.25, '#ff4a30', -4)
def s_drop(cv, t, lt):
    sx, sy = shake(t, [(DROP, 46)]); q = t-DROP; bg(cv, t, 0, 0, 1.12, sx=sx, sy=sy); hit = T(72.55); z = 1.25; u = cl((t-T(71.55))/(hit-T(71.55))); y = -200+u*u*1330; r = 62*u-14
    if t > hit: d = t-hit; y = 1130-300*max(0, math.sin(cl(d/.8)*math.pi))*.6; r = 48-54*eout(d/.9)
    cv.save(); cv.translate(500+sx, y); cv.rotate(r, 150, 40); cv.scale(z, z); colt(cv, t, ham=0, spin=0); 
    if 0 <= q < .6: muzzle(cv, -312, BY, 110, q)
    cv.restore()
    if t < T(71.6): s = 2.2; w = (820, 520-160*lt); arm(cv, ST, w, 168, (1010, 760), (1250, 1300), 'open', s, -1, .4)
    if t > hit: [smoke(cv, 640+i*60, 1370, t-hit+.05, 9, i, 20*(i-1), -12, 8, 1.2, ('#b97a4a', '#e2ad74', '#f7d9a4')) for i in range(3)]
    stamp(cv, 'БУМ!', 640, 500, 210, q/.2, '#ff4a30', -8)
def s_empty(cv, t, lt):
    bg(cv, t, 0, 0, 1.3, True, .35); z = KV(t, [(73.35, 3.0), (75.6, 3.4)]); X, Y = 540-90*z, 800+20*z; C(cv, X, Y, z, t, cut=True, load=(0, 1, 1, 1, 1, 1)); k = smooth((t-T(74.7))/.3); (cv.save(), cv.translate(X, Y), cv.scale(z, z), cv.drawPath(pathof(rect(-3, BY-17, 105, BY+17, 5)), pt('#7fdca4', k, 3.4)), cv.restore()) if k > 0 else None; tag(cv, 'ХОНАИ ХОЛӢ', 540, 420, t, T(74.75), T(76.05), None, size=82)
    if t > T(75.35): q = back((t-T(75.35))/.3, 2); P = skia.Path().moveTo(740, 1120).lineTo(810, 1190).lineTo(940, 1040); cv.save(); cv.translate(840, 1110); cv.scale(q, q); cv.translate(-840, -1110); cv.drawPath(P, pt(I, 1, 54)); cv.drawPath(P, pt('#39c46a', 1, 32)); cv.restore()
# ---------- savol: Kolt yoki AK
sys.path.insert(0, AK); import importlib.util as _iu
_sp = _iu.spec_from_file_location('akgun', AK+'/gun.py'); akgun = _iu.module_from_spec(_sp); _sp.loader.exec_module(akgun)
akgun.Art = SkArt; AKP = akgun.gun()[0].parts
def ak(cv, x, y, z): cv.save(); cv.translate(x, y); cv.scale(z, z); cv.translate(-440, -140); [cv.drawPicture(p) for n, p in AKP.items() if isinstance(p, skia.Picture)]; cv.restore()
def s_quest(cv, t, lt):
    bg(cv, t, 0, 0, 1.1, False, .15); a = 1.6*math.sin(t*2.2); k = 1-back(lt/.5, 1.1); C(cv, 570-900*k, 640, 1.3, t, a, ang=0); ak(cv, 540+1000*k, 1130, 1.08); fc = lambda v: 1+.10*pulse(t, T(v), .5)
    tag(cv, 'КОЛТ', 300, 440, t, T(78.6), 1e9, None, size=80); tag(cv, 'АК-47', 300, 1010, t, T(79.35), 1e9, None, size=80)
    if T(76.6) < t < T(80.35): qmark(cv, 330, 800, back((t-T(76.6))/.35, 2.2)*(1+.04*math.sin(t*8)), .62) if 0 else qmark(cv, 850, 780, back((t-T(76.6))/.35, 2.2)*(1+.04*math.sin(t*8)), .5) if t < T(79.3) else None
    if t > T(80.35): q = back((t-T(80.35))/.35, 2); cv.save(); cv.translate(660, 900); cv.scale(q*.9, q*.9); g = UU([rect(-300, -130, 300, 110, 60), Polygon([(-150, 90), (-40, 90), (-170, 200)])]); cv.drawPath(pathof(g), pt(INK, 1, 24)); cv.drawPath(pathof(g), pt('#fff8e6')); L = 'НАВИС!'; n = int(cl((t-T(80.55))/.5)*len(L)); text(cv, L[:n]+('|' if int(t*4) % 2 else ''), 0, 34, 124, '#d23a26', 900); cv.restore()
S = [(-1, s_title), (T(2.8), s_peace), (T(6.55), s_five), (T(10.86), s_later), (T(12.13), s_out), (T(15.02), s_six), (T(17.08), s_revolve), (T(19.56), s_ham), (T(24.3), s_three), (T(26.78), s_j1), (T(29.59), s_j2), (T(34.07), s_j3), (T(37.03), s_align), (T(38.95), s_trig), (T(41.8), s_free), (T(43.96), s_pin, 1), (T(45.75), s_shot, 1), (T(49.5), s_think), (T(52.62), s_gap), (T(56.22), s_gas), (T(58.3), s_finger), (T(60.04), s_fan), (T(64.95), s_miss), (T(67.5), s_secret), (T(69.1), s_rest), (T(71.18), s_drop), (T(73.33), s_empty), (T(76.06), s_quest)]
ACT = [T(12.16), T(19.58), T(38.97), T(52.65), T(67.53)]
def frame(cv, t):
    play(cv, t, S); counter(cv, t, T(12.1), T(75.95), ACT, 5); karaoke(cv, t, T); ilmafzo(cv); f = smooth((t-(END-.3))/.3)
    if f > 0: cv.drawColor(col('#000000', f))
if __name__ == '__main__': run(frame, N, HERE, T)
