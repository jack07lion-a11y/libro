const K=(function(){
// Dvigatel: SVG satr qaytaradi, 360x640. Hammasi vaqt funksiyasi.
let _id=0; const uid=()=>'u'+(_id++), PI=Math.PI, sin=Math.sin, cos=Math.cos;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), mix=(a,b,k)=>a+(b-a)*k;
const ez=x=>{x=cl(x);return x*x*(3-2*x)}, seg=(t,a,b)=>ez((t-a)/(b-a));
const pop=x=>{x=cl(x);const c=1.9;return x<=0?0:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const rnd=s=>{const v=sin(s*127.1+311.7)*43758.5453;return v-Math.floor(v)};
const G=(x,y,s,r,c)=>`<g transform="translate(${x} ${y}) rotate(${r||0}) scale(${s})">${c}</g>`;
const OL='#2a1b2b';
function hex(c){return [1,3,5].map(i=>parseInt(c.slice(i,i+2),16))}
function sh(c,k){const h=hex(c);return '#'+h.map(v=>Math.round(cl(k<0?v*(1+k):v+(255-v)*k,0,255)).toString(16).padStart(2,'0')).join('')}
function smooth(p,closed=true){const n=p.length,g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];let d=`M${p[0][0].toFixed(1)} ${p[0][1].toFixed(1)}`;
 for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),e=g(i+2);d+=`C${(b[0]+(c[0]-a[0])/6).toFixed(1)} ${(b[1]+(c[1]-a[1])/6).toFixed(1)} ${(c[0]-(e[0]-b[0])/6).toFixed(1)} ${(c[1]-(e[1]-b[1])/6).toFixed(1)} ${c[0].toFixed(1)} ${c[1].toFixed(1)}`}return d+(closed?'Z':'')}
const P=(d,f,w=0,s=OL,x='')=>`<path d="${d}" fill="${f}" ${w?`stroke="${s}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`:''} ${x}/>`;
const C=(x,y,r,f,w=0,s=OL,ry)=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${ry||r}" fill="${f}" ${w?`stroke="${s}" stroke-width="${w}"`:''}/>`;
const R=(x,y,w,h,f,r=0,sw=0,x2='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${sw?`stroke="${OL}" stroke-width="${sw}"`:''} ${x2}/>`;
const T=(x,y,s,z,f='#fff',o=OL,w=.16,x2='')=>`<text x="${x}" y="${y}" font-family="Lil" font-size="${z}" text-anchor="middle" fill="${f}" ${w?`stroke="${o}" stroke-width="${z*w*2}" paint-order="stroke" stroke-linejoin="round"`:''} ${x2}>${s}</text>`;
const tag=(x,y,s,z,f,t,a=0,r=-4,o=OL)=>{const k=pop((t-a)/.35);return k?G(x,y,k,r+sin(t*2)*1,T(0,0,s,z,f,o)):''};
const lg=(a,b,x=0)=>{const i=uid();return [`<linearGradient id="${i}" x1="0" y1="0" x2="${x?1:0}" y2="${x?0:1}">${[].concat(a,b).map((c,k,q)=>`<stop offset="${k/(q.length-1)}" stop-color="${c}"/>`).join('')}</linearGradient>`,`url(#${i})`]};
const rg=(c,o=1)=>{const i=uid();return [`<radialGradient id="${i}"><stop offset="0" stop-color="${c}" stop-opacity="${o}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`,`url(#${i})`]};
const glow=(x,y,r,c,o=.8,ry)=>{const [d,u]=rg(c,o);return d+C(x,y,r,u,0,0,ry)};
const cam=(c,z=1,x=180,y=320,r=0)=>`<g transform="translate(180 320) rotate(${r}) scale(${z}) translate(${-x} ${-y})">${c}</g>`;
const blur=(c,b)=>`<g style="filter:blur(${b}px)">${c}</g>`;
const shadow=(x,y,r)=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r*.2}" fill="#0b1020" opacity=".33"/>`;

// ---------- PERSONAJ ----------
// bosh profili: [y, yarim kenglik] yuqoridan pastga
const HEADS={
 pear:[[-40,0],[-37,17],[-24,29],[-6,33],[12,38],[27,34],[37,20],[41,0]],
 long:[[-44,0],[-42,18],[-30,30],[-10,32],[10,31],[26,27],[40,15],[44,0]],
 box:[[-40,0],[-39,22],[-28,32],[-8,33],[12,33],[28,30],[39,18],[41,0]],
 tri:[[-41,0],[-39,20],[-28,34],[-10,35],[8,30],[24,21],[37,10],[41,0]],
 bean:[[-52,0],[-49,17],[-36,26],[-12,27],[10,29],[30,26],[46,14],[50,0]],
 oval:[[-45,0],[-42,18],[-30,28],[-8,30],[12,28],[28,22],[41,11],[45,0]],
 dia:[[-40,0],[-37,16],[-22,29],[-2,35],[14,31],[28,20],[38,9],[41,0]]};
const headPts=(s)=>{const h=HEADS[s];return [...h.map(p=>[p[1],p[0]]),...h.slice(1,-1).reverse().map(p=>[-p[1],p[0]])]};
function eye(x,y,r,m,t,sq,ring,look){const bl=(t*0.37+ring.length*.13)%1>.965?0.08:1;let o={shock:1.3,surprised:1.2,sleepy:.4,smug:.55,happy:1,cry:.9,sad:.85,angry:.75}[m]||1;
 if(m=='joy')return P(`M${x-r} ${y+3}Q${x} ${y-r*1.3} ${x+r} ${y+3}`,'none',3.4);
 const ry=r*1.12*Math.min(o,1.25)*bl,rx=r*(o>1?1.08:1)*sq,i=uid(),pr=(m=='shock'?.26:.5)*r,lx=x+(look[0]||0)*r*.45*sq,ly=y+(look[1]||0)*r*.45;
 return `<clipPath id="${i}">${C(x,y,rx,'#000',0,0,ry)}</clipPath>`+C(x,y,rx,'#fff',2.4,OL,ry)+`<g clip-path="url(#${i})">${C(lx,ly,pr*1.35,ring)}${C(lx,ly,pr,'#1b1014')}${C(lx-pr*.4,ly-pr*.5,pr*.38,'#fff')}${o<.7?R(x-r*1.3,y-r*1.6,r*2.6,r*1.15,'#0003'):''}</g>`}
