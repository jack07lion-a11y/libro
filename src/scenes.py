"""Direction: what happens in every shot, second by second, and how the camera moves. W is the world built by film.py."""
import numpy as np, bpy, json, os
import film as F_, motion as mo, sets, faces, tack, army, anim, rig, face, board, mats
from motion import A, TAU, ss, rot, about, sn1, mat, putv, tr, norm
V = mo.SPEED
P = army.place
def rig_cam(W, l, t, lens, focus, roll=0., ride=0., move=lambda t: (0, 0, 0), aim=lambda t: (0, 0, 0), zoom=lambda t: 0., shake=.0, bob=0., foc=lambda t: (0, 0, 0)):
    """l, t as on the storyboard; ride = follows the horses at their speed; shake = handheld; bob = the car on the rough road"""
    l, t_, f = A(*l), A(*t), A(*focus)
    h0 = W.hero.horse if W.hero and W.hero.horse is not None else W.horses[0] if W.horses else None; W.v = V * (h0.sc if h0 is not None and h0.go else 1.)
    def c(t):
        d = A(ride * W.v * (t - W.tm), 0, 0); b = bob * A(0, .5 * sn1(9 * t, 1), sn1(13 * t, 2) + .6 * np.sin(TAU * t / mo.STRIDE)); h = F_.hand(t, shake); return l + d + A(*move(t)) + h + b, t_ + d + A(*aim(t)) + h * .4 + b * .5 + F_.hand(t, shake * .5, 9), lens + zoom(t), roll + shake * .25 * sn1(1.3 * t, 5), f + d + A(*foc(t))
    W.cam = c
def onface(W, stop=None):
    """the focus puller: the lens stays on the nearer eye however the man breathes, rides or turns"""
    c0 = W.cam; E = list(W.hero.N.eyes) if W.hero else list(W.king.r.eyes); p = lambda e: np.array(e.matrix_basis.translation)
    def c(t):
        q = list(c0(t)); l = np.asarray(q[0], float); e = min((p(e) for e in E), key=lambda x: np.linalg.norm(x - l)); f = np.asarray(q[1], float) - l; f /= np.linalg.norm(f); q[4] = l + f * ((e - l) @ f - .010); W.eyeD = lambda: (e - l) @ f; return tuple(q)
    W.cam = c
    if stop: bpy.context.scene.camera.data.dof.aperture_fstop = stop
def wide(W, half): sets.WIDE[:] = [half, int(half * 2 / .062)]
def splashes(W, n, near=0., k=420, big=1.):
    """the n horses closest to the lens throw water"""
    for h in sorted([h for h in W.horses if h.go], key=lambda h: abs(h.x0 - near) + .3 * abs(h.y0))[:n]: W.splash.append(F_.Splash(h, k, big))
bump = lambda t, a, b, w=.35: ss((t - a) / w) * (1 - ss((t - b) / w))
def base(W, half=12.9): wide(W, half)
def pre(track=0., tm=0., half=12.9, rain=1.):
    def f(W): W.track = track * V * W.T; W.tm = tm * W.T; wide(W, half); sets.RAIN[0] = rain
    return f
# ================= I. CHASE
s01_pre = pre(0, .53, 26)
def s01(W): W.flash = .7; splashes(W, 1, 9.5, 500); rig_cam(W, (6, 19, 1.9), (.9, 0, 4.0), 26, (9.5, 1, 1.5), move=lambda t: (1.6 * (t - 2.4), 0, .05 * t), aim=lambda t: (5.3 * (t - 2.4), 0, 0), shake=.02)
s02_pre = pre(1, .5, 17)
def s02(W): W.ride_l = 1.; splashes(W, 1, 0, 1100, 1.15); splashes(W, 3, -7, 260); rig_cam(W, (3.1, 1.75, .30), (0, -.1, .84), 26, (.6, .15, .3), .07, 1., lambda t: (.25 - .25 * t, 0, .03 * t), shake=.012, bob=.012)
s03_pre = pre(1, .5, 17)
def s03(W): W.ride_l = 1.; W.ride = lambda t: bump(t, .55, 1.55); splashes(W, 1, 0, 300); rig_cam(W, (1.35, 6.2, 1.75), (.36, 0, 1.98), 68, (.4, .2, 2.0), 0, 1., lambda t: (.35 - .28 * t, 0, 0), shake=.018, bob=.018); onface(W, 4)
s04_pre = pre(0, .50, 26)
def s04(W):
    W.ride_l = .55; splashes(W, 6, 2.2, 330); W.cam = None; rig_cam(W, (20, 1.0, 1.05), (0, -.2, 1.55), 105, (2.2, 0, 1.8), move=lambda t: (1.6 * t, 0, .10 * t), aim=lambda t: (0, 0, .12 * t), zoom=lambda t: -11 * t, foc=lambda t: (V * (t - W.tm), 0, 0), shake=.02, bob=.010)
