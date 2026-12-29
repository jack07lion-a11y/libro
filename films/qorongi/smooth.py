"""Kadrlararo miltillashni tekislash: python3 smooth.py <kirish papka> <chiqish papka>
Qo'shni 2+2 kadr harakat bo'yicha ustma-ust keltiriladi, faqat o'xshash joylari o'rtachalanadi."""
import sys, glob, os, cv2, numpy as np
from multiprocessing import Pool
A, B = sys.argv[1:3]
P = sorted(glob.glob(A + '/*.png'))

def one(i):
    cv2.setNumThreads(1)
    c = cv2.imread(P[i]); g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY); h, w = g.shape
    X, Y = np.meshgrid(np.arange(w, dtype='f4'), np.arange(h, dtype='f4'))
    cf = c.astype('f4'); acc = cf.copy(); W = np.ones((h, w, 1), 'f4')
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    for k in (-2, -1, 1, 2):
        if not 0 <= i + k < len(P): continue
        n = cv2.imread(P[i + k])
        f = dis.calc(g, cv2.cvtColor(n, cv2.COLOR_BGR2GRAY), None)
        n = cv2.remap(n, X + f[..., 0], Y + f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype('f4')
        d = cv2.GaussianBlur(np.abs(n - cf).max(2), (0, 0), 1.5)
        q = np.exp(-(d / 11) ** 2)[..., None]
        acc += n * q; W += q
    cv2.imwrite(f'{B}/{os.path.basename(P[i])}', np.clip(acc / W + .5, 0, 255).astype('u1'))

if __name__ == '__main__':
    os.makedirs(B, exist_ok=True)
    with Pool(4) as p: p.map(one, range(len(P)))
