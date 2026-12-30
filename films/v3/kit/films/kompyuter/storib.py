"""«Компютер чӣ тавр кор мекунад?» — storibord v2. python3 storib.py [kadr raqamlari] -> out/"""
import sys, os, math, random; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src'); sys.path.insert(0, HERE)
from core import *
import reel2d; reel2d.IAY = 46; reel2d.IAK = .55
import numpy as np, cv2, skia
import art as A
from bg import Room

ROOM = Room()
def bg(c, t, dim=0., tint='#060a14'):
    ROOM.draw(c, t)
    if dim: c.drawColor(col(tint, dim))
def zoom(c, z=1., x=540, y=900, r=0.): c.translate(540, 900); c.rotate(r); c.scale(z, z); c.translate(-x, -y)
def head(c, s, y=390, size=84, col_='#ffd23f'):
    f = reel2d.font(900, size); w = f.measureText(s)
    if w > 1000: size = size*1000/w
    text(c, s, 540, y, size, col_, 900, out='#0a0e18', ow=size*.22)
def sub(c, s, y=470, size=52, col_='#ffffff'): head(c, s, y, size, col_)
def tag(c, s, x, y, tx, ty, size=58):
    A.line(c, [(x, y+18), (tx, ty)], '#0a0e18', 9); A.line(c, [(x, y+18), (tx, ty)], '#ffe27a', 4); c.drawCircle(tx, ty, 13, pt('#0a0e18')); c.drawCircle(tx, ty, 8, pt('#ffe27a'))
    f = reel2d.font(900, size); w = f.measureText(s)/2+30
    c.drawPath(A.RR(x-w, y-size*.95, x+w, y+24, 22), pt('#0b1222', .88)); c.drawPath(A.RR(x-w, y-size*.95, x+w, y+24, 22), pt('#ffd23f', 1, 4))
    text(c, s, x, y, size, '#fff3c4', 900)
def sparks(c, x, y, r, col_='#bfefff', n=16):
    A.glow(c, x, y, r*1.4, col_, .7)
    for i in range(n): a = i*6.283/n; A.line(c, [(x+r*.5*math.cos(a), y+r*.5*math.sin(a)), (x+r*(1+.35*(i % 2))*math.cos(a), y+r*(1+.35*(i % 2))*math.sin(a))], col_, 8)
def beam(c, pts_, col_='#ffd23f', dot=None):
    A.line(c, pts_, col_, 26, .5, 12); A.line(c, pts_, col_, 11); A.line(c, pts_, '#ffffff', 4)
    if dot is not None: A.glow(c, *pts_[dot], 70, '#ffffff', 1)
def arrowh(c, x, y, ang, col_='#8dff9a', L=110):
    c.save(); c.translate(x, y); c.rotate(ang); c.drawPath(A.P([(-L, -18), (-34, -18), (-34, -46), (26, 0), (-34, 46), (-34, 18), (-L, 18)]), pt(col_)); c.drawPath(A.P([(-L, -18), (-34, -18), (-34, -46), (26, 0), (-34, 46), (-34, 18), (-L, 18)]), pt('#0a0e18', 1, 5)); c.restore()
def panel(c, x0, y0, x1, y1): A.shadow(c, A.RR(x0, y0, x1, y1, 30), 20, 26, .5); c.drawPath(A.RR(x0, y0, x1, y1, 30), pt('#0b1428', .86)); c.drawPath(A.RR(x0, y0, x1, y1, 30), pt('#5fd8ff', .8, 4))
def bits(c, s, y, size=80):
    for i, ch in enumerate(s):
        x = 540+(i-(len(s)-1)/2)*118; h = ch == '1'
        A.box(c, x-50, y-66, x+50, y+56, 22, ('#ffe08a', '#d79a10') if h else ('#2c333f', '#10141b'), depth=16, sh=True)
        if h: A.glow(c, x, y, 110, '#ffd23f', .45)
        text(c, ch, x, y+size*.33, size, '#171004' if h else '#dfe8f5', 900)