function mouth(x,y,w,m,t,talk){const q=talk?Math.abs(sin(t*11)*.7+sin(t*17)*.3):0,i=uid();
 const open=(h,W=w,smile=1)=>{const d=smile>0?`M${x-W} ${y-3}Q${x} ${y+2} ${x+W} ${y-3}Q${x+W*.8} ${y+h} ${x} ${y+h}Q${x-W*.8} ${y+h} ${x-W} ${y-3}Z`:`M${x-W} ${y+h*.8}Q${x-W*.6} ${y-h*.4} ${x} ${y-h*.4}Q${x+W*.6} ${y-h*.4} ${x+W} ${y+h*.8}Q${x} ${y+h*.6} ${x-W} ${y+h*.8}Z`;
  return `<clipPath id="${i}"><path d="${d}"/></clipPath>`+P(d,'#5b1220',2.4)+`<g clip-path="url(#${i})">${R(x-W,y-h*.5-3,W*2,h*.5+6,smile>0?'#fff':'#5b1220')}${C(x,y+h,W*.6,'#f0697a',0,0,h*.38)}</g>`+P(d,'none',2.4)};
 if(m=='shock')return C(x,y+7,w*.62,'#5b1220',2.4,OL,13+sin(t*9))+C(x,y+15,w*.35,'#f0697a',0,0,4);
 if(m=='surprised')return C(x,y+4,w*.4,'#5b1220',2.4,OL,7);
 if(m=='joy'||m=='shout')return open(19+q*4+sin(t*8)*1.5,w*1.15);
 if(m=='cry')return open(12+sin(t*10)*2,w,-1);
 if(m=='happy')return open(9+q*9);
 if(m=='sad')return P(`M${x-w*.7} ${y+6}Q${x} ${y-5} ${x+w*.7} ${y+6}`,'none',3);
 if(m=='smug')return talk?open(4+q*9):P(`M${x-w*.6} ${y+2}Q${x+w*.2} ${y+7} ${x+w*.9} ${y-6}`,'none',3)+P(`M${x+w*.8} ${y-9}q4 3 3 7`,'none',2);
 if(m=='angry')return R(x-w*.8,y-3,w*1.6,9,'#fff',3,2.4)+P(`M${x-w*.4} ${y-3}v9M${x} ${y-3}v9M${x+w*.4} ${y-3}v9`,'none',1.4);
 return talk?open(4+q*9,w*.8):P(`M${x-w*.6} ${y}Q${x} ${y+4} ${x+w*.6} ${y}`,'none',3)}
function hairCap(sp,t,yaw,back){const h=headPts(sp.head),H=HEADS[sp.head],top=H[0][0],hr=sp.hair,pts=[],n=16;
 const wAt=y=>{for(let i=0;i<H.length-1;i++)if(y>=H[i][0]&&y<=H[i+1][0])return mix(H[i][1],H[i+1][1],(y-H[i][0])/(H[i+1][0]-H[i][0]));return 0};
 const sy=back?(hr.nape||24):hr.side, W=back?Math.max(...H.map(q=>q[1]))+2:wAt(sy)+1.5;
 for(let i=0;i<=n;i++){const a=PI+PI*i/n,j=(hr.jag||0)*(i%2?1:-.4),rx=Math.max(W,30)+hr.th*.35+j*.5+(back?2:0),ry=sy-top+hr.th+j+(hr.lift||0)*Math.exp(-Math.pow((i/n-(hr.lx||.5))*4,2));const cx_=back?Math.sign(cos(a))*Math.pow(Math.abs(cos(a)),.6):cos(a);pts.push([cx_*rx+(i>2&&i<n-2?sin(t*2.3+i)*.7:0),sy+sin(a)*ry])}
 let d=smooth(pts,false);const f=back?[[.5,0]]:hr.fr;
 if(back)d+=`Q0 ${sy+9} ${pts[0][0]} ${pts[0][1]}Z`;
 else{d+=`L${(W-7).toFixed(1)} ${sy}`;for(const q of f){d+=`L${mix(W-7,-W+7,q[0])+yaw*9} ${q[1]}`}d+=`L${-W+7} ${sy}Z`}
 let s=P(d,hr.c,2.8);s+=P(smooth(pts.slice(4,10).map(p=>[p[0]*.72,p[1]*.86+hr.th*.2]),false),'none',3.5,sh(hr.c,.28),'opacity=".8"');
 if(hr.strands)for(let k=0;k<6;k++)s+=P(`M${-18+k*7} ${top-hr.th*.6}q${3+yaw*4} 6 ${1+k%2*3} 12`,'none',1.6,sh(hr.c,.3));
 return s}
