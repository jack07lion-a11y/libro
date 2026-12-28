"""Musiqa: shu yerda bastalangan bitta mavzu (vals), MuseScore General namunalari (royal, violonchel, torlilar, arfa)."""
import mido, subprocess, random
SF = '/usr/share/sounds/sf3/MuseScore_General.sf3'
# nom: (kanal, dastur, ovoz, pan)
INST = dict(piano=(0, 0, 96, 60), cello=(1, 42, 104, 50), strings=(2, 49, 74, 70), harp=(3, 46, 76, 44), flute=(4, 73, 80, 80),
            box=(5, 10, 112, 84), trem=(6, 44, 76, 64), timp=(7, 47, 92, 60), bass=(8, 43, 78, 64), violin=(10, 40, 82, 76), pizz=(11, 45, 70, 74))
R = random.Random(3)
NM = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def N(s):
    n = NM[s[0]]; i = 1
    while s[i] in '#b': n += 1 if s[i] == '#' else -1; i += 1
    return 12 * (int(s[i:]) + 1) + n
CH = dict(Am='A2 E3 A3 C4', F='F2 C3 F3 A3', Dm='D3 A3 D4 F4', E='E2 B2 E3 G#3', G='G2 D3 G3 B3', C='C3 G3 C4 E4', Em='E2 B2 E3 G3', Fm='F2 C3 F3 G#3')
# mavzu (3/4): har guruh bitta takt
MINOR = [('Am', 'E5:2 A5:1'), ('F', 'G5:1.5 F5:.5 E5:1'), ('Dm', 'D5:2 F5:1'), ('E', 'E5:3'), ('Am', 'C5:2 E5:1'), ('F', 'D5:1.5 C5:.5 A4:1'), ('E', 'B4:2 G#4:1'), ('Am', 'A4:3')]
MAJOR = [('C', 'E5:2 A5:1'), ('G', 'G5:1.5 F5:.5 D5:1'), ('Am', 'C5:2 E5:1'), ('F', 'A5:3'), ('C', 'G5:2 E5:1'), ('F', 'F5:1.5 E5:.5 D5:1'), ('G', 'E5:1 D5:2'), ('C', 'C5:3')]
ev = []

def note(inst, t, d, p, v=70):
    ch = INST[inst][0]; p = N(p) if isinstance(p, str) else p
    t = max(0, t + R.uniform(-.012, .012)); v = int(max(1, min(127, v + R.randint(-5, 5))))
    ev.append((t, 1, ch, p, v)); ev.append((t + d, 0, ch, p, 0))

def mel(inst, t, beat, s, v, tr=0, leg=1.02, end=1e9):
    for tok in s.split():
        p, d = tok.split(':'); d = float(d) * beat
        if t < end - .15 and p != '-': note(inst, t, min(d * leg, end - t + .4), N(p) + tr, v)
        t += d

def theme(t0, t1, bars, beat, lead=None, lv=70, ltr=0, lh=None, hv=42, pad=None, pv=40, bassv=0, offset=0, second=None, sv=50, swell=0):
    """t0..t1 oralig'ini mavzu taktlari bilan to'ldiradi"""
    t = t0; i = offset
    while t < t1 - beat * 1.2:
        c, m = bars[i % len(bars)]
        ps = [N(p) for p in CH[c].split()]
        u = (t - t0) / max(t1 - t0, 1); sw = int(swell * u)
        bar = beat * 3
        dd = min(bar, t1 - t + .5)
        if lead: mel(lead, t, beat, m, lv + sw, ltr, end=t1)
        if second: mel(second, t, beat, m, sv + sw, ltr - 12, end=t1)
        if lh == 'waltz':
            note('piano', t, beat * 1.4, ps[0] + 12, hv + 8 + sw)
            for k in (1, 2):
                if t + k * beat < t1:
                    for p in ps[1:]: note('piano', t + k * beat, beat * .8, p, hv - 6 + sw)
        elif lh == 'arp':
            seq = [ps[0], ps[1], ps[2], ps[3], ps[2], ps[1]]
            for k, p in enumerate(seq):
                if t + k * beat / 2 < t1: note('piano', t + k * beat / 2, beat * 1.6, p, hv + sw - (0 if k == 0 else 8))
        elif lh == 'harp':
            seq = [ps[0], ps[1], ps[2], ps[3], ps[1] + 12, ps[2] + 12]
            for k, p in enumerate(seq):
                if t + k * beat / 2 < t1: note('harp', t + k * beat / 2, beat * 2, p, hv + 8 + sw)
        if pad:
            for p in ps[1:]: note(pad, t, dd * 1.03, p, pv + sw)
        if bassv: note('bass', t, dd, ps[0], bassv + sw)
        t += bar; i += 1

