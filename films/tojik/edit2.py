"""«Ман тоҷикам!» - velocity edit: qatlamli parallaks, o'z harflarimiz, zarbga urilgan o'tishlar.
  python3 edit2.py still OUT.jpg t1 t2 ...
  python3 edit2.py video OUT.mp4 ASL_VIDEO        (ovoz asl fayldan o'zgarmay ko'chiriladi)
"""
import math, os, random, subprocess, sys, tempfile
from functools import lru_cache
from multiprocessing import Pool
import cv2
import numpy as np
import skia
from PIL import Image
from art import C, P, fill, stroke, glow, speed, flag
import film
import montage as M
from letters import Word

cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, END = 30, 52.0
BP, B0 = film.BP, film.B0
W, H = 1920, 1080
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def beat(t):
    return max(0.0, math.exp(-((t - B0) % BP) * 9))


def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))


def ramp(x, b=.25, k=3):
    """tezlik egri chizig'i: tez kiradi, o'rtada sekin, tez chiqadi (0..1)"""
    q = clamp(x) * 2 - 1
    return .5 + .5 * (b * q + (1 - b) * math.copysign(abs(q) ** k, q))


# ============ KADRLAR =================================================
# rasm, o'tish, effekt, parallaks yo'nalishi, kadrlashlar [(boshlanish ulushi, x, y, zoom boshi, zoom oxiri)]
S = [
    (0.00, 0, 'fade', [], 1, []),
    (1.00, 1, 'burst', ['embers', 'dust'], 1, [(0, 620, 420, 1.45, 1.36), (.5, 960, 540, 1.08, 1.16)]),
    (2.70, 2, 'zoom', ['gold', 'rays'], -1, [(0, 960, 230, 1.9, 1.7), (.3, 960, 540, 1.08, 1.14), (.75, 960, 420, 1.45, 1.55)]),
    (5.15, 3, 'whipx', ['lightning', 'rocks'], 1, [(0, 960, 300, 1.75, 1.6), (.25, 960, 540, 1.1, 1.18), (.75, 800, 700, 1.6, 1.75)]),
    (7.25, 4, 'shatter', ['petals'], -1, [(0, 780, 240, 2.1, 1.9), (.19, 900, 450, 1.35, 1.3), (.56, 960, 540, 1.07, 1.14)]),
    (9.95, 5, 'fly', ['clouds', 'speed'], 1, [(0, 960, 540, 1.1, 1.35)]),
    (11.30, 6, 'whipy', ['snow', 'rays'], -1, [(0, 1600, 520, 2.0, 1.85), (.3, 960, 540, 1.08, 1.16)]),
    (13.45, 7, 'ink', ['rain', 'lightning'], 1, [(0, 960, 540, 1.1, 1.2), (.52, 960, 560, 1.55, 1.68)]),
    (15.50, 8, 'flag', ['petals'], -1, [(0, 800, 300, 1.85, 1.7), (.26, 960, 540, 1.08, 1.14), (.74, 350, 640, 1.8, 1.9)]),
    (17.70, 9, 'word', ['confetti', 'fireworks'], 1, [(0, 960, 540, 1.08, 1.14), (.38, 1450, 420, 1.85, 1.75), (.62, 500, 640, 1.8, 1.7), (.82, 960, 540, 1.07, 1.1)]),
    (21.85, 10, 'zoom', ['spray'], -1, [(0, 960, 700, 1.5, 1.35), (.5, 960, 500, 1.1, 1.2)]),
    (23.85, 11, 'rise', ['embers', 'gold'], 1, [(0, 620, 250, 2.0, 1.85), (.27, 700, 760, 1.75, 1.65), (.52, 960, 540, 1.08, 1.14)]),
    (25.80, 12, 'whipx', ['dust'], -1, [(0, 1420, 380, 1.95, 1.8), (.5, 960, 540, 1.1, 1.2)]),
    (27.80, 13, 'word', ['fireworks', 'gold'], 1, [(0, 960, 540, 1.08, 1.14), (.38, 960, 520, 1.75, 1.9), (.62, 960, 190, 1.9, 1.75), (.8, 960, 540, 1.07, 1.12)]),
    (31.85, 14, 'ink', ['gold', 'stars'], -1, [(0, 750, 380, 1.8, 1.65), (.5, 960, 540, 1.08, 1.16)]),
    (33.85, 15, 'whipy', ['petals', 'rays'], 1, [(0, 560, 800, 1.7, 1.55), (.5, 960, 540, 1.08, 1.18)]),
    (36.10, 16, 'fly', ['embers'], -1, [(0, 960, 540, 1.08, 1.16), (.45, 620, 560, 1.9, 2.05), (.72, 960, 540, 1.12, 1.2)]),
    (38.35, 17, 'eye', ['gold', 'rays'], 1, [(0, 520, 330, 2.0, 1.9), (.13, 960, 290, 2.0, 1.9), (.26, 1400, 330, 2.0, 1.9), (.39, 800, 620, 1.55, 1.45), (.52, 960, 540, 1.07, 1.15)]),
    (42.45, 18, 'shatter', ['gold', 'beam'], -1, [(0, 960, 480, 2.0, 1.8), (.5, 960, 540, 1.08, 1.18)]),
    (44.55, 19, 'flag', ['steam', 'dust'], 1, [(0, 960, 800, 1.8, 1.65), (.3, 640, 370, 1.85, 1.75), (.55, 960, 540, 1.07, 1.13)]),
    (46.55, 20, 'zoom', ['feathers', 'rays'], -1, [(0, 1020, 300, 1.75, 1.6), (.5, 960, 540, 1.08, 1.16)]),
    (48.50, 21, 'burst', ['embers', 'petals', 'rays'], 1, [(0, 1130, 800, 2.1, 1.95), (.15, 1500, 260, 1.8, 1.7), (.3, 960, 540, 1.25, 1.06)]),
]
# hilpiraydigan joylar: rasm -> (qatlam, x0, y0, x1, y1, kuch)
WAVE = {4: ('bg', 120, 0, 1900, 560, 14), 21: ('both', 1220, 30, 1930, 500, 14), 10: ('both', 0, 620, 1920, 1080, 9),
        9: ('bg', 0, 250, 1920, 760, 5), 8: ('fg', 800, 500, 1900, 1080, 10), 1: ('fg', 0, 0, 420, 450, 9)}


