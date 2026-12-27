# Ovoz + tovush effektlari (Drive 01_SFX) + tabiiy fon. Musiqa yo'q.
import json,re,subprocess,numpy as np
SR=48000
S=json.loads(re.search(r'SH=(\[.*?\]),LAB=',open('film/data.js').read(),re.S).group(1))
def load(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).astype(np.float64).copy()
C={}
def sf(n):
    if n not in C:
        x=load(f'sfx/{n}.mp3');x/=np.abs(x).max()+1e-9;e=np.convolve(np.abs(x).mean(1),np.ones(480)/480,'same');C[n]=(x,int(e.argmax()) if n not in('kassa','yaltir','chiq','baraban','havo','foto','tugma','fokus') else 0)
    return C[n]
N=int(S[-1]['e']/30*SR);V=load('ovoz/nutq.wav')[:N];V=np.pad(V,((0,N-len(V)),(0,0)));F=np.zeros((N,2));B=np.zeros((N,2))
def ev(shot,t,n,g=.5,pan=0,rate=1):
    x,pk=sf(n)
    if rate!=1:
        i=np.arange(0,len(x)-1,rate);x=np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1);pk=int(pk/rate)
    a=int((S[shot-1]['s']/30+t)*SR)-pk;o=max(0,-a);a=max(a,0);x=x[o:][:N-a]*g;F[a:a+len(x)]+=x*np.array([1-max(0,pan),1+min(0,pan)])
