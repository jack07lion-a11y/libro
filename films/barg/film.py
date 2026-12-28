"""'Oxirgi yaproq': sahnalar. Har sahnadagi vaqt 0 dan boshlanadi."""
import math, numpy as np, skia
from engine.toon import *
from rig import Body, shade, line, pt, INKC, SPEC
from anim import Actor, E, smooth, inout, back, FPS
from sets import *

FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
FONTB = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
N_LEAF = len(LEAVES)
LW_ = (1738, 722)        # hovlidagi oxirgi yaproq

def text(cv, s, x, y, size, c='#fff6e0', a=1., bold=True):
    if a <= .01: return
    f = skia.Font(skia.Typeface.MakeFromFile(FONTB if bold else FONT), size)
    x -= f.measureText(s) / 2
    b = skia.TextBlob.MakeFromString(s, f)
    cv.drawTextBlob(b, x, y + 4, fillp('#120a10', a * .9, blur=9))
    cv.drawTextBlob(b, x, y, strokep(size * .10, '#3a1c22', a))
    cv.drawTextBlob(b, x, y, fillp(c, a))

def window_alpha(t, a, b, f=.8):
    return smooth((t - a) / f) * (1 - smooth((t - b + f) / f))

def key(t, keys):
    """[(t, v...)] orasida silliq"""
    if t <= keys[0][0]: return keys[0][1:]
    for (a, *va), (b, *vb) in zip(keys, keys[1:]):
        if t < b:
            u = inout((t - a) / (b - a))
            return [p + (q - p) * u for p, q in zip(va, vb)]
    return keys[-1][1:]

class Shot:
    def __init__(s, name, dur, mood):
        s.name, s.dur, s.mood = name, dur, mood
        s.actors = []; s.cam = [(0, 960, 540, 1.0)]; s.sfx = []; s.amb = {}; s.fin = 0.; s.fout = 0.
        s.grade = None; s.draw = None; s.over = None; s.flash = []
    def add(s, *a): s.actors += a; return a[0] if len(a) == 1 else a
    def ev(s, t, kind, gain=1., x=960): s.sfx.append((t, kind, gain, x))
    def bake(s):
        for a in s.actors:
            a.bake(s.dur)
            for t, L in a.step_events:
                if a.vis[0] <= t < a.vis[1]:
                    s.sfx.append((t, 'step_' + a.kind, .8, a.pose(t)['x']))
            for t in a.cough_t: s.ev(t, 'cough', 1., a.base['x'])
        return s
    def frame(s, cv, t):
        cx, cy, z = key(t, s.cam)
        cv.save(); cv.translate(960, 540); cv.scale(z, z); cv.translate(-cx, -cy)
        s.draw(cv, t)
        cv.restore()
        if s.grade:
            c, mode, a = s.grade
            p = fillp(c, a); p.setBlendMode(dict(mul=skia.BlendMode.kMultiply, scr=skia.BlendMode.kScreen, soft=skia.BlendMode.kSoftLight)[mode])
            cv.drawPaint(p)
        for f0 in s.flash:
            q = t - f0
            if 0 <= q < .5:
                cv.drawPaint(fillp('#dfe8ff', .55 * math.exp(-q * 9) * (1 if q < .08 or q > .14 else .3)))
        if s.over: s.over(cv, t)
        a = 0.
        if s.fin: a = max(a, 1 - smooth(t / s.fin))
        if s.fout: a = max(a, smooth((t - s.dur + s.fout) / s.fout))
        if a > 0: cv.drawPaint(fillp('#07040a', min(a, 1)))

# ------------------------------------------------ yordamchi buyumlar
def satchel(cv, b, t, when):
    if when != 'front': return
    line(cv, [b.T(-44, 108), b.T(10, 60), b.T(46, 14)], 11); line(cv, [b.T(-44, 108), b.T(10, 60), b.T(46, 14)], 6, '#8a5a38')
    p = b.T(56, -2)
    shade(cv, blob([p + pt(-30, -20), p + pt(30, -22), p + pt(34, 24), p + pt(-30, 28)], .5), '#a96f42', lw=4)
    line(cv, [p + pt(-28, -4), p + pt(30, -6)], 4)

def scarf(cv, b, t, when):
    if when != 'front': return
    a = b.neck
    shade(cv, blob([a + pt(-52, -8), a + pt(0, 8), a + pt(52, -8), a + pt(48, 18), a + pt(0, 34), a + pt(-48, 18)], .7), '#5f8fb4', lw=4)
    shade(cv, blob([a + pt(18, 20), a + pt(42, 18), a + pt(52 + math.sin(t * 3) * 5, 92), a + pt(28, 96)], .5), '#5f8fb4', lw=4)

# ------------------------------------------------ 1. sarlavha
def s01():
    s = Shot('title', 10, 'open'); s.fin = 1.5
    s.cam = [(0, 960, 80, .80), (9.5, 960, 540, 1.0)]
    def d(cv, t):
        yard(cv, t, win_up=.9, win_down=.8, wind=.3, gone=3)
        falling(cv, t, 22, wind=50)
    s.draw = d
    def o(cv, t):
        a = window_alpha(t, 1.6, 8.6, 1.4)
        text(cv, 'OXIRGI YAPROQ', 960, 250, 112, '#fff2cf', a)
        text(cv, 'O. Henry hikoyasi asosida', 960, 325, 40, '#fff2cf', a * .9, False)
    s.over = o
    s.amb = dict(wind=.35, birds=.5)
    return s

# ------------------------------------------------ 2. uyga qaytish
def s02():
    s = Shot('home', 18, 'warm')
    m = s.add(Actor('momiq', 1780, 975, .86, turn=-.55, start='happy'))
    o = s.add(Actor('ohu', 2000, 985, .9, turn=-.5, start='soft'))
    o.hook = satchel
    m.walk(.2, 6.6, 690); o.walk(.4, 7.4, 930)
    o.face(1.5, 'happy'); m.face(2.5, 'joy', .9); m.face(4.2, 'happy')
    # yaproq uchib keladi, Momiq tutadi
    m.look(6.6, .1, -.9, turn=-.15, nod=-.35)
    m.arm(7.0, 1.0, r=(26, -105, -1), pr=1.)
    m.face(7.2, 'awe'); m.face(8.6, 'happy')
    m.arm(8.7, .9, r=(78, 8, -1), pr=.3); m.look(8.7, .5, .2, turn=.25, nod=.15)
    o.look(8.6, -.9, .1, turn=-.55); o.face(9.0, 'soft')
    # derazaga qo'yadi
    m.look(10.4, -.9, .4, turn=-.65, nod=.3)
    m.walk(10.3, 11.3, 590, step=60)
    m.arm(10.9, .9, l=(-112, 34, 1), pl=1.)
    m.arm(10.4, .6, r=(34, 104, -1), pr=0.)
    m.arm(12.3, .8, l=(-34, 104, 1), pl=0.)
    m.face(12.4, 'happy')
    o.face(12.0, 'happy'); m.look(12.8, .8, 0, turn=.4, nod=0)
    # eshikka
    m.look(14.0, -.8, 0, turn=-.55); o.look(14.0, -.8, 0, turn=-.55)
    m.walk(14.3, 17.8, 180); o.walk(14.6, 18.2, 330)
    def leafpos(t):
        if t < 8.0:
            u = smooth((t - 5.0) / 3.0)
            hx, hy = m.hand_world(8.0, 1)
            return (1000 + (hx - 1000) * u + math.sin(t * 5) * 34 * (1 - u), 120 + (hy - 30 - 120) * u, math.sin(t * 4) * 50 * (1 - u))
        if t < 11.6:
            r = 1 if t < 9.7 else 1
            if t < 10.3:
                hx, hy = m.hand_world(t, 1); return (hx, hy - 30, 8)
            # o'ng panjadan chap panjaga (ko'krak oldida)
            u = smooth((t - 10.3) / .5)
            ax, ay = m.hand_world(t, 1); bx, by = m.hand_world(t, -1)
            return (ax + (bx - ax) * u, ay - 30 + (by - 16 - ay + 30) * u, 8 + u * 60)
        hx, hy = m.hand_world(11.6, -1)
        u = smooth((t - 11.6) / .5)
        return (hx + (470 - hx) * u, hy - 16 + (846 - hy + 16) * u, 68 + u * 10)
    def d(cv, t):
        yard(cv, t, win_up=.2, win_down=.7, wind=.25, gone=4)
        if t >= 12.1:
            x, y, a = leafpos(t); leaf(cv, x, y, 26, a, '#d9a93c')
        o.draw(cv, t); m.draw(cv, t)
        if 5 < t < 12.1:
            x, y, a = leafpos(t); leaf(cv, x, y, 26, a, '#d9a93c')
        falling(cv, t, 9, seed=3, wind=30)
    s.draw = d
    s.cam = [(0, 1060, 560, 1.06), (6.5, 860, 640, 1.22), (8, 760, 680, 1.55), (10, 760, 700, 1.55), (11.5, 620, 760, 1.75), (13.0, 620, 760, 1.7), (15, 640, 640, 1.2), (18, 500, 640, 1.2)]
    s.ev(7.9, 'catch', .8, 700); s.ev(12.0, 'place', .9, 470); s.ev(17.2, 'door', .9, 160); s.ev(10.4, 'cloth', .4, 690)
    s.amb = dict(wind=.3, birds=.6)
    return s

