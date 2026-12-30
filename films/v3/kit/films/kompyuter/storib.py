"""«Компютер чӣ тавр кор мекунад?» — storibord: 24 kadr. python3 storib.py -> out/storib_1.jpg, storib_2.jpg"""
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src')
from core import *
import numpy as np, cv2

CASE = dict(d='#07090d', s='#141a24', b='#252f3f', l='#3d4b62', h='#9db4d8'); PCB = dict(d='#04160f', s='#0a3424', b='#126041', l='#1f8b5c', h='#9ff0c4')
AL = dict(d='#2a3038', s='#6b7683', b='#aab4c0', l='#dce3ea', h='#ffffff'); GOLD = dict(d='#3a2804', s='#7d5a0c', b='#c9971a', l='#f0c544', h='#fff3b8')
BK = dict(d='#030406', s='#0c0f14', b='#1a1f28', l='#2e3644', h='#7c8aa0'); RD = dict(d='#3a0505', s='#7d0f0c', b='#c4241c', l='#ee4b3c', h='#ffc4b8')
BL = dict(d='#071730', s='#12315a', b='#1f5594', l='#3f86cc', h='#bfe0ff')

def room(cv, lamp='#cfe6ff'): studio(cv, 1.0, ('#0b111c', '#1c2a40', '#3b4a63'), ('#5a4a3c', '#2e251e', '#100d0b'), lamp)
def fan(cv, x, y, r, a=0., C=BK):
    box(cv, x-r-14, y-r-14, x+r+14, y+r+14, C, .1, 26); cv.drawCircle(x, y, r, pt('#05070b'))
    for i in range(7):
        an = a+i*.8976
        q = [(x+r*f*math.cos(an+g), y+r*f*math.sin(an+g)) for f, g in ((.22, 0), (.6, -.1), (.94, .18), (.92, .62), (.55, .66), (.24, .5))]
        plate(cv, cat(q, True, 5), AL, -.15, ol=3, rough=0, wear=0)
    disk(cv, x, y, r*.24, BK, .3); halo(cv, x, y, r*.5, '#5fd8ff', .55)
def chip(cv, x, y, s, glow_=0., name='CPU'):
    box(cv, x-s, y-s, x+s, y+s, PCB, .1, s*.08)
    for i in range(15):
        u = -s*.86+i*s*.123
        for yy in (-s*.93, s*.87): cv.drawRect(skia.Rect.MakeXYWH(x+u, y+yy, s*.05, s*.06), pt('#f0c544'))
    box(cv, x-s*.68, y-s*.68, x+s*.68, y+s*.68, AL, .25, s*.1)
    if glow_: halo(cv, x, y, s*1.6, '#5fd8ff', glow_)
    if name: text(cv, name, x, y+s*.14, s*.36, '#2a3038', 900)
def board_mb(cv, parts=True):
    box(cv, 150, 420, 930, 1300, PCB, .1, 30)
    g = np.random.default_rng(4)
    for i in range(46):
        x, y = g.uniform(190, 890), g.uniform(460, 1260); dx = g.uniform(-170, 170)
        ink(cv, [(x, y), (min(900, max(180, x+dx*.5)), y), (min(900, max(180, x+dx)), min(1270, y+60))], 4, '#3fbf83', .55, v=0)
    for x, y in ((190, 460), (890, 460), (190, 1260), (890, 1260)): disk(cv, x, y, 22, AL, .2)
    if parts:
        box(cv, 330, 540, 640, 850, AL, .1, 16); box(cv, 370, 580, 600, 810, BK, .1, 10)
        for i in range(4): box(cv, 700+i*46, 500, 726+i*46, 950, BK, .15*(i % 2), 6)
        for y in (990, 1110): box(cv, 250, y, 760, y+46, BK, .2, 8)
        for i in range(9): disk(cv, 230, 560+i*44, 15, AL, .3)
        box(cv, 700, 1180, 840, 1260, BK, .2, 10)
