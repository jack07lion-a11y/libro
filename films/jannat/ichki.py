"""Qasr ichi: ulkan gumbazli zal, ustunlar, suv arig'i, bog'ga ochiq ravoqlar."""
import numpy as np, sys, time
from lib import *; import jmats, palace as pa, garden as ga, scene as s1, scene2 as s2
from jmats import I, ORDER
SH = dict(zal=((-6, -44, 4.2), (1, 20, 21), 19.), zalgumbaz=((7, -9, 3.), (-1, 4, 60), 17.), zalustun=((-31, -21, 5.5), (14, 21, 15), 27.))
def build():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; R = jmats.all(); mats = [R[k] for k in ORDER]; r = ga.rng(3); s1.world('sky2'); A = lambda me, t: put(me, t)
    n = 16; RR = 46.; w = 2 * RR * np.tan(np.pi / n); lo = [pa.bay(w, 27, w * .33, 12.5, 21.5, dep=2.4, back=None, foil=f, corb=9, det=44, wall=u, sc=4., pt=3.).data(f'z{i}', mats) for i, (f, u) in enumerate(((9, 'pearlvine'), (0, 'pearlstar')))]; up = pa.bay(w / 2, 13, w * .165, 5.6, 9.6, dep=1.2, corb=5, det=24, wall='enamel', sc=3., pt=2.).data('zu', mats)
    inn = lambda t: t @ T(0, 0, 0, np.pi)
    for i, t in enumerate(pa.ringT(n, RR, 0, .5)):
        A(lo[i % 2], inn(t)); [A(up, inn(t) @ T(q * w / 4, 0, 27)) for q in (-1, 1)]
    # ustunlar halqasi va ichki ravoqlar
    r2 = 31.; w2 = 2 * r2 * np.tan(np.pi / n); m = pa.bay(w2, 23, w2 * .36, 11.5, 18.5, dep=1.1, back=None, foil=7, corb=7, det=36, wall='pearlvine', sc=3., pt=2.)
    pa.column(m, w2 / 2, -.4, 0, 14., .85, n=20); me = m.data('ich', mats); [A(me, inn(t)) for i, t in enumerate(pa.ringT(n, r2, 0, .5)) if i not in (11, 12) ]
    m = M(); th = np.linspace(0, TAU, 129); m.lathe([(r2 + .6, 23), (RR + 1, 23.2)], 96, I['pearlstar'], ur=26, vr=2)
    # muqarnasli gumbaz: 9 qator katakcha, keyin yulduzli qubba
    for k in range(9):
        q0, q1 = k / 9, (k + 1) / 9; r0, r1 = r2 + .6 - 9.5 * q0 ** 1.3, r2 + .6 - 9.5 * q1 ** 1.3; nn = 64 - 4 * (k // 3) * 4; h0, h1 = 23 + 15 * q0, 23 + 15 * q1
        for i in range(nn):
            a0 = TAU * (i + .5 * (k % 2)) / nn; U, V = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 9)); an = a0 + TAU / nn * U; arch = np.clip(1 - np.abs(2 * U - 1) ** 1.7 - V * .8, 0, 1) ** .5; q = r0 + (r1 - r0) * V ** 2 + arch * 1.1; m.grid(np.stack([q * np.cos(an), q * np.sin(an), h0 + (h1 - h0) * V], -1), np.stack([U, V], -1), I[('pearl', 'gold', 'enamel', 'pearl')[(k * 3 + i * (k % 3 == 1)) % 4]], True, True)
    t = np.linspace(0, 1, 40); rd = r2 - 8.9; m.lathe(np.stack([rd * np.cos(t * np.pi / 2 * .93), 38 + 25 * np.sin(t * np.pi / 2 * .93)], -1), 160, I['pearlstar'], ur=20, vr=5, lobes=40, amp=.03); m.lathe([(rd * .13, 62.6), (rd * .10, 63.2), (0, 63.4)], 32, I['light'])
    # pol va ariq
    P, Q = np.meshgrid(np.linspace(-62, 62, 3), np.linspace(-62, 62, 3)); 
    for x0, x1 in ((-70, -2.6), (2.6, 70)): X, Y = np.meshgrid([x0, x1], [-70, 70]); m.grid(np.stack([X, Y, 0. * X], -1), np.stack([X, Y], -1) / 5.5, I['pearlstar'], False)
    for sg in (-1, 1): m.box(sg * 2.6 - .28, sg * 2.6 + .28, -70, 70, -.8, .16, I['gold'], 2.)
    X, Y = np.meshgrid([-2.6, 2.6], [-70, 70]); m.grid(np.stack([X, Y, 0 * X - .75], -1), np.stack([X, Y], -1) / 2.6, I['enamel'], False)
    # favvora
    m.lathe([(0, .1), (5.6, .1), (6.0, .5), (6.1, 1.15), (5.7, 1.2), (5.5, .6), (.7, .5), (.55, 1.9), (.9, 2.3), (2.9, 2.9), (3.0, 3.1), (.5, 2.7), (.35, 4.0), (1.5, 4.5), (1.55, 4.65), (0, 4.4)], 64, I['pearlvine'], ur=8, vr=6, lobes=16, amp=.05); m.lathe([(0, .98), (5.7, .98)], 48, I['saph'])
    put(m.data('zal', mats)); X, Y = np.meshgrid(np.linspace(-2.6, 2.6, 8), np.linspace(-70, 70, 200)); m = M(); m.grid(np.stack([X, Y, 0 * X - .16], -1), np.stack([X, Y], -1), 0, True); put(m.data('suv', [ga.m_water((.45, .88, .88), .05)]), name='suv')
    f = M(); [f.lathe([(.1 + b * a ** .8, h0 + (h1 - h0) * a - 2.2 * a * (a - 1) * -1.4) for a in np.linspace(0, 1, 14)], 40, 0, ur=TAU * b, vr=3) for b, h0, h1 in ((1.5, 5.4, 4.6), (2.9, 4.6, 3.1), (5.0, 3.1, 1.1))]; put(f.data('sharshara', [ga.m_falls()]), name='sharshara')
    # qandil
    m = M()
    for k, (q, z, c) in enumerate(((7.5, 31, 40), (5.4, 33, 28), (3.3, 35, 18), (1.4, 37, 8))):
        m.lathe([(q + .14 * np.cos(a), z + .14 * np.sin(a)) for a in np.linspace(0, TAU, 9)], 96, I['gold'])
        for a in np.arange(c) * TAU / c: x, y = q * np.cos(a), q * np.sin(a); m.lathe([(.17 * np.sin(b) * (1 + .5 * np.cos(b)), .3 - .32 * np.cos(b)) for b in np.linspace(0, np.pi, 7)], 8, I['light'], (x, y, z + .1)); m.lathe([(.0, -1.1), (.12, -.75), (.03, -.15)], 6, I[('saph', 'emer', 'ruby')[k % 3]], (x, y, z)); ga.tube(m, [[x, y, z], [x * .55, y * .55, z + 3], [0, 0, 41 + k]], [.02] * 3, 4, I['gold'])
    ga.tube(m, [[0, 0, 36], [0, 0, 50], [0, 0, 62]], [.07] * 3, 6, I['gold']); put(m.data('qandil', mats))
    # tashqaridagi bog'
    bark = ga.m_bark(); L = ga.m_leaf('barg1', (.03, .17, .015), (.16, .36, .03)); P1, P2 = ga.m_petal('gul1', (1., .72, .78), (.95, .34, .50)), ga.m_petal('gul2', (1., .95, .92), (.98, .82, .84)); TR = [ga.tree(231 + i, H=14, nl=60000, blossom=(.9, .8, .1)[i], leaf=.34, spread=.7).data(f'daraxt{i}', [bark, L, (P1, P2, P1)[i], bark]) for i in range(3)]
    for i in range(54): a = i * TAU / 54 + r.normal(0, .03); q = r.uniform(58, 96); put(TR[i % 3], T(q * np.cos(a), q * np.sin(a), -.4, i, r.uniform(.9, 1.5)))
    X, Y = np.meshgrid(np.linspace(-400, 400, 60), np.linspace(-400, 400, 60)); m = M(); m.grid(np.stack([X, Y, 0 * X - 1.2], -1), np.stack([X, Y], -1), 0); put(m.data('yer', [ga.m_ground()]))
    def area(p, q, e, sz, c): l = bpy.data.objects.new('a', bpy.data.lights.new('a', 'AREA')); l.data.energy = e; l.data.size = sz; l.data.color = c; l.location = p; l.rotation_euler = (s1.Vector(q) - s1.Vector(p)).to_track_quat('-Z', 'Y').to_euler(); s.collection.objects.link(l); l.visible_camera = False
    area((0, 0, 58), (0, 0, 0), 26000, 9, (1., .82, .58)); area((0, -30, 20), (0, 10, 26), 5000, 14, (1., .80, .62)); s1.light('nur', (np.radians(58), 0, np.radians(-120)), 9., (1., .68, .38), .04); s1.light('nur2', (np.radians(60), 0, np.radians(70)), 3., (.75, .75, 1.), .4); s1.setup(); s.cycles.max_bounces = 7; s.cycles.diffuse_bounces = 4
if __name__ == '__main__':
    build()
    for k in sys.argv[3].split(','): s2.shoot(f'{W}/{k}.exr', SH[k], int(sys.argv[1]), int(sys.argv[2]))
