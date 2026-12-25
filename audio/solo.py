"""Every natural sound on its own, one after another, for listening.   python3 solo.py"""
import subprocess as sp, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
o = "rain wind thunder_near thunder_far gallop cavalry hoof_splash horse_breath neigh torch harness cloak soldiers kneel ruin breath heart grip ant sand grain fall steps stand draw clash fires horse_walk banners host".split()
t = 0
for k, n in enumerate(o):
    d = float(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'sfx/{n}.mp3'], capture_output=True, text=True).stdout); print(f'{k + 1}:{n}={int(t // 60)}:{int(t % 60):02d}', end=' '); t += min(d, 5) + .8
f = ''.join(f'[{k}]aresample=48000,aformat=channel_layouts=stereo,atrim=0:5,loudnorm=I=-20:TP=-2,aresample=48000,apad=pad_dur=0.8[a{k}];' for k in range(len(o))) + ''.join(f'[a{k}]' for k in range(len(o))) + f'concat=n={len(o)}:v=0:a=1'
sp.run(['ffmpeg', '-v', 'error', '-y', *sum((['-i', f'sfx/{n}.mp3'] for n in o), []), '-filter_complex', f, '-b:a', '192k', 'listen/7_har_tovush_alohida.mp3'], check=True)
