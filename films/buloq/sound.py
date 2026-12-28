"""Tovush: qadam, vush, urilish, suv, qushlar, shamol, qahramonlarning so'zsiz ovozlari - hammasi shu yerda yasaladi."""
import numpy as np, math, random, subprocess, wave
from numba import njit
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

SR = 44100
rng = np.random.default_rng(11)
R = random.Random(23)

def t_(d): return np.arange(int(d*SR))/SR
def noise(d): return rng.uniform(-1, 1, int(d*SR))
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'highpass', fs=SR, output='sos'), x)
def env(n, a=.005, r=.05):
    e = np.ones(n); na = max(1, int(a*SR)); nr = max(1, int(r*SR))
    na = min(na, n); nr = min(nr, n)
    e[:na] *= np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr)**1.5
    return e
def dec(d, k, a=.002): tt = t_(d); return np.exp(-tt*k)*np.minimum(1, tt/a)*np.minimum(1, (d-tt)/.01)
def norm(x, p=1.0): m = np.abs(x).max(); return x*(p/m) if m > 0 else x
def add(dst, x, at, g=1.0):
    i = int(at*SR)
    if i >= len(dst): return
    n = min(len(x), len(dst)-i); dst[i:i+n] += x[:n]*g
def sweep(f0, f1, d, shape=1.0):
    u = np.linspace(0, 1, int(d*SR))**shape; f = f0*(f1/f0)**u
    return np.sin(2*np.pi*np.cumsum(f)/SR)

@njit(cache=False)
def svf(x, f, q):
    lo = 0.0; band = 0.0; out = np.zeros(len(x))
    for i in range(len(x)):
        g = 2*math.sin(math.pi*min(f[i], 9000.0)/44100)
        lo += g*band; hi = x[i]-lo-q*band; band += g*hi; out[i] = band
    return out

# ---------------------------------------------------------------- harakat
def swoosh(k=1.0, d=None):
    d = d or .22+.16*R.random()
    n = int(d*SR); u = np.linspace(0, 1, n)
    f = 300+ (1400+900*R.random())*np.sin(np.pi*u**.8)*k
    y = svf(noise(d), f, .55)*np.sin(np.pi*u)**2
    return norm(y, .5)
def thump(f0, d, k=16, click=.3, nf=900):
    y = sweep(f0*1.8, f0*.7, d, .35)*dec(d, k)
    y += lp(noise(d), nf)*dec(d, k*2.4)*click*2
    return norm(y)
def rustle(d, lo, hi, k=30): return norm(bp(noise(d), lo, hi)*dec(d, k, .008))
def step(kind, gravel):
    j = .85+.3*R.random()
    if kind == 'step_heavy': y = thump(62*j, .28, 18, .5, 700)*.85; g = .75
    elif kind == 'step_mid': y = thump(100*j, .18, 26, .5, 1100); g = .42
    elif kind == 'step_small': y = thump(160*j, .11, 40, .7, 1900); g = .28
    elif kind == 'step_tiny': y = thump(280*j, .06, 70, .8, 3200); g = .17
    elif kind == 'step_bird':
        y = np.zeros(int(.13*SR)); add(y, rustle(.04, 1800, 5200, 90), 0); add(y, rustle(.04, 1600, 4600, 90), .035, .7); add(y, thump(180*j, .09, 40, .2), 0, .6); g = .24
    else:
        y = np.zeros(int(.26*SR)); add(y, thump(90*j, .16, 26, .5), 0); add(y, rustle(.2, 500, 2400, 16), .04, .5); g = .26
    y = y.copy()
    n = len(y)
    if gravel:
        gr = lp(bp(noise(n/SR+.01)[:n], 900, 5000)*(rng.random(n) < .04)*8, 5500)
        y += gr*np.exp(-np.arange(n)/SR*30)*.5
    else:
        y += bp(noise(n/SR+.01)[:n], 1800, 6000)*np.exp(-np.arange(n)/SR*34)*np.minimum(1, np.arange(n)/SR/.012)*.35
    return norm(y, g)
