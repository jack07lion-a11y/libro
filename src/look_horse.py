import sys, numpy as np, preview as pv, bpy, cv2, rig, time
from coat import Horse
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'; t0 = time.time()
pv.reset(); pv.studio(); h = Horse(sys.argv[1], int(sys.argv[2])); h.update(rig.portrait(), .3); print('T built', time.time() - t0)
bpy.context.scene.cycles_curves.shape = 'RIBBONS'
from view import VW; VW['head'] = ((2.6, 2.3, 1.95), (.98, 0, 1.86), 88)
for k in sys.argv[3].split(','):
    pv.cam(*VW[k]); pv.render(O + f'lk_{k}.jpg', 1000, 1000, 32, 6); print('T', k, time.time() - t0)
