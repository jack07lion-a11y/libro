// V2: klassik qo'lda chizilgan kino-multfilm usuli. 1080x1920.
let _n=0;const uid=()=>'k'+(_n++),{sin,cos,PI,abs,max,min,hypot,atan2,pow,sqrt}=Math;
const cl=(x,a=0,b=1)=>max(a,min(b,x)),mix=(a,b,k)=>a+(b-a)*k,rnd=s=>{const v=sin(s*127.1+311.7)*43758.5453;return v-Math.floor(v)};
const INK='#23131a';
const f1=x=>x.toFixed(1);
// silliq nuqtalar (Catmull); p=[x,y,1] burchak nuqta
function sample(p,closed,k=9){const n=p.length,o=[],g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];for(let i=0;i<(closed?n:n-1);i++){const b=g(i),c=g(i+1),a=b[2]?b:g(i-1),d=c[2]?c:g(i+2);for(let j=0;j<k;j++){const t=j/k,t2=t*t,t3=t2*t;o.push([0,1].map(q=>.5*((2*b[q])+(-a[q]+c[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t2+(-a[q]+3*b[q]-3*c[q]+d[q])*t3)))}}if(!closed)o.push(p[n-1].slice(0,2));return o}
const poly=(s,z=1)=>'M'+s.map(q=>f1(q[0])+' '+f1(q[1])).join('L')+(z?'Z':'');
const path=(p,z=1)=>poly(sample(p,z),z);
const F=(d,f,x='')=>`<path d="${d}" fill="${f}" ${x}/>`;
// siyoh chiziq: uchlari ingichka
function ink(p,w=5,c=INK,o={}){if(p.length<2)return"";const s=sample(p,0,10),n=s.length,L=[],Rr=[];for(let i=0;i<n;i++){const a=s[max(0,i-1)],b=s[min(n-1,i+1)],l=hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/l,ny=(b[0]-a[0])/l,u=i/(n-1),h=w/2*(o.s?pow(1-u,.6):o.e?pow(u,.6):pow(sin(PI*cl(u,.02,.98)),.65));L.push([s[i][0]+nx*h,s[i][1]+ny*h]);Rr.unshift([s[i][0]-nx*h,s[i][1]-ny*h])}return F(poly([...L,...Rr]),c,o.x||'')}
// kontur: soya tomonda qalin, yorug' tomonda ingichka
function contour(p,w=6,c=INK,lx=-.6,ly=-.8){const s=sample(p,1,8),n=s.length;let A=0;for(let i=0;i<n;i++){const a=s[i],b=s[(i+1)%n];A+=a[0]*b[1]-b[0]*a[1]}const sg=A>0?1:-1,O=[],I=[];for(let i=0;i<n;i++){const a=s[(i-1+n)%n],b=s[(i+1)%n],l=hypot(b[0]-a[0],b[1]-a[1])||1,nx=sg*(b[1]-a[1])/l,ny=-sg*(b[0]-a[0])/l,h=w*(.42+.62*max(0,-(nx*lx+ny*ly)));O.push([s[i][0]+nx*h*.6,s[i][1]+ny*h*.6]);I.push([s[i][0]-nx*h*.4,s[i][1]-ny*h*.4])}return F(poly(O)+poly(I),c,'fill-rule="evenodd"')}
// bo'yalgan shakl: asos + ichki qatlamlar + kontur
function form(p,base,inner='',w=6,o={}){const i=uid(),d=path(p);return `<clipPath id="${i}"><path d="${d}"/></clipPath>`+F(d,base)+`<g clip-path="url(#${i})">${inner}</g>`+(w?contour(p,w,o.c||INK,o.lx,o.ly):'')}
const soft=(c,b)=>`<g style="filter:blur(${b}px)">${c}</g>`;
const E=(x,y,rx,ry,f,o=1,r=0)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" opacity="${o}" ${r?`transform="rotate(${r} ${x} ${y})"`:''}/>`;
const G=(x,y,s,r,c,sx=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s*sx} ${s})">${c}</g>`;
const lin=(st,x2=0,y2=1)=>{const i=uid();return[`<linearGradient id="${i}" x1="0" y1="0" x2="${x2}" y2="${y2}">${st.map(q=>`<stop offset="${q[0]}" stop-color="${q[1]}" stop-opacity="${q[2]??1}"/>`).join('')}</linearGradient>`,`url(#${i})`]};
const rad=(x,y,rx,ry,c,o=1)=>{const i=uid();return `<radialGradient id="${i}"><stop offset="0" stop-color="${c}" stop-opacity="${o}"/><stop offset=".5" stop-color="${c}" stop-opacity="${o*.42}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`+E(x,y,rx,ry,`url(#${i})`)};
const RIM=(id,c,dx,dy,b=1.5,o=.9)=>`<filter id="${id}" x="-.1" y="-.1" width="1.2" height="1.2"><feOffset in="SourceAlpha" dx="${dx}" dy="${dy}" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="r"/><feGaussianBlur in="r" stdDeviation="${b}" result="rb"/><feFlood flood-color="${c}" flood-opacity="${o}"/><feComposite in2="rb" operator="in" result="c"/><feComposite in="c" in2="SourceAlpha" operator="in" result="c2"/><feBlend in="c2" in2="SourceGraphic" mode="screen"/></filter>`;const rim=(id,c)=>`<g filter="url(#${id})">${c}</g>`;
const DEFS=RIM('rW','#ffd08a',-9,3)+RIM('rG','#4dffab',-13,2,2.5)+RIM('rB','#9fd0ff',8,7,2)+`<filter id="paint" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".006 .011" numOctaves="5" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  .0 1.7 0 0 -.62"/></filter>
<filter id="rough" x="-.1" y="-.1" width="1.2" height="1.2"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="4" seed="8"/><feDisplacementMap in="SourceGraphic" scale="11"/><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="grain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="2"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 .9 0 0 -.33"/></filter>`;
const brush=(o=.35,m='overlay')=>`<rect width="1080" height="1920" filter="url(#paint)" opacity="${o}" style="mix-blend-mode:${m}"/>`;
const grain=`<rect width="1080" height="1920" filter="url(#grain)" opacity=".16" style="mix-blend-mode:overlay"/>`;
const rough=c=>`<g filter="url(#rough)">${c}</g>`;

