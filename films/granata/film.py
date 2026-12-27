"""Граната чӣ тавр кор мекунад: 1080x1920. python3 film.py still a.png v3.2 ... | render n k"""
from obj import *
load_subs(HERE+'/audio/subs.json')
GB = 56.39; T = timemap([(4.86, .25), (GB, 1.35)]); END = T(74.33)+1.1; N = int(END*FPS); BOOM = T(GB-.02)+.05
def KV(t, ks): return K(t, [(T(k[0]), *k[1:]) for k in ks])
ST = SOLDIER
def w_(t, i=0, a=1.): return a*wn(t*.7, i)
# ---------- qo'l bilan ushlash
def hold(cv, x, y, z, t, rot, draw, s=2.6, thumb=0., flex=.5, rise=0):
    """granata kaftda: kaft orqada, barmoqlar old tomondan"""
    cv.save(); cv.translate(x, y+rise); cv.rotate(rot); wr = (205*s/2.6, 250*s/2.6); el = (330+8*wn(t, 2), 860); arm(cv, ST, wr, -139, el, (900, 1500), 'open', s, 1, flex, 'base'); cv.save(); cv.scale(z, z); draw(cv); cv.restore(); q = s/2.6; g = 6*math.sin(t*2.1)*.4
    wrap(cv, ST, [(-150*q, (150-i*84)*q+20, 6-3*i+g*.2, 4, (1.0, .98, .95, .9)[i]*1.0, (3, 2, 1, 0)[i], 1) for i in range(4)], s)
    wrap(cv, ST, [(196*q, 70*q, -168+22*thumb, -10-8*thumb, 1.12, 4, 1)], s); cv.restore()
def pinch_at(cv, P, ang, sh, s, mid, flex=.5, pose='pinch', side=1, L=(360, 330)):
    """chimchilagan barmoqlar P nuqtada; mid(cv) - barmoqlar orasidagi buyum"""
    a = math.radians(ang); w = V(*P)-rotv(V(152, -14)*s, a); el = ik(sh, w, L[0]*s, L[1]*s, side); arm(cv, ST, w, ang, el, sh, pose, s, 1, flex, 'under'); mid(cv); arm(cv, ST, w, ang, el, sh, pose, s, 1, flex, 'over')
def G(cv, x, y, z, t, r=0, **k): cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(z, z); gren(cv, t, **k); cv.restore()
def table_shadow(cv, x, y, w): cv.drawOval(skia.Rect.MakeLTRB(x-w, y-22, x+w, y+26), pt('#120a05', .55, 0, 12))
# ---------- 1. sarlavha
def s_title(cv, t, lt):
    bg(cv, t, 0, -40-20*lt, 1.12+.03*lt, True); k = 1-back((t+.32)/.75, 1.1) if t < .8 else 0; cv.drawCircle(500, 820, 430, pt('#ffd08a', .20, 0, 120))
    hold(cv, 500+w_(t, 1, 5), 985+w_(t, 2, 6), 3.6+.05*lt, t, -8+w_(t, 3, 1.6)+k*20, lambda c: gren(c, t, ringa=math.sin(t*5)*.6), 2.75, .3*pulse(t, .75, .2), .5+.5*pulse(t, .6, .5), k*900)
    tag(cv, 'ГРАНАТА', 540, 330, t, .35, T(2.32), None, size=96)
# ---------- 2. kinodagi tish
def face(cv, t, bite, hurt):
    """kino qahramoni: bandana, jag'i keng. bite 0..1 tishlagan; hurt - og'riq"""
    p = ST['skin']; I = '#2a0f0a'; J = 7*math.sin(t*34)*bite*(1-hurt)
    def cel(g, pal, w=8, lo=22, top=8, deep=0): _cel_(cv, g, pal, I, w, 1., lo, top, deep)
    neck = shape('M 250 1250 Q 260 1420 60 1560 L 40 2050 L 960 2050 L 900 1560 Q 730 1440 740 1230 Z', 10); cel(neck, p, 9, 60, 6, 30); [tap(cv, bez((x, 1330), (x+d*.5, 1420), (x+d, 1560)), 9, p['deep'], .8) for x, d in ((330, 40), (640, -30))]
    vest = shape('M -60 1640 Q 160 1560 210 1580 Q 480 1760 760 1580 Q 860 1550 1140 1660 L 1140 2100 L -60 2100 Z', 10); cel(vest, ST['cloth'], 9, 50, 12, 24)
    for x, sg in ((196, -1), (806, 1)): cel(ell(x, 860, 52, 92, 6*sg), p, 8, 20, 6, 8); tap(cv, bez((x-8*sg, 810), (x+20*sg, 850), (x-4*sg, 910)), 8, p['deep'], .8)
    head = shape(f'M 230 560 Q 220 340 500 330 Q 780 340 772 560 L 784 930 Q 780 1150 660 {1300+J} Q 500 {1372+J} 340 {1300+J} Q 222 1150 218 930 Z', 12); cel(head, p, 10, 46, 10, 16); cv.save(); cv.clipPath(pathof(head), True)
    cv.drawPath(pathof(shape('M 218 1000 Q 300 1080 330 1190 Q 500 1100 670 1190 Q 700 1080 790 1000 L 790 1400 L 210 1400 Z', 8)), pt('#8a4a36', .5)); [cv.drawLine(x, y, x+3, y+9, pt('#3a1a14', .55, 3)) for x, y in [(240+520*rnd(i, 1), 1040+290*rnd(i, 2)) for i in range(150)]]; cv.restore()
    for sg in (-1, 1): tap(cv, bez((500+sg*245, 950), (500+sg*200, 1040), (500+sg*225, 1130)), 9, p['deep'], .7); cv.drawPath(pathof(ell(500+sg*165, 905, 74, 40, -14*sg)), pt(p['light'], .8))
    b = shape('M 210 600 Q 220 300 500 290 Q 780 300 790 600 Q 500 520 210 600 Z', 6); cel(b, dict(deep='#4a0d0d', shadow='#8a1a18', base='#c9302a', light='#ee6a4c', spec='#ffc2a0'), 9, 36, 14, 14); w = 24*math.sin(t*6)
    cel(shape(f'M 780 540 Q 880 {500+w} 980 {560+w} Q 900 {600+w} 960 {680+w} Q 850 {650+w*.6} 776 588 Z', 5), dict(deep='#4a0d0d', shadow='#8a1a18', base='#c9302a', light='#ee6a4c', spec='#ffc2a0'), 8, 16, 7)
    for sg in (-1, 1):   # ko'zlar
        x, y = 500+sg*142, 742; R = 50+26*hurt; cv.drawOval(skia.Rect.MakeLTRB(x-72-8*hurt, y-R, x+72+8*hurt, y+R), pt(I)); cv.drawOval(skia.Rect.MakeLTRB(x-64-8*hurt, y-R+8, x+64+8*hurt, y+R-8), pt('#fff8ea')); r = 27-11*hurt; ex = (14*(1-hurt)); cv.drawCircle(x+ex, y+6, r, pt('#5b3216')); cv.drawCircle(x+ex, y+6, r*.55, pt('#0c0806')); cv.drawCircle(x+ex-8, y-4, r*.3, pt('#ffffff'))
        if hurt < .5: cv.save(); cv.clipPath(skia.Path().addOval(skia.Rect.MakeLTRB(x-72, y-R, x+72, y+R)), True); cv.drawPath(pathof(Polygon([(x-90, y-70), (x+90, y-70), (x+90, y-24+(12 if sg < 0 else -10)), (x-90, y-24+(-10 if sg < 0 else 12))])), pt(p['shadow'])); cv.restore()
        br = shape(f'M {x-sg*78} {676+34*(1-hurt)-40*hurt} Q {x} {640-46*hurt} {x+sg*92} {640-20*hurt} L {x+sg*88} {670-20*hurt} Q {x} {676-46*hurt} {x-sg*74} {712+20*(1-hurt)-40*hurt} Z', 3); cv.drawPath(pathof(br), pt('#1c0d08', 1, 8)); cv.drawPath(pathof(br), pt('#3a1d10'))
    tap(cv, bez((468, 770), (430, 890), (470, 930)), 9, I); tap(cv, bez((440, 925), (500, 962), (560, 925)), 11, I); cv.drawOval(skia.Rect.MakeLTRB(490, 850, 530, 915), pt(p['light'], .9))
    if hurt < .5: tap(cv, bez((600, 640), (632, 760), (640, 860)), 10, '#a8543c', .9); tap(cv, bez((598, 640), (628, 760), (636, 860)), 4, '#ffc9a4', .9)
    mw, mh = 170-30*hurt, 54+62*hurt; m = soft(Polygon([(500+mw*math.cos(a), 1080+J*.5+mh*math.sin(a)*(1 if math.sin(a) > 0 else .8)) for a in np.linspace(0, 6.283, 40)[:-1]]), 4); cv.drawPath(pathof(m), pt(I, 1, 22)); cv.drawPath(pathof(m), pt('#5d1414')); cv.save(); cv.clipPath(pathof(m), True)
    for rw, y0, y1 in ((0, 1080-mh-6, 1080-6-hurt*42), (1, 1080+4+J*.5+hurt*52, 1080+mh+20)):
        for i in range(7):
            x = 500+(i-3)*50; br_ = hurt > 0 and rw == 0 and i == 4
            if br_: cv.drawPath(pathof(Polygon([(x-23, y0), (x+23, y0), (x+22, y0+20), (x+8, y0+12), (x-4, y0+28), (x-22, y0+14)])), pt('#fff7e2')); continue
            rr(cv, x-24, y0, x+24, y1, 9, pt('#1c0d08')); rr(cv, x-22, y0, x+21, y1-3, 8, pt('#fff7e2')); cv.drawRect(skia.Rect.MakeLTRB(x+10, y0+4, x+20, y1-8), pt('#d9c7a4', .8))
    cv.restore()
    if hurt > 0:
        for sg in (-1, 1): q = (t*1.6+.5*(sg > 0)) % 1; x = 500+sg*(230+60*q); y = 800+260*q*q; cv.drawPath(pathof(UU([Point(x, y).buffer(17), Polygon([(x-15, y-6), (x+15, y-6), (x-sg*8, y-42)])])), pt(I, 1, 6)); cv.drawPath(pathof(UU([Point(x, y).buffer(17), Polygon([(x-15, y-6), (x+15, y-6), (x-sg*8, y-42)])])), pt('#8fd8f0'))
