"""Quduq: Sa'diy Sheroziy, "Bo'ston" (saxovat bobi): tashna it hikoyasi. So'zsiz. Chizma 12/s, tez joyda 24/s, kamera 24/s."""
import sys, subprocess
from olam import *
FPS = 24
def ez(u, k):
    u = min(1, max(0, u))
    if k == 'lin': return u
    if k == 'in': return u * u * u
    if k == 'out': return 1 - (1 - u) ** 3
    if k == 'back': return 1 + 2.9 * (u - 1) ** 3 + 1.9 * (u - 1) ** 2
    if k == 'ant': return -.13 * math.sin(math.pi * u / .28) if u < .28 else ez((u - .28) / .72, 'back')
    return u * u * (3 - 2 * u)
def K(base, keys, t):
    p = dict(base)
    for t0, d, ch, e in sorted(keys, key=lambda q: q[0]):
        if t < t0: break
        for n, v in ch.items(): a = p.get(n, 0); p[n] = v if d <= 0 or n in ('hat',) else a + (v - a) * ez((t - t0) / d, e)
    return p
def io(t, a, b): return ez((t - a) / (b - a), 'io')
def blink(p, t, ts):
    for b in ts:
        if b <= t < b + .15: p['lu'] = max(p['lu'], 1.); p['ll'] = max(p.get('ll', 0), .25)
    return p
N3 = lambda t, s=0: math.sin(t * 7.3 + s) * .5 + math.sin(t * 11.9 + s * 2) * .3 + math.sin(t * 17.1 + s) * .2     # titroq
TIRED = dict(bi=3, bo=-5, lu=.42, ll=.2, sadl=.5, mo=.16, sm=-.3)
JOY = dict(bi=7, bo=9, lu=0, ll=.22, lt=0, sadl=0, sm=1, mo=.55, es=1.08, ps_=.95)
STR = dict(bi=-8, bo=3, lt=.45, sadl=0, lu=.35, ll=.5, mo=.28, sm=.35, mw=1.15)
KIND = dict(bi=7, bo=-1, bb=5, lu=.34, ll=.32, lt=0, sadl=.35, sm=.65, mo=0)
def wind(t, a=1): return dict(wx=a * (2.2 + 1.6 * math.sin(t * 2.3) + math.sin(t * 5.1)), wz=a * .8 * math.sin(t * 1.9))
class Prop:
    def __init__(s, f, P, off=0): s.f, s.P, s.off = f, np.asarray(P, float), off
def flask(cv, m, d, k0=1.):
    """charm mesh: m og'zi, d og'zining yo'nalishi"""
    d = nz(d); k = float(G.cam.k(m)[0]); o = nz(np.cross(d, G.cam.b)); f = m - d
    fill(cv, tube([f - d * 4, f - d * 9 + o, f - d * 17 + o * 2.5, f - d * 24 + o * 2], [2.2, 5.5 * k0, 7.2 * k0, 4]), LEA, k, 1.); fill(cv, tube([f - d * 4.5, m], [1.9, 1.7]), hx('d9bd8a'), k, .9)
    ln(cv, [f - d * 10 - o * 4, f - d * 15 + o * 1, f - d * 13 + o * 6], .7); ln(cv, [f - d * 18 - o * 3, f - d * 20 + o * 2, f - d * 18 + o * 7], .6)
def staff(cv, a, b):
    k = float(G.cam.k(a)[0]); d = nz(np.array(b) - a); o = nz(np.cross(d, G.cam.b)); m = lerp(a, b, .5) + o * 1.4; fill(cv, tube([a, lerp(a, m, .5) - o, m, lerp(m, b, .5) - o * .8, b], [2.4, 1.9, 1.8, 1.6, 1.3]), WOOD, k, .9); fill(cv, ball3(a, 2.8), WOOD, k, .9)
def walkman(t, x0, v, st, yaw=90, z=0, **q):
    d = v * t; y = math.radians(yaw); return dict(M0, x=x0 + d * math.sin(y), z=z + d * math.cos(y), yaw=yaw, walk=1, st=st, ph=d * .6 / st, **q)
def withstaff(m, p):
    """hassa: uchi yerga qadaladi, chap qadam bilan birga"""
    g = gait(p['ph'] + .52, p['st'], 10); f = 26 + g[0]; O = V(p['x'], 0, p['z']); tip = O + m.F * f - m.L * 27 + UP * g[1]; return tip
DOGL = dict(D0, x=150, z=66, yaw=-82, ch=11.5, ph=11, lie=1, hf=25, hu=1.5, hp=6, hy=0, a1f=22, a2f=19, b1f=22, b2f=18, spr=2, tail=-12, lu=.55, ll=.1, bi=5, bo=-3, sadl=.6, ear=0, mo=.25, ton=.45, tonx=.6)
def dlie(t, **q): p = dict(DOGL); p.update(br=.9 * math.sin(t * 9), ton=.45 + .07 * math.sin(t * 9)); p.update(q); return p
PRW = [(-118 - i * 21, 8 + (6 if i % 2 else -6) + i * i * .12, 1) for i in range(60)]
# =================== SAHNALAR ===================
SH = []
def shot(name, dur, pal=NOON, ones=(), heat=0., two=2):
    def w(f): SH.append((name, dur, f, dict(pal=pal, ones=ones, heat=heat))); return f
    return w
@shot('uzoq', 5.6, pal=dict(NOON, disc=nz(V(.24, .165, -1))), heat=1.1)
def _(t, q):
    x = -330 + q * 34; m = walkman(q, -330, 34, 40, 90, 0, bp=18, hp=16, h=88, lift=4, arm=.7, **TIRED, **wind(q, 1.5)); M = Man(m); pr = [(xx, (6 if i % 2 else -6) + 90 * math.sin(xx * .0011) - 90 * math.sin(-.363), 1) for i, xx in enumerate(np.arange(-2600, m['x'] - 8, 26))]
    u = io(t, 0, 6.2); return dict(cam=Cam((-120 + 60 * u, 420 - 60 * u, 3000 - 500 * u), (60 + 40 * u, 330 - 20 * u, 0), 32), man=dict(m, rc=.85, rth=.9), rh=withstaff(M, m), prints=pr, nowell=1, hawk=t)
@shot('oyoq', 3.1, heat=.6)
def _(t, q):
    m = walkman(q, -92, 42, 40, 90, 0, bp=18, h=87, lift=3.2, **wind(q, 1.6)); M = Man(m); du = []
    for sg, o in ((-1, 0), (1, .5)):
        ph = (m['ph'] + o) % 1
        if ph < .3: du.append((M.leg[sg]['ball'] * V(1, 0, 1) + V(3, 0, 0), 5 + ph * 26, .8 * (1 - ph / .3), sg))
        elif ph > .62: du.append((M.leg[sg]['ball'] * V(1, 0, 1) - V(6, 0, 0), 7, .55 * (1 - ph) / .38, sg + 5))
    c = -92 + 42 * t; return dict(cam=Cam((c * .55 + 26, 13, 118), (c * .55 + 4, 17, 0), 30), man=dict(m, rc=.85, rth=.9), rh=withstaff(M, m), dust=du, nowell=1, prints=[(m['x'] - 14 - i * 26 - (m['x'] % 26), 6 if i % 2 else -6, 1) for i in range(1, 12)], blurbg=1)
@shot('holsiz', 4.0, heat=.4)
def _(t, q):
    m = walkman(q, 0, 36, 38, 62, 0, bp=17, h=88, lift=4, arm=.8, **TIRED, **wind(q, 1.4), sweat=3)
    m = K(m, [(0, 0, dict(hp=18, hy=-6), ''), (1.0, .55, dict(lf=16, lu_=22, ls=-9, lwx=-10, lwr=30, lc=.7, hp=-4, hy=4, hr=6, lu=.9, ll=.3, bi=-3, mo=.4), 'io'), (1.6, .55, dict(ls=9, hy=-4, hr=-5), 'io'), (2.2, .6, dict(lf=2, lu_=-50, ls=22, lwr=0, lc=.3, hp=14, lu=.5, mo=.3, bi=5), 'io')], q); m['mo'] += .06 * math.sin(q * 6); m['br_'] = math.sin(q * 6); m.update(rc=.85, rth=.9, rs=20); M = Man(m)
    f = M.F * 1; c = V(m['x'], 0, m['z']); c0 = V(0, 0, 0) + M.F * 36 * t; u = io(t, 0, 4); return dict(cam=Cam(c0 + V(105 - 30 * u, 128 + 14 * u, 300 - 40 * u), c0 + V(0, 128 + 8 * u, 0), 31), man=m, rh=withstaff(M, m), nowell=1)
@shot('tomchi', 5.6)
def _(t, q):
    m = K(dict(M0, yaw=28, bp=4, **TIRED, sweat=2, **wind(q)), [(0, 0, dict(rf=30, ru=-14, rs=2, rc=.75, rth=.8, hp=12, gy_=.5, rwr=20, lf=30, lu_=-22, ls=0, lc=.4), ''), (.25, .12, dict(rf=33, ru=-10), 'io'), (.37, .12, dict(rf=28, ru=-15), 'io'), (.5, .12, dict(rf=33, ru=-10), 'io'), (.62, .12, dict(rf=28, ru=-15), 'io'),
        (.85, .7, dict(rf=20, ru=44, rs=17, rel=1.1, rwx=10, hp=-36, hy=-4, bp=-6, mo=.75, tl=1, sm=-.1, mw=.9, lu=.15, gy_=-.8, bi=8, bo=2, lf=6, lu_=-34, ls=20), 'io'), (1.7, .2, dict(gx=.3, es=1.12, lu=0), 'out'), (3.45, .18, dict(hp=-10, gy_=.95, gx=.2, mo=.5, tl=.3, bi=10, es=1.15), 'out'), (3.9, .5, dict(mo=.1, tl=0, sadl=.8, lu=.4, bi=10, bo=-6, sm=-.6, es=1, ru=10, rf=30, rs=6), 'io'), (4.5, .8, dict(hp=20, bp=14, rf=8, ru=-46, rs=20, rc=.12, rth=0, rwx=0, rwr=0, sh=0, rsh=-3, lsh=-3), 'io')], q)
    m['ru'] += N3(q * 2) * .8; m['hp'] += N3(q, 2) * .6; m['adam'] = 0; blink(m, q, (4.35,)); M = Man(m); W = M.arm[-1]; v = V(.05, -1, .1); it = []
    mth = M.hc + M.hf * 13 - M.hu * 9; fd = nz(lerp(M.F * .9 - UP * .3, nz(mth + UP * 12 - W['pc']), io(q, .9, 1.4))) if q < 4.4 else nz(-UP + V(.3, 0, .2)); fm = W['pc'] + fd * 9
    if q < 4.95: it.append(Prop(lambda cv: flask(cv, fm, fd, .55), fm, 2))
    else: y = max(3, 100 - 490 * (q - 4.95) ** 2 - 60 * (q - 4.95)); fm = V(fm[0] + 3, y, fm[2]); it.append(Prop(lambda cv: flask(cv, fm, fd, .55), fm, 0))
    if 1.7 < q < 3.2: r = .35 + .95 * io(q, 1.7, 3.0); it.append(Prop(lambda cv: drop(cv, fm + UP * (-1.2 - r) + V(.35 * math.sin(q * 14), 0, 0), r, st=1. + .3 * r), fm, -20))
    elif 3.2 <= q < 3.75: y = fm[1] - 2 - 480 * (q - 3.2) ** 2; it.append(Prop(lambda cv: drop(cv, V(fm[0] + 4 + 10 * (q - 3.2), y, fm[2] + 6), 1.35, st=1.9), fm, -40))
    u = io(t, .8, 3.0); w = io(t, 4.3, 5.4); return dict(cam=Cam((95 - 25 * u, 158 - 22 * u - 6 * w, 235 - 65 * u + 90 * w), (6 + 2 * u, 150 + 16 * u - 24 * w, 0), 31, roll=-3 * u + 3 * w), man=m, items=it, nowell=1)
