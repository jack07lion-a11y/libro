"""Sado: direction. Every pose, camera and light is a function of time; follow-through is simulated once per shot."""
from core import *
import critter as cr, world as wd, sdf
from world import GX, GZ, GR
FPS = 24; PI = np.pi
SHOTS = [('A', 3.0), ('B', 2.9), ('C', 1.6), ('D', 2.3), ('E', 1.9), ('F', 2.3), ('G', 2.1), ('H', 4.1), ('I', 3.8), ('J', 3.6), ('K', 2.3), ('L', 2.5), ('M', 5.6)]
LEN = {k: int(round(d * FPS)) for k, d in SHOTS}; T0 = {}; _t = 0
for k, d in SHOTS: T0[k] = _t; _t += LEN[k]
TOTAL = _t
STRIKE = 2.75                                                     # in shot I: palm meets bronze
FACE = GX + .055                                                  # gong front surface near its lower edge
nz = lambda t, s, sp=1.: float(noise3(np.array([[t * sp + s * 9.1, s * 3.7, s * 1.3]]))[0])
def bl(t, *ts):  # blinks: fast shut, softer open
    return max([float(ss((t - a + .07) / .07) * (1 - ss((t - a - .03) / .15))) for a in ts] + [0.])
def hop(t, H, face, z0=0.):
    """H: (takeoff, landing, x0, x1, height). Feet stay planted between hops; anticipation and landing squash around them."""
    y0 = 0; a = {}; n = len(H); i = max([k for k in range(n) if t >= H[k][0]] + [-1]); sgn = np.cos(face)
    if i >= 0 and t < H[i][1]:
        to, tl, p0, p1, h = H[i]; u = (t - to) / (tl - to); p = np.asarray(p0) * (1 - u) + np.asarray(p1) * u; z = 4 * h * u * (1 - u); a['pos'] = (p[0], p[1], z0 + z); a['sq'] = .16 * np.exp(-u * 5) + .06 * np.sin(PI * u) - .02; a['hp'] = .35 * np.exp(-((u - .1) / .3) ** 2) - .22 * ss((u - .4) / .5); a['air'] = 1.; tk = np.sin(PI * u) ** .7; fw = (.30 * ss((u - .30) / .3) * (1 - ss((u - .68) / .32)) - .16 * np.exp(-((u - .12) / .16) ** 2))
        for g, y in (('L', 1), ('R', -1)): a['ft' + g] = (p[0] + sgn * (-.07 + fw * 1. + .02 * y), p[1] + sgn * y * .15, z0 + max(z + .05 * tk - .02 * (1 - tk), 0.)); a['fp' + g] = 1.0 * np.exp(-((u - .12) / .2) ** 2) - .35 * ss((u - .5) / .4)
        a['hip'] = .05
        return a
    p = np.asarray(H[0][2] if i < 0 else H[i][3]); nxt = H[i + 1][0] if i + 1 < n else 1e9; prv = H[i][1] if i >= 0 else -1e9
    land = np.exp(-(t - prv) * 9) * np.cos((t - prv) * 15) if i >= 0 else 0.; ant = ss(1 - (nxt - t) / .16) if nxt - t < .16 else 0.; push = ss(1 - (nxt - t) / .045) if nxt - t < .045 else 0.
    a['pos'] = (p[0], p[1], z0); a['sq'] = -.20 * land - .20 * ant + .30 * push; a['hip'] = -.10 * land - .10 * ant + .13 * push; a['hp'] = .20 * land + .32 * ant; a['air'] = 0.
    for g, y in (('L', 1), ('R', -1)): a['ft' + g] = (p[0] + sgn * -.07, p[1] + sgn * y * .15, z0); a['fp' + g] = .55 * push
    return a
def base(t, br=1.):
    s = np.sin(t * 2 * PI / 2.1); return dict(sq=.010 * s * br, cp=.012 * s * br, shrug=.25 * s * br, hdy=.03 * nz(t, 1, .9), hdr=.03 * nz(t, 2, .8), hdp=.02 * nz(t, 3, .8), face=dict(gaze=(0., 0.), jaw=-.14, sniff=max(0, nz(t, 5, 3)) ** 2), ear=0., ear2=0., earsp=0., tail=0.)
def upd(a, f=None, **k):
    for n, v in k.items(): a[n] = a.get(n, 0.) + v if n in ('sq', 'cp', 'hdy', 'hdr', 'hdp', 'hp', 'hip', 'shrug') and np.ndim(v) == 0 else v
    if f: a['face'].update(f)
    return a
