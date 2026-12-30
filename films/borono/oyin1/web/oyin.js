// BORONO: nayzakash sarkarda. 10 to'lqin. Bitta barmoq: ekranni sidir, nayza uchadi.
const G={W:1920,H:1080,t:0,rt:0,phase:'load',wave:0,coin:60,ammo:8,cap:12,helpers:2,smith:0,E:[],J:[],P:[],gib:[],txt:[],fly:[],ring:[],slow:0,shake:0,kills:0,heads:0,throws:0,hits:0,best:0,flash:0,q:1};
const GY=930,JK=.34,cv=document.getElementById('c'),X=cv.getContext('2d');
const wind=()=>.55+.3*Math.sin(G.t*.5)+.25*Math.max(0,Math.sin(G.t*.23+1))*Math.sin(G.t*1.7);
// ================= HARAKAT
const IDLE={bob:0,lean:0,head:0,L:[-70,130],R:[150,10],wa:24,fl:[-16,0],fr:[18,0],hl:'fist',hR:'grip'};
class Actor{
  constructor(who,x,y,s,flip,o={}){this.rig=new Rig(who,o);this.x=x;this.y=y;this.s=s;this.f=flip;this.tx=o.tx||1;this.ty=o.ty||1;this.kind=o.kind||'chop';this.jy=0;this.rot=0;this.ph=rnd(TAU);this.hd=[0,0];this.ln=[0,0];this.atk=-1;this.stag=0;this.dead=0;this.al=1;this.tt=rnd(9);this.face='n';this.hurt=0;this.vx=0;this.pose(IDLE,1)}
  pose(T,k){const p=this.rig.p,D={...IDLE,...T};for(const n of['bob','lean','head','wa'])p[n]=lerp(p[n],D[n],k);for(const n of['L','R','fl','fr'])p[n]=v2(p[n],D[n],k);p.hl=D.hl;p.hR=D.hR}
  // yurish: qadam masofaga bog'langan, oyoq yerda sirpanmaydi
  walk(st,inj={}){const f=this.ph,S=st.S,L=st.L,A=Math.sin(f),C=Math.cos(f),hl=inj.legL,hr=inj.legR;const ft=(c,s,h)=>h?[c*S*.38-14,-Math.max(0,-s)*5]:[c*S,-Math.max(0,-s)*L];
    const dip=hl?Math.max(0,A)*26:hr?Math.max(0,-A)*26:0;
    return{fl:ft(C,A,hl),fr:ft(-C,-A,hr),bob:-Math.abs(A)*st.b+dip+st.b*.4,lean:st.lean+C*C*2+(st.sway||0)*A+(dip?dip*.45:0),head:Math.sin(f*2-.8)*3-(st.lean*.5)+(dip?-dip*.3:0),L:[-86+C*46,110-Math.abs(C)*26],R:[156-C*22,-34+A*12],wa:26+C*7}}
  step(dist,S){this.ph+=dist*Math.PI/(2*S*this.s*this.tx)}
  atkPose(k,kind=this.kind){const T={};let a;
    if(kind==='stab'){if(k<.42){a=ease(k/.42);T.R=v2([150,-10],[16,-6],a);T.lean=-10*a;T.wa=lerp(24,80,a);T.L=v2([-70,130],[120,10],a);T.fl=[-40*a,0]}else if(k<.54){a=(k-.42)/.12;T.R=v2([16,-6],[268,-24],a);T.lean=lerp(-10,20,a);T.wa=84;T.L=[-90,60];T.fr=[18+56*a,0];T.fl=[-40,0]}else{a=smooth((k-.7)/.3);T.R=v2([268,-24],[150,10],a);T.lean=20*(1-a);T.wa=lerp(84,24,a);T.fr=[18+56*(1-a),0]}}
    else if(kind==='throw'){if(k<.45){a=ease(k/.45);T.R=v2([150,-10],[-30,-216],a);T.wa=lerp(24,72,a);T.lean=-14*a;T.L=v2([-70,130],[150,-70],a)}else if(k<.56){a=(k-.45)/.11;T.R=v2([-30,-216],[226,-120],a);T.wa=84;T.lean=lerp(-14,22,a);T.L=[-130,60]}else{a=smooth((k-.7)/.3);T.R=v2([226,-60],[150,10],a);T.lean=22*(1-a);T.wa=24}}
    else{if(k<.42){a=ease(k/.42);T.R=v2([150,-10],[34,-236],a);T.wa=lerp(24,-54,a);T.lean=-12*a;T.head=6*a;T.L=v2([-70,130],[-120,40],a);T.fl=[-34*a,0]}else if(k<.54){a=(k-.42)/.12;const m=a<.5?v2([34,-236],[206,-150],a*2):v2([206,-150],[222,56],a*2-1);T.R=m;T.wa=lerp(-54,128,a);T.lean=lerp(-12,24,a);T.fr=[18+50*a,0];T.fl=[-34,0]}else{a=smooth((k-.72)/.28);T.R=v2([222,56],[150,10],a);T.wa=lerp(128,24,a);T.lean=24*(1-a);T.fr=[18+50*(1-a),0]}}
    return T}
  kick(h,l){this.hd[1]+=h;this.ln[1]+=l}
  sync(dt){for(const[s,k,c]of[[this.hd,170,11],[this.ln,120,11]]){s[1]+=(-k*s[0]-c*s[1])*dt;s[0]+=s[1]*dt}const r=this.rig,p=r.p,h0=p.head,l0=p.lean;p.head+=this.hd[0];p.lean+=this.ln[0];p.hy=Math.sin(this.tt*2.6)*1.5;p.sq=1+.012*Math.sin(this.tt*2.6);p.face=this.hurt>0||this.dead?'h':this.atk>=0?'a':this.face;
    r.root=chain(mT(this.x,this.y+this.jy),mS(this.f*this.s*this.tx,this.s*this.ty),mR(this.rot*D2R));r.compute();r.tick(dt);p.head=h0;p.lean=l0;this.tt+=dt;this.hurt-=dt}
  draw(c,noShadow){if(!noShadow){const w=118*this.s*this.tx*(this.dead?1.5:1);c.globalAlpha=.36*this.al;c.fillStyle='#0c0610';c.beginPath();c.ellipse(this.x+(this.dead?-this.f*Math.sin(-this.rot*D2R)*200*this.s:0),this.y+3,w,w*.15,0,0,TAU);c.fill()}c.globalAlpha=this.al;c.save();c.transform(...this.rig.root);this.rig.draw(c,G.t,wind());c.restore();c.globalAlpha=1}
  // yiqilish: orqaga, oldinga (avval tizzalab) yoki uchib ketib
  fall(type,vx=0,vy=0){this.dead=.0001;this.dt=type;this.dv=type==='back'?-rnd(120,190):type==='spin'?-rnd(300,430):30;this.vx=vx;this.vy=vy;this.bn=0;this.atk=-1}
  ragdoll(dt){this.dead+=dt;const d=this.dead,lim=this.dt==='front'?86:-88;this.x+=this.vx*dt;if(this.jy<0||this.vy<0){this.vy+=1700*dt;this.jy+=this.vy*dt;if(this.jy>0){this.jy=0;this.vy=0}}else this.vx*=Math.exp(-dt*5);
    const kn=this.dt==='front'?smooth(d/.32):0;if(!(this.dt==='front'&&d<.36)){this.dv+=(this.dt==='front'?420:-420)*dt;this.rot+=this.dv*dt;if(Math.abs(this.rot)>=Math.abs(lim)){this.rot=lim;if(this.bn===0){this.landed=true;dust(this.x+(lim<0?-1:1)*this.f*170*this.s,this.y,7)}this.bn++;this.dv=this.bn<3?-this.dv*.22:0}}
    const q=cl(d/.5);this.pose({L:this.dt==='front'?[-90,-60]:v2([-120,-90],[-150,60],q),R:this.dt==='front'?[170,-90]:v2([130,-150],[190,40],q),wa:60,fl:[-26-20*kn,-18*q],fr:[36,-34*q],bob:38*kn*(1-smooth((d-.4)/.3)),head:this.dt==='front'?14:-14,hl:'open',hR:'open'},1-Math.exp(-dt*11))}
}
// ================= zarrachalar
function part(o){if(G.P.length<520)G.P.push(Object.assign({t:0,g:1500,l:'main'},o))}
function blood(x,y,ang,n,sp,B,s=1,l='main',gy){for(let i=0;i<n;i++){const a=ang+rnd(-.5,.5)*rnd(.3,1),v=sp*rnd(.25,1);part({k:'b',x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-rnd(120),r:rnd(2.2,6.5)*s,c:B[0],d:B[1],life:3,l,gy:gy||GY+rnd(-22,34),g:l==='main'?1500:900})}}
function dust(x,y,n){for(let i=0;i<n;i++)part({k:'d',x:x+rnd(-30,30),y:y+rnd(-6,4),vx:rnd(-60,60),vy:rnd(-60,-10),r:rnd(12,26),life:rnd(.5,1.1),g:-20})}
function spark(x,y,n=10,c='#ffe27a'){for(let i=0;i<n;i++){const a=rnd(TAU),v=rnd(120,560);part({k:'s',x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:rnd(.12,.34),c,r:rnd(2,4),g:700})}}
const DC=document.createElement('canvas'),D=DC.getContext('2d');let dcT=0;
function splat(x,y,r,col){D.save();D.translate(x,y-840);D.fillStyle=col;D.globalAlpha=.8;D.beginPath();D.ellipse(0,0,r*1.7,r*.42,0,0,TAU);for(let i=0;i<3;i++)D.ellipse(rnd(-r*2.4,r*2.4),rnd(-r*.4,r*.4),r*rnd(.2,.6),r*rnd(.08,.2),0,0,TAU);D.fill();D.restore()}
function label(x,y,t,c='#ffe04a',sz=42){const w=t.length*sz*.36;x=cl(x,w+14,G.W-w-14);y=Math.max(150,y);for(const q of G.txt)if(q.k<.7&&Math.abs(q.x-x)<150&&Math.abs(q.y-y)<34)y=q.y-36;G.txt.push({x,y,t,c,sz,k:0})}
// ================= MAXLUQLAR (to'rt oyoqli va uchar): kadr + yopishgan jarohat
class Beast{constructor(n){this.n=n;this.st=[];this.w=[];this.B=BL.orc;this.root=mT(0,0);this.i=0;this.hurt=0;this.lost={};this.under=Rig.prototype.under;this.over=Rig.prototype.over}
  mat(){return mT(0,0)}
  draw(c){this.down=Math.atan2(this.root[1],this.root[0]);for(const p of['head','body','leg','wing'])this.under(c,p);spr(c,this.n+'.'+(this.hurt?'h':this.i));for(const p of['leg','wing','body','head'])this.over(c,p)}
  tick(dt){for(const w of this.w)w.t+=dt;for(const s of this.st)s.t+=dt}
  hit(x,y,pad=0){const q=ap(inv(this.root),x,y),e=(a,b,rx,ry)=>((q[0]-a)/(rx+pad))**2+((q[1]-b)/(ry+pad))**2<1,o=part=>({part,x:q[0],y:q[1]});
    if(this.n==='yug'){if(e(-280,-215,130,78))return{...o('head'),eye:Math.abs(q[1]+236)<24};if(e(10,-165,220,78))return o('body');if(Math.abs(q[0])<250+pad&&q[1]>-110-pad&&q[1]<4)return o('leg')}
    else{if(e(0,0,98,88))return{...o('head'),eye:q[1]<8&&q[1]>-40&&q[0]<0};if(Math.abs(q[0])<310&&Math.abs(q[1]-10)<34+pad)return o('wing')}return null}}
// ================= DUSHMANLAR
const TY={
  c:{who:'jir3',s:.215,hp:38,v:135,dmg:6,coin:8,w:'cleaver',kind:'chop',st:{S:84,L:58,b:16,lean:15},ta:.72,cd:.75,rch:96},
  j:{who:'jir',s:.235,hp:62,v:78,dmg:9,coin:10,w:'axe',kind:'chop',st:{S:58,L:34,b:12,lean:6},ta:.9,cd:1.1,rch:104},
  n:{who:'jir2',s:.25,tx:.82,ty:1.24,hp:78,v:66,dmg:13,coin:16,w:'spear',kind:'stab',st:{S:74,L:30,b:14,lean:4,sway:2},ta:1.05,cd:2.3,rch:150,range:1},
  s:{who:'jir',s:.27,tx:1.42,ty:1.02,hp:190,v:42,dmg:21,coin:24,w:'club',kind:'chop',st:{S:44,L:22,b:12,lean:3,sway:6},ta:1.35,cd:1.4,rch:140},
  y:{beast:'yug',s:.27,hp:56,v:205,dmg:9,coin:14,cd:1.2,rch:150},
  u:{beast:'uch',s:.27,hp:36,v:150,dmg:8,coin:14,cd:1.9},
  B:{who:'jbosh',s:.42,hp:620,v:34,dmg:34,coin:130,w:'hammer',kind:'chop',st:{S:60,L:34,b:18,lean:4,sway:4},ta:1.6,cd:1.7,rch:190,boss:1}};
