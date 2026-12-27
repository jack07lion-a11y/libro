"""Ulug' qasr vodiysi: ko'l, gulzor, o'rmon, uzoq tog'lar."""
import numpy as np, time, sys
from lib import *; import jmats, palace as pa, palace2 as p2, garden as ga, scene as s1
from garden import sm, wav; from mathutils import Vector
S = s1.S; BASE = 16.
def shore(x, y):
    """Ko'l chetigacha masofa: musbat = quruqlik."""
    w = 150 + 420 * sm(-y, 780, 1500) - 380 * sm(-y, 2150, 2660); c = -60 * sm(-y, 1900, 2600); return np.maximum(np.abs(x - c) - w + 26 * wav(x, y, 420, 5, 3), 95 - np.hypot((x + 330) / 1.0, (y + 2470) / 1.55) + 7 * wav(x, y, 90, 6, 2))
def ground(x, y):
    d = shore(x, y); r = np.hypot(x, y); south = y < -(772); d = np.where(south, d, 50.); land = 1.0 + 2.2 * sm(d, 0, 22) + 9 * sm(d, 20, 260) + 60 * sm(d, 200, 1100) * (1 + .6 * wav(x, y, 700, 2)) + .5 * wav(x, y, 40, 1); land = np.where(r < 830, np.minimum(land, BASE - .5), land)
    far = 620 * sm(np.abs(x) + .25 * np.maximum(y, 0), 1500, 5200) * (1 + .7 * wav(x, y, 2600, 3, 5)) + 760 * sm(y, 1800, 7000) * (1 + .8 * wav(x, y, 2300, 4, 7)) * sm(np.abs(x), 200, 2600); land = land + np.maximum(far, 0) * sm(r, 1200, 2600); land = land + np.maximum(far, 0) * .10 * wav(x, y, 420, 14, 4) * sm(r, 1200, 2600); return np.where(d > 0, land, 1.0 + .5 * d * (d > -8) - 4. * (d <= -8))