# ---------- kadrlar
def cover(c):
    bg(c, 2.0, .18); A.case(c, 540, 1080, .93, .4); head(c, 'КОМПЮТЕР', 360, 140); sub(c, 'ДАР ДОХИЛАШ ЧӢ ҲАСТ?', 465, 62)
def k01(c): bg(c, .4); A.monitor(c, 470, 850, .72); A.case(c, 830, 1100, .48, .2); A.keyboard(c, 450, 1370, .7); head(c, 'КОМПЮТЕР', 390, 130); sub(c, 'чӣ тавр кор мекунад?', 490, 66)
def k02(c):
    bg(c, .9, .25); c.save(); zoom(c, 1.55, 700, 620); A.case(c, 540, 1000, .9, 1.7); c.restore()
    px, py = 540+1.55*(540+372*.9-700), 900+1.55*(1000-505*.9-620)
    sparks(c, px, py, 130); A.arm_seg(c, (1250, 1250), (900, 800), 90); A.arm_seg(c, (900, 800), (px+70, py+70), 62); A.joint(c, 900, 800, 58); A.joint(c, px+78, py+78, 40)
    c.drawCircle(px+30, py+30, 30, pt('#14171d')); A.line(c, [(px+30, py+30), (px+70, py+70)], '#c9d2dc', 30)
    head(c, 'ПАХШ!', 1300, 150, '#6fe0ff')
def k03(c):
    bg(c, 1.4, .15); A.case(c, 470, 1010, .86, .9)
    c.save(); c.translate(905, 990); c.skew(0, -.14); A.box(c, -105, -430, 105, 430, 20, ('#4a5a70', '#1a2230'), depth=18, sh=True); A.rect(c, -80, -405, 80, 405, '#8fd8ff', .22, 10); A.line(c, [(-55, -370), (20, -130)], '#ffffff', 10, .5); c.restore()
    A.gripper(c, 800, 1010, 800, 560, 1); A.driver(c, 214, 561, 150, .62); A.spin_arrow(c, 214, 561, 46); head(c, '«КОРПУС»', 330, 96)
def k04(c): bg(c, 2.1, .2); A.psu(c, 500, 1000, 1.02, .5); A.gripper(c, 164, 800, 990, 735, 1); tag(c, '«БЛОК ПИТАНИЯ»', 390, 370, 420, 790); sub(c, 'манбаи барқ', 1470, 60)
def k05(c):
    bg(c, 2.6, .45); A.psu(c, 520, 930, .72, 1.0)
    w = [(70+i*8, 560-120*math.sin(i*.2)) for i in range(62)]; beam(c, w+[(560, 700)], '#ff5a3a', 20)
    beam(c, [(640, 1140), (640, 1270)]+[(640+i*8, 1270) for i in range(48)], '#6dff8a', -20)
    head(c, '220 В → 12 В', 340, 90); text(c, 'аз розетка: баланд ва мавҷнок', 540, 750, 40, '#ffb0a0', 900, out='#0a0e18', ow=10); text(c, 'ба компютер: паст ва ҳамвор', 540, 1370, 44, '#a8ffb8', 900, out='#0a0e18', ow=10)
def k06(c): bg(c, 3.0, .2); A.motherboard(c, 540, 1010, .9); A.gripper(c, 162, 918, 900, 560, 1); tag(c, '«МАТЕРИНСКАЯ ПЛАТА»', 540, 300, 300, 640, 56); sub(c, 'тахтаи асосӣ', 1545, 56)
def k07(c):
    bg(c, 3.5, .35); c.save(); zoom(c, 1.3, 540, 830); A.motherboard(c, 540, 1010, .9)
    for q, d in (([(537, 806), (537, 990), (415, 1090), (415, 1110)], 1), ([(537, 806), (690, 806), (760, 740)], 1), ([(537, 806), (400, 806), (400, 1000), (520, 1180), (750, 1280)], 2), ([(537, 806), (250, 700), (200, 760)], 1)): beam(c, q, '#38d8ff', d)
    c.restore(); head(c, 'РОҲҲОИ СИГНАЛ', 330, 76, '#6fe0ff')
