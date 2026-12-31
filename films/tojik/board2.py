"""Kollaj-edit storibordi (1 gap = 1 kadr). Obyektlar hozircha siluet. python3 board2.py OUTDIR"""
import math, os, random, sys
import skia
from PIL import Image, ImageDraw, ImageFont
from art import *
from people import *
import scenes as S

RED, BONE, GOLD = '#b3121f', '#efe9de', '#f0b23c'
HERE = os.path.dirname(os.path.abspath(__file__))


CUR = [0]
# har kadrning o'z ranglari: (osmon, quyosh doirasi)
PAL = [
    (('#1b1650', '#5a2a7a', '#c2456a'), '#ff7a3a'), (('#123a8a', '#d8457a', '#ffb347'), '#ffd35a'),
    (('#2a6ad0', '#7ac8f0', '#ffe8b0'), '#e8452a'), (('#201060', '#4a3ab8', '#8a6ae0'), '#ff5a3a'),
    (('#8a0f2a', '#e8502a', '#ffc247'), '#ffe27a'), (('#1466b8', '#5ac0e8', '#ffe0a0'), '#ffd35a'),
    (('#20307a', '#c0508a', '#ffb060'), '#ffe08a'), (('#10285a', '#1f6a9a', '#7ad0d0'), '#ffb83a'),
    (('#087a7a', '#2ac0a0', '#fff0a0'), '#e8305a'), (('#b8400a', '#ff9a1f', '#ffe070'), '#d81e3c'),
    (('#0a5a9a', '#1fa8d0', '#b8f0ff'), '#ffe27a'), (('#06506a', '#c28a2a', '#ffe0a0'), '#e8452a'),
    (('#3a2a80', '#e0607a', '#ffc070'), '#ffd35a'), (('#102a7a', '#8a3a9a', '#ff9a5a'), '#ffc22a'),
    (('#06305a', '#107a8a', '#60c8b0'), '#e8a02a'), (('#2a90d0', '#a0e8e0', '#f8ffd0'), '#2aa06a'),
    (('#2a0a20', '#6a1030', '#c04030'), '#ff7a3a'), (('#7a0a3a', '#d8303a', '#ffa040'), '#ffd35a'),
    (('#2a0a5a', '#6a1a9a', '#d0508a'), '#ffb82a'), (('#7a300a', '#d8781f', '#ffd070'), '#ffe9a0'),
    (('#2a80d8', '#90d8f8', '#fff4d0'), '#ff6a4a'), (('#14288a', '#e0486a', '#ffc04a'), '#ffe070'),
]


def bg(c, light=False, cx=960, cy=470, r=470, seed=1, circle=True):
    sk, disc = PAL[CUR[0]]
    grad(c, (0, 0, 1920, 1080), ('#fffaf0', mix(sk[-1], '#ffffff', .55), mix(disc, '#ffffff', .6)) if light else sk)
    if not light:
        rays(c, cx, cy, 30, r * .9, 1900, '#fff2c0', .13)
    if light:
        glow(c, 960, 420, 900, '#ffffff', .9, False)
    if circle:
        glow(c, cx, cy, r * 1.6, disc, .55, False)
        c.drawCircle(cx, cy, r, fill(disc))
        c.save(); p = skia.Path(); p.addCircle(cx, cy, r); c.clipPath(p, doAntiAlias=True)
        rnd = random.Random(seed)
        for _ in range(2600):
            c.drawCircle(cx + rnd.uniform(-r, r), cy + rnd.uniform(-r, r), rnd.uniform(2, 9), fill(mix(disc, '#000000', .55), .16))
        c.restore()


def fog(c, y=1000, a=.5, seed=2):
    rnd = random.Random(seed)
    for _ in range(46):
        glow(c, rnd.uniform(-100, 2020), y + rnd.uniform(-70, 120), rnd.uniform(130, 330), mix(PAL[CUR[0]][0][-1], '#ffffff', .45), a * .22, False)


def dust(c, seed=3, n=220):
    rnd = random.Random(seed)
    for _ in range(n):
        c.drawCircle(rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(.8, 3), fill('#ffffff', rnd.uniform(.15, .7)))


