"""kompyuter qismlari: aniq 2D chizmalar (hajm, material, mayda detallar) + asboblar. (x,y) - qism markazi"""
import math, random, skia
from core import col, pt, text

# ===================== asos
def P(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p
def RR(x0, y0, x1, y1, r=8):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)); return p
def OV(x, y, rx, ry=None):
    ry = rx if ry is None else ry; p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-rx, y-ry, x+rx, y+ry)); return p
def lin(p0, p1, cs, ps=None, a=1.):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [col(c, a) for c in cs], ps))
def rad(c, r, cs, ps=None, a=1.):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(*c), r, [col(q, a) for q in cs], ps))
def glow(cv, x, y, r, c, a=1.): cv.drawCircle(x, y, r, skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(c, a), col(c, a*.4), col(c, 0)], [0, .4, 1])))
def shadow(cv, path, dy=24, blur=22, a=.55, dx=10):
    cv.save(); cv.translate(dx, dy); cv.drawPath(path, pt('#000000', a, 0, blur)); cv.restore()
def body(cv, path, top, side='#05070b', depth=16, edge='#ffffff', ea=.35, sh=True):
    """qalinligi bor jism: soya, yon devor, ust yuza, yorug' qirra"""
    b = path.getBounds()
    if sh: shadow(cv, path, depth+22)
    for i in range(depth, 0, -2):
        cv.save(); cv.translate(i*.35, i); cv.drawPath(path, pt(side)); cv.restore()
    cv.drawPath(path, lin((b.left(), b.top()), (b.right(), b.bottom()), top) if len(top) > 1 else pt(top[0]))
    cv.save(); cv.clipPath(path, True); cv.translate(2.5, 3); cv.drawPath(path, pt(edge, ea, 4)); cv.restore()
    cv.drawPath(path, pt('#04060a', .9, 2.5))
def box(cv, x0, y0, x1, y1, r=8, top=('#2b3340', '#121720'), side='#05070b', depth=12, ea=.3, sh=False):
    body(cv, RR(x0, y0, x1, y1, r), list(top), side, depth, ea=ea, sh=sh)
def rect(cv, x0, y0, x1, y1, c, a=1., r=0): cv.drawPath(RR(x0, y0, x1, y1, r), pt(c, a))
def line(cv, pts, c, w, a=1., blur=0): cv.drawPath(P(pts, False), pt(c, a, w, blur))
def brushed(cv, path, seed=1, n=140, a=.10):
    b = path.getBounds(); g = random.Random(seed); cv.save(); cv.clipPath(path, True)
    for i in range(n):
        y = g.uniform(b.top(), b.bottom()); x = g.uniform(b.left(), b.right())
        line(cv, [(x, y), (x+g.uniform(30, 160), y)], '#ffffff' if i % 2 else '#000000', 1.4, a)
    cv.restore()
def grain(cv, path, seed, c, n=500, a=.25, r=1.6):
    b = path.getBounds(); g = random.Random(seed); cv.save(); cv.clipPath(path, True)
    for i in range(n): cv.drawCircle(g.uniform(b.left(), b.right()), g.uniform(b.top(), b.bottom()), g.uniform(.5, r), pt(c, a))
    cv.restore()
def screw(cv, x, y, r=14, ang=.5):
    cv.drawCircle(x+2, y+4, r, pt('#000000', .55, 0, 4))
    cv.drawCircle(x, y, r, rad((x-r*.4, y-r*.5), r*1.8, ['#ffffff', '#aeb8c4', '#4a535f']))
    cv.drawCircle(x, y, r*.72, rad((x+r*.3, y+r*.3), r, ['#d5dde6', '#77828f']))
    for k in (0, math.pi/2):
        d = (math.cos(ang+k)*r*.52, math.sin(ang+k)*r*.52); line(cv, [(x-d[0], y-d[1]), (x+d[0], y+d[1])], '#20262e', r*.2)
def cap(cv, x, y, r, top=('#eef3f8', '#8d99a8')):
    """elektrolit kondensator: silindr"""
    cv.drawCircle(x+5, y+9, r, pt('#000000', .5, 0, 5))
    for i in range(int(r*.9), 0, -2): cv.drawCircle(x, y+i*.5, r, pt('#1a222c'))
    cv.drawCircle(x, y, r, rad((x-r*.35, y-r*.45), r*1.7, ['#ffffff', top[0], top[1]]))
    line(cv, [(x-r*.55, y), (x+r*.55, y)], '#5d6875', 1.6); line(cv, [(x, y-r*.55), (x, y+r*.55)], '#5d6875', 1.6)
    cv.drawCircle(x, y, r, pt('#0a0e14', .7, 1.5))
def gold(cv, x0, y0, x1, y1): cv.drawPath(RR(x0, y0, x1, y1, 2), lin((x0, y0), (x1, y1), ['#fff1b0', '#d7a62c', '#8a6410']))
def chip(cv, x0, y0, x1, y1, label='', pins=True):
    if pins:
        for x in range(int(x0)+6, int(x1)-4, 9): rect(cv, x, y0-6, x+4, y1+6, '#c9d2dc')
    box(cv, x0, y0, x1, y1, 4, ('#3a414c', '#141920'), depth=6)
    cv.drawCircle(x0+10, y0+10, 3, pt('#8b95a3'))
    if label: text(cv, label, (x0+x1)/2, (y0+y1)/2+6, 17, '#9aa6b5', 700)

