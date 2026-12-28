"""Joylar va buyumlar. Devor (chirmoq) o'z koordinatasida chiziladi: hamma sahnada bir xil."""
import math, numpy as np, skia
from engine.toon import *
from rig import shade, line, pt, INKC, LW

def rect(x, y, w, h, r=0):
    p = skia.Path()
    if r: p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    else: p.addRect(skia.Rect.MakeXYWH(x, y, w, h))
    return p

def box(cv, x, y, w, h, c, r=4, lw=4):
    p = rect(x, y, w, h, r); shade(cv, p, c, lw=lw); return p

def bg(cv, c1, c2, x=-400, y=-300, w=2720, h=1700):
    p = skia.Paint(); p.setShader(lin((0, y), (0, y + h), [c1, c2])); cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), p)

def bricks(cv, x, y, w, h, base='#a6584a', seed=3, bw=92, bh=40):
    cv.save(); cv.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fillp(mix(base, '#3a2a2a', .45)))
    r = np.random.default_rng(seed)
    j = 0
    yy = y
    while yy < y + h:
        xx = x - (j % 2) * bw / 2
        while xx < x + w:
            c = mix(base, ['#c98a6a', '#7d3f3a', '#b4664c'][r.integers(3)], r.uniform(0, .6))
            cv.drawPath(rect(xx + 3, yy + 3, bw - 6, bh - 6, 6), fillp(c))
            cv.drawPath(rect(xx + 3, yy + bh - 11, bw - 6, 8, 4), fillp('#35202a', .16))
            xx += bw
        yy += bh; j += 1
    cv.restore()

def leafpath(s):
    pts = [(0, -1.0), (.26, -.62), (.82, -.66), (.66, -.18), (1.02, .08), (.48, .30), (.38, .74), (0, .52), (-.38, .74), (-.48, .30), (-1.02, .08), (-.66, -.18), (-.82, -.66), (-.26, -.62)]
    return blob([(x * s, y * s) for x, y in pts], .45)

def leaf(cv, x, y, s, ang=0, c='#c9862f', sq=1.0, painted=False):
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(sq, 1)
    p = leafpath(s)
    cv.drawPath(p, fillp(c))
    cv.save(); cv.clipPath(p, True)
    cv.drawRect(skia.Rect.MakeXYWH(0, -s * 1.2, s * 1.2, s * 2.4), fillp(mix(c, '#3a2210', .3), .5))
    cv.restore()
    cv.drawPath(p, strokep(max(2, s * .10), INKC))
    line(cv, [(0, s * 1.05), (0, s * .1), (0, -s * .7)], max(1.6, s * .08), mix(c, '#2a1808', .55))
    for k in (-1, 1):
        line(cv, [(0, s * .3), (k * s * .55, 0)], max(1.2, s * .05), mix(c, '#2a1808', .5))
        line(cv, [(0, -s * .15), (k * s * .42, -s * .45)], max(1.2, s * .05), mix(c, '#2a1808', .5))
    cv.restore()

# ------------------------------------------------ CHIRMOQ (devor koordinatasi: 0..600 x 0..700)
LAST = (318, 292)           # oxirgi yaproq joyi
VINE = [(70, 700), (96, 590), (150, 508), (148, 430), (214, 366), (262, 300), (306, 262), (388, 214), (432, 140), (520, 96)]
BRANCH = [[(148, 430), (250, 440), (330, 412), (420, 420)], [(214, 366), (170, 290), (96, 252)], [(388, 214), (476, 250), (540, 240)], [(96, 590), (200, 560), (268, 588)]]

def _leaves():
    r = np.random.default_rng(11); out = []
    for path in [VINE] + BRANCH:
        for i in range(len(path) - 1):
            for k in range(3):
                u = (k + r.uniform(.1, .9)) / 3
                x = path[i][0] * (1 - u) + path[i + 1][0] * u + r.uniform(-30, 30)
                y = path[i][1] * (1 - u) + path[i + 1][1] * u + r.uniform(-14, 34)
                if math.hypot(x - LAST[0], y - LAST[1]) < 70: continue
                out.append((x, y, r.uniform(17, 27), r.uniform(-50, 50), ['#c9862f', '#b5522f', '#d9a93c', '#8f6a2a'][r.integers(4)], r.uniform(0, 6.28)))
    r.shuffle(out)
    return out
