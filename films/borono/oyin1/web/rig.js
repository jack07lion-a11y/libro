// Bo'g'imli personaj: bosh, tana, panja, qurol rasmdan; qo'l-oyoq jonli chiziladi. Jarohat va sanchilgan nayza a'zoga yopishib yuradi.
const INK='#0d0a09',LW=11.5,TAU=Math.PI*2,D2R=Math.PI/180;
const lerp=(a,b,t)=>a+(b-a)*t,cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0];
const ease=t=>1-(1-cl(t))**3,smooth=t=>(t=cl(t),t*t*(3-2*t)),v2=(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t)];
// ---- matritsa
const mT=(x,y)=>[1,0,0,1,x,y],mR=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,s,-s,c,0,0]},mS=(x,y)=>[x,0,0,y,0,0];
const mul=(m,n)=>[m[0]*n[0]+m[2]*n[1],m[1]*n[0]+m[3]*n[1],m[0]*n[2]+m[2]*n[3],m[1]*n[2]+m[3]*n[3],m[0]*n[4]+m[2]*n[5]+m[4],m[1]*n[4]+m[3]*n[5]+m[5]];
const ap=(m,x,y)=>[m[0]*x+m[2]*y+m[4],m[1]*x+m[3]*y+m[5]];
const inv=m=>{const d=m[0]*m[3]-m[1]*m[2];return[m[3]/d,-m[1]/d,-m[2]/d,m[0]/d,(m[2]*m[5]-m[3]*m[4])/d,(m[1]*m[4]-m[0]*m[5])/d]};
const chain=(...a)=>a.reduce(mul);
// ---- rasm bo'laklari
const AT={img:[],sp:{},cfg:{}};
function spr(c,n,x=0,y=0,r=0,sx=1,sy=sx){const s=AT.sp[n];if(!s)return;const k=s[7];if(!x&&!y&&!r&&sx===1&&sy===1){c.drawImage(AT.img[s[0]],s[1],s[2],s[3],s[4],-s[5]/k,-s[6]/k,s[3]/k,s[4]/k);return}
  c.save();c.translate(x,y);if(r)c.rotate(r);c.scale(sx,sy);c.drawImage(AT.img[s[0]],s[1],s[2],s[3],s[4],-s[5]/k,-s[6]/k,s[3]/k,s[4]/k);c.restore()}
