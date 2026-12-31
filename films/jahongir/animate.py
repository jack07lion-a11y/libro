"""Jahongir multfilmi: 41,5 s, 720x1280 chizma -> 1080x1920 video.
python3 animate.py <ish_papkasi> [t1 t2 ...]   # vaqt berilsa faqat o'sha kadrlar"""
import math, random, subprocess, sys, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
# qahramon va buyum chizmalari storibord bilan umumiy
exec((HERE / "storyboard.py").read_text(encoding="utf-8").split("POINT = ((")[0].replace("__file__", repr(str(HERE / "storyboard.py"))))

FPS, SR = 30, 48000
STARTS = [0, 4.2, 9.6, 14.6, 20.6, 25.0, 29.2, 32.4]
DUR = 41.5
# (fayl, boshlanish, kim, subtitr qismlari: (voz ichidagi vaqt, matn))
VOICES = [
    ("v1", 0.8, "j", [(0, "Акнун мо дар куҷо|бозӣ мекунем?")]),
    ("v2", 5.4, "m", [(0, "Ҷаҳонгир! Ана, ба ту|як миллион доллар!")]),
    ("v3", 10.2, "r", [(0, "Сиууу!"), (1.36, "Ин бошад, тӯби тиллоӣ!")]),
    ("v4", 15.0, "j", [(0, "Ту кадомашро|интихоб мекардӣ?"), (2.02, "Мошин ё майдон?"), (3.7, "Бо ангуштат нишон деҳ!")]),
    ("v5", 20.8, "j", [(0, "Се… ду… як!"), (2.6, "Майдон!")]),
    ("v6", 25.8, "m", [(0, "Якҷоя кор кунем,|зуд тамом мешавад!")]),
    ("v7", 29.9, "j", [(0, "Ана, майдон тайёр!")]),
    ("v8", 33.0, "j", [(0, "Миллион шарт нест!"), (1.9, "Имрӯз як партовро|аз замин гир"), (3.9, "ё як ниҳол шинон."), (5.4, "Кадомашро мекунӣ?|Навис!")]),
]


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


CLIPS = {n: load(HERE / "audio" / f"{n}.mp3") for n, *_ in VOICES}
ENV = {}
for n, c in CLIPS.items():
    hop = SR // FPS
    e = np.array([np.sqrt((c[i:i + hop] ** 2).mean()) for i in range(0, len(c), hop)])
    ENV[n] = np.clip(e / (np.percentile(e, 92) + 1e-6), 0, 1)


def talk(who, t):
    for n, s, w, _ in VOICES:
        i = int((t - s) * FPS)
        if w == who and 0 <= i < len(ENV[n]):
            return float(ENV[n][i])
    return 0.0


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def back(x):  # biroz oshib qaytadi
    x = clamp(x) - 1
    return 1 + 2.7 * x ** 3 + 1.7 * x ** 2


def lerp(a, b, k):
    return a + (b - a) * k


def G(body, x=0, y=0, k=1.0, rot=0.0, cx=360, cy=640, op=1.0):
    return (f'<g opacity="{op:.3f}" transform="translate({x+cx:.1f} {y+cy:.1f}) rotate({rot:.2f}) scale({k:.4f}) translate({-cx} {-cy})">{body}</g>')


def actor(who, x, y, k, t, ph=0.0, **kw):
    """nafas, ko'z qisish, og'iz; soya bilan"""
    breathe = 1 + .012 * math.sin(t * 3.2 + ph)
    kw.setdefault("talk", talk(who, t))
    kw.setdefault("blink", (t + ph * .7) % 3.1 < .12)
    kw.setdefault("tilt", 3 * math.sin(t * 1.7 + ph) + 3 * talk(who, t) * math.sin(t * 9))
    body = person(who, 0, 0, 1, **kw)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f} {k*breathe:.3f})">{body}</g>'


def arm(sx, hand_xy, elbow=None):
    sh = (sx * 76, -350)
    if elbow is None:
        elbow = ((sh[0] + hand_xy[0]) / 2 + sx * 40, (sh[1] + hand_xy[1]) / 2 + 20)
    return (sh, elbow, hand_xy)


