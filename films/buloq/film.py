"""BULOQ - so'zsiz multfilm. Sahnalar ketma-ketligi (har biri o'z joyi, kamerasi, harakati va tovush belgilari)."""
import math, skia
from kit import *
import chars, sets
from sets import Cam, cup, jug, sprout, leafcup
from anim import Actor
from fx import *

GY = 955  # qahramonlar yuradigan chiziq

class Shot:
    def __init__(s, name, dur, music, amb, grade=None, trans='cut'):
        s.name, s.dur, s.music, s.amb, s.grade, s.trans = name, dur, music, amb, grade, trans
        s.actors = []; s.ev = []; s.cam = [(0, 960, 540, 1.0)]; s.shakes = []
        s.bg = lambda cv, t, c: None; s.back = []; s.front = []; s.fg = None; s.over = []; s.mid = None
    def a(s, *args, **kw):
        x = Actor(*args, **kw); s.actors.append(x); return x
    def sfx(s, t, n, g=1.0): s.ev.append((t, n, g))
    def camera(s, t):
        K = s.cam; c = K[0]
        for i, k in enumerate(K):
            if t >= k[0]:
                if i+1 < len(K):
                    n = K[i+1]; u = sm(seg(t, k[0], n[0]))
                    c = (t, lerp(k[1], n[1], u), lerp(k[2], n[2], u), k[3]*(n[3]/k[3])**u)
                else: c = k
        x, y, z = c[1], c[2], c[3]*(1+.008*t/max(s.dur, 1))
        for t0, amp in s.shakes:
            if t0 <= t < t0+.6:
                d = amp*math.exp(-(t-t0)*7); x += math.sin((t-t0)*63)*d; y += math.cos((t-t0)*71)*d
        return Cam(x, y, z)
    def events(s):
        ev = list(s.ev)
        for a in s.actors: ev += a.auto_events(s.dur)
        return sorted(ev)
    def render(s, cv, t):
        c = s.camera(t)
        s.bg(cv, t, c)
        c.layer(cv, 1)
        for f in s.back: f(cv, t)
        order = sorted(s.actors, key=lambda a: (a.z, a.pos(t)[1]))
        for a in order:
            if a.z < 0: a.draw(cv, t)
        if s.mid:
            cv.restore(); s.mid(cv, t, c); c.layer(cv, 1)
        for a in order:
            if a.z >= 0: a.draw(cv, t)
        for f in s.front: f(cv, t)
        cv.restore()
        if s.fg: s.fg(cv, t, c)
        g = s.grade(t) if callable(s.grade) else s.grade
        if g: cv.drawRect(skia.Rect(0, 0, W, H), fill(g, 1, blend=skia.BlendMode.kMultiply))
        for f in s.over: f(cv, t, c)

SHOTS = []
def shot(fn): SHOTS.append(fn); return fn

def stone(cv, x, y, r=20, c='#a89cb0'):
    shape(cv, smooth([(x-r, y), (x-r*.5, y-r*.8), (x+r*.6, y-r*.7), (x+r, y), (x+r*.3, y+r*.6), (x-r*.6, y+r*.5)]), c, '#40344a', 2.6, .3)
def holdstone(r=17):
    return lambda cv, h, t: stone(cv, h[0]+8, h[1]-6, r)
def holdcup(water=1.0, s=1.0, tilt=None):
    def f(cv, h, t):
        cv.save(); cv.translate(h[0]+10, h[1]-6)
        if tilt: cv.rotate(tilt(t))
        cup(cv, 0, 0, water, s); cv.restore()
    return f
def holdjug(s=.6, c='#f0c050'):
    return lambda cv, h, t: jug(cv, h[0]+14, h[1]+22, s, c)
def shaking(amp=3, f=38):
    def g(P, t):
        P['lean'] += math.sin(t*f)*amp*.5; P['hx'] += math.sin(t*f*1.1)*amp; P['bob'] += math.cos(t*f*.9)*amp*.6
    return g
def headshake(amp=.7, f=13):
    def g(P, t): P['turn'] += math.sin(t*f)*amp-.3; P['hr'] += math.sin(t*f)*6
    return g
def nod(f=9):
    def g(P, t): P['hy'] += abs(math.sin(t*f))*12; P['hr'] += abs(math.sin(t*f))*7
    return g
def laughing(P, t):
    P['bob'] += -abs(math.sin(t*14))*9; P['hr'] += math.sin(t*14)*5; P['mo'] *= .55+.45*abs(math.sin(t*14))

# ================================================================ 1-PARDA: vodiy
@shot
def s_title():
    s = Shot('title', 9.0, 'intro', dict(wind=.35, birds=.5, water=.15), trans='fade')
    s.cam = [(0, 960, 250, 1.18), (2.0, 960, 260, 1.18), (8.6, 960, 560, 1.0)]
    s.bg = lambda cv, t, c: sets.valley(cv, c, t, 1, 'dawn' if t < .01 else 'gold')
    def birds(cv, t, c):
        for i in range(7): bird(cv, t, -100+t*150+i*56-(i % 2)*20, 260+i*23+math.sin(t+i)*14, .8, phase=i)
    s.over.append(birds)
    def title(cv, t, c):
        a = sm(seg(t, 1.4, 2.6))*(1-sm(seg(t, 6.4, 7.6)))
        if a <= 0: return
        text(cv, 'BULOQ', 960, 330 - 20*sm(seg(t, 1.4, 3)), 210, a, spacing=18)
        text(cv, 'soʻzsiz multfilm', 960, 408, 46, a*sm(seg(t, 2.4, 3.4)), italic=True)
    s.over.append(title)
    s.sfx(1.4, 'chime', .8)
    return s

@shot
def s_valley():
    s = Shot('valley', 6.0, 'life', dict(birds=.7, water=.5, wind=.15), trans='dissolve')
    s.cam = [(0, 960, 620, 1.05), (6, 1000, 770, 1.55)]
    s.bg = lambda cv, t, c: sets.valley(cv, c, t, 1, 'gold')
    q = s.a('squirrel', 300, 930, .7); q.move(.6, 2.6, 900, 930, 'run').key(2.7, 'surprised').move(3.2, 5.2, 300, 930, 'run')
    q.holds(3.0, 6, lambda cv, h, t: stone(cv, h[0]+6, h[1]-8, 20, '#b8783a'))
    r = s.a('rabbit', 1900, 940, .7, -1)
    for i in range(5): r.jump(.5+i*.9, .55, x=1830-i*130, h=80)
    r.key(0, 'happy')
    s.front.append(lambda cv, t: [butterfly(cv, t+i, 700+i*260+math.sin(t*1.4+i*2)*80, 800+math.sin(t*2.3+i)*60, ['#ff8ad0', '#ffd040', '#90c0ff'][i], 1) for i in range(3)])
    return s

@shot
def s_squirrel():
    s = Shot('squirrel', 8.5, 'life', dict(birds=.6, water=.25), trans='cut')
    s.cam = [(0, 560, 620, 1.45), (3.4, 560, 600, 1.55), (6, 520, 500, 2.0), (8.5, 520, 500, 2.05)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, 1, 1, 'gold')
    sl = s.a('sloth', 535, 582, 1.0, 1, z=-.5, pose='sleep'); sl.key(0, anx=.12, any=-1.02, afx=-.06, afy=-1.02, fny=.06, ffy=0, turn=.2, dur=0)
    def swing(P, t):
        k = math.exp(-t*1.1); P['rot'] += math.sin(t*6.2)*17*k
    sl.add(2.35, 7, swing); sl.add(0, 8.5, lambda P, t: P.__setitem__('rot', P['rot']+math.sin(t*1.4)*2.5))
    sl.key(4.6, eo=.42, gx=-.6, dur=.5).key(4.6, br=.7).key(6.1, eo=0, br=-.2, ms=1, dur=.7).sfx(4.7, 'yawn', .6).sfx(6.3, 'snore', .7)
    q = s.a('squirrel', -150, GY, .95, z=1)
    q.move(.3, 1.3, 240, GY, 'run').key(1.35, 'surprised').key(1.7, 'determined')
    q.move(1.9, 2.7, 820, GY, 'run').move(3.6, 4.5, 60, GY, 'run').key(4.6, 'happy').move(5.6, 6.5, 1100, GY, 'run').move(7.2, 8.2, 300, GY, 'run')
    q.holds(3.6, 4.6, lambda cv, h, t: stone(cv, h[0]+4, h[1]-10, 19, '#b8783a'))
    q.holds(7.2, 8.4, lambda cv, h, t: stone(cv, h[0]+4, h[1]-10, 19, '#b8783a'))
    for tt in (.3, 1.9, 3.6, 5.6, 7.2): s.sfx(tt, 'zip', .7)
    for tt in (2.3,): s.sfx(tt, 'swoosh', 1.0); s.sfx(tt+.05, 'boing', .35)
    s.front.append(lambda cv, t: (dust(cv, t, .3, -100, GY, 8), dust(cv, t, 1.9, 250, GY, 10), dust(cv, t, 3.6, 800, GY, 10), dust(cv, t, 5.6, 70, GY, 10), zzz(cv, t, 600, 320, 1) if t > 6.4 or t < 2.2 else None))
    return s

@shot
def s_rabbit_turtle():
    s = Shot('dance', 8.0, 'dance', dict(birds=.5, water=.4), trans='cut')
    s.cam = [(0, 1150, 800, 1.7), (4, 1150, 800, 1.7), (8, 900, 820, 1.75)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, 1, 1, 'gold')
    s.fg = lambda cv, t, c: sets.spring_front(cv, c, t, 1)
    r = s.a('rabbit', 1360, GY, 1.0, -1, pose='happy')
    r.key(.3, anx=.8, any=-.55, afx=-.8, afy=-.1, lean=-8, hr=-10, dur=.5, ffy=.0)
    r.key(1.2, anx=-.6, any=-.1, afx=.8, afy=-.6, lean=9, hr=9, dur=.55)
    r.jump(1.9, .8, x=1230, h=130).turn(2.3, 1).turn(2.6, -1)
    r.key(2.8, anx=.3, any=-1, afx=-.3, afy=-1, lean=0, hr=-12, fny=.35, fnx=-.3, dur=.4)
    r.key(3.8, anx=.75, any=.05, afx=-.75, afy=.05, fny=0, fnx=0, lean=-5, dur=.5)
    r.jump(4.4, .8, x=1340, h=100).key(5.3, anx=.45, any=.55, afx=.3, afy=.6, lean=16, hr=8, blush=1, dur=.5)
    tu = s.a('turtle', 560, GY+22, 1.0, z=1); tu.move(0, 8, 830, GY+22, 'slow')
    tu.holds(0, 8, holdcup(1, .9)); tu.key(0, 'smile', anx=.55, any=.45, dur=0).key(4.2, gx=1, gy=-.3).key(5.4, 'happy', anx=.55, any=.45)
    s.front.append(lambda cv, t: (snail(cv, t, 660+t*62, GY+52), [cv.drawPath(oval(1320+math.sin(t*1.5+i*2)*150, 700+((t*60+i*70) % 260), 9, 5, t*120+i*40), fill('#ffb0c8')) for i in range(9)]))
    for tt in (.3, 1.2, 2.8, 3.8): s.sfx(tt, 'twirl', .6)
    return s

