from film import *
def sc(cv):
    a=P(BUVI.keys[-1][1],x=720);b=P(NAB.keys[2][1],x=330,y=1600);Person(cv,'buvi',a,3).render();Person(cv,'nabira',b,5).render()
cover(F_,sc,(540,1130,1.12),[("BUVI,",190,400,'#ffffff'),("QARANG!",200,590,'#ffd23c')],'cover.png')