def k08(c): bg(c, 4.0, .3); A.glow(c, 540, 950, 600, '#4fc8ff', .35); A.cpu(c, 540, 1010, 1.25, -4); A.gripper(c, 228, 852, 1010, 680, 1); tag(c, '«ПРОЦЕССОР»', 420, 370, 380, 800, 68); sub(c, 'мағзи компютер', 1470, 60)
def k09(c):
    bg(c, 4.6, .55); A.die(c, 540, 960, 1.08, .3); head(c, 'ДАР ДОХИЛИ МАҒЗ', 330, 74); sub(c, 'миллиардҳо «транзистор»', 1490, 62, '#6fe0ff')
def k10(c):
    bg(c, 5.0, .55); panel(c, 60, 430, 1020, 900); panel(c, 60, 940, 1020, 1410)
    A.transistor(c, 500, 700, 1.25, True, .1); A.transistor(c, 500, 1210, 1.25, False)
    for y, ch, cl_ in ((560, '1', '#8dff9a'), (1070, '0', '#ff8a70')): text(c, ch, 910, y+60, 170, cl_, 900, out='#0a0e18', ow=20)
    head(c, 'КАЛИДЧА', 340, 96); text(c, 'ҷараён ҳаст', 540, 880, 40, '#8dff9a', 900); text(c, 'ҷараён нест', 540, 1390, 40, '#ff8a70', 900)
def k11(c):
    bg(c, 5.5, .6); g = random.Random(8)
    for i in range(130):
        x, y, s = g.uniform(0, 1080), g.uniform(420, 1600), g.uniform(26, 90); text(c, '01'[g.randrange(2)], x, y, s, '#7ff5c0', 900, a=.12+.6*s/90)
    for x, ch, cs in ((330, '0', ('#2c333f', '#10141b')), (750, '1', ('#ffe08a', '#d79a10'))):
        A.glow(c, x, 940, 320, '#5fd8ff', .35); A.box(c, x-170, 720, x+170, 1160, 60, cs, depth=40, sh=True); text(c, ch, x, 1050, 320, '#dfe8f5' if ch == '0' else '#171004', 900)
    head(c, 'ФАҚАТ ДУ РАҚАМ', 360, 82, '#8dff9a')
def k12(c):
    bg(c, 6.0, .4); A.keyboard(c, 540, 1280, .92, 'A'); A.glow(c, 540, 640, 330, '#ffd23f', .35); text(c, 'A', 540, 770, 370, '#ffffff', 900, out='#0a0e18', ow=26)
    arrowh(c, 540, 870, 90, '#ffd23f', 60); bits(c, '01000001', 990)
def k13(c): bg(c, 6.4, .2); A.cooler(c, 520, 1040, .95, .6); A.gripper(c, 290, 752, 760, 752, 1); A.driver(c, 334, 1346, 125, .7); A.spin_arrow(c, 334, 1346, 48); tag(c, '«КУЛЕР»', 360, 350, 380, 800, 76); sub(c, 'хунуккунак', 1540, 56)
def k14(c):
    bg(c, 7.0, .35); A.cpu(c, 540, 1360, .62, 0, .85); A.cooler(c, 540, 870, .85, 1.3)
    for k in (-1, 1):
        for j in range(3):
            x = 540+k*(265+j*70); q = [(x+k*24*math.sin(i*.9+j), 1220-i*55) for i in range(12)]; beam(c, q, '#ff8a3a')
            arrowh(c, q[-1][0], q[-1][1]-20, -90, '#ffb060', 40)
    head(c, 'ГАРМӢ БЕРУН МЕРАВАД', 360, 66, '#6fe0ff')