def burst(cx, cy, t, color="#ffd85a", op=.45):
    d = f"M{cx},{cy} "
    for i in range(20):
        a = i * math.pi / 10 + t * .35
        d += f"L{cx+1300*math.cos(a):.0f},{cy+1300*math.sin(a):.0f} L{cx+1300*math.cos(a+.16):.0f},{cy+1300*math.sin(a+.16):.0f} L{cx},{cy} "
    return P(d, color, "none", 0, f'opacity="{op}"')


def dust(x, y, p, k=1.0):
    if not 0 < p < 1:
        return ""
    o = ""
    for i in range(14):
        a = math.pi * (i / 13)
        r = (60 + 260 * ease(p)) * k
        o += C(round(x - r * math.cos(a)), round(y - r * .35 * math.sin(a)), round((34 + (i % 3) * 12) * (1 - p) * k + 6), "#efe0bd", w=4, extra=f'opacity="{1-p:.2f}"')
    return o


def popword(x, y, s, size, p, rot=0, fill="#fff"):
    if p <= 0:
        return ""
    return G(T(x, y, s, size, fill, INK, 13), k=max(.05, back(p * 3)), rot=rot, cx=x, cy=y - size * .35)


def money(t, t0, n=34):
    o = ""
    for i in range(n):
        r = random.Random(i)
        x0, vx, vy = r.uniform(250, 520), r.uniform(-420, 420), r.uniform(-900, -250)
        dt = t - t0 - r.uniform(0, .5)
        if dt < 0:
            continue
        x = x0 + vx * (1 - math.exp(-1.7 * dt)) / 1.7 + 25 * math.sin(dt * 4 + i)
        y = 880 + vy * (1 - math.exp(-2 * dt)) / 2 + 150 * dt
        if y < 1220:
            o += bill(round(x), round(y), round(r.uniform(-40, 40) + 30 * math.sin(dt * 5 + i)), r.uniform(.6, 1.15))
    return o


def litter(seed_list, keep):
    return "".join(trash(x, y, s) for (x, y, s), k in zip(seed_list, keep) if k)


LIT1 = [(90, 880, 0), (600, 850, 1), (150, 1110, 2), (610, 1090, 3), (390, 830, 4), (300, 1140, 5)]


# ---------------- sahnalar (u = sahna ichidagi vaqt) ----------------
def s1(u, t):
    b = background("dirty") + litter(LIT1, [1] * 6)
    for i in range(5):  # uchib yurgan qog'oz
        x = (i * 190 + t * (110 + 30 * i)) % 900 - 90
        y = 700 + i * 95 + 30 * math.sin(t * 3 + i)
        b += f'<g transform="rotate({(t*140+i*70)%360:.0f} {x:.0f} {y:.0f})">' + P(f"M{x-18:.0f},{y:.0f} l12,-16 24,6 -8,20Z", "#f3eedc", w=3) + "</g>"
    bx = 525 + 25 * math.sin(clamp(u - 1.5, 0, 1) * math.pi)
    b += shadow(350, 1100, 150) + actor("j", 350, 1095, 1.18, t, mood="sad", look=(lerp(-7, 6, ease(u - 2.6)), 6), tilt=7 + 2 * math.sin(t * 1.3)) + ball(round(bx), 1085, 52, flat=True)
    return G(b, k=1 + .12 * ease(u / 4.2), cy=760)


