"""«Бомбаи атомӣ чӣ тавр кор мекунад?» 9:16. python3 film.py still out.jpg v3 ... | render N k"""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ('../storib', '../tank', '../../src'): sys.path.insert(0, os.path.join(HERE, p))
from frames2 import *
from frames2 import tweezers, bomb, stand, hangar, label
from reel2d import karaoke, load_subs, run, SUBS, ilmafzo

load_subs(HERE+'/audio/subs.json')
# ---------- vaqt: gap boshlanishlari (jumla raqami bo'yicha)
_W = json.load(open(HERE+'/audio/subs.json'))
SENT = [[]]
for w in _W:
    SENT[-1].append(w)
    if w[0][-1] in '.?!:': SENT.append([])
SENT = [s for s in SENT if s]
if SENT[-1][0][0] == 'Навис.': _n = SENT.pop(); SENT[-1] += _n
assert len(SENT) == 26, [' '.join(w[0] for w in s) for s in SENT]
HOOK, END_SIM = 5.2, 5.6
G1 = (SENT[0][-1][2]+SENT[1][0][1])/2; G2 = (SENT[24][-1][2]+SENT[25][0][1])/2
def T(v): return v+.25+(HOOK if v > G1 else 0)+(END_SIM if v > G2 else 0)
ST = [T(s[0][1])-.12 for s in SENT]; ST[0] = 0.
BOOM1 = T(SENT[0][-1][2])+.15; BOOM2 = T(SENT[24][-1][2])+.2
END = T(SENT[-1][-1][2])+1.6
def wt(k, i): return T(SENT[k][i][1])      # k-jumlaning i-so'zi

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

# ===================== sahnalar (SENT raqami bilan)
def s00(cv, t, lt, d):          # obyektning o'zi
    u = smooth(lt/(BOOM1))
    hangar(cv); view(46-20*u, 330, 1.6+.5*u, (-40, 110, 0), (540, 800)); ground_shadow(cv, -30, 0, 250, 130); stand(cv); bomb(cv, Mt(0, 190, 0))
    title(cv, 'БОМБАИ АТОМӢ', 400, lt/.4, 90)

def s01(cv, t, lt, d):          # xurd bo'lamiz: gayka burag'ich boltlarni yechadi, qo'l qopqoqni yulib oladi
    u = smooth(lt/d); dive = ein((lt-d+.55)/.55)
    cv.save()
    if dive > 0: cam(cv, 540, 800, 1+4*dive)
    kx, ky = jit(t, 14*math.exp(-(lt-1.75)/.2) if lt > 1.75 else 0); cv.translate(kx, ky)
    hangar(cv); view(10+14*u, 300-90*u, 2.25+.75*u, (10, 190, 90), (500, 760)); ground_shadow(cv, -30, 0, 250, 130); stand(cv); bomb(cv, Mt(0, 190, 0))
    q = R(*[(x, 190+y, 130) for x, y in ((-54, -48), (54, -48), (54, 48), (-54, 48))]); c = q.mean(0)
    BT = q*.8+c*.2
    k, rel = tug(lt, 1.2, 1.5, 1.75)
    if lt > 1.75:
        cv.drawPath(sp(q), pt('#07100a')); halo(cv, *map(float, c), 230, '#8dff70', .9); halo(cv, *map(float, c), 90, '#eaffd8', .95); ink(cv, q, 7, close=True)
    else: glow(cv, q, k=.5*cl(lt/.3))
    off = 30*k+rel*330
    move = np.array([off*.55, -off*.2])+np.array(jit(t, 9*(pulse(lt, 1.2)+pulse(lt, 1.5))))
    pan = q+move
    plate(cv, pan, DK, .35, ol=5)
    for i, p in enumerate(BT):
        un = cl((lt-.08-.2*i)/.2)
        if un < 1:
            cv.save(); cv.translate(*map(float, p)); cv.rotate(un*720); bolt2(cv, 0, 0, 14*(1+.5*un)); ink(cv, [(-10, 0), (10, 0)], 4); cv.restore()
        else:
            fa = lt-.28-.2*i; bolt2(cv, float(p[0]+(i-1.5)*120*fa), float(p[1]+1500*fa*fa-260*fa), 14)
    if lt < 1.0:      # pnevmatik kalit boltdan boltga
        j = min(3, int(max(0, lt-.08)/.2)); nxt = BT[j]; prv = BT[max(0, j-1)]; m = smooth(((lt-.08) % .2)/.07) if j else 1
        P = prv+(nxt-prv)*m; out = ein((lt-.85)/.15)
        wrench(cv, float(P[0])+14+500*out+jit(t, 4)[0], float(P[1])+jit(t, 4)[1], .85)
    if lt > .9:       # kuchli qo'l qopqoqni tortadi
        ap = 1-eout((lt-.9)/.28); g = pan[1:3].mean(0)+np.array([22, 8])+np.array([500*ap, 260*ap])
        x, y = float(g[0]), float(g[1]); arm(cv, SOLDIER, (x, y), 196, (x+230, y+130), (x+560, y+180), 'grip', 1.25)
    cv.restore()
    if lt > d-.22: cv.drawColor(col('#baffb0', cl((lt-d+.22)/.22)))

