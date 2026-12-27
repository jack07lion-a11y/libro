"""Puts a track.json on Jason or Meowtin as ordinary Blender keyframes.
from mocap import apply; apply(O['arm'], O['face'], 'track.json')      python3 mocap.py jason|cat track.json out.blend [still.png]"""
import sys, json; from kit import *
from mathutils import Quaternion
import warnings
def apply(arm, face, path, fps=24, gain=None, smooth=.05, body=True):
    from scipy.ndimage import gaussian_filter1d
    D = json.load(open(path)); F = D['frames']; T = np.array([f['t'] for f in F]); gain = dict({'mouthSmile': 1.1, 'browInnerUp': 1.2, 'browOuterUp': 1.2, 'browDown': .8, 'noseSneer': 2., 'eyeBlink': 1.25, 'jawOpen': 1.15}, **(gain or {})); n = max(1, int(round(T[-1] * fps)) + 1); t = np.arange(n) / fps; sig = smooth * fps
    def res(get, dim):                                                    # fill the gaps, move to the film's frame rate, calm the jitter
        k = [i for i, f in enumerate(F) if get(f) is not None]
        if not k: return None
        A = np.array([get(F[i]) for i in k], float).reshape(len(k), dim); q = np.stack([np.interp(t, T[k], A[:, j]) for j in range(dim)], 1); return gaussian_filter1d(q, sig, axis=0) if n > 3 else q
    kb = face.data.shape_keys.key_blocks
    for s in ARKIT:
        v = res(lambda f: f['shapes'].get(s) if 'shapes' in f else None, 1)
        if v is None: continue
        if n > 24: b0 = np.percentile(v, 5); v = np.clip((v - b0) / (1 - b0 + 1e-6), 0, 1)       # this person's own resting face counts as zero
        g = gain.get(s.replace(L, '').replace(R, ''), 1.)
        for i in range(n): kb[s].value = float(np.clip(v[i, 0] * g, 0, 1.3)); kb[s].keyframe_insert('value', frame=i + 1)
    B = arm.data.bones; rest = {b.name: b.matrix_local.to_quaternion() for b in B}; C = np.array([[1., 0, 0], [0, 0, 1], [0, -1, 0]])       # tracker (x right, y down, z away) -> Blender
    head = res(lambda f: np.ravel(f['head']) if 'head' in f else None, 9); bd = res(lambda f: np.ravel(f['body']) if 'body' in f else None, 99); vis = res(lambda f: f.get('vis'), 33)
    hands = {sd: res(lambda f: np.ravel(f['hands'][f['side'].index(sd)]) if sd in f.get('side', []) else None, 63) for sd in ('.L', '.R')}; G = np.array([[1., 0, 0], [0, 0, -1], [0, 1, 0]])                    # face matrix (x right, y up, z to camera) -> Blender
    from mathutils import Matrix
    def key(b, q, parentq, i): p = arm.pose.bones[b]; r = rest[b]; p.rotation_quaternion = r.inverted() @ parentq.inverted() @ q @ r; p.keyframe_insert('rotation_quaternion', frame=i + 1)
    for c in [c for p in arm.pose.bones for c in p.constraints if c.type == 'IK']: c.influence = 0
    for i in range(n):
        I = Quaternion(); W = {}; P = None if bd is None or not body else bd[i].reshape(33, 3) @ C.T
        if P is not None:
            s = P[11] - P[12]; up = (P[11] + P[12] - P[23] - P[24]); x = norm(s); z = norm(up - (up @ x) * x) if vis[i, 23:25].min() > .4 else norm(np.array([0, 0, 1.]) - x[2] * x); q = Matrix(np.c_[x, np.cross(z, x), z].tolist()).to_quaternion(); q3 = I.slerp(q, 1 / 3); q6 = I.slerp(q, 2 / 3); key('hips', q3, I, i); key('spine', q6, q3, i); key('chest', q, q6, i); W['chest'] = q
        ch = W.get('chest', I)
        if head is not None: q = Matrix((G @ np.linalg.qr(head[i].reshape(3, 3))[0] @ np.diag(np.sign(np.diag(np.linalg.qr(head[i].reshape(3, 3))[1]))) @ G.T).tolist()).to_quaternion(); key('neck', ch.slerp(q, .4), ch, i); key('head', q, ch.slerp(q, .4), i)
        if P is None: continue
        for sd, a in (('.L', (11, 13, 15, 19)), ('.R', (12, 14, 16, 20))):
            if vis[i, a[1]] < .5: continue
            pq = ch
            for b, j, k in (('upper_arm', a[0], a[1]), ('forearm', a[1], a[2])):
                if vis[i, k] < .35: break
                d = Vector(norm(P[k] - P[j]).tolist()); r = pq @ (B[b + sd].tail_local - B[b + sd].head_local).normalized(); q = r.rotation_difference(d) @ pq; key(b + sd, q, pq, i); pq = q
            H = hands[sd]
            if H is None: continue
            h = H[i].reshape(21, 3) @ C.T; g = 1 if sd == '.L' else -1; ax = Vector((0, 1, 0))
            for nm, m in (('thumb', 1), ('index', 5), ('middle', 9), ('ring', 13), ('pinky', 17)):
                if f'{nm}_01{sd}' not in B: continue
                ch_ = [h[0]] + [h[m + e] for e in range(4)]; sg = [norm(ch_[e + 1] - ch_[e]) for e in range(4)]
                for e in range(3): an = float(np.arccos(np.clip(sg[e] @ sg[e + 1], -1, 1))); p = arm.pose.bones[f'{nm}_{e+1:02d}{sd}']; r = rest[p.name]; p.rotation_quaternion = r.inverted() @ Quaternion(ax, g * an * (.5 if nm == 'thumb' else .85)) @ r; p.keyframe_insert('rotation_quaternion', frame=i + 1)
        for sd, a in (('.L', (23, 25, 27)), ('.R', (24, 26, 28))):
            if vis[i, a[2]] < .6: continue
            pq = I.slerp(ch, 1 / 3)
            for b, j, k in (('thigh', a[0], a[1]), ('shin', a[1], a[2])): d = Vector(norm(P[k] - P[j]).tolist()); r = pq @ (B[b + sd].tail_local - B[b + sd].head_local).normalized(); q = r.rotation_difference(d) @ pq; key(b + sd, q, pq, i); pq = q
    S = bpy.context.scene; S.frame_start, S.frame_end, S.render.fps = 1, n, fps; return n
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); m = __import__('jason' if sys.argv[1] == 'jason' else 'meowtin'); O = m.build(); print('keyed', apply(O['arm'], O['face'], sys.argv[2]))
    if len(sys.argv) > 4: import studio as look; look.studio(640, 640, 12); bpy.context.scene.frame_set(1); look.cam((0, -4.6, m.HC[2] * .85), (0, 0, m.HC[2] * .75), 85); bpy.context.scene.render.filepath = sys.argv[4]; bpy.ops.render.render(write_still=True)
    if sys.argv[3] != '-': bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[3]), compress=True)
