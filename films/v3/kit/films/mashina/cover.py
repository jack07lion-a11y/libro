from film import *
from film import HERE
from cover2d import make
def draw(cv): show_car(cv, 1.0, 40, 2.2, (0, 80, 0), (545, 800)); sparkle(cv, .6)
os.makedirs(HERE+'/out', exist_ok=True)
make(HERE+'/out/Mashina_muqova.jpg', draw, 'Дар дохилаш чӣ ҳаст?', 'МОШИН', 185, ('Чӣ', 'тавр', 'меравад?'), (225, 690), 300, ly=1110)