LEAVES = _leaves()

def wall(cv, t, gone=0.0, wind=.2, last=True, painted=False, snow=False, fallers=()):
    """gone: nechta yaproq uzilgani (kasr ham mumkin: uzilayotgan paytda uchadi); last: haqiqiy oxirgi yaproq (True yoki uzilish vaqtidan o'tgan soniya)"""
    bricks(cv, -200, -100, 1000, 900, '#a4584a')
    for p in [VINE] + BRANCH:
        cv.drawPath(curve(p, False), strokep(13, '#3b2418'))
        cv.drawPath(curve(p, False), strokep(7, '#7a5234'))
    n = len(LEAVES)
    for i, (x, y, s, a, c, ph) in enumerate(LEAVES):
        f = gone - i         # >0: uzilgan
        sway = math.sin(t * (2 + wind * 5) + ph) * (5 + 26 * wind)
        if f <= 0:
            leaf(cv, x + sway * .12, y, s, a + sway, c)
        elif f < 1:
            fx = x + f * f * 280 * wind + math.sin(f * 9 + ph) * 22 * (1 - f * .3)
            fy = y + f * f * 620
            leaf(cv, fx, fy, s, a + f * 420, c, sq=abs(math.cos(f * 7 + ph)) * .7 + .3)
    for fx0, fy0, f in fallers:   # katta, aniq ko'rinadigan yaproq: f = uzilganiga necha soniya
        sw = math.sin(t * 2.6 + fx0) * 6
        if f <= 0:
            line(cv, [(fx0 - 6, fy0 - 40), (fx0, fy0 - 26)], 5, '#4a3018')
            leaf(cv, fx0 + sw * .2, fy0, 36, sw, '#e0a52e')
        elif f < 2.6:
            u = f / 2.6
            leaf(cv, fx0 + math.sin(u * 8.5) * 56 * min(1, u * 3), fy0 + u ** 1.5 * 460, 36, math.sin(u * 9) * 70 + u * 160, '#e0a52e', sq=.55 + .45 * abs(math.cos(u * 6)))
    lx, ly = LAST
    sway = math.sin(t * (2.3 + wind * 6)) * (4 + 24 * wind)
    if painted:
        cv.drawPath(curve([(306, 262), (316, 270), (318, 284)], False), strokep(5, '#4a3018'))
        leaf(cv, lx, ly + 30, 30, 8, '#c8a22e')
        cv.drawOval(skia.Rect.MakeXYWH(lx + 1, ly + 18, 14, 9), fillp('#6f9a3c', .9))
    elif last is True:
        cv.drawPath(curve([(306, 262), (316, 270), (318 + sway * .1, 284)], False), strokep(5, '#4a3018'))
        leaf(cv, lx + sway * .25, ly + 30, 30, 8 + sway, '#c8a22e')
        cv.drawOval(skia.Rect.MakeXYWH(lx + 1 + sway * .25, ly + 18, 14, 9), fillp('#6f9a3c', .9))
    elif last is not False:
        f = last
        if f < 2.2:
            u = f / 2.2
            leaf(cv, lx + u * 260 + math.sin(u * 11) * 40, ly + 30 + u * u * 520, 30, 8 + u * 600, '#c8a22e', sq=abs(math.cos(u * 9)) * .7 + .3)
    if snow:
        for p in [VINE] + BRANCH: cv.drawPath(curve([(x, y - 7) for x, y in p], False), strokep(6, '#f2f6fc'))
        cv.drawRect(skia.Rect.MakeXYWH(-200, 640, 1000, 200), fillp('#e8eef7'))

# ------------------------------------------------ buyumlar
def rain(cv, t, a=.55, n=340, ang=.22, seed=2):
    r = np.random.default_rng(seed)
    x = r.uniform(-300, 2200, n); y = r.uniform(0, 1300, n); v = r.uniform(1300, 1900, n); L = r.uniform(30, 62, n)
    p = strokep(2.4, '#cfe0f4', a)
    for i in range(n):
        yy = (y[i] + v[i] * t) % 1300 - 150
        xx = x[i] + yy * ang
        cv.drawLine(xx, yy, xx + L[i] * ang, yy + L[i], p)

