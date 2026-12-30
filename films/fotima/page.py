"""python3 page.py papka -> page/ (index.html + bo'laklar), src/page/template.html asosida"""
import os,sys,json,shutil,hashlib,subprocess
D=os.path.dirname(os.path.abspath(__file__));src=sys.argv[1];out=f'{src}/page';shutil.rmtree(out,ignore_errors=True);os.makedirs(out)
full=f'{src}/Professor_Fotima.mp4';d=open(full,'rb').read();P=[]
for i,o in enumerate(range(0,len(d),4<<20)):
    p=d[o:o+(4<<20)];n=f'p{i:02d}.'+('bin' if i else 'mp4');open(f'{out}/{n}','wb').write(p);P.append([n,len(p),hashlib.sha256(p).hexdigest()])
subprocess.run(['ffmpeg','-v','error','-y','-i',full,'-vf','scale=360:640','-c:v','libx264','-crf','27','-preset','medium','-c:a','aac','-b:a','112k','-movflags','+faststart',f'{out}/preview_360.mp4'],check=True)
shutil.copy(f'{src}/cover.jpg',f'{out}/poster.jpg');h=open(f'{D}/../../src/page/template.html').read()
def rep(a,b):
    global h;assert a in h,a;h=h.replace(a,b)
rep('<title>Amir Temur</title>','<title>Professor Fotima</title>')
a=h.index('<meta name="claude:search"');b=h.index('\n',a);h=h[:a]+'<meta name="claude:search" content="Professor Fotima, a vertical 2D cartoon in Uzbek about a kind father and his daughter. Small preview plays at once; one button downloads the original with 0 to 100 percent progress.">'+h[b:]
rep('<h1>Amir Temur</h1>','<h1>Professor Fotima va uning mehribon otasi</h1>')
rep('Chumoli rivoyati. ','');rep('2560×1440','1080×1920')
rep('aspect-ratio:16/9','aspect-ratio:9/16');rep('temur-film','fotima-film')
rep('__PARTS__',json.dumps(P));rep('__KEY__','fot1-'+hashlib.sha256(d).hexdigest()[:8]);rep('__FILE__','Professor_Fotima.mp4');rep('__MB__',str(round(len(d)/1e6)))
open(f'{out}/index.html','w').write(h);print(len(P),'parts',len(d))
