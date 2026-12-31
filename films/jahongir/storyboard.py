"""Jahongir multfilmi storibordi: 8 kadr, hammasi koddan (SVG). python3 storyboard.py && node render.js"""
import math, random, pathlib

OUT = pathlib.Path(__file__).parent / "storyboard"
OUT.mkdir(exist_ok=True)
INK = "#1d1a2b"


def P(d, fill="none", stroke=INK, w=5, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def C(x, y, r, fill, stroke=INK, w=5, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def E(x, y, rx, ry, fill, stroke=INK, w=5, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def R(x, y, w_, h, fill, rx=0, stroke=INK, w=5, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def T(x, y, s, size, fill="#fff", stroke=INK, sw=0, anchor="middle", extra=""):
    o = f'stroke="{stroke}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round"' if sw else ""
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-weight="bold" font-size="{size}" text-anchor="{anchor}" fill="{fill}" {o} {extra}>{s}</text>'


def limb(pts, color, width):
    d = "M%s,%s " % pts[0] + ("Q%s,%s %s,%s" % (*pts[1], *pts[2]))
    return P(d, stroke=INK, w=width + 10) + P(d, stroke=color, w=width)


# ---------------- qahramonlar ----------------
STYLE = {
    "j": dict(skin="#d99a6c", shade="#b9774f", top="#f7f5f0", pants="#2b3142", shoe="#e8e4dc", hair="#171217"),
    "m": dict(skin="#efbd98", shade="#cf9470", top="#f7f9fc", pants="#20242f", shoe="#ff5d8f", hair="#5a3a22"),
    "r": dict(skin="#d99f74", shade="#b77b52", top="#c8202f", pants="#a5101f", shoe="#f6c945", hair="#14101a"),
}


def hand(x, y, skin, kind="open", ang=0):
    if kind == "point":  # kameraga barmoq
        return (C(x, y, 34, skin) + C(x, y + 4, 17, skin, w=5) + P(f"M{x-22},{y+16} q22,16 44,0", w=4))
    if kind == "fist":
        return C(x, y, 24, skin) + P(f"M{x-12},{y-6} h22 M{x-12},{y+6} h22", w=4)
    f = "".join(limb([(x, y), (x + dx / 2, y + dy / 2), (x + dx, y + dy)], skin, 10)
                for dx, dy in ((-24, -26), (-8, -35), (10, -35), (26, -22)))
    return f'<g transform="rotate({ang} {x} {y})">{f}{C(x, y, 22, skin)}</g>'


def face(who, mood, look, talk=None, blink=False):
    s = STYLE[who]
    lx, ly = look
    o = ""
    # quloqlar
    for sx in (-1, 1):
        o += E(sx * 84, -462, 17, 25, s["skin"]) + P(f"M{sx*82},-473 q{sx*11},10 0,22", w=3, stroke=s["shade"])
    if who == "j":
        head = "M-82,-505 C-86,-575 86,-575 82,-505 C86,-455 72,-405 38,-383 Q0,-366 -38,-383 C-72,-405 -86,-455 -82,-505 Z"
    elif who == "m":
        head = "M-80,-505 C-84,-575 84,-575 80,-505 C82,-450 70,-405 34,-378 Q0,-362 -34,-378 C-70,-405 -82,-450 -80,-505 Z"
    else:
        head = "M-80,-508 C-84,-578 84,-578 80,-508 C84,-455 68,-412 40,-386 L18,-372 Q0,-368 -18,-372 L-40,-386 C-68,-412 -84,-455 -80,-508 Z"
    o += P(head, s["skin"])
    if who == "m":  # soqol
        o += P("M-77,-462 C-72,-420 -58,-396 -34,-378 Q0,-360 34,-378 C58,-396 72,-420 77,-462 C62,-430 46,-428 28,-432 Q0,-446 -28,-432 C-46,-428 -62,-430 -77,-462 Z", "#8a5232", w=3)
    if who == "j":  # yonoq qizilligi
        o += E(-50, -432, 18, 10, "#d9705a", w=0, extra='opacity=".45"') + E(50, -432, 18, 10, "#d9705a", w=0, extra='opacity=".45"')
    # ko'zlar
    wide = 1.3 if mood == "wow" else 1.0
    for sx in (-1, 1):
        x = sx * 33
        if blink and mood not in ("happy", "laugh"):
            o += P(f"M{x-18},-470 q18,8 36,0", w=6)
        elif mood in ("happy", "laugh"):
            o += P(f"M{x-19},-466 q19,-20 38,0", w=7)
        else:
            o += E(x, -470, 18, (12 if who == "j" else 14) * wide, "#fff", w=4)
            o += C(x + lx, -469 + ly, 8.5, "#3a2012", w=0) + C(x + lx + 3, -473 + ly, 3, "#fff", w=0)
            if mood == "sad":
                o += P(f"M{x-19},-482 q19,{-2} 38,{6 if sx<0 else -6}", w=5)
    # qoshlar
    lift = {"wow": -14, "laugh": -6}.get(mood, 0)
    tilt = {"sad": -10, "think": 6, "proud": 4}.get(mood, 0)
    bw = 11 if who == "j" else 9
    for sx in (-1, 1):
        t = tilt if not (mood == "think" and sx > 0) else -12
        o += P(f"M{sx*56},{-496+lift+max(t,-2)} Q{sx*36},{-508+lift} {sx*13},{-495+lift+t}", w=bw, stroke=s["hair"])
    # burun
    o += P("M-4,-466 C-6,-448 -18,-436 -12,-428 Q0,-420 13,-428", s["skin"], w=4)
    # og'iz
    if talk is not None and talk > .12:  # ovozga mos og'iz
        o += E(0, -401, 17 + 6 * talk, 5 + 17 * talk, "#5b1d24", w=4)
        o += P(f"M-14,{-404-12*talk:.1f} q14,-4 28,0", w=5, stroke="#fff")
    elif talk is not None and mood == "talk":
        o += P("M-24,-406 Q0,-390 24,-406", w=6)
    elif mood in ("wow",):
        o += E(0, -400, 17, 22, "#5b1d24")
    elif mood in ("laugh", "happy", "talk"):
        o += P("M-33,-412 Q0,-404 33,-412 Q24,-381 0,-380 Q-24,-381 -33,-412 Z", "#5b1d24", w=4)
        o += P("M-27,-409 Q0,-403 27,-409 L24,-402 Q0,-396 -24,-402 Z", "#fff", w=0, stroke="none")
    elif mood == "sad":
        o += P("M-24,-397 Q0,-416 24,-397", w=6)
    elif mood == "proud":
        o += P("M-25,-405 Q4,-394 29,-414", w=6)
    else:
        o += P("M-22,-403 Q0,-408 22,-403", w=6) + P("M-13,-392 q13,5 26,0", w=4, stroke=s["shade"])
    # soch
    h = s["hair"]
    if who == "j":
        o += P("M-85,-488 C-100,-566 -56,-590 -20,-584 Q-8,-598 8,-585 Q28,-598 40,-580 C78,-578 100,-548 85,-488 Q78,-520 66,-530 Q52,-522 40,-535 Q26,-524 10,-537 Q-4,-526 -20,-537 Q-34,-526 -48,-532 Q-62,-524 -68,-528 Q-78,-515 -85,-488 Z", h)
        o += P("M-50,-562 q30,-16 62,-10 M22,-556 q22,0 40,14", w=4, stroke="#4a3d46")
    elif who == "m":
        o += P("M-82,-482 C-100,-568 -54,-590 -18,-582 C10,-606 66,-592 78,-570 C98,-550 92,-515 82,-482 Q76,-525 58,-537 C30,-522 -10,-552 -56,-528 Q-74,-515 -82,-482 Z", h)
        o += P("M-30,-566 C0,-584 40,-578 66,-560", w=4, stroke="#8d6238")
    else:
        o += P("M-80,-488 C-86,-540 -74,-556 -66,-560 L66,-560 C74,-556 86,-540 80,-488 Q70,-530 55,-532 L-55,-532 Q-70,-530 -80,-488 Z", h)
        for i in range(-4, 5):
            o += C(i * 15, -562 - 12 * math.cos(i / 3) - (i % 2) * 5, 14, h, w=3)
        o += P("M-44,-570 q8,-8 16,0 M-6,-582 q8,-8 16,0 M30,-573 q8,-8 16,0", w=3, stroke="#5d5470")
    return o


def person(who, x, y, k=1.0, mood="calm", look=(0, 0), tilt=0,
           la=((-78, -350), (-118, -280), (-112, -195)), ra=((78, -350), (118, -280), (112, -195)),
           lh="open", rh="open", legs=((-42, -10), (42, -10)), flip=False, talk=None, blink=False):
    s = STYLE[who]
    o = ""
    for sx, foot in zip((-1, 1), legs):
        knee = ((sx * 36 + foot[0]) / 2 + sx * 8, (-200 + foot[1]) / 2)
        o += limb([(sx * 36, -205), knee, foot], s["pants"], 46)
        o += E(foot[0] + sx * 12, foot[1] + 3, 40, 21, s["shoe"])
    o += P("M-34,-385 L34,-385 L30,-355 L-30,-355 Z", s["shade"], w=4)
    torso = "M-72,-362 Q0,-382 72,-362 Q84,-300 68,-190 Q0,-176 -68,-190 Q-84,-300 -72,-362 Z"
    o += P(torso, s["top"])
    if who == "j":
        o += T(0, -252, "92", 62, "#23202c")
        for sx in (-1, 1):  # qora kurtka
            o += P(f"M{sx*34},-371 Q{sx*68},-372 {sx*78},-358 Q{sx*92},-290 {sx*76},-188 L{sx*38},-182 Q{sx*50},-260 {sx*30},-330 Z", "#20222e")
            o += P(f"M{sx*34},-371 l{sx*18},40 {sx*-22},6", "#333647", w=4)
        sleeve = "#20222e"
    elif who == "m":
        for i in (-40, 0, 40):
            o += P(f"M{i-10},-367 L{i+10},-367 L{i+9},-187 L{i-9},-187 Z", "#6cc4f0", w=0, stroke="none")
        o += P(torso, w=5) + T(0, -238, "10", 66, "#171520", "#fff", 6)
        o += P("M-30,-370 Q0,-345 30,-370", w=8, stroke="#6cc4f0")
        sleeve = "#f7f9fc"
    else:
        o += T(0, -238, "7", 82, "#fff", INK, 5)
        o += P("M-30,-370 L0,-340 L30,-370", w=9, stroke="#1f8a6d")
        sleeve = s["top"]
    for sx, arm, hk in ((-1, la, lh), (1, ra, rh)):
        o += limb(list(arm), sleeve, 36)
        hx, hy = arm[2]
        o += hand(hx, hy, s["skin"], hk, sx * 150 if hy > -260 else sx * 15)
    o += f'<g transform="rotate({tilt} 0 -385)">{face(who, mood, look, talk, blink)}</g>'
    return f'<g transform="translate({x} {y}) scale({-k if flip else k} {k})">{o}</g>'


# ---------------- buyumlar ----------------
def shadow(x, y, rx):
    return E(x, y, rx, rx * .18, "#000", w=0, extra='opacity=".22"')


def ball(x, y, r, gold=False, flat=False):
    g = f'<g transform="translate({x} {y}) scale(1 {0.6 if flat else 1})">'
    g += C(0, 0, r, "url(#gold)" if gold else "#f4f1ea")
    spot = "#a8740c" if gold else INK
    pent = lambda cx, cy, q: P("M" + " L".join(f"{cx+q*math.sin(a*2*math.pi/5):.1f},{cy-q*math.cos(a*2*math.pi/5):.1f}" for a in range(5)) + "Z", spot, w=2)
    g += pent(0, 0, r * .34)
    for a in range(5):
        an = a * 2 * math.pi / 5
        g += P(f"M{.34*r*math.sin(an):.1f},{-.34*r*math.cos(an):.1f} L{r*.95*math.sin(an):.1f},{-r*.95*math.cos(an):.1f}", w=3, stroke=spot)
    if gold:
        g += P(f"M{-r*.62},{-r*.35} Q{-r*.35},{-r*.72} {r*.1},{-r*.72}", stroke="#fff", w=r * .1)
    return g + "</g>"


def sparkle(x, y, r, c="#fff7b0"):
    return P(f"M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r}Z", c, w=2, stroke="#e8a41c")


def bill(x, y, a, k=1):
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({k})">' + R(-38, -20, 76, 40, "#76c979", 5, w=4)
            + C(0, 0, 13, "#b9ebb4", w=3) + T(0, 7, "$", 20, "#1d5b2c") + "</g>")


def tree(x, y, k=1):
    o = R(-13, -110, 26, 110, "#8a5a36", 8)
    for cx, cy, r in ((-42, -135, 48), (42, -135, 48), (0, -180, 62), (0, -125, 50)):
        o += C(cx, cy, r, "#3fae57")
    o += C(-14, -198, 16, "#77d27a", w=0) + C(26, -160, 10, "#77d27a", w=0)
    return f'<g transform="translate({x} {y}) scale({k})">{o}</g>'


def trash(x, y, seed):
    r = random.Random(seed)
    o = ""
    for _ in range(4):
        cx, cy = x + r.randint(-45, 45), y + r.randint(-14, 14)
        kind = r.randrange(3)
        if kind == 0:
            o += f'<g transform="rotate({r.randint(-70,70)} {cx} {cy})">' + R(cx - 11, cy - 30, 22, 52, "#9fd7e8", 8, w=4) + R(cx - 6, cy - 40, 12, 10, "#e85d4a", 2, w=3) + "</g>"
        elif kind == 1:
            o += P(f"M{cx-20},{cy} l8,-19 16,5 14,-9 6,21 -18,10 Z", "#e9e2d0", w=4)
        else:
            o += f'<g transform="rotate({r.randint(-90,90)} {cx} {cy})">' + R(cx - 14, cy - 17, 28, 34, "#d9534f", 5, w=4) + "</g>"
    return o


def background(state):
    """state: dirty | field | night"""
    sky = {"dirty": ("#d9c6a0", "#eadfc4"), "field": ("#48b3f2", "#c9efff"), "clean": ("#7cc9f5", "#e3f6ff")}[state]
    o = f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient>'
    o += R(0, 0, 720, 1280, "url(#sky)", w=0)
    o += C(600, 250, 62, "#ffd85a" if state != "dirty" else "#f3d9a0", w=0)
    o += P("M0,640 L130,470 L230,570 L370,420 L520,590 L620,500 L720,580 V800 H0Z", "#a9a3c4" if state == "dirty" else "#8fb3d9", w=0, stroke="none")
    wall = ["#d9b48a", "#c99f7c", "#e0c29a"] if state == "dirty" else ["#ffd9a0", "#ffb59b", "#fff0c2"]
    for i, (x, w_, h) in enumerate(((-20, 230, 190), (220, 270, 150), (500, 250, 210))):
        y = 760 - h
        o += R(x, y, w_, h, wall[i]) + P(f"M{x-14},{y} L{x+w_/2},{y-78} L{x+w_+14},{y} Z", "#a8503c" if state == "dirty" else "#e2553f")
        for wx in (x + 35, x + w_ - 90):
            o += R(wx, y + 45, 55, 66, "#5a7fa8", 6) + P(f"M{wx+27},{y+45} v66 M{wx},{y+78} h55", w=4)
    ground = {"dirty": "#b99a6b", "field": "#4fbf52", "clean": "#cfae78"}[state]
    o += R(0, 760, 720, 520, ground, w=0) + P("M0,760 H720", w=5)
    if state == "field":
        for i in range(0, 6):
            o += R(0, 790 + i * 90, 720, 45, "#46ad49", w=0)
        o += E(360, 1010, 170, 70, "none", "#fff", 6) + P("M0,1010 H720", stroke="#fff", w=6)
        o += P("M190,760 V650 H530 V760", stroke="#fff", w=14)
        for x in range(210, 530, 36):
            o += P(f"M{x},655 V758", stroke="#fff", w=2)
    elif state == "dirty":
        o += P("M60,900 l50,25 -20,40 60,30 M520,830 l-30,35 45,20 M330,1180 l60,-30 30,45", stroke="#7d6440", w=5)
    return o


def bubble(x, y, lines, tail, who=""):
    wmax = max(len(l) for l in lines) * 22 + 60
    h = len(lines) * 46 + 36
    x0 = max(18, min(x - wmax / 2, 702 - wmax))
    tx, ty = tail
    o = P(f"M{tx},{ty} L{x-28},{y+h-6} L{x+22},{y+h-6} Z", "#fff")
    o += R(x0, y, wmax, h, "#fff", 30) + P(f"M{x-24},{y+h-2} L{x+18},{y+h-2}", stroke="#fff", w=7)
    for i, l in enumerate(lines):
        o += T(x0 + wmax / 2, y + 50 + i * 46, l, 34, INK)
    return o


def frame(n, time, title, body, note):
    o = f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280" viewBox="0 0 720 1280">'
    o += ('<defs><radialGradient id="gold" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff6b8"/>'
          '<stop offset=".5" stop-color="#f7c331"/><stop offset="1" stop-color="#b9780d"/></radialGradient></defs>')
    o += body
    o += R(20, 20, 290, 62, INK, 31, w=0) + T(165, 61, f"{n} · {time}", 30)
    o += R(540, 28, 160, 46, "#fff", 23, w=4) + T(620, 60, "multfilm", 25, INK)
    o += R(0, 1186, 720, 94, INK, w=0) + T(360, 1222, title, 29, "#ffd85a") + T(360, 1260, note, 23)
    (OUT / f"{n}.svg").write_text(o + "</svg>", encoding="utf-8")


POINT = ((-78, -350), (-20, -270), (30, -300))
UP_L, UP_R = ((-72, -350), (-170, -390), (-175, -490)), ((72, -350), (170, -390), (175, -490))

# 1. Chiqindili mahalla
b = background("dirty")
for i, (x, y) in enumerate(((90, 880), (600, 850), (150, 1110), (610, 1090), (390, 830), (300, 1140))):
    b += trash(x, y, i)
b += shadow(350, 1100, 150) + person("j", 350, 1095, 1.18, "sad", (3, 6), tilt=7) + ball(525, 1085, 52, flat=True)
b += bubble(360, 200, ["Endi qayerda", "o'ynaymiz?"], (370, 390))
frame(1, "0–5 s", "Mahalla chiqindiga to'lgan", b, "Kamera sekin yaqinlashadi · shamol, qog'oz shitiri")

# 2. Messi tushadi
b = background("dirty")
for i, (x, y) in enumerate(((80, 1120), (650, 860))):
    b += trash(x, y, i + 9)
for i in range(22):
    r = random.Random(i)
    b += bill(r.randint(30, 690), r.randint(400, 800), r.randint(-60, 60), r.uniform(.6, 1.1))
b += shadow(520, 1105, 120) + person("m", 500, 1090, 1.02, "laugh",
                                     la=((-72, -350), (-130, -290), (-150, -230)), ra=((72, -350), (135, -330), (120, -430)), lh="fist")
b += f'<g transform="translate(345 868) rotate(-6)">' + P("M-70,-45 v-22 q0,-14 16,-14 h30 q16,0 16,14 v22", w=12) + R(-105, -45, 180, 115, "#8b5a2b", 14) + R(-88, -62, 146, 30, "#76c979", 4) + T(-15, 30, "$1 000 000", 27, "#ffe27a") + "</g>"
b += shadow(160, 1150, 110) + person("j", 165, 1145, .9, "wow", (8, -4), la=((-78, -350), (-150, -330), (-120, -440)), ra=((78, -350), (150, -330), (120, -440)))
b += bubble(440, 135, ["Jahongir! Mana senga", "bir million dollar!"], (505, 480))
frame(2, "5–11 s", "Messi osmondan tushadi", b, "GUM! chang ko'tariladi, pullar uchadi")

# 3. Ronaldo va oltin to'p
b = background("dirty")
b += P("M360,520 " + " ".join(f"L{360+900*math.cos(a*math.pi/12):.0f},{520+900*math.sin(a*math.pi/12):.0f} L{360+900*math.cos((a+.5)*math.pi/12):.0f},{520+900*math.sin((a+.5)*math.pi/12):.0f} L360,520" for a in range(24)), "#ffd85a", "none", 0, 'opacity=".45"')
b += shadow(360, 1120, 120) + person("r", 360, 990, 1.25, "laugh", la=((-72, -350), (-155, -300), (-170, -210)),
                                     ra=((72, -350), (170, -370), (150, -500)), lh="fist", legs=((-85, -30), (90, -55)))
b += C(548, 345, 110, "#fff6b8", w=0, extra='opacity=".5"') + ball(550, 320, 78, gold=True)
for x, y, r in ((440, 250, 24), (650, 240, 34), (670, 410, 20), (455, 420, 16)):
    b += sparkle(x, y, r)
b += T(170, 600, "SIUUU!", 72, "#fff", INK, 14, extra='transform="rotate(-14 170 600)"')
b += bubble(280, 100, ["Bu esa", "oltin to'p!"], (330, 245))
frame(3, "11–16 s", "Ronaldo sakrab keladi", b, "Pastdan olingan kadr · yorug' nurlar, jarang")

# 4. Tanlov
b = R(0, 0, 720, 1280, "#2a2350", w=0)
b += T(360, 190, "SEN TANLA!", 80, "#ffd85a", "#000", 10)
for x, col, lab, letter in ((35, "#ff8a3d", "MASHINA", "A"), (375, "#35b85a", "MAYDON", "B")):
    b += R(x, 250, 310, 420, col, 34, "#fff", 9) + T(x + 155, 335, letter, 64, "#fff", INK, 8) + T(x + 155, 635, lab, 40, "#fff", INK, 8)
b += P("M70,520 q10,-60 60,-62 l30,-48 h80 l42,50 q45,6 50,60 Z", "url(#gold)") + P("M170,422 h62 l30,36 h-112Z", "#bfe6ff") + C(130, 525, 35, INK) + C(130, 525, 14, "#ccc") + C(265, 525, 35, INK) + C(265, 525, 14, "#ccc")
b += R(400, 400, 260, 160, "#4fbf52", 10, "#fff", 6) + P("M530,400 v160", stroke="#fff", w=5) + C(530, 480, 35, "none", "#fff", 5) + ball(600, 530, 28) + tree(420, 555, .45)
b += person("j", 230, 1215, .84, "talk", ra=((78, -350), (150, -250), (175, -345)), rh="point", la=((-78, -350), (-130, -270), (-95, -200)))
b += bubble(520, 735, ["Sen qaysini", "tanlarding?"], (330, 850))
frame(4, "16–21 s", "Interaktiv: tomoshabin tanlaydi", b, "Video to'xtagandek bo'ladi · soat: tik-tak")

# 5. 3-2-1
b = R(0, 0, 720, 1280, "#2a2350", w=0)
b += C(360, 300, 150, "#ffd85a", "#fff", 12) + T(360, 365, "3", 190, INK)
b += T(130, 320, "2", 90, "#8d84c4") + T(600, 320, "1", 90, "#8d84c4")
b += person("j", 360, 1590, 1.7, "think", (8, -6), tilt=-6, ra=((78, -350), (130, -270), (45, -368)), rh="fist")
b += bubble(360, 475, ["Uch… ikki… bir!"], (360, 590))
frame(5, "21–24 s", "Jahongir o'ylaydi", b, "Yuz yaqindan · yurak urishi · keyin: MAYDON!")

# 6. Hashar
b = background("clean")
b += tree(70, 800, .9)
for i, (x, y) in enumerate(((620, 1140), (90, 1150))):
    b += trash(x, y, i + 20)
bag = lambda x, y: P(f"M{x-55},{y} q-20,-85 45,-105 l-12,-22 h44 l-12,22 q65,20 45,105 Z", "#2f3340")
b += shadow(190, 990, 90) + person("m", 185, 985, .78, "happy", tilt=8, ra=((72, -350), (150, -250), (165, -130)), rh="fist") + bag(330, 985)
b += shadow(540, 980, 90) + person("r", 545, 975, .78, "talk", (-7, 3), la=((-72, -350), (-160, -270), (-150, -140)), lh="fist") + bag(660, 985)
b += shadow(360, 1160, 110) + person("j", 355, 1150, .95, "laugh", ra=((78, -350), (170, -300), (190, -230)), la=((-78, -350), (-165, -300), (-185, -380)), rh="fist", lh="fist")
b += bag(580, 1150)
b += bubble(250, 270, ["Birga qilsak,", "tez bitadi!"], (200, 500))
frame(6, "24–29 s", "Hamma hashar qiladi", b, "Tez montaj · shox-shox supurgi, kulgi")

# 7. Maydon yashnaydi
b = background("field")
b += tree(80, 830, 1.1) + tree(650, 830, 1.1)
b += shadow(240, 1070, 100) + person("m", 225, 1060, .85, "happy", tilt=8, ra=((72, -350), (140, -240), (175, -130)), la=((-72, -350), (-40, -200), (130, -120)))
b += E(445, 1070, 80, 24, "#8a5a36") + P("M445,1062 v-90", stroke="#6b4a2a", w=12) + "".join(E(445 + dx, y, 34, 17, "#59c85f") for dx, y in ((-30, 990), (30, 975), (0, 945)))
b += shadow(580, 1150, 90) + person("j", 590, 1140, .82, "laugh", la=((-78, -350), (-150, -300), (-160, -230)), ra=UP_R)
for x, y, r in ((140, 560, 30), (560, 480, 24), (360, 370, 36), (650, 660, 20), (60, 930, 22)):
    b += sparkle(x, y, r)
b += T(360, 300, "MAYDON TAYYOR!", 58, "#fff", INK, 13)
frame(7, "29–33 s", "Ko'z oldida o'zgaradi", b, "Chiqindili yer yashil maydonga aylanadi")

# 8. Final
b = background("field")
b += tree(45, 820, .9) + tree(690, 820, .9)
b += shadow(95, 930, 70) + person("r", 95, 925, .58, "laugh", la=UP_L, ra=UP_R)
b += shadow(625, 930, 70) + person("m", 625, 925, .58, "laugh", la=UP_L, ra=UP_R)
b += R(445, 960, 130, 110, "#e9e4f2", 8) + C(510, 895, 95, "#fff6b8", w=0, extra='opacity=".55"') + ball(510, 895, 66, gold=True) + sparkle(595, 820, 28)
b += shadow(245, 1185, 150) + person("j", 240, 1180, 1.05, "talk", ra=((78, -350), (160, -240), (180, -335)), rh="point")
b += bubble(360, 115, ["Million shart emas!", "Bugun bitta chiqindini", "ol yoki ko'chat ek.", "Qaysi birini qilasan?", "Yoz!"], (265, 640))
frame(8, "33–40 s", "Savol va chaqiriq", b, "Kamera yuqoriga ko'tariladi · quvnoq musiqa")
