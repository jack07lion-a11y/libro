"""Tank ichki qismlari, ekipaj, temir qo'l, snaryad: toza 2D, t72 chizg'ichida."""
from t72 import *
import t72
IV = dict(d='#3c3f35', s='#7d8070', b='#b3b49f', l='#d2d1bb', h='#f1eeda'); AL = dict(d='#1b2022', s='#4a5355', b='#7f8a89', l='#aeb7b2', h='#eef1e8'); YE = dict(d='#3a2206', s='#8a5510', b='#d8921e', l='#f4b944', h='#ffe7a0'); CU = dict(d='#331406', s='#7a3712', b='#b8622a', l='#dd9150', h='#ffd2a0'); BR = dict(d='#3a2508', s='#7d5a1a', b='#b98d34', l='#dfb95c', h='#fff0b8'); BLK = dict(d='#07080a', s='#121418', b='#23262b', l='#40454c', h='#7c848c'); RED = dict(d='#2a0808', s='#651512', b='#a32a20', l='#cf5a42', h='#ffb79a'); CR = dict(d='#22282e', s='#66727c', b='#a9b5bd', l='#dbe3e6', h='#ffffff')
CLO = dict(d='#0d0f0e', s='#20251f', b='#3a4236', l='#5b6552', h='#8f9a80'); LEA = dict(d='#0c0806', s='#1f1510', b='#3a2a20', l='#5f4836', h='#a08468'); SK = dict(d='#4a2412', s='#8f5230', b='#c98a5a', l='#e6b283', h='#ffe0bd'); BOR = dict(d='#3c2a12', s='#7e5f2e', b='#b8924e', l='#d9b978', h='#f8e6b4')
# ---------- odam: yon tomondan, o'ngga qaragan, o'tirgan. mahalliy o'lcham: 4 birlik = 1 sm, (0,0) bosh markazi
def seat(cv):
    plate(cv, cat([(-74, 90), (-44, 84), (-40, 236), (-64, 262), (-84, 240)], n=5), BLK, .1, ol=5, rough=.6); plate(cv, cat([(-66, 236), (60, 232), (72, 250), (60, 272), (-60, 276), (-78, 256)], n=5), BLK, .35, ol=5, rough=.6); [ink(cv, cat([(-70+i*3, 120+i*36), (-56, 126+i*36), (-46, 120+i*36)], False), 3, a=.7) for i in range(3)]; plate(cv, [(-20, 274), (10, 274), (14, 330), (-24, 330)], ST_, -.2, ol=4)
def glove(cv, x, y, r=0, s=1.):
    cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(s, s); plate(cv, cat([(-26, -16), (-8, -20), (16, -20), (28, -10), (30, 10), (18, 22), (-10, 20), (-26, 16)], n=5), LEA, .1, ol=4, rough=.5, wear=0)
    for i in range(4): plate(cv, cat([(4+i*1, -18+i*10), (24, -20+i*10), (32, -14+i*10), (24, -8+i*10), (4, -8+i*10)], n=4), LEA, .45-.1*i, ol=2.6, rough=.3, wear=0)
    plate(cv, cat([(-16, -14), (2, -26), (18, -24), (20, -15), (4, -10), (-10, -2)], n=4), LEA, .6, ol=2.8, rough=.3, wear=0); cv.restore()
def sleeve(cv, a, b, c, k=0., w=(27, 23, 17)):
    """yelka-tirsak-bilak: burmali yeng"""
    a, b, c = (np.array(v, float) for v in (a, b, c)); n = lambda p, q: (lambda d: np.array([-d[1], d[0]])/(np.hypot(*d)+1e-9))(q-p)
    for p, q, r0, r1, kk in ((a, b, w[0], w[1], k-.05), (b, c, w[1], w[2], k+.1)):
        m = n(p, q); mid = (p+q)/2; o = cat([p+m*r0, mid+m*(r0+r1)*.53, q+m*r1, q+(q-p)*.06, q-m*r1, mid-m*(r0+r1)*.52, p-m*r0, p-(q-p)*.10], n=5); plate(cv, o, CLO, kk, ol=4.4, rough=.7, wear=0)
        cv.save(); cv.clipPath(sp(o), True); s = 1 if m[1] > 0 else -1; cv.drawPath(sp([p+m*s*r0*.25, q+m*s*r1*.3, q+m*s*r1*1.4, p+m*s*r0*1.4]), pt(CLO['d'], .42)); 
        for i in range(5): u = p+(q-p)*(.12+.19*i); ink(cv, cat([u-m*r0*.9, u+(q-p)*.05-m*r0*.1, u+(q-p)*.01+m*r0*.7], False, 5), 3.2, a=.6); ink(cv, cat([u-m*r0*.9+(q-p)*.03, u+(q-p)*.08-m*r0*.1, u+(q-p)*.04+m*r0*.4], False, 5), 2.2, CLO['h'], .45)
        cv.restore()
