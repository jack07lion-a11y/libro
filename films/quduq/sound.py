"""Quduq: tabiiy tovushlar (vidIQ tekin kutubxonasi + sintez) va yozib chiqilgan musiqa (nay, setor, doira: hammasi sintez).
Vaqtlar film.py dagi sahnalardan olinadi. Musiqa halqa emas: har ibora aktyorning bir harakatiga javob beradi, ko'p joyda jim."""
import sys, subprocess, numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample, fftconvolve, lfilter
import film as F
O, S = sys.argv[1], sys.argv[2]; SR = 48000; END = F.END; N = int(SR * END); rng = np.random.default_rng(3)
AT = {s[0]: float(a) for a, s in zip(F.T0, F.SH)}; DU = {s[0]: s[1] for s in F.SH}; T = lambda n, q=0.: AT[n] + q
fx = np.zeros((N, 2)); wet = np.zeros((N, 2)); well = np.zeros((N, 2)); mu = np.zeros((N, 2)); muw = np.zeros((N, 2))
def filt(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def norm(x): return x / max(abs(x).max(), 1e-6)
_c = {}
def L(n):
    if n not in _c:
        r, x = wavfile.read(f'{S}/{n}.wav'); x = x.astype(float); x = x.mean(1) if x.ndim > 1 else x; _c[n] = norm(x if r == SR else resample(x, int(len(x) * SR / r)))
    return _c[n]
def cut(x, a, b, fi=.004, fo=.05):
    x = x[int(a * SR):int(b * SR)].copy(); i, o = max(1, int(fi * SR)), max(1, int(min(fo, len(x) / SR / 2) * SR)); x[:i] *= np.linspace(0, 1, i); x[-o:] *= np.linspace(1, 0, o); return x
def rate(x, r): return np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x)
def put(x, t, g=1., pan=0., rev=0., w=0., bus=None):
    i = int(t * SR); x = x[max(0, -i):]; i = max(i, 0); x = x[:max(0, N - i)]
    if not len(x): return
    a = (pan + 1) * np.pi / 4; y = np.c_[x * np.cos(a), x * np.sin(a)] * g * 1.2; b = fx if bus is None else bus; b[i:i + len(y)] += y
    if rev: (muw if bus is mu else wet)[i:i + len(y)] += y * rev
    if w: well[i:i + len(y)] += y * w
def bed(n, t0, t1, g, lo=60, hi=9000, fade=.5):      # uzun fon, choki eshitilmaydi
    x = filt(L(n), lo, hi); k = int(.8 * SR); m = int((t1 - t0 + 2 * fade) * SR); y = np.zeros(m + len(x)); i = 0; h = len(x) - k; e = np.ones(len(x)); e[:k] = np.sin(np.linspace(0, np.pi / 2, k)); e[-k:] = np.cos(np.linspace(0, np.pi / 2, k))
    while i < m: y[i:i + len(x)] += x * e; i += h
    y = y[k // 2:k // 2 + m]; f = int(2 * fade * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); put(y, t0 - fade, g * .7, -.35); put(np.roll(y, SR * 2), t0 - fade, g * .7, .35)
# ---------- kichik sintezlar ----------
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-np.maximum(t - a, 0) / d)
def breath(d, out=1, f=900):      # nafas: og'iz bo'shlig'idan o'tgan havo
    n = int(d * SR); x = rng.normal(size=n); y = filt(x, f * .7, f * 1.5) + .6 * filt(x, 2100 if out else 2700, 3600) + .25 * filt(x, 200, 500) * out; e = np.sin(np.pi * np.linspace(0, 1, n) ** (.55 if out else 1.3)) ** 1.4; return norm(y * e)
def thud(f=70, d=.12): n = int(.5 * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (f * t + 1.6 * f * .02 * (1 - np.exp(-t / .02)))) * np.exp(-t / d) + filt(rng.normal(size=n), 100, 700) * np.exp(-t / .025) * .6)
def sand(d=.25, f=2600): n = int(d * SR); return norm(filt(rng.normal(size=n) * (rng.random(n) > .5), f * .4, f * 1.8) * env(n, .02, d * .35))
def swish(d, lo=400, hi=2600):
    n = int(d * SR); x = rng.normal(size=n); u = np.sin(np.pi * np.linspace(0, 1, n)); return norm(filt(x, lo, (lo + hi) / 2) * u ** 2 + filt(x, hi * .7, hi * 1.5) * u ** 5)
def plink(f=1100, d=.09): n = int(.35 * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * (f * t + f * .35 * t ** 2 / .12)) * np.exp(-t / d) * np.minimum(t / .002, 1))
def lap(i): d = rate(L('drop'), .55 + .1 * (i % 3)); n = int(.10 * SR); y = np.zeros(max(n, len(d))); y[:len(d)] += d * .8; y[:n] += filt(rng.normal(size=n), 900, 4200) * env(n, .012, .025) * .8; return norm(y)
def scrape(d=.5): n = int(d * SR); x = rng.normal(size=n); m = np.abs(filt(rng.normal(size=n), 20, 90)); return norm(filt(x * m, 300, 2600) * np.sin(np.pi * np.linspace(0, 1, n)))
def fizz(d=.7): n = int(d * SR); x = rng.normal(size=n) * (rng.random(n) > .96); return norm(filt(x, 3500, 12000) * np.exp(-np.linspace(0, 5, n)))
STEP = [cut(L('steps'), a - .04, a + .34) for a in (.65, 1.25, 1.8, 2.4, 3.0, 3.6, 4.2)]
def steps(n, v, st, o, g, pan=0., pan2=0., t1=None, rev=.05, r=1.):      # oyoq yerga tekkan zahoti (gait bilan bir xil)
    d = .5 * st / (v * .6); k = 0; e = t1 or DU[n]
    while k * d < e:
        q = k * d; put(rate(STEP[(k * 3 + o) % 7], r * rng.uniform(.93, 1.07)), T(n, q), g * rng.uniform(.85, 1.1), pan + (pan2 - pan) * q / e, rev); put(sand(.3), T(n, q + .05), g * .22, pan); k += 1