def snowfall(cv, t, n=260):
    r = np.random.default_rng(9)
    x = r.uniform(-100, 2020, n); y = r.uniform(0, 1150, n); v = r.uniform(40, 110, n); s = r.uniform(2, 6, n)
    for i in range(n):
        yy = (y[i] + v[i] * t) % 1150 - 40
        cv.drawCircle(x[i] + math.sin(t + i) * 14, yy, s[i], fillp('#ffffff', .85))

def glow(cv, x, y, r, c='#ffb85a', a=.5):
    p = skia.Paint(AntiAlias=True)
    p.setShader(rad((x, y), r, [(c, a), (c, 0.)]))
    p.setBlendMode(skia.BlendMode.kScreen)
    cv.drawCircle(x, y, r, p)

def candle(cv, x, y, t, flame=1.0, lit_=True):
    box(cv, x - 26, y - 8, 52, 12, '#8d7a4a', 5, 3)
    box(cv, x - 11, y - 62, 22, 56, '#efe6cf', 5, 3)
    if lit_ and flame > .02:
        f = flame * (1 + .08 * math.sin(t * 17) + .05 * math.sin(t * 29))
        sw = math.sin(t * 7) * 3
        shade(cv, blob([(x - 11 * f, y - 72), (x + sw, y - 72 - 36 * f), (x + 11 * f, y - 72), (x, y - 62)]), '#ffb23c', lw=2.5)
        cv.drawPath(blob([(x - 5 * f, y - 69), (x + sw * .5, y - 69 - 17 * f), (x + 5 * f, y - 69), (x, y - 65)]), fillp('#fff2b0'))

def lantern(cv, x, y, t, on=1.0, ang=0):
    cv.save(); cv.translate(x, y); cv.rotate(ang)
    line(cv, [(-16, 8), (0, -10), (16, 8)], 4)
    box(cv, -22, 6, 44, 10, '#4a4450', 3, 3)
    p = rect(-18, 16, 36, 44, 8)
    cv.drawPath(p, fillp(mix('#4a5560', '#ffd070', on))); cv.drawPath(p, strokep(3.5, INKC))
    for u in (-6, 6): line(cv, [(u, 17), (u, 58)], 2.5)
    box(cv, -22, 58, 44, 10, '#4a4450', 3, 3)
    cv.restore()

def ladder(cv, x0, y0, x1, y1, w=86, rungs=9):
    d = pt(x1 - x0, y1 - y0); n = pt(-d[1], d[0]) / np.hypot(*d) * w / 2
    A = pt(x0, y0)
    for i in range(1, rungs + 1):
        c = A + d * (i / (rungs + .5))
        line(cv, [c - n, c + n], 13, INKC); line(cv, [c - n, c + n], 8, '#b98a52')
    for k in (-1, 1):
        line(cv, [A + n * k, pt(x1, y1) + n * k], 19, INKC); line(cv, [A + n * k, pt(x1, y1) + n * k], 12, '#a5763f')

def brush(cv, x, y, ang, tip='#d9a93c', s=1.):
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(s, s)
    line(cv, [(-52, 0), (30, 0)], 12, INKC); line(cv, [(-52, 0), (30, 0)], 7, '#b5562f')
    box(cv, 26, -7, 18, 14, '#b9bfc6', 3, 2.5)
    shade(cv, blob([(42, -8), (60, -5), (70, 0), (60, 5), (42, 8)]), tip, lw=2.5)
    cv.restore()

