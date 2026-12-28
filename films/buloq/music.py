"""Musiqa: hammasi shu yerda bastalangan, FluidR3 (MIT) cholg'u namunalari bilan chalinadi.
Cholg'ular: nay (flute), chang (dulcimer), torlilar, arfa, fagot, violonchel, doira (perkussiya)."""
import mido, subprocess, random

SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
INST = dict(flute=(0, 73, 96, 70), strings=(1, 48, 70, 64), harp=(2, 46, 78, 40), pizz=(3, 45, 84, 80), chang=(4, 15, 72, 50),
            celesta=(5, 8, 70, 84), bassoon=(6, 70, 86, 56), clar=(7, 71, 82, 76), cello=(8, 42, 90, 48), drum=(9, 0, 74, 64),
            horn=(10, 60, 72, 56), piano=(11, 0, 82, 60), marimba=(12, 12, 80, 72), oboe=(13, 68, 78, 66), timp=(14, 47, 96, 64), bass=(15, 43, 80, 64))
ev = []
R = random.Random(7)
NAMES = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def N(s):
    n = NAMES[s[0]]; i = 1
    while s[i] in '#b': n += 1 if s[i] == '#' else -1; i += 1
    return 12*(int(s[i:])+1)+n
def note(inst, t, d, p, v=80):
    ch = INST[inst][0]; p = N(p) if isinstance(p, str) else p
    t += R.uniform(-.008, .008); v = int(max(1, min(127, v+R.randint(-5, 5))))
    ev.append((max(0, t), 1, ch, p, v)); ev.append((max(0, t)+d, 0, ch, p, 0))
def line(inst, t, beat, s, v=80, leg=.96, tr=0):
    """'D5:1 E5:.5 -:1' ; qaytaradi: tugash vaqti"""
    for tok in s.split():
        p, d = tok.split(':'); d = float(d)*beat
        if p != '-': note(inst, t, d*leg, N(p)+tr, v)
        t += d
    return t
CH = dict(D='D3 F#3 A3 D4', Bm='B2 D3 F#3 B3', G='G2 B2 D3 G3', A='A2 C#3 E3 A3', Em='E3 G3 B3 E4', Dm='D3 F3 A3 D4', Bb='A#2 D3 F3 A#3',
          Gm='G2 A#2 D3 G3', Am='A2 C3 E3 A3', C='C3 E3 G3 C4', F='F2 A2 C3 F3', Asus='A2 D3 E3 A3', Fsm='F#2 A2 C#3 F#3')
def pad(t, dur, ch, v=54, inst='strings'):
    for p in CH[ch].split(): note(inst, t, dur*1.02, N(p)+12, v)
def bass(t, dur, ch, v=60): note('bass', t, dur*.95, N(CH[ch].split()[0])-12 if N(CH[ch].split()[0]) > 40 else N(CH[ch].split()[0]), v)
def arp(inst, t, dur, ch, step, v=58, tr=12, pat=(0, 1, 2, 3, 2, 1)):
    ps = [N(p)+tr for p in CH[ch].split()]; i = 0
    while i*step < dur-1e-3: note(inst, t+i*step, step*2.2, ps[pat[i % len(pat)]], v-(0 if i % len(pat) == 0 else 8)); i += 1
def doira(t, dur, beat, v=60, pat='B.tkB.t.'):
    i = 0
    while i*beat/2 < dur-1e-3:
        c = pat[i % len(pat)]
        if c != '.': note('drum', t+i*beat/2, .2, {'B': 64, 't': 63, 'k': 62, 'r': 54, 's': 70}[c], v+(10 if c == 'B' else -6))
        i += 1

# Bosh mavzu: "Buloq"
THEME_A = 'A4:1 D5:1.5 E5:.5 F#5:2 E5:.5 D5:.5 B4:1 A4:2 -:1'
THEME_B = 'B4:1 D5:1.5 E5:.5 F#5:1 A5:1.5 F#5:.5 E5:1 D5:1 E5:2 -:1'
THEME_END = 'F#5:1 A5:1.5 B5:.5 A5:1 F#5:1 E5:1 F#5:.5 E5:.5 D5:4'

def intro(t, d):
    pad(t, d, 'D', 44); arp('harp', t+.3, d-.6, 'D', .26, 50, 12, (0, 1, 2, 3, 2, 1, 2, 3))
    line('flute', t+1.2, .52, THEME_A, 78); note('celesta', t+1.2, 1.5, 'D6', 50)