def k15(c):
    bg(c, 7.5, .2); c.save(); c.translate(540, 1270); A.box(c, -440, -24, 440, 46, 10, ('#3a424e', '#141920'), depth=20, sh=True); A.rect(c, -410, -6, 410, 14, '#05070a')
    for k in (-1, 1): A.box(c, k*425-24, -86, k*425+24, 30, 8, ('#eef2f7', '#8b95a3'), depth=14)
    c.restore(); A.ram(c, 540, 920, 1.1, 0); A.gripper(c, 96, 984, 900, 796, 1); arrowh(c, 540, 1140, -90, '#8dff9a', 80)
    tag(c, '«ОПЕРАТИВНАЯ ПАМЯТЬ»', 470, 370, 300, 830, 52); sub(c, 'хотираи корӣ', 1470, 60)
def k16(c):
    bg(c, 8.0, .45); panel(c, 40, 430, 1040, 900); panel(c, 40, 950, 1040, 1420)
    A.ram(c, 540, 760, .95)
    for i, (t_, cs) in enumerate((('АКС', ('#4aa0f0', '#1f5594')), ('БОЗӢ', ('#ff6a5a', '#a8201c')), ('САЙТ', ('#ffd768', '#c98a14')))):
        A.box(c, 210+i*240, 500, 390+i*240, 595, 22, cs, depth=14, sh=True); text(c, t_, 300+i*240, 566, 46, '#ffffff', 900, out='#0a0e18', ow=8)
    c.saveLayerAlpha(None, 90); A.ram(c, 540, 1240, .95); c.restore(); g = random.Random(1)
    for i in range(150): x, y = g.uniform(100, 980), g.uniform(990, 1200); A.rect(c, x, y, x+g.uniform(8, 22), y+g.uniform(8, 22), g.choice(('#4aa0f0', '#ff6a5a', '#ffd768')), g.uniform(.15, .8), 3)
    text(c, 'барқ ҳаст — ҳама дар ёд', 540, 875, 42, '#8dff9a', 900); text(c, 'барқ нест — ҳама гум шуд', 540, 1390, 42, '#ff8a70', 900); head(c, 'ТЕЗ, ВАЛЕ...', 340, 90, '#ffffff')
def k17(c):
    bg(c, 8.6, .2); A.ssd(c, 530, 950, 1.0, -6); A.gripper(c, 130, 900, 975, 830, 1); A.screw(c, 800, 1130, 30); A.driver(c, 800, 1130, 42, .72); A.spin_arrow(c, 800, 1130, 54)
    tag(c, '«SSD»', 400, 390, 400, 880, 90); sub(c, 'анбор', 1420, 70)
def k18(c):
    bg(c, 9.0, .35); A.ssd(c, 540, 1230, .95)
    for i, (t_, x, cs) in enumerate((('АКС', 210, ('#4aa0f0', '#1f5594')), ('БОЗӢ', 540, ('#ff6a5a', '#a8201c')), ('ФИЛМ', 870, ('#ffd768', '#c98a14')))):
        y = 560+70*(i % 2); A.box(c, x-135, y, x+135, y+230, 34, cs, depth=22, sh=True)
        if i == 0: c.drawCircle(x-50, y+60, 24, pt('#fff6d0')); c.drawPath(A.P([(x-100, y+150), (x-30, y+80), (x+10, y+120), (x+50, y+60), (x+105, y+150)]), pt('#ffffff', .95))
        elif i == 1: A.rect(c, x-75, y+70, x+75, y+140, '#ffffff', .95, 34); A.line(c, [(x-52, y+105), (x-20, y+105)], '#a8201c', 12); A.line(c, [(x-36, y+89), (x-36, y+121)], '#a8201c', 12); c.drawCircle(x+30, y+96, 10, pt('#a8201c')); c.drawCircle(x+50, y+114, 10, pt('#a8201c'))
        else: c.drawPath(A.P([(x-38, y+56), (x+52, y+106), (x-38, y+156)]), pt('#ffffff'))
        text(c, t_, x, y+208, 44, '#ffffff', 900, out='#0a0e18', ow=8); arrowh(c, x+(540-x)*.4, 1010, 90-math.degrees(math.atan((540-x)/330)), '#8dff9a', 90)
    head(c, 'БЕ БАРҚ ҲАМ МЕМОНАД', 360, 68, '#8dff9a')
