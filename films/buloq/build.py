"""Hammasini yig'ish:  python3 build.py audio | video | mux  (chiqish: out/)"""
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
import film, music, sound
S = film.build(); total = sum(s.len for s in S)
def ff(*a): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *a], check=True)
steps = sys.argv[1:] or ['audio', 'video', 'mux']
if 'audio' in steps:
    music.render(S, total, f'{OUT}/music.mid', f'{OUT}/music.wav')
    sound.build(S, total, f'{OUT}/sfx.wav')
    # musiqa tovushlarni bosib ketmasin; oxirida umumiy balandlik me'yorga keltiriladi
    ff('-i', f'{OUT}/music.wav', '-i', f'{OUT}/sfx.wav', '-filter_complex',
       f'[0:a]volume=1.75[m];[1:a]volume=0.9[s];[m][s]amix=inputs=2:normalize=0,atrim=0:{total},afade=t=out:st={total-2.5}:d=2.5,'
       'acompressor=threshold=-18dB:ratio=2:attack=20:release=250,loudnorm=I=-15:TP=-1.5:LRA=14', '-ar', '48000', f'{OUT}/mix.wav')
    print('audio tayyor', round(total, 2))
if 'video' in steps:
    subprocess.run([sys.executable, f'{HERE}/render.py', 'video', f'{OUT}/video.mp4'], check=True, cwd=HERE)
if 'mux' in steps:
    ff('-i', f'{OUT}/video.mp4', '-i', f'{OUT}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', f'{OUT}/buloq_1080p.mp4')
    ff('-i', f'{OUT}/buloq_1080p.mp4', '-vf', 'scale=640:360:flags=lanczos', '-c:v', 'libx264', '-crf', '24', '-preset', 'medium', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', f'{OUT}/buloq_360p.mp4')
    print('film tayyor')
