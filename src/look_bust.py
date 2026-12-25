"""fast head/bust check in a studio: python3 look_bust.py"""
import numpy as np, preview as pv, cv2, dress, coat, cloth, sys
from look_all import pst
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'
pv.reset(); pv.studio(False); h = coat.Horse('lo', 20000); st = pst(); h.update(st, .3); st['blink'] = float(sys.argv[1]) if len(sys.argv) > 1 else 0.; r = dress.Rider(h); B, ch, hd, _ = r.mats(st); r.update(st, .3); r.cloak.hide_render = True; r.poke
c = (hd @ np.array([.02, 0, 2.40, 1]))[:3]; I = []
for l, z, tz in (((1.25, 1.75, 2.36), 150, 0), ((2.0, .9, 2.36), 150, 0), ((1.7, 2.5, 2.25), 105, -.16)): pv.cam(l, c + [0, 0, tz], z, 20); pv.render(O + 'b.png', 560, 640, 16, 4); I.append(cv2.imread(O + 'b.png'))
cv2.imwrite(O + 'bust.jpg', np.hstack(I)); print('T done')
