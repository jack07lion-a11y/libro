"""python3 build.py <film.mp4> <split.mp4> <outdir> : 360p previews, posters, 4 MiB parts, index.html"""
import sys,os,json,shutil,hashlib,subprocess
a,b,out=sys.argv[1:4];D=os.path.dirname(os.path.abspath(__file__));shutil.rmtree(out,ignore_errors=True);os.makedirs(out);F=[]
for k,(src,title,name,ts) in enumerate(((a,'Тўлиқ видео','Kuhshikam_1080p.mp4','11.6'),(b,'CLAY ва RENDER','Kuhshikam_clay_render_1080p.mp4','11.6'))):
    ff=lambda *x:subprocess.run(['ffmpeg','-y','-v','error',*x],check=True)
    ff('-i',src,'-vf','scale=406:720:flags=lanczos','-c:v','libx264','-preset','slow','-crf','25','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{out}/preview{k}.mp4');ff('-ss',ts,'-i',src,'-frames:v','1','-vf','scale=720:-2','-q:v','4',f'{out}/poster{k}.jpg')
    d=open(src,'rb').read();P=[]
    for i,o in enumerate(range(0,len(d),4<<20)):
        p=d[o:o+(4<<20)];n=f'v{k}_{i:02d}.'+('bin' if i else 'mp4');open(f'{out}/{n}','wb').write(p);P.append([n,len(p),hashlib.sha256(p).hexdigest()])
    F.append(dict(key='kuh1-'+hashlib.sha256(d).hexdigest()[:8]+'-',title=title,facts=f'18 секунд, 1080×1920, 24 fps, 15 Mbit, {round(len(d)/1e6)} MB',name=name,preview=f'preview{k}.mp4',poster=f'poster{k}.jpg',parts=P))
open(out+'/index.html','w').write(open(D+'/template.html').read().replace('__FILMS__',json.dumps(F,ensure_ascii=False)));print(sorted(os.listdir(out)))
