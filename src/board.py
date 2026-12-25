"""Storyboard frames of the film "Amir Temur: Chumoli".  python3 board.py <shot,shot..> <w> <spp> <outdir>"""
import sys, os, time, numpy as np, bpy, preview as pv, army, sets, hero, ant, coat, rig, tack
from sets import lamp, COLD, FIRE, A
from rig import ss, rot
from sdf import norm
from mathutils import Matrix, Vector
P = army.place; HX = lambda i: army.hd_()['P'][i][0]
def cam(l, t, lens, f=2.8, roll=0., focus=None, sh=None):
    o = pv.cam(l, t, lens, f); o.data.sensor_width = 36; o.data.dof.aperture_blades = 9; o.data.dof.aperture_ratio = 1.6                # anamorphic oval bokeh
    if focus is not None: o.data.dof.focus_distance = float(np.linalg.norm(np.array(l, float) - np.array(focus, float)))
    if roll: o.rotation_euler = (o.rotation_euler.to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
    return o
def az(l, t): return float(np.arctan2(t[1] - l[1], t[0] - l[0]))
def splash(H, p, n=900, seed=1, v=(-2.4, 0, 2.2)):
    """mud and water thrown up by a hoof"""
    r = np.random.default_rng(seed); t = r.random(n) ** .8 * .34; V = np.array(v) * r.uniform(.2, 1.2, (n, 1)) + r.normal(0, .75, (n, 3)); V[:, 2] = np.abs(V[:, 2]) + .3; q = np.array(p) + V * t[:, None]; q[:, 2] -= 4.9 * t ** 2; q = q[q[:, 2] > p[2] - .02]; g = tack.Geo(); [g.ball(c, .0035 * 6 ** r.random() ** 2.2, 6, (1, 1, r.uniform(1, 2.2))) for c in q]; g.obj('splash', sets.stone_mat('splm', 1.))
def steppe(path=1.2, hills=1., grass=((0, 0), 26, 900), wet=.7, seed=1, nr=60, clear=None, hgt=.42):
    H = sets.land(hills, path, wet); r = np.random.default_rng(seed); sets.field(H, *grass, seed=seed, path=path, clear=clear, hgt=hgt); a = r.uniform(0, 6.28, nr); d = r.uniform(5, 38, nr); S = np.c_[d * np.cos(a), d * np.sin(a)]; S = S[np.abs(S[:, 1] - (path or 0) * np.sin(S[:, 0] * .1)) > 3.2]; S = S if clear is None else S[~clear(S)]; sets.rocks(H, S); return H
def gallop(H, x, y, i, seed, k, path=1.2, **kw): return army.mount(i, P(x, y, float(H(x, y)) - .02, np.arctan(path * .1 * np.cos(x * .1))), seed, k, **kw)
def timur_rides(H, x, y, i=1, yaw=0.): X = P(x, y, float(H(x, y)) - .02, yaw); r = army.HORSES; army.mount(i, X, 5); d = np.load(f'{hero.C}/x_Tride.npz'); army.reins(X @ HX(i), d['J_fl'], d['J_fr']); return hero.add('Tride', X @ HX(i), blade=False)
def chase(H, n, x0, y0, dx=2.4, dy=1.5, seed=0, path=1.2, **kw):
    r = np.random.default_rng(seed)
    for q in range(n): c = q % 4; x = x0 - (q // 4) * dx * 1.5 - r.uniform(0, 1.6) - .5 * abs(c - 1.5); y = y0 + (c - 1.5) * dy + r.uniform(-.35, .35); gallop(H, x, y, int(r.integers(8)), seed * 50 + q, ('r0', 'r4', 'r2', 'r6', 'r1', 'r7', 'r3', 'r5')[(q * 3 + seed) % 8], path, **kw)
def crowd(H, spots, seed=0, kinds=('f0', 'f1', 'f3', 'f4', 'f5', 'f3', 'f0', 'f1'), look=None, **kw):
    r = np.random.default_rng(seed)
    for q, (x, y) in enumerate(spots): ya = (np.arctan2(look[1] - y, look[0] - x) if look is not None else 0) + r.normal(0, .22); army.soldier(kinds[q % len(kinds)], P(x, y, float(H(x, y)), ya), seed * 31 + q, **kw)
S = {}
def shot(f): S[f.__name__] = f; return f
flat = lambda x, y: 0 * np.asarray(x, float)
# ================= I. CHASE
@shot
def s01():
    H = steppe(1.2, 1.15, ((14, 10), 34, 2600), seed=2); l, t = (6, 19, 1.9), (.9, 0, 4.0); sets.night(az(l, t), .020, .10, .25); timur_rides(H, 9.5, 1.0, 5); chase(H, 14, -9, 0., 3.0, 1.6, 1); sets.tree(14.5, 9.5, float(H(14.5, 9.5)), 4, 8.5); sets.bolt((-125, -300, 175), (-100, -300, 20), 3, .24, 120); lamp('SUN', (-3, -8, 6), (0, 0, 0), 1.1, COLD, .03); lamp('AREA', (-50, -80, 60), (4, 0, 2), 60000, (.62, .75, 1), 20); sets.fog((0, -12, 5), (150, 90, 12), .0035); sets.look(.75); cam(l, t, 26, 4, focus=(9.5, 1, 1.5)); return dict(rain=.7)
@shot
def s02():
    H = steppe(0., .6, ((2, 0), 14, 500), wet=1., seed=4, nr=20); l, t = (3.1, 1.75, .24), (0, -.1, .78); sets.night(az(l, t), .02, .06, .5); timur_rides(H, 0, 0, 1); chase(H, 7, -9, -.3, 3, 1.5, 3); [splash(H, (x, y, .02), 700, i) for i, (x, y) in enumerate(((.62, .12), (.35, -.12), (-.5, .1)))]; lamp('SPOT', (-6, -5, 4.0), (0, 0, .5), 2600, COLD, .3, .8); lamp('AREA', (4, 3.5, 1.4), (0, 0, .5), 26, COLD, 1.5); sets.fog((-4, 0, 2.5), (40, 30, 6), .012); sets.look(.7); cam(l, t, 26, 2.8, .07, focus=(.6, .15, .3)); return dict(rain=1.)
@shot
def s03():
    H = steppe(0., .8, ((0, -4), 24, 1200), seed=5); l, t = (1.35, 6.2, 1.75), (.36, 0, 1.98); sets.night(az(l, t), .02, .07, .15); timur_rides(H, 0, 0, 3); chase(H, 10, -14, -7, 3, 2.0, 5); lamp('SPOT', (-5, -6, 5), (0, 0, 1.7), 2600, COLD, .3, .7); lamp('AREA', (5, 3.6, 2.6), (.3, 0, 1.9), 240, (.62, .76, 1), 1.6); lamp('AREA', (-5, 2.2, 1.6), (0, 0, 1.8), 120, FIRE, .8); sets.fog((0, -6, 3), (60, 40, 7), .008); sets.look(.75); cam(l, t, 68, 2.2, focus=(.4, .2, 2.0)); return dict(rain=.9)
@shot
def s04():
    H = steppe(0., .8, ((-6, 0), 26, 1500), seed=6, wet=1.); l, t = (20, 1.0, 1.05), (0, -.2, 1.55); sets.night(az(l, t), .015, .035, .0); chase(H, 18, 2.2, 0, 2.0, 1.75, 7, wind=.9); [splash(H, (x, y, .02), 260, i) for i, (x, y) in enumerate(((2.2, -2.2), (1.6, -.8), (1.7, .9), (1.4, 2.6)))]; lamp('SPOT', (-22, -6, 11), (0, 0, 1.6), 17000, COLD, .5, .8); lamp('AREA', (11, 5, 3.2), (1, 0, 1.6), 900, FIRE, 1.6); sets.fog((-8, 0, 4), (60, 34, 9), .009); sets.look(.55); cam(l, t, 105, 2.8, focus=(2.2, 0, 1.8)); return dict(rain=.9, embers=50)
@shot
def s05():
    H = steppe(0., .8, ((-4, 0), 18, 700), seed=7); l, t = (3.6, 1.75, 1.98), (.22, -.02, 2.22); sets.night(az(l, t), .014, .03); gallop(H, 0, 0, 2, 1204, 'r0', 0, face_open=False); chase(H, 11, -3.2, .2, 2.2, 1.7, 9); lamp('SPOT', (-6, -3, 5), (0, 0, 2), 2200, COLD, .3, .7); lamp('AREA', (3.0, -2.2, 2.6), (.2, 0, 2.2), 14, FIRE, .5); sets.fog((-6, 0, 3), (40, 30, 7), .012); sets.look(.7); cam(l, t, 78, 1.8, focus=(.45, .0, 2.25)); return dict(rain=.8, embers=60)
@shot
def s06():
    H = steppe(1.6, .5, ((0, 0), 26, 2300), seed=8, wet=1., nr=70); l, t = (3.5, 9.5, 21), (1.2, -.2, 0); sets.night(-1.5, .022, .05); timur_rides(H, 10.2, 1.25, 4); chase(H, 20, 1.5, .5, 2.6, 1.55, 10, 1.6); lamp('SUN', (-3, -5, 6), (0, 0, 0), 5.0, COLD, .05); sets.look(1.0); cam(l, t, 30, 8); return dict(rain=.5)
@shot
def s07():
    H = steppe(.5, 1.0, ((8, 0), 30, 2200), seed=9, path=.5) if 0 else steppe(.5, 1.0, ((8, 0), 30, 2200), seed=9); l, t = (-7.4, 1.5, 2.7), (6, .1, 2.15); sets.night(az(l, t), .02, .085, .0); timur_rides(H, 0, 0, 2); o = sets.ruin(c=(48, 3), yaw=np.pi / 2 - .1); o.location.z = float(H(48., 3.)) - .2; sets.bolt((190, 86, 130), (180, 74, 12), 8, .17, 120); lamp('AREA', (90, 14, 40), (30, 0, 3), 45000, (.62, .76, 1), 14); lamp('SPOT', (9, -5, 6), (0, 0, 1.8), 2400, COLD, .4, .8); lamp('AREA', (-6, -3, 2.2), (0, 0, 1.6), 60, FIRE, 1.); sets.fog((30, 0, 6), (110, 80, 14), .0045); sets.look(.75); cam(l, t, 32, 2.8, focus=(0, 0, 2)); return dict(rain=.8)
# ================= II. RUIN, OUTSIDE
def yard(seed=11, n=1100): H = sets.land(1., None, .9, 15); r = np.random.default_rng(seed); cl = lambda p: ((np.abs(p[:, 0]) < 3) & (np.abs(p[:, 1]) < 14)) | ((np.abs(p[:, 0]) < 12) & (p[:, 1] < .8) & (p[:, 1] > -9)); sets.field(H, (0, 3), 28, n, seed=seed, clear=cl); a = r.uniform(0, 6.28, 46); d = r.uniform(6, 26, 46); Q = np.c_[d * np.cos(a), d * np.sin(a)]; sets.rocks(H, Q[~cl(Q)], .15, .9, seed); sets.ruin(); return H
@shot
def s08():
    H = yard(11, 1500); l, t = (6.4, 15.5, .62), (-.6, 0, 4.7); sets.night(az(l, t), .018, .10, .0); army.mount(9, P(2.9, 6.0, float(H(2.9, 6.0)), 2.5), 5); sets.tree(-12.5, 7.5, 0, 9, 9.5); sets.bolt((34, -210, 150), (20, -210, 18), 12, .20, 120); lamp('AREA', (10, -40, 34), (0, 0, 4), 30000, (.60, .74, 1), 10); lamp('SPOT', (-12, 14, 10), (0, 0, 4), 800, COLD, 1., 1.0); lamp('AREA', (0, -4.0, 5.5), (0, 3, 0), 420, COLD, 1.6); sets.fog((0, -3, 6), (70, 50, 13), .007); sets.look(.8); cam(l, t, 21, 4, focus=(2, 5, 1.5)); return dict(rain=.8)
@shot
def s09():
    H = yard(12, 900); l, t = (.7, 16.0, 2.7), (0, 0, 2.55); sets.night(az(l, t), .014, .06); r = np.random.default_rng(3); sp = [(x + r.uniform(-.4, .4), y + r.uniform(-.4, .4)) for y, xs in ((10.2, (-3.4, -1.5, 1.7, 3.6)), (7.8, (-4.6, -2.5, -.5, 1.2, 3.0, 5.0)), (5.2, (-3.4, -1.4, .9, 2.8))) for x in xs]; crowd(H, sp, 4, ('f0', 'f3', 'f1', 'f0', 'f3', 'f5', 'f0', 'f1'), (0, 0)); army.mount(8, P(-7.6, 8.6, float(H(-7.6, 8.6)), -1.2), 71, 'u1'); army.mount(10, P(7.4, 8.0, float(H(7.4, 8.0)), -1.9), 72, 'u3'); army.mount(11, P(9.6, 9.6, float(H(9.6, 9.6)), -2.2), 73, 'u1'); lamp('AREA', (4, -30, 26), (0, 0, 4), 9000, COLD, 8); lamp('AREA', (0, -3.5, 4.0), (0, 3, 1), 90, COLD, 1.6); lamp('AREA', (-7, 14, 5), (0, 7, 1), 420, COLD, 3); sets.fog((0, 0, 5), (60, 44, 11), .010); sets.look(.7); cam(l, t, 28, 2.8, focus=(0, 7, 1.5)); return dict(rain=.8, embers=40)
@shot
def s10():
    H = yard(13, 700); l, t = (3.7, 10.3, 1.25), (.25, 6.2, .80); sets.night(az(l, t), .012, .05); army.soldier('f2', P(.35, 6.1, float(H(.35, 6.1)), .85), 44, face_open=False); crowd(H, [(-3.6, 3.0), (-3.0, 5.6), (-1.9, 1.6), (-4.9, 3.6), (-2.6, 2.0), (1.6, 3.2), (-6.2, 5.2)], 6, ('f3', 'f0', 'f1', 'f0', 'f3', 'f4', 'f0'), (1.4, 7)); r = np.random.default_rng(1); g = tack.Geo(); [g.ball((1.0 + .45 * k + r.normal(0, .16), 6.95 + .55 * k + r.normal(0, .16), float(H(1.0 + .45 * k, 6.95 + .55 * k)) + .012), .016 * 4 ** r.random(), 14, (1, r.uniform(.7, 1.2), .10)) for k in r.uniform(-.6, 2.6, 150)]; m = sets.G('blood'); m.bsdf(Base_Color=(.16, .002, .002), Roughness=.06, Coat_Weight=1.); g.obj('blood', m.m); lamp('SPOT', (-6, -1, 8), (0, 5, 1), 4500, COLD, .4, .9); lamp('AREA', (3.6, 6.4, 1.6), (.4, 6.2, .7), 110, FIRE, .6); lamp('AREA', (1.2, 9.6, 2.6), (1.4, 7.4, 0), 55, FIRE, .5); sets.fog((0, 3, 3.5), (40, 30, 8), .012); sets.look(.75); cam(l, t, 36, 2.8, focus=(.8, 6.8, .7)); return dict(rain=.7, embers=40)
@shot
def s11():
    H = yard(14, 700); l, t = (1.9, 11.6, 1.05), (-.05, 6.0, 1.52); sets.night(az(l, t), .012, .05, .3); army.soldier('c0', P(0, 6.6, float(H(0, 6.6)), 1.35), 60, face_open=True); crowd(H, [(-1.5, 5.3), (1.35, 4.9), (-2.9, 4.4), (.2, 3.7), (2.9, 4.1), (-4.6, 5.0), (-1.2, 2.8)], 8, ('f0', 'f0', 'f3', 'f3', 'f1', 'f0', 'f0'), (.4, 10)); army.mount(8, P(-4.6, 3.0, float(H(-4.6, 3.0)), 1.0), 75, 'u1'); lamp('SPOT', (5, 0, 7), (0, 6.5, 1.6), 2600, COLD, .4, .8); lamp('AREA', (-2.6, 9.0, 1.5), (0, 6.6, 1.7), 34, FIRE, .5); lamp('AREA', (1.25, 8.9, 1.42), (0, 6.75, 1.78), 26, FIRE, .3); sets.fog((0, 3, 3.5), (40, 30, 8), .012); sets.look(.75); cam(l, t, 50, 2., focus=(0, 6.8, 1.8)); return dict(rain=.7, embers=60)
# ================= III. RUIN, INSIDE
def room(moon=1., fire=1., shadows=True, dens=.022):
    sets.interior(); lamp('SPOT', (-5.5, 8.9, 8.6), (.55, .15, .6), 26000 * moon, COLD, .10, .34); lamp('AREA', (3.5, 3.5, 6), (1, 0, 0), 130 * moon, COLD, 3.); sets.fog((3.8, -.2, 2.6), (10.5, 11, 6), dens, .5)
    if fire: lamp('SPOT', (5.9, -9.2, 1.9), (3.6, 1, 1.5), 7000 * fire, FIRE, .05, 1.0)
    if shadows:
        for i, (x, y, k) in enumerate(((5.1, -6.7, 'f1'), (5.9, -7.1, 'f3'))): army.soldier(k, P(x, y, 0, .2), 90 + i, light=False)
def seat(k='Tsit', gaze=(0, 0), blink=0.): return hero.add(k, P(0, 0, 0.0, 0), gaze, blink)
@shot
def s12(): l, t = (4.3, 2.2, .85), (.45, -.45, .98); sets.night(az(l, t), .014, .05); room(1.5, 1.6, dens=.026); seat(gaze=(0, -.1)); lamp('AREA', (1.6, 2.6, 2.6), (0, 0, .6), 110, COLD, .7); sets.look(.95); cam(l, t, 24, 2.8, focus=(.3, 0, .8)); return dict()
@shot
def s13(): l, t = (2.9, 1.75, .74), (.05, -.02, .66); sets.night(az(l, t), .014, .05); room(.9, .9); seat(gaze=(-.25, -.05)); lamp('AREA', (2.0, -2.4, 1.2), (0, 0, .8), 42, FIRE, .5); sets.look(.9); cam(l, t, 46, 2., focus=(.05, .1, .85)); return dict(embers=14)
@shot
def s14(): l, t = (1.12, -1.22, .36), (.44, -.34, .27); sets.night(az(l, t), .014, .05); room(.3, .7); seat(); lamp('AREA', (1.3, -2.2, .9), (.4, -.4, .1), 22, FIRE, .4); lamp('AREA', (-.2, .8, 1.6), (.5, -.4, .1), 18, COLD, .5); sets.look(.9); cam(l, t, 44, 2.8, focus=(.42, -.38, .16)); return dict()
@shot
def s15(): l, t = (1.36, .66, .93), (-.10, .05, .875); sets.night(az(l, t), .014, .05); room(.8, .6); seat(gaze=(-.12, -.28)); lamp('AREA', (1.5, -1.5, 1.2), (-.1, 0, .95), 24, FIRE, .35); lamp('AREA', (-.2, 1.5, 1.7), (-.1, 0, 1), 20, COLD, .4); sets.look(.9); cam(l, t, 85, 2., focus=(-.02, .05, .90)); return dict(embers=10)
# ================= IV. THE ANT
def wall_ant(z=0., y=0., roll=0., x=None, tilt=0., ph=.8, fall=False):
    h = sets.macro(); B = np.eye(4); B[:3, 0] = (0, np.sin(roll), np.cos(roll)); B[:3, 2] = (1, 0, 0); B[:3, 1] = np.cross(B[:3, 2], B[:3, 0]); q = np.array([[y + a, z + b] for a in (-.7, 0, .7) for b in (-.7, 0, .7)]); X0 = float(np.percentile(h(q), 70)) if x is None else x; T = np.eye(4); T[:3, :3] = B[:3, :3] @ rot('y', -tilt); T[:3, 3] = (X0, y, z); ant.build(T, ph); return X0
@shot
def s16(): x = wall_ant(.2, .3, .10); l, t = (x + 3.2, 7.4, -1.2), (x + .45, .25, .62); sets.night(az(l, t), .02, .0, back=False); lamp('AREA', (x + 1.5, -7, 4), (x, 0, 0), 1300, COLD, 2.); lamp('AREA', (x + 5.5, 4.5, -5), (x, 0, 0), 380, FIRE, 1.4); lamp('AREA', (x + 7, 1, 6), (x, 0, 0), 110, COLD, 4); sets.look(.4); cam(l, t, 56, .5, focus=(x + .45, .4, .6)); return dict()
@shot
def s17(): x = wall_ant(1.7, -.2, -.05, ph=2.2); l, t = (x + 2.3, .9, -4.2), (x + .1, -.2, 2.6); sets.night(0, .02, .0, back=False); lamp('AREA', (x + 3, -5, 11), (x, 0, 2), 2600, COLD, 2.); lamp('AREA', (x + 5, 5, -4), (x, 0, 1), 250, FIRE, 1.2); sets.look(.45); cam(l, t, 40, .55, focus=(x + .4, -.2, 1.8)); return dict()
@shot
def s18():
    h = sets.macro(); T = np.eye(4); T[:3, :3] = rot('x', 2.35) @ rot('y', .75) @ rot('z', .4); T[:3, 3] = (2.3, .2, -.7); ant.build(T, 1.6); l, t = (7.4, 5.8, 1.9), (2.1, .55, -.55); sets.night(0, .02, 0, back=False); lamp('AREA', (2.5, -7, 5), (1.5, 0, 0), 1700, COLD, 2.); lamp('AREA', (7, 4, -5), (1.5, 0, 0), 380, FIRE, 1.4); sets.look(.45); cam(l, t, 62, .6, .12, focus=(2.4, .4, -.6)); return dict(streak=1)
@shot
def s19():
    l, t = (.82, .30, 1.075), (-.10, .085, 1.055); sets.night(az(l, t), .014, .05); room(.5, .4, False); hd = seat('Tup', gaze=(.0, .08)); import face; e = (hd @ np.r_[face.EYE, 1])[:3]; f = hd[:3, 0] / np.linalg.norm(hd[:3, 0]); u = hd[:3, 2] / np.linalg.norm(hd[:3, 2]); s = norm(np.cross(u, f)); l = e + f * .34 + s * .085 + u * .005; T = np.eye(4); q = e + f * .15 + s * .02 + u * .004; T[:3, :3] = np.stack([u, -s, -f], 1) * .075; T[:3, 3] = q; ant.build(T, .8, detail=.4)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in ('ant', 'grain', 'setae'): o.visible_camera = False; o.visible_shadow = False
    lamp('AREA', e + f * .9 - s * .9 + u * .25, e, 3.4, FIRE, .16); lamp('AREA', e + f * .34 + s * .01 + u * .02, e, .55, (.70, .84, 1), .30); lamp('AREA', e + s * 1. + f * .1 + u * .3, e, 2.6, COLD, .3); sets.look(.8); cam(l, e + s * .002, 125, 5.6, focus=e + f * .012); return dict()
@shot
def s20():
    x = wall_ant(9.55, .1, .05, x=None, tilt=-.80, ph=.4); l, t = (x + 1.5, 8.0, 8.8), (x - .5, -.1, 10.1); sets.night(az(l, t), .03, .06, .0); g = sets.G('moon'); g.surf(g.n('Emission', 0, None, Color=g.mix(g.ramp(g.noise(g.n('TexCoord', 3), .28, 6, .6), .38, .62), (.38, .46, .60), (.80, .88, 1.)), Strength=.75)); d = norm(np.array(t) - np.array(l)); bpy.ops.mesh.primitive_uv_sphere_add(radius=11.0, location=tuple(np.array(l) + d * 80 + np.array([2.0, 0, 3.5])), segments=48, ring_count=24); bpy.context.object.data.materials.append(g.m); lamp('AREA', (x - 6, -7, 13), (x, 0, 8.5), 3800, COLD, 2.5); lamp('AREA', (x + 6, 4, 4), (x, 0, 9.5), 420, FIRE, 1.4); sets.look(.5); cam(l, t, 58, .5, focus=(x + .3, .1, 9.8)); return dict()
# ================= V. RISING
@shot
def s21(): l, t = (1.75, -.50, .72), (-.10, .0, .90); sets.night(az(l, t), .014, .05); room(1., .5); seat('Tup', gaze=(.05, .18)); lamp('AREA', (1.4, 1.9, 1.7), (0, 0, .95), 42, COLD, .45); lamp('AREA', (1.3, -1.9, .8), (0, 0, .9), 24, FIRE, .4); sets.look(.9); cam(l, t, 52, 2., focus=(-.03, 0, .98)); return dict(embers=8)
def door_men():
    army.soldier('c0', P(8.55, -.42, 0, np.pi), 60, face_open=False); [army.soldier(k, P(x, y, 0, np.pi + q), 200 + i, light=i in (0, 3)) for i, (k, x, y, q) in enumerate((('f0', 10.4, -1.5, .1), ('f3', 10.2, .65, -.1), ('f1', 11.6, -.5, 0), ('f0', 12.0, .8, 0), ('f3', 12.4, -1.7, 0), ('f0', 13.4, -.2, 0)))]; lamp('AREA', (11.5, -.4, 2.0), (7, -.4, 1.2), 260, FIRE, 1.2)
@shot
def s22(): l, t = (2.6, .25, .52), (9, -.40, 1.42); sets.night(0., .014, .10, .8); sets.land(.6, None, .8, 16); room(.6, 0, False, .030); door_men(); sets.look(.8); cam(l, t, 34, 2.8, focus=(8.4, -.4, 1.4)); return dict(embers=30)
@shot
def s23(): l, t = (3.2, .85, .30), (.30, -.02, 1.22); sets.night(az(l, t), .014, .05); room(1.7, .5, False, .028); hero.add('Tstand', P(.45, 0, 0, 0), (0, 0)); lamp('SPOT', (-.1, 3.2, 4.6), (.45, 0, 1.4), 700, COLD, .15, .6); lamp('AREA', (5.5, -1.6, 1.2), (.4, 0, 1.4), 120, FIRE, .7); sets.look(.8); cam(l, t, 26, 2.8, focus=(.5, 0, 1.5)); return dict(embers=20)
@shot
def s24(): l, t = (-.95 + .75, .78, 1.93), (6, -.75, 1.35); sets.night(0., .014, .10, .8); sets.land(.6, None, .8, 16); room(.7, 0, False, .028); hero.add('Tstand', P(1.3, .12, 0, 0), (0, 0)); door_men(); lamp('AREA', (2.1, 1.7, 2.4), (1.3, .1, 1.7), 45, FIRE, .4); lamp('AREA', (.6, -2.0, 2.8), (1.3, .1, 1.7), 50, COLD, .5); sets.look(.8); cam(l, t, 35, 2., focus=(8.4, -.4, 1.5)); return dict(embers=30)
@shot
def s25(): l, t = (5.0, 5.0, 1.2), (4.6, -1.0, 1.55); sets.night(az(l, t), .02, .3, .0); room(0, 0, False, .028); army.soldier('f5', P(6.1, -.55, 0, np.pi), 61, face_open=False); hero.add('Tstand', P(3.6, -.5, 0, .05), (0, 0)); lamp('AREA', (5.4, -8.8, 3.4), (5.0, 0, 1.4), 1500, (.70, .82, 1), 1.6); lamp('AREA', (4.7, -4.5, 5.6), (4.8, 1, 1), 160, (.70, .82, 1), 1.8); sets.look(.7); cam(l, t, 27, 4, focus=(4.8, -.5, 1.4)); return dict()
# ================= VI. YEARS LATER
def king(x=0., y=0., z=0., t=2.6):
    from coat import Horse; from dress import Rider; import anim, sky
    h = Horse('lo', 260000); st = anim.state(t); h.update(st, t); R_ = Rider(h); L = np.load(f'{sky.C}/cloak_loop.npy', mmap_mode='r'); R_.update(st, t, L[int(t * 24)]); return h, R_
def fires(H, spots, seed=1, s=1.):
    r = np.random.default_rng(seed)
    for i, (x, y) in enumerate(spots):
        z = float(H(x, y)); g = tack.Geo()
        for q in range(9): a = r.uniform(0, 6.28); g.tube([(x + .5 * np.cos(a), y + .5 * np.sin(a), z), (x - .1 * np.cos(a), y - .1 * np.sin(a), z + .55)], .045, 8)
        g.obj('log', army.M('wood'))
        for q in range(13): h = s * r.uniform(1.5, 3.4); X = np.diag([s * 2.0, s * 2.0, h, 1.]) @ np.pad(rot('z', r.uniform(-.6, .6)), (0, 1)); X[3, 3] = 1; X[:3, 3] = (x + r.normal(0, .20), y + r.normal(0, .20), z + .05 - .27 * h); army.put(('fl', q % 5, .5), army.flame(q % 5, .5), army.M('blaze'), X).visible_shadow = False
        lamp('POINT', (x, y, z + .9), (0, 0, 0), 420 * s, FIRE, .3)
def host(H, rows, x0, y0, dx, dy, yaw, seed=0, ban=.45):
    r = np.random.default_rng(seed)
    for i in range(rows[0]):
        for j in range(rows[1]):
            x = x0 + j * dx + r.uniform(-.3, .3) + (i % 2) * dx / 2; y = y0 - i * dy + r.uniform(-.4, .4); X = P(x, y, float(H(x, y)), yaw + r.normal(0, .06)); k = ('u1', 'u0', 'u3', 'u2')[r.integers(4)]; army.mount(8 + int(r.integers(4)), X, seed * 99 + i * 20 + j, k)
            if r.random() < ban: q = X @ HX(8); Q = np.eye(4); Q[:3, 3] = q[:3, :3] @ A(.0, -.40, 1.2) + q[:3, 3]; b = int(r.integers(4)); ci = int(r.integers(3)); g = np.eye(4); g[:3, 3] = Q[:3, 3] + [0, 0, 1.4]; g[:3, :3] = rot('z', r.normal(0, .15) + 0.) * 1.25; army.put(('ban', b), army.banner(b), army.M('banner', ci), g); army.put('pole', army.geo(lambda G_: (G_.tube([(0, 0, -1.6), (0, 0, 1.75)], .018, 8), G_.ball((0, 0, 1.78), .035, 10))), army.M('wood'), g)
@shot
def s26(): H = sets.land(.8, None, .8, 7); l, t = (11.5, 4.6, .8), (0, 0, 1.45); sets.night(az(l, t), .012, .05, 1.0); king(); fires(H, [(3.4, 3.6), (1.5, -2.4), (-3.5, 3.4), (-5, -3)]); lamp('SPOT', (-9, -4.5, 6), (0, 0, 1.6), 5200, (1, .62, .33), .5, .8); sets.fog((-1, 0, 3.4), (34, 26, 8), .009, .55); sets.look(-.35); cam(l, t, 70, 2.8, focus=(0, 0, 2)); return dict(embers=170)
@shot
def s27(): H = sets.land(.8, None, .8, 9); l, t = (5.6, 12.5, 2.5), (-.6, -3.5, 2.75); sets.night(az(l, t), .020, .07, 1.0); king(); host(H, (4, 11), -13.5, -7.0, 2.5, 3.4, 1.1, 2, .40); fires(H, [(-6.5, -2.2), (6.8, -3.4), (-1.5, -5.2), (11, -5)], 1); lamp('SPOT', (-5, -9, 10), (0, 0, 1.6), 5200, COLD, .5, .9); lamp('AREA', (0, -34, 15), (0, -9, 1), 3800, (1, .55, .28), 10); lamp('AREA', (6, 6, 2.5), (0, 0, 1.7), 170, FIRE, 1.); sets.fog((0, -10, 4.5), (70, 48, 11), .006); sets.look(.65); cam(l, t, 40, 4, focus=(0, 0, 2)); return dict(embers=120)
@shot
def s28(): H = sets.land(.8, None, .8, 7); l, t = (3.9, 3.6, .34), (.2, 0, 1.72); sets.night(az(l, t), .016, .07, .9); king(); host(H, (2, 6), -9, -7, 2.5, 3.2, 1.0, 5, .6); fires(H, [(-5, -3.4), (3.8, -4.2)], 2); lamp('SPOT', (-5, -6, 6), (0, 0, 1.9), 3600, COLD, .3, .7); lamp('AREA', (5.4, .8, 1.3), (.2, 0, 2.0), 250, (1, .56, .27), .7); sets.fog((0, -6, 4), (40, 34, 9), .009); sets.look(.7); cam(l, t, 29, 2.8, focus=(.2, 0, 2)); return dict(embers=120)
@shot
def s29(): H = sets.land(.8, None, .8, 7); l, t = (1.45, 1.70, 2.33), (.02, .0, 2.385); sets.night(az(l, t), .016, .05, .9); king(t=2.9); fires(H, [(-3.6, -4.2), (-6, -1.5)], 3); lamp('SPOT', (-4, -4, 5), (0, 0, 2.3), 1500, COLD, .25, .6); lamp('AREA', (3.3, .35, 2.2), (.05, 0, 2.38), 62, (1, .57, .28), .35); sets.fog((-4, -4, 3), (20, 20, 8), .010); sets.look(.7); cam(l, t, 92, 2.4, focus=(.08, .05, 2.4)); return dict(embers=70)
def finish(I, f=0, rain=0., embers=0, streak=0):
    """print: crushed blacks, halation, rain in three depths, sparks, vignette, grain"""
    import cv2; x = I.astype(np.float32) / 255; h, w = x.shape[:2]; L = np.array([.114, .587, .299], np.float32); rng = np.random.default_rng(f + 7); y = (x @ L)[..., None]; loc = cv2.GaussianBlur(y, (0, 0), w * .03).reshape(h, w, 1)
    if rain:
        for n, ln, th, k, bl in ((900, .035, 1, .16, .4), (260, .075, 1, .22, .7), (46, .17, 2, .11, 2.6)):
            E = np.zeros((h, w), np.float32); X = rng.random((int(n * rain), 3))
            for a, b, c in X: p = (a * w * 1.1, b * h * 1.3 - .15 * h); q = ln * h * (1 + c) * 1.6; cv2.line(E, (int(p[0] * 16), int(p[1] * 16)), (int((p[0] - q * .20) * 16), int((p[1] + q) * 16)), .5 + .5 * c, th, cv2.LINE_AA, 4)
            x = x + cv2.GaussianBlur(E, (0, 0), bl * w / 1200)[..., None] * k * (.10 + 1.5 * loc) * np.array([1.1, 1., .88], np.float32)
    if embers:
        E = np.zeros_like(x)
        for a, b, c, d in rng.random((embers, 4)): X, Y = a * w, h * (1 - b ** 1.4); r = (.35 + 1.7 * c ** 4) * w / 1200; q = r * (2 + 7 * d); cv2.line(E, (int(X * 16), int(Y * 16)), (int((X + q) * 16), int((Y + q * (.9 - 1.5 * d)) * 16)), tuple(float(v) * (.35 + .65 * d) for v in (.10, .42, 1.)), max(1, int(round(r))), cv2.LINE_AA, 4)
        E = E + 1.8 * cv2.GaussianBlur(E, (0, 0), w * .004); x = 1 - (1 - np.clip(x, 0, 1)) * (1 - np.clip(E, 0, 1))
    x = np.clip((x - .022) / .95, 0, 1); c = x * x * (3 - 2 * x); x = .55 * x + .45 * c; y = (x @ L)[..., None]; x = y + (x - y) * 1.04; x += (1 - np.clip(y * 3, 0, 1)) * y * np.array([.22, .05, -.10], np.float32); b = cv2.GaussianBlur(x * np.clip((y - .5) / .4, 0, 1), (0, 0), w * .018); x = 1 - (1 - np.clip(x, 0, 1)) * (1 - b * np.array([.25, .32, .55], np.float32)); yy, xx = np.mgrid[0:h, 0:w]; x *= (1 - .7 * np.clip(np.hypot(xx / w - .5, (yy / h - .5) * .7) - .28, 0, 1) ** 1.3 * 1.6)[..., None]; x += rng.normal(0, .008, (h, w, 1)); return (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    import cv2, json; w, spp, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(out, exist_ok=True)
    for k in sys.argv[1].split(','):
        t0 = time.time(); pv.reset(); army.ME.clear(); army.MT.clear(); [c.clear() for c in (army.TK,)]; o = S[k]() or {}; t1 = time.time(); pv.render(f'{out}/{k}.png', w, int(w / 2.39 / 2) * 2, spp, 6); json.dump(o, open(f'{out}/{k}.json', 'w')); cv2.imwrite(f'{out}/{k}.jpg', finish(cv2.imread(f'{out}/{k}.png'), int(k[1:]), **o), [1, 95]); print('T', k, round(t1 - t0, 1), round(time.time() - t1, 1), flush=True)