# ------------------------------------------------ 3. Bobo va bo'sh mato
def s03():
    s = Shot('blank', 18.2, 'lonely'); s.fin = .6
    b = s.add(Actor('bobo', 610, 990, 1.05, turn=.5, start='firm'))
    b.arm(.6, 1.0, r=(96, 4, -1)); b.look(.6, .9, -.2, turn=.55)
    # chizmoqchi bo'ladi
    b.arm(2.2, 1.0, r=(122, -40, -1))
    def trem(t, P):
        e = window_alpha(t, 3.0, 5.0, .6)
        P['ry'] += math.sin(t * 23) * 4 * e; P['rx'] += math.sin(t * 19) * 2.5 * e
    b.act(trem)
    b.face(3.4, 'sad'); b.arm(5.0, 1.4, r=(52, 100, -1), ease=inout); b.look(5.2, .2, .8, nod=.55)
    b.face(6.2, 'gruff')
    b.walk(6.0, 6.9, 725, step=60)
    b.arm(6.8, .8, r=(120, -48, -1), ease=inout)
    b.arm(8.0, .6, r=(34, 104, -1), pr=0.)
    # derazadagi yaproqni ko'radi
    b.look(8.4, .9, -.5, turn=.6, nod=-.25); b.face(8.8, 'surprised', brow=-.3, mo=.1, browy=.7)
    b.walk(9.4, 12.4, 1420)
    b.look(12.4, .7, -.7, turn=.45, nod=-.3)
    b.arm(12.6, .9, r=(76, -112, -1), pr=1.)
    b.arm(14.0, 1.0, r=(20, -10, -1), pr=.4); b.look(14.1, .2, .6, turn=.2, nod=.35)
    b.face(14.4, 'soft', mc=.45)
    b.arm(16.4, .9, r=(-24, 58, -1))     # fartuk cho'ntagiga
    b.arm(17.5, .6, r=(34, 104, -1), pr=0.)
    def d(cv, t):
        studio(cv, t, sill_leaf=t < 13.55, ladder_=True)
        def inpocket(cv_, body, tt, when):
            if when == 'front' and tt >= 17.4:
                p = body.T(12, 34); leaf(cv_, p[0], p[1], 19, 14, '#d9a93c')
        b.hook = inpocket
        b.draw(cv, t)
        hx, hy = b.hand_world(t, 1)
        if t < 7.7: brush(cv, hx, hy, -.35 + smooth((t - 6.6) / 1.0) * .35, '#7a5a3a')
        else:
            u = smooth((t - 7.7) / .3); ax, ay = b.hand_world(7.7, 1)
            brush(cv, ax + (870 - ax) * u, ay + (716 - ay) * u, 0, '#7a5a3a')
        if 13.55 <= t < 17.4: leaf(cv, hx + 4, hy - 24, 28, 75 - smooth((t - 13.6) / 1.2) * 70, '#d9a93c')
    s.draw = d
    s.cam = [(0, 820, 640, 1.3), (5.5, 820, 640, 1.38), (7.4, 800, 630, 1.55), (9.4, 1050, 620, 1.1), (12.4, 1420, 700, 1.45), (14.2, 1420, 720, 1.7), (18.2, 1420, 730, 1.75)]
    s.ev(1.0, 'cloth', .5, 700); s.ev(7.8, 'place', .6, 870); s.ev(8.2, 'sigh', .8, 700); s.ev(13.55, 'catch', .7, 1500); s.ev(17.3, 'cloth', .6, 1400)
    s.amb = dict(clock=.55, wind=.12)
    return s

# ------------------------------------------------ 4. yomg'ir
def s04():
    s = Shot('rain', 13, 'rain'); s.fin = .5
    m = s.add(Actor('momiq', 1650, 975, .86, turn=-.5, start='calm'))
    o = s.add(Actor('ohu', 1900, 985, .9, turn=-.5, start='calm'))
    o.hook = satchel
    m.walk(0, 4.2, 1150, step=74); o.walk(0, 4.6, 1400)
    m.face(1.0, 'weak'); m.to(1.0, 2.0, pale=.6, nod=.3)
    m.cough(4.4, 2)
    o.face(4.7, 'worried'); o.look(4.6, -.95, .2, turn=-.55)
    m.walk(5.8, 7.8, 960, step=60, lift=10)
    m.to(6.0, 1.6, lean=-.12, crouch=16); m.face(6.0, 'sick')
    m.cough(8.0, 1)
    m.to(8.3, 1.0, lean=-.30, crouch=44); m.face(8.3, 'weak'); m.to(8.4, .8, nod=.8)
    o.walk(7.8, 9.3, 1090, step=70)
    o.face(8.0, 'scared')
    o.arm(9.0, .7, l=(-96, 44, 1), pl=1.)
    o.to(9.1, .7, lean=-.14, crouch=16)
    m.to(10.0, 1.4, lean=-.05, crouch=14); m.to(10.2, 1.0, nod=.35)
    o.face(10.4, 'worried'); o.to(10.4, 1.2, lean=-.04, crouch=6)
    def d(cv, t):
        yard(cv, t, sky=('#59627e', '#96a0b4'), win_up=0, win_down=.6, gone=14, wind=.55)
        cv.drawRect(skia.Rect.MakeXYWH(-600, -1300, 3200, 2700), fillp('#2c3a5e', .25))
        o.draw(cv, t); m.draw(cv, t)
        falling(cv, t, 12, seed=8, wind=120)
        rain(cv, t, .5)
    s.draw = d
    s.cam = [(0, 1300, 640, 1.2), (6, 1050, 700, 1.45), (13, 1040, 720, 1.6)]
    s.amb = dict(rain=.85, wind=.4); s.fout = .7
    s.ev(8.6, 'thud', .5, 960); s.ev(9.3, 'cloth', .6, 1050)
    return s

def bed_scene(cv, t, m, front=(), back=(), lap=None, light='eve', curtain=0., wallkw=None, breathe=1.0, knee=0., pen=False):
    room(cv, t, light, curtain, wallkw)
    for a in back: a.draw(cv, t)
    bed_back(cv)
    P = dict(m.pose(t))
    cv.save(); cv.translate(P['x'], P['y']); cv.scale(m.sc, m.sc)
    body = Body(cv, 'momiq', P)
    body.torso(); body.head()
    cv.restore()
    blanket(cv, t, breathe, knee)
    if lap: lap(cv, t)
    cv.save(); cv.translate(P['x'], P['y']); cv.scale(m.sc, m.sc)
    Body(cv, 'momiq', P).front_arms()
    cv.restore()
    if pen:
        x, y = m.hand_world(t, -1)
        line(cv, [(x + 6, y + 4), (x + 34, y - 22)], 11); line(cv, [(x + 6, y + 4), (x + 34, y - 22)], 6, '#d9a93c')

def inbed(s, start='weak', **kw):
    d = dict(lean=-1.08, lx=70, ly=34, rx=128, ry=30, turn=.35, pale=.8)
    d.update(kw)
    m = Actor('momiq', 600, 825, 1.0, start=start, name='momiq', **d)
    m.shadow_on = False
    s.add(m)
    return m

