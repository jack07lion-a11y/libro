"""«Ман тоҷикам!» yakuniy montaj: anime rasmlar + kamera, o'tishlar, effektlar, grafik yozuvlar.
  python3 montage.py still OUT.jpg t1 t2 ...
  python3 montage.py video OUT.mp4 AUDIO
"""
import math, os, random, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np
import skia
from PIL import Image
from art import *
import film

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, END = 30, 52.0
BP, B0 = film.BP, film.B0
SAMP = skia.SamplingOptions(skia.CubicResampler.Mitchell())
FULL = skia.Rect(0, 0, 1920, 1080)

# qator: (matn, uslub, x, y, o'lcham koeffitsienti)
TITLES = [
    ('НАСЛИ\nОРИЁНАМ!', 'gold', 1455, 300, .95), ('МИЛЛАТИ КАЁНАМ!', 'ribbon', 960, 965, 1),
    ('РУСТАМИ ЗАМОНАМ!', 'slam', 960, 950, 1.2), ('МАН ТОҶИКАМ!', 'mega', 1180, 930, .82),
    ('КӮҲИ\nСАРБАЛАНДАМ!', 'stack', 560, 280, 1.2), ('КОХИ БЕГАЗАНДАМ!', 'script', 960, 150, 1.4),
    ('ШОДУ АРҶМАНДАМ!', 'bounce', 960, 970, 1), ('МАН ТОҶИКАМ!', 'mega', 960, 190, 1),
    ('РӮДИ ПУРХУРӮШАМ!', 'wave', 960, 160, 1), ('ВОРИСИ\nКУРУШАМ!', 'gold', 1440, 420, 1),
    ('БОРИ ХУД БА ДӮШАМ!', 'slam', 700, 955, 1.15), ('МАН ТОҶИКАМ!', 'mega', 960, 950, .85),
    ('АҲЛИ ИЛМУ ДИНАМ!', 'script', 960, 975, 1.35), ('ПОК САРЗАМИНАМ!', 'hand', 960, 170, 1),
    ('ЧАШМИ КАМ НАБИНАМ!', 'rgb', 960, 950, 1), ('МАН ТОҶИКАМ!', 'mega', 960, 960, .9),
    ('ТАХТУ ТОҶ ДОРАМ!', 'gold', 960, 955, 1), ('БОЗ ҲАМ ХОКСОРАМ!', 'hand', 960, 150, .9),
    ('КИНАЕ\nНАДОРАМ!', 'bounce', 390, 260, .95), ('МАН ТОҶИКАМ!', 'mega', 610, 210, .78),
]
for i, (txt, st, x, y, _) in enumerate(TITLES):
    s, e = film.LINES[i][:2]
    film.LINES[i] = (s, e, txt, st, x, y)

# (boshi, rasm, kamera [(ulush, cx, cy, zoom)], o'tish, effektlar, yozuv orqada)
C_ = (960, 540)
def path(*k):
    return list(k)


