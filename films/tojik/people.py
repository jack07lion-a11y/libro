"""Qahramonlar: yuzlar (yaqin plan), gavda, ot, qo'l, burgut."""
import math, random
from art import *

SKIN, SKIN_D = '#e3a170', '#a85a45'


class Look:
    def __init__(s, **k):
        s.__dict__.update(dict(skin=SKIN, skin_d=SKIN_D, rim='#ffb84a', hair='#1a1220', coat='#b8142c', coat_d='#6d0a22',
                               beard=None, hat='toqi', age=0))
        s.__dict__.update(k)


HERO = Look()
ROSTAM = Look(beard='long', hat='helm', coat='#8a5a22', coat_d='#4a2c12', hair='#2a1410')
KAYON = Look(beard='curl', hat='crown', coat='#5a1e7a', coat_d='#2e0c48', hair='#241018')
KURUSH = Look(beard='curl', hat='kurush', coat='#1d5f86', coat_d='#0d2f4a')
SINO = Look(beard='short', hat='salla', coat='#166a55', coat_d='#093a32')
BOBO = Look(beard='long', hat='toqi', hair='#d8d2c8', coat='#35506e', coat_d='#1a2a40', age=1)


def head(c, x, y, s, L=HERO, turn=0.0, tilt=0, eyes='open', mouth='set', light=1):
    """Bosh. s = yuz yarim kengligi. turn: -1..1 (chapga/o'ngga), light: yorug'lik tomoni."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    k = s / 100.0; c.scale(k, k)
    f = turn * 34
    rm = (11 * light, -4); sh = (-46 * light, 8)
    # bo'yin
    cel(c, P([(-48, 60), (-56, 190), (60, 190), (52, 60)]), mix(L.skin, L.skin_d, .5), L.skin_d, L.rim, 5, sh=sh, rm=rm)
    # soch orqa
    cel(c, P([(-108, -20), (-104, -95), (0, -138), (104, -95), (108, -20), (96, 34), (70, -10), (-70, -10), (-96, 34)]),
        L.hair, mix(L.hair, INK, .5), L.rim, 5, sh=sh, rm=rm)
    # quloqlar
    for d in (-1, 1):
        cel(c, P([(d * 90 - f * .2, -18), (d * 120 - f * .2, -26), (d * 116 - f * .2, 24), (d * 90 - f * .2, 40)]),
            L.skin, L.skin_d, L.rim, 4.5, sh=sh, rm=rm)
    face = P([(-96, -40), (-96, 20), (-84 + f * .1, 68), (-52 + f * .4, 112), (-22 + f * .7, 130, 1), (26 + f * .7, 130, 1),
              (56 + f * .4, 110), (86 + f * .1, 66), (96, 20), (96, -40), (60, -96), (0, -108), (-60, -96)])
    cel(c, face, L.skin, L.skin_d, L.rim, 6, sh=sh, rm=rm)
    c.save(); c.clipPath(face, doAntiAlias=True)
    c.drawPath(P([(-110, -55), (110, -55), (110, -24), (f, -36), (-110, -24)]), fill(L.skin_d, .75))  # qosh soyasi
    # yonoq suyagi
    brush(c, [(-light * 88, 8), (-light * 58 + f * .4, 42), (-light * 40 + f * .5, 78)], 17, L.skin_d, (.1, .9))
    c.restore()
    # qosh va ko'z
    for d in (-1, 1):
        ex = d * 42 + f
        squint = 1 if eyes == 'open' else .55 if eyes == 'narrow' else .08
        brow = [(ex - d * 30, -30 if eyes != 'narrow' else -20), (ex, -42), (ex + d * 36, -38)]
        brush(c, brow, 17, L.hair if L.age == 0 else '#e8e2d8', (.08, .5))
        if eyes == 'closed' or eyes == 'smile':
            brush(c, [(ex - 24, -8), (ex, -14 if eyes == 'smile' else 0), (ex + 24, -8)], 8, INK)
            continue
        h = 15 * squint
        eye = P([(ex - 27, -8, 1), (ex - 6, -8 - h), (ex + 15, -7 - h * .85), (ex + 27, -10, 1), (ex + 8, -8 + h * .7), (ex - 14, -8 + h * .75)])
        c.drawPath(eye, fill('#f6ece0'))
        c.save(); c.clipPath(eye, doAntiAlias=True)
        c.drawCircle(ex + turn * 6, -10, 13.5, fill('#6a3310'))
        c.drawCircle(ex + turn * 6, -10, 7, fill(INK))
        c.drawCircle(ex + turn * 6 + 5 * light, -15, 3.6, fill('#ffffff'))
        c.drawRect(skia.Rect(ex - 30, -30, ex + 30, -13), fill(INK, .3))
        c.restore()
        brush(c, [(ex - 29, -7), (ex - 6, -9 - h), (ex + 15, -8 - h * .85), (ex + 30, -12)], 8.5, INK, (.2, .2))
        brush(c, [(ex - 12, -6 + h * .9), (ex + 12, -7 + h * .85)], 3, INK)
    # burun
    nx = f * 1.35
    brush(c, [(nx - light * 6, -24), (nx - light * 13, 14), (nx - light * 20, 34), (nx - light * 7, 42)], 7, INK, (.6, .2))
    c.drawPath(P([(nx - light * 6, -20), (nx - light * 26, 34), (nx - light * 2, 40)], smooth=False), fill(L.skin_d, .65))
    brush(c, [(nx - 14, 40), (nx, 47), (nx + 14, 40)], 5.5)
    # og'iz
    mx = f * 1.1
    if mouth == 'shout':
        o = P([(mx - 36, 66), (mx, 58), (mx + 36, 66), (mx + 24, 104), (mx, 114), (mx - 24, 104)])
        c.drawPath(o, fill('#3a0814'))
        c.save(); c.clipPath(o, doAntiAlias=True)
        c.drawRect(skia.Rect(mx - 40, 55, mx + 40, 75), fill('#f4ede2'))
        c.drawCircle(mx, 122, 24, fill('#c2455a')); c.restore()
        c.drawPath(o, stroke(INK, 6))
    else:
        cur = -7 if mouth == 'smile' else 3
        brush(c, [(mx - 34, 74 + cur), (mx - 12, 73), (mx, 76), (mx + 12, 73), (mx + 34, 74 + cur)], 8, INK, (.25, .25))
        brush(c, [(mx - 16, 94), (mx, 98), (mx + 16, 94)], 5, L.skin_d)
    if L.age:
        for d in (-1, 1):
            for i in range(3):
                brush(c, [(d * 72 + f, -6 + i * 9), (d * 90 + f, -10 + i * 14)], 3, L.skin_d)
        for i in range(2):
            brush(c, [(-44 + f, -68 - i * 16), (f, -73 - i * 16), (44 + f, -68 - i * 16)], 3.5, L.skin_d, (.3, .3))
    _beard(c, L, f, sh, rm, mouth)
    _hat(c, L, f, sh, rm)
    c.restore()


def _beard(c, L, f, sh, rm, mouth):
    if not L.beard:
        return
    col = L.hair; hi = mix(col, '#ffffff', .22)
    ln = {'short': 150, 'curl': 225, 'long': 265}[L.beard]
    bd = P([(-97, -4), (-78, 52), (-40 + f, 60), (f, 56), (40 + f, 60), (78, 52), (97, -4), (100, 60), (86, 120),
            (52 + f, ln - 24), (24 + f, ln, 1), (f, ln - 30, 1), (-26 + f, ln - 4, 1), (-58 + f, ln - 34), (-90, 116), (-102, 56)])
    cel(c, bd, col, mix(col, INK, .5), L.rim, 5, sh=sh, rm=rm)
    c.save(); c.clipPath(bd, doAntiAlias=True)
    rnd = random.Random(7)
    if L.beard == 'curl':
        for j in range(7):
            for i in range(-5, 6):
                px, py = i * 22 + f * .5 + (11 if j % 2 else 0), 88 + j * 22
                brush(c, [(px - 9, py), (px, py + 9), (px + 9, py), (px + 2, py - 5), (px - 2, py + 1)], 4, hi, (.2, .5))
    else:
        for i in range(46):
            px = rnd.uniform(-90, 90); py = rnd.uniform(66, ln - 50)
            brush(c, [(px + f * .5, py), (px * 1.04 + f * .5, py + 26), (px * .92 + f * .7, py + 52)], 3.4, hi, (.4, .6))
    c.restore()
    for d in (-1, 1):  # mo'ylov
        cel(c, P([(f * 1.1, 56), (f * 1.1 + d * 30, 52), (f + d * 64, 76), (f + d * 80, 104, 1), (f + d * 40, 80), (f * 1.1, 68)]),
            col, None, None, 4)
    if mouth != 'shout':
        brush(c, [(f * 1.1 - 20, 82), (f * 1.1, 86), (f * 1.1 + 20, 82)], 8)


def _hat(c, L, f, sh, rm):
    f2 = f * .35
    if L.hat == 'toqi':
        for d in (-1, 1):  # chakka sochi
            cel(c, P([(d * 80, -62), (d * 102, -46), (d * 100, 6, 1), (d * 90, -28)]), L.hair, None, None, 3)
        cap = P([(-104 + f2, -60, 1), (-96 + f2, -122), (-52 + f2, -166), (f2, -178), (52 + f2, -166), (96 + f2, -122),
                 (104 + f2, -60, 1), (50 + f2, -76), (f2, -80), (-50 + f2, -76)])
        cel(c, cap, '#16121f', '#05040a', L.rim, 6, sh=sh, rm=rm)
        c.save(); c.clipPath(cap, doAntiAlias=True)
        for px, r, s in ((-60, -28, 27), (4, 0, 31), (68, 30, 27)):
            bodom(c, px + f, -122 + abs(px) * .12, s, r)
        for i in range(-10, 11):
            c.drawCircle(i * 11 + f2, -87 + abs(i) * .9 - 2, 3.6, fill('#f4efe4'))
        c.restore()
        brush(c, [(-104 + f2, -62), (-50 + f2, -79), (f2, -83), (50 + f2, -79), (104 + f2, -62)], 9)
    elif L.hat == 'helm':
        cap = P([(-108, -42, 1), (-100, -120), (-55, -170), (-10, -186), (f2, -250, 1), (14, -186), (55, -170), (100, -120), (108, -42, 1), (f, -68)])
        cel(c, cap, '#b9a27a', '#5d4a34', '#fff0c0', 6, sh=sh, rm=rm)
        # leopard terisi va quloqlar
        band = P([(-112, -44, 1), (-108, -92), (f2, -118), (108, -92), (112, -44, 1), (f, -72)])
        cel(c, band, '#d99b32', '#8a551c', L.rim, 5, sh=sh, rm=rm)
        rnd = random.Random(3)
        c.save(); c.clipPath(band, doAntiAlias=True)
        for i in range(26):
            px, py = -100 + i * 8, -100 + rnd.uniform(0, 36)
            c.drawCircle(px, py, rnd.uniform(4, 8), stroke(INK, 4))
        c.restore()
        for d in (-1, 1):
            cel(c, P([(d * 60, -150), (d * 104, -196, 1), (d * 102, -122)]), '#d99b32', '#8a551c', L.rim, 5, sh=sh)
        c.drawCircle(f, -96, 13, fill('#d4152c')); c.drawCircle(f, -96, 13, stroke(INK, 4))
    elif L.hat == 'crown':
        cel(c, P([(-100, -48), (-104, -100), (f2, -120), (104, -100), (100, -48), (f, -72)]), L.hair, None, L.rim, 5, rm=rm)
        crown(c, f2, -112, 96)
    elif L.hat == 'kurush':
        cel(c, P([(-102, -48, 1), (-112, -168, 1), (f2, -180), (112, -168, 1), (102, -48, 1), (f, -68)]), '#d9a93c', '#8a5a14', '#fff0b0', 6, sh=sh, rm=rm)
        for i in range(-4, 5):
            brush(c, [(i * 24 + f2, -160), (i * 21 + f2, -84)], 6, '#8a5a14')
        cel(c, P([(-106, -52), (-104, -82), (f2, -100), (104, -82), (106, -52), (f, -74)]), '#f2c24a', '#8a5a14', None, 5, sh=sh)
    elif L.hat == 'salla':
        cap = P([(-118, -52), (-134, -112), (-82, -178), (f2, -196), (82, -178), (134, -112), (118, -52), (f, -76)])
        cel(c, cap, '#efe6d2', '#a9977c', L.rim, 6, sh=sh, rm=rm)
        for i in range(5):
            brush(c, [(-124 + i * 8, -66 - i * 24), (f2 - 10, -96 - i * 22), (110 - i * 16, -130 - i * 12)], 6, '#8d7a62', (.3, .3))


# ---------- gavda ----------
def hand(c, x, y, s, ang=0, L=HERO, pose='fist', flip=1, sleeve=True):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s / 100 * flip, s / 100)
    if sleeve:
        cel(c, P([(-190, -52), (-60, -48, 1), (-58, 52, 1), (-190, 70)]), L.coat, L.coat_d, L.rim, 6, sh=(0, -30), rm=(0, 10))
        cel(c, P([(-78, -52, 1), (-48, -50, 1), (-46, 54, 1), (-76, 56, 1)]), '#f2b736', '#9a5a10', None, 5, sh=(0, -20))
    if pose == 'fist':
        cel(c, P([(-58, -40), (-10, -62), (48, -60), (70, -30), (72, 34), (40, 58), (-20, 52), (-58, 38)]), L.skin, L.skin_d, L.rim, 6, sh=(0, -28), rm=(3, 9))
        for i in range(4):
            yy = -54 + i * 28
            cel(c, capsule((22, yy + 4), (70, yy + 10), 15, 14), L.skin, L.skin_d, L.rim, 5, sh=(0, -10), rm=(3, 5))
        cel(c, union([capsule((-30, 28), (20, 34), 22, 17), capsule((20, 34), (52, 14), 17, 13)]), L.skin, L.skin_d, L.rim, 5, sh=(0, -14), rm=(3, 5))
    else:  # ochiq kaft
        parts = [capsule((-55, 0), (15, 0), 40, 46)]
        for i, (ln, yy) in enumerate(((92, -34), (112, -10), (106, 15), (82, 38))):
            parts.append(capsule((5, yy), (ln, yy * 1.15), 15, 11))
        parts.append(capsule((-30, -28), (28, -78), 20, 12))
        cel(c, union(parts), L.skin, L.skin_d, L.rim, 6, sh=(0, -20), rm=(3, 9))
        for yy in (-22, 3, 27):
            brush(c, [(24, yy), (66, yy * 1.12)], 5)
        brush(c, [(-28, -30), (-8, 0), (-14, 30)], 5, L.skin_d)
    c.restore()


def figure(c, x, y, h, L=HERO, pose='stand', turn=0, mouth='set', back=False, sil=None, rim=None, t=0.0):
    """To'liq gavda, (x,y) = oyoq osti, h = bo'y. sil: bir rangli soya siluet."""
    u = h / 100.0
    def Q(a, b): return (x + a * u, y - b * u)
    rim = rim or L.rim
    coat, cd, pants, boot, skin = L.coat, L.coat_d, '#2a2236', '#1a1018', L.skin
    if sil:
        coat = cd = pants = boot = skin = sil
    sh, rm = (-h * .035, h * .012), (h * .009, -h * .004)
    lw = max(2.5, h * .006)
    P_ = dict(stand=(((-7, 50), (-9, 26), (-10, 3)), ((7, 50), (9, 26), (11, 3)), ((-13, 76), (-18, 62), (-17, 48)), ((13, 76), (18, 62), (17, 48))),
              fist=(((-7, 50), (-11, 26), (-14, 3)), ((7, 50), (10, 26), (14, 3)), ((-13, 76), (-18, 62), (-15, 50)), ((13, 76), (25, 88), (22, 104))),
              walk=(((-5, 50), (-14, 28), (-22, 4)), ((5, 50), (15, 30), (15, 4)), ((-10, 74), (-18, 62), (-10, 52)), ((10, 74), (16, 60), (25, 52))),
              heart=(((-7, 50), (-9, 26), (-10, 3)), ((7, 50), (9, 26), (11, 3)), ((-13, 74), (-18, 60), (-18, 47)), ((13, 74), (20, 60), (-1, 67))),
              dance=(((-6, 50), (-10, 27), (-16, 4)), ((7, 50), (15, 33), (10, 16)), ((-12, 76), (-27, 80), (-36, 94)), ((12, 76), (26, 68), (40, 80))),
              mace=(((-7, 50), (-14, 27), (-19, 3)), ((7, 50), (15, 28), (19, 3)), ((-14, 76), (-24, 64), (-22, 52)), ((14, 76), (28, 84), (24, 99))),
              carry=(((-5, 46), (-17, 27), (-18, 4)), ((5, 46), (14, 28), (6, 4)), ((0, 66), (13, 56), (11, 70)), ((8, 66), (21, 58), (17, 73))),
              )[pose]
    lean = 14 if pose == 'carry' else 0
    legL, legR, armL, armR = P_
    for leg in (legL, legR):
        limb(c, [Q(*leg[0]), Q(*leg[1]), Q(*leg[2])], [6.2 * u, 4.8 * u, 3.2 * u], pants, None if sil else '#140e1e', rim, lw, sh=sh, rm=rm)
        fx, fy = leg[2]
        limb(c, [Q(fx, fy + 9), Q(fx, fy), Q(fx + (4.5 if fx >= 0 else -4.5), fy - .8)], [3.9 * u, 3.6 * u, 2.6 * u], boot, None, rim, lw, rm=rm)

    def arm(a):
        limb(c, [Q(*a[0]), Q(*a[1]), Q(*a[2])], [5.2 * u, 4.2 * u, 3.4 * u], coat, cd if not sil else None, rim, lw, sh=sh, rm=rm)
        c.drawCircle(*Q(*a[2]), 3.3 * u, fill(skin)); c.drawCircle(*Q(*a[2]), 3.3 * u, stroke(INK, lw))
    arm(armL)
    # chopon
    fl = math.sin(t * 5) * 2
    body = P([Q(-6 + lean, 81), Q(-15 + lean, 77), Q(-11 + lean * .6, 62), Q(-9, 52), Q(-14 - fl, 30), Q(-4, 33, ), Q(0, 45),
              Q(4, 33), Q(14 + fl, 29), Q(9, 52), Q(11 + lean * .6, 62), Q(15 + lean, 77), Q(6 + lean, 81)])
    cel(c, body, coat, None if sil else cd, rim, lw, sh=(sh[0] * 1.8, 0), rm=rm)
    if not sil and not back:
        brush(c, [Q(-5 + lean, 81), Q(1 + lean * .5, 63), Q(0, 45)], 2.6 * u, '#f2b736')
        brush(c, [Q(5 + lean, 81), Q(1 + lean * .5, 63)], 2.6 * u, '#f2b736')
        limb(c, [Q(-9.5, 52), Q(9.5, 52)], [2.2 * u, 2.2 * u], '#f2b736', '#9a5a10', None, lw * .7)
        for k in range(3):
            bodom(c, *Q(-7 + k * 7, 38 - (k % 2) * 2), 2.6 * u, -20 + 20 * k, '#f2b736')
    arm(armR)
    hx, hy = Q(lean * 1.15, 89.5)
    if sil:
        c.drawCircle(hx, hy, 6.3 * u, fill(sil)); c.drawCircle(hx + 1.6 * u, hy - 1.2 * u, 6.3 * u, stroke(rim, lw * .7, .8))
        c.drawCircle(hx, hy, 6.1 * u, fill(sil))
        c.drawPath(P([(hx - 6.5 * u, hy - 3 * u), (hx - 4 * u, hy - 9 * u), (hx + 4 * u, hy - 9 * u), (hx + 6.5 * u, hy - 3 * u)]), fill(sil))
    elif back:
        cel(c, capsule((hx, hy + 2 * u), (hx, hy - u), 5.6 * u, 6.4 * u), L.hair, None, rim, lw, rm=rm)
        cel(c, P([(hx - 7 * u, hy - 3 * u), (hx - 5 * u, hy - 9.5 * u), (hx, hy - 10.5 * u), (hx + 5 * u, hy - 9.5 * u), (hx + 7 * u, hy - 3 * u), (hx, hy - 4.5 * u)]), '#16121f', None, rim, lw, rm=rm)
        for k in (-1, 0, 1):
            bodom(c, hx + k * 3.8 * u, hy - 6.6 * u, 1.9 * u, k * 30)
    else:
        head(c, hx, hy, 6 * u, L, turn, mouth=mouth)
    return Q(*armR[2])


def mace(c, x, y, ang, s):
    """Gurzi: ho'kiz boshli to'qmoq (Rustam quroli)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s / 100, s / 100)
    cel(c, capsule((0, 110), (0, -220), 17, 15), '#6b3f22', '#33190c', '#ffb84a', 6, sh=(-14, 0))
    for yy in (100, 55, 10, -190):
        cel(c, capsule((-19, yy), (19, yy), 9, 9), '#f2b736', '#8a5a14', None, 4, sh=(0, -6))
    for d in (-1, 1):
        cel(c, P([(d * 46, -282), (d * 116, -296), (d * 124, -368, 1), (d * 90, -318), (d * 40, -312)]), '#efe0b8', '#8d7450', '#fff6d8', 6, sh=(-10, -12))
    hd = P([(-70, -300), (-48, -346), (0, -358), (48, -346), (70, -300), (44, -240), (30, -196), (0, -186), (-30, -196), (-44, -240)])
    cel(c, hd, '#c9ced8', '#59607a', '#ffdfa0', 7, sh=(-36, 8), halftone=True)
    for d in (-1, 1):
        c.drawPath(P([(d * 16, -286), (d * 50, -298, 1), (d * 38, -270)]), fill(INK))
        c.drawCircle(d * 34, -283, 6, fill('#ff5a36'))
        c.drawOval(skia.Rect(d * 14 - 7, -214, d * 14 + 7, -204), fill(INK))
    brush(c, [(-30, -240), (0, -232), (30, -240)], 6)
    brush(c, [(0, -354), (0, -300)], 7)
    c.restore()


