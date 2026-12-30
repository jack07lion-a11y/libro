const $=q=>document.querySelector(q),ph=$('#ph'),uy=$('#uy'),win=$('#win'),app=$('#app'),lg=$('#lg'),v=$('#v'),kut=ms=>new Promise(r=>setTimeout(r,ms));
const IK=[['1','Sarkarda'],['2','Yuzma-yuz'],['3','Qalqon']],TUR=['Tanga','Kino','Zarba'];
let tur=0,ikon=1,ramka=false,seans=0,Zsvg='';
// ---- telefon: telefonda butun ekran, kompyuterda ramkali; o'yin ochilsa ramkali telefon yotadi
function olcham(){const W=innerWidth,H=innerHeight;ramka=!(W<600&&H>W*1.2);let w=W,h=H;if(ramka){h=Math.min(H-50,860);w=h*.485}ph.style.width=w+'px';ph.style.height=h+'px';ph.classList.toggle('ramka',ramka);ph.w=w;ph.h=h;joy()}
function joy(){const o=!win.hidden&&ramka,k=o?Math.min((innerWidth-50)/ph.h,(innerHeight-50)/ph.w,1.6):1;ph.style.transform=`translate(-50%,-50%) rotate(${o?-90:0}deg) scale(${k})`}
addEventListener('resize',olcham);olcham();
const G={tel:'<path d="M6 3h3l2 5-2.500 2a12 12 0 0 0 5.500 5.500L16 13l5 2v3a3 3 0 0 1-3 3A15 15 0 0 1 3 6a3 3 0 0 1 3-3z"/>',xab:'<path d="M4 5h16v11H11l-5 4v-4H4z"/>',kam:'<path d="M4 8h4l1.500-3h5L16 8h4v11H4z"/><circle cx="12" cy="13" r="3.500"/>',mus:'<path d="M9 18V6l10-2v12"/><circle cx="6.500" cy="18" r="2.500"/><circle cx="16.500" cy="16" r="2.500"/>',rasm:'<path d="M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 5"/>',ob:'<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.600 5.600l1.400 1.400M17 17l1.400 1.400M18.400 5.600L17 7M7 17l-1.400 1.400"/>',xar:'<path d="M12 21s7-6.500 7-11.500A7 7 0 0 0 5 9.500C5 14.500 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>',qay:'<path d="M6 3h12v18H6zM9 8h6M9 12h6M9 16h3"/>',soz:'<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>'};
const ap=(g,c,n)=>`<div aria-hidden="true"><div class="ap" style="background:${c}"><svg viewBox="0 0 24 24">${G[g]}</svg></div>${n?`<span>${n}</span>`:''}</div>`,ic=(i,n)=>`<button data-i="${i}" aria-label="Borono, ${i}-ikon"><img src="ikon${i}.png" alt=""><span>${n}</span></button>`;
$('#katta').innerHTML=IK.map(([i,n])=>ic(i,i+'. '+n)).join('');
$('#ilova').innerHTML=ap('rasm','#5b7fd0','Rasmlar')+ic(1,'Borono')+ap('ob','#e09a2f','Ob-havo')+ap('xar','#3f9a68','Xarita')+ap('qay','#8b6fc0','Qaydlar')+ap('soz','#68747d','Sozlama')+ic(2,'Borono')+ic(3,'Borono');
$('#dok').innerHTML=ap('tel','#35a457')+ap('xab','#2f86d8')+ap('kam','#3a4046')+ap('mus','#d0455c');
$('#tur').innerHTML=TUR.map((t,i)=>`<button data-t="${i}" aria-pressed="${!i}">${i+1}. ${t}</button>`).join('');
const vaqt=()=>{const d=new Date();$('#soat').textContent=String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0');$('#kun').textContent=['Yakshanba','Dushanba','Seshanba','Chorshanba','Payshanba','Juma','Shanba'][d.getDay()]+', '+d.getDate()+'-'+['yanvar','fevral','mart','aprel','may','iyun','iyul','avgust','sentabr','oktabr','noyabr','dekabr'][d.getMonth()]};vaqt();setInterval(vaqt,5000);
// ---- ovoz
let AC,buf,src,xom=fetch('treyler.mp3').then(r=>r.arrayBuffer()).catch(()=>null);
fetch('z.svg').then(r=>r.text()).then(t=>Zsvg=t.replace(/<path /g,'<path pathLength="1" '));
function ovozOch(){AC=AC||new(window.AudioContext||window.webkitAudioContext)();AC.resume();if(!buf&&xom){const x=xom;xom=null;x.then(a=>a&&AC.decodeAudioData(a,b=>buf=b,()=>{}))}}
let chiqish;function yangi(){chiqish=AC.createGain();chiqish.gain.value=.8;chiqish.connect(AC.destination)}
function ton(t,f0,f1,d,g,ty='sine',at=.005){const o=AC.createOscillator(),a=AC.createGain(),T=AC.currentTime+t;o.type=ty;o.frequency.setValueAtTime(f0,T);o.frequency.exponentialRampToValueAtTime(f1,T+d);a.gain.setValueAtTime(.0001,T);a.gain.exponentialRampToValueAtTime(g,T+at);a.gain.exponentialRampToValueAtTime(.0001,T+d);o.connect(a).connect(chiqish);o.start(T);o.stop(T+d)}
function shov(t,f0,f1,d,g,q=1){const n=AC.sampleRate*d|0,b=AC.createBuffer(1,n,AC.sampleRate),x=b.getChannelData(0);for(let i=0;i<n;i++)x[i]=Math.random()*2-1;const s=AC.createBufferSource(),f=AC.createBiquadFilter(),a=AC.createGain(),T=AC.currentTime+t;s.buffer=b;f.type='bandpass';f.Q.value=q;f.frequency.setValueAtTime(f0,T);f.frequency.exponentialRampToValueAtTime(f1,T+d);a.gain.setValueAtTime(.0001,T);a.gain.exponentialRampToValueAtTime(g,T+d*.35);a.gain.exponentialRampToValueAtTime(.0001,T+d);s.connect(f).connect(a).connect(chiqish);s.start(T)}
const SES=[()=>{ton(0,160,420,.25,.25);for(let i=0;i<7;i++)shov(.35+i*.12,2600+i*150,3800,.1,.16,2);shov(1.25,500,2400,.5,.3);[523,659,784,1047].forEach((f,i)=>ton(1.75+i*.07,f,f,1.4,.13))},
 ()=>{ton(0,48,60,2.8,.5,'sine',.9);shov(.6,300,5200,1.5,.16);ton(1.0,70,38,1.6,.6);[392,587,880].forEach(f=>ton(1.6,f,f,1.9,.07,'sine',.3))},
 ()=>{[.3,.48,.66].forEach((t,i)=>{ton(t,170-i*25,42,.35,.9);shov(t,1400,300,.14,.5)});shov(1.05,400,2600,.45,.3);[196,294,392].forEach(f=>ton(1.6,f,f,1.1,.12,'triangle'))}];
// shriftlar oldindan: birinchi bosishda ham joyi siljimasin
['600 40px Outfit','400 20px Outfit','400 40px Michroma','900 expanded 40px Archivo'].forEach(f=>document.fonts.load(f,'Z PROJECTS Made with AI').catch(()=>{}));
// ---- Z Projects
const KIR=[()=>`<div class="qat">${Zsvg}<div class="tx"><b>Z Projects</b><i>Made with AI</i></div></div>`,
 ()=>`<div class="qat"><b>Z PROJECTS</b><hr><i>Made with AI</i></div>`,
 ()=>`<div class="qat"><svg viewBox="0 0 200 200"><path class="a" d="M10 0h180v52H10z"/><path class="b" d="M190 51 78 149H10L122 51z"/><path class="c" d="M10 148h180v52H10z"/></svg><div class="tx"><b>${[...'PROJECTS'].map((c,i)=>`<span style="animation-delay:${1.3+i*.045}s">${c}</span>`).join('')}</b><i>Made with AI</i></div></div>`];
async function kirish(me){lg.className='k'+(tur+1);lg.innerHTML=KIR[tur]();
  const q=lg.querySelector('.qat'),s=lg.querySelector('svg');if(s){s.removeAttribute('width');s.removeAttribute('height');if(!tur)s.querySelectorAll('path').forEach((p,i,L)=>p.style.animationDelay=.3+i/L.length*.7+'s');s.style.setProperty('--dx',(q.offsetWidth-(app.clientHeight*(tur?.27:.34)))/2+'px')}
  yangi();SES[tur]();await kut(3300);if(me!==seans)return;lg.classList.add('yop');await kut(450)}
// ---- treyler: rasm video'dan, ovoz alohida, ikkisi bir vaqtda
function ovozSol(){ovozOt();if(!buf)return;src=AC.createBufferSource();src.buffer=buf;src.connect(AC.destination);src.t0=AC.currentTime-v.currentTime;src.start(0,v.currentTime)}
function ovozOt(){if(src){try{src.stop()}catch(e){}src=null}}
v.addEventListener('playing',ovozSol);v.addEventListener('waiting',ovozOt);v.addEventListener('pause',ovozOt);
v.addEventListener('timeupdate',()=>{if(!v.paused&&v.classList.contains('bor')&&(!src&&buf||src&&Math.abs(AC.currentTime-src.t0-v.currentTime)>.14)&&v.duration-v.currentTime>.5)ovozSol()});
v.addEventListener('ended',tugadi);v.addEventListener('error',()=>{if(!win.hidden)tugadi()});
function tugadi(){v.pause();ovozOt();$('#skip').hidden=true;$('#oxir img').src=`ikon${ikon}.png`;$('#oxir').hidden=false}
async function och(b){if(!win.hidden)return;ikon=b.dataset.i;const me=++seans;ovozOch();v.preload='auto';v.load();
  const p=ph.getBoundingClientRect(),r=b.querySelector('img').getBoundingClientRect(),i=[r.top-p.top,p.right-r.right,p.bottom-r.bottom,r.left-p.left].map(x=>x+'px').join(' ');
  lg.innerHTML='';lg.className='k'+(tur+1);v.classList.remove('bor');$('#skip').hidden=$('#oxir').hidden=true;win.hidden=false;uy.classList.add('och');
  const im=new Image;im.src=`ikon${ikon}.png`;im.style.cssText=`position:absolute;left:${r.left-p.left}px;top:${r.top-p.top}px;width:${r.width}px;transform-origin:center`;win.append(im);
  im.animate([{opacity:1},{opacity:0,transform:'scale(3)'}],{duration:320,easing:'ease-out',fill:'forwards'});
  await win.animate([{clipPath:`inset(${i} round ${r.width*.225}px)`},{clipPath:'inset(0 round 0px)'}],{duration:430,easing:'cubic-bezier(.3,.8,.2,1)'}).finished.catch(()=>{});im.remove();if(me!==seans)return;
  if(ramka){joy();await kut(650)}if(me!==seans)return;await kirish(me);if(me!==seans)return;lg.innerHTML='';treyler()}
function treyler(){$('#oxir').hidden=true;v.currentTime=0;v.classList.add('bor');$('#skip').hidden=false;v.play().catch(tugadi)}
async function uyga(){seans++;v.pause();ovozOt();win.hidden=true;uy.classList.remove('och');joy()}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.i)och(b);else if(b.dataset.t){tur=+b.dataset.t;document.querySelectorAll('#tur button').forEach((x,i)=>x.setAttribute('aria-pressed',i===tur))}else if(b.id==='skip')tugadi();else if(b.id==='qayta')treyler();else if(b.id==='chiq')uyga()});
document.addEventListener('visibilitychange',()=>{if(document.hidden){v.pause()}else if(!win.hidden&&v.classList.contains('bor')&&$('#oxir').hidden){AC.resume();v.play().catch(()=>{})}});
