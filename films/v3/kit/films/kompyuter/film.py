"""«Компютер чӣ тавр кор мекунад?» — 1080x1920, 60 fps.
python3 film.py still out/x.jpg v12.5 40   |  render n k  |  mix"""
import sys, os, json, math, random, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../../src'); sys.path.insert(0, HERE)
import numpy as np, cv2, skia
import storib as S                      # fon, sarlavha, yorliq, yordamchilar
import art as A
import reel2d
from reel2d import karaoke, load_subs, ilmafzo, post, font
from fx import cl, smooth, eout, ein, back
from core import col, pt, text

FPS = 60
load_subs(HERE+'/audio/subs.json')
W_ = json.load(open(HERE+'/audio/subs.json'))
SENT = [[]]
for w in W_:
    SENT[-1].append(w)
    if w[0][-1] in '.?!:': SENT.append([])
SENT = [x for x in SENT if x]; assert len(SENT) == 32, len(SENT)

HOOK_LEN, FIN_LEN = 2.0, 3.4
G1 = (SENT[0][-1][2]+SENT[1][0][1])/2; G2 = (SENT[29][-1][2]+SENT[30][0][1])/2
def T(v): return v+.15+(HOOK_LEN if v > G1 else 0)+(FIN_LEN if v > G2 else 0)
ST = [T(x[0][1])-.12 for x in SENT]; ST[0] = 0.
HOOK = T(SENT[0][-1][2])+.12; FIN = T(SENT[29][-1][2])+.2; END = T(SENT[-1][-1][2])+2.0; N = int(END*FPS)
def word(k, start):
    for w in SENT[k]:
        if w[0].lower().strip('«»,.').startswith(start): return T(w[1])
    raise KeyError(start)
OFF = word(29, 'хомӯш')                  # kompyuter o'chadigan lahza
ON1, ZERO = T(SENT[10][0][1]), T(SENT[12][0][1])

# ---------------- yordamchilar
def bg(c, t, dim=0., tint='#060a14'): S.bg(c, t, dim, tint)
def pop(c, x, y, k):
    z = back(cl(k), 1.9); c.translate(x, y); c.scale(z, z); c.translate(-x, -y)
def head(c, s, lt, y=360, size=84, color='#ffd23f', t0=.1):
    k = (lt-t0)/.35
    if k <= 0: return
    c.save(); pop(c, 540, y-30, k); S.head(c, s, y, size, color); c.restore()
def tag(c, s, lt, x, y, tx, ty, size=58, t0=0.):
    k = (lt-t0)/.35
    if k <= 0: return
    c.save(); pop(c, x, y, k); S.tag(c, s, x, y, tx, ty, size); c.restore()
def lerp(a, b, k): return a+(b-a)*k

def case_bg(c, t, a=0., dim=.55, on=True):
    bg(c, t, .2); A.case(c, 540, 1000, .9, a, on); c.drawColor(col('#05080f', dim))

def pull(c, t, lt, d, part, home, hs, fin, fs, grip=None, hr=0., fr=0.):
    """qism korpusdagi joyidan ikki marta tortilib chiqadi va markazga keladi.
    part(c, x, y, s, rot); grip=(xl,xr,y,top,side) yakuniy holatdagi koordinatalar"""
    g_in = eout(lt/.35); t1, t2, tr = .42, .78, 1.05
    tug = sum(math.sin(cl((lt-q)/.26)*math.pi)*a for q, a in ((t1, 16), (t2, 28)))
    k = smooth((lt-tr)/.75)
    jit = math.sin(lt*90)*6*math.exp(-max(0, lt-tr)/.12) if lt > tr else 0
    x = lerp(home[0], fin[0], k)+jit; y = lerp(home[1], fin[1], k)-tug*(1-k); s = lerp(hs, fs, k); r = lerp(hr, fr, k)
    if k >= 1: y += 9*math.sin((lt-tr-.75)*2.2)
    if lt < tr+.5: A.glow(c, home[0], home[1], 190, '#7fe8ff', .5*(1-cl((lt-tr)/.5)))
    part(c, x, y, s, r)
    if grip:
        xl, xr, gy, top, side = grip; op = 160*(1-eout((lt-.16)/.24)); z = s/fs
        c.save(); c.translate(x, y); c.rotate(r-fr); c.scale(z, z); c.translate(-fin[0], -fin[1]); c.translate(side*700*(1-g_in), -500*(1-g_in))
        A.gripper(c, xl-op, xr+op, gy, top, side); c.restore()
    if tr < lt < tr+.6: S.sparks(c, home[0], home[1], 60+260*eout((lt-tr)/.6), n=14) if lt < tr+.18 else None
    return k

def zeros_ones(c, t, n, seed, y0=420, y1=1600, a=.5, speed=120, color='#7ff5c0'):
    g = random.Random(seed)
    for i in range(n):
        x, y, s = g.uniform(0, 1080), g.uniform(y0, y1), g.uniform(24, 80)
        y = y0+(y-y0+t*speed*(.3+s/90)) % (y1-y0)
        text(c, '01'[(g.randrange(2)+int(t*3+i)) % 2], x, y, s, color, 900, a=a*(.25+.75*s/80))

def along(q, u):
    """siniq chiziq bo'ylab nuqta"""
    L = [math.dist(a, b) for a, b in zip(q, q[1:])]; r = (u % 1)*sum(L)
    for (a, b), l in zip(zip(q, q[1:]), L):
        if r <= l: return lerp(a[0], b[0], r/l), lerp(a[1], b[1], r/l)
        r -= l
    return q[-1]
