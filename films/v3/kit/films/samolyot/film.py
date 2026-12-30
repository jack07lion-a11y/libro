"""«Самолёт чӣ тавр мепарад?»"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from core import *
from frames2 import airliner, airfield, rway, cradle
F = Film(HERE, 24); ST, wt = F.ST, F.wt
MT = Mt(0, 118, 0)
def P3(x, y, z=0): q = R(x, 118+y, z); return float(q[0]), float(q[1])
def ext(cv, th, eye, f, tgt, at=(540, 800), M=None, gear=True):
    airfield(cv); view(th, eye, f, tgt, at); rway(cv); ground_shadow(cv, 0, 0, 330, 200, .4); airliner(cv, MT, gear=gear)
def ring(cv, pts3, k): glow(cv, [P3(*p) for p in pts3], k=k)
def s0(cv, t, lt, d):
    u = smooth(lt/d); ext(cv, 66-18*u, 210, 1.4+.2*u, (0, 95, 0), (550, 850)); title(cv, 'САМОЛЁТ', 390, lt/.35, 110)
def hook(cv, t, lt, d):          # havoga ko'tariladi
    u = lt/d; kx, ky = jit(t, 7)
    cv.save(); cv.translate(kx, ky); airfield(cv); view(50+22*u, 50, 1.2+.25*u, (-60+240*u, 130+90*u, 0), (560, 800)); rway(cv)
    M = Mt(-420+640*u, 118+240*ein(u), 0)@Mr('z', 4+15*smooth(u*1.6)); ground_shadow(cv, -420+640*u, 0, 300*(1-.5*u), 160*(1-.5*u), .4*(1-u))
    airliner(cv, M, gear=u < .8)
    for i in range(30):
        x = 30+rnd(i, 1)*900; y = 900+rnd(i, 2)*520; x = (x-t*1900) % 1200-60; cv.drawLine(x, y, x+150, y-20, pt('#ffffff', .4, 2+3*rnd(i, 3)))
    cv.restore()
def s1(cv, t, lt, d):
    u = smooth(lt/d); ext(cv, 30-18*u, 200, 1.6+.25*u, (20, 118, 0))
    ring(cv, [(x, y, 52) for x, y in ((-300, 26), (-150, 56), (250, 56), (330, 0), (250, -52), (-200, -40))], cl((lt-.2)/.3))
    name_tag(cv, '«ФЮЗЕЛЯЖ»', 650, 420, *P3(150, 40, 52), (lt-.3)/.25)
# fyuzelyaj kesimi (2D)
def tube(cv, t, lt, show):
    grad(cv, -200, 2100, ['#1d5aa8', '#8fd0f0', '#eaf7ff'], rect=(-700, -700, 1780, 2600)); clouds(cv, [((200-t*60) % 1500-200, 420, 80), ((900-t*40) % 1500-200, 1180, 100)], 5)
    body = cat([(-500, 640), (500, 600), (900, 640), (1040, 800), (900, 960), (500, 1000), (-500, 960)], True, 8); plate(cv, body, WH_, .25, ol=7, rough=.15, wear=0)
    inner = cat([(-500, 690), (500, 655), (870, 690), (980, 800), (870, 910), (500, 945), (-500, 910)], True, 8); cv.drawPath(sp(inner), pt('#2c3f55')); ink(cv, inner, 5, close=True)
    ink(cv, [(-500, 850), (930, 850)], 14, '#aab6c4')
    for i in range(12):
        x = -20+i*74
        if show < 1 and lt < .1*i: continue
        box(cv, x-4, 758, x+10, 845, dict(d='#04101f', s='#0d2a4d', b='#1f5594', l='#3f86cc', h='#bfe0ff'), .2, 6); box(cv, x, 815, x+44, 832, NV_, .2, 4)
        cv.drawCircle(x+28, 748+2*math.sin(t*3+i), 17, pt(('#e2a277', '#b97a52', '#f0bd95')[i % 3])); ink(cv, [(x+26, 768), (x+24, 815)], 24, ('#c4241c', '#2b9a5c', '#c98a14')[i % 3])
    for i in range(9): x = 10+i*96; box(cv, x, 862, x+74, 925, dict(d='#2a1a08', s='#5a3a12', b='#95662a', l='#c08c44', h='#f0d8a0'), .2*(i % 2), 8)
    for i in range(14): cv.drawOval(skia.Rect.MakeXYWH(-30+i*66, 705, 22, 30), pt('#bfe6ff', .9))
WH_ = dict(d='#27323f', s='#7d8d9e', b='#c6d2dd', l='#e9eff5', h='#ffffff'); NV_ = dict(d='#071730', s='#12315a', b='#1f5594', l='#3f86cc', h='#bfe0ff')
def s2(cv, t, lt, d):
    u = smooth(lt/d); cv.save(); cam(cv, 300+440*u, 800, 1.55-.25*u, 0, 540, 790); tube(cv, t, lt, 0); cv.restore()
    title(cv, 'ОДАМОН ВА БОР', 400, lt/.3, 72, '#ffffff')
def window(cv, x, y, w, h, rad): 
    r = skia.Rect.MakeXYWH(x-w/2, y-h/2, w, h); cv.drawRoundRect(r, rad, rad, pt('#8fd4f4')); cv.drawRoundRect(r, rad, rad, pt('#10131c', 1, 10))
    cv.save(); cv.clipRect(r); cv.drawPath(sp([(x-w/2, y), (x, y-h/2), (x+w*.2, y-h/2), (x-w/2, y+h*.25)]), pt('#ffffff', .6)); cv.restore()
def s3(cv, t, lt, d):           # kvadrat oyna yoriladi, oval - yo'q
    board(cv, t)
    a = lt; crack = cl((a-d*.45)/.35)
    for i, (x, rad) in enumerate(((300, 4), (780, 90))):
        if i == 1 and a < d*.15: continue
        jx = jit(t, 5*crack*(1-cl((a-d*.45-.35)/.5)))[0] if i == 0 else 0
        rr(cv, x-200+jx, 520, x+200+jx, 1080, 30, pt('#c6d2dd')); rr(cv, x-200+jx, 520, x+200+jx, 1080, 30, pt('#10131c', 1, 7))
        window(cv, x+jx, 800, 220, 330, rad)
        for k in range(4):       # kuchlanish
            sx, sy = (-1, 1)[k % 2], (-1, 1)[k//2]
            if i == 0:
                halo(cv, x+sx*108+jx, 800+sy*163, 40+80*cl(a/(d*.45)), '#ff3a20', .9)
                if crack > 0:
                    q = [(x+sx*110, 800+sy*165), (x+sx*135, 800+sy*180), (x+sx*132, 800+sy*212), (x+sx*168, 800+sy*232)]
                    n = 1+int(crack*3); ink(cv, [(a_+jx, b_) for a_, b_ in q[:n+1]], 7, v=0)
        if i == 1:
            for k in range(14): an = (k/14+a*.35) % 1*6.283; halo(cv, x+132*math.cos(an), 800+185*math.sin(an), 34, '#8dff70', .9)
    title(cv, '✗', 1160, (a-d*.6)/.25, 0) if False else None
    text(cv, '✗ мекафад', 300, 1180, 52, '#ff8a70', 900, a=crack, out='#10131c', ow=12); text(cv, '✓ устувор', 780, 1180, 52, '#8dff70', 900, a=cl((a-d*.65)/.3), out='#10131c', ow=12)
    title(cv, 'ТИРЕЗАҲО', 360, a/.3, 84, '#ffffff')
def s4(cv, t, lt, d):
    u = smooth(lt/.9); ext(cv, 50-32*u, 210+200*u, 1.6+.5*u, (10, 90, 60+90*u))
    ring(cv, [(75, -18, 45), (-55, -10, 345), (-105, -10, 345), (-90, -18, 45)], cl((lt-.3)/.3))
    name_tag(cv, '«КРЫЛО»', 760, 430, *P3(-30, -10, 260), (lt-.4)/.25)
# bol profili
FOIL = [(120, 830), (170, 765), (300, 705), (480, 690), (660, 720), (830, 780), (960, 845), (800, 852), (560, 862), (330, 868), (180, 862)]
def foil(cv, k=1., fill=0., t=0., flap=0.):
    P = cat(FOIL, True, 8); plate(cv, P, WH_, .15, ol=7, rough=.1, wear=0)
    if fill > 0:
        cv.save(); cv.clipPath(sp(cat([(230, 835), (300, 745), (480, 725), (640, 750), (700, 835)], True, 6)), True)
        cv.drawRect(skia.Rect.MakeLTRB(200, 850-140*fill, 720, 860), pt('#e8a828')); ink(cv, [(x, 850-140*fill+7*math.sin(x*.04+t*5)) for x in range(200, 721, 20)], 6, '#fff0b0'); cv.restore()
        ink(cv, cat([(230, 835), (300, 745), (480, 725), (640, 750), (700, 835)], True, 6), 5, close=True)
def stream(cv, t, y0, bend, k, c='#bfe6ff', speed=1.):
    def y(x):
        g = math.exp(-((x-420)/260)**2); dn = 150*smooth((x-620)/420)
        return y0+(-bend*g+dn*(bend != 0))
    pts_ = [(x, y(x)) for x in range(-60, 1141, 40)]; ink(cv, pts_, 7, c, .55*k, v=0)
    for i in range(3):
        x = (t*520*speed+i*430+y0) % 1200-60; halo(cv, x, y(x), 26, '#ffffff', k)
def s5(cv, t, lt, d):
    board(cv, t); u = smooth(lt/d); cv.save(); cam(cv, 540, 790, 1.2-.2*u, 0, 540, 790); foil(cv)
    a = cl((lt-.1)/.4); q = [(x, y-22) for x, y in cat(FOIL[:7], False, 8)]; n = max(2, int(len(q)*a)); ink(cv, q[:n], 12, '#ffd23f', v=0)
    b = cl((lt-d*.5)/.4)
    if b > 0: ink(cv, [(180, 896), (180+760*b, 896-12*b)], 12, '#7fd0ff', v=0)
    cv.restore(); text(cv, 'боло: каҷ', 520, 560, 58, '#ffd23f', 900, a=a, out='#10131c', ow=12); text(cv, 'поён: ҳамвор', 540, 1050, 58, '#7fd0ff', 900, a=b, out='#10131c', ow=12)
def s6(cv, t, lt, d):
    board(cv, t); u = smooth(lt/d); cv.save(); cam(cv, 540+60*u, 800, .98+.12*u, -7, 540, 800)
    for y0, b in ((560, 70), (630, 100), (950, 8), (1020, 4)): stream(cv, t, y0, b if y0 < 800 else b, cl(lt/.3))
    foil(cv)
    if lt > .5: arrow(cv, 980, 870, 58, 170*cl((lt-.5)/.3), 40, '#ffe27a')
    cv.restore(); title(cv, 'ҲАВО ПОЁН', 380, (lt-.6)/.3, 76, '#7fd0ff')
def s7(cv, t, lt, d):
    board(cv, t); up = 120*ein(lt/d); jx, jy = jit(t, 3)
    for y0, b in ((600, 70), (990, 8)): stream(cv, t*1.3, y0-up*.3, b, 1)
    cv.save(); cv.translate(jx, -up+jy); foil(cv)
    for i, x in enumerate((300, 480, 660)):
        k = back(cl((lt-.12*i)/.3), 2); arrow(cv, x, 690, -90, 210*k, 46, '#8dff70') if k > .1 else None
    cv.restore()
    for i in range(8): x = 140+i*120; a = (lt*1.6+rnd(i, 1)) % 1; cv.drawLine(x, 940+260*a, x, 1020+260*a, pt('#ffffff', .5*(1-a), 5))
def s8(cv, t, lt, d):
    u = smooth(lt/d); airfield(cv); view(20+28*u, 300-60*u, 1.55-.2*u, (0, 190, 80), (540, 820))
    airliner(cv, Mt(0, 220, 0)@Mr('x', -6+4*u), gear=False)
    for x, z in ((0, 230), (0, -230)):
        q = R(x, 215, z); arrow(cv, float(q[0]), float(q[1]), -90, 190*back(cl((lt-.2)/.3), 2), 40, '#8dff70') if lt > .25 else None
    title(cv, '«ПОДЪЁМНАЯ СИЛА»', 380, (lt-.3)/.3, 68, '#8dff70'); text(cv, 'нерӯи бардоранда', 540, 480, 52, '#ffffff', 900, a=cl((lt-.8)/.3), out='#10131c', ow=12)
def s9(cv, t, lt, d):
    board(cv, t); u = smooth(lt/d); cv.save(); cam(cv, 470, 790, 1.05+.3*u, 0, 540, 790); foil(cv, fill=.95*eout(lt/(d*.8)), t=t); cv.restore()
    name_tag(cv, 'сӯзишворӣ', 540, 480, 470, 790, (lt-.4)/.3, 64)
def s10(cv, t, lt, d):
    u = smooth(lt/.6); ext(cv, 12-6*u, 420, 2.0+.5*u, (-60, 100, 150))
    ring(cv, [(-58, -10, 70), (-92, -10, 70), (-112, -10, 300), (-80, -10, 300)], cl((lt-.15)/.3))
    name_tag(cv, '«ЗАКРЫЛКИ»', 660, 440, *P3(-95, -10, 220), (lt-.2)/.25)
def s11(cv, t, lt, d):
    board(cv, t); f = smooth((lt-.3)/(d*.5)); cv.save(); cam(cv, 620, 820, 1.05+.08*smooth(lt/d), 0, 540, 800)
    stream(cv, t, 610, 70+40*f, 1)
    cv.save(); cv.translate(930+110*f, 850+90*f); cv.rotate(34*f); plate(cv, cat([(-150, -30), (0, -12), (90, 6), (0, 16), (-140, 8)], True, 6), NV_, .3, ol=6, rough=0, wear=0); cv.restore()
    foil(cv); cv.restore(); title(cv, 'БОЛ КАЛОН МЕШАВАД', 400, (lt-d*.5)/.3, 62, '#ffffff')
# dvigatel
def s12(cv, t, lt, d):          # ko'targich pastdan keladi, dvigatel tushadi
    grad(cv, 0, 1150, ['#141b26', '#2c3848', '#5a6879']); grad(cv, 1000, 1920, ['#676c74', '#3a3e45', '#141519'], rect=(0, 1000, 1080, 1920)); halo(cv, 540, 200, 700, '#fff0c8', .3)
    u = smooth(lt/d); up = eout(lt/.55); down = smooth((lt-.75)/.7)
    view(40+16*u, 190, 2.0+.3*u, (20, 80, 135), (540, 820)); ground_shadow(cv, 20, 150, 180, 100, .5)
    airliner(cv, Mt(0, 165, 0), engine_near=False, gear=True)
    ey = 165-55-62*down
    cradle(cv, 20, 135, max(30, ey-40)*up+18*(1-up)) if True else None
    nac_(cv, 20, ey, 135)
    q = R(*[(20+r*math.cos(a)*1.5, ey+r*math.sin(a), 135) for r in (52,) for a in np.linspace(0, 6.283, 36)]); glow(cv, q, k=cl((lt-.4)/.3))
    p = R(75, ey, 135); name_tag(cv, '«ДВИГАТЕЛЬ»', 720, 420, float(p[0]), float(p[1]), (lt-.5)/.25)
from frames2 import nac
def nac_(cv, x, y, z): nac(cv, Mt(0, 0, 0), x, y, z)
def engine(cv, t, hl=None, lt=9., jet=0.):
    """turbofan kesimi: chapdan havo, o'ngga gaz"""
    top = [(130, 560), (300, 520), (640, 590), (900, 680), (900, 700)]
    for s_ in (1, -1):
        Y = lambda y: 800+(y-800)*s_
        plate(cv, cat([(x, Y(y)) for x, y in [(120, 560), (240, 505), (420, 515), (640, 580), (880, 670), (880, 700), (640, 630), (420, 575), (200, 575)]], True, 6), NV_, .2 if s_ > 0 else -.1, ol=6, rough=0, wear=0)
    cv.drawPath(sp([(200, 575), (420, 575), (640, 630), (880, 700), (880, 900), (640, 970), (420, 1025), (200, 1025)]), pt('#151c26'))
    zone = {'fan': (190, 290), 'comp': (300, 470), 'burn': (480, 620), 'turb': (630, 760)}
    if hl: x0, x1 = zone[hl]; halo(cv, (x0+x1)/2, 800, 250, '#ffe27a', .55+.2*math.sin(t*9))
    ink(cv, [(200, 800), (780, 800)], 40); ink(cv, [(200, 800), (780, 800)], 24, '#aab6c4')
    spin = t*9
    for i in range(12):       # ventilyator
        a = spin+i*.5236; h = 215*math.sin(a); z = math.cos(a)
        if z > -.25: plate(cv, [(215, 800), (250, 800), (262+22*z, 800+h), (222+22*z, 800+h*.96)], ST_, .45*z, ol=3.5, rough=0, wear=0)
    plate(cv, cat([(130, 800), (190, 755), (240, 748), (240, 852), (190, 845)], True, 6), CR, .3, ol=5)
    for k, x in enumerate(range(312, 470, 34)):       # kompressor
        h = 150-k*18
        for i in range(2): ph = (t*14+k+i*.5) % 1; ink(cv, [(x+i*12, 800-h+ph*8), (x+i*12, 800+h-ph*8)], 9, '#dfe7ee' if k % 2 else '#8fa4b8', v=0)
    for s_ in (-1, 1):       # yonish kamerasi
        y = 800+s_*78; cv.drawOval(skia.Rect.MakeLTRB(490, y-52, 615, y+52), pt('#3a0e08')); ink(cv, [(490, y-52), (615, y-52)], 6); ink(cv, [(490, y+52), (615, y+52)], 6)
        for i in range(7): a = (t*3.5+i/7+s_) % 1; halo(cv, 505+110*a, y+22*math.sin(a*11+i), 44*(1-a*.5), '#ff7a20' if i % 2 else '#ffd23f', .95)
    for k, x in enumerate((650, 695, 740)):
        h = 95+k*24; ink(cv, [(x, 800-h), (x, 800+h)], 17, '#c98a14', v=0)
        for i in range(5): y = 800-h+((t*520+i*h*.4) % (2*h)); ink(cv, [(x-12, y), (x+12, y+9)], 5, '#fff0b0')
    plate(cv, [(760, 770), (960, 798), (960, 802), (760, 830)], ST_, .2, ol=5)
    if jet > 0:
        for i in range(60):
            a = (t*2.6+rnd(i, 1)) % 1; x = 880+320*a; y = 800+(rnd(i, 2)-.5)*(170+200*a)
            cv.drawLine(x, y, x+60, y+(y-800)*.08, pt(('#ff7a20', '#ffd23f', '#fff4cc')[i % 3], jet*(1-a), 9*(1-a)+2))