def send(i):
    return S[i + 1][0] if i + 1 < len(S) else END


def snapb(t):
    return B0 + round((t - B0) / BP * 2) * BP / 2


def framings(i):
    a, b = S[i][0], send(i)
    out = []
    for k, fr in enumerate(S[i][5]):
        out.append((a if k == 0 else snapb(a + (b - a) * fr[0]),) + fr[1:])
    return out


def frame_at(i, t):
    fs = framings(i)
    k = 0
    while k + 1 < len(fs) and t >= fs[k + 1][0]:
        k += 1
    t0, x, y, z0, z1 = fs[k]
    t1 = fs[k + 1][0] if k + 1 < len(fs) else send(i)
    u = (t - t0) / max(.05, t1 - t0)
    return k, t0, t1, x, y, z0 + (z1 - z0) * ramp(u, .45, 3) + (0 if u < 1 else (u - 1) * .03), ramp(u, .3, 3)


@lru_cache(maxsize=6)
def layers(n):
    d = os.path.join(HERE, 'layers', f'k{n:02d}_')
    bg = np.array(Image.open(d + 'bg.jpg').convert('RGB'))
    fg = np.array(Image.open(d + 'fg.png').convert('RGBA'))
    dd = cv2.imread(d + 'd.png').astype(np.float32) / 255       # BGR: alfa, old chuqurlik, fon chuqurligi
    fga = fg.astype(np.float32)
    fga[..., :3] *= fga[..., 3:] / 255
    return bg, fga, dd[..., 2], dd[..., 1]


