// KATTA LAHZALAR: kema qirg'oqqa urilib yoriladi, dev ko'tariladi, fillar bostiradi, manjaniqlar otadi
function lzStart(s){for(const k of s.split(',')){if(!k)continue;
  if(k==='kema')G.later.push({t:4,f:()=>{G.lz.push({k,t:0});play('shox',1,.55)}});
  if(k==='dev')G.later.push({t:3,f:()=>{const e=new Enemy('V',G.wave);e.x=G.WW-260;e.y=GY;e.ln_=1;e.rise=2.6;e.jy=560;e.stag=2.8;e.vx=0;G.E.push(e);G.title={t:'DEV KO\'TARILDI',s:"Ko'zi zaif. Oyog'iga urib tiz cho'ktir",k:0};G.shake=26;play('dev',1);play('yer',1,.5,e.x)}});
  if(k==='fil')G.later.push({t:9,f:()=>{G.title={t:'FILLAR KELDI!',s:'Borono yordamga yetib keldi',k:0};G.lz.push({k,t:0,x:-260,hit:new Set(),dy:-6},{k,t:0,x:-640,hit:new Set(),dy:26});play('fil',1);play('galaba',.5)}});
  if(k==='manj')G.later.push({t:6,f:()=>{G.title={t:'MANJANIQLAR!',s:'Ulkan toshlar dushman ustiga',k:0};G.lz.push({k,t:0,x:-200,to:150,cd:1.6,ph:0},{k,t:0,x:-420,to:420,cd:3.1,ph:0});play('shox',1,.8)}})}}
const BOLAKTOSH={w:{blast:170,dm:120,v:[1,1],pj:'tosh',k:.42,rot:1,id:'tosh'}};
function lzUpd(dt){if(!G.lz)G.lz=[];for(const L of G.lz){L.t+=dt;
    if(L.k==='kema'){if(L.t>2.6&&!L.broke){L.broke=1;const x=G.WW-330;G.shake=34;G.stop=.09;G.flash=.3;dust(x,GY,40);play('kema',1);spark(x,GY-120,40,'#e8d8b0');play('yer',1,.45,x);play('suyak',1,.5,x);play('qadam',1,.5,x);for(let i=0;i<26;i++)part({k:'s',x:x+rnd(-160,160),y:GY-rnd(20,120),vx:rnd(-300,300),vy:rnd(-800,-200),life:rnd(.5,1),c:'#d8f0ff',r:rnd(4,9),g:1500});
          for(let i=0;i<7;i++){G.later.push({t:.1+i*.16,f:()=>{const q=new Enemy(['c','i','j','c','k','i','y'][i],G.wave);q.x=x+rnd(-60,120);q.ln_=i%3;q.y=GY+lanes[q.ln_];if(!q.T.beast){q.air=1;q.jy=-90;q.vy=-rnd(300,560)}G.E.push(q)}})}label(x,GY-430,'KEMA YORILDI!','#ffe27a',52)}if(L.t>16)L.dead=1}
    if(L.k==='fil'){L.x+=330*dt;const s=Math.floor(L.x/110);if(s!==L.s){L.s=s;G.shake=Math.max(G.shake,7);dust(L.x+90,GY+L.dy,3);play('qadam',.7,.6,L.x,.1);if(s%9===4)play('fil',.5,rnd(.9,1.15),L.x,1.5)}
      for(const e of G.E){if(e.dead||e.dig||L.hit.has(e)||e.T.beast==='uch')continue;if(e.x-L.x<170&&e.x-L.x>-60){L.hit.add(e);blood(e.x,e.y-90,-1,16,600,BL.orc);hurtE(e,e.T.boss||e.T.big?e.max*.12:200,{vx:1100,vy:-900,boom:1});play('sanch',.8,.7,e.x)}}if(L.x>G.WW+400)L.dead=1}
    if(L.k==='manj'){if(L.x<L.to){L.x+=170*dt}else{L.cd-=dt;L.ph=Math.max(0,L.ph-dt*1.4);if(L.cd<=0){const t=alive().filter(e=>!e.dig&&e.x<G.WW-40);if(t.length){const e=pick(t),x=L.x+70,y=GY-330,T=1.25,g=900;G.J.push({w:BOLAKTOSH.w,ch:1,x,y,vx:(e.x-(e.T.v||0)*T*.6-x)/T,vy:(e.y-40-y-.5*g*T*T)/T,g,t:0,a:0,near:new Map(),hs:new Set()});L.ph=1;L.cd=3.4;play('manj',1,1,x);play('yer',.4,1.4,x)}else L.cd=.5}}
      if(L.t>26){L.to=-900;L.x-=340*dt;if(L.x<-500)L.dead=1}}}
  G.lz=G.lz.filter(L=>!L.dead)}
// orqa qatlam: kema va manjaniq (jangchilardan orqada)
function lzBack(){for(const L of G.lz||[]){
    if(L.k==='manj'){X.save();X.translate(L.x,GY-70);X.rotate(-Math.sin(L.ph*Math.PI)*.07);spr(X,'manjaniq',0,0,0,.15);X.restore()}
    if(L.k==='kema'){const k=cl(L.t/2.6),x=lerp(G.WW+520,G.WW-330,k*k),y=GY-52+Math.sin(L.t*5)*9*(1-k),q=cl((L.t-2.6)/.5),sink=Math.max(0,L.t-4)*5,s=.24;X.globalAlpha=cl((16-L.t)/2);
      if(!L.broke){X.save();X.translate(x,y);X.rotate(Math.sin(L.t*2.4)*.035);spr(X,'kema2',0,0,0,s);X.restore()}
      else for(const sg of[-1,1]){X.save();X.translate(x+sg*q*46,y+q*26+sink);X.rotate(sg*ease(q)*.2);X.beginPath();X.moveTo(sg*14,-520);for(const[a,b]of[[-20,-360],[26,-250],[-16,-150],[22,-60],[-6,60]])X.lineTo(a,b);X.lineTo(sg*560,60);X.lineTo(sg*560,-520);X.closePath();X.clip();spr(X,'kema2',0,0,0,s);X.restore()}
      if(L.broke){smokeCol(X,x,y-60,.8);flame(X,x-60,y-20,.24);flame(X,x+80,y-10,.18)}X.globalAlpha=1}}}
function lzFront(){for(const L of G.lz||[])if(L.k==='fil'){const b=Math.abs(Math.sin(L.x/55));X.save();X.translate(L.x,GY+L.dy-b*18);X.rotate(Math.sin(L.x/55)*.035);X.globalAlpha=.3;X.fillStyle='#0c0610';X.beginPath();X.ellipse(0,b*18+8,150,20,0,0,TAU);X.fill();X.globalAlpha=1;spr(X,'fil',0,0,0,.19);X.restore()}}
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