def life(t, d):
    b = .46; chs = ['D', 'D', 'G', 'A', 'Bm', 'G', 'A', 'D']; L = 4*b; i = 0
    while i*L < d-.5:
        c = chs[i % 8]; u = t+i*L; dd = min(L, d-i*L)
        arp('pizz', u, dd, c, b/2, 62, 12, (0, 2, 1, 2)); bass(u, b, c, 56); bass(u+2*b, b, c, 48); doira(u, dd, b, 44, 'B.t.B.tt'); i += 1
    line('clar' if int(t) % 2 else 'flute', t+b*.5, b, 'F#5:.5 A5:.5 F#5:1 D5:1 E5:.5 F#5:.5 G5:1 B5:1 A5:2 F#5:.5 E5:.5 D5:1 E5:1 A4:1', 68)
def dance(t, d):
    b = .5; chs = ['D', 'Bm', 'G', 'A']; i = 0
    while i*3*b < d-.4:
        c = chs[i % 4]; u = t+i*3*b; bass(u, b, c, 52)
        for k in (1, 2):
            for p in CH[c].split()[1:]: note('pizz', u+k*b, b*.5, N(p)+12, 50)
        i += 1
    line('flute', t+.3, b, 'F#5:2 A5:1 B5:1.5 A5:.5 F#5:1 G5:2 B5:1 A5:3 F#5:1 E5:1 D5:1', 72)
    arp('harp', t, d-.5, 'D', .25, 36, 24)
def bear(t, d):
    b = .6
    line('bassoon', t+.3, b, 'D3:1 D3:.5 E3:.5 F#3:1 D3:1 G3:1 F#3:.5 E3:.5 A2:2', 84, .8)
    for i in range(int(min(d, 5)/b)): note('bass', t+.3+i*b, .25, 'D2' if i % 2 == 0 else 'A2', 60)
    for k, p in enumerate(('A3', 'B3', 'C#4', 'D4', 'E4', 'F#4')): note('horn', t+2.6+k*.14, .2, p, 66)
    for k, p in enumerate(('F3', 'E3', 'D#3', 'D3')): note('bassoon', t+4.6+k*.32, .34, p, 80)
def mischief(t, d):
    b = .36
    u = t+.2
    while u < t+d-2.4:
        u = line('pizz', u, b, 'D4:1 F4:.5 A4:.5 G#4:1 A4:1 -:.5 C5:.5 A4:1 F4:.5 G4:.5 D4:1 -:1', 78, .7)
        line('clar', u-10*b, b, 'D5:.5 -:.5 E5:.5 F5:.5 -:2 A5:.5 G#5:.5 A5:1 -:2', 60)
    for k in range(int((d-1)/b/2)): note('marimba', t+k*b*2, .2, 'D3' if k % 2 == 0 else 'A2', 58)
    for k, p in enumerate(('A5', 'F5', 'D5', 'A4')): note('clar', t+d-2.0+k*.18, .2, p, 62)
def noble(t, d):
    pad(t, d*.5, 'D', 46); pad(t+d*.5, d*.5, 'G', 46); bass(t, d*.5, 'D', 50); bass(t+d*.5, d*.5, 'G', 50)
    line('horn', t+.6, .7, 'D4:1.5 A4:1.5 G4:.5 F#4:.5 E4:1 D4:3', 66); arp('harp', t+1.5, d-2, 'D', .4, 40)
def proud(t, d):
    b = .5
    for i in range(int(6.0/(b*2))):
        bass(t+i*2*b, b*.6, ('D', 'A')[i % 2], 56)
        for p in CH[('D', 'A')[i % 2]].split()[1:]: note('pizz', t+i*2*b+b, .15, N(p)+12, 52)
    line('oboe', t+.4, b, 'D5:1.5 D5:.5 F#5:1 A5:2 G5:.5 F#5:.5 E5:1 A5:2 D5:1', 74)
    for k, p in enumerate(('D5', 'F#5', 'A5', 'D6', 'F#6')): note('celesta', t+2.1+k*.09, .8, p, 62)
    for k, p in enumerate(('A4', 'G#4', 'G4', 'F#4', 'F4')): note('bassoon', t+d*.37+k*.11, .16, p, 80)
    for p in ('D4', 'F4', 'G#4'): note('strings', t+d*.52, 1.6, p, 72)
    line('bassoon', t+d*.66, .55, 'D3:1 F3:1 E3:1 D3:2', 70)
    pad(t+d*.83, d*.17, 'Dm', 40)