# ---------- fon ----------
E = AT['qoldirdi']
bed('wind', 0, AT['ichidan'], .22, 80, 6000); bed('cicada', 0, AT['yugur'], .035, 2500, 9000); bed('wind2', 0, 6, .10, 80, 1200, 1.2)
bed('wind', AT['yetmadi'], AT['suvga'], .13, 80, 5000); bed('wind', AT['tortdi'], AT['aks'], .11, 80, 4500); bed('wind', AT['qaror'], AT['sirpandi'], .08, 80, 4000)
bed('wind2', AT['sirpandi'], AT['ichadi'], .09, 80, 3000); bed('wind', AT['ichadi'], END, .09, 80, 3500, 1.); bed('cicada', AT['arqon'], AT['suvga'], .02, 2500, 9000); bed('cicada', E + 1, END, .018, 2500, 7000, 1.5)
bed('cave', AT['ichidan'], AT['yetmadi'], .20, 60, 5000, .12); bed('cave', AT['yetmadi'], AT['arqon'], .06); bed('cave', AT['suvga'], AT['tortdi'], .16, 60, 4000, .1)
put(cut(L('hawk'), 0, 1.7, fo=.4), 1.5, .16, .4, .8); put(cut(L('hawk'), 5.3, 7.1, fo=.5), 24.5, .07, -.3, .9)
# ---------- 1. yo'l ----------
steps('uzoq', 34, 40, 0, .10, -.15); steps('oyoq', 42, 40, 1, .62, -.2, .15)
for k in range(4): put(thud(150, .03), T('oyoq', .05 + k * .79), .20, .2); put(sand(.4, 1800), T('oyoq', .5 + k * .79), .16, -.1)
steps('holsiz', 36, 38, 2, .36)
for a, q in (('oyoq', .3), ('oyoq', 1.7), ('holsiz', .2), ('holsiz', 1.6), ('holsiz', 2.9)): put(breath(.5, 0, 1100), T(a, q), .10); put(breath(.75, 1, 760), T(a, q + .6), .17)
put(cut(L('cloth'), .15, .6), T('holsiz', 1.05), .22); put(cut(L('cloth2'), .3, .95), T('holsiz', 1.6), .16)
# ---------- 2. so'nggi tomchi ----------
for q in (.25, .37, .5, .62): put(cut(L('cloth'), .2, .38), T('tomchi', q), .22); put(plink(rng.uniform(500, 620), .03), T('tomchi', q + .05), .06)
put(cut(L('cloth2'), .15, .8), T('tomchi', .9), .22); put(breath(1.0, 0, 800), T('tomchi', 1.3), .13); put(breath(.6, 1, 700), T('tomchi', 2.5), .10)
put(swish(.3, 700, 2500), T('tomchi', 3.25), .10); put(L('gasp'), T('tomchi', 3.47), .30); put(breath(1.1, 1, 620), T('tomchi', 4.0), .24)
put(thud(120, .05), T('tomchi', 5.38), .40); put(sand(.35), T('tomchi', 5.4), .25)
put(L('drop'), T('qumga', .41), .55, 0, .35); put(plink(900, .05), T('qumga', .42), .22, 0, .4); put(fizz(1.1), T('qumga', .55), .30)
# ---------- 3. quduq! ----------
put(cut(L('cloth'), .2, .6), T("ko'rdi", 1.2), .22); put(L('gasp2'), T("ko'rdi", 1.96), .75, .1, .1); put(breath(.35, 1, 1000), T("ko'rdi", 2.7), .3); put(L('cloth2'), T("ko'rdi", 3.2), .3)
put(cut(L('creak'), .8, 2.4, fo=.3), T('sarob', .3), .10, .3, .3)
steps('yugur', 205, 104, 0, .62, -.1, .1, 2.4, r=1.12)
for k in range(5): put(breath(.17, k % 2, 1150), T('yugur', .15 + k * .45), .24, .1); put(cut(L('cloth'), .2, .5), T('yugur', .1 + k * .423), .13)
put(L('grunt2'), T('yugur', 2.42), .42); put(swish(.35), T('yugur', 2.42), .3); put(thud(62, .16), T('yugur', 2.70), 1.); put(L('fall'), T('yugur', 2.68), .62); put(sand(.9, 2000), T('yugur', 2.75), .5); put(breath(.5, 1, 800), T('yugur', 3.05), .28)
put(cut(L('cloth2'), .2, 1.2), T('yugur', 3.45), .3); put(thud(170, .03), T('yugur', 4.15), .35, -.05); put(thud(150, .03), T('yugur', 4.22), .35, .1)
# ---------- 4. quduq ichi ----------
put(thud(190, .03), T('ichidan', .3), .3, -.3, 0, .9); put(thud(170, .03), T('ichidan', .38), .3, .3, 0, .9); put(scrape(.3), T('ichidan', .9), .22, -.2, 0, .9); put(cut(L('gasp2'), 0, .9), T('ichidan', 1.0), .25, 0, 0, .9)
for q, g in ((1.25, .15), (1.55, .22)): put(thud(300, .02), T('ichidan', q), g, .2, 0, .9)
put(L('splash'), T('ichidan', 1.99), .75, 0, 0, 1.); put(plink(430, .08), T('ichidan', 2.03), .3, 0, 0, 1.); put(cut(L('laugh'), .15, 1.7, fo=.3), T('ichidan', 2.5), .42, -.1, 0, 1.)
for q in (3.4, 3.95): put(L('drop'), T('ichidan', q), .2, .3, 0, 1.)
put(L('grunt'), T('yetmadi', .3), .30, 0, 0, .5); put(cut(L('cloth'), .15, .6), T('yetmadi', .35), .25)
for q in (.98, 1.4, 1.75, 2.05): put(swish(.22, 500, 2000), T('yetmadi', q), .2, .1, 0, .5)
put(breath(.8, 1, 700), T('yetmadi', 2.3), .28, 0, 0, .3); put(L('drop'), T('yetmadi', 1.2), .12, .2, 0, 1.)
# ---------- 5. fikr ----------
put(cut(L('rope'), 0, .5), T('arqon', .5), .3, .2); put(cut(L('creak'), .8, 1.8), T('arqon', .6), .14, .3); put(cut(L('rope2'), 0, .4), T('arqon', 2.0), .25, .2); put(breath(1.1, 1, 600), T('arqon', 2.05), .3)
for q in (2.35, 2.9, 3.4): put(swish(.4, 300, 1100), T('arqon', q), .07, .3)
for q in (3.62, 3.75, 3.87): put(cut(L('cloth'), .2, .3), T('arqon', q), .16)
put(L('gasp'), T('arqon', 3.95), .55); put(cut(L('laugh2'), .05, .6), T('arqon', 4.45), .28); put(cut(L('cloth2'), .2, .8), T('arqon', 4.4), .25)
put(cut(L('cloth'), .1, .9), T('yechdi', .45), .4); put(cut(L('cloth2'), .3, 1.), T('yechdi', 1.05), .3)
for k in range(3): put(cut(L('cloth2'), .1, .9), T('yechdi', 1.7 + k * .95), .5, -.25); put(swish(.5, 600, 2200), T('yechdi', 1.75 + k * .95), .16, -.4)
put(cut(L('cloth'), .2, .7), T('yechdi', 4.6), .3)
for q in (.05, .5, .95, 1.4, 1.8): put(cut(L('cloth'), .2, .42), T('tugun', q), .3, rng.uniform(-.2, .2)); put(cut(L('rope2'), .02, .3), T('tugun', q + .2), .12)
put(cut(L('rope'), 0, .45), T('tugun', 2.55), .55); put(L('grunt2'), T('tugun', 2.52), .22); put(cut(L('rope'), 1.05, 1.7), T('tugun', 3.0), .45)
# ---------- 6. suvga ----------
put(L('grunt2'), T('tashladi', .28), .45); put(swish(.5, 400, 2400), T('tashladi', .42), .55, .1); put(cut(L('rope'), 0, .5), T('tashladi', .92), .4, .3)
for k in range(6): put(cut(L('rope2'), .02, .32), T('tashladi', .95 + k * .31), .28, .1); 
put(cut(L('creak'), .8, 2.6, fo=.4), T('tashladi', 1.0), .22, .3)
for k in range(5): put(cut(L('rope2'), .02, .3), T('suvga', .1 + k * .28), .13 , 0, 0, .7)
put(L('splash'), T('suvga', 1.45), .9, 0, 0, .8); put(filt(L('splash2'), 60, 900), T('suvga', 1.46), 1., 0, 0, .3)
for k in range(16): put(plink(rng.uniform(260, 700), .05), T('suvga', 1.6 + k * .07), .13, rng.uniform(-.5, .5))
# ---------- 7. tortish ----------
def pull(n, T_, q0, q1, g, gr=(), low=1.):
    k = 0; q = q0
    while q < q1:
        put(cut(L('rope'), 0, .42) if k % 2 else cut(L('rope2'), .02, .42), T(n, q), .36 * g, -.1); put(cut(L('creak'), .85, 1.5) if k % 2 else cut(L('creak'), 2.9, 3.5), T(n, q + .12), .17 * g, .3)
        put(breath(.32, 1, 780), T(n, q + .05), .22 * g); put(breath(.2, 0, 1200), T(n, q + .4 * T_), .10 * g)
        if k in gr: put(rate(L('grunt') if k % 3 else L('grunt2'), low * rng.uniform(.94, 1.04)), T(n, q + .02), .42 * g)
        k += 1; q += T_ / 2