@shot
def s_bear():
    s = Shot('bear', 8.0, 'bear', dict(birds=.4, wind=.2), trans='cut')
    s.cam = [(0, 900, 740, 1.35), (5.2, 900, 740, 1.4), (5.8, 900, 800, 1.55)]
    s.bg = lambda cv, t, c: sets.valley(cv, c, t, 1, 'noon', 0, True)
    b = s.a('bear', 860, GY, 1.0, pose='determined')
    b.key(.2, 'kneel', anx=.55, any=.75, afx=.55, afy=.75).key(1.0, 'carry', bob=0, lean=-3, dur=.7)
    b.add(.9, 1.8, shaking(3)); b.sfx(.5, 'grunt_low', .8)
    b.key(2.1, ms=1, mo=.1, eo=.55, bt=.3, gx=1, hr=-8, dur=.3).key(3.0, br=.9, gx=1)
    b.key(3.9, 'surprised', anx=-.42, any=-.9, afx=.62, afy=-.86)
    b.key(4.35, anx=.5, any=.5, afx=.1, afy=.6, dur=.18, ease='snap')
    b.key(4.85, 'scared', anx=.6, any=-.5, afx=-.6, afy=-.5, mo=1, eo=1.4, dur=.12)
    b.key(5.5, 'cry', fny=.5, fnx=.5, anx=.55, any=.55, afx=.3, afy=.6, mo=.7)
    for i in range(4): b.jump(5.5+i*.55, .42, x=860+(40 if i % 2 == 0 else -20), h=55)
    def logf(cv, t):
        if t < 1.0:
            u = sm(seg(t, .3, 1.0)); y = lerp(GY-24, GY-398, u)
        elif t < 4.35: y = GY-398+math.sin(t*5)*4 + (math.sin(t*40)*3 if t > 3.3 else 0)
        elif t < 4.8:
            u = seg(t, 4.35, 4.8); y = lerp(GY-398, GY-52, u*u)
        else: y = GY-34
        x = 860 + (0 if t < 4.35 else 50*seg(t, 4.35, 4.8))
        rot = 0 if t < 4.8 else 40*sm(seg(t, 5.2, 5.8))
        log(cv, x-170+rot*3, y-rot*.2, x+180+rot*3, y+(6 if t < 4.8 else 0), 62)
    s.front.append(logf)
    s.front.append(lambda cv, t: (impact(cv, t, 4.8, 930, GY-30), dust(cv, t, 4.8, 930, GY, 16, 1.3)))
    s.shakes.append((4.8, 17)); s.sfx(4.8, 'thud_big', 1.0); s.sfx(4.86, 'yelp', 1.0); s.sfx(3.6, 'creak', .5); s.sfx(2.3, 'chuckle_low', .7)
    return s

@shot
def s_wolf_fox():
    s = Shot('wolf', 9.0, 'mischief', dict(birds=.4, water=.45), trans='cut')
    s.cam = [(0, 900, 790, 1.5), (4, 900, 790, 1.55), (6, 960, 800, 1.6)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, 1, 1, 'noon')
    f = s.a('fox', 620, GY, 1.0, pose='sly'); f.key(0, anx=.5, any=.35, afx=.45, afy=.4, gx=.2, gy=.8, hr=10, dur=0)
    f.key(2.2, gx=1, gy=0, hr=0).key(5.0, 'laugh', anx=.62, any=-.02, afx=.3, afy=.6).add(5.0, 7.4, laughing).sfx(5.1, 'snicker', 1.0)
    f.key(7.5, 'smug', anx=.5, any=.35)
    w = s.a('wolf', 850, GY, 1.0, -1, pose='happy')
    w.key(.4, 'surprised', turn=-.2).key(1.0, 'determined', mo=.5, ms=1, anx=.7, any=.5)
    xs = [(1.2, 1.65, 1010), (1.65, 2.1, 840), (2.1, 2.5, 1040), (2.5, 2.9, 860), (2.9, 3.3, 1060), (3.3, 3.75, 900)]
    for t0, t1, x in xs: w.move(t0, t1, x, GY, 'run'); w.sfx(t0, 'swoosh', .5)
    w.key(3.75, 'scared', mo=.9, eo=1.4).jump(4.0, .6, x=1140, y=915, h=150).key(4.0, rot=0).key(4.1, rot=-55, anx=.6, any=-.7, afx=-.6, afy=-.7, dur=.45, ease='soft')
    w.key(4.62, rot=-10, bob=40, fny=.5, ffy=.4, anx=.4, any=.3, dur=.1).key(5.6, 'sad', dizzy=1, rot=0, bob=44, fny=.3, ffy=.25, dur=.4).key(7.3, 'happy', dizzy=0, dur=.2)
    s.shakes.append((4.6, 8)); s.sfx(4.6, 'splash_big', 1.0); s.sfx(5.7, 'dizzy', .8); s.sfx(3.8, 'yelp', .5)
    def coins(cv, t):
        if t < 5.0:
            for i in range(3): coin(cv, 690+i*4, GY-112-i*9, 1, 0)
            u = (t*1.6) % 1
            coin(cv, 700, GY-145-math.sin(u*math.pi)*90, 1.1, u*12)
    s.front.append(coins)
    for i in range(7): s.sfx(.25+i*.62, 'coin', .5)
    s.front.append(lambda cv, t: (splash(cv, t, 4.6, 1140, 850, 1.3, 40, 1.2), splash(cv, t, 4.9, 1120, 850, .8, 16), stars(cv, t, 1140, 640) if 5.4 < t < 7.2 else None))
    def rim(cv, t):
        if t > 4.62:   # hovuzning old devori bo'rini to'sadi
            cv.save(); cv.clipRect(skia.Rect(960, 842, 1360, 1000)); sets.basin(cv, t, 1, 1150, 882); cv.restore()
    s.front.insert(0, rim)
    return s

@shot
def s_tiger():
    s = Shot('tiger', 7.0, 'noble', dict(birds=.6, wind=.3), trans='dissolve')
    s.cam = [(0, 960, 700, 1.5), (7, 1000, 640, 1.85)]
    s.bg = lambda cv, t, c: sets.valley(cv, c, t, 1, 'gold', 0, False)
    g = s.a('tiger', 930, GY, 1.05, pose='smile')
    g.key(0, eo=0, anx=.14, any=.92, dur=0).key(1.0, eo=.95, gx=.8, dur=.8).key(1.6, anx=.68, any=.02, hr=4, dur=.8, ease='soft')
    g.key(1.7, anx=1.02, any=-.12, dur=.8).key(3.2, gx=1, gy=-.2, ms=1, br=.5).key(4.9, anx=1.0, any=-.35, dur=.3).key(5.2, gy=-1, hr=-9, happy=.0).key(5.9, 'smile', anx=.2, any=.9, happy=1, dur=.8, ease='soft')
    def bd(cv, t):
        hx, hy = 1010, GY-292
        if t < 3.0:
            u = sm(seg(t, 1.2, 3.0)); songbird(cv, t, lerp(1500, hx, u), lerp(360, hy, u)-math.sin(u*math.pi)*80, 1.2, -1, u < .97)
        elif t < 5.0: songbird(cv, t, hx, hy + math.sin(t*9)*1.5, 1.2, -1)
        else:
            u = seg(t, 5.0, 7.0); songbird(cv, t, hx+u*520, hy-u*u*520-u*90, 1.2, 1, True)
    s.front.append(bd)
    s.sfx(1.3, 'chirp', .8); s.sfx(3.1, 'chirp', 1.0); s.sfx(4.0, 'chirp', .9); s.sfx(5.05, 'flutter', .9)
    return s

@shot
def s_peacock():
    s = Shot('peacock', 15.0, 'proud', dict(birds=.4, water=.4), trans='cut')
    s.cam = [(0, 1000, 760, 1.45), (4.4, 1000, 760, 1.5), (5.2, 800, 800, 1.55), (8.4, 1050, 790, 1.7), (9.6, 1050, 760, 1.9), (12, 880, 800, 1.7), (15, 700, 850, 2.2)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, 1, 1, 'noon')
    pc = s.a('peacock', 1650, GY, 1.0, -1, pose='smug')
    pc.move(0, 2.6, 1120, GY, 'walk').holds(0, 8.0, holdjug(.62)).key(0, anx=.66, any=.3, dur=0)
    pc.key(2.8, fan=1, dur=.6).key(2.8, 'smug', anx=.66, any=.3, afx=-.8, afy=-.2, hr=-12).sfx(2.85, 'fan', 1.0).sfx(3.3, 'sparkle', .8)
    r = s.a('rabbit', 1430, GY-8, .95, -1, z=-.2); r.key(0, 'smile').key(3.1, 'surprised').key(4.4, 'smile')
    p = s.a('puppy', 100, GY+10, 1.0, pose='happy', z=1)
    p.holds(0, 7.2, holdcup(1, 1.0)).key(0, anx=.6, any=.4, afx=.55, afy=.45, dur=0)
    p.move(3.6, 7.0, 870, GY+10, 'walk').add(3.6, 7.0, lambda P, t: (P.__setitem__('gy', -1), P.__setitem__('hr', P['hr']-13)))
    s.front.append(lambda cv, t: butterfly(cv, t, lerp(260, 1000, seg(t, 3.4, 7.0))+math.sin(t*5)*30, 650+math.sin(t*3.3)*45, '#ffd040', 1.2) if 3.4 < t < 8.5 else None)
    p.key(7.0, 'scared', dur=.12).jump(7.05, .45, x=980, h=60).key(7.1, rot=55, anx=.95, any=-.2, afx=.9, afy=-.35, dur=.4, ease='soft')
    p.key(7.55, rot=82, bob=-16, mo=.3, dur=.08).key(8.6, 'sad', rot=0, bob=16, dur=.45).key(8.6, fny=0)
    p.key(10.4, 'scared', sweat=1).key(12.2, 'cry', tear=.0, mo=0, dur=.5).key(13.4, tear=1, gy=.4)
    s.sfx(7.0, 'slip', 1.0); s.sfx(7.55, 'thud', .9); s.sfx(7.6, 'splash', 1.0); s.sfx(9.0, 'drip', .8); s.sfx(9.5, 'drip', .7); s.sfx(12.4, 'whimper', 1.0)
    s.shakes.append((7.55, 8))
    def fly(cv, t):
        if 7.2 <= t < 7.6:
            u = seg(t, 7.2, 7.6); cv.save(); cv.translate(lerp(960, 1100, u), lerp(GY-90, GY-190, u)); cv.rotate(u*160); cup(cv, 0, 0, 1); cv.restore()
        elif t >= 7.6:
            u = seg(t, 7.6, 8.1); cv.save(); cv.translate(lerp(1100, 1240, u), lerp(GY-190, GY, u*u)); cv.rotate(160+u*200); cup(cv, 0, 0, 0); cv.restore()
        splash(cv, t, 7.55, 1070, GY-150, 1.1, 34, 1.0)
        if t > 8.0:   # kamzuldagi ho'l dog'
            a = 1
            cv.drawPath(oval(1105, GY-128, 20, 30, 12), fill('#1c4a70', .5*a)); cv.drawPath(oval(1094, GY-96, 9, 12), fill('#1c4a70', .45))
    s.front.append(fly)
    pc.key(7.6, 'surprised', fan=1, anx=.66, any=.1, dur=.12).key(8.9, gx=.6, gy=1, hr=14, mo=.3, br=.9).key(9.8, 'angry', fan=1, dur=.2, anx=.5, any=.4, afx=.3, afy=.5)
    pc.key(10.4, anx=.95, any=-.3, mo=.7, gx=1, gy=.6, dur=.15).add(10.4, 11.8, shaking(4, 30)); pc.sfx(10.4, 'squawk', 1.0).sfx(11.2, 'squawk', .8)
    pc.key(12.0, 'smug', hr=-14, eo=.3, anx=.2, any=.9, fan=0, dur=.45).sfx(12.3, 'hmph', 1.0).move(12.8, 15, 1700, GY, 'walk')
    tu = s.a('turtle', -200, GY+40, .95, z=2, pose='sad'); tu.move(11.4, 15, 560, GY+40, 'walk').key(12, 'smile', br=.6, bt=-.6)
    r.key(7.7, 'surprised').key(10.6, 'sad')
    return s