def head(cv, t=0., mus=False, blink=False, look=0., nod=0.):
    cv.save(); cv.rotate(nod, -10, 40)
    plate(cv, cat([(-30, 30), (12, 34), (16, 66), (-34, 74)], n=4), SK, -.55, ol=4, rough=.3, wear=0)
    F_ = cat([(6, -36), (30, -34), (37, -20), (38, -9), (43, -1), (53, 11), (50, 18), (41, 19), (45, 25), (41, 29), (44, 33), (39, 38), (39, 47), (28, 54), (8, 48), (-8, 30), (-12, 0)], n=6); plate(cv, F_, SK, .12, ol=4.4, rough=.45, wear=0, g=((40, -20), (-10, 50)))
    cv.save(); cv.clipPath(sp(F_), True); cv.drawPath(sp(cat([(4, 20), (18, 26), (24, 40), (40, 46), (30, 62), (-10, 56), (-20, 10)])), pt(SK['s'], .75)); cv.drawPath(sp(cat([(20, -12), (40, -12), (38, -6), (24, -3)])), pt(SK['s'], .6)); cv.drawPath(sp(cat([(20, 6), (32, 8), (34, 16), (24, 18), (17, 12)])), pt('#e09a6c', .75)); cv.drawPath(sp(cat([(42, 0), (47, 6), (50, 12), (45, 11)])), pt(SK['h'], .8)); ANC[:] = 0, 0; cv.clipPath(sp(cat([(10, 26), (30, 22), (46, 30), (40, 56), (0, 56)])), True); grain(cv, '#2a1810', .5, .5, .5, 3, 2); cv.restore()
    ink(cv, cat([(39, 26), (33, 28), (27, 26)], False, 5), 3.2, '#4a1c10'); ink(cv, cat([(42, 18), (37, 15), (38, 11)], False, 5), 2.4, '#5a2814')
    if blink: ink(cv, cat([(23, 0), (30, 2), (36, 0)], False, 5), 3.4, '#1c0c06')
    else: P = cat([(22, 0), (28, -5), (36, -3), (36, 2), (29, 4)], n=4); cv.drawPath(sp(P), pt('#f4ecdc')); cv.save(); cv.clipPath(sp(P), True); cv.drawCircle(32+look, -.6, 4.4, pt('#3a2212')); cv.drawCircle(33+look, -1.4, 1.4, pt('#ffffff')); cv.restore(); ink(cv, cat([(20, -1), (28, -6), (37, -4)], False, 5), 3.8, '#1c0c06')
    ink(cv, cat([(17, -9), (27, -15), (38, -11)], False, 5), 7, '#24140c')
    if mus: plate(cv, cat([(46, 18), (40, 17), (28, 22), (24, 29), (32, 28), (42, 26)], n=4), dict(d='#120a06', s='#1c100a', b='#2c1a10', l='#4a2f1e', h='#7a5638'), .1, ol=2.4, rough=.4, wear=0)
    H = cat([(33, -26), (28, -46), (6, -60), (-24, -58), (-48, -36), (-54, -4), (-48, 28), (-34, 50), (-16, 54), (-4, 44), (2, 22), (6, 0), (10, -16), (24, -20)], n=6); plate(cv, H, BLK, .25, ol=5, rough=.7, wear=0)   # shlem
    cv.save(); cv.clipPath(sp(H), True)
    for q in ([(30, -34), (6, -50), (-26, -46), (-46, -20)], [(26, -27), (4, -40), (-20, -36), (-36, -14), (-38, 12)]): ink(cv, cat(q, False), 13, BLK['d'], v=.1); ink(cv, cat(np.array(q)+[-1, -3], False), 8.6, BLK['l'], v=.1); ink(cv, cat(np.array(q)+[-2, -5.5], False), 2.4, BLK['h'], .9)
    cv.restore(); plate(cv, cat([(17*math.cos(a)-17, 19*math.sin(a)+8) for a in np.linspace(0, 6.28, 11)[:-1]], n=4), LEA, .25, ol=4, rough=.5, wear=0); cv.drawCircle(-17, 8, 9, pt(BLK['s'])); cv.drawArc(skia.Rect.MakeLTRB(-27, -3, -7, 18), 190, 90, False, pt(LEA['h'], .8, 2.4)); ink(cv, cat([(-14, 26), (-2, 44), (20, 55), (30, 52)], False), 6.4, BLK['s'], v=.1); ink(cv, cat([(-22, 26), (-28, 54), (-10, 84)], False), 4, BLK['b'], v=.1)
    plate(cv, cat([(10, -45), (32, -43), (42, -33), (38, -24), (16, -26), (6, -34)], n=5), BLK, .3, ol=3.4, rough=.2, wear=0); plate(cv, cat([(17, -40), (31, -39), (37, -33), (33, -28), (18, -30)], n=5), GLS, .5, ol=2.4, rough=0, wear=0); cv.drawLine(22, -30, 27, -39, pt('#ffffff', .85, 3)); cv.restore()
def man(cv, x, y, z, hand=(128, 150), legs='sit', mus=False, t=0., k=1., look=0., nod=0., dk=0.):
    """chizg'ichdagi z tekisligiga qo'yilgan odam; (x,y,z) - bosh markazi"""
    q = lambda u, v: skia.Point(*map(float, R(x+u*k/4, y-v*k/4, z))); M = skia.Matrix(); M.setPolyToPoly([skia.Point(-100, -80), skia.Point(200, -80), skia.Point(200, 400), skia.Point(-100, 400)], [q(-100, -80), q(200, -80), q(200, 400), q(-100, 400)]); cv.save(); cv.concat(M); o = t72.LW; b = 1.6*math.sin(t*2.2+x); LWs = o*1.0; t72.LW = LWs*1.15; hx_, hy_ = hand
    sleeve(cv, (6, 100+b), (hx_*.42, 168+b), (hx_-22, hy_-8), -.5); glove(cv, hx_-6, hy_-8, -6); seat(cv)
    if legs == 'sit': th_, kn, an = (-20, 238), (108, 214), (134, 330)
    else: th_, kn, an = (-20, 244), (126, 196), (236, 262)
    plate(cv, hull(np.array(kn)+[-27, -20], np.array(kn)+[25, -8], np.array(an)+[-20, 0], np.array(an)+[18, 0]), CLO, -.3, ol=4.4, rough=.6, wear=0)
    d = np.array(an)-kn; r = math.degrees(math.atan2(d[1], d[0]))-90; cv.save(); cv.translate(*map(float, an)); cv.rotate(r); plate(cv, cat([(-22, -34), (20, -34), (22, 6), (52, 16), (66, 32), (60, 42), (-24, 42), (-26, 10)], n=5), LEA, .1, ol=4.4, rough=.6, wear=.3); plate(cv, [(-26, 38), (64, 38), (62, 48), (-26, 48)], BLK, 0, ol=3, wear=0); [ink(cv, [(-14, -20+i*11), (18, -22+i*11)], 2.6, LEA['h'], .6) for i in range(4)]; cv.restore()
    plate(cv, cat([(-46, 212), (40, 190), (kn[0]+8, kn[1]-32), (kn[0]+30, kn[1]-4), (kn[0]+8, kn[1]+24), (20, 262), (-44, 266), (-58, 240)], n=5), CLO, .1, ol=4.6, rough=.7, wear=0); ink(cv, cat([(-10, 218), (40, 214), (kn[0]-10, kn[1]+4)], False), 3, a=.55); ink(cv, cat([(kn[0]-26, kn[1]-24), (kn[0]-16, kn[1]-2), (kn[0]-24, kn[1]+16)], False), 3, a=.6)
    T = cat([(-30, 62+b), (0, 56+b), (26, 70+b), (44, 110+b), (44, 160), (34, 222), (-6, 238), (-52, 236), (-62, 170), (-56, 100+b)], n=6); plate(cv, T, CLO, .15, ol=4.8, rough=.8, wear=0, g=((40, 60), (-40, 240))); cv.save(); cv.clipPath(sp(T), True); cv.drawPath(sp(cat([(-66, 90), (-34, 110), (-24, 180), (-16, 250), (-80, 250)])), pt(CLO['d'], .5)); [ink(cv, cat(q, False, 5), 3, a=.6) for q in ([(40, 170), (10, 186), (-20, 182)], [(38, 198), (8, 208), (-30, 206)], [(-50, 130), (-34, 150), (-40, 176)])]; plate(cv, [(-60, 214), (44, 204), (42, 220), (-58, 230)], LEA, .2, ol=3, wear=0); plate(cv, [(20, 201), (38, 200), (38, 222), (20, 223)], BR, .3, ol=2.6, rough=.3, wear=0); cv.restore()
    ink(cv, cat([(20, 72+b), (34, 120+b), (30, 200)], False), 3.6, a=.8); [cv.drawCircle(33-abs(i-1.5)*1.2, 100+i*28+b, 3.4, pt(BR['l'])) for i in range(4)]; plate(cv, [(-4, 118+b), (24, 114+b), (26, 142+b), (-2, 146+b)], CLO, .3, ol=3, rough=.5, wear=0); plate(cv, cat([(-34, 58+b), (0, 50+b), (30, 64+b), (28, 80+b), (0, 72+b), (-32, 80+b)], n=5), CLO, .45, ol=4, rough=.5, wear=0)
    cv.save(); cv.translate(0, b); head(cv, t, mus, blink=(t*.37+x*.01) % 1 < .035, look=look, nod=nod); cv.restore(); sleeve(cv, (-16, 108+b), (hx_*.46-6, 190+b), (hx_-18, hy_+8), .2); glove(cv, hx_+4, hy_+8, -8)
    t72.LW = o; cv.restore()
