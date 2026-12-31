// YANGI MAXLUQLAR: o'rgimchak, it, dev, qalqon devori. Tanasi rasm, oyoq-qo'llari jonli chiziladi va har biri boshqacha o'ladi.
Object.assign(TY,{
  a:{crit:'org',beast:'yug',s:.21,hp:120,v:78,dmg:12,coin:26,cd:1.5,rch:170,hy:640},
  i:{crit:'it',beast:'yug',s:.19,hp:30,v:215,dmg:7,coin:10,cd:1.1,rch:135,hy:560},
  V:{crit:'dev',beast:'yug',s:.205,hp:900,v:30,dmg:34,coin:150,cd:2.6,rch:200,hy:2300,big:1},
  w:{crit:'devor',beast:'yug',s:.27,hp:520,v:34,dmg:18,coin:60,cd:1.8,rch:190,hy:900}});
// qadam: stoyka (oyoq yerda, tana o'tib ketadi) va ko'tarib o'tkazish
const gait=(u,S,H)=>{u=((u%1)+1)%1;if(u<.5)return[-S/2+S*u*2,0];const q=(u-.5)*2;return[S/2-S*smooth(q),-Math.sin(q*Math.PI)*H]};
const oyoq=(c,A,B,C,w,col)=>{const P=[];for(let i=0;i<=8;i++){const t=i/8,u=1-t;P.push([u*u*A[0]+2*t*u*(2*B[0]-(A[0]+C[0])/2)+t*t*C[0],u*u*A[1]+2*t*u*(2*B[1]-(A[1]+C[1])/2)+t*t*C[1]])}limb(c,P,w,w*.34,col,.2)};
const tirnoq=(c,x,y,s,col='#e9ddb6')=>{c.beginPath();c.moveTo(x-s,y-s*.6);c.lineTo(x+s,y-s*.6);c.lineTo(x-s*.5,y+s);c.closePath();c.fillStyle=col;c.fill();c.lineWidth=12;c.strokeStyle=INK;c.stroke()};
class Crit extends Beast{constructor(e,n){super(n);this.e=e}
  draw(c){const e=this.e;this.down=Math.atan2(this.root[1],this.root[0]);this.body(c,e,e.dead?0:e.ph,e.dead?smooth(e.dead/.6):0);if(this.hurt){c.globalAlpha*=1}}
  stuck(c){for(const p of['head','body','leg'])this.under(c,p);for(const p of['leg','body','head'])this.over(c,p)}}
class Spider extends Crit{constructor(e){super(e,'org')}
  body(c,e,ph,die){const P=[[-150,-520,-640,0,0],[-40,-280,-330,0,.5],[100,300,330,0,.25],[220,600,700,0,.75]],tw=die?Math.sin(e.dead*26)*40*Math.max(0,1.6-e.dead):0;
    const legs=(far)=>P.forEach(([hx,kx,fx],i)=>{if(this.lost[(far?4:0)+i])return;const[dx,dy]=die?[0,0]:gait(ph*2.2+i*.25+(far?.5:0),240,110),o=far?70:0;
      const hip=[hx+o*.6,-340-o*.2],foot=[lerp(fx+dx+o,hx*1.4+o+tw,die),lerp(dy-o*.6,-640+Math.abs(tw),die)],knee=[lerp(kx+dx*.5+o,hx*2.2+o,die),lerp((i%3?-690:-590)+dy*.6-o*.3,-700,die)];
      const col=far?'#3a2a4c':'#5b3f6e';oyoq(c,hip,knee,foot,far?70:92,col);tirnoq(c,foot[0],foot[1],24,'#241824')});
    const bob=die?0:Math.sin(ph*TAU*4.4)*12+Math.sin(e.tt*5)*5;legs(1);c.save();c.translate(0,bob);const cz=die?0:Math.sin(ph*TAU*4.4)*.055+(e.lunge>=0?Math.sin(cl(e.lunge)*TAU)*.12:0);c.translate(0,-340);c.scale(1-cz,1+cz);c.translate(0,340);spr(c,die>.9?'org.dead':'org.body');this.stuck(c);c.restore();legs(0)}
  hit(x,y,pad=0){const q=ap(inv(this.root),x,y),E=(a,b,rx,ry)=>((q[0]-a)/(rx+pad))**2+((q[1]-b)/(ry+pad))**2<1;
    if(E(-220,-330,200,180))return{part:'head',x:q[0],y:q[1],eye:q[1]<-330&&q[1]>-420};if(E(365,-460,100,90))return{part:'body',x:q[0],y:q[1],zaif:1};if(E(350,-410,320,200))return{part:'body',x:q[0],y:q[1]};
    for(const[i,x0]of[[0,-640],[1,-330],[2,330],[3,700]])if(!this.lost[i]&&Math.abs(q[0]-x0*.82)<70+pad&&q[1]>-460&&q[1]<10)return{part:'leg',i,x:q[0],y:q[1]};return null}
  onHit(e,zone,h,d){if(h.zaif){label(e.x,headY(e)-40,'ZAIF JOY!','#ff6ad0',40);return d*2.6}
    if(zone==='leg'&&h.i!==undefined){const i=h.i;this.lost[i]=1;this.lost[i+4]=Math.random()<.5;const p=ap(this.root,h.x,h.y);G.gib.push({k:'oyoq',c:'#5b3f6e',s:e.s,x:p[0],y:p[1],vx:rnd(-90,220),vy:rnd(-460,-280),a:rnd(6),va:rnd(-12,12),t:0,gy:e.y+rnd(4,18)});blood(p[0],p[1],-1.4,14,420,BL.orc);label(e.x,headY(e)-40,'OYOG\'I UZILDI!','#ffe27a',34);e.stag=.8;e.sp*=.7;
      if([0,1,2,3].filter(i=>this.lost[i]).length>=2)return e.hp+1}return d}}
