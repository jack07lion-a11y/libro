"""Volumetric cumulus sky, ray-marched into a lat-long HDR."""
import numpy as np, numba as nb, cv2, os, sys
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache')
SUN = np.array([.74, .46, .47]); SUN /= np.linalg.norm(SUN); OX, OY = 11.3, 5.2
N = np.random.default_rng(21).random((64, 64, 64)).astype(np.float32)
@nb.njit(fastmath=True, inline='always')
def ns(N, x, y, z):
    ix, iy, iz = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); fx, fy, fz = x - ix, y - iy, z - iz
    fx = fx*fx*(3-2*fx); fy = fy*fy*(3-2*fy); fz = fz*fz*(3-2*fz); a, b, c = ix & 63, iy & 63, iz & 63; d, e, f = (a+1) & 63, (b+1) & 63, (c+1) & 63
    return ((N[a,b,c]*(1-fx)+N[d,b,c]*fx)*(1-fy)+(N[a,e,c]*(1-fx)+N[d,e,c]*fx)*fy)*(1-fz)+((N[a,b,f]*(1-fx)+N[d,b,f]*fx)*(1-fy)+(N[a,e,f]*(1-fx)+N[d,e,f]*fx)*fy)*fz
@nb.njit(fastmath=True)
def dens(N, x, y, z, det):
    h = (z - .9) / 2.6                                   # km
    if h <= 0 or h >= 1: return 0.
    c = ns(N, x*.42+OX, y*.42+OY, .5)*.60 + ns(N, x*.98+9, y*.98+2, 7.5)*.40; rr = np.sqrt(x*x+y*y); top = min(1., max(0., (c - .485) / .17)) * min(1., max(0., (rr - 2.2) / 1.6))
    if top <= 0: return 0.
    b = min(h / .07, 1.) * max(0., 1 - h / (.18 + .82 * top)); a = 0.; am = .5; f = 1.9
    for i in range(det): a += am * ns(N, x*f+i*5, y*f, z*f*1.1+i*3); am *= .52; f *= 2.13
    d = top ** .5 * b ** .5 * 1.25 - (1 - a) * .98 - .10
    return max(0., d) * 13
@nb.njit(parallel=True, fastmath=True)
def march(N, W, H, S, emin, emax=np.pi / 2, a0=-np.pi, a1=np.pi):
    out = np.zeros((H, W, 3), np.float32)
    for j in nb.prange(H):
        el = emax - (j + .5) / H * (emax - emin); rs = np.random.random(W)
        for i in range(W):
            az = a0 + (i + .5) / W * (a1 - a0); dx, dy, dz = np.cos(el)*np.cos(az), np.cos(el)*np.sin(az), np.sin(el); mu = dx*S[0]+dy*S[1]+dz*S[2]; e = max(dz, 0.)
            t = e ** .42; r = .78*(1-t)+.07*t; g = .62*(1-t)+.17*t; b = .47*(1-t)+.40*t; gl = max(mu, 0.); q = .55*gl**6 + 1.6*gl**40; r += q; g += q*.80; b += q*.55
            T = 1.; Lr = Lg = Lb = 0.; dist = 0.
            if dz > .018:
                t0 = .9 / dz; t1 = min(3.5 / dz, t0 + 16); n = 90; dt = (t1 - t0) / n; p = t0 + dt * rs[i]
                ph = .62 + .9 * max(mu, 0.) ** 5
                for k in range(n):
                    if T < .015: break
                    x, y, z = dx*p, dy*p, dz*p; d = dens(N, x, y, z, 7)
                    if d > 0:
                        o = 0.
                        for s in range(5): l = .10 * (s + .6) ** 1.5; o += dens(N, x+S[0]*l, y+S[1]*l, z+S[2]*l, 4) * .10 * 1.5 * (s + .6) ** .5
                        sh = np.exp(-o * .85) * .78 + np.exp(-o * .20) * .26; pw = 1 - .55 * np.exp(-d * .9); hh = (z - .9) / 2.6; am = .30 + .42 * hh; tr = np.exp(-d * dt * 2.1); w = T * (1 - tr); sun = 2.3 * sh * ph * pw
                        Lr += w * (sun*1.0 + am*.44); Lg += w * (sun*.86 + am*.46); Lb += w * (sun*.67 + am*.50); dist += w * p; T *= tr
                    p += dt
                a = 1 - T
                if a > 1e-3: hz = np.exp(-(dist / a) / 26.); r, g, b = r*T + (Lr*hz + a*(1-hz)*r), g*T + (Lg*hz + a*(1-hz)*g), b*T + (Lb*hz + a*(1-hz)*b)
            out[j, i, 0] = b; out[j, i, 1] = g; out[j, i, 2] = r
    return out
BD = (np.radians(-172), np.radians(-20), 0., np.radians(44))                 # hi-res backdrop window (azimuth, elevation)
def backdrop(W=8000):
    H = int(W * (BD[3] - BD[2]) / (BD[1] - BD[0])); I = march(N, W, H, SUN, BD[2], BD[3], BD[0], BD[1]); I = cv2.GaussianBlur(I, (0, 0), .8); cv2.imwrite(f'{C}/back.hdr', I); cv2.imwrite('/tmp/claude-0/s/256761200258/scratchpad/w/skyv.jpg', cv2.resize((np.clip(I / (1 + I * .3), 0, 1) ** .4545 * 255).astype(np.uint8), (1400, int(1400 * H / W)), interpolation=cv2.INTER_AREA)[:, ::-1])
def main(W=6000):
    H = W // 4; I = march(N, W, H, SUN, 0.); full = np.zeros((W // 2, W, 3), np.float32); full[:H] = I; full[H:] = I[-1:].mean(1, keepdims=True) * np.array([.30, .48, .62])     # below horizon: bounce from the golden steppe
    # blender: azimuth 0 (centre column) looks along -Y ... handled by mapping: u = .5 + atan2(-y.. ) -> store so that column = az in [-pi, pi] measured from +X
    cv2.imwrite(f'{C}/sky.hdr', full); print('sky', full.shape, full.max()); cv2.imwrite('/tmp/claude-0/s/256761200258/scratchpad/w/skyv.jpg', cv2.flip(cv2.resize((np.clip(full[int(H*.5):H, W//8:W*3//8] * .8, 0, 1) ** .4545 * 255).astype(np.uint8), (1500, 750)), 1)); a = np.clip(full[:H, :, :] / (1 + full[:H] * .35), 0, 1) ** .4545 * 255; cv2.imwrite('/tmp/claude-0/s/256761200258/scratchpad/w/sky.jpg', cv2.resize(a.astype(np.uint8), (2000, 500)))
if __name__ == '__main__': backdrop(int(sys.argv[2]) if len(sys.argv) > 2 else 8000); main(int(sys.argv[1]) if len(sys.argv) > 1 else 6000)
