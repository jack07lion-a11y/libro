"""O'zimiz chizgan tojikcha displey harflar.
Har harf - qalam yo'llari (balandlik 100, asos chizig'i y=100). Ikki uslub:
  QALAM - qiya uchli qamish qalam (yo'g'on-ingichka), aylana burilishlar, dum va nuqtalar
  TEGH  - tig': qiya kesilgan og'ir chiziqlar, uchida pona
"""
import math
import skia

# '~' bilan boshlangan yo'l - silliq egri
G = {
 'А': (70, [[(2,100),(33,2),(40,2),(68,100)], [(17,66),(54,62)]]),
 'Б': (62, [[(60,4),(8,6),(8,100),(36,100)], ['~',(8,52),(40,48),(60,70),(54,94),(34,100)]]),
 'В': (62, [[(8,6),(8,100),(32,100)], ['~',(8,6),(40,4),(52,22),(40,45),(14,50)], ['~',(14,50),(46,50),(62,72),(52,96),(30,100)]]),
 'Г': (54, [[(56,2),(52,8),(8,6),(8,100)]]),
 'Д': (74, [[(20,6),(58,6),(58,88)], ['~',(30,6),(28,50),(18,80),(8,88)], [(0,116),(2,88),(72,88),(70,116)]]),
 'Е': (56, [[(56,6),(8,6),(8,100),(58,97)], [(8,52),(44,50)]]),
 'З': (58, [['~',(8,18),(28,2),(50,14),(48,36),(24,50)], ['~',(24,50),(52,56),(58,80),(40,100),(4,90)]]),
 'И': (68, [[(8,2),(8,98)], [(8,96),(60,6)], [(60,2),(60,100)]]),
 'К': (64, [[(8,2),(8,100)], ['~',(58,2),(36,40),(10,54)], ['~',(22,48),(44,68),(64,100)]]),
 'Л': (68, [['~',(0,99),(16,88),(24,44),(30,6)], [(30,6),(60,6),(60,100)]]),
 'М': (84, [['~',(4,100),(9,50),(14,4)], [(14,4),(42,72)], [(42,72),(68,4)], ['~',(68,4),(76,50),(80,100)]]),
 'Н': (66, [[(8,2),(8,100)], [(8,54),(58,48)], [(58,2),(58,100)]]),
 'О': (72, [['~',(36,3),(12,18),(6,52),(16,90),(36,100)], ['~',(36,3),(60,13),(68,50),(58,86),(36,100)]]),
 'П': (66, [[(2,8),(58,4)], [(10,8),(10,100)], [(56,4),(56,100)]]),
 'Р': (60, [[(8,4),(8,100)], ['~',(8,6),(44,4),(60,28),(46,54),(8,58)]]),
 'С': (62, [['~',(60,16),(40,2),(16,16),(6,52),(18,90),(42,100),(62,86)]]),
 'Т': (64, [[(0,12),(8,4),(64,4)], [(34,4),(34,100)]]),
 'У': (64, [['~',(4,2),(16,36),(36,62)], ['~',(62,2),(44,48),(28,88),(16,100),(2,94)]]),
 'Х': (64, [['~',(4,2),(24,30),(44,76),(62,100)], ['~',(60,2),(36,44),(2,100)]]),
 'Ч': (62, [['~',(8,2),(6,34),(22,54),(54,48)], [(54,2),(54,100)]]),
 'Ш': (90, [[(8,2),(8,96),(84,96),(84,2)], [(46,10),(46,96)]]),
}
# tojik harflari: asos + belgi
TAIL = [(0,0),(7,2),(7,20),(-2,24)]
ALIAS = {
 'Ё': ('Е', [[(20,-20),(21,-19)], [(42,-20),(43,-19)]]),
 'Ӯ': ('У', [['~',(14,-18),(30,-24),(50,-20)]]),
 'Қ': ('К', [[(x+56,y+98) for x,y in TAIL]]),
 'Ҳ': ('Х', [[(x+56,y+98) for x,y in TAIL]]),
 'Ҷ': ('Ч', [[(x+54,y+98) for x,y in TAIL]]),
 'Ғ': ('Г', [[(-4,54),(36,50)]]),
}


def glyph(ch):
    if ch in ALIAS:
        base, extra = ALIAS[ch]
        w, st = G[base]
        return w, st + extra
    if ch == '!':
        return 20, [[(12,0),(8,68)], [(8,92),(9,93)]]
    return G[ch]


def sample(st, step=2.0):
    """yo'lni zich nuqtalarga aylantiradi"""
    smooth = st[0] == '~'
    p = st[1:] if smooth else st
    out = [p[0]]
    for i in range(len(p) - 1):
        a, b = p[i], p[i + 1]
        n = max(2, int(math.dist(a, b) / step))
        if smooth:
            q0 = p[i - 1] if i else (2 * a[0] - b[0], 2 * a[1] - b[1])
            q3 = p[i + 2] if i + 2 < len(p) else (2 * b[0] - a[0], 2 * b[1] - a[1])
        for k in range(1, n + 1):
            t = k / n
            if smooth:
                out.append(tuple(.5 * (2 * a[j] + (-q0[j] + b[j]) * t + (2 * q0[j] - 5 * a[j] + 4 * b[j] - q3[j]) * t * t
                                       + (-q0[j] + 3 * a[j] - 3 * b[j] + q3[j]) * t ** 3) for j in (0, 1)))
            else:
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def _poly(path, pts):
    path.moveTo(*pts[0])
    for q in pts[1:]:
        path.lineTo(*q)
    path.close()