def storm(t0, t1):
    t = t0; k = 0
    chords = ['Am', 'Am', 'F', 'F', 'Dm', 'Dm', 'E', 'E']
    while t < t1 - .5:
        c = chords[k % 8]; ps = [N(p) for p in CH[c].split()]
        u = (t - t0) / (t1 - t0); v = int(38 + 44 * min(1, u * 1.5))
        d = min(2.0, t1 - t + .3)
        for p in ps[1:]: note('trem', t, d, p + 12, v)
        note('bass', t, d, ps[0] - 0, v + 6)
        for j in range(8):
            if t + j * .25 < t1: note('piano', t + j * .25, .3, ps[[0, 1, 2, 1, 3, 1, 2, 1][j]], v - 14 + (8 if j % 4 == 0 else 0))
        if k % 2 == 0: note('timp', t, .8, 'A2' if c == 'Am' else 'E2', v - 4)
        t += 2.0; k += 1

def render(shots, total, mid, wav):
    ev.clear()
    S = {s.name: (s.start, s.start + s.dur) for s in shots}
    a, b = S['title']; theme(a + .8, b + .2, MINOR, .62, lead='piano', lv=66, lh='arp', hv=34, pad='strings', pv=26)
    a, b = S['home']; theme(a + .2, b, MAJOR, .46, lead='flute', lv=66, lh='waltz', hv=44)
    a, b = S['blank']; theme(a + .8, b, MINOR, .80, lead='cello', lv=68, pad='strings', pv=24)
    a, b = S['rain']; theme(a + .3, b, MINOR, .54, lh='arp', hv=44, pad='strings', pv=30, offset=4); theme(a + 6.8, b, MINOR[4:], .80, lead='cello', lv=60)
    a, b = S['doctor']; theme(a + 1.0, b, MINOR, .86, lead='piano', lv=62, pad='strings', pv=36, bassv=36)
    a, _ = S['count']; _, b = S['notebook']; theme(a + .6, b - .2, MINOR, .66, lead='box', lv=88, ltr=12, pad='strings', pv=38, lh='arp', hv=30)
    for t in (S['count'][0] + 3.0, S['count'][0] + 7.0):
        for k, p in enumerate(('E6', 'C6', 'A5', 'E5')): note('harp', t + k * .22, 1.2, p, 66 - k * 6)
    a, b = S['soup']; theme(a + .4, b, MINOR, .72, lead='cello', lv=54, lh='arp', hv=30, offset=2)
    a, b = S['ask']; theme(a + .8, a + 12, MINOR, .82, lead='cello', lv=56, pad='strings', pv=22); theme(a + 12.2, b, MINOR, .66, lead='violin', lv=54, lh='arp', hv=38, pad='strings', pv=34, bassv=34, swell=28)
    a, _ = S['storm_room']; _, b = S['paint']; q = S['paint'][0]
    storm(a + .2, q + 7.0)
    theme(q + 7.4, q + 17.8, MINOR, .82, lead='cello', lv=72, pad='trem', pv=30)
    theme(q + 18.0, q + 28.6, MAJOR, .62, lead='violin', lv=62, second='cello', sv=62, lh='harp', hv=44, pad='strings', pv=36, swell=26)
    storm(q + 28.8, q + 31.0)
    for p in ('A2', 'E3', 'A3', 'C4'): note('strings', q + 31.0, 3.4, p, 46)
    a, b = S['dawn']; theme(a + .8, a + 9.6, MINOR, .80, lead='piano', lv=40); theme(a + 9.9, b, MAJOR, .66, lead='flute', lv=64, lh='harp', hv=40, pad='strings', pv=34)
    a, b = S['live']; theme(a + .3, b, MAJOR, .52, lead='violin', lv=56, lh='waltz', hv=40, pad='strings', pv=30, swell=18)
    a, b = S['news']; theme(a + .3, a + 8.0, MAJOR, .50, lead='flute', lv=54, lh='waltz', hv=36, offset=4); theme(a + 9.6, b, MINOR, .92, lead='cello', lv=60, pad='strings', pv=18)
    a, b = S['truth']; theme(a + .6, a + 10.6, MINOR, .70, lead='piano', lv=46, pad='strings', pv=22)
    theme(a + 11.2, b, MAJOR, .66, lead='violin', lv=66, second='cello', sv=68, lh='harp', hv=48, pad='strings', pv=46, bassv=46, swell=24)
    a, b = S['studio']; theme(a + .8, b, MINOR, .84, lead='piano', lv=56, lh='arp', hv=26)
    a, b = S['end']; theme(a + .6, b - 3.2, MAJOR, .60, lead='piano', lv=66, second='cello', sv=54, lh='arp', hv=40, pad='strings', pv=36, bassv=34)
    for p, v in (('C3', 52), ('G3', 46), ('C4', 46), ('E4', 46), ('C5', 56)): note('strings' if v < 50 else 'piano', b - 3.2, 3.0, p, v)

    mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr)
    for ch, prog, vol, pan in INST.values():
        tr.append(mido.Message('program_change', channel=ch, program=prog, time=0))
        for cc, val in ((7, vol), (10, pan), (91, 62)): tr.append(mido.Message('control_change', channel=ch, control=cc, value=val, time=0))
    last = 0
    for t, on, ch, p, v in sorted(ev, key=lambda e: (e[0], e[1])):
        tick = int(t * 960)
        tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=p, velocity=v, time=max(0, tick - last))); last = max(tick, last)
    mf.save(mid)
    subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', '48000', '-o', 'synth.reverb.room-size=0.7', '-o', 'synth.reverb.level=0.8', '-F', wav, SF, mid], check=True)
