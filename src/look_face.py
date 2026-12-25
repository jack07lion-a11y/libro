import numpy as np, face, preview as pv, coat, bpy, cv2, sys
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'
v, f = face.build().mesh(face.LO, face.HI, .0011, half=True); print('T', len(v))
pv.reset(); pv.studio(False); pv.mesh('h', v, f, pv.flat('sk', (.50, .29, .19), .45, **{'Subsurface Weight': .3, 'Subsurface Scale': .01}))
e = pv.flat('e', (.02, .01, .005), .1); [setattr(o, 'location', c) for c in face.eyes() for o in [coat.ball('e', face.ER, e)]]
I = []
for l in ((.95, .0, .0), (.72, .62, .02), (.0, .95, .0), (.55, .10, .0)):
    pv.cam(l, (.03 if l[0] > .1 else -.01, 0, -.02) if l[0] != .55 else (.05, .0, -.01), 85 if l[0] != .55 else 90); pv.render(O + 'f.jpg', 560, 640, 16); I.append(cv2.imread(O + 'f.jpg'))
cv2.imwrite(O + 'face.jpg', np.hstack(I))
