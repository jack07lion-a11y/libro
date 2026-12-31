// EKRANLAR (2.0): xarita, janglar, do'kon, yordam
function yol(P,w,c){X.lineJoin=X.lineCap='round';X.beginPath();P.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.lineWidth=w;X.strokeStyle=c;X.stroke()}
function fon2(a,b){const g=X.createLinearGradient(0,0,0,1080);g.addColorStop(0,a);g.addColorStop(1,b);X.fillStyle=g;X.fillRect(0,0,G.W,1080)}
function karta(x,y,w,h,r,a,b,chet,q=4){const g=X.createLinearGradient(0,y,0,y+h);g.addColorStop(0,a);g.addColorStop(1,b);X.fillStyle='#00000055';rr(x+4,y+10,w,h,r);X.fill();rr(x,y,w,h,r);X.fillStyle=g;X.fill();X.lineWidth=q+5;X.strokeStyle='#140a14';X.stroke();X.lineWidth=q;X.strokeStyle=chet;X.stroke()}
function tugma(id,t,x,y,w,h,c1,c2,sz,on=1){X.globalAlpha=on?1:.55;karta(x,y,w,h,h*.32,c1,c2,'#ffe0a0',3);X.fillStyle='#ffffff30';rr(x+8,y+6,w-16,h*.34,h*.17);X.fill();F(t,x+w/2,y+h/2+sz*.36,sz,'#fff6e0','center',1,800,w-24);X.globalAlpha=1;if(id)G.ui.push({id,x,y,w,h})}
function tepa(t,back){const W=G.W;X.fillStyle='#0c0612cc';X.fillRect(0,0,W,118);X.fillStyle='#d8a44a';X.fillRect(0,116,W,4);F(t,W/2,80,54,'#ffd070','center',1,800,W-900);karta(W-270,24,240,72,36,'#3a2410','#22140a','#e8b84a');coinI(W-232,60,22);F(String(Math.floor(G.coin)),W-198,73,35,'#ffe6a8','left',0);if(back)tugma(back,'‹ ORQAGA',26,26,230,70,'#5a4a70','#352a48',28)}
// ---- XARITA
function lenta(x,y,t,s,c1,c2,chet,sz=26){X.font=`800 ${sz}px Inter,system-ui,sans-serif`;const w=Math.max(X.measureText(tr(t)).width,X.measureText(tr(s)).width*.72)+44,h=sz*2.45;
  X.fillStyle=c2;for(const d of[-1,1]){X.beginPath();X.moveTo(x+d*(w/2-12),y-h/2+14);X.lineTo(x+d*(w/2+26),y-h/2+14);X.lineTo(x+d*(w/2+12),y+8);X.lineTo(x+d*(w/2+26),y+h/2+2);X.lineTo(x+d*(w/2-12),y+h/2+2);X.closePath();X.fill();X.lineWidth=4;X.strokeStyle='#140a14';X.stroke()}
  karta(x-w/2,y-h/2,w,h,10,c1,c2,chet,3);F(t,x,y-h/2+sz*1.12,sz,'#fff6e0','center',1,800,w-20);F(s,x,y+h/2-sz*.34,sz*.68,'#ffe0b0','center',0,800,w-20)}