def eng_scene(hl, name, frm, to, col_='#ffd23f', jet=0., suck=False):
    def fn(cv, t, lt, d):
        board(cv, t); u = smooth(lt/d)
        x = frm[0]+(to[0]-frm[0])*u; z = frm[1]+(to[1]-frm[1])*u
        cv.save(); cam(cv, x, 800, z, 0, 540, 800); engine(cv, t, hl, lt, jet*cl(lt/.3))
        if suck:
            for i in range(26): a = (t*2+rnd(i, 1)) % 1; yy = 800+(rnd(i, 2)-.5)*560*(1-a*.55); cv.drawLine(-160+340*a, yy, -90+340*a, yy+(800-yy)*.1, pt('#bfe6ff', .8*(1-a*.3), 6))
        cv.restore(); title(cv, name, 370, (lt-.15)/.3, 76, col_)
    return fn
s13 = eng_scene('fan', 'ВЕНТИЛЯТОР', (330, 1.55), (400, 1.4), '#7fd0ff', suck=True)
s14 = eng_scene('comp', '«КОМПРЕССОР»', (400, 1.55), (430, 1.75))
s15 = eng_scene('burn', 'СӮХТАН', (540, 1.7), (560, 1.95), '#ff8a3a')
s16 = eng_scene('turb', '«ТУРБИНА»', (660, 1.75), (690, 1.55))
def s17(cv, t, lt, d):
    board(cv, t); u = smooth(lt/d); push = 150*ein(lt/d); jx, jy = jit(t, 5)
    cv.save(); cam(cv, 720-160*u, 800, 1.3-.45*u, 0, 540, 800); cv.translate(-push+jx, jy); engine(cv, t, None, jet=1)
    arrow(cv, 640, 470, 180, 300*back(cl((lt-d*.45)/.35), 2), 52, '#8dff70') if lt > d*.45+.05 else None; cv.restore()
    title(cv, 'ПЕШ!', 380, (lt-d*.55)/.3, 110, '#8dff70')
