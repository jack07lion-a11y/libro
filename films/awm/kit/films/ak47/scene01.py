"""Birinchi kadr: ustaxona, lampa ostida AK-47. 3840x2160."""
import sys, os, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gun import *
W, H = 3840, 2160; S, OX, OY = 3.95, 162, 330
B = Art(5, u=4); r = B.rng; BI = '#0c1420'
LX, LY = 1920, 330
# --- devor: guash taxtalar
B.raw(f'<rect width="{W}" height="{H}" fill="#1c3340"/>')
y = 0; i = 0
while y < 1500:
    h = 168+r.uniform(-8, 8); c = ['#23414d', '#1f3a47', '#264753', '#213d49'][i % 4]; B.fill(rect(-10, y, W+10, y+h), c)
    for _ in range(34):
        a = r.uniform(-100, W); L = r.uniform(120, 640); yy = y+r.uniform(14, h-12)
        B.stroke(np.c_[np.linspace(a, a+L, 30), yy+4*np.sin(np.linspace(0, 5, 30)+a)], r.uniform(.6, 3), r.choice(['#1a323e', '#2e5360', '#2a4c58', '#183039']), op=r.uniform(.35, .8))
    B.stroke(f'M -20 {y+3} L {W+20} {y+3}', 2.6, '#0f212b', 1, 1); B.stroke(f'M -20 {y+13} L {W+20} {y+13}', 1.4, '#3a6470', 1, 1, op=.7)
    for _ in range(2):
        x = r.uniform(100, W-100); B.stroke(f'M {x} {y+4} L {x} {y+h}', 1.7, '#0f212b', 1, 1); B.fill(circ(x-26, y+40, 7), '#0f212b'); B.fill(circ(x+26, y+40, 7), '#0f212b')
    y += h; i += 1
# yorug'lik hovuzi (qatlamli, mo'yqalamdek qirrali)
for rx, ry, c, o in ((1980, 1120, '#5f7a5a', .30), (1560, 900, '#a58a4c', .30), (1130, 680, '#dba04e', .32), (720, 450, '#ffcf7a', .33)):
    B.raw(f'<ellipse cx="{LX}" cy="850" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#b60)"/>')
# --- chizma qog'oz (chap)
def bp():
    g = rotate(rect(170, 90, 1010, 560), -3); B.raw('<g opacity=".9" filter="url(#b14)">'); B.fill(translate(g, 16, 26), '#08131a', .7); B.end()
    B.fill(g, '#2a628e'); B.clip(g); B.fill(rotate(rect(170, 90, 1010, 560), -3).difference(translate(g, 0, -40)), '#1f4e76'); B.raw('<g transform="rotate(-3 590 325)">')
    for x in range(190, 1010, 40): B.stroke(f'M {x} 90 L {x} 560', .5, '#5d95bd', 1, 1, op=.45)
    for yy in range(110, 560, 40): B.stroke(f'M 170 {yy} L 1010 {yy}', .5, '#5d95bd', 1, 1, op=.45)
    ch = '#d8ecf5'
    # patron kesimi
    for d in ('M 250 274 L 262 274 L 262 376 L 250 376 L 250 274', 'M 262 288 L 274 274 L 520 284 L 560 301 L 620 301 L 620 349 L 560 349 L 520 366 L 274 376 L 262 362', 'M 620 300 Q 720 304 770 325 Q 720 346 620 350', 'M 646 303 Q 652 325 646 347'): B.stroke(d, 1.25, ch, .8, .8, wob=1.5)
    B.stroke('M 225 325 L 795 325', .6, ch, 1, 1, extra='stroke-dasharray="30 10 6 10"'); 
    B.stroke('M 250 420 L 770 420', .8, ch, .8, .8); B.stroke('M 250 392 L 250 432', .8, ch, .8, .8); B.stroke('M 770 340 L 770 432', .8, ch, .8, .8)
    for a in ('M 250 420 L 268 412', 'M 250 420 L 268 428', 'M 770 420 L 752 412', 'M 770 420 L 752 428'): B.stroke(a, .9, ch, .8, .8)
    B.stroke(np.array(circ(885, 325, 52).exterior.coords), 1.1, ch, .8, .8); B.stroke(np.array(circ(885, 325, 19).exterior.coords), .9, ch, .8, .8); B.stroke('M 820 325 L 950 325', .5, ch, 1, 1); B.stroke('M 885 258 L 885 392', .5, ch, 1, 1)
    B.raw(f'<text x="250" y="190" font-family="DejaVu Sans Mono" font-weight="bold" font-size="50" fill="{ch}" letter-spacing="6">7,62 × 39</text><text x="445" y="470" font-family="DejaVu Sans Mono" font-size="34" fill="{ch}">56 мм</text>'); B.end()
    B.fill(shape('M 150 80 L 420 60 L 200 600 L 150 600'), '#8fc3df', .13); B.end(); B.ink(g, 1.5, '#0d2438')
    for x, yy in ((215, 152), (965, 112), (232, 552), (985, 512)): B.fill(circ(x+5, yy+9, 15), '#08131a', .6); B.fill(circ(x, yy, 15), '#c6352a'); B.fill(circ(x-4, yy-5, 5), '#ffb39a'); B.ink(circ(x, yy, 15), .9, BI)