const WAVES=[['cjccj',2.5],['jcjccjcj',2.1],['jyjnccyjc',2.0],['ujcunjyccj',1.9],['jcsjBcjcnyj',2.1],['sjnyucjycnscj',1.6],['cccunnyscujyycns',1.4],['ssnuuyyjjcncsyujn',1.35],['sunycjsynucjsnyycsnu',1.25],['ncyujsBsjnycusjnyyscun',1.5]];
const lanes=[-22,0,22];
class Enemy extends Actor{
  constructor(ty,w){const t=TY[ty];super(t.who||'jir',G.W+90,GY,t.s*(ty==='B'&&w>=9?1.14:1),-1,{weapon:t.w,wk:ty==='B'?1.05:.95,tx:t.tx,ty:t.ty,kind:t.kind});this.T=t;this.ty_=ty;this.max=this.hp=t.hp*(1+w*.085)*(ty==='B'&&w>=9?1.65:1);this.ln_=pick([0,1,2]);if(ty==='B')this.ln_=1;this.y=GY+lanes[this.ln_];this.inj={};this.cd=rnd(.2,.8);this.pw=1+w*.08;this.sp=t.v*rnd(.9,1.12)*(1+w*.018);this.bl=0;this.dv2=0;this.drip=0;this.reload=0;this.stop=t.range?rnd(820,1040):0;
    if(t.beast){this.rig=new Beast(t.beast);this.fy=rnd(430,560);if(ty==='u')this.jy=this.fy-this.y;this.lunge=-1}}
  target(){const g=G.guards.filter(a=>!a.dead&&a.x<this.x+60).sort((a,b)=>b.x-a.x)[0];return g||G.hero}
  update(dt){const T=this.T,r=this.rig;if(this.dead){if(T.beast)this.beastDead(dt);else{this.ragdoll(dt);if(this.landed){this.landed=false;play('yiqildi',.8,T.boss?.7:1,this.x);if(T.boss)G.shake=16}this.sync(dt)}if(this.dead>6)this.al=cl(1-(this.dead-6)/1.2);this.bleed(dt);return}
    if(this.bl>0){this.hp-=this.bl*dt;if(this.hp<=0)return kill(this,'body',null)}this.bleed(dt);
    this.cd-=dt;this.stag-=dt;if(T.beast)return this.beast(dt);
    const I=this.inj,crawl=I.legL&&I.legR,tg=this.target(),reach=T.rch*(crawl?.8:1)+(tg===G.hero?30:46);let goal=tg.x+reach;if(T.range&&!I.arm&&!crawl&&!I.eye)goal=Math.max(goal,this.stop);
    for(const e of G.E)if(e!==this&&!e.dead&&!e.T.beast&&e.ln_===this.ln_&&e.x<this.x&&this.x-e.x<92*(this.tx+e.tx)*.6+30)goal=Math.max(goal,e.x+92*(this.tx+e.tx)*.6+28);
    let tgt,k=1-Math.exp(-dt*16);const far=this.x>goal+4;
    if(this.atk>=0){this.atk+=dt/(T.ta*(I.arm?1.35:1));const thr=this.thr;tgt=this.atkPose(cl(this.atk),thr?'throw':T.kind);k=1-Math.exp(-dt*42);const hk=thr?.5:.51;if(!this.done&&this.atk>hk){this.done=true;thr?this.launch():this.strike(tg)}if(this.atk>=1){this.atk=-1;this.cd=T.cd*rnd(.8,1.25)*(I.arm?1.5:1)}if(crawl)tgt.bob=0}
    else if(this.stag>0){tgt={lean:-8,L:[-120,-20],R:[130,-60],wa:50,fl:[-34,0],fr:[30,0]};this.x+=this.vx*dt;this.vx*=Math.exp(-dt*7)}
    else if(far){let v=this.sp;if(crawl)v=16;else{if(I.legL||I.legR)v*=.46;if(I.belly)v*=.72;if(I.eye)v*=.8}if(this.x>G.W*.86&&!crawl)v=Math.max(v*1.5,T.boss?80:215);this.x-=v*dt;const o=this.ph;this.step(v*dt,T.st.S);if(Math.floor(o/Math.PI)!==Math.floor(this.ph/Math.PI)){if(T.boss){play('qadam',.75,1,this.x);G.shake=Math.max(G.shake,7);dust(this.x,this.y,3)}else if(this.ty_==='s')play('qadam',.22,1.35,this.x);else if(Math.random()<.25)dust(this.x,this.y,1)}
      tgt=this.walk(T.st,I);if(T.boss)tgt.R=[130,-150]}
    else{tgt={bob:Math.sin(this.tt*4)*3,lean:4+Math.sin(this.tt*4)*2,R:[150,-40+Math.sin(this.tt*4)*10],L:[-90,80],wa:18,fl:[-30,0],fr:[30,0]};
      if(this.cd<=0){const d=this.x-tg.x;if(T.range&&d>reach+40){if(this.reload<=0){this.thr=1;this.begin()}}else if(d<=reach+30){this.thr=0;this.begin()}}}
    // jarohat turqqa ta'sir qiladi
    if(I.arm&&this.atk<0){tgt.R=[26+Math.sin(this.ph*2+this.tt*3)*24,196];tgt.hR='open'}
    if(I.armL)tgt.L=[-24+Math.cos(this.ph*2)*20,196];
    if(I.belly){tgt.L=[112,86];tgt.hl='open';tgt.lean=(tgt.lean||0)+13;tgt.head=(tgt.head||0)+5}
    if(I.eye&&this.atk<0){tgt.L=[190,-70];tgt.hl='open';tgt.head=(tgt.head||0)-13+Math.sin(this.tt*7)*6;tgt.lean=(tgt.lean||0)+Math.sin(this.tt*3)*7}
    if(crawl){const q=Math.sin(this.tt*2.4);this.rot=lerp(this.rot,82,1-Math.exp(-dt*7));if(this.atk<0){tgt.R=[60+q*70,-216];tgt.L=[-30-q*60,-206]}else tgt.R=[tgt.R[0],-200];tgt.head=-58;tgt.lean=0;tgt.fl=[-10,q*8];tgt.fr=[12,-q*8];tgt.bob=0}
    this.reload-=dt;r.weapon=(I.drop||(this.reload>0&&T.range))?null:T.w;
    this.pose(tgt,k);this.sync(dt)}
  begin(){this.atk=0;this.done=false;const T=this.T;if(T.boss)play('boss',.55,1.1,this.x);else play(this.ty_==='s'?'semiz':'hujum',.42,this.ty_==='c'?1.3:1,this.x,.25)}
  strike(tg){const I=this.inj,T=this.T;let d=T.dmg*this.pw*(I.arm?.4:1)*(I.drop?.5:1);if(I.eye&&Math.random()<.5){dust(this.x-90,GY,4);return}
    if(this.x-tg.x>T.rch+90)return;if(T.boss){G.shake=22;dust(this.x-150*this.s*2,this.y,12);play('qadam',1,.8,this.x);for(const g of G.guards)if(g!==tg&&!g.dead)hurtGuard(g,d*.5,this)}tg===G.hero?hurtHero(d,pick(['body','armR','legR','head']),null):hurtGuard(tg,d,this)}
  launch(){this.reload=2.4;const g=G.guards.filter(a=>!a.dead),t=g.length&&Math.random()<.62?pick(g):G.hero,h=ap(this.rig.root,...ap(this.rig.U,...this.rig.ar.h)),T=rnd(.75,.95),ax=t.x+20,ay=t===G.hero?pick([GY-205,GY-130,GY-120,GY-40]):GY-90,gr=900;G.J.push({foe:1,tg:t,x:h[0],y:h[1],vx:(ax-h[0])/T,vy:(ay-h[1]-.5*gr*T*T)/T,g:gr,dmg:this.T.dmg*this.pw,t:0,ay});play('otish',.4,.8,this.x)}
  bleed(dt){const r=this.rig;if(!r.w.length)return;this.drip-=dt*r.w.length;if(this.drip<0&&this.dead<2.5){this.drip=this.dead?.16:.34;const w=pick(r.w);if(w.type==='graze'&&Math.random()<.7)return;const m=chain(r.root,r.mat(w.part,w.u)),p=ap(m,w.x,w.y);part({k:'b',x:p[0],y:p[1],vx:rnd(-20,20),vy:rnd(-20,40),r:rnd(2,4),c:BL.orc[0],d:BL.orc[1],life:2,gy:this.y+rnd(-6,8)})}
    if(this.jet>0){this.jet-=dt;const h=ap(r.root,...ap(r.U,0,-r.c.shy-60)),a=Math.atan2(r.root[1],r.root[0])-Math.PI/2*Math.sign(this.f>0?1:1);if(Math.random()<dt*70*(.5+.5*Math.sin(this.jet*18)))blood(h[0],h[1],-Math.PI/2+(this.rot*this.f)*D2R,3,430*cl(this.jet/1.2,.3,1),BL.orc,.9)}}
  beast(dt){const T=this.T,r=this.rig,tg=this.ty_==='u'?G.hero:this.target(),I=this.inj;r.hurt=this.hurt>0;let oy=0,ox=0;
    if(this.ty_==='y'){let goal=tg.x+T.rch;for(const e of G.E)if(e!==this&&!e.dead&&e.ty_==='y'&&e.x<this.x&&this.x-e.x<150)goal=Math.max(goal,e.x+150);
      if(this.stag>0){this.x+=this.vx*dt;this.vx*=Math.exp(-dt*7)}else if(this.x>goal+4&&this.lunge<0){const v=this.sp*(I.leg?.42:1)*(I.eye?.7:1);this.x-=v*dt;this.ph+=v*dt/210;if(!this.snd||this.tt-this.snd>2.6){this.snd=this.tt;play('yugurik',.4,1,this.x,.5)}if(Math.random()<dt*7)dust(this.x+40,this.y,1)}
      else if(this.lunge<0&&this.cd<=0){this.lunge=0;this.done=false;play('hujum',.45,1.35,this.x)}else this.ph+=dt*.12;
      if(this.lunge>=0){this.lunge+=dt/.62;const k=this.lunge;ox=-Math.sin(cl(k)*Math.PI)*88;oy=-Math.sin(cl(k)*Math.PI)*62;this.ph=.45+.3*k;if(!this.done&&k>.48){this.done=true;if(!(I.eye&&Math.random()<.5))tg===G.hero?hurtHero(T.dmg*this.pw,pick(['legR','legL','body']),null):hurtGuard(tg,T.dmg*this.pw,this)}if(k>=1){this.lunge=-1;this.cd=T.cd*rnd(.8,1.3)}}
      r.i=((Math.floor(this.ph*8)%8)+8)%8;const lim=I.leg?Math.sin(this.ph*TAU)*5:0;r.root=chain(mT(this.x+ox,this.y+oy),mS(this.s,this.s),mR((lim+this.ln[0]*.5+(this.lunge>=0?-14*Math.cos(cl(this.lunge)*Math.PI):0))*D2R))}
    else{const hx=tg.x+210+Math.sin(this.tt*.9+this.fy)*60,hy=this.fy+Math.sin(this.tt*2.2)*24;if(this.stag>0){this.x+=this.vx*dt;this.vx*=Math.exp(-dt*5)}
      if(this.lunge>=0){this.lunge+=dt/1.1;const k=this.lunge,q=k<.5?smooth(k*2):1-smooth(k*2-1);ox=(tg.x+40-this.x)*q;oy=(GY-210-(this.y+this.jy))*q;if(!this.done&&k>.48){this.done=true;hurtHero(T.dmg*this.pw,pick(['head','head','armR','body']),null)}if(k>=1){this.lunge=-1;this.cd=T.cd*rnd(.9,1.5)}}
      else{const dx=hx-this.x;this.x+=Math.sign(dx)*Math.min(Math.abs(dx),this.sp*(I.eye?.6:1)*dt);this.jy=lerp(this.jy,hy-this.y,1-Math.exp(-dt*3));if(Math.abs(dx)<40&&this.cd<=0){this.lunge=0;this.done=false;play('uchar',.55,1,this.x)}}
      this.ph+=dt*(this.lunge>=0&&this.lunge<.5?.8:2.1);r.i=((Math.floor(this.ph*8)%8)+8)%8;r.root=chain(mT(this.x+ox,this.y+this.jy+oy),mS(this.s,this.s),mR((-8+this.ln[0]+Math.sin(this.tt*2)*5)*D2R))}
    this.ln[1]+=(-120*this.ln[0]-10*this.ln[1])*dt;this.ln[0]+=this.ln[1]*dt;this.tt+=dt;this.hurt-=dt;r.tick(dt)}
  beastDead(dt){const r=this.rig;this.dead+=dt;r.hurt=1;const air=this.jy<-2||this.vy<0;if(air){this.vy+=1500*dt;this.jy+=this.vy*dt;this.x+=this.vx*dt;this.rot+=this.dv*dt;if(this.jy>=0){this.jy=0;this.vy=0;if(!this.lnd){this.lnd=1;play('yiqildi',.7,1.1,this.x);dust(this.x,this.y,8);splat(this.x,this.y,22,BL.orc[0])}}}else{const e=this.ty_==='y'?180*Math.round(this.rot/180||1):this.rot;this.rot=lerp(this.rot,e,1-Math.exp(-dt*9));this.x+=this.vx*dt;this.vx*=Math.exp(-dt*6)}
    const h=this.ty_==='y'?-165:0,ly=this.ty_==='y'?-60:-50;r.root=chain(mT(this.x,this.y+this.jy+(this.ty_==='y'?ly*this.s:ly*this.s)),mS(this.s,this.s),mR(this.rot*D2R),mT(0,-h));r.tick(dt)}
  draw(c){if(!this.T.beast)return super.draw(c);const w=(this.ty_==='y'?200:110)*this.s;c.globalAlpha=(this.ty_==='u'&&!this.dead?.2:.34)*this.al;c.fillStyle='#0c0610';c.beginPath();c.ellipse(this.rig.root[4],this.y+3,w,w*.14,0,0,TAU);c.fill();c.globalAlpha=this.al;c.save();c.transform(...this.rig.root);this.rig.draw(c);c.restore();c.globalAlpha=1}
}
// ================= NAYZA TEGDI
const NAME={head:'BOSHGA!',eye:"KO'ZGA!",armR:"QO'LGA!",armL:"QO'LGA!",legR:'OYOQQA!',legL:'OYOQQA!',leg:'OYOQQA!',belly:'QORINGA!',wing:'QANOTIGA!'};
function stick(r,h,j,emb,n){const M=mul(r.root,r.mat(h.part,h.u)),a=Math.atan2(j.vy,j.vx),wx=j.x+Math.cos(a)*emb,wy=j.y+Math.sin(a)*emb,iM=inv(M),p=ap(iM,wx,wy),q=ap(iM,wx+Math.cos(a)*10,wy+Math.sin(a)*10),sc=Math.sqrt(Math.abs(M[0]*M[3]-M[1]*M[2]));if(r.st.length>5)r.st.shift();const s={part:h.part,u:h.u,x:p[0],y:p[1],a:Math.atan2(q[1]-p[1],q[0]-p[0]),k:JK/sc,dep:emb/JK,t:0,n};r.st.push(s);const w=ap(iM,j.x+Math.cos(a)*emb*.12,j.y+Math.sin(a)*emb*.12);return w}
function addW(r,w){if(r.w.length>9)r.w.splice(0,1);r.w.push(w)}
function hitEnemy(e,h,j){const r=e.rig,I=e.inj,T=e.T,sp=Math.hypot(j.vx,j.vy),pw=cl(sp/1650,.75,1.35);let part=h.part,zone=part,d=34*pw,emb=70*e.s;G.hits++;
  if(part==='head'){let eye=h.eye;if(!T.beast)eye=h.x>0&&h.y>-52&&h.y<2;if(eye){zone='eye';d*=3.3;emb=(T.beast?60:95)*e.s;I.eye=1}else{d*=2.25;emb=95*e.s}}
  else if(part==='armR'||part==='armL'){d*=.62;emb=62*e.s}
  else if(part==='legR'||part==='legL'||part==='leg'){d*=.62;emb=58*e.s}
  else if(part==='wing')d*=1.2;else if(h.low){zone='belly';d*=1.05;emb=100*e.s}else emb=95*e.s;
  const p=stick(r,h,j,emb);const W=mkWound(zone==='eye'?'eye':'hole',p[0],p[1],rnd(6),1);W.part=part;W.u=h.u;addW(r,W);
  const a=Math.atan2(j.vy,j.vx);blood(j.x,j.y,a,zone==='head'||zone==='eye'?26:14,520,BL.orc,1);blood(j.x,j.y,a+Math.PI,9,260,BL.orc,.8);if(emb>80*e.s)blood(j.x+Math.cos(a)*emb,j.y+Math.sin(a)*emb,a,8,480,BL.orc);
  e.hurt=.45;e.kick(part==='head'?-420:-90,part==='head'?-110:-150);const kb=T.boss?.12:1/Math.max(1,e.tx*1.4);e.vx=(150+140*pw)*kb;
  if(!T.boss||zone==='eye'){e.stag=Math.max(e.stag,zone==='eye'?.8:zone==='head'?.5:.32);if(e.atk>=0&&e.atk<.5&&!T.boss)e.atk=-1}
  const x=e.x;play('sanch',.85,1,x);thump(110,.42);play('qon',.4,1,x,.12);
  if(zone==='eye'){play('koz',1,1,x);play('bosh',.6,1.2,x)}else if(zone==='head')play('bosh',.95,1,x);else if(zone.startsWith('leg'))play('suyak',.8,1,x);
  if(zone.startsWith('leg'))I[part]=1;if(zone==='belly'){I.belly=1;e.bl=Math.min(9,e.bl+4)}
  if(part==='armR'||part==='armL'){const k=part==='armR'?'arm':'armL';if(I[k]&&!T.boss){sever(e,part,j)}else{I[k]=1;if(part==='armR'&&!T.boss&&Math.random()<.45&&!I.drop){I.drop=1;gibW(e)}}}
  if(zone==='wing')I.wing=1;
  e.hp-=d;const y=headY(e);label(x+rnd(-14,14),y,(NAME[zone]?NAME[zone]+' ':'')+'-'+Math.round(d),zone==='eye'?'#ff7a5a':zone==='head'?'#ffb03a':'#ffe04a',zone==='eye'||zone==='head'?40:32);
  G.shake=Math.max(G.shake,zone==='head'||zone==='eye'?8:3.5);
  if(e.hp<=0||(zone==='wing'))kill(e,zone,j);else if(!T.beast||Math.random()<.6)play(T.boss?'boss':e.ty_==='s'?'semiz':'ogriq',T.boss?.4:.55,T.boss?1.25:e.ty_==='c'?1.25:1,x,.12)}
