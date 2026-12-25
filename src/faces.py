"""Living face: a real mouth slit, teeth, jaw, lips, brows, lids; and lip sync measured from the recorded voice."""
import numpy as np, bpy, subprocess as sp, os, face, rider as R, tack, preview as pv, dress, army
from nodes import G
from rig import ss, rot
from sdf import norm
from scipy.interpolate import PchipInterpolator
A = lambda *a: np.array(a, float); D_ = os.path.dirname(os.path.abspath(__file__)); AU = D_ + '/../audio/'
SY, SZ = [0, .010, .021, .0325, .05, .075], [-.0578, -.0576, -.0588, -.0635, -.062, -.050]
_SEAM = PchipInterpolator([-.010, *SY, .12], [SZ[1], *SZ, -.040]); seam = lambda ay: _SEAM(np.clip(ay, 0, .12)); HINGE = A(-.004, 0, -.020)
def slit(v, f):
    """open the lip line: faces that bridge the lips go, their rims close on the line"""
    x, ay = v[:, 0], np.abs(v[:, 1]); s = v[:, 2] - seam(ay); m = (x > .066) & (ay < .0275); up = s > 0; a = up[f]; mix = a.any(1) & ~a.all(1) & m[f].all(1); r = np.unique(f[mix]); v = v.copy(); v[r, 2] = seam(ay[r]) + np.where(up[r], .00004, -.00004); return v, f[~mix]
def deform(l, p):
    """l: points in head units (metres, X forward). p: jaw, wide, round, press, brow (inner up), frown, squint, smile, blink"""
    q = np.array(l, float); x, y, z = q[..., 0], q[..., 1], q[..., 2]; ay = np.abs(y); sg = np.sign(y); g = lambda k, d=0.: float(p.get(k, d)); o = q.copy(); front = ss((x - .02) / .05)
    near = np.exp(-((ay / .034) ** 4)) * np.exp(-(((z + .058) / .021) ** 2)) * ss((x - .062) / .02)                       # lips
    wd, ro, pr = g('wide'), g('round'), g('press'); o[..., 1] = y * (1 + near * (.13 * wd - .30 * ro)); o[..., 0] += near * (.0062 * ro - .0025 * wd - .0010 * pr) * (1 - ay / .06); d = z - seam(ay); o[..., 2] += near * (.0016 * ro * np.sign(d) * np.exp(-(d / .008) ** 2) * 0 - .0012 * pr * np.sign(d) * np.exp(-(d / .010) ** 2) * (np.abs(d) > .0002)) 
    up = near * (d > 0) * np.exp(-(d / .012) ** 2) * np.clip(1 - ay / .026, 0, 1); o[..., 2] += up * (.0022 * g('jaw') + .0016 * wd * g('jaw')); o[..., 2] += np.exp(-(((ay - .031) / .012) ** 2) - ((z + .060) / .012) ** 2) * front * (.0045 * g('smile') + .0014 * wd)
    T = np.clip(1 - (ay / .0268) ** 2, 0, 1) ** .8; w = .5 - .5 * (T * np.tanh(d / .000008) + (1 - T) * np.tanh(d / .030)); w = w * ss((x + .012 + .6 * np.clip(-.06 - z, 0, .1)) / .035) * ss((z + .175) / .05) * (1 - ss((ay - .055) / .03) * .4); a = .235 * g('jaw') * w; c, s = np.cos(a), np.sin(a); X, Z = o[..., 0] - HINGE[0], o[..., 2] - HINGE[2]; o[..., 0] = HINGE[0] + X * c + Z * s; o[..., 2] = HINGE[2] - X * s + Z * c
    b = np.exp(-(((ay - .014) / .012) ** 2) - ((z - .026) / .014) ** 2) * ss((x - .045) / .03); B = np.exp(-(((ay - .042) / .017) ** 2) - ((z - .031) / .014) ** 2) * ss((x - .03) / .03); fr = g('frown'); br = g('brow'); o[..., 2] += b * (.0058 * br - .0034 * fr) + B * (.0030 * g('raise') - .0012 * fr); o[..., 1] -= sg * b * (.0028 * fr + .0010 * br); o[..., 0] += b * .0012 * fr
    k = np.exp(-(((ay - .046) / .016) ** 2) - ((z + .014) / .012) ** 2) * front; o[..., 2] += k * (.0030 * g('squint') + .0025 * g('smile')); o[..., 0] += k * .0012 * g('squint')
    return lids(o, l, g('blink') + .30 * g('squint'), g('squint'), g('raise'))
