"""Storibord varaqlari: 4 kadrdan, izohi bilan; PDF, umumiy ko'rinish va ssenariy."""
from PIL import Image, ImageDraw, ImageFont
from kadrlar import SHOTS
import os
H_ = os.path.dirname(os.path.abspath(__file__)); K = H_+'/../storibord/kadrlar/'; O = H_+'/../storibord/'
D = '/usr/share/fonts/truetype/dejavu/DejaVuSans'; F = lambda s, b=False: ImageFont.truetype(D+('-Bold' if b else '')+'.ttf', s)
W, H, CW, CH = 1120, 630, 1160, 820; N = 4; mm = lambda s: f'{int(s)//60}:{int(s) % 60:02d}'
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
    g = Image.new('RGB', (CW*2+20, 90+CH*2), (24, 21, 26)); d = ImageDraw.Draw(g); d.text((30, 26), "TO'TI  ·  storibord", font=F(34, True), fill=(255, 205, 90)); d.text((CW*2-10, 34), f'{p+1} / {pg}', font=F(26), fill=(170, 165, 175), anchor='ra')
    for k, s in enumerate(SHOTS[p*N:p*N+N]):
        i = p*N+k; x = (k % 2)*CW+30; y = 90+(k//2)*CH; g.paste(Image.open(f'{K}{i+1:02d}.jpg').resize((W, H), 1), (x, y)); d.rectangle((x, y, x+76, y+50), fill=(0, 0, 0)); d.text((x+12, y+7), f'{i+1:02d}', font=F(32, True), fill=(255, 220, 80)); yy = y+H+12
        d.text((x, yy), s['title'], font=F(30, True), fill=(255, 255, 255)); d.text((x+W, yy+6), f"{s['act']}  ·  {mm(T[i][0])}–{mm(T[i][1])}  ·  {s['sec']} s", font=F(21), fill=(170, 165, 175), anchor='ra'); yy += 42; d.text((x, yy), 'Kamera: '+s['camn'], font=F(23), fill=(120, 205, 255)); yy += 34
        for l in wrap(d, s['note'], F(24), W): d.text((x, yy), l, font=F(24), fill=(224, 220, 226)); yy += 32
    g.save(f'{O}varaqlar/varaq_{p+1:02d}.jpg', quality=88); P.append(g)
P[0].save(O+'TUTI_storibord.pdf', save_all=True, append_images=P[1:], resolution=150, quality=86)
c, tw, th = 6, 480, 270; o = Image.new('RGB', (tw*c, th*((len(SHOTS)+c-1)//c)), (0, 0, 0)); d = ImageDraw.Draw(o)
for i in range(len(SHOTS)): x, y = i % c*tw, i//c*th; o.paste(Image.open(f'{K}{i+1:02d}.jpg').resize((tw-6, th-6), 1), (x+3, y+3)); d.rectangle((x+3, y+3, x+48, y+34), fill=(0, 0, 0)); d.text((x+9, y+6), f'{i+1:02d}', font=F(22, True), fill=(255, 220, 80))
o.save(O+'TUTI_umumiy.jpg', quality=88)
A = ["# TO'TI: ssenariy", '', "So'zsiz 2D film. Manba: Jaloliddin Rumiy, \"Masnaviy\", 1-daftar, \"To'ti va savdogar\" hikoyasi.", f"Hajmi: {len(SHOTS)} kadr, {mm(t)} daqiqa, 16:9.", '', "**Ma'nosi:** ovozi uchun sevilgan qush ovozi tufayli qafasda. Do'sti unga so'z bilan emas, ish bilan yo'l ko'rsatadi: \"o'lib ko'rsat, qutulasan\". Savdogar esa sevgi bilan egalikning farqini tushunadi.", '', "**O'zimiz qo'shgan narsa:** hikoyada to'ti salomini og'zaki aytadi. Film so'zsiz bo'lgani uchun salom o'rniga bitta yashil pat boradi. Yakunda savdogarning ochiq deraza oldida o'tirishi ham bizniki.", '', "**Ranglar:** uy oltin-jigarrang, Hindiston yashil, soxta o'lim sovuq ko'k-kulrang, uyg'onishda iliqlik qaytadi, ozodlik moviy osmon.", '', "**Tovush:** qafas simi, qadam, shamol, qushlar. Ikki \"o'lim\"da musiqa butunlay uziladi, to'ti uchganda birdan qaytadi.", '']
a = None
for i, s in enumerate(SHOTS):
    if s['act'] != a: a = s['act']; A += ['', '## '+a, '']
    A += [f"**{i+1:02d}. {s['title']}** ({mm(T[i][0])}–{mm(T[i][1])}). {s['note']} *Kamera: {s['camn']}.*", '']
open(O+'../SSENARIY.md', 'w').write('\n'.join(A)); print(len(SHOTS), t, pg)