def flow_line(c, q, t, color='#38d8ff', n=3, sp=.9):
    A.line(c, q, color, 22, .45, 12); A.line(c, q, color, 9); A.line(c, q, '#ffffff', 3)
    for i in range(n): x, y = along(q, t*sp+i/n); A.glow(c, x, y, 44, '#ffffff', .95)

# ---------------- sahnalar
def s_title(c, t, lt, d):
    bg(c, t, .1)
    for k, (fn, a) in enumerate(((lambda: A.monitor(c, 470, 850, .72), 0), (lambda: A.case(c, 830, 1100, .48, t*9), .12), (lambda: A.keyboard(c, 450, 1290, .7), .24))):
        c.save(); c.translate(0, 700*(1-back(cl((lt+.35-a)/.5), 1.3))); fn(); c.restore()
    head(c, 'КОМПЮТЕР', lt+.4, 350, 130); head(c, 'чӣ тавр кор мекунад?', lt, 455, 66, '#ffffff', .25)

PRESS = .85
def s_press(c, t, lt, d):
    on = lt > PRESS
    bg(c, t, .25 if on else .55)
    k = smooth((lt-1.25)/.75); z = lerp(1.75, 1.0, k); fx, fy = lerp(705, 540, k), lerp(640, 900, k)
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-fx, -fy)
    A.case(c, 540, 1000, .9, max(0, lt-PRESS)**2*9, on)
    px, py = 540+372*.9, 1000-505*.9
    a = smooth(lt/(PRESS-.05)); b = smooth((lt-PRESS-.25)/.4)
    hx, hy = lerp(px+330, px+3, a)+b*500, lerp(py+420, py+3, a)+b*300
    if lt > PRESS:
        u = lt-PRESS; A.glow(c, px, py, 120+500*u, '#bfefff', max(0, .9-u*1.4))
        for j in range(2): c.drawCircle(px, py, 40+900*(u-j*.12) if u > j*.12 else 0, pt('#7fe8ff', max(0, .8-u*1.3), 8))
    A.arm_seg(c, (hx+520, hy+620), (hx+240, hy+170), 80); A.arm_seg(c, (hx+240, hy+170), (hx+40, hy+40), 56); A.joint(c, hx+240, hy+170, 52); A.joint(c, hx+48, hy+48, 36)
    A.line(c, [(hx, hy), (hx+40, hy+40)], '#c9d2dc', 30); c.drawCircle(hx, hy, 29, pt('#14171d'))
    c.restore()
    if on: c.drawColor(col('#dff4ff', .55*max(0, 1-(lt-PRESS)/.22))); head(c, 'ПАХШ!', lt-PRESS, 1240, 150, '#6fe0ff', 0)

def s_billion(c, t, lt, d):
    bg(c, t, .25)
    c.save(); z = 1.0+.55*smooth(lt/d); c.translate(540, 900); c.scale(z, z); c.translate(-540, -lerp(900, 850, smooth(lt/d)))
    A.case(c, 540, 1000, .9, t*14)
    g = random.Random(4)
    for i in range(14):
        q = [(g.uniform(300, 700), g.uniform(560, 1350))]
        for _ in range(3):
            x, y = q[-1]; q.append((min(760, max(280, x+g.choice((-1, 1))*g.uniform(40, 150))), y) if len(q) % 2 else (x, min(1400, max(540, y+g.choice((-1, 1))*g.uniform(50, 170)))))
        if lt > i*.13: flow_line(c, q, t+i*.37, ('#38d8ff', '#ffd23f', '#8dff9a')[i % 3], 2, 1.6)
    c.restore()
    zeros_ones(c, t, 40, 8, a=.6*cl(lt-.8), speed=260)
    n = int(10**(9*cl((lt-.3)/max(.1, d*.7))))
    head(c, f'{n:,}'.replace(',', ' ') if n < 10**9 else 'МИЛЛИАРДҲО', lt, 340, 110, '#8dff9a')

def s_case(c, t, lt, d):
    bg(c, t, .15)
    k = smooth((lt-1.35)/.8); tug = sum(math.sin(cl((lt-q)/.24)*math.pi)*a for q, a in ((.75, 26), (1.05, 40)))
    A.case(c, 470, 1010, .86, t*9)
    dx = lerp(470, 905, k)+tug*(1-k); g_in = eout((lt-.4)/.35)
    c.save(); c.translate(dx, 990); c.skew(0, -.14*k); w = lerp(268, 105, k); hh = lerp(465, 430, k)
    A.box(c, -w, -hh, w, hh, 20, ('#4a5a70', '#1a2230'), depth=18, sh=True) if k > .5 else c.drawPath(A.RR(-w, -hh, w, hh, 20), pt('#9fd4ff', .28))
    A.rect(c, -w+25, -hh+25, w-25, hh-25, '#8fd8ff', .2, 10); A.line(c, [(-w*.5, -370), (w*.2, -130)], '#ffffff', 10, .5); c.drawPath(A.RR(-w, -hh, w, hh, 20), pt('#cfe8ff', .9, 5))
    if lt > .4:
        c.translate(600*(1-g_in), -100*(1-g_in)); c.skew(0, .14*k); A.gripper(c, -w-0, w, -190, -430, 1)
    c.restore()
    sx, sy = 214, 561
    if lt < 1.3:
        a = eout(lt/.3); away = ein((lt-.8)/.45)
        A.screw(c, sx, sy, 20, t*22 if lt > .3 else 0); A.driver(c, sx-500*(1-a)-500*away, sy+80*(1-a), 150, .62)
        if .3 < lt < .8: A.spin_arrow(c, sx, sy, 46)
    head(c, '«КОРПУС»', lt, 340, 100, t0=1.2)