SHOTS = [
    (0.00, 0, path((0, 960, 540, 1), (1, 960, 540, 1)), 'fade', [], False),
    (1.00, 1, path((0, 820, 560, 1.22), (1, 960, 540, 1.05)), 'burst', ['embers', 'dust'], True),
    (2.70, 2, path((0, 960, 760, 1.55), (.55, 960, 420, 1.35), (1, 960, 540, 1.03)), 'glitch', ['gold', 'rays'], False),
    (5.15, 3, path((0, 800, 420, 1.45), (.45, 960, 540, 1.04), (1, 1000, 520, 1.14)), 'shatter', ['lightning', 'impact', 'rocks'], False),
    (7.25, 4, path((0, 560, 420, 1.7), (.4, 700, 480, 1.3), (1, 960, 540, 1.04)), 'iris', ['petals'], False),
    (9.95, 5, path((0, 1200, 500, 1.35), (1, 800, 520, 1.12)), 'whip', ['clouds', 'speed'], False),
    (11.30, 6, path((0, 760, 700, 1.45), (.6, 1200, 520, 1.2), (1, 960, 540, 1.03)), 'zoom', ['snow', 'rays'], False),
    (13.45, 7, path((0, 960, 620, 1.04), (1, 960, 500, 1.22)), 'page', ['rain', 'lightning', 'gold'], False),
    (15.50, 8, path((0, 860, 350, 1.55), (.5, 860, 450, 1.25), (1, 960, 540, 1.05)), 'iris', ['petals', 'rings'], False),
    (17.70, 9, path((0, 960, 620, 1.04), (.42, 960, 540, 1.18), (.5, 1450, 400, 1.75), (.74, 1250, 480, 1.7), (1, 960, 540, 1.05)), 'flash', ['confetti', 'fireworks'], False),
    (21.85, 10, path((0, 960, 420, 1.35), (1, 900, 640, 1.12)), 'water', ['spray', 'shake'], False),
    (23.85, 11, path((0, 640, 330, 1.6), (.45, 900, 500, 1.15), (1, 960, 540, 1.03)), 'light', ['embers', 'gold'], False),
    (25.80, 12, path((0, 700, 640, 1.3), (1, 1150, 450, 1.25)), 'slice', ['dust'], False),
    (27.80, 13, path((0, 960, 760, 1.6), (.45, 960, 450, 1.3), (1, 960, 540, 1.02)), 'flash', ['fireworks', 'gold'], False),
    (31.85, 14, path((0, 1300, 420, 1.35), (1, 780, 580, 1.18)), 'page', ['gold', 'stars'], False),
    (33.85, 15, path((0, 700, 640, 1.3), (1, 1150, 500, 1.1)), 'water', ['petals', 'rays'], False),
    (36.10, 16, path((0, 800, 540, 1.04), (.6, 800, 530, 1.2), (1, 640, 580, 2.1)), 'zoom', ['embers'], False),
    (38.35, 17, path((0, 960, 700, 1.7), (.22, 500, 300, 1.9), (.45, 960, 280, 1.9), (.68, 1420, 320, 1.9), (1, 960, 540, 1.02)), 'iris', ['gold', 'rays'], False),
    (42.45, 18, path((0, 960, 330, 1.7), (1, 960, 560, 1.12)), 'light', ['gold', 'beam'], False),
    (44.55, 19, path((0, 800, 720, 1.35), (1, 960, 520, 1.08)), 'fade', ['steam', 'dust'], False),
    (46.55, 20, path((0, 1000, 760, 1.4), (1, 1000, 400, 1.15)), 'flash', ['feathers', 'rays'], False),
    (48.50, 21, path((0, 1420, 420, 1.8), (.55, 1150, 500, 1.2), (1, 960, 540, 1.0)), 'burst', ['embers', 'petals', 'rays'], False),
]

_cache = {}


def img(path_):
    if path_ not in _cache:
        _cache[path_] = skia.Image.open(os.path.join(HERE, path_))
    return _cache[path_]


def shot_end(i):
    return SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END


def camera(i, t):
    a, b = SHOTS[i][0], shot_end(i)
    p = min(1.0, max(0.0, (t - a) / (b - a)))
    k = SHOTS[i][2]
    j = 0
    while j + 2 < len(k) and p > k[j + 1][0]:
        j += 1
    u = min(1, max(0, (p - k[j][0]) / max(1e-6, k[j + 1][0] - k[j][0])))
    u = .25 * u + .75 * u * u * (3 - 2 * u)
    x, y, z = (k[j][n] + (k[j + 1][n] - k[j][n]) * u for n in (1, 2, 3))
    z *= 1 + .022 * math.exp(-((t - B0) % BP) * 11)
    return x, y, z


def apply_cam(c, x, y, z, dx=0, dy=0, rot=0):
    z = max(z, 1.0)
    x = min(max(x, 960 / z), 1920 - 960 / z); y = min(max(y, 540 / z), 1080 - 540 / z)
    c.translate(960 + dx, 540 + dy); c.rotate(rot); c.scale(z, z); c.translate(-x, -y)