# ---------- V12 motor: o'qi z bo'ylab, markaz (0,0,0)
def engine(cv, t=0., run_=0., fire=-1, glow=0.):
    """fire: nechta silindr yonib bo'lgan (0..12)"""
    s = lambda f, a: run_*a*math.sin(t*f)
    with R.at(Mt(s(71, .7), s(83, .5), 0)):
        tub(cv, (0, -2, -74), (0, -2, -60), 13, C=ST_); bx(cv, -25, 25, -30, -4, -60, 60, AL, (.4, -.2, -.45), seed=3, rough=.9); [bolt(cv, (-22+i*8.8, -7, 60.4), 'z', 1.2, ST_) for i in range(6)]; [bolt(cv, (25.4, -8, -55+i*10), 'x', 1.2, ST_) for i in range(12)]; [bx(cv, 25, 27.5, -28, -12, -52+i*21, -46+i*21, AL, (.5, .1, -.2), w=1.4, seed=i) for i in range(6)]
        for sd in (-1, 1):   # ikki qator, 60 gradus
            with R.at(Mr('z', -30*sd, (0, -4, 0))):
                bx(cv, -14, 14, -4, 34, -58, 58, AL, (.4, -.05, -.25), seed=5+sd, rough=.9, streak=.4)
                for i in range(6):
                    z = -48+i*19.2; f = sd > 0
                    if f: plate(cv, F((14.4, 6, z-6.5), (14.4, 6, z+6.5), (14.4, 28, z+6.5), (14.4, 28, z-6.5)), AL, .25, ol=1.7, seed=i); [ink(cv, F((14.8, y, z-5), (14.8, y, z+5)), 1.5, a=.7) for y in (10, 14, 18, 22)]
                bx(cv, -12, 12, 34, 43, -56, 56, RED, (.3, -.1, -.3), seed=9+sd, rough=.6); [bolt(cv, (sx, 43.3, -50+i*20), 'y', 1.3, CR) for i in range(6) for sx in (-9, 9)]
                for i in range(6): z = -48+i*19.2; j = i if sd > 0 else 6+i; tub(cv, (0, 43, z), (0, 48, z), 3.6, C=BR if j < fire else ST_, w=1.5); ink(cv, cat(F((0, 48, z), (-6*sd, 55, z+3), (-12*sd, 50, z+4), (-14*sd, 38, z+5)), False, 5), 3.2, '#0d0d0d', v=.1); ink(cv, cat(F((0, 48, z), (-6*sd, 55, z+3), (-12*sd, 50, z+4), (-14*sd, 38, z+5)), False, 5), 1.6, CU['l'], v=.1)
                if sd > 0:
                    for i in range(6): z = -48+i*19.2; tub(cv, (14, 30, z), (25, 26, z), 4.4, 4.2, RST, w=1.7, seed=i); 
                    tub(cv, (27, 25, -58), (27, 25, 62), 6, C=RST, w=2.1, seed=33)
                for i in range(6):
                    z = -48+i*19.2; j = i if sd > 0 else 6+i
                    if 0 <= fire-j < 1.4 or glow > 0:   # portlash chaqnog'i
                        k = glow*(.5+.5*math.sin(t*40+j*2.1)) if glow > 0 else 1-(fire-j)/1.4; x, y = R(0, 50, z); cv.drawCircle(float(x), float(y), 26*k+6, pt('#ff9a2e', .75*k, 0, 9)); star(cv, float(x), float(y), 17*k+3, 7, j, '#ffd35a', '#7a2208', 1.4)
        for i in range(6): z = -48+i*19.2; tub(cv, (-9, 29, z), (9, 29, z), 4., C=AL, w=1.5, seed=i)
        tub(cv, (0, 33, -56), (0, 33, 62), 6.5, C=AL, w=2., seed=21)
        # old uchi: turbina, shkiv, trubalar
        tub(cv, (0, 26, 60), (0, 26, 72), 19, 17, AL, seed=22, w=2.3); disc(cv, (0, 26, 72.4), 12, C=ST_, k=-.2, w=1.8); [ink(cv, F((0, 26, 72.8), (11*math.cos(a), 26+11*math.sin(a), 72.8)), 2.2, CR['l']) for a in np.arange(0, 6.28, .7)+t*24*run_]; disc(cv, (0, 26, 73), 3.6, C=BR, k=.3, w=1.4); [bolt(cv, (16*math.cos(a), 26+16*math.sin(a), 72.4), 'z', 1.1, CR) for a in np.arange(0, 6.28, .63)]
        tub(cv, (0, -16, 60), (0, -16, 66), 12, C=ST_, w=2.); disc(cv, (0, -16, 66.3), 8, C=ST_, k=.3, w=1.4); [bolt(cv, (5.6*math.cos(a), -16+5.6*math.sin(a), 66.5), 'z', 1., CR) for a in np.arange(0, 6.28, 1.05)+t*18*run_]
        for q in ([(-18, -10, 61), (-26, 6, 68), (-20, 24, 66)], [(18, -20, 61), (28, -8, 68), (26, 14, 66), (18, 24, 66)]): c = cat(F(*q), False); ink(cv, c, 6.4, v=0); ink(cv, c, 4, CU['b'], v=0); ink(cv, c+[-.8, -.8], 1.3, CU['h'], v=0)
        tub(cv, (-14, -14, 60), (-14, -14, 74), 6, C=OL, w=1.8, seed=24)