# ================================================================ 2-PARDA: qurg'oqchilik
@shot
def s_storm():
    s = Shot('storm', 9.0, 'storm', dict(rain=.8, wind=.7), trans='fade', grade=lambda t: '#8a8ac8')
    s.cam = [(0, 960, 420, 1.0), (2.4, 960, 300, 1.25), (4.4, 1000, 640, 1.1), (9, 1000, 650, 1.25)]
    def rockpos(t):
        if t < 2.6: return (1600+math.sin(t*45)*(5 if t > 1.4 else 0), 40), 0
        u = seg(t, 2.6, 4.0)
        y = lerp(40, 690, u*u); x = lerp(1600, 1000, u); r = -200*u
        if t > 4.0: y = 690-abs(math.sin((t-4.0)*11))*46*math.exp(-(t-4.0)*4); x = 1000; r = -200
        return (x, y), r+200*(1 if t > 2.6 else 0)*0
    def bg(cv, t, c):
        (x, y), r = rockpos(t)
        sets.gorge(cv, c, t, (x, y), r, 'storm', min(1, .55+.45*seg(t, 4, 9)), 0, seg(t, 4, 6)*.3, 0, t > 4.1, 0)
    s.bg = bg
    def ledge(cv, t):
        u = sm(seg(t, 2.6, 3.4))
        shape(cv, smooth([(1400+u*40, 262+u*500), (1560, 232+u*520), (1760, 240+u*40), (1760, 330+u*40), (1600, 320+u*480)], True, 1/8), '#a8786a', '#4a2c34', 4, .3)
    s.back.append(ledge)
    s.over.append(lambda cv, t, c: rain(cv, t))
    def bolt(cv, t, c):
        for t0, x in ((1.3, 1500), (2.5, 1150), (6.4, 420)):
            u = t-t0
            if 0 <= u < .35:
                cv.drawRect(skia.Rect(0, 0, W, H), fill('#e8f0ff', .65*(1-u/.35)))
                if u < .18:
                    r = rnd(int(x)); px, py = x, -20
                    p = skia.Path(); p.moveTo(px, py)
                    while py < 420: px += r.uniform(-60, 60); py += r.uniform(35, 80); p.lineTo(px, py)
                    cv.drawPath(p, stroke('#c8d8ff', 16, .6, blur=10)); cv.drawPath(p, stroke('#ffffff', 5))
    s.over.append(bolt)
    for t0, g in ((1.35, .8), (2.55, 1.0), (6.45, .7)): s.sfx(t0, 'thunder', g)
    s.sfx(2.6, 'rumble', 1.0); s.sfx(4.0, 'rock_crash', 1.0); s.sfx(4.45, 'thud_big', .6); s.sfx(1.6, 'crack', .8)
    s.shakes += [(2.5, 12), (4.0, 36), (4.4, 12)]
    s.front.append(lambda cv, t: (dust(cv, t, 4.0, 1000, 900, 34, 3.0, '#a89890', 2.0), dust(cv, t, 4.0, 900, 870, 20, 2.0, '#c8b8a8', 1.4)))
    return s

@shot
def s_drip():
    s = Shot('drip', 13.0, 'worry', dict(wind=.35), trans='fade')
    s.cam = [(0, 1150, 700, 2.0), (3.6, 1150, 710, 2.05), (5.2, 960, 740, 1.3), (10, 960, 730, 1.35), (13, 960, 480, 1.2)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, .82, max(0, 1-seg(t, .3, 4.2)), 'morning')
    def drips(cv, t):
        for t0 in (3.0, 3.9, 5.4):
            u = seg(t, t0, t0+.42)
            if 0 < u < 1: cv.drawPath(oval(1194, 706+u*u*130, 6, 10), fill('#8ee0f0'))
    s.back.append(drips)
    for t0, g in ((3.4, 1.0), (4.3, 1.0), (5.8, 1.0)): s.sfx(t0, 'drip', g)
    b = s.a('bear', 1580, GY, .95, -1, pose='think'); b.move(3.6, 5.4, 1520, GY, 'walk').key(5.6, 'sad').key(9.6, 'think', gy=-1, gx=1)
    w = s.a('wolf', 800, GY+6, .95, z=.5, pose='sad')
    w.key(4.6, anx=.6, any=-.5, afx=.55, afy=-.45, hr=-22, mo=.8, eo=.8, dur=.5).holds(4.0, 8.4, lambda cv, h, t: (cv.save(), cv.translate(h[0]-8, h[1]-4), cv.rotate(lerp(0, 165, sm(seg(t, .6, 1.2)))+(math.sin(t*28)*8 if 1.6 < t < 2.8 else 0)), jug(cv, 0, 28, .6), cv.restore()))
    w.add(5.6, 6.8, shaking(2, 28)).sfx(5.7, 'shake_jug', .8).key(7.2, gx=.3, gy=-.6, br=1, mo=1).key(8.4, 'sad')
    r = s.a('rabbit', 1360, GY+22, .9, -1, z=1, pose='sad'); r.key(9.8, 'think', gy=-1)
    fo = s.a('fox', 600, GY-4, .95, pose='think'); fo.key(6, 'sly', eo=.6).key(10, gy=-1, gx=1)
    q = s.a('squirrel', 1700, GY+30, .95, -1, z=2, pose='sad'); q.move(2.6, 4.0, 1250, GY+30, 'run').key(4.2, 'surprised').key(6.0, 'sad')
    p = s.a('puppy', 960, GY+40, .95, z=2, pose='sad'); p.holds(0, 13, holdcup(.6, .9)).key(0, anx=.55, any=.45, afx=.5, afy=.5, dur=0).key(5.9, gx=.7, gy=-.7).key(9.9, gy=-1)
    for a in (b, w, r, fo, q, p): a.key(10.4+a.seed*.03, 'sad', gy=-.9, gx=.9, hr=-10, hy=0, lean=-3)
    s.sfx(1.0, 'water_die', .9); s.sfx(10.8, 'sigh', .9)
    return s

@shot
def s_drought():
    s = Shot('drought', 8.0, 'drought', dict(wind=.6, cicada=.7), trans='dissolve', grade=lambda t: mix('#ffffff', '#ffe2b0', sm(seg(t, 0, 6))))
    s.cam = [(0, 960, 540, 1.0), (8, 900, 640, 1.2)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, .82*(1-sm(seg(t, .5, 6.0))), 0, 'morning' if t < 1.6 else 'heat')
    s.over.append(lambda cv, t, c: leaves(cv, t, int(46*math.sin(math.pi*seg(t, .3, 7.8))), speed=170))
    sl = s.a('sloth', 560, GY+10, .95, pose='sit tired'); sl.key(0, eo=.15, dur=0).add(1, 7, lambda P, t: (P.__setitem__('anx', .5+math.sin(t*3)*.3), P.__setitem__('any', .1)))
    q = s.a('squirrel', 1800, GY+20, .9, -1, pose='tired'); q.move(1.0, 7.6, 1000, GY+20, 'slow')
    s.sfx(2.0, 'crack', .6); s.sfx(3.6, 'crack', .7); s.sfx(4.8, 'crack', .5); s.sfx(5.6, 'pant', .7); s.sfx(2.6, 'hawk', .8)
    s.front.append(lambda cv, t: bird(cv, t*.3, 300+t*190, 230+math.sin(t*1.2)*60, 1.5, '#4a3028'))
    return s

@shot
def s_hoard():
    s = Shot('hoard', 13.0, 'greed', dict(wind=.3, cicada=.35), trans='cut', grade='#fff0d0')
    s.cam = [(0, 960, 660, 1.3), (4.4, 960, 700, 1.4), (6, 1100, 760, 1.6), (9.4, 1100, 760, 1.65), (10.6, 880, 800, 1.7)]
    gate = lambda t: .8*(1-sm(seg(t, 3.0, 3.8)))
    s.bg = lambda cv, t, c: sets.palace(cv, c, t, 'heat', gate(t))
    s.mid = lambda cv, t, c: sets.palace(cv, c, t, 'heat', gate(t), front=True)
    pc = s.a('peacock', 780, GY-55, .95, z=-1, pose='smug')
    pc.holds(0, 2.6, holdjug(.75, '#c87840')).key(0, anx=.6, any=.35, afx=.55, afy=.4, dur=0).move(.2, 2.4, 950, GY-55, 'walk')
    pc.key(2.6, 'kneel', anx=.7, any=.7).key(3.2, 'determined', anx=.8, any=.2, turn=.4).sfx(2.7, 'pottery', .8).sfx(3.8, 'gate', 1.0).sfx(4.1, 'lock', 1.0)
    pc.key(6.6, 'smug', eo=.35).add(7.2, 8.8, headshake(.8, 11)).key(9.0, 'smug', hr=-16, anx=-.2, any=.6, afx=.2, afy=.6).sfx(9.1, 'hmph', 1.0).turn(9.8, -1).sfx(11.2, 'chuckle', .5)
    pc.key(11.0, 'happy', anx=.9, any=.2, lean=14)
    b = s.a('bear', 1640, GY+30, .95, -1, z=1, pose='tired')
    b.move(3.6, 6.0, 1190, GY+30, 'slow').key(6.1, 'sad', anx=.85, any=.15, afx=.7, afy=.3, br=1, gx=1).key(9.3, 'surprised').key(10.2, 'sad', lean=14, hr=18)
    b.holds(3.6, 13, lambda cv, h, t: jug(cv, h[0]+10, h[1]+30, .55, '#8a8a9a')).sfx(6.2, 'whine_low', .8).sfx(10.5, 'sigh_low', 1.0)
    r = s.a('rabbit', 1900, GY+50, .9, -1, z=2, pose='tired'); r.move(8.4, 11.4, 1420, GY+50, 'slow').key(11.6, 'cry', mo=.1)
    s.front.append(lambda cv, t: sparkle(cv, t, 900, 800, 90, 60, 4, 3))
    return s

@shot
def s_fox():
    s = Shot('steal', 16.0, 'sneak', dict(night=.35, wind=.2), trans='dissolve', grade='#c8a0c8')
    s.cam = [(0, 700, 800, 1.6), (6, 900, 800, 1.55), (8.2, 1000, 740, 1.45), (12, 1000, 740, 1.5), (13.4, 700, 810, 1.7)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, 0, 0, 'evening')
    tu = s.a('turtle', 520, GY+10, 1.0, pose='sleep sit'); tu.key(13.2, eo=1.0, mo=.2, br=.8, gx=1, gy=-.3, hr=0, dur=.3).key(14.4, 'smile', eo=1, gx=1)
    s.sfx(.6, 'snore_small', .7); s.sfx(2.4, 'snore_small', .6)
    f = s.a('fox', 1700, GY, 1.0, -1, z=1, pose='sly')
    f.move(.6, 4.4, 690, GY, 'sneak').add(.6, 4.4, lambda P, t: P.__setitem__('gx', math.sin(t*3)))
    f.key(4.6, 'kneel', anx=.85, any=.72, afx=.6, afy=.7, dur=.5).key(5.4, 'sly', anx=.6, any=.4, afx=.5, afy=.5).holds(5.2, 11.9, holdcup(1, 1.1))
    f.turn(5.8, 1).move(6.0, 7.4, 900, GY, 'sneak')
    f.key(7.5, 'scared', dur=.12).jump(7.5, .4, x=880, h=50).sfx(7.55, 'yelp', .7)
    f.key(8.6, 'scared', hr=-14, gy=-1, anx=.5, any=.3).key(10.2, 'sad', gy=.8).turn(10.9, -1).move(11.0, 12.0, 660, GY, 'walk')
    f.key(12.0, 'kneel', anx=.85, any=.72, afx=.6, afy=.7).key(13.6, 'sad', gx=.2)
    f.key(14.8, 'sad', gy=-.6, br=.8).key(15.2, ms=.3, mo=0)
    g = s.a('tiger', 1800, GY+6, 1.05, -1, pose='determined')
    g.move(5.8, 7.5, 1160, GY+6, 'walk').key(7.55, 'angry', ms=-.3, lean=2, anx=.18, any=.92, gy=.6, hr=8)
    g.key(8.8, anx=.75, any=.1, br=-.3).key(10.3, anx=.82, any=.45, mo=0, bt=.5)
    g.key(12.2, 'smile', anx=.2, any=.9, gx=1, gy=.7).move(12.6, 13.6, 850, GY+6, 'slow').key(14.0, anx=.75, any=.5, lean=12, eo=.8, br=.3).sfx(14.3, 'pat', .9)
    s.sfx(7.45, 'sting', 1.0); s.sfx(7.5, 'thud', .5); s.sfx(9.0, 'growl', .5); s.sfx(12.6, 'clink', .7); s.sfx(15.0, 'sigh', .6)
    def floor(cv, t):
        if t < 5.2: cup(cv, 620, GY-10, 1, 1.1)
        if t >= 11.9: cup(cv, 620, GY-10, 1, 1.1)
    s.front.append(floor)
    s.front.append(lambda cv, t: zzz(cv, t, 560, GY-190, .8) if t < 7.4 else None)
    return s