def warp_maps(x, y, z, rot, sx, sy, depth, d0, kx, ky):
    ca, sa = math.cos(rot), math.sin(rot)
    X, Y = (xx - 960 - sx) / z, (yy - 540 - sy) / z
    u = x + X * ca + Y * sa
    v = y - X * sa + Y * ca
    dp = cv2.remap(depth, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - d0
    u += dp * kx
    v += dp * ky
    return u.astype(np.float32), v.astype(np.float32)


def wave(u, v, box, t):
    _, x0, y0, x1, y1, amp = box
    m = np.clip(np.minimum(np.minimum(u - x0, x1 - u), np.minimum(v - y0, y1 - v)) / 110, 0, 1)
    u2 = u + m * amp * .5 * np.sin(v * .019 - t * 6.1)
    v2 = v + m * amp * np.sin(u * .014 - t * 7.3)
    return u2.astype(np.float32), v2.astype(np.float32)


# ============ YOZUV ===================================================
STY = {
    'gold': (('#fffbe0', '#ffc93a', '#b9620c'), '#5a2704', '#2a1002', '#fffdf0'),
    'fire': (('#fff6b0', '#ff8a1e', '#c4160e'), '#5c0804', '#1c0302', '#ffe9a0'),
    'ruby': (('#ffffff', '#ffe9e4', '#ffc9bd'), '#b3122c', '#2c0208', '#e0203c'),
    'royal': (('#ffffff', '#e8c8ff', '#8a3fd8'), '#3a0f70', '#160430', '#ffe27a'),
    'ice': (('#ffffff', '#cdeeff', '#3f9fe0'), '#0e3d7a', '#04122e', '#ffffff'),
    'emerald': (('#f8ffe0', '#8fe87a', '#12875a'), '#05422e', '#011a12', '#fff7b0'),
    'ikat': (('#ff3d6e', '#ffc531', '#18b98a'), '#3b1660', '#12052a', '#ffffff'),
}
# (bo'laklar [(matn, shrift, o'lcham, dx, dy)], x, y, uslub, kirish, orqada)
T = [
    ([('НАСЛИ', 'qalam', 128, 0, -140), ('ОРИЁНАМ!', 'qalam', 176, 0, 25)], 1420, 370, 'gold', 'write', False),
    ([('МИЛЛАТИ', 'qalam', 92, 0, -80), ('КАЁНАМ!', 'qalam', 188, 0, 40)], 960, 900, 'royal', 'rise', False),
    ([('РУСТАМИ', 'tegh', 200, 0, -60), ('ЗАМОНАМ!', 'tegh', 116, 0, 150)], 960, 850, 'fire', 'slam', False),
    ([('МАН', 'tegh', 118, 0, -150), ('ТОҶИКАМ!', 'tegh', 218, 0, 20)], 960, 880, 'ruby', 'slam', False),
    ([('КӮҲИ', 'qalam', 250, 0, -150), ('САРБАЛАНДАМ!', 'qalam', 142, 0, 130)], 720, 300, 'ice', 'rise', True),
    ([('КОХИ', 'qalam', 100, 0, -52), ('БЕГАЗАНДАМ!', 'qalam', 132, 0, 70)], 960, 140, 'gold', 'write', False),
    ([('ШОДУ', 'qalam', 190, 0, -105), ('АРҶМАНДАМ!', 'qalam', 118, 0, 105)], 1420, 270, 'ikat', 'drop', False),
    ([('МАН', 'tegh', 130, 0, -90), ('ТОҶИКАМ!', 'tegh', 250, 0, 60)], 960, 260, 'ruby', 'slam', False),
    ([('РӮДИ', 'qalam', 104, 0, -55), ('ПУРХУРӮШАМ!', 'qalam', 150, 0, 75)], 960, 170, 'ice', 'fly', False),
    ([('ВОРИСИ', 'qalam', 140, 0, -130), ('КУРУШАМ!', 'qalam', 170, 0, 40)], 1425, 440, 'gold', 'write', False),
    ([('БОРИ ХУД', 'tegh', 120, 0, -80), ('БА ДӮШАМ!', 'tegh', 130, 0, 75)], 540, 330, 'fire', 'fly', False),
    ([('МАН', 'tegh', 110, 0, -125), ('ТОҶИКАМ!', 'tegh', 206, 0, 25)], 960, 890, 'ruby', 'slam', False),
    ([('АҲЛИ ИЛМУ ДИНАМ!', 'qalam', 132, 0, 0)], 960, 955, 'emerald', 'write', False),
    ([('ПОК', 'qalam', 100, 0, -62), ('САРЗАМИНАМ!', 'qalam', 164, 0, 62)], 960, 190, 'emerald', 'rise', False),
    ([('ЧАШМИ КАМ', 'tegh', 96, 0, -70), ('НАБИНАМ!', 'tegh', 170, 0, 65)], 960, 900, 'fire', 'slam', False),
    ([('МАН', 'tegh', 104, 0, -125), ('ТОҶИКАМ!', 'tegh', 198, 0, 20)], 960, 900, 'ruby', 'slam', False),
    ([('ТАХТУ ТОҶ', 'qalam', 110, 0, -75), ('ДОРАМ!', 'qalam', 184, 0, 60)], 960, 880, 'gold', 'write', False),
    ([('БОЗ ҲАМ ХОКСОРАМ!', 'qalam', 108, 0, 0)], 960, 120, 'emerald', 'drop', False),
    ([('КИНАЕ', 'qalam', 158, 0, -95), ('НАДОРАМ!', 'qalam', 134, 0, 90)], 430, 320, 'ice', 'fly', False),
    ([('МАН', 'tegh', 124, 0, -100), ('ТОҶИКАМ!', 'tegh', 196, 0, 70)], 620, 250, 'ruby', 'slam', False),
]
EXTRA = [(10.05, 11.3, ([('ТОҶИКИСТОН', 'tegh', 250, 0, 0)], 960, 230, 'gold', 'slam', True), 5),
         (49.9, 52.0, ([('ТОҶИКИСТОН', 'tegh', 96, 0, 0)], 620, 575, 'gold', 'rise', False), 21)]


@lru_cache(maxsize=None)
def word(text, font, size):
    w = Word(text, font, size)
    if w.w > 1500:
        w = Word(text, font, size * 1500 / w.w)
    return w


def pattern(c, style, bounds, t):
    l, top, r, b = bounds.fLeft, bounds.fTop, bounds.fRight, bounds.fBottom
    h = b - top
    if style == 'ikat':
        cols = ('#ff3d6e', '#ffc531', '#18b98a', '#3a7bff', '#ff7a1e', '#ffffff')
        rnd = random.Random(3)
        x = l
        while x < r:
            cc = rnd.choice(cols)
            off = rnd.uniform(-40, 40)
            pts = [(x, top - 10)]
            for k in range(9):
                pts.append((x + (12 if k % 2 else -4), top + off + k * h / 7))
            pts += [(x + 30, b + 20)] + [(px + 26, py) for px, py in pts[1:][::-1]]
            c.drawPath(P(pts, smooth=False), fill(cc, .9))
            x += 27
    elif style in ('ice',):
        for k in range(3):
            y = top + h * (.45 + .2 * k)
            c.drawPath(P([(x, y + math.sin(x * .045 + t * 7 + k) * h * .06) for x in range(int(l) - 40, int(r) + 60, 24)], False), stroke('#ffffff', 4, .55))
    elif style == 'fire':
        x = l
        k = 0
        while x < r:
            hh = h * (.3 + .28 * abs(math.sin(k * 2.3 + t * 9)))
            c.drawPath(P([(x, b + 8), (x + 8, b - hh * .5), (x + 26 + 8 * math.sin(t * 8 + k), b - hh), (x + 30, b - hh * .4), (x + 46, b + 8)]), fill('#fff0a0', .55))
            x += 34
            k += 1
    else:                                              # girih: sakkiz qirrali yulduz to'ri
        step = max(26, h * .3)
        y = top + step / 2
        while y < b:
            x = l + step / 2
            while x < r:
                q = step * .34
                for ang in (0, 45):
                    c.save(); c.translate(x, y); c.rotate(ang)
                    c.drawRect(skia.Rect(-q * .7, -q * .7, q * .7, q * .7), stroke('#ffffff', 1.6, .3))
                    c.restore()
                x += step
            y += step


def draw_word(c, w, style, anim, age, out, t, seed):
    """w: Word; (0,0) - qator markazi. age: paydo bo'lganidan beri; out: 0..1 chiqish"""
    grad, deep, ink_, inlay = STY[style]
    n = len(w.glyphs)
    h = 100 * w.k
    c.save(); c.translate(-w.w / 2, -h / 2)
    whole = skia.Path(); whole.setFillType(skia.PathFillType.kWinding)
    lines, tips = [], []
    alpha = 1.0 - out
    for i in range(n):
        q = age - i * (.04 if anim != 'write' else .045)
        if q < 0:
            continue
        gx, _, gw, _ = w.glyphs[i]
        cx, cy = (gx + gw / 2) * w.k, h / 2
        frac = 1.0
        m = skia.Matrix()
        if anim == 'write':
            frac = clamp(q / .2)
        p, tip = w.path(i, frac)
        e = 1 - (1 - clamp(q / .22)) ** 3
        over = 1 + .16 * math.sin(clamp(q / .34) * math.pi) * (1 - clamp(q / .34))
        if anim == 'slam':
            sc = 1 + 3.2 * (1 - e) ** 2
            m.postScale(sc * over, sc * over, cx, cy)
        elif anim == 'rise':
            m.postRotate((1 - e) * 40 * (1 if i % 2 else -1), cx, h)
            m.postTranslate(0, (1 - e) * h * 1.3 * (1))
            m.postScale(over, over, cx, cy)
        elif anim == 'drop':
            m.postTranslate(0, -(1 - e) * 500)
            m.postScale(1 + (1 - e) * -.4 + (over - 1), over, cx, h)
        elif anim == 'fly':
            m.postTranslate((1 - e) ** 2 * 1400, 0)
            m.postSkew(-(1 - e) * .8, 0, cx, h)
        if out:
            m.postTranslate((i - n / 2) * out * out * 160, -out * out * 220 * (1 + (i % 3) * .5))
            m.postScale(1 + out, 1 + out, cx, cy)
        bob = math.sin(t * 5 + i * .7) * 2.5 + beat(t) * -7 * (1 if i % 2 else .4)
        m.postTranslate(0, bob if anim != 'write' else bob * .5)
        pp = skia.Path(p); pp.transform(m)
        whole.addPath(pp)
        cl = w.centerline(i); cl.transform(m)
        if frac >= 1:
            lines.append(cl)
        elif tip:
            tips.append(m.mapXY(tip[0], tip[1]))
    if whole.isEmpty():
        c.restore(); return
    b = whole.computeTightBounds()
    # soya
    sh = fill('#05010c', .55 * alpha)
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))
    c.save(); c.translate(14, 24); c.drawPath(whole, sh); c.restore()
    # hajm (chuqur yon tomon)
    depth_ = max(6, int(h * .09))
    for d in range(depth_, 0, -2):
        c.save(); c.translate(d * .55, d)
        c.drawPath(whole, stroke(ink_ if d > depth_ - 3 else deep, 9, alpha))
        c.drawPath(whole, fill(deep, alpha)); c.restore()
    c.drawPath(whole, stroke(ink_, max(9, h * .085), alpha))
    pa = skia.Paint(AntiAlias=True, Alphaf=alpha)
    pa.setShader(skia.GradientShader.MakeLinear([(0, b.fTop), (0, b.fBottom)], [C(x) for x in grad]))
    c.drawPath(whole, pa)
    c.save(); c.clipPath(whole, doAntiAlias=True)
    pattern(c, style, b, t)
    gx = b.fLeft - 300 + ((t * .9 + seed * .37) % 1.6) * (b.width() + 600)
    c.drawPath(P([(gx, b.fTop - 20), (gx + 70, b.fTop - 20), (gx - 30, b.fBottom + 20), (gx - 100, b.fBottom + 20)], smooth=False), fill('#ffffff', .6 * alpha))
    c.restore()
    for cl in lines:                                   # o'yma chiziq
        c.drawPath(cl, stroke(inlay, max(2, h * .022), .85 * alpha))
    c.drawPath(whole, stroke('#fff4cc', 1.6, .7 * alpha))
    for tip in tips:
        glow(c, tip.fX, tip.fY, 42, '#fff0b0', .8); c.drawCircle(tip.fX, tip.fY, 5, fill('#ffffff'))
    c.restore()


