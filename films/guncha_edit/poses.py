"""G'unchaning viqorli pozalari. t: sahnaning ichki vaqti (soniya)"""
import gpath
from an import *
V3=lambda *a: np.array(a,float)
Rz=lambda d: rotv((0,0,1),d)
GROUND=lambda x,y: 0.
FR=rotv((1,0,0),0)
def feet(P,w=.06,tw=14,fwd=(0,0)):
    for s,sg,k in(('L',1,0),('R',-1,1)): q=Rz(P.yaw)@V3(sg*(.315+w),.01+fwd[k],0)+P.root;P.feet[s]=dict(pos=V3(q[0],q[1],GROUND(q[0],q[1])+.15),rot=Rz(P.yaw+sg*tw),pole=Rz(P.yaw)@V3(sg*.35,-1,0))
def arms(P,L,R=None):
    R=L if R is None else R
    for sd,sg,(dn,fw,el,tw) in(('L',1,L),('R',-1,R)): P.rot('upperarm.'+sd,'y',sg*dn);P.rot('upperarm.'+sd,'x',-fw);P.rot('upperarm.'+sd,'z',sg*tw);P.rot('forearm.'+sd,V3(1,0,sg*.35),-el)
def hand(P,sd,pos,pole,rot=None):
    """target relative to the standing body (root + yaw), follows the hips a little"""
    Rw=Rz(P.yaw);sg=1 if sd=='L' else -1;p=np.array(pos,float)*[sg,1,1];q=np.array(pole,float)*[sg,1,1];P.hands[sd]=dict(pos=Rw@p+P.root+Rw@P.t.get('hips',np.zeros(3)),rot=None if rot is None else Rw@rot,pole=Rw@q)
def tailp(P,t,base=6.,sw=5.,f=.45):
    for i in range(1,15): P.rot(f'tail{i}','x',base-.35*i);P.rot(f'tail{i}','z',sw*np.sin(2*np.pi*f*t-.33*i))
def base(t,proud=1.):
    P=Pose();b=np.sin(t*2.6);P.mv('hips',(.012*np.sin(t*1.3),0,-.02+.008*b));P.rot('chest','x',-5*proud+1.3*b);P.k['breath']=.55+.45*b;P.rot('head','x',-2*proud+.8*np.sin(t*1.5));P.rot('head','y',1.2*np.sin(t*1.1));tailp(P,t);P.both('ear1','y',-7);return P
def face(P,smile=.30,smirk=.35,down=.45,jawo=.05,lid=.36,lo=.24):
    """confident half-lidded look with a one-sided smirk"""
    sk(P,smile=smile,brow_down=down);P.k['smile.L']=P.k.get('smile.L',0)+smirk;P.k['brow_up.L']=.45*smirk;jaw(P,jawo);P._l=(lid,lo)
def sigma(P,a,nod=0.):
    """'sigma' face: lips pushed out, corners down, brows raised, half-closed eyes, slow nod. a 0..1"""
    for q in('smile.L','smile.R'): P.k[q]=P.k.get(q,0)*(1-a)
    for q in('brow_down.L','brow_down.R'): P.k[q]=P.k.get(q,0)*(1-.8*a)
    P.k['brow_up.L']=P.k.get('brow_up.L',0)*(1-a)+.85*a;P.k['brow_up.R']=P.k.get('brow_up.R',0)*(1-a)+.60*a
    P.k['pucker']=.95*a;P.k['frown.L']=P.k['frown.R']=.55*a;jaw(P,.05*(1-a));u,l=getattr(P,'_l',(0,0));P._l=(u+(.44-u)*a,l+(.50-l)*a);P.rot('head','x',nod)
def eyes(P,t,bl=()): b=blink(t,bl);u,l=getattr(P,'_l',(0,0));lids(P,max(u,b),max(l,b))
def aim(sd,f,n):
    """world rotation that sends the rest hand direction to f and its palm to n (given for the left hand)"""
    s=1 if sd=='L' else -1;m=np.array([s,1,1.]);f=np.array(f,float)*m;n=np.array(n,float)*m;A=frame(np.asarray(HF[s],float),np.asarray(HN[s],float));return frame(f,n)@A.T
def hips_hands(P):
    P.both('clav','y',-5)
    for sd in'LR': hand(P,sd,(.735,.02,.90),(1.,.75,.1),aim(sd,(-.45,-.80,-.42),(-.85,.45,-.1)));fingers(P,sd,74,0,45)
def crossed(P,up=0.):
    hand(P,'L',(-.10,-.74,1.10+up),(1.,-.30,-.55),aim('L',(-.93,.18,.22),(.15,1,-.1)));hand(P,'R',(-.16,-.655,.955+up),(1.,-.30,-.75),aim('R',(-.90,.30,.02),(.2,1,-.1)));fingers(P,'L',16,3,10);fingers(P,'R',40,1,12)
def relaxed(P,t=0.): arms(P,(30,4+2*np.sin(t*1.4),26,-6),(30,4+2*np.sin(t*1.4+.6),30,-6));fingers(P,'L',30,3);fingers(P,'R',30,3)
def wide(P): arms(P,(4,12,14,6));fingers(P,'L',10,9);fingers(P,'R',10,9)
def fists(P): arms(P,(24,-14,34,6));fingers(P,'L',72,0,55);fingers(P,'R',72,0,55)
