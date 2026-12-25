"""Cut the character takes into lines, thicken them, and build the listening files.  python3 voices.py
Takes: ElevenLabs eleven_v4, flow s7h966yf9PLvMPWrSMSL (word timings can be re-read there). Timur: Farruh, captain: Baxodir, soldier: Abdulloh."""
import subprocess as sp, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# id, take, start, end   (word timings from the generator, checked against silences)
L = [('s09_navkar', 'navkar', .05, 2.8), ('s11_sardor', 'sardor', .05, 6.15), ('s14_temur', 'temur_yosh', 0, 4.3), ('s15_temur', 'temur_yosh', 5.10, 9.1), ('s16_temur', 'temur_yosh', 10.25, 15.6), ('s17_temur', 'temur_yosh', 16.15, 17.95),
     ('s20_temur', 'temur_yosh', 18.45, 22.8), ('s21_temur', 'temur_yosh', 23.25, 27.4), ('s22_sardor', 'sardor', 7.2, 10.72), ('s23_temur', 'temur_yosh', 27.72, 30.42), ('s24_temur', 'temur_yosh', 30.80, 33.5),
     ('s26_temur_qari', 'temur_qari', .1, 4.4), ('s27_temur_qari', 'temur_qari', 5.25, 9.1), ('s29_temur_qari', 'temur_qari', 11.27, 13.5)]
# pitch (voice body moves with it), low shelf dB, presence dB
V = dict(temur_yosh=(.90, 5, 1.5), temur_qari=(.87, 6, 1.), sardor=(.84, 4, 1.), navkar=(.93, 1, 0))
def ff(*a): sp.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
os.makedirs('lines', exist_ok=True); os.makedirs('listen', exist_ok=True)
for n, t, a, b in L:
    p, lo, pr = V[t]; d = b - a; p = {'s23_temur': .82, 's21_temur': .85}.get(n, p)        # the two loudest lines sit too high otherwise
    ff('-ss', str(a), '-t', str(d), '-i', f'raw/{t}.mp3', '-af', f'aresample=48000,rubberband=pitch={p}:formant=shifted:pitchq=quality,highpass=f=45,bass=g={lo}:f=140:w=.7,equalizer=f=2800:t=q:w=1:g={pr},acompressor=threshold=-20dB:ratio=3:attack=8:release=140:makeup=2,afade=t=in:d=0.02,areverse,afade=t=in:d=0.08,areverse,loudnorm=I=-18:TP=-2:LRA=11', '-ar', '48000', '-ac', '1', f'lines/{n}.wav')
def join(out, names, gap=1.2):
    ff(*sum((['-i', f'lines/{n}.wav'] for n in names), []), '-filter_complex', ''.join(f'[{i}]apad=pad_dur={gap}[a{i}];' for i in range(len(names))) + ''.join(f'[a{i}]' for i in range(len(names))) + f'concat=n={len(names)}:v=0:a=1', '-b:a', '192k', f'listen/{out}.mp3')
ids = [l[0] for l in L]
join('0_hammasi_ketma_ket', ids); join('1_temur_yosh', [i for i in ids if i.endswith('temur')]); join('2_temur_qari', [i for i in ids if 'qari' in i]); join('3_sardor', [i for i in ids if 'sardor' in i]); join('4_navkar', [i for i in ids if 'navkar' in i])