def s2(u, t):
    b = background("dirty") + litter([(80, 1120, 9), (650, 860, 10)], [1, 1])
    land = .7
    fall = clamp(u / land)
    my = lerp(-250, 1090, fall * fall)
    sq = 1 - .22 * math.sin(clamp((u - land) / .35) * math.pi)
    startled = u > land
    jx = lerp(250, 165, back((u - land) * 2.5)) if startled else 250
    hop = -90 * math.sin(clamp((u - land) / .4) * math.pi)
    b += money(u, land)
    b += shadow(500, 1105, 40 + 80 * fall)
    lift = ease((u - 1.1) / .4)
    m = actor("m", 0, 0, 1.02, t, 1.3, mood="laugh" if talk("m", t) < .1 else "talk",
              la=arm(-1, (-150, -230), (-130, -290)), ra=arm(1, (lerp(110, 130, lift), lerp(-220, -430 + 20 * math.sin(t * 7), lift))), lh="fist")
    b += f'<g transform="translate(500 {my:.0f}) scale({2-sq:.3f} {sq:.3f})">{m}</g>'
    case = P("M-70,-45 v-22 q0,-14 16,-14 h30 q16,0 16,14 v22", w=12) + R(-105, -45, 180, 115, "#8b5a2b", 14) + R(-88, -62, 146, 30, "#76c979", 4) + T(-15, 30, "$1 000 000", 27, "#ffe27a")
    b += f'<g transform="translate(345 {my-222:.0f}) rotate({-6+8*math.sin(t*5) if u>land else -30:.1f}) scale({1+.18*math.sin(clamp((u-land)/.3)*math.pi):.3f})">{case}</g>'
    if startled:
        b += shadow(jx, 1150, 110) + actor("j", jx, 1145 + hop, .9, t, mood="wow", look=(8, -4), la=arm(-1, (-120, -440)), ra=arm(1, (120, -440)))
    else:
        b += shadow(jx, 1150, 110) + actor("j", jx, 1145, .9, t, mood="sad", look=(5, -9))
    b += dust(500, 1100, (u - land) / .9)
    b += popword(360, 330, "ГУМ!", 130, u - land if u < land + .9 else 0, -8, "#ffd85a")
    sh = math.exp(-6 * max(0, u - land)) * 22 if u > land else 0
    return G(b, x=sh * math.sin(u * 90), y=sh * math.cos(u * 77), k=1.05)


def s3(u, t):
    b = background("dirty") + burst(360, 520, t)
    j = clamp(u / .75)
    air = 260 * math.sin(j * math.pi)
    x = lerp(900, 360, ease(j))
    y = 1070 - air
    landed = u > .75
    hold = ease((u - 1.7) / .45)
    b += shadow(360 if landed else x, 1100, 120)
    if not landed:
        inner = actor("r", 0, 0, 1.25, t, 2.1, mood="laugh", la=arm(-1, (-170, -420)), ra=arm(1, (170, -420)), legs=((-70, -60), (80, -90)))
        b += f'<g transform="translate({x:.0f} {y:.0f}) scale({math.cos(j*2*math.pi):.3f} 1)">{inner}</g>'
    else:
        lx, ly = lerp(-200, -170, hold), lerp(-200, -210, hold)
        rx, ry = lerp(200, 150, hold), lerp(-200, -500, hold)
        b += actor("r", 360, 1070, 1.25, t, 2.1, mood="laugh" if u < 2 or talk("r", t) < .1 else "talk",
                   la=arm(-1, (lx, ly)), ra=arm(1, (rx, ry)), lh="fist", legs=((-95, -10), (95, -10)))
        b += dust(360, 1080, (u - .75) / .8)
    if hold > 0:
        gx, gy = lerp(1.25 * 190 + 360, 548, hold), lerp(820, 405, hold)
        b += C(round(gx), round(gy), round(105 + 12 * math.sin(t * 6)), "#fff6b8", w=0, extra='opacity=".5"')
        b += G(ball(0, 0, 78, gold=True), x=gx - 360, y=gy - 640, rot=(1 - hold) * 200 + 8 * math.sin(t * 2.5), k=back(hold))
        for i, (dx, dy, r) in enumerate(((-110, -90, 24), (100, -90, 34), (125, 80, 20), (-95, 90, 16))):
            b += sparkle(gx + dx, gy + dy, max(2, r * (.6 + .5 * math.sin(t * 7 + i * 2))))
    b += popword(175, 560, "СИУУУ!", 74, u - .65 if u < 2.6 else 0, -14)
    sh = math.exp(-7 * max(0, u - .75)) * 16 if u > .75 else 0
    return G(b, x=sh * math.sin(u * 90), k=1.02 + .08 * ease((u - 1.5) / 3.5), cy=560)


def car():
    return (P("M70,520 q10,-60 60,-62 l30,-48 h80 l42,50 q45,6 50,60 Z", "url(#gold)") + P("M170,422 h62 l30,36 h-112Z", "#bfe6ff")
            + C(130, 525, 35, INK) + C(130, 525, 14, "#ccc") + C(265, 525, 35, INK) + C(265, 525, 14, "#ccc"))


