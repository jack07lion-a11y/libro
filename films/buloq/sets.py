"""Joylar: vodiy, buloq va chinor, boy hovlisi, dara (qoya), so'qmoq, osmon. Hammasi parallaks qatlamli."""
import math, skia
from kit import *

class Cam:
    def __init__(c, x=960, y=540, z=1.0): c.x, c.y, c.z = x, y, z
    def layer(c, cv, d):
        cv.save(); z = 1+(c.z-1)*d
        cv.translate(W/2, H/2); cv.scale(z, z)
        cv.translate(-(960+(c.x-960)*d), -(540+(c.y-540)*d))

SKY = dict(
 morning=(['#6fb8e8', '#bfe3ee', '#ffe6bc'], '#fff2b0', (1480, 230)),
 noon=(['#4a9be0', '#9cd0ee', '#e8f4f0'], '#fffbe0', (1200, 150)),
 heat=(['#e8a860', '#f8cf80', '#ffeab0'], '#fff6c0', (960, 180)),
 evening=(['#5a4a90', '#e8786a', '#ffc070'], '#ffd070', (1550, 520)),
 night=(['#0a0e2e', '#1c2658', '#3a4a80'], '#eef2ff', (1500, 200)),
 storm=(['#181830', '#34345a', '#55557a'], '#c0c0e0', (1500, 100)),
 dawn=(['#3a4a90', '#c87aa0', '#ffc890'], '#ffe0a0', (420, 520)),
 gold=(['#6a9ad8', '#ffd9a0', '#ffedc0'], '#fff0a0', (500, 250)),
)

def sky(cv, cam, kind, t):
    cols, sc, (sx, sy) = SKY[kind]
    cv.drawRect(skia.Rect(0, 0, W, H), fill('#000000', shader=lin((0, -100), (0, 900), cols)))
    cam.layer(cv, .06)
    if kind in ('night', 'storm'):
        r = rnd(5)
        if kind == 'night':
            for i in range(230):
                x, y = r.uniform(-200, 2100), r.uniform(-100, 620); s = r.uniform(.8, 2.6)
                cv.drawCircle(x, y, s, fill('#ffffff', .5+.4*math.sin(t*r.uniform(1, 3)+i)))
    cv.drawCircle(sx, sy, 300, fill('#fff', shader=rad((sx, sy), 300, [sc, sc], None, [.55 if kind != 'storm' else .1, 0])))
    if kind == 'night':
        cv.drawCircle(sx, sy, 58, fill('#eef2ff'))
        for dx, dy, rr in ((-18, -10, 12), (16, 14, 9), (6, -24, 6)): cv.drawCircle(sx+dx, sy+dy, rr, fill('#c8d0ee'))
    elif kind != 'storm':
        big = 96 if kind == 'heat' else 66
        cv.drawCircle(sx, sy, big, fill(sc))
        if kind == 'heat':
            for i in range(16):
                a = i*math.tau/16 + t*.12; r0, r1 = big+18, big+70+26*math.sin(t*3+i*2)
                cv.drawLine(sx+math.cos(a)*r0, sy+math.sin(a)*r0, sx+math.cos(a)*r1, sy+math.sin(a)*r1, stroke('#fff6c0', 9, .6))
    cv.restore()

def cloud(cv, x, y, s, c, a=.95):
    p = skia.Path()
    for dx, dy, r in ((-90, 10, 45), (-40, -18, 62), (30, -26, 72), (95, 4, 50), (20, 16, 60), (-10, 20, 55)):
        p.addCircle(x+dx*s, y+dy*s, r*s)
    p = skia.Simplify(p) or p
    cv.drawPath(p, fill('#fff', a, shader=lin((x, y-80*s), (x, y+75*s), [lite(c, .5), c])))

def clouds(cv, cam, t, c='#f4f0f4', n=6, speed=9, d=.12, a=.9):
    cam.layer(cv, d); r = rnd(11)
    for i in range(n):
        x = (r.uniform(0, 2600) + t*speed*r.uniform(.6, 1.4)) % 2600 - 350
        cloud(cv, x, r.uniform(90, 330), r.uniform(.55, 1.15), c, a)
    cv.restore()