def psu_part(c, x, y, s, r, t=0.): A.psu(c, x, y, s, t*9)
def s_psu(c, t, lt, d):
    case_bg(c, t, t*9)
    for i, (x, y) in enumerate(((330, 1300), (560, 1300), (330, 1455))):
        if lt < 1.0: A.screw(c, x, y-90*ein((lt-.5)/.4), 18, t*24)
    k = pull(c, t, lt, d, lambda c_, x, y, s, r: A.psu(c_, x, y, s, t*9), (441, 1378), .38, (500, 1000), 1.02, (164, 800, 990, 735, 1))
    tag(c, '«БЛОК ПИТАНИЯ»', lt, 390, 370, 420, 790, t0=1.8)

def s_volt(c, t, lt, d):
    bg(c, t, .45); A.psu(c, 520, 930, .72, t*14)
    w = [(70+i*8, 560-120*math.sin(i*.2-t*9)*(1 if i < 52 else .4)) for i in range(62)]
    n = max(2, int(62*cl(lt/.8))); A.line(c, w[:n], '#ff5a3a', 26, .5, 12); A.line(c, w[:n], '#ff5a3a', 11); A.line(c, w[:n], '#ffffff', 4)
    if lt > .8:
        flow_line(c, w[-1:]+[(560, 700)], t, '#ff5a3a', 1)
        e = 640+400*cl((lt-1.0)/.7); flow_line(c, [(640, 1140), (640, 1270), (e, 1270)], t, '#6dff8a', 4, .7)
    head(c, '220 В → 12 В', lt, 340, 96)
    if lt > .5: text(c, 'аз розетка: баланд ва мавҷнок', 540, 740, 40, '#ffb0a0', 900, out='#0a0e18', ow=10)
    if lt > 1.4: text(c, 'ба компютер: паст ва ҳамвор', 540, 1225, 44, '#a8ffb8', 900, out='#0a0e18', ow=10)

def s_mobo(c, t, lt, d):
    case_bg(c, t, t*9)
    for i, (x, y) in enumerate(((270, 585), (740, 585), (270, 1150), (740, 1150))):
        if lt < 1.0: A.screw(c, x, y-70*ein((lt-.45)/.4), 16, t*24+i)
    pull(c, t, lt, d, lambda c_, x, y, s, r: A.motherboard(c_, x, y, s), (504, 865), .58, (540, 1010), .9, (162, 918, 900, 560, 1))
    tag(c, '«МАТЕРИНСКАЯ ПЛАТА»', lt, 540, 300, 300, 640, 56, t0=1.8)

def s_signals(c, t, lt, d):
    bg(c, t, .35); c.save(); z = 1.15+.2*smooth(lt/d); c.translate(540, 900); c.scale(z, z); c.translate(-540, -830)
    A.motherboard(c, 540, 1010, .9)
    for i, q in enumerate(([(537, 806), (537, 990), (415, 1090), (415, 1110)], [(537, 806), (690, 806), (760, 740)], [(537, 806), (400, 806), (400, 1000), (520, 1180), (750, 1280)], [(537, 806), (250, 700), (200, 760)])):
        if lt > i*.3: flow_line(c, q if int(t*1.2+i) % 2 else q[::-1], t+i*.3)
    c.restore(); head(c, 'РОҲҲОИ СИГНАЛ', lt, 340, 80, '#6fe0ff')

def s_cpu(c, t, lt, d):
    bg(c, t, .2); A.motherboard(c, 540, 1010, .9); c.drawColor(col('#05080f', .55))
    A.glow(c, 540, 950, 600, '#4fc8ff', .35*cl(lt-1.2))
    a = smooth((lt-.1)/.3); A.line(c, [(720, 900), (720+60*a, 900-190*a)], '#c2ccd8', 16)
    pull(c, t, lt, d, lambda c_, x, y, s, r: A.cpu(c_, x, y, s, r), (537, 806), .3, (540, 1010), 1.25, (228, 852, 1010, 680, 1), 0, -4)
    tag(c, '«ПРОЦЕССОР»', lt, 420, 370, 380, 800, 68, t0=1.8)

def s_die(c, t, lt, d):
    bg(c, t, .55)
    k = eout(lt/1.1)
    c.save(); c.translate(540, 960); z = lerp(.25, 1.0, k)+.12*smooth((lt-1.1)/(d-1.1)); c.scale(z, z); c.translate(-540, -960)
    A.die(c, 540, 960, 1.08, t)
    g = random.Random(int(t*12))
    for i in range(26): A.glow(c, g.uniform(110, 970), g.uniform(580, 1340), g.uniform(14, 40), '#ffffff', .75)
    c.restore()
    head(c, 'ДАР ДОХИЛИ МАҒЗ', lt, 340, 80); head(c, 'миллиардҳо «транзистор»', lt, 450, 56, '#6fe0ff', word(8, 'транз')-ST[8])

