// web ichida python3 -m http.server 8123 ; node ../sinov/bob.js  — bot butun bobni o'ynaydi (xarid bilan)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all([[.9,2.2],[.65,1.8],[.45,1.5]].map(async([acc,thr])=>{const p=await b.newPage({viewport:{width:640,height:360}});const er=[];p.on('pageerror',e=>{if(er.length<3)er.push(e.stack.slice(0,300))});await p.goto('http://localhost:8123/');await p.waitForTimeout(300);
await p.evaluate(async()=>{await boot(()=>{});S.st='oyin';S.cv.remove();G.manual=1;fonSet=()=>{};render=()=>{};Enemy.prototype.mkSnap=function(){this.snap={}}});const t0=Date.now();
for(let l=0;l<10&&Date.now()-t0<75000;l++){const r=await p.evaluate(async([l,acc,thr])=>{let los=0;const c0=G.coin;SV.open=10;
  for(const w of WP)if(!SV.own.includes(w.id)&&G.coin>=w.pr+150){G.coin-=w.pr;SV.own.push(w.id)}
  if(!SV.ch.ot&&G.coin>500){G.coin-=400;SV.ch.ot=1}
  await startLevel(l);const o=[];let c=0,t=0,mn=100;while(G.phase!=='win'&&los<5&&t<60*1500){t++;tick(1/60);G.rt+=1/60;c-=1/60;mn=Math.min(mn,G.hero.hp);if(!isFinite(G.hero.hp+G.coin+G.zm))throw new Error('NaN');
    if(G.phase==='lose'){los++;o.push('x'+(G.wave+1));retry();continue}
    if(G.cavT<=0&&alive().length>5)cavGo();
    if(c<0&&G.phase==='play'){c=1/thr;const L=alive().filter(e=>!e.dig&&e.x<G.WW-40).sort((a,b)=>a.x-b.x);if(L.length){const e=L[0],own=WP.filter(w=>SV.own.includes(w.id)),big=L.length>3||e.T.boss;G.wp=wpn(((big?[...own].reverse():own.filter(w=>w.c<=1)).find(w=>G.ammo>=w.c&&!w.blast)||WP[0]).id);if(G.ammo<G.wp.c)continue;const q=[];for(let a=-.5;a<1;a+=.03)if(firstHit(a,250)===e)q.push(a);throwJ((q.length?pick(q):.1)+(Math.random()<acc?0:rnd(-.2,.2)),250)}}
    if(t%50===0&&G.phase==='play')for(const b of btns())if(b.on&&G.coin>=b.p&&(b.id!=='g'||b.p===50||G.hero.hp<60))buy(b)}
  return (l+1)+': '+(G.phase==='win'?'★'+G.stars:'YUTQAZDI(to\'lqin '+(G.wave+1)+')')+' yiq:'+o.join(',')+' min'+(mn|0)+' $'+(c0|0)+'>'+(G.coin|0)+' '+(t/60|0)+'s qurol'+SV.own.length},[l,acc,thr]);console.log(acc,r)}
console.log(acc,er.join('\n')||'ok',(Date.now()-t0)/1000|0);await p.close()}));await b.close()})()