function javRear(c,dep,n='w.jav'){const s=AT.sp[n],k=s[7],w=Math.max(1,Math.min(s[3],(330-dep)*k+s[5]));c.drawImage(AT.img[s[0]],s[1],s[2],w,s[4],-s[5]/k,-s[6]/k,w/k,s[4]/k)}
const BL={orc:['#3f9a2a','#1d5216','#86df5c'],man:['#bf1d1f','#5e0a0e','#ff6a55']};
function limb(c,P,w0,w1,fill,shade=.24){          // uchi ingichkalashadigan yumshoq qo'l-oyoq
  const n=P.length,L=[],R=[];
  for(let i=0;i<n;i++){const a=P[Math.max(0,i-1)],b=P[Math.min(n-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1;const w=lerp(w0,w1,i/(n-1))/2;L.push([P[i][0]-dy/d*w,P[i][1]+dx/d*w]);R.push([P[i][0]+dy/d*w,P[i][1]-dx/d*w])}
  c.beginPath();c.moveTo(L[0][0],L[0][1]);for(let i=1;i<n;i++)c.lineTo(L[i][0],L[i][1]);for(let i=n-1;i>=0;i--)c.lineTo(R[i][0],R[i][1]);c.closePath();
  c.moveTo(P[0][0]+w0/2,P[0][1]);c.arc(P[0][0],P[0][1],w0/2,0,TAU);c.moveTo(P[n-1][0]+w1/2,P[n-1][1]);c.arc(P[n-1][0],P[n-1][1],w1/2,0,TAU);
  c.lineJoin='round';c.lineWidth=17;c.strokeStyle=INK;c.stroke();c.fillStyle=fill;c.fill('nonzero');
  if(shade){const low=(L[n>>1][1]>R[n>>1][1])?L:R;c.beginPath();for(let i=0;i<n;i++){const q=v2(low[i],P[i],.16);i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])}c.lineWidth=Math.min(w0,w1)*.24;c.strokeStyle='rgba(30,10,60,'+shade+')';c.lineCap='round';c.stroke()}
}
function smoothPath(c,P){const n=P.length;c.beginPath();let m=v2(P[n-1],P[0],.5);c.moveTo(m[0],m[1]);for(let i=0;i<n;i++){m=v2(P[i],P[(i+1)%n],.5);c.quadraticCurveTo(P[i][0],P[i][1],m[0],m[1])}c.closePath()}
function drip(c,x,y,len,w,col){c.lineCap='round';c.beginPath();c.moveTo(x,y);c.lineTo(x,y+len);c.lineWidth=w+7;c.strokeStyle=INK;c.stroke();c.lineWidth=w;c.strokeStyle=col;c.stroke()}
// ---- jarohat turlari: vaqt o'tgan sari qon oqadi
function wound(c,w,B,down){
  const g=ease(w.t/.12),k=(w.k||1)*(.7+.3*g),run=Math.min(1,w.t/2.4);c.save();c.translate(w.x,w.y);
  c.save();c.rotate(down);for(const d of w.d)drip(c,d[0]*k,4,d[1]*run*k,d[2],B[0]);c.restore();
  c.rotate(w.a);c.scale(k,k);c.lineJoin='round';
  if(w.type==='graze'){for(const[y,l]of[[-17,36],[0,52],[16,30]]){c.beginPath();c.moveTo(-l,y);c.quadraticCurveTo(0,y-9,l,y+3);c.quadraticCurveTo(0,y+6,-l,y);c.lineWidth=8;c.strokeStyle=INK;c.stroke();c.fillStyle=B[0];c.fill()}}
  else if(w.type==='cut'){c.beginPath();c.moveTo(-62,0);c.quadraticCurveTo(0,-24,62,4);c.quadraticCurveTo(0,26,-62,0);c.lineWidth=12;c.strokeStyle=INK;c.stroke();c.fillStyle=B[1];c.fill();c.beginPath();c.moveTo(-40,0);c.quadraticCurveTo(0,-9,42,3);c.quadraticCurveTo(0,14,-40,0);c.fillStyle=B[0];c.fill();c.fillStyle=B[2];c.fillRect(-20,-6,22,4)}
  else{const e=w.type==='eye'?1.55:1;c.beginPath();for(let i=0;i<12;i++){const a=i/12*TAU,r=(i%2?25:38+w.j[i%4]*13)*e;i?c.lineTo(Math.cos(a)*r,Math.sin(a)*r*.9):c.moveTo(r,0)}c.closePath();c.lineWidth=8;c.strokeStyle=INK;c.stroke();c.fillStyle=B[0];c.fill();
    c.beginPath();c.ellipse(0,0,17*e,14*e,0,0,TAU);c.fillStyle=B[1];c.fill();c.lineWidth=5;c.stroke();c.beginPath();c.arc(-6*e,-6*e,4*e,0,TAU);c.fillStyle=B[2];c.fill()}
  c.restore();
}
const mkWound=(type,x,y,a=0,k=1)=>({type,x,y,a,k,t:0,j:[rnd(),rnd(),rnd(),rnd()],d:type==='graze'?[[rnd(-20,20),rnd(20,50),5]]:[[rnd(-16,-4),rnd(50,120),8],[rnd(4,18),rnd(30,90),6]]});