B.raw('<g transform="translate(-20 -34) scale(.9)">'); bp(); B.end()
# --- asboblar (o'ng)
T = dict(deep='#141f2b', shadow='#263746', base='#3f5666', light='#6e8b98', spec='#c4dbdc'); TW = dict(deep='#4a2115', shadow='#6d3520', base='#965030', light='#c47c47', spec='#eab475')
def tool(gs):
    u = unary_union([g for g, _ in gs]); B.raw('<g filter="url(#b14)">'); B.fill(translate(u, 18, 34), '#08131a', .6); B.end()
    for g, p in gs: B.cel(g, p, 5, 9, dx=7); B.ink(g, 1.7, BI)
rail = rect(2760, 128, 3700, 176, 8); tool([(rail, TW)]); B.clip(rail); B.scuffs(rail, 40, '#5d2c1a', (60, 200), .8, .7); B.end()
for x in (2870, 3060, 3250, 3430, 3590): B.fill(rect(x-6, 150, x+6, 196, 5), '#101a24')
B2 = 0
tool([(rect(2848, 236, 2892, 530, 16), TW), (shape('M 2800 190 L 2920 190 Q 2952 196 2960 226 L 2918 250 L 2800 254 L 2790 222', 6), T)])
wr = unary_union([rect(3042, 260, 3078, 480, 4), circ(3060, 232, 48), circ(3060, 508, 44)]).difference(shape('M 3040 170 L 3080 170 L 3076 232 L 3044 232')).difference(circ(3060, 508, 20)); tool([(soft(wr, 5), T)])
tool([(rect(3243, 330, 3257, 545, 3), T), (shape('M 3226 196 Q 3250 184 3274 196 L 3280 290 L 3264 334 L 3236 334 L 3220 290', 5), dict(deep='#5a1512', shadow='#86231c', base='#b93a2a', light='#e2694a', spec='#ffb08a'))])
tool([(shape('M 3414 300 L 3446 300 L 3440 555 L 3420 555', 3), T), (rect(3408, 192, 3452, 304, 16), TW)]); 
for k in range(9): B.stroke(f'M 3418 {322+k*24} L 3442 {312+k*24}', .8, BI, .5, .5)
pl_ = unary_union([shape('M 3548 330 Q 3540 420 3556 540 L 3578 540 L 3588 340', 5), shape('M 3632 330 Q 3640 420 3624 540 L 3602 540 L 3592 340', 5)]); tool([(shape('M 3566 192 L 3614 192 L 3624 344 L 3556 344', 6), T), (pl_, dict(deep='#0e3b3a', shadow='#17585a', base='#2a8482', light='#5bb9ad', spec='#bff0df'))]); B.fill(circ(3590, 318, 17), T['light']); B.ink(circ(3590, 318, 17), 1.1, BI)
B.raw('<rect x="2700" y="60" width="1140" height="560" fill="#12242f" opacity=".28" filter="url(#b60)"/>')
# --- lampa nuri
cone = B.grad([(0, '#ffe7a6', .62), (.45, '#ffd27c', .22), (1, '#ffc45e', 0)], 0, 250, 0, 1700, user=True)
B.raw(f'<path d="M 1700 262 L 2140 262 L 3150 1700 L 690 1700 Z" fill="{cone}" filter="url(#b30)"/>')
# --- lampa
GR = dict(deep='#0b2b27', shadow='#12463d', base='#1f6d59', light='#4aa581', spec='#d3f5cf')
B.stroke(f'M 1920 -20 L 1920 70', 4, BI, 1, 1); n = rect(1880, 40, 1960, 104, 12); B.cel(n, T, 6, 14, dx=12); B.ink(n, 1.8, BI)
B.raw('<ellipse cx="1920" cy="262" rx="222" ry="38" fill="#fff3c4"/>')
B.raw('<circle cx="1920" cy="268" r="230" fill="#ffe9a8" opacity=".55" filter="url(#b60)"/>')
sh = shape('M 1874 96 L 1966 96 Q 1990 146 2080 180 Q 2140 205 2150 262 Q 1920 224 1690 262 Q 1700 205 1760 180 Q 1850 146 1874 96', 6); B.cel(sh, GR, 0, 0); B.clip(sh)
B.fill(shape('M 1960 90 Q 1985 150 2040 190 Q 2080 215 2090 280 L 2200 280 L 2200 90'), GR['shadow']); B.fill(shape('M 1992 120 Q 2020 170 2090 196 Q 2125 215 2130 280 L 2200 280 L 2200 90'), GR['deep']); B.fill(shape('M 1880 96 L 1898 96 Q 1880 160 1800 196 Q 1760 215 1748 262 L 1712 262 Q 1720 210 1790 180 Q 1868 150 1880 96'), GR['light']); B.stroke('M 1880 128 Q 1862 162 1800 186', 3, GR['spec']); B.stroke('M 1764 208 Q 1746 222 1738 240', 2.4, GR['spec']); B.end(); B.ink(sh, 2.4, BI)
B.stroke('M 1696 260 Q 1920 224 2144 260', 2.6, '#fff6d2', .4, .4)
bl = shape('M 1886 240 L 1954 240 Q 1978 268 1962 296 Q 1944 322 1920 322 Q 1896 322 1878 296 Q 1862 268 1886 240', 3); B.fill(bl, '#fffbe6'); B.fill(bl.difference(translate(bl, -8, -10)), '#ffe08f'); B.ink(bl, 1.3, '#b0702a')
B.raw('<circle cx="1920" cy="288" r="120" fill="#fff4c9" opacity=".6" filter="url(#b30)"/>')
# --- dastgoh (stol)
BY = 1470; FY = 1905
bw = ['#a4683c', '#995e35', '#ab7042', '#935831']
B.raw(f'<rect x="0" y="{BY-70}" width="{W}" height="90" fill="#0c1a22" opacity=".55" filter="url(#b30)"/>')
rows = [BY, 1540, 1635, 1760, FY]
for k in range(4):
    B.fill(rect(-10, rows[k], W+10, rows[k+1]), bw[k])
    for _ in range(44):
        a = r.uniform(-300, W); L = r.uniform(180, 900); yy = r.uniform(rows[k]+8, rows[k+1]-6); xs = np.linspace(a, a+L, 40)
        B.stroke(np.c_[xs, yy+(3+k)*np.sin(xs*.006+k*2)], r.uniform(.6, 1.6+k*.6), r.choice(['#7a4426', '#7f4829', '#c48650', '#8a5230']), op=r.uniform(.4, .85))
    B.stroke(f'M -20 {rows[k]+1} L {W+20} {rows[k]+1}', 1.6+k*.4, '#3e1d14', 1, 1); B.stroke(f'M -20 {rows[k]+9+k} L {W+20} {rows[k]+9+k}', 1+k*.3, '#d79a5f', 1, 1, op=.75)