function xarita(){const W=G.W,ox=(W-2400)/2,t=G.rt,done=SV.st.filter(v=>v>0).length;fon2('#0c2a48','#123a5a');if(IM.xr)X.drawImage(IM.xr,ox,0,2400,1080);
  X.globalAlpha=.16;for(let i=0;i<5;i++){const x=((t*(14+i*3)+i*520)%(W+700))-350;X.drawImage(puff,x,150+i*190+Math.sin(i*4)*60,460,170)}X.globalAlpha=1;
  X.strokeStyle='#bfe8ff';X.lineWidth=3;for(let i=0;i<26;i++){const k=(t*.35+i*.37)%1,x=1640+((i*137)%190)+ox,y=240+((i*211)%760);X.globalAlpha=Math.sin(k*Math.PI)*.8;X.beginPath();X.moveTo(x-16,y);X.quadraticCurveTo(x,y-8,x+16,y);X.stroke()}X.globalAlpha=1;
  for(const[x,y,k]of[[1160,440,.17],[1455,330,.2],[1290,250,.14],[2000,560,.24],[1975,800,.2]])flame(X,x+ox,y,k);
  for(const o of OL){const x=o.x+ox,y=o.y,war=o.id===1,bad=o.id>5;if(war)continue;
    X.beginPath();X.arc(x,y-30,9,0,TAU);X.fillStyle=bad?'#ff6a4a':'#ffd070';X.fill();X.lineWidth=4;X.strokeStyle='#140a14';X.stroke();
    lenta(x,y+14,o.n,o.s,bad?'#6a1a26':'#2a4a70',bad?'#3a0c16':'#162a44',bad?'#ff7a5a':'#e8b84a',22)}
  const o=OL[1],mx=o.x+ox,my=o.y-104,p=(t*.9)%1;for(const q of[0,.5]){const k=(p+q)%1;X.strokeStyle='#ffe27a';X.lineWidth=10*(1-k)+1;X.globalAlpha=1-k;X.beginPath();X.arc(mx,my,52+k*90,0,TAU);X.stroke()}X.globalAlpha=1;
  const R=58+Math.sin(t*5)*5;round(mx,my,R,'#c4262e','#ffe27a');for(const d of[-1,1])spr(X,'w.jav',mx-d*2,my,d>0?-.8:-2.34,.17);
  lenta(mx,o.y+6,o.n,'URUSH! '+done+'/10 jang yutildi','#a82430','#6a0e18','#ffe27a',32);
  X.fillStyle='#0c0612b8';X.fillRect(0,0,W,118);F('BORONO XARITASI',W/2,80,54,'#ffd070','center',1,800,W-1200);karta(W-270,24,240,72,36,'#3a2410','#22140a','#e8b84a');coinI(W-232,60,22);F(String(Math.floor(G.coin)),W-198,73,35,'#ffe6a8','left',0);
  tugma('shop',"DO'KON",26,24,250,74,'#2f8a55','#1c5434',32);tugma('info','YORDAM',296,24,230,74,'#5a4a70','#352a48',30);tugma('til',TILLAR[SV.lang||'uz'],W-480,24,190,74,'#2a5a8a','#1a3a5a',28);
  F(G.msg||"Urush ketayotgan o'lkani bos",W/2,1052,32,'#fff3d6','center',1,800,W-200)}
// ---- JANGLAR: 10 ta, yo'l bilan bog'langan
function darajalar(){const W=G.W,t=IM.th;fon2('#2a1428','#140a18');tepa('TETIS SOHILI: 10 JANG','map');
  const cw=330,ch=380,gx=(Math.min(W,2200)-80-5*cw)/4,x0=(W-5*cw-4*gx)/2;const at=i=>[x0+(i%5)*(cw+gx),150+(i/5|0)*(ch+26)+(i%2)*14];
  for(let i=0;i<9;i++){const[a,b]=at(i),[c,d]=at(i+1);X.setLineDash([18,16]);yol(i===4?[[a+cw/2,b+ch-20],[c+cw/2,d+40]]:[[a+cw/2,b+110],[c+cw/2,d+110]],10,i+1<SV.open?'#ffd070':'#5a4a5a');X.setLineDash([])}
  for(let i=0;i<10;i++){const[x,y]=at(i),op=i<SV.open,cur=i===SV.open-1,boss=i===4||i===9,p=cur?1+Math.sin(G.rt*4)*.008:1;
    karta(x,y,cw,ch,22,cur?'#5a2430':'#34203a',cur?'#34101a':'#1e1224',cur?'#ffd23a':boss?'#ff7a5a':op?'#d8a44a':'#4a3a4e',cur?7:4);
    X.save();rr(x+10,y+10,cw-20,206,14);X.clip();X.drawImage(t,i%5*640,(i/5|0)*288,640,288,x-55,y+10,458,206);if(!op){X.fillStyle='rgba(14,6,16,.74)';X.fillRect(x,y,cw,ch)}X.restore();
    if(!op){X.strokeStyle='#cfc0d0';X.lineWidth=11;X.beginPath();X.arc(x+cw/2,y+96,28,Math.PI,TAU);X.stroke();karta(x+cw/2-44,y+94,88,66,12,'#b0a0b0','#6a5a70','#cfc0d0',3)}
    round(x+44,y+44,30,op?'#c4262e':'#4a3a4a',op?'#ffe6a8':'#8a7a8a');F(String(i+1),x+44,y+55,32,'#fff3d6','center',0);if(boss){karta(x+cw-166,y+18,148,44,22,'#8a1c2a','#5a0e18','#ff9a5a',3);F("XO'JAYIN",x+cw-92,y+49,22,'#ffe0b0','center',0,800,132)}
    F(LV[i].n,x+cw/2,y+258,26,op?'#fff3d6':'#9a8a9a','center',0,800,cw-24);F(EV[i].n,x+cw/2,y+294,21,op?'#ffb98a':'#7a6a7a','center',0,800,cw-24);if(op)for(let j=0;j<3;j++)star(x+cw/2+(j-1)*52,y+338,21,j<SV.st[i]);else F('Yopiq',x+cw/2,y+346,26,'#9a8a9a','center',0);G.ui.push({id:'lv'+i,x,y,w:cw,h:ch})}
  tugma('shop',"DO'KON",W/2-200,962,400,82,'#2f8a55','#1c5434',36);F(G.msg||"Yulduz: sarkarda qancha kam yaralansa, shuncha ko'p.",40,1066,24,'#cfb8a8','left',0,800,W/2-280)}