class Dog extends Crit{constructor(e){super(e,'it')}
  body(c,e,ph,die){const run=!die&&e.stag<=0,up=e.lunge>=0?Math.sin(cl(e.lunge)*Math.PI):0,bob=run?-Math.abs(Math.sin(ph*TAU*1.5))*46:0;
    const leg=(hx,hy,front,off,far)=>{const u=ph*1.5+off,[dx,dy]=die?[Math.sin(e.dead*20+off*9)*60*Math.max(0,1-e.dead),0]:gait(u,330,170),col=far?'#4e303c':'#7a4a52';
      const foot=[hx+(front?-120:90)+dx+(front?-up*200:up*160),lerp(-6+dy-up*90,-190,die)],knee=[hx+(front?-30:150)+dx*.4,lerp(-150+dy*.4,-250,die)];oyoq(c,[hx,hy+bob],knee,foot,far?74:96,col);tirnoq(c,foot[0]-30,foot[1],22)};
    const cz=run?Math.sin(ph*TAU*3)*.11:up*.16;leg(-80,-320,1,.55,1);leg(250,-320,0,.05,1);c.save();c.translate(0,bob);c.rotate(run?Math.sin(ph*TAU*1.5)*.09:-up*.12);c.translate(0,-300);c.scale(1+cz,1-cz*.8);c.translate(0,300);spr(c,'it.body');this.stuck(c);c.restore();leg(-150,-300,1,.45,0);leg(180,-300,0,.95,0)}
  hit(x,y,pad=0){const q=ap(inv(this.root),x,y),E=(a,b,rx,ry)=>((q[0]-a)/(rx+pad))**2+((q[1]-b)/(ry+pad))**2<1;
    if(E(-455,-400,170,130))return{part:'head',x:q[0],y:q[1],eye:q[1]<-405&&q[1]>-475};if(E(60,-340,310,130))return{part:'body',x:q[0],y:q[1]};if(Math.abs(q[0])<330+pad&&q[1]>-250&&q[1]<8)return{part:'leg',x:q[0],y:q[1]};return null}
  onHit(e,zone,h,d){if(zone==='leg'){e.stag=1.1;label(e.x,headY(e),'YIQILDI!','#ffe27a',30)}return d}}
