"""python3 t2.py : yuborilgan rasm bilan solishtirish"""
import sys; sys.argv = ['', 'none']; V0 = None
src = open('t1.py').read().split("J = R['J']")[0]; exec(src)
import pose
P = pose.ref_pose(); pose.show(P, R)
for k, v in P['mouth'].items(): R['face'].data.shape_keys.key_blocks[k].value = v
w.node_tree.nodes['Background'].inputs[0].default_value = (.045, .08, .09, 1)
for o in list(bpy.data.objects):
    if o.type == 'LIGHT': bpy.data.objects.remove(o)
area((-7, -8, 9), (0, 0, 4), 1500, 3, (1, .9, .72)); area((7, 4, 7), (0, 0, 5), 900, 3, (1, .85, .6)); area((6, -8, 3), (0, 0, 4), 150, 6, (.7, .9, 1))
p, tg = Vector((0, -26, 5.0)), Vector((0, 0, 4.05)); co.location = p; co.rotation_euler = (tg - p).to_track_quat('-Z', 'Y').to_euler(); cm.lens = 118; r.resolution_x = r.resolution_y = 900; c.samples = 20; r.filepath = '/tmp/claude-0/s/266285049041/scratchpad/ref.png'; bpy.ops.render.render(write_still=True)