from arm2d import _cel as _cel_
def film_frame(cv, t, a=1.):
    for x0, x1 in ((0, 92), (988, 1080)):
        cv.drawRect(skia.Rect.MakeLTRB(x0, 0, x1, 1920), pt('#0b0a0a', a))
        for i in range(-1, 14): y = i*150+(t*260) % 150; rr(cv, x0+22, y, x1-22, y+88, 14, pt('#f1e3bd', a))
    for i in range(5): x = 120+840*rnd(int(t*12)+i, 3); cv.drawLine(x, 0, x+6, 1920, pt('#fff3cf', .10, 2+3*rnd(i, int(t*12))))
def s_movie(cv, t, lt):
    TB = T(4.86)+.32; hurt = smooth((t-TB)/.10); sx, sy = shake(t, [(TB, 26)]); cv.save(); cv.translate(sx, sy); z = K(t, [(T(2.4), 1.0), (T(4.7), 1.10), (TB+.12, 1.22, eout), (T(6.6), 1.16)]); cv.translate(500, 1000); cv.scale(z, z); cv.translate(-500, -1000)
    c0, c1 = ('#f0a63a', '#b8421e') if not hurt else ('#3f8fa0', '#1d4c60')
    cv.drawColor(col(c1)); [cv.drawPath(pathof(Polygon([(500, 1000), (500+2200*math.cos(a+t*.25), 1000+2200*math.sin(a+t*.25)), (500+2200*math.cos(a+.17+t*.25), 1000+2200*math.sin(a+.17+t*.25))])), pt(c0, .75)) for a in np.arange(0, 6.28, .349)]
    face(cv, t, smooth((t-T(3.0))/.4), hurt); pull = 14*math.sin(t*31)*smooth((t-T(3.1))/.4)*(1-hurt)+K(t, [(TB, 0.), (TB+.12, 170., eout), (TB+.5, 130.)])
    # tortayotgan qo'l
    gx, gy = 830+pull*.8, 1235+pull*.35; cv.save(); cv.translate(gx, gy); cv.rotate(-62+6*math.sin(t*9)*(1-hurt)); z2 = 3.0
    arm(cv, ST, (150, 190), -140, (440, 560), (620, 1300), 'open', 2.15, 1, 1., 'base'); cv.save(); cv.scale(z2, z2); gren(cv, t, head=False); cv.restore(); wrap(cv, ST, [(-140, 118-i*70, 6-3*i, 4, 1., (3, 2, 1, 0)[i], 1) for i in range(4)], 2.15); wrap(cv, ST, [(150, 50, -168, -10, 1.1, 4, 1)], 2.15); cv.restore()
    if hurt > 0:   # uchib ketgan tish
        q = t-TB; x, y = 548-250*q, 1010-900*q+900*q*q; cv.save(); cv.translate(x, y); cv.rotate(-700*q); cv.scale(1.7, 1.7); g = shape('M -20 -22 Q 0 -32 20 -22 Q 26 0 14 30 Q 6 34 2 10 Q -4 34 -14 30 Q -26 0 -20 -22 Z', 2); cv.drawPath(pathof(g), pt(INK, 1, 9)); cv.drawPath(pathof(g), pt('#fffaf0')); cv.drawPath(pathof(g.difference(translate(g, -6, -5))), pt('#d8c9a8')); cv.restore(); star(cv, 545, 1045, 190*(1-cl(q/.28)), 11, 4, '#fff3b4', INK, 5); sparks(cv, 545, 1045, q, 190, 12, 5, '#ffffff', 9)
    cv.restore(); film_frame(cv, t)
    if t < TB: tag(cv, 'ФИЛМ', 540, 366, t, T(2.42), TB, None, size=78)
    else: tag(cv, 'ҲАЁТ', 540, 366, t, TB+.05, T(6.58), None, size=78)
