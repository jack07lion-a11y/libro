"""Sayyoh robotni brauzer uchun chiqarish: python3 export_web.py <films/robot papkasi> <chiqish.glb>
Protsedurali materiallar vertex rangiga pishiriladi (rang+AO, g'adirlik/metall)."""
import sys, os, numpy as np
src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); sys.path.insert(0, src)
import bpy, bmesh, robot
bpy.ops.wm.read_factory_settings(use_empty=True); Rb = robot.build()
meshes = [o for o in Rb['coll'].all_objects if o.type == 'MESH']
sc = bpy.context.scene
for o in list(sc.collection.all_objects):
    if o.type == 'CURVES': o.hide_render = o.hide_viewport = True
# ko'z va beretga zichroq to'r (naqsh ko'rinsin)
for o in meshes:
    if o.data.shape_keys: continue
    names = [m.name for m in o.data.materials]
    if not (o.name.startswith('R_eye') or o.name == 'R_beret'): continue
    bm = bmesh.new(); bm.from_mesh(o.data)
    E = {e for f in bm.faces if names[f.material_index] in ('Koz', 'Beret_jun') for e in f.edges}
    bmesh.ops.subdivide_edges(bm, edges=list(E), cuts=2 if 'eye' in o.name else 1, use_grid_fill=True); bm.to_mesh(o.data); bm.free()
mats = {m for o in meshes for m in o.data.materials}
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 12
w = bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = .6
sc.render.bake.target = 'VERTEX_COLORS'; sc.render.bake.margin = 0

def bake(name, kind):
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes:
        a = o.data.color_attributes.get(name) or o.data.color_attributes.new(name, 'FLOAT_COLOR', 'POINT')
        o.data.color_attributes.active_color = o.data.color_attributes[name]; o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.object.bake(type=kind)
    print('bake', name, flush=True)

def emit_pass(which):
    undo = []
    for m in mats:
        t = m.node_tree; outn = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); b = next((n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        em = t.nodes.new('ShaderNodeEmission'); old = outn.inputs[0].links[0].from_socket; undo.append((t, outn, old, em))
        def val(n): i = b.inputs[n]; return i.links[0].from_socket if i.links else i.default_value
        if which == 'col':
            v = val('Base Color') if b else (.8, .9, .85, 1)
            if isinstance(v, bpy.types.NodeSocket): t.links.new(v, em.inputs['Color'])
            else: em.inputs['Color'].default_value = v
        else:
            c = t.nodes.new('ShaderNodeCombineXYZ')
            for k, n in enumerate(('Roughness', 'Metallic')):
                v = val(n) if b else (.05, 0.)[k]
                if isinstance(v, bpy.types.NodeSocket): t.links.new(v, c.inputs[k])
                else: c.inputs[k].default_value = v
            t.links.new(c.outputs[0], em.inputs['Color'])
        t.links.new(em.outputs[0], outn.inputs[0])
    bake(which, 'EMIT')
    for t, outn, old, em in undo: t.links.new(old, outn.inputs[0]); t.nodes.remove(em)

emit_pass('col'); emit_pass('rm'); bake('ao', 'AO')

def final(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    a = m.node_tree.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); m.node_tree.links.new(a.outputs[0], b.inputs['Base Color']); return m
F = {n: final(n) for n in ('body', 'eye', 'lid', 'glass')}
kind = {'Koz': 'eye', 'Qovoq': 'lid', 'Shisha': 'glass'}
for o in meshes:
    me = o.data; n = len(me.vertices)
    def get(k): x = np.zeros(n * 4, np.float32); me.color_attributes[k].data.foreach_get('color', x); return x.reshape(-1, 4)
    col, rm, ao = get('col'), get('rm'), get('ao')
    col[:, :3] *= (.25 + .75 * np.clip(ao[:, :1], 0, 1)); col[:, 3] = 1
    uv = me.uv_layers.new(name='rm'); li = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li)
    uv.data.foreach_set('uv', np.clip(rm[li, :2], 0, 1).ravel())
    for k in ('col', 'rm', 'ao'): me.color_attributes.remove(me.color_attributes[k])
    a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', col.ravel()); me.color_attributes.active_color = me.color_attributes['Col']; me.color_attributes.render_color_index = 0
    for i, m in enumerate(me.materials): me.materials[i] = F[kind.get(m.name, 'body')]
bpy.ops.object.select_all(action='DESELECT')
for o in Rb['coll'].all_objects:
    if o.type != 'CURVES': o.select_set(True)
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True, export_vertex_color='MATERIAL',
    export_animations=False, export_morph=True, export_apply=False)
print(out, os.path.getsize(out) / 1e6, 'MB')