def storm(t, d):
    for k in range(int(d/.11)):
        if k*.11 < 5: note('timp', t+k*.11, .14, 'D2', 34+int(min(k*1.7, 70)))
    pad(t, d*.5, 'Dm', 52); pad(t+d*.3, d*.3, 'Bb', 68); pad(t+d*.62, d*.38, 'Gm', 40)
    line('cello', t, .5, 'D2:2 F2:2 G#2:2 A2:2 D2:6', 90)
    note('timp', t+d*.44, 1.5, 'D2', 127); note('horn', t+d*.44, 1.6, 'D3', 100); note('horn', t+d*.44, 1.6, 'G#3', 90)
def worry(t, d):
    pad(t, d*.5, 'Dm', 34); pad(t+d*.5, d*.5, 'Bb', 34)
    line('oboe', t+2.6, .66, 'A4:2 F4:1 E4:1 D4:2 -:2 D5:1.5 C5:.5 A4:2 A#4:1 A4:3', 62)
    for k in (3.0, 3.6, 4.4): note('pizz', t+k*d/13*1.1, .2, 'D5', 56)
def drought(t, d):
    for c, i in (('Dm', 0), ('Gm', 1), ('Am', 2)):
        pad(t+i*d/3, d/3, c, 38); bass(t+i*d/3, d/3, c, 46)
    line('cello', t+.4, .7, 'D3:2 F3:1 E3:2 C#3:1 D3:3', 70)
    doira(t, d-.3, .8, 30, 'B...B.t.')
def greed(t, d):
    b = .55
    for i in range(int((d-.5)/b)): note('pizz', t+i*b, .2, ['D3', 'A3', 'D#3', 'A3'][i % 4], 58)
    line('bassoon', t+1.0, b, 'D4:1 D#4:1 F4:2 E4:1 D#4:1 D4:2 -:2 A3:1 A#3:1 A3:3', 66)
    line('cello', t+d*.45, .8, 'D4:2 C4:1 A#3:2 A3:3', 72); pad(t+d*.45, d*.5, 'Gm', 30)
def sneak(t, d):
    b = .42
    u = t+.6
    while u < t+d*.45:
        u = line('pizz', u, b, 'D3:1 -:.5 F3:.5 G#3:1 A3:1 -:1 C4:.5 A3:.5 G#3:1 -:1', 68, .55)
    line('clar', t+2.0, b, '-:2 D5:.5 C#5:.5 C5:2 -:4 A4:.5 G#4:.5 G4:2', 46)
    note('timp', t+d*.465, .8, 'D2', 100)
    for p in ('D4', 'F4', 'A4', 'C#5'): note('strings', t+d*.465, 1.3, p, 80)
    pad(t+d*.55, d*.2, 'Dm', 40); pad(t+d*.75, d*.25, 'D', 44); line('horn', t+d*.75, .6, 'A3:1 D4:2 F#4:2', 56)
def heart(t, d):
    """eng muhim sahna: yakka pianino, keyin violonchel, oxirida torlilar"""
    k = d/18.5
    line('piano', t+1.0*k, .78, 'A4:1 D5:2 C#5:1 D5:1 F5:2 E5:1', 56, 1.3)
    for i, c in enumerate(('Dm', 'Bb', 'Gm', 'Asus')):
        arp('piano', t+(1+i*2.6)*k, 2.6*k, c, .65*k, 34, 12, (0, 1, 2, 3))
    line('cello', t+8.6*k, .8, 'D4:2 E4:1 F4:1.5 E4:.5 D4:2', 62)
    pad(t+11.5*k, 2.0*k, 'A', 30)
    pad(t+13.4*k, 5.1*k, 'D', 46); bass(t+13.4*k, 5.1*k, 'D', 46)
    arp('harp', t+13.4*k, 4.6*k, 'D', .24, 46, 12, (0, 1, 2, 3, 2, 3, 2, 1))
    line('flute', t+14.0*k, .6, 'A4:1 D5:1.5 E5:.5 F#5:2 E5:.5 D5:.5 A5:3', 70)
    for j, p in enumerate(('D6', 'F#6', 'A6')): note('celesta', t+14.7*k+j*.16, 1.6, p, 54)
