"""Muqova 1080x1920 (markaziy 3:4 ichida hamma muhim narsa). python3 cover.py <chiqish.svg>"""
import sys, math, random
from animate import *  # noqa: F401,F403  (chizma funksiyalari)


def sticker(body):
    return f'<g filter="url(#stick)">{body}</g>'


o = ('<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280" viewBox="0 0 720 1280">' + DEFS +
     '<defs><filter id="stick" x="-30%" y="-30%" width="160%" height="160%">'
     '<feMorphology in="SourceAlpha" operator="dilate" radius="9" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/>'
     '<feDropShadow in="w" dx="0" dy="10" stdDeviation="10" flood-opacity=".45" result="s"/>'
     '<feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
     '<radialGradient id="bg" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#2fc3ff"/><stop offset=".55" stop-color="#2457c9"/><stop offset="1" stop-color="#171244"/></radialGradient></defs>')
o += R(0, 0, 720, 1280, "url(#bg)", w=0) + burst(360, 700, .2, "#fff", .11)
o += P("M0,1010 Q360,930 720,1010 V1280 H0Z", "#3fb350", w=6) + P("M0,1090 Q360,1020 720,1090", stroke="#fff", w=5) + E(360, 1180, 190, 60, "none", "#fff", 5)
for i in range(22):
    r = random.Random(i + 40)
    x = r.choice((r.uniform(10, 170), r.uniform(550, 710)))
    o += bill(round(x), round(r.uniform(430, 1180)), round(r.uniform(-45, 45)), round(r.uniform(.6, 1.2), 2))

o += sticker(person("m", 128, 1150, .98, "laugh", tilt=-7, la=arm(-1, (-120, -240)), ra=arm(1, (105, -440), (140, -320)), rh="fist"))
o += sticker(person("r", 600, 1150, .98, "proud", (-6, 0), tilt=6, la=arm(-1, (-60, -285), (-135, -250)), ra=arm(1, (60, -270), (135, -250)), lh="fist", rh="fist"))
o += sticker(person("j", 345, 1385, 1.38, "laugh", ra=arm(1, (150, -325), (160, -215)), la=arm(-1, (-150, -200))) )
o += C(570, 925, 100, "#fff6b8", w=0, extra='opacity=".45"') + sticker(ball(570, 925, 68, gold=True))
for x, y, r in ((660, 770, 30), (478, 865, 18), (640, 945, 20), (60, 560, 24), (670, 520, 20)):
    o += sparkle(x, y, r)

# katta raqam, qalam doirasi bilan
o += T(360, 248, "$1 000 000", 78, "#ffd85a", INK, 16)
o += P("M112,218 C105,160 300,150 420,158 C570,166 632,195 610,232 C585,285 180,292 126,250 C100,228 132,188 215,172", stroke="#fff", w=6)
o += G(T(360, 362, "МОШИН Ё", 100, "#fff", INK, 20), rot=-3, cx=360, cy=330)
o += G(T(360, 482, "МАЙДОН?", 122, "#ffd85a", INK, 22), rot=-3, cx=360, cy=440)
o += G(R(62, 1028, 596, 82, "#e8323f", 41, "#fff", 7) + T(360, 1082, "Ту чиро интихоб мекардӣ?", 35, "#fff"), rot=-2, cx=360, cy=1070)
o += R(540, 170 - 130, 160, 46, "#fff", 23, w=4) + T(620, 72, "мультфилм", 22, INK)
open(sys.argv[1], "w", encoding="utf-8").write(o + "</svg>")