// ---- DO'KON
const CH=[{id:'kuch',n:'OTISH KUCHI',pr:[300,600,1100,1900,3000,4500],x:"Har daraja: zarba 10% kuchliroq, o'q tezroq va uzoqroq uchadi. Hamma qurolga ta'sir qiladi."},
 {id:'ot',n:'CHAVANDOZ',pr:[400,500,800,1200,1800],x:"Tugmani bossang, ot choptirib kiradi: kichiklarning boshini uzadi, kattalarni yaralaydi. Kuchaytirsang, tezroq to'ladi."},
 {id:'qalqon',n:'HIMOYACHI ZIRHI',pr:[300,600,1000,1600],x:"Ikki qalqonli himoyachining joni ko'payadi."},
 {id:'zirh',n:'SARKARDA ZIRHI',pr:[350,700,1200,1900],x:"Sarkardaga zarba kamroq o'tadi."}];
const TAB=['QUROLLAR','QAHRAMONLAR','KUCHAYTIRISH'];
function qrasm(w,x,y,s,mw){const sp=AT.sp['w.'+w.ic[0]];if(!sp)return;const k=sp[7],a=w.ic[2],bw=(Math.abs(Math.cos(a))*sp[3]+Math.abs(Math.sin(a))*sp[4])/k,bh=(Math.abs(Math.sin(a))*sp[3]+Math.abs(Math.cos(a))*sp[4])/k,z=Math.min(mw/bw,mw*.86/bh)*s,
  cx=(sp[3]/2-sp[5])/k,cy=(sp[4]/2-sp[6])/k,C=Math.cos(a),S_=Math.sin(a);spr(X,'w.'+w.ic[0],x-(cx*C-cy*S_)*z,y-(cx*S_+cy*C)*z,a,z)}
