"""Numbers before pictures: foot sliding, popping joints, bodies below ground or inside the gong."""
import film as F; from core import *
import critter as cr
class C(cr.Critter):
    def build(s, h): s.parts()
    def fur(s, N): pass
    def head_bits(s): pass
    def face0(s): pass
K, M = C(cr.KID), C(cr.MOM)
for c, fn, sh in ((K, F.kid, [k for k, _ in F.SHOTS if k != 'C']), (M, F.mom, 'LM')):
    for k in sh:
        d = dict(F.SHOTS)[k]; T = np.arange(0, d, 1 / 48); P = {b: [] for b in ('head', 'chest', 'hips', 'haL', 'haR', 'ftL', 'ftR', 'ear1L')}; A = {b: [] for b in P}
        for t in T:
            m = c.joints(fn(k, t))
            for b in P: P[b].append((m[b] @ np.r_[c.J[b if b in c.J else b[:-1]] * [1, -1 if b[-1] == 'R' and b not in c.J else 1, 1], 1])[:3]); A[b].append(m[b][:3, :3] / np.linalg.norm(m[b][:3, 0]))
        o = []
        for b in P:
            p = np.array(P[b]); v = np.diff(p, axis=0) * 48; a = np.linalg.norm(np.diff(v, axis=0), axis=1); R = np.array(A[b]); w = np.degrees(np.arccos(np.clip((np.einsum('nij,nij->n', R[1:], R[:-1]) - 1) / 2, -1, 1))); i, j = a.argmax(), w.argmax()
            if a[i] > 3.2: o.append(f'{b} jerk {a[i]:.1f}@{T[i+1]:.2f}')
            if w[j] > 24: o.append(f'{b} turn {w[j]:.0f}deg@{T[j]:.2f}')
            if b in ('ftL', 'ftR'):
                low = (p[1:, 2] < p[:, 2].min() + .02) & (p[:-1, 2] < p[:, 2].min() + .02) & (np.abs(v[:, 2]) < .15); s = np.linalg.norm(v[:, :2], axis=1) * low
                if s.max() > .25: o.append(f'{b} slide {s.max():.2f}@{T[s.argmax()]:.2f}')
        print(c.p['name'], k, '; '.join(o) or 'ok')