def s_trans(c, t, lt, d):
    bg(c, t, .55)
    one, zero = t >= ON1, t >= ZERO; off_part = t >= ST[11]
    for i, (y0, show) in enumerate(((400, 0.), (880, ST[11]-ST[9]))):
        a = back(cl((lt-show)/.35), 1.4)
        if a <= 0: continue
        c.save(); pop(c, 540, y0+230, (lt-show)/.35)
        S.panel(c, 60, y0, 1020, y0+450)
        A.transistor(c, 470, y0+270, 1.2, i == 0, t*1.3)
        if (i == 0 and one) or (i == 1 and zero):
            q = t-(ON1 if i == 0 else ZERO); c.save(); pop(c, 900, y0+250, q/.3); A.glow(c, 900, y0+250, 150, ('#8dff9a', '#ff8a70')[i], .6)
            text(c, ('1', '0')[i], 900, y0+310, 180, ('#8dff9a', '#ff8a70')[i], 900, out='#0a0e18', ow=20); c.restore()
        text(c, ('ҷараён ҳаст', 'ҷараён нест')[i], 540, y0+430, 42, ('#8dff9a', '#ff8a70')[i], 900)
        c.restore()
    head(c, 'КАЛИДЧА', lt, 330, 96)

def s_two(c, t, lt, d):
    bg(c, t, .6); zeros_ones(c, t, 120, 8, a=.6, speed=150)
    for i, (x, ch, cs) in enumerate(((330, '0', ('#2c333f', '#10141b')), (750, '1', ('#ffe08a', '#d79a10')))):
        k = (lt-.15-i*.35)/.4
        if k <= 0: continue
        c.save(); pop(c, x, 940, k); c.translate(0, 12*math.sin(t*3+i*3)); A.glow(c, x, 940, 320, '#5fd8ff', .35); A.box(c, x-170, 720, x+170, 1160, 60, cs, depth=40, sh=True); text(c, ch, x, 1050, 320, '#dfe8f5' if ch == '0' else '#171004', 900); c.restore()
    head(c, 'ФАҚАТ ДУ РАҚАМ', lt, 360, 82, '#8dff9a')

def s_abits(c, t, lt, d):
    press = lt > .35
    bg(c, t, .4); A.keyboard(c, 540, 1180, .92, 'A' if .35 < lt < .65 else None)
    if press:
        c.save(); pop(c, 540, 640, (lt-.35)/.35); A.glow(c, 540, 640, 330, '#ffd23f', .35); text(c, 'A', 540, 770, 370, '#ffffff', 900, out='#0a0e18', ow=26); c.restore()
    t0 = word(14, 'ҳашт')-ST[14]-.2
    if lt > t0:
        S.arrowh(c, 540, 870, 90, '#ffd23f', 60)
        for i, ch in enumerate('01000001'):
            k = (lt-t0-i*.11)/.3
            if k <= 0: continue
            x = 540+(i-3.5)*118; h = ch == '1'
            c.save(); pop(c, x, 990, k)
            if h: A.glow(c, x, 990, 110, '#ffd23f', .45)
            A.box(c, x-50, 924, x+50, 1046, 22, ('#ffe08a', '#d79a10') if h else ('#2c333f', '#10141b'), depth=16, sh=True); text(c, ch, x, 1016, 80, '#171004' if h else '#dfe8f5', 900); c.restore()
    head(c, 'ҲАРФИ «A»', lt, 340, 90)

def s_cooler(c, t, lt, d):
    case_bg(c, t, t*9)
    k = pull(c, t, lt, d, lambda c_, x, y, s, r: A.cooler(c_, x, y, s, t*9*cl(2-lt)), (490, 748), .31, (520, 1040), .95, (290, 752, 760, 752, 1))
    tag(c, '«КУЛЕР»', lt, 360, 350, 380, 800, 76, t0=1.8)

def s_heat(c, t, lt, d):
    bg(c, t, .35); A.cpu(c, 540, 1360, .62, 0, .85); A.cooler(c, 540, 870, .85, t*18*smooth(lt/.8))
    for k in (-1, 1):
        for j in range(3):
            x = 540+k*(265+j*70); q = [(x+k*24*math.sin(i*.9+j-t*7), 1220-i*55) for i in range(12)]
            flow_line(c, q, t*.8+j*.3, '#ff8a3a', 2)
            S.arrowh(c, q[-1][0], q[-1][1]-20-14*math.sin(t*8+j), -90, '#ffb060', 40)
    for i in range(10):
        u = (t*1.3+i/10) % 1; A.line(c, [(540-160+i*36, 560-150*u), (540-160+i*36, 520-150*u)], '#bfefff', 6, 1-u)
    head(c, 'ГАРМӢ БЕРУН МЕРАВАД', lt, 340, 66, '#6fe0ff')

