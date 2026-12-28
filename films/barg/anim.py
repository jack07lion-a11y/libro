"""Harakat: hamma parametr uzluksiz yo'l; yurishda oyoq yerga mixlanadi; bosh, quloq, dum prujinada ergashadi."""
import math, numpy as np
from rig import DEF, SPEC, Body, shadow

FPS = 24

def smooth(u):
    u = min(max(u, 0.), 1.)
    return u * u * u * (u * (u * 6 - 15) + 10)

def back(u):   # biroz o'tib qaytadi
    u = min(max(u, 0.), 1.)
    return smooth(u) + math.sin(u * math.pi) ** 2 * .09 * (u > .45) * (u - .45) / .55 * 2

def inout(u):
    u = min(max(u, 0.), 1.)
    return u * u * (3 - 2 * u)

# yuz ifodalari
E = dict(
    calm=dict(eo=1., squint=0., brow=0., browy=0., mc=.2, mo=0., mw=1., lid=0.),
    soft=dict(eo=.9, squint=.15, brow=.25, browy=.1, mc=.55, mo=0., mw=1., lid=.1),
    happy=dict(eo=1., squint=.45, brow=.1, browy=.45, mc=1., mo=.45, mw=1.15, lid=0.),
    joy=dict(eo=0.05, squint=1., brow=.1, browy=.8, mc=1., mo=.7, mw=1.2, lid=0.),
    sad=dict(eo=.85, squint=0., brow=.9, browy=-.1, mc=-.7, mo=0., mw=.85, lid=.25),
    worried=dict(eo=1.1, squint=0., brow=1., browy=.55, mc=-.45, mo=.12, mw=.75, lid=0.),
    scared=dict(eo=1.35, squint=0., brow=.9, browy=1., mc=-.35, mo=.55, mw=.65, lid=0., pupil=.72),
    surprised=dict(eo=1.3, squint=0., brow=.2, browy=1.1, mc=0., mo=.6, mw=.55, lid=0., pupil=.85),
    firm=dict(eo=.95, squint=.1, brow=-.55, browy=-.2, mc=.05, mo=0., mw=.95, lid=.2),
    gruff=dict(eo=.85, squint=.1, brow=-1., browy=-.5, mc=-.6, mo=0., mw=.95, lid=.35),
    sick=dict(eo=.62, squint=0., brow=.7, browy=-.15, mc=-.35, mo=.1, mw=.8, lid=.35),
    weak=dict(eo=.45, squint=0., brow=.55, browy=-.25, mc=-.25, mo=.06, mw=.8, lid=.4),
    closed=dict(eo=0., squint=.0, brow=.3, browy=-.1, mc=-.1, mo=0., mw=.9, lid=0.),
    asleep=dict(eo=0., squint=.0, brow=.1, browy=0., mc=.15, mo=0., mw=.8, lid=0.),
    content=dict(eo=0., squint=1., brow=.2, browy=.3, mc=.8, mo=0., mw=1.05, lid=0.),
    awe=dict(eo=1.2, squint=0., brow=.6, browy=.85, mc=.35, mo=.3, mw=.8, lid=0., pupil=1.2),
    cry=dict(eo=.55, squint=.3, brow=1., browy=.1, mc=-.8, mo=.2, mw=.9, lid=.2, tear=1.),
)
# har kanalning kechikishi (s) va davomiyligi: avval ko'z, keyin qosh, keyin og'iz
LAG = dict(gx=(0, .25), gy=(0, .25), eo=(.06, .4), squint=(.1, .5), lid=(.06, .5), brow=(.14, .55), browy=(.14, .55),
           mc=(.24, .6), mo=(.24, .45), mw=(.24, .5), pupil=(.05, .5), pale=(0, 2.0), tear=(.3, 1.6))

# qo'l holatlari (yelkadan): l = chap, r = o'ng
def hands(l=None, r=None):
    d = {}
    if l: d.update(lx=l[0], ly=l[1])
    if l and len(l) > 2: d.update(lb=l[2])
    if r: d.update(rx=r[0], ry=r[1])
    if r and len(r) > 2: d.update(rb=r[2])
    return d

class Track:
    def __init__(s, v0):
        s.v0 = v0; s.keys = []      # (t0, dur, qiymat, ease)
    def add(s, t0, dur, v, ease):
        s.keys.append((t0, max(dur, 1e-3), v, ease)); s.keys.sort(key=lambda k: k[0])
    def at(s, t):
        v = s.v0
        for i, (t0, d, to, ez) in enumerate(s.keys):
            if t <= t0: break
            v = v + (to - v) * ez((t - t0) / d)      # keyingi kalit oldingisi tugamasa ham uzluksiz
        return v

