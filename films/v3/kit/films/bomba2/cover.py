from film import *
from film import HERE
from cover2d import make
def draw(cv):
    grad(cv, -200, 1250, ['#0d0a1f', '#33142f', '#8e2b22', '#e8782e', '#ffd98a'], [0, .3, .62, .86, 1], (-400, -400, 1480, 1300)); halo(cv, 540, 690, 1000, '#ffc45a', .8)
    mount(cv, 1215, 200, '#3a1826', 2.1, edge='#2a0f18'); grad(cv, 1200, 1920, ['#a5481f', '#4a2014', '#120807'], rect=(0, 1205, 1080, 1920)); mushroom(cv, 3.4, 'hot', 540, 1190, 1.0)
    view(30, 330, 1.45, (-40, 110, 0), (690, 1180)); ground_shadow(cv, -30, 0, 250, 130); stand(cv); bomb(cv, Mt(0, 190, 0))
os.makedirs(HERE+'/out', exist_ok=True)
make(HERE+'/out/Bomba_muqova.jpg', draw, 'Як грамм модда', 'БОМБАИ АТОМӢ', 140, ('Чӣ', 'тавр', 'кор мекунад?'), (225, 650), 300, ly=1110)