# ---------- 3. savol, stol ustida
def s_why(cv, t, lt):
    z = 3.5+1.1*smooth(lt/1.5); bg(cv, t, 30*lt, -30, 1.1+.06*lt, True); table_shadow(cv, 540, 1392, 250); G(cv, 560+20*lt, 1130+90*smooth(lt/1.5), z, t, pin=0, ringa=.8*math.sin(t*4)); k = back((t-T(6.62))/.4, 2.4)
    cv.drawCircle(330, 600, 230, pt('#ffb23e', .20*cl(k), 0, 70)); cv.save(); cv.translate(290, 700); cv.rotate(-8+5*math.sin(t*3)); cv.scale(max(.01, k), max(.01, k)); text(cv, '?', 0, 120, 420, '#ffb23e', 900, out=INK, ow=44); cv.restore()
@rec(31, 3.)
def LEMON(A):
    g = UU([ell(0, 0, 92, 66), ell(94, 2, 24, 16), ell(-92, 0, 16, 14)]).buffer(-6).buffer(10).buffer(-4); A.cel(g, dict(deep='#8a5a0c', shadow='#d19a1c', base='#f7ce33', light='#ffec7a', spec='#fffbd8'), 7, 22, 9, 3, dx=6); A.clip(g); [A.fill(circ(-80+160*A.rng.random(), -50+100*A.rng.random(), 1.8), '#c98f1a', .7) for _ in range(90)]; A.fill(ell(-34, -30, 26, 11, -18), '#fffbd8', .9); A.end(); A.ink(g, 1.7, '#3a2206')
    l = shape('M -96 -6 Q -128 -64 -70 -92 Q -52 -44 -90 -8 Z', 2); A.cel(l, dict(base='#5f9a3a', light='#9bcf5a', shadow='#35641f', deep='#1f3d12', spec='#e2ffb0'), 3, 8, dx=3); A.stroke('M -93 -10 Q -92 -56 -72 -84', .7, '#1f3d12'); A.ink(l, 1.2, INK)
def s_f1(cv, t, lt):
    bg(cv, t, -20+10*lt, 0, 1.05+.02*lt, True); table_shadow(cv, 420, 1392, 260); G(cv, 420, 1108, 3.45, t, ringa=.6*math.sin(t*4)*math.exp(-lt)); tag(cv, 'Ф-1', 760, 560, t, T(8.72), T(11.32), (470, 760), size=104)
    q = t-T(10.15)
    if q > 0: k = cl(q/.5); y = K(q, [(0, 300.), (.36, 1292., ein), (.52, 1210., eout), (.68, 1292., ein), (.76, 1272., eout), (.86, 1292., ein)]); x = 800+30*smooth(q); sq = 1+.16*math.exp(-abs(q-.36)/.05); table_shadow(cv, x, 1370, 130*cl(q/.36)); cv.save(); cv.translate(x, y+14*(sq-1)*5); cv.rotate(-160*(1-smooth(q/.9))+8*math.sin(t*2)); cv.scale(1.3*sq, 1.3/sq); cv.drawPicture(LEMON); cv.restore(); tag(cv, 'ЛИМОНКА', 740, 960, t, T(10.42), T(11.32), None, size=62)
LK = [(0, -132), (30, -110), (0, -118), (0, -60), (0, -8)]
def s_chain(cv, t, lt):
    k = smooth(lt/.6); bg(cv, t, 0, -40*k, 1.1+.05*k, True, .35*k); G(cv, 500, 1085, 4.3, t, cut=165*smooth(lt/.9), cy=-50, ringa=.4*math.sin(t*3)); P = [(-44, -126), (56, -66), (0, -128), (0, -60), (0, -8)]
    X = [(230, 560), (850, 640), (860, 440), (858, 850), (850, 1060)]; X[0] = (190, 470)
    ts = [T(12.05)+.42*i for i in range(5)]
    for i in range(5):
        a = back((t-ts[i])/.35, 2.2)
        if t < ts[i]: continue
        x, y = X[i]; tx, ty = 500+P[i][0]*4.3, 1085+P[i][1]*4.3; g = eout((t-ts[i]-.05)/.3); cv.drawLine(x, y, x+(tx-x)*g, y+(ty-y)*g, pt(INK, 1, 13)); cv.drawLine(x, y, x+(tx-x)*g, y+(ty-y)*g, pt('#fff1c9', 1, 6)); cv.drawCircle(tx, ty, 13*g, pt('#ff8a2a')); cv.save(); cv.translate(x, y); cv.scale(max(a, .01), max(a, .01)); cv.drawCircle(6, 9, 62, pt('#05080e', .5)); cv.drawCircle(0, 0, 62, pt(INK)); cv.drawCircle(0, 0, 53, pt('#d23a26')); cv.drawArc(skia.Rect.MakeLTRB(-43, -43, 43, 43), 200, 70, False, pt('#ffffff', .5, 6)); text(cv, str(i+1), 0, 27, 76, '#fff6dd', 900); cv.restore()