UP = (0, 0, 1.)
def kid(k, t):
    a = base(t); K = lambda *ks: key(t, ks)
    if k == 'A':                                                   # alone at the edge, leaning into the wind
        upd(a, dict(gaze=(K((0, .0), (1.2, .0), (1.5, .35), (2.5, .35)), .05), sad=.7, browin=.8, sadm=.5, blink=bl(t, .7, 2.2)), pos=(2.15, .35, 0), yaw=0., hp=.10, cp=.06, hdy=K((0, 0), (1.1, 0), (1.7, .35), (3, .3)), hdp=.02, ear=K((0, .55), (1.2, .75), (2, .45), (3, .6)), ear2=.45, earsp=.05, haL=(.20, .10, .40), haR=(.19, .09, .43), fdL=(.35, -.9, .25), pnL=(-1, -.2, .1), fdR=(.35, -.9, .3), pnR=(-1, -.2, .1), shrug=.8, wind=1.)
    elif k == 'B':
        g = K((0, -.45), (.45, -.45), (.62, .42), (1.25, .45), (1.42, .02), (2.9, 0)); w = K((0, 0), (1.62, 0), (1.80, 1), (2.9, .9)); up = K((0, 0), (1.35, 0), (1.6, .5), (1.8, 1), (2.9, 1))
        upd(a, dict(gaze=(g * .75, .04 - .03 * up), sad=.75 - .55 * w, browin=.9, browout=.7 * w, wide=w, sadm=.8 - .5 * w, blink=bl(t, .52, 1.36), jaw=-.14 + .42 * w), pos=(2.15, .35, 0), hp=.08 - .02 * up, hdy=K((0, -.32), (.4, -.34), (.75, .34), (1.25, .36), (1.6, 0), (2.9, 0)), hdp=.04 - .10 * up, hip=.02 * up, ear=.60 - .65 * up, ear2=.40 - .45 * up, earsp=.10 - .12 * up, haL=(.20, .10, .40 + .05 * up), haR=(.19, .09, .43 + .05 * up), fdL=(.35, -.9, .25), pnL=(-1, -.2, .1), fdR=(.35, -.9, .3), pnR=(-1, -.2, .1), shrug=.6)
    elif k == 'D':
        dn = K((0, 0), (.15, 0), (.75, 1)); tn = K((0, 0), (.95, 0), (1.35, 1), (2.3, 1)); de = K((0, 0), (1.40, 0), (1.75, 1), (2.3, 1)); hop_ = np.exp(-((t - 1.62) / .10) ** 2)
        upd(a, dict(gaze=(.12 * tn, .22 * dn * (1 - tn) - .10 * tn), sad=.2 + .8 * dn * (1 - tn), browin=.9 * (1 - de), wide=.6 * (1 - dn), sadm=.9 * dn * (1 - de) + .55 * de, angry=.75 * de, frown=.9 * de, squint=.18 * de, blink=bl(t, .55, 1.12), jaw=-.14 + .25 * (1 - dn), puff=.35 * de, pout=.3 * de), pos=(2.15, .35, 0), hp=.06, hdp=.24 * dn * (1 - tn) - .06 * tn, yaw=.25 * tn, hy=.1 * tn, cy=.25 * tn, hdy=.62 * tn, ear=(.0 + 1.25 * dn * (1 - .85 * de), .0 + 1.15 * dn * (1 - .85 * de)), ear2=.8 * dn * (1 - .9 * de), earsp=.35 * dn * (1 - de), sq=-.03 * dn + .04 * de - .05 * hop_, haL=(.20 + .02 * de, .10 + .08 * de, .42), haR=(.19, .09 + .08 * de, .45), fdL=(.4, -.9 + .5 * de, .25 + .6 * de), pnL=(-1, -.2, .1), fdR=(.4, -.9 + .5 * de, .3 + .6 * de), pnR=(-1, -.2, .1), shrug=.5)
    elif k == 'E':                                                 # small back, big bell: horse stance, arms sweep a circle
        s = K((0, 0), (.45, 0), (.62, 1), (1.9, 1)); c = K((0, 0), (.55, 0), (1.10, 1), (1.9, 1)); st = np.exp(-((t - .62) / .09) ** 2); an = 2.6 * c
        upd(a, dict(gaze=(0, -.25), angry=.8, frown=.9), pos=(.95, -.35, 0), yaw=PI, hip=.02 - .075 * s - .03 * st, sq=-.06 * st, ftL=(1.02, -.35 - .16 - .06 * s, .06 * np.sin(PI * s) * (s < 1)), ftR=(1.02, -.35 + .16 + .06 * s, 0), hdp=-.20 + .06 * s, ear=-.05 + .35 * st, ear2=.05 + .3 * st, earsp=.08, haL=(.18 + .15 * c, .30 - .12 * c + .16 * np.sin(PI * c), .36 + .16 * c), haR=(.16 + .06 * c, .28 + .20 * np.sin(PI * c) - .10 * c, .36 + .02 * c), fdL=(.45, -.05, .9), pnL=(1, 0, -.4), fdR=(.8, -.3, .4), pnR=(.2, -.2, 1), hy=.0 + .22 * c, hdy=-.18 * c)
    elif k == 'F':
        H = [(.42, .66, (.95, 0), (.35, 0), .20), (.82, 1.10, (.35, 0), (-.50, 0), .27), (1.36, 2.30, (-.50, 0), (-2.42, 0), .92)]; h = hop(t, H, PI); air = h.pop('air'); u = np.clip((t - 1.36) / .94, 0, 1); kx = ss((u - .42) / .30)
        if t > 1.36: h['pos'] = (h['pos'][0], 0, 1.20 * (1 - (1 - min(u * 1.12, 1.25)) ** 2) * .62); h['hp'] = .5 * np.exp(-((u - .1) / .25) ** 2) - .55 * kx; x, _, z = h['pos']; h['ftL'] = (x - (-.07 + .62 * kx) * 1 - .05, -.12, z + .10 + .20 * kx); h['ftR'] = (x - (-.05 + .12 * kx), .13, z + .10 + .10 * kx); h['fpL'] = .6 * (1 - kx) - 1.0 * kx; h['fpR'] = .8 - .3 * kx
        q = h.pop('sq'); a.update(h); a['sq'] = q; ar = K((0, 0), (.42, 0), (.6, 1), (.75, .1), (.98, 1), (1.18, 0), (1.34, -.4), (1.6, 1), (2.3, 1))
        upd(a, dict(gaze=(0, -.10), angry=.9, frown=1., sadm=.6, jaw=-.14 + .75 * kx + .2 * ar * (t > 1.36), squint=.1), yaw=PI, hdp=-.10 - .10 * kx + .5 * h.get('hp', 0) * -.6, ear=.35 + .75 * ar, ear2=.25 + .35 * ar, earsp=.05, haL=(.10 + .20 * ar + .06 * kx, .32 - .06 * kx, .40 + .14 * ar), haR=(.05 - .02 * ar, .34 + .06 * ar, .36 + .16 * ar), curlL=-.4, curlR=-.4)
    elif k == 'G':                                                 # flat against the bronze, then the long slide
        z = K((0, .74), (.62, .73), (.80, .58), (.95, .56), (1.45, .06), (1.52, .0), (2.1, 0)); im = np.exp(-t * 9); wob = np.exp(-t * 5) * np.cos(t * 34); gd = ss((t - 1.40) / .16); fall = ss((t - 1.62) / .38); x = FACE + .235 + .012 * wob + .20 * fall
        hz = z + .62; a.update(pos=(x, 0, z), yaw=PI, sq=.10 * wob + .05 * im - .12 * np.exp(-((t - 1.53) / .07) ** 2), hip=-.10 * np.exp(-((t - 1.54) / .08) ** 2) - .135 * fall, hp=.05 - .30 * fall)
        for g, y in (('L', -1), ('R', 1)): a['HW' + g] = (FACE + .035, y * (.40 + .01 * wob), max(hz + .22 - .35 * gd, .60)); a['hw' + g] = 1. - fall; a['fd' + g] = (0, y * .45 * (1 - gd * .4), 1.); a['pn' + g] = (-1, 0, 0.); a['hsp' + g] = 'w'; a['hk' + g] = 1 - fall; a['ha' + g] = (.02, .36, .30); f0 = np.array([FACE + .075, y * .22, z + .10]); f1 = np.array([FACE + .24, y * .17, 0.]); a['ft' + g] = tuple(f0 * (1 - gd) + f1 * gd - np.array([.16 * fall, 0, 0]) + np.array([0, 0, .16 * np.sin(PI * fall)])); a['fp' + g] = -1.35 * (1 - gd) - .9 * fall
        upd(a, dict(gaze=(0., 0), wide=.8, squint=0, blink=bl(t, .45, 1.2), browin=.8, puff=1. * (1 - gd), pout=.6), hdp=-.12 + .16 * im - .05 * fall, hdy=.75 * ss((t - .28) / .25) * (1 - fall * .6), ear=-.18 * wob + .10 + .5 * gd, ear2=.1 - .3 * wob + .4 * gd, earsp=.25 + .15 * wob)
    elif k == 'H':                                                 # defeat; then the heart is heard in the bronze
        pk = K((0, 0), (1.70, 0), (1.86, 1), (4.1, 1)); op = K((0, 0), (2.02, 0), (2.25, 1), (4.1, 1)); lk = K((0, 0), (2.35, 0), (2.75, 1), (3.10, 1), (3.40, 0), (4.1, 0)); hd = K((0, 0), (2.95, 0), (3.40, 1), (4.1, 1)); sm = K((0, 0), (3.35, 0), (3.75, 1), (4.1, 1)); sg = K((0, 0), (.30, 1), (1.05, 0), (4, 0)); beat = np.exp(-((t - 1.42) / .05) ** 2) + .7 * np.exp(-((t - 1.62) / .05) ** 2) + np.exp(-((t - 2.38) / .05) ** 2) + .7 * np.exp(-((t - 2.58) / .05) ** 2) + np.exp(-((t - 3.30) / .05) ** 2) + .7 * np.exp(-((t - 3.50) / .05) ** 2)
        upd(a, dict(gaze=(-.25 * lk, .28 * (1 - op) - .02 + .20 * hd - .22 * sm), sad=1.0 * (1 - .8 * op), browin=1. - .5 * sm, sadm=1. * (1 - op), wide=.75 * op * (1 - sm * .4), blink=max(bl(t, .95, 2.75), .20 * (1 - op)), jaw=-.14 + .30 * op * (1 - sm), smile=.75 * sm, cheek=.5 * sm, browout=.6 * op), pos=(FACE + .285, 0, 0), yaw=0., hip=-.150, hp=-.16, cp=.10 - .06 * pk, sq=-.05 + .03 * sg + .012 * beat + .02 * op, hdp=.30 - .22 * pk - .16 * op + .24 * hd - .26 * sm, hdy=-.55 * lk, hdr=.10 * (1 - op) + .12 * pk * (1 - op), ear=(1.05 - 1.17 * op, 1.00 - 1.20 * pk), ear2=(.85 - .8 * op, .80 - .8 * pk), earsp=(.75 - .70 * op, .75 - .70 * pk), tail=1., ftL=(FACE + .285 + .40, .20, .02), ftR=(FACE + .285 + .42, -.20, .02), fpL=-1.15 + .08 * nz(t, 8, 1), fpR=-1.1, fyL=.35, fyR=-.35, haL=(.12 - .03 * hd, .26, .20 + .02 * hd), haR=(.12 + .06 * hd, .26 - .20 * hd, .20 + .22 * hd), fdR=(.25, -.85 - 0 * hd, .3 + .3 * hd), pnR=(-1, 0, .15), hkR=hd, shrug=-.6 + .5 * op)
    elif k == 'I':                                                 # stillness, one breath, one touch
        s = STRIKE; br = K((0, 0), (.55, 0), (1.65, 1), (2.15, 1), (2.55, .55), (s, 0), (4, 0)); cl = K((0, 0), (.45, 0), (.70, 1), (2.42, 1), (2.55, 0), (4, 0)); wind_ = K((0, 0), (.6, 0), (1.7, 1), (2.45, 1.), (s - .10, 1.12), (s, 0), (4, 0)); st = K((0, 0), (s - .10, 0), (s, 1), (3.8, 1)); af = max(t - s, 0); rc = 1.4 * np.exp(-af * 3) * ss(af / .16); sh = np.sin(af * 60) * np.exp(-af * 4) * .010 * (t > s); rai = K((0, 0), (.4, 0), (1.3, 1), (4, 1)); jy = K((0, 0), (s + .35, 0), (s + .6, 1), (4, 1))
        a['strL'] = 1 + .28 * st; px = FACE + .625 + .05 * wind_ - .03 * st
        upd(a, dict(gaze=(0, .02 - .25 * jy), blink=max(cl, bl(t, 3.35)), sad=.3 * (1 - rai), browin=.3, wide=1. * st, smile=.35 * rai * (1 - st), jaw=-.14 + .5 * jy, browout=.6 * st, squint=0), pos=(px + sh, 0, 0), yaw=PI, hip=-.03 + .035 * br - .05 * st + .015 * sh, sq=.055 * br - .05 * st * (1 - .5 * jy) + sh, cp=-.10 * br + .10 * st, hp=.02 - .04 * br + .07 * st, hdp=-.02 - .10 * br - .06 * st, hdy=1.0 * st - .25 * wind_, cy=-.85 * st + .30 * wind_, ear=.12 + .50 * br * (1 - st) - .15 * st + .75 * rc, ear2=.05 + .25 * br + .5 * rc, earsp=.10, ftL=(FACE + .60 + .07 - .16, -.17, 0), ftR=(FACE + .60 + .07 + .12, .17, 0), shrug=.8 * br)
        # striking hand: draws an arc back past the chest, then goes straight in
        c = np.array([.17, .23, .33]) * (1 - rai) + np.array([.20 - .13 * wind_, .20 + .05 * wind_, .43]) * rai; a['haL'] = tuple(c); a['HWL'] = (FACE + .040 + sh * .5, -.13, .64); a['hwL'] = st if t < s else 1.; a['hspL'] = 'w'; q = .5 + (PI - .5) * rai; a['fdL'] = (-np.sin(q), .05, -np.cos(q)); a['pnL'] = (np.cos(q), 0, -np.sin(q))
        a['haR'] = tuple(np.array([.17, .23, .33]) * (1 - rai) + np.array([.10, .20, .38]) * rai); a['fdR'] = (.8, -.45, .15); a['pnR'] = (.0, -.1, 1.); a['hkR'] = rai; a['hkL'] = rai; a['epL'] = (-.5, .45, -.7)
    elif k == 'J':
        w = K((0, 0), (.9, 0), (1.5, 1), (4, 1)); upd(a, dict(gaze=(0, 0), wide=1.), pos=(-.60, -.15, .13 * 4 * (lambda u: u * (1 - u))(float(np.clip((t - .95) / .36, 0, 1)))), sq=-.12 * np.exp(-((t - .90) / .07) ** 2) - .12 * np.exp(-((t - 1.35) / .07) ** 2), yaw=PI * (1 - float(ss((t - .97) / .32))), ear=.1, haL=(.16, .22, .38), haR=(.16, .22, .38), ftL=None, ftR=None, hip=.03 * np.sin(PI * w))
    elif k == 'K':
        j = K((0, 0), (1.02, 0), (1.16, 1), (4, 1)); sm = K((0, .25), (.9, .3), (1.35, 1), (4, 1)); an = np.exp(-((t - 1.0) / .09) ** 2)
        upd(a, dict(gaze=(.10 - .10 * j, .03 - .06 * j), sad=.25 * (1 - j), browin=.6, browout=.9 * j, wide=.45 + .55 * j - .35 * sm * j, smile=.15 + .80 * sm * j, grin=.60 * sm * j, cheek=.50 * sm, squint=.12 * sm * j, jaw=-.12 + .14 * j * (1 - sm), blink=bl(t, .72), sniff=.0), pos=(-1.30, 0, 0), yaw=.0, hip=-.03 * an + .025 * j, sq=-.07 * an + .035 * j * np.exp(-max(t - 1.1, 0) * 3), hdp=-.02 + .05 * an - .08 * j, hdr=.06 * (1 - j), ear=.42 - .20 * K((0, 0), (1, .5), (2, .5)) + .4 * an - .42 * j, ear2=.30 + .35 * an - .33 * j, earsp=.18 - .15 * j, haL=(.19, .10 + .02 * j, .40 + .06 * j), haR=(.18, .09 + .02 * j, .43 + .06 * j), fdL=(.35, -.9, .25 + .3 * j), pnL=(-1, -.2, .1), fdR=(.35, -.9, .3 + .3 * j), pnR=(-1, -.2, .1), shrug=.3 + .5 * j, tail=1.)
    elif k == 'L':
        H = [(1.30, 1.60, (-1.30, 0), (-.55, .16), .24), (1.72, 2.02, (-.55, .16), (.30, .34), .28), (2.14, 2.46, (.30, .34), (1.15, .46), .28)]; h = hop(t, H, 0.); h.pop('air'); q = h.pop('sq'); a.update(h); a['sq'] = q; ar = K((0, 0), (1.3, 0), (1.45, 1), (2.5, 1)); upd(a, dict(gaze=(0, 0), smile=.95, grin=.6, cheek=.5, jaw=-.12), ear=.05 + .5 * ar, ear2=.1 + .2 * ar, earsp=.05, haL=(.20 + .10 * ar, .12 + .24 * ar, .40 + .16 * ar), haR=(.20 + .10 * ar, .12 + .24 * ar, .40 + .16 * ar))
    elif k == 'M':
        hx = 1.965; H = [(-.02, .40, (1.15, .40), (hx, .22), .30)]; h = hop(t, H, 0.); h.pop('air'); q = h.pop('sq'); a.update(h); hg = K((0, 0), (.18, .1), (.55, 1), (6, 1)); set_ = K((0, 0), (.5, 0), (1.1, 1), (6, 1)); sw = np.sin((t - .5) * 1.5) * ss((t - .6) / 1.) * .035
        a['sq'] = q * (1 - hg) + .012 * np.sin(t * 2.4); a['hip'] = h['hip'] * .5 + .05 * hg; a['hp'] = .10 * hg + (1 - hg) * h['hp']
        for g, y in (('L', 1), ('R', -1)): a['HW' + g] = (2.16, .22 + y * .335, .73 + .02 * np.sin(t * 2.4)); a['hw' + g] = hg; a['fd' + g] = (.75, -y * .45, .35); a['pn' + g] = (.2, -y, 0); a['hsp' + g] = 'w'; a['hk' + g] = hg; a['ha' + g] = (.34, .30, .52)
        upd(a, dict(gaze=(-.2, -.1), blink=K((0, 0), (.35, 0), (.60, 1), (6, 1)), smile=.5, cheek=.7, browin=.5, squint=.2), hdy=-.98 * hg + .02 * np.sin(t), cy=-.28 * hg, hdr=.16 * hg + sw, hdp=-.10 * hg, hr=sw * .6, ear=(.75 * hg + .3, .95 * hg + .25), ear2=(.35, .5), earsp=(.15, .30), tail=0.)
    if k in 'AB': a['wind'] = 1.
    a['face']['wind'] = a.get('wind', 0.)
    return a