@shot('qumga', 2.0, heat=.3)
def _(t, q):
    c = V(0, 0, 0); it = []; m = dict(M0, x=-20, z=-24, yaw=40, ff=2, gf=2)
    if q < .42: it.append(Prop(lambda cv: drop(cv, V(0, 46 - 42 * (q / .42) ** 1.6, 0), 1.1, st=2), c, -50))
    else:
        a = q - .42; r = 5.2 * ez(a / .10, 'out') * (1 - .82 * io(a, .35, 1.4)); al = 1 - .9 * io(a, .5, 1.5)
        def wet(cv): cv.drawPath(rough(hull(P2(ring(c, V(r, 0, 0), V(0, 0, r * .8)))), 2), paint((112, 66, 50), .85 * al)); cv.drawPath(rough(hull(P2(ring(c + V(-.4, .05, .4), V(r * .55, 0, 0), V(0, 0, r * .4)))), 1.5), paint((76, 42, 44), .8 * al))
        it.append(Prop(wet, c, 300))
        if a < .3: it.append(Prop(lambda cv: [drop(cv, V(math.sin(i * 1.3) * a * 34, 12 * math.sin(a / .3 * math.pi) * (.6 + .4 * (i % 2)), math.cos(i * 1.3) * a * 20), .42, st=1) for i in range(5)], c, -50))
        if a > .3: it.append(Prop(lambda cv: [cv.drawPath(limb(P2([c + V(i * 2 + math.sin(q * 5 + i) * 1.2, 2 + (a * 14 + i * 5) % 16, 0), c + V(i * 2 + math.sin(q * 5 + i + 1.5) * 1.4, 6 + (a * 14 + i * 5) % 16, 0), c + V(i * 2 + math.sin(q * 5 + i + 3) * 1.2, 10 + (a * 14 + i * 5) % 16, 0)]), [1, 4, 1]), paint((255, 250, 235), .28 * (1 - a / 1.6), blur=2)) for i in (-1, 0, 1)], c, -60))
    return dict(cam=Cam((6, 32 - 3 * t, 62 - 5 * t), (0, 5, -4), 32), man=m, items=it, nowell=1, blurbg=1)
@shot('ko\'rdi', 3.8)
def _(t, q):
    m = K(dict(M0, yaw=52, bp=14, hp=20, **TIRED, sweat=2, **wind(q)), [(.55, .6, dict(hp=0, bp=5, hy=8, lu=.55, gx=.3), 'io'), (1.0, .3, dict(ll=.6, lu=.62, bi=-6, bo=0, lt=.2, sadl=0, mo=.1), 'io'), (1.1, .45, dict(lf=17, lu_=31, ls=13, lel=1.4, lwr=100, lwx=0, lwd=62, lc=.1, lsp=.05, lth=.7, bp=12), 'back'), (1.95, .16, dict(lu=0, ll=0, lt=0, bi=10, bo=10, es=1.25, ps_=.62, mo=.45, hp=-4, bp=2, sm=0), 'ant'), (2.5, .35, dict(sm=.9, mo=.6, ps_=.95, es=1.12, ll=.2), 'back'), (2.6, .4, dict(lf=26, lu_=6, ls=16, lel=0, lwd=0, lwr=30, lc=.1, lsp=1, bp=12), 'ant'), (3.2, .4, dict(bp=30, h=84, pf=8, rf=-10, ru=-34, lf=34, lu_=-6), 'ant')], q); blink(m, q, (.4, 1.75)); m['br_'] = math.sin(q * 7); u = io(t, 1.7, 2.3); return dict(cam=Cam((122 - 24 * u, 152, 205 - 62 * u), (6, 158 + 4 * u, 0), 31, roll=2 * u), man=m, nowell=1)
@shot('sarob', 2.0, heat=2.4)
def _(t, q): u = io(t, 0, 2.0); return dict(cam=Cam((-1050 + 260 * u, 150, 640 - 160 * u), (20, 110, 0), 17 - 3 * u), dog=None, stub=1)
@shot('yugur', 4.4, ones=((0, 3.3),))
def _(t, q):
    T0 = 2.35; d = min(q, T0); x = -698 + 205 * d
    m = dict(M0, x=x, yaw=90, walk=1, st=104, lift=26, ph=205 * d * .6 / 104 * 1.0, h=85, bp=26, hp=-14, arm=1.7, rf=10, ru=-30, lf=10, lu_=-30, rc=.5, lc=.5, **JOY); m.update(wx=-9 + 3 * math.sin(q * 14)); m = blink(m, q, (1.1,)); du = []; 
    if q > T0:
        a = q - T0; m = K(m, [(T0, .10, dict(walk=0, gf=-34, gu=8, gp=60, ff=4, fu=6, fp=30, bp=48, h=76, mo=.9, bi=11, es=1.25, ps_=.6, sm=-.3, rf=34, ru=8, lf=38, lu_=4, rs=16, ls=16, rsp=1, lsp=1, rc=0, lc=0, wx=2), 'out'), (T0 + .10, .24, dict(x=x + 62, h=24, bp=88, pp=70, hp=-6, hy=14, rf=30, ru=-24, lf=34, lu_=-26, ff=-62, gf=-70, fu=4, gu=12, gp=60, fp=60), 'in'), (T0 + .34, .5, dict(x=x + 104, h=17, gu=2, fu=2, bp=90, pp=82, sq=.93, lu=.9), 'out'), (T0 + 1.0, .1, dict(sq=1), ''),
            (T0 + 1.05, .35, dict(hp=-34, hy=0, lu=.05, bi=4, bo=5, mo=.4, sm=.5, bp=72, pp=60, h=24, ps_=.9, es=1.1), 'back'), (T0 + 1.35, .65, dict(x=x + 118, h=46, ff=6, gf=-40, gp=60, fp=0, fu=0, gu=0, bp=42, pp=20, hp=-8, rs=14, ls=14), 'io')], q)
        k = io(q, T0 + 1.45, T0 + 1.8); R = V(-54, 57, 20); 
        if k > 0: m.update(rw=k, rX=R[0], rY=R[1] + 22 * math.sin(math.pi * k), rZ=R[2], rwr=80 * k, rwx=-20 * k, rc=.45, lw=k, lX=-54, lY=57, lZ=-16, lwr=80 * k, lwx=-20 * k, lc=.45)
        if a > .3: g = a - .3; du = [(V(x + 60 + g * 30, 4, 10), 18 + 46 * ez(g / .8, 'out'), .95 * max(0, 1 - g / 1.5), 3), (V(x + 110 + g * 60, 3, 22), 10 + 30 * ez(g / .8, 'out'), .9 * max(0, 1 - g / 1.2), 8)]
    else:
        M = Man(m)
        for sg, o in ((-1, 0), (1, .5)):
            ph = (m['ph'] + o) % 1
            if ph > .55: du.append((M.leg[sg]['ball'] * V(1, 0, 1) - V(10, 0, 0), 8 + 14 * (ph - .55), .7 * (1 - ph) / .45, int(q * 3) + sg))
    c = -698 + 205 * min(t, 2.0) + 30 * io(t, 2.0, 3.4) + 90; u = io(t, 2.0, 3.6); sk = 7 * math.exp(-max(0, t - 2.72) * 7) * math.sin(t * 90) if t > 2.70 else 0
    return dict(cam=Cam((c - 20 + 30 * u, 74 - 14 * u + sk, 420 - 40 * u), (c + 40 * u, 84 - 26 * u + sk, 0), 32), man=m, dust=du, stub=1)
@shot('ichidan', 4.2, two=2)
def _(t, q): return dict(kind='up', t=t, q=q)
@shot('yetmadi', 2.9)
def _(t, q):
    m = K(dict(M0, x=-83, yaw=90, h=78, ff=2, gf=-26, gp=30, bp=62, pp=30, pf=4, hp=30, **JOY), [(0, 0, dict(rw=1, rX=6, rY=20, rZ=10, rwx=0, rwr=70, rc=.15, rsp=.8, rth=.1, lw=1, lX=-50, lY=57, lZ=-24, lwr=80, lc=.45), ''), (.3, .5, dict(rX=12, rY=-14, bp=72), 'io'), (.95, .25, dict(rY=-20, rX=14, rsp=1, rc=0), 'out'), (1.35, .3, dict(rX=10, rc=.6), 'io'), (1.7, .3, dict(rX=16, rY=-22, rc=0), 'back'), (2.3, .4, dict(rY=0, rc=.8, rsp=.2), 'io')], q)
    if .9 < q < 2.2: m['rX'] += N3(q * 3) * .8
    u = io(t, 0, 2.9); return dict(cam=Cam((-52 + 6 * u, 268 - 18 * u, 34), (-2, -100, 0), 36, roll=-4 + 5 * u), man=m, inwell=1, nopost=1)
