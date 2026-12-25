import numpy as np, horse as H, preview as pv, bpy, cv2, rig, sys
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'
v, f = H.build().mesh((.66, 0, 1.38), (1.45, .30, 2.36), .0026, half=True); L = rig.laplacian(len(v), f)
for _ in range(5): v = v + .4 * (L @ v - v); v = v - .37 * (L @ v - v)
pv.reset(); pv.studio(False); pv.mesh('h', v, f, pv.flat('c', (.36, .2, .12), .42)); e = pv.flat('e', (.01, .008, .006), .05)
for c in H.eye_centers(): bpy.ops.mesh.primitive_uv_sphere_add(radius=H.EYE_R, location=c, segments=48, ring_count=24); bpy.context.object.data.materials.append(e)
I = []
for l in ((1.05, 3.0, 1.85), (2.7, 1.9, 1.95), (3.3, .55, 1.95)): pv.cam(l, (1.03, 0, 1.83), 92); pv.render(O + 'f.jpg', 660, 760, 14, 3); I.append(cv2.imread(O + 'f.jpg'))
cv2.imwrite(O + 'hh.jpg', np.hstack(I))