MX, MY = 2.62, .24
def mom(k, t):
    a = base(t, .8); a['scale'] = 1.68; K = lambda *ks: key(t, ks)
    if k == 'L':
        # climbs out of the light: two and a half steps, then stops
        u = K((0, 0), (1.55, 1), (4, 1)); ph = 2.5 * u; x = MX + 1.75 * (1 - u); g = lambda x: -max(0, x - 3.25) * .46; stp = 1.75 / 2.5; st = 1 - ss((t - 1.35) / .3)
        for d, y, o in (('L', -1, 0.), ('R', 1, .5)): c = ph / 1. + o; n = np.floor(c); f = c - n; s = ss((f - .42) / .58); X = MX + 1.75 - (n - o + s) * stp * 1. - .0; X = max(X, MX - .02); X = X + .11; a['ft' + d] = (X, MY + y * .25, g(X) + .20 * np.sin(PI * s) * st); a['fp' + d] = .5 * np.sin(PI * s) * st
        bob = .03 * np.cos(ph * 4 * PI) * st; stop = K((0, 0), (1.5, 0), (1.8, 1), (4, 1)); upd(a, dict(gaze=(0, .12), smile=.85 * stop, grin=.40 * stop, browin=.7, wide=.5 * stop, jaw=-.14), pos=(x, MY, g(x)), yaw=PI, hr=.05 * np.sin(ph * 2 * PI) * st, hp=.12 * st, hip=bob - .02, cy=.08 * np.sin(ph * 2 * PI) * st, hdp=.05, ear=.35 - .35 * stop, ear2=.15, earsp=.12, haR=(.30, .30, .50), curlR=0., haL=(.10 + .10 * np.sin(ph * 2 * PI) * st, .26, .40))
    else:
        c = K((-1, 0), (-.25, .25), (.45, 1), (7, 1)); hg = K((0, 0), (.22, 0), (.80, 1), (7, 1)); hd = K((0, 0), (.45, 0), (1.35, 1), (7, 1)); sw = np.sin((t - .5) * 1.5) * ss((t - .6) / 1.) * .03; im = np.exp(-((t - .50) / .10) ** 2)
        upd(a, dict(gaze=(.05, .38 * (1 - .5 * hd)), blink=K((0, 0), (1.0, 0), (1.35, 1), (7, 1)), smile=.5, cheek=.7 * hd, browin=.8, squint=.25, jaw=-.12), pos=(MX, MY, 0), yaw=PI, hip=-.085 * c - .012 * im, sq=-.03 * im, hp=.12 * c, cp=.26 * c + .06 * hd, hdp=.10 + .16 * hd, hdr=-.10 * hd + sw, hr=sw * .5, hdy=.10 * hd, ear=.10 + .55 * hd, ear2=.15 + .25 * hd, earsp=.12 + .16 * hd, shrug=.3 * hg)
        a['HWL'] = (1.93, -.03, .45 + .01 * np.sin(t * 2.4)); a['strL'] = 1.2; a['hwL'] = hg; a['haL'] = (.36, .34, .36); a['fdL'] = (-.9, .25, -.25); a['pnL'] = (.25, 1, 0); a['hspL'] = 'w'; a['hkL'] = hg; a['epL'] = (-.1, 1., -.2); a['HWR'] = (1.84, .46, .66 + .01 * np.sin(t * 2.4)); a['hwR'] = hg; a['haR'] = (.36, .34, .40); a['fdR'] = (-.7, -.7, .1); a['pnR'] = (.6, -.6, 0); a['hspR'] = 'w'; a['hkR'] = hg; a['strR'] = 1.2
    return a
