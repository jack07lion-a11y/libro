import numpy as np, preview as pv, rider as R, bpy, cv2, face, coat, os
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'; pv.reset(); pv.studio(False); q = dict(shirt=(.8, .8, .75), robe=(.35, .03, .04), tunic=(.03, .045, .09), sash=(.12, .02, .03), pants=(.03, .045, .09), boot=(.30, .14, .06), hands=(.5, .3, .2), head=(.5, .3, .2))
for k, c in q.items():
    d = np.load(f'{R.C}/r_{k}.npz'); v = d['v']; v = v @ R.HF[:3, :3].T + R.HF[:3, 3] if k == 'head' else v; m = pv.flat(k, c, .6); pv.mesh(k, v, d['f'], m)
    if k == 'boot': pv.mesh(k, v * [1, -1, 1], d['f'][:, ::-1], m)
d = np.load(f'{R.C}/horse_md.npz'); pv.mesh('ho', d['v'], d['f'], pv.flat('ho', (.2, .08, .04), .6)); I = []
for l, t, z in (((3.6, 4.4, 2.0), (.15, 0, 1.75), 100), ((-.1, 5.5, 1.8), (.1, 0, 1.75), 100), ((2.2, .9, 2.2), (.12, 0, 2.05), 90)): pv.cam(l, t, z); pv.render(O + 'f.jpg', 700, 900, 12); I.append(cv2.imread(O + 'f.jpg'))
cv2.imwrite(O + 'rider.jpg', np.hstack(I))