for x, yy, a, b in ((980, 1700, 60, 17), (2900, 1585, 44, 11), (3480, 1832, 70, 21)):
    for f in (1, .68, .36): B.fill(ell(x, yy, a*f, b*f), '#6a371f' if f != .68 else '#8d532f')
B.raw(f'<ellipse cx="{LX}" cy="1640" rx="1450" ry="190" fill="#ffd486" opacity=".42" filter="url(#b60)"/>')
B.raw(f'<rect x="0" y="{BY}" width="{W}" height="{FY-BY}" fill="{B.grad([(0,"#0b1722",.72),(.2,"#0b1722",.2),(.5,"#0b1722",0),(.8,"#0b1722",.2),(1,"#0b1722",.76)],0,0,1,0)}"/>')
B.fill(rect(-10, FY, W+10, H+10), '#4c2618'); B.fill(rect(-10, FY, W+10, FY+30), '#d8965a'); B.fill(rect(-10, FY+30, W+10, FY+56), '#7c4326')
for _ in range(70):
    a = r.uniform(-300, W); L = r.uniform(200, 900); B.stroke(f'M {a} {(q:=r.uniform(FY+70,H))} Q {a+L/2} {q+r.uniform(-12,12)} {a+L} {q}', r.uniform(1, 3.4), r.choice(['#38190f', '#5f321f', '#341710']), op=.8)