class Spring:
    def __init__(s, x, k=90., c=13.):
        s.x, s.v, s.k, s.c = x, 0., k, c
    def step(s, target, dt):
        for _ in range(4):
            h = dt / 4
            s.v += ((target - s.x) * s.k - s.v * s.c) * h
            s.x += s.v * h
        return s.x

class Actor:
    def __init__(s, kind, x, y, sc=1.0, turn=.25, name=None, z=0, start='calm', **pose):
        s.kind, s.sc, s.name, s.z = kind, sc, name or kind, z
        base = dict(DEF); base.update(E[start]); base.update(pose); base.update(x=x, y=y, turn=turn)
        s.base = base
        s.tr = {k: Track(float(v)) for k, v in base.items()}
        s.walks = []; s.acts = []; s.cough_t = []; s.vis = (-1e9, 1e9)
        s.blink_seed = sum(map(ord, s.name)) % 97
        s.frames = None; s.shadow_on = True; s.hook = None; s.front = None
    # ---------- yozish
    def to(s, t, dur, ease=smooth, **kw):
        for k, v in kw.items():
            s.tr[k].add(t, dur, float(v), ease)
        return s
    def face(s, t, name, gain=1.0, speed=1.0, **kw):
        d = dict(E[name])
        d.setdefault('pupil', 1.); d.setdefault('tear', 0.)
        d.update(kw)
        for k, v in d.items():
            lag, dur = LAG.get(k, (0, .5))
            s.tr[k].add(t + lag * speed, dur * speed, float(v), inout)
        return s
    def look(s, t, gx, gy=0., turn=None, nod=None, dur=.6):
        s.to(t, .22, gx=gx, gy=gy)
        if turn is not None: s.to(t + .1, dur, turn=turn)
        if nod is not None: s.to(t + .1, dur, nod=nod)
        return s
    def arm(s, t, dur, l=None, r=None, ease=back, pl=None, pr=None, arc=0.):
        d = hands(l, r)
        for k, v in d.items():
            s.tr[k].add(t, dur, float(v), inout if k in ('lb', 'rb') else ease)
        if pl is not None: s.tr['pl'].add(t, dur * .6, pl, inout)
        if pr is not None: s.tr['pr'].add(t, dur * .6, pr, inout)
        return s
    def walk(s, t0, t1, x1, step=None, lift=18, turn=None, settle=True):
        """x1 ga qadamlab boradi: oyoq yerga tekkanda joyida qoladi."""
        s.walks.append(dict(t0=t0, t1=t1, x1=x1, step=step, lift=lift, turn=turn))
        return s
    def cough(s, t, n=2):
        for i in range(n):
            a = t + i * .42
            s.cough_t.append(a)
        return s
    def act(s, fn):   # fn(t, P): qo'shimcha takroriy harakat
        s.acts.append(fn); return s

    # ---------- hisoblash
    def bake(s, T):
        n = int(round(T * FPS)) + 1
        dt = 1 / FPS
        hip = 27 * s.sc
        steps = []
        x = s.base['x']
        feet = [x + s.base['fl'] * s.sc, x + s.base['fr'] * s.sc]
        walks = []
        for w in sorted(s.walks, key=lambda w: w['t0']):
            D = w['x1'] - x; d = 1 if D >= 0 else -1
            L = w['step'] or 92 * s.sc * (1.15 if s.kind == 'ohu' else 1)
            N = max(1, int(math.ceil(abs(D) / L)))
            T_ = (w['t1'] - w['t0']) / (N + .35)
            first = 1 if d > 0 else 0
            f = list(feet); plan = []
            for i in range(N + 1):
                who = (first + i) % 2
                if i < N:
                    bx = x + D * (i + 1) / N
                    land = bx + d * (D and abs(D) / N * .42 or 0) + (-hip if who == 0 else hip)
                    if i == N - 1: land = w['x1'] + (-hip if who == 0 else hip) + d * 4
                else:
                    land = w['x1'] + (-hip if who == 0 else hip)
                ta = w['t0'] + i * T_
                dur = T_ * (1.05 if i < N else 1.2)
                plan.append((ta, dur, who, f[who], land, w['lift'] * s.sc * (1 if abs(land - f[who]) > 30 else .5)))
                f[who] = land
            steps += plan; feet = f
            walks.append((w['t0'], w['t0'] + (N) * T_ + T_ * .4, x, w['x1'], N, T_, w['turn']))
            x = w['x1']
        s.step_events = [(a + d_, abs(l - fr)) for a, d_, who, fr, l, lf in steps if abs(l - fr) > 6]
        frames = []
        sp = {k: Spring(s.tr[k].at(0), *v) for k, v in dict(turn=(70, 12), nod=(80, 11), tilt=(60, 10), ear=(55, 6.5), tail=(30, 4.5)).items()}
        lagx = Spring(s.tr['x'].at(0), 60, 9)
        foot0 = [s.base['x'] + s.base['fl'] * s.sc, s.base['x'] + s.base['fr'] * s.sc]
        prevvy = 0.; py = None
        for i in range(n):
            t = i * dt
            P = {k: tr.at(t) for k, tr in s.tr.items()}
            bx = P['x']; vx = 0.
            # tana x: yurish bo'lsa yo'l bo'ylab
            walking = 0.
            for (a, b, x0, x1, N, T_, turn) in walks:
                if t >= b: bx = x1
                elif t > a:
                    u = (t - a) / (b - a)
                    e = .6 * u + .4 * inout(u)
                    bx = x0 + (x1 - x0) * e
                    walking = min(1, min(t - a, b - t) / .35)
            if walks:
                # oyoqlar
                fx = list(foot0); fz = [0., 0.]
                for (ta, d_, who, fr, land, lift) in steps:
                    if t >= ta + d_: fx[who] = land
                    elif t > ta:
                        u = (t - ta) / d_
                        fx[who] = fr + (land - fr) * inout(u)
                        fz[who] = math.sin(u * math.pi) * lift
                P['fl'] = (fx[0] - bx) / s.sc; P['fr'] = (fx[1] - bx) / s.sc
                P['flz'] += fz[0] / s.sc; P['frz'] += fz[1] / s.sc
            P['x'] = bx
            if walking:
                lift = max(P['flz'], P['frz'])
                P['hop'] += -lift * .42 * walking + 4 * walking
                sw = (P['fr'] - P['fl'] - 54) * .34 * walking      # qo'l oyoqqa qarshi
                P['lx'] += sw * .9; P['rx'] -= sw * .9
                P['lean'] += .05 * walking * np.sign(P['turn'])
            # nafas, bosh mayda harakati
            br = math.sin(t * 2.1 + s.blink_seed)
            P['breath'] += br
            P['ly'] += br * 1.6; P['ry'] += br * 1.6
            P['nod'] += .05 * br
            P['tail'] += .5 * math.sin(t * 1.3 + s.blink_seed)
            # ko'z yumib ochish
            per = 3.1 + (s.blink_seed % 7) * .23
            u = (t + s.blink_seed * .37) % per
            if u < .26 and P['eo'] > .15:
                P['eo'] *= 1 - math.sin(u / .26 * math.pi) ** 2 * .96
            # yo'tal
            for a in s.cough_t:
                q = t - a
                if -.18 < q < .42:
                    pre = math.sin(max(0, min(1, (q + .18) / .2)) * math.pi / 2) if q < .02 else 0
                    hit = math.exp(-((q - .09) / .075) ** 2)
                    P['nod'] += -.5 * pre + 1.3 * hit
                    P['lean'] += .12 * hit * (np.sign(P['turn']) or 1)
                    P['crouch'] += 9 * hit
                    env = smooth((q + .18) / .18) * (1 - smooth((q - .2) / .22))
                    P['eo'] *= 1 - .9 * env; P['mo'] = P['mo'] * (1 - env) + .55 * hit
                    P['brow'] += .7 * env
            for fn in s.acts: fn(t, P)
            # prujina: ergashish
            for k, sprg in sp.items():
                P[k] = sprg.step(P[k], dt)
            y = P['y'] + P['hop'] + P['crouch']
            vy = 0 if py is None else (y - py) / dt
            py = y
            P['ear'] += max(-.3, min(.3, -(vy - prevvy) * .0006)) + max(-.12, min(.12, vy * .0009))
            prevvy = vy
            lx_ = lagx.step(bx, dt)
            P['tail'] += max(-1.2, min(1.2, (bx - lx_) * .012))
            frames.append(P)
        s.frames = frames
        return s

    def pose(s, t):
        return s.frames[min(int(round(t * FPS)), len(s.frames) - 1)]

    def draw(s, cv, t):
        if not (s.vis[0] <= t < s.vis[1]): return
        P = dict(s.pose(t))
        x, y = P['x'], P['y']
        cv.save(); cv.translate(x, y); cv.scale(s.sc, s.sc)
        if s.shadow_on:
            shadow(cv, 0, 4, 80 * SPEC[s.kind]['body'], .3)
        b = Body(cv, s.kind, P)
        if s.hook: s.hook(cv, b, t, 'back')
        b.draw()
        if s.hook: s.hook(cv, b, t, 'front')
        cv.restore()

    def hand_world(s, t, sg):
        """qo'l panjasi dunyo koordinatasida (buyum ushlash uchun)"""
        P = s.pose(t)
        b = Body(None, s.kind, P)
        S, E_, W_ = b.handpos(sg)
        d = W_ - E_; d = d / max(np.hypot(*d), 1e-6)
        c = W_ + d * 20
        return P['x'] + c[0] * s.sc, P['y'] + c[1] * s.sc