def s_ram(c, t, lt, d):
    case_bg(c, t, t*9)
    k = smooth((lt-1.05)/.6)
    c.save(); c.translate(540, 1270); c.translate(0, 500*(1-eout(lt/.35))); A.box(c, -440, -24, 440, 46, 10, ('#3a424e', '#141920'), depth=20, sh=True); A.rect(c, -410, -6, 410, 14, '#05070a')
    for s_ in (-1, 1):
        c.save(); c.translate(s_*425, 30); c.rotate(s_*24*smooth((lt-.3)/.15)); A.box(c, -24, -116, 24, 0, 8, ('#eef2f7', '#8b95a3'), depth=14); c.restore()
    c.restore()
    pull(c, t, lt, d, lambda c_, x, y, s, r: A.ram(c_, x, y, s, r), (630, 730), .31, (540, 920), 1.1, (96, 984, 900, 796, 1), 90, 0)
    if lt > 1.5: S.arrowh(c, 540, 1140-14*math.sin(t*7), -90, '#8dff9a', 80)
    tag(c, '«ОПЕРАТИВНАЯ ПАМЯТЬ»', lt, 470, 370, 300, 830, 52, t0=1.8)

ITEMS = (('АКС', ('#4aa0f0', '#1f5594')), ('БОЗӢ', ('#ff6a5a', '#a8201c')), ('САЙТ', ('#ffd768', '#c98a14')))
def s_forget(c, t, lt, d):
    cut = word(18, 'бе')-ST[18]
    bg(c, t, .45); S.panel(c, 40, 430, 1040, 900); A.ram(c, 540, 760, .95)
    for i, (tx, cs) in enumerate(ITEMS):
        k = (lt-.2-i*.2)/.35
        if k <= 0: continue
        c.save(); pop(c, 300+i*240, 548, k); A.box(c, 210+i*240, 500, 390+i*240, 595, 22, cs, depth=14, sh=True); text(c, tx, 300+i*240, 566, 46, '#ffffff', 900, out='#0a0e18', ow=8); c.restore()
    text(c, 'барқ ҳаст — ҳама дар ёд', 540, 875, 42, '#8dff9a', 900)
    q = lt-cut
    if q > -.1:
        c.save(); pop(c, 540, 1180, (q+.1)/.35); S.panel(c, 40, 950, 1040, 1420)
        al = 1-cl((q-.25)/.3)
        c.saveLayerAlpha(None, int(90+165*al)); A.ram(c, 540, 1240, .95); c.restore()
        g = random.Random(1); u = max(0, q-.25)
        for i in range(150):
            x, y = g.uniform(100, 980), g.uniform(990, 1200); vx, vy = g.uniform(-60, 60), g.uniform(-40, 90); cc = g.choice(('#4aa0f0', '#ff6a5a', '#ffd768')); a = g.uniform(.3, .9); w, h = g.uniform(8, 22), g.uniform(8, 22)
            if u > 0 and u < 2.2: A.rect(c, x+vx*u, min(1350, y+vy*u+60*u*u), x+vx*u+w, min(1350, y+vy*u+60*u*u)+h, cc, a*max(0, 1-u/2.2), 3)
        if q > .3: text(c, 'барқ нест — ҳама гум шуд', 540, 1390, 42, '#ff8a70', 900)
        c.restore()
        c.drawColor(col('#000000', .5*max(0, 1-abs(q-.15)/.25)))
    head(c, 'ТЕЗ, ВАЛЕ...', lt, 340, 90, '#ffffff')

def s_ssd(c, t, lt, d):
    case_bg(c, t, t*9)
    pull(c, t, lt, d, lambda c_, x, y, s, r: A.ssd(c_, x, y, s, r), (702, 1369), .2, (530, 950), 1.0, (130, 900, 975, 830, 1), 0, -6)
    a = eout((lt-1.5)/.35)
    if a > 0:
        A.screw(c, 800, 1130, 30, t*16 if lt < 2.4 else 0); A.driver(c, 800+420*(1-a), 1130+260*(1-a), 42, .72)
        if lt < 2.4: A.spin_arrow(c, 800, 1130, 54)
    tag(c, '«SSD»', lt, 400, 390, 400, 880, 90, t0=1.75)

def s_files(c, t, lt, d):
    bg(c, t, .35); A.ssd(c, 540, 1230, .95)
    for i, (tx, x, cs) in enumerate((('АКС', 210, ('#4aa0f0', '#1f5594')), ('БОЗӢ', 540, ('#ff6a5a', '#a8201c')), ('ФИЛМ', 870, ('#ffd768', '#c98a14')))):
        a = lt-.25-i*.45
        if a <= 0: continue
        fall = min(1, a/.45); y = lerp(150, 560+70*(i % 2), ein(fall))+(-30*math.sin(cl((a-.45)/.3)*math.pi))+(8*math.sin(t*2+i*2) if a > .8 else 0)
        A.box(c, x-135, y, x+135, y+230, 34, cs, depth=22, sh=True)
        if i == 0: c.drawCircle(x-50, y+60, 24, pt('#fff6d0')); c.drawPath(A.P([(x-100, y+150), (x-30, y+80), (x+10, y+120), (x+50, y+60), (x+105, y+150)]), pt('#ffffff', .95))
        elif i == 1:
            A.rect(c, x-75, y+70, x+75, y+140, '#ffffff', .95, 34); A.line(c, [(x-52, y+105), (x-20, y+105)], '#a8201c', 12); A.line(c, [(x-36, y+89), (x-36, y+121)], '#a8201c', 12); c.drawCircle(x+30, y+96, 10, pt('#a8201c')); c.drawCircle(x+50, y+114, 10, pt('#a8201c'))
        else: c.drawPath(A.P([(x-38, y+56), (x+52, y+106), (x-38, y+156)]), pt('#ffffff'))
        text(c, tx, x, y+208, 44, '#ffffff', 900, out='#0a0e18', ow=8)
        if a > .6: flow_line(c, [(x, y+270), (lerp(x, 540, .45), 1140)], t+i*.3, '#8dff9a', 2)
    head(c, 'БЕ БАРҚ ҲАМ МЕМОНАД', lt, 360, 68, '#8dff9a')