B.stroke(f'M -20 {FY} L {W+20} {FY}', 2.2, '#3e1d14', 1, 1); B.stroke(f'M -20 {FY+56} L {W+20} {FY+56}', 2.6, '#260f0a', 1, 1)
for x in (420, 3420): B.fill(circ(x, 2040, 30), '#1f1512'); B.fill(circ(x, 2036, 26), '#7e8791'); B.fill(circ(x-7, 2028, 9), '#d2dbde'); B.ink(circ(x, 2036, 27), 1.7, BI); B.stroke(f'M {x-17} 2046 L {x+17} 2026', 1.8, BI, .6, .6)
B.raw(f'<rect x="0" y="{FY}" width="{W}" height="{H-FY}" fill="{B.grad([(0,"#080d16",.0),(1,"#080d16",.72)])}"/>')
# --- qurol soyalari
A, P = gun(); sil = unary_union([p.buffer(.3) for p in P.values()]); T0 = f'translate({OX} {OY}) scale({S})'
B.raw(f'<g transform="translate({OX-20} {OY+150}) scale({S*1.012} {S})" filter="url(#b5)"><path d="{dpath(sil)}" fill="#1b2426" opacity=".50" clip-path="url(#wall)"/></g>')
B.defs.append(f'<clipPath id="wall"><rect x="-100" y="-200" width="1200" height="{(BY-OY-150)/S+200:.1f}"/></clipPath>')
B.raw('<g filter="url(#b14)" fill="#2a100b">'+''.join(f'<ellipse cx="{x}" cy="{yy}" rx="{a}" ry="{b}" opacity="{o}"/>' for x, yy, a, b, o in ((1950, 1672, 1500, 34, .5), (1660, 1650, 330, 40, .72), (2540, 1668, 170, 26, .4)))+'</g>')
# --- tayanch ustunlar (qurol ostida)
def post(x, top, base, tilt=0):
    B.raw('<g filter="url(#b14)">'); B.fill(ell(x+10, base+14, 190, 30), '#220c08', .75); B.end()
    c = rect(x-32, top+30, x+32, base-26); f = shape(f'M {x-150} {base-34} Q {x-150} {base-52} {x-120} {base-54} L {x+120} {base-54} Q {x+150} {base-52} {x+150} {base-34} L {x+158} {base+8} L {x-158} {base+8}', 6); y_ = shape(f'M {x-92} {top-46} L {x-62} {top-46} Q {x-54} {top+4} {x} {top+6} Q {x+54} {top+4} {x+62} {top-46} L {x+92} {top-46} Q {x+92} {top+52} {x+32} {top+66} L {x-32} {top+66} Q {x-92} {top+52} {x-92} {top-46}', 5); y_ = rotate(y_, tilt, origin=(x, top))
    PW = dict(deep='#2c1420', shadow='#4a2226', base='#74382c', light='#a55a3a', spec='#e8a068')
    for g in (c, f, y_):
        B.cel(g, PW, 6, 0, dx=0); B.fill(g.difference(translate(g, -22, 0)), PW['shadow']); B.fill(g.difference(translate(g, -9, -7)), PW['deep']); B.clip(g)
        for _ in range(9): xx = r.uniform(x-150, x+150); B.stroke(f'M {xx} {base-r.uniform(10,40)} L {xx+90} {base-r.uniform(10,40)}', .9, PW['deep'], op=.5)
        B.end(); B.ink(g, 2, '#1b0a0d')
    B.stroke(f'M {x-20} {top+90} L {x-20} {base-90}', 1.8, PW['spec']); B.stroke(f'M {x-110} {base-44} L {x+60} {base-44}', 1.6, PW['spec'])
