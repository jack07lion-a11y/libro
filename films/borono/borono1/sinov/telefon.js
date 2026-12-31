// web ichida: python3 -m http.server 8123 ; node ../sinov/telefon.js <rasm papkasi>
const {chromium}=require('playwright');const O=process.argv[2]+'/';(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,hasTouch:true,isMobile:true});const p=await ctx.newPage();const er=[];p.on('pageerror',e=>er.length<6&&er.push(e.stack.slice(0,400)));
await p.addInitScript(()=>{localStorage.borono10_tr='1';if(!localStorage.borono10)localStorage.borono10=JSON.stringify({lang:'uz'})});await p.goto('http://localhost:8123/');await p.waitForTimeout(600);
// landshaft (burilgan) nuqtani ekranga: (x,y)->(W-y,x)
const tap=(x,y)=>p.touchscreen.tap(390-y,x);await tap(422,175);await p.waitForTimeout(6500);await p.screenshot({path:O+'p_yuk.png'});await p.waitForFunction(()=>S.st==='treyler',null,{timeout:20000});await p.waitForTimeout(1500);await p.screenshot({path:O+'p_tr.png'});
const k=await p.evaluate(()=>({x:S.sk.x+S.sk.w/2,y:S.sk.y+S.sk.h/2,d:S.cv.width/innerWidth}));await tap(k.x/k.d,k.y/k.d);await p.waitForFunction(()=>G.phase==='play',null,{timeout:20000});await p.waitForTimeout(3500);
const g=async(X,Y)=>p.evaluate(([X,Y])=>{const x=X*view.s+view.ox,y=Y*view.s+view.oy;return view.rot?[innerWidth-y,x]:[x,y]},[X,Y]);
const cdp=await ctx.newCDPSession(p);const ev=(t,pt)=>cdp.send('Input.dispatchTouchEvent',{type:t,touchPoints:pt?[{x:pt[0],y:pt[1]}]:[]});
for(let i=0;i<3;i++){await ev('touchStart',await g(900,560));for(let q=1;q<=6;q++){await ev('touchMove',await g(900-45*q,560+10*q));await p.waitForTimeout(30)}if(i===2)await p.screenshot({path:O+'p_tort.png'});await ev('touchEnd');await p.waitForTimeout(500)}
const thr=await p.evaluate(()=>G.throws);
const t=async id=>{const c=await p.evaluate(id=>{const u=[...(G.ui||[])].find(u=>u.id===id);if(u)return[u.x+u.w/2,u.y+u.h/2];const q=(G.top||[]).find(u=>u.id===id);if(q)return[q.x,52];return null},id);if(!c)throw new Error('yoq '+id);const q=await g(...c);await p.touchscreen.tap(...q);await p.waitForTimeout(600)};
await t('info');const a=await p.evaluate(()=>G.phase);await t('back');const b_=await p.evaluate(()=>G.phase);
await p.evaluate(()=>{G.phase='map';G.dirty=1});await p.waitForTimeout(500);await p.screenshot({path:O+'p_map.png'});
const reg=await p.evaluate(()=>[(G.W-2400)/2]);await p.touchscreen.tap(...await g(1330+reg[0],640));await p.waitForTimeout(600);const c=await p.evaluate(()=>G.phase);
await t('shop');const d=await p.evaluate(()=>{G.coin=3000;G.dirty=1;return G.phase});await p.waitForTimeout(600);await t('szahar');await t('wzahar');await t('uzahar');await t('tab2');await t('c1');const e=await p.evaluate(()=>[G.wp.id,G.wp.lv,SV.ch.ot,G.coin]);await t('back');await t('lv0');await p.waitForFunction(()=>G.phase==='play',null,{timeout:8000});await p.waitForTimeout(1200);await t('cav');await p.waitForTimeout(500);await p.screenshot({path:O+'p_cav.png'});
console.log({thr,info:a,back:b_,map:c,shop:d,buy:e,cav:await p.evaluate(()=>!!G.cav||G.cavT>0)},er.join('\n')||'xato yo\'q');await b.close()})();
