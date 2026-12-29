"""umumiy effektlar: zarrachalar, portlash, sxema taxtasi"""
from frames2 import *
from frames2 import label
def pulse(t, a, d=.28): return math.sin(math.pi*cl((t-a)/d))**2 if a < t < a+d else 0.
def tug(lt, a=.35, b=.75, rel=1.15):
    """ikki marta tortish, keyin uzilish: (cho'zilish 0..1.., uzilgandan beri)"""
    k = .25*pulse(lt, a)+.45*pulse(lt, b)
    return k, max(0., lt-rel)
def cam(cv, x=540, y=800, z=1., r=0., ax=540, ay=800): cv.translate(ax, ay); cv.rotate(r); cv.scale(z, z); cv.translate(-x, -y)
def jit(t, k): return (k*math.sin(t*97), k*math.cos(t*83))

# ===================== zarrachalar
P_R = dict(d='#3a0a08', s='#8c1f18', b='#d8432e', l='#f47b55', h='#ffd0b8'); N_B = dict(d='#0c1c34', s='#24477a', b='#3f74bd', l='#6fa4e6', h='#d6ecff')
def ball(cv, x, y, r, C, a=1.):
    cv.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeRadial(skia.Point(x-r*.35, y-r*.4), r*1.7, [col(C['h']), col(C['l']), col(C['b']), col(C['s']), col(C['d'])], [0, .18, .42, .72, 1])))
    cv.drawCircle(x, y, r, pt('#0c0e0a', .9*a, max(1.5, r*.06)))
def cluster(n, R_c, seed):
    g = R_(seed); L = [(R_c*math.sqrt((i+.5)/n)*math.cos(i*2.399)+g.normal(0, R_c*.02), R_c*math.sqrt((i+.5)/n)*math.sin(i*2.399)+g.normal(0, R_c*.02), int(g.random() < .55)) for i in range(n)]
    return sorted(L, key=lambda q: -q[0]**2-q[1]**2)
NUC = cluster(70, 215, 5); SMALL = cluster(12, 80, 9)
def nucleus(cv, x, y, L, r, t, wob=.0, sx=1., sy=1., pinch=0., skip=()):
    for k, (dx, dy, c) in enumerate(L):
        if k in skip: continue
        u = dx/(abs(dx)+40); q = 1-pinch*math.exp(-(dx/90)**2)
        ball(cv, x+dx*sx+pinch*55*u+wob*7*math.sin(t*9+k), y+dy*sy*q+wob*7*math.cos(t*11+k*2), r, (P_R, N_B)[c])
def neutron(cv, x, y, r=30, trail=None):
    if trail: dx, dy = trail; ink(cv, [(x-dx, y-dy), (x, y)], r*.9, '#8fd0ff', .35); ink(cv, [(x-dx*.6, y-dy*.6), (x, y)], r*.45, '#e8f8ff', .6)
    halo(cv, x, y, r*2.6, '#9fd8ff', .6); ball(cv, x, y, r, N_B)
_DOT = [(rnd(i, 1)*1400-160, rnd(i, 2)*2200-140, 1+3*rnd(i, 3), rnd(i, 4)) for i in range(150)]
def micro(cv, t, c=('#04121c', '#0b3140', '#06151f'), hl='#1fd0c8'):
    grad(cv, -400, 2300, list(c), rect=(-600, -600, 1680, 2500)); halo(cv, 540, 800, 700, hl, .28)
    for x, y, r, a in _DOT: cv.drawCircle(x+14*math.sin(t*.4+a*6), y-(t*9*r) % 60, r, pt('#8ff6ee', .10+.35*a))
def board(cv, t):
    grad(cv, -400, 2300, ['#0a2440', '#0f3f66', '#06182c'], rect=(-900, -900, 1980, 2800))
    for x in range(-900, 1981, 60): cv.drawLine(x, -900, x, 2800, pt('#7fc4ff', .13 if x % 300 else .26, 2))
    for y in range(-900, 2801, 60): cv.drawLine(-900, y, 1980, y, pt('#7fc4ff', .13 if y % 300 else .26, 2))