def s_gpu(c, t, lt, d):
    case_bg(c, t, t*9)
    pull(c, t, lt, d, lambda c_, x, y, s, r: A.gpu(c_, x, y, s, t*11), (522, 1063), .47, (558, 1000), .96, (62, 1016, 990, 775, 1), 0, -4)
    tag(c, '«ВИДЕОКАРТА»', lt, 450, 370, 420, 850, 68, t0=1.6)

def s_pixels(c, t, lt, d):
    n = cl((lt-.3)/(d*.7))
    def scr(q):
        S.scene_pix(q)
        total = 18*21
        for j in range(21):
            for i in range(37):
                u = (j*37+i)/(37*21)
                if u > n: A.rect(q, -480+i*26, -290+j*26, -454+i*26, -264+j*26, '#0a1830')
                elif u > n-.03: A.rect(q, -478+i*26, -288+j*26, -456+i*26, -266+j*26, '#ffffff', .9)
    bg(c, t, .3); A.monitor(c, 540, 800, .98, scr); A.gpu(c, 560, 1330, .5, t*(8+10*n))
    for i, x in enumerate((380, 540, 700)): flow_line(c, [(x, 1200), (x, 1120)], t*2+i*.3, '#ffd23f', 2)
    head(c, 'МИЛЛИОНҲО НУҚТА', lt, 350, 76, '#ffffff')

def s_all(c, t, lt, d):
    bg(c, t, .3); A.case(c, 540, 1010, .86, t*9)
    for i, (fn, sx, sy, hx, hy, hs) in enumerate(((lambda x, y, s: A.psu(c, x, y, s, t*9), -300, 1300, 445, 1371, .36), (lambda x, y, s: A.cooler(c, x, y, s, t*9), 540, -300, 493, 769, .29),
            (lambda x, y, s: A.gpu(c, x, y, s, t*9), 1500, 900, 523, 1070, .45), (lambda x, y, s: A.ssd(c, x, y, s), 1400, 1600, 695, 1363, .19), (lambda x, y, s: A.ram(c, x, y, s, 90), -200, 400, 640, 752, .29))):
        k = smooth((lt-.05-i*.12)/.55)
        if k >= 1:
            u = lt-.6-i*.12; A.glow(c, hx, hy, 130, '#8dff9a', .7*max(0, 1-u*2.5)); continue
        fn(lerp(sx, hx, k), lerp(sy, hy, k), lerp(hs*2.4, hs, k))
    head(c, 'ҲАМА ЯКҶОЯ', lt, 340, 96)

def s_keyA(c, t, lt, d):
    p = word(24, 'пахш')-ST[24]
    bg(c, t, .25); c.save(); c.translate(540, 900); z = 1.9+.2*smooth(lt/d); c.scale(z, z); c.rotate(-3); c.translate(-290, -990); A.keyboard(c, 540, 1010, 1.0, 'A' if p < lt < p+.3 else None); c.restore()
    zz = z/2.05
    a = smooth(lt/p) if p > 0 else 1; b = smooth((lt-p-.3)/.4)
    tx, ty = lerp(640, 392, a)+b*130, lerp(620, 940, a)-b*120
    A.arm_seg(c, (1250, 250), (tx+500, ty-470), 96); A.arm_seg(c, (tx+500, ty-470), (tx+148, ty-150), 66); A.joint(c, tx+500, ty-470, 62); A.joint(c, tx+148, ty-150, 40)
    A.line(c, [(tx+148, ty-150), (tx+10, ty-10)], '#c9d2dc', 30); c.drawCircle(tx, ty, 22, pt('#14171d'))
    if p < lt < p+.5:
        u = (lt-p)/.5
        for i in range(9): q = math.radians(180+i*30); r0 = 52+90*eout(u); A.line(c, [(392+r0*math.cos(q), 930+r0*math.sin(q)), (392+(r0+50)*math.cos(q), 930+(r0+50)*math.sin(q))], '#ffe27a', 8, 1-u)
    head(c, 'ПАХШИ «A»', lt, 390, 96)

def flow(c, t, prog, ch):
    """prog: 0..3 - signal yetib borgan bosqich"""
    bg(c, t, .4)
    A.monitor(c, 540, 600, .5, (lambda q: text(q, ch, 0, 150, 420, '#ffffff', 900, out='#0a0e18', ow=20)) if ch else None)
    A.gpu(c, 310, 950, .47, t*9); A.cpu(c, 790, 1040, .46); A.keyboard(c, 520, 1270, .5, 'A')
    seg = [[(330, 1180), (560, 1140), (790, 1150)], [(668, 1040), (600, 950), (566, 946)], [(320, 825), (320, 700), (320, 620)]]
    for i, q in enumerate(seg):
        u = cl(prog-i)
        A.line(c, q, '#8ea0b8', 9, .6)
        if u > 0:
            L = [along(q, min(.999, u*j/20)) for j in range(21)]; A.line(c, L, '#ffd23f', 26, .5, 12); A.line(c, L, '#ffd23f', 11); A.line(c, L, '#ffffff', 4)
            if u < 1: A.glow(c, *L[-1], 90, '#ffffff', 1)
            else: x, y = along(q, t*1.4); A.glow(c, x, y, 55, '#ffffff', .9)
    for i, (x, y) in enumerate(((560, 1110), (670, 900), (245, 720))):
        if prog > i+.6:
            c.save(); pop(c, x, y, (prog-i-.6)*3); c.drawCircle(x, y, 38, pt('#ffd23f')); c.drawCircle(x, y, 38, pt('#0a0e18', 1, 5)); text(c, str(i+1), x, y+17, 50, '#0a0e18', 900); c.restore()