def statue(c, fn, rim='#ffffff', top='#fff6e6', bot=None):
    """Chizmani marmar rangli toza siluetga aylantiradi."""
    bot = bot or mix(PAL[CUR[0]][0][0], '#6a6a8a', .35)
    for off, cols in (((9, -7), (rim, rim)), ((0, 0), (top, bot))):
        layer = skia.Paint()
        c.saveLayer(None, layer)
        c.save(); c.translate(*off); fn(c); c.restore()
        sh = skia.GradientShader.MakeLinear([(0, 150), (0, 1080)], [C(cols[0]), C(cols[1])])
        c.drawPaint(skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kSrcIn))
        c.restore()


def text(c, s, x, y, size, col=BONE, sx=.66, align='c', alpha=1.0, shadow=True):
    f = skia.Font(FONTS['black'], size); f.setScaleX(sx)
    w = f.measureText(s)
    lim = min(1800, 2 * min(x, 1920 - x) - 50) if align == 'c' else 1800
    if w > lim:
        f.setSize(size * lim / w); w = lim
    x = x - w / 2 if align == 'c' else x
    if shadow:
        c.drawString(s, x + 9, y + 10, f, fill('#000000', .55 * alpha))
    c.drawString(s, x, y, f, fill(col, alpha))


def arrow(c, a, b):
    brush(c, [a, b], 14, '#6ee7ff', (.5, .02))
    t = math.atan2(b[1] - a[1], b[0] - a[0])
    c.drawPath(P([(b[0] + 24 * math.cos(t), b[1] + 24 * math.sin(t)),
                  (b[0] + 40 * math.cos(t + 2.6), b[1] + 40 * math.sin(t + 2.6)),
                  (b[0] + 40 * math.cos(t - 2.6), b[1] + 40 * math.sin(t - 2.6))], smooth=False), fill('#6ee7ff'))


def cols_(c, x0=1150, y=1000, n=6, h=520):
    for i in range(n):
        x = x0 + i * 120
        c.drawRect(skia.Rect(x, y - h, x + 56, y), fill('#000000'))
    c.drawRect(skia.Rect(x0 - 40, y - h - 70, x0 + n * 120, y - h), fill('#000000'))
    c.drawRect(skia.Rect(x0 - 70, y, x0 + n * 120 + 30, y + 50), fill('#000000'))


def hero(c, x=960, y=1100, h=880, pose='stand', back=False, L=HERO):
    return figure(c, x, y, h, L, pose, back=back)


def bust(c, L=HERO, x=960, y=470, s=240, turn=0):
    head(c, x, y, s, L, turn=turn)
    cel(c, P([(x - s * 2.1, 1200), (x - s * 1.5, y + s * 1.7), (x - s * .5, y + s * 1.3), (x + s * .5, y + s * 1.3), (x + s * 1.5, y + s * 1.7), (x + s * 2.1, 1200)]), L.coat, L.coat_d)


# ---- kadrlar ----
def k00(c):
    bg(c, circle=False); glow(c, 960, 560, 520, RED, .7, False); dust(c, 1, 320); fog(c, 960, .7)
    c.drawCircle(960, 560, 16, fill(BONE))
def k01(c):
    bg(c, cx=640, cy=430, r=420); dust(c)
    def w(c):
        horseman(c, 640, 950, 190)
    statue(c, w); fog(c, 1010, 1); text(c, 'НАСЛИ', 1530, 460, 210, GOLD); text(c, 'ОРИЁНАМ', 1530, 660, 210, GOLD)
    arrow(c, (180, 1010), (180, 760))
def k02(c):
    bg(c, True, circle=False); text(c, 'МИЛЛАТИ', 960, 330, 290, RED); text(c, 'КАЁНАМ', 960, 590, 290, RED)
    statue(c, lambda c: (cols_(c, 180, 1010, 13, 300),), '#ffffff', '#f7f5f0', '#8c877f')
    statue(c, lambda c: hero(c, 1650, 1080, 720, 'heart', L=KAYON)); fog(c, 1040, .9)
    arrow(c, (90, 1000), (90, 740))