# ---------------------------------------------------------------- suv
def bubble(f, d=.06, up=1.6): return sweep(f, f*up, d, 1.4)*dec(d, 55, .004)
def drip():
    y = np.zeros(int(.5*SR)); add(y, bubble(700+300*R.random(), .12, 2.3), 0); add(y, bubble(1500, .06, 1.5), .02, .25)
    add(y, bubble(900, .08, 1.9), .16, .18); return norm(y, .6)
def stream(d, density=70, bright=1.0):
    y = bp(noise(d), 500, 3800*bright)*.05
    n = int(d*density)
    for i in range(n):
        f = math.exp(R.uniform(math.log(350), math.log(2200*bright)))
        add(y, bubble(f, .025+R.random()*.06, 1.2+R.random()), R.random()*(d-.1), R.random()**2*.22)
    return y
def splash(big=False):
    d = 1.3 if big else .8
    y = bp(noise(d), 350, 7000)*dec(d, 4 if big else 7, .006)
    for i in range(70 if big else 30): add(y, bubble(R.uniform(400, 2400), .05, 1.7), .04+R.random()**1.6*d*.8, R.random()*.5)
    if big: add(y, thump(70, .5, 9, .4), 0, 1.4)
    return norm(y, .9 if big else .65)
def water_burst(d=8.0):
    n = int(d*SR); u = t_(d)
    y = lp(noise(d), 900)*2.2 + bp(noise(d), 900, 5200)*.8 + lp(noise(d), 130, 3)*5
    e = np.minimum(1, u/.5)*(1-.55*np.clip((u-2.5)/3, 0, 1))*np.clip((d-u)/1.5, 0, 1)
    y *= e*(1+.25*np.sin(u*7.3)+.15*np.sin(u*13.1))
    y += stream(d, 160, 1.3)*e*2
    return norm(y, .95)
# ---------------------------------------------------------------- tosh, yog'och, metall
def crack():
    d = .5; y = np.zeros(int(d*SR))
    for i in range(9):
        add(y, hp(noise(.025), 1200)*dec(.025, 200, .0005), 0 if i == 0 else R.random()**2*.35, 1.0 if i == 0 else R.random()*.6)
    add(y, thump(110, .2, 20), 0, .5); return norm(y, .6)
def knock(f, d=.18, k=35, partials=(1, 2.3, 3.7)):
    tt = t_(d); y = sum(np.sin(2*np.pi*f*p*tt)*np.exp(-tt*k*p**.6)/(i+1) for i, p in enumerate(partials))
    y[:int(.004*SR)] += noise(.004)*.6; return norm(y, .6)
def rubble(d=1.4, n=44):
    y = np.zeros(int(d*SR))
    for i in range(n):
        u = R.random()**1.4
        add(y, knock(R.uniform(130, 620), .12, 45), u*(d-.2), (1-u*.6)*R.random())
    y += lp(noise(d), 500)*dec(d, 3, .02)*.8
    return norm(y, .75)
def rumble(d=2.0):
    u = t_(d); y = lp(noise(d), 110, 4)*(1+.6*np.sin(u*31+np.sin(u*7)*3))
    return norm(y*np.sin(np.pi*np.clip(u/d, 0, 1))**.7, .85)
def thunder():
    d = 3.2; u = t_(d)
    y = bp(noise(d), 700, 5500)*np.exp(-u*9)*.8 + lp(noise(d), 260, 3)*np.exp(-u*1.3)*(1+.8*np.sin(u*17+3*np.sin(u*5)))*3
    y += lp(noise(d), 90, 3)*np.exp(-u*.9)*6
    return norm(y*np.minimum(1, (d-u)/.4), .95)
def grind(d=1.2, f=900):
    u = t_(d); am = np.maximum(0, lp(noise(d), 28)*9)
    y = bp(noise(d), 120, f)*am + lp(noise(d), 160)*1.5
    return norm(y*np.sin(np.pi*u/d)**.5, .7)
