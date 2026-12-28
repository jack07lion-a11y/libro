"""Zarralar va mayda jonzotlar. Hammasi t ning funksiyasi (parallel render uchun)."""
import math, skia
from kit import *

def dust(cv, t, t0, x, y, n=12, s=1.0, c='#e8d0a8', dur=.8):
    u = (t-t0)/dur
    if not 0 <= u < 1: return
    r = rnd(int(x*7+y))
    for i in range(n):
        a = r.uniform(math.pi*.9, math.pi*2.1); d = r.uniform(30, 110)*s*(1-(1-u)**2)
        cv.drawCircle(x+math.cos(a)*d*1.4, y+math.sin(a)*d*.5-u*24, r.uniform(9, 24)*s*(1-u*.4), fill(c, .8*(1-u)))
def splash(cv, t, t0, x, y, s=1.0, n=26, dur=.9):
    u = (t-t0)/dur
    if not 0 <= u < 1: return
    r = rnd(int(x*3+y))
    for i in range(n):
        vx = r.uniform(-220, 220)*s; vy = r.uniform(-520, -180)*s; tt = u*dur
        cv.drawCircle(x+vx*tt, y+vy*tt+700*tt*tt*s, r.uniform(3, 9)*s*(1-u*.5), fill('#bfeeff', 1-u*u))
def stars(cv, t, x, y, r=60, n=5):
    for i in range(n):
        a = t*5+i*math.tau/n; px, py = x+math.cos(a)*r, y+math.sin(a)*r*.32
        pts = [(px+math.cos(k*math.pi/5-math.pi/2)*(17 if k % 2 == 0 else 7), py+math.sin(k*math.pi/5-math.pi/2)*(17 if k % 2 == 0 else 7)) for k in range(10)]
        cv.drawPath(poly(pts), fill('#ffe060')); cv.drawPath(poly(pts), stroke('#a86a10', 2.5))
def zzz(cv, t, x, y, s=1.0):
    for i in range(3):
        u = (t*.45+i/3) % 1
        px, py = x+u*70+math.sin(u*9)*10, y-u*120; h = (9+u*18)*s
        p = poly([(px-h, py-h), (px+h, py-h), (px-h, py+h), (px+h, py+h)], False)
        cv.drawPath(p, stroke('#2a3070', 8, 1-u)); cv.drawPath(p, stroke('#ffffff', 4, 1-u))
def heart(cv, t, t0, x, y, s=1.0):
    u = (t-t0)/1.8
    if not 0 <= u < 1: return
    cv.save(); cv.translate(x+math.sin(u*7)*8, y-u*110); k = s*min(1, u*5); cv.scale(k, k)
    p = skia.Path(); p.moveTo(0, 16); p.cubicTo(-34, -6, -18, -32, 0, -14); p.cubicTo(18, -32, 34, -6, 0, 16)
    cv.drawPath(p, fill('#ff5a7a', 1-u**3)); cv.drawPath(p, stroke('#8a1a3a', 3, 1-u**3)); cv.restore()
def sparkle(cv, t, x, y, rx, ry, n=10, seed=1, c='#fff6b0'):
    r = rnd(seed)
    for i in range(n):
        px, py = x+r.uniform(-rx, rx), y+r.uniform(-ry, ry); k = max(0, math.sin(t*r.uniform(3, 6)+i*2))
        s = 16*k
        cv.drawPath(poly([(px-s, py), (px-s*.2, py-s*.2), (px, py-s), (px+s*.2, py-s*.2), (px+s, py), (px+s*.2, py+s*.2), (px, py+s), (px-s*.2, py+s*.2)]), fill(c, k))
def leaves(cv, t, n=30, c=('#d8a030', '#c87028', '#a85a28'), x0=-200, x1=2100, speed=120, seed=9):
    r = rnd(seed)
    for i in range(n):
        x = (r.uniform(x0, x1)+t*r.uniform(30, 120)) % (x1-x0)+x0; y = (r.uniform(0, 1200)+t*speed*r.uniform(.6, 1.4)) % 1200 - 100
        x += math.sin(t*2+i)*30
        cv.drawPath(oval(x, y, 15, 8, t*90*r.uniform(-1, 1)+i*30), fill(c[i % len(c)]))
def butterfly(cv, t, x, y, c='#ff8ad0', s=1.0):
    k = abs(math.sin(t*14))
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for sd in (-1, 1):
        cv.drawPath(oval(sd*13*k, -6, 14*k+1, 13, sd*20), fill(c)); cv.drawPath(oval(sd*9*k, 8, 9*k+1, 9), fill(lite(c, .3)))
        cv.drawPath(oval(sd*13*k, -6, 14*k+1, 13, sd*20), stroke(dark(c, .5), 2))
    cv.drawLine(0, -12, 0, 14, stroke('#3a2030', 5)); cv.restore()
def bird(cv, t, x, y, s=1.0, c='#3a3a60', phase=0):
    k = math.sin(t*9+phase)
    p = skia.Path(); p.moveTo(x-24*s, y-14*k*s); p.quadTo(x-10*s, y-10*s-8*k*s, x, y); p.quadTo(x+10*s, y-10*s-8*k*s, x+24*s, y-14*k*s)
    cv.drawPath(p, stroke(c, 4*s))
