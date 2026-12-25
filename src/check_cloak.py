"""which solid vertices stick out through the cloak: python3 check_cloak.py [step]"""
import numpy as np, sys, rig, anim, cloth, dress, coat, preview as pv, os, env
from scipy.spatial import cKDTree
from sdf import norm
def through(X, P):
    G = X.reshape(cloth.NV, cloth.NU, 3); n = norm(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))).reshape(-1, 3); k = 40 * cloth.NU + cloth.NU // 2; n = n if n[k] @ np.array([-1, 0, .6]) > 0 else -n
    d, i = cKDTree(X).query(P, distance_upper_bound=.05); ok = np.isfinite(d); i = np.where(ok, i, 0); q = P - X[i]; s = (q * n[i]).sum(1); lat = np.linalg.norm(q - n[i] * s[:, None], axis=1); return ok & (s > .001) & (lat < .011) & (i > 3 * cloth.NU) & (i % cloth.NU > 1) & (i % cloth.NU < cloth.NU - 2)
if __name__ == '__main__':
    pv.reset(); H = coat.Horse('lo', 2000); H.update(anim.state(0), 0); R = dress.Rider(H); L = np.load(f'{env.sky.C}/cloak_loop.npy'); tot = {}
    for f in range(0, 144, int(sys.argv[1]) if len(sys.argv) > 1 else 12):
        t = f / 24; st = anim.state(t); H.update(st, t); R.update(st, t, L[f]); 
        for o in [a[0] for a in R.tack + R.parts + R.br] + [H.o]:
            if o is None or o.name == 'reins': continue
            p = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', p); p = p.reshape(-1, 3).astype(float); m = through(L[f].astype(float), p)
            if m.any(): tot.setdefault(o.name, []).append((f, int(m.sum()), p[m].mean(0).round(3).tolist()))
    for k, v in tot.items(): print('POKE', k, v[:12])
    print('done', len(tot))
