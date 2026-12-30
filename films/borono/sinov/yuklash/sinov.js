// web ichida: python3 -m http.server 8150 ; keyin: node sinov.js <papka>
const {chromium}=require('playwright');
(async()=>{const out=process.argv[2],b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
for(const [nom,w,h] of [['tik',390,844],['yotiq',844,390]]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const x=[];p.on('pageerror',e=>x.push(e.message));p.on('console',m=>m.type()==='error'&&x.push(m.text()));
  await p.goto('http://localhost:8150/');await p.waitForTimeout(1500);await p.mouse.click(w/2,h/2);await p.waitForTimeout(5000);await p.screenshot({path:`${out}/${nom}_5s.png`});
  const a=await p.evaluate(()=>({pct,vaqt:v.currentTime,paused:v.paused,ovoz:!!src}));await p.waitForTimeout(9000);await p.screenshot({path:`${out}/${nom}_14s.png`});
  console.log(nom,JSON.stringify(a),await p.evaluate(()=>pct),x);await p.close()}
await b.close()})();