@shot
def s_sprout():
    s = Shot('sprout', 24.0, 'heart', dict(wind=.18, night=.15), trans='dissolve', grade='#f4d8c0')
    s.cam = [(0, 900, 790, 1.6), (3.5, 900, 800, 1.75), (5.6, 800, 850, 2.5), (8.4, 800, 850, 2.6), (10.0, 830, 820, 2.3), (15.6, 790, 860, 2.6), (18.4, 780, 870, 3.0), (20.6, 850, 820, 1.9), (24, 900, 790, 1.55)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, 0, 0, 'evening')
    p = s.a('puppy', 1350, GY, 1.05, -1, z=1, pose='tired')
    p.move(0, 3.2, 920, GY, 'slow').holds(0, 16.3, holdcup(1, 1.05)).key(0, anx=.55, any=.42, afx=.5, afy=.45, dur=0)
    p.key(3.4, 'sit tired', anx=.55, any=.42, afx=.5, afy=.45, dur=.6).sfx(3.8, 'thud', .3).sfx(1.6, 'pant', .7)
    p.key(4.6, anx=.42, any=-.02, afx=.3, afy=.05, eo=.4, mo=.55, ms=.6, hr=-14, br=.8, bt=-.4, dur=.6)
    p.key(5.6, 'surprised', sit=0, anx=.42, any=.05, afx=.3, afy=.1, gx=1, gy=.8, lean=2, mo=.3).sfx(5.6, 'tiny_note', .8)
    p.key(8.6, 'sad', anx=.55, any=.4, afx=.5, afy=.45, gx=1, gy=.9, eo=.9)
    p.key(10.2, gx=.2, gy=1, br=.7).key(11.4, gx=1, gy=.9).key(12.6, gx=.2, gy=1, eo=.6).key(13.6, eo=0, dur=.4).key(14.8, 'determined', eo=1, ms=.6, bt=-.3, br=.5, anx=.55, any=.4, gx=1, gy=.8)
    p.key(15.6, 'kneel', anx=.78, any=.52, afx=.62, afy=.6, gx=1, gy=1, dur=.6)
    p.holds(16.3, 19.3, holdcup(.5, 1.05, tilt=lambda u: 95*sm(seg(u, 0, .7))))
    p.holds(19.3, 24, holdcup(0, 1.05))
    p.key(19.6, 'smile', eo=.85, br=.6, bt=-.5, ms=1).key(21.2, 'happy', mo=.2, blush=.7, anx=.5, any=.65)
    def spr(cv, t):
        sprout(cv, 770, GY, 0, 1-sm(seg(t, 17.6, 20.4)), t)
        if 16.6 < t < 19.0:
            for i in range(10):
                u = (t*2.4+i/10) % 1
                cv.drawCircle(788-u*18+math.sin(i)*4, GY-92+u*u*88, 4.2, fill('#8ee0f0', .95))
        if t > 16.9: cv.drawPath(oval(768, GY+6, 46*sm(seg(t, 16.9, 18.6)), 10), fill('#4a2c1c', .75))
        sparkle(cv, t, 772, GY-70, 46, 46, 7 if 19.0 < t < 22 else 0, 8, '#d8ff90')
        heart(cv, t, 21.0, 905, GY-260, 1.1)
    s.front.insert(0, spr)
    for i in range(7): s.sfx(16.6+i*.33, 'drip', .55)
    s.sfx(19.0, 'grow', .9)
    tu = s.a('turtle', 120, GY+4, 1.0, z=0, pose='smile')
    tu.move(9.0, 19.5, 540, GY+4, 'slow').key(16.0, 'surprised', gx=1).key(19.8, 'smile', br=.8, bt=-.8, eo=.75, gx=1).key(21.4, tear=1, ms=1, blush=.5)
    return s

@shot
def s_climb():
    s = Shot('climb', 11.0, 'march', dict(wind=.45), trans='dissolve', grade='#ffd8c0')
    s.cam = [(0, 560, 800, 1.7), (3.4, 620, 660, 1.3), (6, 700, 760, 1.4), (11, 1250, 680, 1.45)]
    s.bg = lambda cv, t, c: sets.valley(cv, c, t, 0, 'evening', 0, True)
    tu = s.a('turtle', 500, GY, 1.0, pose='smile')
    tu.key(.3, 'think', gy=-1, gx=1, turn=.8).sfx(.5, 'tiny_note', .5).key(2.4, 'determined').add(2.4, 3.2, nod(8)).sfx(2.6, 'hum_low', .8)
    tu.move(3.4, 11, 1450, GY-6, 'walk')
    p = s.a('puppy', 180, GY+26, 1.0, z=1, pose='sad'); p.holds(0, 6, holdcup(0, 1))
    p.key(2.8, 'think', anx=.6, any=.4, afx=.5, afy=.5, gx=1).key(4.8, 'determined').add(4.8, 5.4, nod(12)).move(5.4, 7.2, 700, GY+26, 'run')
    p.key(7.2, 'scared', dur=.1).jump(7.2, .35, x=800, h=40).key(7.25, rot=78, anx=.9, any=-.3, afx=.85, afy=-.4, dur=.25, ease='soft').sfx(7.55, 'thud', .9).sfx(7.65, 'yelp', .4)
    p.key(8.3, 'determined', rot=0, dur=.45).move(8.8, 11, 1220, GY+26, 'run')
    s.front.append(lambda cv, t: dust(cv, t, 7.55, 860, GY+26, 14))
    return s

@shot
def s_dam():
    s = Shot('dam', 14.0, 'persist', dict(wind=.35, water=.18), trans='fade')
    s.cam = [(0, 960, 540, 1.0), (3, 980, 640, 1.15), (5, 1170, 800, 1.9), (9, 1200, 800, 1.9), (10.5, 1280, 790, 1.55)]
    pile = lambda t: int(t > 7.3)+int(t > 10.4)+int(t > 12.9)
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, kind='noon', crack=.15, pebbles=pile(t))
    tu = s.a('turtle', 520, GY-20, 1.0, pose='determined')
    tu.move(.2, 4.2, 1060, GY-20, 'walk').key(4.4, 'think', gx=1, gy=.5)
    tu.key(5.4, 'kneel determined', anx=.92, any=.5, afx=.8, afy=.55).add(5.8, 6.6, shaking(2.4, 22)).sfx(5.9, 'stone_scrape', .9)
    tu.key(6.7, 'happy', anx=.6, any=.3, afx=.5, afy=.35, bob=0, lean=0).holds(6.5, 7.3, holdstone(20)).move(6.8, 7.25, 1290, GY-20, 'walk').sfx(7.3, 'stone_put', 1.0)
    tu.turn(7.8, -1).move(7.9, 9.0, 1080, GY-20, 'walk').turn(9.0, 1).key(9.1, 'kneel determined', anx=.92, any=.5, afx=.8, afy=.55).add(9.2, 9.8, shaking(2.4, 22)).sfx(9.2, 'stone_scrape', .7)
    tu.key(9.8, 'smile', anx=.6, any=.3, bob=0, lean=0).holds(9.8, 10.4, holdstone(18)).move(9.9, 10.35, 1290, GY-20, 'walk').sfx(10.4, 'stone_put', .9)
    p = s.a('puppy', 200, GY+30, 1.0, z=1, pose='determined')
    p.move(1.4, 5.0, 850, GY+30, 'walk').key(5.2, 'surprised', gy=-1, gx=1, hr=-16).key(7.6, 'determined')
    p.key(8.6, 'kneel', anx=.85, any=.7, afx=.7, afy=.7).move(8.0, 8.6, 960, GY+30).key(10.0, 'happy', anx=.6, any=.35, afx=.5, afy=.4, bob=0, lean=0)
    p.holds(10.0, 12.8, holdstone(19)).move(11.0, 12.6, 1230, GY+30, 'walk').sfx(12.9, 'stone_put', 1.0).key(12.9, 'happy', anx=.3, any=.7)
    for i in range(3): p.jump(13.0+i*.3, .25, h=40)
    s.sfx(.4, 'trickle', .6)
    return s

# ================================================================ 3-PARDA: hamma har xil urinadi
@shot
def s_bear_push():
    s = Shot('bear_push', 13.0, 'effort', dict(wind=.3, water=.15), trans='dissolve')
    s.cam = [(0, 700, 720, 1.25), (3.4, 850, 720, 1.4), (5, 870, 660, 1.75), (8.6, 870, 660, 1.85), (10, 860, 750, 1.3)]
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, (1000+(math.sin(t*38)*2.5 if 5 < t < 9 else 0), 690), kind='noon', crack=.3, pebbles=6)
    b = s.a('bear', -150, GY-10, 1.05, z=1, pose='determined')
    b.move(0, 2.6, 520, GY-10, 'walk').key(2.7, 'flex').sfx(2.8, 'grunt_low', .9).key(3.8, 'determined', anx=-.2, any=.7)
    b.move(4.0, 4.7, 650, GY-10, 'walk').key(4.8, 'push', dur=.25).add(5.0, 9.0, shaking(3.2))
    b.key(6.0, blush=1, sweat=1, dur=1.5).sfx(4.9, 'push_grunt', 1.0).sfx(6.6, 'push_grunt', 1.0).sfx(8.0, 'push_grunt', .8).sfx(5.2, 'stone_scrape', .5)
    b.key(9.1, 'tired', blush=1, sweat=1, dur=.3).key(9.7, 'sit tired', bob=52, fny=.08, fnx=.6, ffx=.45, lean=-12, dur=.3).sfx(9.95, 'thud_big', .7).sfx(10.6, 'pant', 1.0).add(10.2, 13, lambda P, t: P.__setitem__('bob', P['bob']+math.sin(t*7)*4))
    s.shakes.append((9.9, 10))
    s.front.append(lambda cv, t: (dust(cv, t, 5.0, 660, GY-10, 10), dust(cv, t, 6.6, 620, GY-10, 8), dust(cv, t, 9.9, 640, GY, 18, 1.4)))
    tu = s.a('turtle', 1330, GY-20, .95, -1, pose='determined'); tu.key(2.8, 'surprised', gx=1).key(10.4, 'sad', br=.6)
    p = s.a('puppy', 1480, GY+30, .95, -1, z=2, pose='happy'); p.key(2.8, 'surprised').key(5.2, 'happy', anx=.6, any=-.2, afx=-.6, afy=-.2).add(5.2, 9, lambda P, t: P.__setitem__('bob', P['bob']-abs(math.sin(t*8))*12)).key(9.8, 'sad')
    return s