def creak(d=.9, f0=180):
    u = t_(d); f = f0*(1+.5*u/d+.06*np.sin(u*23))
    ph = np.cumsum(f)/SR; pulses = (np.diff(np.floor(ph*.33), prepend=0) > 0).astype(float)
    y = bp(pulses*6+(ph % 1-.5)*.25, 300, 2600)
    return norm(y*np.sin(np.pi*u/d), .45)
def bell(f, d=1.6, k=3.0):
    tt = t_(d); y = sum(np.sin(2*np.pi*f*p*tt)*np.exp(-tt*k*(1+i*.7))*a for i, (p, a) in enumerate(((1, 1), (2.76, .45), (5.4, .2), (8.9, .08))))
    return y*np.minimum(1, tt/.003)
def chime():
    y = np.zeros(int(2.4*SR))
    for i, f in enumerate((1175, 1480, 1760, 2349)): add(y, bell(f, 1.9, 2.6), i*.09, .5)
    return norm(y, .4)
def sparkle_s():
    y = np.zeros(int(1.6*SR))
    for i in range(22): add(y, bell(R.choice([2349, 2960, 3520, 4186, 4699]), .5, 10), i*.05+R.random()*.04, .2+R.random()*.3)
    return norm(y, .3)
def coin():
    y = bell(3300+R.uniform(-200, 200), .35, 14)+bell(4700, .35, 20)*.6
    return norm(y, .3)
def pop(): return norm(sweep(300, 1400, .09, .6)*dec(.09, 30)+hp(noise(.09), 2000)*dec(.09, 90)*.5, .7)
def boing():
    u = t_(.55); f = 190*(1+.55*np.sin(u*2*np.pi*11)*np.exp(-u*6))*(1+u*.5)
    return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*5)*np.minimum(1, u/.005), .5)
def bonk():
    y = np.zeros(int(.6*SR)); add(y, knock(230, .35, 14, (1, 1.6, 2.9)), 0, 1.2); add(y, thump(90, .3, 16), 0, 1); add(y, boing(), .05, .4); return norm(y, .95)
def whistle(f0, f1, d, v=.35, vib=0):
    u = t_(d); f = f0*(f1/f0)**(u/d)*(1+vib*np.sin(u*38))
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(u), .01, d*.35)*v
# ---------------------------------------------------------------- hayvon ovozlari (so'zsiz)
def voice(d, f0, f1, forms, breath=.12, vib=0.0, trem=0.0, mid=None, rough=0.0):
    n = int(d*SR); u = np.linspace(0, 1, n)
    f = f0+(f1-f0)*u
    if mid: f = np.where(u < .5, f0+(mid-f0)*u*2, mid+(f1-mid)*(u-.5)*2)
    f = f*(1+vib*np.sin(u*d*2*np.pi*6)+.008*lp(noise(d+.01)[:n], 30)*8)
    ph = np.cumsum(f)/SR % 1
    src = np.where(ph < .6, np.sin(np.pi*ph/.6)**2, 0.0); src = np.diff(src, prepend=0)*SR/(f*4)
    if rough: src *= 1+rough*np.sign(np.sin(2*np.pi*np.cumsum(f*.5)/SR))
    src = src + noise(d+.01)[:n]*breath
    y = sum(bp(src, fm*.86, fm*1.16, 1)*a for fm, a in forms) + lp(src, forms[0][0])*.25
    if trem: y *= 1-trem*(.5+.5*np.sin(u*d*2*np.pi*13))
    return norm(y*env(n, min(.03, d*.2), d*.35), .7)
A = ((750, 1.0), (1150, .7), (2700, .25)); O = ((450, 1.0), (850, .6), (2500, .15)); U = ((330, 1.0), (800, .35), (2300, .1))
E = ((500, 1.0), (1750, .6), (2500, .3)); I = ((320, .9), (2200, .7), (3000, .35)); M = ((280, 1.0), (1000, .15), (2200, .05))
def seq(parts, total):
    y = np.zeros(int(total*SR))
    for at, x, g in parts: add(y, x, at, g)
    return y
