// node film/render.js bg | still f1 f2 .. | run k n (k-oqim, n ta) | sheet
const {chromium}=require('playwright'),fs=require('fs'),D=__dirname,[,,m,...A]=process.argv,O=process.env.OUT||'/tmp/kadr';
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:m=='bg'?1.2:1});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',c=>c.type()=='error'&&er.push(c.text()));
await p.goto('file://'+D+'/../film.html');await p.evaluate(()=>document.fonts.load('20px Lil','aʻ‘'));
if(m=='bg'){fs.mkdirSync(D+'/bg',{recursive:true});const ks=A.length?A:await p.evaluate(()=>Object.keys(BG));for(const k of ks){await p.evaluate(k=>show(BG[k]()),k);await p.screenshot({path:D+`/bg/${k}.jpg`,quality:93,type:'jpeg'})}console.log(ks.length,'fon')}
else{fs.mkdirSync(O,{recursive:true});const NF=await p.evaluate(()=>NF);let L;if(m=='still')L=A.map(Number);else{const[k,n]=A.map(Number);L=[];const B=40;for(let c=k;c*B<NF;c+=n)for(let f=c*B;f<Math.min(NF,(c+1)*B);f++)L.push(f)}
for(const f of L){const q=`${O}/${String(f).padStart(5,'0')}.jpg`;if(m=='run'&&fs.existsSync(q)&&fs.statSync(q).size>9e3)continue;try{await p.evaluate(f=>show(frame(f)),f);await p.screenshot({path:q+'.t',quality:95,type:'jpeg'});fs.renameSync(q+'.t',q)}catch(e){er.push(f+': '+e.message.split('\n')[0]);if(m=='run')throw e}}}
const bad=await p.evaluate(()=>window.bad||0);if(er.length||bad)console.log('XATO',bad,[...new Set(er)].slice(0,12));await b.close()})()