# ---------- 1-qadam: cheka
def pincam(t): return KV(t, [(14.6, (-6, -122, 6.2)), (17.2, (-8, -124, 6.8)), (17.7, (12, -118, 6.4)), (19.4, (14, -118, 6.8)), (20.0, (20, -131, 12.5)), (21.0, (20, -131, 13.2)), (21.5, (-14, -126, 6.8)), (22.4, (-26, -126, 6.2))])
def s_pin(cv, t, lt):
    x, y, z = pincam(t); z *= .92; bg(cv, t, x*3, y*2, 1.35+.12*(z-6)/6, True, .12); sh = 0
    lk = T(17.6) < t < T(19.4); ub = KV(t, [(21.0, 1.), (21.75, .12)]); pull = KV(t, [(21.7, 0.), (22.35, 46., ein)]); st = smooth((t-T(20.9))/.5)*(1-smooth((t-T(21.8))/.2)); jx = .5*math.sin(t*43)*st
    cv.save(); camera(cv, x+shake(t, [(T(17.72), 1.), (T(18.3), 1.), (T(18.9), 1.)])[0], y, z, 1.5*wn(t*.5), 540, 800); cv.save()
    if lk: cv.rotate(1.2*math.sin(t*26)*max(pulse(t, T(17.72), .15), pulse(t, T(18.3), .15), pulse(t, T(18.9), .15)), 0, -150)
    gren(cv, t, pin=pull+jx, bend=ub, ringa=.35*math.sin(t*3)*(1-st)); cv.restore(); cv.restore()
    f = lambda a, b: (540+(a-x)*z, 800+(b-y)*z)
    tag(cv, 'ЧЕКА', 640, 420, t, T(15.3), T(17.35), f(-20, -132), 1, 88)
    if t > T(20.8) or t < T(17.0):
        k = K(t, [(T(14.7), 0.), (T(15.5), 1.), (T(16.8), 1.), (T(17.1), 0., ein)]) if t < T(17.2) else smooth((t-T(20.85))/.35); P = V(*f(-60-pull-jx, -122)); P = P+V(-700, 420)*(1-k)
        def ringfront(c): c.save(); camera(c, x, y, z, 1.5*wn(t*.5), 540, 800); put(c, P_RING, -pull-jx-42, -126, 0); c.restore()
        pinch_at(cv, (P[0], P[1]), -6+4*math.sin(t*2), (-420, 1700), 2.7, ringfront, .4+.6*st, side=-1)
    if lk:   # qulf
        q = back((t-T(17.6))/.4, 2)*(1-ein((t-T(19.15))/.2)); hit = max(pulse(t, b, .12) for b in (T(17.72), T(18.3), T(18.9))); cv.save(); cv.translate(236, 1090); cv.scale(max(q, .01)*(1+.12*hit), max(q, .01)*(1+.12*hit)); cv.rotate(8*math.sin(t*40)*hit)
        g = shape('M -62 -10 L -62 -60 Q -62 -130 0 -130 Q 62 -130 62 -60 L 62 -10 L 34 -10 L 34 -60 Q 34 -100 0 -100 Q -34 -100 -34 -60 L -34 -10 Z', 1); _cel_(cv, g, ALU, INK, 9, 1., 10, 5); g = rect(-92, -22, 92, 124, 18); _cel_(cv, g, BRASS, INK, 9, 1., 26, 8, 12); cv.drawCircle(0, 40, 21, pt(INK)); cv.drawPath(pathof(shape('M -9 46 L 9 46 L 16 92 L -16 92 Z')), pt(INK)); cv.restore()
    if T(19.9) < t < T(21.35):   # qayrilgan uchlar
        a = smooth((t-T(19.9))/.3)*(1-smooth((t-T(21.1))/.2)); ex, ey = f(30, -132)
        for sg in (-1, 1): arrow(cv, ex-10, ey+sg*(230+16*math.sin(t*9)), -90 if sg > 0 else 90, 96, 30, '#ffb23e', a)
# ---------- 2-qadam: richag
def s_lever(cv, t, lt):
    p = smooth((t-T(25.2))/.5); rel = 6*(1-p)*max(0, math.sin((t-T(23))*2.4)); bg(cv, t, 20, -40, 1.14+.03*lt/5, True); cv.save(); z0 = KV(t, [(22.4, 1.), (25.1, 1.08), (28.1, 1.18)]); cv.translate(520, 860); cv.scale(z0, z0); cv.translate(-520, -860)
    hold(cv, 480+w_(t, 1, 4), 900+w_(t, 2, 5), 3.7, t, -4+w_(t, 3, 1.2), lambda c: gren(c, t, pin=None), 2.7, -.5+1.1*p, .4+.8*p+.12*math.sin(t*22)*p); cv.restore()
    tag(cv, 'ФИШАНГ', 380, 420, t, T(23.05), T(25.2), (660, 700), 2, 84)
    if T(25.5) < t < T(28.15): a = smooth((t-T(25.5))/.3); [arrow(cv, 1010+18*math.sin(t*7), y, 180, 120, 38, '#ffb23e', a) for y in (850, 1010)]; stamp(cv, 'ҲЕҶ ЧИЗ', 540, 440, 104, (t-T(26.7))/.35, '#7fe0a0')
# ---------- 3-qadam: ichkarida
FLY = T(32.54); HIT = FLY+.62; HIT2 = T(38.84)
def tipv(t):
    if t < FLY: return -112-1.2*math.sin(t*37)*smooth((t-T(31.2))/.3)*.4
    if t < T(36.9): return K(t, [(FLY, -112.), (FLY+.5, -110.), (T(35.5), -106.), (T(35.6), -95., ein), (T(35.7), -97.), (T(35.8), -95.)]) if t < T(36.9) else -95
    if t < T(40.55): return K(t, [(T(38.55), -112.), (HIT2, -95., ein), (HIT2+.08, -97.), (HIT2+.16, -95.)])
    return -95.
def world(cv, t, x, y, z, r=0, cut=400, sh=(), dark=.3, ax=540, ay=820, **k):
    sx, sy = shake(t, sh); bg(cv, t, x*2, y*2, 1.5, True, dark); cv.save(); camera(cv, x, y, z, r, ax+sx, ay+sy); k.setdefault('o', {}).setdefault('tip', tipv(t)); gren(cv, t, cut=cut, **k); cv.restore(); return lambda a, b: (ax+sx+(a-x)*z, ay+sy+(b-y)*z)
def leverfly(cv, x, y, z, t, t0):
    q = t-t0
    if q <= 0: return
    cv.save(); cv.translate(x+(560*q+200*q*q), y-1150*q+1500*q*q); cv.rotate(540*q); cv.scale(z, z); cv.translate(-40, 80); cv.drawPicture(P_LEVER); cv.restore()
def s_strk(cv, t, lt):
    x, y, z = KV(t, [(28.1, (0, -80, 4.4)), (29.0, (0, -118, 9.6)), (30.6, (0, -118, 10.4)), (31.0, (0, -128, 12.0)), (32.45, (0, -128, 13.0)), (32.75, (12, -100, 5.2), eout), (34.0, (6, -112, 8.6)), (35.4, (0, -104, 13.0)), (35.52, (0, -100, 15.0)), (36.9, (0, -98, 16.4))]); fl = t >= FLY
    f = world(cv, t, x, y, z, 0, 400*smooth(lt/.5), [(FLY, 12), (T(35.6), 26)], pin=None, lever=not fl, o=dict(spark=pulse(t, T(35.6), .16)*1.0)); leverfly(cv, *f(38, -90), z, t, FLY)
    tag(cv, 'УДАРНИК', 380, 420, t, T(28.8), T(30.75), f(0, -122), 3, 82); tag(cv, 'ФАНАР', 720, 430, t, T(30.95), T(32.5), f(6, -138), None, 72)
    if T(30.95) < t < FLY: a = smooth((t-T(31))/.3); arrow(cv, *f(26, -147), 90, 110, 36, '#ff6a3a', a); arrow(cv, *f(26, -122), -90, 80, 30, '#ff6a3a', a)
    if T(33.7) < t < T(35.55): a = smooth((t-T(33.7))/.3); arrow(cv, *f(22, -130-3*math.sin(t*8)), 90, 170, 44, '#ffb23e', a)
    tag(cv, 'КАПСЮЛ', 700, 1130, t, T(35.75), T(36.95), f(3, -91), None, 72)
