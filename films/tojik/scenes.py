"""Sahnalar. Har biri f(c, t): t = qo'shiq vaqti (harakat uchun)."""
import math, random
import skia
from art import *
from people import *

NIGHT = ('#070a1e', '#1d2a5c', '#4a3f7a')
DAWN = ('#2a0d33', '#a3213a', '#f2792b', '#ffd46a')
BLOOD = ('#1a0308', '#7a0a1c', '#d81e2c')
TEAL = ('#04141c', '#0d4650', '#2fa39a', '#e8d9a0')
GOLD = ('#3a1604', '#b4520c', '#ffb52e', '#fff0a8')


def sky(c, cols, h=1080):
    grad(c, (-400, -400, 2320, h + 200), cols)


def sun(c, x, y, r, col='#fff2b0', halo='#ff9a2e'):
    glow(c, x, y, r * 3.2, halo, .8)
    c.drawCircle(x, y, r, fill(col))
    for i in range(4):
        c.drawRect(skia.Rect(x - r, y + r * (.25 + i * .2), x + r, y + r * (.25 + i * .2) + 3 + i * 3), fill(halo, .7))


def stars(c, n=160, seed=2, h=600):
    rnd = random.Random(seed)
    for _ in range(n):
        c.drawCircle(rnd.uniform(-100, 2020), rnd.uniform(-50, h), rnd.uniform(.8, 2.6), fill('#dfe8ff', rnd.uniform(.3, 1)))


def rocks(c, y, col='#140b14', rim='#ff9a3c', seed=4):
    rnd = random.Random(seed)
    x = -150
    while x < 2050:
        w, h = rnd.uniform(160, 420), rnd.uniform(50, 160)
        cel(c, P([(x, 1200), (x + w * .1, y - h * .3), (x + w * .42, y - h), (x + w * .7, y - h * .6), (x + w, y), (x + w * 1.1, 1200)], smooth=False),
            col, mix(col, INK, .6), rim, 6, sh=(-50, 20), rm=(5, -8))
        x += w * .7


def crowd(c, y, n, h, col, rim, t=0, seed=8, fists=True):
    rnd = random.Random(seed)
    for i in range(n):
        x = -40 + i * (2000 / n) + rnd.uniform(-30, 30); hh = h * rnd.uniform(.82, 1.15)
        yy = y + rnd.uniform(-20, 30) + math.sin(t * 12.3 + i) * 6
        body = union([capsule((x, yy), (x, yy + hh), hh * .2, hh * .3), capsule((x, yy - hh * .3), (x, yy - hh * .29), hh * .15, hh * .15)])
        if fists and i % 2 == 0:
            d = 1 if i % 4 else -1
            body = union([body, capsule((x + d * hh * .15, yy + hh * .05), (x + d * hh * .42, yy - hh * .5), hh * .075, hh * .06),
                          capsule((x + d * hh * .42, yy - hh * .52), (x + d * hh * .44, yy - hh * .58), hh * .085, hh * .085)])
        cel(c, body, col, None, rim, 4, rm=(6, -6))


# ---- kirish ----
def eyes(c, t, state='closed', L=HERO, bg='#05060f', refl=False, z=5.2):
    c.clear(C(bg))
    head(c, 960, 540 + 14 * z, 100 * z, L, eyes=state)
    if refl:
        for d in (-1, 1):
            ex, ey = 960 + d * 42 * z, 540 + 14 * z - 9 * z
            c.save(); cl = skia.Path(); cl.addCircle(ex, ey, 12.5 * z); c.clipPath(cl, doAntiAlias=True)
            flag(c, ex - 9 * z, ey - 7 * z, 18 * z, 12 * z, t, 6, True); c.restore()
            c.drawCircle(ex + 5 * z, ey - 5 * z, 3 * z, fill('#ffffff'))
    grad(c, (0, 0, 1920, 200), ('#05060f', '#05060f00')) if False else None


def horse_wide(c, t):
    sky(c, DAWN); rays(c, 960, 640, 26, 260, 1500, '#ffe29a', .16); sun(c, 960, 640, 290)
    ridge(c, 830, 260, '#5a1a38', 11, rim='#ffb84a')
    for x in (120, 290, 1630, 1800):  # Taxti Jamshid ustunlari
        cel(c, capsule((x, 250), (x, 900), 34, 42), '#3a1024', '#1c0612', '#ffb84a', 5, sh=(-30, 0))
        for k in range(-2, 3):
            brush(c, [(x + k * 13, 270), (x + k * 16, 860)], 4, '#1c0612')
        cel(c, P([(x - 90, 205, 1), (x - 40, 175), (x, 215), (x + 40, 175), (x + 90, 205, 1), (x + 50, 250), (x - 50, 250)]), '#3a1024', None, '#ffb84a', 5)
    rocks(c, 990)
    horseman(c, 860 + math.sin(t * 2) * 10, 880 - abs(math.sin(t * 12.3)) * 26, 165)
    for i in range(14):
        glow(c, 500 - i * 40, 900 + math.sin(i * 7) * 30, 90, '#c2622a', .25)


def horse_close(c, t):
    sky(c, BLOOD); speed(c, 1100, 450, 120, 380, '#ffb84a', .35)
    cloud(c, 1500, 900, 900, '#3a0712', '#ff5a36', 3)
    horse_head(c, 900, 420, 260, 1, t=t)
    sparks(c, 40, (0, 500, 1920, 1080))


def throne(c, t, empty=False, cy=0):
    sky(c, ('#12041f', '#3b1260', '#8a2a78'))
    rays(c, 960, 380, 30, 240, 1600, '#ffcf6a', .13)
    for i in range(12):  # farr halqasi
        r = 330 + i % 2 * 26
    c.drawCircle(960, 400, 350, stroke('#f2b736', 16)); c.drawCircle(960, 400, 388, stroke('#f2b736', 5))
    for i in range(36):
        a = i / 36 * 6.283 + t * .2
        c.drawCircle(960 + 370 * math.cos(a), 400 + 370 * math.sin(a), 8, fill('#fff0b0'))
    for x in (160, 1760):
        cel(c, capsule((x, 60), (x, 1100), 62, 74), '#2c0e4a', '#140422', '#ffb84a', 6, sh=(-50, 0), halftone=True)
    back = P([(640, 900, 1), (640, 330), (760, 190), (960, 120), (1160, 190), (1280, 330), (1280, 900, 1)])
    cel(c, back, '#7a1024', '#40060f', '#ffb84a', 8, sh=(-90, 0))
    for d in (-1, 1):
        x = 960 + d * 400
        cel(c, P([(x - 80, 1000), (x - 100, 800), (x - 60, 690), (x + d * 40, 650), (x + d * 100, 720, 1), (x + d * 40, 730), (x + 60, 800), (x + 80, 1000)]),
            '#c9962c', '#6e4a0c', '#fff0b0', 6, sh=(-40, 0))
        c.drawCircle(x + d * 30, 700, 12, fill(INK))
    cel(c, P([(560, 860, 1), (1360, 860, 1), (1420, 1000, 1), (500, 1000, 1)], smooth=False), '#f2b736', '#8a5a14', '#fff0b0', 7, sh=(-200, 0))
    for y, w in ((1000, 560), (1050, 660)):
        cel(c, P([(960 - w, y), (960 + w, y), (960 + w, y + 90), (960 - w, y + 90)], smooth=False), '#4a1830', '#250a18', '#ffb84a', 6, sh=(-200, 0))


