"""Tank miksi: to'xtash yo'q, tabiiy tank tovushlari; to'p gapning ostida (duck), so'zlar aniq qoladi. Vaqtlar ovoz vaqtida (v)."""
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../../../src')
from reelmix import *
T = lambda v: v+.25
END = T(79.92)+1.1; FIRE = 62.72; M = Mix(D, T, END, [])
def p(n, v, *a, **k): M.put(n, T(v), *a, **k)
run = lambda v, d, g=.62, r=1., s=3.: p('t_drive', v, g, r, dur=d, fade=.35, fin=.25, hit=False, start=s)
# yurish, og'irlik, loy
p('t_drive', -.22, .8, dur=2.75, fade=.4, hit=False, start=3.); p('creak', 2.45, .3, hit=False); p('hammer', 2.62, .75, .5); p('claw', 2.95, .3, .7, start=2.2); p('t_start', 3.0, .3, dur=1.4, fade=.4, fin=.3, hit=False, start=4.)
run(4.15, 1.9, .5, .85, 1.); p('t_mud', 4.25, .85, hit=False, dur=1.9, fade=.5, start=.6); run(5.8, 3.0, .75, 1.1, 3.); p('servo', 6.3, .22, hit=False)
p('panel', 8.98, .8, hit=False); p('t_start', 9.2, .22, dur=5., fade=.6, fin=.5, hit=False, start=3.); p('panel', 11.78, .7, .9, hit=False); [p('bolt', v, .35, .9+.1*i) for i, v in enumerate((12.36, 12.76, 13.13))]
# motorni yulish: ikki tortish, uchinchisida uziladi
p('panel', 13.92, .45, 1.1, hit=False); p('claw', 14.3, .55, .95, hit=False, dur=1.0); p('claw', 15.2, .7, start=2.); p('tug', 15.62, .75, .95); p('creak', 15.5, .4, hit=False); p('tug', 16.08, .9, .85); p('rip', 16.38, 1.); p('hammer', 16.42, .5, .7)
[p('bullet' if i % 3 == 0 else 'trigger', 16.7+i*.087, .30, .7+.03*i) for i in range(12)]; p('t_start', 17.0, .85, 1.05, dur=3.5, fade=.7, fin=.2, hit=False, start=.6); p('engine', 17.8, .4, 1.1, dur=2.4, hit=False, fade=.6, fin=.2)
# zanjirni yulish
p('claw', 20.3, .5, 1.1, hit=False, dur=.8); p('claw', 21.1, .7, start=2.); p('tug', 21.48, .75); p('chain', 21.5, .4, 1.1); p('tug', 21.93, .9, .9); p('rip', 22.2, .9, 1.1); p('chain', 22.3, .95, .9); p('chain', 22.75, .4, 1.2)
run(23.35, 2.5, .55, .8, 1.); p('chain', 23.6, .3, .8); p('hammer', 26.15, .55, .45); p('t_start', 26., .25, dur=3.9, fade=.5, fin=.4, hit=False, start=3.)
p('t_pivot', 29.85, .85, dur=4.2, fade=.5, fin=.2, hit=False); p('creak', 30.6, .3, .7, hit=False)
# torsionni sug'urish
p('claw', 34.7, .5, 1.1, hit=False, dur=.75); p('claw', 35.42, .65, 1.1, start=2.); p('tug', 35.93, .75, 1.1); p('tug', 36.3, .9, 1.); p('rip', 36.5, .95, 1.15); p('shell_out', 36.55, .6, .8); p('bolt', 37.32, .6, .7)
run(37.2, 4.0, .38, .7, 1.); p('torsion', 37.55, .9, hit=False, dur=2.4, fade=.6); p('hammer', 38.1, .35, .5); p('creak', 39.4, .45, .8, hit=False)
# minora ichi
p('panel', 42.48, .85, .95, hit=False); p('t_start', 42.7, .15, dur=10.4, fade=.6, fin=.5, hit=False, start=3.); p('t_carousel', 45.2, .5, 1.28, hit=False, dur=3.7); p('hammer', 48.36, .5, .6)
p('servo', 49.25, .35, 1.3, dur=.4, hit=False); p('t_ram', 50.03, .9); p('servo', 50.18, .3, 1.35, dur=.35, hit=False); p('t_ram', 50.95, .85, 1.08); p('bolt', 51.95, .8, .6); p('hammer', 51.96, .7, .6)
# stabilizator, tovuq
p('panel', 53.14, .45, 1.1, hit=False); run(53.4, 3.0, .55, 1., 3.); p('t_stab', 53.7, .6, hit=False, dur=2.6, fade=.4); p('hen', 56.35, .75, hit=False); run(56.4, 4.6, .32, 1., 3.); p('hen', 57.9, .5, 1.1, hit=False); p('t_stab', 59.7, .5, 1.1, hit=False, dur=1.4, fade=.3)
# snaryad qo'lda, otish
p('tug', 61.3, .7, 1.2); p('tug', 61.52, .8, 1.1); p('shell_out', 61.66, 1.); p('chain', 61.75, .25, 1.4)
p('t_gun', FIRE, 1.9, dur=.62, fade=.52); p('cannon', FIRE, .7, .75, dur=.55, fade=.45); p('t_gun', FIRE+.35, .30, .7, dur=3., fade=2.4, fin=.3, hit=False, start=.3); p('claw', 63.3, .3, .8, start=2.2)
p('whoosh', 63.62, .5, .9); p('dart', 63.7, .5, hit=False); p('bolt', 64.36, .6, 1.2); p('chain', 64.5, .35, 1.5); p('whoosh', 65.45, .45, 1.2); p('gas', 65.5, .25, 1.2, hit=False); p('torsion', 68., .3, 1.6, hit=False, dur=1.); p('dart', 69.9, .8); p('whoosh', 69.5, .35); p('hammer', 70.72, .5, .8)
p('whoosh', 72.75, .28, .9); p('t_ram', 74.05, .55, 1.1); p('chain', 74.4, .2, 1.3); p('t_ram', 76.7, .55, 1.); p('hammer', 78.1, .5, .8); p('panel', 78.8, .35, 1.3, hit=False); [p('trigger', 78.95+.08*i, .22, 2) for i in range(6)]
M.finish(bedg=.30, dk=.68)
