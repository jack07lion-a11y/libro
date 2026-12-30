"""tushuntiruvchi reel dvigateli: vaqt, sahnalar, asbob bilan qism olish, miks, ishga tushirish"""
import sys, os, json, math
K = os.path.dirname(os.path.abspath(__file__))
for p in ('../films/storib', '../films/tank', '.'): sys.path.insert(0, os.path.join(K, p))
from fx import *
from reel2d import karaoke, load_subs, run, ilmafzo
from arm2d import arm, SOLDIER, TANKER, COWBOY
from reelmix import Mix

class Film:
    """gaplar subs.json dan; sahna = {gap raqami: fn(cv,t,lt,d)}; hook = sarlavhadan keyingi qisqa sinov; finale = savoldan oldingi boshqa sinov"""
    def __init__(s, HERE, nsent, hook=2.2, end=3.4):
        s.HERE = HERE; p = HERE+'/audio/subs.json'; load_subs(p); W = json.load(open(p))
        S = [[]]
        for w in W:
            S[-1].append(w)
            if w[0][-1] in '.?!:': S.append([])
        S = [x for x in S if x]
        if S[-1][0][0].startswith('Навис'): q = S.pop(); S[-1] += q
        assert len(S) == nsent, (len(S), [f'{i} '+' '.join(w[0] for w in x) for i, x in enumerate(S)])
        s.SENT, s.hook_len, s.end_len = S, hook, end
        s.G1 = (S[0][-1][2]+S[1][0][1])/2; s.G2 = (S[-2][-1][2]+S[-1][0][1])/2
        s.ST = [s.T(x[0][1])-.12 for x in S]; s.ST[0] = 0.
        s.HOOK = s.T(S[0][-1][2])+.12; s.FIN = s.T(S[-2][-1][2])+.15; s.END = s.T(S[-1][-1][2])+1.5; s.N = int(s.END*30)
        s.snd = []; s.scenes = []
    def T(s, v): return v+.15+(s.hook_len if v > s.G1 else 0)+(s.end_len if v > s.G2 else 0)
    def wt(s, k, i=0): return s.T(s.SENT[k][i][1])
    def sfx(s, name, t, g=.5, rate=1., **kw): s.snd.append((name, t, g, rate, kw))
    def build(s, scenes, hook, finale):
        """scenes: [(gap, fn)] yoki [(vaqt_float, fn)]"""
        L = [(s.ST[k] if isinstance(k, int) else k, f) for k, f in scenes]+[(s.HOOK, hook), (s.FIN, finale)]
        s.scenes = sorted(L, key=lambda q: q[0]); s.hookf, s.finf = hook, finale
    def frame(s, cv, t):
        i = max(k for k, q in enumerate(s.scenes) if t >= q[0]); t0, fn = s.scenes[i]; t1 = s.scenes[i+1][0] if i+1 < len(s.scenes) else s.END
        cv.save(); fn(cv, t, t-t0, t1-t0); cv.restore()
        if i and t-t0 < .10 and fn not in (s.hookf, s.finf): cv.drawColor(col('#fff4dc', .28*(1-(t-t0)/.10)))
        karaoke(cv, t, s.T); ilmafzo(cv)
    def mix(s, bedg=.45, silence=()):
        M = Mix(s.HERE+'/audio', s.T, s.END, [(s.G1, s.hook_len), (s.G2, s.end_len)])
        for name, t, g, rate, kw in s.snd: M.put(name, t, g, rate, **kw)
        M.finish(bed='music', bedg=bedg, silence=list(silence), dk=.55)
    def main(s):
        if sys.argv[1] == 'mix': s.mix()
        else: run(s.frame, s.N, s.HERE, s.T)