function head(sp,{t=0,mood='neutral',talk=0,yaw=0,look=[0,0],back=0,sant=0}){
 yaw=cl(yaw,-.72,.72);const pts=headPts(sp.head),d=smooth(pts),i=uid(),f=yaw*12,s=[],sk=sp.skin,ds=sh(sk,-.2);
 const ear=(x,k)=>C(x,2,8*(sp.ear||1)*k,sk,2.6,OL,11*(sp.ear||1))+P(`M${x-3*Math.sign(x)*0-2} -3q5 4 1 9`,'none',1.8,ds);
 const ew=HEADS[sp.head][3][1];
 s.push(ear(-ew-2+Math.max(0,-yaw)*6+yaw*8,1-Math.max(0,-yaw)*.9),ear(ew+2+yaw*8,1-Math.max(0,yaw)*.9));
 s.push(`<clipPath id="${i}"><path d="${d}"/></clipPath>`,P(d,sk),`<g clip-path="url(#${i})">`,C(-34,14,22,ds,0,0,60),C(16,-20,16,sh(sk,.22),0,0,12),(sp.beard&&!back)?P(`M-50 ${sp.beard.y}Q${-22+f} ${sp.beard.y+3} ${-17+f} ${sp.beard.y+7}Q${f} ${sp.beard.y+sp.beard.d} ${17+f} ${sp.beard.y+7}Q${22+f} ${sp.beard.y+3} 50 ${sp.beard.y}V60H-50Z`,sp.beard.c,0,0,`opacity="${sp.beard.o||1}"`):'',`</g>`,P(d,'none',3));
 if(!back){const er=(sp.eye||9.5),gap=sp.gap||14,ey=sp.ey||-4;
  const sl=yaw<0?1-Math.abs(yaw)*.6:1,sr=yaw>0?1-yaw*.6:1;
  const ex1=-gap*(1-Math.abs(yaw)*.15)+f,ex2=gap*(1-Math.abs(yaw)*.15)+f;
  s.push(C(ex1-7,15,7,sp.blush||'#ff7d7d',0,0,4.5).replace('/>',' opacity=".4"/>'),C(ex2+6,15,7,sp.blush||'#ff7d7d',0,0,4.5).replace('/>',' opacity=".4"/>'));
  s.push(eye(ex1,ey,er*(sp.big||1.06),mood,t,sl,sp.ring||'#7a4a22',look),eye(ex2,ey,er,mood,t,sr,sp.ring||'#7a4a22',look));
  const B={shock:[-9,0],surprised:[-7,0],sad:[-3,-6],cry:[-3,-7],angry:[2,7],smug:[0,3],joy:[-5,-1],shout:[-6,-1]}[mood]||[-1,1],bw=sp.brow||4,by=ey-er-6+B[0]+sin(t*1.7)*.6,sm=mood=='smug'?-6:0;
  s.push(P(`M${ex1-9} ${by-B[1]}Q${ex1} ${by-4} ${ex1+9} ${by+B[1]}`,'none',bw,sp.browc||sp.hair.c),P(`M${ex2-9} ${by+B[1]+sm}Q${ex2} ${by-4+sm} ${ex2+9} ${by-B[1]+sm}`,'none',bw,sp.browc||sp.hair.c));
  const nx=f*1.5,ns=sp.nose||6,ny=ey+er+1;
  s.push(P(`M${nx-ns*.2} ${ny-8}Q${nx+ns*(1+yaw)} ${ny+2} ${nx+ns*(.7+yaw*.5)} ${ny+ns*.7}Q${nx} ${ny+ns*1.3} ${nx-ns*.8} ${ny+ns*.6}`,sh(sk,-.08),2.4));
  s.push(mouth(f*1.05,sp.my||23,sp.mw||12,mood,t,talk));
  if(sp.must)s.push(P(`M${f-13} ${sp.my-6}Q${f} ${sp.my-13} ${f+13} ${sp.my-6}Q${f} ${sp.my-8} ${f-13} ${sp.my-6}Z`,sp.must,1,sp.must));
  if(sp.fr)for(const q of [[-20,12],[-16,16],[19,12],[23,16]])s.push(C(q[0]+f*.8,q[1],1.5,ds));
  if(mood=='cry')for(let k=0;k<2;k++)for(const e of [ex1,ex2]){const q=(t*1.1+k*.5)%1;s.push(P(`M${e} ${ey+er+q*30}q-5 8 0 10q5 -2 0 -10`,'#7fd6ff',1.4))}
  if(mood=='shock')for(let k=0;k<2;k++){const q=(t*.9+k*.5)%1;s.push(P(`M${k?ew+10:-ew-10} ${-26+q*24}q-4 7 0 9q4 -2 0 -9`,'#a7e6ff',1.4))}
 }
 s.push(hairCap(sp,t,yaw,back));
 if(sp.cowlick){const w=sin(t*5)*4;s.push(P(`M-13 -44Q${-12+w} -60 ${-20+w} -66Q${-4+w} -64 ${1+w*.5} -55Q${2+w} -68 ${13+w} -73Q${10+w} -58 11 -45Z`,sp.hair.c,2.8))}
 if(sp.band)s.push(P(`M${-ew-1} -20Q0 -30 ${ew+1} -20`,'none',5,sp.band));
 if(sp.phones)s.push(P(`M${-ew-5} 0C${-ew-8} -72 ${ew+8} -72 ${ew+5} 0`,'none',8),P(`M${-ew-5} 0C${-ew-8} -72 ${ew+8} -72 ${ew+5} 0`,'none',4.4,sp.phones),R(-ew-14,-8,14,25,sp.phones,6,2.6),R(ew,-8,14,25,sp.phones,6,2.6),C(-ew-7,4,3,'#eaffff'),C(ew+7,4,3,'#eaffff'));
 if(sant){const top=HEADS[sp.head][0][0];s.push(P(`M${-ew} ${top+16}Q-20 ${top-42} 22 ${top-36}Q52 ${top-28} ${46+sin(t*4)*4} ${top+2}Q34 ${top-14} ${ew} ${top+16}Z`,'#e3243b',3),C(47+sin(t*4)*4,top+5,9,'#fff',2.6),R(-ew-6,top+9,ew*2+12,14,'#fff',7,2.8))}
 return s.join('')}
function limb(a,b,l1,l2,bend,w,c,ow=2.8){const dx=b[0]-a[0],dy=b[1]-a[1],D=Math.min(Math.hypot(dx,dy),l1+l2-.5),an=Math.atan2(dy,dx),q=Math.acos(cl((l1*l1+D*D-l2*l2)/(2*l1*D||1),-1,1)),m=[a[0]+cos(an+q*bend)*l1,a[1]+sin(an+q*bend)*l1],e=[a[0]+cos(an)*D,a[1]+sin(an)*D],d=`M${a[0]} ${a[1]}Q${m[0]} ${m[1]} ${e[0]} ${e[1]}`;
 return {m,e,s:P(d,'none',w+ow*2)+P(d,'none',w,c)}}
const POSES={
 stand:t=>({lh:[-34,-62+sin(t*2)],rh:[34,-62-sin(t*2)]}),
 wave:t=>({lh:[-36,-64],rh:[50+sin(t*9)*9,-152]}),
 up:t=>({lh:[-46+sin(t*9)*4,-168],rh:[46-sin(t*9)*4,-168]}),
 phone:t=>({lh:[-15,-92+sin(t*13)],rh:[15,-92-sin(t*11)],item:1}),
 hip:t=>({lh:[-24,-72],rh:[24,-72],wide:1}),
 point:t=>({lh:[-26,-72],rh:[62,-122+sin(t*4)*2]}),
 pointup:t=>({lh:[-26,-72],rh:[36,-170+sin(t*5)*3]}),
 heart:t=>({lh:[-6,-98],rh:[9,-94]}),
 head:t=>({lh:[-33,-150+sin(t*20)],rh:[33,-150-sin(t*20)]}),
 shrug:t=>({lh:[-54,-104],rh:[54,-104]}),
 think:t=>({lh:[2,-84],rh:[14,-118]}),
 run:t=>{const p=t*9;return{lh:[-20+sin(p)*24,-86],rh:[20-sin(p)*24,-86],lf:[-6-sin(p)*34,-Math.max(0,cos(p))*22],rf:[6+sin(p)*34,-Math.max(0,-cos(p))*22],b:Math.abs(sin(p))*6,lean:9}},
 kick:t=>({lh:[-50,-112],rh:[46,-92],lf:[-12,0],rf:[58,-44],lean:-12}),
 kickback:t=>({lh:[-40,-86],rh:[52,-112],lf:[4,0],rf:[-46,-38],lean:12}),
 jump:t=>({lh:[-52,-122],rh:[50,-120],lf:[-24,-14],rf:[14,-30],b:0,lean:14}),
 dive:t=>({lh:[-24,-190],rh:[24,-194],lf:[-20,8],rf:[22,4]}),
 give:t=>({lh:[24,-94+sin(t*3)*2],rh:[50,-94+sin(t*3)*2]}),
 siu:t=>({lh:[-52,-58],rh:[52,-58],lf:[-26,0],rf:[26,0]})};