def title(cv, s, y, k, size=86, c='#ffd23f'):
    if k <= 0: return
    z = back(cl(k), 2.0); cv.save(); cv.translate(540, y); cv.scale(z, z); text(cv, s, 0, size*.36, size, c, 900, out='#10131c', ow=size*.22); cv.restore()
def heat_rings(cv, x, y, a):
    for i in range(5):
        u = (a*1.3-i*.16) % 1.2
        if 0 < u < 1 and a > 0: cv.drawCircle(x, y, 90+650*u, pt('#ffb347', .7*(1-u), 30*(1-u)+4, 8))

# ===================== portlash: tayyor qatlamlar (tez va silliq)
def layer_img(fn):
    s = skia.Surface(1080, 1920); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); fn(c); return s.makeImageSnapshot()
FIRE = [(0, '#14080d'), (.2, '#2e1016'), (.38, '#6b1d17'), (.55, '#c2431a'), (.7, '#f58a1f'), (.84, '#ffc84a'), (1, '#fff8d8')]
SMOKE = [(0, '#120c14'), (.3, '#2c2026'), (.55, '#5a4038'), (.75, '#96664a'), (.9, '#d89a5c'), (1, '#ffd9a0')]
def _cap(c, seed, pal, k):
    cap = [(540, 560, 260, 185), (320, 640, 145, 120), (760, 640, 145, 120), (420, 480, 170, 135), (660, 480, 170, 135), (540, 430, 190, 140), (540, 700, 230, 85), (235, 690, 80, 66), (845, 690, 80, 66)]
    cloud(c, cap, pal, seed, 1.2, (-.3, -.9), lambda X, Y, n: np.clip(k+.5*np.exp(-(((X-540)/230)**2+((Y-665)/105)**2))+np.clip(n-.54, 0, 1)*2.0, 0, 1), 1, .1, 84)
def _stem(c, seed, pal, k):
    stem = [(540+10*math.sin(i*1.7), 1140-i*48, 70+44*max(0, 1-i/3)+26*max(0, (i-6)/3), 60) for i in range(10)]
    cloud(c, stem, pal, seed, .8, (-.5, -.6), lambda X, Y, n: np.clip(k+.4-np.abs(X-540)/190+(n-.5)*.9, 0, 1), 1, .1, 48)
def _base(c, seed, pal, k):
    base = [(540+d*(90+i*70), 1185-(14*(i % 2)), 105-i*9, 74-i*6) for i in range(6) for d in (-1, 1)]+[(540, 1175, 170, 90)]
    cloud(c, base, pal, seed, 1.25, (-.1, -1), lambda X, Y, n: np.clip(k+.3-np.abs(X-540)/900+(n-.5)*.7, 0, 1), 1, .12, 62)
_EX = {}
def ex_layers(kind):
    if kind not in _EX:
        pal, k = (FIRE, .36) if kind == 'hot' else (SMOKE, .34)
        _EX[kind] = [[layer_img(lambda c: f(c, s+j*101, pal, k)) for j in range(3)] for f, s in ((_cap, 41), (_stem, 23), (_base, 11))]
    return _EX[kind]
def draw_layer(cv, ims, age, ox, oy, sx, sy, a=1.):
    """ox,oy - langar nuqtasi; uch urug' asta almashib 'qaynaydi'"""
    u = (age*2.2) % 3; i = int(u); f = u-i
    cv.save(); cv.translate(ox, oy); cv.scale(sx, sy); cv.translate(-ox, -oy)
    for j, al in ((i, 1.), ((i+1) % 3, f)): cv.drawImage(ims[j], 0, 0, LINS, skia.Paint(Alphaf=al*a))
    cv.restore()
def mushroom(cv, age, kind='hot', gx=540, gy=1190, s=1.):
    cap, stem, base = ex_layers(kind)
    g = eout(age/3.6); up = .16+.84*g
    cv.save(); cv.translate(gx, gy); cv.scale(s, s); cv.translate(-540, -1190)
    draw_layer(cv, base, age, 540, 1190, .25+.95*eout(age/2.2), .35+.65*eout(age/1.6))
    draw_layer(cv, stem, age, 540, 1190, .5+.5*g, up)
    cv.save(); cv.translate(0, (1-up)*520)
    draw_layer(cv, cap, age, 540, 640, .22+.83*eout(age/3.0), .22+.83*eout(age/2.6))
    cv.restore(); cv.restore()