def vox(name):
    j = R.uniform(.94, 1.07)
    if name == 'grunt_low': return voice(.38, 120*j, 88, O, .2, rough=.3)
    if name == 'push_grunt': return voice(.85, 105*j, 138, A, .25, trem=.35, rough=.4)
    if name == 'yelp': return voice(.28, 520*j, 430, A, .1, mid=880)
    if name == 'whimper': return seq([(0, voice(.34, 620*j, 480, I, .1, .03), 1), (.42, voice(.55, 560, 370, I, .14, .04), .8)], 1.1)
    if name == 'squawk': return voice(.34, 420*j, 330, E, .3, mid=640, rough=.6)
    if name == 'hmph': return seq([(0, voice(.14, 210, 190, M, .5), 1), (.17, voice(.22, 250, 170, M, .4), 1)], .45)
    if name == 'chuckle' or name == 'chuckle_low':
        f = 130 if name == 'chuckle_low' else 300
        return seq([(i*.15, voice(.11, f*j*(1-i*.04), f*.85, O, .25), 1-i*.15) for i in range(4)], .75)
    if name == 'snicker': return seq([(i*.12, voice(.08, 470*j*(1-i*.02), 420, E, .6), 1-i*.07) for i in range(8)], 1.1)
    if name == 'huh': return voice(.3, 190*j, 310, A, .2)
    if name == 'hmm': return voice(.55, 250*j, 290, M, .08, mid=220)
    if name == 'hum': return seq([(0, voice(.25, 440, 440, M, .05), 1), (.28, voice(.25, 494, 494, M, .05), 1), (.56, voice(.45, 587, 587, M, .05, .02), 1)], 1.1)
    if name == 'hum_low': return seq([(0, voice(.3, 180*j, 175, M, .06), 1), (.34, voice(.45, 220, 215, M, .06, .02), 1)], .85)
    if name in ('sigh', 'sigh_low'):
        f = 150 if name == 'sigh_low' else 330
        return voice(1.0, f*j, f*.62, O, 1.4)
    if name == 'whine_low': return voice(.9, 165*j, 120, U, .15, .04, mid=200)
    if name == 'yawn': return voice(1.8, 190*j, 130, A, .35, .02, mid=330)
    if name == 'growl': return voice(.9, 78*j, 70, O, .3, trem=.5, rough=.8)
    if name in ('snore', 'snore_small'):
        small = name == 'snore_small'
        a = voice(.8, 190 if small else 85, 210 if small else 95, O, .9, trem=.0 if small else .6, rough=.2)
        b = whistle(1100 if small else 700, 700 if small else 450, .8, .25) + bp(noise(.8), 400, 1800)*env(int(.8*SR), .2, .4)*.2
        return seq([(0, a, .7), (.95, b, 1)], 1.8)
    if name == 'sneeze': return seq([(0, voice(.35, 320, 520, A, .5), .6), (.45, bp(noise(.22), 900, 7000)*dec(.22, 14, .004), 1.4), (.45, voice(.25, 600, 300, I, .4), .8)], .8)
    if name == 'gulp': return seq([(0, bubble(230, .11, 2.6), 1.4), (.11, bubble(420, .07, .6), .7)], .3)
    if name == 'pant': return seq([(i*.3, bp(noise(.2), 600, 2600)*env(int(.2*SR), .05, .12), .9-(i % 2)*.3) for i in range(6)], 1.9)
    if name == 'whisper': return seq([(i*.13+R.random()*.02, bp(noise(.11), R.uniform(1200, 2500), 6000)*env(int(.11*SR), .02, .05), R.uniform(.4, 1)) for i in range(11)], 1.6)
    if name in ('cheer_high', 'cheer_low'):
        f = 190 if name == 'cheer_low' else 430
        return seq([(0, voice(.5, f*j, f*1.1, A, .15, .02, mid=f*1.6), 1), (.55+R.random()*.2, voice(.45, f*1.3, f, E, .15, .03, mid=f*1.7), .8)], 1.3)
    if name == 'far_laugh':
        y = seq([(i*.14+R.random()*.03, voice(.1, R.choice([300, 420, 520]), 300, R.choice([A, E, O]), .2), R.uniform(.5, 1)) for i in range(10)], 1.7)
        return lp(y, 1400)*.6
    return None