// ---------- KO'Z (klassik, bodom shaklida) ----------
function eyeD(x,y,w,h,o){const {iris='#6b3f1d',lx=0,ly=0,open=1,dir=1,lid=0,sk}=o,H=h*open,id=uid(),a=-w/2,b=w/2; // dir: tashqi burchak chapda=1
 const up=[[a*dir,H*.12,1],[a*.62*dir,-H*.42+lid],[0,-H*.58],[b*.55*dir,-H*.36-lid*.3],[b*dir,H*.2,1]],lo=[[b*.55*dir,H*.4],[0,H*.5],[a*.55*dir,H*.42]];
 const al=[...up,...lo],r=h*.47;
 let s=F(path(al),'#fdf6ee');s=`<clipPath id="${id}"><path d="${path(al)}"/></clipPath>`+s+`<g clip-path="url(#${id})">`+E(lx,ly-h*.05,r,r*1.08,iris)+E(lx,ly+r*.35,r*.72,r*.55,'#d08a45',.65)+E(lx,ly-h*.05,r*.52,r*.58,'#140a0c')+contour([[lx-r,ly],[lx,ly-h*.05-r*1.08],[lx+r,ly],[lx,ly-h*.05+r*1.08]],2.6)+soft(F(path([[-w,-H],[w,-H],[w,-H*.2],[0,-H*.32],[-w,-H*.1]]),'#5a3a4a','opacity=".5"'),2)+E(lx-r*.38,ly-r*.5,r*.27,r*.3,'#fff')+E(lx+r*.36,ly+r*.4,r*.12,r*.12,'#fff',.8)+`</g>`;
 s+=ink(up.map((q,i)=>i==0?[q[0]-6*dir,q[1]-5]:q),7.5);s+=ink([up[4],...lo,up[0]],2.4,'#6b3a35');s+=ink([[a*.8*dir,-H*.62-3],[0,-H*.92-3],[b*.75*dir,-H*.62-3]],2.4,'#8a4f3d');
 return G(x,y,1,0,s)}
const brow=(p,w,c)=>{const s=sample(p,0,10),n=s.length,L=[],Q=[];s.forEach((q,i)=>{const u=i/(n-1),h=w*(u<.18?mix(.55,1,u/.18):mix(1,.12,(u-.18)/.82))/2;L.push([q[0],q[1]-h]);Q.unshift([q[0],q[1]+h])});return F(poly([...L,...Q]),c)};