# ------------------------------------------------ 5. hakim
def s05():
    s = Shot('doctor', 22, 'worry'); s.fin = .8
    m = inbed(s, 'weak')
    h = s.add(Actor('hakim', 790, 1000, .95, turn=-.6, start='firm', lean=-.2))
    o = s.add(Actor('ohu', 1420, 990, .98, turn=-.55, start='worried'))
    m.cough(1.2, 2); m.face(2.4, 'closed')
    h.arm(.4, 1.2, l=(-126, 2, 1), ease=inout); h.look(.5, -.9, .5, nod=.3)
    h.face(3.0, 'calm', eo=0., squint=.2)
    h.face(5.0, 'sad'); h.to(5.2, .8, nod=.3)
    h.to(5.6, .35, turn=-.75); h.to(5.95, .35, turn=-.4); h.to(6.3, .35, turn=-.7); h.to(6.65, .5, turn=-.55)
    h.arm(7.0, .9, l=(-34, 104, 1)); h.to(7.0, 1.0, lean=0.)
    h.walk(7.6, 9.6, 1040); h.look(9.5, .9, 0, turn=.55, nod=0)
    o.look(9.0, -.9, .1, turn=-.6)
    h.face(9.8, 'sad')
    h.arm(10.2, .8, l=(24, 34, 1), pl=1.)              # yurak
    h.arm(12.2, .9, r=(96, 20, -1), pr=.8); h.look(12.2, .8, .5, nod=.3)       # sham
    h.arm(12.2, .8, l=(-34, 104, 1), pl=0.)
    h.arm(13.8, .9, l=(96, 26, 1), pl=1.); h.arm(13.8, .9, r=(112, -6, -1))    # kaft bilan asraydi
    h.arm(16.0, .7, l=(-34, 104, 1), pl=0.)
    h.look(16.2, .9, 0, turn=.55, nod=0)
    h.arm(16.4, .9, r=(-16, -76, -1), pr=1.)            # boshiga ko'rsatadi
    h.face(17.4, 'firm', brow=.5)
    h.arm(19.0, 1.0, r=(34, 104, -1), pr=0.)
    o.face(10.8, 'worried'); o.face(13.0, 'scared'); o.face(15.0, 'awe', mc=-.2); o.face(18.0, 'sad')
    o.arm(12.6, 1.0, l=(30, 26, 1), r=(-30, 26, -1))
    o.look(19.2, -.9, .3, turn=-.65); h.walk(20.2, 22.0, 930)
    def flame(t):
        return key(t, [(0, 1.), (12.6, 1.), (13.8, .3), (15.2, .45), (16.0, 1.05), (22, 1.)])[0]
    def d(cv, t):
        def cnd(cv_, tt):
            stool(cv_, 1195, 915); candle(cv_, 1195, 808, tt, flame(tt))
        bed_scene(cv, t, m, wallkw=dict(gone=24, wind=.3))
        cnd(cv, t)
        o.draw(cv, t)
        h.draw(cv, t)
        ex, ey = h.hand_world(t, -1)
        if t < 7.6:
            u = window_alpha(t, .5, 7.6, .7)
            if u > .02:
                cv.saveLayerAlpha(None, int(255 * u))
                c = h.pose(t)
                line(cv, [(c['x'] - 6, c['y'] - 195), (ex - 10, ey + 42), (ex, ey)], 6, '#23252b')
                cv.drawCircle(ex, ey, 14, fillp('#c9ced6')); cv.drawCircle(ex, ey, 14, strokep(4, INKC))
                cv.restore()
        glow(cv, 1195, 730, 330 * (.4 + .6 * flame(t)), a=.35 * flame(t))
    s.draw = d
    s.cam = [(0, 940, 640, 1.1), (1.5, 620, 690, 1.6), (6.5, 640, 690, 1.65), (9.5, 1190, 700, 1.4), (12.2, 1180, 740, 1.55), (16, 1170, 730, 1.55), (19, 1190, 690, 1.35), (22, 960, 640, 1.1)]
    s.ev(1.0, 'cloth', .5, 620); s.ev(13.8, 'flame', .7, 1195); s.ev(16.0, 'flame', .5, 1195)
    s.amb = dict(clock=.4, rain=.18)
    return s

# ------------------------------------------------ 6. yaproqlarni sanaydi
FALL6 = [3.0, 7.0]
def gone6(t): return 36 + smooth((t - 3.0) / 1.9) + smooth((t - 7.0) / 1.9)

def s06():
    s = Shot('count', 12, 'count'); s.fin = .7
    m = inbed(s, 'weak', lean=-.62, turn=.55, lx=96, ly=66, rx=156, ry=60)
    m.look(.3, .95, -.15, turn=.62, nod=-.05)
    m.face(3.6, 'sad'); m.face(7.6, 'weak', brow=.95, mc=-.7)
    m.arm(4.6, 1.0, l=(62, 26, 1), ease=inout); m.to(4.8, 1.4, lean=-.82)
    m.arm(6.2, .8, l=(96, 66, 1))
    m.arm(8.6, 1.0, l=(62, 26, 1), ease=inout); m.to(8.8, 1.6, lean=-1.0, nod=.2)
    m.face(10.0, 'closed', brow=.8, mc=-.6)
    def lap(cv, t):
        sketch(cv, 752, 724, 170, 122, fallen=smooth((t - 5.0) / .5) + smooth((t - 9.0) / .5), ang=-6, figure=0)
    def d(cv, t):
        bed_scene(cv, t, m, lap=lap, pen=True, wallkw=dict(gone=40, wind=.3, fallers=[(232, 250, t - 3.0), (420, 236, t - 7.0)]))
    s.draw = d
    s.cam = [(0, 940, 580, 1.08), (2.2, 1480, 500, 1.85), (5.4, 1480, 502, 1.9), (6.2, 700, 660, 1.65), (7.0, 1600, 490, 1.85), (9.2, 1600, 492, 1.9), (10.0, 620, 670, 1.7), (12, 620, 670, 1.75)]
    s.amb = dict(wind=.35, clock=.3)
    for f in FALL6: s.ev(f, 'leaf', 1.0, 1500)
    s.ev(5.0, 'pencil', .8, 700); s.ev(9.0, 'pencil', .8, 700)
    return s

# ------------------------------------------------ 7. daftar yaqindan
def s07():
    s = Shot('notebook', 8, 'count')
    def d(cv, t):
        bg(cv, '#4f6f9a', '#3c5578')
        for i in range(9): line(cv, [(i * 260 - 100, -100), (i * 260 + 140, 1200)], 16, '#7d9bc2', .5)
        fig = smooth((t - .8) / 4.6)
        sketch(cv, 960, 540, 1000, 720, fallen=3 + 2 * 0, ang=-2, leaves=4, figure=fig)
        # tushayotgan yaproq rasmi
        if t > 5.4:
            u = smooth((t - 5.4) / 1.2)
            cv.save(); cv.translate(1300, 290 + 260 * u); cv.rotate(130 * u); p = strokep(11, '#3b3440'); p.setAlphaf(min(1, (t - 5.4) * 3)); cv.drawPath(leafpath(62), p); cv.restore()
        # qalam tutgan panja
        if t < 6.0:
            tx = 960 + math.sin(t * 7.3) * 110 * (1 - smooth((t - 5.4) / .6)) + smooth((t - 5.2) / .8) * 500
            ty = 715 + math.sin(t * 11) * 22 + smooth((t - 5.2) / .8) * 420
            line(cv, [(tx, ty), (tx + 150, ty + 150)], 30); line(cv, [(tx, ty), (tx + 150, ty + 150)], 20, '#d9a93c')
            cv.drawPath(poly([(tx - 8, ty - 8), (tx + 22, ty + 4), (tx + 4, ty + 22)]), fillp('#2a1a14'))
            shade(cv, blob([(tx + 90, ty + 70), (tx + 190, ty + 60), (tx + 240, ty + 130), (tx + 200, ty + 220), (tx + 110, ty + 190), (tx + 70, ty + 130)]), '#f4ead9', lw=8)
            p, _ = limb((tx + 200, ty + 160), (tx + 330, ty + 290), (tx + 560, ty + 560), 120, 150)
            shade(cv, p, '#c8605a', lw=8)
    s.draw = d
    s.cam = [(0, 960, 540, 1.0), (8, 960, 560, 1.14)]
    s.amb = dict(clock=.4)
    for k in np.arange(.8, 5.2, .55): s.ev(float(k), 'pencil', .9, 960)
    s.fout = .5
    return s