@shot
def s_fox_wolf():
    s = Shot('fox_wolf', 10.0, 'mischief', dict(wind=.3, water=.15), trans='cut')
    s.cam = [(0, 560, 760, 1.5), (3.6, 620, 740, 1.3), (6, 760, 730, 1.45), (10, 700, 750, 1.45)]
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, kind='noon', crack=.3, pebbles=6)
    f = s.a('fox', 330, GY-10, 1.0, pose='sly')
    f.key(.3, anx=.62, any=-.2, lean=12, mo=.3).add(.4, 1.8, lambda P, t: P.__setitem__('mo', .15+.3*abs(math.sin(t*11)))).sfx(.4, 'whisper', 1.0)
    f.key(2.0, 'point', gx=1).key(5.6, 'surprised').key(7.0, 'think', ms=-.4).key(8.0, anx=.5, any=.1, afx=-.5, afy=.1, br=.9, mo=.1, ms=-.3).sfx(8.2, 'hmm', .8)
    w = s.a('wolf', 560, GY+4, 1.0, pose='smile', z=1)
    w.key(.4, lean=-4, gx=-1, hr=-8).key(2.2, 'surprised', gx=1).key(2.8, 'determined', ms=1, mo=.3).add(2.8, 3.4, nod(14))
    w.turn(3.4, -1).move(3.4, 4.0, 360, GY+4, 'walk').turn(4.1, 1).key(4.1, 'determined', lean=20, hr=22, anx=-.4, any=.6, afx=-.5, afy=.6)
    w.add(4.3, 4.8, lambda P, t: (P.__setitem__('fnx', math.sin(t*24)*.4), P.__setitem__('ffx', -math.sin(t*24)*.4))).sfx(4.3, 'scrape_feet', 1.0)
    w.move(4.8, 5.5, 740, GY+4, 'run')
    w.key(5.5, 'surprised', rot=-8, dur=.06).jump(5.5, .55, x=520, h=110).key(5.55, rot=-70, anx=.3, any=-.6, afx=-.3, afy=-.6, dur=.4, ease='soft')
    w.key(6.1, 'sad', rot=0, bob=56, fnx=.6, ffx=.45, dizzy=1, dur=.2).key(9.0, 'happy', dizzy=0, mo=.6, dur=.2)
    s.sfx(5.5, 'bonk', 1.0); s.sfx(6.05, 'thud', .8); s.sfx(6.4, 'dizzy', 1.0); s.shakes.append((5.5, 26))
    s.front.append(lambda cv, t: (impact(cv, t, 5.5, 800, 720, 1.5), stars(cv, t, 530, 690, 75, 6) if 6.0 < t < 9.0 else None, dust(cv, t, 5.55, 780, 880, 14), speed_lines(cv, w.pos(t)[0], GY, 1) if 4.9 < t < 5.5 else None))
    return s

@shot
def s_dig():
    s = Shot('dig', 9.0, 'dig', dict(wind=.3, water=.15), trans='cut')
    s.cam = [(0, 720, 830, 2.0), (4, 720, 830, 2.1), (5.4, 760, 800, 1.7), (9, 760, 810, 1.75)]
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, kind='noon', crack=.3, pebbles=7)
    q = s.a('squirrel', 420, GY+10, 1.1, pose='determined')
    q.move(.1, .8, 700, GY+10, 'run').key(.9, 'kneel determined', anx=.8, any=.7, afx=.6, afy=.7, dur=.15)
    q.add(1.0, 4.6, lambda P, t: (P.__setitem__('anx', .65+math.sin(t*30)*.28), P.__setitem__('any', .55+math.cos(t*30)*.3), P.__setitem__('afx', .65-math.sin(t*30)*.28), P.__setitem__('afy', .55-math.cos(t*30)*.3), P.__setitem__('bob', P['bob']+math.sin(t*30)*3)))
    for i in range(16): s.sfx(1.0+i*.22, 'dig', .8)
    q.key(4.6, 'surprised', gy=-1, hr=-14).sfx(4.7, 'creak', .7).key(5.4, 'scared').sfx(5.5, 'rubble', 1.0).key(5.9, 'sleep', bob=28, ms=-.4, dur=.2)
    q.key(7.2, 'surprised', bob=20).key(7.5, eo=0, mo=1, hr=-18).sfx(7.5, 'sneeze', 1.0).key(7.9, 'sad', bob=26, eo=.6).jump(7.75, .3, h=40)
    s.shakes.append((5.6, 14))
    def pile(cv, t):
        dirt(cv, t, 760, GY, 1 if 1.0 < t < 4.6 else 0)
        h = sm(seg(t, 5.5, 5.95))
        if h > 0:
            y = lerp(GY-420, GY+30, h)
            shape(cv, smooth([(600, y+20), (630, y-50), (690, y-92), (745, y-66), (800, y-10), (800, y+30), (700, y+44)]), '#a87850', '#4a2c18', 3.5, .28)
            r = rnd(8)
            for i in range(16): cv.drawCircle(r.uniform(630, 770), r.uniform(y-70, y+10), r.uniform(5, 12), fill('#8a5a38'))
        dust(cv, t, 5.9, 700, GY+10, 22, 1.6); dust(cv, t, 7.5, 760, GY-70, 10)
    s.front.append(pile)
    return s

@shot
def s_giveup():
    s = Shot('giveup', 11.0, 'sorrow', dict(wind=.5), trans='dissolve', grade='#e8b8b0')
    s.cam = [(0, 900, 700, 1.15), (5, 900, 700, 1.2), (8, 1120, 790, 1.8), (11, 1120, 790, 1.95)]
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, kind='evening', crack=.32, pebbles=8)
    for sp, x, dy, d, sc in (('bear', 640, -10, .2, 1.0), ('wolf', 440, 20, .9, .95), ('fox', 280, 44, 1.7, .95), ('squirrel', 760, 40, 1.2, .95)):
        a = s.a(sp, x, GY+dy, sc, -1, z=dy/10, pose='tired'); a.move(d, d+9.5, x-900, GY+dy, 'slow')
    tu = s.a('turtle', 1060, GY-20, 1.0, pose='determined')
    tu.key(1.0, 'sad', gx=-1, turn=-.4).key(4.6, 'determined', turn=.6).key(5.2, 'kneel determined', anx=.92, any=.5, afx=.8, afy=.55)
    for t0 in (5.7, 7.2, 8.8): tu.add(t0, t0+.5, shaking(3, 24)).sfx(t0, 'tap_stone', 1.0)
    p = s.a('puppy', 1330, GY+24, 1.0, -1, z=2, pose='sad')
    p.key(1.4, gx=1).key(6.2, 'think', gx=1, gy=.6).key(8.2, 'determined').key(9.2, 'kneel determined', anx=.85, any=.65, afx=.7, afy=.65).sfx(9.9, 'tap_stone', .8).add(9.8, 10.3, shaking(3, 24))
    return s

@shot
def s_days():
    s = Shot('days', 16.0, 'montage', dict(wind=.3, water=.2), trans='dissolve')
    s.cam = [(0, 1050, 720, 1.3), (16, 1060, 730, 1.45)]
    def day(t): return (t % 4.0)/4.0
    kinds = ['noon', 'noon', 'evening', 'night']
    cnt = lambda t: int(9+19*seg(t, 0, 15))
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, kind=kinds[int(day(t)*4)], crack=.32+.4*seg(t, 0, 15), pebbles=cnt(t), trickle=1+seg(t, 0, 15))
    s.grade = lambda t: ['#ffffff', '#fff0d8', '#f0b8a0', '#6878c0'][int(day(t)*4)]
    def sunmoon(cv, t, c):
        u = day(t); a = math.pi*(1+u*1.33 % 1)
        x, y = 960+math.cos(a)*760, 560+math.sin(a)*470
        cv.drawCircle(x, y, 44, fill('#fff0b0' if u < .75 else '#e8eeff', .95)); cv.drawCircle(x, y, 90, fill('#fff0c0', .25, blur=30))
    tu = s.a('turtle', 1060, GY-20, 1.0, pose='determined'); tu.holds(0, 16, lambda cv, h, t: stone(cv, h[0]+8, h[1]-6, 18) if (t % 2.6) > 1.0 else None)
    for i in range(6):
        t0 = i*2.6
        tu.turn(t0, 1).key(t0+.1, 'kneel determined', anx=.92, any=.52, afx=.8, afy=.55).add(t0+.4, t0+.9, shaking(2.6, 24)).sfx(t0+.45, 'stone_scrape', .7)
        tu.key(t0+1.0, 'smile', anx=.6, any=.3, afx=.5, afy=.35, bob=0, lean=0).move(t0+1.1, t0+1.8, 1300, GY-20, 'walk').sfx(t0+1.9, 'stone_put', .9)
        tu.turn(t0+2.0, -1).move(t0+2.0, t0+2.6, 1060, GY-20, 'walk')
    p = s.a('puppy', 1500, GY+34, 1.0, -1, z=1, pose='determined'); p.holds(0, 6.5, holdstone(19)); p.holds(9.3, 16, holdstone(19))
    p.key(0, anx=.6, any=.35, afx=.5, afy=.4, dur=0)
    p.move(.3, 2.0, 1180, GY+34, 'walk').move(2.6, 4.3, 1470, GY+34, 'walk').move(5.0, 6.4, 1330, GY+34, 'walk')
    p.key(6.4, 'scared', dur=.1).key(6.45, rot=80, anx=.9, any=-.3, afx=.85, afy=-.4, dur=.3, ease='soft').sfx(6.75, 'thud', .9).sfx(7.0, 'stone_put', .6)
    p.key(7.3, 'cry', rot=0, bob=30, dur=.5).sfx(7.6, 'whimper', .8).key(8.8, 'determined', bob=0, tear=0, anx=.6, any=.35, afx=.5, afy=.4).sfx(9.2, 'hum', .7)
    p.move(9.4, 11.0, 1180, GY+34, 'walk').move(11.5, 13.0, 1470, GY+34, 'walk').move(13.5, 15.0, 1200, GY+34, 'walk')
    for t0 in (2.1, 11.1, 15.2): p.sfx(t0, 'stone_put', .7)
    s.front.append(lambda cv, t: (dust(cv, t, 6.75, 1250, GY+34, 14), stone(cv, lerp(1280, 1180, sm(seg(t, 6.6, 7.2))), GY+30, 19) if 6.6 < t < 9.3 else None, fireflies(cv, t, 14) if day(t) > .75 else None))
    return s

