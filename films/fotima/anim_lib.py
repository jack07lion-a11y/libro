"""Harakat yordamchilari: vaqt jadvali, ovozdan lab, personaj kalit-pozalari."""
import json,os,subprocess,math,zlib
import numpy as np
from sets import *
import board,cast,lips
from turn import CLS
HERE=os.path.dirname(os.path.abspath(__file__));FPS=30
if 'yaw' not in cast.NUM:cast.NUM.append('yaw')
LINES=json.load(open(f'{HERE}/voice/lines.json'))
def pcm(fn,sr=16000):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',fn,'-f','s16le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
def words(fn,text):
    """so'z vaqtlari: ovoz bor bo'laklarga harf soniga qarab taqsimlanadi"""
    a=pcm(fn);n=160;e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n,n)]);v=e>max(.012,e.max()*.07)
    c=np.cumsum(v);tot=c[-1];W_=text.replace('—',' ').split();L=np.array([max(2,sum(ch.isalpha() for ch in w)) for w in W_],float);b=np.r_[0,np.cumsum(L)/L.sum()]*tot
    at=lambda k:np.searchsorted(c,k)/100
    return [(w,at(b[i]+1),at(b[i+1])) for i,w in enumerate(W_)],e
# ---- jadval: har kadrning uzunligi va gaplari
START={20:2.4,25:1.3,38:1.3,40:1.2,8:.8,17:.7,31:1.6,29:.8,28:.6,36:1.8}
GAP={17:.5,18:1.6,24:.7,26:.8,28:.35,34:.6}
EXTRA={7:0,31:.6,36:1.2,38:2.2,40:1.6}
SHOTS=[]
for i,(sec,cam,text,note,fn) in enumerate(board.S,1):
    ls=[dict(l) for l in LINES if l['shot']==i];t=START.get(i,.45)
    for l in ls:l['t']=t;t+=l['dur']+GAP.get(i,.4)
    d=max(sec*(.8 if ls else 1.),(t-GAP.get(i,.4)+.55) if ls else 0)+EXTRA.get(i,0)
    SHOTS.append(dict(n=i,dur=round(d*FPS)/FPS,lines=ls,cam=cam))
def timeline():
    t=0
    for s in SHOTS:s['start']=t;t+=s['dur']
    return t
TOTAL=timeline()
_cache={}
def prep(s):
    """kadr uchun lab jadvallari va ovoz energiyasi"""
    if s['n'] not in _cache:
        lp={};en={}
        for l in s['lines']:
            fn=f"{HERE}/{l['file']}";w,e=words(fn,l['text']);f0=int(l['t']*FPS)
            lp.setdefault(l['who'],[]).extend(lips.table(fn,w,f0))
            en.setdefault(l['who'],[]).append((l['t'],l['t']+l['dur'],np.sqrt(e/max(e.max(),1e-6))))
        _cache[s['n']]=(lp,en)
    return _cache[s['n']]
# ---- kadr holati
class X:
    def __init__(s,sh,t):s.sh,s.t,s.f,s.d=sh,t,int(round(t*FPS)),sh['dur'];s.lips,s.en=prep(sh)
    def talk(s,who):
        for a,b,e in s.en.get(who,()):
            if a<=s.t<b:return float(e[min(int((s.t-a)*100),len(e)-1)])
        return 0.
    def line(s,i):return s.sh['lines'][i]['t']
def sm(t):t=min(max(t,0.),1.);return t*t*(3-2*t)
def ramp(t,a,b,u,v):return u+(v-u)*sm((t-a)/max(b-a,1e-6))
def walk(t,speed=1.9,amp=1.):
    """qadam: foot=(chap dx,dy, o'ng dx,dy)"""
    a=t*speed*math.pi*2;s=math.sin(a)*46*amp
    return (s,-max(0,math.cos(a))*30*amp,-s,-max(0,-math.cos(a))*30*amp),-abs(math.sin(a))*10*amp
DEF=dict(al=(-60,150),ar=(60,150))
def C(cv,who,x_,keys,seed=3,mid=None,live=True,**dyn):
    """keys=[(sekund,{poza})] - har kalit oldingisini meros qiladi; dyn: vaqt funksiyalari (x=lambda t:..)"""
    x=x_;off=zlib.crc32(who.encode())%47;acc={};K=[]
    for sec,d in keys:
        acc={**acc,**d};p=base2();p['yaw']=0.
        q={**DEF,**acc};al,ar=q.pop('al'),q.pop('ar')
        if 'turn' in q:q['yaw']=q.pop('turn')*48
        p.update(al=la(who,*al),ar=ra(who,*ar));p.update(q);K.append((int(sec*FPS)+off,p))
    lp=[(a+off,m) for a,m in x.lips.get(who,())]
    p,sd=Actor(who,K,lp,cls=CLS.get(who)).pose(x.f+off)
    for k,fn in dyn.items():
        if k in('al','ar'):
            v=fn(x.t)
            if v is not None:p[k]=(la if k=='al' else ra)(who,*v)
        else:
            v=fn(x.t)
            if v is not None:p[k]=v
    e=x.talk(who)
    if e and live:
        p['hr']+=2.4*math.sin(x.t*5.3+off);p['hy']-=5*e;p['sq']+=.008*e
        for n,sg in(('al',1),('ar',-1)):
            v=p[n]
            if v[1]<120:p[n]=(v[0]+9*e*math.sin(x.t*6+sg),v[1]-11*e,v[2],v[3]+7*math.sin(x.t*7+sg))
    CLS.get(who,Person)(cv,who,p,sd).render(mid)
    return p
def K(**k):return [(0,k)]
def cam(*keys):
    """[(sekund,(x,y,z)),...] orasida silliq"""
    def f(t):
        if t<=keys[0][0]:return keys[0][1]
        for (a,u),(b,v) in zip(keys,keys[1:]):
            if t<b:k=sm((t-a)/(b-a));return tuple(p+(q-p)*k for p,q in zip(u,v))
        return keys[-1][1]
    return f
def pop(t,t0,d=.35):
    """paydo bo'lish (o'y buluti uchun)"""
    k=(t-t0)/d
    if k<=0:return 0
    if k>=1:return 1
    return 1+2.2*(k-1)**3+1.2*(k-1)**2
def bubble(cv,t,t0,x,y,rx,ry,tail,draw,t1=1e9):
    k=pop(t,t0)*(1-sm((t-t1)/.25))
    if k<=.02:return
    cv.save();cv.translate(*tail);cv.scale(k,k);cv.translate(-tail[0],-tail[1]);thought(cv,x,y+math.sin(t*2)*6,rx,ry,tail,draw);cv.restore()
def leaves(cv,t,n=16,seed=2,wind=1.):
    r=np.random.default_rng(seed)
    for i in range(n):
        x0,y0,sp,ph=r.uniform(-200,1300),r.uniform(-200,1900),r.uniform(90,190),r.uniform(0,6.28)
        y=(y0+t*sp)%2200-200;x=(x0+t*60*wind+math.sin(t*2+ph)*50)%1600-260
        cv.save();cv.translate(x,y);cv.rotate(math.sin(t*3+ph)*70+ph*50)
        q=blob([(-22,0),(-6,-14),(0,-28),(8,-12),(24,-6),(8,6),(0,20),(-8,8)],.3);cv.drawPath(q,fillp(['#d8982f','#c8732f','#a8462a','#e2b34a'][i%4]));cv.drawPath(q,strokep(4));cv.restore()
