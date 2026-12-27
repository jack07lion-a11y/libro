import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../../../src')
from reelmix import *
G1 = 62.62; gaps = [(G1, 1.25)]
def T(v): return v+.25+sum(g for a, g in gaps if v > a)
END = T(79.92)+1.1; FIRE = T(G1-.02)+.06; M = Mix(D, T, END, gaps); p = M.put
p('drive', .02, .75, dur=2.75, fade=.4, hit=False); p('tag', .32, .3, .7); p('whoosh', T(2.42), .28); p('hammer', T(2.42)+.45, .6, .5); [p('lift', T(2.42)+.42+.07*i, .22, .8+.08*i) for i in range(7)]; p('tag', T(2.65), .28)
p('drive', T(4.2), .75, .9, dur=1.55, hit=False, start=1.); p('drive', T(5.74), .8, 1.12, dur=2.7, fade=.3, hit=False, start=3.); p('servo', T(6.2), .28, hit=False); p('tag', T(6.0), .24)
p('slow', T(8.5), .32, hit=False); p('whoosh', T(8.6), .28, .8); p('tag', T(10.4), .3, .8); p('whoosh', T(11.75), .26); [p('tag', T(12.4)+.3*i, .28, 1+.1*i) for i in range(3)]
p('engine', T(14.2), .8, dur=5.0, hit=False, fade=.5); p('tag', T(14.9), .26); [p('trigger', T(16.62)+.05*i+.05, .32, 1.2+.05*i) for i in range(12)]; p('whoosh', T(17.82), .34, .8); [p('lift', T(17.9)+.155*i+(.05 if i % 3 else 0), .26, .7+.1*(i % 3)) for i in range(15)]; p('hammer', T(17.92), .4, .7); p('tag', T(19), .3)
p('whoosh', T(20.24), .24); p('tag', T(21), .28); p('hammer', T(21.85), .5, .7); p('hammer', T(22.32), .85, .9); p('bolt', T(22.36), .4); p('drive', T(23.36), .7, dur=2.5, hit=False, start=4.); p('tag', T(23.65), .22); p('whoosh', T(25.92), .24, .8); p('hammer', T(26.3), .5, .5); p('lift', T(26.5), .3, .8)
p('whoosh', T(28.08), .24); p('hammer', T(28.97), .5, .7); p('bolt', T(30.15), .7, .7); p('drive', T(30.2), .62, .85, dur=3.9, hit=False, start=2.); p('servo', T(31.3), .3, .8, hit=False)
p('whoosh', T(34.2), .22); p('tag', T(34.8), .28); p('creak', T(35.25), .75, hit=False); p('drive', T(37.05), .40, .8, dur=4.1, hit=False); p('creak', T(37.7), .8, .85, hit=False); p('hammer', T(38.4), .4, .5); p('tag', T(39.75), .26)
p('whoosh', T(41.3), .5, .6); p('slow', T(41.6), .3, hit=False); p('tag', T(43.9), .28); p('carousel', T(45.2), .95, hit=False); p('hammer', T(48.3), .55, .6); p('tag', T(47.85), .24); p('servo', T(49.2), .35, 1.3, dur=.4, hit=False); p('ram', T(49.62), .9, hit=False); p('hammer', T(50.02), .6, .7); p('ram', T(50.57), .9, 1.05, hit=False); p('hammer', T(50.97), .55, .75); p('bolt', T(51.55), .8, .6); p('hammer', T(51.55), .7, .6); [p('trigger', T(49.2)+.356*i, .22, 2) for i in range(1, 8)]; p('tag', T(52.6), .4, .9)
p('drive', T(53.3), .6, dur=2.95, hit=False, start=2.); p('servo', T(53.9), .5, hit=False); p('tag', T(53.9), .24); p('hen', T(56.35), .75, hit=False); p('hen', T(57.9), .5, 1.1, hit=False); p('whoosh', T(57.6), .2, 1.2); p('whoosh', T(58.6), .2, 1.1); p('drive', T(59.75), .6, dur=1.3, hit=False, start=4.); p('servo', T(59.8), .4, 1.1, dur=1.2, hit=False)
p('whoosh', T(61.05), .25, .8); p('lift', T(61.3), .4, .8); p('tag', T(61.85), .3); p('cannon', FIRE, 1.15, big=True); p('cannon', FIRE, .45, .6, big=True)
p('whoosh', T(63.45), .5, .8); p('bullet', T(63.5), .5, .8, hit=False); p('bolt', T(64.6), .6, 1.2); p('whoosh', T(65.35), .45, 1.2); p('tag', T(66.35), .26); p('gas', T(65.5), .3, 1.2, hit=False); p('hammer', T(68.05), .4, 1.2); p('tag', T(68.4), .32, .8); p('whoosh', T(69.45), .3); p('slow', T(69.5), .2, hit=False); p('bullet', T(69.9), .5, 1.1, hit=False); p('hammer', T(70.72), .5, .8)
p('whoosh', T(72.75), .28, .9); p('tag', T(74.65), .28); p('tag', T(76.95), .28, .9); p('tag', T(78.1), .4, .8); p('tag', T(78.8), .4, 1.1); [p('trigger', T(78.95)+.08*i, .22, 2) for i in range(6)]
M.finish(silence=[FIRE])
