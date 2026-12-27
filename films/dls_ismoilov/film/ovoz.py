# Ovoz -> tovushlar (fonema) -> lab shakllari. Natija: film/data.js, ovoz/nutq.wav
import json,subprocess,numpy as np,re,pocketsphinx as ps,wave,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(R)
SR=48000;FPS=30
SPD=1.08
def load(f,sr):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'atempo={SPD}','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.int16).astype(np.float32)/32768
W={int(k):[[w,a/SPD,b/SPD] for w,a,b in v] for k,v in json.load(open('ovoz/words.json')).items()}
G=[("o‘",'O'),("g‘",'G'),('sh','S'),('ch','C'),('ng','N')]
def g2p(w):
    w=re.sub(r"[^a-z‘]","",w.lower().replace('jekson','jekson'));o=[];i=0
    while i<len(w):
        for a,b in G:
            if w.startswith(a,i): o.append(b);i+=len(a);break
        else: o.append(w[i]);i+=1
    return [c for c in o if c!='‘']
PH=dict(a='AE',b='B',d='D',e='EH',f='F',g='G',h='HH',i='IH',j='JH',k='K',l='L',m='M',n='N',o='AO',p='P',q='K',r='R',s='S',t='T',u='UW',v='V',x='HH',y='Y',z='Z',O='UH',G='G',S='SH',C='CH',N='NG')
cfg=ps.Config(lm=None,samprate=16000,beam=1e-120,pbeam=1e-120,wbeam=1e-80,loglevel='FATAL')
dec=ps.Decoder(cfg);added=set();fall=0
def align(seg,ph):
    n='_'.join(ph)
    if n not in added: dec.add_word(n,' '.join(PH[c] for c in ph),True);added.add(n)
    pcm=(np.clip(seg*1.4,-1,1)*32767).astype(np.int16).tobytes()
    dec.set_align_text(n);dec.start_utt();dec.process_raw(pcm,full_utt=True);dec.end_utt()
    dec.set_alignment();dec.start_utt();dec.process_raw(pcm,full_utt=True);dec.end_utt()
    for w in dec.get_alignment():
        if w.name==n: return [(p.start/100,(p.start+p.duration)/100) for p in w]
PHON={}
for k in W:
    x=load(f'ovoz/{k:02d}.mp3',16000);out=[]
    for w,a,b in W[k]:
        if w.startswith('['): out.append(('*',a,b) if 'laugh' in w else ('_',a,b));continue
        ph=g2p(w);a0=max(0,a-.05);seg=x[int(a0*16000):int((b+.06)*16000)];r=None
        try: r=align(seg,ph)
        except Exception as e: pass
        if not r or len(r)!=len(ph):
            fall+=1;v=np.array([1.6 if c in 'aeiouO' else .8 for c in ph]);c=np.r_[0,np.cumsum(v)/v.sum()]*(b-a)+.05;r=list(zip(c[:-1],c[1:]))
        out+= [(c,a0+s,a0+e) for c,(s,e) in zip(ph,r)]
    PHON[k]=out