const headY=e=>e.T.beast?e.rig.root[5]-(e.ty_==='y'?e.dead?60:400*e.s:140*e.s):e.y-(CFGH(e)+110)*e.s*e.ty+(e.inj.legL&&e.inj.legR?330*e.s:0),CFGH=e=>e.rig.c.H;
function graze(e,g,j){const r=e.rig,h=g.h,M=mul(r.root,r.mat(h.part,h.u)),p=ap(inv(M),g.x,g.y);let x=p[0],y=p[1];const b=h.part==='head'&&r.c?[r.c.hw,r.c.hh]:null;if(b){const k=Math.sqrt((x/b[0])**2+(y/b[1])**2)||1;x/=k*1.12;y/=k*1.12}else if(!h.u){x*=.88}const m=Math.atan2(M[1],M[0]),W=mkWound('graze',x,y,(M[0]<0?-1:1)*(Math.atan2(j.vy,j.vx)-m)+(M[0]<0?Math.PI:0),.95);W.part=h.part;W.u=h.u;addW(r,W);e.hp-=8;e.kick(-110,-30);e.hurt=.18;blood(g.x,g.y,Math.atan2(j.vy,j.vx),7,360,BL.orc,.7);play('qirish',.8,1,e.x);label(e.x,headY(e),'TIRNALDI -8','#d8ffb0',26);if(e.hp<=0)kill(e,h.part,j)}
function sever(e,part,j){const r=e.rig;if(r.lost[part])return;const a=part==='armR'?r.ar:r.al,p=ap(r.root,...ap(r.U,...a.P[6]));r.lost[part]=1;r.st=r.st.filter(s=>s.part!==part);r.w=r.w.filter(s=>s.part!==part);G.gib.push({k:'arm',who:r.who,s:e.s,x:p[0],y:p[1],vx:rnd(60,260),vy:rnd(-520,-320),a:rnd(6),va:rnd(-14,14),t:0,gy:e.y+rnd(4,20),skin:r.c.skin,w:r.c.aw});blood(p[0],p[1],-1,20,520,BL.orc);if(part==='armR'&&!e.inj.drop){e.inj.drop=1;gibW(e)}label(e.x,headY(e)-34,"QO'LI UZILDI!",'#ff7a5a',34);play('suyak',1,.85,e.x)}
function gibW(e){const r=e.rig,p=ap(r.root,...ap(r.U,...r.ar.h));G.gib.push({k:'w',n:'w.'+e.T.w,s:e.s*r.wk,x:p[0],y:p[1],vx:rnd(40,200),vy:rnd(-460,-260),a:rnd(-1,1),va:rnd(-9,9),t:0,gy:e.y+rnd(0,20)})}
function kill(e,zone,j){if(e.dead)return;const T=e.T,r=e.rig,x=e.x;e.hp=0;e.bl=0;G.kills++;const hd=zone==='head'||zone==='eye';if(hd)G.heads++;const v=j?Math.hypot(j.vx,j.vy):800;
  if(T.beast){e.dead=.0001;e.vy=e.ty_==='y'?-360:zone==='wing'?-60:-160;e.vx=rnd(60,190);e.dv=e.ty_==='y'?rnd(280,420):rnd(200,500)*(Math.random()<.5?-1:1);e.rot=0;e.jy=Math.min(e.jy,-3);if(e.ty_==='y'){e.jy=-20}play(e.ty_==='u'?'uchar':'olim',.6,e.ty_==='u'?.75:1.3,x)}
  else{let ty=Math.random()<.4?'front':'back',vx=90,vy=0;if(e.inj.legL&&e.inj.legR)ty='front';else if(hd){ty=v>1500&&!T.boss&&Math.random()<.55?'spin':'back';if(ty==='spin'){vx=260;vy=-420}else vx=150}else if(v>1750&&e.tx<1.2&&Math.random()<.5){ty='spin';vx=300;vy=-330}
    if(zone==='head'&&!T.boss&&Math.random()<.5&&!r.lost.head){r.lost.head=1;e.jet=1.7;const p=ap(r.root,...ap(r.Hm,0,0));G.gib.push({k:'head',who:r.who,sx:e.s*e.tx,s:e.s*e.ty,x:p[0],y:p[1],vx:rnd(140,340),vy:rnd(-640,-420),a:0,va:rnd(5,12),t:0,gy:e.y+rnd(2,20),st:r.st.filter(s=>s.part==='head'),w:r.w.filter(s=>s.part==='head')});r.st=r.st.filter(s=>s.part!=='head');r.w=r.w.filter(s=>s.part!=='head');label(x,headY(e)-40,'BOSHI UZILDI!','#ff7a5a',38)}
    if(!e.inj.drop&&!r.lost.armR){e.inj.drop=1;gibW(e)}r.weapon=null;if(e.rot>40)e.rot=82;e.fall(ty,vx,vy);play(T.boss?'boss':'olim',T.boss?1:.75,T.boss?.72:e.ty_==='s'?.72:e.ty_==='c'?1.2:1,x)}
  const c=Math.round((T.coin+(hd?4:0))*(1-G.wave*.045));for(let i=0;i<Math.min(9,3+c/6);i++)G.fly.push({x:x+rnd(-30,30),y:e.y-120+rnd(-30,30),vx:rnd(-160,160),vy:rnd(-420,-200),t:-rnd(.35),v:i?0:c});
  const last=G.queue.length===0&&G.E.every(q=>q.dead);if((hd&&G.rt-(G.lastSlow||-9)>5&&Math.random()<.6)||last||T.boss){G.lastSlow=G.rt;G.slow=T.boss?.9:last?.7:.36;duck(.3,T.boss?1:.5);thump(70,.8,.4)}}
// ================= BIZNIKILAR
class Hero extends Actor{constructor(){super('sarkarda',322,GY+4,.33,1,{});this.hp=100;this.tw=-1;this.cd=0;this.aim=.1;this.re=0;this.inj={arm:0,leg:0,head:0};this.rig.wl='jav';this.rig.wkl=1.3;this.rig.wlo=170}
  update(dt){const r=this.rig;for(const k in this.inj)this.inj[k]-=dt;this.cd-=dt;this.re-=dt;if(this.dead){this.ragdoll(dt);r.wl=null;this.sync(dt);return}
    const I=this.inj,b=Math.sin(this.tt*2.2);let T={L:[-132,-190+b*4],R:[212,-62+b*4],hl:'grip',hR:'open',lean:-6+b,fl:[-58,0],fr:[54,0],bob:b*2,head:0},k=1-Math.exp(-dt*20);
    if(G.drag){T.lean=-13;T.L=[-158,-176];T.R=[222,-70-this.aim*110];T.head=-this.aim*16;this.face='n'}
    if(this.tw>=0){this.tw+=dt/(I.arm>0?.34:.24);const q=this.tw;k=1-Math.exp(-dt*55);if(q<.4){const a=q/.4;T.L=a<.5?v2([-150,-190],[20,-244],a*2):v2([20,-244],[190,-130],a*2-1);T.lean=lerp(-12,15,a);T.R=v2([212,-62],[70,90],a);T.fr=[54+22*a,0]}else{const a=smooth((q-.4)/.6);T.L=v2([190,-60],[-132,-190],a);T.lean=lerp(15,-6,a);T.R=v2([70,90],[212,-62],a)}T.hl=q<.4?'open':'grip';if(q>=1)this.tw=-1}
    r.wl=(this.tw>=0&&this.tw<.75)||G.ammo<=0?null:'jav';r.p.wl=lerp(r.p.wl||0,-(G.drag?this.aim:.14)/D2R,.4);
    if(I.leg>0){T.fr=[70,0];T.fl=[-40,0];T.bob=(T.bob||0)+16;T.lean+=6}if(I.arm>0&&this.tw<0){T.R=[30+b*6,170]}if(I.head>0){T.head=Math.sin(this.tt*9)*7}
    this.pose(T,k);this.sync(dt)}}
