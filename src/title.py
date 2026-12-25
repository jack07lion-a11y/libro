"""Closing title as a real set: gold letters on black stone, the maker's signature cut finely below, found only by a passing light.
python3 title.py <w> <spp> <outdir> <t0> [t1 step]   (t = seconds since the title appears, 0..3.2)"""
import sys, os, numpy as np, bpy, preview as pv, mats, sets
from nodes import G
from rig import ss
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__)); SIGN = 'X. Jasurbek Egamberdiyevich'
def text(s, font, size, loc, depth, bevel, mat, space=1., res=12):
    c = bpy.data.curves.new(s, 'FONT'); c.body = s; c.font = bpy.data.fonts.load(f'{D}/fonts/{font}.ttf'); c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.space_character = space; c.extrude = depth; c.bevel_depth = bevel; c.bevel_resolution = 3; c.resolution_u = res
    o = bpy.data.objects.new(s, c); bpy.context.scene.collection.objects.link(o); o.location = loc; c.materials.append(mat); return o
def stone():
    g = G('slab'); p = g.n('NewGeometry', 0); a = g.noise(p, 1.3, 9, .62); b = g.noise(p, 9, 8, .7); f = g.noise(p, 90, 5, .6); v = g.n('TexVoronoi', 0, None, Vector=p, Scale=.55)
    c = g.mix(g.ramp(a, .35, .7), (.010, .009, .009), (.034, .030, .028)); h = g.math('ADD', g.math('MULTIPLY', a, 1.6), g.math('ADD', g.math('MULTIPLY', b, .35), g.math('MULTIPLY', f, .05)))
    g.bsdf(Base_Color=c, Roughness=g.math('ADD', .42, g.math('MULTIPLY', b, .35)), Normal=g.bump(h, .55, .12)); return g.m
def lamp(loc, tgt, e, col, size, sy=None):
    o = sets.lamp('AREA', loc, tgt, e, col, size)
    if sy: o.data.shape = 'RECTANGLE'; o.data.size_y = sy
    return o
def build():
    pv.reset(); w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.004, .005, .008, 1)
    bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(stone())
    text('AMIR TEMUR', 'title', .90, (0, .22, .045), .045, .013, mats.metal('tg', (.86, .52, .17), .27, 26., .55), 1.10)
    text(SIGN, 'sign', .31, (.55, -.66, .008), .006, .0016, mats.metal('sg', (.40, .25, .11), .40, 60., .12), 1.03)
    c = pv.cam((0, -.55, 11.5), (0, -.02, 0), 58); c.data.sensor_width = 36
    k = lamp((-7, 3.2, 3.0), (0, .2, 0), 520, (1, .62, .30), 1.2, 3.); r = lamp((6.5, 4.5, 2.2), (.5, .2, 0), 170, (.50, .68, 1), 1.); s = lamp((0, -2.6, 1.0), (0, -.8, 0), 0, (1, .74, .44), .25, 1.4)
    for x, e, cc in ((-2.6, 170, (1, .66, .34)), (2.9, 55, (1, .74, .50))): f = lamp((x, 1.9, 13.5), (x * .3, .2, 0), e, cc, 2.4, 6.); f.visible_camera = False
    return k, r, s, c
def pose(L, t):
    k, r, s, c = L; k.data.energy = 520 * (.55 + .45 * np.exp(-t * 2.2)); k.location.x = -7 + .9 * t; r.data.energy = 170 * float(ss(t / 1.2))
    x = -2.2 + 5.2 * float(ss((t - .7) / 2.1)); s.location.x = x; s.rotation_euler = Vector((0, 1.8, -1.)).to_track_quat('-Z', 'Y').to_euler(); s.data.energy = 40 * float(ss((t - .5) / .4) * (1 - ss((t - 2.5) / .5))); c.location.z = 11.5 - .12 * t
if __name__ == '__main__':
    import cv2, board; w, spp, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; os.makedirs(out, exist_ok=True); L = build(); T = [float(sys.argv[4])] if len(sys.argv) < 6 else list(np.arange(float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]))); bpy.context.scene.render.use_persistent_data = True; bpy.context.scene.view_settings.view_transform = 'AgX'
    for i, t in enumerate(T):
        p = f'{out}/{int(round(t * 24)):04d}.png'
        if os.path.exists(p): continue
        pose(L, t); pv.DEEP = True; pv.render(p + '.tmp.png', w, w * 9 // 16, spp, 5); os.replace(p + '.tmp.png', p); print('T title', i, flush=True)