s05_pre = pre(1, .5, 14)
def s05(W): W.ride_l = 1.; rig_cam(W, (3.6, 1.75, 1.98), (.22, -.02, 2.18), 74, (.45, 0, 2.25), 0, 1., lambda t: (-.18 * t, 0, 0), shake=.028, bob=.022)
s06_pre = pre(1, .5, 28)
def s06(W): W.ride_l = .9; splashes(W, 3, 6, 260, 1.3); a = lambda t: t / W.T - .5; rig_cam(W, (3.5, 9.5, 21), (1.2, -.2, 0), 30, (1.2, -.2, 0), 0, .92, lambda t: (3 * a(t), -5.5 * a(t), -5 * a(t)), aim=lambda t: (2.5 * a(t), 0, 0), shake=.03)
s07_pre = pre(0, .05, 27)
def s07(W): W.flash = 1.0; W.ride_l = .93; splashes(W, 1, 0, 700); rig_cam(W, (-7.4, 1.5, 2.7), (6, .1, 2.15), 32, (0, 0, 2), 0, .95, lambda t: (0, 0, .10 * t), aim=lambda t: (0, 0, .15 * t), shake=.025, bob=.015)
# ================= II. RUIN, OUTSIDE
s08_pre = pre(0, 0, 18)
def s08(W):
    W.flash = .56; n = W.horses[0].n; st0 = n.pose
    def neigh(t):
        st, ph = st0(t); k = bump(t, .30, 1.15, .28); st['neck'] += .34 * k + .05 * k * np.sin(17 * t); st['head'] += .42 * k + .09 * k * np.sin(23 * t); st['neck_yaw'] = -.25 + .6 * ss((t - 1.3) / 1.2); B = st['body'].copy(); B[2, 3] += .015 * k; st['body'] = B; p = bump(t, 1.75, 2.35, .22); f, q, u = st['legs']['FL']; st['legs']['FL'] = [np.asarray(f, float) + A(.10 * p * np.sin(9 * t), 0, .20 * p), (-1.1 * p, -.9 * p), u + .25 * p]; return st, ph
    n.pose = neigh; W.horses[0].n.t = None; rig_cam(W, (6.4, 15.5, .62), (-.6, 0, 4.7), 21, (2, 5, 1.5), move=lambda t: (-.25 * t, -.22 * t, .42 * t), aim=lambda t: (0, 0, -.12 * t), shake=.012)
def march(W, sp=.85, still=('f2',), frac=.7, seed=1, mid=.5):
    r = np.random.default_rng(seed)
    for m in W.men:
        if m.horse is None and m.k not in still and r.random() < frac: m.act = F_.walker(sp * r.uniform(.85, 1.12), r.uniform(1.02, 1.16), r.normal(0, .15), mid=mid * W.T, look=r.normal(0, .2))
s09_pre = pre(0, 0, 18)
def s09(W): march(W, .85, ('f2',), .75, 4); rig_cam(W, (.7, 16.0, 2.55), (0, 0, 2.45), 28, (0, 7, 1.5), move=lambda t: (-.10 * t, -.55 * t, -.02 * t), shake=.02)
s10_pre = pre(0, 0, 14)
def s10(W):
    m = W.men[0]; march(W, .8, ('f2',), .7, 6); W.lamps[:] = [(o, l, e * (.55 if c[0] == 1. else 1.), c) for o, l, e, c in W.lamps]
    def kneel(m, t):
        k = 1 - ss(t / .75); J = m.R.J; q = 1.2 * t; pel = np.eye(4); pel[:3, 3] = (-.05 * k, 0, .30 * k); T = pel @ about(m.R.pel, rot('y', -.22 * k + .10 * ss((t - .5) / .8) + .015 * sn1(q)) @ rot('z', .05 * sn1(q, 2))); d = ss((t - .35) / .8); wr = J['WR'] + A(.10 * d - .05 * k, .10 * d, .30 * k - .34 * d) + .02 * A(sn1(2 * t, 1), sn1(1.7 * t, 2), sn1(2.2 * t, 3)); wl = J['WL'] + A(.05 * d, 0, .34 * k - .12 * d + .04 * d * np.sin(5 * t)); return m.X0, dict(pel=pel, tor=T, wl=wl, wr=wr, al=J['AL'], ar=J['AR']), (.10 * sn1(q, 4) + .35 * ss((t - 1.35) / .35), .16 * d - .22 * ss((t - 1.35) / .35), 0)
    m.act = kneel; rig_cam(W, (3.7, 10.3, 1.05), (.25, 6.2, .84), 36, (1.4, 7.4, .1), move=lambda t: (-.10 * t, -.16 * t, .05 * t), foc=lambda t: A(-1.05, -1.2, 1.0) * ss((t - .85) / .5), shake=.010)