# ---------- effektlar (hammasi kodda) ----------
def particles(c, t, n, col, vx, vy, size, kind='dot', seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        x0, y0, s = rnd.uniform(0, 2100), rnd.uniform(0, 1200), rnd.uniform(*size)
        sp = rnd.uniform(.6, 1.4)
        x = (x0 + vx * sp * t + math.sin(t * 2 + i) * 18) % 2100 - 90
        y = (y0 + vy * sp * t) % 1200 - 60
        cc = col[i % len(col)]
        if kind == 'glow':
            glow(c, x, y, s * 4, cc, .65); c.drawCircle(x, y, s * .6, fill('#fff6d8'))
        elif kind == 'leaf':
            c.save(); c.translate(x, y); c.rotate(i * 47 + t * 110 * sp); c.scale(1, .35 + .65 * abs(math.sin(t * 3 + i)))
            c.drawPath(P([(-s, 0, 1), (0, -s * .65), (s, 0, 1), (0, s * .65)]), fill(cc, .92)); c.restore()
        elif kind == 'line':
            c.drawLine(x, y, x + vx * .035, y + vy * .035, stroke(cc, s * .5, .55))
        else:
            c.drawCircle(x, y, s, fill(cc, .75))


def bolt(c, x0, y0, x1, y1, seed, a):
    rnd = random.Random(seed)
    pts = [(x0, y0)] + [(x0 + (x1 - x0) * k / 9 + rnd.uniform(-60, 60), y0 + (y1 - y0) * k / 9 + rnd.uniform(-20, 20)) for k in range(1, 9)] + [(x1, y1)]
    p = P(pts, False, False)
    for w, col, al in ((42, '#8a6aff', .25), (15, '#cfd8ff', .6), (5, '#ffffff', 1)):
        c.drawPath(p, stroke(col, w, al * a))


def rays_soft(c, x, y, t, col='#fff0c0', a=.11):
    p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus,
                   Shader=skia.GradientShader.MakeRadial((x, y), 1900, [C(col, a * 1.6), C(col, 0)]))
    rnd = random.Random(5)
    for i in range(16):
        ang = i / 16 * 6.283 + t * .09 + rnd.uniform(-.1, .1); w = rnd.uniform(.03, .08)
        c.drawPath(P([(x, y), (x + 2400 * math.cos(ang - w), y + 2400 * math.sin(ang - w)), (x + 2400 * math.cos(ang + w), y + 2400 * math.sin(ang + w))], smooth=False), p)


def effects(c, t, age, fx):
    for f in fx:
        if f == 'embers':
            particles(c, t, 55, ['#ffb03a', '#ffd86a'], 50, -150, (2.5, 7), 'glow', 11)
        elif f == 'gold':
            particles(c, t, 45, ['#ffd86a', '#fff0b0'], 14, -34, (1.5, 5), 'glow', 23)
        elif f == 'dust':
            particles(c, t, 110, ['#ffe6c0', '#d8a878'], -260, -26, (1.5, 4.5), 'dot', 5)
        elif f == 'petals':
            particles(c, t, 55, ['#ffd0dc', '#fff0f2', '#ff9ab4'], -190, 130, (8, 19), 'leaf', 7)
        elif f == 'snow':
            particles(c, t, 190, ['#ffffff'], -240, 90, (1.5, 5.5), 'dot', 9)
        elif f == 'confetti':
            particles(c, t, 130, ['#d81e3c', '#ffffff', '#2aa05a', '#ffd35a'], 40, 260, (8, 15), 'leaf', 13)
        elif f == 'feathers':
            particles(c, t, 24, ['#ffffff', '#f0f4ff'], -90, 95, (12, 28), 'leaf', 17)
        elif f == 'rocks':
            particles(c, age + 3, 40, ['#4a3a50', '#2a1c30'], 260, -420 + 300 * age, (6, 18), 'leaf', 19)
        elif f == 'rain':
            particles(c, t, 260, ['#cfe0ff'], -520, 1700, (3, 6), 'line', 21)
        elif f == 'stars':
            particles(c, t, 40, ['#9ad8ff', '#ffffff'], 0, -55, (1.5, 4), 'glow', 29)
        elif f == 'spray':
            particles(c, t, 150, ['#ffffff', '#d8f6ff'], 120, 520, (2, 9), 'dot', 31)
        elif f == 'clouds':
            for i in range(9):
                glow(c, (i * 330 + t * 420) % 2700 - 400, 840 + 160 * math.sin(i * 2.4), 340, '#ffffff', .2, False)
        elif f == 'steam':
            for i in range(14):
                k = (t * .45 + i / 14) % 1
                glow(c, 820 + i % 5 * 70 + math.sin(t * 2 + i) * 34, 800 - k * 420, 50 + k * 90, '#fff8ee', .24 * (1 - k), False)
        elif f == 'rays':
            rays_soft(c, 1500, 260, t)
        elif f == 'beam':
            rays_soft(c, 960, -60, t, '#ffe8a0', .14); glow(c, 960, 460, 420, '#ffd86a', .16 + .08 * math.exp(-((t - B0) % BP) * 5))
        elif f == 'speed':
            k = max(0, 1 - age / .7)
            if k:
                speed(c, 960, 540, 80, 650, '#ffffff', .55 * k, int(t * 30))
        elif f == 'lightning':
            ph = (t - B0) % (BP * 2)
            if ph < .16:
                n = int((t - B0) / (BP * 2)); a = 1 - ph / .16
                bolt(c, 250 + (n * 463) % 1400, -30, 120 + (n * 731) % 1650, 520, n, a)
                c.drawRect(FULL, fill('#dfe4ff', .2 * a))
        elif f == 'rings':
            k = ((t - B0) % BP) / BP
            c.drawCircle(880, 500, 220 + k * 900, stroke('#fff6c0', 16 * (1 - k), .7 * (1 - k)))
        elif f == 'fireworks':
            for n in range(5):
                k = (t * .9 + n * .23) % 1
                seed = int(t * .9 + n * .23) * 7 + n
                rnd = random.Random(seed)
                x, y = rnd.uniform(150, 1770), rnd.uniform(90, 380)
                col = ('#ff5a7a', '#5affc0', '#ffd46a', '#7ac0ff', '#ffffff')[n]
                r = 40 + (1 - (1 - k) ** 3) * 220
                for j in range(30):
                    an = j / 30 * 6.283
                    c.drawLine(x + math.cos(an) * r * .65, y + math.sin(an) * r * .65 + 50 * k * k,
                               x + math.cos(an) * r, y + math.sin(an) * r + 80 * k * k, stroke(col, 5 * (1 - k), 1 - k))
                glow(c, x, y, r, col, .3 * (1 - k))


