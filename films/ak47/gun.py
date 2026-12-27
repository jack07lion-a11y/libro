"""AK-47 tashqi ko'rinishi, har qism alohida guruh (keyin ochish/harakat uchun). Birlik: egasining rasmidagi piksel."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../src'))
from ink2d import *
STEEL = dict(deep='#1b2130', shadow='#333f54', base='#596980', light='#8b9fb5', spec='#e3f1f5')
COVER = dict(deep='#222a3a', shadow='#42506a', base='#6e8098', light='#a5b8ca', spec='#f1fafa')
DARK = dict(deep='#10141e', shadow='#1f2736', base='#374358', light='#5f7088', spec='#b9cedb')
MAG = dict(deep='#1a1a26', shadow='#2e303f', base='#4b5062', light='#747b8f', spec='#c5cedb')
WOOD = dict(deep='#4d170d', shadow='#8a3315', base='#c65f26', light='#ea9245', spec='#ffd394')
INK, WINK = '#0f131d', '#2b0c08'

def gun():
    A = Art(47); P = {}
    def part(n): A.raw(f'<g id="{n}">')
    def tube(g, pal, y0, y1, x0, x1, sp=True):
        h = y1-y0; A.fill(g, pal['base']); A.clip(g)
        A.fill(rect(x0-9, y0+h*.60, x1+9, y1+3), pal['shadow']); A.fill(rect(x0-9, y0+h*.83, x1+9, y1+3), pal['deep'])
        A.fill(rect(x0-9, y0-2, x1+9, y0+h*.15), pal['shadow']); A.fill(rect(x0-9, y0+h*.20, x1+9, y0+h*.44), pal['light'])
        if sp:
            L = x1-x0; m = y0+h*.31
            A.stroke(f'M {x0+L*.05} {m} L {x0+L*.62} {m}', h*.13, pal['spec']); A.stroke(f'M {x0+L*.70} {m} L {x0+L*.82} {m}', h*.10, pal['spec']); A.stroke(f'M {x0+L*.86} {m} L {x0+L*.9} {m}', h*.08, pal['spec'])
            A.stroke(f'M {x0+L*.1} {y0+h*.92} L {x1-L*.1} {y0+h*.92}', h*.05, '#7d8fb0', op=.7)
        A.end()
    # ---- shompol, stvol
    part('rod'); g = rect(60, 121, 236, 124.4); tube(g, STEEL, 121, 124.4, 60, 236, False); A.stroke('M 72 122 L 228 122', .7, STEEL['spec']); A.ink(g, .85, INK); P['rod'] = g; A.end()
    part('barrel'); g = rect(74, 104, 238, 116.4); tube(g, STEEL, 104, 116.4, 78, 132); tube(rect(166, 104, 222, 116.4), STEEL, 104, 116.4, 168, 220)
    A.ink(g, 1.3, INK); A.fill(rect(77, 104.5, 82, 116), INK, .45); A.fill(rect(167, 104.5, 173, 116), INK, .45); P['barrel'] = g; A.end()
    part('muzzle'); g = shape('M 39 102.5 L 45.5 102.5 L 46.5 105 L 54 105 L 54 115 L 46.5 115 L 45.5 117 L 39 117 L 37 114 L 37 105.5', .7); tube(g, STEEL, 102.5, 117, 37, 54, False)
    A.stroke('M 39 107 L 44.5 107', 1.6, STEEL['spec']); A.ink(g, 1.4, INK)
    for x in (47.6, 49.4, 51.2): A.stroke(f'M {x} 105 Q {x-1} 110 {x} 115', .6, INK)
    P['muzzle'] = g; A.end()
    # ---- mushka
    part('front_sight')
    lug = shape('M 51 115 L 68 115 Q 65 124.5 58 124.5 Q 52 124.5 51 115', .5); A.cel(lug, DARK, 0, 3); A.ink(lug, 1.2, INK)
    tw = shape('M 50.5 71 L 63.5 71 Q 65 74 67 80 L 77.5 101 L 77.5 104 L 50 104 L 49.6 88', .6).difference(shape('M 55 88.5 L 67 88.5 L 71 97.5 L 56.5 97.5 L 54 95', 1.2))
    A.cel(tw, STEEL, 0, 1.6); A.clip(tw); A.fill(shape('M 62 71 L 70 71 L 84 104 L 74 104'), STEEL['shadow']); A.fill(shape('M 50 71 L 53.2 71 L 52.6 104 L 49 104'), STEEL['light'])
    A.stroke('M 51.6 74 L 51.2 98', .8, STEEL['spec']); A.end(); A.ink(tw, 1.3, INK)
    A.fill(circ(57, 78.5, 3.2), STEEL['shadow']); A.fill(circ(57, 78.5, 2.1), STEEL['light']); A.ink(circ(57, 78.5, 3.2), .8, INK); A.stroke('M 55.4 79.5 L 58.6 77.5', .7, INK)
    hd = shape('M 49 69 Q 49 62.8 58 62.6 Q 67 62.8 67 69 Q 66 72 62.5 72 L 52.5 72 Q 49.6 72 49 69', .5); A.cel(hd, STEEL, 0, 4.2, 2); A.stroke('M 52 66 Q 56 64 62 64.8', 1.5, STEEL['spec']); A.ink(hd, 1.4, INK)
    b = rect(49, 101, 77.5, 117.5, 1.8); tube(b, STEEL, 101, 117.5, 50, 77); A.ink(b, 1.4, INK); A.stroke('M 53 101.6 L 53 116.6', .6, INK, .6, .6)
    P['front_sight'] = unary_union([lug, tw, hd, b]); A.end()
    # ---- gaz trubkasi va gaz kamerasi
    part('gas_tube'); g = rect(178, 79, 236, 95.6, .6); tube(g, STEEL, 79, 95.6, 180, 234, False)
    A.stroke('M 192 82.2 L 214 82.2', 1.3, STEEL['spec'])
    for i in range(5):
        x = 189+i*8.2; h = rect(x, 84.2, x+5.8, 89.4, 2.4); A.fill(h, '#0a0d15'); A.stroke(f'M {x+1} 89.9 L {x+5} 89.9', .8, STEEL['spec']); A.ink(h, .7, INK)
    c = rect(180.5, 78.2, 186.5, 96.2, .9); tube(c, COVER, 78.2, 96.2, 181, 186, False); A.ink(g, 1.3, INK); A.ink(c, 1.1, INK); P['gas_tube'] = g; A.end()
    part('gas_block')
    u = shape('M 159.5 79 L 181 79 L 181 95.8 L 167 97 L 167 104 L 140 104 Q 146 98 150.5 91 Q 155 83 159.5 79', .8); A.cel(u, STEEL, 0, 3)
    A.clip(u); A.fill(shape('M 150 91 L 185 91 L 185 110 L 130 110'), STEEL['shadow']); A.fill(shape('M 159 79 L 185 79 L 185 84.5 L 158 84.5 L 146 104 L 138 104'), STEEL['light']); A.stroke('M 161 81.4 L 178 81.4', 1.3, STEEL['spec']); A.stroke('M 158 83 Q 152 91 147 98', 1.1, STEEL['spec']); A.end(); A.ink(u, 1.4, INK)
    b = shape('M 134 103.5 Q 139 100.5 146 99.5 L 163 97.8 L 167.5 99.5 L 167.5 121 L 135 121 Q 132 112 134 103.5', 1); tube(b, COVER, 99, 121, 134, 167); A.ink(b, 1.5, INK)
    k = rect(154, 121, 163, 126.8, 1.6); A.cel(k, DARK, 1, 2); A.ink(k, 1, INK); A.fill(circ(151, 116, 1.5), INK); A.stroke('M 163.4 100.5 L 163.4 119.5', .6, INK, .5, .5)
    P['gas_block'] = unary_union([u, b, k]); A.end()
    # ---- sevyo (yog'och)
    def wood(g, x0, x1, ax, half, n, low, knots=(), top=2.4):
        A.cel(g, WOOD, top, low, low*.42); A.clip(g); A.grain(x0, x1, ax, half, n, '#7c2c12', '#f0a55c', knots); A.end()
    part('handguard_upper'); g = shape('M 238 74.6 Q 242 72.4 254 72.4 L 331 71 L 331 96 L 324 95 L 302 95 L 296 96.6 L 282 96.6 L 276 95 L 252 95 L 246 96.8 L 238 96.8', .8)
    wood(g, 238, 332, lambda x: 84, 12, 26, 6.5, [(287, 1, 2.2)]); A.stroke('M 247 76.6 Q 270 75 300 75.2', 1.9, WOOD['spec']); A.stroke('M 306 75.2 L 317 75', 1.3, WOOD['spec']); A.ink(g, 1.4, WINK)
    for a, b0, t0 in ((231.5, 239, 74.5), (330.5, 338.5, 70.5)):
        f = rect(a, t0, b0, 97.6, 1.6); tube(f, STEEL, t0, 97.6, a, b0, False); A.stroke(f'M {a+1.8} {t0+6} L {b0-1.8} {t0+6}', 1.7, STEEL['spec']); A.ink(f, 1.4, INK)
    n = rect(338, 76, 343, 97); A.fill(n, DARK['deep']); A.ink(n, .8, INK); P['handguard_upper'] = unary_union([g, rect(231.5, 74.5, 239, 97.6, 1.6), rect(330.5, 70.5, 338.5, 97.6, 1.6), n]); A.end()
    part('handguard_lower')
    g = shape('M 237 99.6 L 249 99.6 L 254 102 L 274 102 L 280 99.6 L 297 99.6 L 302 102.4 L 321 102.4 L 327 99.8 L 375 99.8 L 375 134 Q 374 142 366 142 Q 358 142 345 137 Q 336 135 318 135 Q 290 134.6 262 131 L 237 128.6', 1)
    wood(g, 236, 376, lambda x: 117+(x-236)*.02, 18, 52, 8, [(312, 3, 3.4)], 2); A.stroke('M 254 106 Q 290 105 322 106.4', 2.2, WOOD['spec'], op=.95); A.stroke('M 330 106 L 345 106', 1.5, WOOD['spec']); A.stroke('M 262 128.6 Q 300 132 338 132.6 Q 352 135.5 364 139.4', .9, '#d9703a', op=.8); A.ink(g, 1.7, WINK)
    f = shape('M 231 100 L 238 100 L 238 129.5 L 233 129.5 L 231 126', .9); tube(f, STEEL, 100, 129.5, 231, 238, False); A.stroke('M 232.8 108.4 L 236.4 108.4', 2, STEEL['spec']); A.ink(f, 1.4, INK)
    lk = rect(221, 100.5, 232, 119.5, 1.4); tube(lk, STEEL, 100.5, 119.5, 221, 232, False); A.fill(circ(226.4, 104.4, 2.3), DARK['deep']); A.ink(circ(226.4, 104.4, 2.3), .7, INK); A.stroke('M 223 109 L 230 109', 1.5, STEEL['spec']); A.ink(lk, 1.3, INK)
    P['handguard_lower'] = g.union(f).union(lk); A.end()
    # ---- magazin
    part('magazine')
    inner = pts('M 429.5 140 C 426 180 398 226 352.5 253', 60); outer = pts('M 487 142 C 482 200 448 262 381 299', 60)
    def mg(f, t0=0, t1=1): return np.array([(inner[int(t*59)]*(1-f)+outer[int(t*59)]*f) for t in np.linspace(t0, t1, 60)])
    g = soft(Polygon(np.r_[inner, outer[::-1]]).buffer(0), .8); A.cel(g, MAG, 0, 0); A.clip(g)
    band = lambda a, b, t0=0, t1=1: Polygon(np.r_[mg(a, t0, t1), mg(b, t0, t1)[::-1]]).buffer(0)
    A.fill(band(.62, 1.02), MAG['shadow']); A.fill(band(.88, 1.02), MAG['deep']); A.fill(band(-.02, .09), MAG['light']); A.stroke(mg(.035, .06, .8), 1.1, MAG['spec'])
    for i, f in enumerate((.25, .41, .57, .73)):
        r = soft(band(f-.045, f+.05, .10, .83), 1.6); A.fill(r, MAG['deep']); A.fill(band(f+.012, f+.05, .115, .815), MAG['light'] if i < 2 else MAG['base'])
        A.stroke(mg(f+.032, .13, .5+.06*i), .9, MAG['spec'], op=.95-.17*i); A.ink(r, .75, INK)
    A.fill(band(-.05, 1.05, .86, .885), MAG['deep']); A.fill(band(-.05, .7, .885, .905), MAG['light']); A.fill(band(-.05, 1.05, .945, .962), MAG['deep']); A.fill(band(-.05, .6, .962, .977), MAG['light'])
    A.fill(band(-.05, 1.05, 0, .055), MAG['deep']); A.scuffs(g, 46, '#a9b3c6', (1.5, 6), .3, .55, 118); A.scuffs(g, 26, INK, (2, 7), .35, .5, 120); A.end(); A.ink(g, 1.9, INK); P['magazine'] = g; A.end()
    # ---- skoba, tepki, fiksator
    part('mag_catch'); g = shape('M 490.5 143 L 507 143 L 507 168 L 498 168 Q 491 165 490.5 157', .8); A.cel(g, DARK, 0, 3, dx=-2); A.stroke('M 493 147 L 493 160', 1.2, DARK['spec']); A.fill(circ(497, 160, 1.8), INK); A.ink(g, 1.3, INK)
    l = shape('M 494.5 166 L 499 166 L 500 178.5 L 497 179.5', .5); A.cel(l, DARK, 0, 1); A.ink(l, 1.1, INK); P['mag_catch'] = g.union(l); A.end()
    part('trigger'); g = shape('M 537 142 L 556 142 Q 549 149 546.5 154 Q 543 165 531.5 168.6 L 531 166 Q 540 161 541 152 Q 541 147 537 142', .4); A.cel(g, STEEL, 0, 2, dx=2.4); A.stroke('M 543 150 Q 542 160 535 165.6', .9, STEEL['spec']); A.ink(g, 1.3, INK); P['trigger'] = g; A.end()
    part('trigger_guard'); ln = LineString(pts('M 509 143 L 508.6 165 Q 509 172.5 518 173.4 L 548 174.6 Q 553 174.4 556 170 L 561 163')); g = ln.buffer(1.75, cap_style=2); A.cel(g, STEEL, .9, 1.2); A.stroke('M 520 172.6 L 545 173.6', .7, STEEL['spec']); A.ink(g, 1.1, INK); P['trigger_guard'] = g; A.end()
    # ---- dasta
    part('grip'); g = shape('M 556.5 157 L 612 153 Q 609.5 162 609.6 171 Q 612 184 621 203 Q 628 217 629 224 Q 628 233 619 238 Q 609 243.6 600 243.2 Q 591 242 590 238 Q 588.5 222 580 204 Q 571 183 566.5 175 Q 560 168 556 165', .8)
    A.cel(g, WOOD, 0, 5, 2); A.clip(g); A.fill(shape('M 553 164 Q 566 172 574 188 Q 590 218 594 245 L 580 245 L 548 170'), WOOD['shadow']); A.fill(shape('M 553 167 Q 564 174 570 188 Q 585 220 588 245 L 575 245 L 548 170'), WOOD['deep'])
    A.fill(shape('M 600 152 L 614 152 Q 606 168 611 180 Q 624 204 631 224 L 625 228 Q 610 196 603 180 Q 598 166 600 152'), WOOD['light']); A.fill(shape('M 550 152 L 616 150 L 616 156.5 L 550 160.5'), WOOD['deep'], .75)
    for i in range(20):
        o = A.rng.uniform(-22, 22); t = A.rng.uniform(155, 205); L = A.rng.uniform(14, 40); f = lambda y: 584+o+(y-155)*.42-7*math.sin((y-150)/90*3)
        A.stroke(np.array([[f(y), y] for y in np.linspace(t, t+L, 24)]), A.rng.uniform(.4, .95), '#7c2c12' if i % 3 else '#f0a55c', op=.7)
    A.stroke('M 607 176 Q 613 193 621.5 212', 1.7, WOOD['spec']); A.stroke('M 623.5 216 L 625 220', 1.3, WOOD['spec']); A.end(); A.ink(g, 1.8, WINK)
    m = shape('M 584 178 L 598 177 L 598 186.5 L 584 187.5', 1.4); A.fill(m, WOOD['deep'], .55); A.ink(m, .6, WINK)
    p = shape('M 558.5 145 L 612 145 L 611.5 152.6 L 558.5 156.6', .5); A.cel(p, STEEL, 0, 2.6); A.stroke('M 562 149.4 L 598 148.6', 1.8, STEEL['spec']); A.ink(p, 1.2, INK); P['grip'] = g.union(p); A.end()
    # ---- priklad
    part('stock'); g = shape('M 641 111.6 L 667 116 Q 685 120.6 700 121.3 Q 706 119.5 711 116.4 Q 716 113 721 114.6 L 846 136.4 L 846 142 Q 845 160 836.5 226 Q 834 239 824 236 L 702 179 L 640 151', 1.2); ax = lambda x: 132+(x-641)*.235
    wood(g, 640, 850, ax, 54, 128, 15, [(768, 6, 6.5), (694, 7, 3.6), (815, -17, 3.4)], 4.6)
    A.stroke('M 722 119.4 L 812 135', 2.7, WOOD['spec']); A.stroke('M 819 136.4 L 831 138.4', 2, WOOD['spec']); A.stroke('M 652 118 Q 672 122 690 125', 1.7, WOOD['spec']); A.stroke('M 660 157 L 712 180 L 806 223.6', 1.2, '#d9703a', op=.75)
    for d in ('M 742 160 L 749 172', 'M 746 160 L 752 169', 'M 792 190 Q 800 188 806 192', 'M 726 140 L 737 139'): A.stroke(d, .8, WOOD['deep'], op=.8)
    A.ink(g, 2, WINK)
    b = shape('M 842.5 135.4 Q 851 135 853 141 Q 850 160 846 187 L 838.6 229 Q 836 238 827 237.4 Q 832.6 234 834 224 Q 842 170 844.6 146', .5); A.cel(b, STEEL, 0, 0); A.fill(b.difference(translate(b, -2.6, 0)), STEEL['shadow']); A.stroke('M 847.6 141 Q 846 160 840 200', 1.3, STEEL['spec']); A.ink(b, 1.5, INK)
    t = shape('M 625.5 109 L 644.6 111.6 L 641 128 L 638.6 151.4 L 616 145.6 L 625 128', .7); A.cel(t, STEEL, 0, 5, 2); A.clip(t); A.fill(shape('M 620 105 L 650 109 L 650 117 L 620 114'), STEEL['light']); A.stroke('M 628 112.6 L 641 114.4', 1.6, STEEL['spec']); A.end(); A.ink(t, 1.5, INK)
    for x, y in ((634, 123), (631, 141)): A.fill(circ(x, y, 2.3), STEEL['light']); A.ink(circ(x, y, 2.3), .8, INK); A.stroke(f'M {x-1.6} {y+1} L {x+1.6} {y-1}', .7, INK)
    # antabka
    pl = shape('M 662 136 L 676 133.4 L 688 135 Q 693.6 137 693 142 Q 692 148.4 685 149 L 674 146.6 L 663 143', 1.2); A.fill(translate(pl, 1, 2.6), WOOD['deep'], .7); 
    lp = LineString(pts('M 663 139 Q 666 127 674 123.6 Q 680 122.4 679 129 L 677 135 L 675.4 146 Q 668 152 666 156 Q 661 160 657.4 155 Q 655 151 659 145 Z L 663 139')).buffer(1.5)
    A.fill(translate(lp, .8, 2.4), WOOD['deep'], .6); A.cel(lp, STEEL, .8, 1.2); A.ink(lp, 1, INK); A.cel(pl, DARK, 1.3, 3.4); A.ink(pl, 1.2, INK); A.fill(circ(686, 141.6, 3.1), STEEL['light']); A.fill(circ(685.3, 140.7, 1.3), STEEL['spec']); A.ink(circ(686, 141.6, 3.1), .9, INK)
    P['stock'] = unary_union([g, b, t]); A.end()
    # ---- korobka
    part('receiver')
    g = shape('M 379 99 L 402 99 L 625 109 L 626 127 Q 622 137 615.5 147.4 L 558 146.4 L 552 149 L 543 146.6 L 536 143.4 L 512 143 Q 507 143.4 505 146.6 L 492 146.6 Q 489 143 485 141.6 L 428 140.6 L 428 138.4 L 384 136.6 Q 380 136 380 133', .8)
    A.cel(g, STEEL, 0, 5, 2); A.clip(g)
    A.fill(shape('M 378 96 L 630 96 L 630 113.6 L 378 113.6'), STEEL['shadow']); A.fill(rect(378, 114.4, 630, 118.2), STEEL['light']); A.stroke('M 466 116.2 L 556 116.2', 1.2, STEEL['spec']); A.stroke('M 572 116.4 L 598 116.4', 1, STEEL['spec'])
    A.fill(shape('M 470 121 L 540 121 L 516 139 L 446 139'), '#67788f'); A.fill(shape('M 560 121 L 580 121 L 562 142 L 542 142'), '#67788f'); A.fill(shape('M 586 121 L 594 121 L 576 142 L 568 142'), '#67788f')
    A.end(); A.stroke('M 380 113.8 L 625 114', 1.2, INK, .7, .7)
    rc = rect(386, 119, 461, 133.6, 2.6); A.fill(rc, STEEL['shadow']); A.clip(rc); A.fill(rect(386, 119, 461, 122.6), STEEL['deep']); A.fill(rect(386, 119, 388.6, 134), STEEL['deep']); A.stroke('M 396 129.5 L 438 129.5', 1.4, '#4f6079'); A.stroke('M 444 129.5 L 452 129.5', 1.1, '#4f6079'); A.end(); A.ink(rc, 1.1, INK); A.stroke('M 390 135 L 456 135', 1.1, STEEL['spec']); A.stroke('M 463 124 L 463 131', .9, STEEL['spec'])
    A.scuffs(rect(470, 121, 612, 140), 34, '#a9bccd', (2, 9), .32, .6, 3); A.scuffs(rect(385, 116, 612, 142), 26, STEEL['deep'], (2, 8), .35, .5, -6); A.ink(g, 1.9, INK)
    for x, y, r in ((493.8, 135, 4), (507.6, 132, 4.3), (544.8, 139, 4.3), (566.4, 120, 2.9), (619.6, 121.6, 2)):
        A.fill(circ(x, y+.9, r+1.5), STEEL['deep']); A.fill(circ(x, y, r), COVER['light']); A.fill(circ(x, y, r).difference(circ(x-.8, y-1.2, r)), COVER['shadow']); A.fill(circ(x-r*.3, y-r*.35, r*.36), COVER['spec']); A.ink(circ(x, y, r), .95, INK)
    fr = shape('M 373.5 100 L 381.5 100 L 381.5 136 L 375 136 L 373.5 132', .8); tube(fr, COVER, 100, 136, 374, 381, False); A.ink(fr, 1.3, INK); A.stroke('M 374.6 112 L 380 112', .8, INK, .8, .8); A.stroke('M 374.6 123 L 380 123', .8, INK, .8, .8)
    P['receiver'] = g.union(fr); A.end()
    part('bolt_cover')
    g = shape('M 398 78 L 596 78.6 Q 600.5 79 604 83 L 611 92.4 Q 620 96 622.6 106 Q 622 110 617 110 L 446 110 Q 441 109.6 439 106 Q 437 101.4 430 101.2 L 398 101.2', .8)
    A.cel(g, COVER, 0, 4, 1.6); A.clip(g); A.fill(rect(395, 76, 630, 80.6), COVER['shadow']); A.fill(shape('M 395 82 L 604 82 L 607 86.6 L 395 86.6'), COVER['light']); A.fill(rect(395, 92.4, 630, 97.4), COVER['light'])
    A.stroke('M 408 84 L 530 84', 1.9, COVER['spec']); A.stroke('M 538 84 L 562 84', 1.5, COVER['spec']); A.stroke('M 568 84 L 575 84', 1.1, COVER['spec']); A.stroke('M 410 94.7 L 470 94.7', 1.7, COVER['spec']); A.stroke('M 482 94.7 L 596 94.7', 2, COVER['spec']); A.stroke('M 611 96 Q 617 99 619 105', 1.1, COVER['spec'])
    A.scuffs(rect(405, 98, 615, 108), 40, '#c4d4e0', (2, 10), .32, .65, 0); A.scuffs(rect(405, 80, 605, 107), 30, COVER['shadow'], (2, 9), .35, .6, 2); A.end()
    A.stroke('M 399 91.4 L 611 92', 1.4, INK, .8, .6); A.stroke('M 603 82.4 Q 600 86 600.4 91.6', .7, INK, .4, .4); A.ink(g, 1.9, INK)
    bt = shape('M 612 92 L 616.6 92.6 L 622.4 98.4 L 619.6 100', .5); A.cel(bt, DARK, .8, 1); A.ink(bt, 1, INK); P['bolt_cover'] = g; A.end()
    # ---- pritsel
    part('rear_sight')
    g = shape('M 341 99.6 L 341 72 Q 342 69 346 68.6 L 353 68.4 Q 355 74 362 75 L 385 76.4 L 393 74.4 L 402.6 74.4 L 402.6 82 L 398.6 85 L 398.6 99.6', .8); A.cel(g, STEEL, 0, 5, 2, dx=3); A.clip(g); A.fill(shape('M 336 66 L 353 66 Q 355 76 364 77 L 406 78 L 406 81 L 360 80.6 Q 349 78 346 73 L 344.8 100 L 336 100'), STEEL['light']); A.stroke('M 366 78.6 L 390 79.2', 1.1, STEEL['spec']); A.stroke('M 343.2 76 L 343 92', 1.1, STEEL['spec']); A.fill(shape('M 361 82 L 376 82 L 364 97 L 349 97'), '#67788f'); A.end(); A.scuffs(rect(350, 82, 396, 96), 12, '#a9bccd', (2, 7), .3, .6, 2); A.ink(g, 1.7, INK)
    c = rect(381, 93, 399, 99.8, .5); A.cel(c, COVER, 1.4, 2.4); A.ink(c, 1.1, INK)
    A.fill(circ(346.4, 73.8, 2.2), DARK['base']); A.ink(circ(346.4, 73.8, 2.2), .8, INK)
    lf = shape('M 353 70 L 357 67 L 390 68.4 L 401 69 L 402.6 65 L 405.6 65.6 L 404.4 71.6 L 390 71.8 L 356 70.8', .3); A.cel(lf, STEEL, .9, 1.2); A.ink(lf, 1, INK)
    for x in (366, 371, 376, 381): A.stroke(f'M {x} 68.2 L {x} 70.4', .45, INK, .7, .7)
    for x, y, r in ((359.6, 69.6, 2.6), (391, 70, 4)): A.cel(circ(x, y, r), COVER, .8, 1.6); A.fill(circ(x-r*.2, y-r*.3, r*.35), COVER['spec']); A.ink(circ(x, y, r), 1.05, INK)
    P['rear_sight'] = g.union(lf); A.end()
    return A, P
