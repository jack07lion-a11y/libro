"""python3 build.py film.mp4 preview.mp4 poster.jpg outdir key : 4 MiB parts + index.html"""
import sys, os, json, shutil, hashlib
full, prev, poster, out, key = sys.argv[1:6]; D = os.path.dirname(os.path.abspath(__file__)); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
d = open(full, 'rb').read(); P = []
S = 4 << 20
while any(d[o:o + 2] in (b'#!', b'MZ') for o in range(S, len(d), S)): S -= 4096   # bo'lak "dastur"ga o'xshab qolsa, chop etilmaydi
for i, o in enumerate(range(0, len(d), S)):
    p = d[o:o + S]; n = f'p{i:02d}.' + ('bin' if i else 'mp4'); open(f'{out}/{n}', 'wb').write(p); P.append([n, len(p), hashlib.sha256(p).hexdigest()])
shutil.copy(prev, out + '/preview_360.mp4'); shutil.copy(poster, out + '/poster.jpg'); h = open(D + '/template.html').read()
for k, v in (('__PARTS__', json.dumps(P)), ('__KEY__', key), ('__FILE__', 'Amir_Temur_2K.mp4'), ('__MB__', str(round(len(d) / 1e6)))): h = h.replace(k, v)
open(out + '/index.html', 'w').write(h); print(len(P), 'parts', len(d))
