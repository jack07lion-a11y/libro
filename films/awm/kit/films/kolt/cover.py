from film import *
from cover2d import make
def draw(cv):
    bg(cv, 1, 0, 0, 1.12, False); glow(cv, 560, 900, 420, .3); grab(cv, 520, 960, 1.42, 1, 8, lambda c: colt(c, 1, ang=20, ham=1), flex=.8)
make(HERE+'/out/Kolt_muqova.jpg', draw, 'Барои чӣ панҷ тир, на шаш?', 'КОЛТ', 290, ('Сирри', 'ковбойҳо', 'дар дохили барабан'), (225, 650), 300, ly=1110)