def king_wide(c, t):
    throne(c, t)
    limb(c, [(860, 790), (840, 900), (830, 990)], [60, 46, 36], '#2a1038', '#140420', '#ffb84a')
    limb(c, [(1060, 790), (1080, 900), (1090, 990)], [60, 46, 36], '#2a1038', '#140420', '#ffb84a')
    body = P([(830, 500), (960, 470), (1090, 500), (1130, 700), (1160, 860), (760, 860), (790, 700)])
    cel(c, body, KAYON.coat, KAYON.coat_d, '#ffb84a', 6, sh=(-70, 0))
    brush(c, [(900, 500), (960, 700), (960, 858)], 24, '#f2b736'); brush(c, [(1020, 500), (962, 690)], 24, '#f2b736')
    for d in (-1, 1):
        limb(c, [(960 + d * 130, 540), (960 + d * 230, 680), (960 + d * 300, 710)], [62, 48, 40], KAYON.coat, KAYON.coat_d, '#ffb84a')
        hand(c, 960 + d * 325, 720, 62, 0 if d > 0 else math.pi, KAYON, 'fist', 1, False)
    head(c, 960, 380, 88, KAYON)


def king_face(c, t):
    sky(c, ('#12041f', '#4a1668', '#b03a6a')); rays(c, 960, 400, 34, 300, 1800, '#ffcf6a', .18)
    glow(c, 960, 260, 520, '#ffb52e', .45)
    head(c, 960, 500, 290, KAYON, turn=.1)


def crown_close(c, t):
    sky(c, ('#1a0526', '#5a1e7a')); rays(c, 960, 620, 40, 200, 1700, '#ffd46a', .22); glow(c, 960, 520, 700, '#ffb52e', .5)
    crown(c, 960, 700, 420)
    sparks(c, 60, (300, 100, 1620, 900), '#ffe79a', (2, 7), int(t * 10))


def lightning(c, x0, y0, x1, y1, seed, w=12):
    rnd = random.Random(seed)
    pts = [(x0, y0)]
    for i in range(1, 9):
        k = i / 9
        pts.append((x0 + (x1 - x0) * k + rnd.uniform(-70, 70), y0 + (y1 - y0) * k))
    pts.append((x1, y1))
    p = P(pts, False, False)
    for wid, col, a in ((w * 5, '#6aa8ff', .25), (w * 2, '#bfe0ff', .6), (w * .7, '#ffffff', 1)):
        c.drawPath(p, stroke(col, wid, a))


def storm(c, t):
    sky(c, ('#05040f', '#1c1a44', '#54406a'))
    for i, (x, y, w) in enumerate(((300, 180, 800), (1100, 90, 900), (1750, 260, 700), (700, 330, 600))):
        cloud(c, x + math.sin(t + i) * 30, y, w, '#1a1636', '#7a7ad0', i + 2)


def rostam_full(c, t):
    storm(c, t); lightning(c, 1500, -20, 1350, 820, int(t * 8)); lightning(c, 330, -20, 520, 700, int(t * 8) + 3, 8)
    ridge(c, 920, 300, '#241636', 5, rim='#8fb4ff')
    rocks(c, 1040, rim='#8fb4ff')
    hx, hy = figure(c, 900, 990, 800, ROSTAM, 'mace')
    mace(c, hx + 10, hy - 20, .35, 100)
    hand(c, hx, hy, 34, -1.2, ROSTAM, 'fist', 1, False)


def mace_close(c, t):
    sky(c, BLOOD); speed(c, 960, 430, 130, 420, '#ffd27a', .5)
    mace(c, 930, 760, .2 + math.sin(t * 20) * .01, 185)
    hand(c, 950, 880, 190, -1.37, ROSTAM)
    lightning(c, 1700, -20, 1150, 250, int(t * 10))
    sparks(c, 50, (500, 0, 1500, 600))


def rostam_face(c, t):
    storm(c, t); speed(c, 960, 500, 80, 620, '#bfe0ff', .4)
    lightning(c, 1650, -20, 1500, 1100, int(t * 9))
    head(c, 960, 470, 300, ROSTAM, turn=-.2, eyes='narrow', mouth='shout', light=1)


def hero_reveal(c, t, pose='stand', camy=0):
    sky(c, DAWN); rays(c, 960, 720, 30, 250, 1700, '#ffe29a', .18); sun(c, 960, 720, 200)
    flag(c, 130, 70, 1650, 660, t, 46)
    ridge(c, 930, 260, '#3a1230', 21, snow='#e98a7a', rim='#ffd46a')
    rocks(c, 1050)
    figure(c, 960, 1035, 690, HERO, pose, t=t)


def hero_face(c, t, mouth='set', bg=BLOOD, turn=0, eyes='open'):
    sky(c, bg); rays(c, 960, 500, 36, 330, 1800, '#ffcf6a', .2)
    flag(c, -200, -60, 2300, 1100, t, 60, False); c.drawRect(skia.Rect(-400, -400, 2400, 1500), fill('#26000e', .55))
    dots(c, skia.Rect(1100, 0, 1920, 1080), '#000000', 22, 4, .25)
    head(c, 960, 500, 300, HERO, turn=turn, mouth=mouth, eyes=eyes)
    cel(c, P([(380, 1300), (460, 1000), (760, 900), (900, 1080), (1020, 1080), (1160, 900), (1460, 1000), (1540, 1300)]), HERO.coat, HERO.coat_d, HERO.rim, 8, sh=(-120, 0))
    for a, b in (((760, 900), (960, 1200)), ((1160, 900), (960, 1200))):
        brush(c, [a, b], 46, '#f2b736', (.02, .02))


def fist(c, t, bg=BLOOD):
    sky(c, bg); speed(c, 960, 430, 150, 440, '#ffd27a', .55); glow(c, 960, 420, 640, '#ff6a2a', .5)
    limb(c, [(960, 1350), (955, 760)], [210, 150], HERO.coat, HERO.coat_d, HERO.rim, 9, sh=(-110, 0))
    cel(c, P([(800, 730, 1), (1110, 730, 1), (1122, 820, 1), (788, 820, 1)]), '#f2b736', '#9a5a10', '#fff0b0', 8, sh=(-90, 0))
    cel(c, P([(815, 735), (770, 560), (740, 380), (800, 300), (1130, 300), (1180, 380), (1170, 600), (1095, 735)]), SKIN, SKIN_D, '#ffd46a', 9, sh=(-80, 0))
    for i, (x, top) in enumerate(((790, 215), (895, 185), (1000, 195), (1100, 240))):
        cel(c, capsule((x, top + 62), (x + 4, 455), 57, 52), SKIN, SKIN_D, '#ffd46a', 9, sh=(-34, 0), rm=(9, -8))
        brush(c, [(x - 30, top + 118), (x, top + 130), (x + 32, top + 116)], 9, SKIN_D)
        brush(c, [(x - 26, 330), (x + 2, 340), (x + 30, 328)], 8)
    cel(c, union([capsule((745, 600), (880, 530), 78, 62), capsule((880, 530), (1060, 540), 62, 46)]), SKIN, SKIN_D, '#ffd46a', 9, sh=(0, -42), rm=(6, 9))
    brush(c, [(1010, 505), (1048, 515), (1070, 540)], 8)
    sparks(c, 26, (380, 80, 1540, 800))


def mountains(c, t):
    sky(c, ('#0b2a55', '#3f7fb8', '#f7b37a')); sun(c, 1450, 480, 110)
    for i in range(3):
        cloud(c, 250 + i * 700 + t * 8, 250 + i % 2 * 90, 520, '#e7c2c8', '#fff0d8', i + 9)
    ridge(c, 760, 520, '#5a6f9c', 3, 230, '#eef4ff', '#ffd9a0')
    ridge(c, 900, 440, '#34406c', 7, 200, '#cfdcf5', '#ffc070')
    ridge(c, 1060, 340, '#1b2040', 13, 170, None, '#ff9a4c')


def eagle_sky(c, t):
    mountains(c, t)
    eagle(c, 860 + (t % 3) * 90, 380, 130, math.sin(t * 6) * .5)


def eagle_close(c, t):
    sky(c, ('#3f7fb8', '#f7b37a', '#ffe0a0')); speed(c, 960, 500, 110, 500, '#ffffff', .5)
    eagle(c, 960, 560, 290, math.sin(t * 9) * .6, rim='#ffd46a')


