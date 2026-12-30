import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../../../src'); sys.path.insert(0, D+'/..')
from reelmix import *
import json
W_ = json.load(open(D+'/subs.json'))
def T(v): return v+.25
def w(i): return T(W_[i][1])
def e(i): return T(W_[i][2])
END = T(W_[-1][2])+1.3; M = Mix(D, T, END, []); p = M.put
def at(i): return w(i)-.1
for i in (8,15,20,28,33,42,47,50,56,62,70,74,81,88,94,99,104,111,118,124,131,136,143,148,157,163,172,178,186): p('whoosh', at(i), .2, 1.0+.1*(i%3))
for i in (3,10,18,29,35,43,52,58,65,74,89,96,101,104,107,112,115,129,131,138,146,161,178): p('tag', w(i)+.05, .24)
for i in (1,13,17,22,27,48,54,72,87,97,120,122,125,139,141,151,154,158,163,170,173,175,183): p('hammer', w(i)+.05, .22, 1.5)
p('lift', .03, .4)
[p('tag', w(22)+.16*i, .3, 1+.1*i) for i in range(5)]
p('mag_out', w(29)+.1, .8); p('load', w(33)+.2, .5); p('spring_load', w(38), .7, hit=False); [p('load', w(39)+.25*i, .45, 1+.05*i, dur=.35) for i in range(4)]
p('mag_in', e(41)-.1, .5); p('bolt', w(45), .7)
p('lift', w(48), .7); p('cock', e(49), .8, .9); p('spring_load', w(52), .9, hit=False); p('cock', e(54), .9, 1.1)
p('bolt', w(56), .9, .85); p('shell', w(59)+.35, .7); p('shell', e(61)+.2, .4, 1.1)
p('bolt', w(63), .8, 1.1); p('load', w(65), .7); p('bolt', w(68)+.3, 1.0); p('tag', w(69), .3)
p('lift', w(72), .7); p('cock', e(73)-.05, 1.0, .8)
p('spin', w(76), .7, 1.0, hit=False); p('cock', w(79), 1.0, .75); p('bolt', w(79), .9, .7); p('slow', w(77), .2, hit=False)
p('powder', w(83), .7, hit=False); p('hammer', w(84), .9, .6); p('hammer', w(84)+.45, .7, .6)
p('trigger', w(91), .8, .9); p('trigger', w(94), 1.0); p('spring_go', w(96), .9); p('hammer', w(98), 1.0); p('slow', w(99), .3, hit=False); p('hammer', w(103), 1.1, 1.1)
p('powder', w(104), .9, hit=False); p('gas', w(107), .8); p('shot', w(108), .9, big=True); p('bullet', w(108)+.15, .6, hit=False)
p('spin', w(114), .5, hit=False); p('spin', w(119), .8, 1.1, hit=False); p('bullet', w(122), .5, hit=False)
p('rod', w(128), .4); p('slow', w(132), .3, hit=False); p('tag', w(135), .35, 1.4)
p('drop', w(138), .7, 1.2); p('spring_go', w(139), .6, .7)
p('lift', w(143), .4)
for k in range(3): p('shot', w(149)+1.25*k, .85-.15*k, big=True); p('gas', w(149)+1.25*k+.08, .6); p('bullet', w(149)+1.25*k+.15, .4, hit=False)
p('bolt', w(162), .6, 1.2); [p('trigger', w(163)+.14*i+.6, .35, 2.0+.1*i) for i in range(8)]; [p('bolt', w(169)+.45*i, .7, 1+.1*(i%2), dur=.4) for i in range(5)]
p('drone', w(172), .25, dur=w(178)-w(172), fin=.8, hit=False); p('tag', w(181), .4, 1.3); p('tag', w(181)+.35, .4, 1.5); p('cock', w(184), .6, 1.4)
p('bolt', w(186), .5); p('tag', w(187), .4, 1.1); [p('trigger', w(190)+.08*i, .22, 2) for i in range(6)]
M.finish(bed='wind')