def songbird(cv, t, x, y, s=1.0, face=-1, flying=False):
    cv.save(); cv.translate(x, y); cv.scale(s*face, s)
    shape(cv, oval(0, -14, 20, 16), '#48a0e8', '#1a4070', 2.6, .2)
    shape(cv, oval(14, -28, 12, 12), '#58b0f0', '#1a4070', 2.6, .15)
    cv.drawPath(poly([(24, -30), (38, -27), (24, -23)]), fill('#f0a020'))
    cv.drawCircle(17, -30, 3, fill('#101020'))
    k = math.sin(t*26) if flying else .2
    shape(cv, smooth([(-12, -18), (4, -16), (-20, -18-k*26)]), '#2a70c0', '#1a4070', 2.4, 0)
    cv.drawPath(poly([(-18, -14), (-34, -20), (-32, -8)]), fill('#2a70c0'))
    cv.restore()
def snail(cv, t, x, y):
    cv.save(); cv.translate(x, y)
    shape(cv, smooth([(-34, 0), (10, -12), (30, -26), (38, -14), (30, 2), (-10, 4)]), '#c8b060', '#5a4418', 2.6, .2)
    shape(cv, oval(-8, -24, 24, 22), '#d86a70', '#5a1a28', 3, .25)
    p = skia.Path(); p.moveTo(-8, -24)
    for i in range(30): a = i*.4; rr = i*.66; p.lineTo(-8+math.cos(a)*rr, -24+math.sin(a)*rr)
    cv.drawPath(p, stroke('#5a1a28', 2.4))
    for dx in (28, 36): cv.drawLine(dx, -22, dx+6, -42, stroke('#5a4418', 2.6)); cv.drawCircle(dx+6, -43, 4, fill('#2a1a10'))
    cv.restore()
def coin(cv, x, y, s=1.0, spin=0.0):
    w = max(2, 13*abs(math.cos(spin)))*s
    cv.drawPath(oval(x, y, w, 13*s), fill('#f8cc40')); cv.drawPath(oval(x, y, w, 13*s), stroke('#8a5a08', 2.4))
def dirt(cv, t, x, y, on, seed=4, c='#8a5a38'):
    if on <= 0: return
    r = rnd(seed)
    for i in range(34):
        u = (t*r.uniform(1.6, 2.6)+r.random()) % 1
        px = x - u*r.uniform(60, 250); py = y - math.sin(u*math.pi)*r.uniform(50, 200) + u*20
        cv.drawCircle(px, py, r.uniform(4, 13)*(1-u*.5), fill(r.choice([c, dark(c, .2), lite(c, .2)]), on))
def speed_lines(cv, x, y, dirx, n=6, l=130, a=.8):
    r = rnd(int(x) // 40)
    for i in range(n):
        yy = y-r.uniform(10, 150); xx = x-dirx*r.uniform(40, 90)
        cv.drawLine(xx, yy, xx-dirx*l*r.uniform(.5, 1), yy, stroke('#ffffff', r.uniform(3, 7), a))
def impact(cv, t, t0, x, y, s=1.0):
    u = (t-t0)/.28
    if not 0 <= u < 1: return
    for i in range(9):
        a = i*math.tau/9+.2; r0, r1 = (20+u*70)*s, (60+u*110)*s
        cv.drawLine(x+math.cos(a)*r0, y+math.sin(a)*r0, x+math.cos(a)*r1, y+math.sin(a)*r1, stroke('#fff8d0', 11*(1-u)*s))
def lantern(cv, x, y, s=1.0):
    cv.drawCircle(x, y+14*s, 120*s, fill('#ffc050', shader=rad((x, y+14*s), 120*s, ['#ffd060', '#ffd060'], None, [.55, 0]), blend=skia.BlendMode.kPlus))
    cv.drawLine(x, y-10*s, x, y+2*s, stroke('#3a2a18', 4))
    r = skia.Rect(x-13*s, y, x+13*s, y+30*s); cv.drawRoundRect(r, 7, 7, fill('#ffe890')); cv.drawRoundRect(r, 7, 7, stroke('#5a3a10', 3))
def fireflies(cv, t, n=26, seed=13, y0=450, y1=1000):
    r = rnd(seed)
    for i in range(n):
        x = r.uniform(0, 1920)+math.sin(t*r.uniform(.4, 1)+i)*60; y = r.uniform(y0, y1)+math.cos(t*r.uniform(.5, 1.2)+i)*40
        a = .5+.5*math.sin(t*3+i*1.7)
        cv.drawCircle(x, y, 14, fill('#e8ff80', .25*a, blur=8)); cv.drawCircle(x, y, 3.5, fill('#faffc0', a))
def rain(cv, t, n=240):
    r = rnd(19)
    for i in range(n):
        x = (r.uniform(0, 2300)-t*380) % 2300 - 150; y = (r.uniform(0, 1150)+t*1700*r.uniform(.85, 1.15)) % 1150 - 40
        cv.drawLine(x, y, x-11, y+46, stroke('#b8c8f0', 2.4, .45))
def log(cv, x0, y0, x1, y1, w=46):
    p = tube([(x0, y0), ((x0+x1)/2, (y0+y1)/2), (x1, y1)], [w, w*.96, w*.9])
    d = math.atan2(y1-y0, x1-x0)
    def grain(c):
        for k in (-.24, .05, .3):
            nx, ny = -math.sin(d)*w*k, math.cos(d)*w*k
            c.drawLine(x0+nx, y0+ny, x1+nx, y1+ny, stroke('#6a4024', 3, .7))
    shape(cv, p, '#a87048', '#4a2814', 3.4, .24, inside=grain)
    for x, y, k in ((x1, y1, .9),):
        shape(cv, oval(x, y, w*.22, w*.46*k, math.degrees(d)), '#e0b880', '#4a2814', 3, 0)
        cv.drawPath(oval(x, y, w*.1, w*.22, math.degrees(d)), stroke('#8a5a30', 2.4))
