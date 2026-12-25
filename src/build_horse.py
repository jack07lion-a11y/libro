"""Polygonise the sculpture once and cache it with weights + colour masks."""
import sys, numpy as np, horse as H, rig, os
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache'); os.makedirs(C, exist_ok=True)
def main(h, tag):
    v, f = H.build().mesh(H.LO, H.HI, h, half=True)
    L = rig.laplacian(len(v), f); hl = (v - H.POLL) @ np.linalg.inv(H.HM[:3, :3]).T
    k = (np.where((hl[:, 0] > .1) & (hl[:, 0] < .62) & (v[:, 0] > .95), .25, .5) * (v[:, 2] > .004))[:, None]
    for _ in range(6): v = v + k * (L @ v - v); v = v - k * .9 * (L @ v - v)      # Taubin: removes voxel stepping, keeps volume
    # superficial veins, raised from the skin (side projection)
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); N = np.zeros_like(v); [np.add.at(N, f[:, q], fn) for q in range(3)]; N = H.norm(N); D = np.zeros(len(v)); rng = np.random.default_rng(2); from scipy.interpolate import CubicSpline
    def vein(q, pts, r, a):
        pts = np.asarray(pts, float); P = CubicSpline(np.arange(len(pts)), pts)(np.linspace(0, len(pts) - 1, 50 * len(pts))); P += r * 1.6 * np.c_[np.sin(np.arange(len(P)) * .13 + rng.random() * 6), np.cos(np.arange(len(P)) * .11 + rng.random() * 6)]
        from scipy.spatial import cKDTree; d, i = cKDTree(P).query(q, distance_upper_bound=r * 4); fade = np.sin(np.pi * np.clip(np.minimum(i, len(P) - 1) / len(P), .0, 1)) ** .4; return np.where(np.isfinite(d), a * .72 * fade * np.exp(-(np.minimum(d, 1) / r) ** 2), 0)
    B = v[:, [0, 2]]; lat = np.abs(N[:, 1]) > .25; hh = hl[:, [0, 2]]; hd = (v[:, 0] > .93) & (hl[:, 0] > .05) & (hl[:, 2] > -.21) & lat
    for p, r, a in (([(.30, 1.02), (.18, .97), (.02, .95), (-.14, .98), (-.26, 1.03)], .0055, .0045), ([(.50, .92), (.525, .80), (.515, .68), (.49, .58)], .0036, .0034), ([(-.44, .98), (-.52, .84), (-.63, .72), (-.70, .60), (-.71, .48)], .0042, .0040), ([(.56, 1.20), (.53, 1.08), (.55, .98)], .004, .003), ([(-.10, 1.12), (-.20, 1.05), (-.28, 1.06)], .0040, .0026), ([(-.60, 1.12), (-.55, 1.0), (-.50, .92)], .004, .0028), ([(.10, .99), (.14, 1.08), (.22, 1.13)], .004, .0026)): D += vein(B, p, r, a) * (lat & ~hd)
    for p, r, a in (([(.24, -.055), (.29, -.025), (.33, .010), (.35, .040)], .0040, .0036), ([(.29, -.025), (.36, -.012), (.43, .000), (.50, .004)], .0034, .0030), ([(.17, -.150), (.22, -.105), (.24, -.055)], .0042, .0034), ([(.10, -.10), (.16, -.075), (.24, -.055)], .0036, .0024)): D += vein(hh, p, r, a) * hd
    v = v + N * D[:, None]
    W = rig.weights(v, f); np.savez(f'{C}/horse_{tag}.npz', v=v.astype(np.float32), f=f.astype(np.int32), W=W); print(tag, len(v))
if __name__ == '__main__': main(float(sys.argv[1]), sys.argv[2])