def s_match(cv, t, lt):
    q = (t-T(36.95)); mv = K(t, [(T(37.1), 0.), (T(37.75), 1., ein)]); lit = smooth((t-T(37.7))/.12); bg(cv, t, 0, 0, 1.3, True, .3)
    bx = shape('M 70 1010 L 700 945 L 730 1225 L 100 1300 Z', 8); _cel_(cv, bx, dict(deep='#2a1208', shadow='#5a2a14', base='#8c4322', light='#c26a38', spec='#ffc08a'), INK, 11, 1., 34, 10, 12); cv.save(); cv.clipPath(pathof(bx), True); [cv.drawCircle(120+820*rnd(i, 1), 930+370*rnd(i, 2), 3+4*rnd(i, 3), pt('#3a180c', .7)) for i in range(420)]; cv.restore()
    hx, hy = 170+330*mv+(t-T(37.75))*30*(t > T(37.75)), 985-52*mv-260*smooth((t-T(37.8))/.6)
    if lit > 0:
        cv.drawCircle(hx, hy-50, 330*lit, pt('#ffb648', .5, 0, 90)); fl = 1+.08*math.sin(t*23)
        for c, k, dy in (('#e8481c', 1., 0), ('#ffa12e', .74, 10), ('#fff3b4', .46, 22)): r = 96*k*lit*fl; cv.drawPath(pathof(shape(f'M {hx-r} {hy+dy} Q {hx-r*1.05} {hy-r*1.2} {hx+10*math.sin(t*15)} {hy-r*2.9} Q {hx+r*1.05} {hy-r*1.2} {hx+r} {hy+dy} Q {hx} {hy+r*.95+dy} {hx-r} {hy+dy} Z')), pt(c))
    if T(37.1) < t < T(37.85): sparks(cv, hx, hy+10, (t*3 % 1)*.3, 90, 9, int(t*9), '#ffd25a', 7)
    def stick(c): e = (hx+560, hy+190); c.drawLine(hx, hy, *e, pt(INK, 1, 40)); c.drawLine(hx, hy, *e, pt('#e7bf83', 1, 27)); c.drawLine(hx, hy-6, e[0], e[1]-6, pt('#fff0c8', 1, 7)); c.drawCircle(hx, hy, 37, pt(INK)); c.drawCircle(hx, hy, 29, pt('#d8321f' if lit < .5 else '#3a1a12')); c.drawCircle(hx-9, hy-10, 9, pt('#ff9a7a', 1-lit*.7))
    pinch_at(cv, (hx+260, hy+88), -166, (1350, 1900), 2.2, stick, .5, side=1); tag(cv, 'МИСЛИ ГӮГИРД', 540, 420, t, T(37.05), T(38.78), None, size=70)
def s_spark(cv, t, lt):
    x, y, z = 0, -99, KV(t, [(38.5, 13.), (40.5, 17.)]); f = world(cv, t, x, y, z, 0, 400, [(HIT2, 30)], pin=None, lever=False, o=dict(spark=max(0, 1.15*pulse(t, T(39.6), .5)) if t > T(39.6) else pulse(t, HIT2, .10)*.7)); stamp(cv, 'ЯК ЗАРБА', 540, 400, 104, (t-HIT2)/.3, '#ffffff', -4); stamp(cv, 'ЯК ШАРОРА', 540, 520, 104, (t-T(39.6))/.3, '#ffb23e', 3); sparks(cv, *f(0, -92), t-T(39.6), 300, 16, 3, '#ffe08a', 11)
# ---------- 4-qadam: darhol portlaydimi?
def clock(cv, x, y, r, a, t, n=4., col_='#ffb23e'):
    cv.drawCircle(x+8, y+14, r+16, pt('#04070c', .5, 0, 10)); cv.save(); cv.translate(x, y); _cel_(cv, UU([rect(-15, -r-46, 15, -r+6, 3), rect(-30, -r-64, 30, -r-38, 8)]), ALU, INK, 8, 1., 8, 4); cv.drawCircle(0, 0, r+16, pt(INK)); cv.drawCircle(0, 0, r+9, pt('#b9c5ca')); cv.drawCircle(0, 0, r-3, pt(INK)); cv.drawCircle(0, 0, r-8, pt('#fbf2d8')); cv.drawArc(skia.Rect.MakeLTRB(-r+8, -r+8, r-8, r-8), -90, 90*a, True, pt(col_, .8))
    for i in range(24): q = i*math.pi/12; L = 22 if i % 6 == 0 else 11; cv.drawLine((r-14)*math.sin(q), -(r-14)*math.cos(q), (r-14-L)*math.sin(q), -(r-14-L)*math.cos(q), pt(INK, 1, 7 if L > 12 else 3.5))
    q = math.radians(90*a); cv.drawLine(-22*math.sin(q), 22*math.cos(q), (r-30)*math.sin(q), -(r-30)*math.cos(q), pt(INK, 1, 13)); cv.drawLine(0, 0, (r-34)*math.sin(q), -(r-34)*math.cos(q), pt('#d23a26', 1, 7)); cv.drawCircle(0, 0, 15, pt(INK)); cv.restore()
def s_now(cv, t, lt):
    bg(cv, t, 10*lt, -20, 1.12+.05*lt, True, .12); j = 3*math.sin(t*47)*(t < T(42.4)); table_shadow(cv, 540, 1392, 270); G(cv, 540+j, 1096, 3.7, t, 0, pin=None, lever=False)
    for i in range(3): smoke(cv, 540+j, 545, (t*1.0+i*.6) % 1.8, 7, i, vx=6, vy=-22, life=1.8)
    if t < T(42.4): cv.save(); k = back(lt/.4, 2.2); cv.translate(830, 640); cv.scale(max(k, .01), max(k, .01)); cv.rotate(9*math.sin(t*4)); text(cv, '?', 0, 130, 380, '#ffb23e', 900, out=INK, ow=42); cv.restore()
    else: stamp(cv, 'НЕ!', 540, 560, 280, (t-T(42.42))/.3)
def burnv(t): return KV(t, [(43.2, .01), (45.8, .16, lin), (48.5, .66, lin), (49.7, .90, lin), (52.5, .955, lin), (53.35, 1., lin)])
def s_delay(cv, t, lt):
    b = burnv(t); fy = -86+52*b; x, y, z = KV(t, [(43.0, (0, -76, 7.0)), (44.0, (0, -66, 10.5)), (45.8, (0, -64, 11.4)), (48.5, (0, -56, 13.5)), (49.7, (0, -46, 13.0))]); f = world(cv, t, x, y, z, 0, 400, pin=None, lever=False, o=dict(burn=b)); tag(cv, 'ЗАМЕДЛИТЕЛЬ', 520, 420, t, T(43.55), T(45.85), f(0, -50), 4, 70)
    k = back((t-T(45.9))/.4, 1.8)
    if t > T(45.9): cv.save(); cv.translate(240, 590); cv.scale(k, k); clock(cv, 0, 0, 125, cl((t-T(45.9))/(T(49.6)-T(45.9)))*4, t); cv.restore(); n = min(4, 1+int(cl((t-T(45.9))/(T(49.6)-T(45.9)))*4)); q = ((t-T(45.9))/(T(49.6)-T(45.9))*4) % 1; stamp(cv, f'{n}', 850, 600, 230, .3+q, '#ffb23e', 0)
