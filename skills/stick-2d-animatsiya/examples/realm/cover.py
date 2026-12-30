from film import *
G['f']=700
def sc(cv):
    q=lambda A,f,**k:P(A.pose(f)[0],**k)
    Hero(cv,'malika',q(MAL,275,x=545,y=1540,s=1.02,mouth='SMIRK',gx=0,turn=0),3).render()
    for i,(x,y) in enumerate(((120,900),(965,880),(235,700),(860,690))):jar(cv,x,y,1.15,NC[i],(-1)**i*10)
    Hero(cv,'mirzo',q(MIR,482,x=205,y=1690,s=1.06),4).render();Hero(cv,'nigora',q(NIG,330,x=520,y=1730,s=1.1,ar=ra('nigora',96,-160),pr=sword(22)),5).render();Hero(cv,'bek',q(BEK,392,x=835,y=1735,s=1.1,sweat=0,mouth='GRIN',al=la('bek',-60,86),hl='fist'),6).render()
F_.set=lambda cv:(cv.translate(0,60),plaza(cv))
cover(F_,sc,(540,1010,1.),[("THE LAST REALM",176,385,'#ffc93c')],'cover.png',ray_c=(540,800))