def palette(cv, x, y, s=1.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    shade(cv, blob([(-52, -6), (-20, -30), (34, -26), (54, 2), (24, 22), (6, 8), (-12, 24), (-42, 18)]), '#b98a52', lw=3)
    for (u, v), c in zip([(-30, -6), (-6, -16), (20, -14), (36, 2), (-24, 10)], ['#c44f3a', '#d9a93c', '#6f9a3c', '#3f6fa8', '#f1eee6']):
        cv.drawCircle(u, v, 8, fillp(c)); cv.drawCircle(u, v, 8, strokep(2, INKC))
    cv.restore()

def sketch(cv, x, y, w, h, fallen=0.0, ang=0, leaves=5, figure=1.0):
    """daftar: novda, yaproqlar (ustidan chizib tashlanganlari), eng pastda ko'zi yumuq mushukcha"""
    cv.save(); cv.translate(x, y); cv.rotate(ang)
    box(cv, -w / 2, -h / 2, w, h, '#f6f0df', 6, 4)
    k = w / 200
    cv.scale(k, k)
    pen = '#3b3440'
    line(cv, [(-86, -62), (-40, -76), (8, -60), (52, -74), (88, -62)], 4.5, pen)
    spots = [(-66, -52), (-32, -58), (2, -44), (36, -56), (70, -48)]
    for i, (u, v) in enumerate(spots[:leaves]):
        cv.save(); cv.translate(u, v); cv.drawPath(leafpath(14), strokep(3, pen)); cv.restore()
        if fallen > i:
            u_ = min(1, fallen - i)
            line(cv, [(u - 16, v - 16), (u - 16 + 32 * u_, v - 16 + 32 * u_)], 5, '#b5402f')
            line(cv, [(u + 16, v - 16), (u + 16 - 32 * u_, v - 16 + 32 * u_)], 5, '#b5402f')
    if figure > .02:
        cv.save(); cv.translate(-2, 34)
        for q in ([(-30, 0), (-26, -22), (-16, -12), (0, -18), (16, -12), (26, -22), (30, 0), (20, 18), (0, 24), (-20, 18), (-30, 0)],
                  [(-16, 0), (-9, 4), (-3, 0)], [(3, 0), (9, 4), (16, 0)], [(-6, 14), (0, 11), (6, 14)]):
            n = max(2, int(len(q) * figure))
            line(cv, q[:n], 3.2, pen)
        cv.restore()
    cv.restore()

def bowl(cv, x, y, t, full=1.0, steam=1.0):
    shade(cv, blob([(x - 34, y - 14), (x, y - 20), (x + 34, y - 14), (x + 22, y + 12), (x, y + 16), (x - 22, y + 12)]), '#dfe4ea', lw=3.5)
    cv.drawOval(skia.Rect.MakeXYWH(x - 30, y - 21, 60, 13), fillp(mix('#dfe4ea', '#e0a040', full)))
    cv.drawOval(skia.Rect.MakeXYWH(x - 30, y - 21, 60, 13), strokep(3, INKC))
    for i in (-1, 0, 1):
        if steam > .02:
            u = (t * .6 + i * .33) % 1
            line(cv, [(x + i * 12, y - 26 - u * 34), (x + i * 12 + math.sin(u * 8) * 6, y - 38 - u * 34), (x + i * 12, y - 50 - u * 34)], 3, '#ffffff', steam * math.sin(u * math.pi) * .7)

# ------------------------------------------------ xona (cherdak)
WIN = (1330, 190, 470, 540)      # deraza ichi

def room(cv, t, light='day', curtain=0.0, wallkw=None, outside_dim=0.0):
    wc = dict(day=('#9c8f9e', '#7a6c80'), eve=('#a98a7a', '#7b5f66'), night=('#545273', '#3a3656'), dawn=('#c3a89a', '#8d7688'), clear=('#cdb99a', '#a08a80'))[light]
    bg(cv, wc[0], wc[1])
    for i in range(-3, 26): cv.drawRect(skia.Rect.MakeXYWH(i * 96, -300, 34, 1220), fillp('#ffffff', .05))
    shade(cv, poly([(-400, -300), (880, -300), (-400, 260)]), mix(wc[1], '#1c1426', .35), lw=5)   # qiya shift
    bg(cv, '#8a5f46', '#5d3d31', -400, 880, 2720, 520)
    for i in range(12): line(cv, [(i * 190 - 200, 882), (i * 250 - 520, 1400)], 3, '#3b241c', .7)
    line(cv, [(-400, 880), (2320, 880)], 7)
    # eshik (chapda)
    box(cv, 30, 340, 210, 545, '#6e4a3a', 8, 6); box(cv, 58, 380, 154, 200, '#7d5644', 6, 3); box(cv, 58, 620, 154, 220, '#7d5644', 6, 3)
    cv.drawCircle(208, 620, 11, fillp('#d9b45a')); cv.drawCircle(208, 620, 11, strokep(3, INKC))
    # deraza: ortida devor
    X, Y, W_, H_ = WIN
    box(cv, X - 26, Y - 26, W_ + 52, H_ + 52, '#e6dac4', 10, 6)
    cv.save(); cv.clipRect(skia.Rect.MakeXYWH(X, Y, W_, H_))
    cv.save(); cv.translate(X - 40, Y - 20); cv.scale(.94, .94); wall(cv, t, **(wallkw or {})); cv.restore()
    tint = dict(day=('#8b96b0', .18), eve=('#e0904a', .16), night=('#2a3270', .34), dawn=('#f2c6a0', .12), clear=('#ffffff', .0))[light]
    cv.drawRect(skia.Rect.MakeXYWH(X, Y, W_, H_), fillp(tint[0], tint[1]))
    if light == 'night' and wallkw and wallkw.get('wind', 0) > .7:
        cv.save(); cv.translate(X, Y - 100); cv.scale(.45, .65); rain(cv, t, .7, 120, .3); cv.restore()
    cv.drawPath(poly([(X + 20, Y), (X + 130, Y), (X - 10, Y + 260), (X - 40, Y + 190)]), fillp('#ffffff', .09))
    cv.restore()
    cv.drawPath(rect(X, Y, W_, H_), strokep(6, INKC))
    line(cv, [(X + W_ / 2, Y), (X + W_ / 2, Y + 14)], 8)
    box(cv, X - 48, Y + H_ + 14, W_ + 96, 26, '#cbbba0', 6, 5)
    # parda: 0 ochiq, 1 yopiq
    cw = 76 + curtain * (W_ / 2 - 60)
    for side in (-1, 1):
        x0 = X - 34 if side < 0 else X + W_ + 34
        x1 = x0 - side * cw
        pts = [(x0, Y - 40), (x1, Y - 40), (x1 + side * 26 * (1 - curtain), Y + H_ * .55), (x1 - side * 6, Y + H_ + 30), (x0, Y + H_ + 36)]
        p = blob(pts, .5); shade(cv, p, '#8f4a5a', lw=5)
        for k in (1, 2, 3):
            u = x0 - side * cw * k / 4
            line(cv, [(u, Y - 34), (u + side * 8, Y + H_ * .5), (u, Y + H_ + 20)], 5, '#63303f', .7)
    line(cv, [(X - 66, Y - 44), (X + W_ + 66, Y - 44)], 14); line(cv, [(X - 66, Y - 44), (X + W_ + 66, Y - 44)], 7, '#c9a256')
    if light in ('day', 'eve', 'dawn', 'clear') and curtain < .9:
        c = dict(day='#c9d4ee', eve='#ffc47a', dawn='#ffd9c0', clear='#fff0c0')[light]
        cv.drawPath(poly([(X, Y + 60), (X + W_, Y + 120), (X + 120, 1080), (X - 560, 1080)]), fillp(c, .10 * (1 - curtain), blur=18))
    # devordagi rasm, javon
    box(cv, 960, 250, 210, 160, '#6e4a3a', 6, 5); bg_ = rect(978, 268, 174, 124); cv.drawPath(bg_, fillp('#a9c4c0'))
    cv.drawPath(blob([(978, 392), (1030, 320), (1090, 366), (1152, 330), (1152, 392)], .5), fillp('#5d8a5a')); cv.drawCircle(1116, 298, 16, fillp('#f2d27a'))

def bed_back(cv):
    box(cv, 250, 540, 70, 400, '#6a4434', 26, 6)
    box(cv, 290, 760, 770, 110, '#7a5040', 16, 6)
    box(cv, 300, 715, 750, 75, '#e9e2d4', 30, 5)
    shade(cv, blob([(318, 640), (420, 596), (520, 640), (530, 716), (420, 736), (312, 712)]), '#f4efe4', lw=5)

def blanket(cv, t, breathe=0.0, knee=0.0):
    b = math.sin(t * 2.1) * 4 * breathe
    top = [(470, 724), (560, 694 - b), (660, 708 - b), (760, 700 - knee), (870, 718), (1000, 712), (1070, 736), (1072, 850), (950, 876), (780, 866), (620, 884), (472, 860)]
    p = blob(top, .7); shade(cv, p, '#4f6f9a', lw=6)
    cv.save(); cv.clipPath(p, True)
    for i in range(7): line(cv, [(470 + i * 98, 660), (520 + i * 98, 900)], 6, '#7d9bc2', .8)
    line(cv, [(460, 790), (640, 776), (860, 800), (1080, 780)], 6, '#7d9bc2', .8)
    cv.restore()
    box(cv, 1060, 640, 52, 300, '#6a4434', 20, 6)

def stool(cv, x=1180, y=890):
    for dx in (-44, 44): line(cv, [(x + dx * .7, y - 86), (x + dx, y)], 17); line(cv, [(x + dx * .7, y - 86), (x + dx, y)], 10, '#7a5040')
    box(cv, x - 62, y - 104, 124, 24, '#8a5d48', 8, 5)

# ------------------------------------------------ hovli (tashqi ko'rinish)
def yard(cv, t, sky=('#f2b36a', '#f6dcae'), night=0.0, win_up=0.0, win_down=0.0, gone=3.0, wind=.2, snow=False, painted=False, last=True, tall=True):
    """uy chapda (tepada qizlar xonasi, pastda yerto'la), o'ngda chirmoqli devor. Yer y=900."""
    bg(cv, sky[0], sky[1], -600, -1300, 3200, 2500)
    for i, (x, w, h) in enumerate(((760, 200, 520), (940, 260, 400), (1180, 160, 600), (1300, 220, 460))):
        cv.drawPath(rect(x, 900 - h, w, h, 6), fillp(mix(sky[0], '#4a3a5e', .42 + .05 * (i % 2))))
        for yy in range(int(960 - h), 860, 90):
            for xx in range(int(x + 30), int(x + w - 30), 66): cv.drawPath(rect(xx, yy, 26, 38, 4), fillp('#ffd98a', .5 if (xx * 7 + yy) % 5 == 0 else .12))
    # uy
    bricks(cv, -300, -140, 1000, 1040, '#b98a6a', 8, 104, 44)
    cv.drawPath(rect(-300, -140, 1000, 1040), strokep(7, INKC))
    shade(cv, poly([(-340, -120), (180, -430), (740, -120)]), '#5a4454', lw=7)
    for (x, y, w, h, on) in ((300, 100, 220, 260, win_up), (300, 690, 240, 150, win_down)):
        box(cv, x - 18, y - 18, w + 36, h + 36, '#e6dac4', 8, 6)
        p = rect(x, y, w, h); cv.drawPath(p, fillp(mix('#4c4a66', '#ffcf7a', on))); cv.drawPath(p, strokep(5, INKC))
        line(cv, [(x + w / 2, y), (x + w / 2, y + h)], 8)
        line(cv, [(x, y + h * .42), (x + w, y + h * .42)], 6)
        box(cv, x - 34, y + h + 8, w + 68, 20, '#cbbba0', 5, 5)
    box(cv, 80, 600, 130, 300, '#6e4a3a', 8, 6); cv.drawCircle(186, 760, 9, fillp('#d9b45a'))
    for k in range(3): box(cv, 56 - k * 16, 884 + k * 18, 180 + k * 32, 20, '#a89c92', 4, 4)
    # devor o'ngda
    box(cv, 1420, 270, 620, 650, '#8a4a40', 6, 7)
    cv.save(); cv.clipRect(skia.Rect.MakeXYWH(1426, 276, 608, 636)); cv.translate(1420, 400); wall(cv, t, gone=gone, wind=wind, snow=snow, painted=painted, last=last); cv.restore()
    box(cv, 1400, 250, 660, 40, '#8d7f78', 8, 6)
    # yer
    bg(cv, '#9a8578', '#5f4e50', -600, 900, 3200, 400)
    line(cv, [(-600, 900), (2600, 900)], 7)
    r = np.random.default_rng(4)
    for i in range(70):
        x, y = r.uniform(-200, 2100), r.uniform(915, 1070)
        if snow: break
        leaf(cv, x, y, r.uniform(8, 15), r.uniform(0, 360), ['#c9862f', '#b5522f', '#d9a93c'][i % 3], sq=.9)
    if snow:
        cv.drawRect(skia.Rect.MakeXYWH(-600, 900, 3200, 400), fillp('#e6edf6'))
        for p_ in ((-340, -120, 180, -430), (180, -430, 740, -120)): line(cv, [p_[:2], p_[2:]], 26, '#f4f7fc')
        box(cv, 1396, 234, 668, 26, '#f4f7fc', 12, 4)

def falling(cv, t, n=14, seed=6, x0=-100, x1=2000, wind=60, y1=930):
    r = np.random.default_rng(seed)
    for i in range(n):
        x, ph, v, s = r.uniform(x0, x1), r.uniform(0, 9), r.uniform(70, 130), r.uniform(11, 19)
        y = (r.uniform(0, 1100) + v * t) % 1100 - 100
        if y > y1: continue
        leaf(cv, x + wind * t * .5 % 400 + math.sin(t * 1.7 + ph) * 60, y, s, t * 90 + ph * 40, ['#c9862f', '#b5522f', '#d9a93c'][i % 3], sq=abs(math.cos(t * 2.4 + ph)) * .7 + .3)

def bush(cv, x, y, s=1.):
    r = np.random.default_rng(int(x))
    for i in range(120):
        u = r.uniform(-120, 120) * s; v = -r.uniform(0, 80) * s * (1 - (u / (130 * s)) ** 2)
        leaf(cv, x + u, y + v - 8, r.uniform(15, 26) * s, r.uniform(-90, 90), ['#6b7436', '#8a7a34', '#a5702e', '#5f6b3a'][i % 4])

# ------------------------------------------------ yerto'la (Bobo ustaxonasi)
def studio(cv, t, lamp=1.0, canvas=0.0, win='eve', sill_leaf=False, curtain=0.0, ladder_=True, gone=4, painted=False):
    bg(cv, '#6d5a58', '#463844')
    bricks(cv, -400, -300, 2720, 1180, '#7a5a58', 12, 120, 52)
    cv.drawRect(skia.Rect.MakeXYWH(-400, -300, 2720, 1180), fillp('#2a1c30', .45))
    bg(cv, '#6a4a3a', '#3d2a26', -400, 880, 2720, 520); line(cv, [(-400, 880), (2320, 880)], 7)
    # tepadagi deraza: hovlidagi devor
    box(cv, 1290, 370, 460, 290, '#b9aa92', 8, 6)
    cv.save(); cv.clipRect(skia.Rect.MakeXYWH(1310, 390, 420, 250))
    cv.save(); cv.translate(1340, 300); cv.scale(.62, .62); wall(cv, t, gone=gone, wind=.25, painted=painted); cv.restore()
    cv.drawRect(skia.Rect.MakeXYWH(1310, 390, 420, 250), fillp(dict(eve='#e09a5a', night='#141a44', day='#c9d4ee')[win], .55 if win == 'night' else .22))
    cv.restore()
    cv.drawPath(rect(1310, 390, 420, 250), strokep(6, INKC)); line(cv, [(1520, 390), (1520, 640)], 8)
    box(cv, 1264, 646, 512, 26, '#8d7a66', 5, 5)
    if sill_leaf: leaf(cv, 1560, 636, 28, 75, '#d9a93c')
    # javon, bo'yoq bankalari
    box(cv, 140, 420, 380, 20, '#7a5040', 4, 5)
    for i, c in enumerate(['#c44f3a', '#d9a93c', '#3f6fa8', '#6f9a3c', '#e9e2cf']):
        box(cv, 160 + i * 70, 348 + (i % 2) * 14, 48, 72 - (i % 2) * 14, c, 8, 4)
    for x, y, w, h in ((180, 540, 190, 250), (240, 590, 190, 260)): box(cv, x, y, w, h, '#cfc3a8', 4, 6)
    if ladder_: ladder(cv, 1780, 885, 1900, 240, 90, 8)
    # molbert
    for a, b in (((760, 890), (850, 300)), ((940, 890), (870, 300))): line(cv, [a, b], 20); line(cv, [a, b], 12, '#8a5d3c')
    box(cv, 730, 380, 250, 330, '#f1ead8', 4, 7)
    if canvas > .01:
        cv.save(); cv.clipRect(skia.Rect.MakeXYWH(736, 386, 238, 318))
        line(cv, [(790, 640), (820, 560), (850, 520), (866, 500)], 9, '#7a5234', canvas)
        leaf(cv, 872, 528, 44 * canvas, 8, '#c8a22e')
        cv.restore()
    else:
        cv.drawRect(skia.Rect.MakeXYWH(736, 386, 238, 318), fillp('#9a8f80', .12))
    box(cv, 715, 710, 280, 22, '#8a5d3c', 4, 5)
    # chiroq
    line(cv, [(640, -300), (640, 120)], 5)
    lantern(cv, 640, 130, t, lamp, math.sin(t * .8) * 2)
    if lamp > .02: glow(cv, 640, 175, 520, a=.45 * lamp)