# ---------------------------------------------------------------- cameras, light and weather per shot
def cam(k, t):
    K = lambda *ks: key(t, ks); d = dict(SHOTS)[k]; e = lambda a, b: np.asarray(a, float) + (np.asarray(b, float) - a) * (t / d); o = np.array([nz(t, 11, .5), nz(t, 12, .5), nz(t, 13, .5)]) * .006
    if k == 'A': p, q, l, f, z = e((7.4, -3.5, 1.75), (6.3, -2.95, 1.40)), e((-.5, .15, 1.50), (-.2, .2, 1.40)), 32, 4., (2.15, .3, .8)
    elif k == 'B': p, q, l, f, z = e((4.45, -.55, .92), (4.25, -.50, .92)), e((2.15, .30, .86), (2.15, .32, .86)), 62, 1.6, (2.36, .30, .8)
    elif k == 'C': p, q, l, f, z = e((2.3, 0, 1.0), (2.45, .05, 1.0)), e((25, 2.0, .9), (25, 2.2, .7)), 50, 8, (25, 2, -1)
    elif k == 'D': p, q, l, f, z = e((4.35, .75, .92), (4.05, .80, .90)), e((2.15, .32, .80), (2.15, .36, .86)), 56, 1.6, (2.36, .34, .8)
    elif k == 'E': p, q, l, f, z = e((2.95, .95, .30), (2.70, .88, .28)), e((-2.6, -.02, 1.92), (-2.6, .0, 1.98)), 24, 5., (.95, -.35, .7)
    elif k == 'F': x = K((0, .45), (.4, .35), (1.3, -.55), (2.3, -1.75)); y = K((0, .78), (1.3, .80), (2.0, 1.02), (2.3, 1.02)); p, q, l, f, z = (x + .95, -3.9, y * .55 + .22), (x - .12, 0, y), 38, 2.8, (x, -.1, y)
    elif k == 'G': y = K((0, 1.38), (.6, 1.36), (1.5, .72), (2.1, .62)); p, q, l, f, z = (-.72, -2.75, y * .55 + .45), (-2.28, 0, y), 48, 2.8, (-2.3, -.1, y)
    elif k == 'H': p, q, l, f, z = e((-.25, -.95, .62), (-.55, -.85, .62)), e((-2.2, -.02, .60), (-2.2, 0, .64)), 48, 1.8, (-2.08, -.12, .62)
    elif k == 'I': u = K((0, 0), (STRIKE, 1), (3.8, 1.05)); s = max(t - STRIKE, 0); sh = .02 * np.exp(-s * 4) * np.sin(s * 70) * (t > STRIKE); p, q, l, f, z = np.array((-1.05, -3.35, .95)) * (1 - u) + np.array((-1.45, -2.85, .80)) * u + [0, 0, sh], np.array((-2.10, 0, .92)) * (1 - u) + np.array((-2.16, 0, .82)) * u + [0, 0, sh], 50, 2.8, (-2.2, -.12, .8)
    elif k == 'J': u = ss(t / d * 1.0); s = np.exp(-t * 2.5) * .03 * np.sin(t * 60); p, q, l, f, z = np.array((-4.6, -7.6, 1.0)) * (1 - u) + np.array((-5.2, -8.4, 2.5)) * u + [0, 0, s], np.array((1.8, -1.4, 1.9)) * (1 - u) + np.array((2.0, -1.6, 2.5)) * u + [0, 0, s], 24, 9, (-2, 0, 1)
    elif k == 'K': p, q, l, f, z = e((.62, -1.10, .84), (.42, -1.02, .86)), e((-1.28, .0, .90), (-1.28, .0, .92)), 50, 1.8, (-1.08, -.06, .82)
    elif k == 'L': p, q, l, f, z = e((-2.30, -.95, 1.02), (-2.15, -.90, 1.04)), e((3.2, .42, 1.18), (3.2, .40, 1.15)), 36, 3.5, tuple(np.array((-1.2, 0, .8)) * (1 - ss((t - .3) / .6)) + np.array((2.9, .2, 1.3)) * ss((t - .3) / .6))
    elif k == 'M': u = ss(t / d); p, q, l, f, z = np.array((-.35, -1.95, .98)) * (1 - u) + np.array((-1.25, -2.40, 1.12)) * u, np.array((2.20, .12, 1.02)) * (1 - u) + np.array((2.30, .22, 1.34)) * u, 46, 2.6, (2.1, .05, .9)
    return np.asarray(p, float) + o * (k not in 'C'), np.asarray(q, float) + o * .6, l, f, float(np.linalg.norm(np.asarray(z) - p))