function person(sp,x,y,s,o={}){const t=o.t||0,ps={...POSES[o.pose||'stand'](t),...(o.set||{})},br=sin(t*2.4)*1.3,b=ps.b||0,k=[],sk=sp.skin,ow=2.8;
 const TT=(x,y,...a)=>o.flip?`<g transform="scale(-1 1)">${T(-x,y,...a)}</g>`:T(x,y,...a);const W=sp.w||24,L=sp.leg||56,hip=-L-2-b,sho=hip-(sp.tor||54)-br*.6,back=o.back;
 const lf=ps.lf||[-13,0],rf=ps.rf||[13,0];
 const leg=(hx,f,far)=>{const g=limb([hx,hip],[f[0],f[1]-6],L*.54,L*.54,-1*(sp.kb||1),sp.lt||12,sk),g2=limb([hx,hip],[f[0],f[1]-6],L*.54,L*.54,-1*(sp.kb||1),sp.lt||12,sp.jeans||sk);let q=sp.jeans?g2.s:g.s;
  if(!sp.jeans)q+=P(`M${mix(g.m[0],g.e[0],.45)} ${mix(g.m[1],g.e[1],.45)}L${g.e[0]} ${g.e[1]}`,'none',(sp.lt||12)+3)+P(`M${mix(g.m[0],g.e[0],.45)} ${mix(g.m[1],g.e[1],.45)}L${g.e[0]} ${g.e[1]}`,'none',(sp.lt||12)-1.5,sp.sock||'#fff');
  const dir=o.yaw?Math.sign(o.yaw):(hx<0?-1:1),fx=g.e[0],fy=g.e[1];
  q+=P(`M${fx-8*dir} ${fy-3}Q${fx+4*dir} ${fy-9} ${fx+9*dir} ${fy-1}Q${fx+22*dir} ${fy} ${fx+21*dir} ${fy+8}H${fx-9*dir}Z`,sp.shoe||'#fff',2.6)+P(`M${fx-9*dir} ${fy+7.5}H${fx+21*dir}`,'none',3.4,sp.sole||'#ff7a1a');return q};
 k.push(leg(-W*.45,lf),leg(W*.45,rf));
 const arm=(side,h)=>{const g=limb([side*(W+1),sho+9],h,31,31,(h[1]<-120?-1:1)*(side>0?-1:1),10,sk);let q=g.s;const a=[side*(W+1),sho+9],e=sp.sleeve||.62;const mx=sp.sleeve==1?g.e:[mix(a[0],g.m[0],.75),mix(a[1],g.m[1],.75)];const dd=sp.sleeve==1?`M${a[0]} ${a[1]}Q${g.m[0]} ${g.m[1]} ${g.e[0]} ${g.e[1]}`:`M${a[0]} ${a[1]}L${mx[0]} ${mx[1]}`;
  q+=P(dd,'none',18.5)+P(dd,'none',13.5,sh(sp.top,-.06));if(sp.stripe)q+=P(dd,'none',1.7,sp.stripe,`transform="translate(${side*3} -2)"`)+P(dd,'none',1.7,sp.stripe,`transform="translate(${side*-.8} -1)"`);
  const [hx,hy]=g.e;q+=C(hx,hy,sp.glove?10:7.4,sp.glove||sk,2.6);q+=P(`M${hx-3} ${hy+5}v-4M${hx+1} ${hy+6}v-4`,'none',1.4,sh(sp.glove||sk,-.4));return q};
 const front=arm(-1,ps.lh)+arm(1,ps.rh);
 const i=uid(),body=`M${-W-3} ${sho+6}Q${-W*.6} ${sho-3} -9 ${sho-4}H9Q${W*.6} ${sho-3} ${W+3} ${sho+6}L${(sp.belly||W)-1+2} ${hip+6}Q0 ${hip+10} ${-(sp.belly||W)-1} ${hip+6}Z`;
 const sho2=P(`M${-(sp.belly||W)} ${hip-3}H${sp.belly||W}L${W+3} ${hip+19}Q${W*.4} ${hip+23} 2 ${hip+19}L0 ${hip+10}L-2 ${hip+19}Q${-W*.4} ${hip+23} ${-W-3} ${hip+19}Z`,sp.short||'#fff',2.8);
 k.push(sp.jeans?'':sho2);
 const tr=[P(body,sp.top),`<clipPath id="${i}"><path d="${body}"/></clipPath><g clip-path="url(#${i})">`];
 if(sp.vst)for(let q=-3;q<4;q++)tr.push(R(q*14-3.5,sho-6,7,80,sp.vst));
 tr.push(R(-W-10,sho-8,W*.62+4,90,'#0a0a2a30'),C(W*.55,sho+18,7,'#ffffff40',0,0,20),P(`M${-W} ${hip-8}q12 -6 18 2M${W} ${hip-14}q-10 -4 -14 4`,'none',1.6,sh(sp.top,-.35)),'</g>',P(body,'none',2.8));
 if(!back)tr.push(P(`M-9 ${sho-4}L0 ${sho+7}L9 ${sho-4}`,sk,2.4),sp.logo?TT(0,sho+28,sp.logo,sp.ls||10,sp.lc||'#fff',OL,0):'');
 else tr.push(TT(0,sho+17,sp.name||'',(sp.name||'').length>8?6:7.5,sp.lc||'#fff',OL,0));
 if(sp.num)tr.push(TT(0,sho+(back?42:43),sp.num,back?25:13,sp.lc||'#fff',OL,0));
 k.push(`<g>${R(-8,sho-13,16,16,sh(sk,-.18),4,2.6)}${tr.join('')}</g>`);
 const hs=sp.hs||1,hd=G(0,sho-9-hs*38+br*.4,hs,(o.tilt||0)+sin(t*1.9)*1.6,head(sp,o));
 const overs=ps.lh[1]<-125;k.push(...(back?[front,hd]:[hd,front]));
 if(ps.item&&!back){const py=ps.lh[1];k.push(G(0,py-4,1,0,R(-19,-12,38,23,'#15161f',5,2.8)+R(-15,-9,30,17,'#3fd27a',2)+C(0,-1,4,'none',1,'#fff')+P('M0 -9V8','none',1,'#fff')),C(-17,py+3,6.5,sk,2.4),C(17,py+3,6.5,sk,2.4))}
 if(sp.arm)k.push(P(`M${-W-10} ${sho+20}l12 4`,'none',5,sp.arm));
 const sq=o.sq||1;return (o.noshadow?'':shadow(x,y+2,40*s))+`<g transform="translate(${x} ${y}) rotate(${(ps.lean||0)*(o.flip?-1:1)+(o.rot||0)}) scale(${s*(o.flip?-1:1)*(2-sq)} ${s*sq})">${k.join('')}</g>`}

