"""Harakat: kalit-o'tishlar, yurish/yugurish/sakrash, ko'z pirpiratish, quloq/dum tebranishi, tovush hodisalari."""
import math, skia
from kit import *
import chars

def e_back(u): c = 1.5; u -= 1; return 1 + u*u*((c+1)*u + c)
def e_soft(u): return u*u*(3-2*u)
def e_snap(u): return 1-(1-u)**3
EASE = dict(back=e_back, soft=e_soft, snap=e_snap, lin=lambda u: u)

class Track:
    """o'tish kalitlari: t vaqtidan boshlab dur ichida v ga boradi"""
    def __init__(s, v0): s.v0 = v0; s.k = []
    def add(s, t, v, dur, ease): s.k.append((t, v, dur, ease)); s.k.sort(key=lambda a: a[0])
    def get(s, t):
        v = s.v0
        for i, (t0, to, dur, ease) in enumerate(s.k):
            if t < t0: break
            end = s.k[i+1][0] if i+1 < len(s.k) else 1e9
            u = clamp((min(t, end)-t0)/max(dur, 1e-4))
            v = v + (to-v)*EASE[ease](u)
        return v

# tayyor pozalar
POSE = dict(
 stand=dict(lean=0, bob=0, sq=0, hr=0, hx=0, hy=0, anx=.18, any=.92, afx=-.12, afy=.92, fnx=0, fny=0, ffx=0, ffy=0, eo=1, happy=0, br=0, bt=0, mo=0, ms=.35, mw=1, ear=0, blush=0, sweat=0, tear=0),
 happy=dict(sweat=0, happy=1, mo=.55, ms=1, br=.6, ear=.5, bt=0, eo=1, tear=0),
 joy=dict(sweat=0, happy=1, mo=.85, ms=1, br=1, ear=.8, anx=-.62, any=-.75, afx=.65, afy=-.75, hr=-6, lean=-4),
 smile=dict(sweat=0, mo=0, ms=1, br=.25, eo=1, happy=0, bt=0, tear=0),
 sad=dict(ms=-.9, mo=0, bt=-1, br=.3, ear=-.9, hr=9, hy=10, lean=5, eo=.72, gy=.7, anx=.06, any=.98, afx=-.04, afy=.98, happy=0),
 cry=dict(ms=-1, mo=.25, bt=-1, br=.4, ear=-1, eo=.45, tear=1, hr=12, hy=10, happy=0),
 surprised=dict(eo=1.35, mo=.6, ms=-.1, br=1.1, bt=-.2, ear=.9, lean=-7, hy=-6, mw=.7, happy=0, anx=.5, any=.35, afx=.25, afy=.35),
 scared=dict(eo=1.4, mo=.5, ms=-.8, br=1, bt=-.9, ear=-1, lean=-10, anx=.55, any=.05, afx=.4, afy=.05, sweat=1, happy=0),
 angry=dict(bt=1, br=-.6, ms=-.8, mo=.2, eo=.9, lean=9, ear=-.6, anx=.3, any=.75, afx=.05, afy=.75, happy=0, hy=4),
 smug=dict(eo=.55, ms=.8, br=.5, hr=-9, lean=-5, mo=0, bt=.2, happy=0),
 sly=dict(eo=.5, ms=.9, bt=.7, br=-.2, hr=7, lean=7, gx=1, happy=0, mo=0, ear=.4),
 think=dict(anx=.34, any=-.12, afx=.2, afy=.75, eo=.85, gy=-.8, gx=.6, ms=-.1, br=.6, bt=-.3, hr=-7, happy=0, mo=0),
 determined=dict(sweat=0, bt=.6, br=-.3, ms=.25, eo=.92, lean=6, mo=0, happy=0, ear=.3, gy=0),
 hold=dict(anx=.62, any=.34, afx=.55, afy=.42),
 offer=dict(anx=.92, any=.18, afx=.78, afy=.28, lean=9),
 cheer=dict(anx=-.55, any=-.82, afx=.6, afy=-.82, mo=.9, ms=1, happy=1, br=1, ear=.8),
 flex=dict(anx=-.42, any=-.30, afx=.42, afy=-.3, mo=.2, ms=1, bt=.6, br=.2, lean=-6, eo=.6, hr=-8),
 push=dict(anx=.95, any=-.05, afx=.9, afy=-.12, lean=27, fnx=-.42, ffx=.3, bt=.8, br=-.4, mo=.35, ms=-.6, eo=.45, ear=-.5, turn=.9),
 carry=dict(anx=-.42, any=-.9, afx=.62, afy=-.86, mo=.3, ms=-.3, bt=.6),
 hips=dict(anx=-.2, any=.62, afx=.2, afy=.62),
 point=dict(anx=.95, any=-.35, mo=.3, ms=.3, br=.7, lean=4),
 tired=dict(ms=-.5, mo=.4, eo=.35, bt=-.8, ear=-.8, lean=16, hy=12, anx=.12, any=.99, afx=.05, afy=.99, sweat=1, happy=0, hr=10),
 sleep=dict(eo=0, happy=0, mo=.12, ms=.1, hr=14, hy=12, br=-.2, bt=0, ear=-.5),
 sit=dict(bob=30, fnx=.5, ffx=.38, lean=-3),
 kneel=dict(bob=24, lean=20, fnx=.3, ffx=-.3, hr=8),
 laugh=dict(happy=1, mo=.9, ms=1, br=.7, hr=-10, lean=-8, anx=.45, any=.55, afx=.3, afy=.6),
)