def sky(k, t):
    """phase 0 cold fog .. 1 sunrise, plus overrides"""
    if k in 'ABCDEFGHI': p = 0.; o = {}
    if k == 'C': o = dict(rho=.050 + .09 * ss((t - .75) / .7), h0=.4 + 3 * ss((t - .7) / .8), roll=5.)
    if k == 'H': o = dict(rho=.05)
    if k == 'J': p = float(ss((t - .15) / 2.3)); o = {}; o['glow'] = 1.35 * p + .9 * float(np.exp(-((t - 1.9) / .8) ** 2))
    if k in 'KLM': p = 1.; o = {}
    if k == 'K': o = dict(sun=1.7)
    if k == 'L': o = dict(rho=.030 - .012 * ss(t / 2.2), h0=-1.6 - 1.6 * ss(t / 2.5), H=1.7, glow=1.15, roll=2.2)
    if k == 'M': o = dict(glow=1.0)
    return p, o
CK, CW = (.56, .72, 1.), (1., .70, .44)
def lamps(k, t, tgt):
    """key, rim, fill as (offset from the subject, energy, size, colour)"""
    c = np.asarray(tgt, float)
    L = dict(A=[((2.5, -3.0, 3.5), 170, 2., CK), ((-2.2, 2.6, 2.6), 190, 1., (.75, .86, 1)), None], B=[((1.7, -1.9, 1.7), 60, .9, CK), ((-1.9, 1.5, 1.7), 95, .7, (.72, .85, 1)), ((2.2, 1.6, .2), 9, 1.5, (.5, .6, .8))], C=[None] * 3,
             D=[((1.9, 1.9, 1.7), 60, .9, CK), ((-1.9, -1.3, 1.7), 95, .7, (.72, .85, 1)), ((2.2, -1.4, .2), 9, 1.5, (.5, .6, .8))], E=[((2.4, -1.6, 2.2), 230, 1.5, CK), ((-1.9, 2.2, 2.4), 210, 1., (.8, .9, 1)), ((-2.0, -2.6, 3.2), 260, 2., (.60, .74, 1.))],
             F=[((1.6, -2.7, 2.6), 170, 1.4, CK), ((-.4, 2.6, 2.3), 190, 1., (.8, .9, 1)), ((-1.6, -3.2, 2.6), 120, 2., (.6, .74, 1))], G=[((1.8, -2.0, 1.8), 95, 1.1, CK), ((.6, 2.2, 1.6), 110, .8, (.8, .9, 1)), ((.35, -2.4, .1), 26, 1.2, (.75, .8, .9))],
             H=[((1.5, -1.7, 1.5), 42, .9, CK), ((-.05, 1.55, 1.1), 40, .6, (.8, .9, 1)), ((1.5, 1.0, .1), 6, 1.2, (.6, .65, .8))], I=[((-.05, -2.3, 1.9), 70, 1., CK), ((1.9, 1.3, 1.6), 100, .8, (.8, .9, 1)), None], J=[((1.6, -2.6, 2.4), 110 * (1 - ss(t / 1.5)), 1.5, CK), None, None],
             K=[((1.7, -1.4, .9), 38, 1.1, CW), ((-1.4, 1.4, 1.5), 40, .7, (1., .80, .62)), None], L=[((-2.4, -1.8, 1.8), 40, 2., (1, .80, .66)), None, None], M=[((-2.1, -2.2, 1.5), 62, 1.8, (1., .80, .64)), None, None])[k]
    if k == 'H': w = float(key(t, [(0, 0), (2.0, 0), (3.6, 1), (5, 1)])); a = L[0]; L[0] = (a[0], a[1], a[2], tuple(np.array(CK) * (1 - w * .6) + np.array(CW) * w * .6))
    if k == 'I': w = .6; a = L[0]; L[0] = (a[0], a[1] * (1 + .8 * np.exp(-max(t - STRIKE, 0) * 2) * (t > STRIKE)), a[2], tuple(np.array(CK) * (1 - w) + np.array(CW) * w))
    return [(n, None if l is None else (c + l[0], c, l[1], l[2], l[3])) for n, l in zip(('key', 'rim', 'fill'), L)]