def boom_day(cv, t, lt, d):
    """huk: kunduzgi cho'l, yaqin reja"""
    a = lt
    kx, ky = jit(t, 26*math.exp(-max(0, a-.9)/.9)*(a > .9)+3)
    cv.save(); cam(cv, 540+kx, 860+ky, 1.34-.34*eout(a/3.8), 2.5*math.exp(-a/2), 540, 860)
    warm = cl(a/.5)*(1-.45*cl((a-2)/3))
    grad(cv, -200, 1250, ['#0d0a1f', '#33142f', '#8e2b22', '#e8782e', '#ffd98a'], [0, .3, .62, .86, 1], (-400, -400, 1480, 1300))
    halo(cv, 540, 690, 1000, '#ffc45a', .85*warm)
    mount(cv, 1215, 200, '#3a1826', 2.1, edge='#2a0f18'); grad(cv, 1200, 1920, ['#a5481f', '#4a2014', '#120807'], rect=(-400, 1205, 1480, 2400))
    halo(cv, 540, 1190, 620, '#fff0b8', .95*(1-.4*cl((a-1.5)/3)))
    if a > .12: mushroom(cv, a-.12)
    # zarba to'lqini yer bo'ylab
    u = (a-.25)/1.5
    if 0 < u < 1:
        r = 80+900*eout(u); cv.drawOval(skia.Rect.MakeLTRB(540-r, 1195-r*.2, 540+r, 1195+r*.2), pt('#fff6dc', (1-u)*.9, 34*(1-u)+6, 7))
    if a > 1.0:
        e = eout((a-1.0)/1.4); cloud(cv, [(540+s_*(100+620*e), 1330+40*e, 190+90*e, 80+60*e) for s_ in (-1, 1)], [(0, '#3a1c14'), (.5, '#96562e'), (1, '#f0bc80')], 91, 1.3, (0, -1), None, .85*(1-cl((a-3.6)/2)), .25, 60)
    for i in range(110): x = rnd(i, 1)*1080; y = 1220+rnd(i, 2)*500-((a*(30+90*rnd(i, 4))) % 260); cv.drawCircle(x, y, 1.5+4*rnd(i, 3), pt('#ffb45a', .65*cl(a)))
    cv.restore()
    fl = cl(1-a/.55)
    if fl > 0: cv.drawColor(col('#fff9e8', fl))
