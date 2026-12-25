"""python3 progress.py <framesdir>: how much of the film is rendered and how long remains"""
import sys, json, os, glob, time
D = os.path.dirname(os.path.abspath(__file__)); import count; L = count.N; F = sys.argv[1]; P = {k: glob.glob(f'{F}/{k}/????.png') for k in L}; done = sum(min(len(P[k]), L[k]) for k in L); tot = sum(L.values()); m = sorted(os.path.getmtime(p) for q in P.values() for p in q); now = time.time(); r = [t for t in m if t > now - 3600]
v = len(r) / max(min(3600, now - (r[0] if r else now)), 1); print(f'{done}/{tot} kadr = {100 * done / tot:.1f} %', f'| {3600 * v:.0f} kadr/soat | qoldi {(tot - done) / v / 3600:.1f} soat' if v else '', '| tayyor:', ' '.join(k for k in L if len(P[k]) >= L[k]))
