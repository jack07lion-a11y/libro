"""4 mavzu x 3 kadr: obyektning o'zi -> simulyatsiya -> mos asbob bilan qism olish. python3 frames2.py papka [nom...]"""
from frames import *
from toon import *
from shapely.geometry import Polygon
from frames import box, disk, cyl, label, grad, halo, glow
def smooth_(P): return cat(P, n=8)

def label(cv, s, x, y, tx, ty, size=56):
    y0 = y-size*.95 if ty < y-size else y+4
    ink(cv, [(x, y0), (tx, ty)], 6, '#10131c'); ink(cv, [(x, y0), (tx, ty)], 3, '#fff3c4'); cv.drawCircle(tx, ty, 11, pt('#10131c')); cv.drawCircle(tx, ty, 6, pt('#ffe27a'))
    text(cv, s, x, y-10, size, '#fff3c4', 900, out='#10131c', ow=14)

# ===================== asboblar
def tweezers(cv, x, y, a, s=1., op=16):
    """ingichka pinset: (x,y) - uchi, a - dasta yo'nalishi (gradus)"""
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s)
    for k in (-1, 1):
        q = [(0, k*op*.5), (70, k*(op*.5+9)), (230, k*(op+30)), (430, k*(op+38)), (560, k*12), (560, k*2), (430, k*(op+18)), (230, k*(op+14)), (70, k*(op*.5+1))]
        cv.drawPath(sp(q), pt('#05070a', .35, 0, 12)); plate(cv, q, ST_, .55 if k < 0 else .15, ol=2.6, rough=.15, wear=0); ink(cv, [(16, k*(op*.5+1)), (225, k*(op+19)), (420, k*(op+25))], 2.4, '#ffffff', .8)
        for i in range(9): ink(cv, [(250+i*17, k*(op+19)), (258+i*17, k*(op+31))], 2.6, '#14181c')
    box(cv, 552, -20, 610, 20, ST_, .2, 8); cv.restore()
def wrench(cv, x, y, s=1.):
    """pnevmatik gayka burag'ich, (x,y) - kallagi"""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    hose = cat([(270, 130), (330, 260), (470, 300), (640, 250)], False, 14); ink(cv, hose, 30, v=0); ink(cv, hose, 22, BLK['b'], v=0); ink(cv, hose+[-4, -5], 5, BLK['h'], .7, v=0)
    cyl(cv, -10, 30, 0, 26, ST_); cyl(cv, 24, 70, 0, 40, BLK); cyl(cv, 66, 250, 0, 62, YE); cyl(cv, 246, 292, 0, 50, BLK)
    plate(cv, [(150, 48), (236, 52), (300, 190), (226, 204)], BLK, .15, ol=4); plate(cv, [(166, 70), (184, 70), (200, 116), (182, 120)], CR_, .2, ol=3)
    for i in range(6): ink(cv, [(92+i*15, -40), (92+i*15, -8)], 4, '#3a2206')
    bolt2(cv, 214, 26, 9); cv.restore()
def cradle(cv, cx, cz, ytop, h=1.):
    """pastdan keladigan ko'targich: yuk yotqiziladigan egar, gidravlika, g'ildiraklar"""
    for dz in (-52, 52):
        for dx in (-85, 85): seg(cv, (cx+dx, 12, cz+dz-7), (cx+dx, 12, cz+dz+7), 12, BLK)
        slab(cv, [(cx-105, 30, cz+dz-9), (cx+105, 30, cz+dz-9), (cx+105, 30, cz+dz+9), (cx-105, 30, cz+dz+9)], YE, 0, 12)
    for dx in (-70, 70):
        line3(cv, [(cx+dx, 30, cz), (cx-dx, ytop-14, cz)], 16); line3(cv, [(cx+dx, 30, cz), (cx-dx, ytop-14, cz)], 10, YE['b'])
    seg(cv, (cx, 30, cz+22), (cx, ytop*.55, cz+22), 9, CR); seg(cv, (cx, ytop*.5, cz+22), (cx, ytop-14, cz+22), 5, ST_)
    for dx in (-72, 72): slab(cv, [(cx+dx-13, ytop+14, cz-48), (cx+dx+13, ytop+14, cz-48), (cx+dx+13, ytop+14, cz+48), (cx+dx-13, ytop+14, cz+48)], BLK, .3, 12)
    slab(cv, [(cx-95, ytop-2, cz-40), (cx+95, ytop-2, cz-40), (cx+95, ytop-2, cz+40), (cx-95, ytop-2, cz+40)], YE, .2, 12)

