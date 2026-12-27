"""python3 sahifa.py film.mp4 preview.mp4 poster.jpg outdir key : delivery page (same engine as src/page)"""
import sys, os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); subprocess.check_call([sys.executable, D + '/../../src/page/build.py', *sys.argv[1:6]]); f = sys.argv[4] + '/index.html'; h = open(f).read()
R = [('<title>Amir Temur</title>', '<title>Tanga portlashi</title>'), ('Dark cinematic 3D film Amir Temur, the ant legend, in Uzbek.', 'Short vertical visual effects video: a coin is thrown into a small bucket, the bucket shakes and thousands of coins burst out and cover the floor.'), ('original 2K film', 'original 1080p video'),
     ('family=Cormorant:wght@600&family=Commissioner:wght@400;600', 'family=Sofia+Sans+Condensed:wght@800&family=Commissioner:wght@400;600'), ('--bg:#130e0d;--ink:#f1e8de;--dim:#b3a398;--tile:#3fc1bb;--deep:#0c3b3d', '--bg:#1d1b19;--ink:#f4f2ee;--dim:#b9b3ab;--deep:#6d1217'), ('background:#137f7e', 'background:#c2222b'),
     ('width:100%;max-height:78vh;aspect-ratio:16/9;background:#000', 'height:min(80vh,177.78vw);max-width:100%;aspect-ratio:9/16;margin:auto;background:#000'), ('600 clamp(38px,8vw,52px)/1.05 Cormorant,Georgia,serif', '800 clamp(38px,9vw,52px)/1.05 "Sofia Sans Condensed",Impact,sans-serif'), ('max-width:1000px', 'max-width:620px'),
     ('<h1>Amir Temur</h1>', '<h1>Tanga portlashi</h1>'), ('Chumoli rivoyati. Yuqorida', 'Yuqorida'), ('2560×1440', '1080×1920'), ('Amir_Temur_2K.mp4', 'Tanga_portlashi_1080p.mp4'), ("'temur-film'", "'tanga-film'")]
for a, b in R: assert a in h, a; h = h.replace(a, b)
open(f, 'w').write(h)