def march(t, d):
    b = .52; chs = ['Bm', 'G', 'D', 'A']; i = 0
    while i*4*b < d-.6:
        c = chs[i % 4]; u = t+i*4*b; dd = min(4*b, d-i*4*b)
        for j in range(int(dd/b)): note('cello', u+j*b, b*.45, N(CH[c].split()[0]), 66)
        pad(u, dd, c, 30); doira(u, dd, b, 40, 'B..kB.t.'); i += 1
    line('flute', t+d*.22, b, 'B4:1 D5:1 F#5:2 E5:1 D5:1 E5:2 F#5:1 A5:3', 70)
def persist(t, d):
    b = .5; chs = ['D', 'G', 'Bm', 'A']; i = 0
    while i*4*b < d-.6:
        c = chs[i % 4]; u = t+i*4*b; dd = min(4*b, d-i*4*b)
        arp('marimba', u, dd, c, b/2, 54, 12, (0, 2, 1, 2)); bass(u, dd, c, 40); i += 1
    line('flute', t+1.6, b, THEME_A, 66); line('clar', t+1.6+11*b, b, 'B4:1 D5:2 E5:1 F#5:3', 58)
def effort(t, d):
    b = .46; chs = ['Bm', 'Bm', 'G', 'A']; i = 0
    while i*4*b < d*.78:
        c = chs[i % 4]; u = t+i*4*b
        for j in range(8): note('cello', u+j*b/2, b*.36, N(CH[c].split()[0])+(12 if j % 2 else 0), 58+i*5)
        doira(u, 4*b, b, 46+i*6, 'B.ttB.tk'); pad(u, 4*b, c, 34+i*6)
        if i: line('horn', u, b, ['D4:2 F#4:2', 'D4:2 G4:2', 'E4:2 A4:2', 'F#4:2 B4:2'][i % 4], 60+i*5)
        i += 1
    for j, p in enumerate(('D4', 'C#4', 'C4', 'B3')): note('bassoon', t+d*.83+j*.34, .36, p, 72)
    pad(t+d*.84, d*.16, 'Dm', 36)
def dig(t, d):
    b = .26
    u = t+.9
    while u < t+d*.5: u = line('pizz', u, b, 'D4:.5 E4:.5 F4:.5 G4:.5 A4:.5 G4:.5 F4:.5 E4:.5', 70, .6)
    for j in range(int(d*.4/b)): note('marimba', t+.9+j*b, .1, ['D5', 'A4', 'F5', 'A4'][j % 4], 46)
    for j, p in enumerate(('A4', 'G4', 'F4', 'E4', 'D4', 'C#4')): note('bassoon', t+d*.6+j*.12, .14, p, 76)
    note('timp', t+d*.62, .8, 'D2', 90); line('clar', t+d*.85, .3, 'F4:1 E4:.5 D4:2', 56)
def sorrow(t, d):
    for i, c in enumerate(('Dm', 'Gm', 'Bb', 'Asus')): pad(t+i*d/4, d/4, c, 34); bass(t+i*d/4, d/4, c, 40)
    line('cello', t+.5, .8, 'A3:2 F3:1 E3:2 D3:2', 72)
    line('flute', t+d*.62, .62, 'A4:1 D5:1.5 E5:.5 F#5:3', 58)