def pitch():
    return R(400, 400, 260, 160, "#4fbf52", 10, "#fff", 6) + P("M530,400 v160", stroke="#fff", w=5) + C(530, 480, 35, "none", "#fff", 5) + ball(600, 530, 28) + tree(420, 555, .45)


def card(i, hi=0.0, dim=0.0):
    x, col, lab, letter, pic = ((35, "#ff8a3d", "МОШИН", "А", car()), (375, "#35b85a", "МАЙДОН", "Б", pitch()))[i]
    o = R(x, 250, 310, 420, col, 34, "#ffd85a" if hi else "#fff", 9 + 8 * hi) + T(x + 155, 335, letter, 64, "#fff", INK, 8) + T(x + 155, 635, lab, 40, "#fff", INK, 8) + pic
    if dim:
        o += R(x, 250, 310, 420, "#17122e", 34, w=0, extra=f'opacity="{.65*dim:.2f}"')
    return o


def quizbg(t):
    return R(0, 0, 720, 1280, "#2a2350", w=0) + burst(360, 480, t, "#5a4a9c", .35)


def s4(u, t):
    b = quizbg(t) + popword(360, 190, "ТУ ИНТИХОБ КУН!", 54, u, 0, "#ffd85a")
    for i, start in enumerate((2.45, 2.95)):
        inx = (1 - back((u - .2 - i * .25) * 2)) * (-460 if i == 0 else 460)
        pulse = 1 + .08 * math.sin(clamp((u - start) / .6) * math.pi)
        b += G(card(i), x=inx, k=pulse, cx=190 + i * 340, cy=460)
    pointing = u > 4.0
    hx, hy = (175, -345) if pointing else (118, -240)
    wob = 1 + (.2 * math.sin(t * 8) if pointing else 0)
    ra = arm(1, (hx, hy), (150, -250))
    b += actor("j", 230, 1215, .95, t, mood="talk", ra=ra, rh="point" if pointing else "open", la=arm(-1, (-95, -200)))
    if pointing:
        b += G(C(int(230 + .95 * hx), int(1215 + .95 * hy), 52, "none", "#ffd85a", 7), k=wob, cx=int(230 + .95 * hx), cy=int(1215 + .95 * hy))
    return b


def s5(u, t):
    # v5 0.2 s da boshlanadi: се=0.2, ду=1.36, як=2.08, майдон=2.83
    b = quizbg(t)
    if u < 2.75:
        n, at = ("3", .2) if u < 1.36 else (("2", 1.36) if u < 2.08 else ("1", 2.08))
        p = clamp((u - at) * 4)
        b += G(C(360, 300, 150, "#ffd85a", "#fff", 12) + T(360, 365, n, 190, INK), k=lerp(1.35, 1, ease(p)), cx=360, cy=300)
        a = -math.pi / 2 + u / 2.75 * 2 * math.pi
        b += P(f"M360,128 A172,172 0 {int(u/2.75>.5)} 1 {360+172*math.cos(a):.1f},{300+172*math.sin(a):.1f}", stroke="#fff", w=14)
        look = (9 * math.sin(u * 4.5), -6)
        b += actor("j", 360, 1590, 1.7, t, mood="think", look=look, tilt=-6 * math.sin(u * 2.2), ra=arm(1, (45, -368), (130, -270)), rh="fist")
        return G(b, k=1 + .05 * ease(u / 2.75), cy=800)
    v = u - 2.75
    b += burst(530, 460, t * 3, "#ffd85a", .35)
    b += card(0, dim=ease(v * 3))
    b += G(card(1, hi=1), x=-170 * ease((v - .1) * 2.5), y=20 * ease(v * 2), k=1 + .28 * back(v * 2.2), cx=530, cy=460)
    b += actor("j", 360, 1330 - 60 * math.sin(clamp(v / .45) * math.pi), 1.0, t, mood="laugh", la=arm(-1, (-170, -480)), ra=arm(1, (170, -480)), lh="fist", rh="fist")
    for i in range(60):
        r = random.Random(i)
        x = r.uniform(0, 720) + 30 * math.sin(t * 4 + i)
        y = -40 + v * r.uniform(450, 900) - r.uniform(0, 200)
        b += f'<g transform="rotate({(t*200+i*37)%360:.0f} {x:.0f} {y:.0f})">' + R(round(x), round(y), 16, 26, r.choice(("#ffd85a", "#35b85a", "#ff5d8f", "#6cc4f0")), 3, w=0) + "</g>"
    return b


