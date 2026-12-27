"""qoya yuzasi (Blendersiz)"""
import gpath
from world_g import *
def ground(x,y):
    """walkable top of the pinnacle, calm under the feet"""
    x=np.asarray(x,float);y=np.asarray(y,float);r=np.hypot(x,y);a=np.arctan2(y,x)
    n=fbm(x*.9+20,y*.9+11,5,1)-.45;s=ss(.55,1.5,r);R=1.45+.38*np.sin(2*a+1)+.30*np.sin(3*a+.4)+.22*np.sin(5*a+2)+.5*(fbm(x*1.3+60,y*1.3+5,4,6)-.45);d=np.maximum(r-R,0)
    st=fbm(x*.55+3,y*.55+8,4,2);z=.030*(fbm(x*3,y*3,3,3)-.45)*ss(.0,.5,r)*ss(1.2,.6,r)+s*(n*.75-.03)
    cl=-(d*1.05+.62*d**1.45);rg=ridge(x*.16+5,y*.16+2,6,4)
    z=z+cl*(.72+.62*st)+ss(.2,5,d)*(rg-.5)*7.;q=.55+.9*st;t=z/q;f=np.floor(t);u=t-f;tz=(f+ss(.25,.85,u))*q;return z*(1-.5*ss(.05,.8,d))+tz*.5*ss(.05,.8,d)
def g(x,y): return float(ground(np.array([x]),np.array([y]))[0])
_X=np.linspace(-4,4,321);_GR=ground(*np.meshgrid(_X,_X))
def g(x,y):
    """fast lookup from a 2.5 cm grid"""
    u=min(max((x+4)*40,0),319.999);v=min(max((y+4)*40,0),319.999);i,j=int(v),int(u);a,b=v-i,u-j;return float((_GR[i,j]*(1-b)+_GR[i,j+1]*b)*(1-a)+(_GR[i+1,j]*(1-b)+_GR[i+1,j+1]*b)*a)
