"""Treyler ovozi: naqlchi + personajlar + ElevenLabs tovush/musiqa + koddan zarbalar -> $OUT/mix.wav, ovoz/subs.json"""
import json,os,subprocess,sys
import film as F
from synth import *
from scipy.signal import fftconvolve
H=F.HERE+'/ovoz/';Z=F.Z;N=int(F.DUR*SR);W=json.load(open(H+'sozlar.json'))
def load(n,af=None,a=0,d=None):
    c=['ffmpeg','-v','error']+(['-ss',str(a)] if a else [])+(['-t',str(d)] if d else [])+['-i',f'{H}{n}.mp3']+(['-af',af] if af else [])+['-ar',str(SR),'-ac','2','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
def rms(x):
    h=2400;e=np.sqrt(np.array([(x[i:i+h]**2).mean() for i in range(0,max(len(x)-h,1),h)]));return np.sqrt((e[e>e.max()*.15]**2).mean())
def norm(x,db):return x*10**(db/20)/rms(x)
def fade(x,a=.01,b=.05):
    x=x.copy();i,j=int(a*SR),int(b*SR)
    if i:x[:i]*=np.linspace(0,1,i)[:,None]
    if j:x[-j:]*=np.linspace(1,0,j)[:,None]
    return x
BUS={k:np.zeros((N,2)) for k in('ovoz','mus','sfx')};WET=np.zeros((N,2))
def put(bus,x,at,v=1.,wet=0.,pan=0.):
    if x.ndim==1:x=np.repeat(x[:,None],2,1)*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])
    i=int(at*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:BUS[bus][i:i+n]+=x[:n]*v;WET[i:i+n]+=x[:n]*v*wet
# ---- NUTQ: (ovoz, birinchi so'z, oxirgi so'z, boshlanish, tezlik, balandlik, dB, subtitr)
TM=1.15;E="equalizer=f=105:t=q:w=1:g=5,equalizer=f=320:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,acompressor=threshold=0.09:ratio=3.2:attack=8:release=140:makeup=2"
V={'naqlchi':(.86,TM,E,-17,.16),'podshoh':(.90,1.05,"equalizer=f=160:t=q:w=1:g=3,acompressor=threshold=0.12:ratio=3:attack=5:release=120",-15,.22),'ota':(.97,1.,"equalizer=f=130:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=0.05:ratio=3:attack=5:release=120",-19,.08),'zugum':(.70,1.08,"equalizer=f=90:t=q:w=1:g=5,acompressor=threshold=0.1:ratio=3",-16.5,.3),'bola':(1.16,1.,"highpass=f=150",-19,.35)}
SUBS=[]
def say(n,w0,w1,at,txt,k=0,ov=None):
    ws=W[n];i=[j for j,w in enumerate(ws) if w[0]==w0][k];j=next(q for q in range(i,len(ws)) if ws[q][0]==w1);p,tm,eq,db,wet=V[n];a=max(ws[i][1]-.05,0);d=ws[j][2]-ws[i][1]+.12
    x=load(n,f"rubberband=pitch={p}:tempo={tm}:pitchq=quality,{eq}",a,d);x=norm(x,db)
    if n in('naqlchi','zugum'):   # pastki g'urillash qatlami
        y=load(n,f"rubberband=pitch={p*.5}:tempo={tm}:pitchq=quality,lowpass=f={420 if n=='naqlchi' else 900},highpass=f=38",a,d);m=min(len(x),len(y));y=norm(y,db-(9 if n=='naqlchi' else 5));x=x[:m]+np.tanh(y[:m]*6)/6
        if n=='zugum':x=.6*x+.4*np.tanh(x*5)/3
    x=fade(x,.008,.06);put('ovoz',x,at-.05/tm,1,wet);e=at+len(x)/SR-.1
    SUBS.append([round(at-.05,3),round(e+.25,3),txt]);print(f'{at:6.2f} {e:6.2f} {txt}');return e
q=lambda k,o=0:Z[k]+o
say('naqlchi','Har','yotadi.',.2,"Har bir o'qning ortida bir hikoya yotadi...")
e=say('naqlchi','Dunyo','edi.',q('Yosh dunyo',.1),"Dunyo hali yosh edi.")
say('naqlchi','Tetis','Borono.',e+.12,"Tetis ummoni bag'rida bir yurt gullardi: Borono.")
say('naqlchi','Ammo','ortida...',q('Tushgan yulduz',.1),"Ammo ummon ortida...")
say('naqlchi','osmon','yorildi.',q('Osmon yorildi',.35),"...osmon yorildi.")
say('naqlchi','Beaql.','Berahm.',q('Oyoq',.0),"Beaql. Berahm.")
say('naqlchi','Ular','atashardi.',q('Chodir matosida',1.12),"Ular o'zlarini Jirkanch deb atashardi.",1)
say('naqlchi','Bir','o\'chdi.',q("Bo'sh chodirlar",.05),"Bir xalq yer yuzidan o'chdi.")
say('naqlchi',"So'ng",'boshladi.',q('Qabila qabilaga',.08),"So'ng ular bir-birini qira boshladi.")
e=say('naqlchi','Toki',"cho'ktirmaguncha.",q("Zug'um",.05),"Toki bittasi hammasini tiz cho'ktirmaguncha.")
say('naqlchi',"Zug'um!","Zug'um!",e+.06,"Zug'um!")
say('naqlchi','Yuz',"yig'di.",q('Yuz yil',.05),"Yuz yil ular kuch yig'di.")
say('zugum','Dengiz','ortida...',q("Uch ko'z",.1),"Dengiz ortida...")
say('zugum','hali','bor!',q('Millionlar',.12),"...hali tirik yurt bor!")
say('naqlchi','Borono','edi.',q('Tumshuq',.3),"Borono esa bexabar edi.")
say('ota','Nafasingni','Kut...',q('Birinchi saboq',.55),"Nafasingni ushla, o'g'lim. Kut...")
say('bola','Otaaaa!','Otaaaa!',q('Birinchi qon',.85),"Otaaaa!")
say('podshoh','Ortimizda','turibdi!',q('Sanoqsiz',.25),"Ortimizda dengiz emas, onalarimiz turibdi!")
say('podshoh','OTING!','OTING!',q("O'q yomg'iri",-.12),"OTING!")
say('ota','Nafasingni','ushla...',q('Kamon tortiladi',.05),"Nafasingni ushla...",1)
say('ota','Va','yubor.',q("Yana o'sha ko'z",.2),"Va qo'yib yubor.")
e=say('naqlchi','Borono.','Borono.',q('BORONO',.95),"Borono.",1);say('naqlchi','Vatan','uchun.',e+.1,"Vatan uchun.")
for a,b in zip(SUBS,SUBS[1:]):a[1]=min(a[1],b[0])
json.dump(SUBS,open(H+'subs.json','w'),ensure_ascii=False)
m_=np.abs(BUS['ovoz']).max(1);e_=np.array([np.sqrt((m_[int(i/F.FPS*SR):int((i+1)/F.FPS*SR)]**2).mean()) for i in range(int(F.DUR*F.FPS))])
O_=[]   # og'iz: har 2 kadrda yangilanadi, balandlik mahalliy maksimumga nisbatan
for i in range(len(e_)):j=i//2*2;r=e_[j:j+2].mean()/max(e_[max(0,j-10):j+12].max(),.02);O_.append(int(r>.22)+int(r>.6))
json.dump(O_,open(H+'ogiz.json','w'))
# ---- MUSIQA: tinch dunyo -> jirkanch -> tinch -> jang
TT=q('BORONO',.4)                                   # nom chiqish lahzasi = musiqaning oxirgi zarbasi (25.72)
def lp(x,f):return sosfilt(butter(2,f/(SR/2),output='sos'),x,axis=0)
md=norm(load('mus_dunyo'),-21);mj=norm(load('mus_jirkanch'),-20);mb=norm(load('mus_jang'),-16.5);cut=lambda x,a,d:x[int(a*SR):int((a+d)*SR)]
o=q('Osmon yorildi');put('mus',fade(cut(md,.4,o+.2),.3,.5),0,1,.1)
L_=q('Tetis ustida')-o-.3;p=cut(mj,0,min(L_,19.4));put('mus',fade(p,.6,.5),o+.3,1.,.1)
if L_>19.2:put('mus',fade(cut(mj,19.4-(L_-18.4),L_-18.4+.3),1.,.35),o+.3+18.4,1.)
b=q('Birinchi qon',.5);o=q('Tetis ustida');put('mus',fade(cut(md,4.5,b-o),.5,.03),o,.75,.15)
t0=TT-25.72;o1=q('Otaning ko\'zi');o2=q("O'q yomg'iri",.0);x=cut(mb,o1-t0,o2-o1);k=np.linspace(0,1,len(x))[:,None]**1.5;put('mus',fade(lp(x,260)*(1-k)*1.3+lp(x,2600)*k*.75,.4,.03),o1,.8)
kt=q('Kamon tortiladi');put('mus',fade(cut(mb,o2-t0,kt-o2+.1),.01,.12),o2,1.)
x=cut(mb,kt-t0,TT-.45-kt);put('mus',fade(lp(x,170),.1,.05),kt,.55)
put('mus',fade(mb[int(25.72*SR):],.002,.6),TT,.9,.4)
# ---- TOVUSHLAR
def fx(n,at,db,wet=.1,a=0,d=None,fa=.01,fb=.08,af=None):put('sfx',fade(norm(load(n,af,a,d),db),fa,fb),at,1,wet)
P=lambda x,at,v=1.,wet=.2,pan=0:put('sfx',x,at,v*.32,wet,pan)
sp=lambda k,s:q(k,s-next(c[1] for c in F.C if c[0]==k))        # kadr ichidagi vaqt -> film vaqti
for a in(.15,1.05,1.95):P(heart(),a,.8)
P(rumble(3.6),0,.5);fx('kamon',q('Ip',-.3),-24,.05,.2,1.5)
fx('vodiy',q('Yosh dunyo'),-30,.05,0,6,.3,.4);P(whoosh(1.2,300,1200),q('Yosh dunyo',-.3),.35);fx('otlar',q("Qorli cho'qqilar",-.2),-30,.1,1.2,1.7,.2,.4)
P(rumble(2.4),q('Tushgan yulduz'),.7);fx('osmon',q('Osmon yorildi',-.03),-17,.25,0,3.6,.002,.8);P(boom(),q('Osmon yorildi'),.9,.4)
P(boom(),sp('Oyoq',.75),.8,.5);P(boom(30,3),sp('Oyoq',.75),.6,.3);fx('jirkanch_lashkar',sp('Oyoq',.75),-27,.3,.2,1.8,.05,.5)
fx('qilich',sp('Chodir matosida',1.93),-15,.25);fx('dengiz',q('Qizil suv'),-27,.1,0,2.6,.2,.3)
P(wind(2.6,220,700,.3),q("Bo'sh chodirlar"),.45,.2,-.3)
fx('jirkanch_lashkar',q('Qabila qabilaga',-.1),-21,.15,.2,2.8,.1,.5);fx('jang_shovqin',q('Qabila qabilaga'),-22,.1,0,2.5,.1,.2);fx('qilich',sp('Qabila qabilaga',2.14),-15,.15)
fx('osmon',q("Zug'um"),-25,.1,1.5,2.3,.1,.8);P(boom(38,2.6),q("Zug'um",2.95),.6,.4);fx('jirkanch_lashkar',q("Zug'um",3.),-25,.3,.2,2.2,.3,.8)
for i in range(3):fx('bolga',q('Yuz yil',.15+i*.62),-22+i,.35)
P(growl(1.7),q("Uch ko'z"),.45,.4);P(drum(),q("Uch ko'z",.25),.8,.5);P(drum(),q("Uch ko'z",.95),.9,.5)
fx('jirkanch_lashkar',q('Millionlar',1.),-18,.3,.2,2.,.25,.3)
fx('bolga',q("Bolg'a"),-14,.3);[P(boom(44,1.4),q(k),1.,.3) for k in("Bolg'a",'Yelkan','Tumshuq')];P(whoosh(.35,300,900),q('Yelkan',-.12),.8);fx('dengiz',q('Tumshuq'),-22,.1,1.,3.6,.02,1.2)
fx('vodiy',q('Birinchi saboq'),-28,.05,0,3.2,.3,.05);fx('kamon',q('Birinchi saboq',.9),-27,.05,.2,2.);P(twang(),q("O'q uchdi",-.02),.9);fx('oqlar',q("O'q uchdi",-1.05),-21,.1,0,1.7)
fx('dengiz',q("Bola ko'rmayapti"),-25,.1,1.,2.,.2,.05);P(rumble(1.7),q("Bola ko'rmayapti"),1.1)
h=sp('Birinchi qon',1.1);fx('qilich',h-.18,-13,.2);P(boom(),h,1.1,.5);fx('olov',q('Birinchi qon'),-24,.1,.3,1.7);P(rumble(2.,0),h,.5)
[P(heart(),q("Otaning ko'zi",a),1.) for a in(.05,.6)];P(wind(1.2,200,800),q("Otaning ko'zi"),.4)
fx('boron_lashkar',q('Sanoqsiz'),-25,.2,0,4.,.4,.4);fx('boron_lashkar',q("Podshoh so'zi",1.2),-17,.3,1.2,2.6,.15,.8);P(whoosh(1.4,200,2600),q("O'q yomg'iri",-1.35),.7)
fx('oqlar',q("O'q yomg'iri",-.75),-13,.2);P(boom(),q("O'q yomg'iri",.39),.6,.3)
fx('oq_tegdi',sp('Tegdi',.45)-.42,-12,.15);j0=q('Tegdi');fx('jang_shovqin',j0,-19,.1,0,kt-j0+.15,.2,.2);P(boom(50,1.4),sp('Tegdi',.45),.9)
fx('otlar',q('Otliqlar',-1.7),-15,.1,0,4.,.1,.3);P(whoosh(.8,300,1500),q("Qush ko'zi",-.2),.5)
for k,s in(('Bosh',.9),("Qo'l",.95)):fx('qilich',sp(k,s)-.18,-11,.2);P(boom(50,1.6),sp(k,s),1.,.3)
fx('jirkanch_lashkar',q("Qo'l",.55),-21,.2,.4,1.2,.05,.3)
fx('kamon',kt,-20,.05,.2,2.6);[P(heart(),kt+a,1.2) for a in(.1,.95,1.75,2.45)];P(rumble(2.7),kt,.7)
P(twang(),q("O'q bizga",-.02),1.4,.2);fx('oqlar',q("O'q bizga",-1.1),-13,.1,0,1.65,.01,.05)
P(boom(38,3.4),TT,1.1,.5);P(bell(131,3.2),TT+.05,.35,.8)
# ---- MIKS
ir=np.stack([bp(no(2.2)*np.exp(-t(2.2)*2.8),160,4500) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));WET=np.stack([fftconvolve(WET[:,c],ir[:,c])[:N] for c in(0,1)],1)
v=np.abs(BUS['ovoz']).max(1);h=SR//100;e=np.array([v[i:i+h].max() for i in range(0,N,h)]);g_=(e>.03).astype(float);k=np.ones(25)/25;g_=np.convolve(np.convolve(np.r_[g_,0,0],k,'same')*1.6,np.ones(9)/9,'same').clip(0,1);duck=np.interp(np.arange(N)/h,np.arange(len(g_)),g_)[:,None]
M=BUS['ovoz']*1.45+BUS['mus']*(1-.62*duck)+BUS['sfx']*(1-.60*duck)+WET*.8*(1-.3*duck)
def mute(a,b,r=.02):i,j,r=int(a*SR),int(b*SR),int(r*SR);M[i:i+r]*=np.linspace(1,0,r)[:,None];M[i+r:j]=0
mute(q('BORONO',.02),TT-.005);M[-SR//3:]*=np.linspace(1,0,SR//3)[:,None]
def db(x):return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
for a,b,tx in SUBS:i,j=int(a*SR),int(b*SR);r=BUS['mus'][i:j]*(1-.62*duck[i:j])+BUS['sfx'][i:j]*(1-.60*duck[i:j]);print(f'{a:6.2f} nutq {db(BUS["ovoz"][i:j]):.0f} fon {db(r):.0f}  farq {db(BUS['ovoz'][i:j]*1.35)-db(r):+.0f}  {tx}')
from scipy.io import wavfile;wavfile.write(F.TMP+'/raw.wav',SR,(M*.5).astype(np.float32))
L="loudnorm=I=-14:TP=-1.5:LRA=11"
r=subprocess.run(['ffmpeg','-hide_banner','-i',F.TMP+'/raw.wav','-af','acompressor=threshold=0.25:ratio=2.5:attack=12:release=180,'+L+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):r.rindex('}')+1])
subprocess.run(['ffmpeg','-v','error','-y','-i',F.TMP+'/raw.wav','-af',f"acompressor=threshold=0.25:ratio=2.5:attack=12:release=180,volume={-14-float(m['input_i'])}dB,alimiter=limit=0.80:level=0:attack=3:release=60",'-ar','48000','-c:a','pcm_s16le',F.TMP+'/mix.wav'],check=True)
print(subprocess.run(['ffmpeg','-hide_banner','-i',F.TMP+'/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-420:])