def ridge(cv, seed, base, amp, color, n=14, x0=-600, x1=2520, snow=None, sharp=True, haze=None):
    r = rnd(seed); pts = []
    for i in range(n+1):
        x = x0 + (x1-x0)*i/n + r.uniform(-30, 30)
        y = base - (amp*r.uniform(.55, 1) if i % 2 else amp*r.uniform(0, .3))
        pts.append((x, y))
    path = poly(pts + [(x1, 1300), (x0, 1300)]) if sharp else smooth(pts + [(x1, 1300), (x0, 1300)], True, 1/7)
    cv.drawPath(path, fill('#fff', shader=lin((0, base-amp), (0, base+160), [color, haze or lite(color, .35)])))
    if sharp:
        cv.save(); cv.clipPath(path, doAntiAlias=True)
        for i in range(1, n, 2):
            x, y = pts[i]; nx, ny = pts[i+1]
            cv.drawPath(poly([(x, y), (nx, ny), (nx, ny+300), (x+40, base+200), (x+8, y+90)]), fill('#2a2450', .16))
            if snow:
                cv.drawPath(poly([(x-130, y+86), (x, y-4), (x+130, y+86), (x+64, y+56), (x+30, y+90), (x-12, y+52), (x-52, y+94), (x-78, y+62)]), fill(snow, .95))
        cv.restore()

def tree(cv, x, y, h, leaf, t, seed=1, dry=0.0, trunk='#7a5236'):
    r = rnd(seed); sway = math.sin(t*1.1+seed)*h*.012
    tk = tube([(x, y), (x-h*.02, y-h*.3), (x+h*.02+sway*.4, y-h*.55)], [h*.13, h*.08, h*.05])
    shape(cv, tk, trunk, dark(trunk, .5), 2.5, .25)
    for dx, dy in ((-.2, -.55), (.22, -.62), (.03, -.75)):
        cv.drawLine(x, y-h*.4, x+h*dx+sway, y+h*dy, stroke(trunk, h*.035))
    if dry < .85:
        for dx, dy, rr in ((-.23, -.62, .2), (.24, -.66, .2), (0, -.86, .25), (-.1, -.68, .22), (.12, -.72, .22)):
            k = rr*(1-dry*.7)
            shape(cv, oval(x+h*dx+sway, y+h*dy, h*k*1.12, h*k), mix(leaf, '#b8862e', dry), None, 0, .2, hi=.2)

def poplar(cv, x, y, h, leaf, t, dry=0.0):
    sw = math.sin(t*1.3+x)*7
    cv.drawLine(x, y, x, y-h*.3, stroke('#6a4a34', h*.04))
    p = smooth([(x+sw, y-h), (x+h*.12+sw*.5, y-h*.6), (x+h*.1, y-h*.2), (x, y-h*.14), (x-h*.1, y-h*.2), (x-h*.12+sw*.5, y-h*.6)])
    shape(cv, p, mix(leaf, '#a8802e', dry), None, 0, .24)

def house(cv, x, y, s, wall='#f2dcb4', roof='#b8603c', lit_=False):
    shape(cv, poly([(x-60*s, y), (x-60*s, y-70*s), (x+60*s, y-70*s), (x+60*s, y)]), wall, dark(wall, .45), 2.2, .18, hi=0)
    shape(cv, poly([(x-76*s, y-66*s), (x-30*s, y-116*s), (x+44*s, y-116*s), (x+76*s, y-66*s)]), roof, dark(roof, .5), 2.2, .18)
    for dx in (-30, 26):
        cv.drawRoundRect(skia.Rect(x+(dx-10)*s, y-52*s, x+(dx+12)*s, y-24*s), 9*s, 9*s, fill('#ffd870' if lit_ else '#5a3a2a'))
    cv.drawRoundRect(skia.Rect(x-7*s, y-36*s, x+9*s, y), 8*s, 8*s, fill('#6a4028'))

def grass(cv, seed, y0, y1, n, color, t, x0=-500, x1=2420, h=(14, 34), flowers=0, wind=1.0):
    r = rnd(seed)
    p = skia.Path()
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); hh = r.uniform(*h); sw = math.sin(t*1.8+x*.012)*hh*.18*wind
        for k in (-1, 0, 1):
            p.moveTo(x+k*5-3, y); p.quadTo(x+k*7, y-hh*.6, x+k*hh*.35+sw, y-hh*(1-abs(k)*.3)); p.quadTo(x+k*7+4, y-hh*.5, x+k*5+3, y)
    cv.drawPath(p, fill(color))
    for i in range(flowers):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); c = r.choice(['#ff6a78', '#ffd040', '#ffffff', '#b080ff', '#ff9a40'])
        sw = math.sin(t*1.8+x*.012)*3*wind
        cv.drawLine(x, y, x+sw, y-22, stroke('#3f7a3a', 3))
        for k in range(5):
            a = k*math.tau/5
            cv.drawCircle(x+sw+math.cos(a)*7, y-24+math.sin(a)*5, 5.5, fill(c))
        cv.drawCircle(x+sw, y-24, 4, fill('#ffb020'))

