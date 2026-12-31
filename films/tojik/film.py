"""Bit jadvali, kamera, o'tishlar va grafik yozuvlar. Ishlatish: board.py"""
import math, random
from functools import partial as F
import numpy as np
import skia
from art import *
from people import HERO, ROSTAM, KAYON, KURUSH, SINO, BOBO
import scenes as S

BPM = 117.5
B0, BP = 0.14, 60 / BPM
END = 52.03


def B(n):
    return B0 + n * BP


# (vaqt, tugash, matn, uslub, markaz_x, markaz_y)
LINES = [
    (1.10, 2.47, 'НАСЛИ ОРИЁНАМ!', 'gold', 960, 190),
    (2.83, 4.80, 'МИЛЛАТИ КАЁНАМ!', 'ribbon', 960, 940),
    (5.27, 6.77, 'РУСТАМИ ЗАМОНАМ!', 'slam', 960, 900),
    (7.40, 9.97, 'МАН ТОҶИКАМ!', 'mega', 960, 930),
    (11.40, 13.40, 'КӮҲИ САРБАЛАНДАМ!', 'stack', 520, 230),
    (13.57, 15.43, 'КОХИ БЕГАЗАНДАМ!', 'script', 960, 130),
    (15.60, 17.60, 'ШОДУ АРҶМАНДАМ!', 'bounce', 960, 140),
    (17.80, 20.93, 'МАН ТОҶИКАМ!', 'rgb', 960, 930),
    (21.97, 23.77, 'РӮДИ ПУРХУРӮШАМ!', 'wave', 960, 180),
    (23.97, 25.77, 'ВОРИСИ КУРУШАМ!', 'ribbon', 960, 950),
    (25.93, 27.67, 'БОРИ ХУД БА ДӮШАМ!', 'slam', 960, 970),
    (27.90, 31.03, 'МАН ТОҶИКАМ!', 'outline', 960, 850),
    (32.00, 33.80, 'АҲЛИ ИЛМУ ДИНАМ!', 'script', 960, 1000),
    (33.97, 35.77, 'ПОК САРЗАМИНАМ!', 'hand', 960, 190),
    (36.23, 38.03, 'ЧАШМИ КАМ НАБИНАМ!', 'rgb', 960, 920),
    (38.50, 41.63, 'МАН ТОҶИКАМ!', 'mega', 960, 930),
    (42.60, 44.37, 'ТАХТУ ТОҶ ДОРАМ!', 'gold', 960, 940),
    (44.70, 46.30, 'БОЗ ҲАМ ХОКСОРАМ!', 'hand', 960, 180),
    (46.73, 48.43, 'КИНАЕ НАДОРАМ!', 'bounce', 960, 180),
    (48.67, 51.90, 'МАН ТОҶИКАМ!', 'mega', 960, 170),
]

# (boshlanish biti, sahna, kamera (x0,y0,z0, x1,y1,z1), o'tish, nima ko'rinadi, kamera harakati)
M = (960, 540)
def K(z0=1.0, z1=1.08, a=M, b=None):
    return (a[0], a[1], z0, (b or a)[0], (b or a)[1], z1)


