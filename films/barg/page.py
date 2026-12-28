"""Topshirish sahifasi:  python3 page.py  (out/page/: index.html + bo'laklar)"""
import subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); O = H+'/out'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '282', '-i', O+'/oxirgi_yaproq_1080p.mp4', '-frames:v', '1', '-vf', 'scale=1280:-1', '-q:v', '3', O+'/poster.jpg'], check=True)
subprocess.run([sys.executable, H+'/../../src/page/build.py', O+'/oxirgi_yaproq_1080p.mp4', O+'/oxirgi_yaproq_360p.mp4', O+'/poster.jpg', O+'/page', 'barg1-'], check=True)
s = open(O+'/page/index.html').read()
for a, b in (('<title>Amir Temur</title>', '<title>Oxirgi yaproq</title>'),
             ("Dark cinematic 3D film Amir Temur, the ant legend, in Uzbek. The page plays a small preview at once and has one button that downloads the original 2K film, showing progress from 0 to 100 percent and resuming after an interruption.",
              "Oxirgi yaproq is a wordless 2D cartoon based on O. Henry's The Last Leaf. The page plays a small preview and has one button that downloads the Full HD film, with progress from 0 to 100 percent."),
             ('<h1>Amir Temur</h1>', '<h1>Oxirgi yaproq</h1>'),
             ('Chumoli rivoyati.', 'So‘zsiz multfilm, O. Henry asosida.'), ('2560×1440', '1920×1080'), ('Amir_Temur_2K.mp4', 'Oxirgi_yaproq_1080p.mp4'), ("'temur-film'", "'barg-film'")):
    assert a in s, a; s = s.replace(a, b)
open(O+'/page/index.html', 'w').write(s)