def s_det(cv, t, lt):
    b = burnv(t); d = KV(t, [(53.3, 0.), (53.55, .8, eout), (54.6, 1.3), (56.3, 4.8, ein)]); x, y, z = KV(t, [(49.7, (0, -30, 9.5)), (50.7, (0, -14, 11.0)), (52.4, (0, -18, 11.6)), (53.3, (0, -26, 13.0)), (54.2, (0, -20, 8.0)), (56.38, (0, -10, 4.6))]); f = world(cv, t, x, y, z, 0, 400, [(T(53.4), 30)]+[(T(54+.25*i), 5+2.5*i) for i in range(10)], pin=None, lever=False, o=dict(burn=b, det=d)); tag(cv, 'ДЕТОНАТОР', 540, 420, t, T(50.3), T(52.5), f(5, -20), 5, 76)
    g = smooth((t-T(54.4))/1.7)   # hamma narsa gazga aylanadi
    if g > 0:
        cv.save(); camera(cv, x, y, z, 0, 540, 820); cv.clipPath(pathof(BODY.buffer(-9)), True); r = 95*g; blob(cv, [(r*.8*math.cos(i*2.4+t)*rnd(i, 1), -10+r*math.sin(i*2.4+t)*rnd(i, 2), 9+22*g*rnd(i, 3)) for i in range(34)], HOT, '#6b2410', .8, a=min(1, g*2)); cv.restore()
        for i in range(8): a = i*.785+.2; q = 1+.3*math.sin(t*20+i); arrow(cv, *f(26*math.cos(a)*q, -10+38*math.sin(a)*q), math.degrees(a), 90*g, 30, '#ffffff', .9*g)
# ---------- portlash va taqqos
SHARD = [shape(f'M {-9-6*rnd(i,1)} {-6*rnd(i,2)} L {4*rnd(i,3)} {-11-5*rnd(i,4)} L {10+6*rnd(i,5)} {-3} L {6*rnd(i,6)} {10+4*rnd(i,7)} Z') for i in range(8)]
def shards(cv, x, y, q, n, R, seed, s=1.):
    for i in range(n):
        a = 6.283*(i+rnd(i, seed))/n; d = R*(q*(1.0+.8*rnd(i, seed+1))); px, py = x+d*math.cos(a), y+d*math.sin(a)*.8
        if not (-80 < px < 1160 and -80 < py < 2000): continue
        L = 60+130*rnd(i, seed+3); cv.drawLine(px, py, px-L*math.cos(a), py-L*math.sin(a)*.8, pt('#fff3cf', .55, 5*s)); cv.save(); cv.translate(px, py); cv.rotate(900*q*(1+rnd(i, 4))); cv.scale(2.6*s, 2.6*s); P = pathof(SHARD[i % 8]); cv.drawPath(P, pt(INK, 1, 4)); cv.drawPath(P, pt('#5a6a5a')); cv.drawPath(pathof(SHARD[i % 8].difference(translate(SHARD[i % 8], 3, 3))), pt('#b7c4a4')); cv.restore()
def field(cv, t, z=1., y=0): layer(cv, IFAR, BW, BH, 0, 260+y, 1.25*z); g = shape('M -40 1330 Q 300 1270 620 1310 Q 900 1340 1120 1300 L 1120 2000 L -40 2000 Z'); _cel_(cv, g, dict(deep='#1c2a1a', shadow='#2e4529', base='#4a6a3a', light='#7c9a52', spec='#cfe08a'), INK, 9, 1., 0, 14); [tap(cv, bez((x, yy), (x+8, yy-30), (x+18+8*math.sin(t*2+i), yy-46-30*rnd(i, 3))), 9, ('#2e4529', '#7c9a52', '#5d7f44')[i % 3], 1, .9, .02, .2) for i, (x, yy) in enumerate(sorted([(1100*rnd(i, 1)-10, 1330+560*rnd(i, 2)) for i in range(130)], key=lambda q: q[1]))]
def s_boom(cv, t, lt):
    q = t-BOOM; sx, sy = shake(t, [(BOOM, 70), (BOOM+.12, 40)]); cv.save(); cv.translate(sx, sy); field(cv, t, 1+.05*q)
    if q < .14: cv.drawColor(col('#fff8e0' if q < .07 else '#ffb23e', .95 if q < .07 else .55))
    cv.drawCircle(540, 1130, 700, pt('#ffcf7a', .5*math.exp(-q/.25), 0, 160)); cloud_ring(cv, 540, 1150, 620, cl((q+.03)/1.9), 5, ('#3a3f44', '#666d70', '#9aa09c'), '#15181c', 40, 1.25); cloud_ring(cv, 540, 1180, 300, cl(q/.35), 9, HOT, '#6b2410', 18)
    for i in range(18): a = -math.pi*(.12+.76*rnd(i, 21)); v = 900+1100*rnd(i, 22); x = 540+v*q*math.cos(a); y = 1300+v*q*math.sin(a)+1700*q*q; cv.drawCircle(x, y, 9+15*rnd(i, 23), pt(INK)); cv.drawCircle(x-2, y-2, 6+12*rnd(i, 23), pt('#6a4a2c'))
    shards(cv, 540, 1150, q, 34, 2300, 3, 1.1); cv.restore()
def s_cmp(cv, t, lt):
    m = 890; tl = T(58.42)
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, 1080, m)); cv.save(); cv.translate(0, -560); field(cv, t); cv.restore(); f = cl((lt % 2.2)/2.1) if t < tl else cl(((t-tl) % 2.6)/2.5); dim = 0 if t < tl else .45; cv.drawCircle(540, 560, 460, pt('#ffb648', .5, 0, 120)); L = []
    for i in range(46): a = rnd(i, 1)*6.283; r = 330*(eout(f*1.8)*.75+.1)*rnd(i, 2)**.5; L.append((540+r*math.cos(a)*1.15, 560+r*math.sin(a)*.82-60*f+10*math.sin(t*6+i), (70+90*rnd(i, 3))*min(1, f*6+.2)*(1-.75*ein(f))))
    blob(cv, L, HOT, '#6b2410', 7); 
    if dim: cv.drawColor(col('#07120f', dim))
    cv.restore(); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, m, 1080, 1920)); cv.save(); cv.translate(0, 120); field(cv, t)
    if t > tl-.05: q = t-tl; sx, sy = shake(t, [(tl, 26)]); cv.translate(sx, sy); cloud_ring(cv, 540, 1130, 380, cl((q+.05)/2.6), 5, ('#4a5054', '#7b8384', '#adb3ae'), '#15181c', 32, 1.15); cloud_ring(cv, 540, 1130, 130, cl(q/.22), 9, HOT, '#6b2410', 12); shards(cv, 540, 1130, max(0, q)*.75, 30, 1500, 8)
    else: cv.save(); cv.translate(540, 1155); cv.scale(1.35, 1.35); gren(cv, t, pin=None, lever=False); cv.restore()
    cv.restore()
    if t < tl: cv.drawColor(col('#07120f', .45))
    cv.restore(); cv.drawRect(skia.Rect.MakeLTRB(0, m-12, 1080, m+12), pt(INK)); cv.drawRect(skia.Rect.MakeLTRB(0, m-5, 1080, m+5), pt('#ffd27a')); tag(cv, 'ФИЛМ', 540, 330, t, T(56.45), 1e9, None, size=74); tag(cv, 'АСЛ', 540, m+92, t, tl, 1e9, None, size=74)