SHOTS = [
    (0, F(S.eyes, state='closed'), K(1, 1.1), 'fade', 'Қоронғиликда юмуқ кўзлар', 'секин яқинлашув'),
    (1, F(S.eyes, state='open'), K(1.25, 1.12), 'flash', 'Биринчи зарбда кўзлар очилади', 'зарбли зум'),
    (2, S.horse_wide, K(1.05, 1.16), 'flash', 'Қуёш олдида чавандоз, Тахти Жамшид устунлари', 'олға учиш'),
    (4, S.horse_close, K(1.25, 1.05, (1000, 480)), 'whip', 'Отнинг боши, ёл шамолда', 'ён сурилиш'),
    (5, S.king_wide, K(1.0, 1.14, (960, 560), (960, 480)), 'zoom', 'Каёнӣ шоҳ тахтда, орқада фарр ҳалқаси', 'пастдан юқорига'),
    (7, S.crown_close, K(1.35, 1.05, (960, 560)), 'flash', 'Тож ялтираб чиқади', 'орқага отилиш'),
    (8, S.king_face, K(1.02, 1.16, (960, 480)), 'cut', 'Шоҳнинг нигоҳи', 'секин яқинлашув'),
    (10, S.rostam_full, K(1.3, 1.02, (900, 420), (960, 560)), 'flash', 'Рустам гурзи кўтарган, чақмоқ уради', 'пастдан очилиш'),
    (12, S.mace_close, K(1.0, 1.2, (940, 500)), 'shake', 'Говсар гурзи йирик планда', 'силкиниш'),
    (13, S.rostam_face, K(1.05, 1.18, (960, 480)), 'cut', 'Рустамнинг наъраси', 'зарбли зум'),
    (14, S.hero_reveal, K(1.45, 1.06, (960, 640), (960, 540)), 'flash', 'ҚАҲРАМОН: тоқию чопон, орқада байроқ', 'тез орқага'),
    (15, S.hero_face, K(1.0, 1.1, (960, 480)), 'zoom', 'Юз йирик планда', 'олдинга сакраш'),
    (16, F(S.eyes, state='narrow', refl=True, bg='#14040a'), K(1.0, 1.12), 'cut', 'Кўзида байроқ акс этади', 'яқинлашув'),
    (17, S.fist, K(1.3, 1.05, (960, 440)), 'shake', 'Мушт юқорига отилади', 'силкиниш'),
    (18, F(S.hero_reveal, pose='fist'), K(1.0, 1.12, (960, 560), (960, 440)), 'flash', 'Мушт кўтариб, байроқ остида', 'кўтарилиш'),
    (19, S.eagle_sky, K(1.15, 1.0, (800, 500), (1100, 500)), 'whip', 'Помир устида бургут', 'бургут кетидан'),
    (21, S.eagle_close, K(1.0, 1.25, (960, 540)), 'zoom', 'Бургут объективга учиб келади', 'тўғрига урилиш'),
    (22, S.pamir, K(1.0, 1.2, (900, 560), (1300, 420)), 'flash', 'Қорли чўққилар, тепада байроқли йигит', 'чўққига учиш'),
    (24, S.hero_peak, K(1.25, 1.02, (960, 700), (960, 460)), 'whip', 'Пастдан: қаҳрамон тоғдек туради', 'пастдан юқорига'),
    (26, S.palace, K(1.0, 1.12, (960, 560)), 'zoom', 'Китоб саҳифаларидан қурилган олтин кох', 'айланиб яқинлашув'),
    (28, S.pen, K(1.2, 1.05, (1100, 600)), 'cut', 'Қалам байт ёзяпти', 'сурилиш'),
    (29, F(S.palace, bolt=True), K(1.18, 1.04, (960, 480)), 'shake', 'Чақмоқ уради, кох бутун қолади', 'силкиниш'),
    (30, S.doira, K(1.25, 1.05), 'flash', 'Доирага зарб, ҳалқа тарқалади', 'ҳар зарбда уриш'),
    (31, S.dancers, K(1.0, 1.12, (960, 620), (960, 540)), 'spin', 'Атлас кўйлакли раққосалар', 'айланма ўтиш'),
    (33, S.girl_face, K(1.02, 1.14, (960, 480)), 'cut', 'Қизнинг табассуми, гулборон', 'яқинлашув'),
    (34, S.chorus_crowd, K(1.3, 1.02, (960, 620), (960, 520)), 'flash', 'Халқ муштини кўтаради', 'тез орқага'),
    (36, F(S.hero_face, mouth='shout'), K(1.1, 1.24, (960, 520)), 'shake', 'Қаҳрамон ҳайқиради', 'силкиниш'),
    (37, S.flag_full, K(1.3, 1.05), 'whip', 'Байроқ бутун экранда', 'ён сурилиш'),
    (38, F(S.fist, bg=GOLD if False else ('#3a1604', '#ffb52e')), K(1.0, 1.2, (960, 450)), 'zoom', 'Мушт объективга', 'урилиш'),
    (39, F(S.chorus_crowd, big=False), K(1.05, 1.18, (600, 700), (1300, 700)), 'cut', 'Оломон устидан учиб ўтиш', 'ён учиш'),
    (41, S.mountains, K(1.3, 1.05, (960, 700), (960, 540)), 'whip', 'Тоғдан сув бошига парвоз', 'пастга шўнғиш'),
    (43, S.river, K(1.0, 1.2, (960, 640), (960, 800)), 'flash', 'Пурхурӯш дарё тошиб оқади', 'оқим бўйлаб'),
    (45, S.dam, K(1.15, 1.0, (960, 700)), 'cut', 'Сарбанд: сув отилиб тушади', 'орқага'),
    (46, S.splash, K(1.0, 1.22, (1100, 600)), 'shake', 'Тўлқин экранга урилади', 'сув билан ўтиш'),
    (47, S.kurush_face, K(1.05, 1.15, (1000, 480)), 'water', 'Куруши Кабир', 'секин яқинлашув'),
    (48, S.cylinder, K(1.2, 1.05), 'cut', 'Мехихатли устувона (Курушнинг фармони)', 'айланиш'),
    (49, S.split, K(1.0, 1.1), 'slice', 'Ярми Куруш, ярми бугунги йигит: ворис', 'икки томондан ёпилиш'),
    (50, S.carry, K(1.05, 1.16, (900, 520), (1000, 440)), 'whip', 'Бобо оғир юк билан тепага чиқяпти', 'кетидан'),
    (52, S.boots, K(1.2, 1.05, (960, 700)), 'shake', 'Қадам: тош сачрайди', 'ҳар қадамда силкиниш'),
    (53, S.sweat, K(1.02, 1.15, (900, 480)), 'cut', 'Пешонада тер, кўзда сабр', 'яқинлашув'),
    (54, S.monument, K(1.35, 1.02, (960, 300), (960, 540)), 'flash', 'Шоҳ Сомонӣ ҳайкали, мушакбозӣ', 'тепадан очилиш'),
    (56, S.hero_back, K(1.0, 1.12, (960, 600), (1150, 420)), 'zoom', 'Орқадан: йигит ва улкан байроқ', 'байроққа қараб'),
    (58, F(S.hero_face, bg=('#122e5e', '#d9668a'), turn=-.35), K(1.2, 1.08, (960, 470)), 'cut', 'Фахрли нигоҳ', 'сурилиш'),
    (59, S.flag_full, K(1.0, 1.25, (960, 500)), 'spin', 'Тожу етти ситора йириклашади', 'тожга кириш'),
    (61, S.monument, K(1.5, 1.7, (960, 600), (960, 500)), 'flash', 'Ҳайкал яқиндан', 'юқорига'),
    (62, S.sino, K(1.0, 1.14, (960, 560), (960, 460)), 'page', 'Ибни Сино китоб билан, юлдузли равоқ', 'саҳифа ўгирилиши'),
    (64, S.astrolabe, K(1.25, 1.05), 'spin', 'Устурлоб айланади', 'айланиш'),
    (65, S.madrasa, K(1.2, 1.02, (960, 420), (960, 540)), 'flash', 'Тонгда мадраса', 'орқага'),
    (66, S.valley, K(1.0, 1.18, (960, 600), (900, 700)), 'zoom', 'Яшил водӣ, чашма, теракҳо', 'водий узра учиш'),
    (68, S.water_hands, K(1.2, 1.06, (960, 640)), 'cut', 'Кафтда тиниқ сув, томчи тушади', 'яқиндан'),
    (69, S.blossoms, K(1.05, 1.18, (700, 480), (1200, 480)), 'whip', 'Гулбоғ, барглар учади', 'ён учиш'),
    (71, F(S.eyes, state='narrow', bg='#05060f', z=4.6), K(1.0, 1.18), 'cut', 'Кўзлар торайиб қарайди', 'секин яқинлашув'),
    (73, F(S.eyes, state='open', refl=True, z=7.5), K(1.0, 1.15), 'flash', 'Бир кўзда байроқ', 'кўзга шўнғиш'),
    (74, F(S.hero_face, bg=('#05060f', '#7a0a1c'), eyes='narrow'), K(1.25, 1.1, (960, 420)), 'shake', 'Сари баланд, нигоҳ тик', 'пастдан'),
    (75, F(S.hero_reveal, pose='fist'), K(1.6, 1.15, (960, 560), (960, 500)), 'flash', 'Припев: мушт ва байроқ', 'орқага отилиш'),
    (77, S.lineup, K(1.3, 1.0, (400, 620), (960, 540)), 'whip', 'Аждодлар ёнма-ён: Сино, Рустам, йигит, Куруш, Каён', 'бирма-бир очилиш'),
    (80, S.rostam_face, K(1.25, 1.1, (960, 470)), 'slice', 'Рустам', 'зарб'),
    (81, S.king_face, K(1.25, 1.1, (960, 470)), 'slice', 'Каён', 'зарб'),
    (82, F(S.hero_face, mouth='shout'), K(1.3, 1.12, (960, 500)), 'slice', 'Бугунги тоҷик', 'зарб'),
    (83, S.throne_crown, K(1.0, 1.15, (960, 560), (960, 430)), 'flash', 'Тахт устида тож нурда', 'юқорига'),
    (85, S.crown_close, K(1.0, 1.3, (960, 600)), 'zoom', 'Тож йирик', 'тож ичига'),
    (87, S.bow, K(1.15, 1.02, (960, 560)), 'light', 'Бобо даст бар сина таъзим мекунад', 'тинч, секин'),
    (89, S.bread, K(1.02, 1.14, (960, 580)), 'cut', 'Нони гарм бо ду даст', 'яқинлашув'),
    (91, S.handshake, K(1.25, 1.05, (960, 580)), 'flash', 'Дасти дӯстӣ қуёш олдида', 'орқага'),
    (93, S.dove, K(1.0, 1.15, (960, 500), (1060, 440)), 'whip', 'Кабӯтари сафед бо шохи зайтун', 'кетидан учиш'),
    (95, F(S.lineup), K(1.0, 1.14, (960, 620), (960, 500)), 'flash', 'Ҳама якҷо', 'кўтарилиш'),
    (97, S.final_peak, K(1.5, 1.0, (1180, 620), (960, 540)), 'light', 'Чўққи, байроқ, тулӯи офтоб: сарлавҳа', 'катта орқага парвоз'),
]


