const {chromium}=require('playwright'),fs=require('fs');const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:360,height:640},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/page.html');const n=await p.evaluate(()=>S.length);fs.mkdirSync('story/k',{recursive:true});const t0=Date.now();
for(let i=0;i<n;i++){if(only&&!only.includes(i+1))continue;await p.evaluate(i=>frame(i,S[i].k),i);await p.screenshot({path:`story/k/${String(i+1).padStart(2,'0')}.png`})}
console.log(n,'ms/kadr',(Date.now()-t0)/(only?only.length:n));
if(!only||process.argv[3]){await p.setViewportSize({width:1240,height:1200});await p.evaluate(()=>show(chars(),1240,1200));await p.screenshot({path:'story/personajlar.png'})}
const m=await p.evaluate(()=>({T:TOTAL,S:S.map(({f,...q})=>q)}));fs.writeFileSync('story/meta.json',JSON.stringify(m,null,1));await b.close()})()