def k03(c):
    bg(c, cx=960, cy=500, r=500)
    text(c, 'РУСТАМИ ЗАМОНАМ', 960, 210, 200)
    def w(c):
        hx, hy = figure(c, 900, 1100, 830, ROSTAM, 'mace'); mace(c, hx, hy - 10, .5, 90)
    statue(c, w)
    for i, (x, y) in enumerate(((200, 1080), (520, 1000), (1400, 990), (1760, 1070), (1180, 920))):
        brush(c, [(910, 1040), ((910 + x) / 2 + (-1) ** i * 60, (1040 + y) / 2 - 20), (x, y)], 18, '#ffb060', (.02, .9))
    dust(c, 7, 300); arrow(c, (1560, 420), (1330, 660))
def k04(c):
    bg(c, r=520); text(c, 'МАН', 960, 440, 420); text(c, 'ТОҶИКАМ', 960, 800, 420)
    statue(c, lambda c: bust(c, HERO, 960, 560, 170)); fog(c, 1050, .7)
    c.drawRect(skia.Rect(760, 505, 1160, 575), fill(RED)); arrow(c, (1700, 1010), (1700, 780))
def k04b(c):
    S.mountains(c, 0)
    statue(c, lambda c: eagle(c, 700, 380, 170, .4)); fog(c, 1040, .8); arrow(c, (380, 700), (1200, 300))
def k05(c):
    bg(c, cx=1300, cy=380, r=330); text(c, 'КӮҲИ', 90, 300, 250, align='l'); text(c, 'САРБАЛАНДАМ', 90, 500, 170, align='l')
    ridge(c, 900, 460, '#4a62a8', 11, 260, '#ffffff', '#ffd9a0'); ridge(c, 1090, 340, '#25306a', 13, 190, '#c8d8ff', '#ffb060')
    c.drawPath(P([(900, 1100), (1300, 470, 1), (1750, 1100)], smooth=False), fill('#050307'))
    statue(c, lambda c: figure(c, 1300, 490, 300, HERO, 'fist')); fog(c, 1050, .8); arrow(c, (1820, 960), (1820, 200))
def k06(c):
    bg(c, r=480); S.lightning(c, 1500, -20, 1090, 260, 4)
    def w(c):
        for x, r, y in ((720, 110, 700), (1200, 110, 700), (960, 190, 590)):
            c.drawRect(skia.Rect(x - r, y, x + r, 900), fill(BONE))
            c.drawPath(P([(x - r * 1.1, y), (x - r, y - r), (x, y - r * 2, 1), (x + r, y - r), (x + r * 1.1, y)]), fill(BONE))
        rnd = random.Random(4)
        for i in range(60):
            S.book_page(c, 960 + rnd.gauss(0, 330), 930 + rnd.uniform(-30, 130), 80, 40, rnd.uniform(-40, 40), i)
    statue(c, w); text(c, 'КОХИ БЕГАЗАНДАМ', 960, 190, 190, GOLD); dust(c, 8); arrow(c, (330, 990), (560, 720))
def k07(c):
    bg(c, True, cx=960, cy=560, r=400)
    for i, r in enumerate((470, 540, 620)):
        c.drawCircle(960, 560, r, stroke(RED, 12 - i * 3, .7 - i * .2))
    statue(c, lambda c: (S.dancer(c, 960, 1000, 800, .2, RED, BONE),), '#ffffff', '#4a3a40', '#08060a')
    text(c, 'ШОДУ', 330, 580, 250, RED); text(c, 'АРҶМАНДАМ', 1580, 580, 160, RED)
def k08(c):
    bg(c, r=560, cy=520); text(c, 'МАН ТОҶИКАМ', 960, 330, 330)
    statue(c, lambda c: S.crowd(c, 760, 13, 250, BONE, BONE, 0, 3), top='#8a828c', bot='#201c24')
    statue(c, lambda c: S.crowd(c, 930, 8, 340, BONE, BONE, 0, 5), top='#3a343e', bot='#050406')
    fog(c, 1060, .6); arrow(c, (150, 120), (700, 120))