@shot('arqon', 5.2)
def _(t, q):
    e = K(dict(a=0), [(.5, .4, dict(a=1), 'io'), (2.0, .3, dict(a=0), 'out')], q)['a']; se = V(-7 + 1.2 * math.sin(q * 1.7) - 30 * e, 143 + 3 * e, 2 + 2 * e); sw = q - 2.0
    if sw > 0: se = V(-6 + 13 * math.cos(sw * 6) * math.exp(-sw * 1.1) * -1, 143, 2)
    m = K(dict(M0, x=-88, yaw=66, bp=6, hp=-14, gy_=-.4, mo=.2, bi=4, bo=2, lu=.12, rs=20, **wind(q, .8)), [(.0, .5, dict(rw=1, rX=-38, rY=148, rZ=6, rwr=30, rc=.25), 'io'), (.5, .15, dict(rc=.85, rth=.9), 'io'), (.9, .5, dict(hp=-4, gx=.35, gy_=-.1, bi=9, bo=-3, sadl=.7, lu=.25, sm=-.5, mo=.05), 'io'), (1.95, .12, dict(rc=.2, rth=.2), ''), (2.0, .6, dict(rw=0, rf=4, ru=-52, rs=23, rsh=-5, lsh=-5, bp=17, hp=24, lu=.6, gy_=.4, gx=0, h=88, bi=7), 'io'),
        (2.9, .55, dict(lf=17, lu_=33, ls=-2, lwr=70, lwx=-22, lc=.35, lsp=.5, lsh=2), 'io'), (3.5, .14, dict(lu=.15, gy_=-.2), 'out'), (3.62, .12, dict(lc=.55), 'io'), (3.75, .12, dict(lc=.3), 'io'), (3.95, .16, dict(gy_=-.95, gx=-.1, lu=0, hp=8, bi=11, bo=11, es=1.2, ps_=.7, mo=.25, sadl=0, sm=0), 'ant'), (4.4, .35, dict(sm=.9, mo=.3, bi=5, bo=9, ll=.3, hp=2, bp=8, rsh=0, lsh=3, rf=18, ru=33, rs=13, rel=.8, rwr=40, rwx=-10, rc=.35, rw=0, ls=13, lu_=33, lel=.8, lwr=40, lwx=-10), 'back')], q); blink(m, q, (1.6, 2.75, 3.3)); u = io(t, 2.2, 3.4); w = io(t, 3.8, 4.3)
    se = Man(m).arm[-1]['pc'] if .62 < q < 1.98 else se
    return dict(cam=Cam((20 + 20 * u, 112 + 30 * u, 330 - 105 * u - 25 * w), (-46 - 34 * u, 122 + 26 * u, 0), 32, roll=1.5 * w), man=m, stubE=se)
def coil(c, n, r=13):
    P = [V(c[0] + math.cos(i * .9) * (r - i * .12), 2 + i * .22, c[2] + math.sin(i * .9) * (r - i * .12) * .8) for i in range(int(4 + n * 24))]; return P
@shot('yechdi', 5.4)
def _(t, q):
    B = dict(M0, x=-120, yaw=24, bp=2, hp=6, **dict(KIND, lu=.15), **wind(q, .7)); H1 = 1.0
    m = K(B, [(0, 0, dict(rf=8, ru=34, rs=8, lf=8, lu_=34, ls=8, rwr=0, lwr=0, rc=.4, lc=.4, hp=10), ''), (.35, .5, dict(ru=56, lu_=56, rf=12, lf=12, hp=2, bp=-3), 'ant'), (1.0, .6, dict(rf=27, ru=-33, rs=9, lf=27, lu_=-33, ls=9, rwr=0, lwr=0, hp=14, bp=5, gy_=.4, sm=.4), 'io')], q)
    ph = (q - 1.7) / .95; n = int(ph)
    if q > 1.7 and n < 3:      # sallani yechish: qo'l uzoq tortadi
        a = ph - n; o = ez(a / .55, 'io') if a < .55 else 1 - ez((a - .55) / .45, 'io'); m['rf'] = 27 - 5 * o + 6 * math.sin(math.pi * o); m['rs'] = 9 + 34 * o; m['ru'] = -33 + 36 * math.sin(o * 1.9); m['rc'] = .85 if a < .55 else .3; m['rth'] = .9 if a < .55 else .2; m['bt'] = -9 * o; m['hy'] = -8 * o; m['ls'] = 9 + 2 * o; m['lwx'] = -10 * o; m['gx'] = -.3 * o
    if q > .55: m['hat'] = 0
    if q > 4.4: m = K(m, [(4.4, .6, dict(rs=9, rf=27, ru=-33, hy=0, gy_=.3, bi=2, bo=4), 'io')], q)
    M = Man(m); R, L = M.arm[-1]['pc'], M.arm[1]['pc']; it = []; un = min(1, max(0, (q - 1.7) / 2.85)); c = (R + L) / 2 if q < 1.75 else L + (M.L * -11)
    c = c if q < 1.7 else lerp((R + L) / 2, L - M.L * 11.5, io(q, 1.7, 1.9))
    if q > .55:
        def hh(cv):
            hatb(cv, c + UP * 4, -UP + M.F * .25 * io(q, .9, 1.5) , tied=0, side=M.L)
            if un < 1:      # qolgan o'ram
                r = 14.5 - 2 * un; w = 6.5 * (1 - un) + .6; fill(cv, U(*[hull(np.r_[P2(ring(c + UP * (5 + z * w * .5), M.L * (r + 1.2), M.F * (r + 1.2))), P2(ring(c + UP * (5 + z * w * .5 + w * .55), M.L * r, M.F * r))]) for z in (0, 1)]), CLO, float(G.cam.k(c)[0]), 1.); [ln(cv, [c + UP * (5 + w * z) - M.L * r + M.F * 6, c + UP * (5 + w * (z + .12)) + M.F * (r + 1.2), c + UP * (5 + w * (z - .1)) + M.L * r + M.F * 6], .7, a=.6) for z in (.2, .5, .8)]
        it.append(Prop(hh, c + M.F * 6, -4))
    if q > 1.6:
        g = V(R[0] - 14, 0, R[2] + 8); P = [c + UP * 6 + M.F * 12, lerp(c, R, .5) - UP * (5 + 3 * math.sin(q * 5)) + M.F * 12, R, lerp(R, g, .4) + V(-4 + 2 * math.sin(q * 4), 0, 3), lerp(R, g, .8) + V(3 * math.sin(q * 4 - 1), 0, 2)]; cc = coil(g, un)
        it.append(Prop(lambda cv: (rope(cv, cc, 2.3, n=3, tw=0), rope(cv, P + [cc[-1]], 2.3)), R + V(0, -40, 6), 3))
    u = io(t, .8, 2.0); return dict(cam=Cam((-70 + 6 * u, 156 - 32 * u, 290), (-116, 168 - 44 * u, 0), 33 - 2 * u), man=m, items=it, stub=1)
@shot('tugun', 3.6)
def _(t, q):
    B = dict(M0, x=-120, yaw=10, bp=12, hp=30, hat=0, **dict(KIND, lu=.4), gy_=.5)
    ph = q * 1.7; f = lambda s, i: .45 + .40 * math.sin(q * 8.5 + s + i * .8)
    m = K(B, [(0, 0, dict(rf=26, ru=-22, rs=7, rwr=15, rwx=20, lf=27, lu_=-26, ls=10, lwr=20, lc=.55, rth=.7, lth=.4), ''), (.7, .5, dict(rs=-3, ru=-17, rf=30), 'io'), (1.3, .5, dict(rs=9, ru=-23, rf=28), 'io'), (2.1, .3, dict(rs=13, ru=-19, ls=13, lu_=-20), 'io'), (2.55, .13, dict(rs=27, ru=-15, ls=22, lu_=-19, rc=.95, lc=.9, rth=1, bi=-5, bo=3, lt=.3, sm=.3, mo=.12), 'back'), (3.0, .13, dict(rs=30, ls=24), 'back')], q)
    if q < 2.2: m['rcs'] = [f(0, i) for i in range(4)]; m['rs'] += 1.2 * math.sin(q * 8.5); m['ru'] += .9 * math.cos(q * 8.5); m['lcs'] = [.5 + .14 * math.sin(q * 6 + i) for i in range(4)]
    M = Man(m); R, L = M.arm[-1]['pc'], M.arm[1]['pc']; c = M.nk + M.F * 34 - UP * 36 + M.L * 3; it = []; ti = io(q, 2.45, 2.7); lo = 9 * (1 - ti)
    def kn(cv):
        hatb(cv, c, UP + M.F * .35, tied=0, side=M.L); a = c - M.L * 11 + M.F * 4; k = float(G.cam.k(c)[0])
        rope(cv, [c + M.L * 11.5, c + M.L * 9 + UP * 9, L + M.F * 1.5, L + UP * 2 - M.L * 2], 1.9, n=6); rope(cv, [a - UP * 1.5, a + UP * (4 + lo) - M.L * (2 + lo * .7), a + UP * (3 + lo * .6) + M.L * (2 + lo * .6), a + UP * .5 + M.L * 1.5, a - M.L * 3 + UP * 2, lerp(a, R, .6) + M.F * 2, R + M.F * 1], 1.9, n=6); fill(cv, ball3(a + UP * 1.5, 2.2 + 1.2 * ti), CLO, k, .9); ln(cv, [a + V(-2, 0, 3), a + V(0, 2.4, 3), a + V(2, 1, 3)], .6)
    it.append(Prop(kn, c, 6)); return dict(cam=Cam((-104 + 5 * t, 152 - 2 * t, 128 - 6 * t), (-117, 113, 24), 32, roll=-3), man=m, items=it, stub=1)
A_, B_ = V(-50, 160, 0), V(-92, 112, 0)      # arqon chizig'i
def haul(q, T, up=1, A=A_, B=B_):
    """qo'lma-qo'l: up=1 tortadi, -1 tushiradi. (o'ng, chap, chuqurlik)"""
    o = []
    for of in (0, .5):
        ph = (q / T + of) % 1; pull = ph < .58; u = ez(ph / .58, 'io') if pull else 1 - ez((ph - .58) / .42, 'io'); u = u if up > 0 else 1 - u; o.append((lerp(A, B, u) + (UP * 0 if pull else V(-4, 9, 0) * math.sin(math.pi * (ph - .58) / .42)), pull))
    return o
def hauler(p, q, T, up, A=A_, B=B_):
    h = haul(q, T, up, A, B)
    for k, (P, g), z in (('r', h[0], 4), ('l', h[1], -4)): p.update({k + 'w': 1, k + 'X': P[0], k + 'Y': P[1], k + 'Z': z, k + 'c': .92 if g else .35, k + 'th': .95 if g else .1, k + 'wr': 10, k + 'sp': .1 if g else .6})
    return p
def ropeover(M, hy, end=None, sw=0., tail=1., q=0):
    """kuloh (0,hy) -> to'sin -> qo'llar -> yer"""
    R, L = M.arm[-1]['pc'], M.arm[1]['pc']; f, n = (R, L) if R[1] > L[1] else (L, R); top = [V(4.6 + sw, hy + 18, 0), V(5.2, 168, 0), V(3, 176, 0), V(-3, 176.5, 0), V(-6, 172, 0)]; g = V(n[0] - 30, 0, 14) if end is None else end
    return top, [V(-6, 172, 0), lerp(V(-6, 172, 0), f, .5), f, lerp(f, n, .5) - UP * 2.5, n, lerp(n, g, .45) + V(5 + 3 * math.sin(q * 5), 0, 2), lerp(n, g, .8) + V(2 + 3 * math.sin(q * 5 - 1), 0, 2)] + ([] if tail <= 0 else coil(g, tail)[::-1])
