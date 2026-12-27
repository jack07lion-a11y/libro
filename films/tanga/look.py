"""look-dev pictures of the models.  python3 look.py <coin|coins|bucket|top|back> out.png [samples]"""
import sys, bpy, numpy as np, models as M
from mathutils import Vector, Matrix
k, out = sys.argv[1:3]; sp = int(sys.argv[3]) if len(sys.argv) > 3 else 64
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = sp; s.cycles.use_denoising = True; s.cycles.use_adaptive_sampling = True; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'
def area(p, to, w, h, e, col=(1, 1, 1)):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y, l.energy, l.color = w, h, e, col; o = bpy.data.objects.new('l', l); o.location = p; o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); s.collection.objects.link(o)
def camera(p, to, lens, f=None, foc=None):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.clip_end = 5000; o = bpy.data.objects.new('c', c); o.location = p; o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); s.collection.objects.link(o); s.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = foc
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.40, .37, .34, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
# floor: concrete like the owner's entrance, light from the open door behind
g = M.N('beton'); co = g('TexCoord').outputs['Object']; n1 = g('TexNoise', i={'Vector': co, 'Scale': .12, 'Detail': 8., 'Roughness': .62}).outputs[0]; n2 = g('TexNoise', i={'Vector': co, 'Scale': 3., 'Detail': 10., 'Roughness': .75}).outputs[0]
g.P(Base_Color=g.mix(g.math('MULTIPLY', g.math('SUBTRACT', g.math('ADD', n1, g.math('MULTIPLY', n2, .6)), .55), 2.2, True), (.17, .15, .13, 1), (.42, .385, .345, 1)), Roughness=.85, Normal=g('Bump', i={'Strength': .5, 'Distance': .12, 'Height': n2}).outputs[0]); M.mesh('pol', [(-200, -200, 0), (200, -200, 0), (200, 200, 0), (-200, 200, 0)], [(0, 1, 2, 3)], None, [g.m])
area((-10, 150, 90), (0, 0, 0), 90, 190, 620000, (.93, .97, 1.)); area((60, -90, 160), (0, 0, 0), 160, 160, 60000, (1, .93, .84))
r = s.render
if k in ('coin', 'back'):
    o = M.coin(True); tilt = Matrix.Rotation(np.radians(62), 4, 'X') @ Matrix.Rotation(np.radians(4), 4, 'Z'); o.matrix_world = Matrix.Translation((0, 0, 14)) @ tilt @ (Matrix.Rotation(np.pi, 4, 'Y') if k == 'back' else Matrix()); r.resolution_x = r.resolution_y = 1080; camera((0, -8.6, 19.5), (0, 0, 14), 112, 8, 10.1); area((-7, -19, 30), (0, 0, 14), 13, 9, 420, (.95, .98, 1)); area((-1, 5, 31), (0, 0, 14), 14, 6, 2600, (.95, .98, 1)); s.view_settings.exposure = .15; s.camera.data.clip_start = .01
elif k == 'coins':
    b = M.coin(False); rng = np.random.default_rng(3); r.resolution_x, r.resolution_y = 1440, 1080; b.location = (0, 0, M.T / 2 + .02); z = []
    for i in range(170):
        q = b.copy(); s.collection.objects.link(q); p = rng.normal(0, 6.2, 2); l = sum(np.hypot(*(p - a)) < 2.1 for a in z); z.append(p); q.location = (p[0], p[1], .09 + .155 * l); q.rotation_euler = (np.pi * (rng.random() < .45) + rng.normal(0, .10 * (l > 0)), rng.normal(0, .10 * (l > 0)), rng.uniform(0, 6.3))
    camera((2, -21, 14), (0, .5, 0), 50, 4, 25)
else:
    e, O = M.bucket(); r.resolution_x, r.resolution_y = 1080, 1350; q = np.radians(-128 if k == 'top' else -100); e.rotation_euler[2] = q
    if k == 'top': camera((1, -21, 36), (0, 0, 6.2), 50)
    elif k == 'real': r.resolution_y = 1225; e.rotation_euler[2] = np.radians(-82); camera((1.5, -15, 23), (-.3, 0, 5.4), 40)   # same view as the footage
    else: camera((0, -34, 15), (0, 0, 5.9), 58, 5.6, 32)
r.filepath = out; bpy.ops.render.render(write_still=True)
