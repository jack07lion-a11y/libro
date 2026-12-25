"""Compose storyboard pages.  python3 sheets.py <framesdir> <outdir>"""
import sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from shots import SHOTS, ACTS
D, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True)
F = os.environ.get('FDIR', '/usr/share/fonts/truetype/dejavu'); fn = lambda n, s: ImageFont.truetype(os.path.join(F, n), s); B, R_, I = os.environ.get('FN', 'DejaVuSans-Bold.ttf,DejaVuSans.ttf,../liberation/LiberationSerif-Italic.ttf').split(',')
W, H, M, G = 2400, 1700, 70, 50; CW = (W - 2 * M - G) // 2; CH = int(CW / 2.39); INK, DIM, GOLD, FIRE = (232, 226, 214), (150, 143, 132), (214, 168, 88), (240, 140, 70)
def wrap(d, t, f, w):
    L, c = [], ''
    for q in t.split():
        if d.textlength(c + ' ' + q, font=f) > w and c: L.append(c); c = q
        else: c = (c + ' ' + q).strip()
    return L + [c]
pages = [SHOTS[i:i + 4] for i in range(0, len(SHOTS), 4)]; files = []; tm = 0; T0 = []
for s in SHOTS: T0.append(tm); tm += s['sec']
clk = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'
for pi, pg in enumerate(pages):
    im = Image.new('RGB', (W, H), (14, 13, 13)); d = ImageDraw.Draw(im); d.text((M, 34), 'AMIR TEMUR  ·  CHUMOLI', font=fn(B, 34), fill=GOLD); t = f'Storyboard  {pi + 1}/{len(pages)}'; f = fn(R_, 28); d.text((W - M - d.textlength(t, font=f), 38), t, font=f, fill=DIM)
    for q, s in enumerate(pg):
        x = M + (q % 2) * (CW + G); y = 100 + (q // 2) * 790; n = int(s['id'][1:]); im.paste(Image.open(f"{D}/{s['id']}.jpg").convert('RGB').resize((CW, CH), Image.LANCZOS), (x, y)); y += CH + 16; f = fn(B, 30); t = f"{n}. {s['name']}"; d.text((x, y), t, font=f, fill=INK); f2 = fn(R_, 24); t = f"{clk(T0[n - 1])}  ({s['sec']:g} s)"; d.text((x + CW - d.textlength(t, font=f2), y + 5), t, font=f2, fill=DIM); y += 44
        f = fn(R_, 24); d.text((x, y), f"{s['lens']} mm  ·  {s['cam']}", font=f, fill=GOLD); y += 36
        for l in wrap(d, s['act'], f, CW)[:3]: d.text((x, y), l, font=f, fill=INK); y += 32
        if s.get('say'):
            f = fn(I, 30)
            for l in wrap(d, s['say'], f, CW)[:3]: d.text((x, y + 4), l, font=f, fill=FIRE); y += 34
    p = f'{O}/storyboard_{pi + 1}.jpg'; im.save(p, quality=93); files.append(im)
files[0].save(f'{O}/storyboard.pdf', save_all=True, append_images=files[1:], resolution=200); print(len(pages), 'pages', 'total', tm, 's')
