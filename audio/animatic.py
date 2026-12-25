"""Timed storyboard with the film's sound, to judge the sound against the picture.   python3 animatic.py framedir[,framedir..] out.mp4"""
import sys, os, json, subprocess as sp, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../src'); import shots
c = json.load(open(H + '/cues.json')); T = c['shots']; W, HH, FPS = 960, 402, 24
FD = [d for d in sys.argv[1].split(',')]; ids = list(T); END = c['end']
def pic(s):
    for d in FD:
        if os.path.exists(f'{d}/{s}.jpg'): return cv2.resize(cv2.imread(f'{d}/{s}.jpg'), (W, HH), interpolation=cv2.INTER_AREA if d.endswith('fb') else cv2.INTER_CUBIC)
def text(img, s, size, y, a=1., serif=True, x=None, spacing=0):
    f = ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/LiberationSerif-{'Italic' if serif else 'Bold'}.ttf", size)
    m = Image.new('L', (W, HH)); d = ImageDraw.Draw(m); w = sum(d.textlength(ch, font=f) + spacing for ch in s) - spacing if spacing else d.textlength(s, font=f)
    X = (W - w) / 2 if x is None else x
    if spacing:
        for ch in s: d.text((X, y), ch, font=f, fill=255); X += d.textlength(ch, font=f) + spacing
    else: d.text((X, y), s, font=f, fill=255)
    k = np.asarray(m, np.float32)[..., None] / 255 * a; return img * (1 - k) + np.array([190, 215, 235], np.float32) * k
P = {s: pic(s) for s in ids}; assert all(v is not None for v in P.values())
SAY = {s['id']: s['say'] for s in shots.SHOTS}
ff = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-', '-i', H + '/listen/5_film_ovozi_toliq.mp3', '-c:v', 'libx264', '-preset', 'fast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', sys.argv[2]], stdin=sp.PIPE)
for n in range(int(END * FPS)):
    t = n / FPS; img = np.zeros((HH, W, 3), np.float32)
    s = next((i for i in reversed(ids) if T[i] <= t), None)
    if s is None: img = text(img, "Rivoyat qilurlarki...", 25, 185, np.clip(min(t / .7, (2.4 - t) / .5), 0, 1))
    else:
        u = t - T[s]; L = next(q['sec'] for q in shots.SHOTS if q['id'] == s); z = 1.0 + .05 * u / L; dy = 0
        if s == 's18' and u < c['drop']: dy = -60 * (u / c['drop']) ** 2; z = 1.18
        if s == 's02' or s == 's05': dy = 2.5 * np.sin(u * 13); z += .02
        M = np.float32([[z, 0, W / 2 * (1 - z)], [0, z, HH / 2 * (1 - z) + dy]]); img = cv2.warpAffine(P[s], M, (W, HH), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        if s in c['flash']:
            q = u - c['flash'][s]; img *= .62 + (1.1 * np.exp(-q * 5) * (1 - .5 * (.08 < q < .14)) if q >= 0 else 0) + (.38 * (1 - np.exp(-max(q, 0) * 2)))
        if s == 's25' and u > .8: img *= max(0, 1 - (u - .8) / .15)
        if s == 's29':
            img *= np.clip((c['title'] - .2 - u) / .7, 0, 1)
            if u > c['title']: img = text(img, 'AMIR TEMUR', 52, 168, np.clip(min((u - c['title']) / .25, (8.9 - u) / .7), 0, 1), False, spacing=14)
        else: img = text(img, f'{int(s[1:])}', 17, 10, .55, x=14)
    ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
