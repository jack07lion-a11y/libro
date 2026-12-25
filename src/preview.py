import bpy, numpy as np, math
from mathutils import Vector
DEEP = False
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def mesh(name, v, f, mat=None, smooth=True):
    me = bpy.data.meshes.new(name); f = np.asarray(f, np.int32); n = f.shape[1]
    me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel())
    me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, n, dtype=np.int32))
    me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.full(len(f), smooth))
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o
def attr(o, name, a):
    a = np.asarray(a, np.float32); t = 'FLOAT' if a.ndim == 1 else 'FLOAT_VECTOR'
    A = o.data.attributes.new(name, t, 'POINT'); A.data.foreach_set('value' if a.ndim == 1 else 'vector', a.ravel())
def cam(loc, tgt, lens=70, fstop=None):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens; c.clip_end = 2e4; c.clip_start = .02
    if fstop: c.dof.use_dof = True; c.dof.focus_distance = (Vector(tgt) - Vector(loc)).length; c.dof.aperture_fstop = fstop
    bpy.context.scene.camera = o; return o
def render(path, w=900, h=900, spp=24, bounces=4):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = spp
    c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = bounces
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.filepath = path
    s.render.image_settings.file_format = 'JPEG' if path.endswith('jpg') else 'PNG'; s.render.image_settings.quality = 93; s.render.image_settings.color_depth = '16' if DEEP and path.endswith('png') else '8'
    bpy.ops.render.render(write_still=True)
def studio(floor=True):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .6, .7, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .5
    l = bpy.data.lights.new('k', 'SUN'); l.energy = 3.2; l.angle = .05; l.color = (1, .93, .82)
    o = bpy.data.objects.new('k', l); o.rotation_euler = (Vector((-.75, -.7, -1))).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)
    if floor: mesh('fl', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [[0, 1, 2, 3]], flat('fl', (.35, .33, .3)))
def flat(name, col, rough=.55, **k):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    for a, v in k.items(): b.inputs[a].default_value = v
    return m