ATOMS = [(x*190+(y % 2)*95, y*170, rnd(x*13+y, 2)) for x in range(-5, 11) for y in range(-4, 16)]
def atom_ic(cv, x, y, r, t, ph, a=1.):
    for k in range(3):
        cv.save(); cv.translate(x, y); cv.rotate(k*60+ph*90); cv.drawOval(skia.Rect.MakeLTRB(-r, -r*.34, r, r*.34), pt('#7ff5ff', .55*a, max(1.5, r*.035)))
        an = t*3+ph*7+k*2.1; cv.drawCircle(r*math.cos(an), r*.34*math.sin(an), r*.085, pt('#effeff', a)); cv.restore()
    for dx, dy, c in ((-.09, -.06, 0), (.09, -.03, 1), (-.02, .1, 1), (.03, -.12, 0), (0, 0, 0)): ball(cv, x+dx*r, y+dy*r, r*.11, (P_R, N_B)[c], a)
def s02(cv, t, lt, d):          # hamma narsa atomlardan
    micro(cv, t, ('#03140c', '#0b3a28', '#04160e'), '#8dff70')
    u = smooth(lt/d); cv.save(); cam(cv, 540+60*u, 800-40*u, 2.3-1.45*eout(lt/1.6)+.12*u, -14+22*u)
    for x, y, ph in ATOMS:
        if -700 < x < 1800 and -500 < y < 2300: atom_ic(cv, x, y, 100, t, ph)
    cv.restore()
    title(cv, 'АТОМҲО', 420, (lt-.5)/.35)

def s03(cv, t, lt, d):          # bitta atom -> markaz
    micro(cv, t)
    u = smooth((lt-.3)/(d-.3)); cv.save(); cam(cv, 540, 760, .9+2.6*u**2, 40*u, 540, 780)
    atom_ic(cv, 540, 760, 460, t*.55, .3); halo(cv, 540, 760, 150, '#ffb347', .8*cl(lt/.5))
    glow(cv, [(540+92*math.cos(a), 760+92*math.sin(a)) for a in np.linspace(0, 6.283, 30)], k=cl((lt-.6)/.4))
    cv.restore()
    if u < .55: label(cv, 'ЯДРО', 820, 430, 590, 735, 70)
    else: title(cv, 'ЯДРО', 380, (u-.55)*4)

def s04(cv, t, lt, d):          # proton va neytron: pinset tortib oladi
    micro(cv, t); u = smooth(lt/d)
    cv.save(); cam(cv, 560-40*u, 790, 1.12-.14*u, -6+9*u)
    halo(cv, 540, 790, 430, '#ffb347', .55)
    ip = max(range(len(NUC)), key=lambda i: (NUC[i][0]-NUC[i][1])*(NUC[i][2] == 0)); iN = max(range(len(NUC)), key=lambda i: (-NUC[i][0]+NUC[i][1])*(NUC[i][2] == 1))
    half = d/2
    nucleus(cv, 540, 790, NUC, 55, t, .35, skip=(ip, iN))
    for idx, t0, dirx, diry, ang, name, lx, ly in ((ip, .15, 1, -1, -45, 'ПРОТОН', 800, 420), (iN, half*.9, -1, 1, 135, 'НЕЙТРОН', 300, 1215)):
        a = lt-t0; dx, dy, c = NUC[idx]; x, y = 540+dx, 790+dy
        if a <= 0: ball(cv, x, y, 55, (P_R, N_B)[c]); continue
        k, rel = tug(a, .25, .55, .85); out = smooth(rel/.35)
        px = x+dirx*(34*k+150*out)+jit(t, 8*(pulse(a, .25)+pulse(a, .55)))[0]; py = y+diry*(34*k+150*out)
        ball(cv, px, py, 58, (P_R, N_B)[c]);
        if out > 0: glow(cv, [(px+68*math.cos(q), py+68*math.sin(q)) for q in np.linspace(0, 6.283, 26)], k=out)
        ap = eout(a/.25); tweezers(cv, px+dirx*(6+500*(1-ap)), py+diry*(6+500*(1-ap)), ang, 1.05, 76)
        if out > .4: label(cv, name, lx, ly, px, py, 62)
    cv.restore()

def s05(cv, t, lt, d):          # uran katta va noustuvor
    micro(cv, t, ('#12070a', '#33101a', '#14070c'), '#ff7a3a'); u = smooth(lt/d)
    grow = eout(lt/.7)
    cv.save(); cam(cv, 540, 800, 1+.1*u, 7-10*u)
    nucleus(cv, 210, 520, SMALL, 34, t, .1); label(cv, 'КАРБОН', 210, 380, 210, 470, 44)
    w = .5+2.6*ein(lt/d)
    halo(cv, 620, 850, 460, '#ff8a3a', .5+.2*math.sin(t*12))
    nucleus(cv, 620, 850, NUC, 46*grow+4, t, w, 1+.07*math.sin(t*7)*grow, 1-.07*math.sin(t*7)*grow)
    cv.restore()
    title(cv, 'УРАН', 1200, (lt-.35)/.3, 96)