# ---------- temir qo'l: tepadan osilgan gidravlik panja (kanvasda, (x,y) - panja uchi)
def claw(cv, x, y, s=1., op=1., r=0., wrist=0., seed=0):
    """op: 1 ochiq, 0 yopiq. s: px/sm. r: butun qo'l og'ishi"""
    o = t72.LW; t72.LW = max(.7, s*.55); cv.save(); cv.translate(float(x), float(y)); cv.rotate(r); cv.scale(s, s); t72.LW = t72.LW/s; g = lambda *q, **k: plate(cv, np.array(q, float), *k.pop('a', (YE, 0)), **{'ol': 2.4, 'rough': .8, **k}); Y0 = -88
    for sx in (-1, 1): g((sx*24, -900), (sx*32, -900), (sx*32, Y0-70), (sx*24, Y0-70), a=(CR, .3), rough=.2, wear=0); g((sx*20, -900), (sx*36, -900), (sx*36, Y0-190), (sx*20, Y0-190), a=(BLK, .2))   # gidrosilindrlar
    g((-19, -900), (19, -900), (19, Y0-60), (-19, Y0-60), a=(YE, .1), wear=1., streak=1.); 
    for i in range(18): yy = Y0-110-i*44; cv.save(); cv.clipPath(sp([(-19, -900), (19, -900), (19, Y0-60), (-19, Y0-60)]), True); (cv.drawPath(sp([(-22, yy), (22, yy-26), (22, yy-13), (-22, yy+13)]), pt('#15161a', .92)) if i < 2 else None); cv.restore(); [cv.drawCircle(sx*13, yy, 2.4, pt('#1a1408')) or cv.drawCircle(sx*13-.5, yy-.7, 1.4, pt(YE['h'])) for sx in (-1, 1)] if i > 1 else None
    for j, q in enumerate(([(-10, -900), (-46, -420), (-50, -200), (-30, Y0-20)], [(12, -900), (50, -480), (52, -220), (32, Y0-16)])): c = cat(q, False, 14); ink(cv, c, 10, v=0); ink(cv, c, 7, BLK['b'], v=0); ink(cv, c+[-1.5, 0], 1.6, BLK['h'], .8, v=0)
    g((-40, Y0-64), (40, Y0-64), (44, Y0-40), (-44, Y0-40), a=(YE, .2)); [bolt2(cv, sx, Y0-52, 3) for sx in (-32, -16, 0, 16, 32)]; g((-28, Y0-40), (28, Y0-40), (28, Y0-26), (-28, Y0-26), a=(ST_, .2)); g((-46, Y0-26), (46, Y0-26), (38, Y0+6), (-38, Y0+6), a=(YE, 0), wear=1.); [bolt2(cv, sx, Y0-10, 3.2) for sx in (-26, 26)]; tx = np.array([(-14, Y0-20), (14, Y0-20), (12, Y0), (-12, Y0)]); g(*tx, a=(BLK, .1))
    A = 8+34*op
    for sx, dark in ((0, 1), (-1, 0), (1, 0)):   # barmoqlar
        if sx == 0: P = [(-9, Y0+2), (9, Y0+2), (12, Y0+40), (8, -14), (0, -4), (-8, -14), (-12, Y0+40)]; g(*P, a=(ST_, -.5)); continue
        p0 = np.array([sx*30, Y0]); p1 = np.array([sx*(36+A*.8), Y0+42]); p2 = np.array([sx*(8+A), -2.]); g(p0+[-9*sx, 0], p0+[9*sx, -3], p1+[10*sx, -2], p1+[2*sx, 9], p1+[-9*sx, 3], a=(YE, .1 if sx < 0 else -.2), wear=1.); g(p1+[-8*sx, -5], p1+[10*sx, -3], p1+[8*sx, 14], p2+[9*sx, -10], p2, p2+[-8*sx, -12], p1+[-9*sx, 10], a=(ST_, .3 if sx < 0 else 0), wear=1.); [ink(cv, [p2+[-4*sx, -9-k*7], p2+[3*sx, -8-k*7]], 2, a=.8) for k in range(4)]
        a_, b_ = np.array([sx*42, Y0-14]), (p1+p2)/2+[4*sx, -16]; ink(cv, [a_, b_], 8, v=0); ink(cv, [a_, b_], 4.6, CR['b'], v=0); bolt2(cv, *p1, 5.4); bolt2(cv, *p0, 5)
    cv.restore(); t72.LW = o
def bolt2(cv, x, y, r, C=ST_): x, y = float(x), float(y); cv.drawCircle(x, y, r*1.35, pt('#0c0e0a')); cv.drawCircle(x, y, r, pt(C['b'])); cv.drawCircle(x-r*.25, y-r*.3, r*.55, pt(C['h'])); cv.drawLine(x-r*.6, y+r*.5, x+r*.6, y-r*.5, pt('#0c0e0a', .8, r*.28))
def pull(t, t0, tugs, rel, amp=5.):
    """yulish fizikasi: har tortishda qism elastik cho'ziladi va qaytadi, 'rel' da uziladi. -> (siljish sm, kuchlanish 0..1)"""
    d = 0.; k = 0.
    for i, a in enumerate(tugs):
        q = t-a
        if 0 <= q < .62 and t < rel: u = smooth(q/.26) if q < .30 else math.exp(-(q-.30)/.05)*math.cos((q-.30)*38); d += amp*(1+.55*i)*u; k = max(k, abs(u)*(.6+.2*i))
    if t >= rel: q = t-rel; d = amp*2+150*(1-math.exp(-q*3.4))*(1-.0)-10*math.exp(-q*5)*math.sin(q*16)*0
    return d, k
