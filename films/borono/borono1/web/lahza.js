// KATTA LAHZALAR: kema qirg'oqqa urilib yoriladi, dev ko'tariladi, fillar bostiradi, manjaniqlar otadi
function lzStart(s){for(const k of s.split(',')){if(!k)continue;
  if(k==='kema')G.later.push({t:4,f:()=>{G.lz.push({k,t:0});play('shox',1,.55)}});
  if(k==='dev')G.later.push({t:3,f:()=>{const e=new Enemy('V',G.wave);e.x=G.WW-260;e.y=GY;e.ln_=1;e.rise=2.6;e.jy=560;e.stag=2.8;e.vx=0;G.E.push(e);G.title={t:'DEV KO\'TARILDI',s:"Ko'zi zaif. Oyog'iga urib tiz cho'ktir",k:0};G.shake=26;play('dev',1);play('yer',1,.5,e.x)}});
  if(k==='fil')G.later.push({t:9,f:()=>{G.title={t:'FILLAR KELDI!',s:'Borono yordamga yetib keldi',k:0};G.lz.push({k,t:0,x:-260,hit:new Set(),dy:-6},{k,t:0,x:-640,hit:new Set(),dy:26});play('fil',1);play('galaba',.5)}});
  if(k==='manj')G.later.push({t:6,f:()=>{G.title={t:'MANJANIQLAR!',s:'Ulkan toshlar dushman ustiga',k:0};G.lz.push({k,t:0,x:-200,to:760,cd:1.6},{k,t:0,x:-520,to:1010,cd:3.1});play('shox',1,.8)}})}}
const BOLAKTOSH={w:{blast:170,dm:120,v:[1,1],pj:'tosh',k:.42,rot:1,id:'tosh'}};
function lzUpd(dt){if(!G.lz)G.lz=[];for(const L of G.lz){L.t+=dt;
    if(L.k==='kema'){if(L.t>2.6&&!L.broke){L.broke=1;const x=G.WW-330;G.shake=34;G.stop=.09;G.flash=.3;dust(x,GY,40);play('kema',1);spark(x,GY-120,40,'#e8d8b0');play('yer',1,.45,x);play('suyak',1,.5,x);play('qadam',1,.5,x);for(let i=0;i<26;i++)part({k:'s',x:x+rnd(-160,160),y:GY-rnd(20,120),vx:rnd(-300,300),vy:rnd(-800,-200),life:rnd(.5,1),c:'#d8f0ff',r:rnd(4,9),g:1500});
          for(let i=0;i<7;i++){G.later.push({t:.1+i*.16,f:()=>{const q=new Enemy(['c','i','j','c','k','i','y'][i],G.wave);q.x=x+rnd(-60,120);q.ln_=i%3;q.y=GY+lanes[q.ln_];if(!q.T.beast){q.air=1;q.jy=-90;q.vy=-rnd(300,560)}G.E.push(q)}})}label(x,GY-430,'KEMA YORILDI!','#ffe27a',52)}if(L.t>16)L.dead=1}
    if(L.k==='fil'){L.x+=FIL_V*dt;const s=Math.floor(L.x/(FIL_V*FIL_T/4));if(s!==L.s){L.s=s;const n=((s%4)+4)%4,hx=[-410,290,-280,420][[0,3,2,1][n]];G.shake=Math.max(G.shake,6);dust(L.x+(hx+350)*.19,GY+L.dy,3);play('qadam',.7,.6,L.x,.1);if(s%17===6){play('fil',.6,rnd(.9,1.1),L.x,1.5);L.tr=1.3}}L.tr=Math.max(0,(L.tr||0)-dt);
      for(const e of G.E){if(e.dead||e.dig||L.hit.has(e)||e.T.beast==='uch')continue;if(e.x-L.x<170&&e.x-L.x>-60){L.hit.add(e);blood(e.x,e.y-90,-1,16,600,BL.orc);hurtE(e,e.T.boss||e.T.big?e.max*.12:200,{vx:1100,vy:-900,boom:1});play('sanch',.8,.7,e.x)}}if(L.x>G.WW+400)L.dead=1}
    if(L.k==='manj'){manjYasa(L);const moving=L.x<L.to;if(moving)L.x+=170*dt;else{L.cd-=dt;if(L.fr>=0){L.fr+=dt;
        if(!L.shot&&L.fr>=.15){L.shot=1;const t=alive().filter(e=>!e.dig&&e.x<G.WW-40),e=t.length?pick(t):{x:G.WW*.7,y:GY,T:{}},p=manjUch(L,manjA(L)),x=p[0],y=p[1],T=1.25,g=900;G.J.push({w:BOLAKTOSH.w,ch:1,x,y,vx:(e.x-(e.T.v||0)*T*.6-x)/T,vy:(e.y-40-y-.5*g*T*T)/T,g,t:0,a:0,near:new Map(),hs:new Set()});G.shake=Math.max(G.shake,10);dust(L.x,GY-60,8);play('yer',.4,1.4,x)}
        if(L.fr>3)L.fr=-1}
      if(L.cd<=0){if(alive().some(e=>!e.dig&&e.x<G.WW-40)){L.fr=0;L.shot=0;L.cd=3.4;play('manj',1,1,L.x)}else L.cd=.5}}
      manjOdam(L,dt,moving||L.to<0);
      if(L.t>26){L.to=-900;L.x-=340*dt;L.fr=-1;if(L.x<-500)L.dead=1}}}
  G.lz=G.lz.filter(L=>!L.dead)}