def talk(m, v, act, amp=1.):
    """body follows the voice: nods and small beats of the free hand"""
    from scipy.ndimage import gaussian_filter1d; ts = np.arange(0, 12, .02); e = gaussian_filter1d([v(t)['jaw'] for t in ts], 5); g = lambda t: float(np.interp(t, ts, e))
    def f(m_, t):
        F, p, h = act(m_, t); a = g(t - .05) * amp; wl = p.get('wl'); return F, p if wl is None else dict(p, wl=wl + a * A(.16, .02, .20)), (h[0] * .5, h[1] + .12 * a, h[2] + .04 * sn1(2 * t, 3))
    m.act = f
s11_pre = pre(0, 0, 14)
def s11(W):
    c = W.men[0]; v = F_.Voice('s11_sardor', "Oqsoq uzoqqa ketolmas. Topinglar! Tirik kerak emas, boshini keltiring!", gain=1.55); F_.speaker(c, v, lambda t: dict(frown=.8 + .2 * sn1(t), squint=.35)); w = F_.walker(1.0, 1.05, 0., t0=-9, t1=1.35, mid=9.)
    def act(m, t):
        a = ss((t - 1.0) / .5); F, p, h = w(m, t); F2, p2, h2 = F_.idle(m, t)
        k = bump(t, 2.95, 4.6, .4); p = dict(p); J = m.R.J; p['wr'] = p['wr'] + k * A(.24, .02, .42) + .05 * k * A(0, sn1(3 * t), sn1(2.6 * t, 2)); return F, p, (h[0] * (1 - .6 * a) - .25 * bump(t, 2.2, 2.9), h[1], h[2])
    talk(c, v, act); [setattr(m, 'act', F_.walker(.9 + .05 * (i % 3), 1.04 + .03 * i, 0., t0=-9, t1=(1.7, 2.1, 1.5, 2.4, 1.9, 2.6, 1.6)[i % 7], mid=9.)) for i, m in enumerate(m for m in W.men if m.horse is None and m is not c)]; rig_cam(W, (1.9, 11.6, 1.15), (-.05, 6.0, 1.56), 50, (0, 6.8, 1.8), move=lambda t: (-.10 * t, -.27 * t, .05 * t), aim=lambda t: (0, 0, .025 * t), shake=.010)
# ================= III. RUIN, INSIDE
def shades(W, sp=.9, mid=.5):
    """hunters crossing the doorway: only their shadows reach the wall"""
    W.ground = False
    for i, m in enumerate(W.men): m.act = F_.walker(sp * (1 - .12 * i), 1.1, -.1, mid=mid * W.T + .8 * i)
