"""python3 src/page2d/build.py granata Granata "Granata qanday ishlaydi" "Granata F-1" "an F-1 grenade" key_ : 4 MiB parts + index.html -> films/<nom>/out/site"""
import sys, os, json, shutil, hashlib
nom, name, title, h1, about, key = sys.argv[1:7]; D = os.path.dirname(os.path.abspath(__file__)); F = f'{D}/../../films/{nom}'; O = F+'/out'; out = O+'/site'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
d = open(f'{O}/{name}_1080p.mp4', 'rb').read(); P = []
for i, o in enumerate(range(0, len(d), 4 << 20)):
    p = d[o:o + (4 << 20)]; n = f'p{i:02d}.' + ('bin' if i else 'mp4'); open(f'{out}/{n}', 'wb').write(p); P.append([n, len(p), hashlib.sha256(p).hexdigest()])
shutil.copy(O+'/prev360.mp4', out + '/preview_360.mp4'); shutil.copy(O+'/poster.jpg', out + '/poster.jpg'); shutil.copy(f'{O}/{name}_muqova.jpg', out + '/cover.jpg'); h = open(D + '/template.html').read().replace('__CAP__', open(F + '/podpis.txt').read().strip())
for k, v in (('__PARTS__', json.dumps(P)), ('__KEY__', key), ('__FILE__', name+'_1080p.mp4'), ('__MB__', str(round(len(d) / 1e6))), ('__TITLE__', title), ('__H1__', h1), ('__ABOUT__', about), ('__NAME__', name)): h = h.replace(k, v)
open(out + '/index.html', 'w').write(h); print(len(P), 'parts', len(d))