// ================= JONLI CHIZISH: hammasi bo'laklardan, har qismi o'z harakati bilan
const FIL_V=260,FIL_T=.92;
const chiziq=(c,a,b,w,col)=>{c.lineCap='round';c.beginPath();c.moveTo(...a);c.lineTo(...b);c.lineWidth=w+22;c.strokeStyle=INK;c.stroke();c.lineWidth=w;c.strokeStyle=col;c.stroke()};
function bayroqcha(c,x,y,w,h,t,col){const f=i=>Math.sin(t*9-i*1.15)*26*i/6;c.beginPath();c.moveTo(x,y);for(let i=1;i<=6;i++)c.lineTo(x-i*w/6,y+f(i)+i*h*.04);for(let i=6;i>=0;i--)c.lineTo(x-i*w/6+(i===6?44:0),y+h-i*h*.04+f(i+.5)-(i===6?h*.34:0));c.closePath();c.fillStyle=col;c.fill();c.lineWidth=13;c.lineJoin='round';c.strokeStyle=INK;c.stroke()}
function filOyoq(c,hx,u,far,boby){const D=.62,S=FIL_V/.19*FIL_T*D;u=((u%1)+1)%1;let x,y=0,q=0;if(u<D)x=S/2-S*u/D;else{q=(u-D)/(1-D);x=-S/2+S*smooth(q);y=-Math.sin(q*Math.PI)*190}
  const col=far?'#6c657c':'#8d8794',hip=[hx,-690+boby],foot=[hx+x,y-52],bend=Math.sin(q*Math.PI),front=hx>0,knee=[(hip[0]+foot[0])/2+(front?92:-70)*bend+14,(hip[1]+foot[1])/2-20*bend];
  oyoq(c,hip,knee,foot,far?236:262,col);const sq=u<.08?1.16-u*2:1,fx=foot[0],fy=foot[1];c.save();c.translate(fx,fy+52);c.rotate(q?Math.sin(q*Math.PI*2)*-.22:0);c.scale(sq,2-sq);
  c.beginPath();c.moveTo(-100,-118);c.quadraticCurveTo(0,-146,100,-118);c.lineTo(122,0);c.quadraticCurveTo(0,26,-126,0);c.closePath();c.fillStyle=col;c.fill();c.lineWidth=19;c.lineJoin='round';c.strokeStyle=INK;c.stroke();
  for(const k of[-66,2,68]){c.beginPath();c.ellipse(k,-6,31,23,0,Math.PI,TAU);c.closePath();c.fillStyle='#efe3c2';c.fill();c.lineWidth=9;c.stroke()}
  c.fillStyle='#5a6272';c.fillRect(-106,-190,214,60);c.lineWidth=12;c.strokeRect(-106,-190,214,60);c.fillStyle='#e2a93f';for(const k of[-58,0,58]){c.beginPath();c.arc(k,-160,13,0,TAU);c.fill()}c.restore()}