def ground(cv, lush, y=860, seed=3):
    top = mix('#c89a5a', '#8cc258', lush); bot = mix('#8a5e3a', '#4a8a40', lush)
    p = smooth([(-600, y+10), (-100, y-14), (500, y+4), (1100, y-12), (1700, y+6), (2520, y-10), (2520, 1400), (-600, 1400)], True, 1/8)
    cv.drawPath(p, fill('#fff', shader=lin((0, y), (0, 1180), [top, bot])))
    r = rnd(seed)
    for i in range(70):
        x, yy = r.uniform(-500, 2420), r.uniform(y+20, 1180)
        cv.drawPath(oval(x, yy, r.uniform(20, 90), r.uniform(4, 11)), fill(dark(top, .2), .22))
    if lush < .7:
        a = (.7-lush)/.7
        r = rnd(seed+7)
        for i in range(46):
            x, yy = r.uniform(-300, 2220), r.uniform(y+40, 1150)
            p = skia.Path(); p.moveTo(x, yy)
            for k in range(4):
                x += r.uniform(14, 48); yy += r.uniform(-16, 16); p.lineTo(x, yy)
                if k % 2: p.lineTo(x+r.uniform(-20, 20), yy+r.uniform(14, 30)); p.moveTo(x, yy)
            cv.drawPath(p, stroke('#5a3420', 3.2, a*.8))

def water_path(cv, path, t, flow=(1, 0), deep='#2f8fc8', light='#8ee0f0'):
    b = path.computeTightBounds()
    cv.drawPath(path, fill('#fff', shader=lin((0, b.top()), (0, b.bottom()+1), [light, deep])))
    cv.save(); cv.clipPath(path, doAntiAlias=True)
    r = rnd(21)
    n = int(max(8, b.width()*b.height()/4200))
    for i in range(min(n, 130)):
        x = b.left() + (r.random()*b.width() + flow[0]*t*90*r.uniform(.7, 1.3)) % max(b.width(), 1)
        y = b.top() + (r.random()*b.height() + flow[1]*t*90*r.uniform(.7, 1.3)) % max(b.height(), 1)
        l = r.uniform(12, 44); a = .25+.3*math.sin(t*3+i)
        cv.drawLine(x, y, x+l*(1 if flow[0] else .15), y+l*(flow[1]*1.0), stroke('#ffffff', 3, a))
    cv.restore()
    cv.drawPath(path, stroke('#d8fbff', 3, .7))

def far_world(cv, cam, t, lush, kind='morning', village=True, snow=True):
    night = kind == 'night'
    cam.layer(cv, .18); ridge(cv, 2, 640, 330, mix('#7a8ac0', '#5a6090', 0), snow='#f4f8ff' if snow else None); cv.restore()
    cam.layer(cv, .3); ridge(cv, 9, 710, 230, mix('#8a86a8', '#6a94a0', lush), n=18); cv.restore()
    cam.layer(cv, .45)
    ridge(cv, 4, 760, 130, mix('#c09868', '#6aa868', lush), n=12, sharp=False)
    for i, x in enumerate((-200, -60, 180, 560, 610, 1180, 1420, 1500, 1880, 2150)):
        poplar(cv, x, 742+(i % 3)*14, 130+(i*37) % 70, '#3f8050', t, 1-lush)
    if village:
        for x, y, s, w, rf in ((300, 752, .8, '#f2dcb4', '#b8603c'), (420, 768, .62, '#e8c8a0', '#8a5a90'), (1290, 748, .7, '#f6e4c4', '#c8703a'), (1700, 764, .85, '#ead0a8', '#4a7a9a')):
            house(cv, x, y, s, w, rf, night or kind == 'evening')
    cv.restore()

