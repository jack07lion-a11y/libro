"""«Киштии зериобӣ чӣ тавр кор мекунад?»"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from core import *
from frames2 import submarine, screw3, deep, bubble
F = Film(HERE, 23); ST, wt = F.ST, F.wt
def M0(y=60): return Mt(0, y, 0)
def P3(x, y, z=0, y0=60): q = R(x, y0+y, z); return float(q[0]), float(q[1])
def under(cv, t, th, eye, f, tgt, at=(540, 800), y=60, cut=False, prop=True, pitch=0.):
    deep(cv); view(th, eye, f, tgt, at); M = M0(y)@Mr('z', pitch); submarine(cv, M, prop=prop, cut=cut)
    for i in range(60): x = (rnd(i, 1)*1200-t*(60+80*rnd(i, 4))) % 1200-60; cv.drawCircle(x, 200+rnd(i, 2)*1500, 2+3*rnd(i, 3), pt('#bfeaff', .35))
    return M
def ringe(cv, cx, cy, rx, ry, k, y0=60): glow(cv, R(*[(cx+rx*math.cos(a), y0+cy+ry*math.sin(a), 50) for a in np.linspace(0, 6.283, 48)]), k=k)
def bubbles(cv, t, x0, y0, w, h, n=60, seed=1):
    for i in range(n):
        a = (t*(.35+rnd(i, seed))+rnd(i, seed+1)) % 1; bubble(cv, x0+rnd(i, seed+2)*w+14*math.sin(t*5+i), y0-a*h, 3+rnd(i, seed+3)**3*22)
def water(cv, t, wy, top=('#5a86b8', '#c9b7b0', '#ffd9a0'), sun=True):
    X = np.linspace(-20, 1100, 90); Y = wy+9*np.sin(X*.03+t*2.4)+6*np.sin(X*.083-t*3.1); P = sp(np.vstack([np.c_[X, Y], [(1100, 1920), (-20, 1920)]]))
    cv.drawPath(P, skia.Paint(Shader=lg((0, wy), (0, wy+620), [('#1d6f8f', .78), ('#0a3b5c', .97), '#03101f'], [0, .35, 1])))
    ink(cv, np.c_[X, Y], 7, '#e8fbff', .85)
    for i in range(90): x = (rnd(i, 1)*1100+t*40) % 1100; y = wy+10+rnd(i, 2)**2*330; cv.drawLine(x, y, x+20+70*rnd(i, 3), y, pt('#bfeaff', .18+.3*rnd(i, 4), 2+3*rnd(i, 5)))
def sky_(cv, t):
    grad(cv, -100, 1100, ['#5a86b8', '#c9b7b0', '#ffd9a0'], rect=(-200, -200, 1280, 1920)); halo(cv, 830, 560, 360, '#fff0b0', .9); clouds(cv, [(200, 380, 75), (860, 300, 60)], 31); mount(cv, 875, 150, '#5d7392', 2.2, '#eef4fb')
def spray(cv, x, y, a, n=80, w=300, v=700, seed=4):
    for i in range(n):
        an = -math.pi/2+(rnd(i, seed)-.5)*1.7; sp_ = v*(.3+rnd(i, seed+1)); px = x+(rnd(i, seed+2)-.5)*w+sp_*math.cos(an)*a; py = y+sp_*math.sin(an)*a+650*a*a
        if py < y+40: cv.drawCircle(px, py, (3+9*rnd(i, seed+3))*cl(1.4-a), pt('#eefaff', .9))
def s0(cv, t, lt, d):
    u = smooth(lt/d); sky_(cv, t); view(44+8*u, 165, 1.45+.2*u, (-10, 20, 0), (545, 835)); submarine(cv, M0(36+3*math.sin(t*2))); water(cv, t, 890)
    title(cv, '«ВАРШАВЯНКА»', 390, lt/.35, 88)
def hook(cv, t, lt, d):
    u = lt/d; kx, ky = jit(t, 8*(1-u)); cv.save(); cv.translate(kx, ky)
    deep(cv); view(46, 260, 1.45+.25*u, (-10, 100, 0), (545, 760+140*u)); submarine(cv, M0(120-80*ein(u))@Mr('z', -16*smooth(u*1.5))@Mr('x', 6))
    bubbles(cv, t*1.6, 140, 1150, 800, 900, 150, 3)
    for x in (200, 880): arrow(cv, x, 1000, 90, 170, 30, '#ffe27a')
    cv.restore()
def s1(cv, t, lt, d):
    u = smooth(lt/d); under(cv, t, 62-40*u, 200, 1.35+.3*u, (-10, 60, 0)); title(cv, 'ЛОИҲАИ 636', 390, (lt-.5)/.3, 96)
def s2(cv, t, lt, d):
    u = smooth(lt/d); under(cv, t, 20+10*u, 220, 2.2+.4*u, (120-60*u, 80, 0))
    ringe(cv, 40, 0, 300, 52, cl((lt-.2)/.3)); name_tag(cv, 'қабати резинӣ', 540, 430, *P3(60, 45, 40), (lt-.3)/.25)
def s3(cv, t, lt, d):          # tovush to'lqini plitkada so'nadi
    board(cv, t); u = smooth(lt/d); cv.save(); cam(cv, 540, 800, 1+.15*u, 0, 540, 800)
    for r_ in range(5):
        for i in range(8):
            x = 70+i*125+(r_ % 2)*60; y = 920+r_*64
            box(cv, x, y, x+112, y+54, dict(d='#05070a', s='#11161d', b='#222b35', l='#3a4654', h='#6a7886'), .2, 8)
    box(cv, 0, 1245, 1080, 1290, ST_, .2, 4)
    for k in range(6):
        a = (lt*.85+k/6) % 1; y = 470+420*a; w = 300*(.5+a)
        if a < .93: ink(cv, [(540-w+i*w/10, y+30*((i-10)/10)**2) for i in range(21)], 12*(1-a*.4), '#7fe0ff', .95, v=0)
        else: halo(cv, 540, 920, 420*(1-(a-.93)*8), '#7fe0ff', .5*(1-(a-.93)*14))
    cv.restore(); title(cv, 'САДО ГУМ МЕШАВАД', 390, (lt-.4)/.3, 66, '#7fe0ff')
def hullsec(cv, t, lt, press=0.):
    cx, cy = 540, 820
    for r, c in ((330, '#20262e'), (296, '#7d8d9e'), (268, '#20262e'), (250, '#d9d2b4')): cv.drawCircle(cx, cy, r, pt(c)); cv.drawCircle(cx, cy, r, pt('#0c0e0a', 1, 5))
    for i in range(16): a = i*6.283/16; ink(cv, [(cx+252*math.cos(a), cy+252*math.sin(a)), (cx+225*math.cos(a), cy+225*math.sin(a))], 14, '#54636e')
    ink(cv, [(cx-222, cy+90), (cx+222, cy+90)], 12, '#7a7258')
    for x in (-130, -20, 90): cv.drawCircle(cx+x, cy-20, 30, pt('#c98a5a')); box(cv, cx+x-34, cy+12, cx+x+34, cy+88, NV_, .2, 10)
    if press > 0:
        for i in range(12):
            a = i*6.283/12+.2; push = 24*math.sin(t*7+i)
            arrow(cv, cx+(520-push)*math.cos(a), cy+(520-push)*math.sin(a), math.degrees(a)+180, 170*press, 34, '#7fd0ff')
NV_ = dict(d='#071730', s='#12315a', b='#1f5594', l='#3f86cc', h='#bfe0ff')
def s4(cv, t, lt, d):
    board(cv, t); w = smooth((lt-.3)/.9); cv.save(); cam(cv, 540, 820, 1.25-.3*smooth(lt/d), 0, 540, 800); hullsec(cv, t, lt)
    if w < 1: cv.drawCircle(540, 820, 332, pt('#20262e', 1-w))
    glow(cv, [(540+282*math.cos(a), 820+282*math.sin(a)) for a in np.linspace(0, 6.283, 60)], k=cl((lt-.9)/.3)); cv.restore()
    title(cv, '«ПРОЧНЫЙ КОРПУС»', 370, (lt-.4)/.3, 68)
def s5(cv, t, lt, d):
    board(cv, t); jx, jy = jit(t, 4*cl((lt-.3)/.4)); cv.save(); cam(cv, 540+jx, 820+jy, .95+.1*smooth(lt/d), 0, 540, 800); hullsec(cv, t, lt, back(cl(lt/.4), 1.5)); cv.restore()
    title(cv, 'ФИШОРИ ОБ', 370, lt/.3, 88, '#7fd0ff'); text(cv, 'тоқат мекунад ✓', 540, 1250, 50, '#8dff70', 900, a=cl((lt-.9)/.3), out='#10131c', ow=12)
def waves(cv, x, y, a0, t, inward=False, c='#8dff70', n=5, R_=520):
    for k in range(n):
        a = (t*.7+k/n) % 1; r = R_*((1-a) if inward else a)+30
        ink(cv, [(x+r*math.cos(a0+q), y+r*math.sin(a0+q)) for q in np.linspace(-.6, .6, 18)], 9, c, (1-a if not inward else a)*.95, v=0)
def s6(cv, t, lt, d):
    u = smooth(lt/d); under(cv, t, 30-14*u, 170, 2.0+.7*u, (200+40*u, 60, 0), (600, 820))
    ringe(cv, 318, -8, 50, 34, cl((lt-.3)/.3)); name_tag(cv, '«ГИДРОАКУСТИКА»', 540, 430, *P3(318, -8, 40), (lt-.4)/.25, 54)
    if lt > 1.2: text(cv, 'гӯши киштӣ', 540, 540, 52, '#8dff70', 900, out='#10131c', ow=12)
def s7(cv, t, lt, d):          # ekranda begona shovqin
    grad(cv, 0, 1920, ['#04120d', '#0a2a1c', '#02080a']); cx, cy = 540, 800
    for r in (110, 220, 330, 440): cv.drawCircle(cx, cy, r, pt('#38c878', .5, 3))
    for a in range(0, 360, 45): cv.drawLine(cx, cy, cx+440*math.cos(math.radians(a)), cy+440*math.sin(math.radians(a)), pt('#38c878', .3, 2))
    sw = lt*3.2-2
    for k in range(20): a = sw-k*.05; cv.drawLine(cx, cy, cx+440*math.cos(a), cy+440*math.sin(a), pt('#8dff70', .8*(1-k/20), 7))
    hit = cl((lt-.55)/.25); px, py = 760, 610
    if hit: halo(cv, px, py, 60+25*math.sin(t*9), '#ffe27a', hit); waves(cv, px, py, math.atan2(cy-py, cx-px), t, False, '#ffe27a', 4, 300)
    cv.drawCircle(cx, cy, 20, pt('#eefaff'))
    title(cv, 'МЕШУНАВАД', 300, (lt-.8)/.3, 80, '#8dff70')
def s8(cv, t, lt, d):
    u = smooth(lt/d); sky_(cv, t); water(cv, t, 1010)
    view(24, 190, 2.2, (20, 120, 0), (540, 800)); rise = back(cl(lt/.8), 1.3); y = -40+55*rise
    submarine(cv, M0(y)); water(cv, t, 1030)
    q = R(*[(42+10*math.cos(a), y+138+38*math.sin(a), 0) for a in np.linspace(0, 6.283, 30)]); glow(cv, q, k=cl((lt-.4)/.3)); p = R(42, y+170, 0)
    name_tag(cv, '«ПЕРИСКОП»', 700, 420, float(p[0]), float(p[1]), (lt-.5)/.25)
def s9(cv, t, lt, d):          # nur: ko'zgu-nay
    board(cv, t); u = smooth(lt/d); cv.save(); cam(cv, 540, 820, 1+.1*u, 0, 540, 800)
    box(cv, 470, 430, 610, 1190, ST_, .2, 20); cv.drawRect(skia.Rect.MakeLTRB(498, 455, 582, 1165), pt('#0a1420'))
    box(cv, 560, 455, 640, 545, ST_, .3, 12); box(cv, 420, 1075, 520, 1165, ST_, .3, 12)
    for x, y in ((540, 500), (540, 1120)): ink(cv, [(x-42, y-42), (x+42, y+42)], 14, '#e8fbff')
    path = [(960, 500), (540, 500), (540, 1120), (330, 1120)]; L = [420, 620, 210]; s_ = sum(L)*cl((lt-.2)/1.0); q = [path[0]]
    for i in range(3):
        if s_ <= 0: break
        a = min(1, s_/L[i]); q.append((path[i][0]+(path[i+1][0]-path[i][0])*a, path[i][1]+(path[i+1][1]-path[i][1])*a)); s_ -= L[i]
    ink(cv, q, 16, '#ffd23f', v=0); halo(cv, *q[-1], 50, '#fff3b0', 1)
    X = np.linspace(0, 1080, 40); ink(cv, np.c_[X, 700+10*np.sin(X*.04+t*3)], 8, '#7fd0ff', v=0)
    cv.drawCircle(250, 1120, 60, pt('#c98a5a')); cv.drawCircle(285, 1108, 13, pt('#ffffff')); cv.drawCircle(290, 1108, 6, pt('#10131c'))
    cv.restore(); title(cv, 'АЗ ЗЕРИ ОБ БОЛО', 330, (lt-.5)/.3, 62, '#ffffff')
def s10(cv, t, lt, d):
    u = smooth(lt/d); under(cv, t, 16+20*u, 240, 1.55+.3*u, (0, 60, 0))
    for x in (-170, 190): ringe(cv, x, -22, 90, 34, cl((lt-.2)/.3))
    a = (lt-.35)/.25; name_tag(cv, '«БАЛЛАСТНЫЕ ЦИСТЕРНЫ»', 540, 430, *P3(190, -22, 45), a, 46)
    if a > 0: p, q = (540, 455), P3(-170, -22, 45); ink(cv, [p, q], 4, '#fff3c4', cl(a))
def tank(cv, t, fill, air=False):
    cx, cy = 540, 840
    for x0 in (150, 750):
        body = skia.Rect.MakeLTRB(x0, 560, x0+180, 1120); cv.drawRoundRect(body, 80, 80, pt('#0d1a28'))
        cv.save(); cv.clipPath(skia.Path().addRoundRect(body, 80, 80), True); wy = 1120-560*fill
        cv.drawRect(skia.Rect.MakeLTRB(x0, wy, x0+180, 1120), pt('#1d8fbf'))
        ink(cv, [(x, wy+8*math.sin(x*.07+t*6)) for x in range(x0, x0+181, 15)], 8, '#e8fbff', v=0)
        if air:
            for i in range(18): a = (t*1.8+rnd(i, 2)) % 1; bubble(cv, x0+25+rnd(i, 3)*130, 590+a*(wy-590), 8+rnd(i, 4)*18)
        cv.restore(); cv.drawRoundRect(body, 80, 80, pt('#aab6c4', 1, 14)); cv.drawRoundRect(body, 80, 80, pt('#0c0e0a', 1, 4))
    cv.drawCircle(cx, cy, 190, pt('#d9d2b4')); cv.drawCircle(cx, cy, 190, pt('#54636e', 1, 34)); cv.drawCircle(cx, cy, 208, pt('#0c0e0a', 1, 5))
def s11(cv, t, lt, d):
    f = smooth((lt-.2)/(d*.7)); grad(cv, 0, 1920, ['#2f93c4', '#0b4a70', '#03101f']); cv.save(); cv.translate(0, -90+240*f); tank(cv, t, f)
    for x in (240, 840): arrow(cv, x, 1270, -90, 130, 30, '#7fd0ff') if f < .97 else None
    cv.restore(); title(cv, 'ОБ ДАРОМАД', 350, lt/.3, 70, '#7fd0ff'); text(cv, '↓ поён', 540, 450, 60, '#ffe27a', 900, a=cl((lt-d*.45)/.3), out='#10131c', ow=12)
def s12(cv, t, lt, d):
    f = 1-smooth((lt-.4)/(d*.65)); grad(cv, 0, 1920, ['#2f93c4', '#0b4a70', '#03101f']); cv.save(); cv.translate(0, -90+240*f); tank(cv, t, f, lt > .3)
    for x in (240, 840): arrow(cv, x, 470, 90, 130*back(cl((lt-.1)/.3), 2), 30, '#ffffff') if lt > .2 else None
    for x in (240, 840): arrow(cv, x, 1190, 90, 120, 30, '#7fd0ff') if .05 < f < .95 else None
    cv.restore(); title(cv, 'ҲАВО ОБРО МЕРОНАД', 350, lt/.3, 62, '#ffffff'); text(cv, '↑ боло', 540, 450, 60, '#8dff70', 900, a=cl((lt-d*.55)/.3), out='#10131c', ow=12)
def inside(cv, t, lt, d, x, name, rx=34, z=(1.9, 2.5), col_at=(540, 430), tx=None, yy=-4, ry=30, size=58):
    u = smooth(lt/d); under(cv, t, 6+5*u, 200, z[0]+(z[1]-z[0])*u, (x+30*(1-u), 60, 0), (540, 800), cut=True, prop=True)
    ringe(cv, x, yy, rx, ry, cl((lt-.2)/.3)); p = R((M0(60)@np.r_[x if tx is None else tx, yy, 54, 1])[:3]); name_tag(cv, name, *col_at, float(p[0]), float(p[1]), (lt-.3)/.25, size)
def s13(cv, t, lt, d):
    inside(cv, t, lt, d, -168, '«ДИЗЕЛЬ»', 36)
def s14(cv, t, lt, d):          # snorkel: havo kiradi, dizel ishlaydi
    grad(cv, 0, 800, ['#5a86b8', '#ffd9a0']); water(cv, t, 620); cv.save(); cam(cv, 540, 820, 1+.08*smooth(lt/d), 0, 540, 800)
    ink(cv, [(330, 450), (330, 940)], 46, '#54636e'); ink(cv, [(330, 450), (330, 940)], 18, '#0d1a28')
    for i in range(7): a = (t*1.4+i/7) % 1; arrow(cv, 330, 470+430*a, 90, 60, 14, '#e8fbff')
    box(cv, 240, 930, 640, 1180, dict(d='#3a2206', s='#8a5a10', b='#d8921e', l='#f2b84a', h='#ffe2a0'), .2, 24)
    for i in range(4):
        x = 290+i*90; y = 990+42*math.sin(t*14+i*1.57); box(cv, x, y, x+54, y+50, ST_, .2, 6); ink(cv, [(x+27, y+50), (x+27, 1140)], 12, '#10131c')
        halo(cv, x+27, 965, 46*max(0, math.cos(t*14+i*1.57)), '#ff8a3a', .9)
    ink(cv, [(640, 1055), (760, 1055)], 22, '#aab6c4'); box(cv, 760, 970, 920, 1140, NV_, .2, 70)
    for i in range(8): a = i*.785+t*16; ink(cv, [(840, 1055), (840+62*math.cos(a), 1055+62*math.sin(a))], 8, '#ffd23f')
    for i in range(3): halo(cv, 840+90*math.sin(t*9+i*2), 940-((t*220+i*90) % 190), 26, '#ffe27a', .9)
    cv.restore(); title(cv, 'БАРҚ МЕСОЗАД', 320, (lt-.9)/.3, 72)
def s15(cv, t, lt, d):
    u = smooth(lt/d); inside(cv, t, lt, d, -6, '«АККУМУЛЯТОР»', 60, (2.3, 2.9), (540, 430), None, -20, 24, 54)
    rr(cv, 340, 520, 740, 610, 24, pt('#0d1a28', .9)); cv.drawRoundRect(skia.Rect.MakeLTRB(340, 520, 740, 610), 24, 24, pt('#aab6c4', 1, 6)); c_ = cl((lt-.3)/(d-.6))
    rr(cv, 352, 532, 352+376*c_, 598, 16, pt('#8dff70'))
def s16(cv, t, lt, d):
    inside(cv, t, lt, d, -92, 'муҳаррики электрикӣ', 34, (2.6, 2.0), (540, 430), None, -4, 30, 52)
def s17(cv, t, lt, d):          # shovqin solishtirish
    board(cv, t)
    for i, (y, lab, c, A) in enumerate(((620, 'дизель', '#ff8a3a', 110), (980, 'электр', '#8dff70', 14))):
        a = cl((lt-.1-.5*i)/.3)
        if a <= 0: continue
        X = np.arange(120, 961, 12); ink(cv, np.c_[X, y+A*np.sin(X*.09+t*11)*np.sin(X*.023+t*3)], 12, c, a, v=0)
        text(cv, lab, 540, y-150, 60, c, 900, a=a, out='#10131c', ow=12)
    title(cv, 'ҚАРИБ БЕСАДО', 360, (lt-.8)/.3, 80, '#8dff70')
def s18(cv, t, lt, d):
    u = smooth(lt/.9); under(cv, t, 30+52*u, 220-90*u, 1.7+1.5*u, (-384*u, 60, 0), (540, 800))
    ringe(cv, -384, 0, 14, 70, cl((lt-.6)/.3)); name_tag(cv, '«ВИНТ»', 540, 430, *P3(-384, 40, 20), (lt-.7)/.25)
def s19(cv, t, lt, d):
    u = smooth(lt/d); jx, jy = jit(t, 3); deep(cv); cv.save(); cv.translate(jx, jy)
    view(14, 210, 1.6+.3*u, (-160+160*u, 60, 0), (540, 800)); submarine(cv, Mt(-150+260*ein(lt/d), 60, 0))
    p = R(-150+260*ein(lt/d)-400, 60, 0); bubbles(cv, t*2, float(p[0])-260, float(p[1])+90, 300, 190, 70, 5)
    arrow(cv, 640, 540, 0, 260*back(cl((lt-.2)/.3), 2), 44, '#8dff70') if lt > .25 else None; cv.restore()
    title(cv, 'ПЕШ!', 380, (lt-.3)/.3, 110, '#8dff70')
def s20(cv, t, lt, d):
    u = smooth(lt/.8); under(cv, t, 30+25*u, 200, 1.6+.9*u, (-200*u, 60, 0))
    for c_ in ((-325, 62), (-325, -62), (170, 2)): q = R(c_[0], 60+c_[1], 60); halo(cv, float(q[0]), float(q[1]), 90, '#ffe27a', cl((lt-.3-.0)/.3)*(.7+.3*math.sin(t*8)))
    name_tag(cv, '«РУЛИ»-ҳо', 540, 430, *P3(-325, 70, 40), (lt-.3)/.25)
def s21(cv, t, lt, d):
    a = 16*math.sin(lt*2.6); under(cv, t, 8, 220, 1.45, (0, 60, 0), (540, 800), y=60+45*math.sin(lt*2.6-1.1), pitch=a)
    arrow(cv, 900, 600 if a > 0 else 1050, -90 if a > 0 else 90, 190, 40, '#ffe27a'); title(cv, 'САМТ ВА ЧУҚУРӢ', 370, lt/.3, 72)
def s22(cv, t, lt, d):          # illyuminatorsiz bo'lma, soat/kunlar
    grad(cv, 0, 1920, ['#1a0f10', '#3a1c18', '#0c0708']); halo(cv, 540, 420, 620, '#ff5a3a', .35)
    for y in (560, 800, 1040):
        box(cv, 90, y, 990, y+150, ST_, .2, 30); box(cv, 120, y+30, 850, y+120, NV_, .3, 26); cv.drawCircle(900, y+74, 46, pt('#c98a5a')); box(cv, 840, y+100, 960, y+132, dict(d='#8a9bb0', s='#c6d6e8', b='#eef6ff', l='#ffffff', h='#ffffff'), .3, 16)
    day = 1+int(29*cl(lt/(d*.8))); title(cv, f'РӮЗИ {day}', 370, 1, 96, '#ffffff')
    text(cv, 'Дар шарҳ навис!', 540, 1270, 54, '#ffd23f', 900, a=cl((lt-1.0)/.3), out='#10131c', ow=12)
def finale(cv, t, lt, d):       # boshqa sinov: muzni yorib chiqadi
    a = lt; brk = .9; up = cl(a/brk); over = max(0, a-brk); jx, jy = jit(t, 2+34*math.exp(-over/.3) if a > brk else 2+8*up)
    cv.save(); cv.translate(jx, jy)
    grad(cv, -100, 1000, ['#040a1c', '#123060', '#3f7fb0'], rect=(-200, -200, 1280, 1200))
    for i in range(3): ink(cv, [(x, 330+i*70+60*math.sin(x*.006+t*.8+i)) for x in range(-40, 1121, 40)], 46-i*10, ('#4dffb0', '#7fe0ff', '#b98cff')[i], .28, v=0)
    for i in range(90): cv.drawCircle(rnd(i, 1)*1080, rnd(i, 2)*700, 1+2*rnd(i, 3), pt('#ffffff', .4+.5*rnd(i, 4)))
    mount(cv, 935, 80, '#9fc0dc', 1.7, '#ffffff')
    grad(cv, 930, 1920, ['#e8f4ff', '#a8c8e0', '#5a80a0'], rect=(-100, 930, 1180, 2000))
    hole = cl(over/.15)
    if hole: P = cat([(120, 1060), (330, 990), (620, 1010), (930, 1000), (1000, 1080), (760, 1150), (420, 1130), (200, 1140)], True, 3); cv.drawPath(sp(P), pt('#06243c')); ink(cv, P, 8, '#ffffff')
    y = -130+150*eout(cl((a-brk+.15)/.8)) if a > brk-.15 else -200
    if a > brk-.15:
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(-200, -200, 1280, 1085)); view(34, 170, 1.55, (0, 20, 0), (560, 1050)); submarine(cv, Mt(0, y+40, 0)@Mr('z', 7*(1-cl(over/1.2))), prop=False); cv.restore()
        ink(cv, [(x, 1085+10*math.sin(x*.05)) for x in range(170, 941, 30)], 14, '#eef8ff')
    else:
        for i in range(9):
            an = -math.pi+i*.39; L = 420*up**2; q = [(560+L*s*math.cos(an)+30*rnd(i, int(s*5)+2), 1060+L*s*.3*math.sin(an*2)) for s in (0, .3, .65, 1)]; ink(cv, q, 8, '#2a5a80')
    if a > brk:
        for i in range(44):
            an = -math.pi*(.05+.9*rnd(i, 1)); v = 500+800*rnd(i, 2); x = 560+(rnd(i, 3)-.5)*560+v*math.cos(an)*over; yy_ = 1060+v*math.sin(an)*over+850*over*over
            if yy_ < 1500: s = 14+44*rnd(i, 4); cv.save(); cv.translate(x, yy_); cv.rotate(over*500*(rnd(i, 5)-.5)); plate(cv, [(-s, -s*.5), (s*.6, -s*.8), (s, s*.4), (-s*.4, s*.7)], dict(d='#3a6a90', s='#8ab8d8', b='#d8ecfa', l='#f4fbff', h='#ffffff'), .3, ol=4, rough=0, wear=0); cv.restore()
        spray(cv, 560, 1070, over, 140, 700, 1100); spray(cv, 560, 1070, max(0, over-.25), 80, 500, 800, 9)
    for i in range(110): x = (rnd(i, 1)*1300+t*90) % 1300-100; yy_ = (rnd(i, 2)*1500+t*260) % 1500; cv.drawCircle(x, yy_, 2+4*rnd(i, 3), pt('#ffffff', .7))
    cv.restore()

F.build([(0, s0), (1, s1), (2, s2), (3, s3), (4, s4), (5, s5), (6, s6), (7, s7), (8, s8), (9, s9), (10, s10), (11, s11), (12, s12), (13, s13), (14, s14), (15, s15), (16, s16), (17, s17), (18, s18), (19, s19), (20, s20), (21, s21), (22, s22)], hook, finale)
p, S, B, E = F.sfx, ST, F.HOOK, F.FIN
p('dive', B, 1.0, big=True, hit=True); p('tag', .25, .4)
for i in (1, 4, 10, 13, 18, 20): p('whoosh', S[i], .4, .8); p('tag', S[i]+.35, .45)
p('tag', S[2]+.35, .4); [p('lamp', S[3]+.3+.55*i, .25, 1.6) for i in range(3)]; p('load', S[4]+.5, .4, .9); p('slow', S[5], .5, dur=S[6]-S[5], hit=False)
p('tag', S[6]+.45, .45); p('lamp', S[7]+.6, .7, 1.4); p('lamp', S[7]+1.4, .5, 1.4); p('surface', S[8], .4, hit=False); p('load', S[9]+.2, .35, 1.2)
p('dive', S[11], .55, 1.1, dur=S[12]-S[11], hit=False); p('wind', S[12]+.3, .7, 1.8, dur=S[13]-S[12]-.3, fin=.1, hit=False); p('surface', S[12]+1.2, .4)
p('spin', S[14], .55, .7, dur=S[15]-S[14], hit=False); p('tag', S[15]+.3, .45, 1.4); p('spin', S[16], .2, .55, hit=False); p('tag', S[17]+.1, .2); p('tag', S[17]+.6, .2)
p('spin', S[18], .4, .6, dur=S[20]-S[18], hit=False); p('wind', S[19], .5, .7, dur=S[20]-S[19], fin=.2, hit=False); p('whoosh', S[21]+.2, .5, .6); p('whoosh', S[21]+1.4, .5, .6)
p('tag', S[22]+1.0, .4, 1.3); p('rip', E+.1, .7, .7, hit=False); p('boom1', E+.9, 1.0, .9, big=True, hit=True); p('surface', E+.95, 1.0, big=True); p('rip', E+.9, .9, .8, big=True)
if __name__ == '__main__': F.main()
