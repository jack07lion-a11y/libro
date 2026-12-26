"""Join split frames with sound, 15 Mbit CBR.   splitenc.py <splitdir> <out.mp4>"""
import sys,subprocess
W='/tmp/claude-0/s/480294628634/scratchpad/';R='15000k'
subprocess.run(['ffmpeg','-y','-v','error','-framerate','24','-i',sys.argv[1]+'/%04d.png','-i',W+'loop.wav','-frames:v','432','-t','18','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-profile:v','high','-b:v',R,'-minrate',R,'-maxrate',R,'-bufsize',R,'-x264-params','nal-hrd=cbr:keyint=48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',sys.argv[2]],check=True)
