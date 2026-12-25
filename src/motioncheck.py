"""python3 motioncheck.py <shot> [first frame]: moves the shot without rendering and looks for jumps: a point whose acceleration spikes far above its own usual level"""
import sys, numpy as np, bpy, film, time
k = sys.argv[1]; n = film.count.N[k]; film.setup(k); Q = {}; S = {}
def grab():
    dg = None; o = {}
    for ob in bpy.data.objects:
        if ob.type == 'CAMERA' and ob is bpy.context.scene.camera: o['camera'] = np.array(ob.matrix_world.translation if 0 else ob.location)[None]
        if ob.type != 'MESH' or ob.name.startswith(('land', 'masonry', 'g.', 'rock', 'grit', 'macro', 'splash', 'moss', 'back', 'fog', 'log', 'floor', 'tree')) or len(ob.data.vertices) < 40 : continue
        if any(m and m.name.startswith('fire') for m in [s.material for s in ob.material_slots]): continue
        me = ob.data; i = np.linspace(0, len(me.vertices) - 1, 14).astype(int); M = np.array(ob.matrix_world if ob.parent is None else ob.parent.matrix_world @ ob.matrix_basis); v = np.array([me.vertices[int(j)].co for j in i]); o[ob.name] = v @ M[:3, :3].T + M[:3, 3]
    return o
F = []; t0 = time.time(); st = 1
for f in range(int(sys.argv[2]) if len(sys.argv) > 2 else 0, n, st):
    film.step(f / 24); F.append(grab())
    if time.time() - t0 > 240: break
bad = []
for name in F[0]:
    if not all(name in x for x in F): continue
    X = np.array([x[name] for x in F]); a = np.linalg.norm(np.diff(X, 2, axis=0), axis=2); m = np.median(a, axis=0) + .004; r = a / m; j = np.unravel_index(np.argmax(np.where(a > .05, r, 0)), a.shape)
    if a[j] > .05 and r[j] > 9: bad.append((round(float(r[j]), 1), round(float(a[j]), 3), name, int(j[0]) + 1 + (int(sys.argv[2]) if len(sys.argv) > 2 else 0)))
bad.sort(reverse=True); print('CHECK', k, 'frames', len(F), 'objects', len(F[0]), 'jumps', len(bad), bad[:8])
