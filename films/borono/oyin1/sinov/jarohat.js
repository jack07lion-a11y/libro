const {chromium}=require('playwright');const O='/tmp/claude-0/s/537907735283/scratchpad/oy/';
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1.5});const p=await ctx.newPage();const er=[];p.on('pageerror',e=>er.push(e.stack.slice(0,400)));
await p.goto('http://localhost:8123/');await p.waitForFunction(()=>G.phase==='menu',{timeout:20000});
await p.evaluate(()=>{G.manual=1;reset();startWave(0);G.queue=['c'];G.gapT=1e9;G.coin=0;G.title=null;
 window.put=(ty,x,inj)=>{const e=new Enemy(ty,0);e.x=x;Object.assign(e.inj,inj||{});G.E.push(e);return e};window.run=(s)=>{for(let i=0;i<s*60;i++)tick(1/60)};window.shot=(e,part,dx,dy)=>{e.rig.compute&&e.sync(0);for(let k=0;k<4000;k++){const x=e.x+rnd(-260,200),y=e.y+e.jy-rnd(-20,420),h=e.rig.hit(x,y);if(h&&(h.part===part)&&(!dx||dx(h))){hitEnemy(e,h,{x,y,vx:1300,vy:200});return 1}}return 0}});
const S=async(n,c)=>{await p.evaluate(()=>{layers();layers();render()});await p.screenshot({path:O+n+'.png',clip:c})};
// turli jarohat bilan yurish
console.log(await p.evaluate(()=>{const o=[];const A=[['j',780,'legL'],['c',930,'armR'],['n',1090,'body',h=>h.low],['j',1250,'head',h=>h.x>0&&h.y>-52&&h.y<2],['s',1450,'body'],['j',1640,'legL'],['y',1790,'body']];for(const[t,x,pt,f]of A){const e=put(t,x+60);run(.1);e.max=e.hp=500;o.push(shot(e,pt,f));if(x===1640)o.push(shot(e,'legR'));e.atk=-1}run(1.1);return o.join()}));await S('h1',{x:380,y:300,width:900,height:345});
// yaqin jang
await p.evaluate(()=>{for(const e of G.E)e.x-=0;run(4)});await S('h2',{x:0,y:270,width:900,height:375});
await p.evaluate(()=>{G.E=[];for(const g of G.guards){g.hp=1;hurtGuard(g,50,null)}hurtHero(8,'head');hurtHero(8,'armR',{vx:-1,vy:0});hurtHero(8,'legR');hurtHero(8,'body');put('c',470).atk=.3;put('u',620);const e=put('j',900);e.hp=1;shot(e,'head');const f=put('c',1100);f.hp=1;shot(f,'body');run(.45)});await S('h3',{x:0,y:200,width:900,height:445});
await p.evaluate(()=>{G.E=[];G.hero.hp=80;const B=put('B',760);B.atk=.35;B.cd=0;run(.25)});await S('h4',{x:0,y:200,width:900,height:445});
console.log(er);await b.close()})()