def intro(c, t):
    c.drawRect(FULL, fill('#07040c'))
    k = min(1, t / 1.0)
    glow(c, 960, 540, 140 + 900 * k ** 3, '#ff6a2a', .35 + .5 * k)
    beat = math.exp(-((t - B0) % BP) * 7)
    for i in range(3):
        u = ((t - B0) / BP + i / 3) % 1
        c.drawCircle(960, 540, 30 + u * 700 * k, stroke('#ffcf6a', 5 * (1 - u), .7 * (1 - u)))
    particles(c, t * 2, 90, ['#ffd86a', '#ff9a3a'], 0, -80, (1, 4), 'glow', 3)
    glow(c, 960, 540, 50 + 40 * beat + 300 * k ** 5, '#fff6d8', 1)


# ---------- yozuv ----------
def titles(c, t):
    for i, (txt, st, x, y, sc) in enumerate(TITLES):
        s, e = film.LINES[i][:2]
        if s <= t < e + .08:
            c.save(); c.translate(x, y); c.scale(sc, sc); c.translate(-x, -y)
            film.title(c, i, t)
            c.restore()
    if t > 50.0:
        al = min(1, (t - 50.0) / .5)
        for p, px, py, w in film._text_path('ТОҶИКИСТОН', 'tall', 120, 610, 385)[0]:
            c.save(); c.translate(px, py); c.drawPath(p, stroke(INK, 18, al)); c.drawPath(p, fill('#ffd46a', al)); c.restore()


def shot(c, i, t):
    a, num, _, _, fx, behind = SHOTS[i]
    if num == 0:
        intro(c, t)
        return
    x, y, z = camera(i, t)
    age = t - a
    dx = dy = 0
    if 'impact' in fx or 'shake' in fx:
        d = 34 * math.exp(-age * 4) + (7 if 'shake' in fx else 0) * math.exp(-((t - B0) % BP) * 6)
        dx, dy = d * math.sin(t * 83), d * math.cos(t * 71)
        z = max(z, 1.05)
    c.save(); apply_cam(c, x, y, z, dx, dy)
    c.drawImageRect(img(f'keyart/k{num:02d}.jpg'), FULL, SAMP)
    c.restore()
    if behind:
        titles(c, t)
        # qahramon yozuv oldida; fondan sal kattaroq - chuqurlik hissi
        c.save(); apply_cam(c, x, y, z, dx, dy); c.translate(960, 1080); s = 1 + .012 * min(1, age / 1.5); c.scale(s, s); c.translate(-960, -1080)
        c.drawImageRect(img(f'cut/k{num:02d}.png'), FULL, SAMP)
        c.restore()
    effects(c, t, age, fx)
    if not behind:
        titles(c, t)