def make(name, gravel=False):
    if name.startswith('step_'): return step(name, gravel)
    v = vox(name)
    if v is not None: return v*.75
    if name == 'swoosh': return swoosh(1)
    if name == 'jump': return swoosh(.8, .3)*.8
    if name == 'land': return norm(seq([(0, thump(110, .22, 22, .6), 1), (0, rustle(.18, 700, 4000, 22), .4)], .25), .55)
    if name == 'thud': return norm(seq([(0, thump(85, .35, 13, .5), 1), (.02, rustle(.25, 500, 3000, 14), .35)], .4), .75)
    if name == 'thud_big': return norm(seq([(0, thump(52, .9, 6, .5, 600), 1), (.02, rubble(.7, 16), .35)], 1.0), .95)
    if name == 'thud_soft': return norm(thump(75, .5, 9, .2, 500), .6)
    if name == 'slip': return seq([(0, whistle(500, 1700, .32, .3), 1), (0, swoosh(1.3, .35), .8)], .4)
    if name == 'zip': return seq([(0, swoosh(2.2, .28), 1.0), (0, whistle(350, 1500, .2, .14), 1)], .3)
    if name == 'twirl': return seq([(0, swoosh(1.2, .5), .7), (.12, bell(2637, .6, 8), .1), (.2, bell(3136, .6, 8), .08)], .8)
    if name == 'fan': return seq([(i*.032, swoosh(1.6, .09), .5+.4*math.sin(i/14*math.pi)) for i in range(14)] + [(.45, bell(1760, .9, 4), .25)], 1.4)
    if name == 'flutter': return seq([(i*.07, swoosh(2.2, .055), 1-i*.07) for i in range(12)], .95)
    if name == 'splash': return splash()
    if name == 'splash_big': return splash(True)
    if name == 'drip': return drip()
    if name == 'trickle': return norm(stream(2.6, 90, 1.2)*env(int(2.6*SR), .3, 1.0), .35)
    if name == 'water_die': return norm(seq([(0, stream(1.6, 60)*env(int(1.6*SR), .02, 1.3), 1), (1.7, drip(), .15), (2.1, drip(), .1)], 2.6), .4)
    if name == 'water_burst': return water_burst(9.0)
    if name == 'water_arrive': return norm(water_burst(3.6)*env(int(3.6*SR), 1.2, 2.0), .5)
    if name == 'pour': return norm(stream(1.4, 200, 1.4)*env(int(1.4*SR), .1, .4), .35)
    if name == 'crack': return crack()
    if name == 'rubble': return rubble()
    if name == 'rock_crash': return norm(seq([(0, thump(44, 1.4, 3.5, .8, 1400), 1.6), (0, crack(), 1), (.05, rubble(2.4, 90), 1.0)], 2.6), .98)
    if name == 'rumble': return rumble(2.4)
    if name == 'thunder': return thunder()
    if name == 'rock_grind': return grind(1.6, 1100)
    if name == 'stone_scrape': return grind(.65, 3000)*.7
    if name == 'stone_put': return norm(seq([(0, knock(520*R.uniform(.8, 1.2)), 1), (.07, knock(680), .35)], .3), .5)
    if name == 'tap_stone': return norm(seq([(0, knock(880*R.uniform(.85, 1.15), .14, 55), 1), (0, hp(noise(.05), 3000)*dec(.05, 90), .3)], .2), .45)
    if name == 'dig': return norm(seq([(0, rustle(.16, 400, 3200, 20), 1), (.02, thump(130, .08, 50), .4)], .2), .4)
    if name == 'scrape_feet': return seq([(i*.085, rustle(.09, 600, 4000, 30), .5) for i in range(6)], .65)
    if name == 'creak': return creak()
    if name == 'gate': return norm(seq([(0, creak(1.3, 300), 1.2), (1.25, knock(180, .6, 9, (1, 2.76, 5.4)), .9)], 1.9), .6)
    if name == 'lock': return norm(seq([(0, knock(2100, .06, 90), .7), (.14, knock(1500, .08, 70), 1), (.3, knock(900, .12, 40), .8)], .5), .55)
    if name == 'pottery': return norm(seq([(0, knock(760, .25, 20, (1, 1.5, 2.6)), 1), (.18, knock(690, .25, 22, (1, 1.5, 2.6)), .6)], .5), .45)
    if name == 'empty_jug': return norm(seq([(0, knock(210, .5, 10, (1, 2.1, 3.3)), 1), (.4, knock(196, .5, 10, (1, 2.1, 3.3)), .6)], 1.0), .4)
    if name == 'shake_jug': return seq([(i*.11, knock(230, .1, 30), .4) for i in range(9)], 1.1)
    if name == 'clink': return norm(bell(1900, .5, 12), .3)
    if name == 'coin': return coin()
    if name == 'sparkle': return sparkle_s()
    if name == 'chime': return chime()
    if name == 'idea': return norm(seq([(0, bell(1760, 1.2, 4), 1), (.08, bell(2637, 1.2, 4), .7)], 1.4), .45)
    if name == 'tiny_note': return norm(bell(2093, .8, 5), .25)
    if name == 'sting': return norm(seq([(0, thump(70, .5, 8), 1), (0, swoosh(1.5, .3), 1)], .6), .7)
    if name == 'boing': return boing()
    if name == 'pop': return pop()
    if name == 'bonk': return bonk()
    if name == 'dizzy': return norm(seq([(i*.19, whistle(1500, 1150, .16, .3, .03), .8-i*.06) for i in range(8)], 1.7), .28)
    if name == 'grow': return norm(seq([(0, whistle(300, 900, 1.2, .2, .02), 1)]+[(.25+i*.13, bell(f, 1.0, 5), .25) for i, f in enumerate((1175, 1480, 1760, 2349, 2960))], 2.0), .35)
    if name == 'drum_foot': return norm(thump(95, .22, 22, .4), .4)
    if name == 'scratch': return seq([(i*.24, rustle(.2, 1500, 5500, 12), .6) for i in range(6)], 1.5)
    if name == 'pat': return norm(seq([(0, thump(180, .09, 45, .4), 1), (.2, thump(170, .09, 45, .4), .8)], .35), .35)
    if name == 'cloth': return seq([(0, rustle(.35, 900, 5000, 9), .5), (.3, rustle(.3, 800, 4500, 10), .4)], .65)
    if name == 'chirp': return chirp()
    if name == 'hawk': return norm(voice(1.3, 2300, 1500, ((2200, 1.0), (3600, .5)), .25, .02, mid=2500), .18)
    raise KeyError(name)

