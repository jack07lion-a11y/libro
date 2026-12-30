// QUROLLAR: barmoqni orqaga (chapga) tortasan, qo'yvorsang oldinga uchadi. Har qurolning otilishi boshqacha.
const WP=[
 {id:'nayza',n:'NAYZA',pr:0,c:1,cd:.17,v:[1330,1970],g:1350,dm:34,pj:'jav',k:.34,ic:['jav',.3,-.7],us:'Tort va qo\'yvor',x:'Ishonchli. Ketma-ket tortsang, ketma-ket uchadi',kuch:2,tez:3},
 {id:'kamon',n:'KAMON',pr:250,c:.5,cd:.27,v:[1750,2350],g:620,dm:21,pj:'oq',k:.31,bow:'kamon',auto:1,ic:['kamon',.24,.5],us:"Tortib ushlab tur",x:"Ushlab tursang, o'qlar o'zi ketma-ket ketadi",kuch:1,tez:5},
 {id:'bolta',n:'BOLTA',pr:600,c:0,cd:.3,v:[1250,1650],g:420,dm:40,pj:'bolta',k:.36,boom:1,cut:1,ic:['bolta',.42,.5],us:"Tort va qo'yvor, qaytib keladi",x:"Aylanib borib qaytadi, qo'l va bosh uzadi. Zaxira yemaydi",kuch:3,tez:3},
 {id:'kamon3',n:"UCH O'QLI KAMON",pr:1100,c:1,cd:.36,v:[1700,2250],g:640,dm:22,pj:'oq3',k:.31,bow:'kamon3',fan:.085,ic:['kamon3',.24,.5],us:"Tort va qo'yvor, uchtasi yelpig'ich bo'lib ketadi",x:"To'daga qarshi: uch o'q birdan",kuch:3,tez:4},
 {id:'arbalet',n:'ARBALET',pr:1800,c:2,cd:.62,v:[2700,2700],g:130,dm:60,pj:'bolt',k:.36,xbow:1,pierce:1,ic:['arbalet',.36,-.3],us:"Mo'ljalla: tekis uchadi",x:"Bir qatordagi hammani va qalqonni teshib o'tadi",kuch:4,tez:2},
 {id:'olov',n:"OLOV KO'ZACHA",pr:2800,c:3,cd:.55,v:[620,1450],g:1500,dm:78,pj:'kozacha',k:.42,blast:215,fire:4.5,ic:['kozacha',.46,0],us:"Qancha ko'p tortsang, shuncha uzoq tushadi",x:'Portlaydi va yer yonib turadi',kuch:4,tez:2},
 {id:'chaqmoq',n:'CHAQMOQ NAYZA',pr:4500,c:3,cd:.4,v:[1700,2300],g:700,dm:62,pj:'chaqmoq',k:.34,zap:4,ic:['chaqmoq',.3,-.7],us:"Tort va qo'yvor",x:"Tekkanidan yonidagi to'rttasiga sakraydi",kuch:4,tez:3},
 {id:'quyosh',n:'QUYOSH NAYZASI',pr:7000,c:5,cd:.7,v:[1700,2700],g:320,dm:170,pj:'quyosh',k:.4,pierce:1,blast:270,charge:.9,ic:['quyosh',.3,-.7],us:"Tortib to'lguncha ushla, keyin qo'yvor",x:"Hammasini teshib o'tadi va oxirida portlaydi",kuch:5,tez:1}];