def psu(cv, x, y, s=1.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for i, c in enumerate(('#ffd23f', '#e8483a', '#20242c', '#ff9a2e', '#ffd23f', '#20242c')):
        ink(cv, cat([(200, -90+i*34), (330, -60+i*44), (380, 80+i*50), (330, 250+i*36)], False, 12), 18, c, v=0)
    box(cv, -270, -170, 220, 170, BK, .2, 26); fan(cv, -80, 0, 118); text(cv, '500W', 130, 110, 44, '#ffd23f', 900); cv.restore()
def ram(cv, x, y, s=1., a=0.):
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s); box(cv, -330, -70, 330, 60, PCB, .2, 12)
    for i in range(8): box(cv, -305+i*78, -45, -245+i*78, 25, BK, .1, 6)
    for i in range(52):
        if not 24 < i < 28: cv.drawRect(skia.Rect.MakeXYWH(-318+i*12.2, 62, 7, 34), pt('#f0c544'))
    cv.restore()
def ssd(cv, x, y, s=1.):
    cv.save(); cv.translate(x, y); cv.scale(s, s); box(cv, -220, -310, 220, 310, AL, .15, 34); box(cv, -180, -260, 180, 90, BK, .1, 20)
    text(cv, 'SSD', 0, -60, 120, '#ffffff', 900); text(cv, '1 ТБ', 0, 40, 58, '#5fd8ff', 900)
    for i in range(14): cv.drawRect(skia.Rect.MakeXYWH(-160+i*23, 312, 13, 36), pt('#f0c544'))
    cv.restore()
def gpu(cv, x, y, s=1.):
    cv.save(); cv.translate(x, y); cv.scale(s, s); box(cv, -440, -175, -405, 215, AL, .2, 8); box(cv, -410, -160, 420, 150, BK, .2, 40)
    for dx in (-190, 200): fan(cv, dx, -5, 126, dx)
    box(cv, -300, 150, 120, 178, PCB, .2, 4)
    for i in range(30): cv.drawRect(skia.Rect.MakeXYWH(-285+i*13, 176, 8, 30), pt('#f0c544'))
    ink(cv, [(-390, -145), (400, -145)], 8, '#5fd8ff', .9, v=0); cv.restore()