def debris(cv, x, y, q, s=1., n=16, seed=3):
    """uzilganda uchgan boltlar, zang changi"""
    if not 0 <= q < 1.1: return
    dust2(cv, x, y, q, 70*s, seed)
    for i in range(n): a = -math.pi*(.08+.84*rnd(i, seed)); v = (260+420*rnd(i, seed+1))*s; X = x+v*math.cos(a)*q; Y = y+v*math.sin(a)*q+900*s*q*q*.6; r = (3+4*rnd(i, seed+2))*s; cv.save(); cv.translate(X, Y); cv.rotate(720*q*(rnd(i, 5)-.5)*3); plate(cv, [(r*math.cos(u), r*math.sin(u)) for u in np.arange(0, 6.2, 1.047)], ST_ if i % 3 else RST, .3, ol=1.6*s, rough=0, wear=0); cv.restore()
    sparks(cv, x, y, q, 90*s, 14, seed, '#ffe08a', 3.4*s)
def dust2(cv, x, y, q, r, seed=0, life=1., c=('#a68a5e', '#cdb387', '#ecd9ae'), a=.9, n=11):
    """chang buluti: yumshoq, qatlamli, konturli"""
    f = q/life
    if not 0 < f < 1: return
    G = []
    n = int(n*2.2)
    for i in range(n): u = 6.283*rnd(i, seed); d = r*eout(f)*(.25+1.0*rnd(i, seed+1)); G.append((x+d*math.cos(u)*1.3, y-abs(d*math.sin(u))*.7-r*.4*f, r*(.13+.22*rnd(i, seed+2)**1.5)*eout(f*4)*(1-f*.45)))
    al = a*.86*(1-smooth((f-.2)/.8)); cv.saveLayerAlpha(None, int(255*al)); g = lambda k, d: pathof(UU([skPoint(x_-r_*d, y_-r_*d*1.3).buffer(max(.1, r_*k), 12) for x_, y_, r_ in G]).buffer(1)); cv.drawPath(g(1.05, 0), pt('#5a4526', .38)); cv.drawPath(g(1, 0), pt(c[0])); cv.save(); cv.clipPath(g(1, 0), True); cv.drawPath(g(.86, .16), pt(c[1])); cv.drawPath(g(.55, .34), pt(c[2])); ANC[:] = x, y; grain(cv, '#6b5230', .07, .02, .02, seed, 2); cv.restore(); cv.restore()
# ---------- snaryad: x o'qi bo'ylab, markaz (0,0,0), uchi +x
def dart(cv, w=1.):
    tub(cv, (-27, 0, 0), (-20, 0, 0), 1.9, C=ST_, w=1.6*w, seed=1)
    fins = sorted(range(5), key=lambda k: math.sin(math.radians(72*k+18))*.7+.7*math.cos(math.radians(72*k+18))*0)
    def fin(k): a = math.radians(72*k+18); c, s = math.cos(a), math.sin(a); f = lambda x, r: (x, r*s, r*c); plate(cv, F(f(-29, 1.6), f(-30, 6.2), f(-24, 6.2), f(-16, 1.6)), ST_, .25+.3*s, ol=1.7*w, rough=.6, wear=.4, seed=k)
    B = [k for k in range(5) if math.cos(math.radians(72*k+18)) < 0]; [fin(k) for k in B]; tub(cv, (-29, 0, 0), (-15, 0, 0), 1.9, C=ST_, w=1.6*w, seed=2); [fin(k) for k in range(5) if k not in B]
    tub(cv, (-15, 0, 0), (18, 0, 0), 1.75, C=CR, w=1.7*w, seed=3, rough=.4, cap=False); [ink(cv, circ((x, 0, 0), 1.8, 'x', a0=-60, a1=150), 1.1*w, a=.6) for x in np.arange(-11, 12, 2.3)]; tub(cv, (18, 0, 0), (28, 0, 0), 1.75, .25, BR, w=1.7*w, seed=4, cap=False)
def petal(cv, k, op, w=1.):
    a = 90+120*k; c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); M = Mt(-op*26, s*op*24, c*op*24)@Mr('z', 0)@Mr('y', op*38*c)@Mr('z', -op*38*s)
    with R.at(M):
        ar = lambda x, r, n=9: [(x, r*math.sin(math.radians(b)), r*math.cos(math.radians(b))) for b in np.linspace(a-57, a+57, n)]; f = lambda x0, r0, x1, r1, C, kk: plate(cv, np.array([R(*p) for p in ar(x0, r0)]+[R(*p) for p in ar(x1, r1)[::-1]]), C, kk, ol=1.7*w, rough=.6, seed=k)
        f(-7, 2, 7, 2, ST_, -.5); f(-7, 2., -4, 6., AL, -.1); f(4, 6., 8, 2.2, AL, .35); f(-4, 6.1, 4, 6.1, AL, .15+.3*s); f(-3, 6.4, -1.4, 6.4, CU, .2); f(1.2, 6.4, 2.8, 6.4, CU, .2); f(4, 3., 4, 6.1, AL, .5)
def sabot(cv, op=0., w=1.):
    ks = sorted(range(3), key=lambda k: math.cos(math.radians(90+120*k))); b = [k for k in ks if math.cos(math.radians(90+120*k)) < -.2]
    [petal(cv, k, op, w) for k in b]; dart(cv, w); [petal(cv, k, op, w) for k in ks if k not in b]
