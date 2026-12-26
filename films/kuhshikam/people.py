"""Crowd for the Kuhshikam film: every person and horse is sculpted here from distance fields, skinned and run-cycled in numpy.
Units: 1.0 = one metre for a person (scaled later).  Facing -Y, z up."""
import numpy as np
from skimage.measure import marching_cubes
rad=np.radians
def rotx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def roty(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rotz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def E(x=0,y=0,z=0): return rotz(rad(z))@roty(rad(y))@rotx(rad(x))
def cone(P,a,b,ra,rb,sq=(1,1,1)):
    a=np.array(a,float);b=np.array(b,float);q=1/np.array(sq,float)
    A,B,X=a*q,b*q,P*q;d=B-A;L=d@d+1e-9;t=np.clip((X-A)@d/L,0,1)
    return (np.linalg.norm(X-A-t[:,None]*d,axis=1)-(ra+(rb-ra)*t))*min(sq)
class Fig:
    def __init__(s): s.b={};s.p=[];s.mt=[];s.cur=1
    def bone(s,n,par,h): s.b[n]=(par,np.array(h,float))
    def add(s,bone,a,b,ra,rb,col,k=.03,sq=(1,1,1),bone2=None): s.p.append((bone,a,b,ra,rb,col,k,sq,bone2));s.mt.append(s.cur)
    def build(s,h):
        lo=np.min([np.minimum(np.array(p[1])-p[3],np.array(p[2])-p[4]) for p in s.p],0)-.06;hi=np.max([np.maximum(np.array(p[1])+p[3],np.array(p[2])+p[4]) for p in s.p],0)+.06
        ax=[np.arange(lo[i],hi[i]+h,h) for i in range(3)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);sh=G.shape[:3];X=G.reshape(-1,3).astype(np.float64)
        D=np.full(len(X),9.)
        for (bn,a,b,ra,rb,c,k,sq,b2) in s.p:
            d=cone(X,a,b,ra,rb,sq);hh=np.clip(.5+.5*(D-d)/k,0,1);D=D*(1-hh)+d*hh-k*hh*(1-hh)
        V,F,_,_=marching_cubes(D.reshape(sh),0,spacing=(h,)*3);V=V+lo
        d=np.stack([cone(V,p[1],p[2],p[3],p[4],p[7]) for p in s.p],1);col=np.array([p[5] for p in s.p],float);i=d.argmin(1);C=col[i];s.Mt=np.array(s.mt)[i]
        names=list(s.b);w=np.zeros((len(V),len(names)));e=np.exp(-np.maximum(d-d.min(1,keepdims=True),0)/.022)
        for j,p in enumerate(s.p):
            if p[8]:
                t=np.clip((V[:,2]-min(p[1][2],p[2][2]))/(abs(p[1][2]-p[2][2])+1e-6),0,1);b2=p[8]
                w[:,names.index(p[0])]+=e[:,j]*t
                sd=1/(1+np.exp(-V[:,0]/.05))
                w[:,names.index(b2[0])]+=e[:,j]*(1-t)*sd;w[:,names.index(b2[1])]+=e[:,j]*(1-t)*(1-sd)
            else: w[:,names.index(p[0])]+=e[:,j]
        w/=w.sum(1,keepdims=True);s.V,s.F,s.C,s.w=V,F[:,::-1],C,w;return s
    def mats(s,pose,root=(0,0,0)):
        M={}
        for n,(par,h) in s.b.items():
            R=pose.get(n,np.eye(3));T=np.eye(4);T[:3,:3]=R;T[:3,3]=h-R@h
            if par is None: T[:3,3]+=np.array(root)
            M[n]=T if par is None else M[par]@T
        return M
    def skin(s,M):
        A=np.stack([M[n] for n in s.b]);H=np.c_[s.V,np.ones(len(s.V))];return np.einsum('vb,bij,vj->vi',s.w,A,H)[:,:3]
SK=[(.52,.33,.22),(.44,.27,.17),(.60,.41,.29),(.36,.21,.13)]
CL=[(.16,.10,.06),(.22,.17,.11),(.09,.10,.07),(.20,.06,.04),(.07,.09,.13),(.30,.25,.17),(.13,.12,.11),(.24,.13,.05),(.10,.06,.09)]
def human(kind='man',fat=1.,seed=0,h=.021,arm='pump',ride=False):
    r=np.random.default_rng(seed);f=Fig();sk=np.array(SK[r.integers(4)]);c1,c2,c3=[np.array(CL[i]) for i in r.permutation(len(CL))[:3]];hair=np.array([(.02,.015,.01),(.06,.03,.015),(.16,.15,.14),(.10,.05,.02)][r.integers(4)])
    boot=np.array((.035,.022,.014));sol=kind=='soldier';wom=kind=='woman';metal=np.array((.30,.31,.33));leather=np.array((.10,.055,.03))
    f.bone('pel',None,(0,0,.98));f.bone('sp','pel',(0,.01,1.08));f.bone('ch','sp',(0,.02,1.26));f.bone('hd','ch',(0,.0,1.50))
    for s,x in(('L',1),('R',-1)):
        f.bone('ua'+s,'ch',(x*.185*(.5+.5*fat),.02,1.43));f.bone('fa'+s,'ua'+s,(x*.25*(.6+.4*fat),.02,1.16));f.bone('th'+s,'pel',(x*.095,0,.94));f.bone('sh'+s,'th'+s,(x*.105,-.005,.51));f.bone('ft'+s,'sh'+s,(x*.11,.02,.09))
    B=.5+.5*fat;belly=max(fat-1,0)
    # torso
    f.add('pel',(0,0,.98),(0,0,.90),.135*fat,.13*fat,c2,.05,(1.12,.86,1));f.add('sp',(0,-.01-.05*belly,1.12),(0,0,1.0),.13*fat,.14*fat,c1,.06,(1.08,.88+.10*belly,1))
    f.add('ch',(-.07,.01,1.36),(.07,.01,1.36),.125*B,.125*B,c1,.06,(1.1,.88,1));f.add('ch',(-.15*B,.015,1.43),(.15*B,.015,1.43),.066,.066,c1,.05)
    if wom: f.add('ch',(-.07,-.09,1.32),(.07,-.09,1.32),.06,.06,c1,.04)
    f.add('hd',(0,.015,1.44),(0,.0,1.56),.052,.05,sk,.02)
    f.add('hd',(0,0,1.655),(0,-.012,1.62),.096,.082,sk,.03,(.88,1.02,1.12));f.add('hd',(0,-.055,1.565),(0,-.045,1.60),.042,.05,sk,.03);f.add('hd',(0,-.098,1.625),(0,-.112,1.60),.010,.017,sk,.012)
    for x in(-1,1): f.add('hd',(x*.034,-.083,1.645),(x*.034,-.084,1.645),.0165,.0165,(.40,.37,.33),.003);f.add('hd',(x*.033,-.0975,1.645),(x*.033,-.098,1.645),.0062,.0062,(.012,.01,.008),.001);f.add('hd',(x*.020,-.094,1.672),(x*.050,-.084,1.676),.0085,.006,hair,.006);f.add('hd',(x*.052,-.062,1.612),(x*.05,-.06,1.606),.026,.024,sk,.02);f.add('hd',(x*.085,.0,1.63),(x*.088,.0,1.60),.020,.015,sk,.01)
    f.add('hd',(-.014,-.094,1.566),(.014,-.094,1.566),.015,.015,(.035,.008,.007),.003);f.add('hd',(-.013,-.101,1.576),(.013,-.101,1.576),.0045,.0045,(.5,.46,.36),.001)          # open, screaming mouth
    if sol:
        f.add('hd',(0,.004,1.70),(0,.004,1.735),.112,.085,metal,.012);f.add('hd',(0,.004,1.80),(0,.004,1.85),.03,.006,metal,.03);f.add('hd',(0,.004,1.675),(0,.004,1.68),.122,.122,metal*.7,.008,(1,1.05,.4));f.add('hd',(0,-.114,1.67),(0,-.114,1.625),.011,.009,metal,.006)
        f.add('ch',(0,-.005,1.38),(0,0,1.16),.150*B,.145*B,leather*.8+metal*.25,.03,(1.12,.92,1))
        for x in(-1,1): f.add('ua'+('L' if x>0 else 'R'),(x*.20*B,.02,1.455),(x*.235*B,.02,1.38),.080,.066,metal,.012)
    elif wom:
        f.add('hd',(0,.028,1.675),(0,.045,1.60),.112,.115,c3,.03);f.add('hd',(0,.06,1.55),(0,.10,1.36),.095,.075,c3,.04,(1.2,.8,1))
    else:
        t=r.integers(4)
        if t<2: f.add('hd',(0,.022,1.695),(0,.035,1.63),.102,.094,hair,.015)
        elif t==2: f.add('hd',(0,.012,1.715),(0,.016,1.74),.108,.080,c3,.01);f.add('hd',(0,.0,1.70),(0,.0,1.705),.125,.125,c3*.8,.01,(1,1,.35));f.add('hd',(0,.045,1.62),(0,.045,1.60),.08,.08,hair,.01)
        else: f.add('hd',(0,.03,1.67),(0,.05,1.56),.112,.12,c3*.8,.03)
        if r.random()<.65: f.add('hd',(0,-.065,1.56),(0,-.06,1.50-.06*r.random()),.052,.02,hair,.02);f.add('hd',(-.03,-.098,1.585),(.03,-.098,1.585),.012,.012,hair,.006)
    # arms
    for s,x in(('L',1),('R',-1)):
        A,Bn=f.b['ua'+s][1],f.b['fa'+s][1];hnd=Bn+np.array([x*.035,-.02,-.25]);q=.75+.25*fat
        f.add('ua'+s,A,Bn,.058*q,.046*q,c1 if not sol else c2,.03);f.add('fa'+s,Bn,Bn+(hnd-Bn)*.85,.045*q,.034*q,c1*.9 if not sol else leather,.02);f.add('fa'+s,hnd,hnd+np.array([x*.004,-.01,-.055]),.030,.026,sk,.012);f.add('fa'+s,hnd+np.array([0,-.02,-.01]),hnd+np.array([0,-.052,-.04]),.012,.010,sk,.01)
        for i in range(3): f.add('fa'+s,hnd+np.array([0,-.02+.02*i,-.06]),hnd+np.array([x*.006,-.028+.024*i,-.115]),.0115,.009,sk,.008)
        T,S_,Ft=f.b['th'+s][1],f.b['sh'+s][1],f.b['ft'+s][1]
        f.add('th'+s,T,S_,.082*q*(1+.25*belly),.058*q,c2,.03);f.add('sh'+s,S_,Ft+np.array([0,0,.05]),.056*q,.040,c2 if not sol else boot,.02);f.add('sh'+s,Ft+np.array([0,0,.16]),Ft,.052,.046,boot,.01);f.add('ft'+s,Ft+np.array([0,.03,-.045]),Ft+np.array([0,-.14,-.055]),.040,.034,boot,.02)
    f.c=(c1,c2,c3);f.B=B;f.belly=belly;f.sol=sol;f.wom=wom;f.ride=ride;f.leather=leather
    f.add('pel',(0,-.0,1.03),(0,.0,1.045),.156*fat,.156*fat,leather,.008,(1.08,.92+.06*belly,.30))
    if sol:
        f.add('faL',f.b['faL'][1]+np.array([.075,-.02,-.10]),f.b['faL'][1]+np.array([.085,-.02,-.10]),.24,.24,c3*1.1,.004,(.13,1,1));f.add('faL',f.b['faL'][1]+np.array([.105,-.02,-.10]),f.b['faL'][1]+np.array([.115,-.02,-.10]),.05,.045,metal,.006)
        if seed%2: hh=f.b['faR'][1]+np.array([-.037,-.03,-.29]);f.add('faR',hh+np.array([0,1.0,.05]),hh+np.array([0,-1.15,-.05]),.0145,.0145,leather*1.6,.004);f.add('faR',hh+np.array([0,-1.15,-.05]),hh+np.array([0,-1.36,-.06]),.034,.004,metal,.004)
        else: hh=f.b['faR'][1]+np.array([-.037,-.03,-.29]);f.add('faR',hh,hh+np.array([0,-.78,-.02]),.019,.008,metal*1.2,.004);f.add('faR',hh+np.array([0,-.06,-.08]),hh+np.array([0,-.06,.08]),.014,.014,leather,.004)
    if ride: arm='rein'
    f.arm=arm;f.kind=kind;f.fat=fat;f.build(h);return f
def runpose(f,p,amp=1.):
    """p 0..1, one full stride (two steps)"""
    P={};w=2*np.pi*p;hv=1/(.75+.25*f.fat)
    def leg(q):
        q=q%1;hip=np.interp(q,[0,.12,.32,.45,.62,.80,.93,1],[-34,-20,14,26,2,-46,-46,-34]);kn=np.interp(q,[0,.12,.32,.45,.62,.80,.93,1],[16,34,20,34,98,82,22,16]);an=np.interp(q,[0,.12,.32,.45,.62,.80,.93,1],[-4,-14,18,34,22,4,-8,-4]);return hip*amp,kn*amp,an
    for s,o in(('L',0),('R',.5)):
        h,k,a=leg(p+o);P['th'+s]=E(h);P['sh'+s]=E(k);P['ft'+s]=E(a)
    sw=np.sin(w)
    P['pel']=E(8,3*np.sin(w),7*sw);P['sp']=E(5,-2*np.sin(w),-6*sw);P['ch']=E(4+2*np.sin(2*w),0,-9*sw);P['hd']=E(-12+3*np.sin(2*w+1),4*np.sin(w+.6),(12*np.sin(w*1+f.fat) if f.arm!='pump' else 6*sw))
    for s,x,o in(('L',1,1),('R',-1,-1)):
        g=np.sin(w)*o
        if f.arm=='pump': P['ua'+s]=E(38*g+8,-x*14*1,0);P['fa'+s]=E(-82-16*g)
        elif f.arm=='up': P['ua'+s]=E(-150+22*np.sin(w+o),x*22+10*np.sin(2*w+o),0);P['fa'+s]=E(-34+26*np.sin(2*w+o*1.3),0,0)
        elif f.arm=='head': P['ua'+s]=E(-128+5*g,x*30,0);P['fa'+s]=E(-108,-x*30,x*35)
        elif f.arm=='back': P['ua'+s]=E(34*g-18,-x*12,0);P['fa'+s]=E(-60)
        elif f.arm=='weapon': P['ua'+s]=E((16*g-22) if x>0 else 14*g+6,-x*16,0);P['fa'+s]=E(-88+8*g if x>0 else -70-10*g)
    if f.arm=='back': P['hd']=E(-6,0,62+6*np.sin(2*w));P['ch']=E(4,0,24-6*sw)
    return P
def flail(f,p,seed=0):
    r=np.random.default_rng(seed);ph=r.random(12)*6.28;w=2*np.pi*p;P={'pel':E(0),'sp':E(12*np.sin(w+ph[0]),8*np.sin(w+ph[1])),'ch':E(10*np.sin(w+ph[2]),10*np.sin(2*w+ph[3])),'hd':E(-22+14*np.sin(w+ph[4]),12*np.sin(2*w+ph[5]),22*np.sin(w+ph[6]))}
    for s,x,i in(('L',1,0),('R',-1,1)):
        P['ua'+s]=E(-105+48*np.sin(w+ph[7]+i*2.2),x*42+16*np.sin(2*w+i),0);P['fa'+s]=E(-45+35*np.sin(2*w+ph[8]+i*2));P['th'+s]=E(-32+34*np.sin(w+ph[9]+i*np.pi),-x*10);P['sh'+s]=E(52+36*np.sin(w+ph[10]+i*np.pi+1));P['ft'+s]=E(24)
    return P
def cycle(f,n,fn=runpose):
    """n vertex frames standing on the ground and the ground speed (m per stride) that keeps the planted foot still"""
    out=[];feet=[]
    for i in range(n):
        M=f.mats(fn(f,i/n));V=f.skin(M);out.append(V);feet.append([(M['ft'+s]@np.r_[f.b['ft'+s][1]+np.array([0,-.05,-.09]),1])[:3] for s in'LR'])
    feet=np.array(feet);low=np.array([V[:,2].min() for V in out]);bob=np.array([.045*max(0,np.sin(4*np.pi*(i/n)-2.0)) for i in range(n)]);dy=[]
    for i in range(n):
        j=(i+1)%n
        for k in(0,1):
            if (i/n+(.5 if k else 0))%1<.32: dy.append(feet[j,k,1]-feet[i,k,1])
    out=[V-np.array([0,0,l-b]) for V,l,b in zip(out,low,bob)];return out,float(np.median(dy))*n
# ---------------------------------------------------------------- horse
def horse(seed=0,h=.034):
    r=np.random.default_rng(seed);f=Fig();c=np.array([(.10,.045,.02),(.035,.022,.016),(.22,.19,.16),(.16,.08,.035)][seed%4]);dk=c*.3;hoof=np.array((.02,.017,.014));sad=np.array((.12,.03,.02))
    f.bone('pel',None,(0,.55,1.35));f.bone('sp','pel',(0,.1,1.38));f.bone('ch','sp',(0,-.35,1.36));f.bone('nk','ch',(0,-.62,1.52));f.bone('hd','nk',(0,-1.12,2.02));f.bone('tl','pel',(0,.86,1.50))
    for s,x in(('L',1),('R',-1)):
        f.bone('fa'+s,'ch',(x*.15,-.50,1.20));f.bone('fb'+s,'fa'+s,(x*.15,-.52,.74));f.bone('fc'+s,'fb'+s,(x*.15,-.50,.32));f.bone('ha'+s,'pel',(x*.16,.62,1.22));f.bone('hb'+s,'ha'+s,(x*.16,.60,.80));f.bone('hc'+s,'hb'+s,(x*.16,.80,.46))
    f.add('pel',(0,.62,1.32),(0,.42,1.32),.27,.27,c,.10,(.92,1,1));f.add('sp',(0,.35,1.28),(0,-.12,1.25),.27,.285,c,.10,(.92,1,1));f.add('ch',(0,-.2,1.25),(0,-.45,1.27),.29,.27,c,.10,(.9,1,1.05))
    f.add('nk',(0,-.52,1.42),(0,-1.04,1.98),.21,.115,c,.10,(.72,1,1));f.add('hd',(0,-1.08,2.03),(0,-1.40,1.74),.105,.062,c,.05,(.82,1,1));f.add('hd',(0,-1.40,1.74),(0,-1.46,1.69),.062,.05,dk,.03)
    for x in(-1,1): f.add('hd',(x*.05,-1.04,2.12),(x*.06,-1.02,2.23),.030,.008,c,.02);f.add('hd',(x*.082,-1.17,1.99),(x*.084,-1.17,1.99),.019,.019,(.01,.008,.006),.004)
    for i in range(9): t=i/8;a=np.array([0,-.50,1.66])*(1-t)+np.array([0,-1.0,2.16])*t;f.add('nk',a,a+np.array([.03*(-1)**i,.12,-.05]),.035,.02,dk,.03)
    f.add('tl',(0,.84,1.50),(0,1.10,1.36),.05,.075,dk,.03);f.add('tl',(0,1.10,1.36),(0,1.28,.80),.075,.025,dk,.03)
    for s,x in(('L',1),('R',-1)):
        A,B_,C_=[f.b[k+s][1] for k in('fa','fb','fc')];f.add('fa'+s,A,B_,.125,.062,c,.07);f.add('fb'+s,B_,C_,.056,.040,c*.7,.03);f.add('fc'+s,C_,C_+np.array([0,-.05,-.20]),.042,.040,dk,.02);f.add('fc'+s,C_+np.array([0,-.06,-.23]),C_+np.array([0,-.07,-.27]),.055,.062,hoof,.01)
        A,B_,C_=[f.b[k+s][1] for k in('ha','hb','hc')];f.add('ha'+s,A,B_,.185,.095,c,.08);f.add('hb'+s,B_,C_,.088,.050,c*.8,.04);f.add('hc'+s,C_,C_+np.array([0,-.02,-.34]),.047,.040,dk,.02);f.add('hc'+s,C_+np.array([0,-.03,-.36]),C_+np.array([0,-.04,-.41]),.055,.062,hoof,.01)
    f.add('sp',(0,.20,1.50),(0,-.14,1.50),.17,.17,sad,.02,(1.35,1,.55));f.add('sp',(0,.02,1.30),(0,.02,1.32),.31,.31,sad*.6,.01,(1,.5,.9))
    f.build(h);return f
def gallop(f,p):
    w=2*np.pi*p;P={'pel':E(7*np.sin(w)),'sp':E(-5*np.sin(w)),'ch':E(-7*np.sin(w+.3)),'nk':E(9*np.sin(w+.9)+6),'hd':E(-5*np.sin(w+1.2)),'tl':E(28+14*np.sin(w+2),0,12*np.sin(w))}
    def fr(q): q%=1;return [np.interp(q,[0,.25,.45,.7,.9,1],v) for v in([-42,2,38,8,-44,-42],[4,2,10,88,42,4],[-6,14,26,64,18,-6])]
    def hi(q): q%=1;return [np.interp(q,[0,.25,.45,.7,.9,1],v) for v in([-46,-10,28,4,-44,-46],[26,8,2,46,48,26],[-24,-8,-2,-68,-52,-24])]
    for s,o in(('L',.52),('R',.60)): a,b,c=fr(p+o);P['fa'+s],P['fb'+s],P['fc'+s]=E(a),E(b),E(c)
    for s,o in(('L',0),('R',.10)): a,b,c=hi(p+o);P['ha'+s],P['hb'+s],P['hc'+s]=E(a),E(b),E(c)
    return P
def rider_cycle(hs,rd,n):
    out=[]
    for i in range(n):
        p=i/n;w=2*np.pi*p;M=hs.mats(gallop(hs,p));Vh=hs.skin(M);z=Vh[:,2].min()-.10*max(0,np.sin(w+.6))
        P={'pel':E(16+4*np.sin(w)),'sp':E(8),'ch':E(8+5*np.sin(w+.5)),'hd':E(-22+5*np.sin(w))}
        for s,x in(('L',1),('R',-1)): P['th'+s]=E(-72,-x*30,0);P['sh'+s]=E(84);P['ft'+s]=E(-6);P['ua'+s]=E(-34+7*np.sin(w+1),x*-10);P['fa'+s]=E(-48+7*np.sin(w))
        Mr=rd.mats(P);A=M['sp']@np.array([[1,0,0,0],[0,1,0,.06],[0,0,1,.78+.035*np.sin(w+.4)],[0,0,0,1.]]);Vr=(np.c_[rd.skin(Mr),np.ones(len(rd.V))]@A.T)[:,:3]
        out.append(np.r_[Vh,Vr]-np.array([0,0,z]))
    return out,np.r_[hs.F,rd.F+len(hs.V)],np.r_[hs.C,rd.C]
# ---------------------------------------------------------------- material classes : 0 skin 1 cloth 2 leather 3 metal 4 hair
def classes(f):
    C=f.C;m=np.ones(len(C),np.float32);r,g,b=C.T
    sk=np.min([np.abs(C-np.array(x)).sum(1) for x in SK],0)<.02;m[sk]=0
    mt=(np.abs(r-g)<.03)&(np.abs(g-b)<.04)&(r>.18);m[mt&(f.sol)]=3;le=(r<.12)&(r>g*1.5)&(g>b*1.2);m[le]=2;m[(r>.5)&(g>.4)&(b>.3)&~sk]=4;return m
# ---------------------------------------------------------------- garments
import cloth as CL_
def garments(f,seed):
    r=np.random.default_rng(seed+99);G=[];F_=f.fat;B=f.B;c1,c2,c3=f.c
    def tube(bone,z0,z1,r0,r1,nu,nv,cy,col,hem,slit=False):
        a=np.linspace(0,2*np.pi,nv,endpoint=False);z=np.linspace(z0,z1,nu);R=np.linspace(r0,r1,nu)[:,None]*(1+.06*np.sin(a*7+seed)[None]*np.linspace(0,1,nu)[:,None]);X=np.stack([R*1.08*np.cos(a),R*.94*np.sin(a)+cy,np.repeat(z[:,None],nv,1)],-1).reshape(-1,3)
        G.append(dict(X=X,nu=nu,nv=nv,wrap=True,bone=bone,pins=nv*2,col=col,hem=hem))
    def sheet(bone,p0,p1,ln,nu,nv,col,hem,out=(0,.25,-1),wd=1.25,cv=.05):
        p0,p1=np.array(p0),np.array(p1);o=np.array(out,float);o/=np.linalg.norm(o);X=[]
        for i in range(nu):
            u=i/(nu-1)
            for j in range(nv): q=j/(nv-1);X.append((p0+p1)/2+(p1-p0)*(q-.5)*(1+(wd-1)*u)+o*ln*u+np.array([0,cv*np.sin(np.pi*q),0]))
        G.append(dict(X=np.array(X),nu=nu,nv=nv,wrap=False,bone=bone,pins=nv,col=col,hem=hem))
    if f.wom:
        tube('pel',1.05,.20,.150*F_,.30*B+.04,20,36,0,c2,c3);sheet('hd',(-.085,.075,1.68),(.085,.075,1.68),.55,14,10,c3,c1,(0,.5,-1),1.7)
    elif not f.ride:
        z=float(r.uniform(.52,.74));tube('pel',1.06,z,.150*F_+.01*f.belly,.215*B+.02,12,32,-.02*f.belly,c1 if not f.sol else c3,c2 if not f.sol else f.leather)
    else: tube('pel',1.06,.80,.158*F_,.23*B,7,28,0,c1,c2)
    if f.sol or r.random()<.35: sheet('ch',(-.17*B,.115*B,1.44),(.17*B,.115*B,1.44),.80 if f.sol else 1.0,20,16,c3*np.array([1.1,.9,.8]) if f.sol else c3*.8,f.leather,(0,.35,-1),1.5)
    return G
COLB=[('pel',None,(0,0,1.0),.13,(0,0,.92),.13),('ch',None,(0,.01,1.36),.13,(0,0,1.12),.13)]
def caps(f,M):
    """body capsules in world space for the cloth to rest on"""
    A=[];R=[];F_=f.fat;q=.75+.25*F_
    def ad(b,p,r0,p2,r1): m=M[b];A.append([(m@np.r_[p,1])[:3],(m@np.r_[p2,1])[:3]]);R.append((r0,r1))
    ad('pel',(-.05,0,.98),.125*F_,(.05,0,.98),.125*F_);ad('ch',(-.06,.01,1.34),.125*f.B,(.06,.01,1.34),.125*f.B);ad('sp',(0,-.05*f.belly,1.12),.135*F_,(0,0,1.02),.14*F_)
    for s in'LR':
        T,S,Ft=f.b['th'+s][1],f.b['sh'+s][1],f.b['ft'+s][1];ad('th'+s,T,.088*q*(1+.25*f.belly),S,.064*q);ad('sh'+s,S,.064*q,Ft,.054);ad('ua'+s,f.b['ua'+s][1],.062*q,f.b['fa'+s][1],.052*q)
    ad('hd',(0,0,1.655),.105,(0,.01,1.60),.10);return np.array(A),np.array(R)
def dress(f,seq,seed,fps=24.,periodic=True,wind=(0,3.0,.0),extra=None,floor=-9.,warm=3,ground=None):
    """seq: list of bone matrix dicts (already placed on the ground).  Returns vertices per frame of all garments, faces, colours."""
    out=[[] for _ in seq];Fc=[];Cc=[];off=0;n=len(seq)
    for gi,g in enumerate(garments(f,seed)):
        E_,L,K,Fq=CL_.grid_edges(g['X'],g['nu'],g['nv'],g['wrap']);N=len(g['X']);pin=-np.ones(N,np.int64);pin[:g['pins']]=np.arange(g['pins'])
        P0=[(np.c_[g['X'],np.ones(N)]@M[g['bone']].T)[:,:3] for M in (seq[0],)][0];X=P0.copy();V=np.zeros_like(X);C=[caps(f,M) for M in seq];Rc=C[0][1];tp=np.c_[g['X'][:g['pins']],np.ones(g['pins'])]
        pts=[(tp@M[g['bone']].T)[:,:3] for M in seq];tot=n*(warm+1) if periodic else n+20
        for k in range(tot):
            j=(k%n) if periodic else max(k-20,0);i=((k-1)%n) if periodic else max(j-1,0)
            CL_.solve(X,V,pin,pts[i],pts[j],C[i][0],C[j][0],Rc,E_,L*1.,K,np.array(wind,float)*(1 if not callable(wind) else 1),1/fps,8,5,float(seed+gi+(k%n)*.35),floor)
            if (periodic and k>=n*warm): out[j].append(X.copy())
            elif not periodic and k>=20: out[j].append(X.copy())
        v=np.repeat(np.linspace(0,1,g['nu']),g['nv']);c=np.array(g['col'])[None]*(1-.55*v[:,None]**4)*np.where((v>.86)&(v<.93),0,1)[:,None]+np.array(g['hem'])[None]*np.where((v>.86)&(v<.93),1,0)[:,None]
        Fc.append(Fq+off);Cc.append(c);off+=N
    if periodic:     # close the tiny gap between the last and the first frame
        pass
    return [np.concatenate(o) for o in out],np.concatenate(Fc),np.concatenate(Cc)
def place(f,pose,ref=None):
    M=f.mats(pose);V=f.skin(M);return M,V
def shift(M,d): T=np.eye(4);T[:3,3]=d;return {k:T@m for k,m in M.items()}
def fullcycle(f,n,seed,amp=1.):
    Vs,Ms,feet=[],[],[]
    for i in range(n):
        M,V=place(f,runpose(f,i/n,amp));z=V[:,2].min()-.045*max(0,np.sin(4*np.pi*(i/n)-2.0));M=shift(M,(0,0,-z));Vs.append(V-np.array([0,0,z]));Ms.append(M);feet.append([(M['ft'+s]@np.r_[f.b['ft'+s][1]+np.array([0,-.05,-.09]),1])[:3] for s in'LR'])
    feet=np.array(feet);dy=[feet[(i+1)%n,k,1]-feet[i,k,1] for i in range(n) for k in(0,1) if (i/n+(.5 if k else 0))%1<.32];sp=float(np.median(dy))*n
    G,Fg,Cg=dress(f,Ms,seed,wind=(0,sp*24/n*1.0,0));return Vs,G,Fg,Cg,sp