def s06(cv, t, lt, d):          # neytron uriladi: pinset qo'yib yuboradi
    micro(cv, t)
    hit = d-.18; fly = cl((lt-.75)/(hit-.75))
    cv.save(); k = ein(fly); cam(cv, 800-260*smooth(fly*1.2), 520+300*smooth(fly*1.2), 1.35-.35*smooth(fly*1.3), -8*(1-fly))
    nucleus(cv, 420, 930, NUC, 45, t, .25)
    x0, y0 = 850, 420; nx, ny = x0+(520-x0)*k, y0+(820-y0)*k
    if lt < .75:
        sq = 1-.3*pulse(lt, .3, .3); nx, ny = x0+jit(t, 3)[0], y0
        neutron(cv, nx, ny, 50); tweezers(cv, nx+6, ny-6, -44, 1.05, 66*sq)
    else:
        neutron(cv, nx, ny, 50, (-150*k*-1*-1, 180*k) if k > .1 else None); o = eout((lt-.75)/.4); tweezers(cv, x0+6+260*o, y0-6-260*o, -44, 1.05, 66+30*o)
    if lt < .9: label(cv, 'НЕЙТРОН', 560, 340, nx-40, ny-30, 58)
    cv.restore()
    if lt > hit: cv.drawColor(col('#fff6da', cl((lt-hit)/.15)))

def split_draw(cv, t, sep, wob, x=540, y=800, r=42):
    """bitta yadro -> ikkiga. sep 0..1"""
    half = cluster(34, 140, 21)
    if sep <= 0: nucleus(cv, x, y, NUC, r, t, wob, 1+.28*wob*abs(math.sin(t*14)), 1-.16*wob*abs(math.sin(t*14)), pinch=cl(wob-.4)*1.2)
    else:
        for s_ in (-1, 1): nucleus(cv, x+s_*(100+330*sep), y+s_*(-60*sep), half, r, t+s_, .5*(1-sep))
def s07(cv, t, lt, d):          # larzida, ikki pora
    micro(cv, t)
    sp_t = max(1.1, wt(7, 2)-ST[7]-.05); a = lt-sp_t
    kx, ky = jit(t, 24*math.exp(-a/.25) if a > 0 else 6*cl(lt/sp_t))
    cv.save(); cam(cv, 540+kx, 800+ky, 1.18-.24*eout(a/.5) if a > 0 else 1.0+.18*smooth(lt/sp_t), 9*smooth(lt/d))
    halo(cv, 540, 800, 400, '#ffb347', .5+.5*cl(lt/sp_t))
    split_draw(cv, t, eout(a/.8) if a > 0 else 0, .3+1.1*cl(lt/sp_t))
    if a > 0:
        cv.drawCircle(540, 800, 120+900*eout(a/.7), pt('#fff1c0', cl(1-a/.7), 40*cl(1-a/.7)+2, 6))
        for i in range(70): an = rnd(i, 1)*6.283; rr_ = 120+1000*eout(a/.9)*(.3+rnd(i, 2)); cv.drawCircle(540+rr_*math.cos(an), 800+rr_*math.sin(an), 3+7*rnd(i, 3), pt('#ffd27a', cl(1-a/.9)))
    cv.restore()
    if 0 < a < .2: cv.drawColor(col('#fffbe8', 1-a/.2))

def circ(cv, x, y, r, fill, k=1.):
    r *= back(cl(k), 2);
    if r > 1: cv.drawCircle(x, y, r, pt(fill)); cv.drawCircle(x, y, r, pt('#e8f6ff', 1, 6))
def s08(cv, t, lt, d):          # deление - sxema
    board(cv, t); u = smooth((lt-.3)/.7)
    cv.save(); cam(cv, 540, 760, 1.14-.14*eout(lt/.6), 0)
    if u < .02: circ(cv, 540, 740, 200, '#c0392b', lt/.2)
    else:
        for s_ in (-1, 1):
            x = 540+s_*260*u; y = 740+80*u; circ(cv, x, y, 200-65*u, '#c0392b')
            arrow(cv, 540+s_*70, 560, 90-s_*52, 210*u, 26, '#ffe27a') if u > .3 else None
        ink(cv, [(540, 560), (540, 990)], 4, '#e8f6ff', .7*(1-u))
    text(cv, '1', 540, 500, 90, '#ffffff', 900, a=1-u, out='#10131c', ow=16)
    text(cv, '1 → 2', 540, 1150, 96, '#ffffff', 900, a=cl((lt-.8)/.3), out='#10131c', ow=16)
    cv.restore()
    title(cv, '«ДЕЛЕНИЕ»', 350, lt/.35, 92); text(cv, 'тақсимшавӣ', 540, 455, 58, '#dff1ff', 800, a=cl((lt-.6)/.3), out='#10131c', ow=12)