# ===================== 1. BOMBA
KH = dict(d='#2b2108', s='#66500f', b='#a9861f', l='#cfae3c', h='#fff0a8'); DK = dict(d='#0c0e0c', s='#1c221c', b='#313a2e', l='#4c5846', h='#9aa88c')
BPROF = [(-185, 3), (-183, 34), (-150, 52), (-105, 88), (-50, 118), (20, 126), (85, 112), (135, 80), (166, 42), (176, 3)]
def bomb(cv, M):
    body = Surf(rev(BPROF), 64, 60, KH, M, col_=lambda u, v: BLK if .47 < u < .53 else KH)
    # dumidagi quti-pat
    def fins(front):
        for ang in (45, 135, 225, 315):
            a = math.radians(ang); d = np.array([0, math.cos(a), math.sin(a)]); n = np.array([0, -math.sin(a), math.cos(a)])
            if (d[2] > 0) != front: continue
            slab(cv, [(-168, *(d*42)[1:]), (-250, *(d*92)[1:]), (-305, *(d*92)[1:]), (-262, *(d*40)[1:])], DK, .25, 7, M, down=n)
        for x0 in (-255, -305):
            if front:
                for ang in (45, 135, 225, 315):
                    a, b = math.radians(ang), math.radians(ang+90); p = (x0, 92*math.cos(a), 92*math.sin(a)); q = (x0, 92*math.cos(b), 92*math.sin(b)); line3(cv, [p, q], 13, M=M); line3(cv, [p, q], 8, DK['l'], M=M)
    fins(False); seg(cv, (-265, 0, 0), (-180, 0, 0), 30, DK, M); body.draw(cv, 3.8)
    for u in (.12, .25, .36, .47, .53, .66, .80, .9): body.line(cv, u=u, w=2.4, rivet=20 if u in (.25, .36, .66, .8) else 0)
    for v in (.06, .24, .42, .9): body.line(cv, v=v, a0=.08, a1=.94, w=2.0, rivet=24)
    with R.at(M):
        for x, t in ((-40, .16), (10, .16), (60, .2), (-15, .31)):
            a = t*6.283; r = float(np.interp(x, [p[0] for p in BPROF], [p[1] for p in BPROF])); p = (x, r*math.cos(a)*1.01, r*math.sin(a)*1.01); bolt(cv, p, 'z', 7, ST_)
    fins(True)
def stand(cv, M=None):
    for x in (-75, 80):
        slab(cv, [(x-18, 36, -110), (x+18, 36, -110), (x+18, 36, 110), (x-18, 36, 110)], ST_, 0, 36)
        for z in (-92, 92): seg(cv, (x, 8, z-10), (x, 8, z+10), 17, BLK)
    for z in (-95, 95): seg(cv, (-110, 30, z), (115, 30, z), 9, YE)
    for x in (-75, 80): slab(cv, [(x-16, 70, -62), (x+16, 70, -62), (x+16, 58, 62), (x-16, 58, 62)], BLK, .25, 30)
def hangar(cv):
    grad(cv, 0, 1150, ['#10161f', '#26313f', '#4c5867'])
    for i in range(7):
        r = 250+i*150; cv.drawOval(skia.Rect.MakeLTRB(540-r, 200-r*.62, 540+r, 200+r*1.5), pt('#0a0f16', .7, 26)); cv.drawOval(skia.Rect.MakeLTRB(540-r, 190-r*.62, 540+r, 190+r*1.5), pt('#5d6b7c', .45, 7))
    grad(cv, 1000, 1920, ['#5b5f66', '#33363c', '#111215'], rect=(0, 1000, 1080, 1920))
    for i in range(13): cv.drawLine(540+(i-6)*55, 1000, 540+(i-6)*300, 1920, pt('#23262b', .6, 3))
    halo(cv, 540, 120, 620, '#fff0c0', .55); cv.drawPath(sp([(440, -20), (640, -20), (1000, 1200), (80, 1200)]), pt('#fff4cc', .07, 0, 30)); box(cv, 470, -30, 610, 60, BLK, .2)
def bomb_show(cv):
    hangar(cv); view(38, 330, 1.95, (-40, 110, 0), (530, 800)); ground_shadow(cv, -30, 0, 250, 130); stand(cv); bomb(cv, Mt(0, 190, 0))
    text(cv, 'БОМБАИ АТОМӢ', 540, 345, 92, '#ffd23f', 900, out='#10131c', ow=20)
    sub_(cv, 'Бомбаи атомӣ чӣ тавр кор мекунад?', hi=('атомӣ',)); ilmafzo(cv)
def bomb_tool(cv):
    grad(cv, 0, 1920, ['#04121c', '#0b3140', '#06151f']); halo(cv, 500, 800, 600, '#1fd0c8', .3)
    for i in range(130): cv.drawCircle(rnd(i, 1)*1080, rnd(i, 2)*1920, 1+3*rnd(i, 3), pt('#8ff6ee', .12+.35*rnd(i, 4)))
    P_r = dict(d='#3a0a08', s='#8c1f18', b='#d8432e', l='#f47b55', h='#ffd0b8'); N_b = dict(d='#0c1c34', s='#24477a', b='#3f74bd', l='#6fa4e6', h='#d6ecff')
    def ball(x, y, r, C): cv.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x-r*.35, y-r*.4), r*1.7, [col(C['h']), col(C['l']), col(C['b']), col(C['s']), col(C['d'])], [0, .18, .42, .72, 1]))); cv.drawCircle(x, y, r, pt('#0c0e0a', .9, 3))
    for a in (-24, 36, 92):
        cv.save(); cv.translate(420, 860); cv.rotate(a); cv.drawOval(skia.Rect.MakeLTRB(-520, -170, 520, 170), pt('#7ff5ff', .28, 3)); cv.restore()
    halo(cv, 420, 860, 330, '#ffb347', .7); g = R_(5); L = [(420+d*math.cos(i*2.399)+g.normal(0, 5), 860+d*math.sin(i*2.399)+g.normal(0, 5), i) for i, d in ((i, 205*math.sqrt((i+.5)/62)) for i in range(62))]
    for x, y, i in sorted(L, key=lambda t: -(t[0]-420)**2-(t[1]-860)**2): ball(x, y, 52, (P_r, N_b)[int(g.random() < .55)])
    ball(742, 604, 56, N_b); halo(cv, 742, 604, 130, '#9fd8ff', .55); glow(cv, [(742+68*math.cos(a), 604+68*math.sin(a)) for a in np.linspace(0, 6.283, 26)], k=.9)
    for i in range(3): r = 110+i*34; q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(742-r, 604-r, 742+r, 604+r), 105, 62); cv.drawPath(q, pt('#ffe27a', .8-.22*i, 6))
    tweezers(cv, 748, 596, -44, 1.08, 76)
    label(cv, 'НЕЙТРОН', 800, 800, 752, 628, 58); label(cv, 'ЯДРОИ УРАН', 360, 1230, 390, 1010, 58)
    sub_(cv, 'Ин нейтрон аст', hi=('нейтрон',)); ilmafzo(cv)

