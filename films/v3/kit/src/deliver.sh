# deliver.sh film Name "Sarlavha" : poster, sahifa, ovoz balandligi
set -e
(cd films/$1 && bash render.sh >/dev/null && python3 film.py mix 2>&1 | grep yakun && python3 cover.py >/dev/null 2>&1) && bash src/finish2d.sh $1 $2 >/dev/null 2>&1
F=films/$1; ffmpeg -v error -y -ss 1.5 -i $F/out/prev360.mp4 -frames:v 1 -vf scale=720:1280 $F/out/poster.jpg
cp $F/podpis.txt $F/out/ 2>/dev/null || true
python3 src/page2d/build.py $1 $2 "$3" "$3" "$1" ${1}_v2
ls $F/out/site | tr '\n' ' '
python3 - $F <<'PY'
import sys, numpy as np; from scipy.io import wavfile; from scipy.signal import butter, sosfilt
sr, a = wavfile.read(sys.argv[1]+'/audio/mix.wav'); a = a.astype(float)/32768; a = a.mean(1) if a.ndim > 1 else a
h = sosfilt(butter(4, 250, 'hp', fs=sr, output='sos'), a); d = [20*np.log10(np.sqrt((h[i*sr:(i+2)*sr]**2).mean())+1e-9) for i in range(0, int(len(a)/sr)-1, 2)]
print('\ntelefon dB (2s):', [int(x) for x in d])
PY