def horse_head(c, x, y, s, flip=1, col='#a8431c', rim='#ffb84a', t=0.0):
    c.save(); c.translate(x, y); c.scale(s / 100 * flip, s / 100)
    d = mix(col, INK, .5)
    neck = P([(-210, 330), (-150, 90), (-80, -60), (10, -120), (80, -90), (60, 40), (110, 150), (120, 330)])
    cel(c, neck, col, d, rim, 6, sh=(-60, 10), halftone=True)
    hd = P([(0, -130), (70, -150), (130, -96), (190, -10), (268, 74), (282, 128), (246, 158), (196, 142), (140, 104), (70, 70), (20, 0)])
    cel(c, hd, col, d, rim, 6, sh=(-30, -30))
    for dx in (0, 52):
        cel(c, P([(14 + dx, -122), (28 + dx, -222, 1), (66 + dx, -134)]), col, d, rim, 6, sh=(-20, 0))
    c.drawPath(P([(72, -70, 1), (100, -78), (122, -56, 1), (98, -48)]), fill('#fff0d0'))
    c.drawCircle(102, -62, 11, fill(INK)); c.drawCircle(106, -66, 3.5, fill('#fff'))
    brush(c, [(60, -86), (100, -96), (134, -66)], 11)
    c.drawOval(skia.Rect(230, 90, 254, 116), fill(INK))
    brush(c, [(282, 130), (230, 130), (196, 118)], 8)
    brush(c, [(72, 70), (60, 10), (90, -30)], 8, d)
    for i in range(8):  # yol
        px, py = 20 - i * 27, -130 + i * 40
        wav = math.sin(t * 6 + i) * 22
        cel(c, P([(px + 24, py - 6), (px - 30, py - 26), (px - 130 - i * 6, py + 16 + wav), (px - 200, py + 70 + wav, 1),
                  (px - 110, py + 48), (px - 20, py + 46), (px + 6, py + 40)]), '#2a1014', '#0e0508', rim, 4, sh=(0, -20), rm=(4, 8))
    for a, b in (((130, -30), (210, 130)), ((60, -110), (248, 122))):  # yugan
        brush(c, [a, ((a[0] + b[0]) / 2 + 8, (a[1] + b[1]) / 2 - 8), b], 12, '#f2b736')
    c.restore()