def charge(cv, w=1.): tub(cv, (-20, 0, 0), (-14, 0, 0), 6.6, C=CR, w=1.8*w, seed=7, rough=.4); tub(cv, (-14, 0, 0), (20, 0, 0), 6.2, C=BOR, w=1.8*w, seed=8, rough=1.); [ink(cv, circ((x, 0, 0), 6.3, 'x', a0=-60, a1=150), 1.3*w, a=.6) for x in (-10, 14)]
# ---------- bo'ylama kesim (z=0 tekisligi, uzoq yarmi ko'rinadi)
HP = [(335, 100), (208, 151), (-300, 151), (-312, 120), (-296, 60), (-284, 47), (284, 47)]; HI = [(292, 100), (196, 143), (-292, 143), (-303, 119), (-288, 62), (-279, 53), (272, 53)]
def tprof(k=0.):
    a = [tp(0, t)[:2] for t in np.arange(0, 9.01, .5)]; b = [tp(180, t)[:2] for t in np.arange(9, -.01, -.5)]; o = np.array(a+b); i = o.copy(); i[:, 0] = np.where(o[:, 0] > TC, np.minimum(o[:, 0]-46*np.clip((214-o[:, 1])/50, .12, 1), 96), o[:, 0]+15); i[:, 1] = np.minimum(o[:, 1], 212-6*0); i[:, 1] = np.where(o[:, 1] > 205, 208, i[:, 1]); return o, i
def steel(cv, g, z=0):
    """kesilgan zirh: och po'lat, shtrix"""
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        P = skia.Path(); [P.addPoly([skia.Point(*map(float, R(x, y, z))) for x, y in r.coords[:-1]], True) for r in [q.exterior, *q.interiors]]; P.setFillType(skia.PathFillType.kEvenOdd); cv.save(); cv.clipPath(P, True); cv.drawPaint(pt('#c8ced0')); 
        for x in np.arange(-420, 460, 6.5): cv.drawPath(sp(F((x, 40, z), (x+2.6, 40, z), (x+184, 224, z), (x+181, 224, z))), pt('#77828a', .8))
        ANC[:] = 0, 0; grain(cv, '#39424a', .3, .1, .1, 4, 3); cv.restore(); [ink(cv, F(*[(x, y, z) for x, y in r.coords[:-1]]), 3, close=True) for r in [q.exterior, *q.interiors]]
def cutaway(cv, t=0., crew=1., eng=True, az=True, rot=0., men=True, breech=0., gunel=0., azo=1., full=False, lit=-1, off=0., mid=None):
    """kesim sahnasi: uzoq devor, jihozlar, motor, avtomat, to'p, ekipaj"""
    zf = -104; zn = 104 if full else 0; run_gear(cv, -168, -110, False, off); plate(cv, F((-296, 60, zf-1), (285, 60, zf-1), (285, 40, zf-1), (-290, 40, zf-1)), DK, 0, ol=0, wear=0); [tub(cv, (x+24, 46, -108), (x+24, 46, -2), 3.4, C=ST_, w=1.6) for x in WX]
    plate(cv, F(*[(x, y, zf) for x, y in HI]), IV, -.1, seed=2, rough=.9, streak=.6, wear=0); plate(cv, F((272, 53, zf), (-279, 53, zf), (-279, 53, zn), (272, 53, zn)), IV, -.65, seed=3, rough=1.); plate(cv, F((292, 100, zf), (292, 100, 0), (272, 53, 0), (272, 53, zf)), IV, -.4, seed=4); plate(cv, F((292, 100, zf), (292, 100, 0), (196, 143, 0), (196, 143, zf)), IV, -.75, seed=4)
    [ink(cv, F((x, 56, zf+.5), (x, 141, zf+.5)), 2, a=.55) for x in range(-130, 200, 55)]; [rivets(cv, (x+4, 60, zf+1), (x+4, 138, zf+1), 8, 'z', 1.2, IV) for x in range(-130, 200, 55)]
    for j, y in enumerate((132, 126, 121)): c = cat(F((-140, y, zf+3), (-60, y+3, zf+3), (40, y-2, zf+3), (120, y+2, zf+3), (190, y-4, zf+3)), False); ink(cv, c, 5, v=0); ink(cv, c, 3, (RED['b'], BLK['l'], CU['b'])[j], v=0)
    o, i = tprof(); q = F(*[(x, y, -70*max(.05, 1-((y-150)/70)**2)) for x, y in i]); plate(cv, q, IV, .1, seed=6, rough=.9, wear=0, g=(R(20, 214, -60), R(20, 150, -60))); [ink(cv, cat(F((x, 151, -80), (x*.8+4, 190, -60), (x*.6+8, 208, -30)), False), 2, a=.4) for x in (-80, -30, 30, 80)]
    bx(cv, -86, -50, 164, 192, -66, -46, OL, w=1.9, seed=7); [disc(cv, (-78+i*10, 184, -45.6), 3, C=BLK, k=.3, w=1.2) for i in range(3)]; bx(cv, 58, 84, 176, 196, -58, -36, BLK, w=1.9, seed=8)   # radio, nishon
    # orqa: motor bo'linmasi
    plate(cv, F((-140, 143, zf), (-140, 143, 0), (-140, 53, 0), (-140, 53, zf)), IV, -.3, seed=9); plate(cv, F((-140, 53, 0), (-146, 53, 0), (-146, 143, 0), (-140, 143, 0)), ST_, .3, ol=1.8)
    if eng:
        with R.at(Mt(-212, 88, -46)@Mt(k=.9)): engine(cv, t, .3)
        bx(cv, -285, -262, 60, 100, -70, -8, ST_, w=2, seed=12)
    if az: azring(cv, rot, full=full, lit=lit)
    plate(cv, F((112, 84, zf), (112, 84, 0), (-86, 84, 0), (-86, 84, zf)), OL, .2, seed=13, rough=.8) if azo else None   # aylanuvchi pol
    if azo: plate(cv, F((112, 84, 0), (-86, 84, 0), (-86, 80, 0), (112, 80, 0)), ST_, .3, ol=1.8)
    if men and crew > 0: man(cv, -6, 178, -34, (112, 128), 'sit', t=t, k=.86); 
    if mid: mid(cv)
    breechs(cv, breech, gunel)
    tub(cv, (-6, 212, -42), (-6, 219, -42), 24, C=OL, w=2., cap=False); disc(cv, (-6, 219, -42), 23, 'y', k=.5, w=1.8); tub(cv, (60, 206, -44), (60, 224, -44), 9, C=OL, w=1.9)
    steel(cv, Polygon(HP).difference(Polygon(HI)).difference(sbox(-100, 140, 125, 160))); steel(cv, Polygon(o).buffer(0).difference(Polygon(i).buffer(0)).difference(sbox(30, 171, 170, 189)).difference(sbox(-85, 149, 96, 156)))
    if men and crew > 1: man(cv, -62, 180, 14, (112, 140), 'sit', True, t+3, .88)
    if men and crew > 2: man(cv, 158, 122, 6, (140, 116), 'lie', t=t+1.4, k=.62); q = cat(F((196, 100, 6), (199, 92, 10), (196, 84, 6)), False)