// ---------- YUZ 3/4 (o'ngga qaragan) ----------
function face(sp,o={}){const S=sp.skin,sh=sp.shade,hi=sp.light,j=o.jaw||0,m=o.mood||'smile';let s='';
 const J=sp.jaw||0, K=[[86,-78],[91,-38],[83,-8],[91,24],[83,62],[66+J,98+j*.6],[46+J,128+j],[20,137+j],[-8,130+j],[-50-J,106+j*.6],[-86,58],[-100,8],[-102,-55],[-82,-122],[0,-152],[62,-124]];
 // quloq
 const ear=[[-92,-14],[-108,-30],[-124,-22],[-126,4],[-116,30],[-104,46],[-92,40]];
 s+=form(ear,S,soft(E(-104,10,14,26,sh,.8),3),5)+ink([[-98,-14],[-114,-14],[-115,6],[-106,20]],3.2)+ink([[-106,0],[-101,10],[-106,24]],2.6);
 let inn=soft(F(path([[-130,-160],[-40,-150],[-58,-60],[-70,10],[-58,66],[-30,110+j],[14,150+j],[-140,170]]),sh,'opacity=".72"'),5) // yon tekislik
 +soft(F(path([[-10,-160],[90,-140],[90,-70],[30,-78],[-20,-84]]),sh,'opacity=".28"'),9)
 +rad(-34,34,52,38,sp.blush||'#e8604a',.42)+rad(74,34,28,32,sp.blush||'#e8604a',.4)
 +soft(E(-22,-10,38,24,sh,.5)+E(60,-12,25,22,sh,.5),7) // ko'z chuqurchasi
 +soft(F(path([[24,-60],[44,-52],[52,10],[60,30],[40,22],[34,-10]]),hi,'opacity=".6"'),4) // burun usti
 +soft(E(-30,24,26,10,hi,.55,12)+E(30,-92,40,18,hi,.4)+E(26,118+j,15,8,hi,.5),5)
 +soft(F(path([[8,108+j],[30,104+j],[50,108+j],[30,112+j]]),sh,'opacity=".6"'),3);
 if(sp.must)inn+=soft(E(26,124+j,24,14,sp.must,.3),6)+soft(F(path([[-60,96+j],[-20,122+j],[30,132+j],[60,112+j],[60,150+j],[-60,150+j]]),sp.must,'opacity=".16"'),6);if(sp.stubble)inn+=soft(F(path([[-104,20],[-78,46],[-40,72],[-8,62],[30,56],[66,62],[92,40],[80,160],[-90,160]]),sp.stubble,'opacity=".3"'),8)+soft(F(path([[-6,60],[34,54],[72,62],[68,68],[34,61],[0,68]]),sp.stubble,'opacity=".45"'),3);
 s+=form(K,S,inn,6.5);
 // burun
 s+=soft(F(path([[56,20],[64,38],[52,52],[28,52],[40,44]]),sh,'opacity=".8"'),2.5);
 s+=ink([[52,-20],[54,2],[62,22],[69+(sp.nose||0),36],[62,48],[50,50]],5)+ink([[28,34],[20,42],[25,51],[34,50]],4)+ink([[37,51],[43,47],[49,51]],4.6)+soft(E(60,32,6,5,'#fff',.5),2);
 // ko'zlar
 const e=o.eye||{},op=e.open??1;
 const es=sp.es||1;s+=eyeD(-20,-8,54*es,38*es,{iris:sp.iris,lx:e.lx||0,ly:e.ly||0,open:op,lid:e.lid||0,dir:1})+eyeD(62,-10,35*es,36*es,{iris:sp.iris,lx:(e.lx||0)*.7,ly:e.ly||0,open:op,lid:e.lid||0,dir:-1});
 const b=o.brow||[0,0,0];// [ichki, tashqi, assimetriya]
 s+=brow([[8,-42+b[0]],[-18,-55+b[1]*.6+b[2]],[-54,-44+b[1]+b[2]]],sp.bw||13,sp.hair)+brow([[43,-43+b[0]],[62,-55+b[1]*.6],[84,-46+b[1]]],(sp.bw||13)*.92,sp.hair);
 // og'iz
 const X=34,Y=80;
 if(m=='grin'||m=='smile'||m=='talk'){const h=(m=='grin'?34:m=='talk'?20:26)+j,w=m=='grin'?48:42,id=uid(),M=[[X-w,Y-10,1],[X-12,Y-3],[X+8,Y-4],[X+w-10,Y-12,1],[X+w-20,Y+h*.52],[X+4,Y+h*.86],[X-w*.55,Y+h*.56]];
  s+=`<clipPath id="${id}"><path d="${path(M)}"/></clipPath>`+F(path(M),'#4a0f1c')+`<g clip-path="url(#${id})">`+soft(E(X,Y+h*.86,w*.55,h*.42,'#dc5f63'),1.5)+F(path([[X-w,Y-14],[X+w,Y-16],[X+w-13,Y-1],[X+6,Y+9],[X-w+12,Y+3]]),'#fffdf6')+[-22,-8,7,20].map(q=>ink([[X+q,Y-8],[X+q+1,Y+7]],1.3,'#cbb9ae')).join('')+`</g>`+contour(M,4.4)+ink([[X-w-7,Y-17],[X-w+1,Y-10],[X-w+2,Y-2]],4)+ink([[X+w-12,Y-18],[X+w-7,Y-11],[X+w-9,Y-5]],3.4)+ink([[X-14,Y+h+8],[X+3,Y+h+11],[X+18,Y+h+7]],3,'#8a4a3a');
  s+=ink([[12,40],[-8,54],[-18,72]],3.4,'#8a4a3a')+ink([[74,44],[82,54],[80,66]],3,'#8a4a3a')}
 else if(m=='smirk'){s+=soft(F(path([[X-34,Y+3],[X,Y+5],[X+30,Y-3],[X+18,Y+11],[X-8,Y+14]]),'#b5574a','opacity=".55"'),1.5)+ink([[X-40,Y-1],[X-16,Y+3],[X+8,Y+2],[X+32,Y-10]],5.6)+ink([[X+30,Y-18],[X+38,Y-11],[X+35,Y-3]],3.6)+ink([[X-12,Y+20],[X+4,Y+22],[X+18,Y+17]],3,'#8a4a3a')+ink([[74,42],[84,54],[81,68]],3,'#8a4a3a')}
 else if(m=='gasp'){const M=[[X-20,Y+4],[X-10,Y-12],[X+8,Y-14],[X+22,Y],[X+20,Y+30+j],[X+2,Y+44+j],[X-16,Y+30+j]],id=uid();s+=`<clipPath id="${id}"><path d="${path(M)}"/></clipPath>`+F(path(M),'#4a0f1c')+`<g clip-path="url(#${id})">${E(X,Y+42+j,18,15,'#dc5f63')}${F(path([[X-30,Y-20],[X+30,Y-20],[X+20,Y-4],[X-16,Y-1]]),'#fffdf6')}</g>`+contour(M,4.6)}
 if(sp.must)s+=ink([[30,57],[14,57],[-4,66]],5.5,sp.must,{e:0})+ink([[40,56],[56,54],[70,60]],5,sp.must)+ink([[24,60],[10,61],[0,66]],3,sp.must)+ink([[46,59],[58,58],[66,61]],3,sp.must);
 if(sp.freck)for(const q of [[-46,22],[-36,30],[-26,22],[-52,32],[70,24],[78,30],[14,22]])s+=E(q[0],q[1],2.4,2,'#b8693f',.7);
 return s}