# ------------------------------------------------------------ JOYLAR
def valley(cv, cam, t, lush=1.0, kind='morning', stream=1.0, village=True):
    sky(cv, cam, kind, t); clouds(cv, cam, t, '#6a6a98' if kind == 'night' else '#f6eef4', 5 if lush > .5 else 2)
    far_world(cv, cam, t, lush, kind, village)
    cam.layer(cv, .7)
    ridge(cv, 14, 830, 90, mix('#b88a50', '#76b454', lush), n=10, sharp=False)
    if stream > .02:
        p = smooth([(1120, 752), (1150, 752), (1080, 800), (1240, 860), (1080, 960), (1180, 1300), (800, 1300), (940, 960), (1130, 866), (980, 800)])
        cv.save(); cv.translate((1-stream)*40, 0); water_path(cv, p, t, (0, 1)); cv.restore()
    for i, x in enumerate((-180, 120, 700, 1560, 1960)):
        tree(cv, x, 830+(i % 2)*30, 230+(i*53) % 80, '#4a9a48', t, i+2, 1-lush)
    cv.restore()
    cam.layer(cv, 1)
    p = smooth([(-600, 900), (300, 872), (800, 900), (900, 1010), (760, 1400), (-600, 1400)], True, 1/8)
    q = smooth([(1500, 880), (2000, 896), (2520, 870), (2520, 1400), (1400, 1400), (1340, 990)], True, 1/8)
    g = mix('#b8884c', '#7ab64c', lush)
    for s in (p, q): shape(cv, s, g, dark(g, .35), 3, .18, off=18)
    mid = smooth([(560, 902), (900, 884), (1300, 890), (1560, 884), (1600, 935), (1100, 948), (600, 946)], True, 1/8)
    shape(cv, mid, g, None, 0, .12, off=14)
    grass(cv, 8, 900, 1080, 70, mix('#a87a40', '#4f9a3e', lush), t, -500, 760, flowers=int(30*lush))
    grass(cv, 9, 900, 1080, 70, mix('#a87a40', '#4f9a3e', lush), t, 1480, 2420, flowers=int(30*lush))
    cv.restore()

def chinor(cv, t, lush, x=420, y=880):
    """ulkan chinor"""
    sw = math.sin(t*.8)*8
    for dx, dy, rr in ((-260, -600, 190), (60, -720, 230), (330, -610, 190), (-90, -560, 200), (190, -540, 160)):
        if lush > .15:
            c = mix(mix('#b8782a', '#2f6a3c', sm(lush*1.3)), '#000000', 0)
            shape(cv, oval(x+dx+sw*.6, y+dy, rr*(.55+.45*lush), rr*.66*(.55+.45*lush)), c, None, 0, .25, off=36, hi=.12)
    trunk = smooth([(x-190, y+20), (x-96, y-60), (x-78, y-300), (x-110, y-470), (x-270, y-590), (x-236, y-606), (x-66, y-520), (x-20, y-640), (x+28, y-640), (x+32, y-500), (x+230, y-610), (x+262, y-590), (x+96, y-440), (x+88, y-260), (x+108, y-60), (x+210, y+16), (x+60, y+6), (x, y+26), (x-70, y+2)], True, 1/8)
    def bark(c):
        r = rnd(31)
        for i in range(34):
            bx, by = x+r.uniform(-90, 90), y-r.uniform(0, 520)
            c.drawPath(oval(bx, by, r.uniform(7, 22), r.uniform(18, 46), r.uniform(-20, 20)), fill(r.choice(['#c8a888', '#8a6248', '#e0c8a8']), .55))
    shape(cv, trunk, '#a67e60', '#4a2e22', 4, .3, off=44, inside=bark)
    cv.drawPath(oval(x-10, y-220, 30, 46), fill('#3a2418'))
    r = rnd(41)
    for i in range(int(130*lush)):
        dx, dy = r.uniform(-400, 450), r.uniform(-790, -470)
        lx, ly = x+dx+sw*r.uniform(.5, 1.4)+math.sin(t*2+i)*3, y+dy
        cv.drawPath(oval(lx, ly, 17, 10, r.uniform(-60, 60)+math.sin(t*2.3+i)*9), fill(r.choice(['#4f9a48', '#6ab850', '#3a8040', '#86c858'])))