def montage(t, d):
    b = .48; chs = ['D', 'Bm', 'G', 'A']; i = 0
    while i*4*b < d-.8:
        c = chs[i % 4]; u = t+i*4*b; dd = min(4*b, d-i*4*b); g = min(i*6, 30)
        arp('harp', u, dd, c, b/2, 46+g//2, 12, (0, 1, 2, 3, 2, 1, 2, 1))
        if i >= 1: doira(u, dd, b, 32+g, 'B.t.B.tk')
        if i >= 2: pad(u, dd, c, 28+g); bass(u, dd, c, 44+g//2)
        i += 1
    u = line('flute', t+1.9, b, THEME_A, 68); u = line('flute', u, b, THEME_B, 76)
    line('cello', t+1.9+11*b, b*2, 'D4:2 E4:2 F#4:2 G4:2 A4:3', 60)
def ret(t, d):
    k = d/13.1
    pad(t, 3.5*k, 'Bm', 28); line('celesta', t+.6, .7, 'F#5:2 D5:1 B4:3', 52, 1.4)
    for i, c in enumerate(('G', 'D', 'Em', 'A', 'G', 'A')): pad(t+(3.5+i*1.6)*k, 1.6*k, c, 30+i*7); arp('harp', t+(3.5+i*1.6)*k, 1.6*k, c, .26, 42+i*4)
    line('flute', t+3.6*k, .55, THEME_A, 70); line('clar', t+6.2*k, .55, THEME_B, 66)
    line('horn', t+7.4*k, .72, 'D4:1.5 A4:1.5 B4:1 A4:2 F#4:1 A4:3', 76)
    note('timp', t+d-.6, .5, 'A2', 60)
def plan(t, d):
    b = .42
    for i in range(int((d-.3)/b)): note('pizz', t+i*b, .15, ['D4', 'A4', 'F#4', 'A4'][i % 4], 52)
    line('clar', t+1.4, b, 'A4:.5 B4:.5 D5:1 -:1 E5:.5 F#5:.5 A5:2', 68)
    for j, p in enumerate(('D5', 'F#5', 'A5', 'D6')): note('celesta', t+d*.16+j*.07, 1.0, p, 74)
    line('horn', t+d*.52, .55, 'D4:1 E4:1 F#4:1 A4:3', 72); doira(t+d*.45, d*.52, b, 50, 'B.t.B.tk')
def sloth(t, d):
    line('bassoon', t+.6, .82, 'D3:1.5 -:.5 F3:1.5 -:.5 E3:1 C#3:1 D3:2', 70)
    for j, p in enumerate(('D5', 'C5', 'A#4', 'A4', 'G4', 'F4', 'E4', 'D4')): note('celesta', t+d*.22+j*.1, .4, p, 48)
    for j in range(16): note('pizz', t+d*.42+j*.2*(d/14), .15, N('D3')+j, 46+j*2)
    for j in range(int(d*.3/.1)): note('timp', t+d*.68+j*.1, .12, 'A2', 30+j*2)
    pad(t+d*.68, d*.32, 'A', 56); line('horn', t+d*.7, .5, 'A3:2 C#4:2 E4:3', 70)
def climax(t, d):
    k = d/9.6
    note('celesta', t+.9*k, 1.4, 'A6', 72); note('celesta', t+1.2*k, 1.4, 'E6', 60)
    pad(t+1.0*k, 3*k, 'Asus', 28)
    for j in range(int(2.6/.16)): note('pizz', t+4.0*k+j*.16*k, .12, N('A3')+j//2+(j % 2)*3, 50+j*3)
    for p in ('D5', 'F5', 'B5'): note('strings', t+7.6*k, .5, p, 90)
    for j in range(int((d-7.8*k)/.085)): note('timp', t+7.8*k+j*.085, .1, 'A2', 30+j*4)
    pad(t+7.8*k, d-7.8*k, 'A', 78); line('horn', t+8.0*k, .4, 'A3:1 B3:1 C#4:1 E4:2', 90)
def burst(t, d):
    b = .5
    note('timp', t+.3, 2.0, 'D2', 127); note('drum', t+.3, 2.5, 49, 110)
    chs = ['D', 'D', 'G', 'A', 'D', 'G']; i = 0
    while i*4*b < d-1.0:
        c = chs[i % 6]; u = t+.4+i*4*b
        pad(u, 4*b, c, 78); bass(u, 4*b, c, 84); arp('harp', u, 4*b, c, b/4, 64, 24, (0, 1, 2, 3, 2, 1, 2, 3)); doira(u, 4*b, b, 70, 'B.tkB.tt')
        note('timp', u, .6, 'D2' if c == 'D' else ('G2' if c == 'G' else 'A2'), 90); i += 1
    for inst, tr, v in (('horn', -12, 90), ('flute', 12, 92), ('chang', 0, 90)):
        line(inst, t+.9, b, 'A4:1 D5:1.5 E5:.5 F#5:2 E5:.5 D5:.5 E5:1 F#5:1 A5:3 F#5:1 D5:1 E5:1 F#5:4', v, .96, tr)
def bloom(t, d):
    k = d/10.4
    pad(t, 3.2*k, 'G', 34); arp('harp', t+.6, 3.0*k, 'G', .3, 46, 24)
    pad(t+3.2*k, 3.4*k, 'D', 46); arp('chang', t+3.2*k, 3.4*k, 'D', .24, 48, 12)
    pad(t+6.6*k, 1.7*k, 'G', 56); pad(t+8.3*k, d-8.3*k, 'A', 56)
    line('flute', t+1.4*k, .5, THEME_B, 72); line('oboe', t+6.8*k, .5, 'B4:1 D5:1 G5:2 E5:1 A5:3', 66)
    for j, p in enumerate(('D5', 'F#5', 'A5', 'D6', 'F#6', 'A6')): note('celesta', t+6.3*k+j*.1, 1.2, p, 58)
def mercy(t, d):
    k = d/20
    for i, c in enumerate(('Dm', 'Bb', 'Gm', 'Asus')): arp('piano', t+(.5+i*2.4)*k, 2.4*k, c, .6*k, 36, 12, (0, 1, 2, 3))
    line('cello', t+1.6*k, .85, 'A3:2 D4:1 F4:2 E4:1 D4:2', 66)
    pad(t+10*k, 4.4*k, 'Bm', 30); line('piano', t+10.2*k, .62, 'F#4:1 B4:2 A4:1 B4:1 D5:2 C#5:2', 56, 1.3)
    pad(t+14.4*k, 1.6*k, 'A', 40)
    for i, c in enumerate(('D', 'G', 'D')): pad(t+(16+i*1.34)*k, 1.34*k, c, 58+i*8); arp('harp', t+(16+i*1.34)*k, 1.34*k, c, .2, 56, 24)
    line('flute', t+14.6*k, .52, THEME_A, 78); line('horn', t+16*k, .55, 'D4:2 G4:2 F#4:3', 72)
    for j, p in enumerate(('D5', 'F#5', 'A5', 'D6')): note('celesta', t+16.1*k+j*.12, 1.4, p, 68)
def finale(t, d):
    b = .62; chs = ['D', 'G', 'D', 'A', 'Bm', 'G']; i = 0
    while i*3*b < d-.5:
        c = chs[i % 6]; u = t+i*3*b; dd = min(3*b, d-i*3*b)
        pad(u, dd, c, 38+min(i*5, 30)); bass(u, dd, c, 50); arp('harp', u, dd, c, b/2, 50, 12, (0, 1, 2, 3, 2, 1)); i += 1
    u = line('flute', t+.8, b*.92, THEME_A, 76); u = line('chang', u, b*.92, 'B4:1 D5:1.5 E5:.5 F#5:1 A5:2', 70); line('flute', u, b*.92, THEME_END, 82)
def end(t, d):
    pad(t, 4.2, 'G', 34); pad(t+4.2, d-4.2, 'D', 38); bass(t+4.2, d-4.2, 'D', 44)
    line('piano', t+1.0, .72, 'A4:1 D5:1.5 E5:.5 F#5:2 E5:1 D5:4', 54, 1.35)
    note('celesta', t+5.0, 3, 'D6', 52); note('celesta', t+5.2, 3, 'A6', 40)

GEN = dict(intro=intro, life=life, dance=dance, bear=bear, mischief=mischief, noble=noble, proud=proud, storm=storm, worry=worry, drought=drought,
           greed=greed, sneak=sneak, heart=heart, march=march, persist=persist, effort=effort, dig=dig, sorrow=sorrow, montage=montage,
           **{'return': ret}, plan=plan, sloth=sloth, climax=climax, burst=burst, bloom=bloom, mercy=mercy, finale=finale, end=end)

def render(shots, total, out_mid, out_wav):
    ev.clear()
    for s in shots: GEN[s.music](s.start, s.len)
    mf = mido.MidiFile(ticks_per_beat=500); tr = mido.MidiTrack(); mf.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=500000, time=0))   # 1000 tik = 1 soniya
    for name, (ch, prog, vol, pan) in INST.items():
        if ch != 9: tr.append(mido.Message('program_change', channel=ch, program=prog, time=0))
        for cc, v in ((7, vol), (10, pan), (91, 62 if ch != 9 else 30)): tr.append(mido.Message('control_change', channel=ch, control=cc, value=v, time=0))
    last = 0
    for t, on, ch, p, v in sorted(ev, key=lambda e: (e[0], e[1])):
        tick = int(t*1000)
        tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=p, velocity=v, time=max(0, tick-last))); last = max(last, tick)
    tr.append(mido.Message('note_off', channel=0, note=0, velocity=0, time=int((total+2)*1000)-last))
    mf.save(out_mid)
    subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.55', '-o', 'synth.reverb.room-size=0.7', '-o', 'synth.reverb.level=0.5', '-F', out_wav, '-r', '44100', SF, out_mid], check=True, stdout=subprocess.DEVNULL)
