from film import *
from cover2d import make
def draw(cv):
    bg(cv, 1, 0, -40, 1.15, True); cv.drawCircle(600, 960, 420, pt('#ffd08a', .35, 0, 130)); hold(cv, 610, 1060, 3.35, 1.2, -9, lambda c: gren(c, 1.2, ringa=.3), 2.6)
make(HERE+'/out/Granata_muqova.jpg', draw, 'Киноҳо туро фиреб доданд...', 'ГРАНАТА', 196, ('Дар', 'дохилаш', 'чӣ пинҳон аст?'), (225, 640), 290, ly=1100)
