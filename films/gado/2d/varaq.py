"""Storibord varaqlari: 4 kadrdan, izohi bilan; PDF, umumiy ko'rinish va ssenariy."""
from PIL import Image, ImageDraw, ImageFont
from sahna import SHOTS
import os
H_ = os.path.dirname(os.path.abspath(__file__)); K = H_+'/../storibord/kadrlar/'; O = H_+'/../storibord/'
D = '/usr/share/fonts/truetype/dejavu/DejaVuSans'; F = lambda s, b=False: ImageFont.truetype(D+('-Bold' if b else '')+'.ttf', s)
W, H, CW, CH = 1120, 630, 1160, 900; N = 4; mm = lambda s: f'{int(s)//60}:{int(s) % 60:02d}'
def wrap(d, t, f, w):
    o = ['']
    for x in t.split():
        n = (o[-1]+' '+x).strip()
        if d.textlength(n, font=f) <= w: o[-1] = n
        else: o.append(x)
    return o
T, t = [], 0
for s in SHOTS: T.append((t, t+s['sec'])); t += s['sec']
pg = (len(SHOTS)+N-1)//N; os.makedirs(O+'varaqlar', exist_ok=True); P = []
for p in range(pg):
    g = Image.new('RGB', (CW*2+20, 90+CH*2), (24, 21, 26)); d = ImageDraw.Draw(g); d.text((30, 26), "KULGU  ·  storibord", font=F(34, True), fill=(255, 205, 90)); d.text((CW*2-10, 34), f'{p+1} / {pg}', font=F(26), fill=(170, 165, 175), anchor='ra')
    for k, s in enumerate(SHOTS[p*N:p*N+N]):
        i = p*N+k; x = (k % 2)*CW+30; y = 90+(k//2)*CH; g.paste(Image.open(f'{K}{i+1:02d}.jpg').resize((W, H), 1), (x, y)); d.rectangle((x, y, x+76, y+50), fill=(0, 0, 0)); d.text((x+12, y+7), f'{i+1:02d}', font=F(32, True), fill=(255, 220, 80)); yy = y+H+12
        d.text((x, yy), s['title'], font=F(30, True), fill=(255, 255, 255)); d.text((x+W, yy+6), f"{s['act']}  ·  {mm(T[i][0])}–{mm(T[i][1])}  ·  {s['sec']} s", font=F(21), fill=(170, 165, 175), anchor='ra'); yy += 42; d.text((x, yy), 'Kamera: '+s['camn'], font=F(23), fill=(120, 205, 255)); s['his'] and d.text((x+W, yy), 'Yuzi: '+s['his'], font=F(23, True), fill=(255, 150, 130), anchor='ra'); yy += 34
        for l in wrap(d, s['note'], F(24), W): d.text((x, yy), l, font=F(24), fill=(224, 220, 226)); yy += 32
        for l in wrap(d, s['g'], F(24, True), W): d.text((x, yy), l, font=F(24, True), fill=(255, 214, 110)); yy += 32*bool(l)
        for l in wrap(d, 'Ichki ovoz: '+s['o'] if s['o'] else '', F(24), W): d.text((x, yy), l, font=F(24), fill=(170, 230, 180)); yy += 32*bool(l)
    g.save(f'{O}varaqlar/varaq_{p+1:02d}.jpg', quality=88); P.append(g)
P[0].save(O+'KULGU_storibord.pdf', save_all=True, append_images=P[1:], resolution=150, quality=86)
c, tw, th = 6, 480, 270; o = Image.new('RGB', (tw*c, th*((len(SHOTS)+c-1)//c)), (0, 0, 0)); d = ImageDraw.Draw(o)
for i in range(len(SHOTS)): x, y = i % c*tw, i//c*th; o.paste(Image.open(f'{K}{i+1:02d}.jpg').resize((tw-6, th-6), 1), (x+3, y+3)); d.rectangle((x+3, y+3, x+48, y+34), fill=(0, 0, 0)); d.text((x+9, y+6), f'{i+1:02d}', font=F(22, True), fill=(255, 220, 80))
o.save(O+'KULGU_umumiy.jpg', quality=88)
A = ["# KULGU: storibord", '', "2D film, ovozli. Manba: Fariduddin Attor, \"Mantiqut-tayr\", gado va malika hikoyasi. To'liq ssenariy: `SSENARIY.md`.", f"Hajmi: {len(SHOTS)} kadr, {mm(t)} daqiqa, 16:9.", '', "**Qoida:** har yil uch qadam: yuz, xayol, haqiqat. Gadoning ko'zi bilan ko'rsatish juda qisqa, darrov yuziga yoki boshqa rakursga qaytamiz.", '', "**Qaytariqlar:** \"U kuldi\" (15) uch marta qaytadi: yuzsiz (57), to'liq kadrda haqiqat (80). \"Non tushdi\" (14) ikki marta: bo'sh qo'l (83), oxirgi non (89). \"To'y\" (32) va \"Haqiqat\" (33) bitta joylashuv.", '']
a = None
for i, s in enumerate(SHOTS):
    if s['act'] != a: a = s['act']; A += ['', '## '+a, '']
    A += [f"**{i+1:02d}. {s['title']}** ({mm(T[i][0])}–{mm(T[i][1])}). {s['note']} *Kamera: {s['camn']}.*"+(f" Yuzi: {s['his']}." if s['his'] else '')+(f" **{s['g']}**" if s['g'] else '')+(f" Ichki ovoz: \"{s['o']}\"" if s['o'] else ''), '']
open(O+'../STORIBORD.md', 'w').write('\n'.join(A)); print(len(SHOTS), t, pg)