PULL = dict(M0, x=-124, yaw=90, hat=0, h=80, pf=-10, ff=-14, gf=50, gu=17, gp=-62, bp=-12, hp=-6, **STR)
@shot('tashladi', 2.9, ones=((0, .9),))
def _(t, q):
    m = dict(PULL, **wind(q, .7)); m.update(hy=-42, gx=.3, gf=16, gu=0, gp=0, ff=-14, h=88, pf=0, bp=8, hp=6, **dict(KIND, lu=.1, sadl=0, bi=4, bo=5, sm=.3)); it = []
    if q < .95:
        m = K(m, [(0, 0, dict(rf=-10, ru=-40, rs=16, rc=.9, bt=16, bp=14, lf=22, lu_=-30, hp=-16), ''), (.28, .22, dict(rf=36, ru=30, rs=2, bt=-12, bp=-2, rc=.1), 'in')], q); M = Man(m); R = M.arm[-1]['pc']; u = min(1, max(0, (q - .46) / .46)); s = R - UP * 16 + V(4, 0, 0) if q < .46 else V(lerp(-78, 9, u), 172 + 44 * math.sin(math.pi * min(1, u * .86)) - 24 * u * u, 4); L = M.arm[1]['pc']
        it.append(Prop(lambda cv: (rope(cv, [L, lerp(L, s, .4) - UP * 14 + V(-6, 0, 0), lerp(L, s, .8) + V(-6, 0, 0), s + V(-4, 14, 0)] if q > .46 else [s + UP * 16, R, lerp(R, L, .5) - UP * 14, L, V(-140, 0, 16)], 1.9), hatb(cv, s, UP + V(-.9 * u, 0, 0) * (q > .46), t=q)), V(0, 120, 30), 0))
    else:
        T = .62; m = hauler(m, q - .95, T, -1); m['bp'] = 10 + 3 * math.sin((q - .95) / T * 12.56); M = Man(m); hy = 128 - 90 * (q - .95) / 1.4; sw = 3 * math.sin(q * 4); a, b = ropeover(M, hy, sw=sw, tail=1 - .3 * io(q, .9, 2.9), q=q); it.append(Prop(lambda cv: rope(cv, b, 2.), V(-90, 60, 10), 0)); it.append(('rope', a)); it.append(('hat', V(4.6 + sw, hy, 0), 0.))
    return dict(cam=Cam((-30, 118 - 8 * t, 420 - 20 * t), (-46, 108, 0), 32), man=m, items=it, )
@shot('suvga', 2.7, ones=((0, 2.7),))
def _(t, q): return dict(kind='splash', t=t, q=q)
@shot('tortdi', 6.6)
def _(t, q):
    T = 1.02; m = dict(PULL, sweat=3, **wind(q, .5)); m = hauler(m, q, T, 1); c = math.cos(q / T * 4 * math.pi); m.update(bp=-17 + 9 * c, pf=-12 + 4 * c, h=79 + 2.5 * c, pp=-6, hp=-10 - 8 * (1 - c) * .5, hr=5 * math.sin(q / T * 6.28), bt=7 * math.sin(q / T * 6.28), mo=.22 + .16 * (1 - c), ll=.45 + .2 * (1 - c), lu=.35 + .25 * (1 - c), hy=-48)
    if 3.2 < q < 4.4: k = math.sin(math.pi * (q - 3.2) / 1.2); m['ff'] = -14 + 16 * k; m['fp'] = 10 * k; m['h'] -= 6 * k      # oyog'i sirpanadi
    m['x'] += N3(q * 3) * .7; M = Man(m); hy = -40 + 150 * io(q, 3.8, 6.5) if q > 3.8 else -40; sw = 2.5 * math.sin(q * 5); a, b = ropeover(M, hy, sw=sw, tail=.6 + .4 * q / 6.6, q=q); it = [Prop(lambda cv: rope(cv, b, 2.), V(-90, 60, 10), 0), ('rope', a)]
    if hy > 20: it.append(('hat', V(4.6 + sw, hy, 0), 1.))
    du = [(V(-140, 2, 8), 8 + 14 * (q - 3.2), .7 * max(0, 1 - (q - 3.2) / 1.1), 4)] if q > 3.2 else []; u = io(t, 0, 3); w = io(t, 3.6, 6)
    return dict(cam=Cam((-190 + 60 * u + 60 * w, 48 + 14 * u + 50 * w, 300 - 40 * u + 90 * w), (-98 + 40 * w, 108 + 6 * w, 0), 34, roll=-6 + 6 * w), man=m, items=it, dust=du)
def holdhat(m, c, s=12.):
    y = math.radians(m['yaw']); L = V(math.cos(y), 0, -math.sin(y)); F = V(math.sin(y), 0, math.cos(y)); r = c - L * s - UP * 5; l = c + L * s - UP * 5; m.update(rw=1, rX=r[0], rY=r[1], rZ=r[2], lw=1, lX=l[0], lY=l[1], lZ=l[2], rwr=-30, lwr=-30, rc=.38, lc=.38, rth=.15, lth=.15, gr=6.5); return F, L
HX = V(-96, 0, 0)
def atlip(t, up): F = V(math.sin(math.radians(38)), 0, math.cos(math.radians(38))); return HX + F * lerp(36, 19.5, up) + UP * lerp(118, 153, up)
@shot('labida', 6.4)
def _(t, q):
    m = K(dict(M0, x=HX[0], z=HX[2], yaw=38, hat=0, bp=4, hp=16, sweat=2, gy_=.5, **dict(JOY, mo=.3, sm=.8)), [(.0, 0, dict(up=0, tip=0), ''), (.9, .9, dict(up=.82, hp=2, mo=.3, sm=.1, puck=.5, bi=7, bo=0, sadl=.3, lu=.35, gy_=.7), 'io'), (2.0, .5, dict(lu=1, ll=.3, up=1, hp=-7, tip=.42, mo=.32, puck=.8), 'io'), (3.05, .1, dict(up=.97, hp=-3, tip=.28), 'out'), (3.75, .18, dict(lu=0, ll=0, las=-.3, gx=.0, bi=8, bo=6, es=1.12), 'out'), (4.2, .16, dict(gx=.95, gy_=.35, las=0), 'out'), (5.0, .5, dict(hy=34, up=.72, hp=6, tip=0, mo=.14, puck=.2, gx=.7, gy_=.6, bi=9, bo=1), 'io')], q)
    c = atlip(q, m['up']); c = c + V(N3(q * 1.6) * .35, N3(q * 2, 1) * .3, 0); F, L = holdhat(m, c); m['adam'] = .8 * math.sin(max(0, q - 1.3) * 7) if 1.3 < q < 1.75 else 0; dr = 5 if q < 3 else 3
    it = [Prop(lambda cv: hatb(cv, c, UP - F * m['tip'], .9, tied=2, drip=dr, t=q, side=L), c, 4)]; u = io(t, .5, 2.3); w = io(t, 3.9, 5.6); return dict(cam=Cam((-40 - 14 * u + 10 * w, 140 + 6 * u, 215 - 78 * u + 12 * w), (-84 + 2 * w, 146 + 11 * u, 6), 31, roll=2 * w), man=m, items=it, stub=0, nowell=0)
@shot('it', 4.6, heat=.3)
def _(t, q):
    d = K(dlie(q), [(1.3, .7, dict(hu=9, hp=-6, lu=.18, bi=9, bo=-1, ton=.15, mo=.12, gx=-.1, gy=-.5), 'io'), (2.9, .22, dict(hu=0, hp=9, lu=.75, ton=.5, mo=.28, gy=0), 'in'), (3.5, .2, dict(lu=.4), 'io')], q); d['hu'] += N3(q * 1.4) * .5; d['br'] = .9 * math.sin(q * 9)
    if 2.0 < q < 2.7: d['wag'] = .25; d['wagp'] = q * 11
    u = io(t, 0, 4.4); du = [(V(92, 1, 74), 4 + 12 * (q - 3.1), .5 * max(0, 1 - (q - 3.1) / .7), 2)] if q > 3.1 else []
    return dict(cam=Cam((40 + 18 * u, 60 - 26 * u, 285 - 125 * u), (108 - 8 * u, 24 - 5 * u, 60), 31), dog=d, dust=du, stub=0)
@shot('ikkilandi', 3.0)
def _(t, q):
    m = K(dict(M0, x=HX[0], z=HX[2], yaw=38, hat=0, bp=6, hp=4, hy=34, sweat=2, dry=1, bi=9, bo=-1, lu=.12, gx=.7, gy_=.6, quiv=.4), [(.5, .16, dict(gx=-.5, gy_=.95, hy=8, hp=12), 'io'), (1.15, .16, dict(gx=.8, gy_=.5, hy=28, hp=5), 'io'), (1.8, .18, dict(gx=-.35, gy_=1, hy=4, hp=16, lu=.3), 'io'), (2.2, .3, dict(puck=.4, mo=.1), 'io')], q); c = atlip(q, .5) + V(N3(q * 2) * .3, 0, 0); F, L = holdhat(m, c); m['adam'] = math.sin((q - 2.25) * 8) if 2.25 < q < 2.65 else 0; blink(m, q, (1.0,)); return dict(cam=Cam((-52, 150, 145 - 8 * t), (-88, 153, 6), 31), man=m, items=[Prop(lambda cv: hatb(cv, c, UP, .9, tied=2, drip=2, t=q, side=L), c, 4)])
@shot('aks', 3.4)
def _(t, q): return dict(kind='refl', t=t, q=q)
@shot('qaror', 3.4)
def _(t, q):
    m = K(dict(M0, x=HX[0], z=HX[2], yaw=38, hat=0, bp=6, hp=18, hy=4, sweat=1, bi=9, bo=-2, lu=.4, gx=-.3, gy_=1, sadl=.4, puck=.2, wet=.5), [(.5, .4, dict(lu=1, ll=.35, hp=8, bi=4, rsh=3, lsh=3, br_=1.4), 'io'), (1.2, .7, dict(rsh=-3, lsh=-3, br_=-.6, hp=14, mo=.14, puck=.6), 'io'), (1.75, .3, dict(lu=.3, ll=.1, gx=.5, gy_=.6, hy=26, mo=0, puck=0), 'io'), (2.1, .55, dict(KIND, gx=.6, gy_=.5, hp=6, hr=-7), 'io')], q); c = atlip(q, lerp(.5, .15, io(q, 1.2, 1.9))); F, L = holdhat(m, c); u = io(t, 0, 3.4); return dict(cam=Cam((-55, 148 + 2 * u, 128 - 12 * u), (-90, 155, 4), 30), man=m, items=[Prop(lambda cv: hatb(cv, c, UP, .9, tied=2, drip=2, t=q, side=L), c, 4)])