WIND = dict(A=2.6, B=2.0, C=0, D=1.6, E=1.4, F=.6, G=.3, H=.35, I=.12, J=.5, K=.5, L=.6, M=.45)
def gongstate(k, t):
    if k == 'G': return dict(t=None, sw=-.012 * np.exp(-t * 1.2) * np.sin(t * 4.5 + .2), hum=.004 * np.exp(-t * 6) * np.sin(t * 90))
    if k == 'H': return dict(t=None, hum=sum(.0045 * np.exp(-((t - a) / .10) ** 2) * np.sin((t - a) * 60) for a in (1.46, 1.66, 2.42, 2.62, 3.34, 3.54)))
    if k == 'I': s = t - STRIKE; return dict(t=s if s > 0 else None, sw=-.030 * (1 - np.exp(-max(s, 0) * 3)) * np.cos(max(s, 0) * 2.6))
    if k == 'J': return dict(t=t + dict(SHOTS)['I'] - STRIKE, sw=-.030 * np.cos((t + 1.05) * 2.6) * np.exp(-t * .3))
    return dict(t=None, sw=.004 * np.sin(t * 1.1))
# ---------------------------------------------------------------- cloth ribbons + tail + ear springs
class Dyn:
    """pre-simulated secondary motion for one character in one shot, sampled at 96 Hz"""
    HZ = 96; TS1 = np.array([[-.20, 0, .24], [-.40, 0, .16], [-.58, 0, .17], [-.72, .02, .27], [-.80, .03, .44], [-.79, .03, .62], [-.72, .03, .78]]); TS2 = np.array([[-.16, .02, .12], [-.17, .22, .045], [-.10, .42, .04], [.06, .56, .04], [.26, .60, .045], [.44, .53, .07], [.58, .40, .13]])
    def __init__(s, c, fn, k, dur, wind, rib):
        N = 16; s.c = c; s.fn = fn; HZ = s.HZ; pre = HZ; n = int(dur * HZ) + pre + 8; u = np.linspace(0, 1, N); sh = [PchipInterpolator(np.linspace(0, 1, 7), q, axis=0)(u) for q in (s.TS1, s.TS2)]; dt = 1. / HZ; s.pre = pre; s.tail = np.zeros((n, N, 3)); s.ear = np.zeros((n, 2, 2)); s.rib = np.zeros((n, len(rib), N, 3)); s.nm = np.zeros((n, len(rib), 3)); X = V = None; e = np.zeros((2, 2)); ev = e.copy(); ph = None; pv = None; R = Rv = None
        for i in range(n):
            t = (i - pre) * dt; tq = max(t, 0.); a = fn(tq); M = c.joints(a); S = a.get('scale', 1.); mix = a.get('tail', 0.); H = M['hips']; tg = (sh[0] * (1 - mix) + sh[1] * mix) @ H[:3, :3].T + H[:3, 3]; W = np.array([-1., .22, .04]) * wind; tb = lambda q: 1 + .55 * noise3(q * .9 + [t * 1.9, 0, t * .7], 1.)[:, None]
            if k == 'I': W = W * (1 - ss((t - .3) / 1.)) + np.array([5.5, 0, .4]) * float(np.exp(-max(t - STRIKE, 0) * 4) * (t > STRIKE))
            if k == 'J': W = W + np.array([5.0, 0, .3]) * float(np.exp(-t * 2.2) * (t > 0))
            if X is None: X, V = tg.copy(), 0 * tg
            kk = (900 - 760 * u ** .6)[:, None]; cc = 2 * .42 * np.sqrt(kk); L = np.linalg.norm(np.diff(tg, axis=0), axis=1)
            sway = np.zeros_like(tg); sway[:, 1] = (.05 * np.sin(t * 2.2 - u * 3) * u * (1 - mix * .7)) * S
            for _ in range(2):
                h = dt / 2; V = V + h * (kk * (tg + sway - X) - cc * V + (W * tb(X) * 3. - 0) * u[:, None] ** 2); X = X + h * V; X[0] = tg[0]; X[1] = tg[1]
                for j in range(1, N): d = X[j] - X[j - 1]; X[j] = X[j - 1] + d * (L[j - 1] / (np.linalg.norm(d) + 1e-9))
                lo = .032 * S; b = (X[:, 2] < lo) & (a['pos'][2] > -.05); X[b, 2] = lo; V[b] *= [.6, .6, 0]
            s.tail[i] = X
            hp = M['head'] @ np.r_[c.J['ear2'] * [1, 0, 1], 1]; hp = hp[:3]; v = 0 * hp if ph is None else (hp - ph) / dt; ac = 0 * v if pv is None else (v - pv) / dt; ac = np.clip(ac, -60, 60); hr = M['head'][:3, :3]; la = ac @ hr; lw = W @ hr
            tgE = np.array([-la[0] * .006 - lw[0] * .10, -la[1] * .005 + lw[1] * .06]); tgE = np.clip(tgE, -.5, .5); gust = 1 + .8 * np.array([nz(t, 21, 2.3), nz(t, 22, 2.1)])
            for w in range(2): f = 210 * (tgE * (gust[w] if wind > .3 else 1) - e[w]) - 9.5 * ev[w]; ev[w] += dt * f; e[w] += dt * ev[w]
            s.ear[i] = e; ph, pv = hp, v
            # ribbons: position based, three round colliders and the ground
            if len(rib):
                C = M['chest']; r0 = np.stack([(C @ np.r_[q[0], 1])[:3] for q in rib]); d0 = np.stack([C[:3, :3] @ q[1] / S for q in rib]); ln = np.array([q[2] for q in rib]) * S / (N - 1); s.nm[i] = np.stack([norm(C[:3, :3] @ q[3]) for q in rib])
                if R is None: R = r0[:, None] + d0[:, None] * (ln[:, None] * np.arange(N))[..., None]; Rp = R.copy()
                cs = [((C @ np.r_[c.J['chest'] + [0, 0, .05], 1])[:3], .205 * S), ((H @ np.r_[c.J['hips'], 1])[:3], .235 * S), ((M['head'] @ np.r_[c.HC + np.array([-.01, 0, .20]) * c.k, 1])[:3], .300 * S * c.k)]
                for _ in range(2):
                    h = dt / 2; vel = (R - Rp) / h; q = R.reshape(-1, 3); acc = np.array([0, 0, -7.5]) + 5.5 * (W * tb(q) + noise3(q * 1.7 + [0, t * 2, 5], 1.)[:, None] * [.15, .5, .3] * wind - vel.reshape(-1, 3) * .75); Rp, R = R, R + (R - Rp) * .998 + acc.reshape(R.shape) * h * h
                    for it in range(10):
                        R[:, 0] = r0; R[:, 1] = r0 + d0 * ln[:, None]; d = R[:, 1:] - R[:, :-1]; l = np.linalg.norm(d, axis=2, keepdims=True); g = d * (1 - ln[:, None, None] / (l + 1e-9)) * .5; R[:, 1:] -= g; R[:, :-1] += g
                        if it % 3 == 2:
                            d = R[:, 2:] - 2 * R[:, 1:-1] + R[:, :-2]; R[:, 1:-1] += d * .06
                            for o, rr in cs: d = R[:, 2:] - o; l = np.linalg.norm(d, axis=2, keepdims=True); R[:, 2:] = np.where(l < rr, o + d / l * rr, R[:, 2:])
                            if a['pos'][2] > -.05: R[..., 2] = np.maximum(R[..., 2], .02)
                    R[:, 0] = r0
                s.rib[i] = R
    def at(s, A, t): x = t * s.HZ + s.pre; i = int(np.clip(np.floor(x), 0, len(A) - 2)); f = np.clip(x - i, 0, 1); return A[i] * (1 - f) + A[i + 1] * f