def s09(cv, t, lt, d):          # issiqlik
    micro(cv, t, ('#160702', '#4a1c06', '#180802'), '#ff8a2a'); u = smooth(lt/d)
    cv.save(); cam(cv, 540, 800, .82+.16*u, -5*u, 540, 800)
    heat_rings(cv, 540, 780, lt); halo(cv, 540, 780, 520, '#ffb347', .9); halo(cv, 540, 780, 200, '#fff4cc', .95)
    split_draw(cv, t*2, .55+.45*u, 0, 540, 780)
    cv.restore()
    # termometr
    x, y0, y1 = 930, 420, 1040; lv = .12+.88*eout(lt/(d*.8))
    rr(cv, x-34, y0, x+34, y1, 34, pt('#f2f6fa')); rr(cv, x-18, y1-(y1-y0-40)*lv, x+18, y1, 14, pt('#e8321c')); cv.drawCircle(x, y1+20, 58, pt('#e8321c')); rr(cv, x-34, y0, x+34, y1, 34, pt('#10131c', 1, 8)); cv.drawCircle(x, y1+20, 58, pt('#10131c', 1, 8))
    for i in range(9): ink(cv, [(x-34, y0+60+i*62), (x-12, y0+60+i*62)], 4)
    title(cv, 'ГАРМӢ', 380, (lt-.2)/.3, 90, '#ff9a3a')

def s10(cv, t, lt, d):          # 2-3 yangi neytron: kamera birini kuzatadi
    micro(cv, t)
    a = max(0, lt-.25); e = eout(a/1.6)*.5+a*.28
    dirs = [(-1, -.55), (.35, -1), (1, .25)]
    fx, fy = 540+dirs[2][0]*700*e, 800+dirs[2][1]*700*e; f = smooth((lt-d*.55)/(d*.45))
    cv.save(); cam(cv, 540+(fx-540)*f, 800+(fy-800)*f, 1-.12*smooth(lt/.6)+.6*f, 0)
    for s_ in (-1, 1): nucleus(cv, 540+s_*(230+90*e), 800+s_*(-40)+s_*220*e, cluster(34, 140, 21), 36, t, .2)
    for i, (dx, dy) in enumerate(dirs):
        if lt < .25+.12*i: continue
        x, y = 540+dx*700*e, 800+dy*700*e; neutron(cv, x, y, 46, (dx*190, dy*190))
        cv.drawCircle(x, y-92, 40, pt('#ffd23f')); cv.drawCircle(x, y-92, 40, pt('#10131c', 1, 6)); text(cv, str(i+1), x, y-74, 52, '#10131c', 900)
    cv.restore()

def s11(cv, t, lt, d):          # har biri boshqa yadroni sindiradi
    micro(cv, t); u = smooth(lt/d)
    cv.save(); cam(cv, 540, 820, 1.0-.08*u, -12+12*u)
    T_ = [(230, 520), (850, 560), (600, 1120)]; src = (170, 1060); hit = d*.5
    for i, (x, y) in enumerate(T_):
        a = lt-hit-.1*i
        if a <= 0:
            nucleus(cv, x, y, SMALL, 38, t, .2+1.2*cl((a+.2)/.2)); k = ein(cl(lt/(hit+.1*i))); sx, sy = (540, 800)
            nx, ny = sx+(x-sx)*k, sy+(y-sy)*k; neutron(cv, nx, ny, 34, ((x-sx)*.25*k, (y-sy)*.25*k))
        else:
            s = eout(a/.6); an = math.atan2(y-820, x-540)+1.57
            halo(cv, x, y, 90+200*s, '#ffc45a', .9*cl(1-a/.9))
            for q in (-1, 1): nucleus(cv, x+q*(50+90*s)*math.cos(an), y+q*(50+90*s)*math.sin(an), SMALL[::2], 36, t, .2)
            for j in range(3): b = an+j*2.1+i; neutron(cv, x+math.cos(b)*380*a, y+math.sin(b)*380*a, 24, (math.cos(b)*90, math.sin(b)*90))
    cv.restore()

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
def s12(cv, t, lt, d):          # 1,2,4,8,16
    board(cv, t)
    at = [wt(12, i)-ST[12] for i in range(len(SENT[12]))]
    grow = 0
    for i in range(1, 5): grow += cl((lt-at[i]+.25)/.3)
    z = 1.5-.5*smooth(grow/4)
    cv.save(); cam(cv, 540, 430+360*smooth(grow/4), z, 0, 540, 790)
    tree(cv, t, 4, grow, 540, 420, 170, 980)
    cv.restore()
    n = sum(lt >= a-.05 for a in at)
    if n: title(cv, str(2**(n-1)), 1180, (lt-at[n-1]+.05)/.22, 150)
def s13(cv, t, lt, d):          # zanjir reaksiyasi
    board(cv, t); u = smooth(lt/d)
    cv.save(); cam(cv, 540, 800, 1.15-.25*u, 10*u)
    tree(cv, t, 7, 4+3*eout(lt/(d*.85)), 540, 480, 100, 1300)
    cv.restore()
    halo(cv, 540, 800, 900, '#ffb347', .18*u)
    title(cv, '«ЦЕПНАЯ РЕАКЦИЯ»', 340, lt/.35, 72); text(cv, 'реаксияи занҷирӣ', 540, 1230, 58, '#ffffff', 900, a=cl((lt-.9)/.3), out='#10131c', ow=14)

