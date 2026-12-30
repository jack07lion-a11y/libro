import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/..'); sys.path.insert(0, D+'/../../../src')
from reelmix import Mix
import film as F
from film import ST, T, END, word, G1, G2, HOOK_LEN, FIN_LEN, FIN, HOOK, OFF, ON1, ZERO, BOOT, PRESS
M = Mix(D, T, END, [(G1, HOOK_LEN), (G2, FIN_LEN)]); p = M.put; S = ST
def amb(n, t, g, dur, **k): p(n, t, g, dur=dur, hit=False, **k)
amb('rain', 0, .14, END, fin=.6, fade=1.0)
for k in range(3): p('whoosh', .05+.12*k, .3, 1+.15*k)
# huk: tugma
p('power', HOOK+PRESS, .95, big=True); p('key', HOOK+PRESS, .6, .7); p('boom2', HOOK+PRESS+.02, .35, 1.6)
for i in range(14): p('signal' if i % 3 == 0 else 'tag', S[1]+i*.3, .22 if i % 3 == 0 else .14, 1+.04*i)
def pull(k, main='pull', g=.75):
    t = S[k]; p('whoosh', t+.1, .25, 1.2); p('tag', t+.42, .3, .8); p('tweez', t+.45, .3, hit=False); p(main, t+.78, g*.55, 1.15); p(main, t+1.05, g); p('whoosh', t+1.3, .4, .8); p('tag', t+1.82, .35, 1.3)
# korpus
t = S[2]; p('screw', t+.3, .6, hit=False); p('screw', t+.6, .45, 1.2, hit=False); p('tag', t+.75, .3, .7); p('tag', t+1.05, .35, .7); p('glass', t+1.4, .85); p('tag', t+1.25, .3, 1.2)
p('screw', S[3]+.3, .45, hit=False); pull(3); p('slow', S[3]+1.4, .15, 1.4, hit=False, dur=.8)
amb('slow', S[4], .22, S[5]-S[4], rate=1.8); p('signal', S[4]+.3, .35, .7); p('signal', S[4]+1.25, .45, 1.2)
p('screw', S[5]+.35, .5, hit=False); p('screw', S[5]+.6, .4, 1.2, hit=False); pull(5)
for i in range(8): p('signal', S[6]+.1+i*.33, .25, 1.2+.1*(i % 3))
p('key', S[7]+.25, .5, .6); p('glass', S[7]+.3, .2, 1.8); pull(7, 'latch')
p('whoosh', S[8]+.05, .6, .55); p('signal', S[8]+.3, .3, .6)
for i in range(int((S[9]-S[8])/.28)): p('tag', S[8]+.5+i*.28, .09, 1.6+.2*(i % 3))
p('whoosh', S[9]+.05, .3); p('latch', ON1, .65, 1.4); p('lamp', ON1+.03, .4); p('whoosh', S[11]+.05, .3); p('latch', ZERO, .65, .9)
p('key', S[13]+.2, .65, 1.2); p('key', S[13]+.55, .65, .85); p('signal', S[13]+.7, .2)
p('key', S[14]+.35, .9)
t0 = word(14, 'ҳашт')-.2
for i in range(8): p('tag', t0+i*.11, .35, 1+.07*i)
p('screw', S[15]+.25, .4, hit=False); pull(15, 'latch'); p('pull', S[15]+1.1, .45)
amb('slow', S[16], .3, S[17]-S[16], rate=1.5, fin=.3); p('whoosh', S[16]+.2, .35, .6)
p('latch', S[17]+.38, .7); p('latch', S[17]+.52, .5, 1.15); pull(17, 'latch', .9)
for i in range(3): p('tag', S[18]+.2+i*.2, .35, 1+.2*i)
c = word(18, 'бе'); p('shutdown', c+.05, .6, 1.2, hit=False); p('whoosh', c+.3, .45, .6)
p('screw', S[19]+.25, .35, 1.3, hit=False); pull(19, 'latch', .7); p('screw', S[19]+1.55, .6, hit=False)
for i in range(3): h = S[20]+.25+i*.45+.45; p('tag', h, .5, .8+.2*i); p('key', h, .4, .6+.1*i)
p('latch', S[21]+.4, .5, .8); pull(21)
amb('slow', S[22], .25, S[23]-S[22], rate=2.0, fin=.4)
for i in range(10): p('tag', S[22]+.35+i*(S[23]-S[22]-.6)/10, .14, 1.2+.09*i)
for i in range(5): p('whoosh', S[23]+.05+i*.12, .25, 1+.1*i); p('latch', S[23]+.6+i*.12, .4, 1+.1*i)
p('key', word(24, 'пахш'), 1.0, big=True)
a = word(25, 'процессор'); p('signal', S[25]+.4, .65); p('tag', a, .4, 1.3)
a, b = word(26, 'ҳарфро'), word(26, 'экран'); p('signal', S[26]+.05, .55, 1.15); p('signal', a, .55, 1.35); p('lamp', b, .8); p('tag', b, .5, 1.6); p('lamp', S[27]+.02, .45, 1.3)
t = S[28]; p('screw', t+.05, .4, hit=False); p('latch', t+.2, .5); p('latch', t+.42, .6, .9); p('pull', t+.65, .8); amb('shutdown', t+.7, .35, 1.2, rate=1.3)
# qizish -> o'chish
p('alarm', S[29]+.3, .3, hit=False); p('alarm', S[29]+1.9, .55, dur=max(.5, OFF-S[29]-1.9), hit=False)
amb('slow', S[29], .25, OFF-S[29], rate=.8, fin=1.0)
p('shutdown', OFF, 1.0, big=True); p('key', OFF, .5, .5)
# yakuniy baland sinov
p('whoosh', FIN+.05, .45, .6); p('latch', FIN+.7, .9); p('pull', FIN+.75, .6, 1.3); p('key', FIN+BOOT-.05, .9)
p('boom2', FIN+BOOT, 1.0, big=True); p('power', FIN+BOOT, 1.0, big=True); p('signal', FIN+BOOT+.1, .8, .8, big=True)
for i in range(8): p('tag', FIN+BOOT+.15+i*.17, .3, 1+.1*i); 
for i in range(3): p('whoosh', FIN+BOOT+.3+i*.4, .5, 1+.2*i)
p('whoosh', S[30], .3); p('tag', S[30]+.4, .5); p('tag', S[30]+.55, .5, 1.3); p('key', S[31], .5); p('lamp', S[31]+.02, .5)
M.finish(bed='music', bedg=.45, silence=[OFF], dk=.55)
