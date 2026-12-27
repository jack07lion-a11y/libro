from film import *
from cover2d import make
def draw(cv):
    cv.save(); cam(cv, 57, 330, 1.3, (60, 95, 0), -2, 470, 1240); scene(cv, 57, 1.); cast(cv)
    def hole(c): plate(c, F((-292, 151.6, -78), (-180, 151.6, -78), (-180, 151.6, 78), (-292, 151.6, 78)), BLK, -.4, ol=3)
    for i, x in enumerate((-300, -160, 60, 230)): X, Y = R(x, 0, 190); dust2(cv, float(X), float(Y), .30, 60, i, 1.)
    tank34(cv, 20, mid=hole)
    cv.restore(); cv.save(); cam(cv, 57, 330, 2.0, (0, 95, 0), 0, 770, 905); tp_ = R(0, 172, 0)
    with R.at(Mt(0, 95, 0)): engine(cv, 1., 1., 5.4, .5); sl = [R(0, 34, zz) for zz in (-50, 0, 52)]
    for q in sl: ink(cv, [tp_, q], 6, v=0); ink(cv, [tp_, q], 3, CR['b'], v=0); bolt2(cv, q[0], q[1], 3.5)
    claw(cv, tp_[0], tp_[1], .95, .05, 2); cv.restore()
make(HERE+'/out/Tank_muqova.jpg', draw, '41 тонна, вале намеғӯтад', 'ТАНК', 290, ('Сирраш', 'дар дохил', 'аст. Кадом сир?'), (250, 700), 300, ly=730)
