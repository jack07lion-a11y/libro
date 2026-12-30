// BOSHLANISH: ikonka -> Z Projects introsi (orqada o'yin yuklanadi) -> yuklanish ekrani -> "dup" -> treyler -> 1-uroven
const S={st:'ikon',t:0,cv:document.getElementById('s'),v:document.getElementById('v'),yuk:0,oyin:0,trl:0,pct:0,taps:0,skip:false,trUrl:null,mus:null,buf:{},xato:''};
(()=>{const g=S.cv.getContext('2d'),v=S.v;let W,H,last=0;
const img=u=>{const i=new Image();i.src=u;return i},ik=img('ikonka.jpg'),fonR=img('fon.jpg');
const xom={};for(const n of['yuklash','dup'])xom[n]=fetch(n+'.mp3').then(r=>r.arrayBuffer()).catch(()=>null);
const korgan=()=>{try{return!!localStorage.borono10_tr}catch(e){return false}};
function olcham(){const d=Math.min(devicePixelRatio||1,3);S.cv.width=Math.round(innerWidth*d);S.cv.height=Math.round(innerHeight*d)}addEventListener('resize',olcham);olcham();
function asos(){const tik=S.cv.height>S.cv.width*1.15&&innerWidth<900;S.tik=tik;W=tik?S.cv.height:S.cv.width;H=tik?S.cv.width:S.cv.height;if(tik)g.setTransform(0,1,-1,0,S.cv.width,0);else g.setTransform(1,0,0,1,0,0)}
function joy(e){const d=S.cv.width/innerWidth,x=e.clientX*d,y=e.clientY*d;return S.tik?[y,S.cv.width-x]:[x,y]}
const otish=st=>{S.st=st;S.t=0};
async function dec(n){const a=await xom[n];if(a&&!S.buf[n])await new Promise(r=>SND.ctx.decodeAudioData(a.slice(0),b=>{S.buf[n]=b;r()},r))}
function chal(n,loop,vol=1){const b=S.buf[n];if(!b)return null;const C=SND.ctx,s=C.createBufferSource(),k=C.createGain(),T=C.currentTime;s.buffer=b;s.loop=loop;if(loop){s.loopStart=.025;s.loopEnd=Math.min(b.duration,28.025);k.gain.setValueAtTime(0,T);k.gain.linearRampToValueAtTime(vol,T+.8)}else k.gain.value=vol;s.connect(k);k.connect(C.destination);s.start(0,loop?.025:0);return{s,k}}
async function trailer(){try{const r=await fetch('treyler.mp4');if(!r.ok)throw 0;const n=+r.headers.get('content-length')||19700000,q=r.body.getReader(),b=[];let k=0;for(;;){const{done,value}=await q.read();if(done)break;b.push(value);k+=value.length;S.trl=Math.min(.99,k/n)}S.trUrl=URL.createObjectURL(new Blob(b,{type:'video/mp4'}))}catch(e){}S.trl=1}
function boshla(){sndCtx();v.muted=false;v.src='z.mp4';v.play().catch(()=>{v.muted=true;v.play().catch(()=>tamomIntro())});otish('intro');dec('yuklash');dec('dup');
  boot(p=>S.oyin=p).catch(e=>S.xato="Yuklanmadi. Sahifani yangila. ("+e.message+")");trailer()}
function tamomIntro(){if(S.st==='intro')otish('sonish')}
v.addEventListener('ended',()=>{if(S.st==='intro')tamomIntro();else if(S.st==='treyler')tamom()});
v.addEventListener('error',()=>{if(S.st==='intro')tamomIntro();else if(S.st==='treyler'){if(S.trUrl&&v.src===S.trUrl){S.trUrl=null;v.src='treyler.mp4';v.play().catch(()=>{})}else tamom()}});
function treylerBoshla(){otish('treyler');S.taps=0;S.skip=korgan();v.muted=false;v.src=S.trUrl||'treyler.mp4';v.play().catch(()=>{S.kut=true})}
async function tamom(){if(S.st==='oyin')return;otish('oyin');v.pause();v.removeAttribute('src');try{localStorage.borono10_tr='1'}catch(e){}
  await sndStart().catch(()=>{});SND.ctx.resume();SND.master.gain.value=SND.on?.95:0;
  if(SV.open>1){G.phase='map';G.dirty=1;music('m_sokin')}else startLevel(0);
  setTimeout(()=>{S.cv.remove();v.remove()},350)}
S.cv.addEventListener('pointerup',e=>{e.preventDefault();if(SND.ctx&&SND.ctx.state!=='running')SND.ctx.resume();const[x,y]=joy(e);
  if(S.st==='ikon'){const b=S.ik;if(b&&Math.abs(x-b.x)<b.r*1.5&&Math.abs(y-b.y)<b.r*1.7)boshla();return}
  if(S.st==='treyler'){if(S.kut){S.kut=false;v.play().catch(()=>{});return}const b=S.sk;if(S.skip&&b&&x>b.x&&x<b.x+b.w&&y>b.y&&y<b.y+b.h)return tamom();if(++S.taps>=10)S.skip=true}});
S.cv.addEventListener('contextmenu',e=>e.preventDefault());
document.addEventListener('visibilitychange',()=>{if(S.st==='oyin')return;if(document.hidden){v.pause();SND.ctx&&SND.ctx.suspend()}else{if(S.st==='treyler'||S.st==='intro')v.play().catch(()=>{S.kut=true});SND.ctx&&SND.ctx.resume()}});
function rasm(m,cover,a=1,py=.5){const mw=m.videoWidth||m.naturalWidth,mh=m.videoHeight||m.naturalHeight;if(!mw)return;const k=(cover?Math.max:Math.min)(W/mw,H/mh);g.globalAlpha=a;g.imageSmoothingQuality='high';g.drawImage(m,(W-mw*k)/2,(H-mh*k)*py,mw*k,mh*k);g.globalAlpha=1}
function yoz(t,x,y,px,c,k=0,al='center',f='Inter,system-ui,sans-serif'){g.font=`800 ${px}px ${f}`;g.textAlign=al;g.textBaseline='middle';g.lineJoin='round';if(k){g.lineWidth=k;g.strokeStyle='rgba(20,8,24,.9)';g.strokeText(t,x,y)}g.fillStyle=c;g.fillText(t,x,y)}
function kv(x,y,w,h,r){g.beginPath();g.roundRect?g.roundRect(x,y,w,h,r):g.rect(x,y,w,h)}
function chiz(ts){if(S.st==='oyin'&&S.t>.3)return;requestAnimationFrame(chiz);const dt=Math.min(.05,(ts-last)/1000||.016);last=ts;S.t+=dt;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,S.cv.width,S.cv.height);asos();
  if(S.st==='oyin'){g.globalAlpha=1-S.t/.3;g.fillStyle='#000';g.fillRect(0,0,W,H);g.globalAlpha=1;return}
  g.fillStyle='#000';g.fillRect(0,0,W,H);
  if(S.st==='ikon'){const f=g.createLinearGradient(0,0,0,H);f.addColorStop(0,'#1b1430');f.addColorStop(1,'#3a1a26');g.fillStyle=f;g.fillRect(0,0,W,H);const r=H*.16*(1+.015*Math.sin(S.t*3)),x=W/2,y=H*.45;S.ik={x,y,r};
    g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=r*.3;g.shadowOffsetY=r*.1;kv(x-r,y-r,r*2,r*2,r*.44);g.fillStyle='#000';g.fill();g.restore();g.save();kv(x-r,y-r,r*2,r*2,r*.44);g.clip();if(ik.complete&&ik.naturalWidth)g.drawImage(ik,x-r,y-r,r*2,r*2);g.restore();
    yoz('Borono',x,y+r*1.35,r*.3,'#fff3e0');yoz("O'yinni ochish uchun ikonkani bosing",x,H*.86,H*.04,'rgba(255,240,220,.7)');return}
  if(S.st==='intro'){rasm(v,false);if(S.t>9||(S.t>1&&v.error))tamomIntro();return}
  if(S.st==='sonish'){const a=1-S.t/.6;if(a>0&&v.readyState>=2)rasm(v,false,a);if(S.t>.75){otish('yuk');v.pause()}return}
  if(S.st==='yuk'){if(!S.mus&&S.buf.yuklash)S.mus=chal('yuklash',true,.9);const a=Math.min(1,S.t/.5);rasm(fonR,true,a,.35);
    const so=g.createLinearGradient(0,H*.76,0,H);so.addColorStop(0,'rgba(20,6,28,0)');so.addColorStop(1,'rgba(20,6,28,.85)');g.fillStyle=so;g.fillRect(0,H*.76,W,H*.24);
    const trl=S.t>9?1:S.trl,haq=.65*S.oyin+.35*trl,nishon=Math.min(1,S.t/3.5,haq+(S.oyin<1?.01:0));S.pct+=(nishon-S.pct)*Math.min(1,dt*9);if(nishon>=1&&S.pct>.992)S.pct=1;
    const bw=Math.min(W*.44,H*1.15),bh=H*.034,x=(W-bw)/2,y=H*.902;kv(x,y,bw,bh,bh/2);g.fillStyle='#241028';g.fill();g.save();g.clip();const gr=g.createLinearGradient(0,y,0,y+bh);gr.addColorStop(0,'#ffe282');gr.addColorStop(.5,'#f6a828');gr.addColorStop(1,'#ce681a');g.fillStyle=gr;g.fillRect(x,y,bw*S.pct,bh);g.fillStyle='rgba(255,255,255,.45)';g.fillRect(x,y+bh*.15,bw*S.pct,bh*.18);g.restore();
    kv(x,y,bw,bh,bh/2);g.lineWidth=bh*.24;g.strokeStyle='#0e0810';g.stroke();kv(x-bh*.2,y-bh*.2,bw+bh*.4,bh*1.4,bh*.7);g.lineWidth=Math.max(1,bh*.09);g.strokeStyle='#e2a93f';g.stroke();yoz(Math.floor(S.pct*100)+'%',W/2,y+bh*2.05,H*.042,'#fff0c8',H*.01);
    if(S.xato)yoz(S.xato,W/2,H*.8,H*.035,'#ff9a8a',H*.008);
    if(S.pct>=1&&S.oyin>=1){otish('dup');if(S.mus){S.mus.k.gain.setTargetAtTime(0,SND.ctx.currentTime,.05);S.mus.s.stop(SND.ctx.currentTime+.3)}chal('dup',false,1)}return}
  if(S.st==='dup'){if(S.t>1.3)treylerBoshla();return}
  if(S.st==='treyler'){rasm(v,false,Math.min(1,v.currentTime/1.6));if(v.error||(S.t>6&&v.currentTime===0&&!S.kut)){if(S.t>14)tamom()}
    if(S.kut)yoz('Davom etish uchun bosing',W/2,H*.5,H*.05,'#fff',H*.01);
    if(S.skip){const w=H*.3,h=H*.085,x=W-w-H*.05,y=H-h-H*.05;S.sk={x,y,w,h};kv(x,y,w,h,h/2);g.fillStyle='rgba(20,10,24,.66)';g.fill();g.lineWidth=H*.004;g.strokeStyle='rgba(255,255,255,.75)';g.stroke();yoz("O'tkazish ›",x+w/2,y+h/2,h*.42,'#fff')}
    else{g.globalAlpha=.34;yoz("ekran 10 marta bosilsa: o'tkazish",W/2,H*.972,H*.022,'#fff',H*.004);g.globalAlpha=1}}}
// telefon ilovasi (APK) uchun: ikonka ekrani kerak emas, fonga o'tsa to'xtaydi, "orqaga" tugmasi
window.toxta=()=>{v.pause();if(G.phase==='play'){act('pause')}SND.ctx&&SND.ctx.suspend()};
window.davom=()=>{if(S.st==='intro'||S.st==='treyler')v.play().catch(()=>{S.kut=true});if(S.st!=='oyin'||G.phase!=='pause')SND.ctx&&SND.ctx.resume()};
window.orqaga=()=>{if(S.st!=='oyin')return false;const p=G.phase;if(p==='play'){act('pause');return true}if(p==='pause'){act('resume');return true}if(p==='shop'||p==='info'){act('back');return true}if(p==='levels'){act('map');return true}return false};
if(APK)boshla();
requestAnimationFrame(chiz)})();