def horseman(c, x, y, s, col=INK, rim='#ffb84a'):
    """Chopayotgan otliq silueti."""
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100)
    parts = [capsule((-95, -130), (80, -140), 52, 48), capsule((70, -150), (138, -232), 36, 17),
             capsule((138, -232), (196, -196), 20, 11),
             capsule((70, -125), (150, -80), 24, 11), capsule((150, -80), (135, -15), 11, 8),
             capsule((55, -115), (105, -60), 22, 10), capsule((105, -60), (168, -55), 10, 7),
             capsule((-95, -125), (-150, -75), 30, 12), capsule((-150, -75), (-215, -42), 11, 7),
             capsule((-80, -110), (-100, -50), 24, 11), capsule((-100, -50), (-150, 0), 10, 8),
             capsule((-5, -175), (12, -268), 28, 30), capsule((14, -310), (16, -312), 23, 23),
             capsule((0, -180), (38, -120), 17, 9), capsule((20, -255), (85, -220), 14, 8), capsule((85, -220), (128, -225), 8, 7)]
    path = union(parts)
    for q in (P([(-132, -150), (-215, -190), (-300, -130), (-228, -138), (-260, -88), (-140, -120)]),
              P([(-10, -275), (-80, -285), (-190, -235), (-120, -235), (-150, -190), (-5, -215)]),
              P([(100, -245), (70, -290), (130, -262)]), P([(150, -240), (158, -268), (172, -235)]),
              P([(-6, -322), (14, -370, 1), (36, -322)])):
        path = union([path, q])
    path = union([path, capsule((52, -40), (190, -395), 4, 4), P([(178, -380), (203, -440, 1), (206, -378)])])
    cel(c, path, col, None, rim, 4, rm=(7, -7))
    c.restore()