def lump(cv, t, n, cx, cy, R_c, leak, hit=0.):
    """uran bo'lagi: yadrolar va uchayotgan neytronlar"""
    pos = [(cx+R_c*math.sqrt((i+.5)/n)*math.cos(i*2.399), cy+R_c*math.sqrt((i+.5)/n)*math.sin(i*2.399)) for i in range(n)]
    halo(cv, cx, cy, R_c*1.5, '#8dff70', .25+.5*hit)
    cv.drawCircle(cx, cy, R_c+55, pt('#8dff70', .5, 5))
    for i, (x, y) in enumerate(pos): nucleus(cv, x+4*math.sin(t*9+i), y+4*math.cos(t*8+i), SMALL[::2], 14, t, .1)
    return pos
def s14(cv, t, lt, d):          # uran kam - neytronlar qochadi
    micro(cv, t, ('#04121c', '#0a2a36', '#06151f')); u = smooth(lt/d)
    cv.save(); cam(cv, 540, 800, 1.45-.45*u, -8*u)
    lump(cv, t, 6, 540, 800, 130, 1)
    for i in range(9):
        a = (lt*.9+i*.17) % 1.3; an = i*2.4+.6; r = 40+760*a
        x, y = 540+r*math.cos(an), 800+r*math.sin(an); neutron(cv, x, y, 22, (90*math.cos(an), 90*math.sin(an)))
    cv.restore()
    title(cv, 'УРАН КАМ', 360, (lt-.3)/.3, 80, '#ffffff')
    if lt > d*.55: text(cv, 'занҷир қатъ мешавад', 540, 1230, 54, '#ff8a70', 900, a=cl((lt-d*.55)/.3), out='#10131c', ow=12)
def s15(cv, t, lt, d):          # miqdori kofi
    micro(cv, t, ('#04160e', '#0a3624', '#06150f'), '#8dff70'); u = smooth(lt/d)
    n = 6+int(26*smooth(lt/(d*.75))); R_c = 130*math.sqrt(n/6)
    cv.save(); cam(cv, 540, 800, 1.0-.06*u, 14*u-7)
    pos = lump(cv, t, 32 if n > 32 else n, 540, 800, R_c, 0, u)
    for i in range(int(3+20*u)):
        a = (lt*2.2+rnd(i, 1)) % 1; j = int(rnd(i, 2)*len(pos)); k = int(rnd(i, 3)*len(pos)); (x0, y0), (x1, y1) = pos[j], pos[k]
        neutron(cv, x0+(x1-x0)*a, y0+(y1-y0)*a, 17); halo(cv, x1, y1, 80, '#ffd27a', .9*cl((a-.7)/.3))
    cv.restore()
def s16(cv, t, lt, d):          # критическая масса - tarozi
    board(cv, t)
    k = smooth(lt/(d*.6)); cx, cy, r = 540, 960, 360
    def arc(a0, sw, c, w): p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(cx-r, cy-r, cx+r, cy+r), a0, sw); cv.drawPath(p, pt(c, 1, w))
    cv.save(); cam(cv, 540, 780, .92+.1*eout(lt/.7), 0, 540, 780)
    arc(180, 180, '#10131c', 92); arc(182, 110, '#4aa3df', 66); arc(294, 64, '#ff5a3a', 66)
    for i in range(13): a = math.radians(180+i*15); ink(cv, [(cx+(r-60)*math.cos(a), cy+(r-60)*math.sin(a)), (cx+(r-90)*math.cos(a), cy+(r-90)*math.sin(a))], 6, '#e8f6ff')
    a = math.radians(188+140*k+(3*math.sin(t*30) if k > .95 else 0))
    arrow(cv, cx, cy, math.degrees(a), r-50, 26, '#ffffff'); cv.drawCircle(cx, cy, 40, pt('#ffd23f')); cv.drawCircle(cx, cy, 40, pt('#10131c', 1, 8))
    text(cv, 'КАМ', cx-250, cy+100, 50, '#9fd8ff', 900, out='#10131c', ow=12); text(cv, 'КОФӢ', cx+250, cy+100, 50, '#ff8a70', 900, out='#10131c', ow=12)
    cv.restore()
    title(cv, '«КРИТИЧЕСКАЯ МАССА»', 380, lt/.35, 66)
    if k > .9: halo(cv, 780, 720, 200, '#ff5a3a', .5+.3*math.sin(t*14))

def s17(cv, t, lt, d):          # bombaga qaytamiz (boshqa tomondan) -> sxema: uran jamlanadi
    if lt < d*.36:
        u = smooth(lt/(d*.36))
        hangar(cv); view(138-24*u, 250+130*u, 1.75+.5*u, (-40, 150, 0), (540, 800)); ground_shadow(cv, -30, 0, 250, 130); stand(cv); bomb(cv, Mt(0, 190, 0))
        p = R(10, 190, 120); halo(cv, float(p[0]), float(p[1]), 60+200*u, '#8dff70', .8*u); return
    a = lt-d*.36; squeeze = ein(cl((a-.45)/.5))
    micro(cv, t, ('#04160e', '#0a3624', '#06150f'), '#8dff70')
    kx, ky = jit(t, 20*math.exp(-(a-.95)/.3) if a > .95 else 0)
    cv.save(); cam(cv, 540+kx, 800+ky, 1.0+.25*smooth((a-.9)/1.5), 0)
    for i in range(5):
        an = i*1.2566-1.57; r = 330*(1-squeeze)+40*(i % 2)*(1-squeeze)
        lx, ly = 540+r*math.cos(an), 800+r*math.sin(an)
        for dx, dy, c in SMALL: ball(cv, lx+dx*.9, ly+dy*.9, 30, (P_R, N_B)[c])
        if squeeze < .9: arrow(cv, 540+(r+210)*math.cos(an), 800+(r+210)*math.sin(an), math.degrees(an)+180, 110, 30, '#ffe27a')
    if a > .95: halo(cv, 540, 800, 420, '#fff1a8', .65*cl((a-.95)/.3))
    cv.restore()
    text(cv, 'уран якбора ҷамъ мешавад', 540, 360, 60, '#ffffff', 900, a=cl((a-.2)/.3), out='#10131c', ow=14)