def pamir(c, t):
    mountains(c, t)
    cel(c, P([(1000, 1250), (1150, 760), (1330, 560, 1), (1420, 640), (1520, 620), (1700, 900), (1950, 1250)], smooth=False), '#10122a', '#05060f', '#ffb060', 6, sh=(-80, 0))
    figure(c, 1335, 572, 170, HERO, 'fist', sil='#0b0a14', rim='#ffc070')
    brush(c, [(1366, 400), (1362, 572)], 7, INK)
    flag(c, 1366, 400, 150, 92, t, 14, True)


def hero_peak(c, t):
    sky(c, ('#122e5e', '#d9668a', '#ffc46a')); rays(c, 960, 900, 28, 300, 1800, '#fff0b0', .16)
    cloud(c, 420, 620, 800, '#c97aa0', '#ffe0b0', 4); cloud(c, 1600, 500, 700, '#c97aa0', '#ffe0b0', 5)
    ridge(c, 1180, 620, '#2a2450', 4, 300, '#ffd9d0', '#ffc070')
    cel(c, P([(420, 1250), (700, 930), (900, 880, 1), (1080, 890), (1240, 960), (1500, 1250)], smooth=False), '#171230', '#08050f', '#ffb060', 6, sh=(-90, 0))
    figure(c, 960, 892, 780, HERO, 'fist', t=t)


# ---- Koxi begazand: so'z qasri ----
def book_page(c, x, y, w, h, rot, seed=1):
    c.save(); c.translate(x, y); c.rotate(rot)
    path = P([(-w, -h * .8), (-w * .3, -h), (w, -h * .7), (w * .8, h), (-w * .2, h * .7), (-w * .9, h * .9)])
    cel(c, path, '#f3e2b4', '#b8955c', '#fff8dc', 3.5, sh=(-w * .4, 0), rm=(3, -3))
    rnd = random.Random(seed)
    for i in range(5):
        yy = -h * .55 + i * h * .28
        pts = [(-w * .65 + k * w * .2, yy + rnd.uniform(-5, 5)) for k in range(7)]
        brush(c, pts, max(2.5, h * .05), '#4a2a14', (.1, .2))
    c.restore()


def palace(c, t, bolt=False):
    storm(c, t)
    glow(c, 960, 520, 720, '#ffb52e', .5)
    gold, gd = '#e9b54a', '#8a5a1c'
    def tower(x, top, w):
        cel(c, P([(x - w, 900), (x - w * .86, top + w), (x + w * .86, top + w), (x + w, 900)], smooth=False), gold, gd, '#fff0b0', 6, sh=(-w * .8, 0))
        cel(c, P([(x - w * 1.05, top + w), (x - w * .9, top - w * .2), (x, top - w * 1.2, 1), (x + w * .9, top - w * .2), (x + w * 1.05, top + w)]), '#17808c', '#0a4650', '#a8f0e8', 6, sh=(-w * .7, 0))
        brush(c, [(x, top - w * 1.2), (x, top - w * 1.75)], 9, INK); c.drawCircle(x, top - w * 1.75, 12, fill('#ffd46a'))
        for k in range(3):
            yy = top + w * 2 + k * 140
            if yy < 860:
                cel(c, P([(x - w * .3, yy + 70, 1), (x - w * .3, yy + 14), (x, yy - 18, 1), (x + w * .3, yy + 14), (x + w * .3, yy + 70, 1)]), '#5a1a10', None, None, 4)
                glow(c, x, yy + 30, 50, '#ffcf6a', .7)
    tower(560, 420, 80); tower(1360, 420, 80); tower(720, 340, 70); tower(1200, 340, 70); tower(960, 260, 170)
    cel(c, P([(640, 900, 1), (640, 620, 1), (1280, 620, 1), (1280, 900, 1)], smooth=False), gold, gd, '#fff0b0', 7, sh=(-200, 0))
    for x in (720, 960, 1200):
        a = P([(x - 80, 900, 1), (x - 80, 740), (x, 660, 1), (x + 80, 740), (x + 80, 900, 1)])
        cel(c, a, '#3a1008', None, None, 6); glow(c, x, 800, 110, '#ffcf6a', .7)
    rnd = random.Random(4)
    for i in range(46):  # sahifalar - qasr poydevori
        book_page(c, 260 + rnd.random() * 1400, 920 + rnd.random() * 140, rnd.uniform(50, 100), rnd.uniform(26, 48), rnd.uniform(-35, 35), i)
    for i in range(16):
        a = i * .8 + t * .7
        book_page(c, 960 + math.cos(a) * (620 + i * 22), 470 + math.sin(a * 1.3) * 330, 44, 30, math.degrees(a), i)
    if bolt:
        lightning(c, 1100, -40, 975, 62, 5, 20); lightning(c, 250, -40, 500, 320, 9, 10)
        c.drawCircle(960, 560, 600, stroke('#bfe0ff', 10, .8)); glow(c, 975, 80, 260, '#cfe8ff', .9)
    rnd = random.Random(9)
    for _ in range(240):
        x, y = rnd.uniform(-100, 2000), rnd.uniform(-100, 1080)
        c.drawLine(x, y, x - 24, y + 70, stroke('#a8c0f0', 2.5, .35))


def pen(c, t):
    sky(c, ('#1c0c04', '#5a2a08')); glow(c, 620, 200, 900, '#ffb52e', .5)
    c.save(); c.translate(960, 640); c.rotate(-7)
    cel(c, P([(-800, -260), (0, -200), (800, -260), (860, 380), (0, 440), (-860, 380)], smooth=False), '#f3e2b4', '#c9a96c', '#fff8dc', 8, sh=(-260, 0))
    brush(c, [(0, -200), (0, 440)], 10, '#8a6a34')
    rnd = random.Random(2)
    for side in (-760, 100):
        for i in range(6):
            yy = -130 + i * 90
            pts = [(side + k * 62, yy + rnd.uniform(-22, 18)) for k in range(11 if not (side > 0 and i > 2) else 5)]
            brush(c, pts, 13, '#3a1c0a', (.1, .3))
    c.restore()
    c.save(); c.translate(1340, 700); c.rotate(32)
    cel(c, P([(0, 0, 1), (-26, -110), (-20, -560), (22, -560), (28, -110)]), '#a8641c', '#5a300a', '#ffd46a', 6, sh=(-22, 0))
    cel(c, P([(0, 6, 1), (-14, -54), (14, -54)], smooth=False), INK, None, None, 3)
    c.restore()
    hand(c, 1470, 430, 190, 2.0, SINO)


# ---- bayram ----
def festive(c, t):
    sky(c, ('#0c6a78', '#2fb0a0', '#ffd46a')); rays(c, 960, 520, 40, 150, 1700, '#fff0b0', .28)
    rnd = random.Random(int(12))
    for i in range(130):
        x, y = rnd.uniform(0, 1920), (rnd.uniform(-60, 1080) + t * 90) % 1140 - 40
        c.save(); c.translate(x, y); c.rotate(i * 37 + t * 120)
        c.drawOval(skia.Rect(-13, -7, 13, 7), fill(('#ff5a7a', '#fff0f0', '#ffd46a', '#d4152c')[i % 4])); c.restore()


def doira(c, t):
    festive(c, t); speed(c, 960, 540, 70, 660, '#fff6c0', .6)
    c.drawCircle(960, 540, 420, fill('#7a2a10'))
    c.drawCircle(960, 540, 420, stroke(INK, 10))
    c.drawCircle(960, 540, 352, fill('#f0d8a0')); c.drawCircle(960, 540, 352, stroke(INK, 7))
    for i in range(28):
        a = i / 28 * 6.283
        x, y = 960 + 386 * math.cos(a), 540 + 386 * math.sin(a)
        c.drawCircle(x, y, 20, stroke('#f2b736', 10)); c.drawCircle(x, y, 20, stroke(INK, 3))
    for i in range(8):
        a = i / 8 * 6.283
        bodom(c, 960 + 230 * math.cos(a), 540 + 230 * math.sin(a), 70, math.degrees(a) + 90, '#b8142c')
    c.drawCircle(960, 540, 100, stroke('#b8142c', 10))
    k = 1 - (t / .511 % 1)
    for r in (140, 240):
        c.drawCircle(1000, 560, r + (1 - k) * 200, stroke('#ffffff', 9 * k, k))
    hand(c, 330, 800, 190, -.45, HERO, 'palm')
    hand(c, 1530 - k * 90, 760 - k * 40, 190, math.pi + .4, HERO, 'palm', 1)