# ===================== 2. SAMOLYOT
WH = dict(d='#27323f', s='#7d8d9e', b='#c6d2dd', l='#e9eff5', h='#ffffff'); NV = dict(d='#071730', s='#12315a', b='#1f5594', l='#3f86cc', h='#bfe0ff')
FUS = [(-335, 6), (-300, 16), (-230, 34), (-130, 47), (0, 50), (190, 50), (250, 46), (292, 34), (318, 18), (330, 3)]
def nac(cv, M, x, y, z, k=1.):
    T = M@Mt(x, y, z, k)
    s = Surf(rev([(-66, 14), (-40, 27), (0, 36), (40, 40), (66, 37)]), 24, 36, NV, T, col_=lambda u, v: WH if u > .9 else NV); s.draw(cv, 3)
    for u in (.3, .62, .9): s.line(cv, u=u, w=2.2, rivet=13)
    with R.at(T):
        def ring(r, x_=66): return R(*[(x_, r*math.cos(a), r*math.sin(a)) for a in np.linspace(0, 6.283, 40)])
        if (R.e-(T@np.r_[66, 0, 0, 1])[:3])@T[:3, 0] > 0:
            cv.drawPath(sp(ring(37)), pt(WH['l'])); ink(cv, ring(37), 3, close=True); cv.drawPath(sp(ring(30)), pt('#0a0d12'))
            for i in range(18): a = i*6.283/18; q = R(*[(64, 6*math.cos(a), 6*math.sin(a)), (62, 29*math.cos(a+.05), 29*math.sin(a+.05)), (62, 29*math.cos(a+.27), 29*math.sin(a+.27))]); cv.drawPath(sp(q), pt(tone(ST_, .35+.5*abs(math.cos(a*1.0+.7)))))
            ink(cv, ring(30), 2.4, close=True); cv.drawPath(sp(ring(9, 70)), pt(WH['l'])); ink(cv, ring(9, 70), 2.2, close=True)
    tub_ = seg(cv, (-84, 0, 0), (-60, 0, 0), 14, ST_, T)
def airliner(cv, M, engine_near=True, gear=True):
    def wing(sz, k): slab(cv, [(75, -18, sz*40), (-55, -10, sz*345), (-105, -10, sz*345), (-90, -18, sz*40)], WH, k, 11, M)
    def aft(sz, k): slab(cv, [(-240, 12, sz*25), (-318, 20, sz*130), (-345, 20, sz*130), (-305, 12, sz*25)], WH, k, 7, M)
    wing(-1, -.15); aft(-1, -.15); nac(cv, M, 20, -55, -135)
    fus = Surf(rev(FUS), 70, 52, WH, M, col_=lambda u, v: NV if .34 < v < .66 else WH, shine=.45); fus.draw(cv, 3.8, .3)
    for u in (.13, .26, .72, .86): fus.line(cv, u=u, w=1.6, a=.55, rivet=18)
    fus.line(cv, v=.335, a0=.06, a1=.97, w=6, c='#e0952a', a=1); fus.line(cv, v=.16, a0=.1, a1=.9, w=1.4, a=.4)
    def pt3(x, a, o=1.012):
        r = float(np.interp(x, [p[0] for p in FUS], [p[1] for p in FUS])); return (M@np.r_[x, r*o*math.cos(a), r*o*math.sin(a), 1])[:3]
    for i in range(30):
        x = -190+i*13.5
        if i in (9, 10): continue
        p = R(*[pt3(x+3.6+4.2*math.cos(q_), 1.29+.13*math.sin(q_)) for q_ in np.linspace(0, 6.283, 17)[:-1]]); cv.drawPath(sp(p), pt('#eaf2f8')); c_ = p.mean(0); w_ = c_+(p-c_)*.78; cv.drawPath(sp(w_), pt('#17344e')); cv.drawPath(sp(c_+(w_-c_)*.5-[1, 2]), pt('#8fd4f4', .9)); ink(cv, p, 1.1, close=True)
    for x in (-215, 215): p = R(*[pt3(x+dx, a) for dx, a in ((0, 1.02), (17, 1.02), (17, 1.75), (0, 1.75))]); ink(cv, p, 2.4, close=True)
    for a0, a1 in ((.62, 1.02), (1.1, 1.42)):
        p = R(*[pt3(x, a) for x, a in ((272, a0), (297, a0*.9), (297, a1*.95), (272, a1))]); cv.drawPath(sp(p), pt(GLS['b'])); ink(cv, p, 2.8, close=True); ink(cv, p[[0, 2]], 2, '#e8fbff', .8)
    slab(cv, [(-228, 40, 3), (-330, 150, 3), (-368, 150, 3), (-318, 22, 3)], NV, .25, 9, M, down=(0, 0, -1)); line3(cv, [(-252, 52, 4), (-345, 140, 4)], 7, '#e0952a', M=M)
    if gear:
        for gx, gz, gl in ((250, 0, 52), (-35, -48, 62), (-35, 48, 62)):
            a = (gx, -40, gz); b = (gx, -40-gl, gz); line3(cv, [a, b], 9, M=M); line3(cv, [a, b], 5, ST_['l'], M=M)
            for dz in (-11, 11): seg(cv, (gx, -44-gl, gz+dz-6), (gx, -44-gl, gz+dz+6), 17, BLK, M)
    aft(1, .15); wing(1, .2)
    for x0, z0 in ((-25, 150), (-48, 240)): line3(cv, [(x0, -7, z0), (x0-48, -7, z0+10)], 2, a=.6, M=M)
    line3(cv, [(-70, -7, 60), (-92, -6, 320)], 2.2, a=.7, M=M)
    if engine_near:
        slab(cv, [(30, -24, 134), (-30, -24, 134), (-20, -44, 134), (20, -44, 134)], WH, -.2, 6, M, down=(0, 0, 1)); nac(cv, M, 20, -55, 135)
