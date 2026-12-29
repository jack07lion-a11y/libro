"""tekin so'z vaqtlari: espeak bilan o'qilgan matnni haqiqiy ovozga DTW orqali moslaydi.
python3 align.py matn.txt voice.mp3 subs.json"""
import sys, re, json, subprocess, tempfile, os, numpy as np, librosa
SR = 16000; HOP = 160
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').copy()
RU = str.maketrans({'ӣ': 'и', 'ӯ': 'у', 'қ': 'к', 'ғ': 'г', 'ҳ': 'х', 'ҷ': 'ж'})
def say(w, d):
    f = d+'/w.wav'; subprocess.run(['espeak-ng', '-v', 'ru', '-s', '145', '-w', f, re.sub(r'[«»".,:?!]', '', w.lower().translate(RU)) or 'а'], check=True)
    a = load(f); nz = np.where(np.abs(a) > .02*np.abs(a).max())[0]; return a[nz[0]:nz[-1]+1]
def feat(a):
    m = librosa.feature.mfcc(y=a, sr=SR, n_mfcc=14, hop_length=HOP, n_fft=400)[1:]; return (m-m.mean(1, keepdims=True))/(m.std(1, keepdims=True)+1e-6)
words = open(sys.argv[1]).read().split(); real = load(sys.argv[2])
with tempfile.TemporaryDirectory() as d:
    syn = []; spans = []; n = 0
    for w in words:
        a = say(w, d); spans.append((n, n+len(a))); n += len(a); syn.append(a)
        g = int(SR*(.45 if w[-1] in '.?!' else .2 if w[-1] in ',:' else .04)); syn.append(np.zeros(g, 'f4')); n += g
syn = np.concatenate(syn)
A, B = feat(syn+1e-4*np.random.default_rng(0).standard_normal(len(syn)).astype('f4')), feat(real)
_, wp = librosa.sequence.dtw(A, B, metric='cosine', step_sizes_sigma=np.array([[1, 1], [1, 2], [2, 1]]), global_constraints=True, band_rad=.12)
wp = wp[::-1]
def m(s): return float(np.interp(s/HOP, wp[:, 0], wp[:, 1]))*HOP/SR
# jimjitliklarga yopishtirish
env = np.convolve(np.abs(real), np.ones(320)/320, 'same'); voiced = env > .015*env.max()/.5
def snap0(t):
    i = int(t*SR)
    if not voiced[min(i, len(voiced)-1)]:
        j = i
        while j < len(voiced)-1 and not voiced[j]: j += 1
        if j-i < SR*.5: return j/SR
    return t
out = []
for w, (a, b) in zip(words, spans):
    t0 = snap0(m(a)); t1 = max(t0+.08, m(b)); out.append([w, round(t0, 3), round(t1, 3)])
for i in range(len(out)-1): out[i][2] = min(out[i][2], out[i+1][1])
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False); print(len(out), 'so\'z, oxiri', out[-1][2], 'ovoz', len(real)/SR)