// soch: siluet + tolalar + yaltirash
function hair(sp,p,locks,shine,strands){const c=sp.hair;let inn=soft(F(path([[-150,-60],[-100,-150],[-60,-90],[-88,0],[-150,40]]),sp.hairD,'opacity=".85"'),6);for(const q of shine)inn+=soft(F(path(q),sp.hairL,'opacity=".75"'),2.2);let s='';s+=form(p,c,inn,6.5);for(const q of locks)s+=form(q,c,soft(E((q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2,12,20,sp.hairL,.28),4),4);for(const q of strands)s+=ink(q,3,sp.hairD);return s}

// ---------- QO'L-OYOQ: o'zgaruvchan qalinlik ----------
function limb(c,w,base,sh,hi,o={}){const s=sample(c,0,10),n=s.length,W=u=>{const q=u*(w.length-1),i=min(w.length-2,Math.floor(q)),k=q-i,kk=k*k*(3-2*k);return mix(w[i],w[i+1],kk)},L=[],Q=[];for(let i=0;i<n;i++){const a=s[max(0,i-1)],b=s[min(n-1,i+1)],l=hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/l,ny=(b[0]-a[0])/l,h=W(i/(n-1))/2;L.push([s[i][0]+nx*h,s[i][1]+ny*h]);Q.push([s[i][0]-nx*h,s[i][1]-ny*h])}
 const ok=(q,i)=>{const h=W(i/(n-1))/2;for(let j=0;j<n;j+=2)if(hypot(q[0]-s[j][0],q[1]-s[j][1])<min(h,W(j/(n-1))/2)*.93)return 0;return 1},pk=A=>A.filter((q,i)=>(i%3==0||i==n-1)&&ok(q,i)),LL=pk(L),QQ=pk(Q),P=[...LL.map((q,i)=>i==0||(o.open&&i==LL.length-1)?[...q,1]:q),...QQ.map((q,i)=>i==0||(o.open&&i==QQ.length-1)?[...q,1]:q).reverse()];const side=o.side||1,A=side>0?L:Q;
 const band=(k0,k1)=>poly([...A.map((q,i)=>[mix(s[i][0],q[0],k0),mix(s[i][1],q[1],k0)]),...A.map((q,i)=>[mix(s[i][0],q[0],k1),mix(s[i][1],q[1],k1)]).reverse()]);
 const B=side>0?Q:L,band2=poly([...B.map((q,i)=>[mix(s[i][0],q[0],.35),mix(s[i][1],q[1],.35)]),...B.map((q,i)=>[mix(s[i][0],q[0],.72),mix(s[i][1],q[1],.72)]).reverse()]);
 return form(P,base,soft(F(band(.12,1.3),sh,'opacity=".8"'),4)+soft(F(band2,hi,'opacity=".6"'),5)+(o.in||''),0)+(o.open?ink(LL,(o.w||6)*(side>0?1.15:.75),INK,{})+ink(QQ,(o.w||6)*(side>0?.75:1.15)):ink([...LL,...QQ.reverse()],o.w||6))}
// ochiq kaft (salom)
function palm(sp,o={}){const S=sp.skin,D=sp.shade,H=sp.light,k=o.k||0;let s='';const fin=(c,w)=>limb(c,w,S,D,H,{side:-1,w:4.4});
 s+=fin([[-24,-44],[-42-k,-84],[-50-k*1.6,-122]],[25,23,21,13]);s+=fin([[-4,-52],[-10,-98],[-12,-142]],[26,24,22,13]);s+=fin([[17,-50],[22+k*.5,-94],[27+k,-134]],[25,23,21,13]);s+=fin([[35,-40],[48+k,-74],[58+k*1.5,-106]],[22,20,18,11]);
 s+=limb([[-26,-2],[-56,-20],[-76-k,-52]],[36,27,22,14],S,D,H,{side:-1,w:4.6});
 s+=form([[-34,-46],[-12,-58],[14,-57],[40,-44],[44,-10],[34,26],[20,48],[-18,48],[-34,18],[-40,-14]],S,soft(E(24,6,20,40,D,.55)+E(-22,6,16,24,H,.7)+E(2,-40,34,9,H,.6),4),0);
 s+=ink([[-39,-20],[-36,14],[-20,46]],5)+ink([[43,-40],[45,-8],[35,24],[21,48]],5.6)+ink([[-14,-22],[-16,8],[-26,28]],3,'#8a4a3a')+ink([[-14,-26],[10,-20],[36,-26]],2.8,'#8a4a3a')+ink([[-8,-10],[14,-4],[34,-10]],2.4,'#8a4a3a');
 for(const q of [[-46,-88],[-11,-98],[23,-94],[49,-74]])s+=ink([[q[0]-7-k,q[1]+2],[q[0]+k,q[1]+4],[q[0]+7+k,q[1]+1]],2.2,'#8a4a3a');return s}
// telefon ushlagan barmoqlar (old tomondan bosh barmoq)
function grip(sp){const S=sp.skin,D=sp.shade,H=sp.light;let s=form([[-52,-34],[-22,-52],[6,-46],[16,-10],[12,34],[-14,56],[-48,46],[-62,8]],S,soft(E(-44,30,26,34,D,.6)+E(-14,-26,18,14,H,.7),5),6);s+=limb([[-22,12],[8,-14],[44,-28],[70,-26]],[42,34,27,24,15],S,D,H,{side:1,w:5});s+=ink([[52,-32],[64,-34],[71,-28]],2.6,'#8a4a3a')+ink([[4,-24],[12,-18],[14,-8]],2.6,'#8a4a3a')+E(64,-29,8,5,'#ffe3d2',.8,-6);return s}