def bag(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k:.3f})">' + P("M-55,0 q-20,-85 45,-105 l-12,-22 h44 l-12,22 q65,20 45,105 Z", "#2f3340") + "</g>"


def s6(u, t):
    b = background("clean") + tree(70, 800, .9)
    lit = [(620, 1140, 20), (90, 1150, 21), (100, 880, 2), (640, 880, 3), (420, 830, 7), (250, 1150, 8), (470, 1130, 11)]
    for i, (x, y, s) in enumerate(lit):
        p = ease((u - .4 - i * .45) / .35)
        if p < 1:
            tx = 330 if x < 360 else 610
            b += G(trash(x, y, s), x=(tx - x) * p, y=(940 - y) * p - 220 * math.sin(p * math.pi), k=1 - .6 * p, cx=x, cy=y)
    sw = math.sin(t * 7)
    b += shadow(190, 990, 90) + actor("m", 185, 985, .78, t, 1.3, mood="happy" if talk("m", t) < .1 else "talk", tilt=8 * sw, ra=arm(1, (165 + 25 * sw, -140 - 30 * sw), (150, -250)), rh="fist")
    b += shadow(540, 980, 90) + actor("r", 545, 975, .78, t, 2.1, mood="talk", look=(-7, 3), la=arm(-1, (-150 - 25 * sw, -140 + 30 * sw), (-160, -270)), lh="fist")
    grow = .6 + .5 * ease(u / 3.5)
    b += bag(330, 985, grow) + bag(610, 985, grow)
    sweep = 110 * math.sin(t * 3.4)
    b += shadow(360 + sweep, 1160, 110) + actor("j", 360 + sweep, 1150 - 14 * abs(math.sin(t * 7)), .95, t, mood="laugh", la=arm(-1, (-185, -360 + 40 * sw)), ra=arm(1, (185, -250 - 40 * sw)), lh="fist", rh="fist")
    return G(b, k=1.04, x=14 * math.sin(u * .9))


def s7(u, t):
    wipe = ease(u / .8)
    old = background("clean") + tree(70, 800, .9) + bag(330, 985, 1.1) + bag(610, 985, 1.1)
    new = background("field")
    for i, x in enumerate((80, 650)):
        new += tree(x, 830, max(.05, 1.1 * back((u - .5 - i * .2) * 1.6)))
    sw = math.sin(t * 6)
    new += shadow(240, 1070, 100) + actor("m", 225, 1060, .85, t, 1.3, mood="happy", tilt=8, ra=arm(1, (175, -130 + 14 * sw), (140, -240)), la=arm(-1, (130, -120 - 14 * sw), (-40, -200)))
    g = back((u - 1.0) * .8)
    new += E(445, 1070, 80, 24, "#8a5a36")
    if g > 0:
        leaves = P("M445,1062 v-90", stroke="#6b4a2a", w=12) + "".join(E(445 + dx, y, 34, 17, "#59c85f") for dx, y in ((-30, 990), (30, 975), (0, 945)))
        new += G(leaves, k=max(.05, g), cx=445, cy=1062)
    new += shadow(580, 1150, 90) + actor("j", 590, 1140 - 30 * abs(math.sin(t * 5)), .82, t, mood="laugh" if talk("j", t) < .1 else "talk", la=arm(-1, (-160, -230)), ra=arm(1, (175, -490), (170, -390)))
    for i, (x, y, r) in enumerate(((140, 560, 30), (560, 480, 24), (360, 390, 36), (650, 660, 20), (60, 930, 22))):
        new += sparkle(x, y, max(2, r * (.6 + .6 * math.sin(t * 6 + i))))
    new += popword(360, 320, "МАЙДОН ТАЙЁР!", 62, u - .6)
    if wipe < 1:
        r = 40 + 1100 * wipe
        return old + f'<clipPath id="wipe"><circle cx="445" cy="1040" r="{r:.0f}"/></clipPath><g clip-path="url(#wipe)">{new}</g>' + C(445, 1040, round(r), "none", "#fff7b0", 18)
    return G(new, k=1.06 - .06 * ease((u - .8) / 2.4), cy=900)


