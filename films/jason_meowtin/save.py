"""python3 save.py jason|cat out.blend : rigged character as an ordinary Blender file, after testing every face shape and finger"""
import sys; from kit import *; from mathutils import Quaternion
bpy.ops.wm.read_factory_settings(use_empty=True); m = __import__('jason' if sys.argv[1] == 'jason' else 'meowtin'); O = m.build(); arm, face = O['arm'], O['face']; kb = face.data.shape_keys.key_blocks
def pts(): bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); return {o.name: np.array([v.co for v in o.evaluated_get(dg).data.vertices]) for o in bpy.data.objects if o.type == 'MESH'}
R0 = pts(); dead, bad = [], []
for k in ARKIT:
    kb[k].value = 1; q = pts(); kb[k].value = 0; d = max(np.abs(q[n] - R0[n]).max() for n in q); (dead.append(k) if d < 1e-4 else None); (bad.append(k) if not np.isfinite(d) or d > .25 else None)
print('SHAPES', len(ARKIT), 'no effect:', dead, 'broken:', bad); still = []
for p in arm.pose.bones: p.rotation_mode = 'QUATERNION'
for p in arm.pose.bones:
    p.rotation_quaternion = Quaternion((1, 0, 0), .5); q = pts(); p.rotation_quaternion = Quaternion(); (still.append(p.name) if max(np.abs(q[n] - R0[n]).max() for n in q) < 1e-4 else None)
print('BONES', len(arm.pose.bones), 'move nothing:', still); bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[2]), compress=True); print('SAVED', os.path.getsize(sys.argv[2]) / 1e6)