@shot
def s_return():
    s = Shot('return', 19.0, 'return', dict(night=.8, water=.15), trans='dissolve', grade='#8090d0')
    s.cam = [(0, 1150, 800, 1.7), (4, 900, 760, 1.35), (9, 760, 720, 1.2), (12.4, 700, 720, 1.2), (14.2, 1000, 760, 1.8), (19, 1000, 750, 1.65)]
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, kind='night', crack=.72, pebbles=28)
    tu = s.a('turtle', 1100, GY-20, 1.0, pose='tired'); tu.key(.2, sweat=0, dur=.1).add(.5, 5, lambda P, t: P.__setitem__('anx', .75+.18*math.sin(t*3)))
    for t0 in (1.0, 2.8): tu.sfx(t0, 'tap_stone', .8)
    tu.key(5.6, 'surprised', turn=-.5, gx=1).key(8.0, 'happy', turn=-.3, mo=.3).key(13.0, 'surprised', turn=.5, gy=-1).key(16.4, 'happy', mo=.15, turn=.4)
    tu.holds(16.4, 19, holdcup(1, 1.0))
    p = s.a('puppy', 1330, GY+30, 1.0, -1, z=2, pose='sit sleep'); p.sfx(.8, 'snore_small', .7)
    p.key(6.0, 'surprised', bob=20, fnx=.4).key(7.6, 'joy', bob=0, fnx=0, ffx=0).jump(8.0, .45, h=80).key(13.0, 'surprised', gy=-1, anx=.2, any=.9, afx=-.1, afy=.9).key(16.0, 'happy', anx=.7, any=.3, afx=.6, afy=.4).holds(16.0, 19, holdcup(1, 1.0))
    s.front.append(lambda cv, t: (zzz(cv, t, 1280, GY-200, .9) if t < 5.8 else None))
    q = s.a('squirrel', -100, GY+44, .95, z=4, pose='determined'); q.holds(0, 19, holdstone(18)); q.move(4.4, 6.4, 880, GY+44, 'run').key(6.5, 'happy', anx=.6, any=.3)
    r = s.a('rabbit', -100, GY+8, .95, z=3, pose='smile'); r.move(5.6, 8.6, 720, GY+8, 'hop').key(0, anx=.75, any=.05, dur=0)
    r.holds(0, 19, lambda cv, h, t: lantern(cv, h[0]+6, h[1]+2, 1.0))
    b = s.a('bear', -300, GY-8, .95, z=1, pose='determined'); b.move(6.8, 10.4, 520, GY-8, 'walk').key(0, 'carry', anx=.45, any=-.6, afx=.3, afy=-.6, dur=0)
    b.holds(0, 10.8, lambda cv, h, t: log(cv, h[0]-190, h[1]-10, h[0]+130, h[1]-24, 52)).key(10.8, 'smile', anx=.2, any=.9, afx=-.1, afy=.9, mo=0)
    s.front.append(lambda cv, t: log(cv, 420, GY+46, 760, GY+40, 52) if t > 10.8 else None); b.sfx(10.9, 'thud_big', .6)
    w = s.a('wolf', -300, GY+30, .9, z=2, pose='smile'); w.move(8.0, 11.4, 320, GY+30, 'walk')
    f = s.a('fox', -300, GY-30, .9, z=0, pose='smile'); f.move(9.0, 12.0, 200, GY-30, 'walk')
    sl = s.a('sloth', -200, GY+54, .9, z=5, pose='sleep'); sl.move(9.4, 18.6, 420, GY+54, 'slow').key(0, eo=.25, dur=0).sfx(15.0, 'yawn', .8)
    g = s.a('tiger', -300, GY-4, 1.08, z=1.5, pose='smile')
    g.holds(10.4, 16.0, holdjug(.62, '#c87840')).key(0, anx=.6, any=.35, dur=0).move(10.6, 13.4, 940, GY-4, 'walk')
    g.key(13.8, 'kneel', anx=.78, any=.25, lean=18, eo=.8, br=.5).key(15.0, anx=.9, any=.4).sfx(15.0, 'pour', 1.0).key(16.2, 'determined', ms=.9, bob=0, lean=0, anx=.15, any=.93).sfx(17.0, 'cloth', .9)
    s.front.append(lambda cv, t: fireflies(cv, t))
    s.sfx(12.0, 'chime', .7)
    return s

@shot
def s_lever():
    s = Shot('lever', 10.0, 'plan', dict(birds=.35, wind=.25, water=.2), trans='fade', grade='#ffe8d8')
    s.cam = [(0, 850, 720, 1.4), (3, 700, 790, 1.7), (6, 640, 770, 1.35), (10, 700, 760, 1.25)]
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, kind='dawn', crack=.72, pebbles=28)
    g = s.a('tiger', 430, GY+10, 1.0, pose='think', z=1); g.key(.8, 'think').key(4.0, 'surprised', gx=-.5).key(5.2, 'joy', anx=.5, any=.1, afx=-.2, afy=.9, mo=.2).add(5.4, 6.2, nod(9)).sfx(5.4, 'hum_low', .9)
    f = s.a('fox', 700, GY+40, .95, -1, z=3, pose='think'); f.key(1.4, 'surprised', br=1.2, ms=1).sfx(1.5, 'idea', 1.0).jump(1.6, .4, h=55)
    f.key(2.2, 'kneel', anx=.8, any=.7, afx=.4, afy=.6, ms=.8).add(2.4, 4.0, lambda P, t: P.__setitem__('anx', .7+.25*math.sin(t*9))).sfx(2.5, 'scratch', 1.0).key(4.2, 'point', ms=1, bob=0, gx=1)
    b = s.a('bear', -100, GY-4, .95, z=0, pose='determined'); b.key(0, 'carry', anx=.45, any=-.6, afx=.3, afy=-.6, dur=0).move(4.8, 7.4, 420, GY-4, 'walk')
    b.holds(0, 7.8, lambda cv, h, t: log(cv, h[0]-190, h[1]-10, h[0]+150, h[1]-24, 52)).key(7.8, 'push', anx=.8, any=.5, afx=.75, afy=.5)
    def plan(cv, t):
        a = seg(t, 2.4, 4.0)
        if 0 < a and t < 7:
            cv.drawLine(500, GY+66, 500+260*min(1, a*2), GY+66-40*min(1, a*2), stroke('#5a3420', 6))
            if a > .5: cv.drawPath(poly([(600, GY+84), (630, GY+48), (660, GY+84)]), stroke('#5a3420', 6))
            if a > .8: cv.drawCircle(790, GY+4, 30, stroke('#5a3420', 6))
        u = sm(seg(t, 7.8, 8.8))
        if t > 7.4:
            stone(cv, lerp(360, 640, sm(seg(t, 7.4, 8.4))), GY-6, 52, '#9a90a4')
        if t > 7.8: log(cv, lerp(330, 360, u), lerp(GY-240, GY-150, u), lerp(690, 830, u), lerp(GY-200, GY+10, u), 56)
    s.back.append(plan)
    p = s.a('puppy', 1330, GY+30, .95, -1, z=2, pose='happy'); p.move(5.0, 6.4, 1080, GY+30, 'run').key(6.5, 'happy')
    s.sfx(8.8, 'thud', 1.0); s.sfx(7.5, 'stone_scrape', .7)
    return s

PIVOT = (640, GY-52)
def lever(cv, t, ang):
    """ang>0: chap uchi pastga"""
    stone(cv, PIVOT[0], PIVOT[1]+44, 54, '#9a90a4')
    a = math.radians(ang)
    lx, ly = PIVOT[0]-360*math.cos(a), PIVOT[1]-12+360*math.sin(a)
    rx, ry = PIVOT[0]+210*math.cos(a), PIVOT[1]-12-210*math.sin(a)
    log(cv, lx, ly, rx, ry, 52)
    return lx, ly

@shot
def s_push():
    s = Shot('push', 14.0, 'effort', dict(wind=.3, water=.25), trans='cut', grade='#fff0e0')
    s.cam = [(0, 620, 730, 1.25), (3.4, 620, 730, 1.3), (5.5, 420, 720, 1.6), (8, 720, 750, 1.3), (11, 850, 700, 1.3), (14, 640, 730, 1.2)]
    strain = lambda t: sm(seg(t, 2.0, 3.0))*(1-sm(seg(t, 6.0, 6.4))) + sm(seg(t, 8.0, 9.0))*(1-sm(seg(t, 11.6, 12.0)))
    ang = lambda t: -16 + 20*strain(t) + math.sin(t*22)*1.2*strain(t)
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, (1000+math.sin(t*26)*4*strain(t), 690), -3*strain(t), 'morning', crack=.75, pebbles=28, trickle=1+strain(t))
    s.back.append(lambda cv, t: lever(cv, t, ang(t)))
    b = s.a('bear', 175, GY-6, .95, z=1, pose='determined')
    b.key(1.8, 'push', anx=.75, any=.55, afx=.65, afy=.5, lean=24, dur=.3).key(6.2, 'tired').key(7.6, 'push', anx=.75, any=.55, afx=.65, afy=.5, lean=24).key(12.0, 'tired')
    b.add(2.0, 6.0, shaking(3)).add(8.0, 11.8, shaking(3.5))
    for a in (b,): a.add(1.8, 12, lambda P, t: P.__setitem__('any', P['any']+ (ang(t+1.8)+2)/40 ))
    g = s.a('tiger', 372, GY+30, 1.0, z=2, pose='determined')
    g.key(2.0, 'push', anx=.7, any=.5, afx=.55, afy=.45, lean=18).key(6.2, 'think').key(7.6, 'push', anx=.7, any=.5, afx=.55, afy=.45, lean=18).key(12.0, 'tired')
    g.add(2.0, 6.0, shaking(2.5)).add(8.0, 11.8, shaking(3))
    w = s.a('wolf', 1180, GY+44, .9, -1, z=4, pose='determined')
    w.key(1.2, 'push').add(2.0, 3.8, shaking(3)).key(4.2, 'surprised', gx=1).add(4.2, 5.0, headshake(.9, 10)).key(5.0, 'happy').sfx(5.0, 'huh', 1.0)
    w.turn(5.4, -1).move(5.4, 7.0, 560, GY+52, 'run').turn(7.1, -1).key(7.4, 'push', turn=.8).add(8.0, 11.8, shaking(3)).key(12.0, 'tired')
    r = s.a('rabbit', 860, GY+60, .9, -1, z=5, pose='determined')
    for i in range(18):
        t0 = 1.8+i*.55
        if t0 < 11.6: r.jump(t0, .34, h=34); r.sfx(t0+.36, 'drum_foot', .9)
    r.key(1.6, 'happy', anx=.3, any=-.6, afx=-.3, afy=-.6)
    q = s.a('squirrel', 860, GY-8, .95, z=-1, pose='kneel determined')
    q.add(.5, 12, lambda P, t: (P.__setitem__('anx', .65+math.sin(t*26)*.25), P.__setitem__('any', .5+math.cos(t*26)*.25), P.__setitem__('afx', .65-math.sin(t*26)*.25)))
    for i in range(14): s.sfx(1.0+i*.75, 'dig', .45)
    tu = s.a('turtle', 1330, GY-10, .9, -1, pose='determined'); tu.add(1, 14, lambda P, t: P.__setitem__('anx', .8+.15*math.sin(t*5))).key(6.3, 'sad').key(7.6, 'determined')
    p = s.a('puppy', 1470, GY+30, .9, -1, z=3, pose='happy'); p.key(2.0, 'cheer').add(2, 6, lambda P, t: P.__setitem__('bob', P['bob']-abs(math.sin(t*5.7))*18)).key(6.3, 'sad').key(7.8, 'cheer').add(8, 11.6, lambda P, t: P.__setitem__('bob', P['bob']-abs(math.sin(t*5.7))*18)).key(12.0, 'sad')
    for t0, gg in ((2.0, 1), (3.6, .9), (8.0, 1), (9.6, 1), (10.8, .9)): s.sfx(t0, 'push_grunt', gg)
    s.sfx(2.6, 'creak', 1.0); s.sfx(8.6, 'creak', 1.0); s.sfx(9.4, 'rock_grind', .8); s.sfx(2.8, 'rock_grind', .5); s.sfx(6.3, 'thud', .8); s.sfx(11.9, 'thud', .9); s.sfx(12.6, 'pant', 1.0)
    s.front.append(lambda cv, t: (dirt(cv, t, 920, GY-10, .9 if 1 < t < 11.8 else 0), dust(cv, t, 9.4, 1000, 890, 14, 1.3)))
    return s

