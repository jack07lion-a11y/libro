"""Topshirish sahifasi:  python3 page.py  (out/page/: index.html + bo'laklar)"""
import subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); O = H+'/out'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '158', '-i', O+'/buloq_web.mp4', '-frames:v', '1', '-vf', 'scale=1280:-1', '-q:v', '3', O+'/poster.jpg'], check=True)
subprocess.run([sys.executable, H+'/../../src/page/build.py', O+'/buloq_web.mp4', O+'/buloq_360p.mp4', O+'/poster.jpg', O+'/page', 'buloq1-'], check=True)
s = open(O+'/page/index.html').read()
for a, b in (('<title>Amir Temur</title>', '<title>Buloq</title>'),
             ("Dark cinematic 3D film Amir Temur, the ant legend, in Uzbek. The page plays a small preview at once and has one button that downloads the original 2K film, showing progress from 0 to 100 percent and resuming after an interruption.",
              "Buloq is a wordless 2D cartoon about animals who bring water back to their valley. The page plays a small preview and has one button that downloads the Full HD film, with progress from 0 to 100 percent."),
             ('<h1>Amir Temur</h1>', '<h1>Buloq</h1>'),
             ('Chumoli rivoyati.', 'So‘zsiz multfilm.'), ('2560×1440', '1920×1080'), ('Amir_Temur_2K.mp4', 'Buloq_1080p.mp4'), ("'temur-film'", "'buloq-film'")):
    assert a in s, a; s = s.replace(a, b)
open(O+'/page/index.html', 'w').write(s)