def k09(c):
    bg(c, cx=520, cy=360, r=300)
    w = P([(700, -20), (1100, -20), (1000, 330), (1250, 620), (2100, 1100), (-200, 1100), (760, 640), (860, 330)])
    c.drawPath(w, fill('#dfe9ee'))
    for i in range(34):
        x = 760 + i * 9
        brush(c, [(x + 80, -10), (x + 30, 330), (x + 120 + i * 6, 620), ((i - 12) * 80 + 700, 1100)], 7, ('#2a6478', '#7fb4c4', '#0e2c38')[i % 3], (.1, .1))
    text(c, 'РӮДИ', 1560, 330, 260); text(c, 'ПУРХУРӮШАМ', 1520, 520, 165); fog(c, 1050, 1); arrow(c, (420, 560), (420, 920))
def k10(c):
    bg(c, r=470, cx=680)
    statue(c, lambda c: bust(c, KURUSH, 680, 460, 220, .5))
    c.save(); c.clipRect(skia.Rect(680, 0, 1200, 1080)); statue(c, lambda c: bust(c, HERO, 680, 460, 220, .5), top='#f0b23c', bot='#3a1a08'); c.restore()
    c.drawLine(680, 40, 680, 1040, stroke(BONE, 7)); text(c, 'ВОРИСИ', 1510, 480, 250, GOLD); text(c, 'КУРУШАМ', 1510, 710, 220, GOLD)
def k11(c):
    bg(c, cx=1250, cy=430, r=390)
    c.drawPath(P([(-100, 1100), (-100, 980), (2020, 520), (2020, 1100)], smooth=False), fill('#000000'))
    def w(c):
        figure(c, 900, 800, 520, BOBO, 'carry')
        c.drawPath(P([(690, 300), (850, 210), (990, 300), (990, 460), (840, 540), (690, 470)]), fill(BONE))
    statue(c, w); text(c, 'БОРИ ХУД БА ДӮШАМ', 960, 1000, 160); arrow(c, (1180, 640), (1560, 540))
def k12(c):
    bg(c, r=500, cy=480)
    def w(c):
        c.drawPath(P([(690, 900, 1), (690, 420), (960, 90, 1), (1230, 420), (1230, 900, 1), (1110, 900, 1), (1110, 450), (960, 260, 1), (810, 450), (810, 900, 1)]), fill(BONE))
        figure(c, 960, 880, 520, KAYON, 'fist')
        for y, ww in ((880, 340), (940, 470)):
            c.drawRect(skia.Rect(960 - ww, y, 960 + ww, y + 56), fill(BONE))
    statue(c, w, GOLD, '#f4d68c', '#3a2408'); text(c, 'МАН', 330, 600, 290); text(c, 'ТОҶИКАМ', 1590, 600, 210); fog(c, 1040, 1)
def k13(c):
    bg(c, r=460, cy=430)
    for r in (520, 610):
        c.drawCircle(960, 430, r, stroke(GOLD, 3, .8))
    rnd = random.Random(5)
    pts = [(960 + 560 * math.cos(a), 430 + 560 * math.sin(a)) for a in [rnd.uniform(0, 6.28) for _ in range(14)]]
    for a, b in zip(pts, pts[1:]):
        c.drawLine(*a, *b, stroke(GOLD, 2, .5)); star(c, *a, 14, GOLD)
    statue(c, lambda c: (bust(c, SINO, 960, 380, 150), c.drawPath(P([(520, 800), (940, 860), (960, 1040), (560, 970)], smooth=False), fill(BONE)), c.drawPath(P([(1400, 800), (980, 860), (960, 1040), (1360, 970)], smooth=False), fill(BONE))))
    text(c, 'АҲЛИ ИЛМУ ДИНАМ', 960, 1030, 150, GOLD)
def k14(c):
    bg(c, True, circle=False)
    for i, r in enumerate((150, 330, 540, 780)):
        c.drawOval(skia.Rect(960 - r, 780 - r * .28, 960 + r, 780 + r * .28), stroke('#1f5a6a', 10 - i * 2, .8))
    c.drawPath(P([(960, 320, 1), (1040, 470), (960, 540), (880, 470)]), fill('#1f5a6a'))
    text(c, 'ПОК САРЗАМИНАМ', 960, 210, 220, '#14333c', shadow=False); arrow(c, (1160, 340), (1160, 640))