const JG=1350,wpn=id=>WP.find(w=>w.id===id)||WP[0];
const hand=(w=G.wp)=>w.bow||w.xbow?[G.hero.x+92,G.hero.y-143]:[G.hero.x+58,G.hero.y-226];
const pw=len=>cl((len-40)/300);
function vel(a,len,w=G.wp){const v=lerp(w.v[0],w.v[1],pw(len));return[Math.cos(a)*v,-Math.sin(a)*v]}
function firstHit(a,len,w=G.wp){const[hx,hy]=hand(w),[vx,vy]=vel(a,len,w);for(let t=.04;t<1.8;t+=.012){const x=hx+vx*t,y=hy+vy*t+.5*w.g*t*t;if(y>GY+30||x>G.W+100)return null;for(const e of G.E){if(e.dead||e.dig)continue;const lead=(e.stag>0||e.atk>=0?0:e.T.v*.85)*t;if(Math.abs(e.rig.root[4]-lead-x)<130*(e.tx||1)*(e.T.boss?1.8:1)&&e.rig.hit(x+lead,y))return e}}return null}
function throwJ(a,len,ch=1){const h=G.hero,w=G.wp;if(G.phase!=='play'||h.dead)return;if(h.cd>0){G.buf={a,len,ch,t:.16};return}
  if(w.boom&&G.J.filter(j=>j.w.boom).length>=2)return;
  if(G.ammo<w.c){if(G.rt-(G.noA||-9)>.7){G.noA=G.rt;label(h.x+30,GY-300,'ZAXIRA TUGADI!','#ff8a7a',34);thump(90,.3,.08)}return}
  a=cl(a,-.75,1.3);if(!w.blast&&!firstHit(a,len))for(const d of[.02,-.02,.04,-.04,.06,-.06,.08])if(firstHit(a+d,len)){a+=d;break}
  {const q=alive().find(e=>!e.dig&&!e.T.beast&&e.x<h.x+230);if(q&&(a<-.3||!firstHit(a,len)))for(let d=-.4;d>-1.42;d-=.04)if(firstHit(d,len)===q){a=d-.04;if(firstHit(a,len)!==q)a=d;break}} // yonida turganga pastga sanchadi
  if(h.inj.arm>0)a+=rnd(-.05,.05);h.aim=a;h.tw=0;h.cd=w.cd*(h.inj.arm>0?1.8:1);G.ammo-=w.c;G.throws++;const[x,y]=hand();
  for(const d of w.fan?[-w.fan,0,w.fan]:[0]){const[vx,vy]=vel(a+d,len);G.J.push({w,ch,x,y,vx,vy,g:w.g,t:0,a:0,near:new Map(),hs:new Set(),d0:!!d})}
  if(w.bow){twang(w.fan?230:310,.32)}else if(w.xbow){twang(130,.5);thump(120,.45,.09);G.shake=Math.max(G.shake,3)}else{play('otish',.75,w.boom?.8:1.05,null,.02);thump(150,.22,.09)}
  if(w.zap)noise(.16,3200,900,.16);if(w.charge){noise(.4,500,2600,.28);G.shake=7}if(!w.bow&&G.throws%3===1)play('kuch',.5,1,null,.4)}
function impact(j,e,h){const w=j.w;
  if(e.helm>0&&h.part==='head'){e.helm-=w.dm*(j.ch||1);spark(j.x,j.y,16);play('qalqon',.8,1.25,j.x);thump(240,.4,.1);e.kick(-160,-40);if(e.helm<=0){const p=ap(e.rig.root,...ap(e.rig.Hm,0,0));G.gib.push({k:'w',n:'w.dubulga',s:e.s,x:p[0],y:p[1],vx:180,vy:-560,a:0,va:7,t:0,gy:e.y+10});e.rig.helm=0;label(e.x,headY(e)-30,"DUBULG'A SINDI!",'#ffe27a',44);play('suyak',1,.6,e.x);G.shake=14;e.stag=.9;e.atk=-1}else label(e.x,headY(e),'TEMIR!','#c8d4e2',32);if(w.zap)sakra(e,j);if(!w.pierce)j.end=w.boom?0:2;if(w.boom)j.back=1;return}
  if(e.shd>0&&!w.pierce&&onShield(e,j)){e.shd-=w.dm*(w.cut?1.6:1);spark(j.x,j.y,12);play('qalqon',.75,.95,j.x);e.kick(-40,-60);e.x+=8;if(e.shd<=0){const p=ap(e.rig.root,150,-160);G.gib.push({k:'w',n:'w.jqalqon',s:e.s*.85,x:p[0],y:p[1],vx:130,vy:-380,a:0,va:6,t:0,gy:e.y+8});e.rig.shield=null;label(e.x,headY(e)-20,'QALQON SINDI!','#ffe27a',36);play('suyak',.9,.7,e.x);e.stag=.6}else{if(!w.boom&&!w.zap)stick(e.rig,{part:'shield'},j,18,'w.'+w.pj);label(e.x,headY(e),"QALQON","#c8d4e2",26)}if(w.zap)sakra(e,j);if(w.boom)j.back=1;else j.end=2;return}
  hitEnemy(e,h,j);j.hs.add(e);if(w.zap)sakra(e,j);if(w.pierce){j.vx*=.94;j.vy*=.94}else if(w.boom){j.n=(j.n||0)+1;if(j.n>2)j.back=1}else j.end=2}