def s_danger(cv, t, lt):   # parchalar taxtaga sanchiladi
    bg(cv, t, 0, 0, 1.2, True, .1); sx, sy = shake(t, [(T(60.9)+.14*i, 16) for i in range(9)]); cv.save(); cv.translate(sx, sy); z = 1+.05*lt; cv.translate(540, 850); cv.scale(z, z); cv.translate(-540, -850)
    for i in range(5):
        x = 90+i*182; g = shape(f'M {x} 520 L {x+174} {512+8*(i%2)} L {x+172} 1290 L {x+2} 1296 Z', 5); _cel_(cv, g, dict(WOODP, base=hexmix('#a56a3a', '#8a5630', rnd(i, 9)), light='#d59a5a'), INK, 9, 1., 0, 8); cv.save(); cv.clipPath(pathof(g), True); cv.drawRect(skia.Rect.MakeLTRB(x+146, 500, x+176, 1300), pt(WOODP['shadow'])); [tap(cv, bez((x+20+26*j, 510), (x+20+26*j+14*(rnd(i, j)-.5), 900), (x+24+26*j, 1300)), 5, WOODP['deep'], .6) for j in range(6)]; cv.restore()
    _cel_(cv, shape('M 70 700 L 1010 690 L 1010 760 L 70 770 Z', 4), WOODP, INK, 9, 1., 20, 7); _cel_(cv, shape('M 70 1090 L 1010 1080 L 1010 1150 L 70 1160 Z', 4), WOODP, INK, 9, 1., 20, 7)
    for i in range(11):
        t0 = T(60.92)+.15*i; q = t-t0
        if q < -.09: continue
        x, y = 170+740*rnd(i, 31), 560+660*((i*.37) % 1); k = cl(1+q/.09); px, py = x-900*(1-k)*(1 if i % 2 else -1), y+500*(1-k); s = 3.6+1.6*rnd(i, 32)
        if q >= 0: P = skia.Path(); [P.addPoly([skia.Point(x, y), skia.Point(x+s*22*math.cos(a), y+s*22*math.sin(a)), skia.Point(x+s*5*math.cos(a+.3), y+s*5*math.sin(a+.3))], True) for a in np.arange(rnd(i, 33), 6.3, 1.05)]; cv.drawPath(P, pt('#23120a')); sparks(cv, x, y, q, 90, 9, i, '#fff0a8', 6)
        cv.save(); cv.translate(px, py); cv.rotate(360*rnd(i, 34)); cv.scale(s, s); g = SHARD[i % 8]; cv.drawPath(pathof(g), pt(INK, 1, 4)); cv.drawPath(pathof(g), pt('#59685a')); cv.drawPath(pathof(g.difference(translate(g, 3, 3))), pt('#cbd6b4')); cv.restore()
    cv.restore(); tag(cv, 'ПОРЧАҲО', 540, 400, t, T(61.6), T(63.2), None, size=88)
# ---------- xavfsizlik
def s_found(cv, t, lt):
    field(cv, t, 1.02+.02*lt); st_ = T(65.05); z = 1+.10*smooth(lt/2.6); cv.save(); cv.translate(470, 1200); cv.scale(z, z); cv.translate(-470, -1200); cv.drawOval(skia.Rect.MakeLTRB(190, 1290, 760, 1390), pt('#0d1a10', .6, 0, 14)); cv.save(); cv.translate(480, 1240); cv.rotate(68); cv.scale(2.6, 2.6); gren(cv, t); [cv.drawOval(skia.Rect.MakeXYWH(-44+88*rnd(i, 1), -60+130*rnd(i, 2), 7+15*rnd(i, 3), 4+9*rnd(i, 4)), pt('#a5522a', .55)) for i in range(26)]; cv.restore()
    [tap(cv, bez((x, 1420), (x+10, 1330), (x+30+14*math.sin(t*2+i), 1230-50*rnd(i, 4))), 13, ('#2e4529', '#7c9a52', '#5d7f44')[i % 3], 1, .9, .02, .2) for i, x in enumerate(range(170, 860, 23))]; cv.restore()
    k = K(t, [(T(63.3), 0.), (T(64.7), .50), (st_, .54), (st_+.25, .22, eout), (T(66.1), .12)]); hx, hy = 1120-430*k, 560+400*k; po = mixp('relax', 'open', smooth((t-T(63.6))/1.0)*(1-.2*smooth((t-st_)/.2))); arm(cv, ST, (hx, hy), 128-70*0+4*wn(t*1.5), (hx+420, hy-260), (hx+760, hy-760), po, 2.3, -1, .4)
    if t > st_: q = back((t-st_)/.3, 2); cv.save(); cv.translate(470, 830); cv.scale(q, q); [cv.drawLine(-150, -150*s, 150, 150*s, pt(INK, 1, 84)) for s in (1, -1)]; [cv.drawLine(-150, -150*s, 150, 150*s, pt('#f23a26', 1, 56)) for s in (1, -1)]; [cv.drawLine(-150+8, -150*s-12, 150-20, 150*s-12, pt('#ff9a7a', .8, 10)) for s in (1,)]; cv.restore(); stamp(cv, 'ДАСТ НАРАСОН!', 540, 440, 108, (t-st_)/.3, '#ffffff', -3)