def s18(cv, t, lt, d):
    u = smooth(lt/.8); ext(cv, 50+55*u, 210+80*u, 1.55+.8*u, (-270*u, 120+60*u, 0))
    ring(cv, [(-200, 30, 0), (-328, 152, 0), (-375, 152, 0), (-320, 10, 0)], cl((lt-.4)/.3)); name_tag(cv, 'ДУМ', 800, 430, *P3(-320, 120, 0), (lt-.5)/.25)
def s19(cv, t, lt, d):
    u = smooth(lt/d); airfield(cv); view(182-4*u, 330, 2.0+.3*u, (-200, 180, 0), (540, 800))
    airliner(cv, Mt(0, 150, 0)@Mr('y', 9*math.sin(lt*7)*math.exp(-lt*1.3)), gear=False)
    q = [(float(a[0]), float(a[1])) for a in (R(-240, 190, 0), R(-355, 300, 0))]; glow(cv, q+[q[0]], k=cl((lt-.3)/.3))
    title(cv, '«КИЛЬ»', 380, lt/.3, 100)
def top_plane(cv, x, y, r, rud):
    cv.save(); cv.translate(x, y); cv.rotate(r)
    for s_ in (-1, 1):
        plate(cv, [(s_*30, -60), (s_*330, 80), (s_*330, 130), (s_*30, 60)], WH_, .15*s_, ol=5); plate(cv, [(s_*20, 190), (s_*120, 260), (s_*120, 290), (s_*16, 270)], WH_, .15*s_, ol=5)
    plate(cv, cat([(0, -290), (38, -220), (40, 200), (12, 300), (-12, 300), (-40, 200), (-38, -220)], True, 6), WH_, .3, ol=6)
    cv.save(); cv.translate(0, 272); cv.rotate(rud); plate(cv, [(-9, 0), (9, 0), (3, 92), (-3, 92)], dict(d='#3a0505', s='#7d0f0c', b='#c4241c', l='#ee4b3c', h='#ffc4b8'), .2, ol=5); cv.restore(); cv.restore()