# ===================== fon va yozuv
def studio(cv, t, c=('#10161f', '#26313f', '#4c5867'), fl=('#5b5f66', '#33363c', '#111215'), lamp='#fff0c0'):
    grad(cv, -200, 1150, list(c), rect=(-700, -700, 1780, 1200))
    for i in range(7):
        r = 250+i*150; cv.drawOval(skia.Rect.MakeLTRB(540-r, 200-r*.62, 540+r, 200+r*1.5), pt('#0a0f16', .55, 26))
    grad(cv, 1040, 1920, list(fl), rect=(-700, 1040, 1780, 2600))
    for i in range(13): cv.drawLine(540+(i-6)*55, 1040, 540+(i-6)*330, 2100, pt('#1b1e23', .55, 3))
    halo(cv, 540, 150, 640, lamp, .5)
def name_tag(cv, s, x, y, tx, ty, k, size=60):
    if k <= 0: return
    cv.save(); cv.translate(x, y); z = back(cl(k), 1.8); cv.scale(z, z); cv.translate(-x, -y); label(cv, s, x, y, tx, ty, size); cv.restore()
def sparks_(cv, x, y, a, n=16, c='#ffe27a', v=520, seed=3):
    if not 0 < a < .7: return
    for i in range(n):
        an = rnd(i, seed)*6.283; r = v*a*(.4+rnd(i, seed+1)); px, py = x+r*math.cos(an), y+r*math.sin(an)+500*a*a
        cv.drawLine(px, py, px-26*math.cos(an)*(1-a), py-26*math.sin(an)*(1-a), pt(c, 1-a/.7, 5))

# ===================== qism: joyini ko'rsatish -> asbob bilan tortib olish
def grip_tool(cv, tool, gx, gy, ap, hand, t):
    """ap: 1 uzoqda -> 0 ushlab turibdi. (gx,gy) - ushlash nuqtasi"""
    x, y = gx+560*ap, gy+300*ap
    if tool == 'tweez': tweezers(cv, x, y, 38, 1.05, 70)
    else: arm(cv, hand, (x+10, y+6), 204, (x+250, y+170), (x+620, y+300), 'grip', 1.25)
def pull_out(cv, t, lt, d, base, part, home, out, tool='hand', hand=SOLDIER, name='', tagp=(540, 330), z=1.7, psize=1.0, out_size=1.6, pre=None):
    """base(cv, t, hide, glow) - obyekt; part(cv, x, y, s, t) - qism. home - qismning joyi, out - chiqib turadigan joyi"""
    hx_, hy_ = home; u = smooth(lt/(d*.30)); tA = d*.22; tB = d*.40; tR = d*.52; tC = d*.80
    k, rel = tug(lt, tA, tB, tR); q = eout(rel/(tC-tR))
    fx, fy = 540+(hx_-540)*.62*u*(1-q), 800+(hy_-800)*.62*u*(1-q); zz = 1+(z-1)*u*(1-q)
    cv.save(); jx, jy = jit(t, 14*math.exp(-(lt-tR)/.15) if lt > tR else 0); cam(cv, fx+jx, fy+jy, zz, (-4+8*u)*(1-q), 540, 800)
    taken = lt > tR
    base(cv, t, taken, (cl(lt/.25)*(1-q)) if not taken else 0)
    if taken: halo(cv, hx_, hy_, 120, '#8dff70', .9*math.exp(-(lt-tR)/.5)); sparks_(cv, hx_, hy_, lt-tR)
    dx, dy = (out[0]-hx_), (out[1]-hy_); L = math.hypot(dx, dy)+1e-6
    off = 26*k; w = jit(t, 7*(pulse(lt, tA)+pulse(lt, tB)))
    px = hx_+dx/L*off+dx*q+w[0]; py = hy_+dy/L*off+dy*q+w[1]; sc = psize*(1+(out_size-1)*q)
    part(cv, px, py, sc, t)
    if lt > tA-.28:
        ap = 1-eout((lt-(tA-.28))/.28); gone = ein((lt-tC)/(d-tC)) if lt > tC else 0
        grip_tool(cv, tool, px+46*sc, py+10*sc, max(ap, gone), hand, t)
    cv.restore()
    if name: name_tag(cv, name, tagp[0], tagp[1], px if q > .5 else hx_, (py-90 if q > .5 else hy_) , (lt-tR-.05)/.25) if lt > tR else None
