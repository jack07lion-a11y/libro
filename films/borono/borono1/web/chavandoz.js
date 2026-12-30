// CHAVANDOZ: do'kondan olinadi. Tugma bosilsa Borono tarafdan ot choptirib kiradi: kichiklarning boshini uzadi, kattalarni yaralaydi.
const CAVT=()=>Math.max(20,50-9*((SV.ch.ot||1)-1));
function cavGo(){if(G.phase!=='play'||!SV.ch.ot||G.cav||G.cavT>0)return;const a=new Actor('himoyachi',-300,GY,.31,1,{weapon:'saber',wk:1.15});a.rig.p.sh=[140,-190];
  G.cav={x:-300,t:0,ph:0,a,atk:-1,left:5+3*(SV.ch.ot||1),hit:new Set(),step:0};G.cavT=CAVT();play('shox',.9,1.25);play('yugurik',1,.8,0);label(360,GY-330,'CHAVANDOZ!','#ffe27a',52)}
function cavUpd(dt){if(G.cavT>0&&!G.cav&&G.phase==='play')G.cavT-=dt;const c=G.cav;if(!c)return;const lv=SV.ch.ot||1,v=900;c.t+=dt;c.x+=v*dt;c.ph+=dt*2.6;c.step-=dt;
  if(c.step<0){c.step=.16;play('qadam',.45,1.5,c.x,.05);dust(c.x-70,GY+8,3)}
  let near=false;for(const e of G.E){if(e.dead||e.dig)continue;const ex=e.T.beast?e.rig.root[4]:e.x;if(e.T.beast==='uch'&&e.rig.root[5]<GY-260)continue;if(ex-c.x<230&&ex>c.x)near=true;
    if(c.hit.has(e)||c.x+110<ex)continue;c.hit.add(e);const big=e.T.boss||e.ty_==='s'||e.max>150*(1+G.lv*.16),j={w:{cut:1,heft:1.5},vx:950,vy:-120};c.atk=0;
    play('qilich',.8,1,ex);play('sanch',.9,.9,ex);G.stop=Math.max(G.stop,.04);G.shake=Math.max(G.shake,6);spark(ex,GY-130,10,'#e8f4ff');blood(ex,e.y-110*e.s/.25,-.7,18,620,BL.orc,1);
    if(big){const d=e.T.boss?e.max*(.07+.025*lv):e.max*(.4+.12*lv);if(!e.T.boss&&!e.T.beast)sever(e,Math.random()<.5?'armR':'armL',j);e.hp-=d;e.hurt=.5;e.stag=Math.max(e.stag,e.T.boss?.4:1);e.vx=120;label(ex,headY(e),'-'+Math.round(d),'#ffd04a',44);if(e.hp<=0)kill(e,'body',j)}
    else if(c.left>0){c.left--;if(!e.T.beast){e.rig.lost.head=0}kill(e,'head',j)}else{e.hp-=30;e.stag=.8;e.vx=200;if(e.hp<=0)kill(e,'body',j)}}
  const a=c.a,bob=-Math.sin(c.ph*TAU)*9;a.x=c.x-4;a.y=GY+bob-60;
  if(near&&c.atk<0)c.atk=0;if(c.atk>=0){c.atk+=dt/.3;if(c.atk>=1)c.atk=-1}
  a.pose({...(c.atk>=0?a.atkPose(cl(c.atk),'chop'):{R:[150,-150],wa:-30,L:[60,20],lean:12}),fl:[62,-30],fr:[76,-22]},1-Math.exp(-dt*34));a.sync(dt);
  if(c.x>G.WW+320)G.cav=null}
function cavDraw(){const c=G.cav;if(!c)return;const n=((Math.floor(c.ph*10)%10)+10)%10;X.globalAlpha=.35;X.fillStyle='#0c0610';X.beginPath();X.ellipse(c.x,GY+12,170,22,0,0,TAU);X.fill();X.globalAlpha=1;
  spr(X,'ot8.'+n,c.x,GY+10,0,.37);c.a.draw(X,1)}
function cavBtn(){if(!SV.ch.ot)return null;return{id:'cav',x:96,y:850,r:70}}
function cavHud(){const b=cavBtn();if(!b||G.phase!=='play')return;const k=G.cav?0:1-cl(G.cavT/CAVT()),ok=k>=1;round(b.x,b.y,b.r,ok?'#b3262e':'#3a3040',ok?'#ffe27a':'#8a8090');
  X.save();X.beginPath();X.arc(b.x,b.y,b.r-8,0,TAU);X.clip();X.globalAlpha=ok?1:.5;spr(X,'ot8.2',b.x-12,b.y+44,0,.11);X.restore();X.globalAlpha=1;
  if(!ok){X.strokeStyle='#ffd23a';X.lineWidth=11;X.beginPath();X.arc(b.x,b.y,b.r+2,-Math.PI/2,-Math.PI/2+TAU*k);X.stroke()}else{X.globalAlpha=.5+.4*Math.sin(G.rt*6);X.strokeStyle='#ffe27a';X.lineWidth=8;X.beginPath();X.arc(b.x,b.y,b.r+9,0,TAU);X.stroke();X.globalAlpha=1}
  F(ok?'CHAVANDOZ':Math.ceil(G.cavT)+' s',b.x,b.y+b.r+32,ok?24:28,'#fff3d6','center')}