function chiziqcha(x,y,w,k,c,n=5){const d=w/n;for(let i=0;i<n;i++){rr(x+i*d,y,d-6,18,5);X.fillStyle=i<k?c:'#3a2c48';X.fill();X.lineWidth=2;X.strokeStyle='#140a14';X.stroke()}}
function nurli(x,y,r,c){const g=X.createRadialGradient(x,y,4,x,y,r);g.addColorStop(0,c+'aa');g.addColorStop(1,c+'00');X.fillStyle=g;X.fillRect(x-r,y-r,r*2,r*2)}
function dokon(){const W=G.W,tab=G.tab||0;fon2('#241a34','#100a1a');tepa("DO'KON",'back');const L=(W-1920)/2;
  TAB.forEach((t,i)=>tugma('tab'+i,t,L+400+i*380,132,360,70,tab===i?'#c43a32':'#44365c',tab===i?'#7a141c':'#271d3a',28));
  if(!tab){const sel=WP.find(w=>w.id===(G.sel||G.wp.id))||WP[0],cw=200,chh=268,gap=16,x0=L+28;
    WP.forEach((q,i)=>{const x=x0+(i%6)*(cw+gap),y=226+(i/6|0)*(chh+14),own=SV.own.includes(q.id),R=RAR[q.r],S=q.id===sel.id;karta(x,y,cw,chh,18,S?'#4a3a68':'#2e2244',S?'#2a2040':'#1a1228',S?'#fff0b0':R.c,S?6:3);
      X.save();rr(x+6,y+6,cw-12,chh-12,14);X.clip();nurli(x+cw/2,y+110,130,R.c);qrasm(q,x+cw/2,y+108,1,cw-30);X.restore();
      F(q.n,x+cw/2,y+214,19,'#fff0d0','center',0,800,cw-16);if(G.wp.id===q.id){karta(x+30,y+226,cw-60,32,16,'#d89a2a','#8a5a10','#ffe6a0',2);F("QO'LDA",x+cw/2,y+249,18,'#fff','center',0,800,cw-70)}else if(own)F('✓ OLINGAN',x+cw/2,y+250,19,'#8affb0','center',0,800,cw-20);else{coinI(x+52,y+243,13);F(String(q.pr),x+74,y+252,24,G.coin>=q.pr?'#ffe6a8':'#ff8a7a','left',0)}
      G.ui.push({id:'s'+q.id,x,y,w:cw,h:chh})});
    const w=wpn(sel.id),x=L+1340,y=226,ww=552,R=RAR[sel.r],own=SV.own.includes(sel.id),l=upL(sel.id);karta(x,y,ww,832,24,'#34264c','#181026',R.c,5);
    X.save();rr(x+8,y+8,ww-16,300,18);X.clip();X.fillStyle='#120a1e';X.fillRect(x,y,ww,320);nurli(x+ww/2,y+160,300,R.c);X.globalAlpha=.18;X.fillStyle='#fff';X.translate(x+ww/2,y+158);for(let i=0;i<12;i++){X.rotate(TAU/12);if(!i)X.rotate(G.rt*.2);X.beginPath();X.moveTo(0,0);X.lineTo(400,-36);X.lineTo(400,36);X.fill()}X.setTransform(...G.mx);X.globalAlpha=1;qrasm(sel,x+ww/2,y+158+Math.sin(G.rt*2)*6,1,ww-90);X.restore();
    karta(x+ww/2-110,y+288,220,44,22,R.c,'#2a2040','#fff0d0',2);F(R.n,x+ww/2,y+320,22,'#fff','center',1,800,200);
    F(sel.n,x+ww/2,y+386,36,'#ffe6a8','center',0,800,ww-30);F(sel.us,x+ww/2,y+426,25,'#9ae0ff','center',0,800,ww-30);ora(sel.x,0,ww-60,23).slice(0,3).forEach((s,j)=>F(s,x+ww/2,y+468+j*30,23,'#e8dce8','center',0));
    [['KUCH',sel.kuch,'#ff7a4a'],['TEZLIK',sel.tez,'#5ac8ff']].forEach(([t,v,c],j)=>{F(t,x+34,y+578+j*40,22,'#cfb8c8','left',0,800,150);chiziqcha(x+200,y+562+j*40,320,v,c)});
    F('ZARBA  '+Math.round(w.dm),x+34,y+662,24,'#ffd98a','left',0);F(sel.c?'ZAXIRA  '+sel.c:'ZAXIRA YEMAYDI',x+ww-34,y+662,24,'#ffd98a','right',0,800,260);
    if(own){for(let j=0;j<4;j++)star(x+ww/2+(j-1.5)*48,y+696,18,j<l);tugma(G.wp.id===sel.id?null:'w'+sel.id,G.wp.id===sel.id?"QO'LINGDA":'TANLASH',x+24,y+728,l<4?244:ww-48,80,'#2f8a55','#1c5434',26,G.wp.id!==sel.id);if(l<4)tugma('u'+sel.id,'KUCHAYTIR  '+upC(sel),x+284,y+728,244,80,'#3a6ac0','#1e3a70',24,G.coin>=upC(sel))}
    else tugma('w'+sel.id,'SOTIB OLISH  '+sel.pr,x+24,y+718,ww-48,92,'#c43a32','#7a141c',34,G.coin>=sel.pr)}
  else if(tab===1){const cw=450,gap=30,x0=(W-4*cw-3*gap)/2;HERO.forEach((h,i)=>{const x=x0+i*(cw+gap),y=226,own=SV.hr.includes(h.id),cur=SV.hero===h.id;karta(x,y,cw,832,24,cur?'#4a2a3a':'#2e2244',cur?'#2a101e':'#181026',cur?'#ffd23a':own?'#7dffa0':'#8a7aa8',cur?7:4);
      X.save();rr(x+10,y+10,cw-20,400,18);X.clip();X.fillStyle='#120a1e';X.fillRect(x,y,cw,420);nurli(x+cw/2,y+230,300,['#ffb04a','#5ac86a','#b47aff','#ff6a4a'][i]);X.fillStyle='#2a1a34';X.beginPath();X.ellipse(x+cw/2,y+380,150,26,0,0,TAU);X.fill();
      const a=(G.doll=G.doll||{})[h.id]||(G.doll[h.id]=new Actor(h.who,0,0,h.id==='pahlavon'?.36:.36,1,{weapon:'jav',wk:1.1}));a.x=x+cw/2-14;a.y=y+376;const b=Math.sin(G.rt*2.4+i);a.pose({R:[196,-40+b*6],wa:-64,L:[-96,110-b*5],lean:b*1.5,bob:b*3,head:b*2},1);a.sync(.016);a.draw(X,1);X.restore();
      F(h.n,x+cw/2,y+466,42,'#ffe6a8','center',0,800,cw-30);ora(h.x,0,cw-50,23).slice(0,4).forEach((s,j)=>F(s,x+cw/2,y+510+j*30,23,'#e8dce8','center',0));
      [['JON',h.st[0],'#ff5a5a'],['ZARBA',h.st[1],'#ff9a3a'],['TEZLIK',h.st[2],'#5ac8ff']].forEach(([t,v,c],j)=>{F(t,x+30,y+656+j*34,21,'#cfb8c8','left',0,800,130);chiziqcha(x+170,y+640+j*34,250,v,c)});
      tugma(cur?null:'h'+h.id,cur?'TANLANGAN':own?'TANLASH':'SOTIB OLISH  '+h.pr,x+28,y+742,cw-56,70,cur?'#8a6a2a':own?'#2f8a55':'#c43a32',cur?'#5a4010':own?'#1c5434':'#7a141c',28,own||G.coin>=h.pr)})}
  else{const cw=450,gap=30,x0=(W-4*cw-3*gap)/2;CH.forEach((c,i)=>{const x=x0+i*(cw+gap),y=226,l=SV.ch[c.id]||0,max=c.pr.length,pr=c.pr[l];karta(x,y,cw,832,24,'#2e2244','#181026',l?'#7dffa0':'#d8a44a',4);
      X.save();rr(x+10,y+10,cw-20,340,18);X.clip();X.fillStyle='#120a1e';X.fillRect(x,y,cw,360);nurli(x+cw/2,y+180,280,['#ff6a4a','#ffb04a','#5ac8ff','#5ac86a'][i]);
      if(c.id==='ot'){spr(X,'ot8.'+(Math.floor(G.rt*12)%10),x+cw/2,y+330,0,.34);spr(X,'himoyachi.head_a',x+cw/2-10,y+138,0,.26)}else if(c.id==='qalqon')spr(X,'w.shield',x+cw/2,y+190,0,.6);else if(c.id==='zirh')spr(X,'sarkarda.head_n',x+cw/2+30,y+190,0,.58);else{qrasm(WP[0],x+cw/2,y+180,1,cw-70);for(let k=0;k<3;k++)yol([[x+40,y+236+k*34],[x+140+k*20,y+160+k*34]],9,'#ffd23a80')}X.restore();
      F(c.n,x+cw/2,y+412,34,'#ffe6a8','center',0,800,cw-30);ora(c.x,0,cw-50,24).slice(0,6).forEach((s,j)=>F(s,x+cw/2,y+458+j*33,24,'#e8dce8','center',0));
      for(let j=0;j<max;j++)star(x+cw/2+(j-(max-1)/2)*48,y+690,19,j<l);if(l<max)tugma('c'+i,(l?'KUCHAYTIR  ':'SOTIB OLISH  ')+pr,x+28,y+730,cw-56,80,'#c43a32','#7a141c',28,G.coin>=pr);else F('ENG YUQORI DARAJA',x+cw/2,y+782,28,'#7dffa0','center',0,800,cw-30)})}}