const dk='#1c1418';
const SP={
 bilol:{head:'pear',skin:'#f0b98a',ear:1.25,eye:11,gap:15,big:1.14,nose:8,ring:'#3f8f5a',fr:1,cowlick:1,phones:'#ff8a1f',mw:14,my:25,hair:{c:'#3a2418',th:9,side:-6,jag:4,fr:[[.12,-20],[.25,-13],[.38,-24],[.52,-16],[.66,-25],[.8,-15],[.92,-21]]},top:'#12b5a6',logo:'BILOL',num:'9',lc:'#fff',w:25,belly:28,jeans:'#33508f',shoe:'#ffd23f',sole:'#fff',tor:52,leg:66,hs:.93,must:'#3a2418',beard:{y:14,d:26,c:'#5b3a28',o:.2}},
 ismo:{head:'long',skin:'#e6b083',ear:.9,eye:8.4,gap:14,ey:-5,nose:7.5,brow:5.2,ring:'#5a3217',mw:12,my:24,hair:{c:'#17131a',th:8,side:-8,jag:2.2,strands:1,fr:[[.06,-24],[.2,-27],[.34,-23],[.48,-28],[.62,-24],[.78,-28],[.94,-23]]},beard:{y:12,d:24,c:'#6b5145',o:.22},top:'#f7f7fb',stripe:'#1c1c2a',logo:'0714',ls:12,lc:'#1c2a6b',w:28,jeans:'#20222f',shoe:'#2c6bff',sole:'#fff',tor:58,leg:62,hs:1},
 khus:{head:'box',skin:'#ecbd94',ear:1.05,eye:9,nose:7,brow:5,my:24,hair:{c:'#16120f',th:8,side:-4,jag:2,fr:[[.08,-16],[.25,-13],[.45,-15],[.65,-12],[.9,-17]]},top:'#12b5a6',name:'HUSANOV',num:'45',lc:'#fff',short:'#0c5f6b',sock:'#12b5a6',w:29,tor:58,leg:70,hs:.86,shoe:'#ffe14a'},
 ron:{head:'tri',skin:'#d99a68',ear:.85,eye:8.4,nose:6.5,brow:4.4,my:22,hair:{c:'#2a1a12',th:7,side:-14,lift:9,lx:.62,jag:2.6,strands:1,fr:[[.05,-26],[.3,-29],[.7,-30],[.95,-26]]},top:'#f7f7fb',stripe:'#1c1c2a',name:'RONALDO',num:'7',lc:'#1c2a6b',short:'#fff',sock:'#fff',w:29,tor:58,leg:72,hs:.84,shoe:'#ff5b2e'},
 messi:{head:'oval',skin:'#efc3a0',ear:1,eye:9,nose:8.5,brow:3.6,my:23,hair:{c:'#4a2c1a',th:11,side:8,jag:3.6,strands:1,nape:34,fr:[[.02,-6],[.12,-20],[.3,-14],[.5,-25],[.68,-15],[.88,-21],[.98,-5]]},top:'#f7f7fb',stripe:'#1c1c2a',name:'MESSI',num:'10',lc:'#1c2a6b',short:'#fff',sock:'#fff',w:24,tor:50,leg:54,hs:.9,shoe:'#7df04a'},
 donna:{head:'bean',skin:'#eab58c',ear:.9,eye:8.6,nose:9,brow:5,my:25,ey:-6,hair:{c:'#1f1512',th:10,side:-12,lift:6,jag:2.5,strands:1,fr:[[.05,-30],[.4,-34],[.95,-30]]},beard:{y:12,d:9,c:'#2a1a14',o:.92},top:'#ff8a1f',logo:'GK',num:'1',name:'DONNARUMMA',lc:'#fff',short:'#1c1c2a',sock:'#ff8a1f',sleeve:1,glove:'#7df04a',w:31,tor:64,leg:82,hs:.86,shoe:'#fff'},
 jack:{head:'oval',skin:'#6b4430',ear:.95,eye:9,nose:7.5,brow:4,my:23,ring:'#3a2010',blush:'#c0564a',hair:{c:'#120d10',th:3.4,side:-14,jag:.6,fr:[[.05,-27],[.5,-30],[.95,-27]]},beard:{y:16,d:20,c:'#120d10',o:.3},top:'#12b5a6',name:'JACKSON',num:'15',lc:'#fff',short:'#0c5f6b',sock:'#12b5a6',w:26,tor:58,leg:76,hs:.84,shoe:'#ff4fa0'},
 keep:{head:'dia',skin:'#f0c8a6',ear:1.3,eye:10,nose:6,ring:'#2f7fc0',hair:{c:'#d8a13a',th:6,side:-10,jag:3,fr:[[.1,-22],[.5,-26],[.9,-20]]},must:'#d8a13a',my:25,top:'#8a4dff',logo:'GK',num:'22',lc:'#fff',short:'#3a1c80',sock:'#8a4dff',sleeve:1,glove:'#ffd23f',w:27,tor:58,leg:72,hs:.9}
};
SP.def=(i)=>({...SP.khus,name:'',num:String(2+i),head:['tri','box','pear','oval','long'][i%5],skin:['#e2ab7d','#8a5a3c','#f3cda8','#c98d60','#f0b98a'][i%5],hair:{...SP[['ron','khus','bilol','messi','ismo'][i%5]].hair,c:['#3a2418','#120d10','#c47a2c','#5a3a20','#17131a'][i%5]},beard:i%2?SP.donna.beard:null,must:i%5==2?'#c47a2c':null,cowlick:0,phones:0});
function crowdHead(i,x,y,s,t,j=0){const c=['#12b5a6','#f7f7fb','#ffd23f','#ff5b7a','#5b8cff','#ff8a1f'][Math.floor(rnd(i)*6)],sk=['#f0b98a','#8a5a3c','#f6d3b2','#c98d60'][Math.floor(rnd(i+9)*4)],h=['#17131a','#3a2418','#b8672a','#e0c05a','#777'][Math.floor(rnd(i+5)*5)],b=Math.abs(sin(t*5+rnd(i)*6))*(j||2)*s,u=rnd(i+3)>.55;
 return `<g transform="translate(${x} ${y-b}) scale(${s})">${u?P('M-9 8L-13 -14M9 8L13 -14','none',5,sk):''}${P('M-11 24Q-12 6 0 6Q12 6 11 24Z',c)}${C(0,-3,7.5,sk)}${rnd(i+7)>.25?P('M-8 -3Q-9 -13 0 -13Q9 -13 8 -3Q0 -9 -8 -3Z',h):P('M-8 -5Q-7 -14 0 -14Q8 -14 8 -5H13Z',c)}${C(0,1,2.3,'#5b1220')}</g>`}