def boom_night(cv, t, lt, d):
    """oxirgi sinov: tunda, uzoqdan - avval nur, keyin tovush"""
    a = lt; arrive = 2.2
    sh = 30*math.exp(-(a-arrive)/.6) if a > arrive else 0
    kx, ky = jit(t, sh)
    cv.save(); cam(cv, 540+kx, 900+ky, 1.0+.16*smooth(a/d), 0, 540, 900)
    glow_ = math.exp(-a/1.6)
    grad(cv, -200, 1250, ['#02040c', '#08132c', '#1a2a4e'], rect=(-400, -400, 1480, 1300))
    halo(cv, 540, 1080, 900, '#ff9a4a', .25+.7*glow_)
    for i in range(190): cv.drawCircle(rnd(i, 11)*1080, rnd(i, 12)*1000, .8+1.8*rnd(i, 13)**3, pt('#e8f0ff', (.3+.6*rnd(i, 14))*(1-.8*glow_)))
    mount(cv, 1190, 150, '#0b1224', 4.4, edge='#3a2a3a')
    if a > .1: mushroom(cv, (a-.1)*.8, 'hot' if a < 2.6 else 'smoke', 540, 1150, .52)
    u = (a-.2)/arrive
    if 0 < u < 1.15:
        r = 40+1100*u**1.4; cv.drawOval(skia.Rect.MakeLTRB(540-r, 1150-r*.22+u*170, 540+r, 1150+r*.22+u*170), pt('#ffd9b0', .65*cl(1.15-u), 8+20*u, 6))
    grad(cv, 1150, 1920, ['#1a1420', '#0a0910', '#030306'], rect=(-400, 1180, 1480, 2400))
    halo(cv, 540, 1190, 500, '#ffb45a', .5*glow_)
    # yaqin o't-o'lanlar: to'lqin kelganda egiladi
    bend = math.exp(-(a-arrive)/.7)*(a > arrive)
    for i in range(150):
        x = -40+i*7.8+rnd(i, 3)*8; h = 60+150*rnd(i, 4)*(1+.6*(abs(x-540) > 300)); yb = 1760-rnd(i, 5)*90
        lean = 10*math.sin(t*1.7+i)+110*bend*(1+.3*math.sin(t*30+i))*(1 if x > 540 else -1)
        ink(cv, [(x, yb), (x+lean*.35, yb-h*.6), (x+lean, yb-h*(1-.35*bend))], 5, '#05060a')
    if a > arrive: cloud(cv, [(540+s_*(150+500*eout((a-arrive)/1.5)), 1360, 200, 90) for s_ in (-1, 0, 1)], [(0, '#0e0a14'), (.6, '#4a3440'), (1, '#b07a60')], 97, 1.3, (0, -1), None, .9*math.exp(-(a-arrive)/1.6), .3, 60)
    cv.restore()
    fl = cl(1-a/.9)
    if fl > 0: cv.drawColor(col('#eef4ff', fl**2))

ATOMS = []
def atom_ic(cv, x, y, r, t, ph, a=1.):
    for k in range(3):
        cv.save(); cv.translate(x, y); cv.rotate(k*60+ph*90); cv.drawOval(skia.Rect.MakeLTRB(-r, -r*.34, r, r*.34), pt('#7ff5ff', .55*a, max(1.5, r*.035)))
        an = t*3+ph*7+k*2.1; cv.drawCircle(r*math.cos(an), r*.34*math.sin(an), r*.085, pt('#effeff', a)); cv.restore()
    for dx, dy, c in ((-.09, -.06, 0), (.09, -.03, 1), (-.02, .1, 1), (.03, -.12, 0), (0, 0, 0)): ball(cv, x+dx*r, y+dy*r, r*.11, (P_R, N_B)[c], a)
def split_draw(cv, t, sep, wob, x=540, y=800, r=42):
    """bitta yadro -> ikkiga. sep 0..1"""
    half = cluster(34, 140, 21)
    if sep <= 0: nucleus(cv, x, y, NUC, r, t, wob, 1+.28*wob*abs(math.sin(t*14)), 1-.16*wob*abs(math.sin(t*14)), pinch=cl(wob-.4)*1.2)
    else:
        for s_ in (-1, 1): nucleus(cv, x+s_*(100+330*sep), y+s_*(-60*sep), half, r, t+s_, .5*(1-sep))
def tree(cv, t, levels, grow, x=540, y0=380, dy=150, w=900):
    """zanjir sxemasi: grow 0..levels"""
    for L in range(levels+1):
        n = 2**L; k = cl(grow-L+1)
        if k <= 0: break
        for i in range(n):
            px = x-w/2+w*(i+.5)/n; py = y0+L*dy
            if L:
                qx = x-w/2+w*(i//2+.5)/(n//2); qy = py-dy; u = cl(k*1.4)
                ink(cv, [(qx, qy), (qx+(px-qx)*u, qy+(py-qy)*u)], max(2.5, 9-1.4*L), '#bfe6ff', .8)
                if u < 1: neutron(cv, qx+(px-qx)*u, qy+(py-qy)*u, max(7, 26-4*L))
            r = max(12, 62-10*L)*back(cl(k*2-1) if L else k, 2)
            if r > 2: halo(cv, px, py, r*2.2, '#ffb347', .7*(1-cl(grow-L-1)*.6)); ball(cv, px, py, r, P_R)

__all__ = [k for k in dir() if not k.startswith('__')]
