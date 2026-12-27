import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../../../src')
from reelmix import *
GB = 56.39; gaps = [(4.86, .25), (GB, 1.35)]
def T(v): return v+.25+sum(g for a, g in gaps if v > a)
END = T(74.33)+1.1; BOOM = T(GB-.02)+.05; TB = T(4.86)+.32; FLY = T(32.54); M = Mix(D, T, END, gaps); p = M.put
p('lift', .3, .42); p('pin', .75, .16, 1.3); p('whoosh', T(2.33), .34); p('drone', T(2.5), .25, 1.4, dur=2.2, hit=False); p('pin', T(3.3), .22, .9); p('spring_load', T(3.7), .28, hit=False); p('tooth', TB, .95); p('lift', TB+.02, .4, .8); p('whoosh', TB+.15, .3, 1.2)
p('whoosh', T(6.58), .32, .9); p('tag', T(6.7), .3, .8); p('tag', T(8.8), .3); p('lift', T(8.4), .35); p('lift', T(10.15)+.36, .42, 1.5); p('tag', T(10.5), .22, 1.2); p('whoosh', T(11.35), .4, .8); p('slow', T(11.4), .2, hit=False)
for i in range(5): p('tag', T(12.05)+.42*i+.05, .28, 1+.09*i)
p('whoosh', T(14.6), .26); p('tag', T(15.35), .28); p('pin', T(15.55), .30, 1.1); [p('trigger', T(b), .55, .8) for b in (17.72, 18.3, 18.9)]; p('whoosh', T(19.6), .25, .8); p('spring_load', T(20.9), .30, .9, hit=False); p('pin', T(22.25), .85)
p('lift', T(22.5), .35); p('tag', T(23.1), .28); p('trigger', T(25.35), .5, .7); p('spring_load', T(25.4), .22, 1.3, hit=False); p('tag', T(26.75), .28, .9); p('whoosh', T(28.2), .34, .8); p('tag', T(28.85), .28); p('spring_load', T(31.0), .42, hit=False); p('tag', T(31), .22)
p('lever', FLY+.02, .95); p('spring_go', T(34.2), .40, .8); p('hammer', T(35.6), .85); p('tag', T(35.8), .22); p('match', T(37.55), .9); p('whoosh', T(38.55), .22, 1.2); p('hammer', T(38.84), .75, 1.1); p('match', T(39.62), .5, 1.4); p('powder', T(39.7), .3, dur=.9, fade=.4, hit=False)
p('slow', T(40.6), .30, hit=False); p('hammer', T(42.44), .5, .6); p('tag', T(42.44), .4, .7); p('whoosh', T(43.05), .3, .8); p('fuse', T(43.2), .42, dur=T(53.3)-T(43.2), hit=False, fade=.15, fin=.3); p('tag', T(43.6), .26)
for i in range(4): p('trigger', T(45.95)+(T(49.6)-T(45.9))/4*i, .42, 1.8); p('trigger', T(45.95)+(T(49.6)-T(45.9))/4*(i+.5), .22, 2.2)
p('whoosh', T(49.75), .28); p('tag', T(50.35), .28); p('hammer', T(53.42), .7, .7); p('match', T(53.42), .5, .7); p('powder', T(53.5), .55, .7, dur=2.6, hit=False, fade=.2, fin=.6); p('gas', T(54.2), .4, .7, hit=False)
p('boom', BOOM, 1.15, big=True); p('boom', BOOM, .5, .6, big=True)
p('whoosh', T(GB+.03), .4, .8); p('gas', T(56.5), .3, .6, hit=False); p('tag', T(56.55), .25); p('boom', T(58.44), .32, 1.15, dur=2.2, fade=.8); p('tag', T(58.5), .25)
for i in range(11): p('hammer' if i % 2 else 'trigger', T(60.92)+.15*i, .5 if i % 2 else .62, .75+.06*(i % 5), pan=(-.4, .4, 0)[i % 3]); 
p('tag', T(61.7), .25); p('whoosh', T(63.2), .26, .7); p('hammer', T(65.07), .6, .6); p('tag', T(65.1), .35, .7); p('whoosh', T(66.1), .26); p('phone', T(66.95), .5); p('whoosh', T(68.35), .26); p('tag', T(68.45), .3, .8); p('slow', T(69.7), .22, hit=False); p('lift', T(70.3), .3, 1.2); p('tag', T(71.95), .28); p('tag', T(73.2), .4, 1.1)
for i in range(6): p('trigger', T(73.3)+.08*i, .22, 2)
M.finish(silence=[BOOM])