KN = dict(M0, x=52, z=70, yaw=88, hat=0, h=46, pf=-4, gf=8, ff=-36, fp=62, fu=1, bp=58, pp=14, hp=26, **KIND)
@shot('berdi', 7.4)
def _(t, q):
    m = K(dict(KN, hy=0, sweat=1), [(0, 0, dict(x=28, h=86, gf=10, ff=-16, fp=20, bp=14, pp=4, hp=24), ''), (.1, .95, dict(x=42, h=46, gf=8, ff=-36, fp=62, bp=62, pp=14, hp=12), 'io'), (4.6, .7, dict(sm=.95, ll=.45, hr=8), 'io')], q)
    d = K(dlie(q), [(.6, .4, dict(lu=.2, gy=-.6, gx=-.3), 'io'), (1.7, .6, dict(hu=13, hp=8, lu=.15, bi=8, ton=.1, mo=.1), 'io'), (2.3, .3, dict(ear=.25, es=1.1, lu=.02), 'back'), (2.75, .3, dict(hp=34, hu=14, hf=27), 'io'), (3.1, .3, dict(ear=0, lu=.5), 'io')], q); lap = max(0, q - 3.0) * (3.2 if q < 4.6 else 4.4)
    if q > 3.0: s = .5 + .5 * math.sin(lap * 6.28); d.update(mo=.25 + .3 * s, ton=.5 + .7 * s, tonx=0, hp=34 + 5 * s, eas=.3 * s); m['adam'] = s if q > 3.6 else 0
    if q > 4.4: d.update(wag=.6 * io(q, 4.4, 5.2), wagp=q * 14, tail=-12 + 34 * io(q, 4.4, 5.6))
    g = Dog(d); a = io(q, .8, 1.5); hc = lerp(V(66, 74, 74), V(83, 18, 73), a); up = UP + V(.28, 0, 0) * io(q, 2.4, 3); j = g.hc + g.hu * 7 - g.hf * 8; b = io(q, 1.0, 1.75); m.update(rw=1, rX=hc[0] - 12, rY=hc[1] - 5, rZ=hc[2] + 1, rwr=-50, rc=.35, rth=.1, gr=7, lw=1); lh = lerp(V(66, 76, 60), j + V(-2, 0, -5), b); m.update(lX=lh[0], lY=lh[1], lZ=lh[2], lwr=-75, lc=.25)
    wl = lerp(.9, .12, io(q, 3.1, 7.2)); u = io(t, 0, 2.6); w = io(t, 4.2, 7.2); return dict(cam=Cam((86 - 20 * u, 92 - 44 * u - 6 * w, 380 - 95 * u - 40 * w), (76 + 6 * u, 74 - 14 * u, 66), 34), man=m, dog=d, items=[Prop(lambda cv: hatb(cv, hc, up, wl, tied=2, t=q * 2, drip=2 if q < 2.5 else 0), hc, 6 if q > 1 else -8)])
@shot('ichdi', 3.6)
def _(t, q):
    lap = q * 4.4; s = .5 + .5 * math.sin(lap * 6.28); d = dlie(q, hu=14, hf=27, hp=24 + 5 * s, mo=.25 + .3 * s, ton=.4 + .7 * s, tonx=0, eas=.3 * s, lu=.45, bi=6, bo=0); d = K(d, [(2.1, .3, dict(hp=2, mo=.1, ton=0, lu=.0, gy=-.75, gx=-.5, bi=8, bo=5, sm=.6, es=1.12), 'io')], q)
    if q > 2.1: d['ton'] = .5 * math.sin(math.pi * min(1, (q - 2.5) / .3)) if 2.5 < q < 2.8 else 0; d['eas'] = 0
    g = Dog(d); hc = V(83, 18, 73); j = g.hc + g.hu * 7 - g.hf * 9; m = dict(KN, x=37, bp=66); m.update(rw=1, rX=71, rY=12, rZ=74, rwr=-50, rc=.35, rth=.1, gr=7, lw=1, lX=j[0], lY=j[1], lZ=j[2] - 6, lwr=-40, lc=.3, hp=20); return dict(cam=Cam((70 + 3 * t, 50, 196 - 6 * t), (98, 24, 68), 27), man=m, dog=d, items=[Prop(lambda cv: hatb(cv, hc, UP + V(.2, 0, .25), .45 * (1 - q / 5), tied=2, t=q * 2), hc, 9)])
@shot('qolmadi', 3.0)
def _(t, q):
    m = K(dict(KN, hy=0), [(0, 0, dict(rf=26, ru=-12, rs=0, lf=26, lu_=-14, ls=2, hp=22, bp=16, rc=.4, lc=.4, rwr=-30, lwr=-30, gy_=.8, sm=.1, bi=7), ''), (.9, .3, dict(sm=1, mo=.35, ll=.5, bi=8, bo=2, hp=10, rsh=4, lsh=4), 'back'), (1.8, .5, dict(hy=-74, gx=-.6, sm=.2, mo=0, lu=.25, bi=5, bo=0, hp=2, gy_=0), 'io')], q); m['yaw'] = 40
    if .9 < q < 1.8: m['bp'] += 2 * math.sin(q * 24); m['rsh'] = m['lsh'] = 3 + 2 * math.sin(q * 24)
    F, L = holdhat(m, V(52, 0, 70) + V(math.sin(.7), 0, math.cos(.7)) * 33 + UP * (76 + 0)); c = V(52, 0, 70) + V(math.sin(.7), 0, math.cos(.7)) * 33 + UP * 76; d = K(dlie(q), [(0, 0, dict(hu=16, hp=-14, lu=.05, gy=-.6, ton=0, mo=.1, bi=7, bo=4, es=1.08, sm=.6, tail=16), '')], q); d.update(wag=.5, wagp=q * 13); up = UP - F * .0 + F * (1.1 * io(q, .25, .7) - 1.1 * io(q, 1.6, 2))
    it = [Prop(lambda cv: hatb(cv, c, up, 0, tied=2, t=q, side=L), c, 4)]
    if .55 < q < .95: a = q - .55; it.append(Prop(lambda cv: drop(cv, c + F * 11 - UP * (2 + 500 * a * a), .8), c + F * 20, -10))
    return dict(cam=Cam((112, 92, 300 - 8 * t), (92, 72, 66), 33), man=m, dog=d, items=it)
C2 = V(-196, 0, 14)
@shot('sirpandi', 5.4, pal=LATE, ones=((2.3, 3.4),))
def _(t, q):
    T = 1.35; m = dict(PULL, sweat=3, **wind(q, .5)); it = []; c = math.cos(q / T * 4 * math.pi); hy = -60; m = hauler(m, q, T, 1); m.update(bp=-10 + 8 * c, pf=-8 + 4 * c, h=74 + 3 * c, hp=8 + 8 * c, lu=.55, sadl=.4, bi=2, bo=-4, lt=0, mo=.3, sm=0, hy=-40, hr=6 * math.sin(q * 3)); m['x'] += N3(q * 4) * 1.2; m['h'] += N3(q * 4, 2) * 1.5; end = C2.copy(); du = []
    if q > 2.3:      # kuch tugadi: arqon qochdi
        a = q - 2.3; m = K(m, [(2.3, .12, dict(rc=.45, lc=.45, bi=11, bo=9, lu=0, es=1.22, ps_=.6, mo=.6, sadl=0), ''), (2.3, .3, dict(rX=-52, rY=150, lX=-60, lY=146, bp=16, pf=6), 'in'), (2.65, .4, dict(h=50, pf=6, gf=22, gu=0, gp=0, ff=-34, fp=60, bp=40, rw=0, lw=0, rf=40, ru=-4, lf=38, lu_=-10, rc=0, lc=0, rsp=1, lsp=1, rs=6, ls=8, hp=-6), 'in'), (3.7, .3, dict(hy=-60, hp=14), 'io')], q); hy = -60 - 260 * min(1, a / 1.0)
        end = lerp(C2, V(-120, 0, 24), ez(a / 1.15, 'in'))
        if a > 1.15: end = V(-122, 4, 24)
    if q > 3.4:      # it tortyapti: odam hayron, nafasi og'ir, keyin u ham arqonga yopishadi
        mz = Dog(dict(D0, x=-186, z=24, yaw=90, ch=38, ph=44, a1f=16, a2f=18, b1f=14, b2f=17, hp=2, hu=5)).muz; H_ = [lerp(V(-6, 172, 0), mz, u_) for u_ in (.36, .45)]; m = K(m, [(3.45, .12, dict(bi=11, bo=11, es=1.25, mo=.55, gx=-.6, hp=6), 'out'), (4.05, .3, dict(hy=-30, gx=.2, bi=4, bo=8, es=1.05, sm=.8, mo=.35, ll=.3, hp=-6), 'io'), (4.3, .26, dict(rw=1, rX=H_[0][0], rY=H_[0][1], rZ=H_[0][2], lw=1, lX=H_[1][0], lY=H_[1][1], lZ=H_[1][2], rwr=10, lwr=10, rwx=0, lwx=0), 'io'), (4.56, .1, dict(rc=.92, lc=.92, rth=.95, lth=.95, rsp=.1, lsp=.1), 'out'), (4.7, .3, dict(bp=22, h=52, pf=0, bi=-3, bo=6, lt=.15, hp=-10, mo=.45), 'back')], q)
        s_ = math.sin(q * 7.5); m['bp'] += 2.2 * s_; m['rsh'] = m['lsh'] = 1.8 * s_
    M = Man(m); R, L = M.arm[-1]['pc'], M.arm[1]['pc']; st = q > 3.45
    if q < 2.65: a_, b_ = ropeover(M, hy, end=end, tail=.7, q=q)
    else: a_ = [V(4.6, hy, 0), V(5.2, 168, 0), V(3, 176, 0), V(-6, 172, 0)]; b_ = [V(-6, 172, 0), lerp(V(-6, 172, 0), end, .33) + V(6 * (not st), 8, 6 + 5 * math.sin(q * 30) * (not st)), lerp(V(-6, 172, 0), end, .7) + V(0, -4 * (not st), 12 + 6 * math.sin(q * 34 + 2) * (not st)), end + UP * 2, end + V(-14, 0, 5) if not st else V(-146, 26, 24)] + ([end + V(-40 + 20 * min(1, (q - 2.3)), 0, 9), end + V(-60 + 20 * min(1, q - 2.3), 0, 4)] if not st else [])
    d = dict(D0, x=-300, z=24, yaw=90, tail=30)
    if q > 2.9:      # it yugurib kelib tishlaydi
        r = min(1, (q - 2.75) / .68); x = lerp(-430, -186, r); d.update(x=x, walk=1 if r < 1 else 0, st=66, wph=(x + 430) * .6 / 66, ear=.6, mo=.6 if r < 1 else .2, hp=24, hu=8, hf=24, bi=-3, lt=.2, eas=-1)
        if r >= 1: b2 = math.exp(-(q - 3.43) * 5); d.update(ch=38, ph=44, a1f=16, a2f=18, b1f=14, b2f=17, hp=2 + 6 * math.sin(q * 30) * b2, hu=5, lt=.5, lu=.25, bi=-5, bo=3, tail=48, wag=.5, wagp=q * 12, hy=5 * math.sin(q * 11), ear=.2, x=x + 12 * b2 - 3 * math.sin(q * 11) * (1 - b2)); g = Dog(d); b_[-1] = g.muz - g.hf * 2; b_ = b_[:1] + [lerp(b_[0], b_[-1], .33), lerp(b_[0], b_[-1], .66), b_[-1], b_[-1] - g.hf * 5 - UP * 12]; du = [(V(-190, 2, 34), 12 + 26 * (q - 3.43), .9 * max(0, 1 - (q - 3.43) / 1.), 6)]
        else: du = [(V(x - 40, 2, 30), 14, .7, int(q * 12))]
    it += [('rope', a_), Prop(lambda cv: rope(cv, b_, 2.), V(-110, 60, 16), -6 if q > 2.6 else 0)]
    u = io(t, 0, 2.2); w = io(t, 2.5, 3.5); return dict(cam=Cam((-60 - 40 * w, 96 - 30 * w, 350 + 50 * w), (-88 - 62 * w, 100 - 32 * w, 0), 33, roll=3 * u - 3 * w), man=m, dog=d if q > 2.75 else None, items=it, dust=du)
