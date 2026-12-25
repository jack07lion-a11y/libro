"""The ant alive: six legs planted on the real wall surface, tripod gait driven by distance, feelers, gaster and the heavy grain with their own inertia."""
import numpy as np, bpy, ant, coat, rig, motion as mo
from motion import A, TAU, ss, rot, about, putv, cur, sn1, align, tr
from sdf import norm
from mathutils import Matrix
LS, DU = .52, .62; FX = ((.18, .62), (.04, .05), (-.10, -.62))
class Ant:
    def __init__(s, surf, grain=True, detail=1., look=None):
        """surf(d, lat) -> world point on the surface, d = distance walked"""
        old = set(bpy.data.objects); ant.build_(np.eye(4), 0., grain, detail); n = lambda o: o.name.split('.')[0]; new = [o for o in bpy.data.objects if o not in old]; s.surf = surf; s.objs = new; s.legs0 = ant.legs(0.); s.V = []
        for o in new:
            if n(o) == 'ant': v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); s.V.append((o, v, s.weights(v)))
            elif n(o) == 'setae': q = np.empty(len(o.data.attributes['position'].data) * 3, np.float32); o.data.attributes['position'].data.foreach_get('vector', q); q = q.reshape(-1, 3); s.set = (o, q, np.repeat(s.weights(q[::5]), 5, 0))
            elif n(o) == 'grain': s.gr = o
        s.dist = lambda t: .9 * t; s.body = lambda t: np.eye(4); s.lift = .31; s.free = None; s.grainm = None; s.scale = 1.
    NB = 6 + 24                                                           # thorax, head, gaster, feelers L/R, grain; 4 bones per leg
    def weights(s, v):
        W = np.zeros((len(v), s.NB), np.float32); x, y, z = v.T; D = np.full((len(v), 24), 9.)
        for i, (c, t, k, m, f, g) in enumerate(s.legs0):
            for j, (a, b) in enumerate(((c, t), (t, k), (k, m), (m, f + (f - m) * .15))): D[:, i * 4 + j] = mo.capd(v, a, b)[0]
        dm = D.min(1); leg = dm < np.where(np.abs(y) > .15, .05, .034); leg &= ~((x > .70) & (z > .25)) & ~((x < -.30) & (z > .19) & (np.abs(y) < .24) & (dm > .02)); E = np.exp(-(D - dm[:, None]) / .006); E /= E.sum(1, keepdims=True); W[leg, 6:] = E[leg]
        b = ~leg; h = ss((x - .38) / .06); ga = ss((-.24 - x) / .05); an = (x > .745) & (z > .43) & (np.abs(y) > .04) | (np.abs(y) > .19) & (x > .6) & (z > .4); W[b, 0] = (1 - h - ga)[b]; W[b, 1] = h[b]; W[b, 2] = ga[b]; q = b & an; W[q] = 0; W[q & (y > 0), 3] = 1; W[q & (y < 0), 4] = 1; return W
    def frame(s, d):
        a, b, l, r, c = (s.surf(d + .42, 0), s.surf(d - .42, 0), s.surf(d, .4), s.surf(d, -.4), s.surf(d, 0)); X = norm(a - b); Z = norm(np.cross(X, l - r)); Y = np.cross(Z, X); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2] = X, Y, Z; M[:3, 3] = (a + b + l + r + 2 * c) / 6; return M
    def step(s, t):
        d = s.dist(t); sc = s.scale; F = s.frame(d) if s.free is None else s.free(t); F = F.copy(); ph0 = d / LS; F[:3, :3] = F[:3, :3] * 1.; bo = np.eye(4); bo[:3, 3] = (.018 * np.sin(2 * TAU * ph0), .022 * np.sin(TAU * ph0), .014 * np.cos(2 * TAU * ph0)); bo[:3, :3] = rot('z', .045 * np.sin(TAU * ph0 + .6)) @ rot('x', .03 * np.sin(TAU * ph0)); L = bo @ s.body(t); B = np.tile(np.eye(4), (s.NB, 1, 1)); B[0] = L; load = .05 * np.sin(2 * TAU * ph0 - .9) + .03 * sn1(2.2 * t); Hd = L @ about(A(.40, 0, .37), rot('y', load) @ rot('z', .10 * sn1(1.6 * t, 3) + .05 * np.sin(TAU * ph0))); B[1] = Hd; B[2] = L @ about(A(-.24, 0, .33), rot('y', .05 * np.sin(2 * TAU * ph0 + 1) + .03 * sn1(1.3 * t, 5)) @ rot('z', .06 * np.sin(TAU * ph0 - .7)))
        for g, k in ((1, 3), (-1, 4)): B[k] = Hd @ about(A(.74, .07 * g, .43), rot('z', g * (.18 * sn1(5.1 * t, 7 * g) + .05)) @ rot('y', .22 * sn1(4.3 * t, 11 * g + 1) + .06 * np.sin(TAU * 3.2 * t + g)))
        Fi = np.linalg.inv(F)
        for i, (c0, t0, k0, m0, f0, g) in enumerate(s.legs0):
            q = i // 2; o = .5 * ((q + (g > 0)) % 2); bx, fx = FX[q]; lat = (.62 + .06 * (q == 1)) * g
            if s.free is not None: a = 1.6 * t * (3 + .3 * i) + i * 1.7; f = A(fx + .16 * np.cos(a), lat * (.86 + .10 * np.sin(a * .8)), .16 + .16 * np.sin(a))
            else:
                p = ph0 + o; n = np.floor(p); u = p - n; at = lambda n_: s.surf((n_ + DU / 2 - o) * LS + fx, lat)
                if u < DU: w = at(n)
                else: k = (u - DU) / (1 - DU); w = at(n) * (1 - ss(k)) + at(n + 1) * ss(k) + F[:3, 2] * .16 * np.sin(np.pi * k)
                f = tr(Fi, w)
            c = tr(L, c0); k = c + (f - c) * .42; k[2] = max(c[2], f[2]) + s.lift - .10 * np.clip(abs(f[0] - c[0]) - .5, 0, .4); k[1] += .05 * g; tt = c + (tr(L, t0) - c); m = k + (f - k) * .62; seg = ((c0, t0, c, tt), (t0, k0, tt, k), (k0, m0, k, m), (m0, f0, m, f))
            for j, (a, b, a2, b2) in enumerate(seg): e, e2 = b - a, b2 - a2; R_ = align(e, e2); r = np.linalg.norm(e2) / np.linalg.norm(e); u_ = norm(e); S = np.eye(3) + (r - 1) * np.outer(u_, u_); Q = R_ @ S; M = np.eye(4); M[:3, :3] = Q; M[:3, 3] = a2 - Q @ a; B[6 + i * 4 + j] = M
        M = F.copy(); M[:3, :3] *= sc; 
        for o, v, W in s.V: putv(o, rig.skin(v, W, B)) if 0 else putv(o.data, rig.skin(v, W, B)); o.matrix_world = Matrix(M)
        o, q, W = s.set; cur(o.data, rig.skin(q, W, B)); o.matrix_world = Matrix(M)
        if getattr(s, 'gr', None): G_ = M @ Hd @ about(A(.92, 0, .30), rot('y', .035 * np.sin(2 * TAU * ph0 - 1.7) + .02 * sn1(3 * t, 9)) @ rot('x', .05 * np.sin(TAU * ph0 - .8))); s.gr.matrix_world = Matrix(G_ if s.grainm is None else s.grainm(t, G_))
        s.F = F; return F
def wall(h, y0, z0, r):
    """surface of the brick wall: d climbs along a line tilted by r"""
    c, n = np.cos(r), np.sin(r)
    def f(d, l): y = y0 + d * n - l * c; z = z0 + d * c + l * n; return A(float(h([[y, z]])[0]), y, z)
    return f