def k19(c): bg(c, 9.6, .2); c.save(); zoom(c, 1.0, 540, 900, -4); A.gpu(c, 558, 1000, .96, .5); A.gripper(c, 62, 1016, 990, 775, 1); c.restore(); tag(c, '«ВИДЕОКАРТА»', 450, 370, 420, 850, 68); sub(c, 'рассоми компютер', 1430, 56)
def scene_pix(c):
    c.drawPaint(A.lin((0, -286), (0, 238), ['#2a6ad0', '#8fd8ff', '#ffd9a0']))
    c.drawCircle(250, -150, 70, pt('#fff0a0')); c.drawPath(A.P([(-470, 240), (-250, -90), (-40, 150), (110, -10), (470, 240)]), pt('#4a5a9a')); c.drawPath(A.P([(-290, -30), (-250, -90), (-205, -35)]), pt('#ffffff'))
    c.drawPath(A.P([(-470, 240), (-470, 110), (-100, 60), (240, 170), (470, 90), (470, 240)]), pt('#2f9e58'))
    c.drawRect(skia.Rect.MakeLTRB(0, -300, 480, 250), pt('#06101c', .0))
    for i in range(0, 470, 26):
        for j in range(-286, 238, 26): A.rect(c, i+2, j+2, i+24, j+24, '#ffffff', .14 if (i+j) % 52 else .03)
    for i in range(0, 481, 26): A.line(c, [(i, -290), (i, 240)], '#06101c', 3, .8)
def k20(c):
    bg(c, 10.0, .3); A.monitor(c, 540, 800, .98, scene_pix); A.gpu(c, 560, 1380, .5, 1.1)
    for x in (380, 540, 700): beam(c, [(x, 1250), (x, 1200)])
    head(c, 'МИЛЛИОНҲО НУҚТА', 350, 76, '#ffffff')
def k21(c):
    bg(c, 10.5, .25); c.save(); zoom(c, 2.05, 290, 990, -3); A.keyboard(c, 540, 1010, 1.0, 'A'); c.restore()
    A.arm_seg(c, (1250, 250), (890, 470), 96); A.arm_seg(c, (890, 470), (540, 790), 66); A.joint(c, 890, 470, 62); A.joint(c, 540, 790, 40)
    A.line(c, [(540, 790), (402, 930)], '#c9d2dc', 30); c.drawCircle(392, 940, 22, pt('#14171d'))
    for i in range(9): q = math.radians(180+i*30); A.line(c, [(392+52*math.cos(q), 930+52*math.sin(q)), (392+100*math.cos(q), 930+100*math.sin(q))], '#ffe27a', 8)
    head(c, 'ПАХШИ «A»', 390, 96)
def flow(c, t, n, ch):
    bg(c, t, .4)
    A.monitor(c, 540, 600, .5, (lambda q: text(q, ch, 0, 150, 420, '#ffffff', 900, out='#0a0e18', ow=20)) if ch else None)
    A.gpu(c, 310, 1010, .47, t); A.cpu(c, 790, 1100, .46); A.keyboard(c, 520, 1460, .5, 'A')
    seg_ = [[(330, 1345), (560, 1280), (790, 1225)], [(668, 1100), (600, 1010), (566, 1006)], [(320, 885), (320, 700), (320, 620)]]
    for i, q in enumerate(seg_):
        if i < n: beam(c, q, '#ffd23f', 1)
        else: A.line(c, q, '#8ea0b8', 9, .6)
    for i, (s_, x, y) in enumerate((('1', 560, 1330), ('2', 660, 970), ('3', 250, 760))):
        if i < n: c.drawCircle(x, y, 38, pt('#ffd23f')); c.drawCircle(x, y, 38, pt('#0a0e18', 1, 5)); text(c, s_, x, y+17, 50, '#0a0e18', 900)