@shot('birga', 6.2, pal=LATE)
def _(t, q):
    T = .92; m = dict(PULL, x=-126, sweat=2, **wind(q, .5)); m = hauler(m, q, T, 1); c = math.cos(q / T * 4 * math.pi); m.update(bp=-20 + 10 * c, pf=-14 + 4 * c, h=78 + 2 * c, hp=-8, bt=7 * math.sin(q / T * 6.28), hy=-36, **dict(STR, sm=.9, mo=.42 + .1 * c, bi=-2, bo=7, lt=.12, ll=.45, lu=.12))
    if 1.3 < q < 2.2: k = math.sin(math.pi * (q - 1.3) / .9); m['hy'] = -36 - 62 * min(1, k * 1.6); m['gx'] = -.4 * k
    M = Man(m); hy = -60 + 180 * io(q, 2.6, 6.0); sw = 2.5 * math.sin(q * 5)
    d = dict(D0, x=-222 - 5 * (1 - c), z=16, yaw=90, ch=36 + 2 * c, ph=45, len=44, a1f=18, a2f=20, b1f=15 + 3 * c, b2f=18 - 3 * c, hp=-4 + 7 * c, hy=7 * math.sin(q * 9), hu=5, lt=.4, lu=.2, bi=-4, bo=4, tail=56, wag=.7, wagp=q * 13, ear=.2, eas=.6 * c, mo=.2, spr=2); g = Dog(d); a_, b_ = ropeover(M, hy, sw=sw, tail=0, q=q); n = b_[4]; b_ = b_[:5] + [lerp(n, g.muz, .5) - UP * 3, g.muz - g.hf * 2, g.muz - g.hf * 8 - UP * 10 + g.L * 4, V(g.muz[0] - 20, 1, 30), V(g.muz[0] - 40, 1, 36)]
    it = [Prop(lambda cv: rope(cv, b_[:7], 2.), V(-110, 90, 8), 0), Prop(lambda cv: rope(cv, b_[6:], 2.), V(-190, 20, 30), -10), ('rope', a_)]
    if hy > 20: it.append(('hat', V(4.6 + sw, hy, 0), 1.))
    du = [(V(-236, 2, 24), 9 + 6 * ((q / T * 2) % 1), .6 * (1 - (q / T * 2) % 1), int(q / T * 2))]; u = io(t, 0, 6); return dict(cam=Cam((-170 + 80 * u, 56 + 34 * u, 400 + 20 * u), (-112 + 14 * u, 88 + 6 * u, 0), 33, roll=-4 + 4 * u), man=m, dog=d, items=it, dust=du)
@shot('ichadi', 6.4, pal=LATE, ones=((1.0, 3.4),))
def _(t, q):
    m = K(dict(M0, x=-120, yaw=66, hat=0, sweat=0, **dict(JOY, mo=.4)), [(0, 0, dict(up=0, tip=0, hp=8), ''), (.2, .7, dict(up=1, hp=-30, bp=-9, mo=.8, sm=.2, lu=1, ll=.2, tip=.5, bi=4, bo=4), 'io'), (1.0, .5, dict(tip=1.35, dry=0), 'io'), (2.9, .4, dict(tip=.6), 'io'), (3.2, .5, dict(yaw=24, up=.1, hp=6, bp=6, tip=0, mo=.3, sm=.6, lu=1), 'io'), (3.7, .12, dict(hy=26), 'out'), (3.82, .12, dict(hy=-26), 'io'), (3.94, .12, dict(hy=20), 'io'), (4.06, .16, dict(hy=0), 'io'), (4.2, .25, dict(lu=0, sm=1, mo=.8, ll=.4, bi=8, bo=10, hp=-12), 'back')], q)
    if q > 4.3: m['mo'] = .55 + .3 * math.sin(q * 26); m['rsh'] = m['lsh'] = 2 + 2.5 * math.sin(q * 26); m['hp'] = -10 + 3 * math.sin(q * 13); m['ll'] = .6; m['lu'] = .3
    m['wetb'] = io(q, 1.4, 2.4); yr = math.radians(m['yaw']); F = V(math.sin(yr), 0, math.cos(yr)); c = V(-120, 0, 0) + F * lerp(38, 22, m['up']) + UP * lerp(112, 172, m['up']); c = c + F * 8 * m['up']; F_, L = holdhat(m, c); up = nz(UP - F * m['tip']); it = [Prop(lambda cv: hatb(cv, c, up, max(0, .9 - .8 * io(q, 1, 3)), tied=2, drip=5, t=q, side=L), c, 2 if q < 3.3 else 0)]; m['adam'] = math.sin(q * 15) if 1.2 < q < 3 else 0; M = Man(m)
    if 1.15 < q < 3.1:
        a = c - F * 11.5 + UP * (3 - 6 * (q > 2.9)); mo = M.hc + M.hf * 11 - M.hu * 10
        def pour(cv):
            w = 2.6 * math.sin(math.pi * min(1, (q - 1.15) / 1.95)) + .6; k = float(G.cam.k(a)[0]); P = [a, lerp(a, mo, .5) + UP * 2 + V(.6 * math.sin(q * 30), 0, 0), mo]; h = tube(P, [w * .75, w * .5, w * .42]); fill(cv, h, hx('7fd0d8'), k, .7, rim=.5, shade=.1)
            for i in range(16): u = (q * 2.3 + i * .137) % 1; s = (-1) ** i; b = mo + M.L * s * (4 + 15 * u * ((i * .37) % 1 + .3)) + F * (3 + 8 * u) + UP * (7 * u - 44 * u * u); drop(cv, b, .55 + .6 * ((i * .61) % 1), k)
        it.append(Prop(pour, mo + F * 10, -12))
    if 3.68 < q < 4.35:
        def spr(cv):
            for i in range(26): a = i * 2.39; u = (q - 3.68) / .67; r = 14 + 60 * u * (.5 + (i * .37) % 1); drop(cv, M.hc + V(math.cos(a) * r, math.sin(a) * r * .8 - 60 * u * u, 8), .9 * (1 - u * .6))
        it.append(Prop(spr, M.hc + V(0, 0, 20), -12))
    j = max(0, q - 4.3); d = dict(D0, x=-54, z=26, yaw=-70, tail=50, wag=.9, wagp=q * 15, mo=.55, ton=.5, sm=1, bi=5, bo=6, hp=-26, hu=22, ear=.15, eas=.4 * math.sin(q * 12), lu=0, gy=-.4, br=.6 * math.sin(q * 14))
    if j > 0: z = abs(math.sin(j * 5.2)); d.update(ch=47 + 16 * z, a1u=22 * z, a2u=20 * z, a1f=8 * z, a2f=8 * z, hu=22 + 3 * z)
    u = io(t, .2, 1.2); w = io(t, 3.3, 4.4); return dict(cam=Cam((-92, 120 + 14 * u - 24 * w, 215 - 45 * u + 110 * w), (-112 + 14 * w, 143 + 15 * u - 38 * w, 0), 32, roll=-2 * u + 2 * w), man=m, dog=d if q > 2.6 else None, items=it, stub=0)
@shot('qoldirdi', 13.0, pal=EVE)
def _(t, q): 
    m = walkman(q, 40, 40, 44, 197, -330, bp=6, h=90, lift=6, arm=.9, hat=0, **KIND, hp=2); m['wx'] = 3 * math.sin(q * 2)
    if 3.0 < q < 5.2: m['hy'] = 38 * math.sin(math.pi * (q - 3) / 2.2); m['hp'] = 12; m['lf'] = lerp(2, 14, io(q, 3, 3.6)); m['ls'] = 30
    y = math.radians(197); dF = V(math.sin(y), 0, math.cos(y)); dL = V(math.cos(y), 0, -math.sin(y)); o = V(40, 0, -330) + dF * (40 * q + 6) + dL * 62; d = dict(D0, x=o[0], z=o[2], yaw=197, walk=1, st=34, wph=40 * q * .6 / 34, tail=58, wag=.8, wagp=q * 11, hu=20, hy=14 * math.sin(q * .9), hp=2, eas=.3 * math.sin(q * 6), mo=.3)
    u = io(t, 0, 9); return dict(cam=Cam((-46 + 14 * u, 112 + 16 * u, 262 + 30 * u), (-2, 121 + 12 * u, 0), 32), man=m, dog=d, hang=q, stub=0, card=t, prints=[(V(40, 0, -330) + dF * k * 22 + dL * (6 if k % 2 else -6)).tolist()[::2] + [1] for k in range(0, int(40 * q / 22))])
T0 = np.r_[0, np.cumsum([s[1] for s in SH])]; END = float(T0[-1])
def bird(cv, P, q, fl, peck):
    k = float(G.cam.k(P)[0]); x, y = P2(P)[0]; c = lambda X: np.array([[x + a * k, y - b * k] for a, b in X]); col = hx('5b6f9a'); a = peck
    fill(cv, blob(c([(6, 1.5), (13, 4), (12, 2), (5, -1)])), hx('3c4a70'), k, .7); fill(cv, blob(c([(-5, 2), (-3, 5.5), (3, 5), (7, 1.5), (3, -3), (-3, -2.6)])), col, k, .85); h = V(-5.5 - 2.5 * a, 6 - 7 * a, 0); fill(cv, circ(c([h[:2]])[0], 3 * k), col, k, .85); fill(cv, poly(c([(h[0] - 2.4, h[1] + 1), (h[0] - 6 + a * 2, h[1] - .6 - a * 3), (h[0] - 2.2 + a, h[1] - 1.2)])), hx('e8a04a'), k, .6); cv.drawPath(circ(c([(h[0] - .8, h[1] + .7)])[0], .7 * k), paint(INK)); fill(cv, blob(c([(-3, 1), (-1, -2), (3, -1.6)])), hx('eec7a0'), k, 0)
    w = math.sin(q * 40) * 9 if fl else -1; fill(cv, blob(c([(-2, 3.4), (3, 4 + w), (8, 3 + w * 1.1), (5, 1.4 + w * .2)])), hx('3c4a70'), k, .8)
    if not fl: [ln2(cv, c([(z, -2.6), (z, -5)]), .8) for z in (-1, 1.5)]