def s20(cv, t, lt, d):
    grad(cv, 0, 1920, ['#0e3a6e', '#3f8fd0', '#bfe6f4']); clouds(cv, [(180, (300+t*240) % 2000-100, 90), (900, (900+t*180) % 2000-100, 120), (560, (1500+t*210) % 2000-100, 70)], 8)
    a = cl((lt-.25)/.35); turn = 26*smooth((lt-.6)/(d-.6)); top_plane(cv, 540+80*smooth((lt-.6)/d), 760, turn, -34*a)
    name_tag(cv, '«РУЛЬ»', 800, 1200, 560, 1090, (lt-.2)/.25)
    if a > .5: arrow(cv, 690, 420, -30, 190*cl((lt-.7)/.3), 36, '#ffe27a')
def s21(cv, t, lt, d):
    u = smooth(lt/d); ext(cv, 40-14*u, 110, 2.1+.3*u, (60, 50, 0), (540, 850))
    for x, z in ((250, 0), (-35, 48)): q = R(*[(x+34*math.cos(a), 30+34*math.sin(a), z) for a in np.linspace(0, 6.283, 24)]); glow(cv, q, k=cl((lt-.2)/.3))
    q = R(-35, 30, 48); name_tag(cv, '«ШАССИ»', 620, 420, float(q[0]), float(q[1]), (lt-.3)/.25)