pull('tortdi', 1.02, 0, 6.5, 1., (0, 3, 5, 8, 11)); put(sand(.8, 1900), T('tortdi', 3.25), .45, -.2); put(L('grunt'), T('tortdi', 3.3), .4)
for k in range(9): put(L('drop'), T('tortdi', 4.4 + k * .24), .10 + .02 * k, .3, .1, .5)
# ---------- 8. labida, keyin it ----------
put(L('drops'), T('labida', .1), .30); put(breath(.9, 0, 800), T('labida', 1.0), .16); put(cut(L('laugh2'), 0, .3), T('labida', .25), .12)
for q in (2.3, 2.7): put(L('drop'), T('labida', q), .25)
wh = L('whine'); put(filt(wh, 200, 5000), T('labida', 3.05), .30, .5, .25); put(cut(wh, .1, 1.2, fo=.2), T('it', 1.4), .36, .15, .06); put(cut(rate(wh, 1.06), .3, 1.4, fo=.2), T('it', 2.35), .24, .15)
pt = L('pant2')
put(cut(pt, 0, 2.7, fo=.2), T('it', .05), .38, .2); put(cut(pt, 2.7, 3.6), T('it', 3.1), .28, .2); put(cut(pt, 0, 2.4, fo=.4), T('labida', 4.1), .10, .6); put(thud(75, .08), T('it', 3.1), .42, .1); put(sand(.4), T('it', 3.12), .3)
put(L('drop'), T('it', .9), .18, -.4)
put(cut(pt, 1., 3.4), T('ikkilandi', .1), .09, .6)
for a, q in (('ikkilandi', .9), ('ikkilandi', 1.9), ('qaror', .3)): put(L('drop'), T(a, q), .28)
def adam(t, g=.22): put(cut(filt(L('gulp'), 100, 1600), 0, .35), t, g)
adam(T('labida', 1.45)); adam(T('ikkilandi', 2.3), .32)
for s in (.15, 1.3, 2.6): put(L('drop'), T('aks', s), .5, 0, .8); put(plink(620, .12), T('aks', s + .01), .16, 0, .9)
put(breath(.7, 0, 800), T('qaror', .5), .24); put(breath(1.1, 1, 600), T('qaror', 1.2), .34)
# ---------- 9. berdi ----------
put(cut(L('cloth2'), .1, 1.2), T('berdi', .15), .35); put(thud(85, .08), T('berdi', .95), .42, -.1); put(sand(.3), T('berdi', .97), .3); put(cut(pt, 0, 1.6, fo=.2), T('berdi', .2), .16, .4); put(cut(rate(wh, 1.15), .1, .6), T('berdi', 1.75), .22, .3); put(sand(.25), T('berdi', 1.5), .2); put(cut(L('gasp2'), 0, .3), T('berdi', 2.35), .08, .3)
def laps(n, f0, q0, q1, g, off=0):
    k = np.ceil(f0(q0)); 
    for q in np.arange(q0, q1, 1 / 240):
        if f0(q) >= k: put(lap(int(k)), T(n, q), g * rng.uniform(.8, 1.1), .1); k += 1