def dancer(c, x, y, h, t, col, col2, phase=0):
    u = h / 100
    sw = math.sin(t * 6.14 + phase) * 4 * u
    dress = P([(x - 8 * u, y - 76 * u), (x + 8 * u, y - 76 * u), (x + 9 * u, y - 55 * u), (x + 28 * u + sw, y - 14 * u),
               (x + 14 * u, y - 8 * u), (x + sw * .5, y - 12 * u), (x - 14 * u, y - 7 * u), (x - 28 * u + sw, y - 15 * u), (x - 9 * u, y - 55 * u)])
    for d in (-1, 1):
        limb(c, [(x + d * 5 * u, y - 14 * u), (x + d * 6 * u, y - u)], [3 * u, 2 * u], col2, None, '#fff0b0', 4)
        limb(c, [(x + d * 8 * u, y - 72 * u), (x + d * 25 * u, y - 74 * u - d * sw), (x + d * 31 * u, y - 92 * u - d * sw * 1.6)], [3.8 * u, 2.8 * u, 1.8 * u], col, None, '#fff0b0', 4)
        c.drawCircle(x + d * 31 * u, y - 93 * u - d * sw * 1.6, 2.6 * u, fill(SKIN))
    cel(c, dress, col, mix(col, INK, .4), '#fff0b0', 5, sh=(-9 * u, 0))
    c.save(); c.clipPath(dress, doAntiAlias=True)  # atlas naqshi
    for i in range(-7, 8):
        xx = x + i * 5 * u
        brush(c, [(xx, y - 76 * u), (xx + sw * .4 + i * u, y - 45 * u), (xx + sw + i * 3 * u, y - 8 * u)],
              2.4 * u, ('#ffd46a', col2, '#fff4e0')[i % 3], (.3, .1))
    c.restore()
    for d in (-1, 1):
        brush(c, [(x + d * 5 * u, y - 86 * u), (x + d * 10 * u + sw * .4, y - 70 * u), (x + d * 12 * u + sw, y - 46 * u)], 3.2 * u, '#1a1220', (.05, .3))
    _girl_head(c, x, y - 85 * u, 6 * u)


def _girl_head(c, x, y, s):
    G = Look(rim='#fff0b0', hat='toqi', skin='#eab184', skin_d='#b8715a')
    head(c, x, y, s, G, mouth='smile', eyes='smile' if s < 100 else 'open')


def dancers(c, t):
    festive(c, t)
    cel(c, P([(-200, 1200), (-200, 900), (500, 850), (1400, 870), (2100, 840), (2100, 1200)]), '#7a1024', '#40060f', '#ffd46a', 6, sh=(0, -40))
    for i in range(12):
        bodom(c, 80 + i * 160, 970, 52, i * 30, '#ffd46a')
    dancer(c, 420, 920, 620, t, '#7a2a9a', '#1d8a5a', 2)
    dancer(c, 1500, 920, 620, t, '#0f7a8a', '#d4152c', 4)
    dancer(c, 960, 980, 780, t, '#d4152c', '#2a2a8a', 0)


def girl_face(c, t):
    festive(c, t)
    for d in (-1, 1):
        for k in (0, 1):
            x = 960 + d * (280 + k * 70)
            brush(c, [(960 + d * 230, 420), (x, 700 + k * 30), (x + math.sin(t * 6) * 40, 1120)], 62, '#1a1220', (.05, .3))
    cel(c, P([(520, 1250), (700, 920), (960, 860), (1220, 920), (1400, 1250)]), '#d4152c', '#7a0a1c', '#fff0b0', 8, sh=(-100, 0))
    for i in range(-5, 6):
        brush(c, [(960 + i * 60, 900), (960 + i * 95, 1100)], 24, ('#ffd46a', '#2a2a8a', '#fff4e0')[i % 3])
    _girl_head(c, 960, 500, 265)


# ---- chorus ----
def chorus_crowd(c, t, big=True):
    sky(c, GOLD); rays(c, 960, 600, 40, 200, 1700, '#ffffff', .22)
    flag(c, 250, 40, 1400, 640, t, 50)
    crowd(c, 760, 14, 230, '#7a1a2a', '#ffd46a', t, 3)
    crowd(c, 900, 10, 300, '#2a0a20', '#ff9a3c', t, 5)
    if big:
        figure(c, 960, 1180, 800, HERO, 'fist', mouth='shout', t=t)


def flag_full(c, t):
    sky(c, ('#2a0d33', '#f2792b')); flag(c, -60, 40, 2000, 960, t, 70)
    speed(c, 960, 540, 50, 800, '#fff0b0', .35)


def lineup(c, t, n=4):
    sky(c, BLOOD); rays(c, 960, 700, 44, 200, 1800, '#ffcf6a', .2); sun(c, 960, 520, 260)
    ridge(c, 900, 220, '#2a0512', 31, rim='#ff8a3c')
    rocks(c, 1040)
    who = [(SINO, 'stand', 330, 690), (ROSTAM, 'mace', 650, 790), (KURUSH, 'heart', 1290, 750), (KAYON, 'stand', 1600, 690)]
    for L, pose, x, h in who:
        hx, hy = figure(c, x, 1030, h, L, pose)
        if pose == 'mace':
            mace(c, hx + 6, hy - 16, .4, 72)
    figure(c, 960, 1080, 880, HERO, 'fist', t=t)


# ---- daryo ----
def river(c, t):
    mountains(c, t)
    water = P([(880, 720), (1040, 720), (1250, 820), (1150, 900), (2200, 1250), (-300, 1250), (760, 900), (700, 820)])
    cel(c, water, '#0f7a9a', '#084a68', '#a8f0ff', 6, sh=(-160, 0))
    c.save(); c.clipPath(water, doAntiAlias=True)
    rnd = random.Random(6)
    for i in range(130):
        k = (rnd.random() + t * .55) % 1
        lane = rnd.uniform(-1, 1)
        y = 725 + k * k * 460; w = 90 + k * k * 1200
        x = 960 + lane * w + math.sin(k * 9 + lane * 5) * 60 * k
        brush(c, [(x, y), (x + lane * 40 * k, y + 20 + k * 40), (x + lane * 90 * k + 20, y + 40 + k * 90)], 4 + 24 * k, ('#e8fbff', '#59c8e0', '#ffffff')[i % 3], (.3, .5))
    c.restore()
    for d in (-1, 1):
        cel(c, P([(960 + d * 1200, 560), (960 + d * 560, 760), (960 + d * 620, 880), (960 + d * 900, 1250), (960 + d * 1300, 1250)], smooth=False),
            '#241a36', '#0e0818', '#ffa04c', 6, sh=(-90 * d, 20))


def wave_shape(c, x, y, s, t):
    cel(c, P([(x - s * 2.6, y + s), (x - s * 1.6, y - s * .2), (x - s * .5, y - s), (x + s * .5, y - s * .95), (x + s * .9, y - s * .45),
              (x + s * .55, y - s * .2, 1), (x + s * .35, y - s * .5), (x - s * .1, y - s * .45), (x - s * .35, y), (x + s * .2, y + s * .5),
              (x + s * 1.6, y + s * .3), (x + s * 2.4, y + s)]), '#1193b4', '#075a7a', '#e8fbff', 9, sh=(-s * .5, 0), rm=(12, -18))
    for i in range(7):
        brush(c, [(x - s * (1.7 - i * .16), y + s * (.8 - i * .1)), (x - s * (.8 - i * .1), y - s * (.45 - i * .08)), (x + s * (.25 + i * .05), y - s * (.82 - i * .06))], 9, '#bff2ff', (.4, .2))
    rnd = random.Random(int(t * 12))
    for _ in range(90):
        a = rnd.uniform(-2.9, .1); r = rnd.uniform(s * .1, s * 1.1)
        c.drawCircle(x + s * .65 + math.cos(a) * r, y - s * .6 + math.sin(a) * r * .8, rnd.uniform(3, 18), fill('#f0fdff', rnd.uniform(.5, 1)))