# ===================== ventilyator
def fan(cv, x, y, r, a=0., blades=11, ring='#5fd8ff', frame=False, blur=False):
    if frame:
        box(cv, x-r*1.12, y-r*1.12, x+r*1.12, y+r*1.12, r*.2, ('#2a313d', '#10141b'), depth=14, sh=True)
        for sx in (-1, 1):
            for sy in (-1, 1): screw(cv, x+sx*r*.93, y+sy*r*.93, r*.085, sx*.7)
    cv.drawCircle(x, y, r*1.05, rad((x, y), r*1.05, ['#1a2029', '#07090d']))
    cv.drawCircle(x, y, r*1.05, pt('#4a5668', 1, r*.035))
    if ring: cv.drawCircle(x, y, r*.99, pt(ring, .85, r*.03)); cv.drawCircle(x, y, r*.99, pt(ring, .5, r*.09, 8))
    cv.save(); cv.translate(x, y); cv.rotate(math.degrees(a))
    for i in range(blades):
        p = skia.Path(); p.moveTo(r*.24, -r*.07)
        p.cubicTo(r*.48, -r*.30, r*.78, -r*.30, r*.94, -r*.10); p.cubicTo(r*.97, r*.06, r*.93, r*.22, r*.86, r*.32)
        p.cubicTo(r*.68, r*.12, r*.45, r*.08, r*.22, r*.12); p.close()
        cv.drawPath(p, lin((r*.3, -r*.3), (r*.8, r*.3), ['#8795a8', '#3b4656', '#171d27']))
        cv.drawPath(p, pt('#b9c8dc', .55, max(1.2, r*.012))); cv.rotate(360/blades)
    cv.restore()
    cv.drawCircle(x+3, y+5, r*.27, pt('#000000', .5, 0, 6))
    cv.drawCircle(x, y, r*.27, rad((x-r*.1, y-r*.12), r*.45, ['#c9d4e2', '#505c6d', '#151a23']))
    cv.drawCircle(x, y, r*.19, pt('#0c1017')); cv.drawCircle(x, y, r*.19, pt('#8ea2bd', .7, 2))
    if r > 40: text(cv, 'ILM', x, y+r*.06, r*.15, '#8fe3ff', 900)

# ===================== videokarta
def gpu(cv, x, y, s=1., a=0.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    # PCB va oltin kontaktlar
    box(cv, -440, 120, 300, 210, 6, ('#1c5c43', '#0b2e20'), depth=8)
    for i in range(58):
        if i not in (11, 12): gold(cv, -340+i*9.6, 210, -340+i*9.6+6.4, 252)
    # orqa plastina va radiator qovurg'alari
    box(cv, -460, -190, 470, 150, 22, ('#39424f', '#171c24'), depth=26, sh=True)
    for i in range(112):
        fx = -448+i*8.2; rect(cv, fx, -205, fx+4, -176, '#c9d3de', .95); rect(cv, fx+4, -205, fx+6, -176, '#4c5663')
    for k, dy in enumerate((-214, -196)):      # mis quvurlar
        p = RR(-300+k*90, dy-9, 250-k*40, dy+7, 8); cv.drawPath(p, lin((0, dy-9), (0, dy+7), ['#ffd9b0', '#d0793a', '#6e3310']))
    # korpus
    shroud = P([(-462, -160), (-420, -182), (440, -182), (474, -150), (474, 118), (440, 150), (-430, 150), (-462, 118)])
    body(cv, shroud, ['#323b49', '#151a23', '#222a36'], depth=18, sh=False); brushed(cv, shroud, 3, 160, .07)
    for q in ([(-462, -60), (-400, -182), (-350, -182), (-462, 40)], [(474, 30), (402, 150), (352, 150), (474, -70)], [(-175, -182), (-135, -182), (-95, -135), (-135, -135)], [(150, 150), (110, 150), (80, 112), (120, 112)]):
        cv.drawPath(P(q), lin(q[0], q[2], ['#aab6c6', '#55606f']))
    line(cv, [(-400, -170), (-200, -170)], '#5fd8ff', 6); line(cv, [(-400, -170), (-200, -170)], '#5fd8ff', 16, .5, 8)
    line(cv, [(220, 138), (420, 138)], '#5fd8ff', 6); line(cv, [(220, 138), (420, 138)], '#5fd8ff', 16, .5, 8)
    for k, dx in enumerate((-290, 6, 302)): fan(cv, dx, -14, 138, a+k*.9, 11, '#2a7ea0' if k == 1 else '#5fd8ff')
    for sx, sy in ((-440, -158), (-138, 126), (154, -158), (452, 126)): screw(cv, sx, sy, 9)
    box(cv, -150, 122, 26, 148, 5, ('#0d1016', '#05070a'), depth=2); text(cv, 'GRAPHICS  12GB', -62, 142, 19, '#dfe8f5', 900)
    # quvvat ulagichi
    box(cv, 300, -236, 410, -196, 5, ('#20242c', '#0a0c10'), depth=8)
    for i in range(4):
        for j in range(2): rect(cv, 309+i*25, -231+j*17, 326+i*25, -218+j*17, '#05070a'); gold(cv, 314+i*25, -228+j*17, 321+i*25, -221+j*17)
    # temir qisqich va portlar
    br = RR(-520, -220, -476, 232, 6); body(cv, br, ['#eef2f7', '#8b95a3', '#cfd7e0'], '#3b424c', 10, sh=False); brushed(cv, br, 9, 90, .2)
    for i in range(3): py = -150+i*88; box(cv, -512, py, -486, py+62, 6, ('#05070a', '#161b22'), depth=2); rect(cv, -503, py+10, -496, py+52, '#c9a53a')
    box(cv, -512, 122, -486, 176, 4, ('#05070a', '#161b22'), depth=2)
    for yy in range(-198, -160, 12): rect(cv, -510, yy, -486, yy+5, '#2a3038', 1, 2)
    screw(cv, -498, 210, 10, 1.1)
    cv.restore()

# ===================== operativ xotira
def ram(cv, x, y, s=1., a=0., chips=False, hue=('#2f6dd0', '#0f2f66', '#1d4da0')):
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s)
    pcb = P([(-400, -40), (400, -40), (400, 30), (392, 38), (400, 46), (400, 92), (44, 92), (44, 74), (18, 74), (18, 92), (-400, 92), (-400, 46), (-392, 38), (-400, 30)])
    body(cv, pcb, ['#15503a', '#0a2c1f'], depth=10)
    for i in range(84):
        gx = -388+i*9.3
        if not 12 < gx+4 < 50: gold(cv, gx, 58, gx+6, 90)
    for i in range(70): cv.drawCircle(-385+i*11.2, 47, 2.2, pt('#d7a62c'))
    if chips:
        for i in range(8): chip(cv, -380+i*96, -28, -308+i*96, 30, 'DDR5', False)
    else:
        top = []
        for i in range(17): top += [(-388+i*46, -112 if i % 2 else -100)]
        hs = P([(-404, 34), (-404, -90)]+top+[(404, -90), (404, 34), (380, 44), (-380, 44)])
        body(cv, hs, list(hue), '#06122a', 14, sh=False); brushed(cv, hs, 5, 220, .12)
        cv.drawPath(P([(-404, -40), (-190, -40), (-140, -74), (404, -74), (404, -56), (-132, -56), (-182, -22), (-404, -22)]), lin((-404, 0), (404, 0), ['#d5e6ff', '#8fb6f0', '#d5e6ff']))
        box(cv, -120, -38, 200, 24, 6, ('#f4f7fb', '#cfd8e4'), depth=2, ea=0)
        text(cv, 'ILM  DDR5  16GB', 40, -10, 27, '#111a2b', 900); text(cv, '5600 MHz · 1.25V', 40, 14, 17, '#3b475c', 700)
        for i in range(34): rect(cv, -106+i*3.4, 2, -106+i*3.4+(1.2 if i % 3 else 2.4), 18, '#111a2b') if i < 9 else None
        for dx in (-370, 370): screw(cv, dx, 8, 9)
    cv.restore()

