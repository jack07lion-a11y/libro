import sys, numpy as np, preview as pv, horse as H, rig, bpy, cv2
O = '/tmp/claude-0/s/256761200258/scratchpad/w/'
VW = dict(face=((2.55, 1.0, 1.85), (1.04, .06, 1.84), 100), side=((.15, 7.2, 1.35), (.15, 0, 1.12), 90), q=((5.2, 4.6, 1.6), (.1, 0, 1.12), 85), head=((2.45, 1.9, 1.95), (1.15, 0, 1.83), 95), back=((-5.2, 4.2, 1.6), (0, 0, 1.12), 85))
if __name__ == '__main__':
    d = np.load(f'../cache/horse_{sys.argv[1]}.npz'); st = getattr(rig, sys.argv[2])(); P = rig.pose(st); print(st['reach'])
    pv.reset(); pv.studio(); pv.mesh('h', rig.skin(d['v'], d['W'], P), d['f'], pv.flat('clay', (.42, .25, .16), .45)); e = pv.flat('eye', (.01, .008, .006), .05)
    for c in H.eye_centers():
        c = P[rig.IX['head']] @ np.r_[c, 1]; bpy.ops.mesh.primitive_uv_sphere_add(radius=H.EYE_R, location=c[:3], segments=48, ring_count=24); bpy.context.object.data.materials.append(e)
    I = []
    for k in ('side', 'q', 'head', 'face'):
        pv.cam(*VW[k]); pv.render(O + 'v.jpg', 760, 760, 12); I.append(cv2.imread(O + 'v.jpg'))
    cv2.imwrite(O + f'v_{sys.argv[2]}.jpg', np.vstack([np.hstack(I[:2]), np.hstack(I[2:])]))
