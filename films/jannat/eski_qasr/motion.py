"""Harakat: suv oqimi, sharshara, barg va gul silkinishi, uchayotgan gulbarg, nur zarralari, qushlar, kamera. Hammasi faqat vaqtga bog'liq."""
import numpy as np, bpy, scene, garden as ga
from lib import *; from mathutils import Vector
A = {}
def mats(n): return bpy.data.materials[n].node_tree.nodes
def init():
    r = np.random.default_rng(5); A['sway'] = []
    for me in bpy.data.meshes:
        n = me.name
        if n[:3] == 'gul' or (n[:2] == 'ot' and len(n) == 3) or n[:6] == 'daraxt': v = np.empty(len(me.vertices) * 3, 'f4'); me.vertices.foreach_get('co', v); A['sway'].append((me, v.reshape(-1, 3), r.uniform(0, 6), n[:6] == 'daraxt'))
    n = 420; A['p0'] = np.stack([r.uniform(-130, 60, n), r.uniform(-1005, -850, n), r.uniform(1, 30, n)], -1); A['p0'][:140] = np.stack([r.uniform(-75, -40, 140), r.uniform(-1000, -950, 140), r.uniform(1, 13, 140)], -1); A['ph'] = r.uniform(0, 6, (n, 4)); A['ax'] = r.normal(size=(n, 3)); A['ax'] /= np.linalg.norm(A['ax'], axis=1, keepdims=True); A['sz'] = r.uniform(.05, .10, n)
    k = M(); k.raw(np.zeros((n * 4, 3)), np.arange(n * 4).reshape(-1, 4), np.tile([[0, 0], [0, .5], [0, 1], [0, .5]], (n, 1)), 0, False); A['pet'] = put(k.data('gulbarg', [bpy.data.materials['gul1']]), name='gulbarg')
    g = G('zarra'); g.surf(g.n('Emission', 0, None, Color=(1., .78, .42), Strength=26.)); g.m.cycles.emission_sampling = 'NONE'; b = M(); b.lathe([(np.sin(x), -np.cos(x)) for x in np.linspace(0, np.pi, 6)], 8); me = b.data('zarra', [g.m]); A['mo'] = []
    for i in range(130): p = np.array([r.uniform(-120, 90), r.uniform(-995, -760), r.uniform(1, 22)]); o = put(me, T(*p, 0, .022 * (1 + (p[1] + 1000) / 90))); o.visible_shadow = False; A['mo'].append((o, p, r.uniform(0, 6, 3)))
def ease(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)
def camera(t, D):
    u = t / D; e = .12 * u + .88 * ease(.08 + .84 * u); e = (e - .88 * ease(.08)) / (.12 + .88 * (ease(.92) - ease(.08))); p = np.array([-63, -1016, 5.6]) * (1 - e) + np.array([-41, -950, 15.5]) * e; p[2] += 2.2 * np.sin(np.pi * e) ; q = np.array([-30, 0, 190.]) * (1 - e) + np.array([-10, 0, 196.]) * e; p = p + .03 * np.array([np.sin(1.1 * t), 0, np.sin(1.7 * t + 1)]); return p, q
def step(t, D=5.):
    p, q = camera(t, D); c = scene.S['cam']; c.location = p; c.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = scene.LENS
    mats('suv')['oqim'].inputs['Location'].default_value = (.05 * t, .85 * t, .55 * t); mats('sharshara')['tushish'].inputs['Location'].default_value = (0, -1.35 * t, .15 * t); mats('sharshara')['tushish2'].inputs['Location'].default_value = (0, -.75 * t, .1 * t)
    for me, v, ph, tree in A['sway']:
        x, y, z = v.T; w = v.copy()
        if tree: k = np.clip(z / 16, 0, 1.3) ** 1.6; b = .16 * np.sin(1.25 * t + ph) + .07 * np.sin(2.9 * t + ph * 2 + x * .3); fl = .022 * np.sin(6.1 * t + 3.1 * x + 2.3 * y + 1.7 * z); w[:, 0] += k * b + k * fl; w[:, 1] += k * .6 * b * np.cos(ph) + k * fl; w[:, 2] += k * fl
        else: k = (z / .6) ** 1.7; b = .055 * np.sin(1.9 * t + ph) + .02 * np.sin(4.3 * t + 2 * ph) + .03; w[:, 0] += k * b; w[:, 1] += k * .5 * b
        me.vertices.foreach_set('co', w.ravel()); me.update()
    P = A['p0'] + np.stack([1.5 * t + .9 * np.sin(1.1 * t + A['ph'][:, 0]), .8 * t + .8 * np.cos(.9 * t + A['ph'][:, 1]), -.42 * t + .55 * np.sin(1.4 * t + A['ph'][:, 2])], -1); a = (2.1 * t + A['ph'][:, 3])[:, None]; ax = A['ax']; e1 = np.cross(ax, [.3, .5, .8]); e1 /= np.linalg.norm(e1, axis=1, keepdims=True); e2 = np.cross(ax, e1); X = e1 * np.cos(a) + e2 * np.sin(a); s = A['sz'][:, None]; Y = ax; N = np.cross(X, Y)
    V = np.stack([P - X * s, P + Y * s * .6 + N * s * .3, P + X * s, P - Y * s * .6 + N * s * .3], 1); A['pet'].data.vertices.foreach_set('co', V.astype('f4').ravel()); A['pet'].data.update()
    for o, p0, h in A['mo']: o.location = p0 + [.6 * np.sin(.7 * t + h[0]), .5 * np.sin(.6 * t + h[1]), .32 * t + .3 * np.sin(1.1 * t + h[2])]
    for i, (o, p0) in enumerate(scene.S['birds']):
        g = np.concatenate(ga.bird(i, .9 * np.sin(5.2 * t + i * 1.7)).v); o.data.vertices.foreach_set('co', g.astype('f4').ravel()); o.data.update(); o.location = p0 + [9 * t, 2.5 * t, .8 * np.sin(1.3 * t + i)]
    bpy.context.view_layer.update()
if __name__ == '__main__':
    import sys, os; out, w, spp, D = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); fr = eval(sys.argv[5]); os.makedirs(out, exist_ok=True); scene.build(); init()
    for f in fr:
        p = f'{out}/{f:04d}.exr'
        if os.path.exists(p) and os.path.getsize(p) > 1e5: continue
        step(f / 24., D); bpy.context.scene.cycles.seed = 7; scene.shoot(p, w, w * 9 // 16, spp)
