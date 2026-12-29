"""«Бомбаи атомӣ чӣ тавр кор мекунад?» 2-variant. python3 film.py still out.jpg 3.0 ... | render N k | mix"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from core import *
F = Film(HERE, 25)
ST, wt = F.ST, F.wt

# ---------------- 3D tashqi ko'rinish
def ext(cv, th, eye, f, tgt, at=(540, 800), ant=False):
    studio(cv, 0); view(th, eye, f, tgt, at); ground_shadow(cv, -30, 0, 250, 130); stand(cv); bomb(cv, Mt(0, 190, 0))
    if ant:
        for x, y0, y1, z in ((60, 312, 370, 40), (105, 290, 348, 55), (60, 312, 370, -40)):
            line3(cv, [(x, y0, z), (x+14, y1, z*1.2)], 8); line3(cv, [(x, y0, z), (x+14, y1, z*1.2)], 4, ST_['l'])
            line3(cv, [(x-8, y1, z*1.2), (x+36, y1, z*1.2)], 6); 
def P3(x, y, z=0): q = R(x, y, z); return float(q[0]), float(q[1])

def s0(cv, t, lt, d):
    u = smooth(lt/d); ext(cv, 46-18*u, 330, 1.6+.35*u, (-40, 110, 0)); title(cv, 'БОМБАИ АТОМӢ', 390, lt/.35, 92)
def hook(cv, t, lt, d): boom_day(cv, t, lt*1.75, d*1.75)
def s1(cv, t, lt, d):
    u = smooth(lt/d); ext(cv, 130-100*u, 330-60*u, 1.7+.25*u, (-40, 140, 0))
def s2(cv, t, lt, d):
    u = smooth(lt/d); ext(cv, 28-20*u, 270, 1.95+.2*u, (0, 190, 0))
    q = [P3(x, 190+s_*np.interp(x, [p[0] for p in BPROF], [p[1] for p in BPROF]), 0) for s_, xs in ((1, range(-180, 176, 25)), (-1, range(170, -186, -25))) for x in xs]
    glow(cv, q, k=cl(lt/.3)); name_tag(cv, '«КОРПУС»', 760, 420, *P3(60, 290, 60), (lt-.25)/.25)
def s4(cv, t, lt, d):
    u = smooth(lt/.9); ext(cv, 8+42*u, 270+30*u, 2.1+1.2*u, (-200*u, 190, 0), (540, 800))
    q = [P3(x, 190+y, 40) for x, y in ((-175, 50), (-310, 100), (-310, -100), (-175, -50))]; glow(cv, q, k=cl((lt-.5)/.3))
    name_tag(cv, '«СТАБИЛИЗАТОР»', 560, 420, *P3(-280, 270, 40), (lt-.6)/.25, 58)
def s5(cv, t, lt, d):           # sxema: patsiz tebranadi, pat bilan rost
    board(cv, t)
    for i, (fin, y) in enumerate(((False, 570), (True, 1010))):
        a = lt-(.0 if not fin else d*.35)
        if a < 0: continue
        wob = (26*math.sin(a*9) if not fin else 26*math.sin(a*11)*math.exp(-a*2.6))
        for k in range(9):
            x = 1180-((a*900+k*150) % 1300); ink(cv, [(x, y-150+k*37), (x+110, y-150+k*37)], 4, '#bfe6ff', .55)
        cv.save(); cv.translate(540, y); cv.rotate(wob)
        P = [(x*1.45, r*1.0) for x, r in BPROF]+[(x*1.45, -r*1.0) for x, r in BPROF[::-1]]; plate(cv, cat(P, True, 6), DK if fin else BLK, .2, ol=5)
        if fin:
            for s_ in (-1, 1): plate(cv, [(-240, s_*30), (-370, s_*140), (-430, s_*140), (-375, s_*24)], KH, .25, ol=5)
        cv.restore()
        text(cv, '✓ рост' if fin else '✗ меларзад', 880, y+190, 52, '#8dff70' if fin else '#ff8a70', 900, out='#10131c', ow=12)
    title(cv, 'ДАР ҲАВО', 320, lt/.3, 74, '#ffffff')
def s6(cv, t, lt, d):
    u = smooth(lt/.7); ext(cv, 50-25*u, 300, 2.0+1.0*u, (60*u, 190+60*u, 0), ant=True)
    glow(cv, [P3(x, y, z) for x, y, z in ((40, 300, 50), (40, 380, 50), (140, 380, 60), (140, 290, 70))], k=cl((lt-.4)/.3))
    name_tag(cv, 'АНТЕННАҲО', 420, 420, *P3(74, 370, 48), (lt-.3)/.25)
def s7(cv, t, lt, d):           # balandlikni o'lchash
    grad(cv, 0, 1920, ['#06122a', '#1c4274', '#7fb4dd']); u = lt/d
    mount(cv, 1190, 130, '#2c4a63', 2.6); grad(cv, 1190, 1920, ['#3a5a3a', '#152015'], rect=(0, 1190, 1080, 1920))
    y = 430+180*smooth(u); cv.save(); cv.translate(360, y); cv.rotate(64)
    P = [(x*.85, r*.75) for x, r in BPROF]+[(x*.85, -r*.75) for x, r in BPROF[::-1]]
    for s_ in (-1, 1): plate(cv, [(-140, s_*20), (-215, s_*92), (-250, s_*92), (-220, s_*18)], DK, .2, ol=4)
    plate(cv, cat(P, True, 6), KH, .2, ol=5); cv.restore()
    for i in range(5):      # to'lqin pastga va qaytib
        a = (lt*1.1+i*.2) % 1; r = 60+620*a; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(400-r, y+80-r, 400+r, y+80+r), 50, 80); cv.drawPath(p, pt('#7ff5ff', 1-a, 9))
    for i in range(3):
        a = (lt*1.1+.5+i*.33) % 1; r = 480*(1-a)+20; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(470-r, 1190-r, 470+r, 1190+r), 235, 70); cv.drawPath(p, pt('#ffe27a', a*.9, 7))
    h = int(2400-1800*smooth(u)); rr(cv, 640, 560, 990, 800, 30, pt('#06121f', .92)); rr(cv, 640, 560, 990, 800, 30, pt('#7ff5ff', 1, 6))
    text(cv, 'БАЛАНДӢ', 815, 630, 40, '#9fd8ff', 900); text(cv, f'{h} м', 815, 750, 90, '#ffe27a', 900)

# ---------------- kesim (2D): x = 600+u*S
S_ = 1.9; CX, CY = 600, 800
def X(x): return CX+x*S_
PROF_UP = [(X(x), CY-r*S_) for x, r in BPROF]; PROF_DN = [(X(x), CY+r*S_) for x, r in BPROF]
def p_batt(cv, x, y, s, t):
    cv.save(); cv.translate(x, y); cv.scale(s, s); box(cv, -52, -62, 52, 70, dict(d='#04140c', s='#0c3a22', b='#17683c', l='#2b9a5c', h='#a8ffd0'), .2, 10)
    for dx in (-26, 26): box(cv, dx-12, -80, dx+12, -60, ST_, .3, 4)
    text(cv, '+', -26, -24, 34, '#ffffff', 900); text(cv, '−', 26, -24, 34, '#ffffff', 900)
    cv.drawPath(sp([(8, -8), (-20, 26), (-2, 26), (-10, 56), (22, 16), (4, 16)]), pt('#ffe27a')); cv.restore()
def p_safe(cv, x, y, s, t):
    cv.save(); cv.translate(x, y); cv.scale(s, s); box(cv, -40, -48, 40, 52, ST_, .15, 10); disk(cv, 0, -4, 24, BLK, .2)
    box(cv, -8, -90, 8, -6, dict(d='#3a0505', s='#7d0f0c', b='#c4241c', l='#ee4b3c', h='#ffc4b8'), .3, 5); cv.drawCircle(0, -100, 20, pt('#c4241c', 1, 9)); cv.drawCircle(0, -100, 20, pt('#10131c', 1, 2))
    for i in range(3): ink(cv, [(-26, 20+i*10), (26, 20+i*10)], 3, '#10131c', .7)
    cv.restore()
def p_core(cv, x, y, s, t):
    halo(cv, x, y, 90*s, '#8dff70', .55+.2*math.sin(t*6)); disk(cv, x, y, 42*s, dict(d='#0d130d', s='#26382a', b='#4f6e55', l='#83a689', h='#e8fff0'), .2)
    cv.drawCircle(x, y, 17*s, pt('#c8ffb0', .9, 0, 6*s))
def p_hex(cv, x, y, s, t, squeeze=0.):
    """portlovchi shar: bo'laklarga bo'lingan qobiq"""
    r0 = 46*s; r1 = (112-28*squeeze)*s
    for i in range(10):
        a0, a1 = i*.6283+.02, (i+1)*.6283-.02; q = [(x+r1*math.cos(a), y+r1*math.sin(a)) for a in np.linspace(a0, a1, 8)]+[(x+r0*math.cos(a), y+r0*math.sin(a)) for a in np.linspace(a1, a0, 6)]
        plate(cv, q, dict(d='#3a2000', s='#7d4a05', b='#c98a14', l='#eeb33a', h='#fff0b0'), .25 if i % 2 else 0, ol=3.5)
def cutaway(cv, t, hide=(), gl=None, k=1., cover=0., off=(0, 0)):
    """bomba kesimi. cover: 1 = ustki qobiq yopiq"""
    P = PROF_UP+PROF_DN[::-1]
    for s_ in (-1, 1): plate(cv, [(X(-168), CY+s_*60), (X(-250), CY+s_*172), (X(-305), CY+s_*172), (X(-262), CY+s_*56)], DK, .25, ol=5)
    plate(cv, cat(P, True, 4), KH, .2, ol=6)
    inner = [(X(x*.9), CY-max(2, r-15)*S_) for x, r in BPROF[1:-1]]+[(X(x*.9), CY+max(2, r-15)*S_) for x, r in BPROF[1:-1][::-1]]
    pi = cat(inner, True, 4); cv.drawPath(sp(pi), pt('#141c16')); ink(cv, pi, 5, close=True)
    for x in (-110, 100): ink(cv, [(X(x), CY-(84 if x < 0 else 92)*S_), (X(x), CY+(84 if x < 0 else 92)*S_)], 7, '#5d6a52')
    for c_, pts_ in (('#d8432e', [(X(-130), 760), (X(-105), 660), (X(-30), 650), (X(10), 690)]), ('#3f74bd', [(X(-130), 870), (X(-95), 945), (X(-25), 950), (X(10), 910)])):
        q = cat(pts_, False, 10); ink(cv, q, 11, v=0); ink(cv, q, 6, c_, v=0)
    for n, fn, x, sc in (('batt', p_batt, -132, .95), ('safe', p_safe, -78, .9)):
        if n not in hide: fn(cv, X(x), CY, sc, t)
    if 'hex' not in hide: p_hex(cv, X(32), CY, 1.35, t)
    if 'core' not in hide: p_core(cv, X(32), CY, 1.1, t)
    else: disk(cv, X(32), CY, 50, BLK, -.3)
    if gl:
        x, y, r = {'batt': (X(-132), CY, 90), 'safe': (X(-78), CY-20, 90), 'hex': (X(32), CY, 165), 'core': (X(32), CY, 62)}[gl]
        glow(cv, [(x+r*math.cos(a), y+r*math.sin(a)) for a in np.linspace(0, 6.283, 36)], k=k)
    if cover > 0:
        top = cat(PROF_UP+[(X(176), CY+4), (X(-185), CY+4)], True, 3); cv.save(); cv.translate(off[0], off[1])
        cv.save(); cv.translate(X(0), CY-100); cv.rotate(-off[0]*.04); cv.translate(-X(0), -CY+100)
        plate(cv, top, KH, .35, ol=6)
        for x in (-120, -40, 45, 120): bolt2(cv, X(x), CY-24, 15)
        cv.restore(); cv.restore()
def cut_bg(cv, t): studio(cv, t, ('#06151c', '#0d2b34', '#1a4650'), ('#2b3438', '#171d20', '#0a0d0f'), '#bff4ff')

def s8(cv, t, lt, d):           # boltlar + qobiqning usti olinadi
    cut_bg(cv, t); u = smooth(lt/d); k, rel = tug(lt, 1.55, 1.95, 2.25)
    jx, jy = jit(t, 16*math.exp(-(lt-2.25)/.2) if lt > 2.25 else 0)
    cv.save(); cam(cv, 620+jx, 760+jy, 1.12-.14*u, -5+7*u, 540, 790)
    ox, oy = 8*k+rel*230, -26*k-rel*620
    cutaway(cv, t, cover=1, off=(ox, oy)) if lt < 1.35 else cutaway(cv, t, cover=1, off=(ox, oy))
    if lt < 1.35:
        j = min(3, int(lt/.3)); bx = X((-120, -40, 45, 120)[j]); wrench(cv, bx+12+jit(t, 4)[0]+600*ein((lt-1.15)/.2), CY-26+jit(t, 4)[1], .8)
    for j, x in enumerate((-120, -40, 45, 120)):
        a = lt-.3*j-.22
        if 0 < a < 1: bolt2(cv, X(x)+(j-1.5)*220*a, CY-30-520*a+1500*a*a, 17)
    if lt > 1.3:
        ap = 1-eout((lt-1.3)/.25); gx, gy = X(60)+ox+500*ap, CY-170+oy+240*ap
        arm(cv, SOLDIER, (gx, gy), 205, (gx+250, gy+150), (gx+650, gy+260), 'grip', 1.3)
    cv.restore()

def pulled(name, fn, x, out, tool, hand, tag_, sc, out_size, glowr=None):
    def sc_(cv, t, lt, d):
        pull_out(cv, t, lt, d, lambda cv, t, taken, g: (cut_bg(cv, t) if False else None, cutaway(cv, t, hide=(name,) if taken else (), gl=name if g > 0 else None, k=g)), fn, (X(x), CY), out, tool, hand, tag_, (540, 360), 1.55, sc, out_size)
    def wrapped(cv, t, lt, d): cut_bg(cv, t); sc_(cv, t, lt, d)
    return wrapped
s9 = pulled('batt', p_batt, -132, (330, 520), 'hand', SOLDIER, '«АККУМУЛЯТОР»', .95, 2.3)
s11 = pulled('safe', p_safe, -78, (380, 1120), 'hand', TANKER, '«ПРЕДОХРАНИТЕЛЬ»', .9, 2.3)
s15 = pulled('core', p_core, 32, (330, 540), 'tweez', SOLDIER, 'ЯДРО', 1.1, 3.2)

def s10(cv, t, lt, d):          # akkumulyator tok beradi
    board(cv, t); u = smooth(lt/d); cv.save(); cam(cv, 540, 780, .95+.1*u)
    p_batt(cv, 540, 1010, 2.6, t)
    for i, (x, lab) in enumerate(((230, 'датчик'), (540, 'соат'), (850, 'антенна'))):
        path = [(540, 800), (540, 700), (x, 700), (x, 560)]; q = cat(path, False, 4); ink(cv, q, 16, v=0); ink(cv, q, 8, '#c98a14', v=0)
        for k in range(4):
            a = (lt*1.3+k/4) % 1; j = a*(len(q)-1); p = q[int(j)]; halo(cv, float(p[0]), float(p[1]), 40, '#ffe27a', 1)
        on = lt > .5+.3*i; disk(cv, x, 470, 92, ST_ if not on else dict(d='#3a2c00', s='#8a6a00', b='#e0b020', l='#ffd95a', h='#fff8d0'), .2)
        if on: halo(cv, x, 470, 180, '#ffe27a', .45)
        text(cv, lab, x, 340, 46, '#ffffff', 900, out='#10131c', ow=12)
    cv.restore()
def s12(cv, t, lt, d):          # qulf: tok yo'li uzilgan
    board(cv, t); u = smooth(lt/d); cv.save(); cam(cv, 540, 800, 1.12-.12*u)
    for x0, x1 in ((80, 430), (650, 1000)): ink(cv, [(x0, 800), (x1, 800)], 30); ink(cv, [(x0, 800), (x1, 800)], 18, '#c98a14')
    for x in (430, 650): disk(cv, x, 800, 34, ST_, .2)
    p_batt(cv, 150, 800, 1.3, t); p_hex(cv, 930, 800, 1.0, t)
    for k in range(3):
        a = (lt*1.1+k/3) % 1; halo(cv, 190+230*a, 800, 46, '#ffe27a', 1)
    drop = eout((lt-.15)/.35); p_safe(cv, 540, 800-330*(1-drop), 2.4, t)
    if lt > .5:
        z = back(cl((lt-.5)/.3), 2); cv.save(); cv.translate(540, 1110); cv.scale(z, z); cv.drawCircle(0, -52, 46, pt('#ffd23f', 1, 22)); box(cv, -78, -40, 78, 80, dict(d='#3a2c00', s='#8a6a00', b='#e0b020', l='#ffd95a', h='#fff8d0'), .2, 16); disk(cv, 0, 12, 18, BLK); cv.restore()
    cv.restore(); title(cv, '«ҚУЛФ»', 360, (lt-.3)/.3, 90)
def s13(cv, t, lt, d):
    cut_bg(cv, t); u = smooth(lt/.8); v = smooth(lt/d)
    cv.save(); cam(cv, 540+(X(32)-540)*u, 800, 1+.85*u+.12*v, 8*v, 540, 800); cutaway(cv, t, gl='hex', k=cl((lt-.3)/.3)); cv.restore()
    name_tag(cv, 'моддаи тарканда', 540, 380, 560, 560, (lt-.6)/.3, 58)
def s14(cv, t, lt, d):          # fishor markazga
    board(cv, t); u = lt/d; sq = smooth((lt-d*.35)/(d*.45))
    jx, jy = jit(t, 14*math.exp(-(lt-d*.8)/.2) if lt > d*.8 else 0)
    cv.save(); cam(cv, 540+jx, 800+jy, 1.0+.15*smooth(u), -10*smooth(u), 540, 800)
    p_hex(cv, 540, 800, 2.5, t, sq)
    for i in range(10):
        a = i*.6283+.3; q = smooth(cl((lt-.1-.04*i)/.4)); r = 1.0-sq*.2
        arrow(cv, 540+430*r*math.cos(a), 800+430*r*math.sin(a), math.degrees(a)+180, 130*q, 34, '#ffe27a') if q > .05 else None
    halo(cv, 540, 800, 260*sq, '#fff1c0', sq); p_core(cv, 540, 800, 2.3-.9*sq, t); cv.restore()
    title(cv, 'ФИШОР', 340, lt/.3, 92, '#ffb347')
def s16(cv, t, lt, d):          # uran yoki plutoniy
    board(cv, t); u = smooth(lt/.6)
    for i, (x, nm, c) in enumerate(((300, 'УРАН', '#8dff70'), (780, 'ПЛУТОНИЙ', '#7fd0ff'))):
        a = lt-i*.55
        if a < 0: continue
        z = back(cl(a/.35), 1.8); halo(cv, x, 790, 330*z, c, .4); p_core(cv, x, 790+14*math.sin(t*3+i), 4.6*z, t); name_tag(cv, nm, x, 1110, x, 990, (a-.2)/.25, 64)
    text(cv, 'ё', 540, 815, 110, '#ffffff', 900, a=cl((lt-.6)/.2), out='#10131c', ow=20)
def s17(cv, t, lt, d):          # zichlashadi: atomlar yaqinlashadi
    micro(cv, t, ('#04160e', '#0a3624', '#06150f'), '#8dff70'); sq = ein(cl((lt-.35)/.6)); k = 1-.48*sq
    cv.save(); jx, jy = jit(t, 18*math.exp(-(lt-.95)/.25) if lt > .95 else 0); cam(cv, 540+jx, 800+jy, 1.05+.15*smooth(lt/d))
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = 540+i*230*k+(j % 2)*115*k, 800+j*200*k
            nucleus(cv, x, y, SMALL[::2], 24*(1-.12*sq), t, .1+.4*sq)
    if lt < .8:
        for a in range(6): an = a*1.047; arrow(cv, 540+620*math.cos(an), 800+620*math.sin(an), math.degrees(an)+180, 140, 36, '#ffe27a')
    cv.restore(); title(cv, 'ЗИЧ', 340, (lt-.6)/.3, 110)
def s18(cv, t, lt, d):          # neytron uriladi, ikki pora
    micro(cv, t); hit = .85; a = lt-hit
    jx, jy = jit(t, 24*math.exp(-a/.25) if a > 0 else 0)
    cv.save(); cam(cv, 540+jx, 800+jy, 1.15-.3*eout(a/.6) if a > 0 else 1.0+.15*smooth(lt/hit), -8+12*smooth(lt/d))
    halo(cv, 540, 800, 420, '#ffb347', .6)
    split_draw(cv, t, eout((a-.3)/.8) if a > .3 else 0, 1.5*cl(a/.3))
    if a < 0:
        k = ein(cl(lt/hit)); x, y = 1080-540*k, 180+620*k; neutron(cv, x, y, 50, (150*k, -170*k))
        name_tag(cv, 'НЕЙТРОН', 620, 420, x-30, y+30, (lt-.1)/.2)
    else: cv.drawCircle(540, 800, 120+900*eout(a/.7), pt('#fff1c0', cl(1-a/.7), 40*cl(1-a/.7)+2, 6))
    cv.restore()
    if 0 < a-.3 < .18: cv.drawColor(col('#fffbe8', 1-(a-.3)/.18))
def s19(cv, t, lt, d):
    micro(cv, t); e = eout(lt/1.3)*.55+lt*.22
    cv.save(); cam(cv, 540, 800, 1.2-.3*smooth(lt/d), 10*smooth(lt/d))
    for s_ in (-1, 1): nucleus(cv, 540+s_*(230+90*e), 800+s_*(-40)+s_*220*e, cluster(34, 140, 21), 36, t, .2)
    for i, (dx, dy) in enumerate(((-1, -.55), (.35, -1), (1, .25))):
        if lt < .12*i: continue
        x, y = 540+dx*620*e, 800+dy*620*e; neutron(cv, x, y, 46, (dx*190, dy*190))
        cv.drawCircle(x, y-92, 40, pt('#ffd23f')); cv.drawCircle(x, y-92, 40, pt('#10131c', 1, 6)); text(cv, str(i+1), x, y-74, 52, '#10131c', 900)
    cv.restore(); title(cv, '2–3 НАВ', 340, (lt-.5)/.3, 86, '#9fd8ff')
def s20(cv, t, lt, d):          # як, ду, чор, ҳашт
    board(cv, t)
    at = [wt(20, i)-ST[20] for i in range(4)]; grow = sum(cl((lt-at[i]+.2)/.25) for i in range(1, 4))
    cv.save(); cam(cv, 540, 430+260*smooth(grow/3), 1.55-.5*smooth(grow/3), 0, 540, 800)
    tree(cv, t, 3, grow, 540, 420, 200, 940); cv.restore()
    n = sum(lt >= a-.05 for a in at)
    if n: title(cv, str(2**(n-1)), 1170, (lt-at[n-1]+.05)/.2, 160)
def s21(cv, t, lt, d):
    board(cv, t); u = smooth(lt/d)
    cv.save(); cam(cv, 540, 800, 1.25-.35*u, 14*u-4); tree(cv, t, 7, 3+4*eout(lt/(d*.8)), 540, 480, 100, 1300); cv.restore()
    halo(cv, 540, 800, 900, '#ffb347', .22*u); title(cv, '«ЦЕПНАЯ РЕАКЦИЯ»', 340, lt/.3, 72)
def s22(cv, t, lt, d):          # soniyaning milliondan bir ulushlari
    board(cv, t); cv.save(); cam(cv, 540, 800, .9+.14*eout(lt/.6), 0)
    box(cv, 505, 380, 575, 450, ST_, .2, 10); disk(cv, 540, 800, 360, ST_, .1); cv.drawCircle(540, 800, 310, pt('#f4f7fa')); cv.drawCircle(540, 800, 310, pt('#10131c', 1, 8))
    for i in range(60): a = i*math.pi/30; ink(cv, [(540+300*math.cos(a), 800+300*math.sin(a)), (540+(270 if i % 5 == 0 else 285)*math.cos(a), 800+(270 if i % 5 == 0 else 285)*math.sin(a))], 7 if i % 5 == 0 else 3)
    arrow(cv, 540, 800, -90+min(8, lt*40), 270, 20, '#e8321c', ow=4); disk(cv, 540, 800, 26, BLK)
    text(cv, '0,000001 с', 540, 960, 66, '#10131c', 900); cv.restore(); title(cv, 'МИЛЛИОНЯКҲО', 320, (lt-.2)/.3, 74)
def s23(cv, t, lt, d):          # 1 grammdan kam
    grad(cv, 0, 1920, ['#141b28', '#2a3446', '#0c1018']); halo(cv, 540, 600, 700, '#fff0c8', .25)
    drop = wt(23, 4)-ST[23]; a = lt-drop; tilt = -7*eout(a/.5)*(1+.5*math.exp(-a/.5)*math.cos(a*11)) if a > 0 else 0
    cv.save(); cam(cv, 540, 860, 1.25-.25*eout(lt/1.4), 0, 540, 860)
    plate(cv, [(490, 1180), (590, 1180), (565, 720), (515, 720)], ST_, .2, ol=5); box(cv, 390, 1170, 690, 1230, ST_, .1, 14)
    cv.save(); cv.translate(540, 720); cv.rotate(tilt); box(cv, -390, -18, 390, 18, CR, .2, 8)
    for s_ in (-1, 1):
        cv.save(); cv.translate(s_*360, 0); cv.rotate(-tilt)
        for q in (-105, 105): ink(cv, [(0, 0), (q, 250)], 5, '#cfd8e2')
        cv.drawOval(skia.Rect.MakeLTRB(-130, 232, 130, 282), pt('#aab6c4')); cv.drawOval(skia.Rect.MakeLTRB(-130, 232, 130, 282), pt('#10131c', 1, 5))
        if s_ == -1:
            P = [(-30, 222), (48, 222), (62, 236), (48, 250), (-52, 250), (-68, 232), (-50, 212), (34, 212), (46, 228), (30, 238), (-36, 238)]
            ink(cv, cat(P, False, 8), 14, v=0); ink(cv, cat(P, False, 8), 8, '#dfe7ee', v=0)
        elif a > 0: halo(cv, 0, 240, 90, '#ffd27a', .9); ball(cv, 0, 240, 14, P_R)
        cv.restore()
    cv.restore(); disk(cv, 540, 720, 34, BLK, .2)
    if a <= .1:
        py = 620+330*eout(cl(lt/max(.3, drop))); ball(cv, 900, py, 14, P_R); halo(cv, 900, py, 60, '#ffd27a', .9); tweezers(cv, 904, py-4, -55, .95, 16)
    elif a < .7: o = eout(a/.5); tweezers(cv, 904+220*o, 946-380*o, -55, .95, 16+26*o)
    cv.restore()
    text(cv, 'ҲИРОСИМА, 1945', 540, 350, 62, '#ffffff', 900, out='#10131c', ow=14); title(cv, '< 1 грамм', 470, (lt-drop)/.3, 104)
def s24(cv, t, lt, d):          # savol: foyda yoki zarar
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, 1080, 800)); boom_day(cv, t, 3.2+lt*.3, d); cv.restore()
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 800, 1080, 1920)); grad(cv, 800, 1300, ['#1d5aa8', '#8fd0f0', '#e8f7ff'], rect=(0, 800, 1080, 1300)); mount(cv, 1230, 80, '#3f6f4a', 1.3); grad(cv, 1230, 1920, ['#2c4a2c', '#101a10'], rect=(0, 1230, 1080, 1920))
    for x in (300, 700):        # AES gradirnyalari va bug'
        plate(cv, cat([(x-130, 1240), (x-70, 1090), (x-85, 960), (x+85, 960), (x+70, 1090), (x+130, 1240)], True, 3), CR, .2, ol=5)
        for i in range(6): a = (lt*.5+i/6) % 1; cv.drawCircle(x+40*a*math.sin(i), 950-170*a, 40+60*a, pt('#ffffff', .75*(1-a), 0, 8))
    cv.restore(); ink(cv, [(-10, 800), (1090, 800)], 22); ink(cv, [(-10, 800), (1090, 800)], 10, '#ffd23f')
    title(cv, 'ЗАРАР?', 330, lt/.3, 110, '#ff6a50'); title(cv, 'ФОИДА?', 880, (lt-.4)/.3, 110, '#8dff70'); title(cv, 'Дар шарҳ навис!', 1270, (lt-1.4)/.3, 54, '#ffffff')

def finale(cv, t, lt, d):       # boshqa sinov: okeanda, shom, suvda aksi, darhol kuchli ovoz
    a = lt; kx, ky = jit(t, 22*math.exp(-a/.8)+2)
    cv.save(); cam(cv, 540+kx, 860+ky, 1.24-.2*smooth(a/d), 0, 540, 860)
    grad(cv, -200, 1100, ['#0b1030', '#3a2058', '#b0405a', '#ff9a4a', '#ffe9a0'], [0, .3, .62, .86, 1], (-400, -400, 1480, 1100))
    halo(cv, 540, 900, 900, '#fff0c0', .9*math.exp(-a/1.5)+.2)
    mushroom(cv, .25+a*1.15, 'hot', 540, 1095, .92)
    grad(cv, 1095, 1920, ['#7a3050', '#2a1a48', '#070a1c'], rect=(-400, 1095, 1480, 2400))
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-400, 1095, 1480, 2400)); cv.translate(0, 1095*1.55); cv.scale(1, -.55)
    mushroom(cv, .25+a*1.15, 'hot', 540+8*math.sin(t*7), 1095, .92); cv.restore()
    cv.drawRect(skia.Rect.MakeLTRB(-400, 1095, 1480, 2400), pt('#140c30', .38))
    for i in range(120):
        y = 1110+rnd(i, 1)**1.6*700; x = (rnd(i, 2)*1300-100+t*40*(1+rnd(i, 3))) % 1300-100; w = 20+90*rnd(i, 4)*(y-1090)/600
        cv.drawLine(x, y, x+w, y, pt('#ffd9a0' if abs(x-540) < 200 else '#8f9ce0', .55, 3+3*(y-1095)/700))
    for k in (0, .45):
        u = (a-k)/1.6
        if 0 < u < 1:
            r = 60+1000*eout(u); cv.drawOval(skia.Rect.MakeLTRB(540-r, 1100-r*.2, 540+r, 1100+r*.2), pt('#ffffff', 1-u, 30*(1-u)+5, 6))
    for i in range(150):     # suv sachrashi
        an = -math.pi*rnd(i, 7); v = 200+700*rnd(i, 8); q = a*(1.2) - .1*rnd(i, 9)
        if 0 < q < 1.6: cv.drawCircle(540+math.cos(an)*v*q, 1100+math.sin(an)*v*q*.6+420*q*q, 3+8*rnd(i, 10)*(1-q/1.6), pt('#eaf4ff', .8*(1-q/1.6)))
    cv.restore()
    fl = cl(1-a/.45)
    if fl > 0: cv.drawColor(col('#fff9e8', fl))

F.build([(0, s0), (1, s1), (2, s2), (4, s4), (5, s5), (6, s6), (7, s7), (8, s8), (9, s9), (10, s10), (11, s11), (12, s12), (13, s13), (14, s14), (15, s15), (16, s16), (17, s17), (18, s18), (19, s19), (20, s20), (21, s21), (22, s22), (23, s23), (24, s24)], hook, finale)

# ---------------- tovush
p, S, B, E = F.sfx, ST, F.HOOK, F.FIN
p('boomx', B+.02, 1.0, big=True, hit=True); p('tag', .25, .4)
p('whoosh', S[1], .4); p('tag', S[2]+.3, .45); p('whoosh', S[2], .35, .8); p('tag', S[4]+.6, .45); p('whoosh', S[4], .45, .8)
p('wind', S[5], .35, dur=S[6]-S[5], fin=.2, hit=False); p('tag', S[5]+1.0, .3, 1.3); p('whoosh', S[6], .35); p('tag', S[6]+.35, .45)
[p('spin', S[7]+.2+.45*i, .25, 1.8, hit=False) for i in range(int((S[8]-S[7])/.45))]
p('wrench', S[8]+.05, .7, hit=False); [p('shell', S[8]+.5+.3*i, .3, 1.2) for i in range(4)]; p('rip', S[8]+2.15, .85, hit=False); p('hammer', S[8]+2.3, .5); p('whoosh', S[8]+2.3, .5, .7)
for k in (9, 11):
    d = S[k+1]-S[k]; p('load', S[k]+d*.22, .45, 1.2, hit=False); p('load', S[k]+d*.40, .5, hit=False); p('rip', S[k]+d*.52-.1, .7, 1.2, hit=False); p('shell', S[k]+d*.53, .4); p('tag', S[k]+d*.58, .45)
[p('lamp', S[10]+.5+.3*i, .55, 1+.1*i) for i in range(3)]; p('hammer', S[12]+.45, .55, .8); p('tag', S[12]+.5, .4, .8)
p('whoosh', S[13], .45, .7); p('tag', S[13]+.65, .4); p('slow', S[14]+.1, .4, dur=S[15]-S[14], hit=False); p('hammer', S[14]+(S[15]-S[14])*.8, .9, .6)
d = S[16]-S[15]; p('tweez', S[15]+d*.22, .8, hit=False); p('tweez', S[15]+d*.40, .7, 1.2, hit=False); p('tag', S[15]+d*.55, .45)
p('tag', S[16]+.1, .45); p('tag', S[16]+.65, .45, 1.2); p('whoosh', S[17]+.35, .55, .7); p('hammer', S[17]+.95, .8, .7)
p('whoosh', S[18]+.2, .7, 1.4, hit=False); p('hammer', S[18]+.85, .6); p('split', S[18]+1.0, .9, hit=False)
for i in range(3): p('tag', S[19]+.12*i+.05, .45, 1+.15*i); p('whoosh', S[19]+.12*i, .3, 1.4)
for i in range(4): p('tag', wt(20, i), .65, .85+.14*i); p('hammer', wt(20, i), .25, 1.4+.1*i)
p('split', S[21]+.1, .6, 1.2, hit=False); [p('tag', S[21]+.3+.13*i, .2, 1.3+.07*i) for i in range(14)]
[p('tag', S[22]+i*.16, .25, 2.0) for i in range(int((S[23]-S[22])/.16))]
p('shell', wt(23, 4)+.1, .55, 1.5); p('tag', wt(23, 4), .45); p('plant', S[24], .35, dur=E-S[24], hit=False); p('tag', S[24]+.1, .4); p('tag', S[24]+.5, .4, 1.3)
p('boomx', E+.0, 1.0, big=True, hit=True); p('boom1', E+.02, .7, big=True); p('wind', E+.8, .3, dur=2.4, fin=.3, hit=False)
if __name__ == '__main__': F.main()