function filChiz(L){const t=L.t,u=L.x/(FIL_V*FIL_T),s=.19,w=u*TAU*2,bob=-Math.abs(Math.sin(w))*30+12,pitch=Math.sin(w+.5)*.022,tr=cl((L.tr||0)/1.3),kar=Math.sin(Math.min(1,(1.3-(L.tr||0))/.35)*Math.PI/2)*(tr>0?Math.min(1,tr*3):0);
  X.save();X.translate(L.x,GY+L.dy);X.globalAlpha=.3;X.fillStyle='#0c0610';X.beginPath();X.ellipse(0,8,150,20,0,0,TAU);X.fill();X.globalAlpha=1;X.scale(s,s);
  filOyoq(X,-280,u+.5,1,bob);filOyoq(X,420,u+.75,1,bob);
  const tana=()=>{X.translate(0,bob);X.translate(0,-800);X.rotate(pitch);X.translate(0,800)};
  X.save();tana();
  // dum: uchi kechikib ergashadi
  {const P=[[-520,-860]];let a=2.45;for(let i=0;i<4;i++){a+=Math.sin(w-i*.9)*.16-.2;const p=P[P.length-1];P.push([p[0]+Math.cos(a)*100,p[1]+Math.sin(a)*100])}limb(X,P,44,26,'#8d8794',.2);const p=P[4];X.beginPath();X.ellipse(p[0],p[1]+30,40,58,Math.sin(w-4)*.4,0,TAU);X.fillStyle='#2a1c24';X.fill();X.lineWidth=12;X.strokeStyle=INK;X.stroke()}
  spr(X,'fil.tana');
  const lag=k=>-Math.abs(Math.sin(w-k))*26+12;
  spr(X,'fil.orqa');chiziq(X,[-20,-1760],[-20,-2060],18,'#8a5a30');bayroqcha(X,-20,-2050,270,150,t,'#d8463a');
  spr(X,'fil.kamon',-230,-1190+lag(.9),Math.sin(w-.9)*.07,1);spr(X,'fil.askar',-20,-1175+lag(1.5),Math.sin(t*7)*.05+(tr>0?Math.sin(t*16)*.09:0),1);spr(X,'fil.kamon',190,-1190+lag(2.1),Math.sin(w-2.1)*.07,1);
  spr(X,'fil.old');spr(X,'fil.haydovchi',470,-1000+lag(.6),Math.sin(w-.6)*.09,1);X.restore();
  filOyoq(X,-410,u,0,bob);filOyoq(X,290,u+.25,0,bob);
  // bosh: tanadan kechikib bosh irg'aydi; xartum to'lqinlanadi, na'rada ko'tariladi
  X.save();tana();X.translate(440,-890);X.rotate(Math.sin(w-1.1)*.06-kar*.2);X.translate(-440,890);
  {const P=[[668,-830]];let a=.75-kar*1.2;const da=[.55,.42,.2,-.05,-.3,-.45,-.55];for(let i=0;i<7;i++){a+=lerp(da[i],-.36,kar)+Math.sin(t*5.6-i*.75)*.15*(1-kar*.6);const p=P[P.length-1],l=118-i*6;P.push([p[0]+Math.cos(a)*l,p[1]+Math.sin(a)*l])}
    limb(X,P,230,58,'#8d8794',.26);X.strokeStyle='#4e4660';X.lineWidth=9;for(let i=2;i<7;i++){const p=P[i],q=P[i-1],nx=-(p[1]-q[1]),ny=p[0]-q[0],d=Math.hypot(nx,ny)||1,r=(230-i*24.5)*.3;X.beginPath();X.moveTo(p[0]-nx/d*r,p[1]-ny/d*r);X.quadraticCurveTo((p[0]+q[0])/2,(p[1]+q[1])/2,p[0]+nx/d*r,p[1]+ny/d*r);X.stroke()}
    if(kar>.7){const p=P[7];X.strokeStyle='#fff3d6';X.lineWidth=16;for(let i=-1;i<=1;i++){const q=(t*4+i*.3)%1;X.beginPath();X.arc(p[0],p[1],60+q*170,i*.7-1.3,i*.7-.7);X.stroke()}}}
  spr(X,'fil.bosh');
  // quloq qoqadi
  X.save();X.translate(410,-900);const flap=Math.sin(w-.4);X.scale(1+flap*.2+kar*.25,1-flap*.04);X.rotate(flap*.07-kar*.12);X.translate(-410,900);spr(X,'fil.quloq');X.restore();
  if((t%3.1)<.13){X.fillStyle='#8d8794';X.beginPath();X.ellipse(612,-900,40,34,0,0,TAU);X.fill();chiziq(X,[578,-898],[648,-898],6,INK)}
  X.restore();X.restore()}