class Scarf:
    def __init__(s, c, nm, col, trim, L=(.66, .52), w=.088):
        s.c = c; s.N, s.m = 44, 14; m = wd.cloth_mat(nm, col, trim); B = c.parts()[0]; zc = c.J['head'][2] - .035; th = np.linspace(0, 2 * PI, 72, endpoint=False); s.th = th; tilt = -.10; rad = np.linspace(.03, .42, 160); q = np.stack([rad[:, None] * np.cos(th) - .012, rad[:, None] * np.sin(th), zc + tilt * rad[:, None] * np.cos(th)], -1); d = B.eval(q); d[:20] = -1; r = rad[np.array([np.argmax(d[:, i] > 0) for i in range(72)])]; r = np.convolve(np.r_[r[-6:], r, r[:6]], np.ones(7) / 7, 'same')[6:-6]; r = np.minimum(r, .205)
        a = np.linspace(0, 2 * PI, 26, endpoint=False); A, T = np.meshgrid(a, th); V = []
        for j, (dz, ro, h, wv) in enumerate(((.022, .016, .040, 0.), (-.026, .022, .043, 1.3))):
            fold = .006 * np.sin(5 * A + 3 * T + wv) + .005 * np.sin(9 * T + 2 * A + wv * 2) + .004 * np.sin(3 * A - 7 * T); R = r[:, None] + ro + (.030 + fold) * np.cos(A); z = zc + tilt * R * np.cos(T) + dz + .008 * np.sin(2 * T + wv * 2) + (h * .80 + fold) * np.sin(A); V.append(np.stack([R * np.cos(T) - .012, R * np.sin(T), z], -1).reshape(-1, 3))
        F = tube_faces(72, 26); F = np.r_[F, np.stack([71 * 26 + np.arange(26), 71 * 26 + (np.arange(26) + 1) % 26, (np.arange(26) + 1) % 26, np.arange(26)], 1)]; vf = [(v, F) for v in V]
        kn = sphere(28); ang = PI - .55; ri = np.interp(ang, th, r); kp = np.array([(ri + .040) * np.cos(ang) - .012, (ri + .040) * np.sin(ang), zc - .012]); v = kn[0] * [.036, .044, .046] * (1 + .10 * np.sin(kn[0] @ [3, 9, 5]))[:, None]; vf.append((v @ euler(ang).T + kp, kn[1])); s.lv, f = join(vf); s.loop = mesh(nm + 'loop', s.lv, f, m); uv = np.concatenate([np.stack([T.ravel() * .20, A.ravel() * .045, 0 * T.ravel()], 1)] * 2 + [kn[0] * .05]); attr(s.loop, 'uvw', uv); attr(s.loop, 'trim', np.zeros(len(uv)))
        o = np.array([np.cos(ang), np.sin(ang), 0]); s.rib = [(kp + o * .012, norm(o + [0, .15, -.35]), L[0], np.array([-o[1], o[0], .15])), (kp + o * .010 + [0, 0, -.014], norm(o + [-.1, -.4, -.8]), L[1], np.array([-o[1], o[0], -.25]))]; s.w = w; s.o = []
        for i in range(2): e = mesh(nm + 'rib%d' % i, np.random.rand(s.N * s.m, 3), tube_faces(s.N, s.m), m); u = np.repeat(np.linspace(0, 1, s.N), s.m); b = np.tile(np.cos(np.linspace(0, 2 * PI, s.m, endpoint=False)), s.N); attr(e, 'uvw', np.stack([b * w * .5, u * L[i], 0 * u], 1)); attr(e, 'trim', (((u > .82) & (u < .86)) | ((u > .885) & (u < .905))) * 1.); s.o.append(e)
    def solve(s, M, dyn, t, S):
        O = {}; C = M['chest']; O[s.loop.name] = s.lv @ C[:3, :3].T + C[:3, 3]; R = dyn.at(dyn.rib, t); nm = dyn.at(dyn.nm, t); u = np.linspace(0, 1, s.N); a = np.linspace(0, 2 * PI, s.m, endpoint=False)
        for i, o in enumerate(s.o):
            P = PchipInterpolator(np.linspace(0, 1, R.shape[1]), R[i], axis=0)(u); T = norm(np.gradient(P, axis=0)); b = norm(nm[i]); B = np.zeros_like(P)
            for j in range(s.N): b = norm(b - T[j] * (b @ T[j])); B[j] = b
            tw = (.7 * np.sin(u * 5 + t * 1.6 + i * 2) + .4 * np.sin(u * 9 - t * 2.7)) * u; Nn = np.cross(T, B); B2 = B * np.cos(tw)[:, None] + Nn * np.sin(tw)[:, None]; N2 = np.cross(T, B2); w = s.w * S * .5 * np.interp(u, [0, .05, .25, 1], [.42, .55, .9, 1.05]); th = .0085 * S * np.interp(u, [0, .1, .97, 1], [1.8, 1., 1., .5]); c = np.cos(a); cup = (.012 * np.sin(u[:, None] * 13 + c * 2.2 + i) + .022 * (c ** 2 - .5) * np.cos(u[:, None] * 6)) * S
            sg = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .6; O[o.name] = (P[:, None] + B2[:, None] * (w[:, None] * c)[..., None] + N2[:, None] * (th[:, None] * sg + cup)[..., None]).reshape(-1, 3)
        return O