class Guard extends Actor{constructor(x,dy,i){super('himoyachi',x,GY+dy,.325,1,{weapon:'pike',wk:.62,shield:'shield'});this.slot=i;this.x0=x;this.max=this.hp=120;this.cd=rnd(1,2);this.w0=i?77:70;this.sb=0;this.x=-80;this.pose({R:[180,30],wa:this.w0,L:[-90,100],lean:3},1)}
  update(dt){if(this.dead){if(!this.gone){this.gone=1}this.ragdoll(dt);this.sync(dt);if(this.dead>4)this.al=cl(1-(this.dead-4));return}
    this.cd-=dt;this.sb*=Math.exp(-dt*9);const mv=this.x<this.x0-3;if(mv)this.x+=Math.min(this.x0-this.x,430*dt);const b=Math.sin(this.tt*2+this.slot);let T={R:[178,30+b*4],wa:this.w0+b,L:[-90,100],lean:3+b-this.sb*.5,bob:mv?-Math.abs(Math.sin(this.tt*13))*26:0,head:b},k=1-Math.exp(-dt*16);
    if(this.atk>=0){this.atk+=dt/.6;const q=this.atk;k=1-Math.exp(-dt*45);if(q<.35)T={...T,R:v2([178,30],[86,24],ease(q/.35)),lean:-7,wa:84};else if(q<.5)T={...T,R:v2([86,24],[262,22],(q-.35)/.15),lean:15,wa:86};else T={...T,R:v2([262,22],[178,30],smooth((q-.5)/.5)),lean:lerp(15,3,smooth((q-.5)/.5)),wa:lerp(86,this.w0,smooth((q-.5)/.5))};
      if(!this.done&&q>.47){this.done=true;const e=G.E.filter(e=>!e.dead&&e.ty_!=='u'&&e.x-this.x<300&&e.x>this.x).sort((a,b)=>a.x-b.x)[0];if(e){const px=e.x-e.s*60,py=e.y-rnd(90,190)*e.s*2;e.hp-=11;e.hurt=.25;e.kick(-60,-90);blood(px,py,0,9,330,BL.orc,.8);play('sanch',.45,1.25,px);const h=e.rig.hit(e.x-20*e.s,e.y-(e.T.beast?165:220)*e.s*e.ty);if(h){const W=mkWound('cut',h.x||0,h.y||0,rnd(-.6,.6),.8);W.part=h.part;W.u=h.u;addW(e.rig,W)}if(e.hp<=0)kill(e,'body',null)}}if(q>=1){this.atk=-1;this.cd=rnd(1.5,2.3)*(this.armT>0?1.8:1)}}
    else if(this.cd<=0&&!mv&&G.E.some(e=>!e.dead&&e.ty_!=='u'&&e.x-this.x<270&&e.x>this.x)){this.atk=0;this.done=false}
    this.armT-=dt;this.pose(T,k);const p=this.rig.p;p.sh=[140-this.sb,-190-this.sb*.2];p.sa=-this.sb*.35;this.sync(dt)}}
function hurtGuard(g,d,e){if(g.dead)return;const bl=Math.random()<.62;g.sb=bl?46:18;g.kick(-60,-60);if(bl){d*=.45;play('qalqon',.75,1,g.x);const p=ap(g.rig.root,150,-210+rnd(-60,60));spark(p[0]+10,p[1],10);const W=mkWound('graze',140+rnd(-70,70),-190+rnd(-120,110),rnd(-.9,.9),.9);W.part='shield';W.d=[];if(g.rig.w.filter(w=>w.part==='shield').length<5)addW(g.rig,W)}
  else{g.hurt=.35;play('sanch',.6,.9,g.x);play('sark_ogriq',.5,1.15,g.x);woundMan(g,pick(['head','armR','body','armL','armR']),'cut');if(Math.random()<.4)g.armT=6}
  g.hp-=d;if(g.hp<=0){g.hp=0;g.rig.weapon=null;g.rig.shield=null;g.rig.st=[];g.rig.w=g.rig.w.filter(w=>w.part!=='shield');g.fall('back',-90,0);play('himoya_olim',.9,1,g.x);blood(g.x+20,GY-90,-2.4,22,430,BL.man);G.shake=9;G.gib.push({k:'w',n:'w.shield',s:g.s,x:g.x+50,y:g.y-70,vx:90,vy:-380,a:0,va:7,t:0,gy:g.y+10})}}
function woundMan(a,part,type){const r=a.rig,c=r.c,W=mkWound(type,0,0,rnd(-.8,.8),.85);W.part=part;if(part==='head'){W.x=rnd(-10,70);W.y=rnd(-10,50);W.k=.7}else if(part==='body'){W.x=rnd(-60,60);W.y=-c.shy+rnd(10,120)}else{W.u=rnd(.4,.7);W.k=.6;W.a=rnd(1,2)}addW(r,W);const M=mul(r.root,r.mat(part,W.u)),p=ap(M,W.x,W.y);blood(p[0],p[1],rnd(-2.6,-.6),16,380,BL.man);return p}
function hurtHero(d,part,j){const h=G.hero;if(h.dead||G.phase!=='play')return;h.hp-=d;h.hurt=.4;h.kick(part==='head'?-260:-60,-90);G.flash=1;G.shake=Math.max(G.shake,12);play('sark_ogriq',.95,1,h.x);play('sanch',.6,1,h.x);duck(.5,.4);woundMan(h,part,j?'hole':'cut');
  const I=h.inj;if(part.startsWith('arm')){I.arm=7;label(h.x+40,GY-300,"QO'LING JAROHATLANDI",'#ff8a7a',28)}else if(part.startsWith('leg')){I.leg=9;label(h.x+40,GY-300,"OYOG'ING JAROHATLANDI",'#ff8a7a',28)}else if(part==='head'){I.head=3;label(h.x+40,GY-300,'BOSHINGDAN YARALANDING','#ff8a7a',28)}
  if(h.hp<=0){h.hp=0;h.fall('back',-60,0);G.phase='lose';G.endT=0;G.slow=1.2;music('m_sokin');play('maglub',1);play('himoya_olim',.8,.85)}}
class Helper extends Actor{constructor(i){super(i%2?'nberuvchi2':'nberuvchi',[74,172,120,26][i],GY+[-8,10,-62,-50][i],[.285,.285,.25,.25][i],1,{weapon:'jav',wk:1.12});this.g=-1;this.i=i;this.x0=this.x;this.x=-70}
  update(dt){const mv=this.x<this.x0-3;if(mv)this.x+=Math.min(this.x0-this.x,300*dt);const b=Math.sin(this.tt*3+this.i);let T={R:[150,-60+b*6],wa:-64,L:[-60,100],lean:4+b*2,hR:'grip'},k=1-Math.exp(-dt*18);if(mv){this.ph+=dt*13;T={...T,...this.walk({S:50,L:30,b:12,lean:10}),R:[120,-60],wa:-64}}
    if(this.g>=0){this.g+=dt/.62;const q=this.g;if(q<.4){T.R=v2([150,-60],[206,-110],ease(q/.4));T.lean=16;T.wa=-38;T.fr=[50,0]}else if(q<.75){T.R=[90,120];T.L=[70,120];T.lean=26;T.bob=14}this.rig.weapon=q>.38&&q<.7?null:'jav';if(q>=1)this.g=-1}this.face=this.g>=0?'a':'n';this.pose(T,k);this.sync(dt)}}
class Smith extends Actor{constructor(){super('usta',228,GY-74,.27,-1,{weapon:'bolga',wk:1.1});this.k=0}
  update(dt){const sp=.75+.28*G.smith,o=this.k;this.k=(this.k+dt*sp)%1;const q=this.k;let T={L:[96,60],hl:'grip'};if(q<.5){const a=ease(q/.5);T.R=v2([150,60],[70,-190],a);T.wa=lerp(80,-30,a);T.lean=-6*a}else if(q<.62){const a=(q-.5)/.12;T.R=v2([70,-190],[168,66],a);T.wa=lerp(-30,92,a);T.lean=lerp(-6,16,a)}else{T.R=[166,62-14*Math.sin((q-.62)*18)*Math.exp(-(q-.62)*9)];T.wa=88;T.lean=12}
    if(o<.62&&q>=.62){spark(this.x-74,this.y-44,7,'#ffb04a');play('sandon',.20,1,this.x)}this.pose(T,1-Math.exp(-dt*40));this.sync(dt)}
  draw(c){super.draw(c);spr(c,'w.sandon',this.x-76,this.y+8,0,.27);c.fillStyle='#ff8a3a';c.globalAlpha=.6+.4*Math.sin(G.t*9);c.fillRect(this.x-96,this.y-31,34,5);c.globalAlpha=1}}
// ================= OTISH
const hand=()=>[G.hero.x+58,G.hero.y-226];
function vel(a,len){const v=1330+cl(len/520)*640;return[Math.cos(a)*v,-Math.sin(a)*v]}
const JG=1350;
function firstHit(a,len){const[hx,hy]=hand(),[vx,vy]=vel(a,len);for(let t=.04;t<1.7;t+=.012){const x=hx+vx*t,y=hy+vy*t+.5*JG*t*t;if(y>GY+30)return null;for(const e of G.E){if(e.dead)continue;const lead=(e.stag>0||e.atk>=0||e.x<e.stopx?0:e.T.v*.85)*t;if(Math.abs(e.x-lead-x)<130*(e.tx||1)&&e.rig.hit(x+lead,y))return e}}return null}
function throwJ(a,len){const h=G.hero;if(G.phase!=='play'||h.dead)return;if(h.cd>0){G.buf={a,len,t:.16};return}if(G.ammo<=0){if(G.rt-(G.noA||-9)>.7){G.noA=G.rt;label(h.x+30,GY-300,'NAYZA TUGADI!','#ff8a7a',34);thump(90,.3,.08)}return}
  a=cl(a,-.75,1.25);if(!firstHit(a,len))for(const d of[.02,-.02,.04,-.04,.06,-.06,.08])if(firstHit(a+d,len)){a+=d;break}
  if(h.inj.arm>0)a+=rnd(-.05,.05);h.aim=a;h.tw=0;h.cd=h.inj.arm>0?.34:.17;G.ammo--;G.throws++;const[x,y]=hand(),[vx,vy]=vel(a,len);G.J.push({x,y,vx,vy,g:JG,t:0,near:new Map()});play('otish',.75,1.05,null,.02);thump(150,.22,.09);if(G.throws%3===1)play('kuch',.5,1,null,.4)}
function updJ(dt){for(const j of G.J){if(j.end){j.t+=dt;continue}j.t+=dt;const n=Math.ceil(Math.hypot(j.vx,j.vy)*dt/9)||1,s=dt/n;for(let i=0;i<n&&!j.end;i++){j.vy+=j.g*s;j.x+=j.vx*s;j.y+=j.vy*s;
      if(j.foe){const t=j.tg;if(j.x<=t.x+(t===G.hero?26:62)){if(t.dead){if(j.y>GY)land(j);continue}
          if(t===G.hero){const h=t.rig.hit(j.x,cl(j.y,GY-215,GY-20),16)||{part:'body',x:10,y:-300};if(h.part==='body')h.u=undefined;stick(t.rig,h,j,28,'w.jav');hurtHero(j.dmg,h.part,j);j.end=2}
          else{const M=t.rig;stick(M,{part:'shield'},j,20,'w.jav');hurtGuard(t,j.dmg*.6,null);j.end=2}}
        else for(const q of G.J)if(!q.foe&&!q.end&&Math.hypot(q.x-j.x,q.y-j.y)<34){j.end=q.end=2;spark(j.x,j.y,22);play('qalqon',.6,1.3,j.x);label(j.x,j.y-40,"HAVODA URIB TUSHIRDING! +5",'#aee8ff',28);G.coin+=5;break}}
      else for(const e of G.E){if(e.dead||j.hitE===e)continue;if(Math.abs(e.rig.root[4]-j.x)>260*(e.T.boss?1.5:1))continue;const h=e.rig.hit(j.x,j.y);if(h){const deep=!(h.part==='head'&&h.r>.86&&Math.abs(h.y)>70);j.near.delete(e);if(!deep){graze(e,{h,x:j.x,y:j.y},j);j.hitE=e;j.vy-=120;continue}hitEnemy(e,h,j);j.end=2;break}
          const w=e.rig.hit(j.x,j.y,26);if(w)j.near.set(e,{h:w,x:j.x,y:j.y});else if(j.near.has(e)){const q=j.near.get(e);j.near.delete(e);j.hitE=e;graze(e,q,j)}}
      if(!j.end&&j.y>GY+(j.gl=j.gl??rnd(-14,34)))land(j);if(j.x>G.W+200||j.x<-200)j.end=2}}
  G.J=G.J.filter(j=>j.end!==2&&!(j.end===1&&j.t>j.dt+5))}