function yoq(){thump(90,.35,.09)}
function dokonAct(id){
  if(/^tab\d$/.test(id)){G.tab=+id[3];play('ushla',.5);return true}
  if(id[0]==='s'&&WP.some(w=>w.id===id.slice(1))){G.sel=id.slice(1);play('ushla',.5);return true}
  if(id[0]==='w'){const q=WP.find(w=>w.id===id.slice(1));if(!q)return false;if(!SV.own.includes(q.id)){if(G.coin<q.pr){yoq();return true}G.coin-=q.pr;SV.own.push(q.id);play('tanga',1,.9);play('galaba',.4)}G.wp=wpn(q.id);play('ushla',.7);G.coinS=G.coin;save();return true}
  if(id[0]==='u'){const q=WP.find(w=>w.id===id.slice(1));if(!q)return false;const c=upC(q);if(G.coin<c){yoq();return true}G.coin-=c;SV.up[q.id]=upL(q.id)+1;if(G.wp.id===q.id)G.wp=wpn(q.id);play('sandon',.9);play('tanga',.7);G.coinS=G.coin;save();return true}
  if(id[0]==='h'){const h=HERO.find(h=>h.id===id.slice(1));if(!h)return false;if(!SV.hr.includes(h.id)){if(G.coin<h.pr){yoq();return true}G.coin-=h.pr;SV.hr.push(h.id);play('tanga',1,.9);play('galaba',.5)}SV.hero=h.id;G.wp=wpn(G.wp.id);G.newHero=1;play('shox',.6);G.coinS=G.coin;save();return true}
  if(/^c\d$/.test(id)){const c=CH[+id[1]],l=SV.ch[c.id]||0,pr=c.pr[l];if(G.coin<pr){yoq();return true}G.coin-=pr;SV.ch[c.id]=l+1;play('tanga',1,.9);play(c.id==='ot'?'shox':'sandon',.7);G.coinS=G.coin;if(c.id==='qalqon')for(const g of G.guards)if(!g.dead){g.max+=35;g.hp+=35}if(c.id==='kuch')G.wp=wpn(G.wp.id);save();return true}
  if(id==='til'){const k=Object.keys(TILLAR);SV.lang=k[(k.indexOf(SV.lang||'uz')+1)%k.length];YZ.clear();for(const s in ST)delete ST[s];save();play('ushla',.7);return true}
  return false}
