from film import *
from film import HERE
from cover2d import make
def draw(cv):
    sky_(cv, 0); view(40, 165, 1.7, (-10, 20, 0), (545, 800)); submarine(cv, M0(36)); water(cv, 1.0, 860); bubbles(cv, 2.0, 80, 1500, 920, 500, 60, 7)
os.makedirs(HERE+'/out', exist_ok=True)
make(HERE+'/out/Kema_muqova.jpg', draw, 'Зери об чӣ мешавад?', 'КИШТӢ', 185, ('Чӣ', 'тавр', 'ғӯта мезанад?'), (225, 690), 300, ly=1110)