def k15(c):
    c.clear(C('#050305'))
    def eye(cx):
        p = P([(cx - 600, 540, 1), (cx - 200, 330), (cx + 250, 350), (cx + 600, 500, 1), (cx + 200, 720), (cx - 250, 730)])
        c.drawPath(p, fill('#cfc7bc')); c.save(); c.clipPath(p, doAntiAlias=True)
        c.drawCircle(cx, 520, 240, fill('#2a1408'))
        for i in range(90):
            a = i / 90 * 6.283; c.drawLine(cx + 110 * math.cos(a), 520 + 110 * math.sin(a), cx + 232 * math.cos(a), 520 + 232 * math.sin(a), stroke('#8a4a18', 4, .8))
        c.drawCircle(cx, 520, 105, fill('#000000')); flag(c, cx - 90, 460, 180, 115, .3, 8); c.drawCircle(cx + 90, 430, 34, fill('#ffffff')); c.restore()
        brush(c, [(cx - 620, 545), (cx - 200, 315), (cx + 250, 335), (cx + 640, 500)], 46, '#000000')
        brush(c, [(cx - 640, 260), (cx - 100, 120), (cx + 600, 240)], 90, '#2a1c1c')
    eye(960); text(c, 'ЧАШМИ КАМ НАБИНАМ', 960, 990, 180)
def k16(c):
    bg(c, r=520, cy=460)
    for L, pose, x, h in ((SINO, 'stand', 270, 640), (ROSTAM, 'mace', 560, 780), (KURUSH, 'heart', 1360, 760), (KAYON, 'stand', 1660, 660)):
        statue(c, lambda c: figure(c, x, 1060, h, L, pose), top='#8d8690', bot='#14111a')
    statue(c, lambda c: figure(c, 960, 1140, 900, HERO, 'fist')); fog(c, 1050, .9); text(c, 'МАН ТОҶИКАМ', 960, 170, 190)
def k17(c):
    bg(c, circle=False)
    c.drawPath(P([(860, -20), (1060, -20), (1420, 1100), (500, 1100)], smooth=False), fill(GOLD, .16))
    glow(c, 960, 540, 420, GOLD, .5, False); crown(c, 960, 620, 260); dust(c, 9); fog(c, 1030, .5)
    text(c, 'ТАХТУ ТОҶ ДОРАМ', 960, 950, 190, GOLD); arrow(c, (1500, 180), (1500, 480))
def k18(c):
    bg(c, cx=960, cy=540, r=430)
    statue(c, lambda c: (hand(c, 560, 640, 230, .1, BOBO, 'palm'), hand(c, 1360, 640, 230, math.pi - .1, BOBO, 'palm', 1)))
    for d in (-1, 1):
        o = skia.Path(); o.addOval(skia.Rect(960 + d * 30 - 210, 380, 960 + d * 30 + 210, 720))
        c.save(); c.clipRect(skia.Rect(0 if d < 0 else 975, 0, 945 if d < 0 else 1920, 1080)); cel(c, o, '#d69a48', '#8a5418', '#ffe0a0', 7); c.restore()
    text(c, 'БОЗ ҲАМ ХОКСОРАМ', 960, 970, 180); arrow(c, (860, 320), (660, 320)); arrow(c, (1060, 320), (1260, 320))
def k19(c):
    bg(c, True, cx=960, cy=520, r=400)
    statue(c, lambda c: hand(c, 960, 960, 260, -1.45, BOBO, 'palm'), '#ffffff', '#3a3038', '#0a080c')
    c.save(); c.translate(1220, 330); c.scale(.62, .62); c.translate(-960, -500); S.dove(c, .1) if False else statue(c, lambda c: eagle(c, 960, 500, 150, .9), RED, '#ffffff', '#f0ece6'); c.restore()
    text(c, 'КИНАЕ НАДОРАМ', 960, 170, 210, RED); arrow(c, (1040, 640), (1180, 470))