// ---- manjaniq: g'ildirak aylanadi, dasta siltanadi, posangi tebranadi, odamlar chig'iriq buraydi
const MJ_S=.15,MJ_C=-3.12,MJ_Y=150;
function manjYasa(L){if(L.crew)return;L.fr=-1;L.gl=0;L.ox=L.x;L.crew=[new Actor('askar1',0,0,.2,1,{cloth:1}),new Actor('askar2',0,0,.2,-1,{cloth:2})]}
function manjA(L){const f=L.fr;if(f<0)return MJ_C+(L.cd<.4&&L.x>=L.to?-Math.sin(L.cd*40)*.025:0);if(f<.22)return lerp(MJ_C,.3,(f/.22)**2);if(f<1.1)return .3*Math.cos((f-.22)*14)*Math.exp(-(f-.22)*4.5);return lerp(0,MJ_C,smooth((f-1.1)/1.7))}
function manjUch(L,a){const c=Math.cos(a),s=Math.sin(a);return[L.x+(60+c*560-s*-340)*MJ_S,GY-MJ_Y+(-1080+s*560+c*-340)*MJ_S]}
function manjOdam(L,dt,yur){const dx=L.x-L.ox;L.ox=L.x;L.gl+=dx;const[A,B]=L.crew,f=L.fr,t=L.t,kr=f>1.1&&f<2.8,ot=f>=0&&f<1;
  A.x=L.x-118;A.y=GY-MJ_Y+34;B.x=L.x+(yur?96:120);B.y=GY-MJ_Y+40;
  for(const a of L.crew){let T;if(yur){a.ph+=dt*11;T={...a.walk({S:54,L:40,b:16,lean:16}),R:[190,-90],L:[150,-60]}}
    else if(ot){const q=Math.abs(Math.sin(t*13+a.s));T={R:[110,-270-q*30],L:[-110,-270-q*30],hl:'open',hR:'open',bob:-q*44,lean:-8,head:-8,fl:[-30,-q*30],fr:[30,-q*30]}}
    else if(kr){const q=t*8+(a===A?0:2.6);T={R:[170+Math.cos(q)*54,-70+Math.sin(q)*70],L:[120+Math.cos(q)*54,-50+Math.sin(q)*70],lean:18+Math.sin(q)*14,bob:14+Math.sin(q)*14,fl:[-48,0],fr:[44,0],hl:'grip',hR:'grip',head:-6}}
    else{const q=Math.sin(t*3+(a===A?0:2));T={R:a===A?[180,-200+q*8]:[150,-30],L:[-70,110],lean:2+q*3,bob:q*5,head:q*4,fl:[-34,0],fr:[34,0],hR:'open'}}
    a.pose(T,1-Math.exp(-dt*20));a.sync(dt)}}
