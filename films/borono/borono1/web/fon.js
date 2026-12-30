// ORQA JANG: hammasi avvaldan tayyorlanadi (jangchilar kadrlarga chizib olinadi, janglar uzun aylanma qilib hisoblanadi). O'yin paytida faqat tayyor rasm qo'yiladi.
const HQ=c=>{c.imageSmoothingEnabled=true;c.imageSmoothingQuality='medium'};
const mkC=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.ceil(w));c.height=Math.max(1,Math.ceil(h));const x=c.getContext('2d');HQ(x);return[c,x]};
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const BG={k:1,cb:{},tr:[],lv:-1};
// orqadagilar xira ko'rinmasin: havo pardasi yupqa
const ochiq=(c,m)=>c.replace(/[\d.]+\)$/,a=>(parseFloat(a)*m).toFixed(3)+')');
const QC=['#24507f','#a83238','#3f7a44','#6a4a94'];
// ---- jangchining 30 kadri: yurish 0-7, turish 8-11, zarba 12-21, yara 22, yiqilish 23-29
const BX=[[-430,-920,980,980],[-780,-660,1220,880]];
function bakeF(who,o,s,flip,tint){
  const k=BG.k,z=BX.map(b=>[Math.ceil(b[2]*s*k)+2,Math.ceil(b[3]*s*k)+2]),W=Math.max(z[0][0]*8,z[1][0]*7),[c,x]=mkC(W,z[0][1]*3+z[1][1]),R=[],a=new Actor(who,0,0,1,1,o);a.rig.p.sh=[118,-170];
  const shot=(i,b)=>{const n=b?i-23:i,X_=b?n*z[1][0]:(n%8)*z[0][0],Y=b?z[0][1]*3:(n>>3)*z[0][1],B=BX[b];x.setTransform(1,0,0,1,0,0);x.save();x.beginPath();x.rect(X_,Y,z[b][0],z[b][1]);x.clip();
    const ox=flip>0?-B[0]:B[0]+B[2];x.setTransform(s*k*flip,0,0,s*k,X_+1+ox*s*k,Y+1-B[1]*s*k);a.draw(x,b);x.restore();R[i]=[X_,Y,z[b][0],z[b][1],-(1/k+ox*s),B[1]*s-1/k,z[b][0]/k,z[b][1]/k]};
  const set=(T,at)=>{a.pose(T,1);a.atk=at?.3:-1;a.rig.p.sh=[118,-170];a.sync(0)};
  for(let i=0;i<8;i++){a.ph=i/8*TAU;set(a.walk({S:60,L:36,b:12,lean:8}));shot(i,0)}
  for(let i=0;i<4;i++){const q=Math.sin(i/4*TAU);set({bob:q*3,lean:3+q*2,fl:[-34,0],fr:[34,0],R:[146,-46+8*q]});shot(8+i,0)}
  for(let i=0;i<10;i++){set(a.atkPose((i+.5)/10),1);shot(12+i,0)}
  const wn=n=>{const w=mkWound('cut',rnd(-50,50),-a.rig.c.shy+30+n*70,rnd(-.8,.8),1.1);w.part='body';w.t=1.4;a.rig.w.push(w)};
  wn(0);a.hurt=1;set({lean:-16,head:-8,R:[110,-120],L:[-130,-40],fl:[-40,0],fr:[20,-10]});shot(22,0);wn(1);a.rig.weapon=null;a.rig.shield=null;a.fall('back');let n=0,t=0;for(const e of[.06,.14,.22,.3,.4,.55,1]){while(t<e){a.ragdoll(1/60);t+=1/60}a.sync(0);shot(23+n++,1)}
  if(tint){x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-atop';x.fillStyle=tint;x.fillRect(0,0,c.width,c.height)}
  return{c,R}}
// ---- juftlik jangi: urug'dan hisoblangan uzun aylanma. Har juftlikning uzunligi boshqa, shuning uchun manzara qaytarilmaydi
const HZ=20;
function track(seed,T,gap,hpk=1){const r=rng(seed),N=Math.round(T*HZ),tr={N,f:[],x:[],a:[],c:[],ev:new Int16Array(N).fill(-1),E:[]},dt=1/HZ,A=[0,1].map(o=>({o,sg:o?1:-1,st:'off',t:r()*2.5,x:0,hp:1,c:0,ph:0}));
  for(let o=0;o<2;o++){tr.f.push(new Uint8Array(N));tr.x.push(new Float32Array(N));tr.a.push(new Float32Array(N));tr.c.push(new Uint8Array(N))}
  let next=1;for(let i=0;i<N;i++){const t=i*dt,end=t>T-9,cx=190*Math.sin(t/T*TAU*2)+90*Math.sin(t/T*TAU*5);
    for(const a of A){const e=A[1-a.o],home=cx+a.sg*gap/2;a.t-=dt;let f=0,al=1;
      if(a.st==='off'){al=0;if(a.t<=0&&t<T-16){a.st='on';a.x=cx+a.sg*(1500+r()*500);a.hp=hpk*(2+Math.floor(r()*4));a.c=Math.floor(r()*3)}}
      if(a.st==='on'){let g=home;if(end&&(e.st!=='on'||t>T-5))g=cx+a.sg*2600;const d=g-a.x,v=(end&&g!==home?560:a.back>0?330:600)*dt;
        if(Math.abs(d)>12){const m=Math.sign(d)*Math.min(Math.abs(d),v);a.x+=m;a.ph+=m*-a.sg/240;f=((Math.floor(a.ph*8)%8)+8)%8}else f=8+Math.floor(t*4+a.o*2)%4;if(end&&g!==home)al=Math.min(1,Math.max(0,1-(Math.abs(a.x-cx)-1200)/900));a.near=Math.abs(home-a.x)<40}
      else if(a.st==='atk'){const k=1-a.t/.8;f=12+Math.min(9,Math.max(0,Math.floor(k*10)));if(!a.done&&k>.5){a.done=1;if(e.st==='on'||e.st==='atk'){const q=r();if(q<.4){tr.E.push({i,k:'s',x:(a.x+e.x)/2,y:-330});tr.ev[i]=tr.E.length-1;e.x+=e.sg*30}else if(q<.55){e.x+=e.sg*150}else{e.hp--;e.x+=e.sg*70;tr.E.push({i,k:e.o?'g':'r',x:e.x-e.sg*30,y:-300,f:e.sg});tr.ev[i]=tr.E.length-1;if(e.hp<=0){e.st='die';e.t=5}else{e.st='hurt';e.t=.36}}}}if(a.t<=0)a.st='on'}
      else if(a.st==='hurt'){f=22;if(a.t<=0)a.st='on'}
      else if(a.st==='die'){const q=5-a.t;f=23+[.06,.14,.22,.3,.4,.55].filter(v=>q>v).length;a.x+=a.sg*Math.max(0,160*(.5-q))*dt*2;al=Math.min(1,a.t/1.1);if(a.t<=0){a.st='off';a.t=.4+r()*2.6;al=0}}
      if(t>T-.6)al=0;tr.f[a.o][i]=f;tr.x[a.o][i]=a.x;tr.a[a.o][i]=Math.max(0,al);tr.c[a.o][i]=a.c}
    next-=dt;if(next<0&&A[0].st==='on'&&A[1].st==='on'&&A[0].near&&A[1].near&&!end){const a=A[r()<.52?0:1];a.st='atk';a.t=.8;a.done=0;next=.9+r()*1.1}}
  let l=-1;for(let i=0;i<N;i++){if(tr.ev[i]>=0)l=tr.ev[i];tr.ev[i]=l}return tr}
function drawTrack(c,d,t){const T=d.tr,q=((t+d.off)*HZ)%T.N,i=q|0,j=(i+1)%T.N,u=q-i,X0=d.x*G.W,s=d.s;
  const o0=T.f[0][i]>22?0:1;for(const o of[o0,1-o0]){const a=T.a[o][i];if(a<=0)continue;const B=(o?d.O:d.B)[T.c[o][i]%(o?d.O:d.B).length],R=B.R[T.f[o][i]];if(!R)continue;const dx=T.x[o][j]-T.x[o][i],x=X0+(T.x[o][i]+(Math.abs(dx)<300?dx*u:0))*s,z=s/d.bs;if(a<1)c.globalAlpha=a;c.drawImage(B.c,R[0],R[1],R[2],R[3],x+R[4]*z,d.y+R[5]*z,R[6]*z,R[7]*z);if(a<1)c.globalAlpha=1}
  const e=T.E[T.ev[i]];if(e){const g=(q-e.i)/HZ;if(g>=0&&g<.42){const S=BG.fx[e.k],n=Math.min(6,g/.06|0),z=s*2.1;c.save();c.translate(X0+e.x*s,d.y+e.y*s);c.scale((e.f||1)*z,z);c.drawImage(S,n*160,0,160,160,-60,-80,160,160);c.restore();if(d.le!==T.ev[i]){d.le=T.ev[i];if(e.k==='s'&&G.phase==='play')play('qilich',.07,1,X0,.5)}}}}
function bakeFx(){BG.fx={};for(const[k,c1,c2]of[['r','#bf1d1f','#5e0a0e'],['g','#3f9a2a','#1d5216'],['s','#fff0a0','#ffb040']]){const[c,x]=mkC(1120,160),r=rng(7);const P=Array.from({length:k==='s'?12:22},()=>[k==='s'?r()*TAU:(r()-.5)*1.5-.35,.3+r()*.9,2.5+r()*5]);
    for(let i=0;i<7;i++){const t=(i+.6)*.06;x.save();x.beginPath();x.rect(i*160,0,160,160);x.clip();x.translate(i*160+60,80);for(const[a,v,q]of P){const d=v*170*t*(k==='s'?1.2:1.5),X_=Math.cos(a)*d,Y=Math.sin(a)*d+(k==='s'?0:260*t*t),z=q*(1-t*1.6);if(z<=0)continue;if(k==='s'){x.strokeStyle=c1;x.lineWidth=z*.6;x.beginPath();x.moveTo(X_,Y);x.lineTo(X_*1.35,Y*1.35);x.stroke()}else{x.fillStyle=c2;x.beginPath();x.arc(X_,Y,z+1.6,0,TAU);x.fill();x.fillStyle=c1;x.beginPath();x.arc(X_,Y,z,0,TAU);x.fill()}}x.restore()}BG.fx[k]=c}
  // olov: 12 kadrlik aylanma
  const[c,x]=mkC(12*130,200);for(let i=0;i<12;i++){x.save();x.beginPath();x.rect(i*130,0,130,200);x.clip();x.translate(i*130+65,196);const f=(n,p)=>Math.sin(i/12*TAU*n+p);for(const[k,col]of[[1,'#e2492a'],[.66,'#ff9a30'],[.36,'#ffe37c']]){const s=.56;smoothPath(x,[[-62*s*k,0],[-84*s*k,-80*s*k],[(-46+f(1,1)*16)*s*k,-170*s*k],[-30*s*k,-130*s*k],[(-6+f(2,2)*16)*s*k,-(290+f(1,0)*26)*s*k],[34*s*k,-140*s*k],[(52+f(2,4)*14)*s*k,-200*s*k],[86*s*k,-80*s*k],[62*s*k,0]]);if(k===1){x.lineWidth=9;x.strokeStyle=INK;x.stroke()}x.fillStyle=col;x.fill()}x.restore()}BG.fl=c}
const flame=(c,x,y,s)=>c.drawImage(BG.fl,((G.t*11+x)|0)%12*130,0,130,200,x-116*s,y-350*s,232*s,357*s);
// ---- uroven foni: bir marta ekran o'lchamida tayyorlanadi
async function fonLoad(i){if(!IM['m'+i])IM['m'+i]=await loadI('m'+i+'.jpg');if(AT.old[i]&&!IM['o'+i])IM['o'+i]=await loadI('o'+i+'.webp')}
function fonSize(){const i=BG.lv,k=view.s*view.d;if(i<0||!IM['m'+i])return;const im=IM['m'+i],w=G.W*k,h=1080*k;[BG.c,BG.x]=mkC(w,h);BG.x.imageSmoothingQuality='high';BG.x.drawImage(im,0,0,im.width*G.W/2400,im.height,0,0,BG.c.width,BG.c.height);const o=AT.old[i];BG.o=null;if(o){const m=IM['o'+i];[BG.o,BG.ox]=mkC(w,o[1]*k);BG.ox.imageSmoothingQuality='high';BG.ox.drawImage(m,0,0,m.width*G.W/2400,m.height,0,0,BG.o.width,BG.o.height)}DC.width=G.W*1.5;DC.height=360}
function fonSet(i){const L=LV[i];BG.lv=i;fonSize();BG.k=Math.min(view.s*view.d,1.6);if(!BG.fx)bakeFx();const t=ochiq(L.tint,.4),P=G.P;
  const sh=['round0','round1'],mk=(w,wp,kd,n,sh_)=>bakeF(w,{weapon:wp,kind:kd,cloth:n,shield:sh_},.19,1,t),ok=(w,wp,kd)=>bakeF(w,{weapon:wp,kind:kd},.19,-1,t),O=L.orq||['jir','jir3','jir2'];
  const B=[mk('askar1','saber','chop',i%4,sh[0]),mk('askar2','spear','stab',(i+1)%4),mk('askar3','saber','chop',(i+2)%4,sh[1])],R=[ok(O[0],'axe','chop'),ok(O[1],'cleaver','chop'),ok(O[2],'spear','stab')],GB=[bakeF('askar1',{weapon:'saber',cloth:1,shield:'round0'},.215,1,t)],GO=[bakeF('jbosh',{weapon:'hammer'},.205,-1,t)];
  const D=(x,y,s,T,n,gap=470,gi)=>({x,y,s,bs:gi?.21:.19,B:gi?GB:B,O:gi?GO:R,tr:track(1000+i*97+n*13,T,gap,gi?3:1),off:n*37.7+i*11});
  BG.mid=[D(.08,690,.13,131,1),D(.36,697,.135,157,2),D(.68,692,.13,113,3),D(.91,698,.135,173,4)];BG.big=[D(.525,664,.21,149,5,640,1)];BG.nea=[D(.43,806,.185,167,6),D(.655,812,.19,127,7),D(.875,805,.185,143,8)];G.P=P.filter(p=>p.l==='main'&&p.k!=='d');
  // uzoq lashkarlar: har qator bitta tayyor tasma
  BG.row=[];const k=BG.k;for(let r=0;r<5;r++)for(const o of[0,1]){const s=.10+r*.013,w=G.W*.5,[c,x]=mkC(w*k,150*k);x.scale(k,k);const st=o?1010*s:950*s,n=Math.ceil(w*(o?.86:.90)/st);for(let j=0;j<n;j++)o?spr(x,'qator.j'+((r+j)%2),w-(j+.4)*st-r*7,140,0,-s,s):spr(x,'qator.b'+Math.min(3,j*4/n|0),(j+.45)*st+r*5,140,0,s);x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-atop';x.fillStyle=ochiq(L.far||t,.45);x.fillRect(0,0,c.width,c.height);BG.row.push({c,o,y:556+r*13,r})}
  {const[c,x]=mkC(2*200*k,150*k);for(const f of[0,1]){x.setTransform(k,0,0,k,(f*200+100)*k,140*k);x.save();x.scale(.15,.15);spr(x,'ot.'+f);x.restore();const a=new Actor('askar1',-2,-28,.13,1,{weapon:'spear',cloth:2});a.pose({R:[180,-30],wa:76,L:[-50,60],lean:10,fl:[20,-20],fr:[40,-30]},1);a.sync(0);a.draw(x,1)}x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-atop';x.fillStyle=t;x.fillRect(0,0,c.width,c.height);BG.rid=c}
  G.cl=[];if(L.cl!==undefined)for(let j=0;j<6;j++)G.cl.push({x:j*520+rnd(-90,90),y:[80,170,260][j%3]+rnd(-20,20),n:Array.isArray(L.cl)?L.cl[j%3]:L.cl,s:[1.15,.85,.6][j%3],v:[15,9,5][j%3],a:L.ca||.7});G.gull=L.gull?[0,1,2,3].map(j=>({x:rnd(G.W),y:rnd(180,330),p:rnd(9)})):[];
  const g=rng(5+i);G.tuft=[];if(L.grass)for(let j=0;j<64;j++)G.tuft.push([g()*G.W,884+g()*190,.7+g()*.7,g()*9]);G.em=Array.from({length:L.amb==='qor'?80:36},()=>[g()*2500,g()*1080,1+g()*2.6,g()*9])}
const puff=(()=>{const[c,x]=mkC(64,64),g=x.createRadialGradient(32,32,2,32,32,32);g.addColorStop(0,'rgba(58,30,50,.75)');g.addColorStop(.6,'rgba(58,30,50,.45)');g.addColorStop(1,'rgba(58,30,50,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return c})();
const soft=(()=>{const[c,x]=mkC(64,64),g=x.createRadialGradient(32,32,2,32,32,32);g.addColorStop(0,'rgba(255,225,180,.55)');g.addColorStop(1,'rgba(255,225,180,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return c})();
const nur=(()=>{const[c,x]=mkC(128,128),g=x.createRadialGradient(64,64,2,64,64,64);g.addColorStop(0,'rgba(255,240,170,.95)');g.addColorStop(.35,'rgba(255,170,60,.55)');g.addColorStop(1,'rgba(255,110,20,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return c})();
function smokeCol(c,x,y,s,n=6){for(let i=0;i<n;i++){const k=((G.t*.11+i/n)%1),r=(34+k*110)*s;c.globalAlpha=(k<.1?k*10:1-k)*.7;c.drawImage(puff,x-k*170*s*(.5+wind())+Math.sin(i*2+G.t)*12*s-r,y-k*330*s-r,r*2,r*2)}c.globalAlpha=1}
function banner(c,x,y,s,col){const w=wind(),t=G.t;c.lineCap='round';c.lineWidth=11*s+4;c.strokeStyle=INK;c.beginPath();c.moveTo(x,y);c.lineTo(x,y-520*s);c.stroke();c.lineWidth=11*s;c.strokeStyle='#6b4320';c.stroke();c.beginPath();const f=i=>Math.sin(t*6-i*1.1+x)*14*s*(.4+w)*i/3;c.moveTo(x+6*s,y-510*s);for(let i=1;i<=6;i++)c.lineTo(x+i*40*s,y-510*s+f(i));for(let i=6;i>=0;i--)c.lineTo(x+(i*40-(i===6?30:0))*s,y-360*s+f(i+.4));c.closePath();c.fillStyle=col;c.fill();c.lineWidth=Math.max(2.5,9*s);c.strokeStyle=INK;c.stroke();c.beginPath();c.arc(x+108*s,y-436*s+f(3),24*s,0,TAU);c.fillStyle='#e2a93f';c.fill()}
function fon(still){const W=G.W,t=G.t,L=LV[BG.lv],k=view.d;
  if(still){X.save();still===2?X.setTransform(1,0,0,1,0,0):asos(1,Math.round(view.ox*k),Math.round(view.oy*k));X.drawImage(BG.c,0,0);X.restore()}else X.drawImage(BG.c,0,0,W,1080);
  for(const q of G.cl){const x=((q.x-t*q.v)%(W+900)+W+900)%(W+900)-450;X.globalAlpha=q.a;spr(X,'bulut.'+q.n,x,q.y,0,q.s)}X.globalAlpha=1;
  if(G.gull.length){X.lineCap='round';X.strokeStyle='#4a2438';X.lineWidth=3.4;X.beginPath();for(const g of G.gull){const x=((g.x-t*30)%(W+100)+W+100)%(W+100)-50,u=Math.sin(t*7+g.p)*9,y=g.y+Math.sin(t*.7+g.p)*14;X.moveTo(x-19,y-u);X.quadraticCurveTo(x-8,y-6-u*.4,x,y);X.quadraticCurveTo(x+8,y-6-u*.4,x+19,y-u)}X.stroke()}
  if(L.suv){X.fillStyle=L.suv;X.globalAlpha=.42;for(let i=0;i<38;i++){const y=472+i*i*.045,l=(18+i*1.4)*(.5+.5*Math.sin(t*1.3+i*2.1)),x=((i*397.3+t*(4+i*.5)*(i%2?1:-1))%(W+100)+W+100)%(W+100)-50;if(l>4)X.fillRect(x,y,l,2.4)}X.globalAlpha=1}
  if(L.kema)[[.47,.24],[.57,.3],[.69,.36],[.82,.42],[.955,.38]].forEach(([x,s],i)=>spr(X,'kema',x*W,506+Math.sin(t*1.1+i)*3.5,Math.sin(t*.8+i*2)*.022,s));
  if(L.kema){smokeCol(X,.835*W,430,.8);flame(X,.815*W,476,.24)}
  for(const r of BG.row)X.drawImage(r.c,r.o?.5*W:0,r.y-140+Math.abs(Math.sin(t*(r.o?4:3)+r.r*1.7))*-4,.5*W,150);for(let j=0;j<4;j++)banner(X,(.04+j*.112)*W,572,.16,QC[j]);
  // yoy va o'qlar: vaqtdan hisoblanadi
  X.strokeStyle='#4a2430';X.lineWidth=2.2;X.beginPath();for(let v=0;v<2;v++){const T=v?6.1:7.7,n=Math.floor(t/T+v*.5),u=(t/T+v*.5-n)*T/1.7,g=(a)=>{const s=Math.sin((n*31+v*7+a)*12.9898)*43758.5453;return s-Math.floor(s)};if(u<1.35)for(let i=0;i<26;i++){const q=u-g(i)*.3;if(q<=0||q>=1)continue;const l=(n+v)%2,x0=(l?.05+g(i+40)*.35:.62+g(i+40)*.33)*W,x1=(l?.6+g(i+80)*.35:.05+g(i+80)*.35)*W,h=105+g(i+120)*60,f=k=>[lerp(x0,x1,k),560-Math.sin(k*Math.PI)*h],a=f(q),b=f(Math.max(0,q-.022));X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1])}}X.stroke();
  drawTrack(X,BG.big[0],t);
  for(let i=0;i<3;i++){const x=((t*250+i*-130)%5600+5600)%5600-200;if(x<W+200){const b=Math.sin((t*2.6+i*.3)*TAU);X.drawImage(BG.rid,b>0?0:200*BG.k,0,200*BG.k,BG.rid.height,x-100,692+i*6-b*4-140,200,150)}}
  banner(X,.5*W,700,.2,QC[1]);for(const d of BG.mid)drawTrack(X,d,t);
  if(BG.o){const o=AT.old[BG.lv];X.drawImage(BG.o,0,o[0],W,o[1])}
  for(const d of BG.nea)drawTrack(X,d,t);
  if(L.olov){flame(X,.55*W,802,.22);flame(X,.96*W,806,.26);smokeCol(X,.55*W,770,.45,5)}
  if(L.grass){const w=wind();X.lineCap='round';X.strokeStyle=L.grass;X.lineWidth=3.2;X.beginPath();for(const[x,y,s,p]of G.tuft){const b=(w*15+Math.sin(t*4+p)*4)*s;for(const k of[-1,0,1]){X.moveTo(x+k*5*s,y);X.quadraticCurveTo(x+k*7*s-b*.3,y-10*s,x+k*10*s-b,y-19*s)}}X.stroke()}}
// ---- havodagi zarralar: uchqun, qor, barg, kul, nur
function havo(){const W=G.W,t=G.t,L=LV[BG.lv],w=wind(),m=L.amb;if(!m)return;X.fillStyle={uchqun:'#ffc060',qor:'#ffffff',barg:'#e8c05a',spora:'#c8ff9a',kul:'#c8b8b0',nur:'#fff0b0'}[m];X.globalAlpha=m==='qor'?.85:.5;X.beginPath();const up=m==='uchqun'||m==='spora'||m==='nur'?-14:m==='qor'?90:m==='kul'?34:40;
  for(const e of G.em){const x=((e[0]-t*(40+e[2]*26)*(.4+w)*(m==='spora'||m==='nur'?.3:1))%(W+20)+W+20)%(W+20),y=((e[1]+t*up*(.6+e[2]*.25)+Math.sin(t+e[3])*20)%1080+1080)%1080;if(m==='barg'){const a=t*2+e[3],r=e[2]*2.6;X.moveTo(x+Math.cos(a)*r,y+Math.sin(a)*r);X.lineTo(x-Math.sin(a)*r*.5,y+Math.cos(a)*r*.5);X.lineTo(x-Math.cos(a)*r,y-Math.sin(a)*r);X.lineTo(x+Math.sin(a)*r*.5,y-Math.cos(a)*r*.5)}else{const r=m==='qor'?e[2]*1.25:e[2];X.moveTo(x+r,y);X.arc(x,y,r,0,TAU)}}X.fill();X.globalAlpha=1}