function onShield(e,j){const q=ap(inv(e.rig.root),j.x,j.y);return q[0]>-30&&q[1]>-322&&q[1]<-8}
function boomEnd(j){if(j.w.blast&&!j.done){j.done=1;blast(j.x,Math.min(j.y,GY),j.w.blast,j.w.dm*(j.w.charge?.6:1)*(j.ch||1));if(j.w.fire)G.fire.push({x:j.x,w:165,t:j.w.fire,k:0})}}
// ---- portlash: hammaga tegadi; foe=1 bo'lsa bizga ham
function blast(x,y,R,d,foe){G.boom.push({x,y,R,t:0});G.shake=Math.max(G.shake,foe?20:15);play('qadam',1,.7,x,.02);play('olov',.55,1.1,x,.05);noise(.55,900,70,.55);thump(80,.9,.3);dust(x,GY,10);spark(x,y,22,'#ffb04a');splat(x,GY,30,'#2a1a18');
  for(const e of G.E){if(e.dead)continue;const r=e.rig.root,ex=r[4],ey=e.T.beast?r[5]:e.y-90*(e.s/.25),q=Math.hypot(ex-x,(ey-y)*.8)/(R+60*(e.s/.25));if(q<1)hurtE(e,d*(1.15-q*.75)*(e.dig?.6:1),{vx:(ex>=x?1:-1)*900,vy:-1700,boom:1})}
  if(foe){for(const g of G.guards)if(!g.dead&&Math.abs(g.x-x)<R+40)hurtGuard(g,d*.55,null);if(Math.abs(G.hero.x-x)<R)hurtHero(d*.3,'body',null)}}
function hurtE(e,d,j,c='#ffb03a'){if(e.dead)return;if(e.helm>0)d*=.5;if(e.shd>0){e.shd-=d;if(e.shd<=0){e.rig.shield=null}}e.hp-=d;e.hurt=.35;if(!e.T.boss){e.stag=Math.max(e.stag,.5);e.vx=(j.vx||0)*.35;if(e.atk<.5)e.atk=-1}else e.kick(-80,-60);const y=headY(e);if(d>=16)label(e.x,y,'-'+Math.round(d),c,32);blood(e.x,e.y-100,-1.2,10,420,BL.orc);if(e.hp<=0)kill(e,'blast',j)}
function sakra(e,j){let from=[j.x,j.y],L=[from],got=new Set([e]);for(let i=0;i<j.w.zap;i++){const n=alive().filter(q=>!got.has(q)&&!q.dig).map(q=>[q,q.T.beast?[q.rig.root[4],q.rig.root[5]]:[q.x,q.y-95*(q.s/.25)]]).filter(q=>Math.hypot(q[1][0]-from[0],q[1][1]-from[1])<440).sort((a,b)=>Math.hypot(a[1][0]-from[0],a[1][1]-from[1])-Math.hypot(b[1][0]-from[0],b[1][1]-from[1]))[0];if(!n)break;got.add(n[0]);L.push(from=n[1]);hurtE(n[0],38,{vx:300,vy:-200},'#aef0ff')}
  G.zap.push({L,t:0});noise(.3,5200,600,.4);thump(60,.5,.2);spark(j.x,j.y,18,'#aef0ff')}
