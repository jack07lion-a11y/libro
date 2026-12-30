"""Borono: kirish multfilmi storibordi. python3 storyboard.py -> storibord.jpg + kadr/*.png"""
import math, random, os, subprocess
import numpy as np
from shapely.geometry import Polygon, LineString
from shapely.affinity import translate, scale, rotate
from shapely.ops import unary_union
from ink2d import *

W, H = 1280, 720
INK = '#161a26'

def pal(b, s, l): return dict(base=b, shadow=s, light=l, deep=s, spec=l)
SKIN = pal('#c98a5c', '#96583a', '#e8ae7c')
RED = pal('#b5413a', '#7c2630', '#dc6a50')
BLUE = pal('#31659c', '#1f3f6b', '#5a93c4')
WOOD = pal('#8a5a36', '#59361f', '#b27f4e')
IRON = pal('#5b6475', '#353b4c', '#8d98ab')
STONE = pal('#e3cda3', '#b3946c', '#f6e7c4')
ROOF = pal('#2f8c87', '#1c5a60', '#57bcae')
LEAF = pal('#5f9447', '#3b6434', '#8cbd5c')
JIR = pal('#77815a', '#4a5340', '#9ca874')
RAG = pal('#4a3340', '#2d1f2c', '#6b4a56')

def P(*p): return Polygon(p).buffer(0)
def limb(a, b, w0, w1):
    return unary_union([circ(*a, w0), circ(*b, w1)]).convex_hull
def D(a, g, p, w=1.4, **k):
    a.cel(g, p, top=k.get('top', 3), low=k.get('low', 7)); a.ink(g, w)
def flat(a, g, c, w=1.2):
    a.fill(g, c); 
    if w: a.ink(g, w)
def sky(a, stops): a.fill(rect(-50, -50, W+50, H+50), a.grad(stops))
def glow(a, x, y, r, c, op=1):
    g = a.grad([(0, c, op), (1, c, 0)], radial=(x, y, r)); a.fill(circ(x, y, r), g)
def ridge(a, y, amp, c, seed, w=1.0):
    r = random.Random(seed); xs = np.linspace(-40, W+40, 15)
    pts_ = [(x, y+r.uniform(-amp, amp)) for x in xs]
    g = P(*pts_, (W+40, H+40), (-40, H+40)); flat(a, g, c, w)
def cloud(a, x, y, s, c, op=1):
    g = unary_union([ell(x+dx*s, y+dy*s, rx*s, ry*s) for dx, dy, rx, ry in [(0,0,90,34),(60,-14,64,42),(-62,6,58,24),(130,8,70,24),(30,14,130,22)]])
    a.fill(g, c, op); a.fill(g.difference(translate(g, 0, 10*s)), '#ffffff', .18*op)
def stars(a, n, seed, ymax=500):
    r = random.Random(seed)
    for _ in range(n): a.fill(circ(r.uniform(0, W), r.uniform(0, ymax), r.uniform(.6, 2.2)), '#fff6da', r.uniform(.4, 1))
def sea(a, y, c1, c2, c3, seed=2):
    a.fill(rect(-40, y, W+40, H+40), a.grad([(0, c1), (1, c2)]))
    r = random.Random(seed)
    for i in range(110):
        t = r.random()**1.5; yy = y+8+t*(H-y); x = r.uniform(-60, W); L = 18+t*90
        a.stroke(f'M{x} {yy} Q{x+L/2} {yy-5-t*12} {x+L} {yy}', 1.2+t*2.4, c3, op=.8)

def tower(a, x, y, w, h, roof=ROOF, win=True):
    D(a, rect(x-w/2, y-h, x+w/2, y), STONE)
    D(a, shape(f'M{x-w*.72} {y-h} Q{x} {y-h-w*.25} {x} {y-h-w*1.25} Q{x} {y-h-w*.25} {x+w*.72} {y-h} Z'), roof)
    a.stroke(f'M{x} {y-h-w*1.25} L{x} {y-h-w*1.65}', 2)
    flat(a, P((x, y-h-w*1.65), (x+w*.6, y-h-w*1.5), (x, y-h-w*1.36)), '#d9a53c', .8)
    if win:
        for yy in np.arange(y-h+26, y-30, 46):
            flat(a, shape(f'M{x-7} {yy+22} L{x-7} {yy+6} Q{x} {yy-8} {x+7} {yy+6} L{x+7} {yy+22} Z'), '#5a3b4a', .8)
