"""python3 keep.py save|load <framesdir>: finished 60-frame pieces <-> small 10-bit files in ../store, so a lost machine costs little"""
import sys, os, glob, subprocess, json, numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); S = D + '/../store'; os.makedirs(S, exist_ok=True); F = sys.argv[2]
c = json.load(open(D + '/../audio/cues.json')); T = c['shots']; i = list(T); L = {k: round(((T[i[n + 1]] if n + 1 < len(i) else T[k] + c['title']) - T[k]) * 24) for n, k in enumerate(i)}
def ff(*a): subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-threads', '1', *a], check=True)
if sys.argv[1] == 'save':
    for d in sorted(glob.glob(F + '/*/')):
        k = os.path.basename(d[:-1]); n = L.get(k, 77)
        if os.path.exists(d + 'post.json'): open(f'{S}/{k}.json', 'w').write(open(d + 'post.json').read())
        for a in range(0, n, 60):
            m = min(60, n - a); o = f'{S}/{k}_{a:04d}.mkv'; P = [f'{d}{a + j:04d}.png' for j in range(m)]
            if os.path.exists(o) or not all(map(os.path.exists, P)): continue
            ff('-start_number', str(a), '-framerate', '24', '-i', d + '%04d.png', '-frames:v', str(m), '-c:v', 'libx264', '-preset', 'medium', '-crf', '9', '-pix_fmt', 'yuv444p10le', o + '.tmp.mkv'); os.replace(o + '.tmp.mkv', o); print('kept', k, a, os.path.getsize(o) // 1024, 'KB', flush=True)
else:
    for o in sorted(glob.glob(S + '/*_????.mkv')):
        k, a = os.path.basename(o)[:-4].rsplit('_', 1); d = f'{F}/{k}/'; os.makedirs(d, exist_ok=True)
        if not os.path.exists(d + a + '.png'): ff('-i', o, '-start_number', str(int(a)), '-pix_fmt', 'rgb48be', d + '%04d.png'); print('loaded', k, a)
        if os.path.exists(f'{S}/{k}.json') and not os.path.exists(d + 'post.json'): open(d + 'post.json', 'w').write(open(f'{S}/{k}.json').read())