function updJ(dt){for(const j of G.J){j.t+=dt;if(j.end)continue;const w=j.w,sp=Math.hypot(j.vx,j.vy),n=Math.ceil(sp*dt/10)||1,s=dt/n;j.a+=(w.boom?17:w.fire?9:j.spin||0)*dt;
    if(w.boom){if(!j.back&&(j.t>.62||j.x>G.W-30)){j.back=1}if(j.back){if(!j.bk){j.bk=1;j.hs.clear();j.g=0;j.n=-9}const[hx,hy]=hand(),dx=hx-j.x,dy=hy-j.y,d=Math.hypot(dx,dy)||1,k=1-Math.exp(-dt*7);j.vx=lerp(j.vx,dx/d*1750,k);j.vy=lerp(j.vy,dy/d*1750,k);if(d<60||j.x<hx){j.end=2;play('ushla',.35);continue}}}
    for(let i=0;i<n&&!j.end;i++){j.vy+=j.g*s;j.x+=j.vx*s;j.y+=j.vy*s;
      if(j.foe){const t=j.tg;
        if(j.drop){for(const g of[...G.guards,G.hero])if(!g.dead&&Math.abs(g.x+20-j.x)<62&&j.y>g.y-(g===G.hero?225:200)){spark(j.x,j.y,8,'#d8c8b8');play('qalqon',.6,.7,j.x);g===G.hero?hurtHero(j.dmg,'head',null):hurtGuard(g,j.dmg,null);j.end=2;break}}
        else if(j.x<=t.x+(t===G.hero?26:62)){if(t.dead){if(j.y>GY)land(j);continue}
          if(t===G.hero){const h=t.rig.hit(j.x,cl(j.y,GY-215,GY-20),16)||{part:'body',x:10,y:-300};if(h.part==='body')h.u=undefined;if(!j.n)stick(t.rig,h,j,28,'w.jav');hurtHero(j.dmg,h.part,j);j.end=2}
          else{if(!j.n)stick(t.rig,{part:'shield'},j,20,'w.jav');hurtGuard(t,j.dmg*(j.n?1:.6),null);j.end=2}if(j.n==='tosh')blastFx(j.x,j.y)}
        if(!j.end)for(const q of G.J)if(!q.foe&&!q.end&&Math.hypot(q.x-j.x,q.y-j.y)<(j.n?52:34)){j.end=2;if(!q.w.pierce&&!q.w.boom)q.end=2;spark(j.x,j.y,22);play('qalqon',.6,1.3,j.x);label(j.x,j.y-40,"HAVODA URIB TUSHIRDING! +5",'#aee8ff',28);G.coin+=5;break}}
      else for(const e of G.E){if(e.dead||e.dig||j.hs.has(e))continue;if(Math.abs(e.rig.root[4]-j.x)>250*(e.s/.27))continue;const h=e.rig.hit(j.x,j.y)||(e.rider&&!e.rider.off&&e.rider.rig.hit(j.x,j.y)&&{part:'rider'})||(e.shd>0&&onShield(e,j)&&Math.abs(j.x-e.x)<70*(e.s/.25)&&{part:'shield'});if(h){j.near.delete(e);
            if(h.part==='rider'){dropRider(e,j);if(!w.pierce&&!w.boom)j.end=2;else j.hs.add(e);boomEnd(j);break}
            if(w.blast&&!w.pierce){boomEnd(j);j.end=2;break}
            const deep=w.pierce||w.boom||!(h.part==='head'&&h.r>.86&&Math.abs(h.y)>70)||e.helm>0;if(!deep){graze(e,{h,x:j.x,y:j.y},j);j.hs.add(e);j.vy-=120;continue}impact(j,e,h);break}
          const g=!w.blast&&!w.boom&&e.rig.hit(j.x,j.y,26);if(g)j.near.set(e,{h:g,x:j.x,y:j.y});else if(j.near.has(e)){const q=j.near.get(e);j.near.delete(e);j.hs.add(e);graze(e,q,j)}}
      if(!j.end&&j.y>GY+(j.gl=j.gl??rnd(-14,34))){if(w.blast){boomEnd(j);j.end=2}else if(w.boom){j.back=1;j.vy=-Math.abs(j.vy)*.4;j.y-=6}else land(j)}if(j.x>G.W+200||j.x<-200)j.end=2}}
  G.J=G.J.filter(j=>j.end!==2&&!(j.end===1&&j.t>j.dt+5))}