def k22(c): flow(c, 11.0, 1, ''); head(c, 'КЛАВИАТУРА → ПРОЦЕССОР', 320, 54, '#ffe27a')
def k23(c): flow(c, 11.6, 3, 'A'); head(c, 'КАМТАР АЗ 1 СОНИЯ!', 320, 68, '#8dff9a')
def k24(c):
    bg(c, 12.0, .2); A.cpu(c, 500, 1230, .7, 0, .3); A.cooler(c, 560, 760, .7, 2.2); A.gripper(c, 390, 730, 560, 550, 1); arrowh(c, 180, 800, -90, '#8dff9a', 130)
    head(c, 'КУЛЕРРО МЕГИРЕМ', 1540, 76, '#ffffff')
def smoke(c, x, y, n, seed):
    g = random.Random(seed)
    for i in range(n): u = i/n; A.glow(c, x+g.uniform(-130, 130)*u+40*math.sin(i*.7), y-u*620, 50+u*150, '#d8cfc8', .34*(1-u*.6))
def k25(c):
    bg(c, 12.6, .15, '#2a0604'); c.drawColor(col('#ff2a10', .12)); A.cpu(c, 540, 1060, 1.2, 0, 1.0); smoke(c, 540, 1000, 24, 4); A.glow(c, 540, 1060, 640, '#ff3a10', .35)
    head(c, '100 °C!', 450, 180, '#ff5a3a'); sub(c, 'ХАТАР!', 1500, 76, '#ffd23f')
def k26(c):
    bg(c, 13.0, .72, '#010205'); c.saveLayerAlpha(None, 150); A.monitor(c, 540, 820, .9, None, False); c.restore(); A.case(c, 800, 1230, .42, 0, False); smoke(c, 800, 1000, 10, 9)
    head(c, 'ХОМӮШ!', 420, 150, '#ffffff'); sub(c, 'компютер худро наҷот дод', 1560, 56, '#a8ffb8')
def k27(c):
    bg(c, 13.6, .15); A.case(c, 540, 1180, .7, .9); head(c, 'Ту компютер дорӣ?', 400, 96); sub(c, 'Дар шарҳ навис!', 510, 66)
    for x, cs in ((300, ('#8dff9a', '#1f9a4a')), (780, ('#ff9a8a', '#c4241c'))):
        A.box(c, x-150, 580, x+150, 690, 55, cs, depth=18, sh=True); text(c, 'ҲА 👍' if False else ('ҲА' if x < 540 else 'НЕ'), x, 658, 66, '#ffffff', 900, out='#0a0e18', ow=10)