def basin(cv, t, water, x=1130, y=900):
    """tosh hovuzcha va tog'dan keluvchi tarnov"""
    # tosh devor + tarnov
    for i, (dx, dy, w, h) in enumerate(((150, -250, 90, 60), (205, -180, 100, 70), (120, -150, 95, 62), (190, -90, 120, 74), (100, -60, 92, 62), (230, -20, 110, 70))):
        shape(cv, smooth([(x+dx-w*.6, y+dy), (x+dx-w*.3, y+dy-h*.6), (x+dx+w*.4, y+dy-h*.5), (x+dx+w*.6, y+dy+h*.1), (x+dx+w*.2, y+dy+h*.5), (x+dx-w*.4, y+dy+h*.45)]), ['#a8a0a8', '#948c9c', '#b4aaa8'][i % 3], '#4a4258', 3, .25)
    sp = poly([(x+170, y-218), (x+40, y-188), (x+44, y-168), (x+180, y-190)])
    shape(cv, sp, '#9a6a44', '#4a2c1c', 3, .2)
    back = oval(x, y-62, 170, 34)
    shape(cv, back, '#8e8698', '#453c56', 3.5, .2)
    inner = oval(x, y-60, 148, 25)
    cv.drawPath(inner, fill('#5a4a52'))
    if water > .03:
        cv.save(); cv.clipPath(inner, doAntiAlias=True)
        water_path(cv, oval(x, y-60+(1-water)*30, 150, 26), t, (1, 0)); cv.restore()
    if water > .3:
        wx = x+44; wd = 14*clamp((water-.3)/.7)+3
        p = skia.Path(); p.moveTo(wx, y-180); p.quadTo(wx-34, y-176, wx-36+math.sin(t*23)*2, y-62)
        cv.drawPath(p, stroke('#8ee0f0', wd, .9)); cv.drawPath(p, stroke('#ffffff', wd*.3, .8))
        for i in range(8):
            u = (t*2+i*.125) % 1
            cv.drawCircle(wx-36+math.cos(i*2.4)*u*34, y-64-math.sin(u*math.pi)*26, 3.5*(1-u)+1, fill('#e8fdff', .9))
    front = smooth([(x-170, y-60), (x-150, y+2), (x-60, y+20), (x+70, y+20), (x+152, y+2), (x+170, y-60), (x+120, y-38), (x, y-28), (x-120, y-38)], True, 1/8)
    def st(c):
        for k in range(-3, 4):
            c.drawLine(x+k*48, y-44, x+k*44+6, y+20, stroke('#5a5070', 3.5, .7))
        c.drawLine(x-170, y-14, x+170, y-14, stroke('#5a5070', 3, .5))
    shape(cv, front, '#a49aa8', '#453c56', 3.5, .22, inside=st)

def spring(cv, cam, t, lush=1.0, water=1.0, kind='morning'):
    sky(cv, cam, kind, t); clouds(cv, cam, t, '#6a6a98' if kind == 'night' else '#f6eef4', 4 if lush > .5 else 1)
    far_world(cv, cam, t, lush, kind)
    cam.layer(cv, .75)
    ridge(cv, 24, 850, 70, mix('#bc9058', '#80bc58', lush), n=10, sharp=False)
    for i, x in enumerate((-120, 800, 1640, 1900, 2160)): tree(cv, x, 848+(i % 2)*16, 200+(i*47) % 90, '#56a44c', t, i+12, 1-lush)
    cv.restore()
    cam.layer(cv, 1)
    ground(cv, lush, 860)
    chinor(cv, t, lush, 300, 872)
    basin(cv, t, water, 1150, 882)
    grass(cv, 4, 880, 920, 60, mix('#a87a40', '#56a040', lush), t, h=(10, 24), flowers=int(16*lush))
    cv.restore()

def spring_front(cv, cam, t, lush=1.0):
    cam.layer(cv, 1.25)
    grass(cv, 17, 1100, 1200, 46, mix('#7a5228', '#2f6a30', lush), t, -500, 2420, h=(50, 120), flowers=int(12*lush))
    cv.restore()