const blastFx=(x,y)=>{dust(x,y,8);thump(90,.6,.16);G.shake=Math.max(G.shake,10)};
function land(j){if(j.n){j.end=2;blastFx(j.x,j.y);return}j.end=1;j.dt=j.t;j.a=Math.atan2(j.vy,j.vx);dust(j.x,j.y,3);play('yer',.5,1,j.x)}
function dropRider(e,j){const r=e.rider;if(!r||r.off)return;r.off=1;const n=new Enemy('j',G.wave);n.rig=r.rig;n.T={...TY.j,w:'spear',who:r.rig.who,kind:'stab'};n.kind='stab';n.s=r.s;n.x=e.x+60;n.jy=-120;n.vy=-200;n.ln_=e.ln_;n.y=e.y;n.hp=n.max*.7;n.air=1;G.E.push(n);if(j){const h=n.rig.hit(j.x,j.y)||{part:'body',x:0,y:-240};hitEnemy(n,h,j)}label(e.x,headY(e)-60,'EGARDAN TUSHDI!','#ffe27a',30)}
function updFx(dt){for(const b of G.boom)b.t+=dt;G.boom=G.boom.filter(b=>b.t<.6);for(const z of G.zap)z.t+=dt;G.zap=G.zap.filter(z=>z.t<.34);
  for(const f of G.fire){f.t-=dt;f.k-=dt;if(f.k<0){f.k=.4;for(const e of G.E)if(!e.dead&&!e.dig&&e.T.beast!=='uch'&&Math.abs(e.x-f.x)<f.w)hurtE(e,9*(1+G.lv*.08),{vx:0,vy:0},'#ff9a4a')}}G.fire=G.fire.filter(f=>f.t>0);
  for(const l of G.later)l.t-=dt;const now=G.later.filter(l=>l.t<=0);G.later=G.later.filter(l=>l.t>0);for(const l of now)l.f()}