// ---- YORDAM
const MAL=[["O'YINNI KIMLAR YARATDI",[["Jasurbek","g'oya, syujet, dunyo, o'yin qoidalari, rejissura, tasdiq"],["Claude (Anthropic)","chizmalar, animatsiya, dastur kodi, sinov"],["ElevenLabs","qahramonlar ovozi, musiqa va ayrim tovushlar"],["Z Projects","o'yin studiyasi"]]],
 ["QANDAY O'YNALADI",[["Otish","barmoqni orqaga tort va qo'yvor: nayza oldinga uchadi"],["Zaif joy","ko'z va bosh: eng kuchli zarba"],["O'rgimchak","oyoqlarini yoki qizil belgisini ur"],["Dev","oyog'iga urib tiz cho'ktir, keyin ko'ziga ur"],["Devor","boshlariga tepadan ot yoki portlat"],["Chavandoz","do'kondan olinadi, to'lganda tugmasini bos"],["Yordam","himoyachi, yordamchi va usta: pastdagi tugmalar"]]]];
function malumot(){const W=G.W;fon2('#1e1434','#0e0818');tepa('YORDAM','back');let y=140;
  for(const[h,L]of MAL){const x=W/2-800,hh=88+L.length*52;karta(x,y,1600,hh,20,'#32244a','#1c1230','#d8a44a',4);F(h,W/2,y+52,32,'#ffe6a8','center',0,800,1500);L.forEach(([a,b],i)=>{F(a,x+430,y+104+i*52,27,'#ff9a5a','right',0,800,390);F(b,x+470,y+104+i*52,26,'#fff3d6','left',0,800,1090)});y+=hh+22}
  F('BORONO 2.0  ·  18+',W/2,1056,26,'#9a8aa8','center',0)}
