import sys, numpy as np, bpy, preview as pv, army, time, cv2
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'; t0 = time.time(); pv.reset(); pv.studio(); s = bpy.context.scene; s.cycles_curves.shape = 'RIBBONS'; P = army.place
for i, k in enumerate(('r0', 'r4', 'r6', 'r7')): army.mount(i * 2, P(1.5 - 0 * i, 4.5 - 3.0 * i, .0, .12 * (i - 1)), 10 + i, k)
print('T', time.time() - t0); pv.cam((9, 11, 2.2), (0.6, 0, 1.25), 44); pv.render(O + 'ar1.png', 1100, 560, 14, 4); print('T', time.time() - t0)
bpy.data.batch_remove([o for o in bpy.data.objects if o.type in ('MESH', 'CURVES') and o.name[:2] != 'fl' or o.type == 'CAMERA'])
for i, k in enumerate(('f0', 'f1', 'f2', 'f3', 'f4', 'f5', 'c0')): army.soldier(k, P(0, 3.6 - 1.2 * i, 0, .5), 30 + i)
pv.cam((8, 3, 1.5), (0, 0, 1.05), 40); pv.render(O + 'ar2.png', 1100, 420, 14, 4); print('T', time.time() - t0); cv2.imwrite(O + 'ar.jpg', np.vstack([cv2.imread(O + 'ar1.png'), cv2.imread(O + 'ar2.png')]))