u2 = lambda x, y: (OX+x*S, OY+y*S)
post(u2(292, 0)[0], u2(0, 134)[1], 1640); post(u2(742, 0)[0], u2(0, 196)[1], 1640, 25)
# --- qurol
B.defs += A.defs; B.raw(f'<g transform="{T0}">'); B.fill(sil, INK); B.ink; B.raw(f'<path d="{dpath(sil)}" fill="none" stroke="{INK}" stroke-width="2.1" stroke-linejoin="round"/>'); B.o += A.o; B.end()
# --- old plan buyumlar: patronlar, moydon
BR = dict(deep='#6b3a12', shadow='#a8681c', base='#dfa236', light='#ffd56b', spec='#fffbe0'); CU = dict(deep='#5b2013', shadow='#94401f', base='#cf6c38', light='#f6a267', spec='#ffe6c8')
def round_(x, y, k=1.0, rot=0):
    s = lambda d, q=2: rotate(translate(sscale(shape(d, q), k, k, origin=(0, 0)), x, y), rot, origin=(x, y))
    case = s('M -30 -14 L -27 -20 L -31 -26 L -26 -176 L -19 -206 L -19 -236 L 19 -236 L 19 -206 L 26 -176 L 31 -26 L 27 -20 L 30 -14', 1); rim = s('M -32 0 L -32 -13 L 32 -13 L 32 0'); bul = s('M -17 -232 Q -17 -290 0 -326 Q 17 -290 17 -232', 1); u = unary_union([case, rim, bul])
    B.raw('<g filter="url(#b14)">'); B.fill(ell(x+16, y+4, 62*k, 15*k) if not rot else translate(u, 6, 30), '#220c08', .75); B.end()
    for g, p in ((bul, CU), (case, BR), (rim, BR)):
        B.cel(g, p, 0, 0); B.clip(g); w = lambda a, b: rotate(translate(sscale(box(a, -340, b, 5), k, k, origin=(0, 0)), x, y), rot, origin=(x, y))
        B.fill(w(-60, -17), p['shadow']); B.fill(w(-13, 1), p['light']); B.fill(w(-9, -4), p['spec']); B.fill(w(12, 60), p['shadow']); B.fill(w(21, 60), p['deep']); B.end(); B.ink(g, 1.7, '#2c1109')