def lids(o, l, b, sq, ra):
    b = b - .22 * ra; out = o
    for c in face.eyes():
        p = l - c; r = np.linalg.norm(p, axis=-1); ph = np.arctan2(p[..., 2], p[..., 0]); rr = ss((.0245 - r) / .007) * (p[..., 0] > 0); dv = o - l
        w = ss((ph + .02) / .16) * ss((1.45 - ph) / .95) * rr; lo = ss((-.10 - ph) / .16) * ss((1.35 + ph) / .9) * rr; a = -b * .56 * w + (.10 * sq + .10 * max(b, 0)) * lo; x, z = p[..., 0], p[..., 2]; k = 1 + .035 * np.abs(b) * w; q = np.stack([(x * np.cos(a) - z * np.sin(a)) * k, p[..., 1] * k, (x * np.sin(a) + z * np.cos(a)) * k], -1) + c; m = (w > 0) | (lo > 0); out[m] = q[m] + dv[m] * (1 - np.maximum(w, lo))[m][:, None]
    return out
# ---- inside of the mouth
class Mouth:
    def __init__(s):
        g = tack.Geo(); g2 = tack.Geo(); n = 8
        for gg, sgn, z0, rx, ry in ((g, 1, -.0580, .0325, .0235), (g2, -1, -.0604, .0305, .0215)):
            for i in range(-n, n + 1):
                if i == 0: continue
                a = (abs(i) - .5) * (.135 if sgn > 0 else .118) * np.sign(i); w = (.0043 if abs(i) == 1 and sgn > 0 else .0034) * (1 if abs(i) < 4 else 1.15); c = A(.0545 + rx * np.cos(a), ry * np.sin(a), z0 + sgn * .0028); t = norm(A(-rx * np.sin(a), ry * np.cos(a), 0)); nn = A(t[1], -t[0], 0); gg.ball(c, 1., 20, (w * .52, .0019, .0050), np.stack([t, nn, A(0, 0, 1)]), .55)
        w = G('tooth'); w.bsdf(Base_Color=(.40, .355, .28), Roughness=.22, Subsurface_Weight=.3, Subsurface_Scale=.002, Coat_Weight=.6); s.up, s.uv = g.obj('teethU', w.m); s.lo, s.lv = g2.obj('teethL', w.m)
        c = tack.Geo(); c.ball((.046, 0, -.0580), 1., 28, (.0290, .0255, .0165)); k = G('mouthin'); k.bsdf(Base_Color=(.055, .008, .007), Roughness=.35, Subsurface_Weight=.2, Subsurface_Scale=.004); s.cav, s.cv = c.obj('cavity', k.m); u = tack.Geo(); u.ball((.0560, 0, -.0640), 1., 24, (.0230, .0150, .0050)); tg = G('tongue'); tg.bsdf(Base_Color=(.23, .055, .045), Roughness=.30, Subsurface_Weight=.3, Subsurface_Scale=.004); s.to, s.tv = u.obj('tongue', tg.m); s.objs = [s.up, s.lo, s.cav, s.to]
    def step(s, p, M, scale=1.):
        """M: matrix from head units to world"""
        from mathutils import Matrix; j = p.get('jaw', 0); a = .235 * j; Q = np.eye(4); Q[:3, :3] = rot('y', a); Q[:3, 3] = HINGE - Q[:3, :3] @ HINGE; H = Q.copy(); H[:3, :3] = rot('y', a * .5); H[:3, 3] = HINGE - H[:3, :3] @ HINGE; T = Q.copy(); T[2, 3] += .0045 * p.get('tongue', 0)
        for o, m in ((s.up, np.eye(4)), (s.lo, Q), (s.cav, H), (s.to, T)): o.matrix_world = Matrix(M @ m)