def house(a, x, y, w, h, roof=RED):
    D(a, rect(x, y-h, x+w, y), STONE)
    D(a, P((x-14, y-h), (x+w*.5, y-h-h*.62), (x+w+14, y-h)), roof)
    flat(a, shape(f'M{x+w*.4} {y} L{x+w*.4} {y-h*.45} Q{x+w*.5} {y-h*.62} {x+w*.6} {y-h*.45} L{x+w*.6} {y} Z'), '#6a4430')
    for dx in (.12, .72): flat(a, rect(x+w*dx, y-h*.72, x+w*(dx+.16), y-h*.45), '#40607a', .8)
def tree(a, x, y, s):
    D(a, limb((x, y), (x, y-60*s), 8*s, 5*s), WOOD, 1)
    D(a, unary_union([circ(x+dx*s, y+dy*s, r*s) for dx, dy, r in [(0,-95,38),(-30,-70,28),(30,-72,30),(8,-122,24)]]), LEAF, 1.2)

def man(a, x, y, s=1, tunic=BLUE, weapon=None, flip=1, helm=False):
    """Boron odami; y - oyoq uchi."""
    X = lambda v: x+v*s*flip
    q = lambda u, v: (X(u), y+v*s)
    for hip, knee, foot in [(q(-10,-70), q(-17,-36), q(-24,-4)), (q(10,-70), q(20,-38), q(22,-4))]:
        D(a, limb(hip, knee, 11*s, 8*s), RAG, 1); D(a, limb(knee, foot, 8*s, 6*s), WOOD, 1)
    D(a, shape(f'M{X(-24)} {y-128*s} Q{X(0)} {y-140*s} {X(24)} {y-128*s} L{X(19)} {y-92*s} L{X(30)} {y-55*s} Q{X(0)} {y-46*s} {X(-30)} {y-55*s} L{X(-19)} {y-92*s} Z'), tunic)
    D(a, rect(x-21*s, y-94*s, x+21*s, y-83*s), WOOD, 1)
    D(a, circ(*q(2,-156), 21*s), SKIN, 1.2)
    D(a, shape(f'M{X(-20)} {y-155*s} Q{X(-24)} {y-185*s} {X(4)} {y-182*s} Q{X(28)} {y-180*s} {X(23)} {y-162*s} Q{X(0)} {y-172*s} {X(-10)} {y-148*s} Z'), IRON if helm else pal('#2b2130','#1a1420','#4a3b50'), 1)
    if helm: flat(a, P(q(-4,-181), q(2,-204), q(10,-181)), '#d9a53c', .8)
    a.fill(circ(*q(12,-156), 2.6*s), INK); a.stroke([q(8,-164), q(18,-163)] and np.array([q(8,-164), q(18,-163)]), 2*s)
    if weapon == 'spear':
        a.stroke(np.array([q(34,0), q(44,-230)]), 6*s, '#6d4527', a=.8, b=.8)
        D(a, P(q(44,-262), q(53,-236), q(44,-222), q(36,-236)), IRON, 1)
        D(a, limb(q(16,-124), q(38,-110), 8*s, 6*s), SKIN, 1); D(a, circ(*q(39,-110), 8*s), SKIN, 1)
    else:
        for sh, el, hd in [(q(-16,-124), q(-30,-96), q(-22,-66)), (q(16,-124), q(32,-96), q(28,-66))]:
            D(a, limb(sh, el, 8*s, 6*s), tunic, 1); D(a, limb(el, hd, 6*s, 5*s), SKIN, 1)