class Lantern:
    def __init__(s):
        g = G('glass'); p = g.attr('rest', 'Vector'); z = g.n('SeparateXYZ', 2, None, Vector=p); f = g.ramp(g.math('ABSOLUTE', g.math('ADD', z, .235)), .075, .0, .35, 1.); g.surf(g.n('Emission', 0, None, Color=g.mix(f, (1., .30, .06), (1., .66, .28)), Strength=g.math('MULTIPLY', f, 7.))); im = G('iron'); q = im.attr('rest', 'Vector'); im.bsdf(Base_Color=im.mix(im.noise(q, 30, 5), (.05, .035, .025), (.30, .17, .07)), Metallic=.9, Roughness=.42, Normal=im.bump(im.noise(q, 60, 4), .3, .003))
        cap = lathe([(1e-3, -.085), (.018, -.088), (.030, -.105), (.066, -.140), (.072, -.150), (.066, -.156), (1e-3, -.156)], 40); bs = lathe([(1e-3, -.312), (.058, -.312), (.068, -.318), (.068, -.332), (.058, -.342), (1e-3, -.342)], 40); c = np.linspace(-.3, PI + .3, 24); ring = tube(np.stack([.034 * np.cos(c), 0 * c, -.075 + .062 * np.sin(c) * 1.2], 1), .0045, 8); rods = [tube([[.058 * np.cos(x), .058 * np.sin(x), -.150], [.064 * np.cos(x), .064 * np.sin(x), -.235], [.058 * np.cos(x), .058 * np.sin(x), -.320]], .0045, 8) for x in np.arange(6) * PI / 3]
        s.mv, f = join([cap, bs, ring] + rods); s.m = mesh('lmetal', s.mv, f, im.m); attr(s.m, 'rest', s.mv); s.gv, f = lathe([(1e-3, -.312), (.046, -.310), (.052, -.235), (.046, -.158), (1e-3, -.156)], 40); s.gv = s.gv; s.g = mesh('lglass', s.gv, f, g.m); attr(s.g, 'rest', s.gv); l = bpy.data.lights.new('lant', 'POINT'); l.color = (1, .55, .22); l.shadow_soft_size = .08; l.energy = 14; s.l = link(bpy.data.objects.new('lant', l))
    def solve(s, p, t, S=1.7, sw=1.): R = euler(.4, .06 * sw * np.sin(t * 3.1), .08 * sw * np.sin(t * 2.6 + 1)) * S; q = np.asarray(p) + [0, 0, .015]; s.l.location = q + R @ np.array([0, 0, -.235]); return {'lmetal': s.mv @ R.T + q, 'lglass': s.gv @ R.T + q}
# ---------------------------------------------------------------- the whole set
def press(gong, O, L=.05, gap=.010):
    """soft contact: whatever touches the bronze flattens against it and never passes through"""
    from scipy.ndimage import maximum_filter, gaussian_filter
    n = 170; h = 2.1 / n * 2; q = gong; yz = ((q[:, 1:] - [0, GZ]) / h + n / 2).round().astype(int); ok = ((yz >= 0) & (yz < n)).all(1); m = np.full((n, n), -9.); np.maximum.at(m, (yz[ok, 0], yz[ok, 1]), q[ok, 0]); m = maximum_filter(m, 5); m = gaussian_filter(np.maximum(m, GX + .03), 1.5); R = {}
    for k, v in O.items():
        v = np.asarray(v); p = v.reshape(-1, 3); s = map_coordinates(m, ((p[:, 1:] - [0, GZ]) / h + n / 2).T, order=1, mode='nearest') + gap; d = p[:, 0] - s; i = (d < L) & (d > -1.) & (p[:, 0] < GX + 1.2)
        if not i.any(): R[k] = v; continue
        w = 1 - ss((np.hypot(p[i, 1] , p[i, 2] - GZ) - GR + .03) / .10); p = p.copy(); p[i, 0] += w * (L * np.exp((d[i] - L) / L) - d[i]); R[k] = p.reshape(v.shape).astype(v.dtype)
    return R
class Film:
    def __init__(s, hairk=1.):
        s.kid = cr.Critter(cr.KID, hairk=hairk); s.mom = cr.Critter(cr.MOM, hairk=hairk); s.W = wd.World(); s.ks = Scarf(s.kid, 'red', (.50, .030, .022), (.80, .50, .16)); s.ms = Scarf(s.mom, 'teal', (.030, .20, .22), (.80, .55, .22), (.60, .50), .10); s.lan = Lantern()
        g = G('spark'); g.surf(g.n('Emission', 0, None, Color=(1., .42, .12), Strength=14.)); v, f = sphere(24, .10); s.sv = v; s.spark = mesh('spark', v, f, g.m); s.W.finish(); s.shot = None
        s.kobj = s.kid.objs + [s.ks.loop] + s.ks.o; s.mobj = s.mom.objs + [s.ms.loop] + s.ms.o + [s.lan.m, s.lan.g, s.lan.l]
        for o in s.W.fl + s.W.obj.get('x', []): pass
    def begin(s, k):
        s.shot = k; d = dict(SHOTS)[k] + .1; s.hk = k != 'C'; s.hm = k in 'LM'
        for o in s.kobj: o.hide_render = not s.hk
        for o in s.mobj: o.hide_render = not s.hm
        s.spark.hide_render = k != 'C'; s.dk = Dyn(s.kid, lambda t: kid(k, t), k, d, WIND[k], s.ks.rib) if s.hk else None; s.dm = Dyn(s.mom, lambda t: mom(k, t), k, d, WIND[k], s.ms.rib) if s.hm else None
    def pose(s, c, dyn, a, t, scarf):
        e = dyn.at(dyn.ear, t); a = dict(a); a['ear'] = np.broadcast_to(a['ear'], 2) + e[:, 0]; a['ear2'] = np.broadcast_to(a['ear2'], 2) + e[:, 0] * 1.3; a['earsp'] = np.broadcast_to(a['earsp'], 2) + e[:, 1] * [1, -1]; M = c.joints(a); S = a.get('scale', 1.); P = dict(M=M, face=a['face'], tail=dyn.at(dyn.tail, t), scale=S, t=t); O = c.solve(P); O.update(scarf.solve(M, dyn, t, S)); return O, M
    def geo(s, t):
        k = s.shot; O = {}; g = gongstate(k, t); O.update(s.W.bell(g['t'], g.get('sw', 0.), g.get('hum', 0.))); O.update(s.W.flags(t + T0[k] / FPS, dict(A=1.2, I=.25, J=.9, M=.4).get(k, .7)))
        if s.hk: o, s.Mk = s.pose(s.kid, s.dk, kid(k, t), t, s.ks); O.update(press(O['gong'], o) if k in 'GH' else o)
        if s.hm: o, s.Mm = s.pose(s.mom, s.dm, mom(k, t), t, s.ms); O.update(o); h = s.Mm['haR'] @ np.r_[s.mom.J['tip'] * [1, -1, 1] - [0, 0, .02], 1]; O.update(s.lan.solve(h[:3], t) if k == 'L' else s.lan.solve((2.6, 2.3, .575), t, sw=0.))
        if k == 'C': O['spark'] = s.sv * (1 + .15 * nz(t, 31, 7)) + [21 + .4 * t, 2.7 - 1.0 * t, -.9 + .13 * np.sin(t * 5.5)]
        return O
    def light(s, t):
        k = s.shot; p, q, l, f, z = cam(k, t); ph, ov = sky(k, t); s.W.state(ph, t + T0[k] / FPS, p, **ov); tg = (s.Mk['head'] @ np.r_[s.kid.HC + [0, 0, .15], 1])[:3] if s.hk else np.zeros(3)
        if k in 'LM': tg = np.array([2.2, .2, 1.])
        if k == 'E': tg = np.array([.95, -.35, 1.])
        for n, L in lamps(k, t, tg): s.W.lamp(n, (0, 0, 9), (0, 0, 0), 0, 1, (1, 1, 1)) if L is None else s.W.lamp(n, *L)
        if s.hm: s.lan.l.data.energy = 14 * (1 + .12 * nz(t, 33, 6))
