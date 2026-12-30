"""hajmli tutun/olov: shovqin bilan buzilgan zichlik maydoni, yorug'lik va harorat rangi. 2D, numpy."""
import numpy as np, cv2, skia
def fbm(h, w, scale, seed, oct=5):
    g = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); a = 1.; t = 0.
    for i in range(oct):
        s = max(2., scale/2**i); n = g.random((int(h/s)+3, int(w/s)+3)).astype(np.float32); n = cv2.resize(n, (int(n.shape[1]*s), int(n.shape[0]*s)), interpolation=cv2.INTER_CUBIC)[:h, :w]; o += a*n; t += a; a *= .55
    return o/t
def ramp(x, stops):
    p = [s[0] for s in stops]; C = np.array([[int(s[1][i:i+2], 16) for i in (1, 3, 5)] for s in stops], np.float32); return np.dstack([np.interp(x, p, C[:, k]) for k in range(3)])
def cloud(cv, blobs, stops, seed=1, rough=1., light=(-.35, -.9), heat=None, alpha=1., soft=.16, scale=70, edge=None):
    """blobs: (x,y,rx,ry). heat(X,Y,n) -> 0..1 bo'lsa rang shu haroratdan, aks holda yorug'likdan"""
    B = np.array(blobs, float); pad = 90
    x0 = int((B[:, 0]-B[:, 2]).min())-pad; x1 = int((B[:, 0]+B[:, 2]).max())+pad; y0 = int((B[:, 1]-B[:, 3]).min())-pad; y1 = int((B[:, 1]+B[:, 3]).max())+pad; w, h = (x1-x0)//2, (y1-y0)//2
    X, Y = np.meshgrid(x0+np.arange(w, dtype=np.float32)*2, y0+np.arange(h, dtype=np.float32)*2)
    dx = (fbm(h, w, scale*.8, seed+1)-.5)*scale*1.5*rough; dy = (fbm(h, w, scale*.8, seed+2)-.5)*scale*1.5*rough; U, V = X+dx, Y+dy
    d = np.full((h, w), -1, np.float32); vol = np.zeros((h, w), np.float32)
    for bx, by, rx, ry in B:
        q = 1-np.sqrt(((U-bx)/rx)**2+((V-by)/ry)**2); d = np.maximum(d, q); q = np.sqrt(np.clip(1-(1-np.clip(q, 0, 1))**2, 0, 1))*min(rx, ry); vol = np.maximum(vol, q.astype(np.float32))
    det = fbm(h, w, scale*.5, seed+3); d = d+(det-.5)*.45*rough; A = np.clip(d/soft, 0, 1); A = A*A*(3-2*A)
    H = cv2.GaussianBlur(vol, (0, 0), 3)+(det-.5)*scale*.55+(fbm(h, w, scale*.16, seed+4, 3)-.5)*scale*.14
    gx = cv2.Sobel(H, cv2.CV_32F, 1, 0, ksize=3)/8; gy = cv2.Sobel(H, cv2.CV_32F, 0, 1, ksize=3)/8
    l = np.clip(-(gx*light[0]+gy*light[1])*.62+.5, 0, 1); l = cv2.GaussianBlur(l, (0, 0), .7)
    ao = np.clip((H-cv2.GaussianBlur(H, (0, 0), 14))/scale*2.6+.5, 0, 1)
    v = l*.62+ao*.38 if heat is None else np.clip(heat(X, Y, det)+(l-.5)*.45+(ao-.5)*.75, 0, 1)
    rgb = ramp(v, stops)
    if edge: e = np.clip(1-d/.35, 0, 1)[..., None]; c = np.array([int(edge[i:i+2], 16) for i in (1, 3, 5)], np.float32); rgb = rgb*(1-e*.55)+c*e*.55
    a = (A*alpha)[..., None]; img = np.dstack([rgb*a, a*255]).astype(np.uint8); img = np.ascontiguousarray(img)
    cv.drawImageRect(skia.Image.fromarray(img, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), skia.Rect.MakeXYWH(x0, y0, w*2, h*2), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