def _quad(path, a, b, c, d):
    pts = [a, b, c, d]
    area = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
    _poly(path, pts if area >= 0 else pts[::-1])      # bir xil yo'nalish: Winding to'ldirish teshik qoldirmaydi


def ink(pts, font, T, frac=1.0, first=True, last=True):
    """bitta yo'lning siyoh shakli. frac - yozilgan ulushi"""
    n = max(2, int(len(pts) * frac + .5))
    pts = pts[:n]
    path = skia.Path()
    path.setFillType(skia.PathFillType.kWinding)
    L = len(pts) - 1
    if L < 1:
        return path
    dot = math.dist(pts[0], pts[-1]) < 3 and L < 4
    if dot:                                  # nuqta = romb (qalam izi)
        x, y = pts[0]
        r = T * .78
        _poly(path, [(x, y - r), (x + r * .8, y), (x, y + r), (x - r * .8, y)])
        return path
    if font == 'qalam':
        ang = math.radians(-38)
        nx, ny = math.cos(ang) * T * .62, math.sin(ang) * T * .62
        for i in range(L):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            dx, dy = x1 - x0, y1 - y0
            d = math.hypot(dx, dy) or 1
            k0 = k1 = 1.0
            h0x, h0y = -dy / d * T * .2, dx / d * T * .2          # eng ingichka joyi
            _quad(path, (x0 - nx * k0, y0 - ny * k0), (x0 + nx * k0, y0 + ny * k0), (x1 + nx * k1, y1 + ny * k1), (x1 - nx * k1, y1 - ny * k1))
            _quad(path, (x0 - h0x, y0 - h0y), (x0 + h0x, y0 + h0y), (x1 + h0x, y1 + h0y), (x1 - h0x, y1 - h0y))
    else:                                    # tegh: og'ir, uchi qiya kesik + pona
        h = T * .56
        nor = []
        for i in range(L + 1):
            a, b = pts[max(0, i - 1)], pts[min(L, i + 1)]
            d = math.dist(a, b) or 1
            nor.append((-(b[1] - a[1]) / d, (b[0] - a[0]) / d))
        left, right = [], []
        for i, (p, m) in enumerate(zip(pts, nor)):
            u = i / L
            w = h * (1.0 + .28 * (1 - u) ** 3 + .1 * u ** 3 - .16 * math.sin(math.pi * u))     # beli ingichka
            left.append((p[0] + m[0] * w, p[1] + m[1] * w))
            right.append((p[0] - m[0] * w, p[1] - m[1] * w))
        for i in range(L):
            _quad(path, left[i], left[i + 1], right[i + 1], right[i])
        for end, other, sgn in ((0, 1, 1), (L, L - 1, -1)):
            p, q = pts[end], pts[other]
            d = math.dist(p, q) or 1
            ox, oy = (p[0] - q[0]) / d, (p[1] - q[1]) / d
            a, b = left[end], right[end]
            _quad(path, a, (a[0] + ox * T * .55, a[1] + oy * T * .55), (b[0] + ox * T * .05, b[1] + oy * T * .05), b)
    return path


class Word:
    """bitta qator: harflar, ularning siyoh yo'llari va o'rni (y=0 - harf tepasi)"""

    def __init__(self, text, font='qalam', size=100, gap=None):
        self.k = size / 100.0
        self.font = font
        self.T = 17.0 if font == 'qalam' else 15.0
        gap = gap if gap is not None else (17 if font == 'qalam' else 16)
        x = 0.0
        self.glyphs = []
        for ch in text:
            if ch == ' ':
                x += 40
                continue
            w, st = glyph(ch)
            self.glyphs.append((x, [sample(s) for s in st], w, ch))
            x += w + gap
        self.w = (x - gap) * self.k
        self._full = {}

    def path(self, i, frac=1.0):
        """i-harf shakli (ekran birligida, x0 bilan). frac<1 - yozilayotgan payti"""
        if frac >= 1 and i in self._full:
            return self._full[i]
        x, strokes, w, ch = self.glyphs[i]
        total = sum(len(s) for s in strokes)
        done = total * max(0.0, frac)
        out = skia.Path()
        out.setFillType(skia.PathFillType.kWinding)
        tip = None
        for s in strokes:
            if done <= 1:
                break
            f = min(1.0, done / len(s))
            out.addPath(ink(s, self.font, self.T, f))
            tip = s[min(len(s) - 1, int(len(s) * f))]
            done -= len(s)
        m = skia.Matrix()
        m.setScaleTranslate(self.k, self.k, x * self.k, 0)
        out.transform(m)
        res = (out, None if tip is None else ((x + tip[0]) * self.k, tip[1] * self.k))
        if frac >= 1:
            self._full[i] = res
        return res

    def centerline(self, i):
        x, strokes, w, ch = self.glyphs[i]
        p = skia.Path()
        for s in strokes:
            if len(s) > 4:
                p.moveTo((x + s[0][0]) * self.k, s[0][1] * self.k)
                for q in s[1:]:
                    p.lineTo((x + q[0]) * self.k, q[1] * self.k)
        return p
