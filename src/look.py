"""python3 look.py out.jpg s15 s14 ... : 4 raw frames per shot, side by side"""
import cv2, numpy as np, glob, sys
R = []
for k in sys.argv[2:]:
    P = sorted(glob.glob(f'../frames/{k}/????.png'))
    if len(P) > 3:
        I = [cv2.resize(cv2.imread(P[int(i)]), (480, 270)) for i in np.linspace(0, len(P) - 1, 4)]; [cv2.putText(x, f'{k} {int(i)}', (6, 18), 0, .5, (255, 255, 255), 1) for x, i in zip(I, np.linspace(0, len(P) - 1, 4))]; R.append(np.hstack(I))
cv2.imwrite(sys.argv[1], np.vstack(R))
