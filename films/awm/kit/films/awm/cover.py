from film import *
from cover2d import make
def draw(cv):
    bg(cv, 1, 0, 0, 1.1, False); R(cv, 575, 850, .99, -34)
os.makedirs(HERE+'/out', exist_ok=True)
make(HERE+'/out/AWP_muqova.jpg', draw, 'Милтиқи Counter-Strike', 'AWP', 300, ('Сирри', 'снайпер', 'дар дохили милтиқ'), (225, 650), 300, ly=1200)