class Giant extends Crit{constructor(e){super(e,'dev')}
  body(c,e,ph,die){const kn=Math.max(die?smooth(e.dead/.5):0,e.kneel>0?smooth(Math.min(1,e.kneel*2,(2.4-e.kneel)*4)):0),walk=!die&&e.stag<=0&&e.lunge<0,drop=kn*330,sw=walk?Math.sin(ph*TAU*.9):0,slam=e.lunge>=0?e.lunge:-1;
    const leg=(hx,off,far)=>{const[dx,dy]=walk?gait(ph*.9+off,480,230):[0,0],col=far?'#6d5a56':'#8c7670',hip=[hx,-840+drop+Math.abs(sw)*26],foot=[hx-40+dx+kn*260,-60+dy],knee=[lerp(hx-90+dx*.5,hx-330,kn),lerp(-450+dy*.5,-90,kn)];
      oyoq(c,hip,knee,foot,far?330:380,col);c.beginPath();c.ellipse(foot[0]-60,foot[1]+10,190,78,0,0,TAU);c.fillStyle=col;c.fill();c.lineWidth=20;c.strokeStyle=INK;c.stroke();for(const k of[-200,-90,20])tirnoq(c,foot[0]+k,foot[1]+50,34)};
    const arm=(far)=>{const col=far?'#6d5a56':'#9a857c',sh=[far?480:330,-1560+drop];let hand;
      if(slam>=0&&!far){const k=cl(slam);hand=k<.45?v2([-330,-150],[-120,-2700],ease(k/.45)):k<.56?v2([-120,-2700],[-900,-110],(k-.45)/.11):v2([-900,-110],[-330,-150],smooth((k-.56)/.44))}else hand=[(far?620:-330)+(far?-1:1)*sw*240,-130-Math.max(0,(far?-sw:sw))*220];
      if(die)hand=v2(hand,[far?300:-800,-80],kn);const el=[(sh[0]+hand[0])/2+160,(sh[1]+hand[1])/2+60];oyoq(c,sh,el,hand,far?360:420,col);
      c.beginPath();c.ellipse(hand[0]-20,hand[1],185,150,0,0,TAU);c.fillStyle=col;c.fill();c.lineWidth=22;c.strokeStyle=INK;c.stroke();for(const k of[-130,-40,50])tirnoq(c,hand[0]+k-40,hand[1]+130,38)};
    arm(1);leg(470,.5,1);c.save();c.translate(0,drop+Math.abs(sw)*26);c.translate(200,-900);c.rotate(sw*.035-kn*.16+(slam>=.45&&slam<.75?-.14:0));c.translate(-200,900);spr(c,'dev.body');this.stuck(c);c.restore();leg(170,0,0);arm(0)}
  hit(x,y,pad=0){const q=ap(inv(this.root),x,y),e=this.e,drop=e.kneel>0?330:0,Y=q[1]-drop,E=(a,b,rx,ry)=>((q[0]-a)/(rx+pad))**2+((Y-b)/(ry+pad))**2<1;
    if(E(-330,-1780,360,280))return{part:'head',x:q[0],y:Y,eye:Math.hypot(q[0]+545,Y+1850)<110+pad||Math.hypot(q[0]+230,Y+1865)<120+pad};if(E(220,-1420,600,760))return{part:'body',x:q[0],y:Y};if(q[0]>-160-pad&&q[0]<680+pad&&q[1]>-820&&q[1]<20)return{part:'leg',x:q[0],y:q[1]};return null}
  onHit(e,zone,h,d){if(zone==='leg'){e.legD=(e.legD||0)+d;if(e.legD>e.max*.16&&!(e.kneel>0)){e.legD=0;e.kneel=2.4;e.stag=2.4;e.lunge=-1;G.shake=18;dust(e.x,e.y,16);play('dev',.8,1.1,e.x);play('yiqildi',1,.6,e.x);label(e.x,headY(e),'TIZ CHO\'KDI! KO\'ZIGA UR','#ffe27a',38)}return d*.6}
    if(zone==='body')return d*.55;return e.kneel>0?d*1.4:d}}
