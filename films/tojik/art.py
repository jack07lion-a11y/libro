"""Komiks-siyoh chizish dvigateli (skia). Mantiqiy kadr 1920x1080."""
import math, os, random
import skia
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
INK = '#0c0a12'
FONTS = {k: skia.Typeface.MakeFromFile(os.path.join(HERE, 'fonts', v)) for k, v in
         dict(black='M900.ttf', tall='Oswald.ttf', hand='Caveat.ttf', script='Pacifico-Regular.ttf').items()}


def C(h, a=1.0):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(x * 2 for x in h)
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(255 * a))


def mix(a, b, t):
    a, b = a.lstrip('#'), b.lstrip('#')
    return '#' + ''.join('%02x' % int(int(a[i:i+2], 16) * (1-t) + int(b[i:i+2], 16) * t) for i in (0, 2, 4))


def fill(col, a=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color=C(col, a), **kw)


def stroke(col, w, a=1.0):
    return skia.Paint(AntiAlias=True, Color=C(col, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def P(pts, close=True, smooth=True):
    """Nuqtalardan path. smooth: Catmull-Rom; 3-element (x,y,1) = o'tkir burchak."""
    p = skia.Path()
    n = len(pts)
    p.moveTo(*pts[0][:2])
    last = n if close else n - 1
    for i in range(last):
        p1, p2 = pts[i], pts[(i + 1) % n]
        if not smooth:
            p.lineTo(*p2[:2]); continue
        p0 = pts[i - 1] if (close or i > 0) else p1
        p3 = pts[(i + 2) % n] if (close or i + 2 < n) else p2
        sh1, sh2 = len(p1) > 2, len(p2) > 2
        c1 = p1[:2] if sh1 else (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = p2[:2] if sh2 else (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        p.cubicTo(*c1, *c2, *p2[:2])
    if close:
        p.close()
    return p


def cel(c, path, base, shade=None, rim=None, lw=5, sh=(-34, 14), rm=(9, -5), halftone=False, ink=INK):
    """Qattiq soya + chet yorug'ligi + siyoh kontur."""
    c.drawPath(path, fill(base))
    c.save(); c.clipPath(path, doAntiAlias=True)
    if shade:
        # soya: yorug' tomondan uzoqdagi yarim oy
        s = skia.Path(); path.offset(-sh[0], -sh[1], s)
        c.save(); c.clipPath(s, skia.ClipOp.kDifference, True)
        c.drawPaint(fill(shade))
        if halftone:
            dots(c, path.getBounds(), mix(shade, INK, .5), 13, 3.4)
        c.restore()
    if rim:
        r = skia.Path(); path.offset(-rm[0], -rm[1], r)
        c.save(); c.clipPath(r, skia.ClipOp.kDifference, True); c.drawPaint(fill(rim)); c.restore()
    c.restore()
    if lw:
        c.drawPath(path, stroke(ink, lw))


def dots(c, b, col, step=16, r=4, a=1.0):
    p = fill(col, a)
    y, k = b.top(), 0
    while y < b.bottom():
        x = b.left() + (step / 2 if k % 2 else 0)
        while x < b.right():
            c.drawCircle(x, y, r, p); x += step
        y += step * .86; k += 1


def brush(c, pts, w, col=INK, taper=(0.1, 0.1), a=1.0):
    """Uchi ingichka mo'yqalam chizig'i."""
    path = P(pts, close=False)
    m = skia.PathMeasure(path, False); L = m.getLength()
    if L <= 0:
        return
    n = max(8, int(L / 7)); left, right = [], []
    for i in range(n + 1):
        t = i / n
        pos, tan = m.getPosTan(L * t)
        k = min(1, t / max(taper[0], 1e-3), (1 - t) / max(taper[1], 1e-3))
        hw = w / 2 * (0.08 + 0.92 * k)
        left.append((pos.x() - tan.y() * hw, pos.y() + tan.x() * hw))
        right.append((pos.x() + tan.y() * hw, pos.y() - tan.x() * hw))
    c.drawPath(P(left + right[::-1], smooth=False), fill(col, a))


def capsule(a, b, r1, r2):
    """Ikki doira orasidagi konussimon a'zo."""
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); p = skia.Path()
    d = max(1e-3, math.hypot(b[0] - a[0], b[1] - a[1]))
    off = math.acos(max(-1, min(1, (r1 - r2) / d)))
    pts = []
    for i in range(13):
        t = ang + off + (2 * math.pi - 2 * off) * i / 12
        pts.append((a[0] + r1 * math.cos(t), a[1] + r1 * math.sin(t)))
    for i in range(13):
        t = ang - off + 2 * off * i / 12
        pts.append((b[0] + r2 * math.cos(t), b[1] + r2 * math.sin(t)))
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    return p


def union(paths):
    r = paths[0]
    for q in paths[1:]:
        u = skia.Op(r, q, skia.PathOp.kUnion_PathOp)
        r = u if u is not None else r
    return r


def limb(c, joints, radii, base, shade=None, rim=None, lw=5, **kw):
    path = union([capsule(joints[i], joints[i + 1], radii[i], radii[i + 1]) for i in range(len(joints) - 1)])
    cel(c, path, base, shade, rim, lw, **kw)
    return path


def grad(c, rect, cols, pos=None, horiz=False):
    pts = [(rect[0], rect[1]), (rect[2], rect[1]) if horiz else (rect[0], rect[3])]
    sh = skia.GradientShader.MakeLinear(pts, [C(x) for x in cols], pos)
    c.drawRect(skia.Rect(*rect), skia.Paint(Shader=sh, Dither=True))


def glow(c, x, y, r, col, a=1.0, add=True):
    sh = skia.GradientShader.MakeRadial((x, y), r, [C(col, a), C(col, a * .35), C(col, 0)], [0, .4, 1])
    p = skia.Paint(Shader=sh, AntiAlias=True, Dither=True)
    if add:
        p.setBlendMode(skia.BlendMode.kPlus)
    c.drawCircle(x, y, r, p)


def rays(c, x, y, n, r0, r1, col, a=.5, seed=1, wide=.035):
    rnd = random.Random(seed)
    for i in range(n):
        t = 2 * math.pi * i / n + rnd.uniform(-.1, .1)
        w = wide * rnd.uniform(.3, 1.4); e = r1 * rnd.uniform(.7, 1.1)
        c.drawPath(P([(x + r0 * math.cos(t), y + r0 * math.sin(t)),
                      (x + e * math.cos(t - w), y + e * math.sin(t - w)),
                      (x + e * math.cos(t + w), y + e * math.sin(t + w))], smooth=False), fill(col, a))


def speed(c, x, y, n=90, r0=520, col='#ffffff', a=.8, seed=3):
    rnd = random.Random(seed)
    for _ in range(n):
        t = rnd.uniform(0, 2 * math.pi); s = r0 * rnd.uniform(.85, 1.5); w = rnd.uniform(.002, .012)
        c.drawPath(P([(x + s * math.cos(t), y + s * math.sin(t)),
                      (x + 1900 * math.cos(t - w), y + 1900 * math.sin(t - w)),
                      (x + 1900 * math.cos(t + w), y + 1900 * math.sin(t + w))], smooth=False), fill(col, a))


def sparks(c, n, box, col='#ffcf6a', r=(1.5, 6), seed=5):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]); s = rnd.uniform(*r)
        glow(c, x, y, s * 4, col, .5); c.drawCircle(x, y, s * .6, fill('#fff3cf'))


def ridge(c, y, amp, col, seed, step=130, snow=None, rim=None, x0=-200, x1=2120):
    """Tog' tizmasi: o'tkir cho'qqilar, qor va soya yoni."""
    rnd = random.Random(seed)
    peaks = []; x = x0
    while x < x1:
        peaks.append((x, y - rnd.uniform(.35, 1) * amp)); x += step * rnd.uniform(.7, 1.5)
        peaks.append((x, y - rnd.uniform(0, .3) * amp)); x += step * rnd.uniform(.5, 1.1)
    pts = []
    for (a, b), (d, e) in zip(peaks, peaks[1:]):
        pts.append((a, b))
        for i in (1, 2):
            t = i / 3
            pts.append((a + (d - a) * t + rnd.uniform(-14, 14), b + (e - b) * t + rnd.uniform(-18, 18)))
    pts.append(peaks[-1])
    path = P([(x0, 1300)] + pts + [(x1, 1300)], smooth=False)
    c.drawPath(path, fill(col))
    c.save(); c.clipPath(path, doAntiAlias=True)
    for i in range(0, len(peaks) - 1, 2):
        px, py = peaks[i]
        c.drawPath(P([(px, py), (px + step * .9, py + amp * 1.1), (px + step * .25, py + amp * .75),
                      (px + step * .05, py + amp * .35)], smooth=False), fill(mix(col, INK, .45)))
        if snow:
            s = amp * .3
            c.drawPath(P([(px, py - 4), (px + s * .9, py + s), (px + s * .45, py + s * .75), (px + s * .25, py + s * 1.45),
                          (px - s * .05, py + s * .8), (px - s * .35, py + s * 1.25), (px - s * .55, py + s * .7),
                          (px - s * 1.0, py + s * 1.05)], smooth=False), fill(snow))
            c.drawPath(P([(px, py - 4), (px + s * .9, py + s), (px + s * .25, py + s * 1.45), (px + s * .15, py + s * .5)],
                         smooth=False), fill(mix(snow, col, .5)))
        for k in range(5):
            bx = px - 10 - k * 24
            brush(c, [(bx, py + 40 + k * 34), (bx - 22, py + 90 + k * 40)], 5, mix(col, INK, .6))
    c.restore()
    if rim:
        for i in range(0, len(peaks) - 1, 2):
            px, py = peaks[i]
            brush(c, [(px - step * .55, py + amp * .42), (px - step * .22, py + amp * .14), (px, py)], 7, rim, (.6, .05))


def cloud(c, x, y, w, col, rim=None, seed=1):
    rnd = random.Random(seed)
    circ = []
    for i in range(9):
        t = i / 8
        r = w * (.09 + .1 * math.sin(math.pi * t)) * rnd.uniform(.8, 1.2)
        q = skia.Path(); q.addCircle(x + (t - .5) * w, y - r * .35, r); circ.append(q)
    b = skia.Path(); b.addOval(skia.Rect(x - w * .58, y - w * .06, x + w * .58, y + w * .09)); circ.append(b)
    cel(c, union(circ), col, mix(col, INK, .25), rim, 0, sh=(-10, -w * .07), rm=(4, 10))


# ---------- Bayroq, toj, shakllar ----------
def star(c, x, y, r, col):
    pts = [(x + (r if i % 2 == 0 else r * .42) * math.cos(-math.pi / 2 + i * math.pi / 5),
            y + (r if i % 2 == 0 else r * .42) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    c.drawPath(P(pts, smooth=False), fill(col))


def emblem(c, x, y, s, col='#f2bd3c'):
    """Bayroqdagi toj va yetti yulduz."""
    for i in range(7):
        t = math.pi * (1.13 + .74 * i / 6)
        star(c, x + s * 1.05 * math.cos(t), y + s * .25 + s * 1.05 * math.sin(t), s * .14, col)
    cel(c, P([(x - s * .55, y + s * .38, 1), (x - s * .62, y - s * .12, 1), (x - s * .28, y + s * .1, 1),
              (x, y - s * .34, 1), (x + s * .28, y + s * .1, 1), (x + s * .62, y - s * .12, 1),
              (x + s * .55, y + s * .38, 1)]), col, mix(col, '#7a3b00', .5), None, 2, sh=(0, -s * .2))


def flag(c, x, y, w, h, t=0.0, amp=26, emb=True):
    """Hilpirayotgan bayroq: qizil, oq (keng), yashil."""
    n = 40

    def pt(u, v):
        d = amp * u * math.sin(u * 7.5 - t * 6 + v * 1.2)
        return (x + u * w + amp * .25 * u * math.sin(u * 5 + v * 3), y + v * h + d + u * h * .06)
    for v0, v1, col in ((0, 2/7, '#d4152c'), (2/7, 5/7, '#f4efe4'), (5/7, 1, '#1d7a3c')):
        path = P([pt(i / n, v0) for i in range(n + 1)] + [pt(i / n, v1) for i in range(n, -1, -1)], smooth=False)
        c.drawPath(path, fill(col))
    outline = P([pt(i / n, 0) for i in range(n + 1)] + [pt(i / n, 1) for i in range(n, -1, -1)], smooth=False)
    c.save(); c.clipPath(outline, doAntiAlias=True)
    for i in range(n):
        u = i / n
        s = math.cos(u * 7.5 - t * 6 + .6)
        q = P([pt(u, -.1), pt(u + 1 / n, -.1), pt(u + 1 / n, 1.1), pt(u, 1.1)], smooth=False)
        c.drawPath(q, fill('#1a0014', max(0, -s) * .45) if s < 0 else fill('#ffffff', s * .16))
    c.restore()
    if emb:
        ex, ey = pt(.5, .5)
        emblem(c, ex, ey, h * .14)
    c.drawPath(outline, stroke(INK, 5))


def crown(c, x, y, s, gold='#f2b736'):
    d = '#9a5a10'
    for k in range(5):
        px = x + (k - 2) * s * .42
        top = y - s * (1.0 if k == 2 else .72 if k % 2 else .5)
        cel(c, P([(px - s * .2, y - s * .05), (px - s * .08, top + s * .28), (px, top, 1),
                  (px + s * .08, top + s * .28), (px + s * .2, y - s * .05)]), gold, d, '#fff0b0', 4, sh=(-s * .1, 0))
        c.drawCircle(px, top - s * .07, s * .075, fill('#fff0b0')); c.drawCircle(px, top - s * .07, s * .075, stroke(INK, 3))
    cel(c, P([(x - s * 1.08, y - s * .12, 1), (x, y - s * .2), (x + s * 1.08, y - s * .12, 1), (x + s, y + s * .28, 1),
              (x, y + s * .22), (x - s, y + s * .28, 1)]), gold, d, '#fff0b0', 5, sh=(-s * .5, 0))
    for k in range(-2, 3):
        col = '#d4152c' if k % 2 == 0 else '#17a0a8'
        q = skia.Path(); q.addOval(skia.Rect(x + k * s * .38 - s * .09, y - s * .05, x + k * s * .38 + s * .09, y + s * .17))
        cel(c, q, col, mix(col, INK, .5), '#ffffff', 3, sh=(-s * .05, s * .05), rm=(3, -3))


def bodom(c, x, y, s, rot, col='#f4efe4', lw=None):
    """Toqidagi bodom (paisley) naqshi."""
    c.save(); c.translate(x, y); c.rotate(rot)
    lw = lw or s * .09
    out = P([(0, -s, 1), (s * .42, -s * .45), (s * .55, s * .2), (s * .2, s * .7), (-s * .35, s * .62),
             (-s * .52, s * .12), (-s * .25, -s * .2), (-s * .05, -s * .55)])
    c.drawPath(out, stroke(col, lw))
    brush(c, [(-s * .05, -s * .45), (s * .22, 0), (s * .1, s * .35), (-s * .18, s * .3), (-s * .16, s * .08)], lw * 1.2, col, (.4, .3))
    for i in range(9):
        t = -2.3 + i * .52
        c.drawCircle(math.cos(t) * s * .73, s * .1 + math.sin(t) * s * .8, lw * .55, fill(col))
    c.restore()