s12_pre = s13_pre = s14_pre = s15_pre = pre()
def pain(t, a=1.): return dict(frown=.55 * a + .20 * a * sn1(.9 * t, 2), brow=.35 * a, squint=.28 * a + .08 * sn1(1.1 * t), jaw=.05 + .035 * np.sin(TAU * .33 * t), press=.2)
def s12(W): shades(W); W.hero.mood = pain; rig_cam(W, (4.3, 2.2, .85), (.45, -.45, .98), 24, (.3, 0, .8), move=lambda t: (-.10 * t, -.10 * t, .02 * t)); onface(W, None)
def s13(W): shades(W, .9, .55); W.hero.mood = pain; W.hero.gaze = lambda t: (-.25 + .55 * bump(t, 1.2, 2.4, .12), -.05 + .1 * bump(t, 1.2, 2.4, .12)); rig_cam(W, (2.9, 1.75, .74), (.05, -.02, .66), 46, (.05, .1, .85), move=lambda t: (-.11 * t, -.07 * t, 0)); onface(W, 4)
def s14(W):
    W.wrap = 1; h = W.hero; old = h.act
    def grip(h, t): F, p, hd = old(h, t); g = bump(t, .5, 1.5, .25) + .8 * bump(t, 2.6, 3.9, .3); return F, dict(p, grip=.35 + .65 * g, wr=p['wr'] + g * A(0, 0, .012) + .0016 * g * A(np.sin(61 * t), np.sin(53 * t), np.sin(67 * t))), hd
    h.act = grip; W.hero.mood = pain; k = lambda t: ss(t / W.T); rig_cam(W, (1.12, -1.22, .36), (.44, -.34, .27), 44, (.42, -.38, .16), move=lambda t: A(-.10, .06, .10) * k(t), aim=lambda t: A(-.06, 0, .07) * (k(t) - .35))
def s15(W): W.hero.mood = lambda t: faces.merge(pain(t, 1 - .75 * ss((t - 3.1) / .5)), dict(brow=.45 * ss((t - 3.2) / .5), **{'raise': .5 * ss((t - 3.25) / .4)})); W.hero.gaze = lambda t: (-.12 + .30 * ss((t - 3.15) / .12), -.28 + .30 * ss((t - 3.15) / .12) + .08 * ss((t - 3.7) / .2)); rig_cam(W, (1.36, .66, .93), (-.10, .05, .875), 82, (-.02, .05, .90), move=lambda t: (-.012 * t, 0, 0)); onface(W, 4)
# ================= IV. THE ANT
def climb(W, d): W.ant.dist = d
def follow(W, l, t, lens, focus, k=1., roll=0., extra=lambda t: (0, 0, 0), smooth=.25, **kw):
    """lens rides with the ant, a breath behind it"""
    a = W.ant; s0 = a.surf(W.d0, 0); pos = lambda u: A(0, *(np.mean([a.surf(a.dist(u - q * smooth), 0) for q in (0, .5, 1, 1.5)], 0) - s0)[1:]); rig_cam(W, l, t, lens, focus, roll, move=lambda t: pos(t) * k + A(*extra(t)), aim=lambda t: pos(t) * k, foc=lambda t: pos(t) * k, **kw)
steps = lambda t, sp: sp * t + .05 * np.sin(TAU * .7 * t) + .03 * np.sin(TAU * 1.9 * t)
def s16(W): x = F_.LASTX; W.d0 = 0.; climb(W, lambda t: steps(t, .58) - 1.9); follow(W, (x + 3.4, 7.6, -1.2), (x + .45, .25, .45), 52, (x + .45, .4, .6), extra=lambda t: (.0, -.10 * t, .10 * t))
def s17(W):
    x = F_.LASTX; W.d0 = 0.; sl = lambda t: .30 * ss((t - 2.0) / .16) - .10 * ss((t - 2.35) / .3); climb(W, lambda t: steps(min(t, 2.0), .62) - 1.0 - sl(t)); W.ant.body = lambda t: about(A(.1, 0, .3), rot('x', .10 * bump(t, 2.0, 2.5, .1) * np.sin(24 * t))) ; follow(W, (x + 2.5, .9, -4.2), (x + .1, -.2, 2.3), 38, (x + .4, -.2, 1.6), k=.55)
def s18(W):
    a = W.ant; X0 = a.base.copy(); a.base = np.eye(4); g = lambda t: .8 * t + .72 * t * t; F0 = X0.copy(); F0[:3, 3] += (0, 0, 1.6)
    def free(t): F = F0.copy(); F[:3, :3] = rot('x', 1.5 * t) @ rot('y', -.9 * t) @ F0[:3, :3]; F[:3, 3] += (.25 * t, .1 * np.sin(2 * t), -g(t)); return F
    a.free = free; r0 = np.array([1.05, .35, -.55])
    def grain(t, G_): M = np.eye(4); M[:3, :3] = rot('y', 3.1 * t) @ rot('x', 2.2 * t) @ F0[:3, :3]; M[:3, 3] = F0[:3, 3] + r0 * [.8, .8, 1] + (.45 * t, .35 * t, -g(t) * 1.1 - 1.1 * t ** 3); return M
    a.grainm = grain; c = lambda t: A(0, 0, 1.3 - g(t) + .25 * t + 2.0 * ss((t - 1.75) / .85)); rig_cam(W, (7.4, 5.8, 1.9), (2.1, .55, -.55), 56, (2.4, .4, -.6), .12, move=c, aim=c, foc=c)