def swash(c, x, y, half, style, age, out):
    """yozuv ostidagi qamish qalam dumi va romblar"""
    k = clamp((age - .18) / .4)
    if k <= 0 or out >= 1:
        return
    grad, deep, ink_, _ = STY[style]
    for sgn in (-1, 1):
        pts = []
        for j in range(int(26 * k) + 1):
            u = j / 26
            px = x + sgn * (20 + half * u)
            py = y + math.sin(u * math.pi * 1.15) * 30 - u * u * 46
            pts.append((px, py, 15 * math.sin(math.pi * min(.93, u * .9 + .07))))
        if len(pts) < 3:
            continue
        outline = [(a, b - s) for a, b, s in pts] + [(a, b + s * .25) for a, b, s in pts[::-1]]
        path = P(outline, smooth=False)
        c.drawPath(path, stroke(ink_, 8, 1 - out)); c.drawPath(path, fill(grad[1], 1 - out))
    s = 20 * k
    d = P([(x, y - s + 22), (x + s * .8, y + 22), (x, y + s + 22), (x - s * .8, y + 22)], smooth=False)
    c.drawPath(d, stroke(ink_, 8, 1 - out)); c.drawPath(d, fill(grad[0], 1 - out))


def title_block(c, spec, t0, t1, t, seed):
    parts, x, y, style, anim, _ = spec
    age, left = t - t0, t1 - t
    out = clamp(1 - left / .16)
    ws = [word(text, font, size) for text, font, size, _, _ in parts]
    hs = [100 * w.k for w in ws]
    gap = max(hs) * .24
    total = sum(hs) + gap * (len(hs) - 1)
    widest = max(w.w for w in ws)
    x = clamp(x, widest * .56 + 40, W - widest * .56 - 40) if widest < 1660 else 960
    y = clamp(y, total / 2 + max(hs) * .3 + 45, H - total / 2 - 75)          # ӯ va ё belgilari, dumlar sig'sin
    c.save(); c.translate(x, y)
    z = 1 + .04 * clamp(age / max(.5, t1 - t0)) + .02 * beat(t)
    c.scale(z, z)
    top = -total / 2
    for k, w in enumerate(ws):
        c.save(); c.translate(0, top + hs[k] / 2)
        draw_word(c, w, style, anim, age - k * .18, out, t, seed + k)
        c.restore()
        top += hs[k] + gap
    low = total / 2
    if anim in ('write', 'rise', 'drop') and y < 800:
        swash(c, 0, low + 26, widest * .42, style, age, out)
    c.restore()


