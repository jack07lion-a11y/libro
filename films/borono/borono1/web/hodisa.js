// HAR UROVENNING O'Z HODISASI: bittasi ikkinchisiga o'xshamaydi
const EV=[
 {n:'Kemadan tosh',s:'Kemalar tosh otadi: havoda urib tushir',every:15},
 {n:'Dengiz to\'lqini',s:"To'lqin kelib dushmanni orqaga suradi",every:24},
 {n:'Kuchli shamol',s:"Shamol nayzani buradi: mo'ljalni to'g'rila",every:13},
 {n:'Qorong\'i o\'rmon',s:'Faqat mash\'ala yorug\'ida ko\'rasan',every:0},
 {n:"Qum bo'roni",s:'Bo\'ronda dushman tezlashadi',every:19},
 {n:'Botqoq gazi',s:'Gaz pufagini ur: atrofidagilar portlaydi',every:8},
 {n:"Qor ko'chkisi",s:'Ulkan qor sharini parchala, bo\'lmasa bosib ketadi',every:24},
 {n:'Vulqon bombalari',s:'Osmondan olov toshlar: hammaga tegadi',every:9},
 {n:'Devor kamonchilari',s:'Adlan kamonchilari vaqti-vaqti bilan yordam beradi',every:18},
 {n:"Zug'um la'nati",s:'Zulmat, shamol va olov birdan',every:8}];
let EVS={};
function evStart(i){EVS={i,t:EV[i].every*.8||0,on:0,o:[],n:0,told:0,wind:0}}
function evRock(boom){const who=[G.hero,...G.guards.filter(g=>!g.dead)],t=pick(who),x=t.x+rnd(-30,90);
  G.J.push({foe:1,drop:1,n:'tosh',k:.36,a:0,spin:5,w:WP[0],tg:t,x:boom?rnd(380,G.WW*.8):x,y:GY-(GY+60)/G.zm,vx:0,vy:120,g:520,dmg:9+G.lv*2,t:0,boomR:boom?150:0})}
function evUpd(dt){const E=EVS;if(G.phase!=='play'||E.i===undefined)return;const i=E.i,ev=EV[i];
  if(!E.told&&G.t>3.2&&!G.title){E.told=1;G.title={t:ev.n.toUpperCase(),s:ev.s,k:0}}
  if(ev.every){E.t-=dt;if(E.t<=0&&alive().length){E.t=ev.every*rnd(.8,1.25);E.n++;
    if(i===0){evRock(0);play('uchar',.4,.6)}
    if(i===1){E.on=2.2;E.o=[{x:G.WW+100}];noise(2,500,1800,.35);label(G.WW*.7,GY-240,"TO'LQIN!",'#aee8ff',46)}
    if(i===2){E.on=6;E.wind=Math.random()<.5?-1:1;play('shox',.3,.7);label(G.WW*.5,230,E.wind>0?'SHAMOL ORQADAN  >>>':'<<<  SHAMOL QARSHIDAN','#e8f4ff',40)}
    if(i===4){E.on=7;noise(3,700,300,.4);label(G.WW*.6,260,"QUM BO'RONI!",'#ffd98a',46)}
    if(i===5&&E.o.length<3)E.o.push({x:rnd(720,G.WW-260),y:GY+40,t:0});
    if(i===6&&!E.o.length){E.o=[{x:G.WW+200,a:0,hp:150,max:150}];play('boss',.5,.6);label(G.WW*.75,GY-330,"KO'CHKI! SHARNI UR",'#e8f4ff',42)}
    if(i===7){evRock(1);if(Math.random()<.5)G.later.push({t:.7,f:()=>evRock(1)})}
    if(i===8){play('shox',.6,1.1);label(400,260,'KAMONCHILAR!','#aee8ff',44);for(let k=0;k<18;k++)G.later.push({t:.4+k*.09,f:()=>G.J.push({w:wpn('kamon'),ch:.8,x:rnd(-80,260),y:GY-(GY+40)/G.zm,vx:rnd(380,G.WW*.62),vy:rnd(-60,120),g:700,t:0,a:0,near:new Map(),hs:new Set()})})}
    if(i===9){E.n%3===0?(E.on=5,E.wind=Math.random()<.5?-1:1):evRock(1)}}}
  if(E.on>0){E.on-=dt;if(E.on<=0)E.wind=0}
  if(E.wind)for(const j of G.J)if(!j.foe&&!j.end)j.vx+=E.wind*300*dt;
  if(i===4&&E.on>0)for(const e of alive())if(!e.T.boss)e.aura=Math.max(e.aura,.1);
  if(i===1&&E.on>0&&E.o[0]){const w=E.o[0];w.x-=1100*dt;for(const e of alive())if(!e.T.beast&&!e.dig&&!e.T.boss&&Math.abs(e.x-w.x)<80){e.stag=Math.max(e.stag,.6);e.vx=520;if(e.atk<.5)e.atk=-1}if(Math.random()<dt*40)dust(w.x,GY,1)}
  if(i===5)for(const b of E.o){b.t+=dt;b.y=lerp(b.y,GY-90-Math.sin(b.t*2)*30,dt*1.5);for(const j of G.J)if(!j.foe&&!j.end&&Math.hypot(j.x-b.x,j.y-b.y)<62){b.dead=1;if(!j.w.pierce)j.end=2;blast(b.x,b.y,210,70+G.lv*6);break}if(b.t>12)b.dead=1}
  if(i===5)E.o=E.o.filter(b=>!b.dead);
  if(i===6&&E.o[0]){const s=E.o[0];s.x-=230*dt;s.a-=dt*3.2;if(Math.random()<dt*20)dust(s.x+60,GY,1);for(const j of G.J)if(!j.foe&&!j.end&&!j.snow&&Math.hypot(j.x-s.x,j.y-(GY-85))<105){j.snow=1;s.hp-=j.w.dm*(j.ch||1);spark(j.x,j.y,12,'#e8f4ff');play('yer',.7,1.2,j.x);if(!j.w.pierce&&!j.w.boom)j.end=2}
    if(s.hp<=0){dust(s.x,GY-60,26);spark(s.x,GY-90,30,'#ffffff');play('yiqildi',1,.6,s.x);label(s.x,GY-250,'PARCHALANDI! +25','#e8f4ff',40);G.coin+=25;E.o=[]}
    else{const g=[...G.guards,G.hero].find(g=>!g.dead&&s.x-g.x<95);if(g){G.shake=24;dust(s.x,GY,20);g===G.hero?hurtHero(30,'body',null):hurtGuard(g,60,null);E.o=[]}}}}