print('zaxira usul:',fall,'so‘z',sum(len(v) for v in W.values()))
# sahna = (bo'lak, birinchi so'z tartibi, oldidan jimlik, keyin jimlik)
CUT=json.load(open('film/cut.json'))
MAXGAP=.30;tl=[];shots=[];T=0
buf=np.zeros(int(200*SR),np.float32)
def span(k,i0,i1):  # so'zlarni jimligini qisqartirib joylash
    global T;x=load(f'ovoz/{k:02d}.mp3',SR);ws=W[k][i0:i1];ws=[w for w in ws if not(w[0].startswith('[') and 'laugh' not in w[0])]
    # jim joylar energiya bo'yicha: bo'lak oxirgi so'zlari orasidagi pauzani qisqartirish
    res=[];g0=None
    for j,(w,a,b) in enumerate(ws):
        if g0 and a-g0[1]<=MAXGAP: g0[1]=b;g0[2].append(w)
        else:
            if g0: res.append(g0)
            g0=[a,b,[w]]
    res.append(g0);words=[]
    for q,(a,b,_) in enumerate(res):
        prev=W[k][i0-1][2] if i0 and q==0 else (res[q-1][1] if q else 0);nx=res[q+1][0] if q+1<len(res) else (W[k][i1][1] if i1<len(W[k]) else len(x)/SR)
        pa=min(.12,max(.0,(a-prev)/2));pb=min(.22,max(0.0,(nx-b)/2)) if q+1<len(res) or i1<len(W[k]) else min(.35,len(x)/SR-b)
        s=x[int((a-pa)*SR):int((b+pb)*SR)].copy();f=int(.008*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
        p=int(T*SR);buf[p:p+len(s)]+=s;off=T-(a-pa)
        for w,wa,wb in ws:
            if a-1e-6<=wa<=b: words.append([w,round(wa+off,3),round(wb+off,3)])
        for c,pa_,pb_ in PHON[k]:
            if a-.06<=(pa_+pb_)/2<=b+.06: tl.append((c,pa_+off,pb_+off,k))
        T+=len(s)/SR
    return words
for n,(k,i0,i1,pre,post) in enumerate(CUT):
    st=T;T+=pre;w=span(k,i0,i1);T+=post;shots.append(dict(n=n+1,k=k,s=round(st,3),w=w))
N=int(np.ceil(T*FPS));
for i,s in enumerate(shots): s['s']=round(s['s']*FPS);
for i,s in enumerate(shots): s['e']=shots[i+1]['s'] if i+1<len(shots) else N
buf=buf[:int(N/FPS*SR)]
# ---- LAB: w=kenglik h=ochilish r=dumaloq te=tish tg=til fv=pastki lab tish ostida pr=lab qisilgan
V={'a':(43,40,.08,.8,.35,0,0),'e':(46,26,0,1,.4,0,0),'i':(48,15,0,1,.3,0,0),'y':(47,13,0,1,.4,0,0),'o':(33,38,.55,.35,.3,0,0),'O':(25,26,.9,.1,.2,0,0),'u':(20,16,1,.0,.1,0,0),
 'm':(38,0,0,0,0,0,1),'b':(37,0,0,0,0,0,1),'p':(36,0,0,0,0,0,1),'f':(40,9,0,1,0,1,0),'v':(39,9,0,1,0,1,0),
 's':(45,9,0,1,0,0,0),'z':(45,10,0,1,.1,0,0),'t':(42,12,0,1,.6,0,0),'d':(42,13,0,1,.6,0,0),'n':(42,13,0,.9,.7,0,0),'l':(41,20,0,.8,1,0,0),'r':(40,16,.12,.8,.6,0,0),
 'S':(29,17,.65,.9,.1,0,0),'C':(29,17,.65,.9,.1,0,0),'j':(30,17,.6,.9,.2,0,0),'k':(41,19,0,.7,.2,0,0),'g':(41,18,0,.7,.2,0,0),'q':(39,22,.1,.6,.2,0,0),'x':(41,21,0,.6,.2,0,0),'h':(41,21,0,.6,.2,0,0),'G':(39,20,.1,.6,.2,0,0),'N':(41,16,0,.7,.4,0,0)}
VOW=set('aeiouO');n4=4;NT=N*n4;tt=(np.arange(NT)+.5)/(FPS*n4)
num=np.zeros((NT,7));den=np.full(NT,.02);num+=np.array((38,0,0,0,0,0,0))*.02
# baland-pastlik: baqirsa og'iz kattaroq
hop=SR//(FPS*n4);e=np.sqrt(np.array([np.mean(buf[max(0,i*hop-hop*2):i*hop+hop*3]**2) for i in range(NT)])+1e-9);ref=np.percentile(e[e>.01],80)
L=0.035 # lab tovushdan sal oldin tayyor bo'ladi
hard=[]
for c,a,b,k in tl:
    if c=='_':continue
    if c=='*':
        m=(tt>a)&(tt<b);num[m]+=np.array((48,24,0,1,.3,0,0))*3;den[m]+=3;num[m,1]+=9*np.sin(tt[m]*2*np.pi*5.5)*3;continue
    v=np.array(V[c],float);d=b-a
    if c in VOW:
        i=int((a+b)/2*FPS*n4);g=np.clip(e[min(i,NT-1)]/ref,.55,1.35);v[1]*=g**.75
        if d>.16:v[1]*=1.08
    A,B=a-L,b-L*.6;edge=.055 if c in VOW else .04
    u=np.clip((tt-(A-edge))/(2*edge),0,1)*np.clip(((B+edge)-tt)/(2*edge),0,1);u=u*u*(3-2*u)
    pw={'m':9,'b':9,'p':9,'f':6,'v':5,'S':2.5,'C':2.5,'j':2.2,'u':2.4,'O':2.2,'o':1.9}.get(c,1.6 if c in VOW else .8)
    num+=u[:,None]*v*pw;den+=u*pw
    if c in 'mbp':hard.append((A+B)/2)
M=num/den[:,None];ker=np.hanning(9);ker/=ker.sum()
M=np.stack([np.convolve(np.pad(M[:,q],4,'edge'),ker,'valid') for q in range(7)],1)
F=M.reshape(N,n4,7).mean(1)
for h in hard:  # m b p: kamida bitta kadr to'liq yopiq
    i=min(N-1,max(0,int(h*FPS)));F[i,1]=0;F[i,6]=1;F[i,2]=0
ee=e.reshape(N,n4).mean(1)/ref
F=np.c_[F,np.convolve(ee,np.ones(3)/3,'same')]
json.dump([[round(float(z),2) for z in r] for r in F],open('film/labs.json','w'))
open('film/data.js','w').write('const FPS=%d,NF=%d,SH=%s,LAB=%s;'%(FPS,N,json.dumps(shots,ensure_ascii=False),json.dumps([[round(float(z),2) for z in r] for r in F],separators=(',',':'))))
w=wave.open('ovoz/nutq.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(buf,-1,1)*32767).astype(np.int16).tobytes());w.close()
print('uzunlik',N/FPS,'kadr',N);print([(s['n'],round((s['e']-s['s'])/FPS,1)) for s in shots])
json.dump(shots,open('film/shots.json','w'),ensure_ascii=False)