def chirp(f=None):
    f = f or R.uniform(2600, 4600)
    parts = []; at = 0
    for i in range(R.randint(2, 6)):
        d = R.uniform(.04, .11); parts.append((at, whistle(f*R.uniform(.85, 1.2), f*R.uniform(.8, 1.35), d, .5), 1)); at += d+R.uniform(.01, .05)
    return norm(seq(parts, at+.15), .25)

# ---------------------------------------------------------------- muhit
def ambience(name, d):
    n = int(d*SR); u = t_(d)[:n]
    if name == 'wind':
        f = 380+230*np.sin(u*.7)+150*np.sin(u*1.9+2)
        y = svf(noise(d)[:n], f, .9)*(.6+.4*np.sin(u*.9+1))
        return norm(y, .22)
    if name == 'birds':
        y = np.zeros(n); at = R.random()*.6
        birds = [R.uniform(2500, 4800) for _ in range(4)]
        while at < d-.6:
            add(y, chirp(R.choice(birds)), at, R.uniform(.25, .9)); at += R.uniform(.25, 1.3)
        return y*.7
    if name == 'water': return norm(stream(d, 75), .22)
    if name in ('night', 'cicada'):
        y = np.zeros(n)
        if name == 'night':
            for fr, rate, ph in ((4300, 2.1, 0), (3700, 1.6, .4), (4900, 2.6, .9)):
                gate = ((u*rate+ph) % 1 < .42)*(np.sin(2*np.pi*34*u) > 0)
                y += np.sin(2*np.pi*fr*u)*lp(gate.astype(float), 400)*.4
        else:
            y = bp(noise(d)[:n], 4200, 7200)*(.6+.4*np.sin(2*np.pi*46*u))*(.7+.3*np.sin(u*1.3))
        return norm(y, .09)
    if name == 'rain':
        y = bp(noise(d)[:n], 900, 8000)*.6+lp(noise(d)[:n], 500)*.5
        drops = np.zeros(n); idx = rng.integers(0, n, int(d*260)); drops[idx] = rng.uniform(-1, 1, len(idx))
        return norm(y+bp(drops, 1500, 6000)*9, .3)
    if name == 'flood': return water_burst(d)*.5
    raise KeyError(name)