def s22(cv, t, lt, d):          # g'ildiraklar yig'iladi
    board(cv, t); f = smooth((lt-.3)/(d*.65)); cv.save(); cam(cv, 540, 860, 1.15-.15*smooth(lt/d), 0, 540, 860)
    plate(cv, cat([(-60, 560), (540, 520), (1140, 560), (1140, 760), (540, 790), (-60, 760)], True, 8), WH_, .2, ol=7, rough=.1, wear=0)
    cv.drawRoundRect(skia.Rect.MakeLTRB(380, 640, 760, 780), 50, 50, pt('#141c26'))
    cv.save(); cv.translate(440, 700); cv.rotate(-90*f); ink(cv, [(0, 0), (0, 320)], 46); ink(cv, [(0, 0), (0, 320)], 28, '#aab6c4')
    for dx in (-52, 52): disk(cv, dx, 345, 82, BLK, .2); disk(cv, dx, 345, 36, ST_, .3)
    cv.restore()
    door = 1-smooth((lt-d*.72)/.3); cv.save(); cv.translate(380, 778); cv.rotate(80*door); box(cv, 0, -8, 380, 14, WH_, .2, 6); cv.restore(); cv.restore()
    title(cv, 'ПИНҲОН', 380, (lt-d*.7)/.3, 90, '#8dff70')
