"""Tez tekshiruv: tagcharm sirg'alishi, sakrash, oyoq cho'zilishi, qo'l-tana tegishi"""
import sys, numpy as np, bpy; sys.path.insert(0, '.'); bpy.ops.wm.read_factory_settings(use_empty=True); import robot, pose, anim
from mathutils.bvhtree import BVHTree
Rb = robot.build(); anim.Rest = (Rb['rest'], Rb['par']); Q = anim.simulate(); W = [pose.solve(q, *anim.Rest) for q in Q]; n = len(W)
for sd in 'LR':
    st = [np.linalg.norm(W[i]['foot' + sd][:3, 3] - anim.foot(sd, i - 1)[0][:3, 3]) for i in range(n)]; print(sd, 'oyoq yetmagan', round(max(st), 3), 'kadr', int(np.argmax(st)) - 1)
    ex = [np.linalg.norm(W[i]['foot' + sd][:3, 3] - W[i]['thigh' + sd][:3, 3]) for i in range(n)]; print('  min/max uzunlik', round(min(ex), 2), round(max(ex), 2))
for j in ('head', 'handL', 'handR', 'footL', 'footR', 'torso', 'foreR', 'ant2'):
    X = np.array([w[j][:3, 3] for w in W]); a = np.linalg.norm(np.diff(X, 3, axis=0), axis=1); k = np.argsort(a)[-3:]; print(j, 'keskinlik', [(int(i), round(float(a[i]), 2)) for i in k])
def tree(o, M): me = bpy.data.objects[o].data; V = np.array([v.co[:] for v in me.vertices]); V = V @ M[:3, :3].T + M[:3, 3]; return BVHTree.FromPolygons(V.tolist(), [p.vertices[:] for p in me.polygons])
P = [('R_handR', 'handR', 'R_yuz', 'head'), ('R_handR', 'handR', 'R_head', 'head'), ('R_handR', 'handR', 'R_beret', 'beret'), ('R_f0bR', 'f0bR', 'R_beret', 'beret'), ('R_f0bR', 'f0bR', 'R_head', 'head'), ('R_foreR', 'foreR', 'R_torso', 'torso'), ('R_foreL', 'foreL', 'R_thighL', 'thighL'), ('R_foreR', 'foreR', 'R_thighR', 'thighR'), ('R_handL', 'handL', 'R_thighL', 'thighL'), ('R_handL', 'handL', 'R_shinL', 'shinL'), ('R_handR', 'handR', 'R_shinR', 'shinR'), ('R_bootL', 'footL', 'R_bootR', 'footR'), ('R_head', 'head', 'R_torso', 'torso'), ('R_yuz', 'head', 'R_torso', 'torso'), ('R_beret', 'beret', 'R_head', 'head'), ('R_yuz', 'head', 'R_bag', 'bag'), ('R_thighL', 'thighL', 'R_pelvis', 'pelvis')]
H = {}
for i in range(1, n - 1, 6):
    c = {}
    for a, ja, b, jb in P:
        for o, j in ((a, ja), (b, jb)): c.setdefault(o, None) or c.__setitem__(o, tree(o, W[i][j]))
        k = len(c[a].overlap(c[b]))
        if k: H.setdefault((a, b), []).append((i - 1, k))
for k, v in H.items(): print(k, v[:14], len(v))