@shot
def s_sloth():
    s = Shot('sloth', 14.0, 'sloth', dict(wind=.25, water=.25, birds=.2), trans='cut', grade='#fff0e0')
    s.cam = [(0, 420, 820, 2.0), (3.4, 420, 820, 2.1), (6, 420, 760, 1.5), (9.4, 370, 700, 1.75), (11, 640, 720, 1.25), (14, 700, 720, 1.2)]
    ang = lambda t: -13 + 17*sm(seg(t, 9.0, 10.4)) + math.sin(t*20)*1.0*seg(t, 10, 10.5)
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, (1000+math.sin(t*26)*4*seg(t, 10.2, 10.8), 690), -5*sm(seg(t, 10, 11)), 'morning', crack=.75+.25*seg(t, 10, 12), pebbles=28, trickle=1+2*seg(t, 10, 12))
    s.back.append(lambda cv, t: lever(cv, t, ang(t)))
    sl = s.a('sloth', 90, GY+30, 1.05, z=3, pose='sleep')
    sl.key(.8, eo=.4, dur=.8).key(1.8, eo=.5, gx=1, br=.6).key(2.9, eo=0, mo=1, ms=0, anx=.3, any=-.9, afx=-.3, afy=-.9, hr=-14, dur=.8).sfx(2.9, 'yawn', 1.0)
    sl.key(4.4, 'determined', eo=.55, anx=.18, any=.92, afx=-.12, afy=.92, hr=0, dur=.7).sfx(4.6, 'sigh', .6)
    sl.move(5.0, 7.6, 250, GY+30, 'slow').jump(7.8, 1.1, x=290, y=GY-20, h=130)
    sl.key(8.9, 'sit sleep', anx=.45, any=.5, afx=.3, afy=.55, dur=.5)
    sl.add(8.9, 14, lambda P, t: P.__setitem__('rot', P['rot']+math.sin(t*2)*3))
    def seat(t):
        return PIVOT[1]-12+360*math.sin(math.radians(ang(t)))-30
    # yog'och uchida o'tiradi
    orig = sl.pos
    sl.pos = lambda t: orig(t) if t < 8.9 else (290, seat(t)+62)
    b = s.a('bear', 250+170, GY-12, .9, z=1, pose='tired'); b.key(1.0, 'surprised', gx=-1, turn=-.4).key(5.0, 'think', turn=-.4).key(8.6, 'surprised', turn=-.5).key(9.6, 'push', turn=.6).add(9.8, 14, shaking(3))
    g = s.a('tiger', 560, GY+44, .95, z=2, pose='tired'); g.key(1.2, 'think', turn=-.5).key(8.4, 'smile', turn=-.5).key(9.6, 'push', anx=.75, any=-.1, afx=.6, afy=-.15, lean=16, turn=.7).add(9.8, 14, shaking(2.6))
    p = s.a('puppy', 1420, GY+36, .95, -1, z=3, pose='sad'); p.key(4.0, 'surprised', gx=1).key(9.2, 'joy').add(9.4, 14, lambda P, t: P.__setitem__('bob', P['bob']-abs(math.sin(t*7))*20))
    tu = s.a('turtle', 1300, GY-10, .9, -1, pose='tired'); tu.key(8.0, 'think', gx=1).key(10.2, 'surprised')
    s.sfx(9.0, 'thud_soft', 1.0); s.sfx(10.0, 'creak', 1.0); s.sfx(10.4, 'rock_grind', 1.0); s.sfx(11.0, 'crack', 1.0); s.sfx(12.2, 'crack', .8); s.sfx(11.6, 'snore', 1.0)
    s.shakes += [(10.6, 9), (11.6, 7), (12.8, 9)]
    s.front.append(lambda cv, t: (zzz(cv, t, 340, seat(t)-190, 1) if t > 11.3 else None, dust(cv, t, 10.4, 1000, 890, 16, 1.4), dust(cv, t, 12.2, 1100, 890, 12)))
    return s

@shot
def s_pebble():
    s = Shot('pebble', 11.0, 'climax', dict(wind=.3, water=.35), trans='cut', grade='#fff0e0')
    s.cam = [(0, 1350, 830, 2.0), (2.6, 1230, 850, 2.5), (4.4, 1200, 850, 2.4), (6, 1180, 830, 2.0), (8.0, 1170, 850, 2.6), (11, 1100, 780, 1.5)]
    s.bg = lambda cv, t, c: sets.gorge(cv, c, t, (1000+math.sin(t*30)*(3+7*seg(t, 8, 11)), 690), -5-4*seg(t, 8, 11), 'morning', crack=1.0, pebbles=28, trickle=3+3*seg(t, 8, 11), last=False)
    s.back.append(lambda cv, t: lever(cv, t, 4))
    def pebble(cv, t):
        if t < 7.6:
            boulder = sets.boulder
            boulder(cv, 1170+math.sin(t*40)*(2 if (t % 1.6) < .3 else 0), 864, 40, 14)
        else:
            u = seg(t, 7.6, 8.8); sets.boulder(cv, 1170+u*420, 864-math.sin(u*math.pi)*210, 40, 14+u*720)
    s.front.append(pebble)
    p = s.a('puppy', 1420, GY+4, 1.05, -1, z=1, pose='sad')
    p.key(1.0, 'surprised', gx=1, gy=.8, lean=6).sfx(1.0, 'tiny_note', 1.0).key(3.0, 'determined', gx=1, gy=.8).add(3.2, 4.0, nod(12))
    p.turn(4.0, 1).move(4.0, 4.8, 1600, GY+4, 'run').turn(4.9, -1).key(5.0, 'determined', lean=18).add(5.0, 5.5, lambda P, t: (P.__setitem__('fnx', math.sin(t*22)*.4), P.__setitem__('ffx', -math.sin(t*22)*.4))).sfx(5.0, 'scrape_feet', .8)
    p.move(5.5, 6.9, 1360, GY+4, 'run')
    p.key(6.9, 'scared', dur=.08).jump(6.9, .7, x=1205, y=GY-20, h=130).key(6.95, rot=200, anx=.6, any=-.6, afx=-.6, afy=-.6, dur=.65, ease='soft')
    p.key(7.62, rot=360, dur=.3, ease='soft').key(7.9, rot=360, dizzy=1, bob=30, fnx=.5, ffx=.35, ms=1, dur=.1).key(9.4, 'surprised', dizzy=0, gy=-1, gx=1, rot=360, dur=.2)
    s.sfx(6.9, 'slip', 1.0); s.sfx(7.6, 'bonk', 1.0); s.sfx(7.65, 'pop', 1.0); s.sfx(8.6, 'rock_grind', 1.0); s.sfx(9.2, 'rumble', 1.0); s.sfx(9.6, 'crack', 1.0); s.sfx(10.2, 'crack', 1.0)
    s.shakes += [(7.6, 18), (8.6, 9), (9.4, 12), (10.2, 16)]
    s.front.append(lambda cv, t: (impact(cv, t, 7.6, 1180, 860, 1.2), dust(cv, t, 7.6, 1180, 890, 16), stars(cv, t, 1210, 750, 55) if 7.9 < t < 9.4 else None, splash(cv, t, 9.6, 980, 800, 1.2), splash(cv, t, 10.2, 940, 760, 1.6, 40)))
    return s

@shot
def s_burst():
    s = Shot('burst', 12.0, 'burst', dict(flood=1.0, wind=.3), trans='cut')
    s.cam = [(0, 960, 620, 1.2), (2.0, 1060, 640, 1.05), (6, 960, 560, 1.0), (12, 960, 580, 1.08)]
    def rk(t):
        u = seg(t, .2, 2.2); u2 = u*u
        return (lerp(1000, 2150, u2), lerp(690, 800, u2)), u2*400
    def bg(cv, t, c):
        pos, rot = rk(t); sets.gorge(cv, c, t, pos, rot, 'gold', 1-.35*seg(t, .5, 10), seg(t, .3, 3), 1.0, 28, False, 0, rockon=True)
        sets.flood(cv, c, t, seg(t, .5, 3.6))
    s.bg = bg
    # qahramonlar qirg'oqda (chap tepalik toshlari ustida)
    def ledge(cv, t):
        for x0, x1, y in ((-200, 620, 560), (1420, 2200, 590)):
            shape(cv, smooth([(x0, y), ((x0+x1)/2, y-14), (x1, y+4), (x1-30, y+70), ((x0+x1)/2, y+90), (x0+20, y+74)], True, 1/8), '#b08872', '#4a2c34', 4, .3, off=30)
    s.front.append(ledge)
    crew = [('bear', 140, .8, 1), ('tiger', 300, .8, 1), ('wolf', 440, .72, 1), ('rabbit', 560, .72, 1),
            ('fox', 1500, .76, -1), ('squirrel', 1620, .8, -1), ('turtle', 1730, .8, -1), ('puppy', 1850, .82, -1)]
    actors = []
    for i, (sp, x, sc, f) in enumerate(crew):
        y = 556 if x < 900 else 586
        a = Actor(sp, x, y, sc, f, pose='surprised'); actors.append(a)
        a.key(2.6+i*.09, 'joy', dur=.2)
        for k in range(8): a.jump(2.9+i*.12+k*1.02, .55, h=90 if sp != 'turtle' else 36)
        s.ev.append((2.8+i*.13, 'cheer_'+('low' if sp in ('bear', 'tiger', 'wolf') else 'high'), .8))
    s.front.append(lambda cv, t: [a.draw(cv, t) for a in actors])
    sl = Actor('sloth', 300, 930, .85, 1, pose='sleep'); sl.key(6.6, 'surprised', eo=1.2).key(8.0, 'happy', mo=.3)
    def surf(cv, t):
        if t > 3.6:
            u = seg(t, 3.6, 11.5); x = lerp(-250, 1500, u); y = 850+math.sin(t*5)*18
            sl.x0, sl.y0 = x, y-24; log(cv, x-200, y, x+180, y-8+math.sin(t*5+1)*14, 58); sl.draw(cv, t)
            splash(cv, t % .9, 0, x+200, y+10, .8)
    s.front.append(surf)
    s.sfx(.2, 'rumble', 1.0); s.sfx(.6, 'water_burst', 1.0); s.sfx(2.0, 'rock_crash', .7); s.sfx(6.8, 'yelp', .4)
    s.shakes += [(.6, 26), (1.1, 20), (1.7, 16), (2.2, 22)]
    s.front.append(lambda cv, t: (splash(cv, t, .5, 900, 760, 2.0, 60, 1.6), splash(cv, t, 1.1, 1100, 800, 1.8, 50, 1.4), splash(cv, t, 1.8, 1300, 820, 1.6, 40, 1.4)))
    s.over.append(lambda cv, t, c: sparkle(cv, t, 960, 400, 900, 260, 16 if t > 3 else 0, 5))
    return s

@shot
def s_green():
    s = Shot('green', 13.0, 'bloom', dict(water=.8, birds=.7), trans='dissolve')
    s.cam = [(0, 1150, 760, 1.7), (3.2, 1150, 740, 1.6), (6.5, 760, 820, 2.2), (8.6, 760, 820, 2.2), (13, 920, 560, 1.0)]
    lush = lambda t: sm(seg(t, 2.5, 11))
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, lush(t), sm(seg(t, 1.0, 4.0)), 'gold')
    def rill(cv, t):
        k = sm(seg(t, 4.0, 6.0))
        if k > 0:
            pts = bez((1040, 892), (930, 968), (lerp(1040, 640, k), lerp(900, 960, k)), 12)
            sets.water_path(cv, tube(pts, [14+26*math.sin(i/11*math.pi*.8) for i in range(12)]), t, (-1, 0))
        sprout(cv, 770, GY, .06*sm(seg(t, 6.2, 8.4)), 0, t)
        if 6.2 < t: sparkle(cv, t, 770, GY-80, 60, 70, 9 if t < 9.5 else 0, 4, '#d8ff90')
    s.back.append(rill)
    s.over.append(lambda cv, t, c: [butterfly(cv, t+i, 200+i*330+math.sin(t+i*2)*90, 620+math.sin(t*2+i)*70, ['#ff8ad0', '#ffd040', '#90c0ff', '#ffffff', '#ffa050'][i], 1) for i in range(5)] if t > 7 else None)
    s.over.append(lambda cv, t, c: [bird(cv, t, -200+(t-8)*260+i*70, 250+i*30, 1, phase=i) for i in range(6)] if t > 8 else None)
    s.sfx(.6, 'water_arrive', 1.0); s.sfx(4.0, 'trickle', .9); s.sfx(6.4, 'grow', 1.0); s.sfx(8.0, 'chime', 1.0); s.sfx(8.4, 'chirp', .8); s.sfx(9.6, 'chirp', .7)
    return s

