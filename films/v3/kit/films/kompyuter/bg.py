"""fon: tungi ustaxona. Boy chiziladi -> blur -> ustidan tirik qatlam (yomg'ir, chiroqlar, ventilyator, chang)"""
import math, random, numpy as np, cv2, skia
from core import col, pt, text
from art import P, RR, OV, lin, rad, glow, rect, line, box, body, fan, screw, gpu, motherboard, ram, psu, cable

TABLE = 1150
def arr(s): return s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).copy()
def img(a): return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kBGRA_8888_ColorType)
WIN = (90, 250, 520, 800)

def wall(cv):
    g = random.Random(5)
    cv.drawPaint(lin((0, 0), (0, TABLE), ['#141026', '#222046', '#2a2140']))
    for r in range(22):          # g'isht
        for c in range(9):
            x, y = c*140-(70 if r % 2 else 0), r*54
            rect(cv, x+3, y+3, x+137, y+51, g.choice(('#3b2a4a', '#342648', '#402b42', '#2e2748')), .75, 5)
    # deraza: tungi shahar
    x0, y0, x1, y1 = WIN
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(*WIN))
    cv.drawPaint(lin((0, y0), (0, y1), ['#0a1440', '#27408a', '#d0668a']))
    glow(cv, 420, 340, 130, '#fff2d0', .9); cv.drawCircle(420, 340, 40, pt('#fff6e0'))
    for layer, (c, base, hmin, hmax) in enumerate((('#1e2a5c', 800, 190, 350), ('#111a3c', 800, 100, 260))):
        x = x0-20
        while x < x1:
            w = g.randint(46, 90); h = g.randint(hmin, hmax); rect(cv, x, base-h, x+w, base, c)
            for wy in range(base-h+12, base-10, 24):
                for wx in range(x+8, x+w-10, 18):
                    if g.random() < .42: rect(cv, wx, wy, wx+8, wy+12, g.choice(('#ffd27a', '#ffe9b0', '#7fd8ff', '#ff9ac0')), .95)
            x += w+g.randint(2, 10)
    cv.restore()
    for a, b in (((x0, y0), (x1, y0)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1)), (((x0+x1)//2, y0), ((x0+x1)//2, y1)), ((x0, 500), (x1, 500))):
        line(cv, [a, b], '#6a4a3a', 22); line(cv, [a, b], '#a57a58', 7)
    box(cv, x0-30, y1+8, x1+30, y1+36, 6, ('#9a6c48', '#5a3a24'), depth=10)
    # asboblar taxtasi
    box(cv, 590, 230, 1020, 640, 14, ('#6a4c34', '#3f2c1f'), depth=16, sh=True)
    for i in range(14):
        for j in range(13): cv.drawCircle(612+i*30, 255+j*30, 4, pt('#1d130c', .9))
    for x, kind in zip((640, 700, 760, 820), 'wwsd'):
        if kind == 'w':
            line(cv, [(x, 300), (x, 470)], '#c2ccd8', 22); cv.drawCircle(x, 292, 25, pt('#c2ccd8', 1, 14)); rect(cv, x-7, 255, x+7, 290, '#3f2c1f'); cv.drawCircle(x, 476, 18, pt('#c2ccd8', 1, 10))
        else:
            box(cv, x-15, 280, x+15, 390, 12, ('#ff9a1e', '#b85a04') if kind == 's' else ('#2fa0e0', '#12598a'), depth=8); line(cv, [(x, 390), (x, 480)], '#dfe5ec', 10)
    for k, r in enumerate((62, 44, 30)): cv.drawCircle(930, 370, r, pt(('#2a313d', '#c4241c', '#d9a81c')[k], 1, 13))
    for k, x in enumerate((650, 730, 810, 900)): line(cv, [(x, 520), (x+20, 610)], '#c2ccd8', 9); line(cv, [(x+34, 520), (x+14, 610)], '#c2ccd8', 9); cv.drawCircle(x+17, 570, 8, pt('#c4241c'))
    # neon
    for w, al, bl in ((26, .35, 18), (10, 1, 0)):
        cv.drawPath(RR(610, 80, 1000, 186, 30), pt('#ff4fa8', al, w, bl))
    text(cv, 'ILM LAB', 805, 162, 68, '#ffe9f4', 900, out='#ff4fa8', ow=10)
    # tokchalar
    for sy, x0_, x1_ in ((720, 600, 1060), (920, 40, 420), (930, 640, 1060)):
        box(cv, x0_, sy, x1_, sy+22, 4, ('#8a5f40', '#4a301e'), depth=14, sh=True)
        x = x0_+20
        while x < x1_-60:
            k = g.randrange(4)
            if k == 0:                      # kitoblar
                for i in range(g.randint(2, 5)):
                    w = g.randint(20, 34); h = g.randint(90, 140); c = g.choice(('#c4483c', '#2f86c0', '#d9a81c', '#4ea860', '#8a5ac0', '#e07a3a'))
                    rect(cv, x, sy-h, x+w, sy, c, 1, 3); rect(cv, x, sy-h+18, x+w, sy-h+26, '#f4ecd8', .8); x += w+2
                x += 14
            elif k == 1:                    # banka
                rect(cv, x, sy-96, x+70, sy, '#8fd0e8', .35, 14); rect(cv, x+6, sy-112, x+64, sy-94, '#aab4c2', 1, 5)
                for i in range(30): cv.drawCircle(x+g.uniform(10, 60), sy-g.uniform(8, 60), 6, pt(g.choice(('#dfe5ec', '#d7a62c', '#8b95a3')), 1, 3))
                x += 92
            elif k == 2:                    # gul
                body(cv, P([(x+10, sy-60), (x+80, sy-60), (x+66, sy), (x+24, sy)]), ['#d8784a', '#8a3c20'], depth=4, sh=False)
                for i in range(26):
                    a = g.uniform(-2.9, -.25); r = g.uniform(35, 95); q = (x+45+r*math.cos(a), sy-62+r*math.sin(a))
                    line(cv, [(x+45, sy-60), q], '#2f7a48', 3); cv.save(); cv.translate(*q); cv.rotate(math.degrees(a)); cv.drawOval(skia.Rect.MakeLTRB(-20, -9, 20, 9), pt(g.choice(('#3fa060', '#2f8a50', '#5ab870')))); cv.restore()
                x += 110
            else:                           # eski qurilma
                box(cv, x, sy-90, x+130, sy, 10, ('#c9c0a8', '#8a8270'), depth=8)
                rect(cv, x+12, sy-76, x+90, sy-20, '#10261c', 1, 8)
                for i in range(4): line(cv, [(x+20, sy-64+i*12), (x+20+g.randint(20, 60), sy-64+i*12)], '#5aff9a', 3)
                for i in range(3): cv.drawCircle(x+110, sy-66+i*22, 7, pt('#3a3428'))
                x += 148
    # yon monitor
    box(cv, 30, 960, 330, 1140, 12, ('#20252d', '#0b0e13'), depth=12, sh=True); rect(cv, 44, 974, 316, 1124, '#0b1a2c')
    for i in range(10): line(cv, [(58+g.randrange(0, 40, 12), 992+i*13), (110+g.randrange(20, 190), 992+i*13)], g.choice(('#5aff9a', '#5fd8ff', '#ffd27a', '#ff8ac0')), 4)
    # osma chiroqli sim
    pts_ = [(x, 30+34*math.sin(x*.0125)**2) for x in range(0, 1081, 20)]; line(cv, pts_, '#0c0a14', 4)
def table(cv):
    g = random.Random(9)
    cv.drawRect(skia.Rect.MakeLTRB(0, TABLE, 1080, 1920), lin((0, TABLE), (0, 1920), ['#7a5034', '#4a2e1f', '#1e120c']))
    for i in range(120):
        y = TABLE+g.random()**1.3*770; x = g.uniform(-100, 1080); line(cv, [(x, y), (x+g.uniform(80, 340), y+g.uniform(-4, 4))], g.choice(('#2e1b10', '#a5704a')), g.uniform(1.5, 4), .5)
    line(cv, [(0, TABLE), (1080, TABLE)], '#e0a878', 7, .8)
    # antistatik gilamcha
    mat = P([(130, TABLE+40), (950, TABLE+40), (1090, 1700), (-10, 1700)]); body(cv, mat, ['#1f5c72', '#123a4c', '#0d2836'], '#06141c', 14)
    cv.save(); cv.clipPath(mat, True)
    for i in range(-8, 9): line(cv, [(540+i*62, TABLE+40), (540+i*92, 1700)], '#7fd0e8', 2, .22)
    for y in (1230, 1285, 1350, 1425, 1510, 1610): line(cv, [(0, y), (1080, y)], '#7fd0e8', 2, .22)
    cv.restore()
    # stol ustidagi mayda narsalar
    for i in range(26): screw(cv, g.uniform(40, 210), g.uniform(1740, 1850), g.uniform(9, 15), g.random()*6)
    for c, q in (('#c4241c', [(860, 1780), (990, 1690), (1020, 1900), (1160, 1800)]), ('#d9a81c', [(900, 1860), (970, 1720), (1100, 1760), (1140, 1700)])): cable(cv, q, c, 16)
    box(cv, 40, 1180, 160, 1215, 8, ('#2a313d', '#10141b'), depth=10)
    for i in range(5): cv.drawCircle(56+i*22, 1190, 8, pt(('#dfe5ec', '#d7a62c')[i % 2]))
    ram(cv, 930, 1790, .3, -18)
def lights(cv):
    glow(cv, 805, 135, 380, '#ff4fa8', .22); glow(cv, 180, 1040, 300, '#4fd8ff', .16); glow(cv, 540, 1180, 720, '#ffd9a0', .20); glow(cv, 300, 500, 420, '#6a80ff', .14)

class Room:
    def __init__(s, blur=6.0):
        su = skia.Surface(1080, 1920); c = su.getCanvas(); c.clear(skia.ColorBLACK); wall(c); table(c); lights(c)
        a = arr(su); far = cv2.GaussianBlur(a, (0, 0), blur); near = cv2.GaussianBlur(a, (0, 0), blur*.45)
        k = np.clip((np.arange(1920)-TABLE+60)/240, 0, 1)[:, None, None]            # stol biroz aniqroq
        a = (far*(1-k)+near*k).astype(np.float32)
        yy, xx = np.mgrid[0:1920, 0:1080]; v = 1-.42*np.clip(((xx-540)/760)**2+((yy-900)/1150)**2, 0, 1.3)
        a[..., :3] *= (v*.92)[..., None]; a[..., 3] = 255
        s.im = img(a.clip(0, 255).astype(np.uint8))
    def draw(s, cv, t):
        cv.drawImage(s.im, 0, 0)
        g = random.Random(3); x0, y0, x1, y1 = WIN
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x0+8, y0+8, x1-8, y1-8))                  # yomg'ir
        for i in range(90):
            x = x0+g.random()*(x1-x0); y = y0+(g.random()*560+t*(700+300*g.random())) % 580-20
            line(cv, [(x, y), (x-7, y+34)], '#cfe4ff', 2, .28)
        cv.restore()
        for i in range(15):                                                                  # girlyanda
            x = 40+i*72; y = 46+34*math.sin(x*.0125)**2; c = ('#ffd27a', '#ff6ab0', '#6ad8ff', '#8dff9a')[i % 4]; k = .55+.45*math.sin(t*3+i*1.7)
            glow(cv, x, y, 34, c, .5*k); cv.drawCircle(x, y, 8, pt(c, .5+.5*k))
        for i, (x, y, c) in enumerate(((140, 1000, '#5aff9a'), (990, 690, '#5fd8ff'), (690, 900, '#ff5a4a'), (80, 1196, '#8dff9a'), (370, 860, '#ffd27a'))):
            if math.sin(t*5+i*2.1) > -.2: glow(cv, x, y, 26, c, .85)
        cv.saveLayerAlpha(None, 110); fan(cv, 1012, 815, 62, t*9, 7, '#5fd8ff'); cv.restore()
        for i in range(70):                                                                  # chang va bokeh
            x = (g.random()*1140+math.sin(t*.5+i)*26) % 1100-10; y = (g.random()*1800-t*(8+22*g.random())) % 1900
            r = 2+g.random()**3*16; glow(cv, x, y, r*2, g.choice(('#ffd9a0', '#9fe0ff', '#ff9ac8')), .10+.20*g.random() if r > 7 else .45)