_load = dress.load
def load(n):
    v, f = _load(n); return slit(v, f) if n == 'head' else (v, f)
dress.load = load
HFi = np.linalg.inv(R.HF)
def toworld(prm): return lambda V: deform((V - R.HF[:3, 3]) / R.HSC, prm) * R.HSC + R.HF[:3, 3]
MOUTHM = np.eye(4); MOUTHM[:3, :3] *= R.HSC; MOUTHM[:3, 3] = R.HF[:3, 3]
# ---- speech
VOW = dict(a=(1., .15, 0), o=(.62, 0, .75), u=(.34, 0, 1.), i=(.32, .8, 0), e=(.52, .75, 0)); CON = dict(b=(.0, 0, 0, 1), m=(.0, 0, 0, 1), p=(.0, 0, 0, 1), v=(.10, .1, .1, .5), f=(.10, .1, .1, .5), s=(.14, .45, 0, 0), z=(.14, .45, 0, 0), c=(.18, .1, .4, 0), h=(.4, .1, .1, 0), l=(.30, .2, 0, 0), n=(.22, .2, 0, 0), t=(.18, .3, 0, 0), d=(.2, .3, 0, 0), r=(.26, .2, .1, 0), k=(.3, .2, 0, 0), q=(.38, 0, .2, 0), g=(.3, .1, .1, 0), y=(.2, .5, 0, 0), j=(.2, .2, .4, 0), x=(.36, .1, .1, 0))
def phones(txt):
    o = []; txt = txt.lower().replace("o'", 'O').replace("g'", 'g').replace('sh', 'c').replace('ch', 'c').replace('ng', 'n')
    for c in txt:
        if c == 'O': o.append((1.5, (.50, 0, .85, 0)))
        elif c in VOW: o.append((1.5, (*VOW[c], 0)))
        elif c in CON: o.append((.75, CON[c]))
        elif c in ' ': o.append((.10, None))
        elif c in '.,?!': o.append((.4, None))
    return o
def speech(line, txt, cut=0.):
    """audio/lines/<line>.wav + its words -> f(t) with jaw, wide, round, press; words are laid along the voiced time, opening follows real loudness"""
    x = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', f'{AU}lines/{line}.wav', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); n = 160; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1) + 1e-12); e = np.convolve(e, np.hanning(7) / np.hanning(7).sum(), 'same'); pk = np.percentile(e, 96); a = np.clip((20 * np.log10(e / pk + 1e-6) + 30) / 30, 0, 1); act = np.convolve((a > .12).astype(float), np.ones(9) / 9, 'same'); act = (act > .3) * (.35 + a); act[:int(cut * 100)] = 0; cum = np.cumsum(act); ph = phones(txt); W = np.cumsum([0] + [w for w, _ in ph]); T = np.arange(len(a)) / 100; C = np.zeros((len(a), 4)); u = cum / cum[-1] * W[-1]; i = np.clip(np.searchsorted(W, u, 'right') - 1, 0, len(ph) - 1)
    for k in range(len(a)):
        q = ph[i[k]][1]
        if q is not None and act[k] > 0: C[k] = np.array(q) * [.17 + .40 * a[k], 1, 1, 1]
    ker = np.hanning(9); ker /= ker.sum(); C = np.stack([np.convolve(C[:, k], ker, 'same') for k in range(4)], 1); C = np.roll(C, -3, 0)                         # lips lead the sound a little
    return lambda t: dict(zip(('jaw', 'wide', 'round', 'press'), (float(np.interp(t, T, C[:, k], 0, 0)) for k in range(4)))), T[-1]
def merge(a, b): o = dict(a); [o.__setitem__(k, o.get(k, 0) + v) for k, v in b.items()]; return o