def s18(cv, t, lt, d):          # milliondan bir soniya - sekundomer
    board(cv, t); u = smooth(lt/d)
    cv.save(); cv.translate(0, 0)
    tree(cv, t, 7, 1+6*ein(lt/(d*.9))**.5, 540, 700, 80, 1000)
    cv.restore()
    cx, cy = 540, 460
    cv.drawCircle(cx, cy, 165, pt('#f2f6fa')); cv.drawCircle(cx, cy, 165, pt('#10131c', 1, 14)); box(cv, cx-24, cy-212, cx+24, cy-168, ST_, .2, 6)
    for i in range(60): a = i*6.283/60; ink(cv, [(cx+140*math.cos(a), cy+140*math.sin(a)), (cx+(122 if i % 5 == 0 else 132)*math.cos(a), cy+(122 if i % 5 == 0 else 132)*math.sin(a))], 5 if i % 5 == 0 else 2.5)
    p = skia.Path(); p.moveTo(cx, cy); p.arcTo(skia.Rect.MakeLTRB(cx-118, cy-118, cx+118, cy+118), -90, 7, False); p.close(); cv.drawPath(p, pt('#e8321c'))
    arrow(cv, cx, cy, -90+7*cl(lt/d), 120, 10, '#e8321c'); cv.drawCircle(cx, cy, 16, pt('#10131c'))
    text(cv, '0,000001 с', 540, 1240, 80, '#ffd23f', 900, a=cl((lt-.6)/.3), out='#10131c', ow=16)

def s19(cv, t, lt, d):          # olov, zarba to'lqini, radiatsiya
    ws = [wt(19, 0)-ST[19], wt(19, 1)-ST[19], wt(19, 4)-ST[19]]
    grad(cv, 0, 1920, ['#0d0a12', '#1a1016', '#050406'])
    Y = (290, 615, 940); names = ('ОТАШ', 'МАВҶИ ЗАРБА', 'РАДИАТСИЯ')
    for i in range(3):
        a = lt-max(0, ws[i]-.15)
        if a <= 0: continue
        e = back(cl(a/.3), 1.4); y = Y[i]; cv.save(); cv.translate((1-e)*(900 if i % 2 else -900), 0)
        rr(cv, 300, y, 1010, y+300, 34, pt(('#3a0e06', '#0c2038', '#14240a')[i])); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(304, y+4, 1006, y+296))
        if i == 0:
            cloud(cv, [(470+170*k, y+300-20*(k % 2), 130, 210+30*math.sin(t*9+k*2)) for k in range(3)], FIRE, 131+int(t*10) % 3, 1.4, (0, -1), lambda X, Y_, n: np.clip((Y_-y-40)/280+(n-.5)*1.3, 0, 1), 1, .25, 55)
        elif i == 1:
            for k in range(4): r = ((a*1.1+k*.25) % 1)*520; cv.drawCircle(380, y+150, r, pt('#bfe6ff', 1-r/520, 16, 2))
            mount(cv, y+280, 60, '#24344a', 2.0)
        else:
            for k in range(14): an = -1.2+k*.185; ph = (a*1.6+k*.37) % 1; x0 = 420+620*ph*math.cos(an); y0 = y+150+620*ph*math.sin(an)*.6; ink(cv, [(x0, y0+8*math.sin(k)), (x0+60*math.cos(an), y0+36*math.sin(an))], 7, '#b8ff6a', .9)
            cv.drawCircle(420, y+150, 78, pt('#ffd23f'))
            for k in range(3): p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(358, y+88, 482, y+212), -120+k*120, 60); p.lineTo(420, y+150); p.close(); cv.drawPath(p, pt('#10131c'))
            cv.drawCircle(420, y+150, 17, pt('#10131c')); cv.drawCircle(420, y+150, 9, pt('#ffd23f'))
        cv.restore(); rr(cv, 300, y, 1010, y+300, 34, pt('#e8eef4', 1, 7))
        text(cv, names[i], 655, y+282, 46, '#ffffff', 900, out='#10131c', ow=12); cv.restore()