def k20(c):
    bg(c, r=430, cx=640, cy=640)
    ridge(c, 930, 380, '#5a4a9a', 51, 240, '#ffffff', '#ffd46a'); c.drawPath(P([(820, 1100), (1150, 700, 1), (1560, 1100)], smooth=False), fill('#000000'))
    c.drawLine(1240, 120, 1205, 730, stroke(BONE, 12)); flag(c, 1246, 120, 580, 350, .4, 36)
    statue(c, lambda c: figure(c, 1150, 725, 430, HERO, 'fist')); fog(c, 1050, 1); text(c, 'МАН ТОҶИКАМ', 960, 1030, 230); arrow(c, (330, 420), (120, 250))


# (vaqt, qator, obyekt, qanday chiqadi, harakat, keyingisiga o'tish, chizuvchi)
F = [
 ('0.0–1.1', '(мусиқа)', 'Қоронғида қизил нур нуқтаси', 'Зарбда нуқта катта қизил доирага айланади', 'Зарралар учади', 'тутун ичига кириш', k00),
 ('1.1–2.8', 'Насли Ориёнам', 'Қадимги орий чавандозининг ҳайкали', 'Тутундан пастдан кўтарилади; ёзув ҳарфма-ҳарф терилади', 'Камера секин яқинлашади', 'glitch', k01),
 ('2.8–5.3', 'Миллати Каёнам', 'Каён шоҳи, устунли қаср (оқ фон)', 'Устунлар пастдан ўсиб чиқади, ёзув улар ортидан', 'Шоҳ ўнгдан сирпаниб киради', 'ёзув ичидан ўтиш', k02),
 ('5.3–7.4', 'Рустами замонам', 'Рустам ва говсар гурзи', 'Гурзи зарби: ер ёрилади, Рустам ёриқдан кўринади', 'Силкиниш, тош учади', 'ёриқдаги нур', k03),
 ('7.4–10.0', 'Ман тоҷикам', 'Бугунги йигит, кўзида қизил тасма', 'Улкан ёзув орқада, йигит унинг олдига кўтарилади', 'Тасма зарбда очилади', 'камера юқорига', k04),
 ('10.0–11.4', '(мусиқа)', 'Бургут ва Помир', 'Қатлам-қатлам параллакс', 'Бургут кадрни кесиб ўтади', 'қанот кадрни ёпади', k04b),
 ('11.4–13.5', 'Кӯҳи сарбаландам', 'Чўққи устидаги инсон', 'Камера пастдан тепага кўтарилади, ёзув чапдан', 'Булут сурилади', 'чақмоқ', k05),
 ('13.5–15.5', 'Кохи бегазандам', 'Китоб саҳифаларидан кох', 'Саҳифалар учиб келиб кохни қуради', 'Чақмоқ уриб қайтади', 'саҳифа кадрни ёпади', k06),
 ('15.5–17.7', 'Шоду арҷмандам', 'Атласли раққоса', 'Доира зарбидан ҳалқалар, раққоса айланиб чиқади', 'Ҳалқалар битда ураверади', 'айланиш', k07),
 ('17.7–21.9', 'Ман тоҷикам', 'Минглаб халқ', 'Қатор-қатор кўтарилади, ҳар битда бир қатор', 'Камера устидан учади', 'мато (атлас) ёпади', k08),
 ('21.9–23.9', 'Рӯди пурхурӯшам', 'Дарё', 'Атлас матоси сувга айланиб отилади', 'Оқим камера томон', 'сув экранни босади', k09),
 ('23.9–25.8', 'Вориси Курушам', 'Куруш ва йигит: бир юз', 'Чизиқ ўтади, тош ҳайкал тирик юзга айланади', 'Секин яқинлашув', 'тош тўкилади', k10),
 ('25.8–27.8', 'Бори худ ба дӯшам', 'Юк кўтарган одам', 'Қора қиялик чизилади, одам чапдан киради', 'Ҳар битда бир қадам', 'қуёшга кириш', k11),
 ('27.8–31.9', 'Ман тоҷикам', 'Исмоили Сомонӣ ҳайкали (олтин)', 'Тутун тарқалиб ҳайкал очилади, ёзув икки ёнда', 'Камера пастдан юқорига', 'олтин чанг', k12),
 ('31.9–33.9', 'Аҳли илму динам', 'Ибни Сино, китоб, юлдуз харитаси', 'Китоб очилиб, юлдузлар чизиқ билан уланади', 'Ҳалқалар айланади', 'томчи тушади', k13),
 ('33.9–36.1', 'Пок сарзаминам', 'Битта томчи (тинч кадр)', 'Томчи тушади, ҳалқалар ичида водий очилади', 'Секин, ўтишсиз', 'ҳалқа кўзга айланади', k14),
 ('36.1–38.4', 'Чашми кам набинам', 'Кўз, қорачиқда байроқ', 'Кўз бирдан очилади', 'Қорачиққа шўнғиш', 'байроқ ичига', k15),
 ('38.4–42.5', 'Ман тоҷикам', 'Аждодлар ва йигит', 'Ҳар битда ортидан биттаси пайдо бўлади', 'Камера орқага чиқади', 'нур сўнади', k16),
 ('42.5–44.6', 'Тахту тоҷ дорам', 'Тож', 'Қоронғида тепадан нур, тож аста тушади', 'Чанг зарралари', 'нур эрийди', k17),
 ('44.6–46.6', 'Боз ҳам хоксорам', 'Кекса қўллар ва нон', 'Нон икки бўлакка синади', 'Жуда секин', 'буғ кўтарилади', k18),
 ('46.6–48.6', 'Кинае надорам', 'Очиқ кафт ва оқ кабутар', 'Кафт очилади, кабутар учиб чиқади (оқ фон)', 'Кабутар камерага', 'қанот ёпади', k19),
 ('48.6–52.0', 'Ман тоҷикам', 'Чўққи, байроқ, инсон', 'Камера узоқлашиб бутун манзара очилади', 'Байроқ ҳилпирайди', 'қорайиш', k20),
]