def s23(cv, t, lt, d):
    u = smooth(lt/d); grad(cv, 0, 1920, ['#2a2a78', '#c0507a', '#ffb060']); halo(cv, 800, 900, 500, '#fff0c0', .9)
    for i in range(6): cloud(cv, [((i*260-t*70) % 1500-200, 1100+90*(i % 3), 190, 80)], [(0, '#7a3a68'), (.5, '#e08a80'), (1, '#ffe8c8')], 20+i, 1.2, (-.3, -.9), None, .95, .2, 55)
    view(40+30*u, 60, 1.2+.15*u, (0, 190, 0), (540, 760)); airliner(cv, Mt(0, 200+8*math.sin(t*2), 0)@Mr('x', -10*math.sin(t*1.3)), gear=False)
    title(cv, 'Бори аввал кай?', 340, lt/.3, 74, '#ffffff'); title(cv, 'Дар шарҳ навис!', 1250, (lt-1.2)/.3, 54)
def finale(cv, t, lt, d):       # boshqa sinov: shomda qo'nish
    a = lt; touch = 1.3; u = cl(a/touch); roll = max(0, a-touch)
    sh = 20*math.exp(-(a-touch)/.25) if a > touch else 0; jx, jy = jit(t, sh+2)
    cv.save(); cv.translate(jx, jy)
    grad(cv, -100, 1100, ['#0d1030', '#4a2a6a', '#e8604a', '#ffd080'], [0, .4, .75, 1], (-100, -100, 1180, 1100)); halo(cv, 300, 990, 420, '#fff0b0', .95)
    mount(cv, 1060, 110, '#2a1a38', 5.2)
    grad(cv, 1055, 1920, ['#4a3848', '#201a28', '#0b0a10'], rect=(-100, 1055, 1180, 2000))
    x = -330+430*u+200*(1-math.exp(-roll*1.2)); y = 118+200*(1-eout(u))
    view(68-22*cl(a/d), 70, 1.3, (x*.6, 110+80*(1-u), 0), (560, 880)); rway(cv)
    for i in range(-12, 13):
        for z in (-120, 120): q = R(i*90, 0, z); halo(cv, float(q[0]), float(q[1]), 26, '#ffd27a' if i % 2 else '#7fd0ff', .9)
    M = Mt(x, y, 0)@Mr('z', 9*(1-cl((a-touch-.4)/.6))*min(1, u+.3)); ground_shadow(cv, x, 0, 320, 180, .45*u)
    airliner(cv, M, gear=True)
    if a > touch:
        q = R(x-35, 4, 48); e = eout((a-touch)/.7)
        for k in range(3): cloud(cv, [(float(q[0])-60-k*90*e, float(q[1])-10, 40+90*e, 30+50*e)], [(0, '#4a4050'), (.5, '#b0a0a8'), (1, '#f8ecec')], 40+k, 1.3, (-.3, -.9), None, .9*cl(1.6-(a-touch)*.8), .3, 40)
        sparks_(cv, float(q[0]), float(q[1]), a-touch, 30, '#ffd27a', 420)
    cv.restore()