def w(shot,x,n=1): return [q[1] for q in S[shot-1]['w'] if q[0]==x][n-1]-S[shot-1]['s']/30
def D(s): return (S[s-1]['e']-S[s-1]['s'])/30
def bed(f,a,b,g,fade=.5):
    a,b=int(a*SR),int(b*SR);x=load(f);x/=np.sqrt((x**2).mean())+1e-9;m=b-a;f_=int(.4*SR);L=[x];y=x
    while len(y)<m:
        z=x.copy();r=np.linspace(0,1,f_)[:,None];y=np.concatenate([y[:-f_],y[-f_:]*(1-r)+z[:f_]*r,z[f_:]])
    y=y[:m]*g;k=min(int(fade*SR),m//2);y[:k]*=np.linspace(0,1,k)[:,None];y[-k:]*=np.linspace(1,0,k)[:,None];B[a:b]+=y
# o'tishlar
for s,n,g in[(2,'vush',.34),(3,'kotar',.36),(4,'crash',.4),(5,'svish',.35),(7,'vush',.35),(8,'svish2',.35),(9,'zarba',.35),(10,'shox',.4),(13,'svish',.3),(14,'svish2',.3),(16,'shox',.35),(17,'svish',.3),(18,'iliq',.4),(19,'shox',.35),(20,'svish2',.3),(21,'vush',.3),(22,'svish',.3),(23,'shox',.3),(25,'crash',.36),(26,'iliq',.4),(27,'havo',.3),(28,'vush',.34)]: ev(s,0,n,g)
ev(1,.25,'svish',.3);ev(1,w(1,'Tojikiston'),'pop',.28);ev(1,w(1,'Bilolbek'),'pop',.34)
ev(2,.25,'foto',.42);ev(2,w(2,'O‘zbekistondagi'),'pop',.3);ev(2,w(2,'eng'),'shisha',.3)
ev(3,.4,'yaltir',.34);ev(3,w(3,'dunyodagi'),'iliq',.34)
ev(4,.55,'portlash',.5);ev(4,w(4,'men'),'dum',.36);ev(4,w(4,'De-El-Es'),'dum',.4)
ev(5,w(5,'Sizon'),'yaltir',.32);r=w(5,'Rafinyani');ev(5,r,'svish2',.32);ev(5,r+.35,'ping',.26)
n=w(6,'Nima');ev(6,.12,'pop',.3);ev(6,n+.2,'gup',.6);ev(6,n+.45,'vush',.45)
for t in(0,.75,1.5): ev(7,t+.1,'kassa',.34,(-.4,.4,0)[int(t/.75)])
ev(8,.3,'ping',.24);ev(8,w(8,'muxlisingizman.'),'pufak',.3);ev(8,w(8,'Keling,'),'ping',.2)
ev(9,w(9,'boshlaymiz!'),'bas',.4)
k=w(10,'o‘yin')+.1;ev(10,k,'gup',.75);ev(10,k+.12,'svish',.3);ev(10,w(10,'boshlandi!'),'zarba',.4)
h=w(11,'gol');ev(11,h-.45,'kotar',.3);ev(11,h,'gup',.85);ev(11,h+.36,'portlash',.55);ev(11,h+.5,'yaltir',.26);ev(11,h+1.05,'gup',.3)
ev(12,.1,'qosh',.6)
ev(13,w(13,'Abduqodir'),'pop',.36);ev(13,w(13,'bosh'),'shisha',.32)
b=w(14,'Bo‘ldi,')-.15;ev(14,1.0,'chiq',.22);ev(14,b,'svish2',.35);ev(14,w(14,'chunki')+.1,'pop',.25);ev(14,w(14,'vaqt'),'ping',.3)
ev(15,w(15,'yumib,'),'tush',.32);ev(15,w(15,'ochadi...')+.55,'riser',.4)
ev(16,.15,'zarba',.42);a=w(16,'kirib')+.1;ev(16,a,'portlash',.55);ev(16,a-.35,'vush',.32);x=w(16,'Ismoilov')-.1;ev(16,x,'havo',.3);ev(16,x+.55,'gup',.5);ev(16,w(16,'Krishtianu')+.1,'pop',.38);g=w(16,'gol');ev(16,g-.1,'riser',.3);ev(16,g,'gup',.95);ev(16,g,'zarba',.4);ev(16,g+.25,'vush',.4)
h=w(17,'kilometr!')+.25;ev(17,h-.05,'osish',.24);ev(17,h,'portlash',.7);ev(17,w(17,'Dahshat!')-.05,'qosh',.42);ev(17,w(17,'faqat'),'pop',.28)
ev(18,.4,'yaltir',.32)
i=w(19,'Ismoilov')-.1;ev(19,.45,'gup',.5);ev(19,w(19,'himoyaga'),'dum',.36)
q=i
while q<D(19)-.1:
    ev(19,q,'gup',.36,-.3);q+=.46
    if q<D(19): ev(19,q,'dum',.38,.3)
    q+=.46
ev(19,w(19,'olmaydi!'),'bas',.36)
ev(20,w(20,'Yangi'),'yaltir',.34);ev(20,w(20,'sovg‘a')-.2,'pufak',.36);ev(20,w(20,'qaror')+.05,'katta',.3);ev(20,w(20,'qaror')+.1,'yaltir',.36)
ev(21,w(21,'Lionel'),'pop',.36);ev(21,w(21,'pas'),'gup',.7);ev(21,w(21,'pas')+.2,'svish',.32);e=w(21,'Messi')-.1;ev(21,e,'svish2',.32);g=w(21,'gol')-.12;ev(21,g-.1,'riser',.3);ev(21,g,'gup',.95);ev(21,g+.44,'portlash',.6);ev(21,g+.95,'pufak',.36);ev(21,g+.6,'yaltir',.26)
a=w(22,'Ammo')-.12;ev(22,.3,'tush',.34);ev(22,a,'shox',.3);ev(22,w(22,'pas'),'gup',.45);ev(22,w(22,'Nikolas')+.1,'pop',.34);n=w(22,'Bilolbek',2)-.1;ev(22,n+.15,'pufak',.4);ev(22,w(22,'gol'),'ping',.26)
a=w(23,'aldab');ev(23,a+.1,'vush',.42);ev(23,a+.42,'gup',.55);ev(23,w(23,'o‘tadi...')+.2,'pop',.4)
k=w(24,'to‘pni')-.1;ev(24,k,'gup',1);ev(24,k,'zarba',.4);ev(24,k+.35,'kotar',.5);dd=(D(24)-k-.28)*.62+k+.28;ev(24,dd,'shisha',.5);ev(24,dd,'dum',.4)
ev(25,w(25,'Ay')-.05,'bas',.36);ev(25,w(25,'Jekson!'),'katta',.45)
ev(26,w(26,'uch'),'zarba',.42);
for t in(.6,1.9,3.0,4.6): ev(26,t,'yaltir',.2,(-.5,.5)[int(t*10)%2])
o=w(27,'orzularidan')+.25;ev(27,w(27,'Aksincha,'),'ping',.22);ev(27,o,'foto',.0);ev(27,o,'gup',.7);ev(27,o+.05,'yaltir',.4);ev(27,o+.15,'iliq',.36)
ev(28,.5,'pop',.26);ev(28,w(28,'Instagram')-.1,'pop',.36);ev(28,w(28,'obuna'),'tugma',.6);ev(28,w(28,'Telegram')-.1,'pop',.36);ev(28,w(28,'qo‘shiling!'),'tugma',.6);ev(28,D(28)-1.15,'katta',.3)
# tabiiy fon
T=lambda s:S[s-1]['s']/30
A='../../audio/sfx/'
for x0,x1 in[(10,11),(13,13),(16,16),(19,21),(23,24),(26,26)]:
    bed(A+'host.mp3',T(x0),S[x1-1]['e']/30,.028);bed(A+'wind.mp3',T(x0),S[x1-1]['e']/30,.014)
bed(A+'heart.mp3',T(15)+.3,S[14]['e']/30,.09);bed(A+'heart.mp3',T(22)+w(22,'Bilolbek',2),S[21]['e']/30,.05);bed(A+'wind.mp3',T(27),S[26]['e']/30,.016)
for s,p,q in[(11,0,w(11,'gol')-.6),(21,w(21,'Messi'),w(21,'gol')-.4),(22,w(22,'Ammo'),w(22,'Bilolbek',2)-.1),(23,0,D(23))]: bed(A+'steps.mp3',T(s)+p,T(s)+q,.03,.1)
# nutq ostida pasaytirish
env=np.abs(V).mean(1);k=int(.05*SR);e=np.sqrt(np.convolve(env**2,np.ones(k)/k,'same'));e=np.convolve(np.minimum(1,e/.05),np.ones(int(.12*SR))/int(.12*SR),'same')[:,None]
vr=np.sqrt((V[np.abs(V).max(1)>.02]**2).mean());V*=.16/vr
M=V+F*.42*(1-.42*e)+B*(1-.35*e);M[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]
print('peak',np.abs(M).max(),'nutq',np.sqrt((V**2).mean()),'effekt',np.sqrt((F**2).mean())*.42)
M.astype(np.float32).tofile('/tmp/m.f32')
q=['ffmpeg','-v','info','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','/tmp/m.f32','-af']
r=subprocess.run(q+['acompressor=threshold=-14dB:ratio=2.2:attack=4:release=90,loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
subprocess.run(q+[f"acompressor=threshold=-14dB:ratio=2.2:attack=4:release=90,loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}",'-ar',str(SR),'ovoz/miks.wav'],check=True,capture_output=True)
r=subprocess.run(['ffmpeg','-i','ovoz/miks.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(r[r.rindex('Summary'):])
