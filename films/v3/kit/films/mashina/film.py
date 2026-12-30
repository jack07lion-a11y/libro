"""«Мошин чӣ тавр кор мекунад?»"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from core import *
from frames2 import car3, wheel3, city, speed, wrench
F = Film(HERE, 22); ST, wt = F.ST, F.wt
NV_ = dict(d='#071730', s='#12315a', b='#1f5594', l='#3f86cc', h='#bfe0ff')
AL = dict(d='#3a424c', s='#7d8a98', b='#b9c4cf', l='#e2e9ef', h='#ffffff')
def P3(x, y, z=0): q = R(x, y, z); return float(q[0]), float(q[1])
def showroom(cv, t):
    grad(cv, -100, 940, ['#10151f', '#2c3950', '#56647c'], rect=(-200, -200, 1280, 940)); halo(cv, 540, 430, 760, '#cfe4ff', .4)
    for x in (70, 430, 790): box(cv, x, 250, x+220, 300, dict(d='#8a9bb0', s='#c6d6e8', b='#eef6ff', l='#ffffff', h='#ffffff'), .3, 10, wear=0, rough=0); halo(cv, x+110, 275, 230, '#eaf4ff', .4)
    grad(cv, 940, 1920, ['#5b6472', '#2a2f38', '#0c0d11'], rect=(-200, 940, 1280, 2000)); ink(cv, [(-200, 940), (1280, 940)], 3, '#aebbd0', .5)
def shine(cv, t):
    x = ((t*420) % 2400)-600
    cv.drawPath(sp([(x, 560), (x+70, 560), (x-130, 1110), (x-200, 1110)]), skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 26), BlendMode=skia.BlendMode.kPlus))
def show_car(cv, t, th, f, tgt, at=(540, 840), spin=.3, lift=0., refl=True):
    showroom(cv, t); view(th, 200, f, tgt, at)
    if refl:
        gy = P3(0, 0, 90)[1]
        cv.saveLayerAlpha(None, 70); cv.translate(0, 2*gy); cv.scale(1, -1); car3(cv, Mt(0, lift, 0), spin=spin); cv.restore()
    view(th, 200, f, tgt, at); ground_shadow(cv, 0, 0, 270, 120, .65); car3(cv, Mt(0, lift, 0), spin=spin)
def sparkle(cv, t):
    for i, (x, y) in enumerate(((330, 760), (610, 690), (820, 850))):
        a = max(0, math.sin(t*2.6+i*2.1))**6
        if a > .02: halo(cv, x, y, 46*a, '#ffffff', .9); ink(cv, [(x-34*a, y), (x+34*a, y)], 3, '#ffffff', a, v=0); ink(cv, [(x, y-34*a), (x, y+34*a)], 3, '#ffffff', a, v=0)
def s0(cv, t, lt, d):
    u = smooth(lt/d); show_car(cv, t, 52-22*u, 1.85+.2*u, (0, 80, 0)); sparkle(cv, t); title(cv, 'МОШИН', 440, lt/.35, 110)
def drift(cv, t, lt, d):
    city(cv); kx, ky = jit(t, 9); cv.save(); cv.translate(kx, ky); u = lt/d; yaw = -10+55*smooth(u*1.4)
    view(52-14*u, 230, 1.5+.35*u, (0, 70, 0), (420+220*u, 950))
    for z0 in (-76, 80):
        q = cat(R(*[(x, 0, z0+((x+145)/230.)**2*30) for x in np.linspace(-620, -150, 10)]), False, 10); ink(cv, q, 26, '#08080c', .85, v=.1)
    speed(cv, 9, 30, '#ffd9a0', (0, 700, 560, 1200))
    SM = [(0, '#4a3358'), (.45, '#a48aa8'), (.75, '#e6d3dc'), (1, '#fff6f4')]; g = 1+.5*u
    cloud(cv, [(200-60*u, 950, 260*g, 140*g), (60-80*u, 840, 180*g, 150*g), (330, 1040, 180*g, 80*g)], SM, 71+int(t*8), 1.4, (.5, -.85), None, .95, .28, 62)
    ground_shadow(cv, 0, 0, 260, 120, .5); car3(cv, Mr('y', yaw)@Mr('x', -2), spin=t*22)
    cloud(cv, [(150, 1120, 190*g, 70), (330, 1150, 130*g, 45)], SM, 77+int(t*8), 1.3, (.5, -.85), None, .8, .3, 45)
    p = R(*(Mr('y', yaw)@np.r_[-150, 6, 98, 1])[:3]); sparks_(cv, float(p[0]), float(p[1]), (t % .3)+.05, 26, '#ffd27a', 500)
    cv.restore()
def xray(cv, t, tgt, f, th=4, at=(540, 800), spin=.3):
    """yarim shaffof kuzov: ichki qismlar ustidan chiziladi"""
    board(cv, t); view(th, 200, f, tgt, at); cv.saveLayerAlpha(None, 105); car3(cv, np.eye(4), spin=spin); cv.restore(); view(th, 200, f, tgt, at)
def wheel_at(cv, x, spin): wheel3(cv, x, 40, 70, 1, spin)
def poly3(cv, pts_, c, ol=3, z=60):
    q = R(*[(x, y, z) for x, y in pts_]); cv.drawPath(sp(q), pt(c)); ink(cv, q, ol, '#0c0e0a', close=True); return q
def disc3(cv, x, y, r, c, z=60): return poly3(cv, [(x+r*math.cos(a), y+r*math.sin(a)) for a in np.linspace(0, 6.283, 20)[:-1]], c, 2.4, z)
def motor(cv, t, run=True):
    poly3(cv, [(128, 58), (196, 58), (196, 96), (128, 96)], '#8f9aa0')
    for i in range(4):
        x = 133+i*16; y = 104+(5*math.sin(t*18+i*1.7) if run else 0); poly3(cv, [(x, 96), (x+12, 96), (x+12, y), (x, y)], '#c3202c', 2)
    for y in (64, 72, 80, 88): ink(cv, R((134, y, 60), (190, y, 60)), 2.4, '#3a424c')
    disc3(cv, 122, 68, 12, '#d8921e')
def gearbox(cv, t): poly3(cv, [(62, 54), (122, 58), (122, 88), (62, 80)], '#2b9a5c'); [disc3(cv, x, 68, r, '#bfe8d0') for x, r in ((80, 9), (101, 13))]
def shaft(cv, t):
    q = R((-148, 44, 60), (62, 62, 60)); ink(cv, q, 16, '#10131c'); ink(cv, q, 9, '#aab6c4')
    for i in range(6):
        u = (i/6-t*1.2) % 1; p = q[0]*(1-u)+q[1]*u; halo(cv, float(p[0]), float(p[1]), 24, '#ffe27a', .95)
def ring2(cv, x, y, rx, ry, k, z=60): glow(cv, R(*[(x+rx*math.cos(a), y+ry*math.sin(a), z) for a in np.linspace(0, 6.283, 40)]), k=k)
def s1(cv, t, lt, d):
    u = smooth(lt/d); w = smooth((lt-.3)/.9)
    if w < 1: show_car(cv, t, 30-26*u, 2.0+1.2*u, (60*u+60*w, 80, 0), (540, 800), refl=False)
    if w > 0:
        cv.saveLayerAlpha(None, int(255*w)); xray(cv, t, (60+60*u, 75, 0), 3.0+.6*u); motor(cv, t); ring2(cv, 160, 80, 50, 34, cl((lt-.8)/.3)); cv.restore()
        name_tag(cv, '«ДВИГАТЕЛЬ»', 540, 430, *P3(162, 96, 60), (lt-.9)/.25); text(cv, 'муҳаррик', 540, 540, 54, '#8fd4f4', 900, a=cl((lt-1.2)/.3), out='#10131c', ow=12)
# silindr (2D)
def cyl(cv, t, ang, gas=0., spark=0., fire=0.):
    cx, top = 540, 520; py = 640+190*(1-math.cos(ang))/2; ky, r = 1110, 95
    box(cv, 330, 470, 750, 960, AL, .1, 40); cv.drawRect(skia.Rect.MakeLTRB(400, top, 680, 960), pt('#141c26'))
    for x in (352, 376, 704, 728): ink(cv, [(x, 520), (x, 900)], 9, '#54636e')
    if gas > 0:
        cv.drawRect(skia.Rect.MakeLTRB(404, top+4, 676, py), pt('#3fa8e0', .45*gas))
        for i in range(50):
            a = (t*.9+rnd(i, 1)) % 1; x = 300+a*260 if i % 2 else 780-a*260; y = 500+a*(py-560)*rnd(i, 2)+20
            cv.drawCircle(x, y, 6+5*rnd(i, 3), pt('#8fe0ff' if i % 2 else '#ffd23f', gas*cl(a*4)))
    if fire > 0:
        for i in range(44): halo(cv, 420+rnd(i, 4)*240, top+20+rnd(i, 5)*(py-top-40), (30+60*rnd(i, 6))*(.6+.4*fire), '#ff7a20' if i % 2 else '#ffd23f', fire)
    box(cv, 516, 390, 564, 540, dict(d='#8a9bb0', s='#c6d6e8', b='#eef6ff', l='#ffffff', h='#ffffff'), .2, 12); ink(cv, [(540, 540), (540, 562)], 9, '#d8921e')
    if spark > 0:
        for i in range(12):
            a = i*.5236+t*7; L = 40+80*rnd(i+int(t*20), 1); ink(cv, [(540, 568), (540+L*.5*math.cos(a+.3), 568+L*.5*abs(math.sin(a+.3))), (540+L*math.cos(a), 568+L*abs(math.sin(a)))], 7, '#fff6a0', spark, v=0)
        halo(cv, 540, 570, 120, '#ffffff', spark)
    for x, c in ((420, '#3fa8e0'), (660, '#8a5a30')): ink(cv, [(x, 380), (x, 505)], 20, '#54636e'); box(cv, x-45, 505-(14 if (gas and x == 420) else 0), x+45, 527-(14 if (gas and x == 420) else 0), ST_, .3, 8)
    kx, kyy = cx+r*math.sin(ang), ky-r*math.cos(ang)
    ink(cv, [(cx, py+70), (kx, kyy)], 52); ink(cv, [(cx, py+70), (kx, kyy)], 34, '#aab6c4')
    box(cv, 404, py, 676, py+130, ST_, .35, 16)
    for dy in (20, 44): ink(cv, [(406, py+dy), (674, py+dy)], 8, '#10131c')
    cv.drawCircle(cx, py+70, 30, pt('#54636e'))
    cv.drawCircle(cx, ky, 56, pt('#8a9bb0')); ink(cv, [(cx, ky), (kx, kyy)], 64, '#8a9bb0'); cv.drawCircle(kx, kyy, 36, pt('#d8921e')); cv.drawCircle(cx, ky, 30, pt('#54636e'))
    return py
def cyl_scene(cv, t, z0, z1, u, y=800, **kw):
    cv.save(); cam(cv, 540, y, z0+(z1-z0)*u, 0, 540, 800); py = cyl(cv, t, **kw); cv.restore(); return py
def s2(cv, t, lt, d):
    board(cv, t); u = smooth(lt/d); cyl_scene(cv, t, 1.0, 1.12, u, ang=math.pi*smooth(lt/(d*.85)), gas=cl(lt/.3))
    title(cv, '«ЦИЛИНДР»', 320, lt/.3, 70, '#7fd0ff'); text(cv, 'ҳаво', 190, 640, 56, '#8fe0ff', 900, a=cl((lt-.3)/.3), out='#10131c', ow=12); text(cv, 'бензин', 890, 640, 56, '#ffd23f', 900, a=cl((lt-.6)/.3), out='#10131c', ow=12)
def s3(cv, t, lt, d):
    board(cv, t); cyl_scene(cv, t, 1.15, 1.35, smooth(lt/d), 700, ang=math.pi*2, gas=.7, spark=cl((lt-.25)/.1)*(1 if int(t*12) % 3 else .5))
    title(cv, '«СВЕЧА»', 340, (lt-.1)/.25, 90)
def s4(cv, t, lt, d):
    board(cv, t); go = cl((lt-.15)/(d*.6)); jx, jy = jit(t, 14*math.exp(-max(0, lt-.15)*3) if lt > .15 else 0)
    cv.save(); cv.translate(jx, jy); cyl_scene(cv, t, 1.15, 1.0, smooth(lt/d), ang=math.pi*smooth(go), fire=cl(1.3-go) if lt > .15 else 0)
    if go > .1: arrow(cv, 850, 620, 90, 260*back(cl((go-.1)*3), 2), 48, '#ffd23f')
    cv.restore(); title(cv, '«ПОРШЕНЬ»', 320, (lt-.3)/.3, 76)
def s5(cv, t, lt, d):
    board(cv, t); u = smooth(lt/d); cyl_scene(cv, t, 1.0, 1.2, u, 800+100*u, ang=lt*7, fire=max(0, math.cos(lt*7))*.6)
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(540-190, 1040-190, 540+190, 1040+190), (t*260) % 360, 250); cv.drawPath(q, pt('#8dff70', cl((lt-.4)/.3), 16)) if lt > .4 else None
    title(cv, '«КОЛЕНВАЛ»', 320, lt/.3, 72, '#8dff70'); text(cv, 'гардиш', 860, 1180, 56, '#8dff70', 900, a=cl((lt-1.0)/.3), out='#10131c', ow=12)
def s6(cv, t, lt, d):
    u = smooth(lt/d); xray(cv, t, (140-50*u, 72, 0), 3.4+.6*u, 4+6*u); motor(cv, t); gearbox(cv, t); ring2(cv, 92, 70, 36, 24, cl((lt-.2)/.3)); name_tag(cv, '«КОРОБКА ПЕРЕДАЧ»', 540, 430, *P3(96, 84, 60), (lt-.3)/.25, 54)
def cog(cv, x, y, r, n, ang, c):
    P = [(x+(r+(22 if (i % 4) < 2 else 0))*math.cos(ang+i*6.283/(n*4)), y+(r+(22 if (i % 4) < 2 else 0))*math.sin(ang+i*6.283/(n*4))) for i in range(n*4)]
    cv.drawPath(sp(P), pt(c)); ink(cv, P, 6, close=True); cv.drawCircle(x, y, r*.28, pt('#2a2e33')); ink(cv, [(x, y), (x+r*.75*math.cos(ang), y+r*.75*math.sin(ang))], 12, '#10131c')
def s7(cv, t, lt, d):
    board(cv, t); fast = lt > d*.5
    if not fast: a = lt*4.5; cog(cv, 380, 620, 110, 10, a, '#d8921e'); cog(cv, 610, 870, 200, 18, -a*10/18+.08, '#2b9a5c'); title(cv, 'ҚУВВА', 340, lt/.3, 96, '#8dff70')
    else: a = lt*9; cog(cv, 420, 690, 200, 18, a, '#d8921e'); cog(cv, 650, 920, 110, 10, -a*18/10+.1, '#3fa8e0'); title(cv, 'СУРЪАТ', 340, (lt-d*.5)/.3, 96, '#7fd0ff')
def s8(cv, t, lt, d):
    u = smooth(lt/d); xray(cv, t, (60-90*u, 60, 0), 2.6, 5, spin=t*9); motor(cv, t); gearbox(cv, t); shaft(cv, t)
    for x in (-148, 152): ring2(cv, x, 40, 46, 46, cl((lt-.7)/.3), 90)
    title(cv, 'ВАЛ → ЧАРХҲО', 390, (lt-.2)/.3, 74)
# g'ildirak: old tomondan, qism-qism
TY = dict(d='#050506', s='#101113', b='#1c1e22', l='#34373d', h='#6a6f78')
CX, CY = 540, 800
def circ(cv, x, y, r, c): cv.drawCircle(x, y, r, pt(c)); cv.drawCircle(x, y, r, pt('#0c0e0a', 1, 4))
def tyre(cv, x, y, a=0., s=1.):
    pa = skia.Path(); pa.addCircle(x, y, 320*s); pa.addCircle(x, y, 228*s, skia.PathDirection.kCCW); cv.drawPath(pa, pt('#17181c')); cv.drawCircle(x, y, 320*s, pt('#05060a', 1, 6))
    for i in range(44): b = a+i*6.283/44; ink(cv, [(x+292*s*math.cos(b), y+292*s*math.sin(b)), (x+317*s*math.cos(b+.05), y+317*s*math.sin(b+.05))], 13*s, '#050506')
    for r in (282, 252): cv.drawCircle(x, y, r*s, pt('#3a3e46', .8, 3))
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x-270*s, y-270*s, x+270*s, y+270*s), 200, 80); cv.drawPath(q, pt('#8a909a', .5, 14*s))
def rim(cv, x, y, a=0., s=1.):
    circ(cv, x, y, 228*s, '#c6d0da'); circ(cv, x, y, 206*s, '#3a424c'); circ(cv, x, y, 194*s, '#14171d')
    for i in range(5):
        b = a+i*1.2566; P = [(x+r*s*math.cos(b+q), y+r*s*math.sin(b+q)) for r, q in ((50, -.45), (200, -.14), (200, .14), (50, .45))]; plate(cv, P, AL, .3+.3*math.cos(b+2.2), ol=4, rough=0, wear=0)
    circ(cv, x, y, 92*s, '#dfe7ee'); circ(cv, x, y, 34*s, '#54636e')
    for i in range(5): b = a+i*1.2566+.63; circ(cv, x+64*s*math.cos(b), y+64*s*math.sin(b), 14*s, '#10131c')
def nut(cv, x, y, a, s=1.):
    P = [(x+28*s*math.cos(a+i*1.047), y+28*s*math.sin(a+i*1.047)) for i in range(6)]; plate(cv, P, ST_, .4, ol=4, rough=0, wear=0); circ(cv, x, y, 10*s, '#2a2e33')
def nutpos(i): b = i*1.2566+.63; return CX+64*math.cos(b), CY+64*math.sin(b)
def brake(cv, t, x, y, spin, press=0., hot=0.):
    circ(cv, x, y, 190, '#8f9aa0'); circ(cv, x, y, 178, '#b9c4cf')
    for r in (150, 118): cv.drawCircle(x, y, r, pt('#7d8a98', 1, 3))
    for i in range(18): b = spin+i*.349; circ(cv, x+138*math.cos(b), y+138*math.sin(b), 9, '#3a424c')
    if hot > 0: cv.drawCircle(x, y, 150, pt('#ff4a1a', .65*hot, 56)); halo(cv, x+150, y, 160, '#ff7a20', hot)
    circ(cv, x, y, 80, '#54636e'); circ(cv, x, y, 34, '#2a2e33')
    for i in range(5): b = spin+i*1.2566+.63; circ(cv, x+56*math.cos(b), y+56*math.sin(b), 10, '#10131c')
    g = 26*(1-press)
    cal = [(x+r*math.cos(q), y+r*math.sin(q)) for r, q in [(216+g, b) for b in np.linspace(-.55, .55, 12)]+[(150, b) for b in np.linspace(.55, -.55, 12)]]
    plate(cv, cal, dict(d='#3a0505', s='#7d0f0c', b='#c4241c', l='#ee4b3c', h='#ffc4b8'), .2, ol=5, rough=0, wear=0)
def bay(cv, t):
    grad(cv, 0, 1920, ['#2b323c', '#4a535f', '#1b1f26']); halo(cv, CX, 700, 700, '#ffe9b8', .3)
    for i in range(9): ink(cv, [(i*135, 0), (i*135, 1080)], 3, '#1a1f26', .6)
    for j in range(7): ink(cv, [(0, 240+j*130), (1080, 240+j*130)], 3, '#1a1f26', .6)
    grad(cv, 1130, 1920, ['#777f88', '#454b54', '#1c1f25'], rect=(0, 1130, 1080, 1920))
def wheel_full(cv, a=0., nuts=range(5)):
    tyre(cv, CX, CY, a); rim(cv, CX, CY, a)
    for i in nuts: nut(cv, *nutpos(i), a)
def s9(cv, t, lt, d):
    u = smooth(lt/d); w = smooth((lt-.45)/.6)
    if w < 1: show_car(cv, t, 24-14*u, 2.4+2.2*u, (-40-108*u, 70-30*u, 0), (540, 800), refl=False)
    if w > 0: cv.saveLayerAlpha(None, int(255*w)); bay(cv, t); wheel_full(cv); ring = [(CX+330*math.cos(q), CY+330*math.sin(q)) for q in np.linspace(0, 6.283, 60)]; glow(cv, ring, k=cl((lt-1.0)/.3)); cv.restore()
    title(cv, 'ЧАРХ', 370, (lt-.8)/.3, 100)
def s10(cv, t, lt, d):        # gaykalar birma-bir, kalit bilan
    bay(cv, t); n = 5; per = max(.14, (d-.35)/n); k = int(max(0, lt-.1)/per); cv.save(); cam(cv, CX, CY, 1.9-.25*smooth(lt/d), 0, CX, CY)
    tyre(cv, CX, CY); rim(cv, CX, CY)
    for i in range(n):
        x, y = nutpos(i); f = cl((lt-.1-i*per)/per)
        if f <= 0: nut(cv, x, y, 0)
        elif f < 1:
            nut(cv, x, y, f*9, 1+.25*f)
        else:
            q = lt-.1-(i+1)*per; nut(cv, x+(x-CX)*q*2.4, y+(y-CY)*q*2.4+900*q*q, q*12, 1.25)
    if k < n:
        x, y = nutpos(k); wrench(cv, x+22, y, .7); arm(cv, COWBOY, (x+190, y+90), 214, (x+330, y+230), (x+620, y+260), 'grip', .9)
    cv.restore(); title(cv, 'ГАЙКАҲО', 330, lt/.25, 80)
def tugpos(lt, d):
    a = tug(lt, d*.15, d*.3)[0]*1.4; out = smooth((lt-d*.42)/(d*.3)); return a, out
def pull_scene(part):
    def fn(cv, t, lt, d):
        bay(cv, t); a, out = tugpos(lt, d); jx, jy = jit(t, 12*abs(a))
        if part == 'rim':
            brake(cv, t, CX, CY, 0); x, y = CX+a*30+jx-150*out, CY-a*10+jy+10*out; tyre(cv, x, y, 0, 1-.08*out); rim(cv, x, y, 0, 1-.08*out); glow(cv, [(x+228*math.cos(q), y+228*math.sin(q)) for q in np.linspace(0, 6.283, 50)], k=cl(out*2))
            if out < .95: arm(cv, SOLDIER, (x+250, y+90), 196, (x+420, y+260), (x+720, y+260), 'grip', 1.1)
            name_tag(cv, '«ДИСК»', 800, 380, x+100, y-110, (lt-d*.5)/.25); text(cv, 'асоси металлӣ', 540, 1230, 52, '#ffffff', 900, a=cl((lt-d*.6)/.3), out='#10131c', ow=12)
        else:
            rim(cv, CX, CY, 0, 1-.0*out); x = CX+a*34+jx; y = CY+jy
            s = 1+.0*out; tyre(cv, x-230*out, y-20*out, 0, s); glow(cv, [(x-230*out+322*math.cos(q), y-20*out+322*math.sin(q)) for q in np.linspace(0, 6.283, 60)], k=cl(out*2))
            if out < .95: arm(cv, TANKER, (x-230*out+285, y+90), 196, (x+480, y+280), (x+760, y+280), 'grip', 1.1)
            name_tag(cv, '«ПОКРИШКА»', 700, 370, x-230*out+120, y-260, (lt-d*.45)/.25); text(cv, 'резини берунӣ', 540, 1230, 52, '#ffffff', 900, a=cl((lt-d*.6)/.3), out='#10131c', ow=12)
    return fn
s11, s12 = pull_scene('rim'), pull_scene('tyre')
def cut_tyre(cv, t, air=0.):
    cx, cy = 540, 760
    outer = cat([(250, 1000), (240, 800), (290, 620), (420, 540), (660, 540), (790, 620), (840, 800), (830, 1000)], False, 10)
    inner = cat([(770, 1000), (760, 800), (720, 670), (640, 620), (440, 620), (360, 670), (320, 800), (310, 1000)], False, 10)
    P = list(outer)+list(inner); cv.drawPath(sp(P), pt('#1c1e22')); ink(cv, P, 7, '#05060a', close=True)
    for x in range(340, 761, 70): ink(cv, [(x, 545), (x, 585)], 12, '#05060a')
    cv.drawPath(sp(inner), pt('#0f2438'))
    box(cv, 250, 990, 830, 1070, AL, .2, 20)
    if air > 0:
        cv.save(); cv.clipPath(sp(inner), True)
        for i in range(70): x = 320+rnd(i, 1)*440+24*math.sin(t*3+i); y = 630+rnd(i, 2)*360+24*math.cos(t*2.6+i*2); cv.drawCircle(x, y, 7+7*rnd(i, 3), pt('#8fe0ff', air*.9))
        cv.restore()
def s13(cv, t, lt, d):
    board(cv, t); cv.save(); cam(cv, 540, 800, 1.05+.1*smooth(lt/d), 0, 540, 800); cut_tyre(cv, t, 0)
    a = cl((lt-d*.3)/.25); r = 130
    if lt < d*.95:
        cv.drawCircle(540, 830, r, pt('#54636e', 1-cl((lt-d*.7)/.4), 40))
    if a > 0: s = back(a, 2.4); ink(cv, [(540-150*s, 830-150*s), (540+150*s, 830+150*s)], 40, '#ff3a2a'); ink(cv, [(540+150*s, 830-150*s), (540-150*s, 830+150*s)], 40, '#ff3a2a')
    cv.restore(); title(cv, '«КАМЕРА» НЕСТ', 370, (lt-d*.35)/.3, 76, '#ff8a70')
def s14(cv, t, lt, d):
    board(cv, t); cv.save(); cam(cv, 540, 800, 1.15+.15*smooth(lt/d), 0, 540, 800); cut_tyre(cv, t, cl(lt/.5)); glow(cv, cat([(770, 1000), (760, 800), (720, 670), (640, 620), (440, 620), (360, 670), (320, 800), (310, 1000)], False, 10), k=cl((lt-.3)/.3)); cv.restore()
    title(cv, 'ҲАВО ДАР ДОХИЛ', 350, lt/.3, 70, '#7fd0ff')
def s15(cv, t, lt, d):
    bay(cv, t); u = smooth(lt/d); cv.save(); cam(cv, CX, CY, 1.0+.6*u, 0, CX, CY); brake(cv, t, CX, CY, t*5); ring2_ = [(CX+225*math.cos(q), CY+225*math.sin(q)) for q in np.linspace(-.65, .65, 30)]+[(CX+142*math.cos(q), CY+142*math.sin(q)) for q in np.linspace(.65, -.65, 30)]; glow(cv, ring2_, k=cl((lt-.4)/.3)); cv.restore()
    title(cv, '«ТОРМОЗ»', 340, lt/.3, 90, '#ff8a70')
def s16(cv, t, lt, d):
    bay(cv, t); pr = smooth((lt-d*.2)/.4); slow = smooth((lt-d*.2)/(d*.65)); spin = 14*(lt-slow*lt*.5) if slow < 1 else 14*d*.55
    jx, jy = jit(t, 9*pr*(1-slow)); cv.save(); cv.translate(jx, jy); brake(cv, t, 500, CY, spin, pr, pr*(1-slow*.35))
    if pr > 0 and slow < 1: sparks_(cv, 690, CY+70, (t % .22)+.03, 26, '#ffd27a', 560)
    for s_, y in ((1, CY-150), (-1, CY+150)): arrow(cv, 820, CY+s_*-230, 90*s_, 130*back(pr, 2), 30, '#ffe27a') if pr > .1 else None
    cv.restore(); title(cv, 'МЕИСТАД', 340, (lt-d*.7)/.3, 96, '#8dff70')
def strut(cv, t, comp):
    """amortizator+prujina; comp: siqilish"""
    top = 440+170*comp; box(cv, 420, top-60, 660, top, ST_, .3, 14); ink(cv, [(540, top), (540, 900)], 46); ink(cv, [(540, top), (540, 900)], 30, '#dfe7ee')
    box(cv, 490, 840, 590, 1010, NV_, .2, 22)
    n = 7; P = []
    for i in range(n*16+1):
        u = i/(n*16); P.append((540+125*math.sin(u*n*6.283), top+10+u*(880-top)+26*math.cos(u*n*6.283)))
    ink(cv, P, 36, '#10131c', v=0); ink(cv, P, 22, '#ffb020', v=0); box(cv, 400, 880, 680, 915, ST_, .3, 10)
def s17(cv, t, lt, d):
    u = smooth(lt/d); w = smooth((lt-.45)/.6)
    if w < 1: xray(cv, t, (-100-48*u, 70, 0), 2.6+1.8*u, 6); wheel_at(cv, -148, 0)
    if w > 0: cv.saveLayerAlpha(None, int(255*w)); bay(cv, t); strut(cv, t, .1*math.sin(lt*5)*math.exp(-lt)); cv.restore()
    name_tag(cv, '«АМОРТИЗАТОР»', 540, 330, 545, 930, (lt-.8)/.25, 56); text(cv, 'ва пружина', 860, 640, 48, '#ffb020', 900, a=cl((lt-1.2)/.3), out='#10131c', ow=12)
def s18(cv, t, lt, d):        # o'nqir-cho'nqir yo'l
    grad(cv, 0, 1920, ['#5a86b8', '#c9e0f0', '#ffd9a0']); mount(cv, 900, 150, '#5d7392', 2.2, '#eef4fb')
    X = np.arange(-40, 1121, 12); bump = lambda x: -120*np.exp(-(((x+t*900) % 700-350)/80.)**2)
    Y = 1130+bump(X); cv.drawPath(sp(np.vstack([np.c_[X, Y], [(1120, 1920), (-40, 1920)]])), pt('#33363d')); ink(cv, np.c_[X, Y], 10, '#e8eef4')
    wy = 1130+float(bump(np.array(540.)))-110; body = 610+8*math.sin(t*3)
    ink(cv, [(540, body), (540, wy)], 34, '#aab6c4')
    n = 6; P = [(540+66*math.sin(i/16*6.283), body+30+i/(n*16)*(wy-body-90)) for i in range(n*16+1)]; ink(cv, P, 20, '#ffb020', v=0)
    cv.save(); cv.translate(540, wy); cv.scale(.34, .34); cv.translate(-CX, -CY); wheel_full(cv, t*12); cv.restore()
    box(cv, 250, body-190, 830, body, dict(d='#150206', s='#54070f', b='#a80f1d', l='#de2f31', h='#ffd9d2'), .2, 50)
    title(cv, 'РОҲ ҶУНБАД, ТУ НЕ', 320, (lt-.3)/.3, 66)
def s19(cv, t, lt, d):
    u = smooth(lt/d); xray(cv, t, (170+14*u, 74, 0), 4.2+.5*u, 8, (480, 800)); motor(cv, t)
    poly3(cv, [(204, 48), (220, 48), (218, 96), (204, 96)], '#54636e')
    for y in range(52, 96, 6): ink(cv, R((205, y, 61), (219, y, 61)), 2.2, '#8fe0ff')
    for c_, y0, rev_ in (('#ff5a3a', 90, 1), ('#3fa8e0', 62, -1)):
        q = R((196, y0, 62), (206, y0, 62)); ink(cv, q, 9, c_)
        for i in range(4): k = (t*1.4*rev_+i/4) % 1; p = q[0]*(1-k)+q[1]*k; halo(cv, float(p[0]), float(p[1]), 18, c_, .95)
    ring2(cv, 212, 72, 14, 30, cl((lt-.2)/.3)); name_tag(cv, '«РАДИАТОР»', 540, 420, *P3(212, 96, 60), (lt-.3)/.25)
    for i in range(3): a = (lt*.9+i/3) % 1; arrow(cv, 1040-190*a, 700+i*90, 180, 90, 20, '#8fe0ff')
def s20(cv, t, lt, d):
    u = smooth(lt/d); start = cl((lt-d*.45)/.2); jx, jy = jit(t, 6*start*(1-cl((lt-d*.65)/.3)))
    cv.save(); cv.translate(jx, jy); xray(cv, t, (168-20*u, 76, 0), 3.8-.6*u, 6); motor(cv, t, start > 0); poly3(cv, [(190, 72), (214, 72), (214, 94), (190, 94)], '#1f5594', 2.6, 80)
    for x, c_ in ((195, '#c3202c'), (206, '#10131c')): poly3(cv, [(x, 94), (x+5, 94), (x+5, 99), (x, 99)], c_, 1.6, 80)
    q = R((192, 92, 82), (178, 112, 82), (150, 94, 82)); ink(cv, q, 7, '#ffd23f')
    for i in range(3):
        k = (t*2+i/3) % 1; j = 0 if k < .5 else 1; p = q[j]*(1-(k*2 % 1))+q[j+1]*(k*2 % 1); halo(cv, float(p[0]), float(p[1]), 30, '#fff6a0', .95)
    ring2(cv, 202, 84, 18, 18, cl((lt-.2)/.3), 82); cv.restore(); name_tag(cv, '«АККУМУЛЯТОР»', 540, 420, *P3(200, 96, 80), (lt-.2)/.25, 56)
    title(cv, 'ВРУМ!', 1230, (lt-d*.55)/.25, 96, '#8dff70')
def s21(cv, t, lt, d):
    u = smooth(lt/d); show_car(cv, t, 14+44*u, 2.15-.25*u, (0, 80, 0), spin=.3); shine(cv, t); sparkle(cv, t)
    title(cv, 'МОШИНИ ОРЗУ?', 440, lt/.3, 80); text(cv, 'Дар шарҳ навис!', 540, 1250, 54, '#ffd23f', 900, a=cl((lt-1.0)/.3), out='#10131c', ow=12)
def finale(cv, t, lt, d):     # boshqa sinov: to'siqqa urilish va havo yostig'i
    a = lt; hitT = 1.0; u = cl(a/hitT); over = max(0, a-hitT); jx, jy = jit(t, 3+46*math.exp(-over/.22) if a > hitT else 3)
    cv.save(); cv.translate(jx, jy)
    grad(cv, -100, 940, ['#2a2f36', '#4b535e', '#77818d'], rect=(-200, -200, 1280, 1140))
    for x in range(-40, 1121, 180): box(cv, x, 240, x+90, 290, dict(d='#8a9bb0', s='#c6d6e8', b='#eef6ff', l='#ffffff', h='#ffffff'), .3, 8, wear=0, rough=0)
    grad(cv, 940, 1920, ['#d8dbe0', '#8d939c', '#3a3e45'], rect=(-200, 940, 1280, 2000))
    x = -560+620*ein(u*.45+.55*u*u) if a < hitT else 60-46*eout(over/.5)
    view(7, 210, 1.45, (20, 70, 0), (460, 880))
    wx = 320
    for i in range(6): q = R((wx, i*26, 110), (wx+90, i*26, 110), (wx+90, i*26+26, 110), (wx, i*26+26, 110)); cv.drawPath(sp(q), pt('#ffcf1a' if i % 2 else '#15161a')); ink(cv, q, 3, close=True)
    if a < hitT:
        for i in range(24): y = 820+rnd(i, 1)*260; xx = (rnd(i, 2)*900-t*2200) % 900-100; cv.drawLine(xx, y, xx+140, y, pt('#ffffff', .45*u, 3))
    ground_shadow(cv, x, 0, 260, 120, .5)
    M = Mt(x, 12*math.sin(cl(over/.5)*math.pi), 0)@Mr('z', -7*math.sin(cl(over/.6)*math.pi)); car3(cv, M, spin=t*20 if a < hitT else .3)
    if a > hitT:
        p = R(*(M@np.r_[-10, 118, 90, 1])[:3]); s = back(cl(over/.14), 2); px, py = float(p[0])+55, float(p[1])
        cv.drawCircle(px, py, 62*s, pt('#f4f6fa')); cv.drawCircle(px, py, 62*s, pt('#0c0e0a', 1, 4))
        for i in range(5): q = i*1.257; ink(cv, [(px, py), (px+48*s*math.cos(q), py+48*s*math.sin(q))], 3, '#b6bfcc', .8, v=0)
        c = R(wx, 80, 90); cx_, cy_ = float(c[0]), float(c[1])
        halo(cv, cx_, cy_, 420*math.exp(-over*4)+1, '#ffffff', math.exp(-over*5))
        for i in range(70):
            an = math.pi*(.45+1.25*rnd(i, 3)); v = 260+900*rnd(i, 4); gx = cx_+math.cos(an)*v*over; gy = cy_+math.sin(an)*v*over+900*over*over
            if gy < 1180: s2_ = 5+16*rnd(i, 5); P = [(gx+s2_*math.cos(k*2.1+over*14+i), gy+s2_*math.sin(k*2.1+over*14+i)) for k in range(3)]; cv.drawPath(sp(P), pt(('#d8f4ff', '#a80f1d', '#10131c')[i % 3 if i % 5 else 0], .95))
        cloud(cv, [(cx_-70, cy_+60, 60+160*eout(over), 40+90*eout(over))], [(0, '#4a4650'), (.5, '#b0acb4'), (1, '#f6f4f8')], 41, 1.3, (-.3, -.9), None, .85*cl(1.5-over*.7), .3, 40)
    cv.restore()
    title(cv, 'КРАШ-ТЕСТ', 370, a/.25, 90); text(cv, 'ҳаво болишти ҳифз мекунад', 540, 1250, 48, '#8dff70', 900, a=cl((over-.6)/.3), out='#10131c', ow=12)

F.build([(0, s0), (1, s1), (2, s2), (3, s3), (4, s4), (5, s5), (6, s6), (7, s7), (8, s8), (9, s9), (10, s10), (11, s11), (12, s12), (13, s13), (14, s14), (15, s15), (16, s16), (17, s17), (18, s18), (19, s19), (20, s20), (21, s21)], drift, finale)
p, S, B, E = F.sfx, ST, F.HOOK, F.FIN
dur = lambda i: (S[i+1] if i+1 < len(S) else E)-S[i]
p('drift', B, 1.0, big=True, hit=True); p('tag', .25, .4)
for i in (1, 6, 9, 15, 17, 19): p('whoosh', S[i], .4, .8); p('tag', S[i]+.35, .45)
p('spin', S[1]+.8, .3, 1.1, hit=False); p('wind', S[2], .35, 1.6, dur=dur(2), hit=False); p('lamp', S[3]+.25, .8, 1.8); p('tweez', S[3]+.3, .5, hit=False)
p('boom1', S[4]+.15, .55, 1.6, hit=True); p('spin', S[5], .45, .9, dur=dur(5), hit=False); p('load', S[7]+.1, .4, 1.3); p('load', S[7]+dur(7)*.5, .45, 1.6); p('spin', S[7], .3, 1.2, dur=dur(7), hit=False)
p('spin', S[8], .4, 1.0, dur=dur(8), hit=False); p('whoosh', S[9]+.5, .4)
per = max(.14, (dur(10)-.35)/5)
for i in range(5): p('wrench', S[10]+.1+i*per, .5, 1.5, hit=False); p('shell', S[10]+.1+(i+1)*per+.3, .35, 1.4)
for i in (11, 12):
    p('bolt', S[i]+dur(i)*.15+.1, .5); p('bolt', S[i]+dur(i)*.3+.1, .6); p('rip', S[i]+dur(i)*.42, .55, hit=False); p('hammer', S[i]+dur(i)*.72, .4); p('tag', S[i]+dur(i)*.48, .4)
p('tag', S[13]+dur(13)*.3, .5, .7); p('wind', S[14], .3, 1.8, dur=dur(14), hit=False); p('spin', S[15], .3, 1.3, dur=dur(15), hit=False)
p('load', S[16]+dur(16)*.2, .5, 1.4); p('slow', S[16]+dur(16)*.2, .6, 1.4, dur=dur(16)*.7, hit=False)
p('load', S[18]+.2, .3); [p('hammer', S[18]+.4+.78*i, .28, 1.5) for i in range(int((dur(18)-.4)/.78)+1)]
p('wind', S[19], .35, dur=dur(19), hit=False); p('lamp', S[20]+.25, .4); p('spin', S[20]+dur(20)*.45, .7, .7, dur=dur(20)*.55, hit=False); p('tag', S[21]+1.0, .4, 1.3)
p('wind', E, .6, 1.3, dur=1.0, fin=.6, hit=False); p('boom1', E+1.0, 1.0, 1.3, big=True, hit=True); p('hammer', E+1.0, 1.0, .7, big=True); p('rip', E+1.02, .9, 1.1, big=True, hit=False); p('shell', E+1.5, .5); p('shell', E+1.8, .35, 1.3)
if __name__ == '__main__': F.main()