// ---------- KARTALAR ----------
const SHIELD='M-50 -52Q-48 -58 -40 -61Q-20 -70 0 -70Q20 -70 40 -61Q48 -58 50 -52V44Q50 50 44 52L0 70L-44 52Q-50 50 -50 44Z';
const img=(f,x,y,w,h,x2='')=>`<image href="img/${f}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none" ${x2}/>`;
const crop=(f,W,H,pts,cx,cy,k,ex='')=>{const i=uid();return `<g transform="scale(${k}) translate(${-cx} ${-cy})"><clipPath id="${i}"><path d="${pts}"/></clipPath><g clip-path="url(#${i})">${img(f,0,0,W,H)}</g>${ex}</g>`};
function rebuilt(f,W,H,sx,sy,k,yr,nm,pos,flag,cy,c,yy){const i=uid(),j=uid(),[g,u]=lg(['#3a49e0'],['#0d1561']);
 return g+P(SHIELD,'#11131f',9,'#11131f')+P(SHIELD,'#f3d9a0',5,'#f3d9a0')+`<clipPath id="${i}"><path d="${SHIELD}"/></clipPath><g clip-path="url(#${i})">${P(SHIELD,u)}<g transform="translate(${sx} ${sy}) scale(${k})">${img(f,0,0,W,H)}</g>${R(-52,cy,104,80,u)}${R(-52,cy,104,20,'#5b7bea')}</g>`+P(SHIELD,'none',1.2,'#b88a3a')+C(c[0],c[1],c[2],'#35d32a',2.8,'#8a5a1c')+T(c[0],c[1]+6,'88',17,'#fff','#1a5a10',.05)+R(-47,yy-8,34,15,'#15121c',1)+T(-30,yy+3.4,yr,10,'#ffd76a','#000',0)+T(0,cy+15,nm,14.5,'#fff','#0d1561',.06)+G(-13,cy+31,1,0,flag)+R(3,cy+25,20,12,'#ff4f7e',1)+T(13,cy+34.5,pos,9.5,'#fff','#000',0)+P(`M0 ${cy+41}l2.4 5 5.4 .6-4 3.7 1.2 5.4-5-2.8-5 2.8 1.2-5.4-4-3.7 5.4-.6z`,'#d98d4a')}
const CARD={
 khus:()=>crop('khus.jpg',1599,714,'M838 292Q839 284 848 281Q880 270 926 267Q975 270 1006 281Q1014 284 1015 292V450Q1015 458 1005 460L926 490L848 460Q838 458 838 450Z',926,378,.64),
 raph:()=>crop('raph.jpg',1280,591,'M424 100Q424 66 450 58Q540 30 652 24Q650 0 652 0H765Q768 30 764 42Q800 48 832 58Q857 66 857 100V462Q857 490 832 498L640 566L470 505V340H447L424 330Z',640,283,.25),
 fern:()=>crop('fern.jpg',1080,1080,'M184 662L192 640V350L212 338V200Q214 165 250 158Q400 120 596 121Q610 92 680 97Q745 115 750 156L830 165Q866 175 869 200V338L886 350V640L894 662V790L845 850L775 906L540 961L305 906L235 850L186 790Z',540,530,.165),
 jack:()=>crop('jack.jpg',421,542,'M8 80Q10 64 30 56Q110 16 200 12Q300 16 376 56Q396 64 398 80V440Q398 462 380 470L203 536L26 470Q8 462 8 440Z',203,274,.262),
 messi:()=>rebuilt('messi.jpg',160,186,-59,-83,.86,'2012','MESSI','CF',R(-10,-6,20,12,'#7cc4f0')+R(-10,-2,20,4,'#fff')+C(0,0,1.5,'#f5b32e'),20,[-22,-40,16.5],4),
 ron:()=>rebuilt('ron.jpg',480,270,-85.5,-76,.602,'2014','RONALDO','LW',R(-10,-6,20,12,'#e3243b')+R(-10,-6,8,12,'#178a3a')+C(-2,0,2.8,'#ffd23f',1,'#fff'),17,[-26.5,-32,20],7)};
const card=(n,x,y,s,r,t,a=0)=>{const k=pop((t-a)/.45);if(!k)return'';const q=(t*.5+.2)%1.6,i=uid();return glow(x,y,95*s*k,'#fff3a0',.75)+G(x,y,s*k,(r||0)+sin(t*2)*2,CARD[n]()+`<clipPath id="${i}"><path d="${SHIELD}"/></clipPath><g clip-path="url(#${i})">${P(`M${-110+q*200} -80l24 0l-46 160h-24z`,'#ffffff55')}</g>`)};

