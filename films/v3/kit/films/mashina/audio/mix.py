import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/..'); sys.path.insert(0, D+'/../../../src')
from reelmix import Mix
import film as F
from film import ST, SENT, wt, BOOM1, BOOM2, END, T
M = Mix(D, T, END, [(F.G1, F.HOOK), (F.G2, F.END_SIM)]); p = M.put; S = ST
# huk: yaqin portlash
p('boom1', BOOM1+.02, 1.0, big=True, hit=True); p('wind', BOOM1+.3, .35, dur=5.0, fin=.5, hit=False)
# qopqoq: kalit, tortish, uzilish
p('wrench', S[1]+.1, .5, hit=False); [p('shell', S[1]+.5+.2*i, .22, 1.2) for i in range(4)]; p('rip', S[1]+1.15, .65, hit=False); p('hammer', S[1]+1.75, .5); p('whoosh', S[2]-.35, .5, .8)
p('whoosh', S[2], .3); p('whoosh', S[3]+.3, .35, .7); p('tag', wt(3, 3), .3)
# proton va neytron
half = (S[5]-S[4])/2
for t0 in (S[4]+.15, S[4]+half*.9): p('tweez', t0+.15, .65, hit=False); p('tag', t0+1.0, .3, 1.3)
p('slow', S[5], .25, dur=S[6]-S[5], hit=False); p('tag', S[5]+.4, .3)
p('tweez', S[6]+.1, .5, hit=False); p('whoosh', S[6]+.75, .55, 1.3, hit=False); p('hammer', S[7]-.12, .6, .7)
sp_t = max(1.1, wt(7, 2)-S[7]-.05); p('split', S[7]+sp_t-.8, .8, hit=False); p('boom2', S[7]+sp_t, .22, 1.6)
p('tag', S[8]+.35, .35); p('tag', S[8]+.85, .35, 1.3); p('whoosh', S[9], .4, .6); p('split', S[9]+.1, .3, .7, hit=False)
for i in range(3): p('tag', S[10]+.3+.12*i+.05, .35, 1+.15*i); p('whoosh', S[10]+.3+.12*i, .25, 1.4)
for i in range(3): h = S[11]+(S[12]-S[11])*.5+.1*i; p('split', h-.75, .35, 1.3+.15*i, hit=False); p('hammer', h, .3, 1.2+.2*i)
for i, w in enumerate(range(len(SENT[12]))): p('tag', wt(12, w), .5, .85+.13*i); p('hammer', wt(12, w), .2, 1.4+.1*i)
p('split', S[13]+.3, .45, 1.2, hit=False); [p('tag', S[13]+.5+.14*i, .18, 1.3+.08*i) for i in range(12)]
for i in range(9): p('whoosh', S[14]+.15+i*.33, .14, 1.7)
for i in range(16): p('tag', S[15]+.2+i*.14, .14, 1.0+.05*i)
p('lift' if 'lift' in M.S else 'load', S[16]+.2, .4); p('lamp', S[16]+(S[17]-S[16])*.6, .5)
d17 = S[18]-S[17]; p('whoosh', S[17], .35, .8); p('whoosh', S[17]+d17*.36+.45, .5, .7, hit=False); p('boom2', S[17]+d17*.36+.95, .3, 1.5)
[p('tag', S[18]+i*.18, .18, 2.0) for i in range(int((S[19]-S[18])/.18))]; p('spin', S[18]+.1, .2, 1.5, hit=False)
for i, j in enumerate((0, 1, 4)): p('whoosh', wt(19, j)-.1, .45, 1-.15*i)
p('wind', wt(19, 1), .25, dur=1.6, fin=.3, hit=False); p('tweez', wt(19, 4), .2, 2.0, hit=False)
p('slow', S[20], .45, dur=S[21]-S[20], hit=False); p('tweez', S[21]+.1, .4, hit=False); p('shell', wt(21, 2)+.12, .45, 1.5); p('tag', wt(21, 2), .4)
p('plant', S[22], .5, dur=S[23]-S[22]+.3, fin=.3, hit=False); p('load', S[23]+.3, .45, .8); [p('lamp', wt(23, len(SENT[23])-2)+.15*i, .55, 1+.1*i) for i in range(3)]
p('plant', S[23], .25, dur=S[24]-S[23], hit=False)
for k in range(4): p('whoosh', S[24]+k*(BOOM2-S[24])/4, .35, 1.2)
# oxirgi sinov: avval sokinlik, keyin uzoqdan kelgan tovush
p('wind', BOOM2, .18, .8, dur=2.2, fin=.3, hit=False); p('boom2', BOOM2+2.2, 1.0, big=True); p('wind', BOOM2+2.3, .45, dur=2.8, fin=.2, hit=False)
p('tag', S[25]+.1, .35); p('tag', S[25]+.55, .35, 1.3); p('plant', S[25], .25, dur=END-S[25], hit=False); p('tag', S[25]+1.65, .35, 1.6)
M.finish(bed='music', bedg=.5, silence=[BOOM1], dk=.55)