def shot_times(i):
    a = 0 if i == 0 else B(SHOTS[i][0])
    b = B(SHOTS[i + 1][0]) if i + 1 < len(SHOTS) else END
    return a, b


def draw_shot(c, i, t):
    """Bitta kadr (sahna + kamera + o'tish) t vaqtida, yozuvsiz."""
    bn, fn, cam, tr, *_ = SHOTS[i]
    a, b = shot_times(i)
    p = min(1, max(0, (t - a) / (b - a)))
    age = t - a
    e = 1 - (1 - p) ** 2.2
    x = cam[0] + (cam[3] - cam[0]) * e
    y = cam[1] + (cam[4] - cam[1]) * e
    z = cam[2] + (cam[5] - cam[2]) * e
    z *= 1 + .035 * math.exp(-((t - B0) % BP) * 14)  # bit zarbi
    rot, dx, dy = 0, 0, 0
    k = max(0, 1 - age / .2)
    if tr == 'zoom':
        z *= 1 + .5 * k ** 2
    elif tr == 'whip':
        dx = 700 * k ** 2; z *= 1 + .1 * k
    elif tr == 'spin':
        rot = 28 * k ** 2; z *= 1 + .5 * k
    if tr == 'shake' or (tr == 'flash' and age < .25):
        d = 26 * math.exp(-age * 7)
        dx += d * math.sin(age * 90); dy += d * math.cos(age * 77)
    z = max(z, 1.0)
    c.save()
    c.translate(960 + dx, 540 + dy); c.rotate(rot); c.scale(z, z)
    hw, hh = 960 / z, 540 / z
    x = min(max(x, hw), 1920 - hw); y = min(max(y, hh), 1080 - hh)
    c.translate(-x, -y)
    fn(c, t)
    c.restore()
    if tr in ('flash', 'light', 'water', 'page', 'fade'):
        col = dict(flash='#ffffff', light='#fff0b0', water='#bff2ff', page='#f3e2b4', fade='#000000')[tr]
        al = max(0, 1 - age / (.6 if tr == 'fade' else .22))
        if al:
            c.drawRect(skia.Rect(0, 0, 1920, 1080), fill(col, al * .92))
    if tr == 'slice' and age < .16:
        kk = 1 - age / .16
        c.drawPath(P([(0, 540 + 200 * kk), (1920, 340 - 200 * kk), (1920, 400 + 200 * kk), (0, 600 - 200 * kk)], smooth=False), fill('#ffffff', kk))