def s_flow1(c, t, lt, d):
    p = word(25, 'процессор')-ST[25]
    flow(c, t, cl((lt-.4)/max(.3, p-.4)), '')
    if lt > p: A.glow(c, 790, 1040, 260, '#ffd23f', .5*(.6+.4*math.sin(t*14)))
    head(c, 'КЛАВИАТУРА → ПРОЦЕССОР', lt, 340, 54, '#ffe27a')

def s_flow2(c, t, lt, d):
    a = word(26, 'ҳарфро')-ST[26]; b = word(26, 'экран')-ST[26]
    prog = 1+cl(lt/max(.2, a))+cl((lt-a)/max(.3, b-a))
    flow(c, t, prog, 'A' if lt > b else '')
    if lt > b: A.glow(c, 540, 600, 420, '#ffffff', .8*max(0, 1-(lt-b)/.5))
    u = t-ST[27]
    if u > 0: head(c, 'КАМТАР АЗ 1 СОНИЯ!', u, 340, 68, '#8dff9a', 0)

def s_remove(c, t, lt, d):
    bg(c, t, .2); A.cpu(c, 500, 1230, .7, 0, .3*cl(lt/d))
    k = smooth((lt-.55)/.7); tug = sum(math.sin(cl((lt-q)/.2)*math.pi)*a for q, a in ((.15, 18), (.35, 30)))
    y = lerp(985, 700, k)-tug; a_ = t*16*max(0, 1-(lt-.6))
    A.cooler(c, 530, y, .7, a_); A.gripper(c, 360, 700, y-200, y-210, 1)
    if k > .5: S.arrowh(c, 180, 800-20*math.sin(t*7), -90, '#8dff9a', 130)
    head(c, 'КУЛЕРРО МЕГИРЕМ', lt, 340, 72, '#ffffff')

def smoke(c, t, x, y, n, seed, amp=1.):
    g = random.Random(seed)
    for i in range(n):
        u = (i/n+t*.45) % 1; A.glow(c, x+g.uniform(-130, 130)*u+40*math.sin(i*.7+t*2), y-u*620, 50+u*150, '#d8cfc8', .34*amp*(1-u)*min(1, u*6))

def s_hot(c, t, lt, d):
    off = t >= OFF
    if not off:
        p = cl(lt/(OFF-ST[29])); temp = int(45+55*eout(p*1.15)); hot = cl((temp-45)/55)
        bg(c, t, .2, '#2a0604'); c.drawColor(col('#ff2a10', .05+.14*hot*(.7+.3*math.sin(t*12))))
        c.save(); sh = 7*hot*max(0, hot-.5); c.translate(math.sin(t*71)*sh, math.cos(t*63)*sh)
        A.cpu(c, 540, 1060, 1.2, 0, hot); smoke(c, t, 540, 1000, int(6+22*hot), 4, hot); A.glow(c, 540, 1060, 640, '#ff3a10', .4*hot); c.restore()
        head(c, f'{temp} °C', lt, 440, 180, '#ffffff' if temp < 70 else '#ffb060' if temp < 90 else '#ff5a3a', 0)
        if temp > 85 and int(t*5) % 2: head(c, 'ХАТАР!', 9, 1230, 90, '#ffd23f', 0)
    else:
        q = t-OFF
        bg(c, t, min(.78, .2+q*2.2), '#010205')
        c.saveLayerAlpha(None, 150); A.monitor(c, 540, 820, .9, (lambda qc: A.line(qc, [(-440*max(0, 1-q*4), -20), (440*max(0, 1-q*4), -20)], '#ffffff', 8)) if q < .3 else None, False); c.restore()
        A.case(c, 800, 1190, .42, 0, False); smoke(c, t, 800, 960, 10, 9, .8)
        c.drawColor(col('#ffffff', .6*max(0, 1-q/.12)))
        head(c, 'ХОМӮШ!', q, 400, 150, '#ffffff', 0); head(c, 'компютер худро наҷот дод', q, 1240, 56, '#a8ffb8', .7)