class Rig{
  constructor(who,o={}){this.who=who;this.c=AT.cfg[who];this.o=o;this.B=this.c.orc?BL.orc:BL.man;this.w=[];this.st=[];this.lost={};this.bend={l:1,r:1};this.weapon=o.weapon;this.wk=o.wk||.95;this.shield=o.shield;this.body=who+'.body'+(who.startsWith('askar')?(o.cloth||0):'');
    this.p={bob:0,lean:0,head:0,hy:0,L:[-80,120],R:[150,20],wa:20,fl:[-14,0],fr:[16,0],face:'n',hl:'fist',hR:'grip',sq:1};this.root=mT(0,0);this.compute()}
  arm(sd){const c=this.c,p=this.p,sg=sd==='l'?-1:1;let[dx,dy]=sd==='l'?p.L:p.R;const sh=[sg*c.shw,-c.shy],d=Math.max(Math.hypot(dx,dy),30);let k=Math.max(1,d/(c.U+c.F)*1.002),U=c.U*k,F=c.F*k;const dd=Math.max(d,Math.abs(U-F)+2),A=Math.acos(cl((U*U+dd*dd-F*F)/(2*U*dd),-1,1)),a0=Math.atan2(dy,dx);
    const f=b=>U*Math.sin(a0+b*A)+.8*sg*U*Math.cos(a0+b*A);let b=this.bend[sd];if(f(-b)>f(b)+26)b=this.bend[sd]=-b;
    const a=a0+b*A,E=[sh[0]+U*Math.cos(a),sh[1]+U*Math.sin(a)],T=[sh[0]+dx,sh[1]+dy],P=[sh,v2(sh,E,.3)],q0=v2(sh,E,.6),q1=v2(E,T,.4);
    for(let i=0;i<=5;i++){const t=i/5,u=1-t;P.push([u*u*q0[0]+2*t*u*E[0]+t*t*q1[0],u*u*q0[1]+2*t*u*E[1]+t*t*q1[1]])}P.push(v2(q1,T,.5),T);
    const fa=Math.atan2(T[1]-E[1],T[0]-E[0]),R=c.R*.62;return{P,fa,ua:a,h:[T[0]+Math.cos(fa)*R,T[1]+Math.sin(fa)*R]}}
  leg(i){const c=this.c,p=this.p,sg=i?1:-1,[dx,dy]=i?p.fr:p.fl,h=[sg*c.hip*.38,-c.leg+p.bob],f=[sg*c.hip*.42+dx,-24+dy],L=c.leg-20,d=Math.hypot(f[0]-h[0],f[1]-h[1]),k=Math.sqrt(Math.max(0,L*L-d*d))*.62+4,m=[(h[0]+f[0])/2+k,(h[1]+f[1])/2];const P=[];for(let j=0;j<=5;j++){const t=j/5,u=1-t;P.push([u*u*h[0]+2*t*u*m[0]+t*t*f[0],u*u*h[1]+2*t*u*m[1]+t*t*f[1]])}return P}
  compute(){const c=this.c,p=this.p;this.U=chain(mT(0,-c.leg+p.bob),mR(p.lean*D2R),mS(1+(1-p.sq)*.6,p.sq),mT(0,c.leg));this.Hm=chain(this.U,mT(0,-c.heady+c.hh*.7+p.hy),mR(p.head*D2R),mT(0,-c.hh*.7));this.al=this.arm('l');this.ar=this.arm('r');this.lg=[this.leg(0),this.leg(1)]}
  // a'zoning joyi: matritsa (personaj fazosida)
  mat(part,u=.5){if(part==='head')return this.Hm;if(part==='body'||part==='shield')return this.U;if(part==='armL'||part==='armR'){const P=(part==='armL'?this.al:this.ar).P,i=cl(u,0,.999)*(P.length-1),j=i|0,q=v2(P[j],P[j+1],i-j);return chain(this.U,mT(q[0],q[1]),mR(Math.atan2(P[j+1][1]-P[j][1],P[j+1][0]-P[j][0])))}
    const P=this.lg[part==='legR'?1:0],i=cl(u,0,.999)*(P.length-1),j=i|0,q=v2(P[j],P[j+1],i-j);return mul(mT(q[0],q[1]),mR(Math.atan2(P[j+1][1]-P[j][1],P[j+1][0]-P[j][0])))}
  under(c,part,sp){for(const s of this.st)if(s.part===part){c.save();if(!sp){const m=this.mat(part,s.u);c.transform(...m)}c.translate(s.x,s.y);c.rotate(s.a+Math.sin(s.t*46)*.09*Math.exp(-s.t*7));c.scale(s.k,s.k);c.translate(-330,0);spr(c,s.n||'w.jav');c.restore()}}
  over(c,part,sp){const down=-this.down;for(const s of this.st)if(s.part===part){c.save();if(!sp)c.transform(...this.mat(part,s.u));c.translate(s.x,s.y);c.rotate(s.a+Math.sin(s.t*46)*.09*Math.exp(-s.t*7));c.scale(s.k,s.k);c.translate(-330,0);javRear(c,s.dep,s.n);c.restore()}
    for(const w of this.w)if(w.part===part){c.save();const m=this.mat(part,w.u);if(!sp)c.transform(...m);wound(c,w,this.B,down-Math.atan2(m[1],m[0]));c.restore()}}
  drawArm(c,sd){const k=sd==='l'?'armL':'armR',g=this.c,a=sd==='l'?this.al:this.ar,[w0,,w2]=g.aw,lost=this.lost[k];this.under(c,k);c.save();c.transform(...this.U);let P=a.P;
    if(lost)P=P.slice(0,5);const fill=(g.short||g.bare)?g.skin:g.sleeve;limb(c,P,w0-4,lost?w0*.8:w2,fill);
    if(g.short)limb(c,P.slice(0,lost?4:6),w0*1.1,w0*1.0,g.sleeve,.3);
    if(g.bare&&!lost){c.beginPath();const q=P[3],r=P[1];c.moveTo(r[0]+8,r[1]+w0*.12);c.quadraticCurveTo(q[0],q[1]+w0*.32,P[4][0],P[4][1]+w0*.10);c.lineWidth=6.5;c.strokeStyle=INK;c.lineCap='round';c.stroke()}
    if(lost){const e=P[4];c.beginPath();c.ellipse(e[0],e[1],w0*.42,w0*.5,a.ua,0,TAU);c.fillStyle=this.B[0];c.fill();c.lineWidth=9;c.strokeStyle=INK;c.stroke();c.beginPath();c.arc(e[0],e[1],w0*.15,0,TAU);c.fillStyle='#f3ead0';c.fill();c.lineWidth=6;c.stroke()}
    else{const wp=sd==='l'?this.wl:this.weapon;const of=sd==='l'?this.wlo||0:0,wr=(this.p.wl||0)*D2R;if(this.str&&sd==='r'){const A=this.p.wa*D2R,k=this.wk,C_=Math.cos(A),S_=Math.sin(A),q=(x,y)=>[a.h[0]+(x*C_-y*S_)*k,a.h[1]+(x*S_+y*C_)*k],u=q(-118,-300),d=q(-118,300),m=this.str===1?this.al.h:q(-118,0);for(const[w_,cc]of[[13,INK],[5,'#fff6dc']]){c.beginPath();c.moveTo(...u);c.lineTo(...m);c.lineTo(...d);c.lineWidth=w_;c.strokeStyle=cc;c.lineJoin='round';c.stroke()}}if(wp)spr(c,'w.'+wp,a.h[0]+Math.cos(wr)*of,a.h[1]+Math.sin(wr)*of,this.p[sd==='l'?'wl':'wa']*D2R,sd==='l'?this.wkl||1:this.wk);
      const T=a.P[a.P.length-1],sg=sd==='l'?-1:1,px=-Math.sin(a.fa),py=Math.cos(a.fa),mir=px*-sg*.65-py*.76>0?-1:1,kd=sd==='l'?this.p.hl:this.p.hR;spr(c,this.who+'.'+kd,T[0],T[1],a.fa,1,kd==='open'?-mir:mir)}
    if(AT.sp[this.who+'.pauld'])spr(c,this.who+'.pauld',a.P[0][0],a.P[0][1],a.ua);
    c.restore();this.over(c,k)}
  cape(c,t,wind){const g=this.c,T=g.shy,w=30+wind*70,f=(i,a)=>Math.sin(t*5.2+i*1.1)*a*(.5+wind);const P=[[-g.shw*.8,-T-60],[40,-T-64],[20,-150],[-60,-50+f(1,6)],[-130-w,-34+f(2,12)],[-196-w,8+f(3,16)],[-236-w*1.4,-54+f(4,20)],[-290-w*1.5,-30+f(5,24)],[-296-w*1.3,-150+f(5.5,18)],[-226-w*.7,-T+44+f(2,8)]];
    c.save();c.transform(...this.U);smoothPath(c,P);c.fillStyle='#8f1c28';c.fill();c.save();c.clip();c.lineCap='round';c.lineWidth=60;c.strokeStyle='rgba(40,4,20,.35)';c.beginPath();c.moveTo(-60,-T);c.quadraticCurveTo(-80,-T+140,-30,-40);c.stroke();c.lineWidth=7;c.strokeStyle='#4e0a14';for(let i=0;i<4;i++){c.beginPath();c.moveTo(-70-i*26,-T-10);c.quadraticCurveTo(-100-i*42-w*.4,-T+140+f(i,10),-120-i*52-w,-20+f(i+2,16));c.stroke()}
      c.beginPath();c.moveTo(...P[3]);for(let i=4;i<9;i++){const m=v2(P[i-1],P[i],.5);c.quadraticCurveTo(P[i-1][0],P[i-1][1],m[0],m[1])}c.lineWidth=30;c.strokeStyle='#e2a93f';c.stroke();c.restore();smoothPath(c,P);c.lineWidth=LW;c.strokeStyle=INK;c.stroke();c.restore()}
  draw(c,t=0,wind=.5){const g=this.c,p=this.p,who=this.who;this.down=Math.atan2(this.root[1],this.root[0]);if(this.root[0]<0)this.down=Math.PI-this.down;
    if(who==='sarkarda')this.cape(c,t,wind);
    if(who==='himoyachi')spr(c,'himoyachi.legs');
    else for(const i of[0,1]){const k=i?'legR':'legL',P=this.lg[i],w=Math.min(84,g.hip*.72);this.under(c,k);limb(c,P,w-6,w*.8,g.pants,.3);const f=P[5],a=Math.atan2(f[1]-P[3][1],f[0]-P[3][0])-Math.PI/2;if(who==='sarkarda')spr(c,'sarkarda.shin',(P[3][0]+P[4][0])/2,(P[3][1]+P[4][1])/2,a);spr(c,who+'.shoe',f[0],f[1],a*.5+(p['ft'+i]||0));this.over(c,k)}
    this.under(c,'body');c.save();c.transform(...this.U);spr(c,this.body);c.restore();this.over(c,'body');
    this.drawArm(c,'l');
    if(this.lost.head){c.save();c.transform(...this.U);c.beginPath();c.ellipse(0,-g.shy-54,44,20,0,0,TAU);c.fillStyle=this.B[0];c.fill();c.lineWidth=10;c.strokeStyle=INK;c.stroke();c.beginPath();c.arc(0,-g.shy-56,10,0,TAU);c.fillStyle='#f3ead0';c.fill();c.lineWidth=5;c.stroke();c.restore()}
    else{this.under(c,'head');c.save();c.transform(...this.Hm);spr(c,who+'.head_'+p.face);if(this.helm>0)spr(c,'w.dubulga');c.restore();this.over(c,'head')}
    if(this.shield&&this.shieldBack)this.drawShield(c);
    this.drawArm(c,'r');
    if(this.shield&&!this.shieldBack)this.drawShield(c)}
  drawShield(c){const o=this.p.sh||[140,-190];this.under(c,'shield');c.save();c.transform(...this.U);spr(c,'w.'+this.shield,o[0],o[1],(this.p.sa||0)*D2R,this.shk||1);c.restore();this.over(c,'shield')}
  tick(dt){for(const w of this.w)w.t+=dt;for(const s of this.st)s.t+=dt}
  // nuqta (dunyo) qaysi a'zoga tegdi? pad: atrofidagi zaxira
  hit(x,y,pad=0){const g=this.c,q=ap(inv(this.root),x,y);
    if(!this.lost.head){const h=ap(inv(this.Hm),q[0],q[1]),r=(h[0]/(g.hw*1.02+pad))**2+(h[1]/(g.hh*1.04+pad))**2;if(r<1)return{part:'head',x:h[0],y:h[1],r}}
    const u=ap(inv(this.U),q[0],q[1]);const dA=(P,w)=>{let b=1e9,bi=0;for(let i=0;i<P.length;i++){const d=Math.hypot(P[i][0]-u[0],P[i][1]-u[1]);if(d<b){b=d;bi=i}}return b<w?bi/(P.length-1):-1};
    if(!this.lost.armR){const k=dA(this.ar.P.concat([this.ar.h]),g.aw[1]*.46+pad);if(k>.25)return{part:'armR',u:k,x:0,y:0}}
    const top=-g.shy-50,bot=-g.leg+26;if(u[1]>top-pad&&u[1]<bot+pad){const k=(u[1]-top)/(bot-top),w=lerp(g.shw*.95,g.hip,k)+pad;if(Math.abs(u[0])<w)return{part:'body',x:u[0],y:u[1],low:k>.5}}
    if(!this.lost.armL){const k=dA(this.al.P.concat([this.al.h]),g.aw[1]*.4+pad);if(k>.35)return{part:'armL',u:k,x:0,y:0}}
    for(const i of[1,0]){const P=this.lg[i];for(let j=1;j<6;j++)if(Math.hypot(P[j][0]-q[0],P[j][1]-q[1])<44+pad)return{part:i?'legR':'legL',u:j/6,x:0,y:0}}
    return null}
}