def s19(W): 
    b = W.ant.base.copy(); W.ant.dist = lambda t: steps(t, .42) - .75; W.ant.lift = .30; W.hero.mood = lambda t: dict(brow=.35, squint=.10 + .12 * ss((t - 1.6) / 1.), frown=.3 - .2 * ss(t / 2)); W.hero.gaze = lambda t: (0., .05 + .035 * t); W.hero.blink = lambda t: .05 + .03 * sn1(2.3 * t) + .30 * np.exp(-((t - 1.2) / .10) ** 2)
    c = bpy.context.scene.camera; l = np.array(c.location); q = np.array(c.matrix_world if 0 else c.rotation_euler.to_matrix()); f = -q[:, 2]; E = W.hero.N.eyes; ep = lambda e: np.array(e.matrix_basis.translation); eye = min(E, key=lambda e: np.linalg.norm(np.cross(ep(e) - l, f)))
    W.cam = lambda t: (l + f * .010 * t, l + f * .010 * t + f, 125, 0, l + f * ((ep(eye) - l) @ f - .013)); W.eyeD = lambda: (ep(eye) - l) @ f
    c.data.dof.aperture_fstop = 9.
def s20(W):
    x = F_.LASTX; W.d0 = -.05; top = lambda t: -2.15 + steps(t, .62) if t < 3.3 else -2.15 + steps(3.3, .62) + .16 * ss((t - 3.3) / .6); climb(W, top); W.ant.body = lambda t: about(A(-.2, 0, .2), rot('y', -.30 * ss((t - 3.4) / .7) + .03 * sn1(2 * t))); rig_cam(W, (x + 1.5, 8.0, 8.8), (x - .5, -.1, 9.85), 54, (x + .3, .1, 9.6), move=lambda t: (-.05 * t, -.06 * t, .05 * t), aim=lambda t: (0, 0, .24 * ss((t - 2.) / 1.6)))
# ================= V. RISING
def s21(W):
    h = W.hero; W.ground = False; k = lambda t: ss((t - .5) / 2.2)
    def rise(h, t): F, p, hd = F_.hero_idle(h, t); T = p['tor'] @ about(h.R.pel, rot('y', .10 * (1 - k(t)))); g = ss((t - 3.7) / .3); return F, dict(p, tor=T, grip=.4 + .6 * g, wr=p['wr'] + .004 * g * A(0, 0, 1)), (hd[0], hd[1] + .34 * (1 - k(t)), hd[2])
    h.act = rise; h.gaze = lambda t: (.05, .18 - .28 * (1 - k(t))); h.mood = lambda t: faces.merge(pain(t, 1 - k(t)), dict(frown=.75 * ss((t - 2.4) / .9), squint=.45 * ss((t - 2.6) / .8), press=.6 * ss((t - 2.8) / .7))); rig_cam(W, (1.75, -.50, .72), (-.10, 0, .90), 52, (-.03, 0, .98), move=lambda t: (-.085 * t, .02 * t, 0)); onface(W, 4)
s21_pre = s23_pre = s25_pre = s16_pre = s17_pre = s18_pre = s19_pre = s20_pre = pre()
s22_pre = s24_pre = pre(0, 0, 16)
def gate(W, voice=None, sp=.8, stop=1.15, mid=9.):
    W.ground = False; c = next(m for m in W.men if m.k == 'c0')
    for i, m in enumerate(m for m in W.men if m.k != 'c0'): m.act = F_.walker(sp * (.8 + .05 * (i % 4)), 1.06 + .02 * i, 0., t0=-9, t1=stop + .25 + .22 * i, mid=mid)
    return c
def cool(W, k=.5): W.lamps[:] = [(o, l, e * (k if c[0] == 1. and e > 200 else 1.), c) for o, l, e, c in W.lamps]
def s22(W):
    cool(W)
    v = F_.Voice('s22_sardor', "Yolg'izsan, Temur! Qiliching ham singan!"); c = gate(W); F_.speaker(c, v, lambda t: dict(frown=.7, squint=.3)) if 0 else None; w = F_.walker(.95, 1.05, 0., t1=1.05, mid=9.)
    def act(m, t): F, p, h = w(m, t); k = bump(t, 2.25, 3.3, .35); return F, dict(p, wr=p['wr'] + k * A(.34, .10, .36) + .03 * k * A(0, sn1(3 * t), sn1(2.6 * t, 2))), h
    talk(c, v, act); rig_cam(W, (2.6, .25, .56), (9, -.40, 1.42), 34, (8.4, -.4, 1.4), move=lambda t: (0, 0, .012 * sn1(1.9 * t)), shake=.012)