function land(j){j.end=1;j.dt=j.t;j.a=Math.atan2(j.vy,j.vx);dust(j.x,j.y,3);play('yer',.5,1,j.x)}
// ================= ORQA QABATLAR: botlar o'zlari urushadi
const LAY=[{y0:330,y1:662,tint:'rgba(232,148,106,.30)'},{y0:560,y1:722,tint:'rgba(216,128,90,.18)'},{y0:618,y1:836,tint:'rgba(184,96,74,.12)'}];
class Duo{constructor(xf,y,s,l,giant){Object.assign(this,{xf,y,s,l,giant});this.B=this.mk(0);this.O=this.mk(1);this.t=rnd(.4,1.4);this.gap=giant?640:470}
  mk(o){const x=this.xf*G.W,W=[['saber','chop'],['spear','stab'],['saber','chop']],O=[['axe','chop'],['cleaver','chop'],['spear','stab'],['club','chop']],w=pick(o?O:W),who=this.giant?(o?'jbosh':'askar1'):o?pick(['jir','jir2','jir3']):pick(['askar1','askar2','askar3']);
    const a=new Actor(who,x+(o?1:-1)*(this.giant?0:this.s*1500),this.y+rnd(-2,2),this.s*(o||!this.giant?1:1.06),o?-1:1,{weapon:this.giant&&o?'hammer':this.giant?'saber':w[0],kind:this.giant?'chop':w[1],cloth:Math.random()*4|0,shield:!o&&(this.giant||Math.random()<.6)?pick(['round0','round1']):null});a.hp=this.giant?1e9:rnd(3,6)|0;a.o=o;if(this.giant)a.x=x+(o?1:-1)*this.s*320;return a}
  update(dt){const cx=this.xf*G.W;for(const a of[this.B,this.O]){const e=a===this.B?this.O:this.B,home=cx+(a.o?1:-1)*this.s*this.gap/2;let T,k=1-Math.exp(-dt*15);
      if(a.dead){a.ragdoll(dt);a.sync(dt);if(a.dead>3.2)a.al=cl(1-(a.dead-3.2));if(a.dead>4.3){if(a===this.B)this.B=this.mk(0);else this.O=this.mk(1)}continue}
      const d=home-a.x;if(a.atk>=0){a.atk+=dt/(this.giant?1.25:.8);T=a.atkPose(cl(a.atk));k=1-Math.exp(-dt*40);if(!a.done&&a.atk>.5){a.done=true;if(!e.dead&&Math.abs(e.x-a.x)<this.s*800)this.clash(a,e)}if(a.atk>=1)a.atk=-1}
      else if(Math.abs(d)>4){const v=Math.min(Math.abs(d),(a.stag>0?20:300*this.s*2)*dt);a.x+=Math.sign(d)*v;a.step(v*Math.sign(d)*a.f,60);T=a.walk({S:60,L:36,b:12,lean:8})}
      else if(a.stag>0){T={lean:-14,R:[110,-120],L:[-130,-40]}}else T={bob:Math.sin(a.tt*4)*3,lean:3+Math.sin(a.tt*4)*2,fl:[-34,0],fr:[34,0],R:[146,-46+8*Math.sin(a.tt*4)]};
      a.stag-=dt;a.pose(T,k);a.rig.p.sh=[118,-170];a.sync(dt)}
    this.t-=dt;if(this.t<0&&!this.B.dead&&!this.O.dead&&this.B.atk<0&&this.O.atk<0){const a=Math.random()<.5?this.B:this.O;a.atk=0;a.done=false;this.t=this.giant?rnd(1.3,2.1):rnd(.8,1.7)}}
  clash(a,e){const mx=(a.x+e.x)/2,y=this.y-this.s*320;if(Math.random()<.45){for(let i=0;i<7;i++){const q=rnd(TAU),v=rnd(80,300)*this.s*4;part({k:'s',x:mx,y,vx:Math.cos(q)*v,vy:Math.sin(q)*v,life:.2,c:'#ffe9a0',r:2,g:300,l:this.l})}e.kick(-20,-60);if(e.atk<0){e.pose({R:[120,-170],wa:-10},.6)}if(Math.random()<.35)play('qilich',.10,this.giant?.75:1,mx,.4)}
    else{e.hurt=.4;e.stag=.35;e.kick(-160,-130);e.hp--;e.x+=a.f*this.s*46;const B=e.o?BL.orc:BL.man;blood(e.x,y,a.f>0?-.5:-2.6,this.giant?16:9,420*Math.min(1.1,this.s*3),B,this.giant?.8:this.s*3.2,this.l,this.y+2);const W=mkWound('cut',rnd(-60,60),-e.rig.c.shy+rnd(0,130),rnd(-1,1),1);W.part='body';if(e.rig.w.length<5)addW(e.rig,W);if(e.hp<=0){e.rig.weapon=null;e.rig.shield=null;e.fall(pick(['back','front','back']),a.f*60*this.s*4,0)}}}
  draw(c){const o=[this.B,this.O].sort((a,b)=>(a.dead?0:1)-(b.dead?0:1));for(const a of o)a.draw(c)}}
function bgInit(){G.duo=[new Duo(.535,652,.40,0,1)];for(const x of[.07,.37,.70,.9])G.duo.push(new Duo(x,694+rnd(-3,3),.135,1));for(const x of[.44,.655,.86])G.duo.push(new Duo(x,808+rnd(-4,4),.19,2));G.rid=[];G.ridT=2;G.vol=[];G.volT=1;
  G.cl=[];for(let i=0;i<8;i++)G.cl.push({x:rnd(-200,2600),y:[70,150,240,310][i%4]+rnd(-20,20),n:i%4<2?0:i%4===2?1:2,s:[1.2,.95,.75,.6][i%4],v:[17,12,8,5][i%4],a:[.75,.7,.6,.5][i%4]});G.gull=[0,1,2,3].map(i=>({x:rnd(G.W),y:rnd(180,330),p:rnd(9)}));
  G.tuft=[];for(let i=0;i<70;i++)G.tuft.push([rnd(0,G.W),rnd(884,1075),rnd(.7,1.4),rnd(9)]);G.tuft.sort((a,b)=>a[1]-b[1]);G.em=[];for(let i=0;i<38;i++)G.em.push([rnd(G.W),rnd(1080),rnd(1,3.4),rnd(9)]);
  for(const L of LAY){L.c=document.createElement('canvas');L.x=L.c.getContext('2d')}DC.width=G.W;DC.height=240;sizeLay()}
