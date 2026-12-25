"""Night look for the film: python3 dark.py <hairs> <cams> <w> <h> <spp> <outprefix>"""
import sys, numpy as np, bpy, env, sky, anim, preview as pv, time
from mathutils import Vector
from nodes import G
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'
CAM = dict(low=((3.6, 5.6, -.18), (.25, 0, 1.42), 34, 40), close=((1.75, 2.15, 2.16), (.10, 0, 2.27), 62, 9), eyes=((1.35, 1.32, 2.33), (.03, 0, 2.40), 105, 10))
def lamp(kind, loc, to, e, col, size=1., spot=None):
    l = bpy.data.lights.new('L', kind); l.energy = e; l.color = col
    if kind == 'SUN': l.angle = size
    elif kind == 'AREA': l.size = size
    else: l.shadow_soft_size = size
    if spot: l.spot_size, l.spot_blend = spot, .6
    o = bpy.data.objects.new('L', l); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def night(fog=.0065):
    """moon behind the rider, campfire in front, a burning city on the horizon"""
    s = bpy.context.scene; s.collection.objects.unlink(bpy.data.objects['sun'])
    t = s.world.node_tree; bg = t.nodes['Background']; e = next(n for n in t.nodes if n.type == 'TEX_ENVIRONMENT'); h = t.nodes.new('ShaderNodeMix'); h.data_type = 'RGBA'; h.blend_type = 'MULTIPLY'; h.inputs[0].default_value = 1; t.links.new(e.outputs[0], h.inputs[6]); h.inputs[7].default_value = (.30, .48, 1, 1); t.links.new(h.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .020
    for m in bpy.data.materials:                                   # aerial haze becomes cold night air
        if not m.use_nodes: continue
        for n in m.node_tree.nodes:
            if n.type == 'EMISSION' and m.name != 'back' and not n.name.startswith('fire'): n.inputs[0].default_value = (.055, .080, .135, 1); n.inputs[1].default_value = .030
    b = bpy.data.materials['back'].node_tree; x = next(n for n in b.nodes if n.type == 'TEX_IMAGE'); e = next(n for n in b.nodes if n.type == 'EMISSION')
    g = b.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value = 2.4; k = b.nodes.new('ShaderNodeMix'); k.data_type = 'RGBA'; k.blend_type = 'MULTIPLY'; k.inputs[0].default_value = 1; k.inputs[7].default_value = (.30, .46, .80, 1); b.links.new(x.outputs[0], g.inputs[0]); b.links.new(g.outputs[0], k.inputs[6])
    a = b.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'uvw'; p = b.nodes.new('ShaderNodeSeparateXYZ'); r = b.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = .02; r.inputs[2].default_value = .16; r.inputs[3].default_value = 1; r.inputs[4].default_value = 0; r.interpolation_type = 'SMOOTHERSTEP'; f = b.nodes.new('ShaderNodeMix'); f.data_type = 'RGBA'; f.blend_type = 'ADD'; f.inputs[7].default_value = (1.2, .26, .04, 1)
    b.links.new(a.outputs['Vector'], p.inputs[0]); b.links.new(p.outputs[1], r.inputs[0]); b.links.new(r.outputs[0], f.inputs[0]); b.links.new(k.outputs[2], f.inputs[6]); b.links.new(f.outputs[2], e.inputs[0]); e.inputs[1].default_value = .055
    lamp('SUN', (-5, -7, 6), (0, 0, 0), .55, (.50, .68, 1), .02)
    lamp('SPOT', (-5.5, -7.5, 5.5), (0, 0, 1.6), 1900, (.50, .68, 1), .25, .75)
    lamp('AREA', (5.2, .9, 1.2), (.1, 0, 2.0), 240, (1, .56, .27), .6); lamp('AREA', (.5, 6.5, 3.2), (0, 0, 1.6), 5, (.45, .62, 1), 3.)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -3, 4.3)); o = bpy.context.object; o.scale = (34, 26, 10); g = G('fog'); v = g.t.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = fog; v.inputs['Color'].default_value = (.8, .85, 1, 1); v.inputs['Anisotropy'].default_value = .45; g.t.links.new(v.outputs[0], next(n for n in g.t.nodes if n.type == 'OUTPUT_MATERIAL').inputs['Volume']); o.data.materials.append(g.m)
    s.cycles.volume_bounces = 0; s.view_settings.exposure = .55; s.cycles.use_light_tree = True
def scene(nh, t=0.):
    from coat import Horse; from dress import Rider
    pv.reset(); env.build(); H = Horse('md', nh); st = anim.state(t); H.update(st, t); R = Rider(H); L = np.load(f'{sky.C}/cloak_loop.npy', mmap_mode='r'); R.update(st, t, L[int(t * 24)]); env.look(); night(); return H, R
if __name__ == '__main__':
    nh, cams, w, h, spp, pre = int(sys.argv[1]), sys.argv[2].split(','), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; t0 = time.time(); scene(nh, 2.6); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 2
    for k in cams: l, t, z, f = CAM[k]; pv.cam(l, t, z, f); pv.render(f'{pre}_{k}.png', w, h, spp, 5); print('T', k, time.time() - t0, flush=True)