F.build([(0, s0), (1, s1), (2, s2), (3, s3), (4, s4), (5, s5), (6, s6), (7, s7), (8, s8), (9, s9), (10, s10), (11, s11), (12, s12), (13, s13), (14, s14), (15, s15), (16, s16), (17, s17), (18, s18), (19, s19), (20, s20), (21, s21), (22, s22), (23, s23)], hook, finale)
p, S, B, E = F.sfx, ST, F.HOOK, F.FIN
p('jet', B, 1.0, big=True, hit=True); p('tag', .25, .4)
for i in (1, 4, 10, 12, 18, 21): p('whoosh', S[i], .4, .8); p('tag', S[i]+.35, .45)
p('whoosh', S[2], .35); [p('tag', S[2]+.1*i, .15, 1.6) for i in range(12)]
p('tag', S[3]+.2, .35); p('rip', S[3]+(S[4]-S[3])*.45, .5, 1.5, hit=False); p('lamp', S[3]+(S[4]-S[3])*.65, .5, 1.2)
p('tweez', S[5]+.1, .5, hit=False); p('tweez', S[5]+(S[6]-S[5])*.5, .5, 1.2, hit=False)
for i in (6, 7, 11): p('wind', S[i], .45, 1.3, dur=S[i+1]-S[i], fin=.2, hit=False)
for i in range(3): p('shell', S[7]+.12*i+.1, .25, 1.6)
p('whoosh', S[8]+.2, .6, .7); p('slow', S[9]+.1, .35, dur=S[10]-S[9], hit=False); p('load', S[11]+.3, .55, .8)
p('load', S[12]+.1, .6); p('wrench', S[12]+.6, .45, hit=False); p('hammer', S[12]+1.45, .6)
for i in (13, 14, 15, 16): p('spin', S[i], .45, {13: .8, 14: 1.2, 15: .9, 16: 1.1}[i], hit=False); p('tag', S[i]+.25, .35)
p('boom1', S[15]+.2, .25, 1.5); p('jet', S[17]+(S[18]-S[17])*.35, .6, 1.1, dur=S[18]-S[17], hit=False)
p('wind', S[19], .35, dur=S[20]-S[19], fin=.2, hit=False); p('load', S[20]+.3, .45, 1.3); p('whoosh', S[20]+.8, .4, .7)
p('load', S[22]+.3, .65, .9); p('hammer', S[22]+(S[23]-S[22])*.75, .7); p('wind', S[23], .3, dur=E-S[23], hit=False); p('tag', S[23]+.1, .4); p('tag', S[23]+1.2, .4, 1.3)
p('jet', E, .7, .85, big=True, hit=True); p('land', E+1.3, 1.0, big=True, hit=True)
if __name__ == '__main__': F.main()