# ------------------------------------------------ 8. sho'rva va parda
def s08():
    s = Shot('soup', 18, 'worry'); s.fin = .5
    m = inbed(s, 'sick', lean=-.8, turn=.5, lx=86, ly=60, rx=150, ry=52)
    o = s.add(Actor('ohu', 230, 1000, .98, turn=.55, start='soft', lx=40, ly=40, rx=70, ry=36, lb=1))
    o.hook = satchel
    o.walk(.2, 3.6, 800); o.look(3.5, -.7, .5, turn=-.5, nod=.2); o.face(3.8, 'happy', mo=.15, mc=.7)
    o.walk(3.65, 4.4, 790, step=40)
    o.arm(4.2, .9, l=(-92, 20, 1), r=(10, 38, -1)); o.to(4.2, .8, lean=-.12)
    m.look(4.6, -.2, .4, turn=.2); m.look(5.5, .9, .3, turn=.72, nod=.25); m.face(5.5, 'sad')
    o.face(6.0, 'worried'); o.arm(6.4, 1.0, l=(-40, 56, 1), r=(34, 56, -1)); o.to(6.4, 1.0, lean=0)
    m.look(7.4, -.3, .7, turn=.2, nod=.35)
    m.arm(7.6, 1.2, l=(96, -30, 1), r=(176, -22, -1), ease=inout)      # rasmni ko'rsatadi
    o.look(8.2, -.95, .5, turn=-.55, nod=.3); o.face(8.8, 'surprised', mc=-.2); o.face(10.0, 'sad')
    m.look(8.4, .8, .1, turn=.45)
    m.arm(10.6, 1.0, l=(86, 60, 1), r=(150, 52, -1), ease=inout)
    o.look(11.0, .95, -.2, turn=.55, nod=0); o.face(11.0, 'firm', brow=.4, mc=-.3)
    o.walk(11.2, 13.7, 1340)
    o.arm(13.40, .8, r=(70, -108, -1), pr=1.)
    m.face(13.80, 'worried'); m.look(13.60, .95, -.1, turn=.6)
    m.arm(14.10, .6, r=(120, -40, -1), pr=1.); m.to(14.10, .7, lean=-.55)
    m.to(14.80, .25, turn=.3); m.to(15.05, .3, turn=.65); m.to(15.35, .3, turn=.35); m.to(15.65, .3, turn=.55)
    o.look(15.00, -.9, .2, turn=-.55); o.face(14.6, 'sad')
    o.arm(16.10, .9, r=(34, 104, -1), pr=0.)
    o.arm(9.7, .8, l=(-96, 22, 1))
    m.arm(16.70, .9, r=(150, 52, -1), pr=0.); m.to(16.80, .9, lean=-.82); m.face(16.60, 'weak')
    curtain = lambda t: key(t, [(0, 0.), (14.0, 0.), (14.7, .45), (15.8, .45), (16.6, 0.), (18, 0.)])[0]
    def lap(cv, t):
        if t < 7.6: sketch(cv, 720, 720, 150, 108, fallen=2, ang=-8)
    def d(cv, t):
        bed_scene(cv, t, m, lap=lap, curtain=curtain(t), wallkw=dict(gone=43, wind=.3))
        if t >= 7.6:
            a = m.hand_world(t, -1); b_ = m.hand_world(t, 1)
            u = smooth((t - 7.6) / .9) - smooth((t - 10.7) / .9)
            x = 720 + ((a[0] + b_[0]) / 2 - 720) * u; y = 720 + ((a[1] + b_[1]) / 2 - 40 - 720) * u
            sketch(cv, x, y, 150 + 40 * u, 108 + 30 * u, fallen=2, ang=-8 * (1 - u))
        stool(cv, 680, 930)
        o.draw(cv, t)
        # kosa: Ohu qo'lida, keyin kursida
        if t < 10.8:
            hx, hy = o.hand_world(t, 1 if t < 3.6 else -1)
            if t < 4.2: a = o.hand_world(t, -1); b_ = o.hand_world(t, 1); hx, hy = (a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2
            elif t < 4.9:
                u = smooth((t - 4.2) / .7); a = o.hand_world(4.2, -1); b_ = o.hand_world(4.2, 1)
                hx, hy = (a[0] + b_[0]) / 2 * (1 - u) + hx * u, (a[1] + b_[1]) / 2 * (1 - u) + hy * u
            if t > 9.8:
                u = smooth((t - 9.8) / 1.0); hx, hy = hx * (1 - u) + 680 * u, hy * (1 - u) + 812 * u
            bowl(cv, hx, hy - 6, t)
        else: bowl(cv, 680, 806, t)
    s.draw = d
    s.cam = [(0, 860, 650, 1.12), (4.5, 760, 660, 1.42), (7.5, 740, 670, 1.48), (9.0, 700, 650, 1.62), (10.8, 720, 650, 1.55), (13.6, 1180, 600, 1.22), (16.3, 1050, 620, 1.18), (18, 960, 620, 1.12)]
    s.amb = dict(clock=.4, wind=.2)
    s.ev(4.3, 'spoon', .7, 750); s.ev(8.2, 'paper', .7, 700); s.ev(10.8, 'place', .7, 1130); s.ev(14.00, 'curtain', 1., 1600); s.ev(15.80, 'curtain', .9, 1600)
    s.fout = .5
    return s

# ------------------------------------------------ 9. Ohu Boboga boradi
def s09():
    s = Shot('ask', 24, 'ask'); s.fin = .6
    b = s.add(Actor('bobo', 1000, 990, 1.05, turn=.45, start='gruff', lx=-44, ly=90, rx=60, ry=76))
    o = s.add(Actor('ohu', -120, 1000, .98, turn=.55, start='worried'))
    o.hook = satchel
    o.walk(.3, 4.0, 560)
    b.look(2.4, -.9, 0, turn=-.55); b.face(3.0, 'gruff')
    o.arm(4.2, .7, r=(20, 96, -1)); o.look(4.2, .1, .8, nod=.5)
    o.arm(5.1, .9, r=(104, 6, -1), pr=1.); o.look(5.2, .9, 0, nod=0); o.face(5.4, 'sad')
    b.arm(6.0, .35, l=(-92, -16, 1), pl=1.); b.arm(6.4, .3, l=(-70, 30, 1)); b.arm(6.7, .3, l=(-96, -10, 1)); b.arm(7.0, .7, l=(-44, 90, 1), pl=0.)
    b.look(6.6, .7, .2, turn=.55)
    o.to(7.6, 1.0, nod=.7); o.face(7.6, 'sad', brow=1.0); o.arm(7.8, 1.0, r=(60, 90, -1))
    b.look(9.0, -.9, .3, turn=-.3); b.face(9.6, 'calm', brow=.2)
    o.arm(10.0, .8, r=(104, 6, -1)); o.to(10.0, .8, nod=.1)
    b.look(10.4, -.7, .4, turn=-.55, nod=.2)
    b.arm(10.6, .8, l=(-98, 16, 1), pl=1.)                # daftarni oladi
    o.arm(12.0, .8, r=(34, 104, -1), pr=0.)
    b.arm(12.0, 1.0, l=(-60, 24, 1)); b.look(12.0, -.3, .8, turn=-.2, nod=.45)
    b.face(13.0, 'sad'); b.face(15.0, 'cry', tear=.5, mc=-.4)
    b.arm(15.6, .7, r=(-6, 56, -1)); b.arm(16.4, .9, r=(8, 12, -1), pr=1.)     # yaproqni chiqaradi
    b.look(17.4, .9, -.45, turn=.6, nod=-.25); b.face(17.6, 'awe', mc=0.)
    b.look(19.2, .95, .2, turn=.6, nod=.1)
    b.face(20.4, 'firm', brow=-.3, mc=.15)
    b.look(20.6, -.8, .2, turn=-.3, nod=0); o.face(20.6, 'awe', mc=.2)
    b.to(21.2, .35, nod=.55); b.to(21.6, .4, nod=-.05)
    o.face(21.8, 'soft')
    def d(cv, t):
        studio(cv, t, sill_leaf=False, gone=43)
        o.draw(cv, t)
        pocket = lambda cv_, body, tt, when: (when == 'front' and tt < 16.35) and leaf(cv_, *body.T(12, 34), 19, 14, '#d9a93c')
        b.hook = pocket
        b.draw(cv, t)
        ox, oy = o.hand_world(t, 1); bx, by = b.hand_world(t, -1)
        if 4.6 <= t < 11.3:
            u = smooth((t - 4.6) / .55); p = o.pose(t)
            sx, sy = p['x'] + 55, p['y'] - 190
            sketch(cv, sx + (ox + 20 - sx) * u, sy + (oy - 34 - sy) * u, 130 * (.45 + .55 * u), 96 * (.45 + .55 * u), fallen=2, ang=6 * u)
        elif t >= 11.3:
            u = smooth((t - 11.3) / .7); ax, ay = o.hand_world(11.3, 1)
            sketch(cv, (ax + 20) * (1 - u) + (bx - 24) * u, (ay - 34) * (1 - u) + (by - 36) * u, 130, 96, fallen=2, ang=6 - 14 * u)
        if t >= 16.35:
            rx, ry = b.hand_world(t, 1); leaf(cv, rx + 4, ry - 22, 30, -8, '#d9a93c')
    s.draw = d
    s.cam = [(0, 860, 660, 1.15), (4.6, 780, 700, 1.4), (9, 800, 700, 1.45), (12, 900, 690, 1.55), (13.5, 960, 640, 1.85), (16, 960, 630, 1.95), (17.6, 1100, 620, 1.45), (19.0, 1430, 520, 1.55), (20.4, 1500, 600, 1.25), (22, 930, 650, 1.4), (24, 900, 650, 1.35)]
    s.amb = dict(clock=.55, wind=.2)
    s.ev(5.2, 'paper', .7, 640); s.ev(6.0, 'swish', .7, 930); s.ev(6.7, 'swish', .6, 930); s.ev(11.4, 'paper', .7, 850); s.ev(16.4, 'cloth', .6, 1000)
    s.fout = .8
    return s

# ------------------------------------------------ 10. bo'ron, xona
def s10():
    s = Shot('storm_room', 14, 'storm'); s.fin = .7
    m = inbed(s, 'weak', lean=-.9, turn=.55, lx=80, ly=52, rx=146, ry=46)
    o = s.add(Actor('ohu', 1210, 1000, .98, turn=.4, start='worried'))
    m.look(.2, .95, -.1); m.face(3.0, 'sad'); m.face(7.0, 'closed', brow=.9, mc=-.5); m.face(9.5, 'asleep')
    m.to(8.0, 2.0, lean=-1.08, turn=.2, nod=.25)
    o.look(.5, .9, -.2, turn=.55); o.look(8.4, -.9, .4, turn=-.55); o.face(9.0, 'sad')
    o.look(10.4, .9, -.2, turn=.5); o.walk(10.1, 11.7, 1565, step=80)
    o.arm(11.5, .7, l=(-96, -84, -1), r=(96, -86, 1), pl=1., pr=1.)
    o.arm(12.4, .9, l=(-30, -92, -1), r=(30, -92, 1))
    o.arm(13.3, .7, l=(-34, 104, 1), r=(34, 104, -1), pl=0., pr=0.)
    gone = lambda t: min(N_LEAF + 1, 43 + max(0, t - 1.0) * 2.0)
    def d(cv, t):
        bed_scene(cv, t, m, light='night', curtain=smooth((t - 12.3) / 1.0), wallkw=dict(gone=gone(t), wind=1.0))
        o.draw(cv, t)
        candle(cv, 1130, 806 if False else 806, t, .9); 
    def d2(cv, t):
        bed_scene(cv, t, m, light='night', curtain=smooth((t - 12.3) / 1.0), wallkw=dict(gone=gone(t), wind=1.0))
        stool(cv, 1130, 930); candle(cv, 1130, 826, t, .9 + .1 * math.sin(t * 9))
        o.draw(cv, t)
        glow(cv, 1130, 760, 420, a=.34)
    s.draw = d2
    s.cam = [(0, 1100, 560, 1.12), (3, 1420, 470, 1.6), (6.5, 1420, 470, 1.65), (7.6, 640, 690, 1.7), (10, 660, 690, 1.7), (11.2, 1180, 560, 1.15), (14, 1200, 540, 1.18)]
    s.grade = ('#8c93c4', 'mul', .38); s.flash = [2.2, 5.6]
    s.amb = dict(rain=.7, wind=1.0, clock=.2)
    s.ev(2.5, 'thunder', 1.0, 1500); s.ev(6.0, 'thunder', .8, 1500); s.ev(12.3, 'curtain', 1.0, 1560)
    for k in (1.6, 3.0, 4.1, 5.0): s.ev(k, 'leaf', .6, 1500)
    s.fout = .8
    return s

# ------------------------------------------------ 11. bo'ronda Bobo
def s11():
    s = Shot('paint', 34, 'storm'); s.fin = .8
    X0, Y0, K = 560, 80, 1.25
    lx, ly = X0 + LAST[0] * K, Y0 + (LAST[1] + 30) * K          # (957, 482)
    b = s.add(Actor('bobo', -130, 990, .98, turn=.55, start='firm', lx=-20, ly=40, rx=80, ry=40))
    b.walk(.3, 6.0, 610, step=70)
    b.look(5.6, .9, -.7, turn=.55, nod=-.3); b.face(6.4, 'surprised', brow=.6)
    b.face(8.0, 'sad'); b.face(9.6, 'firm')
    b.arm(9.6, 1.0, l=(30, 128, 1), r=(34, 104, -1), ease=inout); b.to(9.6, .9, crouch=34); b.to(10.6, .5, crouch=0); b.arm(10.65, .6, l=(-34, 104, 1)); b.look(9.8, .7, 0, nod=.3); b.look(10.7, .7, 0, nod=0)
    # narvonga chiqadi
    b.walk(11.0, 12.6, 790, step=70)
    rung = [(13.0, 990), (14.0, 915), (15.0, 840), (16.0, 765), (17.0, 700)]
    for (t0, y0), (t1, y1) in zip(rung, rung[1:]):
        b.to(t0, .8, y=y1, ease=inout); b.to(t0, .8, x=790 + (rung.index((t1, y1))) * 7, ease=inout)
    def climb(t, P):
        e = window_alpha(t, 12.9, 17.2, .4)
        ph = (t - 13.0) * math.pi
        P['flz'] += max(0, math.sin(ph)) * 46 * e; P['frz'] += max(0, -math.sin(ph)) * 46 * e
        P['lx'] += (66 - P['lx']) * e; P['rx'] += (84 - P['rx']) * e
        P['ly'] += (-52 - 40 * math.sin(ph) - P['ly']) * e; P['ry'] += (-52 + 40 * math.sin(ph) - P['ry']) * e
    b.act(climb)
    b.arm(17.2, .65, l=(4, 56, 1), r=(-22, 54, -1), ease=inout); b.arm(17.9, .7, l=(-20, 44, 1), r=(96, -40, -1), pr=.5); b.look(17.3, .9, -.1, turn=.55)
    def paint(t, P):
        e = window_alpha(t, 18.2, 23.2, .7)
        P['rx'] += (math.sin(t * 5.2) * 24) * e; P['ry'] += (math.sin(t * 3.4) * 20 - 6) * e
        P['nod'] += .08 * math.sin(t * 2.6) * e
    b.act(paint)
    b.face(18.4, 'calm', brow=-.4, mo=.06, mc=.05)
    b.cough(21.0, 1)
    # sirpanadi
    b.to(23.4, .18, y=728, lean=-.34); b.face(23.4, 'scared', speed=.4)
    b.arm(23.4, .25, l=(70, -96, 1), r=(108, -26, -1))
    b.to(23.62, .5, y=700, lean=0., ease=back)
    b.face(24.6, 'firm', brow=-.6)
    b.arm(24.8, .8, l=(-20, 44, 1), r=(96, -40, -1))
    b.act(lambda t, P: (P.__setitem__('rx', P['rx'] + math.sin(t * 5.6) * 20 * window_alpha(t, 25.4, 28.0, .5)), P.__setitem__('ry', P['ry'] + math.sin(t * 3.9) * 16 * window_alpha(t, 25.4, 28.0, .5))))
    b.face(28.0, 'soft', mc=.7); b.look(28.0, .9, -.1)
    b.cough(29.0, 2)
    b.to(29.8, 1.8, y=990, x=760); b.arm(29.8, .8, l=(50, -30, 1), r=(70, -30, -1))
    b.face(30.2, 'weak')
    b.to(31.6, 1.4, crouch=66, lean=-.3, nod=.6); b.arm(31.6, 1.2, l=(-30, 84, 1), r=(46, 84, -1))
    b.face(32.0, 'closed', brow=.6, mc=-.1)
    def shiver(t, P):
        e = window_alpha(t, 28.5, 40, 1.0); P['lx'] += math.sin(t * 29) * 2.4 * e; P['rx'] += math.sin(t * 31) * 2.4 * e; P['lean'] += math.sin(t * 27) * .008 * e
    b.act(shiver)
    lad = lambda t: (math.sin((t - 23.4) * 40) * 12 * math.exp(-(t - 23.4) * 5) if t > 23.4 else 0)
    def d(cv, t):
        bg(cv, '#1c2244', '#343a60')
        bg(cv, '#2a2636', '#14111c', -400, 975, 2720, 400)
        cv.save(); cv.translate(X0, Y0); cv.scale(K, K)
        cv.save(); cv.clipRect(skia.Rect.MakeXYWH(-40, -20, 680, 736))
        wall(cv, t, gone=N_LEAF + 2, wind=1.0, last=True if t < 7.0 else t - 7.0)
        if t > 18.6:
            grow = smooth((t - 18.6) / 8.6)
            cv.save(); cv.clipRect(skia.Rect.MakeXYWH(LAST[0] - 46, LAST[1] + 62 - 74 * grow, 92, 74 * grow + 6))
            cv.drawPath(curve([(306, 262), (316, 270), (318, 284)], False), strokep(5, '#4a3018'))
            leaf(cv, LAST[0], LAST[1] + 30, 30, 8, '#c8a22e')
            cv.restore()
            if t > 27.2: cv.drawOval(skia.Rect.MakeXYWH(LAST[0] + 1, LAST[1] + 18, 14, 9), fillp('#6f9a3c', .9))
        cv.restore()
        cv.drawPath(rect(-40, -20, 680, 736), strokep(8, INKC))
        cv.restore()
        line(cv, [(-400, 975), (2320, 975)], 8)
        j = lad(t)
        u = smooth((t - 9.4) / 1.4)
        p9 = b.pose(min(t, 9.4))
        carry = (p9['x'] - 270, p9['y'] - 40, p9['x'] + 230, p9['y'] - 170)
        rest = (770, 985, 880 + j, 330)
        lc_ = [c + (r - c) * u for c, r in zip(carry, rest)]
        if t >= 9.4: ladder(cv, *lc_, 60 + 70 * u, 9)
        # fonar
        if t < 9.8:
            hx, hy = b.hand_world(t, -1); lx_, ly_, on, ang = hx, hy, 1.0, math.sin(t * 5) * 9
        elif t < 23.5:
            hx, hy = b.hand_world(min(t, 10.6), -1)
            lx_, ly_, on, ang = (hx, hy, 1.0, 0) if t < 10.6 else (*b.hand_world(10.6, -1), 1.0, 0)
        else:
            u = smooth((t - 23.5) / .5); sx, sy = b.hand_world(10.6, -1)
            lx_, ly_, on, ang = sx + u * 70, sy + u * 30, 1 - smooth((t - 23.9) / .5) * .95, u * 96
        if t >= 10.6:
            lantern(cv, lx_, ly_ - 34, t, on, ang)
        b.draw(cv, t)
        if t < 9.4:   # narvonni yelkada olib keladi
            p = b.pose(t)
            ladder(cv, p['x'] - 270, p['y'] - 40, p['x'] + 230, p['y'] - 170, 60, 9)
        rx, ry = b.hand_world(t, 1)
        g = smooth((t - 17.85) / .35)
        if t >= 17.85:
            brush(cv, rx, ry, -.25, '#d9a93c', .4 + .6 * g)
            px, py = b.hand_world(t, -1); d_ = smooth((t - 29.6) / .7); pp = b.pose(t)
            palette(cv, (px + 8) * (1 - d_) + (pp['x'] + 110) * d_, (py - 4) * (1 - d_) + 968 * d_, (.4 + .5 * g))
        if t < 10.6: lantern(cv, lx_, ly_ - 34, t, on, ang)
        if on > .1: glow(cv, lx_, ly_, 470 * on, a=.34 * on)
        rain(cv, t, .55, 420, .34)
    s.draw = d
    s.cam = [(0, 700, 620, 1.05), (6, 760, 560, 1.15), (7.2, 960, 520, 1.55), (9.0, 820, 620, 1.3), (11, 860, 620, 1.15), (17, 900, 500, 1.3), (19, 940, 470, 1.8), (23, 940, 470, 1.9), (23.6, 880, 560, 1.3), (25.5, 920, 480, 1.7), (28.2, 900, 440, 1.9), (30, 850, 620, 1.25), (34, 800, 780, 1.55)]
    s.grade = ('#9aa2d0', 'mul', .35); s.flash = [2.0, 15.4, 23.4]
    s.amb = dict(rain=1.0, wind=.95)
    s.ev(2.3, 'thunder', .9, 300); s.ev(7.0, 'leaf', 1.0, 960); s.ev(10.6, 'ladder', 1.0, 850); s.ev(15.7, 'thunder', .7, 1500)
    for k in (13.3, 14.3, 15.3, 16.3, 30.3, 31.1): s.ev(k, 'rung', .9, 820)
    for k in np.arange(18.8, 23.0, .62): s.ev(float(k), 'brush', .8, 950)
    for k in np.arange(25.6, 27.8, .56): s.ev(float(k), 'brush', .8, 950)
    s.ev(23.4, 'slip', 1.0, 850); s.ev(23.6, 'thunder', 1.0, 960); s.ev(23.95, 'clank', 1.0, 1100)
    s.fout = 1.6
    return s

# ------------------------------------------------ 12. tong
def s12():
    s = Shot('dawn', 17, 'dawn'); s.fin = 1.8
    m = inbed(s, 'asleep', lean=-1.08, turn=.2)
    o = s.add(Actor('ohu', 1150, 1000, .98, turn=.45, start='sad'))
    o.walk(2.2, 4.1, 1565, step=80)
    m.face(2.0, 'weak'); m.look(2.6, .7, 0, turn=.45)
    m.face(4.4, 'sad'); m.to(4.6, 1.4, lean=-.85)
    o.arm(4.2, .9, l=(-34, -92, -1), r=(34, -94, 1), pl=1., pr=1.)
    o.to(4.6, .9, nod=.4); o.face(4.6, 'scared', eo=0.)    # ko'zini yumib ochadi
    o.arm(5.6, 1.3, l=(-104, -78, -1), r=(104, -80, 1), ease=inout)
    o.face(7.0, 'surprised'); o.to(6.8, .6, nod=-.2); o.face(8.4, 'joy', eo=1.1, squint=.2)
    o.walk(7.8, 9.0, 1170); o.look(8.6, -.9, .2, turn=-.55)
    o.arm(7.6, .8, l=(-34, 104, 1), r=(34, 104, -1), pl=0., pr=0.)
    o.arm(9.2, .8, r=(96, -36, -1), pr=1.)
    m.face(7.4, 'sad'); m.look(8.6, .95, -.15, turn=.62)
    m.face(10.0, 'surprised', pale=.7); m.to(10.0, 1.2, lean=-.55); m.face(12.6, 'awe'); m.face(15.0, 'soft', tear=.45)
    def d(cv, t):
        bed_scene(cv, t, m, light='dawn', curtain=1 - smooth((t - 5.6) / 1.4), wallkw=dict(gone=N_LEAF + 2, wind=.3, painted=True), lap=lambda c_, tt: sketch(c_, 730, 722, 150, 108, fallen=2, ang=-8))
        o.draw(cv, t)
    s.draw = d
    s.cam = [(0, 700, 670, 1.45), (3.5, 960, 600, 1.1), (5.6, 1340, 520, 1.45), (7.4, 1330, 480, 1.55), (9.0, 960, 590, 1.1), (10.6, 1400, 450, 1.75), (12.4, 1400, 450, 1.8), (13.4, 620, 670, 1.8), (17, 620, 660, 1.9)]
    s.amb = dict(birds=.7, clock=.25, wind=.15)
    s.ev(5.6, 'curtain', 1.0, 1560); s.ev(10.0, 'gasp', .8, 600)
    return s

# ------------------------------------------------ 13. shamol, yaproq qimirlamaydi
def s13():
    s = Shot('live', 20, 'hope')
    m = inbed(s, 'soft', lean=-.62, turn=.6, lx=86, ly=60, rx=150, ry=54, pale=.65)
    o = s.add(Actor('ohu', 1000, 1000, .98, turn=-.4, start='soft'))
    m.look(.3, .95, -.15); m.face(2.0, 'awe'); m.face(5.0, 'firm', brow=-.3, mc=.25)
    m.to(5.4, 1.6, lean=-.18, ease=inout)
    m.look(7.2, .5, 0, turn=.45); m.face(7.4, 'happy', mo=.2)
    m.arm(7.6, .8, r=(150, -8, -1), pr=1.)
    o.look(7.8, -.9, .1, turn=-.55); o.face(8.2, 'surprised'); o.face(9.4, 'joy')
    o.arm(8.0, .9, l=(-70, 30, 1), r=(6, 40, -1))
    o.walk(9.2, 10.4, 880, step=60); o.face(10.6, 'happy', mo=.2)
    m.arm(10.8, .9, l=(100, 24, 1), r=(140, 24, -1), pr=.3); o.arm(11.4, .7, l=(-34, 104, 1), r=(34, 104, -1))
    m.face(11.4, 'happy', mo=.1)
    for k in (12.4, 14.4, 16.4):
        m.arm(k, .7, r=(92, -18, -1), ease=inout); m.to(k, .7, nod=.1)
        m.face(k + .5, 'calm', mo=.55, speed=.4); m.face(k + .95, 'content', speed=.45)
        m.arm(k + 1.1, .8, r=(140, 30, -1), ease=inout)
    m.to(12.4, 7.0, pale=0.); m.face(18.4, 'happy', blush=1.0)
    def d(cv, t):
        bed_scene(cv, t, m, light='day', wallkw=dict(gone=N_LEAF + 2, wind=.85, painted=True))
        stool(cv, 880, 930)
        o.draw(cv, t)
        # kosa
        if t < 10.9:
            a = o.hand_world(t, -1)
            u = smooth((t - 9.0) / .4)
            bowl(cv, 880 * (1 - u) + a[0] * u, 806 * (1 - u) + (a[1] - 8) * u, t)
        else:
            a = m.hand_world(t, -1); u = smooth((t - 10.9) / .6); s0 = o.hand_world(10.9, -1)
            bx, by = s0[0] * (1 - u) + (a[0] + 16) * u, (s0[1] - 8) * (1 - u) + (a[1] - 4) * u
            bowl(cv, bx, by, t, 1 - .8 * smooth((t - 12.5) / 6))
            rx, ry = m.hand_world(t, 1)
            line(cv, [(rx - 30, ry + 4), (rx + 10, ry - 2)], 8, '#8c96a0'); cv.drawOval(skia.Rect.MakeXYWH(rx - 42, ry - 4, 22, 15), fillp('#c3ccd4'))
    s.draw = d
    s.cam = [(0, 1340, 500, 1.4), (4.5, 1400, 450, 1.75), (6, 700, 640, 1.6), (8, 880, 640, 1.2), (11, 760, 660, 1.4), (13, 660, 660, 1.75), (20, 660, 650, 1.85)]
    s.amb = dict(wind=.6, birds=.6)
    s.ev(5.6, 'cloth', .7, 620); s.ev(10.9, 'spoon', .8, 800)
    for k in (12.4, 14.4, 16.4): s.ev(k + .55, 'sip', .9, 650)
    s.fout = .9
    return s

# ------------------------------------------------ 14. kunlar o'tib: hakim xabari
def s14():
    s = Shot('news', 19, 'news'); s.fin = 1.2
    m = s.add(Actor('momiq', 640, 1000, .98, turn=.45, start='happy', rx=96, ry=10))
    h = s.add(Actor('hakim', 1140, 1000, .95, turn=.5, start='soft'))
    o = s.add(Actor('ohu', 1520, 1000, .98, turn=-.45, start='happy'))
    m.act(lambda t, P: (P.__setitem__('rx', P['rx'] + math.sin(t * 4.3) * 16 * (1 - smooth((t - 9.6) / .8))), P.__setitem__('ry', P['ry'] + math.sin(t * 2.9) * 12 * (1 - smooth((t - 9.6) / .8)))))
    h.look(2.2, -.9, 0, turn=-.6); o.look(.5, -.9, 0, turn=-.55)
    m.look(3.0, .9, 0, turn=.55); m.face(3.2, 'joy'); h.face(3.6, 'happy', mo=.2)
    h.arm(3.6, .5, l=(-70, 20, 1), pl=1.); h.arm(4.6, .7, l=(-34, 104, 1), pl=0.)
    m.look(5.0, .6, .1, turn=.2); m.face(5.2, 'happy')
    h.walk(5.4, 6.6, 1300, step=60); h.look(6.4, .9, .3, turn=.5); o.look(6.0, -.9, .1, turn=-.6)
    h.face(6.6, 'sad'); h.look(7.6, .8, .7, turn=.6, nod=.4)
    o.face(8.0, 'worried'); o.look(8.6, .9, .6, turn=.5, nod=.4)
    h.arm(9.0, .9, r=(-10, -112, -1), pr=.6); h.to(9.9, .05, hatoff=1.)
    h.arm(10.1, 1.1, r=(-26, 30, -1), ease=inout); h.look(10.4, .2, .8, turn=.2, nod=.55); h.face(10.6, 'closed', mc=-.45)
    o.face(10.4, 'cry', tear=.9); o.to(10.8, 1.2, nod=.65)
    m.look(10.6, .95, 0, turn=.55); m.face(11.0, 'worried')
    m.arm(12.0, 1.0, r=(34, 104, -1)); m.face(13.6, 'scared', mo=.2); m.look(13.8, .9, -.4, turn=.6, nod=-.15)
    m.face(15.6, 'sad'); m.walk(15.6, 18.0, 870, step=70)
    def hat_at(cv, x, y, a=0):
        cv.save(); cv.translate(x, y); cv.rotate(a)
        shade(cv, blob([pt(-44, 4), pt(-40, -40), pt(0, -48), pt(40, -40), pt(44, 4)], .6), '#2f3442')
        shade(cv, blob([pt(-74, 2), pt(0, -10), pt(74, 2), pt(0, 14)], .7), '#2f3442'); cv.restore()
    def d(cv, t):
        room(cv, t, 'clear', 0, dict(gone=N_LEAF + 2, wind=.25, painted=True))
        # molbert va rasmlar taxlami
        for i in range(7): box(cv, 290 - i * 3, 858 - i * 20, 230, 22, ['#f6f0df', '#e9e0c8'][i % 2], 3, 3)
        for a_, b_ in (((770, 1000), (850, 520)), ((960, 1000), (900, 520))): line(cv, [a_, b_], 18); line(cv, [a_, b_], 11, '#8a5d3c')
        box(cv, 760, 590, 220, 260, '#f6f0df', 4, 6)
        cv.save(); cv.clipRect(skia.Rect.MakeXYWH(766, 596, 208, 248))
        line(cv, [(790, 830), (830, 740), (880, 690), (960, 640)], 8, '#7a5234'); leaf(cv, 880, 740, 40, 10, '#c8a22e'); leaf(cv, 838, 690, 26, -30, '#c9862f')
        cv.restore()
        o.draw(cv, t); h.draw(cv, t)
        if t >= 9.9:
            hx, hy = h.hand_world(t, 1); u = smooth((t - 10.1) / 1.1); k_ = smooth((t - 9.9) / .45)
            p = h.pose(t); bb = Body(None, 'hakim', p)
            x0, y0 = p['x'] + (bb.hc[0] - p['turn'] * 8) * h.sc, p['y'] + (bb.hc[1] - 96 * .86) * h.sc
            hat_at(cv, x0 + (hx - 6 - x0) * k_, y0 + (hy - 6 - y0) * k_, -20 * u)
        m.draw(cv, t)
        rx, ry = m.hand_world(t, 1)
        if t < 12.0: brush(cv, rx, ry, -.15 + math.sin(t * 4.3) * .12, '#6f9a3c')
        else: brush(cv, rx, ry, -.15 + smooth((t - 12) / 1) * 1.5, '#6f9a3c')
    s.draw = d
    s.cam = [(0, 860, 660, 1.18), (3, 940, 670, 1.15), (6, 1180, 660, 1.3), (9.0, 1330, 640, 1.55), (12, 1320, 660, 1.6), (13.0, 900, 650, 1.25), (15.0, 700, 620, 1.75), (19, 840, 620, 1.55)]
    s.amb = dict(birds=.4, clock=.35)
    s.ev(9.9, 'cloth', .8, 1270); s.ev(10.2, 'sigh', .6, 1270)
    for k in np.arange(.6, 9.0, 1.45): s.ev(float(k), 'brush', .5, 850)
    s.fout = .9
    return s

# ------------------------------------------------ 15. devor oldida
def s15():
    s = Shot('truth', 24, 'truth'); s.fin = 1.0
    m = s.add(Actor('momiq', 250, 965, .9, turn=.55, start='worried', pale=0.))
    m.hook = scarf
    m.walk(.5, 8.0, 1575, step=78)
    m.look(7.6, .8, -.7, turn=.55, nod=-.3); m.face(8.2, 'awe')
    m.arm(9.6, 1.6, r=(104, -58, -1), pr=1., ease=inout)
    m.face(11.4, 'surprised', mo=.3); m.arm(12.4, .6, r=(80, -40, -1), pr=1.)
    m.arm(13.4, .9, r=(10, 24, -1)); m.look(13.6, .1, .8, turn=.3, nod=.4)     # panjasida bo'yoq
    m.face(14.4, 'awe', brow=.9)
    m.look(15.8, -.9, .8, turn=-.55, nod=.45); m.face(16.4, 'sad')
    m.walk(16.8, 18.2, 1520, step=60); m.to(18.3, .9, crouch=74, lean=-.42)
    m.arm(18.4, .9, l=(-46, 122, 1), pl=1., r=(34, 90, -1), ease=inout)
    m.arm(20.2, 1.0, l=(14, 20, 1), r=(22, 40, -1)); m.to(20.2, 1.0, crouch=0, lean=0)
    m.look(20.6, .9, -.6, turn=.55, nod=-.2); m.face(21.0, 'cry', mc=.1, tear=1.0); m.face(22.6, 'soft', tear=.9, mc=.7)
    def d(cv, t):
        yard(cv, t, sky=('#8fbbd8', '#e8eadc'), win_up=.1, win_down=0, gone=N_LEAF + 2, wind=.3, painted=True)
        # butalar ortida narvon, fonar, palitra
        ladder(cv, 1130, 918, 1490, 896, 40, 8)
        lantern(cv, 1325, 872, t, 0., 82); palette(cv, 1390, 912, .8)
        bush(cv, 1150, 912, .9)
        if t < 19.2: brush(cv, 1452, 916, .15, '#c8a22e')
        m.draw(cv, t)
        lx_, ly_ = m.hand_world(t, -1)
        if t >= 19.2:
            u = smooth((t - 19.2) / .4)
            brush(cv, 1452 + (lx_ + 4 - 1452) * u, 916 + (ly_ - 4 - 916) * u, .15 - 1.35 * u, '#c8a22e')
        rx, ry = m.hand_world(t, 1)
        if t > 11.3:
            cv.drawCircle(rx + 6, ry - 8, 9, fillp('#c8a22e')); cv.drawCircle(rx - 6, ry + 2, 6, fillp('#c8a22e'))
        falling(cv, t, 5, seed=12, x0=200, x1=1200, wind=20)
    s.draw = d
    s.cam = [(0, 560, 660, 1.2), (8, 1560, 670, 1.45), (10, 1670, 720, 2.1), (13, 1670, 720, 2.2), (14.4, 1610, 800, 2.3), (16, 1480, 780, 1.5), (19.6, 1420, 820, 1.7), (21.5, 1570, 730, 2.0), (24, 1630, 690, 1.6)]
    s.amb = dict(wind=.35, birds=.35)
    s.ev(11.3, 'place', .7, 1700); s.ev(18.9, 'wood', .7, 1430); s.ev(1.0, 'door', .6, 200)
    s.fout = 1.0
    return s

# ------------------------------------------------ 16. bo'sh ustaxona
def s16():
    s = Shot('studio', 17, 'farewell'); s.fin = 1.0
    m = s.add(Actor('momiq', -120, 990, .94, turn=.55, start='sad'))
    m.hook = scarf
    m.walk(.3, 5.4, 648, step=66)
    m.look(5.4, .8, -.3, turn=.5); m.face(6.0, 'sad')
    m.arm(6.8, 1.0, r=(106, -56, -1), pr=1.)          # beretkani oladi
    m.arm(8.6, 1.2, r=(-20, 30, -1), l=(20, 36, 1), ease=inout)
    m.look(9.0, .1, .9, turn=.15, nod=.5); m.face(9.4, 'cry', tear=1.0); m.face(11.2, 'content', tear=.9)
    m.look(12.4, .95, -.45, turn=.55, nod=-.2); m.face(12.6, 'soft', tear=.6, mc=.7)
    m.face(14.6, 'firm', brow=-.2, mc=.5, tear=.3)
    def beret_at(cv, x, y, a=0):
        cv.save(); cv.translate(x, y); cv.rotate(a)
        shade(cv, blob([pt(-72, 10), pt(-58, -22), pt(6, -38), pt(84, -18), pt(68, 8), pt(0, -2)]), '#7c2f3b')
        line(cv, [(6, -34), (12, -50)], 7); cv.restore()
    def d(cv, t):
        studio(cv, t, lamp=.25, canvas=1.0, win='day', ladder_=False, gone=N_LEAF + 2, painted=True)
        if t < 7.8: beret_at(cv, 800, 712)
        m.draw(cv, t)
        if t >= 7.8:
            hx, hy = m.hand_world(t, 1); u = smooth((t - 7.8) / .4)
            beret_at(cv, 800 * (1 - u) + hx * u, 712 * (1 - u) + (hy - 6) * u, -8 * u)
        brush(cv, 870, 716, 0, '#c8a22e')
    s.draw = d
    s.cam = [(0, 760, 660, 1.2), (6, 760, 660, 1.4), (9, 640, 720, 1.85), (12, 640, 710, 1.95), (14, 1000, 640, 1.25), (17, 1200, 600, 1.35)]
    s.grade = ('#d8d4e8', 'mul', .2)
    s.amb = dict(clock=.3, birds=.2)
    s.ev(.8, 'door', .7, 100); s.ev(7.8, 'cloth', .7, 800)
    s.fout = 1.0
    return s

# ------------------------------------------------ 17. qishki devor
def s17():
    s = Shot('end', 18, 'end'); s.fin = 1.6
    m = s.add(Actor('momiq', 1565, 965, .9, turn=.55, start='soft'))
    def look_(cv, b, t, when):
        scarf(cv, b, t, when)
    m.hook = look_
    m.look(1.0, .9, -.3, turn=.55, nod=-.1); m.face(5.0, 'happy', mo=.1)
    m.arm(7.0, 1.6, r=(84, -50, -1), pr=1., ease=inout); m.face(9.0, 'content')
    def d(cv, t):
        yard(cv, t, sky=('#8e9ab8', '#d9dfea'), win_up=.95, win_down=.5, gone=N_LEAF + 2, wind=.3, painted=True, snow=True)
        m.draw(cv, t)
        # boshida beretka
        p = m.pose(t); b = Body(None, 'momiq', p)
        hx, hy = p['x'] + (b.hc[0] + 14) * m.sc, p['y'] + (b.hc[1] - 84) * m.sc
        cv.save(); cv.translate(hx, hy); cv.rotate(8 + math.degrees(p['tilt'])); cv.scale(.86, .86)
        shade(cv, blob([pt(-72, 10), pt(-58, -22), pt(6, -38), pt(84, -18), pt(68, 8), pt(0, -2)]), '#7c2f3b'); line(cv, [(6, -34), (12, -50)], 7); cv.restore()
        rx, ry = m.hand_world(t, -1); brush(cv, rx, ry, 1.2, '#c8a22e')
        snowfall(cv, t)
    s.draw = d
    s.cam = [(0, 1720, 722, 3.4), (3.5, 1720, 722, 3.0), (9.5, 1420, 660, 1.35), (13, 960, 500, .92), (18, 960, 480, .9)]
    def o(cv, t):
        a = window_alpha(t, 10.0, 17.0, 1.2)
        text(cv, "Shoh asar — bir yurakni yashashga qaytargani.", 960, 140, 54, '#fff6e0', a)
        text(cv, "O. Henry. Oxirgi yaproq", 960, 205, 32, '#fff6e0', a * .85, False)
    s.over = o
    s.amb = dict(wind=.4)
    s.fout = 2.2
    return s

BUILD = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17]

def build():
    shots = [f().bake() for f in BUILD]
    t = 0.
    for sh in shots:
        sh.start = t; t += sh.dur
    return shots
