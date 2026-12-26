"""The model library: every sculpted body of the film in small files.  ../library/<group>.lib  <->  ../cache
python3 library.py pack | unpack | check      (after unpack all film scripts and export_lib.py work at once, nothing is re-sculpted)
Positions are kept to 20 micrometres, skin weights to 1/65535, everything else exactly."""
import sys, os, io, json, lzma, glob, numpy as np
from multiprocessing import Pool
D = os.path.dirname(os.path.abspath(__file__)); C, L = D + '/../cache', D + '/../library'
GROUPS = {'Temur_shoh': 'r_*.npz', 'Temur_yosh': 'x_T*.npz clk_T*.npy', 'Ot_shohona': 'horse_md.npz horse_lo.npz', 'Otlar': 'x_horse.npz', 'Navkarlar_quvgin': 'x_r?.npz', 'Navkarlar_piyoda_sardor': 'x_f?.npz x_c0.npz x_head.npz', 'Navkarlar_lashkar': 'x_u?.npz', 'Plash': 'cloak_loop.npy', 'Osmon_naqsh': 'sky.hdr back.hdr *.png'}
def files(g): return sorted({f for p in GROUPS[g].split() for f in glob.glob(f'{C}/{p}')})
Q = 2e-5
def enc(a, name):
    """-> (meta, bytes): quantise, difference along the first axis, split into byte planes"""
    m = dict(s=a.shape, t=a.dtype.str, k='raw'); key = name.split('/')[-1]
    if a.dtype.kind == 'f' and a.size > 3000 and np.isfinite(a).all():
        lo, hi = float(a.min()), float(a.max())
        if key.startswith('W') or key.endswith('_W'):
            if lo >= 0 and hi <= 1.0001: m['k'] = 'w'; a = np.round(a * 65535).astype(np.int32)
        elif max(-lo, hi) < 60: m['k'] = 'p'; a = np.round(a / Q).astype(np.int32)
    if a.dtype.kind in 'iu' and a.size > 3000 and a.dtype.itemsize >= 4:
        m['k'] = m['k'] if m['k'] != 'raw' else 'i'; a = a.astype(np.int64); d = a.copy(); d[1:] -= a[:-1]; assert np.abs(d).max() < 2 ** 30; d = ((d << 1) ^ (d >> 63)).astype(np.uint32); d = np.moveaxis(d.reshape(d.shape[0], -1), 0, 1).copy(); return m, d.view(np.uint8).reshape(-1, 4).T.tobytes()
    return m, a.tobytes()
def dec(m, b):
    s, t = tuple(m['s']), np.dtype(m['t'])
    if m['k'] == 'raw': return np.frombuffer(b, t).reshape(s).copy()
    d = np.frombuffer(b, np.uint8).reshape(4, -1).T.copy().view(np.uint32).reshape(-1, s[0]).astype(np.int64); d = (d >> 1) ^ -(d & 1); a = np.cumsum(d, 1).T.reshape(s)
    return (a / 65535. if m['k'] == 'w' else a * Q if m['k'] == 'p' else a).astype(t)
def read(f):
    if f.endswith('.npz'): z = np.load(f, allow_pickle=False); return {k: z[k] for k in z.files}
    return {'': np.load(f)} if f.endswith('.npy') else {'': np.frombuffer(open(f, 'rb').read(), np.uint8)}
def pack(g):
    H, B = [], []
    for f in files(g):
        for k, a in read(f).items(): m, b = enc(a, f'{os.path.basename(f)}/{k}' if k else ''); m.update(f=os.path.basename(f), a=k, n=len(b)); H.append(m); B.append(b)
    h = json.dumps(H).encode(); o = lzma.compress(len(h).to_bytes(8, 'little') + h + b''.join(B), preset=6); os.makedirs(L, exist_ok=True); open(f'{L}/{g}.lib', 'wb').write(o); return g, len(o), sum(m['n'] for m in H)
def load(g):
    r = lzma.decompress(open(f'{L}/{g}.lib', 'rb').read()); n = int.from_bytes(r[:8], 'little'); p = 8 + n; F = {}
    for m in json.loads(r[8:p]): F.setdefault(m['f'], {})[m['a']] = dec(m, r[p:p + m['n']]); p += m['n']
    return F
def unpack(g, C=C):
    os.makedirs(C, exist_ok=True)
    for f, A in load(g).items():
        if os.path.exists(f'{C}/{f}'): continue
        if f.endswith('.npz'): np.savez(f'{C}/{f}', **A)
        elif f.endswith('.npy'): np.save(f'{C}/{f}', A[''])
        else: open(f'{C}/{f}', 'wb').write(A[''].tobytes())
    return g
def check(g):
    e = 0.
    for f, A in load(g).items():
        for k, a in read(f'{C}/{f}').items(): b = A[k]; assert a.shape == b.shape and a.dtype == b.dtype, (f, k); e = max(e, float(np.abs(a.astype(float) - b.astype(float)).max()) if a.dtype.kind in 'fiub' and a.size else 0.); assert a.dtype.kind == 'f' or (a == b).all(), (f, k)
    return g, e
if __name__ == '__main__':
    with Pool(3) as p:
        for r in p.imap_unordered(dict(pack=pack, unpack=unpack, check=check)[sys.argv[1]], GROUPS): print(r, flush=True)