// ---------- MUHIT ----------
const ball=(x,y,r,a=0)=>{let s=C(0,0,20,'#fff',2.6)+P('M0 -8L8 -2L5 7H-5L-8 -2Z','#1c1c2a')+P('M0 -8V-19M8 -2L18 -6M5 7L11 16M-5 7L-11 16M-8 -2L-18 -6','none',2.2)+P('M-6 -19H6L0 -15ZM18 -8L19 4L15 -1ZM-18 -8L-19 4L-15 -1ZM8 18L15 12L11 13ZM-8 18L-15 12L-11 13Z','#ffb52e')+C(-6,-8,5,'#ffffff90');return G(x,y,r/20,a,s)};
const conf=(t,n=50,sp=1)=>{let s='';for(let i=0;i<n;i++){const y=(rnd(i)*700+t*(90+rnd(i+2)*90)*sp)%700-30;s+=`<rect x="${rnd(i+50)*380-10+sin(t*3+i)*9}" y="${y}" width="${4+rnd(i+3)*5}" height="${3+rnd(i+4)*4}" fill="${['#ffd23f','#ff4f7e','#3fd2ff','#7df04a','#fff','#ff8a1f'][i%6]}" transform="rotate(${t*200*rnd(i)+i*40} ${rnd(i+50)*380} ${y})"/>`}return s};
const snow=(t,n=45,o=.9)=>{let s='';for(let i=0;i<n;i++)s+=C(rnd(i)*380-10+sin(t+i)*10,(rnd(i+20)*680+t*(20+rnd(i+1)*30))%680-20,1+rnd(i+2)*2.3,'#fff');return `<g opacity="${o}">${s}</g>`};
const rays=(x,y,c,t,n=14,o=.25)=>{let s='';for(let i=0;i<n;i++){const a=i/n*2*PI+t*.25,b=a+PI/n;s+=`M${x} ${y}L${x+cos(a)*800} ${y+sin(a)*800}L${x+cos(b)*800} ${y+sin(b)*800}Z`}return `<path d="${s}" fill="${c}" opacity="${o}"/>`};
const speed=(t,x=180,y=320,c='#fff',n=26,r0=170)=>{let s='';for(let i=0;i<n;i++){const a=(i+rnd(i+Math.floor(t*12)))/n*2*PI,q=r0+rnd(i*3+Math.floor(t*12))*70,w=.012+rnd(i)*.02;s+=`M${x+cos(a)*q} ${y+sin(a)*q}L${x+cos(a-w)*700} ${y+sin(a-w)*700}L${x+cos(a+w)*700} ${y+sin(a+w)*700}Z`}return `<path d="${s}" fill="${c}" opacity=".75"/>`};
const coin=(x,y,r,p=0)=>{const w=Math.abs(cos(p))*.9+.1;return `<g transform="translate(${x} ${y}) scale(${r/14*w} ${r/14})">${C(0,0,14,'#ffc21f',2.6)}${C(0,0,9.5,'#ffe06a',1.6,'#c98a10')}${P('M0 -6l1.8 4 4.4.4-3.3 3 1 4.4L0 3.5l-3.9 2.3 1-4.4-3.3-3 4.4-.4z','#d9930f')}</g>`};
const gem=(x,y,r,a=0)=>G(x,y,r/14,a,P('M-14 -4L-7 -13H7L14 -4L0 14Z','#38b6ff',2.6)+P('M-14 -4H14L0 14Z','#1f86ea')+P('M-7 -13L-4 -4L0 14L4 -4L7 -13M-14 -4H14','none',1.3,'#d8f5ff')+P('M-7 -13L-4 -4H-14Z','#b6ecff'));
const heart=(x,y,s,c='#ff4f7e',r=0)=>G(x,y,s,r,P('M0 10C-18 -3 -11 -16 0 -7C11 -16 18 -3 0 10Z',c,2.4)+C(-5,-6,2.4,'#fff8'));
function tree(x,y,s,t){let c='';const L=[[0,-150,34],[1,-118,50],[2,-82,66],[3,-42,82]];for(const [i,yy,w] of [...L].reverse()){const p=[];for(let k=0;k<=8;k++)p.push(`${-w+k*w/4} ${yy+34+(k%2?-6:3)+sin(t*1.5+k)*.8}`);c+=P(`M0 ${yy-14}L${p.join('L')}Z`,['#2fae5e','#269a53','#1f8848','#19743d'][i],2.8)+P(`M${-w*.5} ${yy+20}Q0 ${yy+32} ${w*.6} ${yy+12}`,'none',2.4,'#ffe07a');
  for(let k=0;k<5;k++){const bx=-w*.7+k*w*.35;c+=glow(bx,yy+18+(k%2)*8,8,['#ff4f7e','#ffd23f','#3fd2ff'][(k+i)%3],.4+.5*Math.abs(sin(t*3+k+i)))+C(bx,yy+18+(k%2)*8,4,['#ff4f7e','#ffd23f','#3fd2ff'][(k+i)%3],1.3)}}
 return G(x,y,s,0,R(-9,-6,18,22,'#7a4a22',2,2.6)+c+glow(0,-168,26,'#ffe07a',.8)+P('M0 -182l4 10 11 1-8 7 3 11-10-6-10 6 3-11-8-7 11-1z','#ffd23f',2.4))}
// Bilolbek xonasi: iliq kech, tog'li deraza
function roomB(t,px=0){const [g,u]=lg(['#ffb36b'],['#e2705c']),[g2,u2]=lg(['#26386f','#6d62ad'],['#f7a072']);let s=g+g2+R(-60,-60,480,620,u);
 for(let i=0;i<9;i++)s+=R(-50+i*54,-60,27,620,'#ffffff12');
 s+=`<g transform="translate(${px*.5} 0)">`+R(28,80,150,190,'#7a3e2a',8,3)+R(38,90,130,170,u2);
 for(let i=0;i<12;i++)s+=C(42+rnd(i)*120,95+rnd(i+9)*60,1.2,'#fff');
 s+=C(140,120,11,'#fff6d0')+P('M38 260V205L62 172L80 196L104 150L132 198L148 180L168 206V260Z','#8f9fe0')+P('M62 172L54 184L63 182L70 186ZM104 150L92 172L103 168L108 176L116 171Z','#fff')+P('M38 260V232L70 214L110 236L140 220L168 236V260Z','#4a5aa5');
 for(let i=0;i<16;i++)s+=C(38+(rnd(i)*130+sin(t+i)*4),90+(rnd(i+4)*170+t*18)%168,1.5,'#fff');
 s+=P('M103 90V260M38 172H168','none',5,'#7a3e2a')+P('M22 74C30 160 44 200 26 276H12V74ZM184 74C176 160 162 200 182 276H196V74Z','#c93b56',3)+R(8,68,192,9,'#5b2a1c',4,2.6)+'</g>';
 s+=`<g transform="translate(${px*.8} 0)">`+R(222,100,120,74,'#fff3df',5,3)+R(230,108,48,58,'#12b5a6',2)+P('M242 122h24v30h-24z','#fff')+T(254,146,'9',18,'#12b5a6','#000',0)+C(310,137,22,'#3fd27a',2)+P('M310 115V159','none',1.5,'#fff')+C(310,137,7,'none',1.5,'#fff')+R(222,196,124,8,'#8a4a2a',3,2.6);
 [['#ff4f7e',24],['#3fd2ff',30],['#ffd23f',22],['#8a4dff',28]].forEach((q,i)=>s+=R(228+i*13,196-q[1],12,q[1],q[0],2,2));s+=P('M298 196v-7h16v7zM300 189q-12 -4 -10 -20h32q2 16 -10 20z','#ffc21f',2.4)+'</g>';
 for(let i=0;i<13;i++){const x=-10+i*32,y=52+sin(i*1.05)*9;s+=glow(x,y+7,13,['#ff4f7e','#ffd23f','#3fd2ff','#7df04a'][i%4],.4+.5*Math.abs(sin(t*2.6+i)))+C(x,y+7,4.4,['#ff4f7e','#ffd23f','#3fd2ff','#7df04a'][i%4],1.6)}
 const [g3,u3]=lg(['#a8573a'],['#6e3227']);s+=g3+R(-60,470,480,260,u3);for(let i=0;i<8;i++)s+=P(`M${180+(i-3.5)*52} 470L${180+(i-3.5)*130} 730`,'none',2,'#5b2a1c');
 s+=C(180,590,170,'#c93b56',3,OL,46)+C(180,590,140,'none',4,'#ffd23f',36)+C(180,590,100,'#e8607a',2,'#fff',25);return s}
