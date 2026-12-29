from film import *
from film import HERE
from cover2d import make
def draw(cv):
    grad(cv, -200, 1250, ['#0e3a6e', '#2f86cf', '#8fd0f0', '#ffe9b0'], [0, .4, .75, 1], (-400, -400, 1480, 1920)); halo(cv, 850, 560, 520, '#fff0c0', .9)
    for i, (x, y, r) in enumerate(((160, 560, 110), (930, 1050, 150), (120, 1150, 190), (640, 1270, 210))): cloud(cv, [(x, y, r*1.6, r*.7)], [(0, '#5a86b0'), (.5, '#d8e8f4'), (1, '#ffffff')], 30+i, 1.2, (-.3, -.9), None, .95, .2, 55)
    view(44, 55, 1.5, (0, 190, 0), (540, 800)); airliner(cv, Mt(0, 210, 0)@Mr('z', 10)@Mr('x', -9), gear=False)
os.makedirs(HERE+'/out', exist_ok=True)
make(HERE+'/out/Samolyot_muqova.jpg', draw, 'Оҳан дар осмон', 'САМОЛЁТ', 160, ('Чӣ', 'тавр', 'мепарад?'), (225, 650), 300, ly=1110)