def eagle(c, x, y, s, flap=0.0, col='#2a1a18', rim='#ffb84a'):
    c.save(); c.translate(x, y); c.scale(s / 100, s / 100)
    for d in (-1, 1):
        pts = [(d * 14, -10), (d * 110, -70 - flap * 40), (d * 230, -74 - flap * 70), (d * 330, -44 - flap * 100, 1)]
        for i in range(6):
            bx = d * (300 - i * 46)
            pts += [(bx, 0 - flap * (80 - i * 13)), (bx - d * 34, -4 - flap * (70 - i * 12) + 2, 1)]
        pts += [(d * 14, 34)]
        cel(c, P(pts), col, None, rim, 4, rm=(0, -9))
        for i in range(6):
            brush(c, [(d * (60 + i * 40), -34 - flap * i * 10), (d * (50 + i * 40), 4 - flap * i * 9)], 5, mix(col, '#ffffff', .2))
    cel(c, P([(-26, -20), (0, -34), (26, -20), (20, 50), (46, 104, 1), (0, 86), (-46, 104, 1), (-20, 50)]), col, None, rim, 4, rm=(6, -4))
    cel(c, P([(-18, -28), (-14, -66), (4, -76), (20, -62), (18, -28)]), '#efe6d2', '#a9977c', rim, 4, sh=(-10, 0))
    cel(c, P([(14, -62), (42, -52), (38, -34, 1), (30, -46), (14, -44)]), '#f2b736', None, None, 3)
    c.drawCircle(6, -58, 4.5, fill(INK))
    c.restore()