def airfield(cv, run=True):
    grad(cv, 0, 1000, ['#1d5aa8', '#5fb0e6', '#bfe6f4', '#fdeec4']); halo(cv, 910, 330, 300, '#fff6c0', .95); clouds(cv, [(170, 440, 85), (900, 590, 60), (300, 270, 45)], 3)
    mount(cv, 1010, 170, '#6f93b4', 5.2, '#f5fbff'); mount(cv, 1050, 70, '#4d7a5a', 1.3)
    grad(cv, 1030, 1920, ['#8b9096', '#555a62', '#1f2227'], rect=(0, 1045, 1080, 1920))
def rway(cv):
    for x in range(-900, 1000, 130): p = R(*[(x, 0, -6), (x+70, 0, -6), (x+70, 0, 6), (x, 0, 6)]); cv.drawPath(sp(p), pt('#f2d24a', .95))
def plane_show(cv):
    airfield(cv); view(56, 210, 1.55, (0, 95, 0), (550, 850)); rway(cv); ground_shadow(cv, 0, 0, 330, 200, .4); airliner(cv, Mt(0, 118, 0))
    text(cv, 'САМОЛЁТ', 540, 370, 104, '#ffd23f', 900, out='#10131c', ow=20)
    sub_(cv, 'Самолёт чӣ тавр мепарад?', hi=('мепарад',)); ilmafzo(cv)
def plane_fly(cv):
    airfield(cv); view(50, 60, 1.35, (0, 190, 0), (560, 730)); rway(cv); ground_shadow(cv, -60, 0, 300, 170, .28)
    cloud(cv, [(150, 1135, 250, 105), (370, 1170, 190, 70), (-10, 1040, 170, 120)], [(0, '#8d8577'), (.5, '#cfc7b6'), (1, '#fbf6ea')], 61, 1.3, (-.3, -.9), None, .93, .25, 55)
    for i in range(34): x = 30+rnd(i, 1)*430; y = 760+rnd(i, 2)*380; cv.drawLine(x, y+90, x+170, y+20, pt('#ffffff', .45, 2+3*rnd(i, 3)))
    airliner(cv, Mt(0, 235, 0)@Mr('z', 15)@Mr('x', -7), gear=True)
    sub_(cv, 'Садҳо тонна ба осмон мебарояд', hi=('осмон',)); ilmafzo(cv)
def plane_tool(cv):
    grad(cv, 0, 1050, ['#141b26', '#2c3848', '#5a6879'])
    for i in range(10): ink(cv, [(i*125-20, 0), (i*125-20, 1050)], 5, '#1b232f', .8)
    for y in (180, 380): ink(cv, [(0, y), (1080, y)], 14, '#1b232f'); [ink(cv, [(i*125-20, y), (i*125+105, y+200)], 4, '#1b232f', .7) for i in range(9)]
    grad(cv, 1000, 1920, ['#676c74', '#3a3e45', '#141519'], rect=(0, 1000, 1080, 1920)); halo(cv, 540, 200, 700, '#fff0c8', .3)
    view(52, 200, 2.2, (25, 75, 125), (520, 820)); M = Mt(0, 165, 0); ground_shadow(cv, 20, 150, 180, 100, .5)
    airliner(cv, M, engine_near=False, gear=True)
    for k, q in enumerate(([(20, 122, 135), (4, 108, 150), (22, 92, 140)], [(-8, 122, 132), (-30, 104, 122), (-12, 90, 134)])): c = cat(R(*q), False, 14); ink(cv, c, 9, v=0); ink(cv, c, 5, ('#e0952a', '#d8432e')[k], v=0); halo(cv, *map(float, c[-1]), 26, '#ffe27a', .95)
    cradle(cv, 20, 190, 62); T = Mt(0, 165-55-6, 190-135)
    nac(cv, T, 20, -0, 135, 1.) if False else None
    nac(cv, Mt(0, 0, 0), 20, 112, 190)
    q = R(*[(20+r*math.cos(a)*1.45, 112+r*math.sin(a), 190) for r in (56,) for a in np.linspace(0, 6.283, 40)]); glow(cv, q, k=.6)
    for i in range(14): p = R(20+rnd(i, 1)*60-30, 150+rnd(i, 2)*30, 150+rnd(i, 3)*40); bolt2(cv, *p, 7)
    q = R(20, 130, 190); arrow(cv, float(q[0])-250, float(q[1])-10, 90, 120, 26, '#ffe27a')
    p = R(95, 112, 190); label(cv, 'ДВИГАТЕЛ', 800, 1240, float(p[0]), float(p[1]), 62)
    sub_(cv, 'Аввал двигател', hi=('двигател',)); ilmafzo(cv)