class Wall extends Crit{constructor(e){super(e,'devor')}
  body(c,e,ph,die){const bob=Math.abs(Math.sin(ph*TAU*1.6))*22,T=e.tt;
    for(const[i,x]of[[0,-300],[1,0],[2,300]]){if(die)break;for(const k of[-1,1]){const[dx,dy]=gait(ph*1.6+i*.33+(k>0?.5:0),200,90);oyoq(c,[x+k*40,-200],[x+k*50+dx*.5-30,-110+dy*.5],[x+k*50+dx,-20+dy],80,'#3a2a30')}}
    c.save();c.translate(0,-bob);for(const[i,x]of[[0,-300],[1,0],[2,300]])spr(c,['jir','jir3','jir2'][i]+'.head_n',x+30,-700+Math.sin(T*4+i*2)*16,Math.sin(T*3+i)*.08,-1.25,1.25);
    if(e.lunge>=0){const k=Math.sin(cl(e.lunge)*Math.PI);c.translate(-k*150,0);c.rotate(-k*.1)}spr(c,'devor');this.stuck(c);c.restore()}
  hit(x,y,pad=0){const q=ap(inv(this.root),x,y);for(const[i,X_]of[[0,-300],[1,0],[2,300]])if(((q[0]-X_-30)/(150+pad))**2+((q[1]+700)/(100+pad))**2<1&&q[1]<-610)return{part:'head',x:q[0],y:q[1]};
    if(Math.abs(q[0])<480+pad&&q[1]>-620-pad&&q[1]<6)return{part:'body',x:q[0],y:q[1],taxta:1};return null}
  onHit(e,zone,h,d,j){const w=j&&j.w||{};if(h.taxta&&!w.pierce&&!w.blast&&!w.quake){spark(j.x,j.y,12,'#d8b080');play('qalqon',.7,.8,j.x);label(e.x,headY(e),'QALIN DEVOR','#c8d4e2',28);return d*.22}return d}}
const CRIT={org:Spider,it:Dog,dev:Giant,devor:Wall};
// o'lim: har biriniki o'ziga xos
function critDead(e,dt){const r=e.rig,T=e.T,k=T.crit;if(!e.cry){e.cry=1;if(k==='org')play('orgim',1,.85,e.x);if(k==='it')play('it',.7,1.3,e.x);if(k==='dev')play('dev',1,.8)}e.dead+=dt;r.hurt=0;
  if(k==='devor'){if(!e.burst){e.burst=1;for(let i=0;i<14;i++)G.gib.push({k:'w',n:i<3?'devor.bolak':'w.jqalqon',s:i<3?e.s:.14,x:e.x+rnd(-120,120),y:e.y-rnd(30,170),vx:rnd(-240,300),vy:rnd(-620,-200),a:rnd(6),va:rnd(-9,9),t:0,gy:e.y+rnd(0,24)});dust(e.x,e.y,22);play('devor',1,1,e.x);play('yer',1,.7,e.x);G.shake=18;for(const dx of[-70,20,110]){const q=new Enemy('c',G.wave);q.x=e.x+dx;q.ln_=e.ln_;q.y=e.y;q.air=1;q.jy=-4;q.vy=-rnd(360,560);q.stag=.8;q.vx=rnd(60,200);G.E.push(q)}label(e.x,GY-260,'DEVOR QULADI!','#ffe27a',46)}e.al=0;return}
  if(k==='dev'){const q=e.dead;e.x+=q<.5?-40*dt:0;const fall=cl((q-.55)/.55),rot=-78*fall*fall;if(fall>=1&&!e.lnd){e.lnd=1;G.shake=34;G.stop=.08;dust(e.x-260,e.y,30);play('yiqildi',1,.45,e.x);play('yer',1,.6,e.x);for(const q of alive())if(Math.abs(q.x-(e.x-200))<220&&!q.T.big)hurtE(q,60,{vx:-400,vy:-600})}
    r.root=chain(mT(e.x-20,e.y),mS(e.s,e.s),mT(-200,0),mR(rot*D2R),mT(200,0));if(q>5){e.al=cl(1-(q-5)/1.2)}r.tick(dt);return}
  const air=e.jy<-2||e.vy<0;if(air){e.vy+=1500*dt;e.jy+=e.vy*dt;e.x+=e.vx*dt;e.rot+=e.dv*dt;if(e.jy>=0){e.jy=0;e.vy=0;if(k==='it'&&!e.bnc){e.bnc=1;e.vy=-300;e.jy=-3}dust(e.x,e.y,8);play('yiqildi',.6,1.2,e.x);splat(e.x,e.y,20,BL.orc[0])}}else{e.rot=lerp(e.rot,180*(Math.round(e.rot/180)||1),1-Math.exp(-dt*12));e.x+=e.vx*dt;e.vx*=Math.exp(-dt*4)}
  const mid=k==='org'?-340:-300;r.root=chain(mT(e.x,e.y+e.jy+mid*e.s*(1-.75*cl(Math.abs(e.rot)/180))),mS(e.s,e.s),mR(e.rot*D2R),mT(0,-mid));if(e.dead>5)e.al=cl(1-(e.dead-5)/1.2);r.tick(dt)}
