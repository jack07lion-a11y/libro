"""python3 build.py [audio] [video] [mux]  (argumentsiz: hammasi) -> out/"""
import sys, os, subprocess
from film import build
import render, music, sound

HERE = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(HERE, 'out'); os.makedirs(O, exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)

if __name__ == '__main__':
    what = sys.argv[1:] or ['audio', 'video', 'mux']
    if 'audio' in what:
        shots = build(); total = sum(s.dur for s in shots)
        music.render(shots, total, f'{O}/music.mid', f'{O}/music.wav')
        sound.build(shots, total, f'{O}/sfx.wav')
        ff('-i', f'{O}/music.wav', '-i', f'{O}/sfx.wav', '-filter_complex',
           f'[0]volume=1.6,atrim=0:{total},apad=whole_dur={total}[m];[1]volume=1.0[s];[m][s]amix=inputs=2:normalize=0,'
           'acompressor=threshold=0.125:ratio=2:attack=20:release=300,loudnorm=I=-15:TP=-1.5:LRA=14,aresample=48000', f'{O}/mix.wav')
    if 'video' in what:
        subprocess.run([sys.executable, f'{HERE}/render.py', 'video', f'{O}/video.mp4'], check=True)
    if 'mux' in what:
        ff('-i', f'{O}/video.mp4', '-i', f'{O}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '224k', '-shortest', '-movflags', '+faststart', f'{O}/oxirgi_yaproq_1080p.mp4')
        ff('-i', f'{O}/oxirgi_yaproq_1080p.mp4', '-vf', 'scale=640:360', '-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-c:a', 'aac', '-b:a', '112k', '-movflags', '+faststart', f'{O}/oxirgi_yaproq_360p.mp4')
