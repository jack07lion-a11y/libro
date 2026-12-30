"""4 ta video uchun 2 tadan namunaviy kadr. python3 frames.py chiqish_papka [kadr...]"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_+'/../tank'); sys.path.insert(0, H_+'/../../src')
from parts import *
from vol import cloud, fbm   # kit/src/vol.py
import math
from arm2d import arm, SOLDIER, TANKER, COWBOY
R_ = np.random.default_rng

def grad(cv, y0, y1, cs, ps=None, rect=(0, 0, 1080, 1920)): cv.drawRect(skia.Rect.MakeLTRB(*rect), skia.Paint(Shader=lg((0, y0), (0, y1), cs, ps)))
def glow(cv, pts_, c='#ffe27a', k=1.):
    P = sp(np.asarray(pts_, float))
    for w, a, b in ((46, .45, 22), (20, .8, 8), (8, 1, 1)): cv.drawPath(P, pt(c, a*k, w, b, skia.BlendMode.kPlus if b > 5 else None))
def halo(cv, x, y, r, c, a=1.): cv.drawCircle(x, y, r, skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(c, a), col(c, a*.45), col(c, 0)], [0, .4, 1])))
def puffs(cv, L, cs, seed=1, ol='#1b0e0a'):
    """hajmli bulut: har doiraga yorug' tepadan, soya pastdan"""
    for i, (x, y, r) in enumerate(L):
        q = cat([(x+r*(1+.14*rnd(j, seed+i))*math.cos(j*.524+rnd(i, 2)), y+r*(1+.14*rnd(j, seed+i))*math.sin(j*.524+rnd(i, 2))) for j in range(12)], n=4)
        cv.drawPath(sp(q), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x-r*.3, y-r*.45), r*1.75, [col(c) for c in cs], None)))
        cv.save(); cv.clipPath(sp(q), True); ANC[:] = x, y; grain(cv, ol, .16, .012, .012, seed+i, 4); cv.restore(); ink(cv, q[:len(q)//2+6], 2.4, ol, .35)
def mount(cv, base, amp, c, seed, snow=None, edge='#15202e'):
    X = np.linspace(-20, 1100, 90); Y = base-amp*np.array([.6*abs(math.sin(x*.0068+seed))+.28*abs(math.sin(x*.021+seed*3))+.12*rnd(int(x), seed) for x in X])
    P = np.vstack([np.c_[X, Y], [(1100, base+600), (-20, base+600)]]); cv.drawPath(sp(P), pt(c))
    if snow:
        for i in range(2, 88):
            if Y[i] < Y[i-1] and Y[i] <= Y[i+1]: cv.drawPath(sp([(X[i], Y[i]), (X[i]-38, Y[i]+46), (X[i]-12, Y[i]+34), (X[i]+6, Y[i]+56), (X[i]+18, Y[i]+32), (X[i]+42, Y[i]+44)]), pt(snow))
    ink(cv, np.c_[X, Y], 3, edge, .8)
def sub_(cv, s, y=1425, hi=()):
    w = s.split(); lines = [' '.join(w[:(len(w)+1)//2]), ' '.join(w[(len(w)+1)//2:])] if len(s) > 22 else [s]
    f = font(900, 66)
    for i, L in enumerate(lines):
        x = 540-f.measureText(L)/2
        for word in L.split(): cv.drawString(word, x, y+i*84, f, pt('#10131c', 1, 16)); cv.drawString(word, x, y+i*84, f, pt('#ffd23f' if word.strip('?!,.') in hi else '#ffffff')); x += f.measureText(word+' ')
def label(cv, s, x, y, tx, ty, size=56):
    ink(cv, [(x, y), (tx, ty)], 6, '#10131c'); ink(cv, [(x, y), (tx, ty)], 3, '#fff3c4'); cv.drawCircle(tx, ty, 11, pt('#10131c')); cv.drawCircle(tx, ty, 6, pt('#ffe27a'))
    text(cv, s, x, y-14, size, '#fff3c4', 900, out='#10131c', ow=14)
def debris_(cv, x, y, s=1., seed=3, q=.22): debris(cv, x, y, q, s, 22, seed)
def disk(cv, x, y, r, C, k=0., ol=3.5, **q): plate(cv, [(x+r*math.cos(a), y+r*math.sin(a)) for a in np.linspace(0, 6.283, 48)[:-1]], C, k, ol=ol, **q)
def box(cv, x0, y0, x1, y1, C, k=0., ch=12, **q): plate(cv, [(x0+ch, y0), (x1-ch, y0), (x1, y0+ch), (x1, y1-ch), (x1-ch, y1), (x0+ch, y1), (x0, y1-ch), (x0, y0+ch)], C, k, **{'ol': 3.5, 'wear': .4, **q})
def cyl(cv, x0, x1, y, r, C, **q):
    """gorizontal silindr"""
    pts_ = [(x0, y-r), (x1, y-r), (x1, y+r), (x0, y+r)]
    cv.save(); cv.clipPath(sp(pts_), True); grad(cv, y-r, y+r, [C['s'], C['l'], C['h'], C['b'], C['d']], [0, .22, .32, .66, 1], (x0, y-r, x1, y+r)); ANC[:] = x0, y; grain(cv, C['d'], .2, .03, .2, 5, 3); cv.restore(); ink(cv, pts_, 4, close=True)
def speed(cv, seed, n=26, c='#ffffff', box_=(0, 300, 1080, 1250)):
    for i in range(n): x = box_[0]+(box_[2]-box_[0])*rnd(i, seed); y = box_[1]+(box_[3]-box_[1])*rnd(i, seed+1); L = 60+220*rnd(i, seed+2); cv.drawLine(x, y, x+L, y, pt(c, .15+.3*rnd(i, 7), 2+4*rnd(i, 8)))

# ================= 1. BOMBA
def nuke(cv):
    grad(cv, 0, 1250, ['#0d0a1f', '#33142f', '#8e2b22', '#e8782e', '#ffd98a'], [0, .3, .62, .86, 1]); halo(cv, 540, 690, 900, '#ffc45a', .8)
    for i in range(3): r = 430+i*150; cv.drawOval(skia.Rect.MakeLTRB(540-r, 660-r*.23, 540+r, 660+r*.23), pt('#ffe9c0', .28-.07*i, 16-4*i, 5))
    cloud(cv, [(90, 330, 300, 60), (990, 400, 260, 55), (760, 260, 220, 40)], [(0, '#2a1024'), (.6, '#7a2c28'), (1, '#e8854a')], 5, 1.3, (0, 1), None, .7, .3, 60)
    mount(cv, 1215, 200, '#3a1826', 2.1, edge='#2a0f18'); grad(cv, 1200, 1920, ['#a5481f', '#4a2014', '#120807'], rect=(0, 1205, 1080, 1920))
    halo(cv, 540, 1190, 520, '#fff0b8', .95)
    fire = [(0, '#14080d'), (.2, '#2e1016'), (.38, '#6b1d17'), (.55, '#c2431a'), (.7, '#f58a1f'), (.84, '#ffc84a'), (1, '#fff8d8')]
    base = [(540+d*(90+i*70), 1185-(14*(i % 2)), 105-i*9, 74-i*6) for i in range(6) for d in (-1, 1)]+[(540, 1175, 170, 90)]
    cloud(cv, base, fire, 11, 1.25, (-.1, -1), lambda X, Y, n: np.clip(.62-np.abs(X-540)/900+(n-.5)*.7, 0, 1), 1, .12, 62)
    stem = [(540+10*math.sin(i*1.7), 1140-i*48, 70+44*max(0, 1-i/3)+26*max(0, (i-6)/3), 60) for i in range(10)]
    cloud(cv, stem, fire, 23, .8, (-.5, -.6), lambda X, Y, n: np.clip(.72-np.abs(X-540)/190+(n-.5)*.9, 0, 1), 1, .1, 48)
    cloud(cv, [(540+d*190, 800, 110, 40) for d in (-1, -.4, .4, 1)], fire, 29, 1.1, (0, -1), lambda X, Y, n: np.clip(.34+(n-.5)*.8, 0, 1), .96, .12, 45)
    cap = [(540, 560, 260, 185), (320, 640, 145, 120), (760, 640, 145, 120), (420, 480, 170, 135), (660, 480, 170, 135), (540, 430, 190, 140), (540, 700, 230, 85), (235, 690, 80, 66), (845, 690, 80, 66)]
    cloud(cv, cap, fire, 41, 1.2, (-.3, -.9), lambda X, Y, n: np.clip(.36+.5*np.exp(-(((X-540)/230)**2+((Y-665)/105)**2))+np.clip(n-.54, 0, 1)*2.0, 0, 1), 1, .1, 84)
    halo(cv, 540, 690, 250, '#ffdf80', .35)
    for i in range(90): x = rnd(i, 1)*1080; y = 1215+rnd(i, 2)*170; cv.drawCircle(x, y, 1.5+4*rnd(i, 3), pt('#ffb45a', .65))
    sub_(cv, 'Бомбаи атомӣ чӣ тавр кор мекунад?', hi=('атомӣ',)); ilmafzo(cv)

def atom(cv):
    grad(cv, 0, 1920, ['#04121c', '#0b3140', '#06151f']); halo(cv, 540, 760, 620, '#1fd0c8', .28)
    for i in range(140): cv.drawCircle(rnd(i, 1)*1080, rnd(i, 2)*1920, 1+3*rnd(i, 3), pt('#8ff6ee', .15+.4*rnd(i, 4)))
    for k, a in enumerate((-24, 38, 96)):
        cv.save(); cv.translate(540, 760); cv.rotate(a); cv.drawOval(skia.Rect.MakeLTRB(-500, -150, 500, 150), pt('#7ff5ff', .45, 4, 1)); ex = 500*math.cos(1.2+k*2.2); ey = 150*math.sin(1.2+k*2.2); halo(cv, ex, ey, 44, '#aef7ff'); cv.drawCircle(ex, ey, 13, pt('#effeff')); cv.restore()
    P_r = dict(d='#3a0a08', s='#8c1f18', b='#d8432e', l='#f47b55', h='#ffd0b8'); N_b = dict(d='#0c1c34', s='#24477a', b='#3f74bd', l='#6fa4e6', h='#d6ecff')
    def cluster(cx, cy, n, rr, seed):
        g = R_(seed)
        for i in range(n): a = i*2.399; d = rr*math.sqrt((n-i)/n); disk(cv, cx+d*math.cos(a)+g.normal(0, 4), cy+d*math.sin(a)+g.normal(0, 4), 40, (P_r, N_b)[int(g.random() < .55)], .1, wear=0)
    halo(cv, 540, 760, 330, '#ffb347', .8); cluster(425, 690, 26, 122, 3); cluster(668, 850, 24, 112, 8)
    for i in range(16): a = i*6.283/16; ink(cv, [(548+70*math.cos(a), 770+70*math.sin(a)), (548+(150+90*rnd(i, 5))*math.cos(a), 770+(150+90*rnd(i, 5))*math.sin(a))], 9, '#fff1a8', .95)
    # ikki qo'l ikki yarmini tortadi
    st = dict(COWBOY, cloth=TANKER['cloth'])
    arm(cv, TANKER, (232, 560), 34, (20, 420), (-230, 380), 'grip', 1.5); arm(cv, TANKER, (868, 985), 214, (1060, 1130), (1300, 1180), 'grip', 1.5)
    for x, y, a in ((785, 500, -48), (290, 1030, 132), (810, 640, -10)): halo(cv, x, y, 60, '#8fd0ff', .9); disk(cv, x, y, 34, N_b, .2, wear=0); arrow(cv, x-130*math.cos(math.radians(a)), y-130*math.sin(math.radians(a)), a, 84, 16, '#ffe27a')
    label(cv, 'НЕЙТРОН', 815, 380, 790, 495); label(cv, 'ЯДРО', 300, 1190, 420, 760, 60)
    sub_(cv, 'Ядро ларзида, ду пора мешавад', hi=('ду',)); ilmafzo(cv)

# ================= 2. SAMOLYOT
AL_ = dict(d='#26313c', s='#7b8b9a', b='#c3cfda', l='#e6edf3', h='#ffffff'); BL_ = dict(d='#0c1f3a', s='#1d4478', b='#2f6fb8', l='#62a0e0', h='#cfe7ff')
def plane(cv, x, y, a, s=1., gear=True, engine=True):
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s)
    plate(cv, [(-40, -40), (-190, -205), (-120, -205), (110, -45)], AL_, -.35, ol=4)
    plate(cv, [(-400, -55), (-505, -265), (-420, -265), (-285, -62)], BL_, .1, ol=4.5)
    body = cat([(-470, -38), (-300, -74), (0, -82), (300, -78), (420, -60), (492, -14), (470, 22), (380, 62), (100, 80), (-220, 68), (-400, 22)], n=8); plate(cv, body, AL_, .25, ol=5, rough=.15, wear=0)
    cv.save(); cv.clipPath(sp(body), True); cv.drawRect(skia.Rect.MakeLTRB(-500, 16, 500, 36), pt('#2f6fb8')); cv.drawRect(skia.Rect.MakeLTRB(-500, 40, 500, 50), pt('#e0952a')); cv.restore()
    for i in range(19): wx = -300+i*33; box(cv, wx, -40, wx+19, -10, GLS, .35, 7, rough=0, wear=0, ol=2.6)
    plate(cv, cat([(382, -62), (440, -48), (470, -22), (408, -20), (378, -34)], n=4), GLS, .4, ol=3.5)
    plate(cv, [(-390, -6), (-520, 36), (-470, 40), (-300, 6)], AL_, -.05, ol=4)
    if gear:
        for gx, gy in ((300, 70), (-30, 92), (30, 92)): ink(cv, [(gx, gy), (gx, gy+66)], 12, '#20252c'); disk(cv, gx, gy+78, 30, BLK, .2); disk(cv, gx, gy+78, 12, AL_, 0)
    plate(cv, [(-60, 12), (110, 16), (-150, 190), (-235, 188)], AL_, .05, ol=5); ink(cv, [(-90, 80), (40, 50)], 3); ink(cv, [(-160, 140), (-60, 118)], 3)
    plate(cv, [(-228, 186), (-236, 140), (-214, 142), (-200, 184)], BL_, .3, ol=3.5)
    if engine: nacelle(cv, -10, 122)
    cv.restore()
def nacelle(cv, x, y, s=1., cut=False, spin=.3):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    plate(cv, cat([(-84, -44), (30, -58), (86, -50), (96, 0), (86, 50), (30, 56), (-84, 36)], n=6), BL_, .2, ol=5, rough=.2)
    disk(cv, 86, 0, 1, BLK); plate(cv, cat([(78, -50), (102, -30), (104, 30), (78, 50), (64, 0)], n=6), AL_, .5, ol=4); plate(cv, cat([(82, -36), (94, -20), (95, 20), (82, 36), (74, 0)], n=6), BLK, 0, ol=2)
    for i in range(7): t = -30+i*10+spin*9; ink(cv, [(84, 0), (84+8*math.cos(t), t)], 3.4, '#aab6c2')
    box(cv, -116, -24, -84, 22, ST_, 0); ink(cv, [(-40, -50), (-40, 42)], 3); ink(cv, [(34, -56), (34, 54)], 3); [bolt2(cv, bx_, by_, 4) for bx_ in (-32, 26) for by_ in (-42, 40)]
    cv.restore()
def sky_day(cv, top='#2566b8'):
    grad(cv, 0, 1300, [top, '#66b3e8', '#c8ecf6', '#fdf0c8'], [0, .45, .8, 1])
def clouds(cv, L, seed, a=1.):
    for k, (x, y, r) in enumerate(L):
        cloud(cv, [(x, y, r*1.7, r*.55), (x-r*.55, y-r*.3, r*.8, r*.65), (x+r*.35, y-r*.5, r*.95, r*.85)], [(0, '#8fb0d6'), (.45, '#d3e6f6'), (.75, '#ffffff'), (1, '#ffffff')], seed+k*7, .85, (-.4, -.9), None, a*.97, .2, 42)

def takeoff(cv):
    sky_day(cv); halo(cv, 880, 420, 330, '#fff3b0', .95); clouds(cv, [(170, 420, 90), (860, 600, 70), (420, 300, 55)], 3)
    mount(cv, 1150, 190, '#6f93b4', 5.2, '#f5fbff'); mount(cv, 1205, 90, '#4d7a5a', 1.3); grad(cv, 1200, 1920, ['#74915a', '#55703f', '#2c3a22'], rect=(0, 1200, 1080, 1920))
    plate(cv, [(-40, 1240), (1120, 1200), (1120, 1420), (-40, 1560)], dict(d='#15171a', s='#30343a', b='#4b515a', l='#6b727c', h='#b9c0c8'), 0, ol=4, wear=0)
    for i in range(9): x = 30+i*135; plate(cv, [(x, 1352-i*5), (x+80, 1349-i*5), (x+78, 1363-i*5), (x-2, 1366-i*5)], dict(d='#7a6a20', s='#c9a92c', b='#f2d24a', l='#ffe680', h='#fff4b8'), .2, ol=0, wear=0)
    cloud(cv, [(60, 1150, 180, 110), (230, 1180, 190, 85), (390, 1215, 150, 55), (-20, 1060, 140, 100)], [(0, '#8d8577'), (.5, '#cfc7b6'), (1, '#fbf6ea')], 61, 1.3, (-.3, -.9), None, .93, .25, 55)
    cv.drawOval(skia.Rect.MakeLTRB(250, 1265, 900, 1320), pt('#0c0e12', .35, 0, 14))
    for i in range(30): x = 40+rnd(i, 1)*420; y = 780+rnd(i, 2)*420; cv.drawLine(x, y+(540-x)*.28, x+150, y+(540-x)*.28-42, pt('#ffffff', .5, 3+3*rnd(i, 3)))
    for d in (0, 14): P = [(110+i*30, 1085-i*8.4+d+8*math.sin(i*1.3)) for i in range(9)]; ink(cv, P, 15-d*.5, '#ffe9b0', .55)
    plane(cv, 560, 800, -17, 1.02)
    sub_(cv, 'Самолёт чӣ тавр мепарад?', hi=('мепарад',)); ilmafzo(cv)

def engine_out(cv):
    sky_day(cv, '#1d4f91'); clouds(cv, [(880, 420, 80), (190, 340, 60)], 11)
    grad(cv, 1210, 1920, ['#8d949c', '#5f666f', '#2e333a'], rect=(0, 1210, 1080, 1920))
    for i in range(12): cv.drawLine(540+(i-6)*70, 1210, 540+(i-6)*260, 1920, pt('#3a4048', .5, 3))
    cv.save(); cv.translate(0, 0)
    plane(cv, 500, 590, -2, 1.12, gear=True, engine=False)
    cv.restore()
    for k, (a_, b_) in enumerate((([(452, 700), (428, 760), (455, 830)], 0), ([(486, 702), (520, 770), (505, 850)], 1))): c = cat(a_, False, 12); ink(cv, c, 9, '#15161a', v=0); ink(cv, c, 5, ('#e0952a', '#d8432e')[k], v=0); halo(cv, *a_[-1], 36, '#ffe27a', .9)
    claw(cv, 560, 892, 1.25, .35, 0)
    cv.save(); cv.translate(560, 1010); cv.rotate(-7); cv.scale(2.15, 2.15); glow(cv, cat([(-118, -48), (30, -64), (92, -56), (108, 0), (92, 56), (30, 62), (-118, 42)], n=6), k=.85); nacelle(cv, 0, 0); cv.restore()
    debris_(cv, 470, 770, 1.15, 5); debris_(cv, 640, 800, .7, 9, .5)
    for x in (300, 830): arrow(cv, x, 940, 90, 130, 24, '#ffe27a')
    label(cv, 'ДВИГАТЕЛ', 790, 1235, 690, 1070, 62)
    sub_(cv, 'Аввал двигател', hi=('двигател',)); ilmafzo(cv)

# ================= 3. SUV OSTI KEMASI
HU = dict(d='#05070a', s='#11161c', b='#252d36', l='#46525f', h='#9db0c2')
def sea(cv, surf=None):
    grad(cv, 0, 1920, ['#2f9fc4', '#0e5f8a', '#062f52', '#02101f'], [0, .28, .65, 1])
    for i in range(9): x = 60+i*130+40*rnd(i, 2); cv.drawPath(sp([(x, -20), (x+50+40*rnd(i, 3), -20), (x-120, 1350), (x-330, 1350)]), pt('#bff3ff', .06+.05*rnd(i, 4), 0, 16))
    for i in range(220): cv.drawCircle(rnd(i, 1)*1080, rnd(i, 2)*1920, 1+2.4*rnd(i, 3), pt('#cdeeff', .1+.3*rnd(i, 4)))
def bubble(cv, x, y, r): cv.drawCircle(x, y, r, pt('#d8f6ff', .18)); cv.drawCircle(x, y, r, pt('#eafcff', .85, max(1.5, r*.11))); cv.drawCircle(x-r*.35, y-r*.38, r*.24, pt('#ffffff', .95))
def sail(cv):
    plate(cv, cat([(-80, -96), (-60, -205), (-30, -222), (110, -222), (135, -200), (160, -96)], n=4), HU, .25, ol=5, rough=.35)
    for i, (mx, h) in enumerate(((0, 130), (42, 100), (82, 70))): ink(cv, [(mx, -222), (mx, -222-h)], 11, '#0b0f14'); box(cv, mx-9, -222-h-22, mx+15, -222-h, ST_, .2, 6)
    plate(cv, [(-40, -150), (-160, -140), (-160, -122), (-36, -122)], HU, .45, ol=3.5)
def subm(cv, x, y, a=0., s=1., prop=True, cutaway=False):
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s)
    hull_ = cat([(-500, -12), (-420, -52), (-250, -96), (150, -104), (380, -90), (472, -52), (496, 0), (470, 56), (370, 92), (100, 104), (-250, 90), (-430, 40)], n=8)
    sail(cv); plate(cv, [(-400, -30), (-470, -150), (-420, -150), (-330, -48)], HU, .15, ol=4); plate(cv, [(-400, 30), (-470, 140), (-420, 140), (-330, 48)], HU, -.2, ol=4)
    plate(cv, hull_, HU, .15, ol=5, rough=.45, wear=.3)
    if cutaway:
        inner = cat([(-300, -66), (-100, -76), (250, -74), (360, -50), (390, 0), (360, 52), (250, 72), (-100, 76), (-300, 62), (-340, 0)], n=8)
        cv.save(); cv.clipPath(sp(inner), True); grad(cv, -76, 76, ['#e8dcb8', '#b7a47c', '#6d5d40'], rect=(-350, -80, 400, 80))
        for bx_ in (-190, -40, 110, 260): ink(cv, [(bx_, -80), (bx_, 80)], 8, '#4a4434')
        for i in range(8): box(cv, -28+i*17, 24, -15+i*17, 70, dict(d='#0d2a18', s='#1f5c34', b='#35a058', l='#6fd090', h='#d8ffe4'), .2, 3, ol=2)
        cyl(cv, -180, -60, 34, 30, dict(d='#3a2206', s='#8a5510', b='#d8921e', l='#f4b944', h='#ffe7a0'))
        for mx, my in ((140, 40), (200, 40), (300, 34)): disk(cv, mx, my-34, 13, dict(d='#4a2412', s='#8f5230', b='#c98a5a', l='#e6b283', h='#ffe0bd'), .2, 2.5, wear=0); box(cv, mx-17, my-20, mx+17, my+30, BL_, 0, 9, ol=2.5)
        cv.restore(); ink(cv, inner, 9, '#d8921e', close=True); ink(cv, inner, 3, close=True)
    else:
        for i in range(-3, 5): ink(cv, [(i*100, -92), (i*100, 92)], 2, '#0a0e13', .8)
        for i in range(34): bolt2(cv, -400+i*25, 62, 2.6, HU)
        ink(cv, [(-440, 6), (480, 6)], 3, '#0a0e13')
    plate(cv, [(330, 10), (410, 40), (400, 54), (318, 28)], HU, .5, ol=3.5)
    if prop: screw(cv, -520, 0, 1.)
    cv.restore()
def screw(cv, x, y, s):
    BR_ = dict(d='#3a2508', s='#7d5a1a', b='#b98d34', l='#e9c56a', h='#fff4c4'); cv.save(); cv.translate(x, y); cv.scale(s, s)
    ink(cv, [(0, 0), (48, 0)], 20, '#2a3038')
    for i in range(7): a = i*360/7+14; cv.save(); cv.scale(.62, 1); cv.rotate(a); plate(cv, cat([(0, -10), (30, -50), (20, -108), (-18, -124), (-36, -86), (-18, -36)], n=6), BR_, .35*math.cos(math.radians(a)), ol=3.5, rough=.2, wear=0); cv.restore()
    disk(cv, 0, 0, 24, BR_, .3); disk(cv, -4, 0, 10, ST_, .3); cv.restore()

def dive(cv):
    sea(cv)
    X = np.linspace(-20, 1100, 80); Y = 300+22*np.sin(X*.02)+10*np.sin(X*.057); cv.drawPath(sp(np.vstack([[(-20, -20)], np.c_[X, Y], [(1100, -20)]])), skia.Paint(Shader=lg((0, 0), (0, 320), ['#ffd9a0', '#ff9a62', '#7a5a8a']))); ink(cv, np.c_[X, Y], 12, '#e8fbff', .9)
    clouds(cv, [(230, 150, 60), (820, 110, 80)], 31)
    mount(cv, 1700, 260, '#04182a', 3.3, edge='#0a2a44')
    subm(cv, 560, 800, -17, .96)
    g = R_(12)
    for i in range(110): u = g.random(); bubble(cv, 80+u*430+g.normal(0, 26), 940-u*120-abs(g.normal(0, 190*(1-u*.6))), 4+g.random()**3*26)
    for i in range(46): bubble(cv, 420+g.random()*520, 330+g.random()*330, 3+g.random()**2*15)
    for x in (320, 780): arrow(cv, x, 1040, 90, 150, 26, '#ffe27a')
    sub_(cv, 'Киштии зериобӣ чӣ тавр кор мекунад?', hi=('зериобӣ',)); ilmafzo(cv)

def screw_out(cv):
    sea(cv); halo(cv, 420, 800, 520, '#5ad0e8', .25)
    subm(cv, 600, 560, -3, .9, prop=False, cutaway=True)
    ink(cv, [(150, 562), (128, 575)], 16, '#c8d4e0'); halo(cv, 130, 576, 60, '#ffe27a')
    st = dict(SOLDIER)
    cv.save(); cv.translate(420, 1000); cv.rotate(-12); cv.scale(1.55, 1.55); glow(cv, [(96*math.cos(a), 132*math.sin(a)) for a in np.linspace(0, 6.283, 30)], k=.8); screw(cv, 0, 0, 1.); cv.restore()
    arm(cv, SOLDIER, (625, 1030), 184, (860, 1150), (1180, 1030), 'grip', 1.85)
    debris_(cv, 190, 600, 1.1, 14); [bubble(cv, 140+rnd(i, 1)*330, 590+rnd(i, 2)*260, 4+18*rnd(i, 3)**2) for i in range(36)]
    arrow(cv, 260, 700, 55, 190, 26, '#ffe27a')
    label(cv, 'ВИНТ', 190, 1240, 330, 1110, 66); label(cv, '«ПРОЧНЫЙ КОРПУС»', 650, 335, 640, 500, 46)
    sub_(cv, 'Электродвигатель бесадо винтро мегардонад', hi=('винтро',)); ilmafzo(cv)

# ================= 4. MASHINA
CR_ = dict(d='#2a0508', s='#74101a', b='#c3202c', l='#ee4a48', h='#ffd0c8')
def wheel_(cv, x, y, r, spin=0.):
    disk(cv, x, y, r, BLK, .15, 5, rough=.6); disk(cv, x, y, r*.66, ST_, .45, 4)
    for i in range(7): a = spin+i*6.283/7; plate(cv, [(x+r*.14*math.cos(a-1.2), y+r*.14*math.sin(a-1.2)), (x+r*.58*math.cos(a-.13), y+r*.58*math.sin(a-.13)), (x+r*.58*math.cos(a+.13), y+r*.58*math.sin(a+.13)), (x+r*.14*math.cos(a+1.2), y+r*.14*math.sin(a+1.2))], CR, .1, ol=2.5, rough=0, wear=0)
    disk(cv, x, y, r*.17, ST_, 0); [bolt2(cv, x+r*.1*math.cos(i*1.257), y+r*.1*math.sin(i*1.257), r*.028) for i in range(5)]
def car(cv, x, y, s=1., a=0., rear=True, hood=False):
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s)
    body = cat([(-470, 40), (-478, -40), (-420, -80), (-300, -96), (-150, -190), (40, -205), (170, -170), (260, -92), (420, -68), (486, -24), (490, 56), (440, 80), (380, 80), (366, 10), (320, -28), (262, -28), (216, 10), (204, 82), (-204, 82), (-218, 12), (-264, -26), (-322, -26), (-368, 12), (-382, 80), (-450, 76)], n=5)
    cv.drawPath(sp(cat([(-372, 78), (-362, 8), (-292, -34), (-222, 8), (-210, 78)], n=6)), pt('#0a0c10')); cv.drawPath(sp(cat([(210, 78), (222, 8), (292, -34), (362, 8), (374, 78)], n=6)), pt('#0a0c10'))
    plate(cv, body, CR_, .2, ol=5.5, rough=.12, wear=0)
    for w in ([(-258, -92), (-140, -172), (-42, -180), (-40, -96)], [(-14, -96), (-18, -182), (60, -184), (148, -158), (218, -92)]): plate(cv, w, GLS, .35, ol=4.5, rough=0, wear=0); ink(cv, [(w[0][0]+40, -100), (w[0][0]+100, -168)], 9, '#e8fbff', .5)
    ink(cv, [(-30, -92), (-22, 62)], 4); ink(cv, [(212, -90), (196, 62)], 4); box(cv, -12, -64, 56, -46, ST_, .5, 8); ink(cv, cat([(-470, -16), (-200, -42), (200, -44), (482, -10)], n=10), 4, '#ffb0a8', .8)
    plate(cv, cat([(430, -52), (484, -26), (486, -4), (428, -20)], n=4), dict(d='#5a4a10', s='#d8b830', b='#ffe25a', l='#fff29a', h='#ffffff'), .3, ol=4)
    box(cv, -480, -48, -446, -6, CR, .5, 8); box(cv, 150, -74, 200, -46, CR_, -.2, 10)
    if rear: wheel_(cv, -293, 76, 90, .5)
    wheel_(cv, 291, 76, 90, .2); cv.restore()
def city(cv):
    grad(cv, 0, 1180, ['#241446', '#7a2a6c', '#f26a4a', '#ffd07a'], [0, .42, .8, 1]); halo(cv, 560, 1000, 520, '#ffe8a0', .9); disk(cv, 560, 1010, 130, dict(d='#c2461f', s='#ff9a3c', b='#ffc24a', l='#ffe27a', h='#fff6c8'), .3, 0, wear=0, rough=0)
    mount(cv, 1110, 200, '#4a2458', 4.4, edge='#2a1238')
    for i in range(14):
        x = i*84-20; h = 90+230*rnd(i, 3); box(cv, x, 1150-h, x+70, 1160, dict(d='#140a24', s='#1f1234', b='#2e1c48', l='#47305f', h='#8a6aa0'), 0, 4, ol=2.5, wear=0, rough=0)
        for j in range(int(h/34)):
            for k in range(3):
                if rnd(i*7+j, k) > .55: cv.drawRect(skia.Rect.MakeXYWH(x+10+k*20, 1165-h+j*32, 9, 13), pt('#ffd27a', .9))
    grad(cv, 1150, 1920, ['#4a3040', '#24202c', '#0c0c12'], rect=(0, 1150, 1080, 1920))

def drift(cv):
    city(cv)
    for i in range(3):
        c = cat([(-60, 1330+i*46), (260, 1350+i*30), (520, 1260+i*18), (700, 1140+i*8)], False, 16); ink(cv, c, 26, '#08080c', .85, v=.1)
    speed(cv, 9, 30, '#ffd9a0', (0, 700, 620, 1200))
    cloud(cv, [(190, 1060, 250, 130), (60, 950, 170, 140), (320, 1105, 170, 75), (20, 1120, 190, 110)], [(0, '#4a3358'), (.45, '#a48aa8'), (.75, '#e6d3dc'), (1, '#fff6f4')], 71, 1.4, (.5, -.85), None, .95, .28, 62)
    cv.drawOval(skia.Rect.MakeLTRB(170, 1090, 1010, 1180), pt('#050408', .55, 0, 16))
    car(cv, 590, 985, .88, -6)
    for i in range(34): x = 345-rnd(i, 4)**2*330; y = 1092-rnd(i, 5)*90*(1-(345-x)/400); cv.drawLine(x, y, x+16+22*rnd(i, 6), y+5, pt('#ffd27a', .95, 2+3*rnd(i, 7)))
    halo(cv, 1010, 990, 150, '#fff2a0', .8)
    for i in range(24): x = rnd(i, 1)*700; y = 1060+rnd(i, 2)*200; disk(cv, x, y, 3+7*rnd(i, 3), ST_, -.3, 1.5, wear=0, rough=0)
    sub_(cv, 'Мошин чӣ тавр кор мекунад?', hi=('Мошин',)); ilmafzo(cv)

def wheel_out(cv):
    grad(cv, 0, 1920, ['#2b323c', '#4a535f', '#1b1f26']); halo(cv, 540, 560, 700, '#ffe9b8', .35)
    for i in range(9): ink(cv, [(i*135, 0), (i*135, 1180)], 3, '#1a1f26', .6)
    for j in range(8): ink(cv, [(0, 240+j*130), (1080, 240+j*130)], 3, '#1a1f26', .6)
    grad(cv, 1190, 1920, ['#777f88', '#454b54', '#1c1f25'], rect=(0, 1190, 1080, 1920))
    for x in (250, 830): box(cv, x-34, 800, x+34, 1200, dict(d='#3a2206', s='#8a5510', b='#d8921e', l='#f4b944', h='#ffe7a0'), 0); box(cv, x-80, 780, x+80, 812, BLK, .2)
    car(cv, 540, 660, .98, 0, rear=False)
    disk(cv, 253, 735, 46, ST_, -.1, 4); disk(cv, 253, 735, 22, BLK, .2); [bolt2(cv, 253+32*math.cos(i*1.257), 735+32*math.sin(i*1.257), 6) for i in range(5)]
    cv.save(); cv.translate(560, 1035); cv.rotate(8); glow(cv, [(172*math.cos(a), 172*math.sin(a)) for a in np.linspace(0, 6.283, 40)]); wheel_(cv, 0, 0, 162, .9); cv.restore()
    st = dict(TANKER, cloth=COWBOY['cloth'])
    arm(cv, COWBOY, (810, 1015), 180, (1000, 1190), (1260, 1100), 'grip', 1.75)
    for i, (x, y) in enumerate(((330, 820), (385, 930), (300, 870), (420, 790), (345, 1000))): cv.save(); cv.translate(x, y); cv.rotate(i*47); plate(cv, [(22*math.cos(u), 22*math.sin(u)) for u in np.arange(0, 6.2, 1.047)], ST_, .4, ol=3); disk(cv, 0, 0, 9, BLK, 0, 2, wear=0); cv.restore()
    arrow(cv, 330, 760, 40, 180, 28, '#ffe27a')
    label(cv, 'ЧАРХ', 250, 1185, 440, 1100, 66)
    sub_(cv, 'Мошин чор чарх дорад', hi=('чарх',)); ilmafzo(cv)

ALL = dict(bomba1=nuke, bomba2=atom, samolyot1=takeoff, samolyot2=engine_out, qayiq1=dive, qayiq2=screw_out, mashina1=drift, mashina2=wheel_out)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); s = skia.Surface(1080, 1920); cv = s.getCanvas()
    for i, n in enumerate(sys.argv[2:] or ALL):
        cv.resetMatrix(); cv.clear(skia.ColorBLACK); cv.save(); ALL[n](cv); cv.restore()
        cv2.imwrite(f'{out}/{n}.jpg', post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0), [1, 93]); print(n)
    fs = [cv2.imread(f'{out}/{n}.jpg') for n in ALL if os.path.exists(f'{out}/{n}.jpg')]
    if len(fs) == 8: g = [cv2.copyMakeBorder(cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA), 8, 8, 8, 8, 0, value=(20, 20, 20)) for f in fs]; cv2.imwrite(f'{out}/jamlanma.jpg', np.vstack([np.hstack(g[i:i+4]) for i in (0, 4)]), [1, 90])