@shot
def s_gate():
    s = Shot('gate', 26.0, 'mercy', dict(birds=.25, water=.2), trans='fade', grade='#ffe8d0')
    s.cam = [(0, 960, 780, 1.7), (4, 960, 790, 1.85), (7.4, 960, 780, 1.6), (10, 1020, 800, 2.0), (15, 1000, 790, 2.2), (18, 960, 760, 1.6), (22, 960, 740, 1.35), (26, 960, 720, 1.2)]
    gate = lambda t: sm(seg(t, 19.2, 21.0))*.95
    lush = lambda t: .35+.5*sm(seg(t, 20, 25))
    s.bg = lambda cv, t, c: sets.palace(cv, c, t, 'gold', gate(t), lush(t))
    s.mid = lambda cv, t, c: sets.palace(cv, c, t, 'gold', gate(t), front=True)
    def jugs(cv, t):
        for x, y, k in ((760, GY-40, 1.0), (840, GY-60, .8), (1140, GY-52, .9)):
            jug(cv, x, y, k, '#a88868', 1.0)
        if t > 20.5:
            for i in range(14):
                r = rnd(i+90); x, y = r.uniform(600, 1330), r.uniform(GY-10, GY+60); k = sm(seg(t, 20.8+i*.18, 21.5+i*.18))
                if k > 0:
                    cv.drawLine(x, y, x, y-26*k, stroke('#3f8a3a', 4))
                    for j in range(5): cv.drawCircle(x+math.cos(j*1.256)*9*k, y-28*k+math.sin(j*1.256)*7*k, 7*k, fill(['#ff6a78', '#ffd040', '#b080ff', '#ffffff'][i % 4]))
                    cv.drawCircle(x, y-28*k, 5*k, fill('#ffb020'))
    s.back.append(jugs)
    pc = s.a('peacock', 900, GY-30, 1.08, z=-1, pose='sad sit')
    pc.key(0, anx=.45, any=.4, dur=0).holds(0, 6.0, lambda cv, h, t: (cv.save(), cv.translate(h[0]+20, h[1]+6), cv.rotate(115 if t > 1.8 else 0), jug(cv, 0, 30, .62, '#f0c050'), cv.restore()))
    pc.key(1.8, hr=20, gy=1, br=.8).sfx(2.2, 'empty_jug', .9).sfx(3.4, 'sigh', .9).key(4.4, 'cry', mo=.1, tear=0, gx=1, gy=-.2, hr=4).sfx(1.0, 'far_laugh', .8).sfx(4.0, 'far_laugh', .6)
    pc.key(9.4, 'surprised', sit=0, gx=1, gy=.3).key(10.6, 'sad', hr=18, gx=-.6, anx=.2, any=.9).add(11.0, 11.8, headshake(.5, 8))
    pc.key(12.6, 'sad', gx=1, gy=.6, br=1).key(13.4, tear=1, ms=-.4).sfx(13.4, 'whimper', .6)
    pc.move(14.0, 14.8, 930, GY-40, 'slow').key(14.6, 'offer', anx=.85, any=.3, afx=.7, afy=.4, mo=0, ms=-.2)
    pc.holds(15.4, 19.0, lambda cv, h, t: leafcup(cv, h[0]+14, h[1]-6, 1.0))
    pc.key(15.8, 'sit', anx=.42, any=-.05, afx=.35, afy=.05, hr=-18, eo=0, sit=0, bob=0, dur=.6).sfx(16.3, 'gulp', 1.0).sfx(16.9, 'gulp', .8)
    pc.key(17.8, 'happy', tear=1, blush=.8, anx=.2, any=.88).key(18.6, 'determined', ms=1).move(18.8, 19.6, 960, GY-40, 'walk').key(19.2, 'push', anx=.95, any=.0, lean=12).sfx(19.2, 'lock', .9).sfx(19.4, 'gate', 1.0)
    pc.key(21.0, 'joy', fan=1, tear=0, dur=.6).sfx(21.1, 'fan', 1.0).sfx(21.4, 'sparkle', 1.0)
    p = s.a('puppy', 1750, GY+30, 1.0, -1, z=1, pose='smile')
    p.holds(0, 15.4, lambda cv, h, t: leafcup(cv, h[0]+14, h[1]-6, 1.0)).key(0, anx=.6, any=.4, afx=.55, afy=.45, dur=0)
    p.move(5.6, 8.8, 1100, GY+30, 'walk').key(9.0, 'smile', br=.6, bt=-.4).key(9.8, anx=.9, any=.2, afx=.8, afy=.3, lean=6, br=.8)
    p.key(15.4, 'happy', anx=.3, any=.7, afx=-.1, afy=.9, lean=0).key(21.6, 'joy').jump(21.8, .5, h=90).jump(22.6, .5, h=70)
    p.move(23.0, 23.8, 1030, GY+30).key(23.8, 'happy', anx=.9, any=.3, afx=.75, afy=.35, lean=12, blush=1).sfx(24.0, 'pat', .9)
    pc.key(23.8, 'happy', anx=.85, any=.35, afx=.6, afy=.45, lean=10, blush=1)
    s.front.append(lambda cv, t: (heart(cv, t, 18.0, 920, GY-330, 1.3), heart(cv, t, 24.2, 1000, GY-300, 1.5)))
    for i, (sp, x, dy) in enumerate((('rabbit', 1760, 60), ('squirrel', 200, 60), ('bear', -200, 20), ('turtle', 2050, 40))):
        a = s.a(sp, x, GY+dy, .85, -1 if x > 960 else 1, z=2, pose='happy')
        a.move(21.4+i*.2, 25.4, {0: 1420, 1: 560, 2: 340, 3: 1580}[i], GY+dy, 'hop' if sp == 'rabbit' else 'run' if sp == 'squirrel' else 'walk')
    return s

@shot
def s_years():
    s = Shot('years', 17.0, 'finale', dict(birds=.6, water=.5, wind=.2), trans='fade')
    s.cam = [(0, 760, 780, 1.9), (5, 760, 760, 1.8), (9, 800, 770, 1.6), (17, 960, 540, 1.0)]
    s.bg = lambda cv, t, c: sets.spring(cv, c, t, 1, 1, 'gold')
    s.fg = lambda cv, t, c: sets.spring_front(cv, c, t, 1)
    s.back.append(lambda cv, t: sprout(cv, 770, GY-30, 1.02, 0, t))
    tu = s.a('turtle', 590, GY, 1.0, pose='smile sit'); tu.key(0, eo=.6, br=.5, ms=1, dur=0).key(3.0, happy=1, dur=.8).key(6.0, happy=0, eo=.8, gx=1, gy=.5).key(9.6, 'happy', sit=1)
    p = s.a('puppy', 930, GY+6, 1.32, -1, pose='smile sit'); p.key(0, anx=.3, any=.7, dur=0).key(2.0, gx=.6, gy=-.7, hr=-8).key(5.4, gx=1, gy=.6, hr=0)
    k = s.a('puppy', 1500, GY+40, .62, -1, z=2, pose='happy', name='kid')
    k.holds(3.6, 9.4, holdcup(1, 1.1)).key(0, anx=.6, any=.4, afx=.55, afy=.45, dur=0).move(3.6, 7.0, 1120, GY+40, 'run')
    k.key(7.2, 'kneel', anx=.82, any=.55, afx=.65, afy=.65).holds(9.4, 17, holdcup(0, 1.1)).key(9.6, 'happy', bob=0, lean=0).jump(10.0, .45, h=70)
    p.key(9.4, 'happy', sit=1).key(11.0, 'smile', gx=1, gy=-.4)
    def small(cv, t):
        sprout(cv, 1060, GY+46, .0, .8*(1-sm(seg(t, 8.0, 9.6))), t)
        if 7.6 < t < 9.2:
            for i in range(8):
                u = (t*2.4+i/8) % 1
                cv.drawCircle(1082-u*16, GY-24+u*u*70, 3.6, fill('#8ee0f0', .95))
    s.front.append(small)
    s.front.append(lambda cv, t: (heart(cv, t, 10.6, 760, GY-330, 1.2), [butterfly(cv, t+i, 500+i*300+math.sin(t+i*2)*90, 560+math.sin(t*2+i)*70, ['#ff8ad0', '#ffd040', '#90c0ff'][i], 1) for i in range(3)]))
    s.sfx(.8, 'chirp', .7); s.sfx(8.0, 'drip', .7); s.sfx(8.5, 'drip', .6); s.sfx(9.6, 'grow', .8); s.sfx(12, 'chirp', .5)
    return s

@shot
def s_end():
    s = Shot('end', 11.0, 'end', dict(water=.25, night=.25), trans='dissolve')
    def bg(cv, t, c):
        sets.spring(cv, Cam(960, 540, 1.0), t, 1, 1, 'evening')
    s.bg = bg
    s.back.append(lambda cv, t: sprout(cv, 770, GY-30, 1.05, 0, t))
    def card(cv, t, c):
        a = sm(seg(t, .4, 1.8))
        cv.drawRect(skia.Rect(0, 0, W, H), fill('#120c2a', .66*a))
        text(cv, 'Odamiy ersang, demagil odami,', 960, 390, 66, sm(seg(t, 1.2, 2.4)), italic=True)
        text(cv, 'Onikim, yoʻq xalq gʻamidin gʻami.', 960, 480, 66, sm(seg(t, 2.6, 3.8)), italic=True)
        text(cv, '— Alisher Navoiy', 960, 562, 38, sm(seg(t, 3.8, 4.8))*.85)
        text(cv, 'BULOQ', 960, 760, 110, sm(seg(t, 5.4, 6.6)), spacing=12)
    s.over.append(card)
    s.over.append(lambda cv, t, c: fireflies(cv, t, 30))
    s.sfx(5.4, 'chime', .9)
    return s

_fonts = {}
def text(cv, str_, x, y, size, a=1.0, italic=False, spacing=0, color='#fff6dc'):
    if a <= 0.004: return
    name = 'LiberationSerif-Italic' if italic else 'LiberationSerif-Bold'
    tf = _fonts.get(name) or _fonts.setdefault(name, skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/liberation/%s.ttf' % name))
    f = skia.Font(tf, size); f.setSubpixel(True)
    ws = [f.measureText(ch) for ch in str_] if spacing else None
    total = sum(ws)+spacing*(len(str_)-1) if spacing else f.measureText(str_)
    x0 = x-total/2
    for p in (fill('#1a0c30', a*.8, blur=10), fill(color, a)):
        if spacing:
            px = x0
            for ch, w in zip(str_, ws): cv.drawString(ch, px, y+(4 if p.getMaskFilter() else 0), f, p); px += w+spacing
        else: cv.drawString(str_, x0, y+(4 if p.getMaskFilter() else 0), f, p)

# sahna tezligi: ichki vaqt = film vaqti * k (harakat tig'iz bo'lsin)
SPEED = dict(title=1.25, valley=1.25, squirrel=1.3, dance=1.35, bear=1.25, wolf=1.3, tiger=1.3, peacock=1.35, storm=1.2, drip=1.4, drought=1.3, hoard=1.4,
             steal=1.4, sprout=1.3, climb=1.45, dam=1.4, bear_push=1.4, fox_wolf=1.3, dig=1.3, giveup=1.35, days=1.3, lever=1.25, push=1.3, sloth=1.25,
             pebble=1.15, burst=1.1, green=1.25, gate=1.3, years=1.3, end=1.1, **{'return': 1.45})
def build():
    out = [fn() for fn in SHOTS]
    t = 0
    for s in out:
        s.k = SPEED[s.name]; s.start = t; s.len = round(s.dur/s.k*FPS)/FPS; t += s.len
    return out