def tex(cv, s, x, y, size, a, col=(255, 240, 214), it=False):
    f = skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf' % ('-Italic' if it and os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf') else '')), size); w = f.measureText(s); cv.drawString(s, x - w / 2 + 2, y + 3, f, paint((40, 20, 50), a * .6)); cv.drawString(s, x - w / 2, y, f, paint(col, a))
# ---- maxsus kadrlar ----
def shaft(cv, y0, tone=1.):
    """quduq ichidan tepaga: g'isht halqalar"""
    cv.drawPaint(paint((18, 12, 26))); 
    for row in range(26):
        y1 = y0 + 20 + row * 17.5
        if y1 > WH_: break
        u = (.10 + .95 * ((y1 - y0) / (WH_ - y0)) ** 2.4) * tone
        for i in range(18):
            a = (i + (row % 2) * .5) * 2 * math.pi / 18; q = P2(np.array([cyl(a + .01, RI, y1), cyl(a + .335, RI, y1), cyl(a + .335, RI, y1 + 16.2), cyl(a + .01, RI, y1 + 16.2)])); m = MUD[(i * 3 + row * 2) % 5]; s = .75 + .35 * math.cos(a - 2.4); p = rough(poly(q), .8); cv.drawPath(p, paint(tuple(min(255, x * u * s + 10) for x in m))); cv.drawPath(p, paint((20, 12, 24), .55, w=2))
def upcam(y, dz=0): c = Cam((0, y, 0), (0, 200, 0), 34); return c
def draw_up(cv, t, q):
    G.cam = Cam((0, -330 + 6 * t, 0), (0.001, 200, 0), 18); LW[0] = 4; cv.translate(960, 540); cv.rotate(-90); cv.scale(1.0, 1.0); cv.translate(-960, -540); shaft(cv, -330); rim = hull(P2(ring(V(0, WH_, 0), V(RI, 0, 0), V(0, 0, RI)))); cv.save(); cv.clipPath(rim, skia.ClipOp.kIntersect, True); cv.drawPaint(shp(rad((900, 480), 420, (255, 252, 225), 1))); cv.drawPath(rim, paint(hx('9fd6d2'), .75)); cv.drawPath(circ((1080, 420), 40), paint((255, 255, 236)))
    z = K(dict(o=-60, hp=0, sm=0, mo=.2, rx=0), [(.0, .3, dict(), ''), (.9, .6, dict(o=0), 'back'), (2.5, .15, dict(sm=1, mo=.7), 'back')], q)
    P = V(-40 + z['o'], 66, 0); r = lambda a, b: P2(P + V(a, 0, b))[0]; k = float(G.cam.k(P)[0]) * 1.; sh = G.shade; G.shade = .5; G.rim = .15
    # yelka, qo'l, bosh pastdan
    if q > .15:
        for s in (-1, 1): h = ez((q - .15 - .08 * (s > 0)) / .16, 'back'); w = V(-58 + 14 * h, 58, s * 30); fill(cv, tube([w + V(-34, 4, -s * 6), w], [6.5, 5]), ROBE, k, 1); hand3(cv, w, V(.93, -.36, 0), V(.36, .93, 0) * 1, V(0, 0, -s), [.42, .45, .45, .42], .5, .1, SK)
    if q > .8:
        fill(cv, hull(np.r_[P2(ring(P + V(-30, 4, 0), V(20, 0, 0), V(0, 0, 32)))]), ROBE, k, 1.1); H = P + V(2, 6, 0)
        m = Man.__new__(Man); m.p = dict(M0, sm=z['sm'], mo=z['mo'], bi=8, bo=8, lu=0, es=1.12, hat=1, gy_=.3); m.hc = H + V(6, 6, 0); m.hf = nz(V(.16, -.98, 0)); m.hu = nz(V(.98, .16, 0)); m.L = V(0, 0, -1); m.F = V(1, 0, 0); m.nk = P + V(-16, 6, 0); m.C = (V(.8, -.5, 0), V(0, 0, -1), V(.5, .8, 0)); m.lag = V(0, 0, 0); m.dhead(cv)
    G.shade = sh; G.rim = .32; cv.restore(); cv.drawPath(rim, paint(INK, w=5))
    for i in range(3): cv.drawPath(poly([(960 - 180 - i * 60, 330), (960 + 120 - i * 40, 330), (960 + 260 - i * 160, 1080), (960 - 460 - i * 120, 1080)]), paint((255, 240, 190), .05, blur=20))
    if .95 < q < 2.0:      # tosh tushadi
        a = (q - .95) / 1.05; y = lerp(50, -318, a * a); p = P2(V(-18 + 8 * a, y, 8))[0]; r_ = float(G.cam.k(V(0, y, 0))[0]) * 1.6; fill(cv, circ(p, r_, r_ * .8, a * 9), MUD[0], 3, 1.)
    if q >= 2.0:
        a = q - 2.0
        for i in range(4):
            u = a * 1.1 - i * .16
            if 0 < u < 1.2: cv.drawPath(rough(circ((960 - 60, 560), 60 + 900 * u, 50 + 760 * u), 3), paint((190, 236, 236), .55 * (1 - u / 1.2), w=10 * (1 - u / 1.3) + 2))
        if a < .35:
            for i in range(14): b = i * .449; cv.drawPath(circ((900 + math.cos(b) * (80 + 1500 * a), 560 + math.sin(b) * (70 + 1300 * a)), 10 + 40 * a, 16 + 50 * a, b), paint((170, 228, 232), .85 * (1 - a / .4)))
def draw_splash(cv, t, q):
    G.cam = Cam((0, -330, 0), (0.001, 200, 0), 30); LW[0] = 3.2; shaft(cv, -330, .9); rim = hull(P2(ring(V(0, WH_, 0), V(RI, 0, 0), V(0, 0, RI)))); cv.drawPath(rim, paint(hx('bfe6dc'))); b = P2(np.array([V(-4.5, 172, -72), V(4.5, 172, -72), V(4.5, 172, 14), V(-4.5, 172, 14)])); cv.save(); cv.clipPath(rim, skia.ClipOp.kIntersect, True); fill(cv, poly(b), WOOD, 3, 1); cv.restore(); cv.drawPath(rim, paint(INK, w=5))
    H = 1.45
    if q < H:
        a = q / H; y = lerp(30, -306, a ** 1.5); sw = 9 * math.sin(q * 5) * (1 - a * .5); c = V(4 + sw, y, 3 * math.cos(q * 4)); k = float(G.cam.k(c)[0]); LW[0] = min(9, 2 * k ** .5); tw = q * 3.; up = nz(V(.12 * math.cos(tw), 1, .12 * math.sin(tw))); rope(cv, [V(0, 168, 0), lerp(V(0, 168, 0), c, .55), c + UP * 17], 1.7); hatb(cv, c, up, 0, side=V(math.cos(tw), 0, math.sin(tw)))
    else:
        a = q - H; cv.drawPaint(shp(grad((0, 0), (0, 1080), [hx('2f8fa2'), hx('14465e')]), min(1, a / .06) * .96)); cv.drawPath(rough(circ((960 + 30 * math.sin(q * 6), 470), 300 + 26 * math.sin(q * 7), 250 + 26 * math.cos(q * 6)), 9, 9), paint((206, 240, 226), .75, blur=10)); c2 = 470 + 260 * ez(a / 1.2, 'out')
        G.cam = Cam((0, 60, 260), (0, 60, 0), 34); LW[0] = 5; sk = 26 * ez(a / 1.0, 'out'); hatb(cv, V(0, 74 - sk, 0), nz(V(.5 * math.sin(a * 3 + .5) * math.exp(-a), 1, .5)), 0); rope(cv, [V(0, 92 - sk, 0), V(5 * math.sin(q * 6), 112, 0), V(0, 150, 0)], 1.8)
        r = np.random.default_rng(1)
        for i in range(60): x = r.normal() * 46; s = r.uniform(.6, 3.2); y = -20 + r.uniform(0, 90) + 150 * a * r.uniform(.4, 1.2); p = P2(V(x + 3 * math.sin(q * 9 + i), y, 0))[0]; cv.drawPath(circ(p, s * 6), paint((214, 246, 246), .35)); cv.drawPath(circ(p, s * 6), paint((236, 255, 252), .9, w=2.2)); cv.drawPath(circ(p + [-s * 2, -s * 2], s * 1.4), paint((255, 255, 255), .95))
        if a < .25: cv.drawPaint(paint((235, 255, 250), .8 * (1 - a / .25)))
def draw_refl(cv, t, q):
    """kuloh ichidagi suvda: avval o'zi, keyin it"""
    cv.drawPaint(paint(hx('5a3722'))); E = circ((960, 560), 900, 640); 
    for i in range(9): cv.drawPath(circ((960, 560), 930 + i * 40, 670 + i * 34), paint((38, 22, 26), .25, w=16))
    cv.save(); cv.clipPath(rough(E, 3, 9), skia.ClipOp.kIntersect, True); cv.drawPaint(shp(grad((0, 0), (0, 1080), [hx('8fd3cf'), hx('3d8fa2')]))); mix = io(q, 1.35, 1.9)
    cv.save()
    if mix < 1:
        G.cam = Cam((0, 170, 118), (0, 163, 0), 25); LW[0] = 2 * float(G.cam.k(V(0, 165, 0))[0]) ** .5; m = blink(dict(M0, hat=0, hp=6, bi=9, bo=-3, sadl=.8, lu=.3, ll=.2, mo=.1, puck=.2, sm=-.4, sweat=0, br_=0), q, (.7,)); cv.saveLayer(None, paint((0, 0, 0), 1 - mix)); Man(m).draw(cv); cv.restore()
    if mix > 0:
        G.cam = Cam((0, 62, 118), (0, 56, 0), 28); LW[0] = 2 * float(G.cam.k(V(0, 60, 30))[0]) ** .5; d = dict(D0, ch=36, hu=17, hp=4, bi=9, bo=-4, sadl=.8, lu=.25, wet=.8, quiv=.5, ear=0, mo=.15, ton=.25); cv.saveLayer(None, paint((0, 0, 0), mix)); Dog(d).draw(cv); cv.restore()
    cv.restore(); cv.drawPaint(paint(hx('5fb8c0'), .20)); cv.drawPaint(paint(hx('bfeae2'), .16, mode=SCR))
    for s0 in (.15, 1.3, 2.6):      # tomchi halqasi
        a = q - s0
        if 0 < a < 1.4:
            for i in range(3):
                u = a * .9 - i * .13
                if u > 0: cv.drawPath(rough(circ((960 + (s0 - 1) * 120, 520), 40 + 1000 * u, 28 + 700 * u), 3), paint((236, 255, 250), .6 * max(0, 1 - u / 1.1), w=9 * max(.1, 1 - u)))
    for i in range(5): x = 300 + i * 310; cv.drawPath(limb([(x - 110, 200 + i * 30 % 90), (x, 186 + i * 30 % 90 + 6 * math.sin(q * 4 + i)), (x + 120, 204 + i * 30 % 90)], [1, 9, 1]), paint((255, 255, 250), .55))
    cv.restore(); cv.drawPath(rough(E, 3, 9), paint(INK, w=13))