laps('berdi', lambda q: (q - 3.0) * (3.2 if q < 4.6 else 4.4) + .75, 3.05, 7.4, .5); laps('ichdi', lambda q: q * 4.4 + .75, 0, 2.1, .7)
for q in np.arange(4.6, 7.3, .449): put(thud(110, .03), T('berdi', q), .07, .6)
put(cut(L('cloth'), .2, .5), T('berdi', 1.8), .12); put(lap(1), T('ichdi', 2.62), .35); put(cut(pt, 0, .9, fo=.2), T('ichdi', 2.8), .16, .2)
# ---------- 10. qolmadi ----------
put(cut(L('cloth'), .2, .5), T('qolmadi', .25), .25); put(L('drop'), T('qolmadi', .62), .42, 0, .15); put(plink(1000, .05), T('qolmadi', .86), .1); put(cut(L('laugh2'), .02, .95, fo=.2), T('qolmadi', .92), .34); put(cut(pt, 0, 2.6), T('qolmadi', .1), .10, .4); put(breath(.5, 0, 850), T('qolmadi', 2.3), .22)
pull('sirpandi', 1.35, 0, 2.2, 1.1, (0, 1, 2, 3), .93)
put(L('grunt'), T('sirpandi', 2.3), .5); put(norm(rate(L('rope'), 1.5)), T('sirpandi', 2.32), .6, .1); put(swish(1.0, 700, 3600), T('sirpandi', 2.35), .45, .2); put(L('gasp2'), T('sirpandi', 2.7), .35)
for k in range(9): put(cut(rate(L('rope2'), 1.3), .02, .2), T('sirpandi', 2.35 + k * .115), .24, .2)
put(thud(70, .12), T('sirpandi', 3.0), .7); put(sand(.5), T('sirpandi', 3.0), .4)
for k in range(7): put(rate(STEP[k % 7], 1.7), T('sirpandi', 2.78 + k * .09), .2 + .02 * k, -.6 + .06 * k)
put(cut(L('bark'), .30, .62), T('sirpandi', 2.74), .42, -.6, .15); put(cut(L('rope'), 0, .8), T('sirpandi', 3.43), .8, -.2); put(cut(L('creak'), .8, 2., fo=.4), T('sirpandi', 3.45), .42, .3); put(filt(rate(cut(L('bark'), .72, 1.2), .55), 60, 900), T('sirpandi', 3.55), .30, -.4); put(breath(.4, 1, 900), T('sirpandi', 3.8), .28); put(cut(L('rope'), 0, .45), T('sirpandi', 4.56), .5); put(cut(L('creak'), 2.9, 3.6), T('sirpandi', 4.75), .2, .3); put(cut(L('laugh2'), 0, .5), T('sirpandi', 4.12), .16)
pull('birga', .92, 0, 6.0, 1.05, (0, 2, 4, 7, 9, 12))
for k in range(12): put(filt(rate(cut(L('bark'), .72, 1.1), .6 + .05 * (k % 3)), 60, 1000), T('birga', .1 + k * .46), .16, -.5); put(sand(.25), T('birga', .05 + k * .46), .22, -.5)
for k in range(10): put(L('drop'), T('birga', 4.2 + k * .2), .10 + .02 * k, .3, .1, .4)
put(cut(L('laugh'), .15, .7), T('birga', 5.3), .3)
# ---------- 11. ichadi ----------
put(cut(L('drops'), 0, 1.), T('ichadi', 0), .3); put(breath(.4, 0, 800), T('ichadi', .55), .2); put(norm(rate(L('pour'), .95))[:int(2.1 * SR)] * np.linspace(1, .2, min(int(2.1 * SR), 10 ** 9)), T('ichadi', 1.12), .42, 0, .05)
for k in range(5): adam(T('ichadi', 1.22 + k * .418), .55)
put(breath(1.0, 1, 850), T('ichadi', 3.0), .5); put(L('splash2'), T('ichadi', 3.68), .36); put(cut(L('cloth'), .1, .7), T('ichadi', 3.7), .3)
for q in (3.7, 3.82, 3.94, 4.06): put(swish(.12, 900, 3500), T('ichadi', q), .3, rng.uniform(-.4, .4))
put(cut(L('laugh'), .12, 3.0, fo=.6), T('ichadi', 4.28), .62, -.1, .1); put(cut(L('bark'), 0, .3), T('ichadi', 4.75), .30, .3, .15); put(cut(L('bark'), .72, 1.05), T('ichadi', 5.5), .32, .3, .15); put(cut(pt, 0, 2.), T('ichadi', 4.4), .16, .3)
# ---------- 12. qoldirdi ----------
steps('qoldirdi', 40, 44, 3, .22, -.05, -.3, 7.); 
for k in range(24): put(rate(STEP[k % 7], 1.8), T('qoldirdi', .1 + k * .29), .06 * np.exp(-k * .09), -.35)
for q in (.8, 2.1, 3.9, 6.1, 8.9, 10.8): put(L('drop'), T('qoldirdi', q), .16, .3, .3, .5)
put(cut(L('creak'), .8, 2.6, fo=.5), T('qoldirdi', .2), .10, .3); put(cut(L('bark'), 0, .28), T('qoldirdi', 4.0), .10, -.4, .9)
for k in range(13): put(swish(.075, 500, 2200), T('qoldirdi', 6.45 + k * .08), .10 + .012 * k, .6 - .025 * k)
def tweet(t, g, f=3600):
    for i, (a, b, d) in enumerate(((1, 1.25, .07), (1.3, .95, .09), (1.05, 1.35, .06))): n = int(d * SR); u = np.linspace(0, 1, n); put(np.sin(2 * np.pi * np.cumsum(f * (a + (b - a) * u)) / SR) * np.sin(np.pi * u), t + i * .11, g, .3, .5)