function drawJ(){for(const j of G.J)if(j.end===1){X.globalAlpha=cl(5-(j.t-j.dt));const k=j.foe?JK:j.w.k;spr(X,'w.'+(j.foe?'jav':j.w.pj),j.x-Math.cos(j.a)*290*k,j.y-Math.sin(j.a)*290*k,j.a+Math.sin((j.t-j.dt)*50)*.07*Math.exp(-(j.t-j.dt)*7),k);X.globalAlpha=1}}
const trailC=(()=>{const f=(c)=>{const[q,x]=mkC(256,12),g=x.createLinearGradient(0,0,256,0);g.addColorStop(0,`rgba(${c},0)`);g.addColorStop(1,`rgba(${c},.65)`);x.fillStyle=g;x.beginPath();x.moveTo(0,6);x.lineTo(256,0);x.lineTo(256,12);x.fill();return q};return{w:f('255,255,255'),r:f('255,120,90'),b:f('120,220,255'),y:f('255,210,90')}})();
function drawFly(){for(const j of G.J)if(!j.end){const w=j.w,a=Math.atan2(j.vy,j.vx),l=Math.min(300,j.t*1500);X.save();X.translate(j.x,j.y);
    if(j.n){if(j.n==='shar'){const r=60;X.globalAlpha=.8;X.drawImage(nur,-r,-r,r*2,r*2);X.globalAlpha=1}X.rotate(j.a);spr(X,'w.'+j.n,0,0,0,j.k)}
    else if(w.boom||w.fire){if(w.boom){X.globalAlpha=.28;X.fillStyle='#fff';X.beginPath();X.arc(0,0,46,0,TAU);X.fill();X.globalAlpha=1}X.rotate(j.a);spr(X,'w.'+w.pj,0,w.boom?30:0,0,w.k)}
    else{X.rotate(a);const t=j.foe?trailC.r:w.zap?trailC.b:w.charge?trailC.y:trailC.w,th=w.charge?26:w.xbow?14:9;X.drawImage(t,-l-150,-th/2,l+60,th);if(w.charge){X.drawImage(nur,-90,-60,150,120)}const k=j.foe?JK:w.k;X.scale(k,k);X.translate(-330,0);spr(X,'w.'+(j.foe?'jav':w.pj))}X.restore()}
  for(const f of G.fire){X.globalAlpha=cl(f.t*1.5);X.drawImage(nur,f.x-f.w*1.3,GY-90,f.w*2.6,150);for(let i=0;i<7;i++)flame(X,f.x-f.w+i*f.w/3+Math.sin(i*5)*12,GY+(i*37%30)-6,(.2+(i*29%7)*.018)*Math.min(1,(4.5-f.t)*5+.2));X.globalAlpha=1}
  for(const b of G.boom){const k=b.t/.6,r=b.R*(.35+.85*ease(k*1.7));X.globalAlpha=cl(1.2-k*1.5);X.drawImage(nur,b.x-r,b.y-r,r*2,r*2);X.globalAlpha=cl(1-k*2.2);X.fillStyle='#fff6d0';X.beginPath();X.arc(b.x,b.y,r*.36,0,TAU);X.fill();X.globalAlpha=cl(1-k)*.8;X.strokeStyle='#fff0b0';X.lineWidth=14*(1-k)+1;X.beginPath();X.ellipse(b.x,GY+6,r*1.05,r*.2,0,0,TAU);X.stroke();for(let i=0;i<7;i++){const q=i/7*TAU+b.x,R=r*(.35+.45*k),z=b.R*(.22+.3*k);X.globalAlpha=cl(1-k)*.8;X.drawImage(puff,b.x+Math.cos(q)*R-z,b.y+Math.sin(q)*R*.8-60*k-z,z*2,z*2)}X.globalAlpha=1}
  for(const z of G.zap){X.globalAlpha=1-z.t/.34;X.lineJoin='round';for(const[w_,c]of[[17,'#2a6aff'],[7,'#e8fbff']]){X.lineWidth=w_;X.strokeStyle=c;X.beginPath();for(let i=1;i<z.L.length;i++){const a=z.L[i-1],b=z.L[i];X.moveTo(a[0],a[1]);for(let q=1;q<=6;q++){const j=q<6?22*Math.sin((q*7.3+i*3.1+Math.floor(z.t*24)*2.7)*5):0;X.lineTo(lerp(a[0],b[0],q/6)+j,lerp(a[1],b[1],q/6)-j)}}X.stroke()}X.globalAlpha=1}}
function noise(d,f0,f1,v){const C=SND.ctx;if(!C||!SND.on)return;if(!SND.nz){const b=C.createBuffer(1,C.sampleRate,C.sampleRate),q=b.getChannelData(0);for(let i=0;i<q.length;i++)q[i]=Math.random()*2-1;SND.nz=b}const t=C.currentTime,s=C.createBufferSource(),f=C.createBiquadFilter(),g=C.createGain();s.buffer=SND.nz;f.type='lowpass';f.frequency.setValueAtTime(f0,t);f.frequency.exponentialRampToValueAtTime(f1,t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(f);f.connect(g);g.connect(SND.sfx);s.start(t,rnd(.4),d+.05)}