class Actor:
    def __init__(a, sp, x, y=900, s=1.0, face=1, z=0, pose=None, name=None):
        a.sp, a.s, a.z = sp, s, z; a.name = name or sp
        a.x0, a.y0 = x, y; a.tr = {}; a.moves = []; a.faces = [(-1e9, face)]; a.fx = []; a.hold = []; a.events = []
        a.base = dict(chars.DEF)
        if pose: a.base.update(a._expand(pose))
        a.seed = sum(map(ord, sp)) % 17
        a.vis = (-1e9, 1e9)
    def _expand(a, p):
        d = {}
        for n in (p.split() if isinstance(p, str) else p): d.update(POSE[n])
        return d
    def key(a, t, pose='', dur=.32, ease='back', **kw):
        d = a._expand(pose) if pose else {}
        if 'sit' in kw:   # sit=1 o'tiradi, sit=0 turadi
            d.update(a._expand('sit') if kw.pop('sit') else dict(bob=0, fnx=0, ffx=0, lean=0))
        d.update(kw)
        for n, v in d.items():
            a.tr.setdefault(n, Track(a.base[n])).add(t, v, dur, 'soft' if n in ('eo', 'gx', 'gy', 'happy', 'mo', 'ms', 'blush', 'sweat', 'tear', 'fan', 'turn') and ease == 'back' else ease)
        return a
    def move(a, t0, t1, x, y=None, gait='walk', ease=None, face=True):
        px, py = a.pos(t0); y = py if y is None else y
        a.moves.append((t0, t1, px, py, x, y, gait, ease or ('lin' if gait in ('walk', 'run') else 'soft')))
        a.moves.sort(key=lambda m: m[0])
        if face and abs(x-px) > 5: a.turn(t0, 1 if x > px else -1)
        return a
    def jump(a, t0, dur, x=None, y=None, h=120):
        px, py = a.pos(t0); x = px if x is None else x; y = py if y is None else y
        a.moves.append((t0, t0+dur, px, py, x, y, ('jump', h), 'lin')); a.moves.sort(key=lambda m: m[0])
        a.events.append((t0, 'jump', .7)); a.events.append((t0+dur, 'land', clamp(h/200+.3)))
        return a
    def turn(a, t, f): a.faces.append((t, f)); a.faces.sort(key=lambda q: q[0]); return a
    def add(a, t0, t1, fn): a.fx.append((t0, t1, fn)); return a
    def sfx(a, t, name, g=1.0): a.events.append((t, name, g)); return a
    def holds(a, t0, t1, fn, which='n'): a.hold.append((t0, t1, fn, which)); return a
    def pos(a, t):
        x, y = a.x0, a.y0
        for m in a.moves:
            t0, t1, ax, ay, bx, by, g, ease = m
            if t < t0: break
            u = EASE[ease](clamp((t-t0)/(t1-t0)))
            x, y = lerp(ax, bx, u), lerp(ay, by, u)
            if isinstance(g, tuple): y -= 4*g[1]*u*(1-u)
        return x, y
    def facing(a, t):
        f, tl = a.faces[0][1], -1e9
        for t0, v in a.faces:
            if t0 <= t and v != f: f, tl = v, t0
            elif t0 <= t: f = v
        return f, t-tl
    def moving(a, t):
        for m in a.moves:
            if m[0] <= t < m[1]: return m
        return None
    def pose(a, t):
        P = dict(a.base)
        for n, tr in a.tr.items(): P[n] = tr.get(t)
        q = a.seed*.7
        # nafas va sekin chayqalish
        P['hy'] += math.sin(t*2.4+q)*1.6; P['hr'] += math.sin(t*1.1+q)*1.6
        P['anx'] += math.sin(t*2.4+q)*.012; P['afx'] += math.sin(t*2.4+q+1)*.012
        # pirpiratish
        per = 2.6+(a.seed % 5)*.37; bp = (t+q) % per
        if bp < .14 and P['eo'] > .5 and P['happy'] < .5: P['eo'] *= abs(bp-.07)/.07
        # ko'z chaqnashi (mayda harakat)
        P['gx'] += .09*math.sin(math.floor(t*1.7+q)*2.3); P['gy'] += .05*math.sin(math.floor(t*1.3+q)*4.1)
        m = a.moving(t)
        if m:
            t0, t1, ax, ay, bx, by, g, ease = m
            if isinstance(g, tuple):
                u = (t-t0)/(t1-t0)
                P['sq'] += -.14*math.sin(u*math.pi)**.5 if u < .8 else .0
                P['fny'] = .42*math.sin(u*math.pi); P['ffy'] = .3*math.sin(u*math.pi); P['fnx'] = .18; P['ffx'] = -.22
                P['ear'] += -.8*math.cos(u*math.pi)
            else:
                dist = math.hypot(bx-ax, by-ay); s = chars.SP[a.sp]
                stride = dict(walk=s['L']*1.15, run=s['L']*2.3, slow=s['L']*.75, sneak=s['L']*1.0, hop=s['L']*2.0)[g]*a.s
                stride = max(stride, 26)
                cyc = dist/(2*stride)
                n_half = max(1, round(cyc*2)); cyc = n_half/2
                ph = (t-t0)/(t1-t0)*cyc*math.tau
                w = clamp((t-t0)/.16)*clamp((t1-t)/.16)
                amp = dict(walk=.42, run=.7, slow=.3, sneak=.5, hop=.3)[g]
                lift = dict(walk=.26, run=.55, slow=.16, sneak=.6, hop=.4)[g]
                for foot, off in (('fn', 0), ('ff', math.pi)):
                    P[foot+'x'] += math.cos(ph+off+math.pi)*amp*w
                    P[foot+'y'] += max(0, math.sin(ph+off))*lift*w
                sw = dict(walk=.42, run=.85, slow=.2, sneak=.15, hop=.3)[g]
                if P['any'] > .6:
                    P['anx'] += math.cos(ph)*sw*w; P['any'] -= (.3 if g == 'run' else .06)*w
                if P['afy'] > .6:
                    P['afx'] += math.cos(ph+math.pi)*sw*w; P['afy'] -= (.3 if g == 'run' else .06)*w
                P['bob'] += -abs(math.sin(ph))*dict(walk=8, run=20, slow=4, sneak=10, hop=34)[g]*w + 4*w
                P['sq'] += math.cos(ph*2)*dict(walk=.02, run=.045, slow=.008, sneak=.02, hop=.07)[g]*w
                P['lean'] += dict(walk=3, run=16, slow=4, sneak=15, hop=8)[g]*w
                if g == 'sneak': P['anx'] = lerp(P['anx'], .55, w); P['any'] = lerp(P['any'], .3, w); P['afx'] = lerp(P['afx'], .45, w); P['afy'] = lerp(P['afy'], .4, w)
        # quloq va dum ortda qoladi
        x1, y1 = a.pos(t-.12); x2, y2 = a.pos(t); f, since = a.facing(t)
        vx = (x2-x1)/.12*f/500; vy = (y2-y1)/.12/500
        P['ear'] += clamp(vy*1.2-abs(vx)*.45, -1, 1) + .06*math.sin(t*3+q) + .25*math.sin(P['bob']*.12)
        P['tail'] += clamp(-vx+vy, -1, 1) + .28*math.sin(t*(7 if P['happy'] > .5 else 1.9)+q)
        for t0, t1, fn in a.fx:
            if t0 <= t < t1: fn(P, t-t0)
        if since < .2: P['sq'] += .09*(1-since/.2)
        return P
    def draw(a, cv, t):
        if not (a.vis[0] <= t < a.vis[1]): return
        x, y = a.pos(t); P = a.pose(t); f, since = a.facing(t)
        gy = y
        m = a.moving(t)
        if m and isinstance(m[6], tuple): gy = lerp(m[3], m[5], (t-m[0])/(m[1]-m[0]))
        r = chars.SP[a.sp]['Wb']*.75*a.s*(1-clamp((gy-y)/400)*.5)
        cv.drawPath(oval(x, gy+4, r, r*.17), fill('#201030', .28, blur=7))
        cv.save(); cv.translate(x, y); cv.scale(a.s*f, a.s)
        hands = chars.draw(cv, a.sp, P, t+a.seed*.31)
        for t0, t1, fn, which in a.hold:
            if t0 <= t < t1 and which in hands: fn(cv, hands[which], t-t0)
        cv.restore()
    # ---- tovush hodisalari (qadam, shamoldek silkinish) harakatdan avtomatik olinadi
    def auto_events(a, dur):
        ev = list(a.events); prev = None; last_w = -1
        step = dict(bear='step_heavy', tiger='step_heavy', wolf='step_mid', turtle='step_slow', squirrel='step_tiny', rabbit='step_tiny', puppy='step_small', peacock='step_bird', fox='step_small', sloth='step_slow')[a.sp]
        for i in range(int(dur*48)):
            t = i/48
            if not (a.vis[0] <= t < a.vis[1]): prev = None; continue
            P = a.pose(t); m = a.moving(t)
            air = (P['fny'], P['ffy'])
            if m and not isinstance(m[6], tuple) and prev:
                for k in (0, 1):
                    if prev[0][k] > .025 and air[k] <= .025: ev.append((t, step, .9 if m[6] == 'run' else .6 if m[6] != 'sneak' else .25))
            L = chars.SP[a.sp]['A']*a.s
            h = ((P['anx']*L, P['any']*L), (P['afx']*L, P['afy']*L))
            if prev:
                for k in (0, 1):
                    v = math.hypot(h[k][0]-prev[1][k][0], h[k][1]-prev[1][k][1])*48
                    if v > 330 and t-last_w > .35 and not (m and not isinstance(m[6], tuple)):
                        ev.append((t, 'swoosh', clamp((v-200)/700, .15, 1))); last_w = t
            prev = (air, h)
        return ev