def draw_hang(cv, q, pal):
    sw = 5 * math.sin(q * 1.5) * (1 if q < 6.5 else math.exp(-(q - 6.5) * .3)); 
    if 7.4 < q: sw += 3 * math.exp(-(q - 7.4) * 1.6) * math.sin((q - 7.4) * 9)
    c = V(5 + sw, 104, 14); k = float(G.cam.k(c)[0]); up = nz(V(-sw * .018, 1, .30))
    rope(cv, [c + up * 17, V(5.5, 150, 14), V(5, 169, 14), V(1, 176.5, 13), V(-4, 176, 12)], 2.); rope(cv, [V(-5, 172, 12), V(-6, 152, 6), V(-8 + sw * .3, 128, 6), V(-7 + sw * .5, 112, 8)], 2.); [ln(cv, [V(-5, 169, 8 + z), V(0, 176, 8 + z), V(5, 170, 8 + z)], 2.2, CLO, taper=False) for z in (0, 4)]
    hatb(cv, c, up, .92, drip=1, t=q * .6, side=V(1, 0, 0))
    if q > 5.8:
        u = min(1, (q - 5.8) / 1.6); e = c + V(13.5, 5.2, 2); P = e + V(150 * (1 - u) ** 1.6, 60 * (1 - u) ** 1.2 + 8 * math.sin(u * 9) * (1 - u), 0); a = q - 7.9; pk = 0
        for z in (0, 1.0, 1.75): pk = max(pk, math.sin(math.pi * min(1, max(0, (a - z) / .5))))
        bird(cv, P, q, u < 1, pk)
_sf = [None]
def frame(f):
    t = f / FPS; i = min(len(SH) - 1, int(np.searchsorted(T0, t + 1e-6, 'right') - 1)); nm, du, fn, op = SH[i]; u = t - T0[i]; one = any(a <= u < b for a, b in op['ones']); fr = int(round(u * FPS)); qf = fr if one else fr // 2 * 2; q = qf / FPS; BOIL[0] = (qf if one else qf // 2 * 2) + i * 97; pal = op['pal']
    G.sun, G.shc, G.rimc, G.shade = pal['sun'], pal['shc'], pal['rimc'], .34 if pal is not EVE else .5; G.sil = None
    if _sf[0] is None: _sf[0] = skia.Surface(1920, 1080)
    s = _sf[0]; cv = s.getCanvas(); cv.save(); cv.clear(C((0, 0, 0))); S = fn(u, q); heat = op['heat']; bl = .3; hor = 540
    if S.get('kind'):
        if S['kind'] == 'up': draw_up(cv, u, q)
        elif S['kind'] == 'splash': draw_splash(cv, u, q); heat = 1.2 if q > 1.45 else 0
        else: draw_refl(cv, u, q); heat = 1.5
        cv.restore(); a = s.toarray(colorType=skia.kRGB_888x_ColorType)[..., :3]; return post_fx(a, t, heat, 560, .22)
    c = G.cam = S['cam']; 
    if c.roll: cv.translate(960, 540); cv.rotate(c.roll); z = 1 + abs(c.roll) * .034; cv.scale(z, z); cv.translate(-960, -540)
    sky(cv, pal, t); ground(cv, pal, t); hor = c.hor()
    if S.get('blurbg'):      # chuqurlik: uzoq fon yumshoq
        a = s.toarray(colorType=skia.kRGBA_8888_ColorType); a = cv2.GaussianBlur(a, (0, 0), 7); cv.save(); cv.resetMatrix(); cv.drawImage(skia.Image.fromarray(a, skia.kRGBA_8888_ColorType), 0, 0); cv.restore()
    ripples(cv, pal, S.get('prints', ())); M = Man(S['man']) if S.get('man') else None; Dg = Dog(S['dog']) if S.get('dog') else None; W_ = not S.get('nowell')
    ref = M.pel if M else V(0, 80, 0) if Dg is None else Dg.c; LW[0] = float(np.clip(2 * float(c.k(ref)[0]) ** .5, 1.3, 9))
    ob = [o for o in (M, Dg, WellS() if W_ else None) if o]
    if S.get('rh') is not None: tp = S['rh']; h = M.arm[-1]['pc']; ob.append(Line([tp, h + (h - tp) * .2], [1.5, 1.5]))
    shadow(cv, pal, ob); L = []
    for x, z, k in TUFT:
        if c.k(V(x, 0, z))[0] < 9: L.append((c.d(V(x, 0, z)), lambda x=x, z=z, k=k: tuft(cv, x, z, k, t)))
    if W_:
        def wl():
            if not S.get('nopost'): post(cv, t=t)
            if S.get('stub') or 'stubE' in S: stubrope(cv, S.get('stubE'), t)
            well_back(cv, pal); hs = [p for p in S.get('items', ()) if isinstance(p, tuple) and p[0] == 'hat']; rs_ = [p for p in S.get('items', ()) if isinstance(p, tuple) and p[0] == 'rope']
            inn = hull(np.r_[P2(ring(V(0, WH_, 0), V(RI, 0, 0), V(0, 0, RI))), P2(ring(V(0, WH_ + 130, 0), V(RI, 0, 0), V(0, 0, RI)))])
            for p in rs_: cv.save(); cv.clipPath(inn, skia.ClipOp.kIntersect, True); rope(cv, p[1], 2.); cv.restore()
            for _, hc, w in hs:
                if hc[1] < 72: cv.save(); cv.clipPath(inn, skia.ClipOp.kIntersect, True); hatb(cv, hc, UP, w, drip=5 if w else 0, t=q, side=V(1, 0, 0)); cv.restore()
            well_front(cv, pal)
        L.append((c.d(V(0, 40, 0)) + 18, wl))
        for p in S.get('items', ()):
            if isinstance(p, tuple) and p[0] == 'hat' and p[1][1] >= 72: L.append((c.d(p[1]) - 12, lambda p=p: hatb(cv, p[1], UP, p[2], drip=5 if p[2] else 0, t=q, side=V(1, 0, 0))))
        if 'hang' in S: L.append((c.d(V(0, 100, 20)) - 30, lambda: draw_hang(cv, S['hang'], pal)))
    pr = [p for p in S.get('items', ()) if isinstance(p, Prop)]
    if M:
        ex = []
        if S.get('rh') is not None: tp = S['rh']; h = M.arm[-1]['pc']; ex.append((c.d(M.arm[-1]['W']) + 1, lambda: staff(cv, h + nz(h - tp) * 26, tp)))
        if Dg is None or c.d(M.pel) < c.d(Dg.c) - 30 or c.d(M.pel) > c.d(Dg.c) + 30: ex += [(c.d(p.P) + p.off, lambda p=p: p.f(cv)) for p in pr]; pr = []; L.append((c.d(M.pel), lambda: M.draw(cv, ex)))
        else: L.append((c.d(M.pel), None))
    if Dg and M and pr:      # ikkalasi yaqin: bitta ro'yxatda
        L = [x for x in L if x[1] is not None]; ex += [(c.d(p.P) + p.off, lambda p=p: p.f(cv)) for p in pr]; L.append((c.d(M.pel) + 4, lambda: Dg.draw(cv))); L.append((c.d(M.pel), lambda: M.draw(cv, ex)))
    else:
        L = [(a, b if b else (lambda: M.draw(cv, ex))) for a, b in L]
        if Dg: L.append((c.d(Dg.c), lambda: Dg.draw(cv)))
        for p in pr: L.append((c.d(p.P) + p.off, lambda p=p: p.f(cv)))
    for _, g in sorted(L, key=lambda z: -z[0]): g()
    for P, r, a, sd in S.get('dust', ()): dust(cv, P, r, a, sd)
    if 'hawk' in S:      # burgut
        h = S['hawk']; x, y = 1330 - 34 * h, 190 + 26 * math.sin(h * .8); w = math.sin(q * 5) * 9 * (math.sin(h * .9) > .2); cv.drawPath(limb([(x - 46, y - 12 + w), (x - 20, y - 5 - w * .3), (x, y + 3), (x + 20, y - 5 - w * .3), (x + 46, y - 12 + w)], [1, 4.5, 6, 4.5, 1]), paint((92, 60, 60)))
    cv.restore(); cd = S.get('card')
    if cd is not None and cd > 9.2: a = io(cd, 9.2, 10.2) * (1 - io(cd, 12.3, 12.9)); tex(cv, "Quduq", 455, 225, 92, a); tex(cv, "Sa’diy Sheroziyning «Bo‘ston» dostoni asosida", 455, 290, 28, a)
    a = s.toarray(colorType=skia.kRGB_888x_ColorType)[..., :3]; fd = 1.
    if t < .8: fd = io(t, 0, .8)
    if t > END - .8: fd = 1 - io(t, END - .8, END - .05)
    tn = (1, 1, 1) if pal['top'] == NOON['top'] else (1.02, .99, .95) if pal is LATE else (1.03, .96, 1.0)
    return post_fx(a, t, heat, min(1300, max(hor, 0)), bl, tint=tn, fade=fd)
if __name__ == '__main__':
    if sys.argv[1] == 'list': [print(f'{a:6.2f} {s[1]:5.2f} {s[0]}') for a, s in zip(T0, SH)]; print(END)
    elif sys.argv[1] == 'sheet':      # film.py sheet chiqish.png 'nom:1.2,nom:3' [ustun]
        ts = []; nm = [s[0] for s in SH]
        for z in sys.argv[3].split(','): a, b = z.rsplit(':', 1); ts.append(float(b) if a == '' else T0[nm.index(a)] + float(b))
        n = int(sys.argv[4]) if len(sys.argv) > 4 else 3; w = 1920 // n; h = w * 9 // 16; o = np.zeros((h * ((len(ts) + n - 1) // n), w * n, 3), 'u1')
        for i, x in enumerate(ts): o[i // n * h:i // n * h + h, i % n * w:i % n * w + w] = cv2.resize(frame(int(x * FPS + .01)), (w, h), interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[2], o[..., ::-1])
    else:
        k, n, O = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; N = int(round(END * FPS)); a, b = N * k // n, N * (k + 1) // n; cv2.setNumThreads(1)
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '24', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', f'{O}/p{k:02d}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): ff.stdin.write(frame(f).tobytes())
        ff.stdin.close(); ff.wait()