tweet(T('qoldirdi', 7.75), .09); tweet(T('qoldirdi', 10.4), .06, 3900)
for q in (8.3, 8.75, 9.4, 9.85): put(L('drop'), T('qoldirdi', q), .12, .3, .2)
# ================= MUSIQA: shur maqomi (re; mi yarim pasaygan) =================
R0 = 293.66; DEG = {'D': 0, 'e': 1.45, 'F': 3, 'G': 5, 'A': 7, 'b': 8, 'C': 10}
def fr(s): o = s.count("'") - s.count(','); return R0 * 2 ** (DEG[s[0]] / 12 + o)
def nay(t, notes, g=.3, pan=-.15, rev=.9, air=.5, sl=.07):
    """notes: (balandlik, uzunlik, bezak). Bitta nafas: tovushlar uzilmaydi, sirg'aladi. ~ titroq, ^ tepadan tegib o'tish"""
    n = int((sum(x[1] for x in notes) + .35) * SR); f = np.zeros(n); a = np.zeros(n); vd = np.zeros(n); i = 0
    for k, x in enumerate(notes):
        m = int(x[1] * SR); fz = fr(x[0]); f[i:i + m] = np.log2(fz); a[i:i + m] = x[3] if len(x) > 3 else 1; o = x[2] if len(x) > 2 else ''
        if '^' in o: j = int(.085 * SR); f[i:i + j] += 1.7 / 12
        if '_' in o: j = int(.12 * SR); f[i:i + j] -= 1. / 12
        if '~' in o: vd[i:i + m] = np.clip((np.arange(m) / SR - .35) / .6, 0, 1)
        i += m
    f[i:] = f[i - 1]; a[i:] = 0; k = int(sl * SR); w = np.hanning(k); w /= w.sum(); f = np.convolve(np.pad(f, k, mode='edge'), w, 'same')[k:-k]; k2 = int(.11 * SR); w = np.hanning(k2); w /= w.sum(); a = np.convolve(np.pad(a, k2), w, 'same')[k2:-k2]
    tt = np.arange(n) / SR; dr = np.convolve(rng.normal(size=n // 480 + 9), np.ones(9) / 9, 'same'); dr = np.interp(np.arange(n) / 480, np.arange(len(dr)), dr); vib = np.sin(2 * np.pi * 4.9 * tt + 1.5 * dr); f = 2 ** (f + vd * vib * .022 + dr * .006 + (a - 1) * .012); p = 2 * np.pi * np.cumsum(f) / SR; a = a * (1 + .16 * vd * vib + .10 * dr)
    x = np.sin(p) + .42 * a * np.sin(2 * p + .4) + .30 * a ** 2 * np.sin(3 * p + 1) + .10 * a ** 2 * np.sin(4 * p) + .07 * np.sin(5 * p)
    ns = rng.normal(size=n); br = filt(ns, 1400, 7000) * .30 + filt(ns, 300, 1200) * .22; x = x * a * .5 + br * a ** .7 * air * (.75 + .25 * np.sin(p)); on = int(.09 * SR); x[:on] += filt(rng.normal(size=on), 800, 5000) * np.hanning(on) * .35 * air
    put(x, t, g, pan, rev, bus=mu)
def pl(t, s, g=.3, d=2.4, pan=.25, rev=.35, br=.55, sl=0, dbl=1):
    """setor: tor chertildi (Karplus-Strong), juft tor, kosaxona jarangi"""
    f = fr(s) if isinstance(s, str) else s; n = int(d * SR); y = np.zeros(n)
    for c in ((1, 1.0035) if dbl else (1,)):
        P = SR / (f * c); m = int(P); fc = P - m; e = np.zeros(n); b = rng.normal(size=m); b = lfilter([1 - br * .75], [1, -br * .75], b); b -= b.mean(); q = max(2, int(m * .17)); b = b - np.roll(b, q); e[:m] = b; r = .5 ** (1 / (f * d * .30)); h1 = .5 * r; den = np.zeros(m + 3); den[0] = 1; den[m] -= h1 * (1 - fc) * 1.; den[m + 1] -= h1; den[m + 2] -= h1 * fc; y += lfilter([1], den, e)
    y = y + .5 * filt(y, 180, 420) + .35 * filt(y, 700, 1300); k = int(.006 * SR); y[:k] += filt(rng.normal(size=400 + k), 1500, 6000)[400:] * np.linspace(.35, 0, k) * abs(y).max(); y[-2400:] *= np.linspace(1, 0, 2400); put(norm(y), t, g, pan, rev, bus=mu)
def riz(t, s, d, g0, g1, f=13.):      # tez mizrob
    k = 0; n = int(d * f)
    for k in range(n): u = k / max(1, n - 1); pl(t + k / f + rng.uniform(-.006, .006), s, (g0 + (g1 - g0) * u) * (1 if k % 2 else .8), .5, br=.45, dbl=0)
def daf(t, g=.5, k='d', pan=-.1):
    n = int(.9 * SR); tt = np.arange(n) / SR
    if k == 'd': x = np.sin(2 * np.pi * (74 * tt + 1.1 * (1 - np.exp(-tt / .03)))) * np.exp(-tt / .20) + .35 * np.sin(2 * np.pi * 121 * tt) * np.exp(-tt / .09) + .16 * filt(rng.normal(size=n), 250, 1800) * np.exp(-tt / .03)
    else: x = filt(rng.normal(size=n), 700, 4200) * np.exp(-tt / .035) + .4 * np.sin(2 * np.pi * 310 * tt) * np.exp(-tt / .03)
    j = filt(rng.normal(size=n) * (1 + np.sin(2 * np.pi * 27 * tt)), 5000, 11000) * np.minimum(tt / .02, 1) * np.exp(-tt / .10) * (.10 if k == 'd' else .16); put(norm(x) * .9 + j, t, g, pan, .30, bus=mu)
# yo'l: uzoqdan bitta nafas
nay(2.5, [('A', 1.5, '_~', .55), ('G', .35), ('F', .5, '', .8), ('e', 1.7, '~', .5)], .15, rev=1.4)
pl(T('oyoq', .1), 'D,', .22, 3.5); pl(T('oyoq', 1.68), 'A,', .15, 3); nay(T('holsiz', .5), [('F', .5, '_', .6), ('e', .4), ('D', 1.6, '~', .5)], .13, rev=1.2)
# tomchi: kutish. Bitta tor, oralig'i qisqaradi, keyin jimlik
for q, g in ((1.7, .10), (2.25, .13), (2.65, .16), (2.93, .20), (3.12, .24)): pl(T('tomchi', q), "A", g, .8, br=.7)
pl(T('tomchi', 3.95), 'e,', .26, 3.2); nay(T('tomchi', 4.4), [('e', .5, '_', .5), ('D', 1.1, '', .4)], .10, rev=1.2)
# ko'rdi
pl(T("ko'rdi", 1.95), "D'", .34, 1.6); pl(T("ko'rdi", 1.99), 'A', .26, 1.6); riz(T('sarob', 0), "A", 1.95, .05, .22); riz(T('sarob', .9), "D'", 1.05, .05, .20, 12)
RUN = ["D'", 'A', 'b', 'G', 'A', 'F', 'G', 'e', 'F', 'A', 'G', "C", "D'", "e'", "F'", "e'", "D'", "C", 'A', "D'", "e'", "F'"]; d = 104 / (2 * 123)
for k, s in enumerate(RUN): pl(T('yugur', k * d / 4), s, .16 + .05 * (k % 4 == 0) + .003 * k, .7, br=.5, dbl=0)
for k in range(6): daf(T('yugur', k * d), .34 + .03 * k); daf(T('yugur', (k + .5) * d), .15, 't'); k < 5 and daf(T('yugur', (k + .75) * d), .11, 't')
# arqon: yo'q ekan... keyin fikr
pl(T('arqon', 1.0), 'F', .20, 2.5); pl(T('arqon', 2.1), 'e,', .24, 3.2); nay(T('arqon', 2.3), [('F', .35, '_', .5), ('e', .8, '~', .5)], .10)
for i, s in enumerate(('D', 'F', 'A', "D'", "F'")): pl(T('arqon', 3.95 + i * .075), s, .22 + .02 * i, 1.8)
# yechdi, tugun: qo'l bilan bir xil ishlaydigan setor
Q = .95 / 6
for k, bar in enumerate((['D', 'A', 'G', 'A', 'b', 'A'], ['F', 'A', 'G', 'F', 'G', 'e'], ['D', 'F', 'G', 'A', 'C', "D'"])):
    for i, s in enumerate(bar): pl(T('yechdi', 1.7 + k * .95 + i * Q * (1.04 if i % 2 else 1)), s, .24 if i in (0, 3) else .15, 1.0)
    pl(T('yechdi', 1.7 + k * .95), ('D,', 'A,', 'G,')[k], .22, 1.6)
for q in (.45, .7): pl(T('yechdi', q), 'A', .14, .9)
for i, s in enumerate(['D', 'e', 'F', None, 'D', 'F', 'G', None, 'e', 'G', 'A', None, 'b', 'A']):
    if s: pl(T('tugun', .1 + i * .155), s, .17, .8)
pl(T('tugun', 2.55), 'D,', .32, 2.2); pl(T('tugun', 2.56), 'A', .26, 1.6); pl(T('tugun', 3.0), "D'", .24, 1.8)
for i, s in enumerate(('A', 'b', 'C', "D'", "e'", "F'")): pl(T('tashladi', .42 + i * .07), s, .13 + .015 * i, .6)
# tortish: doira qo'l bilan birga uradi, setor bo'g'iq
def hd(n, T_, q0, q1, g, mel=(), hi=1):
    k = 0
    while q0 + k * T_ / 2 < q1:
        t = T(n, q0 + k * T_ / 2); daf(t, g * (1 if k % 2 == 0 else .8)); daf(t + T_ * .29, g * .38, 't'); (k % 4 == 3) and daf(t + T_ * .39, g * .32, 't')
        pl(t, 'D,' if k % 4 < 2 else 'A,,' if k % 4 == 2 else 'C,', .20 * g / .5, .9)
        if k < len(mel):
            for i, s in enumerate(mel[k].split()): s != '.' and pl(t + i * T_ / 2 / len(mel[k].split()), s, .17 * g / .5, .8)
        k += 1
hd('tortdi', 1.02, 0, 6.2, .42, ['', '', 'D . F', 'e . D', 'F . G', 'A . G', 'F . e', 'D . .', 'G . A', 'b . A', 'C . b', "D' . ."]); nay(T('tortdi', 4.1), [('A', .5, '_', .7), ('b', .3), ('C', .5, '', 1.), ("D'", 1.1, '~', 1.)], .15)
# labida: va'da... bir zumda uziladi
nay(T('labida', .3), [('A', .7, '_', .5), ('G', .3), ('A', .5), ('C', .5, '', .8), ("D'", .62, '~', 1.)], .14, sl=.09)
# it: musiqa yo'q. Ikkilanish: yakka torlar
for a, q, s, g in (('ikkilandi', .5, 'A,', .16), ('ikkilandi', 1.2, 'F', .12), ('ikkilandi', 1.85, 'e,', .17), ('aks', .15, 'D', .17), ('aks', 1.55, 'b,', .22), ('aks', 1.62, 'F', .15), ('aks', 2.6, 'e', .13)): pl(T(a, q), s, g, 3.2, rev=.8)
# mavzu
def mavzu(t, b, g, ch=1., o='', fin=1):
    A = [('A', 1.5, '_~', .8), ('G', .5), ('F', .5), ('G', 1.5, '^~', .9), ('F', .5), ('e', .5, '^'), ('D', 1.6, '~', .7)]; B = [('F', .5, '_'), ('G', .5), ('A', 1., '', 1.), ('C', .5, '^'), ("D'", 1.6, '~', 1.1), ('C', .4), ('b', .4), ('A', 1.7, '~', .8)]
    h = lambda P: [(x[0] + o, x[1] * b) + tuple(x[2:]) for x in P]; a = sum(x[1] for x in A) * b + .3; nay(t, h(A), g); nay(t + a, h(B), g * 1.05); return t + a + sum(x[1] for x in B) * b
e = mavzu(T('qaror', 1.9), .66, .20)
for q, c in ((0, 'D, A, D F'), (1.35, 'b,, F, D F'), (2.7, 'G,, D, b, D'), (4.05, 'D, A, F A'), (5.4, 'b,, F, D b'), (6.75, 'C, G, e G'), (8.1, 'D, A, D A')):
    for i, s in enumerate(c.split()): pl(T('qaror', 2.0 + q + i * .30 + rng.uniform(-.01, .015)), s, .15 - .015 * i, 2.2)
nay(T('ichdi', 2.15), [('A', .4, '_', .5), ('b', .25), ('A', 1.1, '~', .5)], .11)
pl(T('qolmadi', .64), "D'", .2, 1.); pl(T('qolmadi', 1.0), 'A', .14, 1.2); pl(T('qolmadi', 1.9), 'D,', .22, 2.4)
# kuch tugaydi: doira sekinlashadi, uziladi
for q, g in ((0, .40), (.675, .36), (1.35, .30), (2.025, .24)): daf(T('sirpandi', q), g); pl(T('sirpandi', q), 'D,', g * .5, 1.2)
nay(T('sirpandi', .5), [('F', .6, '_', .5), ('e', .4), ('D', .7, '', .4)], .10)
daf(T('sirpandi', 3.43), .75); [pl(T('sirpandi', 3.43 + i * .02), s, .28, 2.2) for i, s in enumerate(('D,', 'A,', 'D', 'A'))]
for i, s in enumerate(('D', 'F', 'G', 'A')): pl(T('sirpandi', 4.55 + i * .2), s, .16 + .02 * i, 1.); daf(T('sirpandi', 4.55 + i * .2), .14 + .06 * i, 't')
# birga
hd('birga', .92, 0, 6., .56, ['D F A', 'G . A', 'F G A', 'C b A', "D' . C", 'A . G', 'F G A', 'b A G', "D' e' F'", "e' D' C", "D' . A", "C b A", "D' e' F'"])
nay(T('birga', .92), [('A', .69, '_', .9), ('G', .23), ('F', .23), ('G', .69, '^', 1.), ('F', .23), ('A', .69, '', 1.), ('C', .23, '^'), ("D'", 1.15, '~', 1.2), ('C', .23), ("D'", .46), ("F'", .92, '^~', 1.2)], .19, pan=-.25)
daf(T('birga', 6.0), .5); pl(T('birga', 6.0), 'D,', .3, 2.); pl(T('birga', 6.02), "D'", .24, 2.)
for i, s in enumerate(("D'", 'C', 'A', 'b', 'G', 'A', "D'")): pl(T('ichadi', 4.3 + i * .23 + (.02 if i % 2 else 0)), s, .18, 1.1)
for i in range(4): daf(T('ichadi', 4.3 + i * .46), .20, 'd' if i % 2 == 0 else 't')
# yakun: mavzu keng, oxirgi nota tepada qoladi
e = mavzu(E + .5, .74, .21)
for q, c in ((0, 'D,, A, D F A'), (1.6, 'b,, F, D F'), (3.1, 'G,, D, b, D G'), (4.7, 'D, A, F A'), (6.2, 'b,, F, D b'), (7.7, 'C, G, e G'), (9.2, "D,, A, D A D'")):
    for i, s in enumerate(c.split()): pl(E + .5 + q + i * .31 + rng.uniform(-.012, .018), s, .16 - .014 * i, 2.8, rev=.7)
nay(E + 10.6, [('G', .3, '_', .5), ('A', 1.4, '~', .5)], .12); pl(E + 11.6, 'D,', .14, 1.4, rev=1.)
# ================= YIG'ISH =================
def ir(d, lo, hi, pre=.0, seed=0): r = np.random.default_rng(seed); n = int(d * SR); x = np.c_[[filt(r.normal(size=n), lo, hi) * np.exp(-np.linspace(0, 6.9, n)) for _ in (0, 1)]].T; x = np.r_[np.zeros((int(pre * SR), 2)), x]; return x / np.sqrt((x ** 2).sum(0))
def rv(b, h): return np.c_[[fftconvolve(b[:, i], h[:, i])[:N] for i in (0, 1)]].T
fx += rv(wet, ir(1.3, 300, 4500, .06)) * .5 + rv(well, ir(2.4, 180, 3200, .025, 1)) * .75; mu += rv(muw, ir(2.6, 250, 5000, .03, 2)) * .42
# gapiradigan joyda musiqa chekinadi
e = np.ones(N)
for t, d, g in ((T('yugur', 2.55), 1.8, 0.), (T('labida', 2.98), 5.5, 0.), (T('sirpandi', 2.28), 1.12, 0.), (T('tashladi', .9), 4.6, .25)): i = int(t * SR); e[i:i + int(d * SR)] = g
k = int(.10 * SR); e = np.convolve(np.pad(e, k, mode='edge'), np.ones(k) / k, 'same')[k:-k]; mu *= e[:, None]
if __name__ == '__main__':
    r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print('fx', round(r(fx), 1), 'musiqa', round(r(mu), 1), 'cho\'qqi', abs(fx).max().round(2), abs(mu).max().round(2))
    x = fx * 1. + mu * .95; x[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]; x = np.tanh(x * .9)
    for n, y in (('raw', x), ('fx', fx), ('mu', mu)): wavfile.write(f'{O}/{n}.wav', SR, np.clip(y, -1, 1).astype('f4'))
    q = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{O}/raw.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = float(q.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
    # bitta o'zgarmas kuchaytirish + cho'qqi cheklagich: sokin joy sokin qoladi
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{O}/raw.wav', '-af', f'volume={-15.5 - I:.2f}dB,alimiter=limit=0.84:attack=3:release=120:level=0', '-ar', str(SR), f'{O}/mix.wav'], check=True); print('asl', I)