def standing(h, t):
    J = h.R.J; c = h.R.pel; b = np.sin(TAU * .38 * t); pel = np.eye(4); pel[:3, 3] = (.006 * sn1(.7 * t), .012 * sn1(.5 * t, 2), .003 * b); T = pel @ about(c, rot('y', .016 * b) @ rot('z', .03 * sn1(.4 * t, 3))); p1 = lambda n: T[:3, :3] @ J[n] + T[:3, 3]; return h.X0, dict(pel=pel, tor=T, wl=p1('WL') + .010 * A(sn1(t, 1), sn1(t, 2), sn1(t, 3)), wr=p1('WR') + .010 * A(sn1(t, 4), sn1(t, 5), sn1(t, 6)), al=J['AL'], ar=J['AR'], grip=.6), (.03 * sn1(.6 * t, 7), .02 * b, .01 * sn1(.5 * t, 8))
def s23(W):
    h = W.hero; W.ground = False; v = F_.Voice('s23_temur', "Qilich singan bo'lsa ne g'am?"); q = lambda t: 1 - ss((t + .25) / 1.9)
    def rise(h, t):
        F, p, hd = standing(h, t); k = q(t); wob = k * (1 - k) * 4 * .035 * np.sin(11 * t); pel = p['pel'].copy(); pel[:3, 3] += (-.10 * k, .05 * k + wob * .5, -.42 * k); T = pel @ about(h.R.pel, rot('y', .62 * k + .016 * np.sin(TAU * .38 * t)) @ rot('x', wob)); J = h.R.J; p1 = lambda n: T[:3, :3] @ J[n] + T[:3, 3]; u = ss((t - 2.25) / .7); wr = p1('WR') * (1 - k) + A(.42, -.36, .72) * k + u * A(.12, .02, .16); wl = p1('WL') * (1 - k) + (p1('KL') if 0 else A(.30, .26, .74)) * k; return F, dict(p, pel=pel, tor=T, wl=wl, wr=wr, grip=1.), (hd[0], hd[1] - .55 * k, wob)
    h.act = rise; h.gaze = lambda t: (0., .02); h.mood = lambda t: faces.merge(v(t), dict(frown=.75 + .1 * sn1(t), squint=.35, brow=.1)); rig_cam(W, (3.2, .85, .34), (.30, -.02, 1.22), 26, (.5, 0, 1.5), move=lambda t: (-.06 * t, 0, .05 * t), aim=lambda t: (0, 0, -.26 * q(t)), foc=lambda t: (0, 0, -.4 * q(t)), shake=.008); onface(W, None)
def s24(W):
    cool(W)
    h = W.hero; v = F_.Voice('s24_temur', "Uni tutgan qo'l sinmadi."); c = gate(W, stop=2.6, sp=.45, mid=.3 * W.T); h.gaze = lambda t: (-.1, 0.); h.mood = lambda t: faces.merge(v(t), dict(frown=.8, squint=.4))
    def lift(h, t): F, p, hd = standing(h, t); u = ss((t - 1.7) / .9); return F, dict(p, wr=p['wr'] + u * A(.22, .04, .42), grip=1.), (hd[0] - .10, hd[1] + .05 * v(t)['jaw'], hd[2])
    h.act = lift; w = F_.walker(.5, 1.1, 0., t1=2.5, mid=.3 * W.T)
    def act(m, t): F, p, hh = w(m, t); u = ss((t - .30) / .55); return F, dict(p, wr=p['wr'] + u * A(.26, -.05, .55)), hh
    c.act = act; rig_cam(W, (-.20, .78, 1.93), (6, -.75, 1.35), 35, (8.4, -.4, 1.5), move=lambda t: (.05 * t, -.03 * t, 0), shake=.012)