def jir(a, x, y, s=1, flip=1, club=False, dark=None):
    """Jirkanch: bukri, uzun qo'lli, shoxli, sariq ko'zli (o'zimizning maxluq)."""
    X = lambda v: x+v*s*flip
    q = lambda u, v: (X(u), y+v*s)
    sk = dark or JIR
    for hip, knee, foot in [(q(-18,-62), q(-40,-36), q(-30,-4)), (q(8,-60), q(30,-38), q(18,-4))]:
        D(a, limb(hip, knee, 13*s, 8*s), sk, 1); D(a, limb(knee, foot, 8*s, 6*s), sk, 1)
        D(a, P(q((foot[0]-x)/s/flip-6,-10), q((foot[0]-x)/s/flip+22,0), q((foot[0]-x)/s/flip-8,0)), sk, 1)
    D(a, shape(f'M{X(-34)} {y-60*s} Q{X(-62)} {y-132*s} {X(-4)} {y-146*s} Q{X(36)} {y-140*s} {X(36)} {y-110*s} Q{X(14)} {y-90*s} {X(14)} {y-56*s} Z'), sk)
    D(a, shape(f'M{X(-32)} {y-76*s} L{X(14)} {y-78*s} L{X(22)} {y-44*s} L{X(8)} {y-54*s} L{X(-4)} {y-38*s} L{X(-18)} {y-54*s} L{X(-36)} {y-42*s} Z'), RAG, 1)
    for i in range(3): flat(a, P(q(-44+i*14,-112-i*12), q(-56+i*16,-142-i*11), q(-32+i*14,-125-i*11)), '#cfc3a0', .8)
    D(a, shape(f'M{X(14)} {y-132*s} Q{X(34)} {y-166*s} {X(62)} {y-138*s} L{X(80)} {y-118*s} Q{X(62)} {y-96*s} {X(34)} {y-102*s} Q{X(14)} {y-108*s} {X(14)} {y-132*s} Z'), sk)
    D(a, P(q(22,-142), q(-12,-168), q(32,-154)), sk, 1)
    D(a, shape(f'M{X(34)} {y-154*s} Q{X(36)} {y-186*s} {X(64)} {y-186*s} Q{X(46)} {y-176*s} {X(48)} {y-152*s} Z'), pal('#d8cca6','#9d906e','#f2e8c6'), 1)
    a.stroke(np.array([q(40,-138), q(64,-131)]), 4*s)
    a.fill(circ(*q(54,-128), 4.6*s), '#ffd23a'); a.fill(circ(*q(55,-128), 1.6*s), INK)
    flat(a, P(q(50,-111), q(76,-116), q(64,-105)), '#3a1c24', .8)
    for t in (58, 68): flat(a, P(q(t,-113), q(t+3,-121), q(t+6,-113)), '#f2e8c6', .5)
    D(a, limb(q(14,-118), q(42,-70), 12*s, 8*s), sk, 1); D(a, limb(q(42,-70), q(56,-30), 8*s, 9*s), sk, 1)
    for d in (-9, 2, 12): a.stroke(np.array([q(56+d*.5,-28), q(60+d,-12)]), 4*s, '#d8cca6', a=.9, b=.1)
    if club:
        D(a, limb(q(54,-36), q(96,-150), 5*s, 15*s), WOOD, 1)
        for u, v in ((100,-156), (86,-140), (104,-134)): flat(a, P(q(u,v), q(u+16,v-10), q(u+4,v+8)), '#8d98ab', .7)

def saucer(a, x, y, s, ang=0, fire=False):
    R = lambda g: rotate(g, ang, origin=(x, y))
    if fire:
        for k, c, o in ((1, '#ff7a2a', .75), (.62, '#ffc04a', .9), (.3, '#fff2b0', 1)):
            a.fill(R(shape(f'M{x-90*s*k} {y} Q{x-30*s} {y-230*s*k} {x+20*s} {y-390*s*k} Q{x+40*s} {y-210*s*k} {x+90*s*k} {y} Z')), c, o)
    D(a, R(ell(x, y, 110*s, 34*s)), IRON)
    D(a, R(shape(f'M{x-46*s} {y-24*s} Q{x} {y-100*s} {x+46*s} {y-24*s} Q{x} {y-10*s} {x-46*s} {y-24*s} Z')), pal('#6fbf7a','#3c7a5c','#b4ee9c'))
    for i in (-2,-1,0,1,2): a.fill(R(circ(x+i*38*s, y+10*s-abs(i)*3*s, 6*s)), '#c7ff6a')

def ship(a, x, y, s, sail='#7c2630'):
    D(a, shape(f'M{x-120*s} {y-44*s} Q{x-100*s} {y+18*s} {x-40*s} {y+20*s} L{x+80*s} {y+14*s} Q{x+120*s} {y-6*s} {x+146*s} {y-70*s} L{x+100*s} {y-34*s} L{x-90*s} {y-30*s} Z'), pal('#3d2c33','#231a22','#5d444a'))
    for mx, h in ((-40, 190), (40, 160)):
        a.stroke(f'M{x+mx*s} {y-30*s} L{x+mx*s} {y-h*s}', 6*s, '#2a1c20', a=.9, b=.9)
        g = shape(f'M{x+(mx-44)*s} {y-(h-12)*s} Q{x+(mx+18)*s} {y-(h-40)*s} {x+(mx+46)*s} {y-(h-16)*s} Q{x+(mx+66)*s} {y-(h-80)*s} {x+(mx+40)*s} {y-52*s} L{x+(mx+10)*s} {y-64*s} L{x+(mx-6)*s} {y-48*s} L{x+(mx-42)*s} {y-60*s} Q{x+(mx-20)*s} {y-(h-70)*s} {x+(mx-44)*s} {y-(h-12)*s} Z')
        D(a, g, pal(sail, '#491a28', '#a8403c'), 1.2)