// dunyo ichida (kamera bilan birga)
function evDraw(){const E=EVS,i=E.i;if(i===undefined)return;
  if(i===1&&E.on>0&&E.o[0]){const x=E.o[0].x;for(const[c,h,d]of[['#1c5a8a',120,0],['#3a90c0',86,26],['#d8f4ff',34,8]]){X.fillStyle=c;X.globalAlpha=.85;X.beginPath();X.moveTo(x-90+d,GY+24);X.quadraticCurveTo(x-60+d,GY-h*1.2,x+20+d,GY-h);X.quadraticCurveTo(x-14+d,GY-h*.7,x+30+d,GY-h*.45);X.quadraticCurveTo(x+170,GY-10,x+420,GY+24);X.fill()}X.globalAlpha=1}
  if(i===5)for(const b of E.o){const r=50+Math.sin(b.t*5)*4;X.globalAlpha=.75;X.fillStyle='#8ae04a';X.beginPath();X.arc(b.x,b.y,r,0,TAU);X.fill();X.lineWidth=7;X.strokeStyle='#1c3a10';X.stroke();X.globalAlpha=.9;X.fillStyle='#e8ffc0';X.beginPath();X.arc(b.x-16,b.y-18,12,0,TAU);X.fill();X.globalAlpha=1}
  if(i===6&&E.o[0]){const s=E.o[0];X.save();X.translate(s.x,GY-85);X.rotate(s.a);X.fillStyle='#eef6ff';X.beginPath();X.arc(0,0,100,0,TAU);X.fill();X.lineWidth=10;X.strokeStyle='#1c1830';X.stroke();X.fillStyle='#b8cce4';for(let k=0;k<6;k++){X.beginPath();X.arc(Math.cos(k*1.05)*62,Math.sin(k*1.05)*62,17,0,TAU);X.fill()}X.restore();mini(s.x,GY-212,120,s.hp/s.max,'#aee8ff')}}
// butun ekran ustida
let evDark;
function evSky(){const E=EVS,i=E.i;if(i===undefined||G.phase==='map')return;const W=G.W;
  if(i===3||(i===9&&E.on>0)){if(!evDark){const[c,x]=mkC(480,270),g=x.createRadialGradient(135,205,55,135,205,320);g.addColorStop(0,'rgba(4,6,20,0)');g.addColorStop(.45,'rgba(4,6,20,.42)');g.addColorStop(1,'rgba(4,6,20,.78)');x.fillStyle=g;x.fillRect(0,0,480,270);evDark=c}
    X.drawImage(evDark,0,0,W,1080);X.globalCompositeOperation='lighter';for(const x of[.04,.47,.9]){X.globalAlpha=.45+.08*Math.sin(G.t*9+x*20);X.drawImage(nur,x*W-190,GY-250,380,300);X.globalAlpha=1;flame(X,x*W,GY-70,.2)}X.globalCompositeOperation='source-over'}
  if(i===4&&E.on>0){const a=Math.max(0,Math.min(1,E.on,7-E.on))*.28;X.fillStyle=`rgba(208,160,96,${a})`;X.fillRect(0,0,W,1080);X.strokeStyle='rgba(255,232,190,.55)';X.lineWidth=4;X.beginPath();for(let k=0;k<60;k++){const x=((k*397-G.t*1900)%(W+300)+W+300)%(W+300),y=(k*211)%1000+40;X.moveTo(x,y);X.lineTo(x+90,y+8)}X.stroke()}
  if(E.wind){X.strokeStyle='rgba(235,245,255,.5)';X.lineWidth=4;X.beginPath();for(let k=0;k<26;k++){const x=((k*311+G.t*1300*E.wind)%(W+300)+W+300)%(W+300)-150,y=(k*173)%760+120;X.moveTo(x,y);X.lineTo(x+130,y)}X.stroke()}}