# ===================== 3. SUV OSTI KEMASI («Варшавянка», 636)
HL = dict(d='#04060a', s='#0e141b', b='#222b35', l='#3d4a59', h='#a9c2da'); HR = dict(d='#1a0606', s='#3d0f0c', b='#6d1f18', l='#963327', h='#e0907a')
SPR = [(-372, 4), (-340, 14), (-280, 28), (-190, 46), (-90, 52), (150, 52), (240, 50), (300, 43), (334, 28), (346, 3)]
def screw3(cv, T, spin=.2):
    BR_ = dict(d='#3a2508', s='#7d5a1a', b='#b98d34', l='#e9c56a', h='#fff4c4')
    def blade(a):
        pts_ = [(0, 9*math.cos(a), 9*math.sin(a))]
        for r, da, x in ((22, -.30, 6), (40, -.18, 7), (50, .14, 3), (42, .42, -5), (22, .42, -7), (9, .3, -3)): pts_.append((x, r*math.cos(a+da), r*math.sin(a+da)))
        p = np.array([(T@np.r_[q, 1])[:3] for q in pts_]); s = R(*p); plate(cv, s, BR_, .5*math.cos(a-.6), ol=2.6, rough=.15, wear=0); ink(cv, s[1:5], 2, BR_['h'], .7)
    order = sorted([i*6.283/7+spin for i in range(7)], key=lambda a: math.sin(a))
    for a in order: blade(a)
    seg(cv, (-12, 0, 0), (20, 0, 0), 12, BR_, T)
def submarine(cv, M, prop=True, cut=False):
    def fin(q, down, k): slab(cv, q, HL, k, 7, M, down=down)
    fin([(-285, 0, -26), (-335, 0, -88), (-362, 0, -88), (-340, 0, -16)], (0, -1, 0), -.1)
    fin([(-285, -24, 0), (-330, -80, 0), (-360, -80, 0), (-340, -14, 0)], (0, 0, 1), -.2)
    if prop: screw3(cv, M@Mt(-384, 0, 0))
    hull_ = Surf(rev(SPR), 72, 56, HL, M, col_=lambda u, v: HR if .36 < v < .64 else HL, shine=.3); hull_.draw(cv, 3.8, .7)
    if not cut:
        for u in np.linspace(.12, .9, 17): hull_.line(cv, u=float(u), w=1.3, a=.55)
        hull_.line(cv, v=.215, a0=.1, a1=.93, w=2.0, rivet=17); hull_.line(cv, v=.36, a0=.05, a1=.97, w=2.6, c='#8fa4b8', a=.6); hull_.line(cv, v=.10, a0=.2, a1=.85, w=1.4, a=.7)
        for u in (.42, .5, .58, .66, .74):
            for v in (.3, .315): hull_.line(cv, v=v, a0=u, a1=u+.03, w=4.5, n=12)
    # rubka: uzun, pog'onali
    def tower(v_h):
        def fn(u, v):
            a = v*6.283; y0, y1 = v_h; t = u; y = y0+(y1-y0)*t; L = 62-6*t; return (20+L*math.copysign(abs(math.cos(a))**.7, math.cos(a)), y, 17*(1-.25*t)*math.sin(a))
        return fn
    tw = Surf(tower((38, 108)), 10, 44, HL, M); tw.draw(cv, 3.4); tw.line(cv, u=.55, w=1.6, rivet=14)
    slab(cv, [(20+56*math.cos(a), 109, 13*math.sin(a)) for a in np.linspace(0, 6.283, 24)[:-1]], HL, .1, 3, M, ol=2.4)
    for x, h in ((42, 62), (14, 42), (-10, 30)): line3(cv, [(x, 108, 0), (x, 108+h, 0)], 7, M=M); line3(cv, [(x, 108, 0), (x, 108+h, 0)], 3.6, ST_['b'], M=M); seg(cv, (x-4, 108+h, 0), (x+7, 108+h, 0), 4.5, ST_, M)
    for x in (44, 60): p = R((M@np.r_[x, 86, 16.5, 1])[:3]); cv.drawCircle(*map(float, p), 6, pt(GLS['l'])); cv.drawCircle(*map(float, p), 6, pt('#0c0e0a', 1, 2.5))
    fin([(195, 6, 46), (165, 6, 112), (138, 6, 112), (142, 6, 46)], (0, -1, 0), .15)
    fin([(-285, 0, 26), (-335, 0, 88), (-362, 0, 88), (-340, 0, 16)], (0, -1, 0), .15)
    fin([(-285, 24, 0), (-330, 82, 0), (-360, 82, 0), (-340, 14, 0)], (0, 0, 1), .1)
    if cut: blueprint(cv, M)
    return hull_