function manjChiz(L){const a=manjA(L),f=L.fr,t=L.t,rot=L.gl/(170*MJ_S),kick=f>=0&&f<.5?Math.sin(f/.5*Math.PI)*1:0,s=MJ_S;
  X.save();X.translate(L.x,GY-MJ_Y);X.globalAlpha=.28;X.fillStyle='#0c0610';X.beginPath();X.ellipse(0,6,120,15,0,0,TAU);X.fill();X.globalAlpha=1;X.scale(s,s);
  const g=(x,y,k)=>spr(X,'mj.gildirak',x,y,rot,k);g(-240,-150,.82);g(520,-150,.82);
  X.save();X.translate(420,-130);X.rotate(-kick*.06);X.translate(-420,130);
  spr(X,'mj.ramka');X.save();X.translate(60,-1080);X.rotate(a);X.translate(-60,1080);spr(X,'mj.dasta');X.restore();
  const c=Math.cos(a),sn=Math.sin(a),h=[60+c*-480-sn*440,-1080+sn*-480+c*440],sw=(f>=.2?Math.sin((f-.2)*11)*Math.exp(-(f-.2)*2.4)*.45:0);
  X.save();X.translate(h[0],h[1]);X.rotate(sw);X.translate(420,640);spr(X,'mj.yuk');X.restore();
  // palaxmon va tosh
  const tip=[60+c*560-sn*-340,-1080+sn*560+c*-340],yuk=!L.shot||f<0||f>2.6,ang=f>=0&&f<.6?a+1.2+Math.sin(f*14)*Math.exp(-f*3):Math.PI/2+Math.sin(t*3)*.08,p=[tip[0]+Math.cos(ang)*260,tip[1]+Math.sin(ang)*260];
  chiziq(X,tip,[p[0]-24,p[1]],10,'#d8c890');chiziq(X,tip,[p[0]+24,p[1]],10,'#d8c890');if(yuk||f<0)spr(X,'w.tosh',p[0],p[1]+20,0,1.5);
  X.restore();g(-330,-130,1);g(420,-130,1);X.restore();for(const q of L.crew)q.draw(X)}
// ---- dushman kemasi: eshkaklar birga urishadi, yelkanlar shishadi, ekipaj sakraydi
function kemaTana(L,eshib){const t=L.t,u=eshib?t*.9:L.tq,MX=[-500,20,520];
  for(let i=0;i<9;i++){const x=-560+i*140,q=u*TAU-i*.06,dx=Math.cos(q)*150,dy=Math.sin(q)*70,e=[x-130+dx,130+Math.min(40,dy)];chiziq(X,[x,-85],e,20,'#7a5232');X.beginPath();X.ellipse(e[0]-14,e[1]+22,30,54,.6-dx*.002,0,TAU);X.fillStyle='#7a5232';X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();if(eshib&&dy>50){X.strokeStyle='#e8f6ff';X.lineWidth=12;X.beginPath();X.arc(e[0],150,30+(dy-50)*2,Math.PI*1.1,Math.PI*1.9);X.stroke()}}
  MX.forEach((mx,i)=>{const q=Math.sin(t*3.2+i*1.7),k=eshib?1:cl(1-(t-2.6));X.save();X.translate(mx,-250);X.transform(1+q*.035*k,0,q*.03+(eshib?0:(t-2.6)*.02*(i-1)),1-q*.02*k,0,0);X.translate(-mx,250);spr(X,'kema.yelkan'+i);X.restore()});
  if(eshib)for(let i=0;i<7;i++){const x=-620+i*200,j=Math.max(0,Math.sin(t*7+i*1.9)),y=-420-j*80;chiziq(X,[x+60,y+90],[x+60+Math.sin(t*7+i)*50,y-170],14,'#8a5a30');X.beginPath();X.moveTo(x+40,y-160);X.lineTo(x+64,y-240);X.lineTo(x+88,y-160);X.closePath();X.fillStyle='#c8d4e2';X.fill();X.lineWidth=10;X.strokeStyle=INK;X.stroke();spr(X,['jir','jir3','jir2'][i%3]+'.head_'+(j>.5?'a':'n'),x,y,Math.sin(t*5+i)*.12,-1.15,1.15)}
  spr(X,'kema.korpus')}
// orqa qatlam: kema va manjaniq (jangchilardan orqada)
function lzBack(){for(const L of G.lz||[]){
    if(L.k==='manj'&&L.crew)manjChiz(L);
    if(L.k==='kema'){const k=cl(L.t/2.6),x=lerp(G.WW+520,G.WW-330,k*k),y=GY-52+Math.sin(L.t*5)*9*(1-k),q=cl((L.t-2.6)/.5),sink=Math.max(0,L.t-4)*5,s=.24;X.globalAlpha=cl((16-L.t)/2);
      if(!L.broke){X.save();X.translate(x,y);X.rotate(Math.sin(L.t*2.4)*.035);X.scale(s,s);L.tq=L.t*.9;kemaTana(L,1);X.restore()}
      else for(const sg of[-1,1]){X.save();X.translate(x+sg*q*46,y+q*26+sink);X.rotate(sg*ease(q)*.2);X.beginPath();X.moveTo(sg*14,-520);for(const[a,b]of[[-20,-360],[26,-250],[-16,-150],[22,-60],[-6,60]])X.lineTo(a,b);X.lineTo(sg*560,60);X.lineTo(sg*560,-520);X.closePath();X.clip();X.scale(s,s);kemaTana(L,0);X.restore()}
      if(L.broke){smokeCol(X,x,y-60,.8);flame(X,x-60,y-20,.24);flame(X,x+80,y-10,.18)}X.globalAlpha=1}}}
