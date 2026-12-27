"""Robotni alohida .blend qilib saqlash: python3 export.py <papka>  -> Sayyoh_robot.blend (robot, suyak, 10 s harakat) va Sayyoh_robot_sahna.blend (muhit, nur, kamera bilan)"""
import sys, os; out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
import scene, bpy
sc, Rb, E, Q = scene.prepare(); scene.settings(sc, 1920, 10); sc.frame_start, sc.frame_end = 2137, 2239; sc.frame_set(2181)
for n, a in (('1 uygonish', 0), ('2 yurish', 1066), ('3 salom', 2137)): m = sc.timeline_markers.new(n, frame=a); m.camera = sc.camera
[i.pack() for i in bpy.data.images if i.source == 'FILE' and not i.packed_file]
bpy.ops.wm.save_as_mainfile(filepath=out + '/Sayyoh_robot_sahna.blend', compress=True)
c = Rb['coll']; c.asset_mark(); s = bpy.data.scenes.new('Sayyoh_robot'); s.collection.children.link(c); bpy.data.libraries.write(out + '/Sayyoh_robot.blend', {s}, fake_user=True, compress=True)
[print(f, round(os.path.getsize(f'{out}/{f}') / 1e6, 1), 'MB') for f in os.listdir(out)]