def splash(c, t):
    sky(c, ('#04202e', '#0d6a86', '#8ae0f0')); speed(c, 700, 700, 80, 500, '#ffffff', .4)
    wave_shape(c, 900, 700, 460, t)
    wave_shape(c, 1600, 1000, 260, t + 1)


def dam(c, t):
    mountains(c, t)
    wall = P([(380, 620, 1), (1540, 620, 1), (1400, 1100, 1), (520, 1100, 1)], smooth=False)
    cel(c, wall, '#c9a98a', '#7a5a50', '#ffe0b0', 8, sh=(-200, 0), halftone=True)
    for i in range(9):
        brush(c, [(420 + i * 137, 640), (540 + i * 105, 1080)], 6, '#6a4a44')
    for i, x in enumerate((640, 880, 1120)):
        j = P([(x, 700), (x + 150, 700), (x + 250, 1150), (x - 90, 1150)], smooth=False)
        cel(c, j, '#dff8ff', '#7ac8e0', '#ffffff', 5, sh=(-60, 0))
        for k in range(9):
            yy = 700 + ((t * 700 + k * 53 + i * 31) % 420)
            brush(c, [(x + 15 + k * 14, yy), (x - 15 + k * 22, yy + 90)], 7, '#4ab0d0', (.4, .4))
    for k in range(30):
        glow(c, 500 + k * 33, 1040 + math.sin(k * 3 + t * 9) * 40, 110, '#cfeeff', .35)
    for x, s in ((300, 1), (1640, -1)):
        cel(c, P([(x - 420 * s, 500), (x + 60 * s, 610), (x + 180 * s, 1200), (x - 520 * s, 1200)], smooth=False), '#241a36', '#0e0818', '#ffa04c', 7, sh=(-90, 0))


# ---- Kurush ----
def kurush_face(c, t):
    sky(c, ('#04202e', '#14607a', '#e8b860')); rays(c, 1150, 420, 30, 300, 1800, '#ffe29a', .2)
    for i in range(9):  # devor g'ishtlari
        for j in range(6):
            c.drawRect(skia.Rect(i * 240 - 80 + (j % 2) * 120, j * 190, i * 240 + 140 + (j % 2) * 120, j * 190 + 170), stroke('#04202e', 6, .5))
    head(c, 960, 500, 300, KURUSH, turn=.75)


def cylinder(c, t):
    sky(c, ('#140a04', '#4a2a10')); glow(c, 960, 500, 900, '#ffb52e', .5); rays(c, 960, 520, 30, 420, 1600, '#ffd46a', .14)
    clay, cd = '#b9683a', '#6e351c'
    body = P([(470, 330), (700, 262), (960, 232), (1220, 262), (1450, 330), (1450, 760), (1220, 828), (960, 858), (700, 828), (470, 760)])
    cel(c, body, clay, cd, '#ffc890', 10, sh=(0, -150), rm=(8, 12))
    c.save(); c.clipPath(body, doAntiAlias=True)
    rnd = random.Random(14)
    for j in range(13):
        y = 285 + j * 44
        pts = [(440 + k * 100, y - 40 * math.sin(math.pi * k / 10) + 24) for k in range(11)]
        brush(c, pts, 4, cd, (.02, .02))
        for i in range(30):
            x = 482 + i * 33 + (t * 40) % 33
            yy = y - 38 * math.sin(math.pi * max(0, min(1, (x - 440) / 1040)))
            for a in (rnd.choice((0, 1.57)), rnd.choice((.7, 0))):
                ox, oy = rnd.uniform(-6, 6), rnd.uniform(-8, 6)
                c.drawPath(P([(x + ox - math.sin(a) * 6, yy + oy + math.cos(a) * 6), (x + ox + math.cos(a) * 20, yy + oy + math.sin(a) * 20),
                              (x + ox + math.sin(a) * 6, yy + oy - math.cos(a) * 6)], smooth=False), fill('#3a1606'))
    brush(c, [(1240, 240), (1205, 390), (1262, 470), (1228, 600)], 9, '#3a1606')
    c.restore()
    for x, s in ((470, 1), (1450, -1)):
        o = skia.Path(); o.addOval(skia.Rect(x - 62, 330, x + 62, 760))
        cel(c, o, '#cf8450', cd, '#ffd9a8', 9, sh=(26 * s, -30))
        i2 = skia.Path(); i2.addOval(skia.Rect(x - 24, 465, x + 24, 625))
        cel(c, i2, cd, None, None, 6)
    hand(c, 250, 900, 190, -.55, KURUSH, 'palm'); hand(c, 1670, 900, 190, math.pi + .55, KURUSH, 'palm', 1)


def split(c, t):
    c.clear(C('#05060f'))
    for side, L, bg in ((0, KURUSH, TEAL), (1, HERO, BLOOD)):
        c.save()
        clip = P([(0, 0), (1020, 0), (900, 1080), (0, 1080)] if side == 0 else [(1020, 0), (1920, 0), (1920, 1080), (900, 1080)], smooth=False)
        c.clipPath(clip, doAntiAlias=True)
        sky(c, bg); rays(c, 500 + side * 920, 500, 30, 280, 1400, '#ffcf6a', .2)
        head(c, 500 + side * 920, 540, 265, L, turn=.45 if side == 0 else -.45, light=1 if side == 0 else -1)
        c.restore()
    brush(c, [(1024, -20), (962, 540), (896, 1100)], 26, '#ffffff', (.02, .02))


# ---- yuk ----
def carry(c, t):
    sky(c, ('#1a2050', '#c2506a', '#ffb060')); sun(c, 1550, 380, 130)
    ridge(c, 800, 420, '#5a3a6a', 17, 220, '#f0d0e0', '#ffc070')
    ridge(c, 1000, 300, '#33204a', 19, 200, None, '#ff9a4c')
    cel(c, P([(-200, 1300), (-200, 1050), (500, 930), (1100, 760), (2100, 480), (2100, 1300)], smooth=False), '#1a1020', '#0a0610', '#ffa04c', 7, sh=(0, -60))
    bob = abs(math.sin(t * 6.14)) * 14
    figure(c, 960, 800 + 4, 560, BOBO, 'carry')
    sack = P([(720, 250 - bob), (880, 200 - bob), (990, 290 - bob), (1000, 420), (900, 520), (760, 500), (690, 390)])
    cel(c, sack, '#b98a4a', '#6e4a22', '#ffd9a0', 7, sh=(-70, 20), halftone=True)
    brush(c, [(760, 260), (880, 330), (900, 500)], 16, '#4a2a14'); brush(c, [(985, 320), (860, 350), (700, 410)], 16, '#4a2a14')
    hand(c, 990, 310 - bob, 40, 2.4, BOBO, 'fist', 1, False)


def boots(c, t):
    sky(c, ('#c2506a', '#ffb060')); ridge(c, 800, 300, '#4a2a5a', 25, rim='#ffc070')
    cel(c, P([(-200, 1300), (-200, 860), (600, 790), (1200, 850), (2100, 700), (2100, 1300)], smooth=False), '#241426', '#0e0712', '#ffa04c', 8, sh=(0, -80))
    k = abs(math.sin(t * 6.14)) * 40
    for x, y, col in ((620, 800 - k, '#140c18'), (1220, 840, '#1c1020')):
        limb(c, [(x - 130, -100), (x - 30, y - 320)], [170, 120], '#2a2236', '#140e1e', '#ffa04c', 8, sh=(-70, 0))
        limb(c, [(x - 40, y - 340), (x, y - 70), (x + 200, y - 30)], [125, 95, 75], col, '#07040a', '#ffa04c', 8, sh=(-60, 0))
        brush(c, [(x - 100, y + 14), (x + 70, y + 40), (x + 250, y + 24)], 30, '#8a5a2a')
        for i in range(4):
            brush(c, [(x - 80, y - 280 + i * 55), (x + 40, y - 265 + i * 55)], 13, '#b8864a')
    rnd = random.Random(int(t * 8))
    for _ in range(40):
        x, y = rnd.uniform(300, 1600), rnd.uniform(820, 980)
        cel(c, P([(x, y), (x + rnd.uniform(14, 44), y - 14), (x + 30, y + 22)], smooth=False), '#8a5a4a', None, None, 3)