def s25(W):
    W.flash = .25; h = W.hero; W.ground = False; hit = .32
    def lunge(D, pw, adv=0.):
        def f(m, t):
            J = m.R.J; k = ss((t + .22) / (hit + .22)); d = D * (k - 1) + adv * k; bk = .05 * np.exp(-((t - hit - .07) / .07) ** 2); F = m.X0.copy(); F[:3, 3] += F[:3, 0] * (d - bk); z = lambda a, b: ss((t - a) / (b - a)); fl = lambda a, b: np.sin(np.pi * np.clip((t - a) / (b - a), 0, 1)); L = J['AL'] + A(-d - D * (1 - z(-.05, .28)) + adv * z(-.05, .28) + bk, 0, .13 * fl(-.05, .28)); R_ = J['AR'] + A(-d - D * (1 - z(-.3, .02)) + adv * z(-.3, .02) + bk, 0, .13 * fl(-.3, .02)); pel = np.eye(4); pel[2, 3] = -.07 * k; pel[0, 3] = .03 * k; T = pel @ about(m.R.pel, rot('y', .10 + .16 * k) @ rot('z', -.35 + .55 * k)); u = ss((t - .02) / (hit - .02)); a, b, c = pw; w = (1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c; w = w + .012 * np.exp(-max(t - hit, 0) * 7) * (t > hit) * A(np.sin(90 * t), np.sin(77 * t), np.sin(83 * t)); return F, dict(pel=pel, tor=T, wr=w, al=L, ar=R_, grip=1.), (0., -.12, 0.)
        return f
    h.act = lunge(.75, (A(-.05, -.50, 1.35), A(.15, -.45, 1.75), A(.62, -.10, 1.52)), .26); m = W.men[0]; m.act = lunge(.95, (A(-.10, -.50, 1.85), A(.30, -.40, 2.15), A(.60, -.08, 1.62)), .22); h.mood = lambda t: dict(frown=1., jaw=.35, wide=.6, squint=.4); h.gaze = lambda t: (0, 0)
    l = sets.lamp('POINT', (4.72, -.50, 1.70), (0, 0, 0), 60, (1., .62, .30), .05); W.lamps.pop()
    W.steps.append(lambda t: setattr(l.data, 'energy', 260 * np.exp(-(t - hit) / .06) if t >= hit else 0.)); W.spark = dict(t=hit, p=(4.72, -.50, 1.70)); rig_cam(W, (5.0, 5.0, 1.2), (4.6, -1.0, 1.50), 27, (4.8, -.5, 1.4), move=lambda t: (0, -.10 * t, 0), shake=.02)
# ================= VI. YEARS LATER
ST0 = anim.state(0.); BASE = mo.walking(1.16, 1.12)
def kwalk(t, t0=.15, look=0.):
    """the portrait rider on a walking horse"""
    s = anim.state((t * .8) % 6.); w, ph = BASE(t - t0); st = dict(s); [st.__setitem__(k, w[k]) for k in ('body', 'legs', 'neck', 'head', 'ears')]; st['neck'] = w['neck'] - .02; st['neck_yaw'] = .10 + .05 * sn1(.7 * t); st['head_yaw'] = .10 + .06 * sn1(.9 * t, 2); st['head_roll'] = .02 * sn1(t); st['chest_yaw'] = .05 + .03 * np.sin(TAU * ph); st['chest_pitch'] = .015 * np.cos(2 * TAU * ph - .8); st['chest_roll'] = -.022 * np.sin(TAU * ph); st['rhead_yaw'] = .30 + look + .03 * sn1(.6 * t, 3); st['rhead_pitch'] = -.012 * np.cos(2 * TAU * ph - .8); st['gaze'] = (.05, 0.); return mo.solve(st)[1]
def kstand(t, look=0.): s = anim.state(3.4 + 1.0 * np.sin(.0 * t)); q = anim.state((1.2 + .55 * t) % 6.); st = dict(s); [st.__setitem__(k, q[k]) for k in ('neck', 'head', 'neck_yaw', 'head_yaw', 'head_roll', 'ears', 'chest_yaw', 'chest_pitch', 'chest_roll', 'rhead_pitch')]; st['neck'] = st['neck'] + .03 * sn1(1.1 * t); B = s['body'].copy(); B[2, 3] += .004 * np.sin(TAU * .3 * t); B[1, 3] += .006 * sn1(.5 * t); st['body'] = B; st['rhead_yaw'] = .55 + look; st['gaze'] = (.1, 0.); return st
WS = 1.12
def s26_pre(W): pre(0, 0, 9)(W); sets.RAIN[0] = .0; W.kstate = lambda t: kwalk(t, .15, .10); W.kx = lambda t: -4.3 + WS * t
def s26(W): W.king.prm = lambda t: dict(frown=.30, squint=.25, press=.2); rig_cam(W, (11.5, 4.6, .8), (0, 0, 1.45), 70, (0, 0, 2), aim=lambda t: ((-4.3 + WS * t) * .55, 0, 0), foc=lambda t: (-4.3 + WS * t, 0, 0))
def salute(t0): return lambda t: bump(t, t0, t0 + 1.1, .22) * (1 + .06 * np.sin(20 * t))
def s27_pre(W): pre(0, 0, 9)(W); sets.RAIN[0] = .0; W.kstate = kstand; W.kx = lambda t: 0.
def s27(W): W.king.prm = lambda t: dict(frown=.25, squint=.2); k = lambda t: ss(t / W.T * .92 + .04) ; W.salute = lambda t: max(salute(.0)(t), salute(4.15)(t)); rig_cam(W, (5.6, 12.5, 2.2), (-.6, -3.5, 2.55), 38, (0, 0, 2), move=lambda t: A(-.9, .4, 2.4) * k(t), aim=lambda t: A(0, 0, .25) * k(t))
def s28_pre(W):
    pre(0, 0, 9)(W); sets.RAIN[0] = .0; tau = lambda t: min(t, .8) + .9 * (lambda u: u - u * u / 2)(np.clip((t - .8) / .9, 0, 1))      # the horse slows down over its last step
    def st(t):
        a = kwalk(tau(t), .2, .15); b = kstand(t); w = ss((t - 1.15) / .75); o = dict(b)
        for k in b:
            if isinstance(b[k], (float, int, np.floating)) and k in a: o[k] = a[k] * (1 - w) + b[k] * w
        o['ears'] = b['ears']; o['gaze'] = b['gaze']; Ba, Bb = a['body'], b['body']; B = Ba * (1 - w) + Bb * w; u, _, vt = np.linalg.svd(B[:3, :3]); B[:3, :3] = u @ vt; o['body'] = B; L = {}
        for i, k in enumerate(a['legs']):
            f, p, u_ = a['legs'][k]; g, q, v = b['legs'][k]; wi = ss((t - 1.12 - .12 * i) / .45); d = np.linalg.norm((np.asarray(g) - f)[:2]); L[k] = [np.asarray(f) * (1 - wi) + np.asarray(g) * wi + A(0, 0, .5 * min(d, .25) * np.sin(np.pi * wi)), tuple(np.array(p) * (1 - wi) + np.array(q) * wi - .5 * np.sin(np.pi * wi) * min(d * 4, 1)), u_ * (1 - wi) + v * wi]
        o['legs'] = L; return mo.solve(o)[1] if w < 1 else o
    W.kstate = st; W.kx = lambda t: WS * (tau(t) - 1.25)
def s28(W): W.king.prm = lambda t: dict(frown=.3, squint=.25); a = lambda t: .30 * (t / W.T - .5); W.salute = lambda t: 0.; c = A(.2, 0, 0); R0 = A(3.7, 3.6, .34); rig_cam(W, R0 + c, (.2, 0, 1.72), 28, (.2, 0, 2), move=lambda t: rot('z', a(t)) @ R0 - R0, aim=lambda t: (W.kx(t) * .6, 0, 0), foc=lambda t: (W.kx(t), 0, 0))
def s29_pre(W): pre(0, 0, 9)(W); mats.DEEPSKIN[0] = 1; sets.RAIN[0] = .0; W.kstate = lambda t: kstand(t + 2.0, -.03 + .22 * ss((t - .1) / .7) - .17); W.kx = lambda t: 0.
def s29(W): r = W.king.r; q = r.headv[:, 2]; r.hw = r.hw.copy(); r.hw[:, 0] -= .035 * ss((-.128 - q) / .022); v = F_.Voice('s29_temur_qari', "Kuch... adolatdadir."); W.king.prm = lambda t: faces.merge(v(t), dict(frown=.45 - .2 * ss((t - 2.4) / 1), squint=.30 + .06 * sn1(t), press=.3 * ss((t - 2.6) / .5))); rig_cam(W, (1.45, 1.70, 2.33), (.02, 0, 2.385), 88, (.08, .05, 2.4), move=lambda t: A(-.032, -.038, 0) * t); onface(W, 4.5)