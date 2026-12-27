from film import *
from cover2d import make
def draw(cv):
    land(cv, 1, 0, 1330, 1.15); dust(cv, 900, 1330, 1.1, 3., 10, (60, -30)); TK(cv, 640, 1336, 1.62, 1, off=20, gun=4, cut=(20, -130, 235), inner=XR); dust(cv, 420, 1350, 1.6, 1.8, 6, (80, -14))
make(HERE+'/out/Tank_muqova.jpg', draw, '41 тонна, вале намеғӯтад', 'ТАНК', 300, ('Сирраш', 'дар дохил', 'аст. Кадом сир?'), (250, 700), 300, ly=690)