function sizeLay(){for(const L of LAY){L.k=Math.max(.5,view.s*view.d);L.c.width=Math.ceil(G.W*L.k);L.c.height=Math.ceil((L.y1-L.y0)*L.k);HQ(L.x)}}
function banner(c,x,y,s,col){const w=wind(),t=G.t;c.lineCap='round';c.lineWidth=11*s+4;c.strokeStyle=INK;c.beginPath();c.moveTo(x,y);c.lineTo(x,y-520*s);c.stroke();c.lineWidth=11*s;c.strokeStyle='#6b4320';c.stroke();c.beginPath();const f=i=>Math.sin(t*6-i*1.1+x)*14*s*(.4+w)*i/3;c.moveTo(x+6*s,y-510*s);for(let i=1;i<=6;i++)c.lineTo(x+i*40*s,y-510*s+f(i));for(let i=6;i>=0;i--)c.lineTo(x+(i*40-(i===6?30:0))*s,y-360*s+f(i+.4));c.closePath();c.fillStyle=col;c.fill();c.lineWidth=Math.max(2.5,9*s);c.strokeStyle=INK;c.stroke();c.beginPath();c.arc(x+108*s,y-436*s+f(3),24*s,0,TAU);c.fillStyle='#e2a93f';c.fill()}
function flame(c,x,y,s){const t=G.t;for(const[k,col]of[[1,'#e2492a'],[.66,'#ff9a30'],[.36,'#ffe37c']]){const w=i=>Math.sin(t*(7+i*1.7)+i*2+x)*16*s*k,l=wind()*26*s;smoothPath(c,[[x-62*s*k,y],[x-84*s*k,y-80*s*k],[x-46*s*k+w(1)-l*.5,y-170*s*k],[x-30*s*k,y-130*s*k],[x-6*s*k+w(2)-l,y-(290+Math.sin(t*9+x)*26)*s*k],[x+34*s*k,y-140*s*k],[x+52*s*k+w(3)-l*.5,y-200*s*k],[x+86*s*k,y-80*s*k],[x+62*s*k,y]]);if(k===1){c.lineWidth=16*s;c.strokeStyle=INK;c.stroke()}c.fillStyle=col;c.fill()}}
const puff=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,2,32,32,32);g.addColorStop(0,'rgba(58,30,50,.75)');g.addColorStop(.6,'rgba(58,30,50,.45)');g.addColorStop(1,'rgba(58,30,50,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return c})();
const soft=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,2,32,32,32);g.addColorStop(0,'rgba(255,205,140,.55)');g.addColorStop(1,'rgba(255,205,140,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return c})();
function smokeCol(c,x,y,s,n=9){for(let i=0;i<n;i++){const k=((G.t*.11+i/n)%1),r=(34+k*120)*s;c.globalAlpha=(k<.1?k*10:1-k)*.75;c.drawImage(puff,x-k*170*s*(.5+wind())+Math.sin(i*2+G.t)*12*s-r,y-k*330*s-r,r*2,r*2)}c.globalAlpha=1}
const QC=['#24507f','#a83238','#3f7a44','#6a4a94'],bx=(im,y,h)=>X.drawImage(im,0,0,im.width*(G.W/2400),im.height,0,y,G.W,h),HQ=c=>{c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'};
function bgUpd(dt){for(const d of G.duo)d.update(dt);G.ridT-=dt;if(G.ridT<0){G.ridT=rnd(7,12);for(let i=0;i<3;i++)G.rid.push({x:-100-i*120-rnd(30),y:688+i*7,p:rnd(1),v:rnd(230,270),a:new Actor(pick(['askar1','askar2']),0,0,.13,1,{weapon:'spear',cloth:i})})}
  for(const r of G.rid){r.x+=r.v*dt;r.p+=dt*2.6;const b=Math.sin(r.p*TAU);r.a.x=r.x-2;r.a.y=r.y-28-b*4;r.a.pose({R:[180,-30+b*10],wa:76,L:[-50,60],lean:10,fl:[20,-20],fr:[40,-30]},.3);r.a.sync(dt)}G.rid=G.rid.filter(r=>r.x<G.W+200);
  G.volT-=dt;if(G.volT<0){G.volT=rnd(2.4,4.5);const l=Math.random()<.55,n=34;for(let i=0;i<n;i++)G.vol.push({x0:(l?rnd(.05,.4):rnd(.62,.95))*G.W,x1:(l?rnd(.6,.95):rnd(.05,.4))*G.W,t:-rnd(.5),h:rnd(105,165)})}for(const v of G.vol)v.t+=dt/1.7;G.vol=G.vol.filter(v=>v.t<1);
  for(const q of G.cl){q.x-=q.v*(.7+wind())*dt;if(q.x<-420)q.x=G.W+420}}
let fr=0;
function layers(){fr++;for(let i=0;i<3;i++){if(G.eco?[0,1,0,2][fr%4]!==i:(fr+i)%2)continue;const L=LAY[i],c=L.x;c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-over';c.clearRect(0,0,L.c.width,L.c.height);c.setTransform(L.k,0,0,L.k,0,-L.y0*L.k);
    if(i===0){for(let r=0;r<5;r++){const y=556+r*15,k=.145+r*.022;for(let j=0;j<4;j++){spr(c,'qator.b'+j,(.055+j*.115)*G.W+r*5,y+Math.abs(Math.sin(G.t*3+r+j))*-3,0,k);spr(c,'qator.j'+((r+j)%2),(.635+j*.115)*G.W-r*7,y+Math.abs(Math.sin(G.t*4+r*2+j))*-4,0,-k,k)}if(r===1)for(let j=0;j<4;j++)banner(c,(.05+j*.115)*G.W,y+4,.2,QC[j])}G.duo[0].draw(c)}
    if(i===1){for(const r of G.rid){c.save();c.translate(r.x,r.y-Math.sin(r.p*TAU)*4);c.rotate(Math.sin(r.p*TAU+.6)*.05);c.scale(.15,.15);spr(c,'ot.'+(Math.sin(r.p*TAU)>0?0:1));c.restore();r.a.draw(c,1)}banner(c,.5*G.W,700,.2,QC[1]);for(const d of G.duo)if(d.l===1)d.draw(c)}
    if(i===2){for(const d of G.duo)if(d.l===2)d.draw(c);flame(c,.55*G.W,802,.22);flame(c,.955*G.W,806,.26)}
    drawP(c,i);c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-atop';c.fillStyle=L.tint;c.fillRect(0,0,L.c.width,L.c.height)}}
function drawP(c,l){const P=G.P.filter(p=>p.l===l);if(!P.length)return;c.lineCap='round';
  for(const p of P)if(p.k==='d'){c.globalAlpha=.5*(1-p.t/p.life);const r=p.r*(1+p.t*1.6);c.drawImage(soft,p.x-r,p.y-r*.7,r*2,r*1.4)}c.globalAlpha=1;
  for(const pass of[0,1])for(const p of P)if(p.k==='b'){const v=Math.hypot(p.vx,p.vy)||1,k=Math.min(6.5,1.2+v/120),ux=p.vx/v,uy=p.vy/v,r=p.r*.78+(pass?0:1.8);c.beginPath();c.arc(p.x,p.y,r,0,TAU);c.moveTo(p.x-uy*r,p.y+ux*r);c.lineTo(p.x-ux*r*k,p.y-uy*r*k);c.lineTo(p.x+uy*r,p.y-ux*r);c.fillStyle=pass?p.c:p.d;c.fill()}
  for(const p of P)if(p.k==='s'){c.globalAlpha=1-p.t/p.life;c.beginPath();c.moveTo(p.x,p.y);c.lineTo(p.x-p.vx*.03,p.y-p.vy*.03);c.lineWidth=p.r;c.strokeStyle=p.c;c.stroke()}c.globalAlpha=1}
// ================= CHIZISH
const F=(t,x,y,sz,c='#fff3d6',al='left',ink=1,w=800)=>{X.font=`${w} ${sz}px Inter,system-ui,sans-serif`;X.textAlign=al;X.lineJoin='round';if(ink){X.lineWidth=Math.max(5,sz*.2);X.strokeStyle='#1c1018';X.strokeText(t,x,y)}X.fillStyle=c;X.fillText(t,x,y)};
function rr(x,y,w,h,r){X.beginPath();X.roundRect?X.roundRect(x,y,w,h,r):X.rect(x,y,w,h)}
function panel(x,y,w,h,c='#2a1c2ce8',b='#d8a44a'){rr(x,y,w,h,16);X.fillStyle=c;X.fill();X.lineWidth=9;X.strokeStyle='#1c1018';X.stroke();X.lineWidth=4;X.strokeStyle=b;X.stroke()}
function bar(x,y,w,h,k,c){rr(x,y,w,h,h/2);X.fillStyle='#3a2430';X.fill();X.save();X.clip();X.fillStyle=c;X.fillRect(x,y,w*cl(k),h);X.fillStyle='#ffffff40';X.fillRect(x,y,w*cl(k),h*.38);X.restore();rr(x,y,w,h,h/2);X.lineWidth=6;X.strokeStyle='#1c1018';X.stroke()}
function coinI(x,y,r){X.beginPath();X.arc(x,y,r,0,TAU);X.fillStyle='#e2a93f';X.fill();X.lineWidth=r*.26;X.strokeStyle='#1c1018';X.stroke();X.fillStyle='#8a5a1a';X.font=`800 ${r*1.1}px Inter,sans-serif`;X.textAlign='center';X.fillText('B',x,y+r*.4)}
function mini(x,y,w,k,c){X.fillStyle='#1c1018';rr(x-w/2-3,y-3,w+6,14,7);X.fill();X.fillStyle=c;rr(x-w/2,y,Math.max(4,w*cl(k)),8,4);X.fill()}
const btns=()=>{const dead=[0,1].filter(i=>!G.guards.some(g=>g.slot===i&&!g.dead)),hurt=G.guards.some(g=>!g.dead&&g.hp<g.max*.95);const B=[];
  B.push({id:'g',x:262,w:262,t:dead.length?'HIMOYACHI':'DAVOLASH',p:dead.length?50:30,on:dead.length||hurt||G.hero.hp<95,ic:'w.shield',k:.13});
  B.push({id:'h',x:540,w:262,t:'YORDAMCHI',p:40+30*(G.helpers-2),on:G.helpers<4,ic:'nberuvchi.head_n',k:.2,lv:G.helpers+'/4'});
  B.push({id:'s',x:818,w:262,t:G.smith?'USTA '+(G.smith+1):'USTA',p:70+45*G.smith,on:G.smith<5,ic:'usta.head_n',k:.2,lv:G.smith+'/5'});return B};
function buy(b){if(!b.on)return;if(G.coin<b.p){label(b.x+b.w/2,940,'TANGA YETMAYDI','#ff8a7a',28);thump(90,.3,.08);return}G.coin-=b.p;play('tanga',.9,.9);
  if(b.id==='g'){const s=[1,0].find(i=>!G.guards.some(g=>g.slot===i&&!g.dead));if(s!==undefined){G.guards=G.guards.filter(g=>g.slot!==s||g.dead);addGuard(s)}else{for(const g of G.guards)if(!g.dead){g.hp=g.max;g.rig.st=[]}G.hero.hp=Math.min(100,G.hero.hp+30);for(const g of[G.hero,...G.guards.filter(g=>!g.dead)])for(let i=0;i<8;i++)part({k:'s',x:g.x+rnd(-40,40),y:g.y-rnd(40,220),vx:0,vy:-160,life:.6,c:'#8dff9a',r:4,g:0});label(G.hero.x,GY-310,'DAVOLANDI','#8dff9a',34)}}
  if(b.id==='h'){G.helper.push(new Helper(G.helpers));G.helpers++;G.helper.sort((a,b)=>a.y-b.y);label(200,GY-280,'NAYZA TEZROQ KELADI','#aee8ff',28)}
  if(b.id==='s'){if(!G.smith)G.smithA=new Smith();G.smith++;G.cap=12+G.smith*2;label(240,GY-300,'USTA TEZROQ YASAYDI','#aee8ff',28);play('sandon',.7)}play('ushla',.6)}
function addGuard(s){const g=new Guard([520,612][s],[-16,16][s],s);G.guards.push(g);G.guards.sort((a,b)=>a.y-b.y);return g}
const rate=()=>(G.helpers*.62)*(1+.42*G.smith);
function hud(){const h=G.hero,W=G.W;X.save();X.beginPath();X.arc(84,84,64,0,TAU);X.fillStyle=G.flash>.3?'#d8483a':'#8a3a3a';X.fill();X.save();X.clip();spr(X,'sarkarda.head_'+(h.hurt>0||h.dead?'h':h.tw>=0?'a':'n'),80,96,h.hd[0]*D2R,.36);X.restore();X.lineWidth=13;X.strokeStyle='#1c1018';X.stroke();X.lineWidth=5;X.strokeStyle='#e8b84a';X.stroke();X.restore();
  bar(160,42,400,38,h.hp/100,h.hp<30?'#ff5a3a':'#e03a3a');F(String(Math.ceil(h.hp)),360,72,27,'#fff3d6','center');F('SARKARDA',164,31,22);
  for(const s of[0,1]){const g=G.guards.find(g=>g.slot===s&&!g.dead),x=162+s*204;spr(X,'w.shield',x+14,112,0,.10);bar(x+38,101,140,22,g?g.hp/g.max:0,'#4ab0ff')}
  if(G.phase==='play'||G.phase==='pause'){const T=G.tot||1,left=G.queue.length+G.E.filter(e=>!e.dead).length;panel(W/2-230,16,460,96,'#3a1420e8','#ff9a5a');F(G.wave+1+"-TO'LQIN",W/2,60,37,'#ffe0b0','center',0);F('/ 10',W/2+174,58,20,'#ffb98a','center',0);bar(W/2-190,76,380,18,left/T,'#ff7a3a')}
  panel(W-232,16,208,72);coinI(W-194,52,22);F(String(Math.floor(G.coinS??G.coin)),W-158,65,37,'#ffe6a8','left',0);
  G.top=[{id:'pause',x:W-290},{id:'mute',x:W-368},{id:'full',x:W-446}];for(const b of G.top){X.beginPath();X.arc(b.x,52,32,0,TAU);X.fillStyle='#4a3a5a';X.fill();X.lineWidth=8;X.strokeStyle='#1c1018';X.stroke();X.lineWidth=3.5;X.strokeStyle='#fff3d6';X.stroke();X.fillStyle='#fff3d6';X.strokeStyle='#fff3d6';X.lineWidth=5;X.lineCap='round';
    if(b.id==='pause'){if(G.phase==='pause'){X.beginPath();X.moveTo(b.x-9,37);X.lineTo(b.x+15,52);X.lineTo(b.x-9,67);X.fill()}else{X.fillRect(b.x-13,38,9,28);X.fillRect(b.x+4,38,9,28)}}
    if(b.id==='mute'){X.beginPath();X.moveTo(b.x-16,46);X.lineTo(b.x-8,46);X.lineTo(b.x+2,37);X.lineTo(b.x+2,67);X.lineTo(b.x-8,58);X.lineTo(b.x-16,58);X.fill();X.beginPath();if(SND.on)X.arc(b.x+4,52,11,-1,1);else{X.moveTo(b.x+8,46);X.lineTo(b.x+18,58);X.moveTo(b.x+18,46);X.lineTo(b.x+8,58)}X.stroke()}
    if(b.id==='full'){for(const[a,d]of[[-1,-1],[1,-1],[1,1],[-1,1]]){X.beginPath();X.moveTo(b.x+a*14,52+d*5);X.lineTo(b.x+a*14,52+d*14);X.lineTo(b.x+a*5,52+d*14);X.stroke()}}}
  if(G.phase==='play'){panel(16,970,230,96,G.ammo<3&&Math.sin(G.t*12)>0?'#7a1c20f0':'#2a1c2cee');F('NAYZA',232,1004,20,'#ffd98a','right',0);F(Math.floor(G.ammo)+'/'+G.cap,232,1042,33,'#fff3d6','right',0);for(let i=0;i<Math.min(7,G.ammo);i++)spr(X,'w.jav',34+i*14,1018,-1.36,.135);bar(30,1050,200,8,G.prod,'#ffd04a');
    G.btn=btns();for(const b of G.btn){const ok=b.on&&G.coin>=b.p;X.globalAlpha=b.on?1:.45;panel(b.x,970,b.w,96,ok?'#24507ff0':'#3a3444ee',ok?'#7dffa0':'#8a8090');X.save();rr(b.x+8,978,76,80,10);X.clip();spr(X,b.ic,b.x+46,b.id==='g'?1022:1024,0,b.k);X.restore();F(b.t,b.x+92,1008,22,'#fff3d6','left',0);if(b.on){coinI(b.x+108,1037,14);F(String(b.p),b.x+130,1048,30,ok?'#ffe6a8':'#ff9a8a','left',0)}else F("TO'LIQ",b.x+92,1046,22,'#cfc6d8','left',0);if(b.lv)F(b.lv,b.x+b.w-14,1047,19,'#cfe0f0','right',0);X.globalAlpha=1}}}
function world(){const W=G.W,t=G.t;bx(IM.sky,0,620);
  for(const q of G.cl){X.globalAlpha=q.a;spr(X,'bulut.'+q.n,q.x,q.y,0,q.s)}X.globalAlpha=1;
  X.lineCap='round';X.strokeStyle='#4a2438';X.lineWidth=3.4;for(const g of G.gull){g.x-=.5;if(g.x<-40)g.x=W+60;const u=Math.sin(t*7+g.p)*9,y=g.y+Math.sin(t*.7+g.p)*14;X.beginPath();X.moveTo(g.x-19,y-u);X.quadraticCurveTo(g.x-8,y-6-u*.4,g.x,y);X.quadraticCurveTo(g.x+8,y-6-u*.4,g.x+19,y-u);X.stroke()}
  X.fillStyle='#ffe9c0';for(let i=0;i<46;i++){const y=470+(i*i*.05),l=(18+i*1.4)*(.5+.5*Math.sin(t*1.3+i*2.1)),x=((i*397.3+t*(4+i*.5)*(i%2?1:-1))%(W+100)+W+100)%(W+100)-50;if(l>4){X.globalAlpha=.42;X.fillRect(x,y,l,2.4)}}X.globalAlpha=1;
  [[.47,.24],[.57,.3],[.69,.36],[.82,.42],[.955,.38]].forEach(([x,s],i)=>{spr(X,'kema',x*W,506+Math.sin(t*1.1+i)*3.5,Math.sin(t*.8+i*2)*.022,s)});smokeCol(X,.835*W,430,.9);smokeCol(X,.965*W,440,.55,7);flame(X,.815*W,476,.24);flame(X,.96*W,470,.2);
  bx(IM.p3,515,200);const Lr=(i)=>{const L=LAY[i];if(G.shake>.2){X.drawImage(L.c,0,L.y0,L.c.width/L.k,L.c.height/L.k);return}X.save();X.setTransform(1,0,0,1,Math.round(view.ox*view.d),Math.round((view.oy+L.y0*view.s)*view.d));X.drawImage(L.c,0,0);X.restore()};Lr(0);X.strokeStyle='#5a2a30';X.lineWidth=2.2;X.beginPath();for(const v of G.vol)if(v.t>0){const f=k=>[lerp(v.x0,v.x1,k),560-Math.sin(k*Math.PI)*v.h],a=f(v.t),b=f(Math.max(0,v.t-.022));X.moveTo(...a);X.lineTo(...b)}X.stroke();
  bx(IM.p2,612,220);Lr(1);bx(IM.p1,722,240);Lr(2);smokeCol(X,.55*W,770,.5,7);
  bx(IM.p0,844,236);for(let i=0;i<3;i++){const x=((i*900-t*26)%(W+900)+W+900)%(W+900)-450;X.fillStyle='rgba(40,10,40,.10)';X.beginPath();X.ellipse(x,960,360,46,0,0,TAU);X.fill()}
  X.drawImage(DC,0,840,W,240);const w=wind();X.lineCap='round';X.strokeStyle='#5a3a2a';X.lineWidth=3.2;X.beginPath();for(const[x,y,s,p]of G.tuft){const b=(w*15+Math.sin(t*4+p)*4)*s;for(const k of[-1,0,1]){X.moveTo(x+k*5*s,y);X.quadraticCurveTo(x+k*7*s-b*.3,y-10*s,x+k*10*s-b,y-19*s)}}X.stroke();
  const L=[...(G.smithA?[G.smithA]:[]),...G.helper,...G.guards,G.hero,...G.E].sort((a,b)=>(a.dead&&!b.dead?-1:b.dead&&!a.dead?1:a.y-b.y));
  for(const j of G.J)if(j.end===1){X.globalAlpha=cl(5-(j.t-j.dt));spr(X,'w.jav',j.x-Math.cos(j.a)*290*JK,j.y-Math.sin(j.a)*290*JK,j.a+Math.sin((j.t-j.dt)*50)*.07*Math.exp(-(j.t-j.dt)*7),JK);X.globalAlpha=1}
  for(let i=0;i<3;i++)spr(X,'w.jav',24+i*11,GY-66,-1.5+i*.04,.3);
  for(const a of L)a.draw(X);drawGib();
  for(const j of G.J)if(!j.end){const a=Math.atan2(j.vy,j.vx),l=Math.min(300,j.t*1500);X.save();X.translate(j.x,j.y);X.rotate(a);const g=X.createLinearGradient(-l-150,0,-110,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,j.foe?'rgba(255,120,90,.55)':'rgba(255,255,255,.6)');X.fillStyle=g;X.beginPath();X.moveTo(-l-150,0);X.lineTo(-110,-5);X.lineTo(-110,5);X.fill();X.scale(JK,JK);X.translate(-330,0);spr(X,'w.jav');X.restore()}
  drawP(X,'main');
  for(const e of G.E)if(!e.dead)mini(e.T.beast?e.rig.root[4]:e.x-4,Math.max(130,headY(e)+18),e.T.boss?110:50,e.hp/e.max,'#8ad03a');for(const g of G.guards)if(!g.dead)mini(g.x+4,g.y-248,58,g.hp/g.max,'#4ab0ff');if(!G.hero.dead)mini(G.hero.x-6,G.hero.y-318,80,G.hero.hp/100,'#ff4a4a');
  X.fillStyle='#ffc060';for(const e of G.em){const x=((e[0]-t*(40+e[2]*26)*(.4+w))%(W+20)+W+20)%(W+20),y=((e[1]-t*14+Math.sin(t+e[3])*20)%1080+1080)%1080;X.globalAlpha=.35+.3*Math.sin(t*3+e[3]);X.beginPath();X.arc(x,y,e[2],0,TAU);X.fill()}X.globalAlpha=1;
  if(G.drag&&G.drag.len>30&&G.phase==='play'){const[hx,hy]=hand(),[vx,vy]=vel(G.drag.a,G.drag.len);X.fillStyle='#fff';for(let i=1;i<13;i++){const q=i*.045,x=hx+vx*q,y=hy+vy*q+.5*JG*q*q;if(y>GY)break;X.globalAlpha=.85-i*.06;X.beginPath();X.arc(x,y,6.5-i*.32,0,TAU);X.fill()}X.globalAlpha=1}
  if(G.trail&&G.trail.length>1){X.lineCap='round';for(let i=1;i<G.trail.length;i++){const a=G.trail[i-1],b=G.trail[i],k=1-(G.rt-b[2])/.28;if(k<=0)continue;X.globalAlpha=k*.5;X.lineWidth=20*k;X.strokeStyle='#fff';X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke()}X.globalAlpha=1}
  for(const q of G.txt){const k=q.k,s=k<.12?.6+k/.12*.55:1.15-Math.min(.15,(k-.12)*1.5);X.globalAlpha=k>.75?1-(k-.75)/.35:1;X.save();X.translate(q.x,q.y-ease(k)*46);X.scale(s,s);F(q.t,0,0,q.sz,q.c,'center');X.restore()}X.globalAlpha=1;
  for(const f of G.fly)if(f.t>0)coinI(f.x,f.y,12)}
function drawGib(){for(const g of G.gib){X.globalAlpha=cl(7-g.t);X.save();X.translate(g.x,g.y);X.rotate(g.a);if(g.k==='head'){X.scale(-g.sx,g.s);const o={st:g.st,w:g.w,B:BL.orc,down:0,mat:()=>mT(0,0)};Rig.prototype.under.call(o,X,'head');spr(X,g.who+'.head_h');X.fillStyle=BL.orc[0];X.beginPath();X.ellipse(0,AT.cfg[g.who].hh*.98,46,16,0,0,TAU);X.fill();X.lineWidth=9;X.strokeStyle=INK;X.stroke();Rig.prototype.over.call(o,X,'head')}else if(g.k==='arm'){X.scale(g.s,g.s);limb(X,[[-90,0],[-45,-4],[0,0]],g.w[1],g.w[2],g.skin);X.fillStyle=BL.orc[0];X.beginPath();X.ellipse(-92,0,15,g.w[1]*.5,0,0,TAU);X.fill();X.lineWidth=8;X.stroke();spr(X,g.who+'.open')}else spr(X,g.n,0,0,0,g.s);X.restore()}X.globalAlpha=1}
function updMisc(dt){for(const p of G.P){p.t+=dt;p.vy+=p.g*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.k==='b'&&p.vy>0&&p.y>p.gy){p.t=99;if(p.l==='main'&&Math.random()<.5)splat(p.x,p.gy,p.r*rnd(1,2),p.c)}}G.P=G.P.filter(p=>p.t<p.life);
  for(const g of G.gib){g.t+=dt;if(!g.rest){g.vy+=1600*dt;g.x+=g.vx*dt;g.y+=g.vy*dt;g.a+=g.va*dt;if(g.k!=='w'&&Math.random()<dt*40)part({k:'b',x:g.x,y:g.y,vx:rnd(-60,60),vy:rnd(-60,60),r:rnd(2,5),c:BL.orc[0],d:BL.orc[1],life:2,gy:g.gy});const b=g.k==='head'?AT.cfg[g.who].hh*g.s*.8:8;if(g.y>g.gy-b){g.y=g.gy-b;if(g.vy>160){g.vy*=-.34;g.va*=.55;g.vx*=.6;dust(g.x,g.gy,2)}else{g.rest=1;if(g.k==='head')play('yiqildi',.35,1.5,g.x)}}}}G.gib=G.gib.filter(g=>g.t<7);
  for(const q of G.txt)q.k+=dt/1.05;G.txt=G.txt.filter(q=>q.k<1.1);
  for(const f of G.fly){f.t+=dt;if(f.t<0)continue;if(f.t<.45){f.vy+=1500*dt;f.x+=f.vx*dt;f.y+=f.vy*dt;if(f.y>GY){f.y=GY;f.vy*=-.4}}else{const k=1-Math.exp(-dt*9);f.x=lerp(f.x,G.W-194,k);f.y=lerp(f.y,52,k);if(f.y<92){f.done=1;if(f.v)G.coin+=f.v;play('tanga',.4,1.1,null,.06)}}}G.fly=G.fly.filter(f=>!f.done);
  dcT+=dt;if(dcT>2){dcT=0;D.globalCompositeOperation='destination-out';D.fillStyle='rgba(0,0,0,.05)';D.fillRect(0,0,DC.width,DC.height);D.globalCompositeOperation='source-over'}G.coinS=lerp(G.coinS??G.coin,G.coin,.2);if(Math.abs(G.coinS-G.coin)<.6)G.coinS=G.coin}
// ================= TO'LQINLAR
function startWave(n){G.wave=n;const[s,g]=WAVES[n];G.queue=[...s];G.tot=s.length;G.gapT=n?1.6:2.2;G.gapB=g;G.phase='play';G.brk=0;G.title={t:n+1+"-TO'LQIN",s:n===9?"Oxirgi jang. Vatan uchun!":n===4?"Boshliq keldi!":["Chopqirlar kelyapti","Bosh va ko'zga nishon ol","Yugurik va nayzalilar","Osmonga ham qara","","Semizlar sekin, lekin kuchli","Tanglik kuchaydi","Hammasi birdan","So'nggi marra oldidan"][n]||'',k:0};play('shox',.8);music(n===4||n===9?'m_boss':'m_jang')}
function reset(){const keep=G.wave;Object.assign(G,{coin:60,ammo:10,cap:12,helpers:2,smith:0,smithA:null,E:[],J:[],P:[],gib:[],txt:[],fly:[],kills:0,heads:0,throws:0,hits:0,prod:0,coinS:60,queue:[],guards:[],helper:[new Helper(0),new Helper(1)],hero:new Hero(),slow:0});addGuard(0).x=520;addGuard(1).x=612;for(const h of G.helper)h.x=h.x0;D.clearRect(0,0,DC.width,DC.height)}
function snapshot(){G.save={coin:G.coin,helpers:G.helpers,smith:G.smith}}
function retry(){const s=G.save,w=G.wave;reset();if(s){G.coin=Math.max(s.coin,60);while(G.helpers<s.helpers){G.helper.push(new Helper(G.helpers));G.helpers++}if(s.smith){G.smith=s.smith;G.smithA=new Smith();G.cap=12+G.smith*2}}G.ammo=G.cap;startWave(w)}
function update(dt){G.t+=dt;bgUpd(dt);for(const a of G.helper)a.update(dt);if(G.smithA)G.smithA.update(dt);for(const g of G.guards)g.update(dt);G.guards=G.guards.filter(g=>g.al>0);G.hero.update(dt);for(const e of G.E)e.update(dt);G.E=G.E.filter(e=>e.al>0);while(G.E.filter(e=>e.dead).length>9)G.E.splice(G.E.findIndex(e=>e.dead),1);updJ(dt);updMisc(dt);
  if(G.phase==='play'){if(G.buf){G.buf.t-=dt;if(G.hero.cd<=0){const b=G.buf;G.buf=null;throwJ(b.a,b.len)}else if(G.buf.t<0)G.buf=null}
    if(G.ammo<G.cap){G.prod+=rate()*dt;if(G.prod>=1){G.prod-=1;G.ammo++;const h=G.helper.filter(h=>h.g<0);if(h.length)pick(h).g=0;play('ushla',.16,1,120)}}else G.prod=0;
    if(G.queue.length){G.gapT-=dt;if(G.gapT<0&&G.E.filter(e=>!e.dead).length<12){const e=new Enemy(G.queue.shift(),G.wave);G.E.push(e);G.gapT=G.gapB*rnd(.65,1.3);if(e.T.boss){play('boss',1);G.shake=14;G.title={t:G.wave===9?"ZUG'UM":'BOSHLIQ',s:"Boshi va ko'ziga ur",k:0};duck(.4,1)}else if(e.ty_==='u')play('uchar',.4,1,e.x);else if(e.ty_==='s')play('semiz',.4,1,e.x)}}
    else if(G.E.every(e=>e.dead)){G.brk+=dt;if(G.brk>1.4&&!G.clr){G.clr=1;G.hero.hp=Math.min(100,G.hero.hp+12);for(const g of G.guards)if(!g.dead)g.hp=Math.min(g.max,g.hp+25);const b=15+G.wave*5;G.coin+=b;play('galaba',.55);if(G.wave<9){G.title={t:"TO'LQIN QAYTARILDI",s:'+'+b+' tanga. Himoyani kuchaytir!',k:0};music('m_sokin')}else{G.phase='win';G.endT=0;play('galaba',1);music('m_sokin');try{localStorage.borono10=1}catch(e){}}}
      if(G.brk>6&&G.phase==='play'){G.clr=0;snapshot();startWave(G.wave+1)}}
    if(G.hero.hp<30){G.hb=(G.hb||0)-dt;if(G.hb<0){G.hb=.85;thump(62,.7,.12);setTimeout(()=>thump(54,.5,.12),170)}}}
  if(G.title){G.title.k+=dt;if(G.title.k>2.6)G.title=null}if(G.endT!==undefined)G.endT+=dt}
// ================= EKRANLAR
function overlay(){const W=G.W,h=G.hero;if(G.flash>0||h.hp<30&&G.phase==='play'){const a=Math.max(G.flash*.55,h.hp<30?.22+.12*Math.sin(G.t*7):0),g=X.createRadialGradient(W/2,540,420,W/2,540,1120);g.addColorStop(0,'rgba(150,0,10,0)');g.addColorStop(1,`rgba(150,0,10,${a})`);X.fillStyle=g;X.fillRect(0,0,W,1080)}
  if(G.title&&G.phase==='play'){const k=G.title.k,a=k<.25?k/.25:k>2.1?(2.6-k)/.5:1,s=1+(1-ease(k/.3))*.6;X.globalAlpha=cl(a);X.save();X.translate(W/2,330);X.scale(s,s);F(G.title.t,0,0,92,'#ffe0a0','center');F(G.title.s,0,58,36,'#fff3d6','center');X.restore();X.globalAlpha=1}
  if(G.phase==='play'&&G.wave===0&&G.throws<3&&G.t>1){const k=(G.t*.7)%1.25,q=smooth(k/.7),x=lerp(620,930,q),y=lerp(640,560,q)-Math.sin(q*Math.PI)*26;X.globalAlpha=k<.95?1:cl(1-(k-.95)/.2);X.strokeStyle='#fff';X.lineCap='round';X.lineWidth=18;X.globalAlpha*=.45;X.beginPath();X.moveTo(620,640);X.quadraticCurveTo((620+x)/2,(640+y)/2-20,x,y);X.stroke();X.globalAlpha=k<.95?1:cl(1-(k-.95)/.2);finger(x,y);X.globalAlpha=1;F("Ekranni sidir: nayza o'sha tomonga uchadi",W/2,760,36,'#fff3d6','center')}
  G.ui=[];const btn=(id,t,x,y,w,c='#b3262e')=>{const p=1+Math.sin(G.rt*3)*.012;X.save();X.translate(x,y);X.scale(p,p);panel(-w/2,-48,w,96,c,'#ffd98a');F(t,0,15,42,'#fff3d6','center',0);X.restore();G.ui.push({id,x:x-w/2,y:y-48,w,h:96})};
  if(G.phase==='menu'){const g=X.createLinearGradient(0,0,0,1080);g.addColorStop(0,'rgba(20,6,20,.55)');g.addColorStop(.6,'rgba(20,6,20,.12)');g.addColorStop(1,'rgba(20,6,20,.55)');X.fillStyle=g;X.fillRect(0,0,W,1080);F('BORONO',W/2,330,190,'#ffd070','center');F('VATAN HIMOYASI',W/2,400,46,'#fff3d6','center');btn('start',SND.busy?'YUKLANMOQDA':'JANGNI BOSHLA',W/2,540,480);F("Ekranni sidir, nayza ot. Tez-tez sidirsang, tez-tez otasan.",W/2,690,34,'#fff3d6','center');F("Tangaga himoyachi, yordamchi va usta chaqir.",W/2,738,34,'#ffe0a0','center');F('18+',W-70,1040,34,'#ff8a7a','center')}
  if(G.phase==='pause'){X.fillStyle='rgba(20,6,20,.6)';X.fillRect(0,0,W,1080);F('PAUZA',W/2,420,110,'#ffe0a0','center');btn('resume','DAVOM ETISH',W/2,560,430);btn('restart','BOSHIDAN',W/2,690,430,'#3a3444')}
  if((G.phase==='win'||G.phase==='lose')&&G.endT>1.6){const a=cl((G.endT-1.6)/.6);X.globalAlpha=a;X.fillStyle=G.phase==='win'?'rgba(30,14,6,.62)':'rgba(30,2,8,.68)';X.fillRect(0,0,W,1080);F(G.phase==='win'?"G'ALABA!":'SARKARDA YIQILDI',W/2,330,G.phase==='win'?150:104,G.phase==='win'?'#ffd070':'#ff8a7a','center');F(G.phase==='win'?"O'nta to'lqin qaytarildi. Borono tirik.":G.wave+1+"-to'lqin",W/2,410,42,'#fff3d6','center');
    [["O'ldirildi",G.kills],['Boshga',G.heads],['Aniqlik',(G.throws?Math.round(G.hits/G.throws*100):0)+'%']].forEach(([t,v],i)=>{const x=W/2+(i-1)*300;F(String(v),x,540,72,'#ffe6a8','center');F(t,x,588,30,'#fff3d6','center')});if(G.phase==='lose')btn('retry',"SHU TO'LQINDAN",W/2-250,730,460);btn('restart','BOSHIDAN',W/2+(G.phase==='lose'?250:0),730,430,'#3a3444');X.globalAlpha=1}}
function finger(x,y){X.save();X.translate(x,y);X.rotate(-.25);smoothPath(X,[[-10,2],[0,-12],[13,0],[16,48],[52,58],[58,96],[40,126],[4,126],[-26,96],[-34,66],[-12,70]]);X.fillStyle='#ffe9d8';X.fill();X.lineWidth=7;X.strokeStyle='#1c1018';X.stroke();X.restore()}
// ================= BARMOQ
let view={s:1,ox:0,oy:0,rot:false};
function pos(ev){let x=ev.clientX,y=ev.clientY;if(view.rot){const t=x;x=y;y=innerWidth-t}return[(x-view.ox)/view.s,(y-view.oy)/view.s]}
const inR=(b,x,y,h=96)=>x>=b.x&&x<=b.x+b.w&&y>=(b.y??970)&&y<=(b.y??970)+(b.h||h);
async function act(id){if(id==='start'){if(SND.busy)return;SND.busy=1;try{const p=document.documentElement.requestFullscreen;if(p&&matchMedia('(pointer:coarse)').matches)await p.call(document.documentElement).catch(()=>{})}catch(e){}try{await sndStart()}catch(e){}SND.busy=0;reset();G.t=0;snapshot();startWave(0)}
  if(id==='resume'){G.phase='play';SND.ctx&&SND.ctx.resume()}if(id==='restart'){reset();snapshot();startWave(0)}if(id==='retry')retry();
  if(id==='pause'){if(G.phase==='play'){G.phase='pause'}else if(G.phase==='pause')G.phase='play'}if(id==='mute')mute();if(id==='full'){try{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>{})}catch(e){}}}
cv.addEventListener('pointerdown',ev=>{ev.preventDefault();if(SND.ctx&&SND.ctx.state!=='running')SND.ctx.resume();const[x,y]=pos(ev);for(const b of G.ui||[])if(inR(b,x,y))return act(b.id);if(G.phase!=='menu')for(const b of G.top||[])if(Math.hypot(x-b.x,y-52)<40)return act(b.id);if(G.phase!=='play')return;for(const b of G.btn||[])if(inR(b,x,y))return buy(b);
  try{cv.setPointerCapture(ev.pointerId)}catch(e){}G.drag={id:ev.pointerId,x0:x,y0:y,x,y,mx:x,my:y,len:0,a:.1};G.trail=[[x,y,G.rt]]});
cv.addEventListener('pointermove',ev=>{const d=G.drag;if(!d||d.id!==ev.pointerId)return;const E=ev.getCoalescedEvents?ev.getCoalescedEvents():[ev];for(const e of E.length?E:[ev]){const[x,y]=pos(e);d.x=x;d.y=y;G.trail.push([x,y,G.rt]);if(x>d.mx){d.mx=x;d.my=y}
    if(d.mx-x>42&&d.mx-d.x0>80){fire(d,d.mx,d.my);d.x0=d.mx=x;d.y0=d.my=y;d.back=1}else if(d.back&&x<d.x0){d.x0=d.mx=x;d.y0=d.my=y}
    else if(!d.back&&x<d.x0){d.x0=d.mx=x;d.y0=d.my=y}}
  const L=Math.hypot(d.mx-d.x0,d.my-d.y0);d.len=L;if(L>30){d.a=Math.atan2(d.y0-d.my,d.mx-d.x0);G.hero.aim=cl(d.a,-.7,1.2)}if(G.trail.length>40)G.trail.splice(0,G.trail.length-40)});
function fire(d,x,y){const L=Math.hypot(x-d.x0,y-d.y0);if(L<40)return;throwJ(Math.atan2(d.y0-y,x-d.x0),L)}
function up(ev){const d=G.drag;if(!d||d.id!==ev.pointerId)return;G.drag=null;if(ev.type==='pointerup')fire(d,d.mx,d.my)}
cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('contextmenu',e=>e.preventDefault());document.addEventListener('touchmove',e=>e.preventDefault(),{passive:false});
addEventListener('keydown',e=>{if(e.key==='p'||e.key==='Escape')act('pause');if(e.key==='m')act('mute');if(G.phase==='play'&&'123'.includes(e.key)&&G.btn)buy(G.btn[+e.key-1])});
document.addEventListener('visibilitychange',()=>{if(document.hidden){if(G.phase==='play')G.phase='pause';SND.ctx&&SND.ctx.suspend()}else SND.ctx&&SND.ctx.resume()});
function resize(){const vw=innerWidth,vh=innerHeight,rot=vh>vw*1.15&&vw<900,w=rot?vh:vw,h=rot?vw:vh;view.rot=rot;cv.style.width=w+'px';cv.style.height=h+'px';cv.style.transform=rot?`translate(${vw}px,0) rotate(90deg)`:'none';const as=w/h,W=Math.round(cl(1080*as,1920,2400));view.s=Math.min(w/W,h/1080);view.ox=(w-W*view.s)/2;view.oy=(h-1080*view.s)/2;const d=Math.min(devicePixelRatio||1,Math.sqrt(4.2e6/(w*h)))*G.q;view.d=d;cv.width=Math.round(w*d);cv.height=Math.round(h*d);HQ(X);if(W!==G.W||!G.duo){G.W=W;if(G.duo||G.phase!=='load'){bgInit()}}else if(LAY[0].c)sizeLay()}
addEventListener('resize',()=>{resize()});
function render(){const k=view.d;X.setTransform(1,0,0,1,0,0);X.fillStyle='#1a0d16';X.fillRect(0,0,cv.width,cv.height);layers();X.setTransform(view.s*k,0,0,view.s*k,view.ox*k,view.oy*k);X.save();X.beginPath();X.rect(0,0,G.W,1080);X.clip();X.save();const s=G.shake;if(s>.2){X.translate(G.W/2,540);X.scale(1+s*.0012,1+s*.0012);X.translate(-G.W/2+Math.sin(G.rt*71)*s*.8,-540+Math.cos(G.rt*83)*s*.7)}world();X.restore();if(G.phase!=='menu')hud();overlay();X.restore()}
let last=0,slowF=0,acc=0,cnt=0;
function frame(ts){requestAnimationFrame(frame);let dt=Math.min(.05,(ts-last)/1000||.016);last=ts;if(G.manual)return;G.rt+=dt;acc+=dt;cnt++;if(acc>2.5){const f=cnt/acc;G.fps=f;if(G.phase==='play'&&G.t>5){if(f<45)slowF++;else slowF=0;if(slowF>1){slowF=0;if(!G.eco)G.eco=1;else if(f<30&&G.q>.85){G.q=.85;resize()}}}acc=cnt=0}
  tick(dt);render()}
function tick(dt){G.shake*=Math.exp(-dt*8);G.flash=Math.max(0,G.flash-dt*2.2);if(G.phase==='pause')return;let k=1;if(G.slow>0){G.slow-=dt;k=.28}const d=dt*k;d>.026?(update(d/2),update(d/2)):update(d)}
const IM={};
async function boot(){const pr=document.getElementById('pr');let n=0;const tot=SFX.length+9,tk=()=>{n++;pr.style.width=n/tot*100+'%'};const im=u=>new Promise((r,j)=>{const i=new Image();i.onload=()=>{tk();r(i)};i.onerror=j;i.src=u});
  const A=await(await fetch('atlas.json')).json();tk();AT.sp=A.sp;AT.cfg=A.cfg;AT.img=await Promise.all(Array.from({length:A.pages},(_,i)=>im('a'+i+'.webp')));const[sky,p0,p1,p2,p3]=await Promise.all(['sky.jpg','p0.webp','p1.webp','p2.webp','p3.webp'].map(im));Object.assign(IM,{sky,p0,p1,p2,p3});await sndLoad(tk);try{await document.fonts.load('800 40px Inter')}catch(e){}
  resize();if(!G.duo)bgInit();reset();G.phase='menu';document.getElementById('ld').remove();requestAnimationFrame(frame)}
boot().catch(e=>{document.getElementById('lt').textContent="Yuklanmadi. Sahifani yangila. ("+e.message+")"});