function lzFront(){for(const L of G.lz||[])if(L.k==='fil')filChiz(L)}
// JONLI MANZARA: uzoqda olovli o'qlar va portlashlar, urovenga xos uchqun/barg/qor, oldingi planda o't va tug'lar
const UCHQUN=[['#ffb03a',-30,-18],['#e8f8ff',-12,34],['#ffe08a',90,8],['#d8ff8a',6,-5],['#f0c890',260,20],['#aef0a0',4,-40],['#ffffff',40,70],['#ff7a2a',-20,-55],['#ffc04a',-14,-30],['#b0ff7a',18,-34]];
function manzaraOrqa(){const t=G.t,W=G.WW;
  // uzoqdagi o'qlar yomg'iri va portlashlar
  for(let i=0;i<5;i++){const T=4.2+i*.9,k=((t+i*1.7)%T)/T*1.6,d=i%2?-1:1,x0=W*(d>0?.24:.9)+i*37,x1=W*(d>0?.62:.38)+((i*131)%220),y1=662+(i*17)%40;
    if(k<1){X.lineCap='round';for(let j=0;j<6;j++){const q=cl(k-j*.018),x=lerp(x0+j*22,x1+j*46,q),y=lerp(650+j*5,y1,q)-Math.sin(q*Math.PI)*(190+i*22),x2=lerp(x0+j*22,x1+j*46,q-.025),y2=lerp(650+j*5,y1,q-.025)-Math.sin((q-.025)*Math.PI)*(190+i*22);X.globalAlpha=.75;X.strokeStyle=j?'#2a1a14':'#ffb03a';X.lineWidth=j?2.4:5;X.beginPath();X.moveTo(x2,y2);X.lineTo(x,y);X.stroke()}X.globalAlpha=1}
    else if(k<1.45){const q=(k-1)/.45;X.globalAlpha=1-q;X.fillStyle='#ffd060';X.beginPath();X.arc(x1,y1,8+q*34,0,TAU);X.fill();X.drawImage(puff,x1-40-q*30,y1-60-q*40,80+q*60,70+q*40);X.globalAlpha=1}}}
function manzaraOld(){const t=G.t,W=G.WW,[c,vx,vy]=UCHQUN[G.lv%10];X.fillStyle=c;
  for(let i=0;i<(G.eco?14:30);i++){const s=1+(i%4),x=(((i*211.7+t*vx*(.6+s*.2)+Math.sin(t*1.3+i)*24)%(W+60))+W+60)%(W+60)-30,y=((((i*97.3+t*vy*(.6+s*.25))%760)+760)%760)+280;X.globalAlpha=.3+.45*Math.abs(Math.sin(t*2.2+i*1.7));X.fillRect(x,y,s*2,s*(G.lv===6?2:1.6))}X.globalAlpha=1;
  // oldingi plan: shamolda egiladigan o't
  const rang=['#4a2418','#2a3a20','#6a4a10','#0e1c14','#5a3418','#122a1c','#8aa0b8','#1a0c0c','#141428','#1c0c20'][G.lv%10];X.strokeStyle=rang;X.lineCap='round';
  for(let i=0;i<Math.ceil(W/120);i++){const x=i*120+((i*53)%70),y=1086,sh=Math.sin(t*2.1+i*.8)*9+wind()*14;X.lineWidth=5;X.beginPath();for(let j=-3;j<=3;j++){const h=34+((i*7+j*13+40)%34);X.moveTo(x+j*7,y);X.quadraticCurveTo(x+j*9+sh*.3,y-h*.6,x+j*13+sh,y-h)}X.stroke()}}
