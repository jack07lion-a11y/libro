import bpy, sys, time, math; sys.path.insert(0, '.')
bpy.ops.wm.read_factory_settings(use_empty=True)
import robot; from mathutils import *
t = time.time(); R = robot.build(); print('build', time.time() - t, sum(len(o.data.vertices) for o in R['coll'].objects if o.type == 'MESH'))
sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.10, .12, .13, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1
def area(p, t, e, s, c):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = s; l.color = c; o = bpy.data.objects.new('a', l); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
area((-6, -7, 9), (0, 0, 4), 1500, 4, (1, .93, .8)); area((7, -3, 5), (0, 0, 4), 350, 5, (.75, .9, 1)); area((3, 7, 9), (0, 0, 5), 1300, 3, (1, .85, .6))
bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(robot.mats.plain('g', (.3, .26, .21), .8))
cm = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cm); sc.collection.objects.link(co); sc.camera = co; r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.samples = 24; c.use_denoising = True; c.max_bounces = 5; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
V = {'full': ((-5, -15, 5.5), (0, 0, 3.8), 55, 800, 900), 'front': ((-1.5, -9, 5.8), (0, 0, 5.6), 70, 1000, 800), 'side': ((13, -7, 5), (0, 0, 3.9), 50, 800, 900), 'torso': ((-3, -9, 4.0), (0, 0, 3.6), 85, 1000, 800), 'hand': ((-5, -9, 2.5), (-.6, 0, 1.6), 80, 900, 800)}
J = R['J']; fo = R['face']
for s in 'LR': J['lu' + s].matrix_local = J['lu' + s].matrix_local @ Matrix.Rotation(math.radians(-62), 4, 'X'); J['ld' + s].matrix_local = J['ld' + s].matrix_local @ Matrix.Rotation(math.radians(62), 4, 'X')
for n in sys.argv[1].split(','):
    k = n.split(':'); p, tg, f, W, H = V[k[0]]; co.location = p; co.rotation_euler = (Vector(tg) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cm.lens = f; r.resolution_x, r.resolution_y = W, H
    for x in fo.data.shape_keys.key_blocks[1:]: x.value = 1. if len(k) > 1 and x.name == k[1] else 0.
    r.filepath = f'/tmp/claude-0/s/266285049041/scratchpad/{n.replace(":", "_")}.png'; t = time.time(); bpy.ops.render.render(write_still=True); print(n, time.time() - t)
