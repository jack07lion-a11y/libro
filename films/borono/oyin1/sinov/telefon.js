const {chromium,devices}=require('playwright');const O='/tmp/claude-0/s/537907735283/scratchpad/oy/';
(async()=>{const b=await chromium.launch();const er=[];
for(const[n,vp]of[['yotiq',{width:844,height:390}],['tik',{width:390,height:844}]]){const c=await b.newContext({viewport:vp,hasTouch:true,isMobile:true,deviceScaleFactor:2});const p=await c.newPage();p.on('pageerror',e=>er.push(e.stack.slice(0,300)));await p.goto('http://localhost:8123/');await p.waitForFunction(()=>G.phase==='menu');
// o'yin nuqtasi -> ekran
const M=(x,y)=>p.evaluate(([x,y])=>{const a=x*view.s+view.ox,b=y*view.s+view.oy;return view.rot?[innerWidth-b,a]:[a,b]},[x,y]);
let[a,d]=await p.evaluate(()=>[G.W/2,540]).then(q=>M(...q));await p.mouse.click(a,d);await p.waitForFunction(()=>G.phase==='play',{timeout:15000});await p.waitForTimeout(1500);
const L=async(pts,up)=>{for(let i=0;i<pts.length;i++){const[x,y]=await M(...pts[i]);await p.mouse.move(x,y,{steps:i?4:1});if(!i)await p.mouse.down()}if(up)await p.mouse.up()};
await L([[700,600],[1000,560]],1);await p.waitForTimeout(500);const t1=await p.evaluate(()=>G.throws);
await L([[700,600],[1000,570],[720,600],[1010,560],[700,600],[1000,580]],1);await p.waitForTimeout(500);const t2=await p.evaluate(()=>G.throws);
await L([[700,640],[1000,520]],0);await p.waitForTimeout(400);await p.screenshot({path:O+n+'.png'});await p.mouse.up();
console.log(n,'bir sidirish:',t1,'uch marta:',t2-t1,await p.evaluate(()=>[SND.ctx.state,Object.keys(SND.buf).length,SFX.length,G.fps|0].join()));await c.close()}console.log(er);await b.close()})()
