"""Polygonise the sculpture once and cache it with weights + colour masks."""
import sys, numpy as np, horse as H, rig, os
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache'); os.makedirs(C, exist_ok=True)
def main(h, tag):
    v, f = H.build().mesh(H.LO, H.HI, h, half=True)
    L = rig.laplacian(len(v), f); hl = (v - H.POLL) @ np.linalg.inv(H.HM[:3, :3]).T
    k = (np.where((hl[:, 0] > .1) & (hl[:, 0] < .62) & (v[:, 0] > .95), .25, .5) * (v[:, 2] > .004))[:, None]
    for _ in range(6): v = v + k * (L @ v - v); v = v - k * .9 * (L @ v - v)      # Taubin: removes voxel stepping, keeps volume
    W = rig.weights(v, f); np.savez(f'{C}/horse_{tag}.npz', v=v.astype(np.float32), f=f.astype(np.int32), W=W); print(tag, len(v))
if __name__ == '__main__': main(float(sys.argv[1]), sys.argv[2])