def snap(i, t, scale):
    s = skia.Surface(int(1920 * scale), int(1080 * scale)); c = s.getCanvas(); c.scale(scale, scale)
    shot(c, i, t)
    return s.makeImageSnapshot()


def draw(c, t, scale):
    i = 0
    while i + 1 < len(SHOTS) and t >= SHOTS[i + 1][0]:
        i += 1
    a, tr = SHOTS[i][0], SHOTS[i][3]
    age = t - a
    D = .34
    if i == 0 or age >= D:
        shot(c, i, t)
        if i == 0 and t < .3:
            c.drawRect(FULL, fill('#000000', 1 - t / .3))
        return
    k = age / D
    e = 1 - (1 - k) ** 3
    old, new = snap(i - 1, t, scale), snap(i, t, scale)

    def put(im, al=1.0, m=None, blend=None, cf=None):
        p = skia.Paint(Alphaf=al)
        if blend is not None:
            p.setBlendMode(blend)
        if cf is not None:
            p.setColorFilter(cf)
        c.save()
        if m:
            m()
        c.drawImageRect(im, FULL, SAMP, p)
        c.restore()

    def about(z=1, rot=0, dx=0, dy=0):
        def f():
            c.translate(960 + dx, 540 + dy); c.rotate(rot); c.scale(z, z); c.translate(-960, -540)
        return f

    if tr == 'iris':
        put(old, 1, about(1 + .25 * e))
        r = 1150 * e ** 1.4
        cl = skia.Path(); cl.addCircle(960, 540, r)
        c.save(); c.clipPath(cl, doAntiAlias=True); put(new); c.restore()
        c.drawCircle(960, 540, r, stroke('#d81e3c', 90 * (1 - k)))
        c.drawCircle(960, 540, r + 60 * (1 - k), stroke('#ffd46a', 14 * (1 - k)))
    elif tr == 'whip':
        off = -1920 * e
        for g in range(5):
            gx = 110 * math.sin(math.pi * k) * (g - 2)
            put(old, .45 if g else 1, about(dx=off + gx)); put(new, .45 if g else 1, about(dx=off + 1920 + gx))
    elif tr == 'zoom':
        if k < .5:
            for g in range(4):
                put(old, 1 if not g else .3, about(1 + (k * 2) ** 2 * 1.4 + g * .08 * k * 2))
        else:
            u = (1 - k) * 2
            for g in range(4):
                put(new, 1 if not g else .3, about(1 + u * u * .9 + g * .07 * u))
    elif tr == 'slice':
        put(old)
        for n, sign in ((0, 1), (1, -1)):
            poly = P([(0, 0), (1920, 0), (1920, 420), (0, 660)] if n == 0 else [(0, 660), (1920, 420), (1920, 1080), (0, 1080)], smooth=False)
            c.save(); c.translate(sign * 1920 * (1 - e), -sign * 240 * (1 - e)); c.clipPath(poly, doAntiAlias=True); put(new)
            c.restore()
        c.drawPath(P([(0, 650), (1920, 410), (1920, 430), (0, 670)], smooth=False), fill('#ffffff', 1 - k))
    elif tr == 'shatter':
        put(new, 1, about(1 + .12 * (1 - e)))
        rnd = random.Random(8)
        for gx in range(6):
            for gy in range(4):
                for half in (0, 1):
                    x0, y0, w, h = gx * 320, gy * 270, 320, 270
                    pts = [(x0, y0), (x0 + w, y0), (x0, y0 + h)] if half == 0 else [(x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
                    cx, cy = sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3
                    sp = rnd.uniform(.5, 1.6); rot = rnd.uniform(-90, 90)
                    c.save(); c.translate((cx - 960) * e * 1.5 * sp, (cy - 540) * e * 1.5 * sp + 500 * k * k)
                    c.translate(cx, cy); c.rotate(rot * k); c.translate(-cx, -cy)
                    path_ = P(pts, smooth=False)
                    c.save(); c.clipPath(path_, doAntiAlias=True); put(old, 1 - k * k); c.restore()
                    c.drawPath(path_, stroke('#ffffff', 3, (1 - k) * .9)); c.restore()
    elif tr == 'glitch':
        put(old if k < .5 else new)
        rnd = random.Random(int(t * 60))
        other = new if k < .5 else old
        for _ in range(int(18 * math.sin(math.pi * k)) + 2):
            y = rnd.uniform(0, 1040); h = rnd.uniform(8, 90); sh = rnd.uniform(-220, 220)
            c.save(); c.clipRect(skia.Rect(0, y, 1920, y + h)); put(other if rnd.random() < .5 else (old if k < .5 else new), 1, about(dx=sh)); c.restore()
            if rnd.random() < .45:
                c.drawRect(skia.Rect(0, y, 1920, y + h * .2), fill(rnd.choice(('#ff2050', '#20e0ff', '#ffffff')), .5))
    elif tr == 'page':
        put(new)
        edge = 1920 * (1 - e)
        c.save(); c.clipRect(skia.Rect(0, 0, edge, 1080)); put(old); c.restore()
        sh = skia.GradientShader.MakeLinear([(edge - 90, 0), (edge + 180, 0)], [C('#f3e2b4', 0), C('#fff6d8', .95), C('#8a6a34', .7), C('#000000', 0)], [0, .33, .55, 1])
        c.drawRect(skia.Rect(edge - 90, 0, edge + 180, 1080), skia.Paint(Shader=sh))
    elif tr == 'water':
        put(old)
        rows = 54
        front = -300 + 1600 * e
        for r in range(rows):
            y = r * 20
            if y < front:
                sh = math.sin(y * .03 + t * 14) * 60 * (1 - k)
                c.save(); c.clipRect(skia.Rect(0, y, 1920, y + 21)); put(new, 1, about(1.07 - .07 * k, dx=sh)); c.restore()
        crest = P([(x, front + math.sin(x * .012 + t * 18) * 34) for x in range(-100, 2100, 80)], close=False)
        c.drawPath(crest, stroke('#c8f4ff', 46 * (1 - k) + 6, .8 * (1 - k)))
    elif tr == 'burst':
        if k < .4:
            put(old, 1, about(1 + k))
        else:
            put(new, 1, about(1 + .22 * (1 - e)))
        a_ = max(0, 1 - abs(k - .4) / .5)
        glow(c, 960, 540, 1700, '#fff2c0', a_)
        speed(c, 960, 540, 70, 380 + 500 * k, '#fff6d8', (1 - k) * .8, 5)
    elif tr == 'light':
        put(old); put(new, min(1, k * 1.6))
        x = -500 + 2900 * k
        sh = skia.GradientShader.MakeLinear([(x - 420, 0), (x + 420, 160)], [C('#fff0b0', 0), C('#fff8e0', .95), C('#fff0b0', 0)])
        c.drawRect(FULL, skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kPlus))
    elif tr == 'fade':
        put(old); put(new, k)
    else:  # flash
        put(new, 1, about(1 + .14 * (1 - e)))
        c.drawRect(FULL, fill('#fff8ea', max(0, 1 - k * 1.7)))


def render(t, scale=1.0):
    W_, H_ = int(1920 * scale), int(1080 * scale)
    s = skia.Surface(W_, H_); c = s.getCanvas(); c.scale(scale, scale)
    draw(c, t, scale)
    vg = skia.GradientShader.MakeRadial((960, 540), 1150, [C('#000000', 0), C('#000000', 0), C('#0a0418', .38)], [0, .6, 1])
    c.drawRect(FULL, skia.Paint(Shader=vg, Dither=True))
    if t > 51.4:
        c.drawRect(FULL, fill('#000000', min(1, (t - 51.4) / .6)))
    return Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3])


def frame(a):
    n, d = a
    render(n / FPS).save(f'{d}/f{n:05d}.jpg', quality=93, subsampling=0)


if __name__ == '__main__':
    if sys.argv[1] == 'still':
        ts = [float(v) for v in sys.argv[3:]]
        cols = 4
        sheet = Image.new('RGB', (480 * cols, 270 * ((len(ts) + cols - 1) // cols)))
        for n, t in enumerate(ts):
            sheet.paste(render(t, .25), (n % cols * 480, n // cols * 270))
        sheet.save(sys.argv[2], quality=90)
    else:
        out, audio = sys.argv[2], sys.argv[3]
        with tempfile.TemporaryDirectory() as d:
            with Pool(4) as p:
                p.map(frame, [(n, d) for n in range(int(END * FPS))], chunksize=4)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{d}/f%05d.jpg', '-i', audio, '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', '7M', '-bufsize', '14M', '-pix_fmt', 'yuv420p',
                            '-c:a', 'copy', '-shortest', '-movflags', '+faststart', out], check=True)