# (kadr, ssenariy gapi, tovush)
K = [(cover, 'Муқова', 'muqova, ovozsiz'), (k01, 'Компютер чӣ тавр кор мекунад?', 'ustaxona: yomg\'ir, past g\'uvillash'), (k02, 'Як тугма — миллиардҳо амал', 'tugma "chiq", ventilyator aylanib ketadi'), (k03, 'Ин «корпус»', 'vint buraladi, shisha devor "tak"'),
     (k04, 'Ин «блок питания»', 'vintlar, metall sirg\'alishi, sim shitiri'), (k05, 'Барқро паст ва ҳамвор мекунад', 'tok g\'ing\'illashi, tekislanadi'), (k06, 'Ин «материнская плата»', 'vintlar chiqadi, plata ko\'tariladi'), (k07, 'Ҳамаи қисмҳо бо ҳам гап мезананд', 'mayda elektron "chirs-chirs"'),
     (k08, 'Ин «процессор»: мағз', 'soket richagi "tiq", metall jaranglaydi'), (k09, 'Миллиардҳо «транзистор»', 'ichkariga kirish shovqini, mayda impuls'), (k10, 'Ҷараён ҳаст: 1. Нест: 0', 'kalit "chiq" — yonadi, "chiq" — o\'chadi'), (k11, 'Танҳо ду рақам', 'ikkita aniq "tik"'),
     (k12, 'Ҳарфи «A» — ҳашт сифру як', 'tugma, 8 ta ketma-ket tik'), (k13, 'Ин «кулер»', 'vintlar, qisqich "tiq", metall qovurg\'a'), (k14, 'Аз гармӣ нигоҳ медорад', 'ventilyator shamoli'), (k15, 'Ин «оперативная память»', 'ikki yon qulf "chiq", slotdan sug\'uriladi'),
     (k16, 'Бе барқ фаромӯш мекунад', 'quvvat so\'nishi, sochilib ketish'), (k17, 'Ин «SSD»: анбор', 'mayda vint buraladi, plata "tiq"'), (k18, 'Бе барқ ҳам мемонанд', 'uchta fayl tushadi: "tup, tup, tup"'), (k19, 'Ин «видеокарта»', 'qulf "chiq", slotdan chiqadi, kuller'),
     (k20, 'Расми экранро месозад', 'kuller tezlashadi, nuqtalar yonadi'), (k21, 'Ту «A»-ро пахш мекунӣ', 'mexanik klaviatura "tak"'), (k22, 'Сигнал ба процессор меравад', 'signal "viz"'), (k23, 'Ҳарф дар экран!', 'viz — viz — "ding"'),
     (k24, 'Акнун кулерро мегирем', 'qisqich, vintlar, ventilyator to\'xtaydi'), (k25, 'Ҳарорат ба 100° наздик', 'ogohlantirish signali, vizillash'), (k26, 'Компютер худро хомӯш мекунад', 'quvvat o\'chishi "buuu-tup", jimlik'), (k27, 'Ту компютер дорӣ?', 'tugma tovushi, yomg\'ir')]

if __name__ == '__main__':
    W, H, G, CH, HD = 540, 960, 20, 108, 90
    s = skia.Surface(1080, 1920); c = s.getCanvas(); os.makedirs(HERE+'/out', exist_ok=True)
    only = [int(a) for a in sys.argv[1:]]; frames = {}; big = {}
    for i, (f, *_) in enumerate(K):
        if only and i not in only: continue
        c.clear(skia.ColorBLACK); c.save(); f(c); c.restore(); ilmafzo(c)
        a = s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]
        if only: cv2.imwrite(f'{HERE}/out/k{i:02d}.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 92])
        big[i] = a.copy(); frames[i] = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
    if only: sys.exit()
    cv2.imwrite(f'{HERE}/out/muqova.jpg', big[0], [cv2.IMWRITE_JPEG_QUALITY, 92])
    for p in range(3):
        SW, SH = 3*W+4*G, HD+3*(H+CH)+3*G
        sh = skia.Surface(SW, SH); d = sh.getCanvas(); d.clear(col('#0d1017'))
        text(d, f'КОМПЮТЕР — сториборд {p+1}/3', SW/2, 62, 48, '#ffd23f', 900)
        for n in range(9):
            i = p*9+n+1; x = G+(n % 3)*(W+G); y = HD+(n//3)*(H+CH+G)
            im = np.ascontiguousarray(np.dstack([frames[i], np.full((H, W), 255, np.uint8)]))
            d.drawImage(skia.Image.fromarray(im, colorType=skia.kBGRA_8888_ColorType), x, y)
            for t_, dy, fs, cl_, wt in ((f'{i}. {K[i][1]}', 42, 31, '#ffffff', 900), ('Tovush: '+K[i][2], 84, 25, '#8fd8ff', 700)):
                fs = min(fs, fs*(W-12)/reel2d.font(wt, fs).measureText(t_)); text(d, t_, x+W/2, y+H+dy, fs, cl_, wt)
        cv2.imwrite(f'{HERE}/out/storib_{p+1}.jpg', sh.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 88])