def sweat(c, t):
    sky(c, ('#3a1230', '#f2792b', '#ffd46a')); sun(c, 1480, 330, 210); rays(c, 1480, 330, 24, 240, 1700, '#fff0b0', .22)
    head(c, 900, 520, 310, BOBO, turn=.3, eyes='narrow', tilt=8)
    for x, y, r in ((690, 330, 17), (1120, 420, 13), (760, 640, 11)):
        y += (t * 90) % 60
        cel(c, P([(x, y - r * 2.4, 1), (x + r, y), (x, y + r), (x - r, y)]), '#bfeaff', None, '#ffffff', 4)


# ---- Somoni haykali, mushakbozlik ----
def monument(c, t):
    sky(c, ('#080a24', '#3a1a50', '#a8305a')); stars(c)
    for k, (x, y, col) in enumerate(((330, 260, '#ff5a7a'), (1600, 200, '#5affc0'), (1250, 420, '#ffd46a'), (620, 130, '#7ac0ff'))):
        r = 100 + ((t * 2.2 + k * .27) % 1) * 190
        for i in range(30):
            a = i / 30 * 6.283
            brush(c, [(x + math.cos(a) * r * .45, y + math.sin(a) * r * .45), (x + math.cos(a) * r, y + math.sin(a) * r + 18)], 9, col, (.9, .1))
        glow(c, x, y, r, col, .3)
    gold, gd = '#c99a3c', '#6e4a14'
    arch = P([(690, 920, 1), (690, 420), (780, 260), (960, 140, 1), (1140, 260), (1230, 420), (1230, 920, 1), (1120, 920, 1), (1120, 450), (1060, 340), (960, 280, 1), (860, 340), (800, 450), (800, 920, 1)])
    cel(c, arch, gold, gd, '#fff0b0', 7, sh=(-50, 0))
    emblem(c, 960, 110, 68)
    figure(c, 960, 860, 440, KAYON, 'fist', sil='#2a1a14', rim='#ffd46a')
    for y, w in ((860, 340), (910, 440), (970, 560)):
        cel(c, P([(960 - w, y), (960 + w, y), (960 + w + 20, y + 70), (960 - w - 20, y + 70)], smooth=False), '#8a2a20', '#4a100c', '#ffb060', 6, sh=(-150, 0))
    for x in (430, 1490):
        cel(c, P([(x - 80, 920), (x - 60, 760), (x - 10, 730), (x - 30, 690), (x + 30, 660), (x + 70, 700), (x + 60, 760), (x + 90, 920)]), '#1a1020', None, '#ffb060', 5)
    crowd(c, 1070, 18, 120, '#0c0814', '#ff8a5a', t, 11)


def hero_back(c, t):
    sky(c, ('#2a0d33', '#e8502a', '#ffd46a')); rays(c, 960, 760, 34, 240, 1800, '#fff0b0', .2); sun(c, 960, 760, 250)
    ridge(c, 960, 340, '#3a1230', 41, snow='#f0a08a', rim='#ffd46a')
    cel(c, P([(300, 1300), (700, 980), (1220, 980), (1650, 1300)], smooth=False), '#170a18', None, '#ffa04c', 6)
    brush(c, [(1100, 130), (1085, 760)], 20, '#4a2a14', (.01, .01))
    flag(c, 1105, 130, 760, 430, t, 42)
    hx, hy = figure(c, 900, 1100, 900, HERO, 'fist', back=True, t=t)


# ---- ilm va din ----
def sino(c, t):
    sky(c, ('#04141c', '#0d4650', '#c99a50'))
    for x in (90, 1830):
        for j in range(9):
            y = 60 + j * 118
            xx = x - 90
            rnd = random.Random(j + x)
            while xx < x + 90:
                w = rnd.uniform(26, 48)
                cel(c, P([(xx, y), (xx + w, y), (xx + w, y + 100), (xx, y + 100)], smooth=False), ('#7a1a20', '#1d5f4a', '#8a5a14', '#2a2a6a')[rnd.randrange(4)], None, '#ffd9a0', 4)
                xx += w + 3
    a = P([(420, 1100, 1), (420, 420), (640, 140), (960, 30, 1), (1280, 140), (1500, 420), (1500, 1100, 1)])
    c.drawPath(a, fill('#0a2a44')); c.save(); c.clipPath(a, doAntiAlias=True); stars(c, 90, 6, 700); c.restore()
    c.drawPath(a, stroke('#f2b736', 18)); c.drawPath(a, stroke(INK, 5))
    cel(c, P([(560, 1100), (640, 700), (850, 610), (1070, 610), (1280, 700), (1360, 1100)]), SINO.coat, SINO.coat_d, '#ffd46a', 8, sh=(-110, 0))
    head(c, 960, 420, 165, SINO, turn=-.15, eyes='open')
    cel(c, P([(560, 790, 1), (940, 850), (960, 1010, 1), (600, 950, 1)], smooth=False), '#f3e2b4', '#c9a96c', '#fff8dc', 7, sh=(-90, 0))
    cel(c, P([(1360, 790, 1), (980, 850), (960, 1010, 1), (1320, 950, 1)], smooth=False), '#f3e2b4', '#c9a96c', '#fff8dc', 7, sh=(-90, 0))
    for i in range(5):
        brush(c, [(620, 830 + i * 24), (760, 860 + i * 22), (910, 880 + i * 24)], 6, '#4a2a14')
        brush(c, [(1010, 880 + i * 24), (1160, 862 + i * 22), (1300, 830 + i * 24)], 6, '#4a2a14')
    hand(c, 600, 980, 90, -.2, SINO); hand(c, 1320, 980, 90, math.pi + .2, SINO)
    glow(c, 960, 860, 420, '#ffd46a', .45)


def astrolabe(c, t):
    sky(c, ('#030a14', '#10304a')); stars(c, 220, 12, 1080); glow(c, 960, 540, 760, '#ffb52e', .35)
    brass, bd = '#d8a640', '#7a5212'
    for r, w in ((440, 62), (300, 34), (150, 26)):
        ring = skia.Path(); ring.addCircle(960, 540, r); inner = skia.Path(); inner.addCircle(960, 540, r - w)
        cel(c, skia.Op(ring, inner, skia.PathOp.kDifference_PathOp), brass, bd, '#fff0b0', 6, sh=(-40, 20))
    for i in range(72):
        a = i / 72 * 6.283 + t * .5
        r0 = 382 if i % 6 == 0 else 396
        c.drawLine(960 + r0 * math.cos(a), 540 + r0 * math.sin(a), 960 + 420 * math.cos(a), 540 + 420 * math.sin(a), stroke(INK, 5))
    for k, sp in ((0, .9), (2.1, -.6), (4.2, .35)):
        a = k + t * sp
        brush(c, [(960 - 380 * math.cos(a), 540 - 380 * math.sin(a)), (960, 540), (960 + 380 * math.cos(a), 540 + 380 * math.sin(a))], 30, brass, (.3, .02))
    c.drawCircle(960, 540, 46, fill(brass)); c.drawCircle(960, 540, 46, stroke(INK, 7)); star(c, 960, 540, 28, INK)
    hand(c, 250, 860, 180, -.55, SINO, 'palm')