# ---------- grafik yozuvlar ----------
def _text_path(txt, font, size, x, y, center=True):
    f = skia.Font(FONTS[font], size)
    ids = f.textToGlyphs(txt)
    widths = f.getWidths(ids)
    if center:
        x -= sum(widths) / 2
    out, px = [], x
    for g, w in zip(ids, widths):
        p = f.getPath(g)
        p = skia.Path() if p is None else (skia.Simplify(p) or p)
        out.append((p, px, y, w))
        px += w
    return out, sum(widths)


def _ease(k):
    k = min(1, max(0, k))
    return 1 + 2.4 * (k - 1) ** 3 + 1.4 * (k - 1) ** 2


def title(c, i, t):
    s, e, txt, style, x, y = LINES[i]
    if not (s <= t < e + .08):
        return
    age = t - s
    size = dict(gold=118, ribbon=92, slam=124, mega=170, stack=120, script=108, bounce=116, rgb=126, wave=112, outline=160, hand=170)[style]
    font = 'tall' if style in ('slam', 'stack') else 'script' if style == 'script' else 'hand' if style == 'hand' else 'black'
    if style == 'script':
        txt = txt[0] + txt[1:].lower()
    rows = txt.split('\n')
    if style == 'stack' and len(rows) == 1:
        a, b = txt.split(' ', 1); rows = [a, b]
    if style == 'outline' and len(rows) == 1:
        rows = ['МАН', 'ТОҶИКАМ!']
    n = 0
    for r, row in enumerate(rows):
        glyphs, total = _text_path(row, font, size, x, y + (r - (len(rows) - 1) / 2) * size * 1.12 + size * .34)
        fit = min(1, 1760 / total)
        if style == 'ribbon':
            k = _ease(age / .22)
            w = total * fit / 2 + 70
            c.save(); c.translate(x, y); c.rotate(-2.5); c.scale(k, 1)
            rib = P([(-w - 60, -74), (w + 40, -82), (w - 10, -20), (w + 70, 66), (-w - 30, 80), (-w + 10, 0)], smooth=False)
            c.drawPath(rib, fill('#c4142a')); c.drawPath(rib, stroke(INK, 8))
            c.drawLine(-w, -56, w, -62, stroke('#f2b736', 8)); c.drawLine(-w, 58, w, 54, stroke('#f2b736', 8))
            c.restore()
        for g, (path, px, py, w) in enumerate(glyphs):
            k = _ease((age - n * .022) / .2); n += 1
            if k <= 0.001:
                continue
            c.save()
            c.translate(x, py); c.scale(fit, fit); c.translate(-x, -py)
            cx, cy = px + w / 2, py - size * .34
            c.translate(cx, cy)
            beat = math.exp(-((t - B0) % BP) * 12)
            if style in ('gold', 'ribbon'):
                c.scale(k, k)
            elif style in ('slam', 'stack'):
                c.scale(1 + (1 - k) * 2.4, 1 + (1 - k) * 2.4); c.skew(-.16, 0)
            elif style == 'mega':
                c.translate(0, (1 - k) * 160); c.scale(1 + .08 * beat, 1 + .08 * beat); c.rotate((g % 2 * 2 - 1) * (3 + 3 * beat))
            elif style == 'bounce':
                c.translate(0, -abs(math.sin(age * 9 - g * .5)) * 30 * math.exp(-age * .8) - (1 - k) * 200); c.rotate(math.sin(age * 6 + g) * 7)
            elif style == 'wave':
                c.translate(0, math.sin(age * 8 - g * .7) * 26); c.rotate(math.cos(age * 8 - g * .7) * 8); c.scale(k, k)
            elif style == 'rgb':
                c.scale(k, k)
                c.translate(math.sin(g * 7 + int(t * 24)) * 14 * math.exp(-age * 4), 0)
            else:
                c.scale(.6 + .4 * k, .6 + .4 * k)
            c.translate(-cx, -cy)
            c.translate(px, py)
            al = min(1, k)
            if style == 'gold':
                c.drawPath(path, stroke(INK, 26, al))
                for d in range(12, 0, -3):
                    c.save(); c.translate(d, d); c.drawPath(path, fill('#7a3a08', al)); c.restore()
                sh = skia.GradientShader.MakeLinear([(0, -size * .75), (0, 0)], [C('#fff6b8'), C('#f2b02a'), C('#c2720c')])
                c.drawPath(path, skia.Paint(AntiAlias=True, Shader=sh)); c.drawPath(path, stroke('#fff8d0', 2.5, al))
            elif style == 'ribbon':
                c.drawPath(path, stroke(INK, 14, al)); c.drawPath(path, fill('#fff6e0', al))
            elif style == 'slam':
                c.drawPath(path, stroke(INK, 30, al))
                c.save(); c.translate(11, 11); c.drawPath(path, fill('#d4152c', al)); c.restore()
                c.drawPath(path, fill('#ffffff', al))
            elif style == 'stack':
                c.drawPath(path, stroke(INK, 24, al)); c.drawPath(path, fill('#ffffff' if r == 0 else '#ffd23a', al))
            elif style == 'mega':
                c.drawPath(path, stroke(INK, 34, al)); c.drawPath(path, stroke('#ffffff', 16, al))
                c.drawPath(path, fill(('#d4152c', '#d4152c', '#d4152c', '#1d8a44')[r] if g >= 3 else '#d4152c', al))
                c.save(); c.clipPath(path, doAntiAlias=True); dots(c, path.getBounds(), '#000000', 13, 3.4, .28)
                b = path.getBounds(); c.drawRect(skia.Rect(b.left(), b.top(), b.right(), b.top() + b.height() * .28), fill('#ff7a5a', .75)); c.restore()
            elif style == 'script':
                for wd, a2 in ((34, .25), (16, .5)):
                    c.drawPath(path, stroke('#ffb52e', wd, a2 * al))
                c.drawPath(path, stroke(INK, 7, al)); c.drawPath(path, fill('#fff8e0', al))
            elif style == 'bounce':
                col = ('#ffd23a', '#ff5a7a', '#ffffff', '#4ae0c0')[g % 4]
                c.drawPath(path, stroke(INK, 24, al)); c.drawPath(path, fill(col, al))
            elif style == 'wave':
                c.drawPath(path, stroke('#062a40', 26, al)); c.drawPath(path, stroke('#7ae0ff', 10, al)); c.drawPath(path, fill('#ffffff', al))
            elif style == 'rgb':
                off = 8 + 26 * math.exp(-age * 6)
                for ox, col in ((-off, '#ff2050'), (off, '#20e0ff')):
                    c.save(); c.translate(ox, 0); c.drawPath(path, fill(col, .9 * al)); c.restore()
                c.drawPath(path, stroke(INK, 8, al)); c.drawPath(path, fill('#ffffff', al))
            elif style == 'outline':
                for d, col in ((30, '#d4152c'), (15, '#1d8a44')):
                    c.save(); c.translate(0, d * (1 + beat)); c.drawPath(path, stroke(col, 7, al)); c.restore()
                c.drawPath(path, stroke(INK, 18, al)); c.drawPath(path, stroke('#ffffff', 8, al))
                c.drawPath(path, fill('#ffffff' if r == 0 else '#ffd23a', al))
            elif style == 'hand':
                c.drawPath(path, stroke(INK, 18, al)); c.drawPath(path, fill('#ffffff', al))
            c.restore()
    if style == 'hand' and age > .25:
        k = min(1, (age - .25) / .4)
        brush(c, [(x - 420, y + 96), (x - 420 + 420 * k, y + 120), (x - 420 + 840 * k, y + 84)], 20, '#ffd23a', (.1, .4))