def font(n, f='M900.ttf'):
    return ImageFont.truetype(os.path.join(HERE, 'fonts', f), n)


def wrap(d, s, f, w):
    out, line = [], ''
    for word in s.split():
        if line and d.textlength(line + ' ' + word, font=f) > w:
            out.append(line); line = word
        else:
            line = (line + ' ' + word).strip()
    return out + [line]


def main(out):
    os.makedirs(out, exist_ok=True)
    pages, per = [], 4
    total = (len(F) + per - 1) // per
    for i, (tm, line, obj, how, move, tr, fn) in enumerate(F):
        if i % per == 0:
            page = Image.new('RGB', (1980, 1760), '#111015'); d = ImageDraw.Draw(page); pages.append(page)
            d.text((30, 26), '«МАН ТОҶИКАМ»  ·  СТОРИБОРД 2', font=font(44), fill=GOLD)
            d.text((1950, 36), f'саҳифа {len(pages)}/{total}  ·  ҳайкаллар ҳозирча силуэт, кўк стрелка = ҳаракат', font=font(24, 'Oswald.ttf'), fill='#bbb7c4', anchor='ra')
        CUR[0] = i
        s = skia.Surface(1920, 1080); c = s.getCanvas(); fn(c)
        im = Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]).resize((950, 534), Image.LANCZOS)
        x, y = 30 + (i % 2) * 970, 100 + (i % 4 // 2) * 825
        page.paste(im, (x, y))
        d.text((x, y + 550), f'{i + 1}.  {line.upper()}', font=font(34), fill='#ffffff')
        d.text((x + 950, y + 556), tm + ' с', font=font(28, 'Oswald.ttf'), fill=GOLD, anchor='ra')
        yy = y + 600
        for label, val in (('Объект', obj), ('Чиқиши', how), ('Ҳаракат', move), ('Ўтиш', tr)):
            d.text((x, yy), label + ':', font=font(22), fill='#ff6b6b')
            for ln in wrap(d, val, font(26, 'Oswald.ttf'), 800)[:2]:
                d.text((x + 140, yy - 4), ln, font=font(26, 'Oswald.ttf'), fill='#e8e4ee'); yy += 36
            yy += 6
    for n, p in enumerate(pages):
        p.save(os.path.join(out, f's{n + 1}.jpg'), quality=88)
    pages[0].save(os.path.join(out, 'storibord2.pdf'), save_all=True, append_images=pages[1:], quality=88, resolution=150)
    print(len(F), 'kadr', len(pages), 'sahifa')


main(sys.argv[1])