def active_titles(i, t):
    out = []
    for n, spec in enumerate(T):
        s, e = film.LINES[n][:2]
        s, e = s - .06, e + .12
        if s <= t < e and film_shot(s + .25) == i:
            out.append((spec, s, e, n))
    for k, (s, e, spec, num) in enumerate(EXTRA):
        if s <= t < e and S[i][1] == num:
            out.append((spec, s, e, 40 + k))
    return out


def film_shot(t):
    i = 0
    while i + 1 < len(S) and t >= S[i + 1][0]:
        i += 1
    return i


# ============ KADR ====================================================
def canvas(arr):
    return skia.Surface(arr)


def compose(i, t):
    """i-kadrning t vaqtdagi ko'rinishi: RGBA uint8"""
    a, num, _, fx, side, _ = S[i]
    base = np.zeros((H, W, 4), np.uint8)
    base[..., 3] = 255
    if num == 0:
        sur = canvas(base); M.intro(sur.getCanvas(), t); sur.flushAndSubmit()
        return base, None
    bg, fg, dbg, dfg = layers(num)
    k, t0, t1, x, y, z, s = frame_at(i, t)
    sway = (s - .5) * 2 * side * (1 if k % 2 == 0 else -1)          # -1..1
    rot = sway * .012
    zb = z * 1.015
    x = clamp(x, 960 / zb, W - 960 / zb); y = clamp(y, 540 / zb, H - 540 / zb)
    u, v = warp_maps(x, y, zb, rot * .5, sway * 16, 0, dbg, .25, sway * 46, -(s - .5) * 14)
    box = WAVE.get(num)
    if box and box[0] in ('bg', 'both'):
        u, v = wave(u, v, box, t)
    base[..., :3] = cv2.remap(bg, u, v, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    act = active_titles(i, t)
    sur = canvas(base); c = sur.getCanvas()
    for spec, s0, e0, n in act:
        if spec[5]:
            title_block(c, spec, s0, e0, t, n)
    M.effects(c, t, t - a, [f for f in fx if f in ('clouds', 'rays', 'fireworks', 'lightning', 'beam')])
    sur.flushAndSubmit()
    # old qatlam: fondan tezroq suriladi va kattalashadi
    zf = z * (1.035 + .07 * s)
    u, v = warp_maps(x, y, zf, rot, -sway * 42, (.5 - s) * 26, dfg, .6, sway * 34, 0)
    if box and box[0] in ('fg', 'both'):
        u, v = wave(u, v, box, t)
    f = cv2.remap(fg, u, v, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    f = np.clip(f, 0, 255)
    al = f[..., 3:] / 255
    # qahramon soyasi fonga (qatlamlar ajralib turadi)
    shadow = cv2.resize(cv2.GaussianBlur(cv2.resize(al, (480, 270)), (0, 0), 6), (W, H))
    shadow = np.roll(shadow, (14, int(-sway * 18)), (0, 1))[..., None]
    rgb = base[..., :3].astype(np.float32) * (1 - .28 * shadow)
    # orqa nur (rim): qahramon atrofida yorug' hoshiya
    halo = cv2.resize(cv2.GaussianBlur(cv2.resize(al, (480, 270)), (0, 0), 3), (W, H))[..., None]
    rgb += np.clip(halo - al, 0, 1) * np.array([120, 92, 55], np.float32) * (.45 + .55 * beat(t))
    rgb = f[..., :3] + rgb * (1 - al)
    base[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    sur = canvas(base); c = sur.getCanvas()
    M.effects(c, t, t - a, [f for f in fx if f not in ('clouds', 'rays', 'fireworks', 'lightning', 'beam', 'speed')])
    if 'speed' in fx:
        speed(c, 960, 540, 60, 720, '#ffffff', .3 + .3 * beat(t), int(t * 30))
    # oldingi xira zarralar: kameraga eng yaqin qatlam
    rnd = random.Random(num)
    for j in range(7):
        px = (rnd.uniform(0, 2300) - sway * 260 + t * rnd.uniform(-60, 60)) % 2300 - 190
        py = (rnd.uniform(0, 1200) - t * rnd.uniform(10, 50)) % 1200 - 60
        glow(c, px, py, rnd.uniform(14, 44), '#ffe6b0', .22, False)
    sur.flushAndSubmit()
    words = None
    if any(not sp[5] for sp, *_ in act):
        words = np.zeros((H, W, 4), np.uint8)
        sur = canvas(words); c = sur.getCanvas()
        for spec, s0, e0, n in act:
            if not spec[5]:
                title_block(c, spec, s0, e0, t, n)
        sur.flushAndSubmit()
    return base, words


def over(img, words, dx=0, dy=0):
    """premultiplied yozuv qatlamini (BGRA) RGB ustiga qo'yish"""
    if words is None:
        return img
    w = words.astype(np.float32)
    if words_bgra:
        w = w[..., [2, 1, 0, 3]]
    al = w[..., 3:] / 255
    return w[..., :3] + img * (1 - al)


_probe = np.zeros((2, 2, 4), np.uint8)
skia.Surface(_probe).getCanvas().clear(0xFFFF0000)
words_bgra = _probe[0, 0, 2] == 255


def render_rgb(i, t):
    base, words = compose(i, t)
    img = base[..., :3].astype(np.float32)
    if words_bgra:          # skia massivga BGRA tartibida chizadi: rasm qatlami RGB, chizilganlari almashadi
        pass
    return img, words


# ---------- harakat xiraligi ----------
def radial_blur(x, s, n=9, cx=960, cy=540):
    o = np.zeros_like(x)
    for k in np.linspace(0, 1, n):
        m = cv2.getRotationMatrix2D((cx, cy), 0, 1 + s * k)
        o += cv2.warpAffine(x, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    return o / n


def zoomed(x, z, dx=0, dy=0, rot=0):
    m = cv2.getRotationMatrix2D((960, 540), rot, z)
    m[0, 2] += dx; m[1, 2] += dy
    return cv2.warpAffine(x, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)


def mask_from(draw):
    a = np.zeros((H, W, 4), np.uint8)
    sur = skia.Surface(a); draw(sur.getCanvas()); sur.flushAndSubmit()
    return a[..., 3].astype(np.float32)[..., None] / 255


def layer_from(draw):
    a = np.zeros((H, W, 4), np.uint8)
    sur = skia.Surface(a); draw(sur.getCanvas()); sur.flushAndSubmit()
    return a


LEN = {'zoom': (.14, .18), 'whipx': (.13, .17), 'whipy': (.13, .17), 'burst': (.2, .25), 'shatter': (0, .4), 'fly': (0, .34),
       'ink': (0, .36), 'flag': (.24, .3), 'word': (0, .5), 'eye': (.55, .2), 'rise': (0, .32), 'fade': (0, .3)}


def full(i, t):
    img, words = render_rgb(i, t)
    return over(img, words)


def transition(t):
    """(rasm) - o'tish oralig'ida ikki kadrni birlashtiradi"""
    for i in range(1, len(S)):
        cut, num, tr = S[i][0], S[i][1], S[i][2]
        d1, d2 = LEN[tr]
        if not (cut - d1 <= t < cut + d2):
            continue
        k = (t - cut + d1) / (d1 + d2)
        before = t < cut
        if tr in ('zoom', 'whipx', 'whipy', 'burst'):
            x = full(i - 1, t) if before else full(i, t)
            u = (t - cut + d1) / d1 if before else 1 - (t - cut) / d2
            u = clamp(u) ** 2
            if tr == 'zoom':
                x = radial_blur(zoomed(x, 1 + u * (1.1 if before else .5)), .28 * u)
            elif tr == 'burst':
                x = radial_blur(zoomed(x, 1 + u * .7, rot=u * (7 if before else -7)), .2 * u) + u * u * np.array([255, 236, 180], np.float32)
            else:
                ax = tr == 'whipx'
                off = -u * (1300 if ax else 760) * (1 if before else -1)
                x = zoomed(x, 1 + .06 * u, off if ax else 0, 0 if ax else off)
                x = cv2.blur(x, (1 + int(u * 330), 1) if ax else (1, 1 + int(u * 260)))
            return x
        if tr == 'eye':
            old = full(i - 1, min(t, cut - 1 / FPS))
            new = full(i, max(t, cut))
            _, _, _, fx_, fy_, fz, _ = frame_at(i - 1, cut - 1 / FPS)
            ex, ey = 960 + (668 - fx_) * fz * 1.02, 540 + (552 - fy_) * fz * 1.02        # chap ko'z qorachig'i
            e = k ** 2.2
            z = 1 + 13 * e
            tx, ty = (960 - ex) * clamp(k * 1.5), (540 - ey) * clamp(k * 1.5)
            m = np.float32([[z, 0, ex - z * ex + tx], [0, z, ey - z * ey + ty]])
            x = cv2.warpAffine(old, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
            r = 14 + 1500 * clamp((k - .12) / .88) ** 2.4
            mk = mask_from(lambda c: c.drawCircle(ex + tx, ey + ty, r, fill('#ffffff')))
            if k > .1:
                mk = cv2.GaussianBlur(mk, (0, 0), 6 + 20 * k)[..., None]
                x = x * (1 - mk) + zoomed(new, .55 + .45 * clamp(k) ** .5) * mk
            return radial_blur(x, .05 * math.sin(math.pi * k), 7)
        new = full(i, t)
        old = full(i - 1, cut - 1 / FPS + (t - cut) * .4) if tr != 'flag' or before else None
        e = 1 - (1 - k) ** 3
        if tr == 'fade':
            return old * (1 - k) + new * k
        if tr == 'rise':
            dy = int(H * (1 - e))
            x = cv2.GaussianBlur(old, (0, 0), 1 + 14 * k) * (1 - .4 * k)
            top = cv2.blur(new, (1, 1 + int((1 - e) * 120)))
            x[dy:] = top[:H - dy]
            if 0 < dy < H:
                x[max(0, dy - 8):dy + 4] = [255, 214, 106]
            return x
        if tr == 'fly':                       # oldingi kadr qahramoni kameraga uchib o'tadi
            x = zoomed(new, 1 + .35 * (1 - e))
            x = radial_blur(x, .1 * (1 - k)) if k < .7 else x
            pn = S[i - 1][1]
            _, fg, _, _ = layers(pn)
            z = 1.15 + 3.6 * k ** 1.6
            m = cv2.getRotationMatrix2D((960, 600), -9 * k, z)
            f = cv2.warpAffine(fg, m, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
            f = cv2.blur(f, (1 + int(90 * k), 1 + int(50 * k)))
            fade = 1 - clamp((k - .55) / .45)
            al = f[..., 3:] / 255 * fade
            bgf = old * (1 - clamp(k * 2.6))
            x = x * (1 - (1 - clamp(k * 2.6))) + bgf
            return f[..., :3] * fade + x * (1 - al)
        if tr == 'shatter':
            x = zoomed(new, 1 + .14 * (1 - e))
            rnd = random.Random(i)
            px, py = 960 + rnd.uniform(-200, 200), 560 + rnd.uniform(-100, 100)
            angs = sorted(rnd.uniform(0, 6.283) for _ in range(13))
            rad = [rnd.uniform(220, 460) for _ in range(13)]
            polys = []
            for j in range(13):
                a0, a1 = angs[j], angs[(j + 1) % 13] + (6.283 if j == 12 else 0)
                q0 = (px + math.cos(a0) * rad[j], py + math.sin(a0) * rad[j])
                q1 = (px + math.cos(a1) * rad[(j + 1) % 13], py + math.sin(a1) * rad[(j + 1) % 13])
                polys.append([(px, py), q0, q1])
                polys.append([q0, (px + math.cos(a0) * 2600, py + math.sin(a0) * 2600), (px + math.cos(a1) * 2600, py + math.sin(a1) * 2600), q1])
            oldu = np.clip(old, 0, 255).astype(np.uint8)
            oimg = skia.Image.fromarray(np.dstack([oldu, np.full((H, W), 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType)

            def shards(c):
                for j, pl in enumerate(polys):
                    r2 = random.Random(i * 100 + j)
                    cx = clamp(sum(q[0] for q in pl) / len(pl), 0, W); cy = clamp(sum(q[1] for q in pl) / len(pl), 0, H)
                    sp = r2.uniform(.6, 1.7)
                    c.save()
                    c.translate((cx - px) * k * k * 2.6 * sp, (cy - py) * k * k * 2.6 * sp + 700 * k * k)
                    c.translate(cx, cy); c.rotate(r2.uniform(-110, 110) * k); s_ = 1 + r2.uniform(-.3, .8) * k; c.scale(s_, s_); c.translate(-cx, -cy)
                    path = P(pl, smooth=False)
                    c.save(); c.clipPath(path, doAntiAlias=True); c.drawImage(oimg, 0, 0); c.restore()
                    c.drawPath(path, stroke('#ffffff', 5, clamp(1.2 - k)))
                    c.restore()
            a = np.zeros((H, W, 4), np.uint8)
            sur = skia.Surface(a); shards(sur.getCanvas()); sur.flushAndSubmit()
            if words_bgra:                   # rasm RGB tartibida berilgan, o'zgarishsiz qaytadi
                a = a[..., [2, 1, 0, 3]]
            al = a[..., 3:].astype(np.float32) / 255 * (1 - clamp((k - .7) / .3))
            flash = max(0, 1 - k * 5) * 190
            return a[..., :3] * al + x * (1 - al) + flash
        if tr == 'ink':                        # qamish qalam bilan uch zarb
            def brush(c):
                for j in range(3):
                    u = clamp((k - j * .14) / .62)
                    if u <= 0:
                        continue
                    y0 = 170 + j * 370
                    d = 1 if j != 1 else -1
                    pts = [((-200 + s_ * 2320 * u / 30) if d > 0 else (2120 - s_ * 2320 * u / 30), y0 + math.sin(s_ / 30 * 3 + j) * 60 - s_ * 3) for s_ in range(31)]
                    half = 265
                    out = [(px, py - half * (.86 + .14 * math.sin(n_ * .45 + j))) for n_, (px, py) in enumerate(pts)] + [(px + d * 110, py + half * (.86 + .14 * math.cos(n_ * .6 + j))) for n_, (px, py) in enumerate(pts)][::-1]
                    c.drawPath(P(out, smooth=False), fill('#ffffff'))
            mk = mask_from(brush)
            if k > .75:
                mk = np.maximum(mk, (k - .75) / .25)
            edge = np.clip(cv2.dilate(mk, np.ones((21, 21)))[..., None] - mk, 0, 1)
            x = old * (1 - mk) + zoomed(new, 1 + .1 * (1 - e)) * mk
            return x * (1 - edge) + edge * np.array([255, 200, 70], np.float32)
        if tr == 'word':                       # yangi kadr ulkan «МАН» harflari ichidan ochiladi
            w = word('МАН' if i == 9 else 'ТОҶИК', 'tegh', 420)
            sc = 1.0 + 16 * k ** 2.6

            def letters_(c):
                c.translate(960, 540); c.scale(sc, sc)
                tx = -w.w / 2
                if i == 9:
                    c.translate(tx, -210)
                else:
                    c.translate(tx, -100 * w.k / 2)
                for j in range(len(w.glyphs)):
                    c.drawPath(w.path(j)[0], fill('#ffffff'))
            mk = mask_from(letters_)
            if k > .62:
                mk = np.maximum(mk, clamp((k - .62) / .38))
            ring = np.clip(cv2.dilate(mk, np.ones((25, 25)))[..., None] - mk, 0, 1)
            x = old * (.35 + .65 * (1 - clamp(k * 3))) * (1 - mk) + new * mk
            return x * (1 - ring) + ring * np.array([255, 214, 106], np.float32)
        if tr == 'flag':                       # bayroq ekranni supurib o'tadi
            lead = -2500 + 4900 * k
            src = full(i - 1, cut - 1 / FPS) if before else new

            def fl(c):
                c.save(); c.translate(lead, -160); c.skew(-.12, 0)
                flag(c, 0, 0, 2400, 1400, t * 2.2, 46, True)
                c.restore()
            a = layer_from(fl)
            if words_bgra:
                a = a[..., [2, 1, 0, 3]]
            a = cv2.blur(a, (41, 1)).astype(np.float32)
            al = a[..., 3:] / 255
            return a[..., :3] + src * (1 - al)
    return None


# ---------- yakuniy ishlov ----------
def cuts():
    out = []
    for i in range(1, len(S)):
        out.append((S[i][0], 1.0))
        out += [(f[0], .7) for f in framings(i)[1:]]
    out += [(film.LINES[n][0], .5) for n in (2, 3, 7, 11, 15, 19)]
    return sorted(out)


CUTS = cuts()


def post(x, t):
    A, n, idx = 0.0, 99.0, 0
    for j, (c_, a_) in enumerate(CUTS):
        d = (t - c_) * FPS
        if -.01 <= d < 9:
            A, n, idx = a_, max(0.0, d), j
    e = math.exp(-n / 1.7) * A
    if A:
        d = math.exp(-n / 2.3) * A
        sg = 1 if idx % 2 else -1
        ph = n * 2.35 + idx
        x = zoomed(x, 1 + .11 * e + .03 * d, sg * 30 * d * math.cos(ph), 40 * d * math.sin(ph + .9), sg * 1.6 * d * math.cos(ph * 1.1))
        if n < 2.5 and A > .6:
            x = radial_blur(x, .075 * A * .45 ** n, 7)
        q = 14 * A * .5 ** n
        if q > 1:
            x = np.dstack([zoomed(x[..., 0], 1 + q / 960), x[..., 1], zoomed(x[..., 2], 1 - q / 1400)])
    pl = beat(t)
    if pl > .1:
        x = zoomed(x, 1 + .012 * pl)
    x = np.clip(x / 255, 0, 1).astype(np.float32)
    l = (x @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    x = x + .22 * (x * x * (3 - 2 * x) - x)
    x = l + (x - l) * 1.07
    x = x + (1 - l) ** 2 * np.array([-.008, .000, .022], np.float32) + l ** 2 * np.array([.018, .004, -.016], np.float32)
    s1 = cv2.GaussianBlur(x, (0, 0), 1.1)
    x = x + (x - s1) * .45
    q = cv2.resize(np.clip(x, 0, 1), (480, 270), interpolation=cv2.INTER_AREA)
    b = q * np.clip((q.max(2, keepdims=True) - .78) / .22, 0, 1) ** 1.5
    b = cv2.resize(cv2.GaussianBlur(b, (0, 0), 11), (W, H))
    x = 1 - (1 - np.clip(x, 0, 1.3)) * (1 - b * (.28 + .12 * pl))
    if e > .03:
        x = np.clip(x, 0, 1.3) * (1 + .5 * e) + np.array([.11, .09, .06], np.float32) * e
    x = x * VIG
    if t > 51.4:
        x = x * max(0, 1 - (t - 51.4) / .6)
    if t < .3:
        x = x * (t / .3)
    return (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)


VIG = (1 - .2 * np.clip(((xx / W * 2 - 1) ** 2 * .6 + (yy / H * 2 - 1) ** 2 * .8), 0, 1.4) ** 1.6)[..., None].astype(np.float32)


def render(t):
    x = transition(t)
    if x is None:
        x = full(film_shot(t), t)
    return post(x, t)


def one(a):
    n, d = a
    cv2.imwrite(f'{d}/f{n:05d}.jpg', render(n / FPS)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 94, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])


if __name__ == '__main__':
    if sys.argv[1] == 'still':
        ts = [float(v) for v in sys.argv[3:]]
        cols = 4
        sheet = Image.new('RGB', (480 * cols, 270 * ((len(ts) + cols - 1) // cols)))
        for n, t in enumerate(ts):
            sheet.paste(Image.fromarray(render(t)).resize((480, 270), Image.LANCZOS), (n % cols * 480, n // cols * 270))
        sheet.save(sys.argv[2], quality=90)
    else:
        out, src = sys.argv[2], sys.argv[3]
        with tempfile.TemporaryDirectory() as d:
            with Pool(4) as p:
                p.map(one, [(n, d) for n in range(int(END * FPS))], chunksize=3)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{d}/f%05d.jpg', '-i', src, '-map', '0:v', '-map', '1:a:0',
                            '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-maxrate', '12M', '-bufsize', '24M', '-pix_fmt', 'yuv420p',
                            '-c:a', 'copy', '-shortest', '-movflags', '+faststart', out], check=True)
