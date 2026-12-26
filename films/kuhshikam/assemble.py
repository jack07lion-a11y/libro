"""Assemble frames [0,b) with sound.   assemble.py <b> <out.mp4>     b==432 : checks the loop join too"""
import sys,subprocess,cv2,numpy as np,os,glob
W='/tmp/claude-0/s/480294628634/scratchpad/';b=int(sys.argv[1]);out=sys.argv[2];d=b/24
ps=[subprocess.Popen(['python3','post.py',W+'fr',W+'fc',str(i),'4'],env={**os.environ,'OMP_NUM_THREADS':'1'}) for i in range(4)];assert all(p.wait()==0 for p in ps)
m=[f for f in range(b) if not os.path.exists(W+f'fc/{f:04d}.png')];assert not m,('missing',m[:9])
af=['-af',f'afade=t=out:st={d-.35:.3f}:d=0.35'] if b<432 else []
R='15000k';r=subprocess.run(['ffmpeg','-y','-v','error','-framerate','24','-i',W+'fc/%04d.png','-i',W+'loop.wav','-frames:v',str(b),'-t',str(d),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-profile:v','high','-b:v',R,'-minrate',R,'-maxrate',R,'-bufsize','15000k','-x264-params','nal-hrd=cbr:keyint=48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',*af,'-c:a','aac','-b:a','256k','-movflags','+faststart',out]);assert r.returncode==0
D=[];p=None
for f in list(range(b))+([0] if b==432 else []):
    x=cv2.resize(cv2.imread(W+f'fc/{f:04d}.png',0),(270,480),interpolation=cv2.INTER_AREA).astype(float)
    if p is not None: D.append(np.abs(x-p).mean())
    p=x
D=np.array(D);md=np.median(D);print('diff median',md.round(2),'max',D.max().round(2),'at',int(D.argmax()),'min',D.min().round(2),'spikes',[(int(i),D[i].round(1)) for i in range(1,len(D)-1) if D[i]>2.2*max(D[i-1],D[i+1])],'join',D[-1].round(2) if b==432 else '')
print(subprocess.run(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,width,height,nb_read_frames,bit_rate,duration,r_frame_rate','-of','compact',out],capture_output=True,text=True).stdout);print('decode errors:',repr(subprocess.run(['ffmpeg','-v','error','-i',out,'-f','null','-'],capture_output=True,text=True).stderr),os.path.getsize(out)/1e6,'MB')