_noise = None


def post(arr, t):
    """Yakuniy qatlam: nur yoyilishi, vinyetka, qog'oz donasi. arr: HxWx4 BGRA/RGBA uint8."""
    import cv2
    global _noise
    h, w = arr.shape[:2]
    rgb = arr[..., :3].astype(np.float32)
    small = cv2.resize(rgb, (w // 4, h // 4))
    bright = np.clip(small - 190, 0, None)
    bloom = cv2.resize(cv2.GaussianBlur(bright, (0, 0), w / 320), (w, h))
    rgb += bloom * 1.1
    yy, xx = np.mgrid[0:h, 0:w]
    v = 1 - .42 * np.clip(((xx / w - .5) ** 2 + (yy / h - .5) ** 2) * 2 - .25, 0, 1)
    rgb *= v[..., None]
    if _noise is None or _noise.shape[:2] != (h, w):
        _noise = np.random.RandomState(1).normal(0, 4.5, (h, w)).astype(np.float32)
    rgb += np.roll(_noise, int(t * 997) % w, 1)[..., None]
    out = arr.copy()
    out[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    return out


def shot_at(t):
    i = 0
    while i + 1 < len(SHOTS) and t >= shot_times(i + 1)[0]:
        i += 1
    return i


def render(t, scale=1.0, i=None):
    W_, H_ = int(1920 * scale), int(1080 * scale)
    surf = skia.Surface(W_, H_)
    c = surf.getCanvas(); c.clear(C('#000000')); c.scale(scale, scale)
    i = shot_at(t) if i is None else i
    draw_shot(c, i, t)
    for k in range(len(LINES)):
        title(c, k, t)
    if t > 50.3:
        al = min(1, (t - 50.3) / .5)
        for p, px, py, w in _text_path('ТОҶИКИСТОН', 'tall', 92, 960, 345)[0]:
            c.save(); c.translate(px, py); c.drawPath(p, stroke(INK, 18, al)); c.drawPath(p, fill('#ffd46a', al)); c.restore()
    arr = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    return post(arr, t)