def blueprint(cv, M):
    """kesim: bo'ylama tekislik z=0 bo'yicha, bo'limlar, jihozlar"""
    F3 = lambda pts_, o=0: R(*[(M@np.r_[x, y, o, 1])[:3] for x, y in pts_])
    X = [p[0] for p in SPR]; r = lambda x: float(np.interp(x, X, [p[1] for p in SPR]))
    xs = np.linspace(-250, 318, 60); outer = [(x, r(x)*.9) for x in xs]+[(x, -r(x)*.9) for x in xs[::-1]]; inner = [(x, r(x)*.70) for x in xs[2:-2]]+[(x, -r(x)*.70) for x in xs[2:-2][::-1]]
    o = F3(outer, 54); i_ = F3(inner, 54); cv.drawPath(sp(o), pt('#54636e')); cv.save(); cv.clipPath(sp(o), True)
    for k in range(-40, 80): cv.drawLine(k*26, 0, k*26+500, 1500, pt('#202a33', .8, 3))
    cv.restore(); ink(cv, o, 4, close=True); cv.drawPath(sp(i_), pt('#d9d2b4')); cv.save(); cv.clipPath(sp(i_), True)
    def rect_(x0, y0, x1, y1, c, w=2.2): p = F3([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 54); cv.drawPath(sp(p), pt(c)); ink(cv, p, w, close=True)
    for x in range(-240, 320, 16): ink(cv, F3([(x, -50), (x, 50)], 54), 1.2, '#8b8468', .6)
    rect_(-250, -5, 320, 0, '#7a7258', 1.6)
    for x in range(-52, 40, 11): rect_(x, -34, x+8, -7, '#35a058', 1.6); rect_(x+2, -7, x+6, -4, '#ffd23f', 1)
    rect_(-196, -22, -140, 14, '#d8921e'); [ink(cv, F3([(x, -22), (x, 14)], 54), 2, '#3a2206') for x in range(-188, -140, 9)]
    rect_(-116, -24, -68, 12, '#8f9aa0'); [rect_(x, 12, x+7, 24, '#c3202c', 1.4) for x in range(-112, -72, 11)]
    for yy, x0 in ((-30, 210), (-18, 210), (6, 214)): rect_(x0, yy, 300, yy+8, '#6b7b86', 1.6); rect_(300, yy+1, 312, yy+7, '#c3202c', 1.2)
    for x in (72, 110, 150):
        q = F3([(x, 8)], 54); s = float(np.ravel(R.f/R.z((M@np.r_[x, 8, 54, 1])[:3]))[0]); cv.drawCircle(float(q[0]), float(q[1])-s*9, s*6, pt('#c98a5a')); cv.drawCircle(float(q[0]), float(q[1])-s*9, s*6, pt('#0c0e0a', 1, 2)); rect_(x-7, -4, x+7, 10, '#2f6fb8', 1.6); rect_(x+9, -4, x+22, 4, '#54636e', 1.4)
    rect_(88, -34, 196, -26, '#8a5a30', 1.4); [rect_(x, -26, x+20, -20, '#e9e2c8', 1.2) for x in range(92, 180, 28)]
    for x in (-132, -60, 52, 200): rect_(x, -50, x+5, 50, '#54636e', 2)
    ink(cv, F3([(-340, 0), (-196, 0)], 54), 9, '#8f9aa0'); cv.restore(); ink(cv, i_, 6, '#e0a530', close=True); ink(cv, i_, 2, close=True)
def deep(cv):
    sea(cv); halo(cv, 560, 700, 620, '#6fd8ee', .22); mount(cv, 1720, 270, '#04182a', 3.3, edge='#0a2a44')
def sub_show(cv):
    grad(cv, 0, 900, ['#5a86b8', '#c9b7b0', '#ffd9a0']); halo(cv, 830, 560, 360, '#fff0b0', .9); clouds(cv, [(200, 380, 75), (860, 300, 60)], 31); mount(cv, 875, 150, '#5d7392', 2.2, '#eef4fb')
    view(44, 165, 1.55, (-10, 20, 0), (545, 835)); submarine(cv, Mt(0, 36, 0))
    w = 890; X = np.linspace(-20, 1100, 90); Y = w+9*np.sin(X*.03)+6*np.sin(X*.083); P = sp(np.vstack([np.c_[X, Y], [(1100, 1920), (-20, 1920)]])); cv.drawPath(P, skia.Paint(Shader=lg((0, w), (0, 1500), [('#1d6f8f', .82), ('#0a3b5c', .97), '#03101f'], [0, .35, 1])))
    ink(cv, np.c_[X, Y], 7, '#e8fbff', .85)
    for i in range(120): x = 40+rnd(i, 1)*1000; y = w+8+rnd(i, 2)**2*330; cv.drawLine(x, y, x+20+70*rnd(i, 3), y, pt('#bfeaff', .18+.35*rnd(i, 4), 2+3*rnd(i, 5)))
    text(cv, '«ВАРШАВЯНКА»', 540, 390, 88, '#ffd23f', 900, out='#10131c', ow=20)
    sub_(cv, 'Киштии зериобӣ чӣ тавр кор мекунад?', hi=('зериобӣ',)); ilmafzo(cv)
def sub_dive(cv):
    deep(cv); view(46, 260, 1.55, (-10, 100, 0), (545, 800)); submarine(cv, Mt(0, 100, 0)@Mr('z', -13)@Mr('x', 6))
    g = R_(12)
    for i in range(130): u = g.random(); bubble(cv, 40+u*500+g.normal(0, 24), 640-u*-90-abs(g.normal(0, 190*(1-u*.6))), 4+g.random()**3*24)
    for i in range(50): bubble(cv, 430+g.random()*520, 420+g.random()*260, 3+g.random()**2*14)
    for x in (260, 820): arrow(cv, x, 1060, 90, 150, 28, '#ffe27a')
    sub_(cv, 'Киштӣ вазнин шуда, ғӯта мезанад', hi=('ғӯта',)); ilmafzo(cv)
def sub_tool(cv):
    grad(cv, 0, 1920, ['#0a2440', '#0f3f66', '#06182c'])
    for x in range(0, 1081, 60): cv.drawLine(x, 0, x, 1920, pt('#7fc4ff', .13 if x % 300 else .26, 2))
    for y in range(0, 1921, 60): cv.drawLine(0, y, 1080, y, pt('#7fc4ff', .13 if y % 300 else .26, 2))
    view(12, 150, 1.5, (-10, 60, 0), (560, 650)); M = Mt(0, 60, 0); submarine(cv, M, prop=False, cut=True)
    p = R((M@np.r_[-372, 0, 0, 1])[:3]); halo(cv, *map(float, p), 40, '#ffe27a')
    view(34, 110, 3.1, (0, 0, 0), (330, 1040)); glow(cv, R(*[(0, 62*math.cos(a), 62*math.sin(a)) for a in np.linspace(0, 6.283, 40)]), k=.7); screw3(cv, np.eye(4), .5)
    for d, w in ((0, 5),): line3(cv, [(20, 0, 0), (62, 0, 0)], 16); line3(cv, [(20, 0, 0), (62, 0, 0)], 10, ST_['l'])
    dash = skia.Paint(AntiAlias=True, Color=col('#ffe27a'), StrokeWidth=6, Style=skia.Paint.kStroke_Style, PathEffect=skia.DashPathEffect.Make([22, 14], 0))
    q = skia.Path(); q.moveTo(*map(float, p)); q.quadTo(80, 860, 270, 930); cv.drawPath(q, dash); arrow(cv, 250, 915, 30, 56, 20, '#ffe27a')
    cv.save(); cv.translate(468, 1043); cv.rotate(11); cv.scale(.85, .85); plate(cv, [(0, -16), (250, -22), (250, 22), (0, 16)], ST_, .4, ol=4); disk(cv, 0, 0, 44, ST_, .3); disk(cv, 0, 0, 22, BLK, 0, wear=0); box(cv, 250, -30, 420, 30, CR_, .2); cv.restore()
    arm(cv, TANKER, (800, 1110), 186, (990, 1250), (1270, 1160), 'grip', 1.35)
    for s, x, y, tx, ty in (('АККУМУЛЯТОР', 330, 420, 0, -20), ('ДИЗЕЛЬ', 800, 400, -165, 0), ('ТОРПЕДО', 905, 860, 262, -20)):
        view(12, 150, 1.5, (-10, 60, 0), (560, 650)); p = R((M@np.r_[tx, ty, 54, 1])[:3]); label(cv, s, x, y if y < 650 else y, float(p[0]), float(p[1]), 40)
    text(cv, 'ВИНТ', 300, 1245, 62, '#fff3c4', 900, out='#10131c', ow=14)
    sub_(cv, 'Электродвигатель бесадо винтро мегардонад', hi=('винтро',)); ilmafzo(cv)

# ===================== 4. MASHINA
from car import car3, wheel3, hubb
def road(cv, dusk=True):
    city(cv)
def car_show(cv):
    grad(cv, 0, 1920, ['#1a212c', '#384658', '#14171d']); halo(cv, 540, 520, 720, '#cfe4ff', .35)
    for x in (120, 420, 720): box(cv, x, 250, x+240, 330, dict(d='#8a9bb0', s='#c6d6e8', b='#eef6ff', l='#ffffff', h='#ffffff'), .3, 10, wear=0, rough=0); halo(cv, x+120, 290, 220, '#eaf4ff', .35)
    grad(cv, 900, 1920, ['#4a515c', '#22262d', '#0b0c0f'], rect=(0, 930, 1080, 1920))
    view(36, 200, 2.0, (0, 80, 0), (545, 840)); ground_shadow(cv, 0, 0, 270, 120, .65); car3(cv, np.eye(4))
    text(cv, 'МОШИН', 540, 460, 104, '#ffd23f', 900, out='#10131c', ow=20)
    sub_(cv, 'Мошин чӣ тавр кор мекунад?', hi=('Мошин',)); ilmafzo(cv)
def car_drift(cv):
    city(cv); view(52, 230, 1.75, (0, 70, 0), (600, 950))
    for z0 in (-76, 80):
        q = cat(R(*[(x, 0, z0+((x+145)/230.)**2*30) for x in np.linspace(-520, -150, 8)]), False, 10); ink(cv, q, 26, '#08080c', .85, v=.1)
    speed(cv, 9, 30, '#ffd9a0', (0, 700, 560, 1200))
    cloud(cv, [(200, 950, 260, 140), (60, 840, 180, 150), (330, 1030, 180, 80), (20, 1010, 200, 120)], [(0, '#4a3358'), (.45, '#a48aa8'), (.75, '#e6d3dc'), (1, '#fff6f4')], 71, 1.4, (.5, -.85), None, .95, .28, 62)
    ground_shadow(cv, 0, 0, 260, 120, .5); car3(cv, Mr('y', 17)@Mr('x', -2), spin=1.1)
    cloud(cv, [(150, 1120, 190, 70), (330, 1150, 130, 45)], [(0, '#4a3358'), (.45, '#a48aa8'), (.75, '#e6d3dc'), (1, '#fff6f4')], 77, 1.3, (.5, -.85), None, .8, .3, 45)
    p = R(*(Mr('y', 17)@np.r_[-150, 6, 98, 1])[:3])
    for i in range(34): x = float(p[0])-rnd(i, 4)**2*300; y = float(p[1])+10-rnd(i, 5)*70; cv.drawLine(x, y, x+16+22*rnd(i, 6), y+4, pt('#ffd27a', .95, 2+3*rnd(i, 7)))
    sub_(cv, 'Калидро тоб медиҳӣ ва ӯ меравад', hi=('меравад',)); ilmafzo(cv)
def car_tool(cv):
    grad(cv, 0, 1920, ['#2b323c', '#4a535f', '#1b1f26']); halo(cv, 540, 520, 720, '#ffe9b8', .3)
    for i in range(9): ink(cv, [(i*135, 0), (i*135, 1080)], 3, '#1a1f26', .6)
    for j in range(7): ink(cv, [(0, 240+j*130), (1080, 240+j*130)], 3, '#1a1f26', .6)
    grad(cv, 1070, 1920, ['#777f88', '#454b54', '#1c1f25'], rect=(0, 1070, 1080, 1920))
    view(22, 165, 2.5, (-90, 70, 40), (560, 690)); ground_shadow(cv, -40, 0, 270, 120, .55)
    for x in (-60, 70): slab(cv, [(x-18, 22, -50), (x+18, 22, -50), (x+18, 22, 60), (x-18, 22, 60)], YE, 0, 22)
    car3(cv, Mt(0, 14, 0), near_rear=False)
    view(22, 165, 2.5, (-90, 70, 40), (560, 690)); p = R(-145, 55, 94)
    view(30, 120, 3.3, (0, 0, 0), (330, 1020)); glow(cv, R(*[(52*math.cos(a), 52*math.sin(a), 17) for a in np.linspace(0, 6.283, 40)])); wheel3(cv, 0, 0, 0, 1, .9)
    for i, (x, y) in enumerate(((140, 860), (200, 800), (520, 940), (560, 1010), (480, 880))): cv.save(); cv.translate(x, y); cv.rotate(i*47); plate(cv, [(21*math.cos(u), 21*math.sin(u)) for u in np.arange(0, 6.2, 1.047)], ST_, .4, ol=3); disk(cv, 0, 0, 9, BLK, 0, 2, wear=0); cv.restore()
    wrench(cv, float(p[0])+22, float(p[1]), .95)
    arm(cv, COWBOY, (float(p[0])+268, float(p[1])+128), 214, (float(p[0])+440, float(p[1])+300), (float(p[0])+720, float(p[1])+330), 'grip', 1.25)
    for i in range(3): q = skia.Path(); r = 62+i*26; q.addArc(skia.Rect.MakeLTRB(float(p[0])-r, float(p[1])-r, float(p[0])+r, float(p[1])+r), 120, 120); cv.drawPath(q, pt('#ffe27a', .85-.25*i, 6))
    arrow(cv, float(p[0])-10, float(p[1])+95, 110, 130, 26, '#ffe27a')
    label(cv, 'ЧАРХ', 300, 1245, 330, 1140, 62); label(cv, '«ТОРМОЗ», яъне боздоранда', 420, 330, float(p[0]), float(p[1])-40, 40)
    sub_(cv, 'Гайковёрт болтҳоро мекушояд', hi=('болтҳоро',)); ilmafzo(cv)

ORDER = dict(bomba_1=bomb_show, bomba_2=nuke, bomba_3=bomb_tool, samolyot_1=plane_show, samolyot_2=plane_fly, samolyot_3=plane_tool, qayiq_1=sub_show, qayiq_2=sub_dive, qayiq_3=sub_tool, mashina_1=car_show, mashina_2=car_drift, mashina_3=car_tool)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); s = skia.Surface(1080, 1920); cv = s.getCanvas()
    for n in sys.argv[2:] or ORDER:
        cv.restoreToCount(1); cv.resetMatrix(); cv.clear(skia.ColorBLACK); cv.save(); ORDER[n](cv); cv.restore()
        cv2.imwrite(f'{out}/{n}.jpg', post(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], 0), [1, 93]); print(n, flush=True)
    for t in ('bomba', 'samolyot', 'qayiq', 'mashina'):
        fs = [cv2.imread(f'{out}/{t}_{i}.jpg') for i in (1, 2, 3)]
        if all(f is not None for f in fs): cv2.imwrite(f'{out}/{t}.jpg', np.hstack([cv2.copyMakeBorder(cv2.resize(f, (720, 1280), interpolation=cv2.INTER_AREA), 8, 8, 8, 8, 0, value=(20, 20, 20)) for f in fs]), [1, 90])