# ===================== SSD (M.2)
def ssd(cv, x, y, s=1., a=0.):
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s)
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-400, -95, 400, 95), 10, 10))
    notch = OV(400, 0, 30); p = skia.Op(p, notch, skia.PathOp.kDifference_PathOp)
    body(cv, p, ['#1b2230', '#0a0e16'], depth=12); grain(cv, p, 4, '#3d5a7a', 500, .35)
    cv.drawCircle(400, 0, 43, pt('#d7a62c', 1, 9))
    for i in range(16):
        if i not in (11, 12): gold(cv, -446, -88+i*11, -398, -81+i*11)
    for i in range(40):
        g = random.Random(i); bx, by = g.uniform(-380, 340), g.choice((-82, 80)); rect(cv, bx, by, bx+14, by+7, '#b98a4a'); rect(cv, bx+4, by, bx+10, by+7, '#3a2a18')
    chip(cv, -350, -62, -220, 62, '', False); text(cv, 'CTRL', -285, 8, 25, '#c9d4e2', 800)
    chip(cv, -190, -68, -30, 68, '', False); chip(cv, -5, -68, 155, 68, '', False)
    box(cv, -200, -56, 330, 56, 8, ('#f6f8fb', '#cdd6e2'), depth=3, ea=0)
    text(cv, 'ILM  NVMe SSD', -10, -10, 36, '#0d1524', 900, 'c'); text(cv, '1 TB  ·  M.2 2280  ·  PCIe 4.0', -10, 30, 22, '#3b475c', 700)
    rect(cv, 210, -46, 318, -16, '#1f7ad6', 1, 6); text(cv, '7000 MB/s', 264, -25, 18, '#ffffff', 900)
    cv.restore()

# ===================== protsessor
def cpu(cv, x, y, s=1., a=0., hot=0.):
    cv.save(); cv.translate(x, y); cv.rotate(a); cv.scale(s, s)
    p = RR(-250, -250, 250, 250, 14); body(cv, p, ['#1f7a52', '#0e4630'], '#062417', 26)
    grain(cv, p, 2, '#7fe0ab', 700, .2)
    for i in range(24):
        for yy in (-236, 226): gold(cv, -222+i*19, yy, -212+i*19, yy+10); gold(cv, yy, -222+i*19, yy+10, -212+i*19)
    for i in range(10):
        for yy in (-204, 196): rect(cv, -150+i*31, yy, -134+i*31, yy+9, '#c9a26a'); rect(cv, -146+i*31, yy, -138+i*31, yy+9, '#4a3420')
    cv.drawPath(P([(-232, 232), (-232, 196), (-196, 232)]), lin((-232, 196), (-196, 232), ['#fff1b0', '#b8871a']))
    ihs = P([(-170, -186), (170, -186), (186, -170), (186, -62), (212, -52), (212, 52), (186, 62), (186, 170), (170, 186), (-170, 186), (-186, 170), (-186, 62), (-212, 52), (-212, -52), (-186, -62), (-186, -170)])
    body(cv, ihs, ['#f4f7fa', '#9aa6b4', '#dfe5ec', '#7d8896'], '#3f4854', 16); brushed(cv, ihs, 8, 300, .14)
    cv.drawPath(RR(-148, -148, 148, 148, 16), pt('#6c7785', .55, 3))
    text(cv, 'ILM CORE', 0, -52, 58, '#3a434f', 900); text(cv, 'i9 · 5.2 GHz', 0, 8, 38, '#4a5563', 800); text(cv, '16 ЯДРО', 0, 62, 32, '#4a5563', 800)
    for r_ in range(6):
        for c_ in range(6):
            if (r_*7+c_*5) % 3: rect(cv, 66+c_*11, 84+r_*11, 75+c_*11, 93+r_*11, '#3a434f')
    if hot: cv.drawPath(RR(-190, -190, 190, 190, 20), rad((0, 0), 270, ['#ff3a10', '#ff7a20'], a=.55*hot))
    cv.restore()