def s_phone(cv, t, lt):
    bg(cv, t, -30, 0, 1.2+.02*lt, True, .1); P = (505, 830); keys = [T(66.95), T(67.18), T(67.45)]; n = sum(t >= k for k in keys); ri = smooth((t-T(67.7))/.2); jx = 7*math.sin(t*60)*ri*(math.sin(t*9) > 0); cv.save(); cv.translate(jx, 700*(1-back(lt/.45, 1.1))); cv.rotate(-7, 505, 830)
    arm(cv, ST, (770, 1330), -128, (1010, 1760), (1300, 2300), 'open', 2.5, 1, .6, 'base'); g = rect(270, 440, 740, 1250, 56); _cel_(cv, g, dict(deep='#0a0d14', shadow='#151b26', base='#263040', light='#52627a', spec='#c8dcf0'), INK, 12, 1., 12, 6); cv.drawPath(pathof(rect(298, 470, 712, 1220, 40)), pt('#0e2a2c')); cv.drawPath(pathof(rect(298, 470, 712, 700, 40)), pt('#174648')); text(cv, '112'[:n], 505, 660, 170, '#ffffff', 900)
    for i in range(12):
        x, y = 385+120*(i % 3), 770+92*(i//3); lab = '123456789*0#'[i]; hot = any(0 <= t-k < .16 and lab == '112'[j] for j, k in enumerate(keys)); cv.drawCircle(x, y, 40+5*hot, pt('#ffb23e' if hot else '#1f5557')); text(cv, lab, x, y+17, 48, '#0f131d' if hot else '#eafaf2', 800)
    cv.drawCircle(505, 1150, 46+4*math.sin(t*12)*ri, pt('#39c46a')); text(cv, '✆' if 0 else '', 505, 1160, 10); cv.drawArc(skia.Rect.MakeLTRB(483, 1136, 527, 1180), 200, 140, False, pt('#ffffff', 1, 13)); wrap(cv, ST, [(252, 1130-i*104, 8, 10, .62, (3, 2, 1, 0)[i], 1) for i in range(4)], 2.5); wrap(cv, ST, [(782, 1090, -120, -16, 1.05, 4, 1)], 2.5); cv.restore()
    if ri > 0:
        for i in range(3): q = (t*1.5+i/3) % 1; cv.drawArc(skia.Rect.MakeLTRB(505-330-200*q, 830-330-200*q, 505+330+200*q, 830+330+200*q), -65, 50, False, pt('#ffd27a', (1-q)*ri, 14)); cv.drawArc(skia.Rect.MakeLTRB(505-330-200*q, 830-330-200*q, 505+330+200*q, 830+330+200*q), 195, 50, False, pt('#ffd27a', (1-q)*ri, 14))
# ---------- savol
def tortoise(cv, t):
    p = dict(deep='#3a3a14', shadow='#66682a', base='#9aa048', light='#c8cc70', spec='#f4f4b4'); sk = dict(deep='#2e2a18', shadow='#5c5430', base='#8f8450', light='#bdb078', spec='#eee4b0'); s = math.sin(t*4)
    for x, ph in ((-150, 0), (120, 1.6)): g = soft(Polygon([(x-44, 20), (x+44, 20), (x+38+18*math.sin(t*4+ph), 132), (x-34+18*math.sin(t*4+ph), 132)]), 14); _cel_(cv, g, sk, INK, 9, 1., 16, 6, 7)
    nk = 12*math.sin(t*1.6); h = UU([soft(Polygon([(180, 30), (300+nk, -70), (340+nk, -20), (200, 90)]), 18), ell(338+nk, -66, 70, 50, -8)]).buffer(-6).buffer(6); _cel_(cv, h, sk, INK, 9, 1., 16, 6, 7); cv.drawCircle(358+nk, -82, 19, pt(INK)); cv.drawCircle(358+nk, -82, 15, pt('#fff8e0')); cv.drawCircle(363+nk, -80, 9, pt(INK)); cv.drawCircle(360+nk, -84, 3, pt('#fff')); tap(cv, bez((352+nk, -40), (386+nk, -36), (404+nk, -54)), 6, INK)
    sh = soft(Polygon([(250*math.cos(a), 36-(214*math.sin(a) if a < math.pi else 34*math.sin(a))) for a in np.linspace(0, 6.283, 70)[:-1]]), 8); _cel_(cv, sh, dict(deep='#1d160a', shadow='#2e2412', base='#46371c', light='#5c4826', spec='#fff'), INK, 11, 1., 22, 8, 10)
    for r, (y0, y1, n) in enumerate(((14, -58, 5), (-62, -124, 4), (-128, -170, 3))):
        wd = lambda y: 246*math.sqrt(max(0, 1-((36-y)/214)**2))-8
        for i in range(n): a, b = -1+2*i/n, -1+2*(i+1)/n; g = soft(Polygon([(a*wd(y0)+5, y0), (b*wd(y0)-5, y0), (b*wd(y1)-5, y1), (a*wd(y1)+5, y1)]), 6); _cel_(cv, g, dict(p, base=hexmix(p['base'], p['shadow'], .16*i)), INK, 5, 1., 12, 6, 5); g2 = sscale(g, .5, .5); cv.drawPath(pathof(g2), pt(p['light'], .5))
def s_quest(cv, t, lt):
    bg(cv, t, 12*lt, 0, 1.06+.015*lt, True); k = smooth((t-T(69.6))/.6); table_shadow(cv, 540-260*k, 1392, 250); G(cv, 540-270*k, 1140-20*k, 3.5-.35*k, t, ringa=.4*math.sin(t*3))
    if k > 0: x = 1500-720*back((t-T(69.9))/.8, 1.); table_shadow(cv, x, 1392, 260); cv.save(); cv.translate(x, 1262); cv.scale(-1.05, 1.05); tortoise(cv, t); cv.restore()
    if t > T(71.9):   # kataklarni solishtirish
        a = smooth((t-T(71.9))/.3)*(1-smooth((t-T(73.0))/.2)); q = 1+.04*math.sin(t*9); cv.drawOval(skia.Rect.MakeLTRB(270-160*q, 1080-130*q, 270+160*q, 1080+130*q), pt(INK, a, 22)); cv.drawOval(skia.Rect.MakeLTRB(270-160*q, 1080-130*q, 270+160*q, 1080+130*q), pt('#ff4a30', a, 11)); cv.drawOval(skia.Rect.MakeLTRB(790-250*q, 1190-170*q, 790+250*q, 1190+170*q), pt(INK, a, 22)); cv.drawOval(skia.Rect.MakeLTRB(790-250*q, 1190-170*q, 790+250*q, 1190+170*q), pt('#ff4a30', a, 11))
    q = back((t-T(68.4))/.4, 2)
    if T(68.4) < t < T(73.15): cv.save(); cv.translate(820-250*k, 640-30*k); cv.rotate(6*math.sin(t*2.5)); cv.scale(q, q); text(cv, '?', 0, 130, 370, '#ffb23e', 900, out=INK, ow=42); cv.restore()
    q = back((t-T(73.15))/.35, 2)
    if t > T(73.15): bubble(cv, 560, 610, q, t)
def bubble(cv, x, y, q, t):
    cv.save(); cv.translate(x, y); cv.scale(q, q); g = UU([rect(-300, -130, 300, 110, 60), Polygon([(-150, 90), (-40, 90), (-170, 200)])]); cv.drawPath(pathof(g), pt(INK, 1, 24)); cv.drawPath(pathof(g), pt('#fff8e6')); L = 'НАВИС!'; n = int(cl((t-T(73.3))/.5)*len(L)); text(cv, L[:n]+('|' if int(t*4) % 2 else ''), 0, 34, 124, '#d23a26', 900); cv.restore()
S = [(-1, s_title), (T(2.33), s_movie), (T(6.58), s_why), (T(8.30), s_f1), (T(11.33), s_chain), (T(14.58), s_pin), (T(22.42), s_lever), (T(28.13), s_strk), (T(36.90), s_match), (T(38.76)-.25, s_spark), (T(40.53), s_now), (T(43.02), s_delay), (T(49.72), s_det), (BOOM, s_boom, 1), (T(GB+.01), s_cmp), (T(60.86), s_danger), (T(63.18), s_found), (T(66.06), s_phone), (T(68.31), s_quest)]
ACT = [T(14.7), T(22.5), T(28.2), T(43.05), T(49.74)]
def frame(cv, t):
    play(cv, t, S)
    if t < T(11.4) or t > T(14.6): counter(cv, t, T(14.62), T(56.2), ACT, 3)
    karaoke(cv, t, T); ilmafzo(cv); f = smooth((t-(END-.3))/.3)
    if f > 0: cv.drawColor(col('#000000', f))
if __name__ == '__main__': run(frame, N, HERE, T)