# ---------------------------------------------------------------- yig'ish
def pan_gain(p):
    a = (np.clip(p, -1, 1)+1)*math.pi/4
    return math.cos(a)*1.414, math.sin(a)*1.414

def build(shots, total, out_wav):
    N = int((total+2)*SR); sfx = np.zeros((2, N)); amb = np.zeros((2, N))
    def put(bus, x, at, g, pan=0.0):
        i = int(max(0, at)*SR)
        if i >= N: return
        n = min(len(x), N-i); l, r = pan_gain(pan)
        bus[0, i:i+n] += x[:n]*g*l; bus[1, i:i+n] += x[:n]*g*r
    cache = {}
    def snd(name, gravel):
        # bir xil tovush takrorlansa ham har safar sal boshqacha bo'lsin
        key = (name, gravel, R.randrange(4))
        if key not in cache:
            y = np.asarray(make(name, gravel), float)
            cache[key] = y*env(len(y), .0015, .02)       # boshi va oxiri silliq: chirtillamasin
        return cache[key]
    gravel_shots = {'storm', 'dam', 'bear_push', 'fox_wolf', 'dig', 'giveup', 'days', 'return', 'lever', 'push', 'sloth', 'pebble', 'burst', 'climb'}
    for s in shots:
        gr = s.name in gravel_shots
        def place(t, name, g, x=None):
            c = s.camera(t); pan = 0.0; zg = 1.0
            if x is not None:
                sx = (x-c.x)*c.z/960
                if abs(sx) > 1.5: g *= .25
                pan = sx*.6; zg = .7+.3*min(c.z, 2.4)
            if name.startswith('step_') or name == 'swoosh': g *= zg
            put(sfx, snd(name, gr), s.start+t/s.k+R.uniform(-.006, .006), g, pan)
        for t, name, g in s.ev: place(t, name, g)
        for a in s.actors:
            for t, name, g in a.auto_events(s.dur):
                if name == 'swoosh': g *= .55
                place(t, name, g, a.pos(t)[0])
        for name, g in s.amb.items():
            fade = .5
            x = ambience(name, s.len+fade*2)
            x = x*env(len(x), fade*1.6, fade*1.6)
            put(amb, x, s.start-fade, g, -.12)
            put(amb, np.roll(x, SR//3), s.start-fade, g*.55, .35)
    # yumshoq aks-sado (ochiq joy)
    ir = noise(.9)*np.exp(-t_(.9)*6.5); ir[:int(.02*SR)] = 0; ir = lp(ir, 4200); ir /= np.sqrt((ir**2).sum())
    wet = np.stack([fftconvolve(sfx[0], ir)[:N], fftconvolve(sfx[1], np.roll(ir, 331))[:N]])
    mix = lp(sfx+wet*.16+amb*.9, 11000)      # o'tkir shivirni yumshatish
    write(out_wav, mix)

def write(path, x):
    m = np.abs(x).max()
    if m > .98: x = x*(.98/m)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x.T, -1, 1)*32767).astype(np.int16).tobytes())