# ===================== kuler (minorali)
def cooler(cv, x, y, s=1., a=0.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for dx in (-150, -75, 75, 150):      # mis quvurlar
        p = skia.Path(); p.moveTo(dx*.55, 300); p.cubicTo(dx*.55, 230, dx, 250, dx, 170); p.lineTo(dx, -300)
        cv.drawPath(p, pt('#6e3310', 1, 40)); cv.drawPath(p, pt('#d0793a', 1, 30)); cv.save(); cv.translate(-7, 0); cv.drawPath(p, pt('#ffd9b0', .9, 7)); cv.restore()
        cv.drawCircle(dx, -300, 20, rad((dx-6, -306), 30, ['#ffe2c0', '#c46c2e', '#6e3310']))
    for i in range(28):                  # qovurg'alar
        fy = 205-i*17
        q = P([(-240, fy), (240, fy), (252, fy-7), (-228, fy-7)])
        cv.drawPath(q, lin((-240, 0), (252, 0), ['#8c98a8', '#eef3f8', '#aab5c3', '#e3e9f0', '#6d7887'])); line(cv, [(-240, fy+2), (240, fy+2)], '#252c36', 4)
    box(cv, -232, -300, 244, -262, 10, ('#3a4350', '#161b23'), depth=14); text(cv, 'ILM COOLING', 0, -272, 24, '#dfe8f5', 900)
    fan(cv, 0, -30, 205, a, 9, '#5fd8ff', frame=True)
    base = RR(-130, 296, 130, 350, 8); body(cv, base, ['#f0a866', '#9a5020', '#d88a48'], '#4a2008', 14, sh=False)
    for sx in (-1, 1):
        box(cv, sx*130-(0 if sx > 0 else 90), 308, sx*130+(90 if sx > 0 else 0), 338, 6, ('#dfe5ec', '#8b95a3'), depth=8); screw(cv, sx*196, 322, 17, .4)
    cv.restore()

# ===================== blok pitaniya
def cable(cv, pts, c, w=15):
    p = skia.Path(); p.moveTo(*pts[0]); p.cubicTo(*pts[1], *pts[2], *pts[3])
    cv.drawPath(p, pt('#000000', .45, w+6, 4)); cv.drawPath(p, pt(c, 1, w))
    cv.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w*.8, Color=col('#000000', .35), PathEffect=skia.DashPathEffect.Make([3, 5], 0)))
    cv.save(); cv.translate(-2, -3); cv.drawPath(p, pt('#ffffff', .25, w*.22)); cv.restore()
def plug(cv, x, y, n=4, rows=2):
    box(cv, x, y, x+n*22+12, y+rows*22+14, 5, ('#2a303a', '#0e1116'), depth=12, sh=True)
    for i in range(n):
        for j in range(rows): rect(cv, x+8+i*22, y+8+j*22, x+24+i*22, y+24+j*22, '#05070a', 1, 3); gold(cv, x+13+i*22, y+13+j*22, x+19+i*22, y+19+j*22)