def s20(cv, t, lt, d):          # hayratovar
    grad(cv, 0, 1920, ['#05060c', '#0c1222', '#030308'])
    halo(cv, 540, 780, 200+420*smooth(lt/d), '#ffd23f', .5)
    z = 1+.5*smooth(lt/d); cv.save(); cv.translate(540, 780); cv.scale(z, z); cv.rotate(4*math.sin(t*3)); text(cv, '?', 0, 170, 480, '#ffd23f', 900, out='#10131c', ow=30); cv.restore()
    for i in range(60): an = rnd(i, 1)*6.283; r = 900*((rnd(i, 2)-lt*.5) % 1); cv.drawCircle(540+r*math.cos(an), 780+r*math.sin(an), 2+4*rnd(i, 3), pt('#ffe9a0', .7))

def s21(cv, t, lt, d):          # 1 grammdan kam
    grad(cv, 0, 1920, ['#141b28', '#2a3446', '#0c1018']); halo(cv, 540, 600, 700, '#fff0c8', .25)
    u = smooth(lt/d)
    cv.save(); cam(cv, 540+180*(1-smooth(lt/1.6))*-1+0, 860, 1.3-.3*eout(lt/1.4), 0, 540, 860)
    drop = wt(21, 2)-ST[21]; a = lt-drop; tilt = -7*eout(a/.5)*(1+.5*math.exp(-a/.5)*math.cos(a*11)) if a > 0 else 0
    plate(cv, [(490, 1180), (590, 1180), (565, 720), (515, 720)], ST_, .2, ol=5); box(cv, 390, 1170, 690, 1230, ST_, .1, 14)
    cv.save(); cv.translate(540, 720); cv.rotate(tilt); box(cv, -390, -18, 390, 18, CR_, .2, 8)
    for s_ in (-1, 1):
        cv.save(); cv.translate(s_*360, 0); cv.rotate(-tilt)
        for q in (-105, 105): ink(cv, [(0, 0), (q, 250)], 5, '#cfd8e2')
        cv.drawOval(skia.Rect.MakeLTRB(-130, 232, 130, 282), pt('#aab6c4')); cv.drawOval(skia.Rect.MakeLTRB(-130, 232, 130, 282), pt('#10131c', 1, 5))
        if s_ == -1:      # qog'oz qisqich ~ 1 g
            P = [(-30, 222), (48, 222), (62, 236), (48, 250), (-52, 250), (-68, 232), (-50, 212), (34, 212), (46, 228), (30, 238), (-36, 238)]
            ink(cv, cat(P, False, 8), 14, '#10131c', v=0); ink(cv, cat(P, False, 8), 8, '#dfe7ee', v=0)
        elif a > 0: halo(cv, 0, 240, 90, '#ffd27a', .9); ball(cv, 0, 240, 12, P_R)
        cv.restore()
    cv.restore(); disk(cv, 540, 720, 34, BLK, .2)
    if a <= .1:
        px, py = 900, 700+260*eout(cl(lt/max(.3, drop)))-0
        ball(cv, px, py, 12, P_R); halo(cv, px, py, 60, '#ffd27a', .9); tweezers(cv, px+4, py-4, -55, .95, 16)
    elif a < .7: o = eout(a/.5); tweezers(cv, 904+220*o, 956-380*o, -55, .95, 16+26*o)
    cv.restore()
    text(cv, 'ҲИРОСИМА, 1945', 540, 350, 62, '#ffffff', 900, out='#10131c', ow=14)
    title(cv, '< 1 грамм', 470, (lt-drop)/.3, 104)
    if a > .5: label(cv, 'қоғазгирак ≈ 1 г', 300, 1245, 190, 990, 40)

def plant(cv, t, lt):
    grad(cv, 0, 1150, ['#3c7fc4', '#9fd0ee', '#fdf0d0']); halo(cv, 880, 380, 320, '#fff3b0', .9)
    mount(cv, 1060, 170, '#7fa0be', 5.2, '#f5fbff'); grad(cv, 1050, 1920, ['#6f9a52', '#47662f', '#1c2a14'], rect=(0, 1065, 1080, 1920))
    for cx, h, w in ((300, 520, 190), (640, 440, 160)):
        base = 1110; top = base-h
        cloud(cv, [(cx+20*math.sin(t+i)+i*30, top-40-i*85-(t*40) % 85, 110+i*34, 75+i*18) for i in range(3)], [(0, '#9fb4c8'), (.5, '#e2ecf4'), (1, '#ffffff')], cx, .9, (-.4, -.9), None, .93, .25, 55)
        P = cat([(cx-w, base), (cx-w*.62, base-h*.45), (cx-w*.55, base-h*.75), (cx-w*.66, top), (cx, top+14), (cx+w*.66, top), (cx+w*.55, base-h*.75), (cx+w*.62, base-h*.45), (cx+w, base)], False, 10)
        cv.drawPath(sp(P), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(cx-w, 0), skia.Point(cx+w, 0)], [col('#7d868f'), col('#e8ecef'), col('#b9c1c8'), col('#545c66')], [0, .3, .62, 1]))); ink(cv, P, 6, close=True)
        for i in range(1, 6): ink(cv, [(cx-w*.6, top+i*h*.16), (cx+w*.6, top+i*h*.16)], 2, '#5a626c', .5)
    cyl(cv, 800, 1010, 1040, 70, WH)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(800, 865, 1010, 1075), 180, 180); p.close(); cv.drawPath(p, pt('#d8dee4')); cv.drawPath(p, pt('#10131c', 1, 6))