BOOT = 1.15
def s_finale(c, t, lt, d):
    """boshqacha, baland sinov: kuler qaytadi, tugma, hamma narsa portlab yonadi"""
    if lt < BOOT:
        bg(c, t, .6, '#010205'); A.cpu(c, 540, 1190, .8, 0, .5*(1-cl(lt)))
        k = ein(cl(lt/.7)); y = lerp(250, 930, k); A.cooler(c, 570, y, .8, 0); A.gripper(c, 378, 762, y-220, y-240, 1)
        if lt > .7: S.sparks(c, 540, 1180, 120+600*(lt-.7), n=20)
        head(c, 'КУЛЕР БАРГАШТ', lt, 340, 80, '#8dff9a', .7)
    else:
        u = lt-BOOT; bg(c, t, .15)
        c.save(); sh = 22*math.exp(-u/.35); c.translate(math.sin(t*83)*sh, math.cos(t*77)*sh)
        for i in range(24):
            q = i*math.pi/12+t*.5; A.line(c, [(540, 950), (540+1500*math.cos(q), 950+1500*math.sin(q))], ('#38d8ff', '#ff6ab0', '#ffd23f', '#8dff9a')[i % 4], 46, .28*cl(u*4), 14)
        for j in range(4): c.drawCircle(540, 950, 1300*((u*.9+j*.25) % 1), pt('#ffffff', .5*(1-(u*.9+j*.25) % 1), 14))
        z = 1+.1*back(cl(u/.4), 2.2)-.03; c.save(); c.translate(540, 950); c.scale(z, z); c.translate(-540, -950); A.case(c, 540, 980, .92, t*30); c.restore()
        g = random.Random(17)
        for i in range(60):
            q = g.uniform(0, 6.283); v = g.uniform(350, 1100); r = 80+v*u; s_ = g.uniform(40, 90)
            text(c, '01'[i % 2], 540+r*math.cos(q), 950+r*math.sin(q)+120*u*u, s_, ('#ffffff', '#ffd23f', '#8dff9a', '#6fe0ff')[i % 4], 900, a=max(0, 1-u/2.3), out='#0a0e18', ow=8)
        c.restore(); c.drawColor(col('#ffffff', .85*max(0, 1-u/.25)))
        head(c, 'БОЗ ЗИНДА!', u, 360, 130, '#ffd23f', .1)

def s_cta(c, t, lt, d):
    bg(c, t, .15); c.save(); c.translate(0, 8*math.sin(t*2)); A.case(c, 540, 1030, .5, t*9); c.restore()
    head(c, 'Ту компютер дорӣ?', lt, 380, 96)
    for i, (x, cs, s_) in enumerate(((300, ('#8dff9a', '#1f9a4a'), 'ҲА'), (780, ('#ff9a8a', '#c4241c'), 'НЕ'))):
        k = (lt-.4-i*.15)/.4
        if k <= 0: continue
        c.save(); pop(c, x, 540, k); z = 1+.05*math.sin(t*5+i*3); c.translate(x, 540); c.scale(z, z); c.translate(-x, -540)
        A.box(c, x-150, 490, x+150, 600, 55, cs, depth=18, sh=True); text(c, s_, x, 568, 66, '#ffffff', 900, out='#0a0e18', ow=10); c.restore()
    u = t-ST[31]
    if u > 0:
        head(c, 'Дар шарҳ навис!', u, 1240, 76, '#ffffff', 0)
        S.arrowh(c, 540, 1660+18*math.sin(t*7), 90, '#ffd23f', 110)

SC = sorted([(0, s_title), (HOOK, s_press), (ST[1], s_billion), (ST[2], s_case), (ST[3], s_psu), (ST[4], s_volt), (ST[5], s_mobo), (ST[6], s_signals), (ST[7], s_cpu), (ST[8], s_die),
    (ST[9], s_trans), (ST[13], s_two), (ST[14], s_abits), (ST[15], s_cooler), (ST[16], s_heat), (ST[17], s_ram), (ST[18], s_forget), (ST[19], s_ssd), (ST[20], s_files), (ST[21], s_gpu),
    (ST[22], s_pixels), (ST[23], s_all), (ST[24], s_keyA), (ST[25], s_flow1), (ST[26], s_flow2), (ST[28], s_remove), (ST[29], s_hot), (FIN, s_finale), (ST[30], s_cta)], key=lambda q: q[0])

def frame(cv, t):
    i = max(k for k, q in enumerate(SC) if t >= q[0]); t0, fn = SC[i]; t1 = SC[i+1][0] if i+1 < len(SC) else END; lt = t-t0; d = t1-t0
    cv.save()
    z = 1.015+.04*cl(lt/d)+(.07*(1-eout(lt/.3)) if i else 0)
    cv.translate(540, 900); cv.scale(z, z); cv.translate(-540, -900)
    fn(cv, t, lt, d); cv.restore()
    if i and lt < .1 and fn not in (s_press,): cv.drawColor(col('#fff4dc', .26*(1-lt/.1)))
    karaoke(cv, t, T); ilmafzo(cv)

def main():
    surf = skia.Surface(1080, 1920); c = surf.getCanvas()
    def shoot(i):
        c.resetMatrix(); c.clear(skia.ColorBLACK); c.save(); frame(c, i/FPS); c.restore()
        return post(surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], i)
    if sys.argv[1] == 'still':
        ims = []
        for q in sys.argv[3:]:
            tt = T(float(q[1:])) if q[0] == 'v' else float(q)
            a = cv2.resize(shoot(int(tt*FPS)), (360, 640), interpolation=cv2.INTER_AREA); cv2.putText(a, q, (270, 20), 0, .6, (0, 255, 255), 2); ims.append(a)
        while len(ims) % 6: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i+6]) for i in range(0, len(ims), 6)]))
    elif sys.argv[1] == 'render':
        n, k = int(sys.argv[2]), int(sys.argv[3]); a, b = N*k//n, N*(k+1)//n; os.makedirs(HERE+'/out/frames', exist_ok=True)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', '-threads', '1', f'{HERE}/out/frames/p{k}.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(shoot(i).tobytes())
        p.stdin.close(); p.wait(); print(k, a, b, flush=True)
if __name__ == '__main__': main()