def tower(cv, x=540, y=830, s=1., open_=False, glow_=1.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawOval(skia.Rect.MakeLTRB(-340, 450, 340, 540), pt('#000000', .5, 0, 24))
    box(cv, -290, -470, 290, 480, CASE, .1, 36)
    if not open_:
        box(cv, -250, -430, 250, 440, BK, .25, 24); ink(cv, [(-220, -400), (-60, -400), (-220, 120)], 4, '#3d4b62', .8, v=0)
        for k, dy in enumerate((-230, 30, 290)): fan(cv, 40, dy, 105, k)
        disk(cv, -185, 380, 30, AL, .3); halo(cv, -185, 380, 90, '#5fd8ff', glow_)
    else:
        cv.drawRect(skia.Rect.MakeLTRB(-260, -440, 260, 450), pt('#0b0f16'))
        cv.save(); cv.translate(-222, -420); cv.scale(.55, .55); cv.translate(-150, -420); board_mb(cv); fan(cv, 485, 695, 125); cv.restore()
        psu(cv, -60, 340, .48); cv.save(); cv.translate(-20, 130); gpu(cv, 0, 0, .5); cv.restore(); ssd(cv, 180, 340, .22)
    cv.restore()
def monitor(cv, x, y, s=1., ch='', on=True):
    cv.save(); cv.translate(x, y); cv.scale(s, s); box(cv, -60, 230, 60, 330, BK, .2, 10); box(cv, -190, 320, 190, 355, AL, .2, 14)
    box(cv, -420, -280, 420, 250, BK, .2, 26); cv.drawRect(skia.Rect.MakeLTRB(-390, -250, 390, 215), pt('#0d3a78' if on else '#05070b'))
    if on: halo(cv, 0, -20, 420, '#4fc3ff', .45)
    if ch: text(cv, ch, 0, 90, 300, '#ffffff', 900, out='#10131c', ow=18)
    cv.restore()
def keyb(cv, x, y, s=1., down=None):
    cv.save(); cv.translate(x, y); cv.scale(s, s); box(cv, -430, -150, 430, 160, CASE, .2, 30)
    for r, row in enumerate(('QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM')):
        for i, c in enumerate(row):
            kx = -385+i*78+r*30; ky = -120+r*86; hit = c == down
            box(cv, kx, ky+(10 if hit else 0), kx+68, ky+70+(10 if hit else 0), GOLD if hit else BK, .2, 10); text(cv, c, kx+34, ky+50+(10 if hit else 0), 36, '#10131c' if hit else '#e8f0ff', 900)
    cv.restore()
def finger(cv, x, y, s=1.):
    arm(cv, SOLDIER, (x, y), 100, (x+60, y+300), (x+200, y+700), 'grip', 1.25*s)
def bits(cv, s, y, size=74, c='#8dff70', on=None):
    for i, ch in enumerate(s):
        x = 540+(i-(len(s)-1)/2)*size*1.55; h = ch == '1'
        disk(cv, x, y, size*.62, GOLD if h else BK, .2); text(cv, ch, x, y+size*.34, size, '#10131c' if h else '#c8d6ea', 900)
def switch(cv, x, y, on):
    box(cv, x-190, y+40, x+190, y+110, CASE, .2, 18)
    disk(cv, x-120, y+40, 30, GOLD, .3); disk(cv, x+120, y+40, 30, GOLD, .3)
    ink(cv, [(x-120, y+40), (x+120, y+40) if on else (x+70, y-90)], 30); ink(cv, [(x-120, y+40), (x+120, y+40) if on else (x+70, y-90)], 16, '#dce3ea', v=0)
    disk(cv, x, y-190, 74, GOLD if on else BK, .25)
    if on: halo(cv, x, y-190, 230, '#ffe27a', .85)
    text(cv, '1' if on else '0', x, y+260, 190, '#8dff70' if on else '#ff8a70', 900, out='#10131c', ow=22)
def heading(cv, s, c='#ffd23f', size=80, y=360): title(cv, s, y, 1, size, c)
def tag(cv, s, x, y, tx, ty, size=54): label(cv, s, x, y, tx, ty, size)
def signal(cv, pts_, c='#5fd8ff'):
    ink(cv, pts_, 14, c, .9, v=0)
    for p in pts_[1:-1]: halo(cv, p[0], p[1], 70, '#ffffff', .9)

# ===================== 24 kadr
def k01(c): room(c); monitor(c, 540, 700, .9); tower(c, 830, 1050, .55); keyb(c, 400, 1300, .72); heading(c, 'КОМПЮТЕР', size=120); heading(c, 'чӣ тавр кор мекунад?', '#ffffff', 66, 480)
def k02(c):
    room(c); tower(c, 540, 860, 1.05, glow_=1); halo(c, 345, 1259, 260, '#ffffff', .8); finger(c, 350, 1275, .8)
    for i in range(16): a = i*.3927; ink(c, [(345+90*math.cos(a), 1259+90*math.sin(a)), (345+(170+60*(i % 2))*math.cos(a), 1259+(170+60*(i % 2))*math.sin(a))], 9, '#bfefff', v=0)
    heading(c, 'ПАХШ!', '#5fd8ff', 130)
def k03(c): room(c); tower(c, 500, 870, .98, open_=True); arm(c, SOLDIER, (792, 560), 204, (1000, 720), (1300, 860), 'grip', 1.2); heading(c, '«КОРПУС»')
def k04(c): room(c); psu(c, 470, 820, 1.25); tag(c, '«БЛОК ПИТАНИЯ»', 540, 450, 420, 640); heading(c, 'манбаи барқ', '#ffffff', 60, 1230)
def k05(c):
    board(c, 0); heading(c, '220 В → 12 В')
    w = [(60+i*8, 700-140*math.sin(i*.19)) for i in range(122)]; ink(c, w, 14, '#ff6a4a', v=0); psu(c, 500, 940, .66); ink(c, [(80, 1280), (1000, 1280)], 16, '#8dff70', v=0)
    text(c, 'аз розетка', 540, 500, 46, '#ff8a70', 900, out='#10131c', ow=10); text(c, 'паст ва ҳамвор', 540, 1360, 50, '#8dff70', 900, out='#10131c', ow=10)
def k06(c): room(c); board_mb(c); tag(c, '«МАТЕРИНСКАЯ ПЛАТА»', 540, 300, 540, 440, 58)
def k07(c):
    micro(c, 2); c.save(); cam(c, 540, 860, 1.12, 0, 540, 860); board_mb(c)
    for p in ([(485, 695), (485, 900), (790, 900), (790, 760)], [(485, 695), (270, 695), (270, 1013), (600, 1013)], [(485, 695), (640, 660), (720, 1200), (790, 1220)]): signal(c, p)
    c.restore(); heading(c, 'РОҲҲОИ СИГНАЛ', '#5fd8ff', 66, 280)
def k08(c): board(c, 0); chip(c, 540, 820, 300, .6); tweezers(c, 800, 640, -35, 1.0, 60); tag(c, '«ПРОЦЕССОР»', 540, 400, 470, 650); heading(c, 'МАҒЗ', '#ffffff', 80, 1260)
def k09(c):
    micro(c, 5); g = np.random.default_rng(2)
    for j in range(13):
        for i in range(10):
            x, y = 90+i*100, 470+j*76; on = g.random() < .45; box(c, x-34, y-24, x+34, y+24, GOLD if on else BL, .1, 8)
            if on: halo(c, x, y, 66, '#ffe27a', .6)
            ink(c, [(x+34, y), (x+66, y)], 3, '#5fd8ff', .5, v=0)
    heading(c, '«ТРАНЗИСТОР»'); text(c, 'миллиардҳо', 540, 1540, 62, '#ffffff', 900, out='#10131c', ow=12)
def k10(c): board(c, 0); switch(c, 290, 860, True); switch(c, 790, 860, False); heading(c, 'КАЛИДЧА', '#ffffff')
def k11(c):
    micro(c, 9); g = np.random.default_rng(8)
    for i in range(170):
        x, y = g.uniform(0, 1080), g.uniform(300, 1500); s = g.uniform(30, 110); text(c, '01'[g.integers(2)], x, y, s, '#7ff5c0', 900, a=.15+.55*(s/110))
    heading(c, '0 ва 1', '#8dff70', 180, 800)
def k12(c): board(c, 0); keyb(c, 540, 1340, .8, 'A'); text(c, 'A', 540, 720, 380, '#ffffff', 900, out='#10131c', ow=24); bits(c, '01000001', 1085, 68)
def k13(c): room(c); board_mb(c); fan(c, 485, 695, 215, .3); arm(c, SOLDIER, (715, 540), 204, (960, 690), (1280, 830), 'grip', 1.2); tag(c, '«КУЛЕР»', 540, 330, 480, 520, 70)
def k14(c):
    board(c, 0); chip(c, 540, 1180, 200, 0); halo(c, 540, 1100, 300, '#ff5a20', .8)
    for i in range(12): box(c, 320+i*38, 800, 342+i*38, 990, AL, .1*(i % 3), 5)
    fan(c, 540, 640, 200, 1.1)
    for k in (-1, 1):
        for j in range(3): x = 540+k*(250+j*60); ink(c, cat([(x, 1050), (x+k*50, 880), (x+k*10, 700), (x+k*70, 520)], False, 10), 12, '#ff8a3a', .9-j*.2, v=0)
    heading(c, 'ГАРМӢ БЕРУН', '#7fd0ff', 74, 330)
def k15(c): room(c); ram(c, 540, 830, 1.35, -14); tweezers(c, 930, 690, -30, 1.0, 40); tag(c, '«ОПЕРАТИВНАЯ ПАМЯТЬ»', 540, 440, 420, 760, 52); heading(c, 'хотираи корӣ', '#ffffff', 60, 1230)
def k16(c):
    board(c, 0)
    for x, on in ((300, True), (780, False)):
        ram(c, x, 800, .62, -90)
        if on:
            for i, t_ in enumerate(('АКС', 'БОЗӢ', 'САЙТ')): box(c, x+70, 640+i*130, x+220, 730+i*130, BL, .2, 14); text(c, t_, x+145, 700+i*130, 40, '#ffffff', 900)
        else:
            g = np.random.default_rng(1)
            for i in range(60): cv_x, cv_y = x+g.uniform(40, 260), g.uniform(560, 1100); c.drawCircle(cv_x, cv_y, g.uniform(3, 14), pt('#bfe6ff', g.uniform(.2, .7)))
    text(c, 'барқ ҳаст', 300, 1200, 56, '#8dff70', 900, out='#10131c', ow=12); text(c, 'барқ нест', 780, 1200, 56, '#ff8a70', 900, out='#10131c', ow=12); heading(c, 'ТЕЗ, ВАЛЕ...', '#ffffff', 76)
def k17(c): room(c); ssd(c, 500, 850, 1.15); tag(c, '«SSD»', 760, 390, 600, 560, 80); heading(c, 'анбор', '#ffffff', 66, 1350)
def k18(c):
    board(c, 0); ssd(c, 540, 1050, .72)
    for i, (t_, x, C) in enumerate((('АКС', 260, BL), ('БОЗӢ', 540, RD), ('ФИЛМ', 820, GOLD))):
        box(c, x-110, 470+40*(i % 2), x+110, 650+40*(i % 2), C, .25, 24); text(c, t_, x, 585+40*(i % 2), 56, '#ffffff', 900, out='#10131c', ow=10); arrow(c, x+(540-x)*.35, 730, 90-math.degrees(math.atan((540-x)/300)), 100, 30, '#8dff70')
    heading(c, 'БЕ БАРҚ ҲАМ МЕМОНАД', '#8dff70', 60, 330)
def k19(c): room(c, '#b0e8ff'); gpu(c, 540, 830, 1.08); tag(c, '«ВИДЕОКАРТА»', 540, 440, 520, 660, 66)
def k20(c):
    board(c, 0); monitor(c, 540, 680, 1.0)
    g = np.random.default_rng(6)
    for j in range(9):
        for i in range(16):
            v = j/9
            col_ = ('#8fd8ff', '#5ab4f0')[(i+j) % 2] if j < 4 else ('#2f9e58', '#23804a')[(i*j) % 2]
            if (i-12)**2+(j-2)**2 < 3: col_ = '#ffd23f'
            if i < 10+g.integers(0, 2) or j < 5: c.drawRect(skia.Rect.MakeXYWH(162+i*47.5, 442+j*50, 45, 48), pt(col_))
    gpu(c, 540, 1270, .6); heading(c, 'миллионҳо нуқта', '#ffffff', 68, 300)
def flow(c, hl, ch):
    micro(c, 3); keyb(c, 300, 1320, .55, 'A'); chip(c, 790, 1150, 110, 0); gpu(c, 320, 850, .55); monitor(c, 700, 560, .62, ch)
    seg_ = [[(300, 1250), (450, 1150), (680, 1150)], [(790, 1040), (750, 900), (560, 850)], [(320, 750), (320, 560), (440, 560)]]
    for i, p in enumerate(seg_): signal(c, p, '#ffe27a') if i < hl else ink(c, p, 8, '#4a6070', v=0)
def k21(c): board(c, 0); keyb(c, 540, 900, 1.15, 'A'); finger(c, 185, 915, 1.0); heading(c, 'ПАХШИ «A»', '#ffd23f', 90, 430)
def k22(c): flow(c, 1, ''); heading(c, 'СИГНАЛ → CPU', '#ffe27a', 68, 300)
def k23(c): flow(c, 3, 'A'); heading(c, '< 1 СОНИЯ', '#8dff70', 96, 300)
def k24(c):
    room(c, '#ff9a6a'); board_mb(c); chip(c, 485, 695, 150, 0); halo(c, 485, 695, 420, '#ff2a10', .85)
    g = np.random.default_rng(5)
    for i in range(16): x = 340+g.uniform(0, 290); y = 650-i*22; halo(c, x, y, 70+i*5, '#c8b8b0', .5)
    fan(c, 850, 500, 105, .9); arm(c, SOLDIER, (940, 420), 215, (1130, 520), (1400, 650), 'grip', 1.1)
    heading(c, '100 °C !', '#ff5a3a', 150, 1420)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, 1080, 1920), pt('#ff2010', .10))

K = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21, k22, k23, k24]
CAP = ['Компютер чӣ тавр кор мекунад?', 'Санҷиш: як тугма — миллиардҳо амал', 'Ин «корпус»: паҳлӯяш кушода мешавад', 'Ин «блок питания»: манбаи барқ', 'Барқро паст ва ҳамвор мекунад', 'Ин «материнская плата»', 'Ҳамаи қисмҳо бо ҳам гап мезананд', 'Ин «процессор»: мағз',
       'Миллиардҳо «транзистор»', 'Ҷараён ҳаст: 1. Нест: 0', 'Танҳо ҳамин ду рақам', 'Ҳарфи «A» = 01000001', 'Ин «кулер»', 'Аз гармӣ нигоҳ медорад', 'Ин «оперативная память»', 'Бе барқ ҳама чизро фаромӯш мекунад',
       'Ин «SSD»: анбор', 'Бе барқ ҳам мемонанд', 'Ин «видеокарта»', 'Расми экранро месозад', 'Ту «A»-ро пахш мекунӣ', 'Процессор коркард мекунад', 'Ҳарф дар экран!', 'Санҷиши охир: бе кулер → хомӯш']

if __name__ == '__main__':
    W, H, G, CH, HD = 420, 747, 18, 62, 90
    s = skia.Surface(1080, 1920); c = s.getCanvas(); os.makedirs(HERE+'/out', exist_ok=True); frames = []
    for f in K:
        c.clear(skia.ColorBLACK); c.save(); f(c); ilmafzo(c); c.restore()
        frames.append(cv2.resize(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], (W, H), interpolation=cv2.INTER_AREA))
    for p in range(2):
        SW, SH = 4*W+5*G, HD+3*(H+CH)+4*G
        sh = skia.Surface(SW, SH); d = sh.getCanvas(); d.clear(col('#0d1017'))
        text(d, f'КОМПЮТЕР — сториборд {p+1}/2', SW/2, 62, 46, '#ffd23f', 900)
        for n in range(12):
            i = p*12+n; x = G+(n % 4)*(W+G); y = HD+(n//4)*(H+CH+G)
            im = np.dstack([frames[i], np.full((H, W), 255, np.uint8)]).copy()
            d.drawImage(skia.Image.fromarray(im, colorType=skia.kBGRA_8888_ColorType), x, y)
            fs = 25; fw = font(700, fs).measureText(CAP[i])
            if fw > W-52: fs = fs*(W-52)/fw
            text(d, str(i+1), x+20, y+H+40, 32, '#ffd23f', 900); text(d, CAP[i], x+W/2+20, y+H+38, fs, '#e8eef8', 700)
        a = sh.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]
        cv2.imwrite(f'{HERE}/out/storib_{p+1}.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 90])