def madrasa(c, t):
    sky(c, ('#14205a', '#c25a80', '#ffd08a')); sun(c, 960, 560, 190); cloud(c, 420, 220, 560, '#e090a8', '#ffe8c0', 2); cloud(c, 1550, 320, 500, '#e090a8', '#ffe8c0', 7)
    ridge(c, 800, 250, '#5a3a6a', 27, rim='#ffc070')
    blue, bd = '#127a9a', '#0a4664'
    for x in (340, 1580):
        cel(c, P([(x - 60, 1000), (x - 46, 300), (x + 46, 300), (x + 60, 1000)], smooth=False), '#d8a870', '#8a6040', '#ffe0b0', 6, sh=(-50, 0))
        for yy in (420, 560, 700):
            cel(c, P([(x - 58, yy), (x + 58, yy), (x + 60, yy + 40), (x - 60, yy + 40)], smooth=False), blue, bd, None, 4, sh=(-40, 0))
        cel(c, P([(x - 70, 300), (x - 52, 220), (x, 170, 1), (x + 52, 220), (x + 70, 300)]), blue, bd, '#a8f0ff', 6, sh=(-40, 0))
    for x, r, y in ((590, 140, 560), (1330, 140, 560)):
        cel(c, P([(x - r, y), (x - r * 1.1, y - r * .7), (x - r * .5, y - r * 1.45), (x, y - r * 1.8, 1), (x + r * .5, y - r * 1.45), (x + r * 1.1, y - r * .7), (x + r, y)]), blue, bd, '#a8f0ff', 7, sh=(-90, 0))
        for i in range(-3, 4):
            brush(c, [(x, y - r * 1.75), (x + i * r * .26, y - r * 1.05), (x + i * r * .32, y)], 5, bd)
    cel(c, P([(430, 1000, 1), (430, 540, 1), (1490, 540, 1), (1490, 1000, 1)], smooth=False), '#d8a870', '#8a6040', '#ffe0b0', 7, sh=(-260, 0))
    cel(c, P([(720, 1000, 1), (720, 380, 1), (1200, 380, 1), (1200, 1000, 1)], smooth=False), '#e8bc80', '#9a7048', '#ffe0b0', 7, sh=(-130, 0))
    cel(c, P([(790, 1000, 1), (790, 640), (860, 520), (960, 450, 1), (1060, 520), (1130, 640), (1130, 1000, 1)]), blue, bd, '#a8f0ff', 8, sh=(-90, 0))
    cel(c, P([(860, 1000, 1), (860, 760), (960, 660, 1), (1060, 760), (1060, 1000, 1)]), '#2a1408', None, None, 6); glow(c, 960, 860, 150, '#ffcf6a', .8)
    for i in range(14):
        bodom(c, 756 + i * 31.5, 420, 26, 180 if i % 2 else 0, blue)
    for x in (520, 640, 1280, 1400):
        cel(c, P([(x - 44, 980, 1), (x - 44, 720), (x, 660, 1), (x + 44, 720), (x + 44, 980, 1)]), '#4a2418', None, None, 5)


# ---- pok sarzamin ----
def blossom(c, x, y, r, t=0):
    for i in range(5):
        a = i * 1.2566 + t
        cel(c, capsule((x, y), (x + r * math.cos(a), y + r * math.sin(a)), r * .2, r * .52), '#ffd9e4', '#e890b0', '#ffffff', 3.5, sh=(-r * .3, 0), rm=(3, -3))
    c.drawCircle(x, y, r * .3, fill('#f2b736')); c.drawCircle(x, y, r * .3, stroke(INK, 3))


def valley(c, t):
    sky(c, ('#1a6ab0', '#8ad0f0', '#fff4c8')); sun(c, 1500, 250, 90, halo='#fff0a0')
    cloud(c, 400 + t * 6, 200, 600, '#ffffff', '#fff8e0', 3); cloud(c, 1150 + t * 4, 340, 420, '#ffffff', '#fff8e0', 8)
    ridge(c, 700, 450, '#4a80a8', 33, 240, '#ffffff', '#fff0c0')
    for y, col, rim in ((760, '#4a9a50', '#d8f080'), (860, '#2e7a3c', '#c0e860'), (990, '#185a2c', '#a8d850')):
        rnd = random.Random(y)
        pts = [(-200, 1300)] + [(-200 + i * 260, y + rnd.uniform(-70, 60)) for i in range(10)] + [(2100, 1300)]
        cel(c, P(pts), col, mix(col, INK, .3), rim, 5, sh=(-90, -30), rm=(6, -9))
    brush(c, [(1000, 740), (880, 830), (1100, 900), (820, 1000), (900, 1150)], 100, '#59c8e8', (.8, .02))
    brush(c, [(1000, 750), (900, 830), (1090, 900), (850, 1000), (920, 1130)], 14, '#ffffff', (.5, .2))
    for x, y, h in ((180, 900, 260), (330, 960, 190), (1620, 880, 300), (1800, 960, 220)):  # teraklar
        cel(c, P([(x, y - h, 1), (x + h * .16, y - h * .55), (x + h * .1, y - h * .08), (x, y), (x - h * .1, y - h * .08), (x - h * .16, y - h * .55)]), '#0f4a28', '#06281a', '#b8e060', 5, sh=(-h * .12, 0))


def blossoms(c, t):
    valley(c, t); c.drawRect(skia.Rect(-400, -400, 2400, 1500), fill('#ffffff', .18))
    brush(c, [(-80, 260), (400, 380), (860, 330), (1350, 520), (1700, 470)], 60, '#4a2418', (.02, .5))
    brush(c, [(420, 385), (620, 600), (940, 700)], 34, '#4a2418', (.02, .5))
    rnd = random.Random(15)
    for x, y in ((250, 280), (420, 440), (560, 300), (700, 390), (900, 280), (980, 420), (1160, 440), (1340, 580), (1500, 450), (1660, 500), (660, 640), (900, 720), (330, 320), (800, 360)):
        blossom(c, x + math.sin(t * 3 + x) * 6, y, rnd.uniform(48, 92), rnd.uniform(0, 6))
    for i in range(30):
        x, y = (rnd.uniform(0, 2200) - t * 120) % 2000, rnd.uniform(400, 1080)
        c.save(); c.translate(x, y); c.rotate(i * 40 + t * 90); c.drawOval(skia.Rect(-16, -9, 16, 9), fill('#ffe0ea')); c.restore()


def water_hands(c, t):
    valley(c, t); c.drawRect(skia.Rect(-400, -400, 2400, 1500), fill('#052a20', .45)); glow(c, 960, 600, 600, '#a8f0ff', .35)
    hand(c, 700, 780, 240, -.15, BOBO, 'palm'); hand(c, 1220, 780, 240, math.pi + .15, BOBO, 'palm', 1)
    w = P([(640, 700), (800, 650), (960, 640), (1120, 650), (1280, 700), (1120, 790), (960, 815), (800, 790)])
    cel(c, w, '#59c8e8', '#1a7a9a', '#ffffff', 6, sh=(0, -50), rm=(0, 12))
    for i in range(3):
        k = (t * 1.6 + i / 3) % 1
        c.drawOval(skia.Rect(960 - 270 * k, 715 - 60 * k, 960 + 270 * k, 715 + 60 * k), stroke('#ffffff', 7 * (1 - k), 1 - k))
    k = (t * 1.95) % 1
    cel(c, P([(960, 130 + k * 540 - 56, 1), (985, 130 + k * 540), (960, 154 + k * 540), (935, 130 + k * 540)]), '#bfeaff', None, '#ffffff', 5)


# ---- toj, xokisorlik, do'stlik ----
def throne_crown(c, t, k=0.5):
    throne(c, t)
    glow(c, 960, 320, 420, '#fff0b0', .5)
    for i in range(10):
        c.drawPath(P([(900 + i * 14, -40), (914 + i * 14, -40), (760 + i * 46, 860), (720 + i * 46, 860)], smooth=False), fill('#fff0b0', .05))
    crown(c, 960, 320 + math.sin(t * 3) * 14, 170)


