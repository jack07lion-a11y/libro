"""python3 look.py jason|cat out.png [w] [spp] [view] [json shapes]"""
import sys, json, time; from kit import *
def studio(w, h, spp):
    S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = spp; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.max_bounces = 5; S.render.resolution_x = w; S.render.resolution_y = h; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
    W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.30, .52, .85, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .55
    def light(t, e, rot, **k):
        l = bpy.data.lights.new('l', t); l.energy = e; [setattr(l, a, b) for a, b in k.items()]; o = link(bpy.data.objects.new('l', l)); o.rotation_euler = rot; return o
    light('SUN', 3.6, (.85, .25, -.75), angle=.12, color=(1, .9, .76)); light('SUN', 1.5, (1.2, 0, 2.6), angle=.3, color=(1, .85, .7))
def cam(loc, at, lens):
    c = bpy.data.cameras.new('c'); c.lens = lens; o = link(bpy.data.objects.new('c', c)); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o; return o
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    a = sys.argv; who = a[1]; W = int(a[3]) if len(a) > 3 else 700; spp = int(a[4]) if len(a) > 4 else 24; view = a[5] if len(a) > 5 else 'front'; t0 = time.time()
    m = __import__('jason' if who == 'jason' else 'meowtin'); O = m.build(); print('build', time.time() - t0); studio(W, W, spp); hz = m.HC[2]
    if len(a) > 6 and a[6].startswith('['): poses = json.loads(a[6])
    else: poses = [json.loads(a[6])] if len(a) > 6 else [{}]
    V = {'front': ((0, -4.6, hz * .75), (0, 0, hz * .68), 95), 'face': ((-.55, -2.6, hz + .1), (0, 0, hz), 95), 'q': ((-2.2, -4, hz * 1.0), (0, 0, hz * .68), 95), 'near': ((-1.3, -2.5, hz + .12), (0, 0, hz - .02), 95), 'side': ((-4.5, -.6, hz), (0, 0, hz * .68), 95), 'back': ((2, 4.2, hz * 1.2), (0, 0, hz * .68), 95)}
    g = mesh('floor', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)]); n = NT('fl'); n.bsdf((.35, .4, .42), .8); g.data.materials.append(n.m)
    for i, w in enumerate(poses):
        kb = O['face'].data.shape_keys.key_blocks
        for k in kb: k.value = 0
        for k, x in w.items(): kb[k].value = x
        for vw in view.split(','):
            cam(*V[vw]); t0 = time.time(); S = bpy.context.scene; S.render.filepath = a[2].replace('.png', f'_{vw}{i}.png'); bpy.ops.render.render(write_still=True); print(S.render.filepath, time.time() - t0)