def s8(u, t):
    b = background("field") + tree(45, 820, .9) + tree(690, 820, .9)
    for x, who, ph in ((95, "r", 2.1), (625, "m", 1.3)):
        j = abs(math.sin(t * 4 + ph))
        b += shadow(x, 930, 70) + actor(who, x, 925 - 45 * j, .58, t, ph, mood="laugh", la=arm(-1, (-175, -490), (-170, -390)), ra=arm(1, (175, -490), (170, -390)))
    bx = 360 + 190 * math.sin(t * 1.9)
    b += shadow(bx, 1000, 36) + G(ball(0, 0, 34), x=bx - 360, y=975 - 70 * abs(math.sin(t * 4.2)) - 640, rot=t * 220 % 360)
    b += R(445, 960, 130, 110, "#e9e4f2", 8) + C(510, 895, round(92 + 8 * math.sin(t * 4)), "#fff6b8", w=0, extra='opacity=".55"') + ball(510, 895, 66, gold=True) + sparkle(595, 820, max(2, 28 * (.6 + .5 * math.sin(t * 7))))
    point = u > 4.0
    b += shadow(245, 1185, 150) + actor("j", 240, 1180, 1.05, t, mood="talk" if u < 8.1 else "laugh",
                                       ra=arm(1, (180, -335), (160, -240)) if point else arm(1, (150 + 20 * math.sin(t * 5), -330), (150, -250)), rh="point" if point else "open")
    q = ease((u - 5.9) / .5)
    if q > 0:
        for i, (lab, col) in enumerate((("ПАРТОВ", "#ff8a3d"), ("НИҲОЛ", "#35b85a"))):
            y = 270 + i * 125
            b += G(R(190, y, 340, 100, col, 50, "#fff", 8) + T(360, y + 68, lab + "?", 46, "#fff", INK, 7), k=max(.05, back((u - 5.9 - i * .25) * 2)) * (1 + .03 * math.sin(t * 6 + i * 3)), cx=360, cy=y + 50)
    return G(b, k=1.1 - .1 * ease(u / 5), cy=1000)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]


def subtitle(t):
    for n, s, w, parts in VOICES:
        end = s + len(CLIPS[n]) / SR + .25
        if s <= t < end:
            text = [p for at, p in parts if t - s >= at - .05][-1]
            lines = text.split("|")
            return "".join(T(360, 1150 - (len(lines) - 1 - i) * 52, l, 40, "#fff", "#000", 8) for i, l in enumerate(lines))
    return ""


DEFS = ('<defs><radialGradient id="gold" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff6b8"/>'
        '<stop offset=".5" stop-color="#f7c331"/><stop offset="1" stop-color="#b9780d"/></radialGradient></defs>')


def frame(t):
    i = max(k for k, s in enumerate(STARTS) if t >= s - 1e-9)
    o = f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280" viewBox="0 0 720 1280">{DEFS}'
    o += SCENES[i](t - STARTS[i], t) + subtitle(t)
    o += R(540, 28, 160, 46, "#fff", 23, w=4) + T(620, 60, "мультфилм", 22, INK)
    fl = max((1 - abs(t - s) / .13 for s in STARTS[1:] if s not in (29.2,)), default=0)
    if fl > 0:
        o += R(0, 0, 720, 1280, "#fff", w=0, extra=f'opacity="{fl:.2f}"')
    return o + "</svg>"


if __name__ == "__main__":
    work = pathlib.Path(sys.argv[1])
    work.mkdir(parents=True, exist_ok=True)
    times = [float(a) for a in sys.argv[2:]] or [i / FPS for i in range(int(DUR * FPS))]
    for k, t in enumerate(times):
        (work / f"{k:05d}.svg").write_text(frame(t), encoding="utf-8")
    print(len(times))