def bow(c, t):
    sky(c, ('#3a1604', '#c2601c', '#ffd08a')); sun(c, 960, 620, 260); ridge(c, 900, 250, '#5a2418', 37, rim='#ffd46a')
    cel(c, P([(560, 1300), (640, 760), (820, 640), (1100, 640), (1280, 760), (1360, 1300)]), BOBO.coat, BOBO.coat_d, '#ffd46a', 8, sh=(-110, 0))
    brush(c, [(860, 660), (960, 1100)], 34, '#f2b736'); brush(c, [(1060, 660), (962, 1100)], 34, '#f2b736')
    head(c, 970, 470, 190, BOBO, tilt=11, eyes='smile', mouth='smile')
    limb(c, [(1240, 800), (1190, 1010), (1000, 940)], [100, 80, 62], BOBO.coat, BOBO.coat_d, '#ffd46a', 8, sh=(-60, 0))
    hand(c, 930, 920, 120, math.pi + .25, BOBO, 'palm')


def bread(c, t):
    sky(c, ('#2a0e04', '#8a3a10')); glow(c, 960, 520, 900, '#ffb52e', .5); rays(c, 960, 540, 30, 420, 1700, '#ffe29a', .14)
    hand(c, 430, 700, 210, .05, BOBO, 'palm'); hand(c, 1490, 700, 210, math.pi - .05, BOBO, 'palm', 1)
    o = skia.Path(); o.addOval(skia.Rect(520, 250, 1400, 930))
    cel(c, o, '#e8a840', '#a8621c', '#ffe8b0', 9, sh=(-100, -30), rm=(10, -14))
    i2 = skia.Path(); i2.addOval(skia.Rect(720, 400, 1200, 780))
    cel(c, i2, '#d08a28', '#8a4a10', None, 6, sh=(40, 40))
    for r, n in ((60, 8), (120, 16), (175, 24)):
        for i in range(n):
            a = i / n * 6.283
            c.drawCircle(960 + r * 1.2 * math.cos(a), 590 + r * .95 * math.sin(a), 9, fill('#6a3408'))
    rnd = random.Random(3)
    for _ in range(170):
        a, r = rnd.uniform(0, 6.283), rnd.uniform(.66, .93)
        c.drawCircle(960 + 440 * r * math.cos(a), 590 + 340 * r * math.sin(a), rnd.uniform(3, 6), fill('#fff0c8'))
    for k in range(3):
        x = 820 + k * 150
        brush(c, [(x, 270), (x - 40 + math.sin(t * 4 + k) * 30, 170), (x + 30, 60)], 24, '#fff4e0', (.6, .6), .5)


def handshake(c, t):
    sky(c, ('#1a2a6a', '#e86a50', '#ffd46a')); sun(c, 960, 520, 330); rays(c, 960, 520, 36, 350, 1800, '#fff0b0', .25)
    ridge(c, 1020, 250, '#3a1a3a', 43, rim='#ffd46a')
    SK2, SD2 = '#c98258', '#83432f'
    bob = math.sin(t * 12.3) * 9
    c.save(); c.translate(0, bob)
    limb(c, [(-220, 800), (640, 610)], [170, 112], HERO.coat, HERO.coat_d, HERO.rim, 9, sh=(0, -90))
    limb(c, [(2140, 800), (1280, 610)], [170, 112], '#1d5f86', '#0d2f4a', HERO.rim, 9, sh=(0, -90))
    for x, d in ((640, 1), (1280, -1)):
        limb(c, [(x - d * 18, 505), (x + d * 24, 715)], [34, 34], '#f2b736', '#9a5a10', None, 7)
    # ikkinchi kaft (orqada) va uning bosh barmog'i
    cel(c, union([capsule((1215, 595), (990, 590), 92, 108), capsule((1060, 505), (900, 470), 44, 30)]), SK2, SD2, '#ffd46a', 9, sh=(0, -50), rm=(0, 11))
    # birinchi kaft (oldinda)
    cel(c, union([capsule((705, 605), (925, 615), 92, 112), capsule((810, 540), (975, 488), 50, 34)]), SKIN, SKIN_D, '#ffd46a', 9, sh=(0, -50), rm=(0, 11))
    # orqadagi qo'lning barmoqlari oldga o'raladi
    for i in range(4):
        x = 850 + i * 56
        cel(c, capsule((x + 36, 730 - i * 6), (x - 8, 640 - i * 10), 31, 29), SK2, SD2, '#ffd46a', 8, sh=(-22, 0), rm=(8, 0))
    # oldingi qo'l barmoqlari narigi tomondan chiqadi
    for i in range(3):
        x = 1010 + i * 52
        cel(c, capsule((x, 548 + i * 14), (x + 42, 520 + i * 26), 28, 24), SKIN, SKIN_D, '#ffd46a', 8, sh=(0, -14))
    brush(c, [(835, 525), (905, 548), (940, 600)], 9)
    c.restore()
    for i in range(12):
        a = i * .52
        brush(c, [(960 + 340 * math.cos(a), 590 + 250 * math.sin(a)), (960 + 450 * math.cos(a), 590 + 340 * math.sin(a))], 16, '#ffffff', (.6, .2))


def dove(c, t):
    sky(c, ('#1a6ab0', '#8ad0f0', '#ffe8b0')); rays(c, 960, 500, 30, 200, 1700, '#ffffff', .3); ridge(c, 1060, 280, '#2e7a3c', 45, rim='#d8f080')
    flap = math.sin(t * 9)
    c.save(); c.translate(960, 500); c.rotate(-10)
    def wing(d, col):
        pts = [(d * 40, -30), (d * 190, -200 - flap * 80), (d * 440, -260 - flap * 190, 1)]
        for i in range(6):
            bx = d * (400 - i * 62)
            pts += [(bx, -140 - flap * (130 - i * 22) + i * 24), (bx - d * 50, -130 - flap * (110 - i * 20) + i * 24, 1)]
        cel(c, P(pts + [(d * 30, 50)]), col, '#b8d0e8', '#ffffff', 7, sh=(0, -40), rm=(0, -10))
    wing(1, '#e4eefa')
    cel(c, P([(-330, 60, 1), (-190, 0), (0, -40), (130, -90), (210, -100), (250, -60), (200, 0), (110, 80), (-60, 100), (-200, 80), (-380, 160, 1), (-300, 90)]), '#ffffff', '#b8d0e8', '#fff8e0', 7, sh=(0, -50))
    cel(c, P([(240, -74), (310, -52, 1), (232, -42)]), '#f2a030', None, None, 5)
    c.drawCircle(196, -64, 10, fill(INK))
    wing(-1, '#ffffff')
    brush(c, [(285, -50), (330, 30), (420, 60)], 9, '#2e6a1c')
    for x, y, a in ((320, 10, 40), (355, 46, -30), (392, 42, 50), (420, 64, -10)):
        c.save(); c.translate(x, y); c.rotate(a); c.drawOval(skia.Rect(-32, -13, 32, 13), fill('#4a9a30')); c.drawOval(skia.Rect(-32, -13, 32, 13), stroke(INK, 4)); c.restore()
    c.restore()


def final_peak(c, t):
    sky(c, ('#0e1440', '#8a2a5a', '#f2792b', '#ffd46a')); stars(c, 90, 3, 300); sun(c, 640, 760, 230); rays(c, 640, 760, 30, 260, 1900, '#fff0b0', .18)
    ridge(c, 880, 480, '#6a3a6a', 51, 230, '#ffc8c0', '#ffd46a')
    ridge(c, 1010, 340, '#3a1a44', 53, 200, '#d89ab0', '#ffb060')
    cel(c, P([(760, 1300), (940, 870), (1110, 760, 1), (1300, 800), (1500, 960), (1800, 1300)], smooth=False), '#140a1a', '#07040c', '#ffa04c', 7, sh=(-80, 0))
    brush(c, [(1232, 130), (1202, 790)], 18, '#2a1408', (.01, .01))
    flag(c, 1236, 130, 620, 370, t, 40)
    figure(c, 1140, 782, 440, HERO, 'fist', sil='#0c0712', rim='#ffc070')
    eagle(c, 420 + (t % 6) * 30, 260, 48, math.sin(t * 5) * .5)