def sbox(a, b, c, d): from shapely.geometry import box as B; return B(a, b, c, d)
def breechs(cv, op=0., el=0.):
    """to'pning kesilgan orqa qismi: kamera, zatvor"""
    with R.at(Mr('z', el, (105, 180, 0))):
        plate(cv, F((30, 196, -14), (150, 194, -14), (150, 166, -14), (30, 164, -14)), ST_, -.2, ol=2)
        plate(cv, F((22, 186.6, 0), (590, 186.4, 0), (590, 173.6, 0), (22, 173.4, 0)), dict(d='#0e1114', s='#2c333a', b='#59646c', l='#8b979e', h='#c9d3d6'), .1, ol=2., rough=.5, wear=0)
        for y0, y1, y2 in ((186.6, 200, 192), (173.4, 160, 168)): g = Polygon([(22, y0), (22, y1), (70, y1), (84, y2), (590, 180+(11 if y0 > 180 else -11)), (590, y0)]).buffer(0); steel(cv, g, 1)
        h = 27*op; plate(cv, F((14, 188+h, 2), (28, 188+h, 2), (28, 172+h, 2), (14, 172+h, 2)), CR, .1, ol=2.4, seed=5); [bolt(cv, (21, y+h, 2.4), 'z', 1.4) for y in (184, 176)]
def azring(cv, rot=0., k=1., c=(12, 66, 0), lit=-1, hid=-1, full=False, liftk=0.):
    """avtomat: 22 kassetali charxpalak. lit - yorug' kassetalar soni"""
    X, Y, Z = c; pl = lambda r, y, a0=0, a1=360: circ((X, y, Z), r, 'y', 60, a0, a1); vis = lambda z: full or z < 6
    if full: plate(cv, hull(pl(104, Y-13), pl(104, Y-10)), ST_, -.3, ol=2.2); disc(cv, (X, Y-10, Z), 103, 'y', C=ST_, k=-.1, w=1.8, seed=4, rough=1.2)
    L = []
    for i in range(22): a = math.radians(rot+i*360/22); L.append((i, a, math.sin(a)))
    L.sort(key=lambda q: R.z(X+70*math.cos(q[1]), Y, Z+70*math.sin(q[1])), reverse=True); mid = False
    for i, a, s in L:
        z = Z+66*s
        if not vis(z): continue
        if not mid and s > 0: mid = True; hub(cv, X, Y, Z) if full else None
        d = np.array([math.cos(a), 0, math.sin(a)]); n = np.array([-math.sin(a), 0, math.cos(a)]); P = lambda r, y, w: np.array([X, Y+y, Z])+d*r+n*w; on = i < lit
        if i == hid: continue
        plate(cv, np.array([R(*P(28, -9, -7)), R(*P(98, -9, -11)), R(*P(98, -9, 11)), R(*P(28, -9, 7))]), OL, .1, ol=1.6, seed=i); tub(cv, P(34, -3, 0), P(92, -3, 0), 5.2, 5.2, BR if on else ST_, w=1.7, seed=i, rough=.6); tub(cv, P(92, -3, 0), P(97, -3, 0), 5.2, 3, CU, w=1.5, seed=i)
        tub(cv, P(40, 9, 0), P(88, 9, 0), 5.6, 5.6, BOR, w=1.7, seed=i+3, rough=.8); tub(cv, P(88, 9, 0), P(92, 9, 0), 5.9, C=CR, w=1.5)
        [plate(cv, np.array([R(*P(r, -9, 7.4)), R(*P(r, 16, 7.4)), R(*P(r+4, 16, 7.4)), R(*P(r+4, -9, 7.4))]), OL, .3, ol=1.3, wear=0) for r in (48, 80)]
        if on: x, y = R(*P(90, 9, 0)); cv.drawCircle(float(x), float(y), 13, pt('#ffbe3c', .45, 0, 7))
def hub(cv, X, Y, Z): tub(cv, (X, Y-10, Z), (X, Y+14, Z), 17, 15, AL, w=2.2, seed=2); disc(cv, (X, Y+14.4, Z), 11, 'y', C=ST_, k=.3, w=1.6); [bolt(cv, (X+8*math.cos(a), Y+14.8, Z+8*math.sin(a)), 'y', 1.2) for a in np.arange(0, 6.2, 1.05)]
# ---------- torsion mili
def torsion(cv, x, y, z0, z1, tw=0., r=4.6, hot=0.):
    d = np.array([0, 0, 1.]); tub(cv, (x, y, z0), (x, y, z1), r, C=hot_(hot), w=2.2, seed=5, rough=.5); n = 26
    for j in range(8):   # buralish chiziqlari
        a = [math.radians(j*45+tw*(k/n)) for k in range(n+1)]; P = [(x+r*1.02*math.cos(q), y+r*1.02*math.sin(q), z0+(z1-z0)*k/n) for k, q in enumerate(a)]; g = R(*P); w = R.e-np.array([x, y, 0]); vis = [(math.cos(q)*w[0]+math.sin(q)*w[1]) > 0 for q in a]; i = 0
        while i < n:
            if vis[i]:
                k = i
                while k < n and vis[k+1]: k += 1
                if k > i: ink(cv, g[i:k+1], 2.4, '#14161a' if j % 2 else CR['h'], .75, v=0)
                i = k+1
            else: i += 1
    for z in (z0, z1-14): tub(cv, (x, y, z), (x, y, z+14), r+1.6, C=ST_, w=1.8, seed=6); [ink(cv, F((x+(r+1.8)*math.cos(a), y+(r+1.8)*math.sin(a), z), (x+(r+1.8)*math.cos(a), y+(r+1.8)*math.sin(a), z+14)), 1.2, a=.7) for a in np.arange(-.9, 2.4, .42)]
def hot_(k): return {q: hx(CR[q], dict(d='#5a1204', s='#b83412', b='#f0702a', l='#ffb04a', h='#fff0b0')[q], k) for q in CR}
# ---------- zanjir bo'lagi (panjada osilgan)
def strip(cv, pts, z0, z1, sgn=1.):
    q = cat(pts, False, 12); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; PATH[0] = (q, d); n = int(d[-1]/TL); L = [(k+.5)*TL for k in range(n)]; [link(cv, s, z0, z1, i=k, sgn=sgn) for k, s in sorted(enumerate(L), key=lambda e: -R.z(*tpt(e[1]), (z0+z1)/2))]; PATH[0] = None
