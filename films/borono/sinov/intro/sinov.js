// node sinov.js <papka>: telefon va kompyuterda ekran, 3 kirish, treyler
const {chromium}=require('playwright');const O=process.argv[2]+'/';(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const er=[];
const T=[['uy',430,820,-1],['kom',1280,760,-1],['a',430,820,0],['b',430,820,1],['c',1280,760,2]];
await Promise.all(T.map(async([n,w,h,t])=>{const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:n==='uy'?2:1});p.on('pageerror',e=>er.push(n+e.message));p.on('console',m=>m.type()==='error'&&er.push(n+m.text()));await p.goto('http://localhost:8130/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
if(t<0){await p.screenshot({path:O+'s_'+n+'.png'});return}
await p.click(`#tur [data-t="${t}"]`);await p.evaluate(()=>{window.LOG=[];const k=kirish;kirish=async m=>{LOG.push(performance.now());const r=k(m);const q=lg.querySelector('.qat');lg.getAnimations({subtree:true}).forEach(a=>a.pause());window.AN=lg.getAnimations({subtree:true});return r}});
await p.click('#ilova [data-i="1"]');await p.waitForFunction(()=>window.AN);
for(const ms of[600,1100,1500,2900]){await p.evaluate(ms=>AN.forEach(a=>a.currentTime=ms),ms);await p.screenshot({path:O+`s_${n}_${ms}.png`})}
await p.waitForFunction(()=>v.classList.contains('bor'),null,{timeout:9000});await p.waitForTimeout(1500);await p.screenshot({path:O+`s_${n}_tr.png`});console.log(n,await p.evaluate(()=>`video ${v.videoWidth} vaqt ${v.currentTime.toFixed(2)} ovoz ${buf?buf.duration.toFixed(1):'yoq'} farq ${src?(AC.currentTime-src.t0-v.currentTime).toFixed(3):'-'} xato ${v.error&&v.error.message}`));
if(!(await p.locator('#skip').isHidden()))await p.click('#skip');await p.waitForTimeout(200);await p.screenshot({path:O+`s_${n}_ox.png`});await p.click('#chiq');await p.waitForTimeout(100);console.log(n,'uyga',await p.evaluate(()=>win.hidden))}));
console.log(er.join('\n')||"xato yo'q");await b.close()})()