round_(2200, 1716, .86); round_(2290, 1742, .9); round_(2384, 1720, .87); round_(2820, 1838, .93, -83)
# moydon
OR = dict(deep='#5a1512', shadow='#8d251c', base='#c83f2b', light='#f07a4e', spec='#ffd3ad'); ox, oy = 560, 1790
body = shape(f'M {ox-120} {oy} L {ox-120} {oy-170} Q {ox-116} {oy-222} {ox-30} {oy-262} L {ox+30} {oy-262} Q {ox+116} {oy-222} {ox+120} {oy-170} L {ox+120} {oy}', 10); B.raw('<g filter="url(#b14)">'); B.fill(ell(ox-20, oy+4, 200, 28), '#220c08', .8); B.end()
hn = LineString(pts(f'M {ox-108} {oy-176} C {ox-236} {oy-220} {ox-236} {oy-30} {ox-112} {oy-48}')).buffer(12); B.cel(hn, T, 5, 9); B.ink(hn, 1.7, BI)
sp = shape(f'M {ox-16} {oy-290} Q {ox+30} {oy-380} {ox+196} {oy-452} L {ox+204} {oy-438} Q {ox+70} {oy-360} {ox+22} {oy-288}', 2); B.cel(sp, T, 6, 8); B.ink(sp, 1.7, BI)
B.cel(body, OR, 0, 0); B.clip(body); B.fill(rect(ox+48, oy-280, ox+140, oy+5), OR['light']); B.fill(rect(ox-130, oy-280, ox-52, oy+5), OR['shadow']); B.fill(rect(ox-130, oy-280, ox-92, oy+5), OR['deep']); B.stroke(f'M {ox+84} {oy-180} L {ox+84} {oy-60}', 4, OR['spec']); B.fill(rect(ox-130, oy-26, ox+130, oy+5), OR['deep']); B.fill(rect(ox-130, oy-142, ox+130, oy-56), '#f0dcae'); B.fill(rect(ox-130, oy-142, ox-60, oy-56), '#b9925f'); B.end()
B.raw(f'<g transform="translate({ox} {oy-98})">'); dr = shape('M 0 -34 Q 26 0 0 26 Q -26 0 0 -34', 2); B.fill(dr, '#c83f2b'); B.ink(dr, 1.2, BI); B.end(); B.ink(body, 2.3, '#2a0a0a'); nk = rect(ox-36, oy-296, ox+36, oy-254, 7); B.cel(nk, T, 7, 14, dx=9); B.ink(nk, 1.8, BI)
# chang zarralari
B.raw('<g filter="url(#b2)">'+''.join(f'<circle cx="{(yy:=r.uniform(330,1500))*0+LX+r.uniform(-1,1)*(220+(yy-262)*.7):.0f}" cy="{yy:.0f}" r="{r.uniform(2,6.5):.1f}" fill="#fff0bf" opacity="{r.uniform(.25,.8):.2f}"/>' for _ in range(60))+'</g>')
B.raw(f'<rect width="{W}" height="{H}" fill="{B.grad([(0,"#050a14",0),(.55,"#050a14",0),(1,"#050a14",.72)],radial=(LX,1040,2350))}"/>')
F = ''.join(f'<filter id="b{k}" x="-40%" y="-60%" width="180%" height="220%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="{k}"/></filter>' for k in (2, 5, 14, 30, 60))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); open(out+'/s01.svg', 'w').write(svg(W, H, B.defs, B.o, F))
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.setContent('<style>*{{margin:0}}</style><img src=\"data:image/svg+xml;base64,'+require('fs').readFileSync('{out}/s01.svg').toString('base64')+'\">');await p.waitForTimeout(1500);await p.screenshot({{path:'{out}/raw.png'}});await b.close()}})()"
subprocess.run(['node', '-e', js], check=True)
# qog'oz donasi va yumshoq nur
from PIL import Image, ImageFilter
im = Image.open(out+'/raw.png').convert('RGB'); a = np.asarray(im).astype(np.float32)/255
gl = np.asarray(im.resize((W//4, H//4)).filter(ImageFilter.GaussianBlur(16)).resize((W, H), 3)).astype(np.float32)/255; gl = np.clip(gl-.55, 0, 1)*.55
a = 1-(1-a)*(1-gl); rg = np.random.default_rng(3); n = rg.normal(0, 1, (H, W)).astype(np.float32); m = np.asarray(Image.fromarray(rg.normal(128, 40, (H//3, W//3)).clip(0, 255).astype(np.uint8)).resize((W, H), 3)).astype(np.float32)/255-.5
a += ((n*.011)+m*.035)[..., None]*(.5+a); Image.fromarray((a.clip(0, 1)*255).astype(np.uint8)).save(out+'/kadr01.png')
Image.open(out+'/kadr01.png').resize((1920, 1080), 1).save(out+'/prev.png')
