// web ichida: python3 -m http.server 8123 ; node ../sinov/ekran.js <rasm papkasi>
const {chromium}=require('playwright');const O=process.argv[2]+'/';(async()=>{const b=await chromium.launch();const er=[];
const mk=async()=>{const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>{if(er.length<8)er.push(e.stack.slice(0,500))});await p.goto('http://localhost:8123/');await p.waitForTimeout(300);
  await p.evaluate(async()=>{await boot(()=>{});S.st='oyin';S.cv.remove();G.manual=1;await document.fonts.ready});return p};
const p=await mk();
const scr=async(n,fn)=>{await p.evaluate(fn);await p.evaluate(()=>{G.dirty=1;render()});await p.screenshot({path:O+n+'.png'})};
await scr('b_map',()=>{SV.st=[3,2,0,0,0,0,0,0,0,0];SV.open=3;G.phase='map'});
await scr('b_lv',()=>{G.phase='levels'});
await scr('b_shop',()=>{G.coin=2000;SV.own=['nayza','zahar','bolta'];SV.up={nayza:2};G.wp=wpn('nayza');G.phase='shop';G.tab=0});
await scr('b_chr',()=>{SV.ch={ot:2};G.tab=1});
await scr('b_info',()=>{G.phase='info'});
const sim=(l,w,sec,wp,extra)=>p.evaluate(async([l,w,sec,wp,extra])=>{G.manual=1;SV.open=10;SV.own=WP.map(q=>q.id);SV.ch={ot:2};await startLevel(l,w);G.wp=wpn(wp);
  for(let k=0;k<sec*60;k++){tick(1/60);G.rt+=1/60;G.hero.hp=100;G.ammo=20;for(const g of G.guards)g.hp=g.max;if(k%30===0&&k>60){const e=alive().filter(e=>!e.dig&&e.x<G.WW-60).sort((a,b)=>a.x-b.x)[0];if(e&&e.x<G.WW*(extra==='boss'?.45:.8)){let A=.15;for(let a=-.5;a<1;a+=.03)if(firstHit(a,260)===e)A=a;throwJ(A,260)}}
    if(extra==='cav'&&k===sec*60-75){G.cavT=0;cavGo()}}
  G.drag={x0:900,y0:560,x:650,y:610,len:255,a:.2,ch:1,rt:0};for(let k=0;k<6;k++){G.hero.aim=.2;G.hero.update(1/60)}render()},[l,w,sec,wp,extra]);
const L=[[0,3,16,'zahar',''],[1,2,28,'zanjir',''],[2,1,17,'sandiq',''],[3,3,12,'ballista',''],[4,9,17,'nayza','boss'],[5,2,19,'kamon3',''],[6,2,27,'olov',''],[7,2,13,'arbalet',''],[8,2,21,'bolta',''],[9,4,14,'sandiq','cav']];
for(const a of L){try{await sim(...a)}catch(e){er.push('lv'+a[0]+' '+e.message.slice(0,400))}await p.screenshot({path:O+'c'+a[0]+'.png'})}
try{await sim(0,8,9,'nayza','cav')}catch(e){er.push(e.message.slice(0,400))}await p.screenshot({path:O+'c_cav.png'});
console.log(await p.evaluate(()=>JSON.stringify({zm:G.zm,kills:G.kills,cav:!!G.cav})),er.join('\n')||'xato yo\'q');await b.close()})();
