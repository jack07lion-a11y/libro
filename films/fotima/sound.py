"""Tovush miksi: ovozlar + ElevenLabs effektlari + musiqa (loop) + koddan qo'shimchalar. -> out/mix.wav"""
import os,subprocess,numpy as np
from anim_lib import SHOTS,TOTAL,FPS,HERE,pcm
from sfx import *
OUT=os.environ.get('OUT',os.path.join(HERE,'out'))
m=Mix(int(round(TOTAL*FPS)))
def load(fn):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{HERE}/{fn}','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float).reshape(-1,2)
def rms(a):
    a=a.reshape(len(a),-1).mean(1);e=np.array([np.sqrt((a[i:i+2400]**2).mean()) for i in range(0,len(a)-2400,2400)]);return e[e>e.max()*.12].mean()
def loop(a,n,x=1.5):
    x=int(x*SR);x=min(x,len(a)//3);r=np.sin(np.linspace(0,np.pi/2,x))[:,None];y=np.zeros((n+len(a),2));i=0
    while i<n:
        c=a.copy();c[-x:]*=r[::-1]
        if i:c[:x]*=r
        y[i:i+len(c)]+=c;i+=len(a)-x
    return y[:n]
def st(n):return SHOTS[n-1]['start']
def en(n):return SHOTS[n-1]['start']+SHOTS[n-1]['dur']
def lay(fn,a,b,level,fi=.6,fo=.6,repeat=True):
    """a..b soniya oralig'ida, level = eshitiladigan o'rtacha balandlik"""
    s=load(fn);s*=level/rms(s);i=int(a*SR);n=int((b-a)*SR)
    y=loop(s,n) if repeat else s[:n].copy()
    k=min(int(fi*SR),len(y)//2);y[:k]*=np.linspace(0,1,k)[:,None];k=min(int(fo*SR),len(y)//2);y[-k:]*=np.linspace(1,0,k)[:,None]
    n=min(len(y),m.M-i);m.b[i:i+n]+=y[:n]
# ---- ovozlar (hammasi bir balandlikda)
for s in SHOTS:
    for l in s['lines']:
        fn=f"{HERE}/{l['file']}";a=pcm(fn,SR);g=min(1.,.13*np.abs(a).max()/rms(a))
        m.voice(fn,0,l['dur'],(s['start']+l['t'])*FPS,g)
# ---- muhit
for a,b,f,lv in((1,7,'hall',.014),(8,8,'park',.02),(10,13,'park',.022),(14,15,'cabin',.022),(21,24,'cabin',.022),(28,29,'hall',.012),(35,35,'park',.02),(36,36,'home',.022),(37,41,'hall',.010)):
    lay(f'sfx/{f}.mp3',st(a),en(b),lv,.5,.5)
for a,b in((16,20),(25,27)):
    n=int((en(b)-st(a))*SR);x=np.arange(n)/SR;c=bp(np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*31*x)>.1)*(np.sin(2*np.pi*1.15*x)>.15),3500,5200)*.004
    i=int(st(a)*SR);m.b[i:i+n]+=np.c_[c*.7,c]
# ---- hodisalar
def ev(f,n,off,lv,d):lay(f'sfx/{f}.mp3',st(n)+off,st(n)+off+d,lv,.05,.4,False)
ev('carstop',11,0,.07,min(5,SHOTS[10]['dur']));ev('clock',9,0,.045,SHOTS[8]['dur']);ev('clock',20,0,.05,min(3,SHOTS[19]['dur']))
ev('door',18,max(0,SHOTS[17]['lines'][1]['t']-1.4),.06,4);ev('steps',30,0,.06,min(6,SHOTS[29]['dur']));ev('birds',35,.2,.05,min(5,SHOTS[34]['dur']))
def at(x,n,t,g,pan=0):m.put(x,(st(n)+t)*FPS,g,pan)
for k in range(8):at(step(),1,.2+k*.29,.12,.4-k*.07)
at(ding(),7,2.9,.07);at(whoosh(1.1,300,1800),7,SHOTS[6]['dur']-1.0,.10);at(ding(),8,.05,.08)
for k,t in enumerate((0,.16,.31)):at(wood(),28,SHOTS[27]['lines'][2]['t']+1.45+t,.14-k*.03)
at(wood(),31,SHOTS[30]['lines'][0]['t']+.8,.12);at(whoosh(.8,400,1200),31,SHOTS[30]['lines'][0]['t']+.8,.05)
for n in(16,17,18):
    for t in np.arange(.2,SHOTS[n-1]['dur']-.3,.85):at(thump(),n,t,.16);at(thump(),n,t+.22,.10)
for n,t in((15,2.8),(23,1.0),(29,.5),(31,.4),(39,SHOTS[38]['lines'][0]['t']+.2),(39,SHOTS[38]['lines'][0]['t']+1.4)):at(pop(),n,t,.07)
# ---- musiqa: (boshi, oxiri, kayfiyat, balandlik)
for a,b,f,lv in((1,7,'warm',.030),(8,8,'joy',.040),(9,12,'sad',.045),(13,15,'warm',.038),(16,19,'sad',.042),(20,25,'warm',.032),(26,27,'joy',.042),
                (28,30,'sad',.045),(31,33,'warm',.030),(34,35,'joy',.055),(36,37,'warm',.036),(38,40,'warm',.040),(41,41,'joy',.065)):
    lay(f'music/{f}.mp3',max(0,st(a)-.4),min(TOTAL,en(b)+.6),lv,1.2,1.4)
# ---- koddan: dutor notalari (o'tishlar)
for n in(8,14,21,27,36,38,41):
    for k,q in enumerate((0,2,4,7)):
        f=220*2**({0:0,2:4,4:7,7:12}[q]/12);at(pluck(f,1.6),n,.1+k*.22,.05,-.3+k*.2)
m.finish(f'{OUT}/mix.wav');print('mix tayyor',round(TOTAL,1))