def build(q=1., CAM=(-300., -2560., 9.)):
    t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; R = jmats.all(); r = ga.rng(12); CAM = np.array(CAM)
    bark = ga.m_bark(); LF = [ga.m_leaf('barg1', (.03, .17, .015), (.16, .36, .03)), ga.m_leaf('barg2', (.02, .13, .05), (.05, .30, .10)), ga.m_leaf('barg3', (.20, .30, .03), (.50, .48, .05))]; GU = [ga.m_petal('gul1', (1., .72, .78), (.95, .34, .50)), ga.m_petal('gul2', (1., .95, .92), (.98, .82, .84)), ga.m_petal('gul3', (.92, .80, 1.), (.66, .46, .92)), ga.m_petal('gul4', (1., .90, .62), (1., .66, .26))]; ME = [ga.m_fruit((.70, .02, .02), (.95, .22, .04)), ga.m_fruit((1., .55, .06), (1., .30, .03))]
    kinds = [dict(H=17, nl=52000, blossom=.75, leaf=.40), dict(H=21, nl=46000, leaf=.44), dict(H=15, nl=80000, blossom=.93, spread=.7, leaf=.36), dict(H=25, nl=46000, spread=.55, up=.5, leaf=.46), dict(H=16, nl=60000, blossom=.85, spread=.75, up=.05, leaf=.36), dict(H=19, nl=46000, fruit=60, spread=.68, leaf=.44), dict(H=22, nl=50000, spread=.8, up=.0, leaf=.42), dict(H=18, nl=52000, blossom=.35, leaf=.4)]
    TR = [ga.tree(131 + i, **k).data(f'daraxt{i}', [bark, LF[(0, 1, 0, 1, 2, 0, 1, 2)[i]], GU[(0, 0, 1, 3, 2, 0, 1, 3)[i]], ME[i % 2]]) for i, k in enumerate(kinds)]; CY = [ga.cypress(5 + i, 26 + 5 * i).data(f'sarv{i}', [bark, LF[1]]) for i in range(2)]
    o, fm = p2.build(R, BASE, TR[:6] + CY, r); print('qasr', round(time.time() - t0), len(o), flush=True)
    s1.world('sky2')
    # yer
    m = M(); a = np.sinh(np.linspace(-5.2, 5.2, 760)); xs = a / a.max() * 14000 - 100; ys = np.concatenate([[-5200, -4200, -3400], np.linspace(-2820, -700, 560), np.linspace(-690, 1500, 200), 1500 + 13000 * np.linspace(0, 1, 260)[1:] ** 1.8]); X, Y = np.meshgrid(xs, ys); Z = ground(X, Y); near = (np.abs(X - CAM[0]) < 215) & (Y < CAM[1] + 415) & (Y > CAM[1] - 70); m.grid(np.stack([X, Y, Z - 2.5 * near], -1), np.stack([X, Y], -1) / 10, 0)
    X, Y = np.meshgrid(np.arange(CAM[0] - 220, CAM[0] + 220, 1.4), np.arange(CAM[1] - 75, CAM[1] + 420, 1.4)); m.grid(np.stack([X, Y, ground(X, Y)], -1), np.stack([X, Y], -1) / 10, 0); g = put(m.data('yer', [ga.m_ground(((.20, .17, .20), (.34, .28, .28)), (.62, .38))]), name='yer'); v = np.concatenate(m.v); at = g.data.attributes.new('wet', 'FLOAT', 'POINT'); at.data.foreach_set('value', ((v[:, 2] < -.6) & (v[:, 1] < -770)).astype('f4'))
    m = M(); X, Y = np.meshgrid(np.linspace(-1500, 1500, 200), np.linspace(-2830, -745, 300)); m.grid(np.stack([X, Y, 0 * X + .35], -1), np.stack([X, Y], -1), 0, True); put(m.data('suv', [ga.m_water((.10, .40, .42), .10)]), name='suv')
    # ostona zinasi va sharsharalar
    P, uv = p2.sheet(112, BASE, 12, 3); P[..., 1] -= 770; P[..., 2] += .3; fm.grid(P, uv, 0, True); FM = ga.m_falls(); put(fm.data('sharshara', [FM]), name='sharshara'); m = M(); m.lathe([(790, 0), (790, BASE), (755, BASE + .1)], 128, jmats.I['pearlvine'], ur=220, vr=1.6, smooth=False); m.lathe([(794, BASE - 1.5), (794, BASE + .6), (789, BASE + .6)], 128, jmats.I['gold'], smooth=False); put(m.data('poy', [R[k] for k in jmats.ORDER]), name='poy')
    nf = M()
    for i, (x, y, h, w) in enumerate(((-2300, 1500, 700, 60), (-2750, 1100, 560, 42), (2500, 1700, 760, 70), (3050, 1300, 600, 46), (-1900, 2600, 800, 80), (1800, 3100, 900, 84))): z = float(ground(np.array(x * 1.), np.array(y * 1.))); P, uv = p2.sheet(w, h, 50, 60 + i); P += [x, y - 90, max(z - h * .55, 0)]; nf.grid(P, uv * .3, 0, True)
    put(nf.data('uzoq_suv', [FM]), name='uzoq_suv')
    # uzoq qasrlar: har biri boshqacha
    mt = [R[k] for k in jmats.ORDER]
    for i, (x, y, z, rr, k, sd) in enumerate(((-2050, 900, 120, 170, 4, 2), (-2380, 1150, 160, 110, 3, 4), (-1780, 1250, 130, 90, 4, 1), (2150, 1050, 130, 180, 5, 5), (2520, 1350, 190, 120, 3, 3), (1880, 1500, 150, 90, 4, 0))): c, _ = p2.citadel(rr, sd, k); put(c.data(f'uzoq{i}', mt), T(x, y, max(z, float(ground(np.array(x * 1.), np.array(y * 1.))) - 30), i, 1.))
    # o'rmon
    def drop(me, x, y, sc, nm, sink=.2): scatter(me, np.stack([x, y, ground(x, y) - sink], -1), sc, r.uniform(0, TAU, len(x)), nm, seed=len(x))
    for i, me in enumerate(TR + CY):
        n = int(7000 * q); x = r.uniform(-1, 1, n); x = np.sign(x) * np.abs(x) ** 1.4 * 3600; y = r.uniform(-2760, 2600, n); k = (shore(x, y) > 14 + 22 * r.random(n)) & (np.hypot(x, y) > 850) & (np.hypot(x - CAM[0], y - CAM[1]) > 75) & (y < -700 + 9e9 * (np.abs(x) > 700)) & (wav(x, y, 300, 90 + i, 3) > -.35) & (np.abs(x - CAM[0]) > .10 * (y - CAM[1]) - 60 * (x < CAM[0])) ; drop(me, x[k], y[k], r.uniform(.8, 1.9, k.sum()), f'orm{i}', .3)
    for i, (k, x, y, sc) in enumerate(((2, -30, 34, 1.15), (4, -52, 62, 1.5), (0, -66, 98, 1.7), (1, -44, 22, .9), (5, -86, 70, 1.4))): x, y = CAM[0] + x, CAM[1] + y; put(TR[k], T(x, y, float(ground(np.array(x), np.array(y))) - .2, 1.3 * i, sc))
    GR = ga.m_leaf('ot', (.035, .16, .01), (.17, .36, .03), .45, .4); TF = [ga.tuft(i, 60, .34 + .1 * i).data(f'ot{i}', [GR]) for i in range(3)]; g5, g6 = ga.m_petal('gul5', (1., .55, .50), (.80, .10, .16)), ga.m_petal('gul6', (.88, .93, 1.), (.38, .55, .93)); FL = [ga.flower(40 + i, (0, 1, 2, 2, 1, 0)[i]).data(f'gul{i}', [GR, (GU[0], GU[1], GU[1], GU[2], g5, g6)[i], ME[1]]) for i in range(6)]
    def ring(n, r0, r1, pw=1.): d = r0 * (r1 / r0) ** (r.random(n) ** pw); a = r.uniform(-1., 1., n); return CAM[0] + d * np.sin(a), CAM[1] - 2 + d * np.cos(a), d
    for i, me in enumerate(TF): x, y, d = ring(int(60000 * q), 1.2, 260); k = shore(x, y) > .8; drop(me, x[k], y[k], (.9 + d[k] / 55) * r.uniform(.7, 1.3, k.sum()), f'ot_{i}', .03)
    for i, me in enumerate(FL): x, y, d = ring(int(38000 * q), 2.2, 380, .8); p = wav(x, y, 26, 60 + i, 2) + .55 * wav(x, y, 7, 80 + i, 2); k = (shore(x, y) > 1.) & (p > .30 - .5 * r.random(len(x)) + (.35 if i > 3 else 0)); drop(me, x[k], y[k], (.95 + d[k] / 90) * r.uniform(.7, 1.25, k.sum()), f'gl_{i}', .02)
    BM = G('qush'); BM.bsdf(Base_Color=(.95, .94, .92), Roughness=.5); S['birds'] = []
    for i in range(26): p = np.array([-330 + 17 * i + r.normal(0, 22), -2250 + r.normal(0, 160), 130 + 24 * np.sin(i * .7) + r.normal(0, 14)]); o = put(ga.bird(i, r.uniform(-1, 1)).data('q', [BM.m]), T(*p, r.normal(.3, .15), 6.)); S['birds'].append((o, p))
    s1.light('nur', (np.radians(64), 0, np.radians(-100)), 6., (1., .62, .32), .05); s1.light('nur2', (np.radians(48), 0, np.radians(38)), 1.5, (.62, .66, 1.), .6); s1.light('nur3', (np.radians(70), 0, np.radians(-40)), 1.4, (1., .74, .52), .3)
    s1.setup(); print('sahna', round(time.time() - t0), 's', len(bpy.data.objects), flush=True)
def aim(p, q, lens):
    c = S['cam']; c.location = p; c.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens; return np.array(p, float), np.array(q, float), lens
def shoot(path, cam, w, spp): p, q, l = aim(*cam); np.savez(path[:-4] + '.npz', p=p, q=q, l=l); s1.shoot(path, w, w * 9 // 16, spp)
SH = dict(keng=((-318, -2574, 7.2), (-60, 0, 600), 25.), havo=((-1500, -1750, 620), (40, 60, 560), 30.), suv=((-150, -1010, 34), (10, -300, 470), 22.), bog=((-250, -905, 232), (-120, -420, 330), 24.), peshtoq=((-105, -790, 395), (6, -430, 480), 26.), gumbaz=((-420, -330, 1010), (0, 0, 1050), 32.), minora=((760, -1090, 330), (330, -200, 560), 30.))
if __name__ == '__main__':
    build()
    for k in sys.argv[3].split(','): shoot(f'{W}/{k}.exr', SH[k], int(sys.argv[1]), int(sys.argv[2]))