def palace(cv, cam, t, kind='heat', gate=0.0, lush=0.0, front=False):
    """boyning hovlisi: koshinli peshtoq, darvoza. front=True: faqat panjara"""
    if front:
        cam.layer(cv, 1)
        for side in (-1, 1):
            ox = 960 + side*(20 + gate*190)
            for i in range(4):
                x = ox + side*(i*74+10)
                cv.drawLine(x, 560+abs(i-3)*9, x, 912, stroke('#8a5a18', 12)); cv.drawLine(x-2, 560+abs(i-3)*9, x-2, 912, stroke('#f0c050', 6))
                cv.drawCircle(x, 552+abs(i-3)*9, 11, fill('#f0c050'))
            for yy in (640, 860):
                cv.drawLine(ox, yy, ox+side*250, yy, stroke('#8a5a18', 17)); cv.drawLine(ox, yy-3, ox+side*250, yy-3, stroke('#f0c050', 7))
        cv.restore(); return
    sky(cv, cam, kind, t); clouds(cv, cam, t, '#f8e8d0', 2)
    far_world(cv, cam, t, lush, kind, village=False, snow=False)
    cam.layer(cv, .85)
    wall = '#e8cfa0'
    for x0, x1 in ((-400, 640), (1280, 2320)):
        shape(cv, poly([(x0, 900), (x0, 520), (x1, 520), (x1, 900)]), wall, '#8a6a48', 3, .14, off=26)
        for x in range(int(x0)+60, int(x1)-40, 150):
            cv.drawPath(smooth([(x, 860), (x, 700), (x+45, 640), (x+90, 700), (x+90, 860)], True, 1/10), fill(dark(wall, .18)))
        cv.drawRect(skia.Rect(x0, 540, x1, 590), fill('#1c7ab0'))
        for x in range(int(x0)+20, int(x1), 50):
            cv.drawPath(poly([(x, 565), (x+18, 545), (x+36, 565), (x+18, 585)]), fill('#f4e8c0'))
    for x in (600, 1320):
        shape(cv, poly([(x-70, 900), (x-60, 240), (x+60, 240), (x+70, 900)]), '#dcc290', '#7a5a40', 3.5, .22, off=34)
        for yy in (320, 520, 720): cv.drawRect(skia.Rect(x-64, yy, x+64, yy+36), fill('#1c8ab8'))
        shape(cv, smooth([(x-72, 240), (x-60, 170), (x, 110), (x+60, 170), (x+72, 240)], True, 1/9), '#1f93bc', '#0e4a66', 3.5, .25)
        cv.drawLine(x, 112, x, 60, stroke('#f0c050', 7)); cv.drawCircle(x, 56, 11, fill('#f0c050'))
    top = poly([(660, 900), (660, 300), (1260, 300), (1260, 900)])
    arch = skia.Path(); arch.moveTo(730, 900); arch.lineTo(730, 610); arch.cubicTo(730, 480, 880, 470, 960, 390); arch.cubicTo(1040, 470, 1190, 480, 1190, 610); arch.lineTo(1190, 900); arch.close()
    face = skia.Op(top, arch, skia.PathOp.kDifference_PathOp)
    def tiles(c):
        for yy in range(320, 900, 46):
            for x in range(670, 1260, 46):
                k = (x//46+yy//46) % 3
                c.drawPath(poly([(x+20, yy), (x+40, yy+20), (x+20, yy+40), (x, yy+20)]), fill(['#2aa0c8', '#f4e8c0', '#155a88'][k], .9))
    cv.drawPath(arch, fill('#6a4a44'))
    cv.save(); cv.clipPath(arch, doAntiAlias=True)
    cv.drawRect(skia.Rect(700, 640, 1220, 900), fill('#a8805c'))
    for x, y, s in ((790, 800, 1), (880, 790, 1.25), (1060, 795, 1.15), (1140, 805, .9), (840, 870, .9), (1100, 870, 1.1), (960, 760, .8)):
        jug(cv, x, y, s)
    cv.restore()
    shape(cv, face, '#1c6a9a', '#0c3654', 4, .12, inside=tiles)
    cv.drawPath(arch, stroke('#f0c050', 9))
    cv.restore()
    cam.layer(cv, 1)
    ground(cv, lush, 896, 13)
    cv.restore()

def jug(cv, x, y, s=1.0, color='#c87840', broken=0.0, water=1.0):
    p = smooth([(x-14*s, y-86*s), (x+14*s, y-86*s), (x+12*s, y-66*s), (x+42*s, y-38*s), (x+30*s, y-4*s), (x, y+2*s), (x-30*s, y-4*s), (x-42*s, y-38*s), (x-12*s, y-66*s)], True, 1/7)
    def band(c):
        c.drawRect(skia.Rect(x-50*s, y-44*s, x+50*s, y-32*s), fill('#2aa0c8'))
    shape(cv, p, color, dark(color, .55), 3, .24, inside=band)
    cv.drawPath(oval(x, y-86*s, 17*s, 6*s), fill(dark(color, .25)))
    h = skia.Path(); h.moveTo(x+12*s, y-76*s); h.quadTo(x+50*s, y-72*s, x+38*s, y-42*s)
    cv.drawPath(h, stroke(dark(color, .2), 7*s))
    if broken > .02:
        c = skia.Path(); c.moveTo(x-6*s, y-60*s); c.lineTo(x+10*s, y-44*s); c.lineTo(x-2*s, y-30*s); c.lineTo(x+14*s, y-8*s)
        cv.drawPath(c, stroke('#3a1c14', 4, broken))

def cup(cv, x, y, water=1.0, s=1.0):
    p = smooth([(x-20*s, y-20*s), (x+20*s, y-20*s), (x+14*s, y+10*s), (x, y+15*s), (x-14*s, y+10*s)], True, 1/9)
    shape(cv, p, '#5aa8d8', '#1c4a70', 2.8, .22)
    cv.drawPath(oval(x, y-20*s, 20*s, 6*s), fill('#dff6ff' if water > .05 else '#2a5a7a'))
    cv.drawPath(oval(x, y-20*s, 20*s, 6*s), stroke('#1c4a70', 2.4))
    cv.drawLine(x-16*s, y-2*s, x+16*s, y-2*s, stroke('#fff0c0', 4))

def leafcup(cv, x, y, s=1.0):
    p = smooth([(x-34*s, y-18*s), (x, y-8*s), (x+38*s, y-22*s), (x+18*s, y+12*s), (x-14*s, y+12*s)], True, 1/8)
    shape(cv, p, '#5aaa48', '#245a28', 3, .2)
    cv.drawPath(oval(x+1*s, y-13*s, 25*s, 7*s), fill('#a8ecff'))

def sprout(cv, x, y, grow=0.0, droop=0.0, t=0.0):
    """grow 0: ko'chat; 1: daraxtcha"""
    sw = math.sin(t*2)*3*(1-droop)
    c = mix('#62c048', '#a89038', droop)
    if grow < .5:
        h = 46+grow*200
        tip = (x+sw+droop*34, y-h*(1-droop*.55))
        p = skia.Path(); p.moveTo(x, y); p.quadTo(x+droop*4, y-h*.75, *tip)
        cv.drawPath(p, stroke(dark(c, .25), 7))
        for sd in (-1, 1):
            a = sd*(34+droop*96) if sd > 0 else -34-droop*20
            cv.save(); cv.translate(*tip); cv.rotate(a)
            shape(cv, smooth([(0, 0), (sd*6-12, -20), (0, -40), (12, -18)]), c, dark(c, .45), 2.6, .2)
            cv.restore()
    else:
        tree(cv, x, y, 140+(grow-.5)*520, '#4fae48', t, 77)
    cv.drawPath(oval(x, y+3, 30, 9), fill('#5a3a24', .8))

# ------------------------------------------------------------ DARA (qoya)
def boulder(cv, x, y, r, rot=0.0, crack=0.0, t=0.0):
    cv.save(); cv.translate(x, y); cv.rotate(rot)
    pts = []
    rr = rnd(55)
    for i in range(15):
        a = i*math.tau/15; k = rr.uniform(.86, 1.08)
        pts.append((math.cos(a)*r*k*1.04, math.sin(a)*r*k))
    p = smooth(pts, True, 1/11)
    def facet(c):
        q = rnd(56)
        for i in range(16):
            px, py = q.uniform(-r, r), q.uniform(-r, r); s = q.uniform(r*.1, r*.34)
            c.drawPath(poly([(px-s, py), (px-s*.2, py-s*.7), (px+s*.8, py-s*.2), (px+s*.3, py+s*.5)]), fill(q.choice(['#b0a6b8', '#5a5070', '#8a8098']), .5))
        c.drawPath(smooth([(-r*.9, -r*.5), (-r*.3, -r*.96), (r*.5, -r*.86), (r*.2, -r*.66), (-r*.34, -r*.56)]), fill('#6a9a48', .75))
        if crack > 0:
            path = skia.Path(); path.moveTo(-r*.16, r*1.05); path.lineTo(-r*.04, r*.6); path.lineTo(-r*.2, r*.36); path.lineTo(-r*.02, r*.02); path.lineTo(-r*.1, -r*.3)
            c.drawPath(path, stroke('#241a34', 4+crack*7, min(1, crack*2)))
    shape(cv, p, '#8c8298', '#342c48', 5, .32, off=r*.2, inside=facet)
    cv.restore()

def gorge(cv, cam, t, rock=(1000, 690), rot=0.0, kind='noon', water=1.0, flood=0.0, crack=.3, pebbles=0, last=True, trickle=1.0, lush=.15, rockon=True):
    sky(cv, cam, kind, t); clouds(cv, cam, t, '#6a6a98' if kind == 'night' else '#f6eef4', 3)
    cam.layer(cv, .2); ridge(cv, 61, 560, 330, '#8a80b0', snow='#f4f8ff'); cv.restore()
    cam.layer(cv, .55)
    ridge(cv, 63, 640, 190, mix('#b08868', '#7a9a78', lush), n=16)
    cv.restore()
    cam.layer(cv, 1)
    # to'g'on ortidagi ko'l (chapda, yuqorida)
    lvl = 640 + (1-water)*220
    water_path(cv, smooth([(-600, lvl), (300, lvl-6), (900, lvl+4), (1000, 900), (-600, 900)], True, 1/12), t, (1, 0), '#2a6aa8', '#7ac8e8')
    # qoyalar devori
    wc = '#a8786a'
    left = poly([(-600, -300), (40, -300), (110, 140), (60, 300), (170, 470), (120, 640), (-600, 700)])
    right = poly([(2520, -300), (1720, -300), (1640, 120), (1720, 300), (1600, 460), (1680, 640), (1560, 900), (2520, 940)])
    for p, sd in ((left, 1), (right, -1)):
        def strata(c, sd=sd):
            r = rnd(64+sd)
            for i in range(26):
                yy = -280+i*48+r.uniform(-12, 12)
                c.drawLine(-600, yy, 2520, yy+r.uniform(-40, 40), stroke(r.choice(['#c89880', '#8a5a58', '#b88470']), r.uniform(6, 20), .5))
        shape(cv, p, wc, '#4a2c34', 4, .26, off=60, inside=strata)
    # yer: toshli maydon
    g = smooth([(-600, 888), (100, 870), (700, 884), (900, 872), (1500, 890), (2520, 870), (2520, 1400), (-600, 1400)], True, 1/9)
    cv.drawPath(g, fill('#fff', shader=lin((0, 870), (0, 1150), ['#c8a07a', '#8a6250'])))
    cv.drawPath(g, stroke('#6a4638', 3))
    r = rnd(66)
    for i in range(60):
        x, y = r.uniform(-500, 2400), r.uniform(900, 1150); s = r.uniform(6, 20)
        shape(cv, oval(x, y, s*1.4, s*.8), r.choice(['#b09a90', '#9a8480', '#c0a890']), None, 0, .3, hi=.2)
    # to'g'on toshlari (chap tomon)
    for x, y, s in ((60, 850, 90), (200, 868, 78), (340, 872, 66), (470, 878, 54), (590, 882, 44), (700, 884, 36)):
        boulder(cv, x, y, s, x % 40-20)
    # katta qoya
    x, y = rock
    if rockon:
        boulder(cv, x, y, 215, rot, crack, t)
        if trickle > .02 and water > .2 and flood < .05:
            p = skia.Path(); p.moveTo(x-30, y+100); p.quadTo(x-20, y+170, x-36, y+196)
            cv.drawPath(p, stroke('#9ae4f4', 6*trickle, .9))
            for i in range(5):
                u = (t*1.6+i*.2) % 1
                cv.drawCircle(x-36+i*3, y+192+u*10, 3.5*(1-u)+1, fill('#dffaff', .9))
            cv.drawPath(oval(x-44, y+204, 60*trickle, 8), fill('#7ac8e8', .8))
    # ostidagi tiqin tosh
    if last and rockon:
        boulder(cv, x+170, y+174, 40, 14)
    # yig'ilgan toshchalar
    r = rnd(67)
    for i in range(int(pebbles)):
        row = int((math.sqrt(8*i+1)-1)/2); k = i-row*(row+1)//2
        px = 1420 + (k-row/2)*46 + r.uniform(-4, 4); py = 888 - (7-row)*30 if pebbles > 20 else 888-(max(0, int((math.sqrt(8*pebbles+1)-1)/2)-row))*28
        shape(cv, oval(px, py, 27, 19, r.uniform(-20, 20)), r.choice(['#b0a6b8', '#8a8098', '#c0a890']), '#40344a', 2.6, .3)
    cv.restore()

def flood(cv, cam, t, amt, x=1000, y=884):
    """to'g'on ochilganda toshqin"""
    if amt <= 0: return
    cam.layer(cv, 1)
    k = clamp(amt)
    front = lerp(x-200, 2500, k)
    h = 90+160*math.sin(min(k*1.3, 1)*math.pi)
    pts = [(-600, y-h*.6)]
    for i in range(9):
        px = lerp(x-260, front, i/8)
        pts.append((px, y-h*(1-.55*(i/8)) + math.sin(t*9+i*1.7)*16))
    pts += [(front+70, y+20), (front+40, 1200), (-600, 1200)]
    water_path(cv, smooth(pts, True, 1/7), t*3.5, (1, 0), '#1f7ab8', '#a8ecf8')
    r = rnd(71)
    for i in range(110):
        u = (r.random()+t*r.uniform(.8, 1.8)) % 1
        px = front - r.uniform(0, 420) + u*130; py = y-h*r.uniform(.3, .9) - math.sin(u*math.pi)*r.uniform(30, 190)
        cv.drawCircle(px, py, r.uniform(4, 15)*(1-u*.7), fill('#f0fdff', .85*(1-u*.6)))
    cv.restore()