# ---------- tovuq: tanasi (bx,by,br) tank bilan, boshi (hx,hy) joyida
WH = dict(d='#5a4a3c', s='#a8967e', b='#e2d6c0', l='#f7f0e0', h='#ffffff')
def hen(cv, bx_, by_, br, hx_, hy_, t, s=1.):
    o = t72.LW; cv.save(); cv.scale(s, s); b = np.array([bx_, by_], float); c, q = math.cos(math.radians(br)), math.sin(math.radians(br)); X = lambda P: [(b[0]+x*c-y*q, b[1]+x*q+y*c) for x, y in P]; h = np.array([hx_, hy_], float)
    for i, x in enumerate((-8, 22)):
        for col_, w in (('#1a0d04', 11), ('#d8921e', 6.5)): ink(cv, X([(x, 60), (x+4, 92), (x-2, 118)]), w, col_, v=0); [ink(cv, X([(x-2, 117), (x-2+dx, 126)]), w*.8, col_, v=0) for dx in (-20, 14, 28)]
    for i in range(7): P = cat(X([(-60, 0), (-104-6*i*(i < 4), -34-13*i), (-124+9*i, -58-10*i), (-96+8*i, -30-8*i), (-46, 22)]), n=6); plate(cv, P, WH, -.5+.12*i, ol=3.4, rough=.5, wear=0, seed=i)
    nk = np.array(X([(46, -26)])[0]); d = h-nk; m = np.array([-d[1], d[0]])/np.hypot(*d); N = cat([nk-d*.18+m*48, nk+d*.45+m*27, h+m*17, h-m*17, nk+d*.45-m*25, nk-d*.2-m*44], n=7)
    B = cat(X([(-76, -10), (-52, -44), (0, -46), (52, -44), (80, -8), (68, 40), (24, 70), (-30, 62), (-66, 32)]), n=7); plate(cv, B, WH, .1, ol=4.4, rough=.6, wear=0); plate(cv, N, WH, .15, ol=4.4, rough=.5, wear=0); cv.save(); cv.clipPath(sp(B), True); plate(cv, N, WH, .15, ol=0, rough=.5, wear=0); cv.drawPath(sp(cat(X([(-80, 20), (0, 48), (70, 20), (60, 90), (-60, 90)]))), pt(WH['s'], .7))
    for r in range(5):   # ko'krak patlari
        for k in range(5): p = np.array(X([(6+k*17-(r % 2)*8, -28+r*19)])[0]); ink(cv, cat([p+[-8, -5], p+[0, 5], p+[8, -5]], False, 5), 2.6, WH['d'], .55)
    cv.restore(); [ink(cv, cat([nk+d*u+m*(16-9*v), nk+d*(u-.08)+m*(8-9*v), nk+d*u+m*(1-9*v)], False, 5), 2.4, WH['d'], .5) for u in (.1, .3, .5, .7) for v in (0, 1.6)]
    for i in range(4): plate(cv, cat(X([(30-i*4, -20+i*13), (-16, -24+i*14), (-72-i*3, 2+i*12), (-40, 14+i*11), (16, 8+i*12)]), n=6), WH, .35-.22*i, ol=3.4, rough=.5, wear=0, seed=i+4)
    cv.save(); cv.translate(*map(float, h)); plate(cv, cat([(-24, -18), (-26, -44), (-12, -34), (-6, -54), (6, -36), (18, -48), (20, -22), (0, -14)], n=6), RED, .3, ol=3.8, rough=.4, wear=0); plate(cv, cat([(-24, 0), (-14, -24), (10, -25), (25, -8), (22, 12), (0, 22), (-18, 16)], n=6), WH, .3, ol=4, rough=.4, wear=0); plate(cv, cat([(14, 10), (26, 14), (27, 36), (18, 42), (10, 26)], n=5), RED, .1, ol=3.4, rough=.4, wear=0); plate(cv, cat([(20, -9), (38, -3), (50, 6), (34, 9), (20, 9)], n=5), YE, .3, ol=3.6, rough=.3, wear=0); ink(cv, [(24, 3), (44, 5)], 2.4); cv.drawCircle(8, -5, 8.4, pt('#160a04')); cv.drawCircle(8, -5, 6.6, pt('#f0a024')); cv.drawCircle(9.4, -5, 3.6, pt('#120804')); cv.drawCircle(7.6, -7, 1.7, pt('#ffffff')); cv.restore(); cv.restore(); t72.LW = o
# ---------- choy piyolasi (stvol ustida)
def cup(cv, x, y, s, slosh=0.):
    cv.save(); cv.translate(float(x), float(y)); cv.scale(s, s); PW = dict(d='#22405e', s='#9fb2bd', b='#e8ecea', l='#ffffff', h='#ffffff'); plate(cv, cat([(-30, -36), (30, -36), (24, -12), (12, 0), (-12, 0), (-24, -12)], n=6), PW, .1, ol=3, rough=.2, wear=0)
    for i in range(6): u = -22+i*8.8; ink(cv, cat([(u-3, -22), (u, -28), (u+3, -22), (u, -14), (u-3, -22)], False, 5), 2.6, '#1d4f8c')
    ink(cv, cat([(-24, -11), (0, -7), (24, -11)], False), 3, '#1d4f8c'); cv.drawOval(skia.Rect.MakeLTRB(-31, -42, 31, -30), pt('#0c0e0a')); cv.drawOval(skia.Rect.MakeLTRB(-28.6, -40.6, 28.6, -31.4), pt('#f3f4ee')); cv.drawOval(skia.Rect.MakeLTRB(-25, -38.8, 25, -32), pt('#9a5a12')); cv.drawOval(skia.Rect.MakeLTRB(-19, -38, 4, -35.4), pt('#e8a83c', .8))
    for i in range(3): u = i*13-13; ink(cv, cat([(u, -44), (u+5*math.sin(i+slosh), -58), (u-4*math.sin(i+slosh*1.3), -72), (u+4, -86)], False), 3.6, '#ffffff', .45)
    cv.restore()