def psu(cv, x, y, s=1., a=0.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cols = ('#d9a81c', '#c42b20', '#14171d', '#d9a81c', '#e06a14', '#14171d', '#14171d')
    for i, c in enumerate(cols): cable(cv, [(250, -60+i*24), (400, -90+i*30), (440, 120+i*20), (300+i*14, 250+i*12)], c)
    plug(cv, 190, 290, 6, 2)
    top = P([(-330, -190), (-270, -262), (340, -262), (280, -190)]); body(cv, top, ['#4a5362', '#272e39'], depth=6, sh=False)
    side = P([(280, -190), (340, -262), (340, 130), (280, 202)]); body(cv, side, ['#1d232d', '#0d1016'], depth=4, sh=False)
    front = RR(-330, -190, 280, 202, 10); body(cv, front, ['#333b48', '#12161d'], depth=18); brushed(cv, front, 11, 160, .07)
    cx, cy = -120, 6; fan(cv, cx, cy, 148, a, 9, None)
    for k in range(1, 8): cv.drawCircle(cx, cy, k*23, pt('#aab4c2', .9, 4))
    for k in range(4): d = k*math.pi/4+.39; line(cv, [(cx-164*math.cos(d), cy-164*math.sin(d)), (cx+164*math.cos(d), cy+164*math.sin(d))], '#9ca7b6', 5)
    cv.drawCircle(cx, cy, 42, rad((cx-12, cy-14), 62, ['#dfe7f1', '#4f5a69'])); text(cv, 'ILM', cx, cy+10, 27, '#0d1524', 900)
    for sx, sy in ((-306, -166), (-306, 178), (256, -166), (256, 178)): screw(cv, sx, sy, 13, sx*.01)
    box(cv, 68, -148, 256, 84, 8, ('#f6d24a', '#d39a12'), depth=2, ea=0)
    text(cv, '750W', 162, -92, 50, '#14120a', 900); text(cv, '80+ GOLD', 162, -56, 27, '#14120a', 900)
    for i, t_ in enumerate(('AC 100–240V', '+12V  62A', '+5V   20A', '+3.3V 20A')): text(cv, t_, 162, -20+i*27, 20, '#2b2408', 800)
    box(cv, 96, 108, 150, 172, 6, ('#05070a', '#14181f'), depth=2); rect(cv, 108, 116, 138, 140, '#c4241c', 1, 4); text(cv, 'I / O', 123, 164, 16, '#dfe8f5', 800)
    box(cv, 172, 108, 254, 172, 6, ('#05070a', '#14181f'), depth=2)
    for dx, dy in ((196, 130), (230, 130), (213, 150)): rect(cv, dx-5, dy-10, dx+5, dy+10, '#c9d2dc', 1, 2)
    cv.restore()

# ===================== ona plata
def motherboard(cv, x, y, s=1., parts=True):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    b = RR(-420, -500, 420, 500, 18); body(cv, b, ['#17222e', '#0b1219', '#131f2a'], '#04080c', 22); grain(cv, b, 6, '#4d7f9e', 1600, .22)
    g = random.Random(12)
    for i in range(130):
        px, py = g.uniform(-400, 320), g.uniform(-480, 420); dx = g.uniform(30, 130)*g.choice((-1, 1))
        line(cv, [(px, py), (px+dx*.5, py), (px+dx*.5+abs(dx)*.3, py+abs(dx)*.3), (px+dx, py+abs(dx)*.3)], '#2e6a86', 2.2, .55); cv.drawCircle(px, py, 3.4, pt('#7fb8d0', .8))
    for sx, sy in ((-392, -470), (392, -470), (-392, 468), (392, 468), (-392, 40), (392, 40)): cv.drawCircle(sx, sy, 22, pt('#d7a62c', 1, 8)); screw(cv, sx, sy, 13, sx)
    # orqa portlar
    box(cv, -440, -440, -330, -130, 10, ('#e6ebf1', '#8993a1'), depth=18, sh=True)
    for i, c in enumerate(('#1f6fd0', '#1f6fd0', '#111418', '#c4241c', '#111418')): box(cv, -424, -424+i*56, -350, -382+i*56, 4, ('#05070a', '#11151b'), depth=2); rect(cv, -414, -408+i*56, -362, -398+i*56, c)
    # VRM radiatorlari
    for x0, y0, x1, y1, n in ((-315, -420, -240, -130, 14), (-220, -478, 60, -420, 0)):
        box(cv, x0, y0, x1, y1, 8, ('#56616f', '#1f252e'), depth=20, sh=True)
        if n:
            for i in range(n): rect(cv, x0+6, y0+10+i*20, x1-6, y0+17+i*20, '#11151b', .9)
        else:
            for i in range(13): rect(cv, x0+12+i*21, y0+8, x0+20+i*21, y1-8, '#11151b', .9)
    for i in range(6): box(cv, -225, -402+i*46, -188, -366+i*46, 4, ('#48505b', '#20262e'), depth=8); text(cv, 'R33', -206, -379+i*46, 13, '#c2ccd8', 700)
    for i in range(8): cap(cv, -160, -402+i*38, 14)
    for i in range(6): cap(cv, -108+i*36, -390, 14)
    # soket
    box(cv, -128, -352, 122, -100, 10, ('#e4e9ef', '#7f8996'), depth=10)
    rect(cv, -104, -328, 98, -124, '#1b1f26', 1, 6)
    for i in range(19):
        for j in range(19):
            if not (5 < i < 13 and 5 < j < 13): cv.drawCircle(-94+i*10.2, -318+j*10.4, 2.3, pt('#e0b23a'))
    line(cv, [(142, -350), (142, -110), (104, -84)], '#cfd7e0', 9); cv.drawCircle(104, -84, 9, pt('#eef2f7'))
    # RAM uyalari
    for i in range(4):
        rx = 172+i*50; box(cv, rx, -450, rx+28, 30, 6, ('#2c333e', '#0d1015') if i % 2 else ('#596474', '#262d37'), depth=10)
        rect(cv, rx+10, -430, rx+18, 10, '#05070a')
        for yy in (-462, 24): box(cv, rx-3, yy, rx+31, yy+26, 5, ('#dfe5ec', '#8b95a3'), depth=8)
    # 24-pin, batareya, chipset, SATA
    box(cv, 374, -250, 410, -30, 4, ('#20252d', '#0c0f14'), depth=14)
    for i in range(12): rect(cv, 380, -242+i*17.4, 390, -230+i*17.4, '#05070a'); rect(cv, 394, -242+i*17.4, 404, -230+i*17.4, '#05070a')
    cv.drawCircle(250, 176, 52, pt('#10141a')); cv.drawCircle(250, 172, 45, rad((232, 154), 80, ['#ffffff', '#b4bdc9', '#636d7a'])); text(cv, 'CR2032', 250, 168, 19, '#2b323c', 800); text(cv, '3V +', 250, 192, 17, '#2b323c', 800)
    ch = P([(150, 250), (330, 250), (360, 282), (360, 400), (150, 400)]); body(cv, ch, ['#4f5a69', '#1c222b'], depth=18, sh=False); brushed(cv, ch, 3, 90, .15)
    text(cv, 'ILM Z-PRO', 254, 336, 30, '#e8f0fb', 900); line(cv, [(172, 368), (336, 368)], '#5fd8ff', 6); line(cv, [(172, 368), (336, 368)], '#5fd8ff', 18, .45, 9)
    for i in range(3): box(cv, 372, 190+i*66, 412, 244+i*66, 4, ('#2c333e', '#0d1015'), depth=10); rect(cv, 388, 200+i*66, 396, 234+i*66, '#05070a')
    # M.2 va PCIe
    box(cv, -300, -40, 110, 16, 8, ('#6a7584', '#2a313c'), depth=10); text(cv, 'M.2  NVMe', -100, -4, 22, '#e8f0fb', 800); screw(cv, 88, -12, 11)
    for k, (yy, big) in enumerate(((60, 1), (170, 0), (250, 1), (360, 0), (430, 0))):
        x1 = 110 if big else -110
        if big:
            box(cv, -320, yy, x1, yy+44, 6, ('#f2f5f9', '#8b95a3', '#c9d2dc'), depth=10); rect(cv, -300, yy+15, x1-20, yy+29, '#05070a')
            box(cv, x1-4, yy-6, x1+26, yy+50, 6, ('#3a424e', '#141920'), depth=8)
        else:
            box(cv, -320, yy, x1, yy+30, 4, ('#2a313b', '#0d1015'), depth=8); rect(cv, -302, yy+10, x1-16, yy+20, '#05070a')
    for i in range(26): cap(cv, -385+(i % 3)*26, 130+(i//3)*38, 10, ('#e6c060', '#8a6410'))
    for cx0, cy0 in ((-360, -80), (-60, 120), (20, 420), (-330, 470)): chip(cv, cx0, cy0, cx0+58, cy0+32)
    for i in range(90):
        px, py = g.uniform(-300, 130), g.choice((g.uniform(-84, -56), g.uniform(118, 154), g.uniform(310, 345))); rect(cv, px, py, px+9, py+5, g.choice(('#b98a4a', '#22262e', '#d8dee6')))
    for t_, tx, ty in (('CPU', -150, -84), ('DDR5_A1  A2  B1  B2', 260, 70), ('PCIEX16', -230, 130), ('ILM Z-PRO GAMING', -60, 488), ('USB · LAN · AUDIO', -370, -104), ('CHA_FAN', 60, 440)): text(cv, t_, tx, ty, 17, '#dfe8f5', 700)
    cv.restore()

# ===================== korpus (shisha devorli)
def case(cv, x, y, s=1., a=0., on=True, open_=0.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawOval(skia.Rect.MakeLTRB(-430, 520, 470, 610), pt('#000000', .65, 0, 26))
    top = P([(-340, -540), (-250, -610), (420, -610), (330, -540)]); body(cv, top, ['#4b5566', '#262d39'], depth=4, sh=False)
    for i in range(20):
        for j in range(3): cv.drawCircle(-200+i*26+j*14, -592+j*18, 5, pt('#0a0d12'))
    rsd = P([(330, -540), (420, -610), (420, 470), (330, 540)]); body(cv, rsd, ['#20262f', '#0b0e13'], depth=4, sh=False)
    for k in range(3): line(cv, [(352, -420+k*330), (398, -456+k*330), (398, -240+k*330), (352, -204+k*330), (352, -420+k*330)], '#5fd8ff', 7, .9 if on else .2)
    fr = RR(-340, -540, 330, 540, 20); body(cv, fr, ['#39424f', '#10141b'], depth=20, sh=False)
    cv.save(); cv.clipPath(RR(-308, -508, 298, 508, 10), True)
    cv.drawColor(col('#0a0e15'))
    if on: glow(cv, -20, -120, 520, '#1d6fb0', .55); glow(cv, 100, 300, 360, '#8a3cc0', .35)
    motherboard(cv, -40, -150, .64)
    cooler(cv, -55, -280, .34, a)
    for k in range(4): ram(cv, 72+k*30, -300, .34, 90)
    gpu(cv, -20, 70, .52, a)
    box(cv, -320, 290, 310, 318, 3, ('#2a313d', '#11151c'), depth=8)
    psu(cv, -110, 420, .42, a)
    ssd(cv, 180, 410, .22)
    for yy in (-420, -200, 20): fan(cv, 262, yy, 88, a+yy, 9, '#5fd8ff' if on else None)
    for c_, pts_ in (('#14171d', [(80, 400), (200, 260), (260, 200), (170, -20)]), ('#14171d', [(60, 430), (260, 330), (290, 40), (240, -40)])): cable(cv, pts_, c_, 12)
    cv.restore()
    gl = RR(-308, -508, 298, 508, 10); cv.save(); cv.clipPath(gl, True)
    for x0, w, al in ((-290, 90, .11), (-150, 30, .08), (130, 150, .05)): cv.drawPath(P([(x0, -520), (x0+w, -520), (x0+w-300, 520), (x0-300, 520)]), pt('#dff2ff', al))
    cv.restore(); cv.drawPath(gl, pt('#8fa4bd', .7, 4))
    for sx in (-322, 312):
        for sy in (-522, 522): screw(cv, sx, sy, 14, sx)
    cv.drawCircle(372, -505, 19, rad((366, -511), 30, ['#ffffff', '#6c7785'])); cv.drawCircle(372, -505, 27, pt('#5fd8ff', .9 if on else .25, 5))
    for dx in (-290, 230): box(cv, dx, 540, dx+70, 570, 8, ('#2a313d', '#0d1015'), depth=10)
    cv.restore()

# ===================== klaviatura va monitor
ROWS = (['Esc', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'Del'], ['`', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '←'], ['Tab', 'Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', ']'],
        ['Caps', 'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', ';', 'Enter'], ['Shift', 'Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '/', 'Shift'])
def key(cv, x0, y0, w, h, c, lit=False, down=False):
    d = 4 if down else 14
    box(cv, x0, y0+14-d, x0+w, y0+h+14-d, 9, ('#ffd768', '#e09a10') if lit else ('#2c333f', '#141820'), '#7a5200' if lit else '#07090d', d)
    rect(cv, x0+7, y0+19-d, x0+w-7, y0+h+4-d, '#ffe9a8' if lit else '#363f4d', .9, 7)
    text(cv, c, x0+w/2, y0+h*.62+14-d, 30 if len(c) == 1 else 19, '#1a1204' if lit else '#dfe8f5', 800)
def keyboard(cv, x, y, s=1., down=None):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    base = RR(-500, -235, 500, 250, 26); body(cv, base, ['#3b4452', '#171c25', '#252c38'], depth=30); brushed(cv, base, 2, 130, .08)
    line(cv, [(-470, 236), (470, 236)], '#5fd8ff', 6); line(cv, [(-470, 236), (470, 236)], '#5fd8ff', 20, .5, 9)
    for r, row in enumerate(ROWS):
        ws = [1.0]*12
        if r >= 3: ws[0] = 1.45 if r == 3 else 1.75; ws[11] = 1.55 if r == 3 else 1.25
        if r == 2: ws[0] = 1.3
        u = (962-11*6)/sum(ws); kx = -481
        for c, w in zip(row, ws):
            glow(cv, kx+w*u/2, -184+r*72, 46, '#5fd8ff', .28)
            key(cv, kx, -218+r*72, w*u, 56, c, c == down, c == down); kx += w*u+6
    for kx, w, c in ((-481, 110, 'Ctrl'), (-365, 90, 'Win'), (-269, 90, 'Alt'), (-173, 380, ''), (213, 82, 'Alt'), (301, 82, 'Fn'), (389, 92, 'Ctrl')): key(cv, kx, 142, w, 56, c)
    cv.restore()
def monitor(cv, x, y, s=1., screen=None, on=True):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawOval(skia.Rect.MakeLTRB(-260, 400, 270, 460), pt('#000000', .6, 0, 20))
    body(cv, P([(-50, 270), (50, 270), (70, 400), (-70, 400)]), ['#aab4c2', '#4a5361', '#8b95a3'], depth=10, sh=False)
    body(cv, P([(-210, 400), (210, 400), (240, 428), (-240, 428)]), ['#cdd5df', '#5a6472'], depth=12, sh=False)
    box(cv, -490, -310, 490, 275, 22, ('#2a313d', '#0e1218'), depth=20, sh=True)
    scr = RR(-466, -286, 466, 238, 8); cv.drawPath(scr, lin((-466, -286), (466, 238), ['#123a7a', '#1c6ab4', '#5a2f8a'] if on else ['#05070a', '#10141b']))
    cv.save(); cv.clipPath(scr, True)
    if screen: screen(cv)
    cv.drawPath(P([(-430, -300), (-260, -300), (-480, 250)]), pt('#ffffff', .08)); cv.restore()
    text(cv, 'ILM', 0, 263, 22, '#c2ccd8', 900); cv.drawCircle(440, 257, 5, pt('#5fd8ff'))
    cv.restore()

# ===================== asboblar: qismni to'smaydi, faqat chetidan ushlaydi
def arm_seg(cv, a, b, w):
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L*w/2, dx/L*w/2
    p = P([(a[0]+nx, a[1]+ny), (b[0]+nx*.8, b[1]+ny*.8), (b[0]-nx*.8, b[1]-ny*.8), (a[0]-nx, a[1]-ny)])
    shadow(cv, p, 30, 18, .35, 16)
    cv.drawPath(p, lin((a[0]+nx, a[1]+ny), (a[0]-nx, a[1]-ny), ['#f6f9fc', '#b9c4d1', '#697484'])); cv.drawPath(p, pt('#1a202a', .9, 2.5))
    line(cv, [(a[0]+nx*.25, a[1]+ny*.25), (b[0]+nx*.2, b[1]+ny*.2)], '#ff9a1e', w*.12)
def joint(cv, x, y, r):
    cv.drawCircle(x+6, y+10, r, pt('#000000', .45, 0, 8))
    cv.drawCircle(x, y, r, rad((x-r*.4, y-r*.45), r*1.8, ['#ffffff', '#8b96a5', '#2a313d'])); cv.drawCircle(x, y, r*.52, pt('#161b23')); screw(cv, x, y, r*.34, .8)
def gripper(cv, xl, xr, y, top, side=1):
    """robot qo'l: xl/xr - qismning chap va o'ng cheti, y - ushlash balandligi, top - qism tepasi"""
    cx = (xl+xr)/2; hy = top-86
    arm_seg(cv, (cx+side*520, hy-430), (cx+side*200, hy-190), 74); arm_seg(cv, (cx+side*200, hy-190), (cx, hy-42), 58)
    joint(cv, cx+side*200, hy-190, 52)
    box(cv, xl-44, hy-10, xr+44, hy+28, 14, ('#e8eef5', '#7d8896'), '#2f3742', 16, sh=True)
    for x in range(int(xl)-10, int(xr)+20, 36): rect(cv, x, hy+2, x+18, hy+16, '#2a313d', .8, 4)
    joint(cv, cx, hy-22, 42)
    for k, x in ((-1, xl), (1, xr)):
        f = P([(x+k*10, hy+20), (x+k*48, hy+20), (x+k*48, y-4), (x+k*26, y+52), (x+k*6, y+52), (x+k*26, y+4), (x+k*24, hy+80)])
        shadow(cv, f, 24, 14, .35); cv.drawPath(f, lin((x+k*6, hy), (x+k*50, y), ['#f2f6fa', '#8a95a4', '#56606e'])); cv.drawPath(f, pt('#161b23', .9, 2.5))
        box(cv, min(x-k*4, x+k*20), y-36, max(x-k*4, x+k*20), y+36, 7, ('#ffb03a', '#d06a08'), '#6a3200', 6); screw(cv, x+k*29, hy+40, 9)
def driver(cv, x, y, ang=-55, L=1.):
    """elektr otvertka: uchi (x,y) da"""
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(L, L)
    line(cv, [(2, 0), (110, 0)], '#3b424c', 15); line(cv, [(2, -3), (108, -3)], '#eef2f7', 5); cv.drawPath(P([(0, 0), (16, -7), (16, 7)]), pt('#dfe5ec'))
    box(cv, 108, -24, 170, 24, 8, ('#eef2f7', '#8b95a3'), depth=10, sh=True)
    box(cv, 166, -40, 420, 40, 26, ('#ff9a1e', '#c25e04'), '#5e2c00', 16, sh=True)
    for i in range(7): rect(cv, 230+i*24, -40, 242+i*24, 40, '#14171d', .85, 5)
    box(cv, 418, -28, 462, 28, 10, ('#2a313d', '#0d1015'), depth=10)
    cv.restore()
def spin_arrow(cv, x, y, r, c='#8dff9a'):
    cv.drawArc(skia.Rect.MakeLTRB(x-r, y-r, x+r, y+r), 200, 250, False, pt(c, 1, 9))
    a = math.radians(450); px, py = x+r*math.cos(a), y+r*math.sin(a); cv.drawPath(P([(px-24, py), (px+6, py-18), (px+6, py+18)]), pt(c))

# ===================== kristall va tranzistor
def die(cv, x, y, s=1., t=0.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = RR(-440, -380, 440, 380, 12); body(cv, p, ['#2a2f52', '#111428', '#2b1f45'], '#05060f', 24, '#b8d0ff', .5)
    g = random.Random(21)
    hues = ('#3f7ad6', '#7a4fd0', '#1f9a9a', '#c06a2a', '#2f9e58')
    for r in range(3):
        for c in range(4):
            x0, y0 = -415+c*210, -355+r*240; h = hues[(r*3+c) % 5]
            rect(cv, x0, y0, x0+195, y0+225, h, .22, 6); cv.drawPath(RR(x0, y0, x0+195, y0+225, 6), pt(h, .9, 2))
            for i in range(14):
                yy = y0+10+i*15
                xx = x0+8
                while xx < x0+180:
                    w = g.uniform(6, 26); rect(cv, xx, yy, min(xx+w, x0+187), yy+9, h, g.uniform(.25, .85)); xx += w+4
            text(cv, ('ЯДРО', 'ЯДРО', 'КЭШ', 'ЯДРО')[c] if r != 1 else 'КЭШ L3', x0+97, y0+125, 34, '#ffffff', 900, out='#0b0d1c', ow=8)
    for i in range(12):
        u = (t*.6+g.random()) % 1; yy = -370+g.uniform(0, 740); glow(cv, -440+880*u, yy, 30, '#bfefff', .9)
    cv.restore()
def iso(cv, x0, y0, w, h, d, top, front, side):
    cv.drawPath(P([(x0, y0), (x0+d, y0-d*.6), (x0+w+d, y0-d*.6), (x0+w, y0)]), lin((x0, y0), (x0+w, y0-d), list(top)))
    cv.drawPath(P([(x0+w, y0), (x0+w+d, y0-d*.6), (x0+w+d, y0+h-d*.6), (x0+w, y0+h)]), pt(side))
    cv.drawPath(P([(x0, y0), (x0+w, y0), (x0+w, y0+h), (x0, y0+h)]), lin((x0, y0), (x0, y0+h), list(front)))
    line(cv, [(x0, y0), (x0+w, y0), (x0+w+d, y0-d*.6)], '#ffffff', 2.5, .55)
def transistor(cv, x, y, s=1., on=True, t=0.):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    shadow(cv, RR(-240, -40, 290, 130, 10), 26, 22)
    iso(cv, -250, 30, 440, 100, 110, ('#7a8598', '#4a5365'), ('#566073', '#2a3140'), '#1c222e')
    for x0, lb in ((-235, 'КИРИШ'), (75, 'ЧИҚИШ')):
        iso(cv, x0, -40, 100, 70, 80, ('#ffe29a', '#c9971a'), ('#d8a82a', '#8a6410'), '#5a400a'); text(cv, lb, x0+50, 6, 25, '#1a1204', 900)
    rect(cv, -135, 6, 75, 30, '#7fe8ff' if on else '#1b2230', .95 if on else 1)
    if on:
        glow(cv, -30, 18, 190, '#5fe8ff', .7)
        for i in range(8): u = (t+i/8) % 1; cv.drawCircle(-135+210*u, 18, 9, pt('#ffffff'))
    iso(cv, -100, -26, 140, 24, 80, ('#eef2f7', '#aab4c2'), ('#cfd7e0', '#7d8896'), '#525c6a')
    iso(cv, -80, -100, 100, 72, 80, ('#ff9a8a', '#c4241c') if not on else ('#9dffb0', '#1f9a4a'), ('#c4241c', '#7d0f0c') if not on else ('#2fbf63', '#14663a'), '#3a1208' if not on else '#0c3f22')
    text(cv, 'ЗАТВОР', -30, -56, 25, '#ffffff', 900)
    cv.restore()