// Ismoilov studiyasi: neon to'p, ekranlar
function roomI(t){const [g,u]=lg(['#070b24','#13205a'],['#0a1030']);let s=g+R(-60,-60,480,800,u)+glow(60,250,220,'#2c6bff',.45)+glow(320,330,220,'#19e07a',.28);
 for(let i=0;i<7;i++)for(let j=0;j<6;j++)s+=P(`M${i*62+(j%2)*31-20} ${j*54+90}l18 -10l18 10v20l-18 10l-18 -10z`,'#ffffff05',1.4,'#2b3f8d');
 const n=.8+.2*sin(t*7);s+=glow(180,120,130,'#2bff7a',.42*n);const hx=(x,y,r)=>{let d='';for(let i=0;i<6;i++)d+=(i?'L':'M')+(x+cos(i*PI/3)*r)+' '+(y+sin(i*PI/3)*r);return d+'Z'};
 const nb=C(180,120,62,'none',5,'#5bffa0')+P(hx(180,120,22),'none',4.4,'#5bffa0')+[0,1,2,3,4,5].map(i=>P(`M${180+cos(i*PI/3)*22} ${120+sin(i*PI/3)*22}L${180+cos(i*PI/3)*44} ${120+sin(i*PI/3)*44}l${cos(i*PI/3+.9)*18} ${sin(i*PI/3+.9)*18}M${180+cos(i*PI/3)*44} ${120+sin(i*PI/3)*44}l${cos(i*PI/3-.9)*18} ${sin(i*PI/3-.9)*18}`,'none',4,'#5bffa0')).join('');s+=blur(nb,4)+nb+C(180,120,62,'none',1.6,'#eafff2');
 for(const [x,r] of [[-6,0],[258,1]]){s+=R(x,250,108,74,'#0b0d18',6,3)+R(x+6,256,96,62,'#1f9a4c',2)+P(`M${x+54} 256V318`,'none',1.5,'#fff')+C(x+54,287,12,'none',1.5,'#fff');for(let i=0;i<9;i++)s+=C(x+14+rnd(i+r*9)*80+sin(t*2+i)*5,263+rnd(i+30+r)*48+cos(t*1.6+i)*3,2.6,i%2?'#fff':'#12b5a6');s+=R(x+46,324,16,16,'#0b0d18',0,2)}
 s+=P('M8 -20V240','none',5,'#3fb6ff')+P('M352 -20V240','none',5,'#ff3f9c')+glow(8,110,50,'#3fb6ff',.5,170)+glow(352,110,50,'#ff3f9c',.5,170);
 s+=R(-60,470,480,270,'#0b1233');for(let i=0;i<9;i++)s+=P(`M${180+(i-4)*46} 470L${180+(i-4)*120} 740`,'none',1.5,'#2c4bb0');for(let i=1;i<6;i++)s+=P(`M-60 ${470+i*i*9}H420`,'none',1.5,'#2c4bb0');return s+glow(180,560,190,'#2c6bff',.4,60)}
// Stadion: hy = ufq
function stadium(t,{hy=270,night=1,seed=0,j=2}={}){const [g,u]=lg(['#0c1440','#2a3f9a'],['#7f8fe8']);let s=g+R(-120,-160,600,900,u);for(let i=0;i<26;i++)s+=C(rnd(i+seed)*480-60,rnd(i+3+seed)*150-60,1.2,'#fff');
 s+=P(`M-120 ${hy-150}Q180 ${hy-205} 480 ${hy-150}V${hy}H-120Z`,'#1a2354',3)+P(`M-120 ${hy-158}Q180 ${hy-222} 480 ${hy-158}V${hy-138}Q180 ${hy-192} -120 ${hy-138}Z`,'#e9eeff',3);
 for(let r=0;r<6;r++){for(let i=0;i<27;i++)s+=crowdHead(i+r*31+seed,-62+i*18.5+(r%2)*9,hy-122+r*18-Math.cos((i-13)/13)*12+12,.72,t,j);}
 for(const x of [18,342])s+=R(x-3,hy-260,6,120,'#39406b',0,2)+R(x-26,hy-292,52,34,'#39406b',4,2.6)+[0,1,2,3,4,5].map(i=>C(x-17+(i%3)*17,hy-283+Math.floor(i/3)*15,6,'#fffbe0')).join('')+glow(x,hy-275,95,'#fffbe0',.75);
 s+=R(-120,hy-10,600,22,'#142a86',0,2.6);for(let i=0;i<7;i++)s+=T(((i*104-t*26)%728+728)%728-170,hy+6.5,i%2?'YANGI YIL 2027':'DLS 27',13,i%2?'#ffd23f':'#fff','#000',0);
 const [g2,u2]=lg(['#3bbf5a'],['#178a3f']);s+=g2+R(-120,hy+12,600,900,u2);let y=hy+12,h=9;for(let i=0;i<11;i++){if(i%2)s+=R(-120,y,600,h,'#ffffff16');y+=h;h*=1.36}return s}
const tuft=(n=22,y0=540)=>{let s='';for(let i=0;i<n;i++){const x=rnd(i+70)*380-10,y=y0+rnd(i+90)*110;s+=P(`M${x} ${y}l-3 -8M${x} ${y}l1 -10M${x} ${y}l4 -7`,'none',1.8,'#0f6e31')}return s};
function goal(x,y,w,h,t,hit=0){let s='';const d=h*.22;for(let i=0;i<=12;i++){const q=i/12;s+=`M${x+w*q} ${y}Q${x+w*q+(q-.5)*-10+hit*sin(t*20)*3} ${y+h*.5} ${x+d*.6+(w-d*1.2)*q} ${y+h-d*.5}`}for(let i=0;i<=8;i++)s+=`M${x} ${y+h*i/8}Q${x+w/2} ${y+h*i/8+8+hit*10} ${x+w} ${y+h*i/8}`;
 return P(s,'none',1.2,'#ffffffb0')+P(`M${x} ${y+h}V${y}H${x+w}V${y+h}`,'none',9)+P(`M${x} ${y+h}V${y}H${x+w}V${y+h}`,'none',5,'#fff')}
const board=(a,b,tm,x=180,y=60,s=1)=>G(x,y,s,0,R(-118,-22,236,44,'#0d1230',10,3)+R(40,-22,78,44,'#12b5a6',10)+R(-118,-22,78,44,'#f7f7fb',10)+T(79,6,'BILOLBEK',13.5,'#fff','#000',0)+T(-79,6,'ISMOILOV',13.5,'#1c2a6b','#000',0)+T(0,9,`${b} : ${a}`,26,'#ffd23f','#000',0)+R(-34,20,68,22,'#e3243b',7,2.6)+T(0,36,tm,14,'#fff','#000',0));
const phone=(x,y,w,h,r,inner,s=1)=>{const i=uid();return G(x,y,s,r,R(-w/2-9,-h/2-9,w+18,h+18,'#14151f',18,3)+R(-w/2-6,-h/2-6,w+12,h+12,'#2c2f42',15)+`<clipPath id="${i}"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="9"/></clipPath><g clip-path="url(#${i})">${inner}</g>`)};
const cloud=(x,y,s,o=1)=>`<g transform="translate(${x} ${y}) scale(${s})" opacity="${o}">${P('M-50 14Q-62 -8 -38 -12Q-32 -34 -8 -28Q8 -44 26 -24Q54 -26 52 -4Q66 14 44 16Z','#fff')}${P('M-50 14Q-58 0 -40 2Q0 16 52 2Q62 14 44 16Z','#c8d6ff')}</g>`;

return{CARD,SHIELD}})();