# ---------------- kadrlar ----------------
def k1(a):  # dunyo xaritasi
    sky(a, [(0, '#0c1230'), (1, '#27305c')]); stars(a, 170, 1, H)
    glow(a, 640, 360, 440, '#6fb6e8', .5); globe = circ(640, 360, 310)
    a.fill(globe, a.grad([(0, '#3f9bc4'), (1, '#174a78')])); a.clip(globe)
    b = shape('M350 270 Q420 150 540 180 Q640 130 660 230 Q720 300 640 360 Q660 460 560 500 Q480 580 420 500 Q320 450 360 370 Q300 320 350 270 Z', 8)
    D(a, b, pal('#7fae52','#54803f','#b3d374'), 2)
    for u,v,r in ((470,260,20),(520,290,26),(430,330,18),(560,420,22)):
        D(a, P((u-r,v+r),(u,v-r),(u+r,v+r)), pal('#9a8462','#6d5a46','#d8c7a0'), 1)
    j = shape('M820 180 Q900 140 960 230 Q930 300 970 380 Q960 480 880 470 Q820 520 800 430 Q750 360 800 300 Q780 230 820 180 Z', 8)
    D(a, j, pal('#6d5a62','#443544','#8f7880'), 2)
    D(a, shape('M730 560 Q800 530 850 570 Q820 630 750 620 Z', 6), pal('#7fae52','#54803f','#b3d374'), 1.5)
    r = random.Random(3)
    for _ in range(46):
        x, y = r.uniform(340, 940), r.uniform(90, 640); a.stroke(f'M{x} {y} Q{x+12} {y-8} {x+24} {y} Q{x+36} {y+8} {x+48} {y}', 2.4, '#9fd4e8', op=.7)
    a.end(); a.ink(globe, 2.4)
    for t,x,y,z in (('BORONO',500,215,40),('TETIS',725,455,34),('Adlan',512,372,24)):
        a.raw(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="{z}" fill="#fff6da" stroke="#161a26" stroke-width="6" paint-order="stroke">{t}</text>')
    flat(a, circ(512, 340, 9), '#ffd23a', 1.5)
def k2(a):  # Adlan
    sky(a, [(0, '#5aa7d8'), (.6, '#ffd9a0'), (1, '#ffb877')]); glow(a, 640, 300, 420, '#fff3c0', .95)
    flat(a, circ(640, 300, 74), '#fff6cf', 0)
    cloud(a, 220, 130, 1.0, '#fff2dc'); cloud(a, 1000, 100, .8, '#fff2dc')
    ridge(a, 420, 55, '#a2a6c2', 4); ridge(a, 480, 28, '#86a274', 5)
    for x,h,w in ((410,190,62),(520,250,66),(760,250,66),(870,190,62),(330,120,48),(950,120,48)): tower(a, x, 560, w, h)
    tower(a, 640, 540, 120, 270, pal('#d9a53c','#9a6c24','#ffd673'))
    D(a, rect(280, 500, 1000, 580), STONE)
    for x in range(280, 1000, 48): D(a, rect(x, 482, x+28, 502), STONE, 1)
    flat(a, shape('M588 580 L588 535 Q640 470 692 535 L692 580 Z'), '#5a3b4a')
    for x,w in ((20,130),(170,100),(1030,110),(1150,140)): house(a, x, 610, w, 90, ROOF if x%20 else RED)
    ridge(a, 615, 12, '#6f9a50', 8)
    flat(a, P((600,580),(680,580),(820,760),(480,760)), '#e6c58c')
    for x,s in ((80,1.2),(290,.9),(990,1.0),(1200,1.3)): tree(a, x, 690, s)
def k3(a):  # tinch hayot
    sky(a, [(0, '#76b9e0'), (1, '#ffe4b0')]); cloud(a, 900, 120, 1, '#fffaf0')
    ridge(a, 330, 45, '#98ab9c', 11); ridge(a, 410, 25, '#d9b95e', 12)
    for i in range(26): a.stroke(f'M{-100+i*60} 720 Q{300+i*26} 520 {540+i*10} 425', 2.4, '#a9842f', op=.55)
    house(a, 40, 500, 240, 160); house(a, 1010, 470, 190, 130, ROOF); tree(a, 330, 500, 1.7); tree(a, 960, 470, 1.2)
    man(a, 450, 680, 1.55, RED); man(a, 640, 640, 1.0, pal('#d9a53c','#9a6c24','#ffd673'), flip=-1); man(a, 830, 690, 1.7, BLUE, flip=-1)
    D(a, shape('M560 690 L540 640 L620 640 L600 690 Z'), WOOD)
    for dx,dy in ((555,636),(578,628),(601,636),(590,620),(568,618)): D(a, circ(dx, dy, 13), pal('#e0662f','#a63c22','#ff9c52'), 1)
def k4(a):  # osmondan tushish
    sky(a, [(0, '#0a0f2a'), (.75, '#3b2a55'), (1, '#8a4a5c')]); stars(a, 190, 5, 460)
    saucer(a, 620, 380, 1.55, 22, True); saucer(a, 250, 250, .65, 24, True); saucer(a, 1010, 220, .8, 18, True)
    saucer(a, 1150, 390, .42, 20, True); saucer(a, 130, 450, .36, 26, True)
    sea(a, 560, '#3a3461', '#141a38', '#6a5c8c')
    ridge(a, 570, 14, '#241c33', 21)
def k5(a):  # qo'nish
    sky(a, [(0, '#2b1c38'), (.7, '#a4503e'), (1, '#e58a48')]); glow(a, 640, 470, 420, '#ffb060', .7)
    ridge(a, 390, 70, '#4b3147', 31)
    for x,y,s in ((230,380,.8),(1090,360,.6),(880,410,.45)):
        a.stroke(f'M{x-60*s} {y+30*s} L{x-110*s} {y+120*s} M{x+60*s} {y+30*s} L{x+110*s} {y+120*s}', 9*s, '#242a3a', a=1,b=1); saucer(a, x, y, s)
    for x in (-80,80,200): 
        a.stroke(f'M{560+x} 480 L{520+x*1.5} 590', 16, '#242a3a', a=1, b=1)
    saucer(a, 620, 450, 2.1)
    ridge(a, 590, 18, '#3a2632', 33)
    flat(a, P((560,462),(660,462),(720,600),(520,600)), '#c7ff6a', 0)
    for x,s,f in ((600,.62,1),(665,.55,-1),(540,.8,-1),(730,.85,1)): jir(a, x, 610 if s<.7 else 660, s, f, dark=pal('#1d1826','#100c18','#2c2636'))
    ridge(a, 672, 10, '#21151f', 34)
def k6(a):  # jirkanchlar
    sky(a, [(0, '#1a1426'), (1, '#5a2c36')]); glow(a, 640, 260, 520, '#c0503a', .55)
    ridge(a, 470, 40, '#2c1c2a', 41); ridge(a, 620, 16, '#1e141f', 42)
    jir(a, 230, 660, 2.0, 1, dark=pal('#5f6a4c','#3a4234','#848f64'))
    jir(a, 1090, 650, 1.9, -1, True, dark=pal('#6b5f55','#433a36','#8e8070'))
    jir(a, 600, 700, 3.0, 1)
def k7(a):  # qullik
    sky(a, [(0, '#0d0b14'), (.7, '#2e2029'), (1, '#4a2a2c')])
    for x,y,s in ((150,110,2),(520,70,2.4),(900,130,2.2),(1200,90,1.8)): cloud(a, x, y, s, '#15111c')
    ridge(a, 420, 80, '#251b29', 51)
    for x,w,h in ((820,90,300),(930,130,380),(1080,80,260)):
        flat(a, P((x,500),(x+w*.15,500-h),(x+w*.3,500-h+40),(x+w*.5,500-h-60),(x+w*.7,500-h+40),(x+w*.85,500-h),(x+w,500)), '#171019')
        for yy in (500-h*.7, 500-h*.45): a.fill(rect(x+w*.42, yy, x+w*.58, yy+22), '#ff8a3a')
    ridge(a, 590, 14, '#3b2a2c', 52)
    for x,s in ((200,1.0),(420,1.08),(640,1.16)):
        man(a, x, 650+x*.05, s*1.15, pal('#8a7560','#5d4c40','#ab9478'))
        D(a, shape(f'M{x-52} {408+x*.05-(s-1)*230} L{x-20} {378+x*.05-(s-1)*230} L{x+38} {390+x*.05-(s-1)*230} L{x+46} {436+x*.05-(s-1)*230} L{x-36} {444+x*.05-(s-1)*230} Z', 5), pal('#8b8792','#57535f','#b4aeb8'))
    jir(a, 990, 690, 1.9, -1, True)
    a.stroke('M880 560 Q780 650 720 560', 5, '#0b0810', a=.8, b=.1)
def k8(a):  # ichki urush
    sky(a, [(0, '#241020'), (.7, '#8a2f2a'), (1, '#f07a2e')]); glow(a, 640, 430, 460, '#ffb347', .9)
    D(a, rotate(ell(660, 470, 330, 95), -13), IRON, 2)
    for u,v in ((500,490),(640,450),(800,420)): flat(a, P((u,v),(u+30,v-34),(u+58,v-6),(u+44,v+28),(u+8,v+22)), '#1a1018', 1.5)
    for x,y,s in ((560,420,1.0),(760,380,.8),(440,480,.6)):
        for k,c in ((1,'#e4502a'),(.66,'#ff9a30'),(.34,'#ffe27a')):
            a.fill(shape(f'M{x-70*s*k} {y} Q{x-90*s*k} {y-120*s*k} {x-20*s} {y-100*s*k} Q{x-10*s} {y-240*s*k} {x+30*s} {y-160*s*k} Q{x+90*s*k} {y-130*s*k} {x+70*s*k} {y} Z'), c)
    for i,(x,y,s) in enumerate(((600,190,1.4),(820,150,1.8),(470,120,1.1))): cloud(a, x, y, s, '#2a1a24', .85)
    ridge(a, 620, 18, '#2a151c', 61)
    jir(a, 270, 670, 1.6, 1, True, dark=pal('#3a2a34','#21161f','#54404a'))
    jir(a, 1010, 670, 1.6, -1, True, dark=pal('#3a2a34','#21161f','#54404a'))
def k9(a):  # 100 yil keyin: million
    sky(a, [(0, '#0c0a12'), (.6, '#3a1f2c'), (1, '#8c3b2e')])
    for x,y,s in ((200,80,2.2),(700,50,2.6),(1100,110,2)): cloud(a, x, y, s, '#17101b')
    ridge(a, 330, 60, '#2a1b28', 71)
    for x,h in ((150,190),(330,130),(620,280),(900,170),(1130,220)):
        flat(a, P((x-50,380),(x-30,380-h),(x-10,380-h+30),(x,380-h-50),(x+10,380-h+30),(x+30,380-h),(x+50,380)), '#150e18')
        a.fill(circ(x, 380-h*.6, 7), '#ff9a3a')
    r = random.Random(72)
    for row in range(9):
        y = 380+row**1.6*11; sz = 5+row*3.4; x = r.uniform(-20, 20)
        while x < W+40:
            u = x+r.uniform(-4,4); v = y+r.uniform(-4,4)
            a.fill(unary_union([ell(u, v, sz*.8, sz), circ(u+sz*.45, v-sz*.9, sz*.55), P((u+sz*.3,v-sz*1.3),(u+sz*.5,v-sz*2),(u+sz*.75,v-sz*1.2))]), ['#1b1320','#23182a','#2c1e2e'][row%3])
            a.fill(circ(u+sz*.62, v-sz*.95, max(1, sz*.11)), '#ffd23a')
            if r.random() < .14: a.stroke(f'M{u-sz} {v+sz} L{u-sz*1.3} {v-sz*3}', max(1.5, sz*.14), '#0d0910', a=.8, b=.8)
            x += sz*1.9
def k10(a):  # kema yasash
    sky(a, [(0, '#1f1526'), (1, '#b25334')]); glow(a, 340, 470, 380, '#ffa04a', .6)
    sea(a, 470, '#4a2a3e', '#1a1226', '#8a4a4c')
    ship(a, 1050, 500, .9)
    D(a, shape('M330 530 Q380 640 520 650 L760 640 Q850 600 900 470 L820 520 L380 525 Z'), pal('#59361f','#36200f','#7e5130'), 2)
    for x in range(420, 840, 70):
        a.stroke(f'M{x} 525 Q{x+20} 420 {x+8} 330', 13, '#4a2d1c', a=1, b=.5)
    for y in (560, 595): a.stroke(f'M380 {y} Q640 {y+22} 850 {y-30}', 3)
    for x in (380, 620, 850): a.stroke(f'M{x} 720 L{x+10} 560', 18, '#3a2417', a=1, b=1)
    ridge(a, 675, 10, '#2a1a20', 81)
    jir(a, 150, 690, 1.5, 1, True); jir(a, 1150, 700, 1.4, -1, True)
    man(a, 290, 700, .95, pal('#8a7560','#5d4c40','#ab9478'))
    a.stroke('M240 540 L370 515', 24, '#7e5130', a=1, b=1)
def k11(a):  # Tetis okeani
    sky(a, [(0, '#1b1630'), (.55, '#6b3452'), (1, '#e07a4e')])
    g = a.grad([(0,'#ffd28a',.95),(1,'#ffd28a',0)], radial=(1180, 390, 420)); a.fill(rect(0,0,W,H), g)
    cloud(a, 140, 90, 2.4, '#120d1c'); cloud(a, 430, 140, 1.6, '#1d1428')
    sea(a, 390, '#5a3a66', '#10142e', '#a86a7c', 9)
    for x,y,s in ((140,420,.28),(330,412,.22),(520,425,.33),(700,415,.24),(880,430,.3),(250,480,.55),(640,500,.65)): ship(a, x, y, s)
    ship(a, 430, 640, 1.55); ship(a, 960, 560, 1.0)
    for x,y,w in ((430,665,260),(960,575,170)):
        for d in (0,14,28): a.stroke(f'M{x-w+d*3} {y+d} Q{x} {y+d+18} {x+w-d} {y+d-6}', 6, '#d8c4e0', op=.7)
def k12(a):  # qo'riqchi mash'ala yoqadi
    sky(a, [(0, '#253a6a'), (.65, '#e08a6a'), (1, '#ffd48a')])
    sea(a, 450, '#4a6a9c', '#1c2e58', '#f0c090', 12)
    for i,(x,s) in enumerate(((120,.2),(220,.24),(300,.18),(390,.22),(470,.16),(60,.16),(350,.14))): ship(a, x, 455+(i%3)*9, s, '#1a1420')
    D(a, shape('M560 720 Q600 600 700 560 L1300 540 L1300 760 L560 760 Z'), pal('#6d5a4c','#46382f','#8f7a62'), 2)
    D(a, rect(1010, 250, 1200, 560), STONE)
    for x in range(1000, 1190, 52): D(a, rect(x, 225, x+34, 252), STONE, 1)
    for k,c in ((1,'#e4502a'),(.66,'#ff9a30'),(.34,'#ffe27a')):
        a.fill(shape(f'M{1105-60*k} 228 Q{1105-80*k} {228-110*k} 1090 {228-90*k} Q1095 {228-220*k} 1125 {228-140*k} Q{1105+80*k} {228-110*k} {1105+60*k} 228 Z'), c)
    glow(a, 1105, 180, 230, '#ffb347', .55)
    man(a, 800, 650, 2.0, BLUE, 'spear', -1, True)
def k13(a):  # kamonchi: o'yin boshlanadi
    sky(a, [(0, '#1d2a55'), (.6, '#d9684a'), (1, '#ffc56a')]); glow(a, 900, 420, 520, '#ffe0a0', .8)
    ridge(a, 560, 40, '#3c2c48', 91); ridge(a, 640, 20, '#281c32', 92)
    s=1
    # gavda
    D(a, shape('M250 760 L290 520 Q300 420 380 380 L500 380 Q580 420 570 520 L600 760 Z'), BLUE, 2.4)
    D(a, shape('M300 610 L575 610 L580 660 L295 660 Z'), WOOD, 2)
    for u in (0,1,2):
        a.stroke(f'M{300-u*26} 460 L{225-u*30} 300', 8, '#6d4527', a=1, b=1); D(a, P((225-u*30,300),(196-u*30,270),(222-u*30,266),(240-u*30,292)), RED, 1)
    D(a, shape('M200 410 L300 380 L380 640 L290 670 Z', 10), WOOD, 2)
    D(a, circ(462, 290, 82), SKIN, 2.4)
    D(a, shape('M380 310 Q350 180 470 185 Q560 190 548 265 Q500 230 440 260 Q420 320 400 370 Z'), pal('#2b2130','#1a1420','#4a3b50'), 2)
    D(a, shape('M382 236 Q460 205 548 240 L546 268 Q460 236 384 268 Z'), RED, 1.6)
    a.stroke('M482 278 L526 284', 9); a.fill(ell(505, 299, 12, 8), '#fff'); a.fill(circ(509, 299, 6), INK)
    a.stroke('M500 342 L532 338', 4); a.stroke('M536 292 Q556 318 534 322', 3)
    # kamon va o'q
    a.stroke('M790 70 Q960 200 890 345 Q960 490 790 650', 26, '#7a4a28', a=.35, b=.35)
    a.stroke('M790 70 L505 345 L790 650', 3.5, '#fff1cc', a=1, b=1)
    D(a, limb((520, 450), (700, 385), 42, 30), BLUE, 2); D(a, limb((700, 385), (875, 350), 28, 20), SKIN, 2)
    a.stroke('M505 345 L1030 345', 9, '#8a5a36', a=1, b=1)
    D(a, P((1020,324),(1095,345),(1020,366),(1038,345)), IRON, 2)
    for dy in (-1,1): D(a, P((505,345),(560,345+dy*30),(610,345+dy*28),(585,345)), RED, 1.2)
    D(a, circ(885, 347, 30), SKIN, 2)
    D(a, limb((360, 440), (250, 420), 40, 30), BLUE, 2); D(a, limb((250, 420), (490, 352), 28, 20), SKIN, 2)
    D(a, circ(498, 348, 27), SKIN, 2)
    for i in range(3):
        D(a, limb((480, 332+i*15), (512, 338+i*15), 9, 7), SKIN, 1.6)
        D(a, limb((868, 332+i*16), (908, 336+i*16), 10, 8), SKIN, 1.6)

PANELS = [
 (k1,  "1. Xayoliy dunyo", "Tetis okeani. Chapda Borono qit'asi, o'ngda begona yer."),
 (k2,  "2. Adlan — adolat shahri", "Borono poytaxti. Quyosh chiqyapti."),
 (k3,  "3. Tinch hayot", "Boron xalqi: bozor, dala, adolat."),
 (k4,  "4. Osmondan balo", "O'zga sayyoralik kemalar narigi qit'aga tushadi."),
 (k5,  "5. Qo'nish", "Katta va kichik kemalar. Eshik ochiladi."),
 (k6,  "6. Jirkanchlar", "Ularning yuzi birinchi marta ko'rinadi."),
 (k7,  "7. Zulm", "Oddiy qabilalar qul qilinadi. Osmon qorayadi."),
 (k8,  "8. O'zaro urush", "Kemalar yonadi, ilm yo'qoladi."),
 (k9,  "9. Yuz yildan keyin", "Ular millionlab. Yer butunlay qoraygan."),
 (k10, "10. Kemasozlik", "Dengiz kemalari yasaladi."),
 (k11, "11. Tetis ustida", "Qora flot Borono tomon suzadi."),
 (k12, "12. Ogohlik", "Qirg'oq posboni mash'ala yoqadi."),
 (k13, "13. Vatan uchun", "Boron kamonchisi o'q tortadi. O'YIN BOSHLANADI."),
]

def main():
    os.makedirs('kadr', exist_ok=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H})
        for i, (f, t, d) in enumerate(PANELS, 1):
            a = Art(seed=i); f(a)
            vg = a.grad([(0,'#000',0),(.62,'#000',0),(1,'#0a0612',.55)], radial=(640, 360, 800)); a.fill(rect(0,0,W,H), vg)
            grain = '<filter id="n"><feTurbulence baseFrequency=".8" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/></filter>'
            a.raw(f'<rect width="{W}" height="{H}" filter="url(#n)" opacity=".13" style="mix-blend-mode:overlay"/>')
            pg.set_content('<body style="margin:0">'+svg(W, H, a.defs, a.o, grain)); pg.screenshot(path=f'kadr/{i:02d}.png')
        cells = ''.join(f'<div><img src="data:image/png;base64,{b64(i)}"><h2>{t}</h2><p>{d}</p></div>' for i, (f, t, d) in enumerate(PANELS, 1))
        pg.set_viewport_size({'width': 1320, 'height': 900})
        pg.set_content('<style>body{margin:0;padding:20px;background:#f2e6cc;font-family:sans-serif;color:#1c1a22}h1{margin:0 0 16px;font-size:40px}.g{display:grid;grid-template-columns:1fr 1fr;gap:20px}img{width:100%;border:4px solid #161a26;border-radius:8px;display:block}h2{margin:8px 0 2px;font-size:25px}p{margin:0;font-size:20px}.g div:last-child{grid-column:1/-1}</style>'
                       f'<h1>BORONO — kirish multfilmi, storibord</h1><div class="g">{cells}</div>')
        pg.screenshot(path='storibord.jpg', full_page=True, type='jpeg', quality=88); b.close()

def b64(i):
    import base64
    return base64.b64encode(open(f'kadr/{i:02d}.png', 'rb').read()).decode()

if __name__ == '__main__': main()