def s22(cv, t, lt, d):          # nerugoh
    u = smooth(lt/d); cv.save(); cam(cv, 660-140*u, 850-60*u, 1.4-.38*u, 0)
    plant(cv, t, lt); cv.restore()
    title(cv, 'НЕРӮГОҲИ АТОМӢ', 360, (lt-.2)/.35, 70)
def s23(cv, t, lt, d):          # boshqaruv sterjenlari -> chiroqlar
    board(cv, t)
    u = cl((lt-.15)/(d*.45)); depth = 420*smooth(u)
    cv.save(); cam(cv, 540, 800, 1.18-.18*eout(lt/(d*.6)), 0)
    lights = wt(23, len(SENT[23])-2)-ST[23]; a = lt-lights
    rr(cv, 150, 430, 790, 1100, 60, pt('#123a5c')); rr(cv, 150, 430, 790, 1100, 60, pt('#cfe7ff', 1, 9))
    xs = (230, 390, 550, 710)
    for i, x in enumerate(xs): rr(cv, x-26, 640, x+26, 1060, 12, pt('#3fa34d')); rr(cv, x-26, 640, x+26, 1060, 12, pt('#e8f6ff', 1, 4))
    for i in range(16):
        ph = (lt*1.3+rnd(i, 1)) % 1; j = int(rnd(i, 2)*3); x0, x1 = (xs[j], xs[j+1]) if i % 2 else (xs[j+1], xs[j]); y = 660+rnd(i, 3)*360
        stop = y < 540+depth; q = min(ph, .5) if stop else ph
        if not (stop and ph > .5): neutron(cv, x0+(x1-x0)*q, y, 14)
    for x in (310, 470, 630): rr(cv, x-20, 300+depth*.55, x+20, 640+depth, 8, pt('#8d98a4')); rr(cv, x-20, 300+depth*.55, x+20, 640+depth, 8, pt('#10131c', 1, 5)); arrow(cv, x, 330+depth*.55-110, 90, 90, 18, '#ffe27a') if u < 1 else None
    text(cv, 'стерженҳо нейтронро фурӯ мебаранд', 470, 1185, 38, '#e8f6ff', 800, a=cl((lt-.6)/.3), out='#10131c', ow=10)
    # lampalar
    for i in range(3):
        x, y = 920, 480+i*240; on = cl((a-.15*i)/.12)
        ink(cv, [(790, 760), (850, 760), (850, y+70), (x, y+70)], 8, '#ffd23f' if on > .5 else '#56708a')
        halo(cv, x, y, 150, '#ffe27a', .9*on); cv.drawCircle(x, y, 56, pt('#fff3a0' if on > .5 else '#5a6a7a')); cv.drawCircle(x, y, 56, pt('#10131c', 1, 7)); box(cv, x-26, y+50, x+26, y+86, ST_, .2, 6)
    cv.restore()
    title(cv, 'БАРҚ', 350, a/.3, 100)
def s24(cv, t, lt, d):          # hammasi: tez takror
    n = 4; k = min(n-1, int(lt/(d/n))); a = lt-k*d/n
    fn, at = ((s02, 1.0), (s07, 2.4), (s13, 1.6), (s22, 1.2))[k]
    i = (2, 7, 13, 22)[k]; z = 1+.12*(1-eout(a/.25))
    cv.save(); cv.translate(540, 800); cv.scale(z, z); cv.translate(-540, -800); fn(cv, t, at+a*.6, ST[i+1]-ST[i]); cv.restore()
def s25(cv, t, lt, d):          # savol: foyda yoki zarar
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, 1080, 800))
    boom_day(cv, t, 3.0+lt*.25, d); cv.restore()
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 800, 1080, 1920)); cv.translate(0, 330); plant(cv, t, lt); cv.restore()
    ink(cv, [(-10, 800), (1090, 800)], 22, '#10131c'); ink(cv, [(-10, 800), (1090, 800)], 10, '#ffd23f')
    title(cv, 'ЗАРАР?', 330, lt/.35, 110, '#ff6a50'); title(cv, 'ФОИДА?', 1130, (lt-.5)/.35, 110, '#8dff70')
    title(cv, 'Дар шарҳ навис!', 1260, (lt-1.6)/.35, 56, '#ffffff')

FN = [s00, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25]
SC = [(ST[i], f) for i, f in enumerate(FN)]+[(BOOM1, boom_day), (BOOM2, boom_night)]
SC.sort(key=lambda q: q[0])
def frame(cv, t):
    i = max(k for k, s in enumerate(SC) if t >= s[0]); t0, fn = SC[i]; t1 = SC[i+1][0] if i+1 < len(SC) else END
    cv.save(); fn(cv, t, t-t0, t1-t0); cv.restore()
    if i and t-t0 < .10 and fn not in (boom_day, boom_night): cv.drawColor(col('#fff4dc', .28*(1-(t-t0)/.10)))
    karaoke(cv, t, T); ilmafzo(cv)

N = int(END*30)
if __name__ == '__main__': run(frame, N, HERE, T)
