"""O'zimizning uy: ichi, tashqarisi, atrofi. 1 birlik = 1 metr, old tomoni -Y.
python3 house.py <chiqish papka>  -> Uy.blend, uy_raw.glb (qavatlar alohida: tom, tepa, past, hovli)"""
import bpy, math, random, sys, os
from mathutils import Vector, Matrix
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS, PARTS, MESH = {}, {}, {}
G = 'past'
def mat(n, c, r=.75):
    if n not in MATS:
        m = bpy.data.materials.new(n); m.use_nodes = True
        b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; MATS[n] = m
    return MATS[n]
for n, c in dict(devor=(.80, .72, .58), ichki=(.62, .70, .70), xona=(.16, .33, .40), pol=(.33, .18, .08), tom=(.36, .09, .06), yog=(.45, .26, .11), oq=(.82, .81, .76),
    qizil=(.55, .05, .04), kok=(.05, .16, .46), yashil=(.09, .30, .10), sariq=(.80, .52, .04), pushti=(.70, .24, .26), jigar=(.13, .06, .03), qora=(.03, .03, .035),
    temir=(.30, .31, .33), mato=(.50, .40, .28), maysa=(.13, .27, .06), yol=(.09, .09, .10), tosh=(.40, .38, .34), barg=(.08, .24, .06), barg2=(.17, .32, .05),
    bulut=(.90, .91, .93), tepa=(.12, .23, .12), oyna=(.35, .55, .70)).items(): mat(n, c)

def base(kind, *a):
    key = (kind, a)
    if key not in MESH:
        import bmesh
        bm = bmesh.new()
        if kind == 'box':
            bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=a[:3], verts=bm.verts)
            if a[3] > 0: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=a[3], segments=2, affect='EDGES', profile=.7)
        elif kind == 'cyl': bmesh.ops.create_cone(bm, cap_ends=True, segments=a[3], radius1=a[0], radius2=a[1], depth=a[2])
        elif kind == 'ball': bmesh.ops.create_icosphere(bm, subdivisions=a[1], radius=a[0])
        elif kind == 'torus':
            R, r, nu, nv = a
            V = [[bm.verts.new(((R + r * math.cos(v)) * math.cos(u), (R + r * math.cos(v)) * math.sin(u), r * math.sin(v))) for v in [j / nv * 2 * math.pi for j in range(nv)]] for u in [i / nu * 2 * math.pi for i in range(nu)]]
            for i in range(nu):
                for j in range(nv): bm.faces.new((V[i][j], V[(i + 1) % nu][j], V[(i + 1) % nu][(j + 1) % nv], V[i][(j + 1) % nv]))
        elif kind == 'prism':                       # uchburchak (tom yon devori): eni, balandligi, qalinligi
            w, h, t = a; p = [(-w / 2, 0), (w / 2, 0), (0, h)]
            f = [bm.verts.new((x, -t / 2, z)) for x, z in p]; k = [bm.verts.new((x, t / 2, z)) for x, z in p]
            bm.faces.new(f); bm.faces.new(k[::-1])
            for i in range(3): bm.faces.new((f[i], k[i], k[(i + 1) % 3], f[(i + 1) % 3]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(f'{kind}{len(MESH)}'); bm.to_mesh(me); bm.free()
        if kind in ('ball', 'torus'): me.shade_smooth()
        MESH[key] = me
    return MESH[key]
def put(me, m, loc, rot=(0, 0, 0), sc=(1, 1, 1), g=None):
    o = bpy.data.objects.new('o', me.copy()); o.data.materials.clear(); o.data.materials.append(MATS[m])
    o.matrix_world = Matrix.LocRotScale(Vector(loc), __import__('mathutils').Euler([math.radians(v) for v in rot]), Vector(sc))
    bpy.context.scene.collection.objects.link(o); PARTS.setdefault((g or G, m), []).append(o); return o
def box(m, x, y, z, w, d, h, b=.015, rot=(0, 0, 0), g=None):      # markaz (x,y), pastki yuzasi z
    return put(base('box', round(w, 4), round(d, 4), round(h, 4), min(b, w / 3, d / 3, h / 3)), m, (x, y, z + h / 2), rot, g=g)
def cyl(m, x, y, z, r, h, r2=None, n=20, rot=(0, 0, 0), g=None): return put(base('cyl', r, r if r2 is None else r2, h, n), m, (x, y, z + h / 2), rot, g=g)
def rod(m, x, y, z, r, h, n=10): return put(base('cyl', r, r, h, n), m, (x, y, z), (0, 90, 0))     # yotiq tayoq, markazi bo'yicha
def ball(m, x, y, z, r, sc=(1, 1, 1), sub=3, g=None): return put(base('ball', r, sub), m, (x, y, z), sc=sc, g=g)
def torus(m, x, y, z, R, r, rot=(0, 0, 0), g=None): return put(base('torus', R, r, 40, 10), m, (x, y, z), rot, g=g)

# ---------- devor: deraza va eshik joylari ochiq ----------
def wall(m, axis, at, a, b, z, h, holes=(), t=.18, frame=True):
    def seg(u0, u1, z0, z1):
        if u1 - u0 < .01 or z1 - z0 < .01: return
        c, L = (u0 + u1) / 2, u1 - u0
        box(m, c, at, z0, L, t, z1 - z0, .006) if axis == 'x' else box(m, at, c, z0, t, L, z1 - z0, .006)
    u = a
    for c, w, z0, z1 in sorted(holes):
        seg(u, c - w / 2, z, z + h); seg(c - w / 2, c + w / 2, z, z + z0); seg(c - w / 2, c + w / 2, z + z1, z + h); u = c + w / 2
        if not frame: continue
        def bar(du, dz, lw, lh, tt, mm='oq'):
            box(mm, c + du, at, z + dz, lw, tt, lh, .008) if axis == 'x' else box(mm, at, c + du, z + dz, tt, lw, lh, .008)
        bar(0, z1, w + .16, .08, t + .06); bar(-w / 2 - .02, z0, .08, z1 - z0, t + .06); bar(w / 2 + .02, z0, .08, z1 - z0, t + .06)
        if z0 > .3:                                      # deraza: tokcha va romlar
            bar(0, z0 - .06, w + .26, .08, t + .18); bar(0, z0, .05, z1 - z0, .06); bar(0, (z0 + z1) / 2, w, .05, .06)
    seg(u, b, z, z + h)

W, D, H = 12.0, 9.0, 3.0
win = lambda c: (c, 1.5, .9, 2.3)
# ---------- 1-qavat ----------
G = 'past'
box('tosh', 0, 0, -.25, W + .4, D + .4, .25, .04)
box('pol', 0, 0, 0, W, D, .04, .004)
for i in range(1, 30): box('jigar', 0, -D / 2 + i * D / 30, .04, W - .3, .008, .002, 0)      # pol taxtalari
wall('devor', 'x', -D / 2, -W / 2, W / 2, 0, H, [win(-3.8), (0, 1.3, 0, 2.3), win(3.8)])
wall('devor', 'x', D / 2, -W / 2, W / 2, 0, H, [win(-3.8), win(0), win(3.8)])
wall('devor', 'y', -W / 2, -D / 2, D / 2, 0, H, [win(-2), win(2)])
wall('devor', 'y', W / 2, -D / 2, D / 2, 0, H, [win(-2), win(2)])
wall('ichki', 'y', -1.3, -D / 2 + .1, D / 2 - .1, 0, H, [(-1.8, 1.6, 0, 2.4)], .12)
wall('ichki', 'y', 1.5, -D / 2 + .1, D / 2 - .1, 0, H, [(-1.8, 1.6, 0, 2.4)], .12)
box('qizil', 0, -D / 2 - .02, 0, 1.18, .08, 0.001, 0)
box('qizil', -.95, -D / 2 - .62, .03, .09, 1.2, 2.22, .02, (0, 0, -8))                          # ochiq eshik
ball('sariq', -.89, -D / 2 - 1.1, 1.05, .05)
# zina (orqaga ko'tariladi)
for i in range(15):
    y = -.9 + i * .3; z = (i + 1) * H / 15
    box('yog', .85, y, z - .05, 1.1, .32, .05, .01); box('oq', .85, y + .14, z - .2, 1.08, .03, .2, .004)
    cyl('oq', .34, y, z, .022, .85, n=8)
box('jigar', .34, 1.2, 2.1, .07, 5.0, .07, .02, (33.7, 0, 0))

def table(x, y, z, w, d, h, m='yog'):
    box(m, x, y, z + h - .06, w, d, .06, .015)
    for sx in (-1, 1):
        for sy in (-1, 1): box(m, x + sx * (w / 2 - .07), y + sy * (d / 2 - .07), z, .07, .07, h - .06, .012)
def chair(x, y, z, a, m='yog'):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    P = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    for u in (-.18, .18):
        for v in (-.18, .18): box(m, *P(u, v), z, .045, .045, .44, .01, (0, 0, a))
    box(m, *P(0, 0), z + .44, .46, .46, .05, .015, (0, 0, a))
    for u in (-.18, .18): box(m, *P(u, .2), z + .48, .045, .045, .5, .01, (0, 0, a))
    box(m, *P(0, .2), z + .8, .46, .04, .16, .015, (0, 0, a))
def books(x, y, z, length, axis='x', h=.28):
    u = 0
    while u < length - .06:
        w, hh = random.uniform(.035, .075), random.uniform(h * .65, h)
        m = random.choice(['qizil', 'kok', 'yashil', 'sariq', 'oq', 'jigar', 'pushti'])
        p = (x + u + w / 2, y) if axis == 'x' else (x, y + u + w / 2)
        box(m, *p, z, w * .92 if axis == 'x' else .2, .2 if axis == 'x' else w * .92, hh, .006); u += w
def shelf(x, y, z, w, h, n=4, d=.3):
    box('jigar', x, y + d / 2, z, w, .03, h, .005)
    for s in (-1, 1): box('yog', x + s * w / 2, y, z, .05, d, h, .01)
    for i in range(n + 1):
        zz = z + i * (h - .04) / n; box('yog', x, y, zz, w, d, .04, .008)
        if i < n: books(x - w / 2 + .05, y, zz + .04, w * random.uniform(.55, .9), h=(h / n) * .72)
def lamp(x, y, z, s=1.0, m='sariq'):
    cyl('jigar', x, y, z, .13 * s, .03 * s); cyl('temir', x, y, z + .03 * s, .016 * s, .36 * s, n=10); cyl(m, x, y, z + .34 * s, .17 * s, .2 * s, .09 * s)
def frame(x, y, z, w, h, m, axis='x'):
    if axis == 'x': box('jigar', x, y, z, w, .04, h, .008); box(m, x, y - .022, z + .05, w - .1, .012, h - .1, 0); ball('sariq', x, y - .035, z + h * .55, min(w, h) * .14, (1, .12, 1))
    else: box('jigar', x, y, z, .04, w, h, .008); box(m, x + (.022 if x < 0 else -.022), y, z + .05, .012, w - .1, h - .1, 0)
def plant(x, y, z, s=1.0):
    cyl('qizil', x, y, z, .14 * s, .24 * s, .2 * s)
    for i in range(9): ball(random.choice(['barg', 'barg2']), x + random.uniform(-.16, .16) * s, y + random.uniform(-.16, .16) * s, z + (.34 + random.uniform(0, .3)) * s, .13 * s, (1, 1, .8), 2)

# mehmonxona (chap)
box('qizil', -3.8, -1.2, .045, 3.0, 2.4, .015, .006); box('sariq', -3.8, -1.2, .06, 2.4, 1.8, .004, 0); box('qizil', -3.8, -1.2, .064, 2.0, 1.4, .004, 0)
box('yashil', -3.8, .45, .12, 2.4, .9, .34, .08); box('yashil', -3.8, .82, .35, 2.4, .24, .65, .1)
for s in (-1, 1): box('yashil', -3.8 + s * 1.28, .45, .12, .28, .95, .62, .1); ball('jigar', -3.8 + s * 1.1, .1, .06, .06)
for i in (-1, 0, 1): box('yashil', -3.8 + i * .76, .38, .44, .74, .7, .16, .07)
box('sariq', -4.6, .55, .6, .42, .16, .4, .07, (-12, 8, 6)); box('pushti', -3.0, .55, .6, .42, .16, .4, .07, (-12, -8, -6))
table(-3.8, -1.0, .06, 1.3, .7, .45); books(-4.3, -1.0, .51, .3, h=.12); cyl('oq', -3.5, -.95, .51, .06, .11); torus('oq', -3.43, -.95, .57, .035, .011, (90, 0, 0))
box('jigar', -3.8, -4.15, .05, 2.2, .5, .55, .03); box('qora', -3.8, -4.15, .65, 1.5, .08, .9, .02); box('kok', -3.8, -4.105, .7, 1.4, .012, .8, 0); box('temir', -3.8, -4.15, .6, .4, .25, .05, .01)
shelf(-5.2, 4.2, .05, 1.2, 2.3, 5); shelf(-2.2, 4.2, .05, 1.0, 2.3, 5)
# kamin
box('tosh', -5.75, 0, .04, .35, 1.6, 1.25, .03); box('qora', -5.55, 0, .1, .05, .8, .7, .01); box('yog', -5.7, 0, 1.29, .5, 1.85, .09, .02)
for i in range(5): cyl('jigar', -5.5, -.25 + i * .12, .13, .045, .45, n=8, rot=(80, 0, random.uniform(-30, 30)))
torus('sariq', -5.73, -.5, 1.56, .14, .025, (0, 90, 0)); cyl('oq', -5.7, -.5, 1.56, .13, .02, rot=(0, 90, 0))
frame(-5.88, 0, 1.75, 1.2, .8, 'kok', 'y'); lamp(-5.5, 1.9, .04, 2.4); plant(-1.9, .9, .04, 1.4); frame(-3.8, 4.38, 2.35, .8, .5, 'yashil')
# oshxona (o'ng)
for i in range(5):
    x = 2.15 + i * .76; box('oq', x, 4.05, .04, .72, .65, .86, .02); box('temir', x, 3.71, .68, .24, .03, .03, .008)
    if i != 2: box('oq', x, 4.22, 1.9, .72, .34, .75, .02); ball('temir', x + .24, 4.04, 2.0, .025)
box('tosh', 3.67, 4.02, .9, 3.85, .72, .06, .012)
box('temir', 3.67, 4.0, .93, .6, .45, .035, .02); cyl('temir', 3.67, 4.22, .96, .02, .26, n=10); box('temir', 3.67, 4.12, 1.2, .03, .2, .025, .008)
for dx, dy in ((-.14, -.14), (.14, -.14), (-.14, .14), (.14, .14)): torus('qora', 5.19 + dx * .8, 4.0 + dy * .8, .975, .08, .012)
cyl('qizil', 5.08, 3.9, .98, .13, .16); torus('qora', 5.08, 3.9, 1.14, .09, .012); ball('qora', 5.08, 3.9, 1.17, .025)
box('oq', 5.45, 2.7, .04, .75, .8, 1.9, .06); box('temir', 5.05, 2.45, .9, .03, .04, .5, .01)
table(3.7, .1, .04, 1.9, 1.1, .76); box('pushti', 3.7, .1, .8, .7, 1.12, .008, 0)
for x, y, a in ((3.2, -.65, 180), (4.2, -.65, 180), (3.2, .85, 0), (4.2, .85, 0)): chair(x, y, .04, a)
for x, y in ((3.2, -.18), (4.2, -.18), (3.2, .38), (4.2, .38)):
    cyl('oq', x, y, .805, .13, .015, .16); cyl('kok', x + .2, y, .805, .038, .1)
cyl('yog', 3.7, .1, .805, .12, .07, .24)
for i in range(7): ball(random.choice(['qizil', 'sariq', 'yashil']), 3.7 + random.uniform(-.12, .12), .1 + random.uniform(-.12, .12), .9 + random.uniform(0, .05), .065)
cyl('qora', 3.7, .1, 2.3, .008, .7, n=6); cyl('sariq', 3.7, .1, 2.05, .34, .26, .1)
for i in range(4): torus('temir', 2.3 + i * .4, 4.36, 1.55, .12, .018, (90, 0, 0))
# kirish
box('mato', 0, -3.7, .045, 1.1, .7, .015, .006); shelf(-.9, 4.2, .05, .7, 1.2, 3); plant(1.1, -4.0, .04, 1.1)
for i in range(3): cyl('sariq', -1.18, -3.2 + i * .35, 1.6, .025, .12, rot=(0, 90, 0))

# ---------- 2-qavat ----------
G = 'tepa'
z = H
box('oq', -3.7, 0, z - .14, 4.7, D, .12, .004); box('oq', 3.75, 0, z - .14, 4.5, D, .12, .004); box('oq', .1, -2.85, z - .14, 2.9, 3.3, .12, .004); box('oq', -.75, 1.7, z - .14, 1.2, 5.6, .12, .004)
box('pol', -3.7, 0, z - .02, 4.7, D, .04, 0); box('pol', 3.75, 0, z - .02, 4.5, D, .04, 0); box('pol', .1, -2.85, z - .02, 2.9, 3.3, .04, 0); box('pol', -.75, 1.7, z - .02, 1.2, 5.6, .04, 0)
wall('devor', 'x', -D / 2, -W / 2, W / 2, z, H, [win(-3.8), (0, 1.0, .9, 2.3), win(3.8)])
wall('devor', 'x', D / 2, -W / 2, W / 2, z, H, [win(-3.8), win(3.8)])
wall('devor', 'y', -W / 2, -D / 2, D / 2, z, H, [win(-2), win(2)])
wall('devor', 'y', W / 2, -D / 2, D / 2, z, H, [win(-2), win(2)])
wall('xona', 'y', -1.3, -D / 2 + .1, D / 2 - .1, z, H, [(-2.6, 1.1, 0, 2.2)], .12)
wall('ichki', 'y', 1.6, -D / 2 + .1, D / 2 - .1, z, H, [(-2.6, 1.1, 0, 2.2)], .12)
for i in range(9): cyl('oq', .3, -1.0 + i * .5, z, .022, .9, n=8)
box('jigar', .3, 1.0, z + .9, .07, 4.2, .07, .02)
for at, ax, a, b in ((-4.39, 'x', -5.9, -1.36), (4.39, 'x', -5.9, -1.36)):      # bolalar xonasi devor qog'ozi
    wall('xona', ax, at, a, b, z + .02, H - .04, [(-3.8, 1.66, .88, 2.32)], .012, False)
wall('xona', 'y', -5.89, -4.4, 4.4, z + .02, H - .04, [(-2, 1.66, .88, 2.32), (2, 1.66, .88, 2.32)], .012, False)
for i in range(70):                                                              # devordagi bulutchalar
    y, zz = random.uniform(-4.1, 4.1), z + random.uniform(1.3, 2.8)
    if abs(abs(y) - 2) > 1.0:
        for k in (-1, 0, 1): ball('oq', -5.87, y + k * .07, zz + (.04 if k == 0 else 0), .06 if k == 0 else .045, (.08, 1, .8), 2)
# karavot
bx, by = -4.85, .1
for sx in (-.62, .62):
    for sy in (-1.1, 1.1): cyl('yog', bx + sx, by + sy, z, .06, .62 if sy > 0 else .5); ball('qizil', bx + sx, by + sy, z + (.66 if sy > 0 else .54), .075)
box('yog', bx, by, z + .2, 1.3, 2.2, .14, .03); box('oq', bx, by, z + .34, 1.2, 2.14, .2, .08); box('kok', bx, by - .28, z + .5, 1.26, 1.55, .11, .05); box('oq', bx, by + .72, z + .55, .8, .42, .14, .07)
box('yog', bx, by + 1.12, z + .34, 1.24, .06, .55, .03)
for i in range(12): ball('sariq', bx + random.uniform(-.55, .55), by + random.uniform(-.95, .4), z + .615, .045, (1, 1, .15), 1)
def teddy(x, y, z, s=1.0, m='mato'):
    ball(m, x, y, z + .14 * s, .13 * s, (1, .9, 1.1)); ball(m, x, y - .01 * s, z + .34 * s, .1 * s)
    for k in (-1, 1):
        ball(m, x + k * .075 * s, y, z + .43 * s, .038 * s); ball(m, x + k * .14 * s, y - .03 * s, z + .17 * s, .048 * s, (1, 1, 1.5)); ball(m, x + k * .08 * s, y - .11 * s, z + .04 * s, .055 * s, (1, 1.4, 1))
        ball('qora', x + k * .034 * s, y - .098 * s, z + .36 * s, .012 * s, sub=2)
    ball('oq', x, y - .085 * s, z + .315 * s, .042 * s, (1, .8, .75)); ball('qora', x, y - .12 * s, z + .325 * s, .014 * s, sub=2)
teddy(bx - .25, by + .5, z + .6)
# yozuv stoli (deraza oldida)
table(-3.8, 3.95, z, 1.6, .75, .75); chair(-3.8, 3.25, z, 180, 'qizil'); lamp(-4.4, 4.05, z + .75, .9, 'yashil')
box('oq', -3.8, 3.85, z + .752, .34, .26, .006, 0, (0, 0, 9)); box('oq', -3.45, 3.8, z + .758, .24, .3, .006, 0, (0, 0, -14))
cyl('kok', -3.2, 4.1, z + .75, .06, .13)
for i in range(6): cyl(['qizil', 'sariq', 'yashil', 'kok', 'pushti', 'jigar'][i], -3.2 + random.uniform(-.03, .03), 4.1 + random.uniform(-.03, .03), z + .78, .009, .18, n=6, rot=(random.uniform(-14, 14), random.uniform(-14, 14), 0))
cyl('sariq', -4.0, 4.15, z + .75, .08, .025); cyl('sariq', -4.0, 4.15, z + .77, .012, .09); ball('kok', -4.0, 4.15, z + .99, .15); torus('sariq', -4.0, 4.15, z + .99, .17, .008, (90, 20, 0))
for k in range(5): ball('yashil', -4.0 + random.uniform(-.1, .1), 4.02, z + .99 + random.uniform(-.1, .1), .05, (1, .4, .8), 2)
# javon va o'yinchoqlar
shelf(-2.1, 4.2, z, 1.1, 1.9, 4); shelf(-5.35, 4.2, z, .8, 1.4, 3)
def rocket(x, y, z, s=1.0):
    cyl('oq', x, y, z + .12 * s, .1 * s, .4 * s); cyl('qizil', x, y, z + .52 * s, .1 * s, .2 * s, .0); torus('sariq', x, y - .1 * s, z + .38 * s, .035 * s, .01 * s, (90, 0, 0)); ball('kok', x, y - .093 * s, z + .38 * s, .03 * s, (1, .4, 1), 2)
    for a in (0, 120, 240): box('qizil', x + math.cos(math.radians(a)) * .11 * s, y + math.sin(math.radians(a)) * .11 * s, z, .1 * s, .02 * s, .24 * s, .006, (0, 0, a))
rocket(-2.1, 4.15, z + 1.9, 1.1); rocket(-1.9, 1.6, z, 1.8); teddy(-5.35, 4.1, z + 1.4, .8, 'sariq')
for x, y, zz, m in ((-3.0, -.6, 0, 'qizil'), (-2.78, -.55, 0, 'kok'), (-2.9, -.58, .2, 'sariq'), (-2.6, -.9, 0, 'yashil'), (-4.0, -2.9, 0, 'sariq'), (-3.75, -2.95, 0, 'kok')):
    a = random.uniform(-25, 25); box(m, x, y, z + zz + .02, .19, .19, .19, .022, (0, 0, a)); torus('oq', x - math.sin(math.radians(-a)) * .0, y - .097, z + zz + .115, .05, .012, (90, 0, a))
ball('qizil', -2.2, -.2, z + .2, .18); torus('oq', -2.2, -.2, z + .2, .178, .012); torus('oq', -2.2, -.2, z + .2, .178, .012, (90, 0, 30))
# temir yo'l va poyezd
cx, cy = -3.35, -1.75
box('mato', cx, cy, z + .021, 2.5, 2.1, .008, 0); 
for r in (.66, .8): torus('temir', cx, cy, z + .045, r, .012)
for i in range(30): a = i / 30 * 6.283; box('yog', cx + .73 * math.cos(a), cy + .73 * math.sin(a), z + .025, .22, .055, .018, .004, (0, 0, math.degrees(a)))
for i, m in enumerate(['qora', 'qizil', 'sariq', 'kok']):
    a = .4 - i * .38; x, y = cx + .73 * math.cos(a), cy + .73 * math.sin(a); rz = math.degrees(a) + 90
    box(m, x, y, z + .09, .25, .13, .11, .02, (0, 0, rz))
    for u in (-.08, .08):
        for v in (-.075, .075):
            c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz)); torus('jigar', x + u * c - v * s, y + u * s + v * c, z + .085, .03, .014, (90, 0, rz))
    if i == 0: cyl('temir', x + .04 * math.cos(math.radians(rz)), y + .04 * math.sin(math.radians(rz)), z + .2, .025, .09, .04, 10); box('qizil', x - .06 * math.cos(math.radians(rz)), y - .06 * math.sin(math.radians(rz)), z + .2, .1, .14, .1, .02, (0, 0, rz))
# o'yinchoq sandig'i, koptok, samolyot, plakatlar
box('qizil', -1.75, -.9, z, .6, 1.0, .45, .05); box('sariq', -1.75, -.9, z + .45, .64, 1.04, .07, .03)
for i in range(9): ball(random.choice(['kok', 'yashil', 'sariq', 'pushti']), random.uniform(-3.4, -1.7), random.uniform(.3, 1.1), z + .08, .06)
px, py, pz = -3.5, -.4, z + 2.35
cyl('qora', px, py, pz + .1, .004, .55, n=6); box('sariq', px, py, pz, .12, .6, .12, .05); box('qizil', px, py - .02, pz + .09, .95, .16, .025, .01); box('qizil', px, py + .28, pz + .07, .36, .1, .02, .008); box('qizil', px, py + .3, pz + .1, .02, .1, .14, .008); box('jigar', px, py - .33, pz + .04, .26, .012, .035, .004)
for y, m in ((-.9, 'sariq'), (.3, 'qizil')): frame(-1.38, y, z + 1.45, .6, .85, m, 'y')
for s in (-1, 1):
    for wx, wy, ax in ((-3.8, 4.28, 'x'), (-5.78, 2, 'y'), (-5.78, -2, 'y')):
        for k in range(4): cyl('sariq', wx + s * (.92 - k * .06) if ax == 'x' else wx, wy + s * (.92 - k * .06) if ax == 'y' else wy, z + .75, .045, 1.75, n=8)
    rod('jigar', -3.8, 4.25, z + 2.52, .02, 2.1) if s > 0 else None
box('kok', -3.3, 1.3, z + .02, 2.2, 1.7, .012, .005); box('oq', -3.3, 1.3, z + .034, 1.6, 1.1, .004, 0)
cyl('oq', -3.6, 0, z + 2.82, .28, .14, .16)
# ikkinchi xona (o'ng) va yuvinish burchagi
box('yog', 4.7, .2, z + .18, 2.1, 1.8, .22, .04); box('oq', 4.7, .2, z + .4, 2.0, 1.72, .22, .09); box('yashil', 4.4, .2, z + .56, 1.45, 1.78, .1, .05); box('yog', 5.82, .2, z, .1, 1.9, 1.2, .04)
for y in (-.25, .65): box('oq', 5.4, y, z + .62, .42, .65, .14, .07)
for y in (-1.0, 1.4): table(5.5, y, z, .5, .45, .55); lamp(5.5, y, z + .55, .8)
box('jigar', 2.0, 3.0, z, .65, 1.6, 2.2, .03); box('yog', 2.34, 2.6, z + .1, .03, .76, 2.0, .01); box('yog', 2.34, 3.4, z + .1, .03, .76, 2.0, .01)
box('qizil', 3.8, .2, z + .02, 2.6, 2.6, .012, .005); frame(5.86, .2, z + 1.55, 1.3, .7, 'kok', 'y'); plant(2.1, -4.0, z, 1.2)
box('oq', 4.9, -3.6, z, 1.7, .9, .55, .2); box('kok', 4.9, -3.6, z + .5, 1.45, .66, .06, .03); cyl('temir', 4.2, -3.6, z + .55, .02, .25, n=8)

# ---------- shift, tom, mo'ri ----------
G = 'tom'
box('oq', 0, 0, 2 * H, W, D, .12, .004)
RH, over = 2.6, .5
half = D / 2 + over
ang = math.degrees(math.atan2(RH, half)); L = math.hypot(half, RH)
for s in (-1, 1):
    box('tom', 0, s * half / 2, 2 * H + RH / 2 + .02, W + 2 * over, L, .14, .02, (-s * ang, 0, 0))
    n = 15
    for i in range(n):                                                   # cherepitsa qatorlari
        f = (i + .5) / n; y = s * half * (1 - f); zz = 2 * H + RH * f + .1
        for k in range(int((W + 2 * over) / .42)):
            x = -(W / 2 + over) + .21 + k * .42 + (i % 2) * .2
            if x < W / 2 + over - .15: box('tom', x, y, zz - .02, .39, L / n * 1.15, .05, .012, (-s * ang, 0, 0))
for x in (-W / 2, W / 2): put(base('prism', D, RH - .2, .16), 'devor', (x, 0, 2 * H + .1), (0, 0, 90))
rod('jigar', 0, 0, 2 * H + RH + .08, .09, W + 2 * over + .1)
for x in (-W / 2 - .03, W / 2 + .03): torus('oq', x, 0, 2 * H + 1.05, .45, .07, (0, 90, 0)); cyl('oyna', x, 0, 2 * H + 1.05, .42, .03, rot=(0, 90, 0))
box('qizil', 3.6, 1.4, 2 * H + .9, .8, .7, 2.3, .03); box('tosh', 3.6, 1.4, 2 * H + 3.2, .95, .85, .14, .03)

# ---------- hovli va atrof ----------
G = 'hovli'
box('maysa', 0, 0, -.45, 90, 90, .2, 0)
box('tosh', 0, -D / 2 - .85, -.25, 4.6, 1.5, .26, .04)
for i in range(2): box('tosh', 0, -D / 2 - 1.75 - i * .3, -.25 - (i + 1) * .08, 2.0 - i * .1, .34, .1, .02)
for x in (-2.1, -.95, .95, 2.1): cyl('oq', x, -D / 2 - 1.45, 0, .09, 2.75)
box('tom', 0, -D / 2 - .85, 2.75, 4.9, 1.8, .14, .04, (7, 0, 0))
for i in range(14): box('tosh', math.sin(i * .5) * .25, -6.9 - i * .62, -.27, 1.2, .5, .06, .02, (0, 0, random.uniform(-7, 7)))
box('yol', 0, -17, -.27, 90, 3.6, .05, 0)
for i in range(-22, 23): box('oq', i * 2, -17, -.22, .9, .12, .012, 0)
def fence(x0, y0, x1, y1):
    n = int(math.hypot(x1 - x0, y1 - y0) / .26); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    for i in range(n + 1):
        x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
        box('oq', x, y, -.25, .11, .04, .85, .008, (0, 0, a)); put(base('prism', .11, .09, .04), 'oq', (x, y, .6), (0, 0, a))
    for zz in (0, .38): box('oq', (x0 + x1) / 2, (y0 + y1) / 2, zz, math.hypot(x1 - x0, y1 - y0), .05, .07, .008, (0, 0, a))
fence(-11, -14, -1.1, -14); fence(1.1, -14, 11, -14); fence(-11, -14, -11, 10); fence(11, -14, 11, 10); fence(-11, 10, 11, 10)
cyl('yog', 1.7, -14.3, -.25, .06, 1.1, n=10); box('qizil', 1.7, -14.3, .85, .34, .55, .3, .1); box('sariq', 1.9, -14.3, 1.1, .02, .18, .14, .004)
def tree(x, y, s=1.0):
    cyl('jigar', x, y, -.25, .28 * s, 2.2 * s, .17 * s, 10)
    for a in (0, 140, 250): cyl('jigar', x, y, 1.3 * s, .09 * s, 1.1 * s, .04 * s, 8, (38, 0, a))
    for i in range(16): ball(random.choice(['barg', 'barg', 'barg2']), x + random.uniform(-1.1, 1.1) * s, y + random.uniform(-1.1, 1.1) * s, (2.7 + random.uniform(-.55, .9)) * s, random.uniform(.55, .85) * s, sub=2)
for x, y, s in ((-8.6, -7, 1.3), (8.8, 2, 1.5), (-9, 6, 1.0), (7.5, -10.5, .8)): tree(x, y, s)
for i in range(46):
    x, y = random.choice([-1, 1]) * random.uniform(14, 34), random.uniform(-12, 34); tree(x, y, random.uniform(.9, 1.7))
for x in [-5.4 + i * .75 for i in range(5)] + [2.6 + i * .75 for i in range(5)]:
    for k in range(3): ball('barg2', x + random.uniform(-.2, .2), -5.05 + random.uniform(-.12, .12), random.uniform(0, .18), .3, (1, 1, .8), 2)
for i in range(130):
    x, y = random.uniform(-10, 10), random.uniform(-13, -5.6)
    if abs(x) > 1.4: cyl('barg', x, y, -.25, .012, .2, n=5); ball(random.choice(['qizil', 'sariq', 'oq', 'pushti', 'kok']), x, y, -.02, .06, (1, 1, .6), 1)
# arg'imchoq
for x in (-10.0, -7.6):
    for s in (-1, 1): cyl('yog', x, 4 + s * .45, -.25, .06, 2.6, n=8, rot=(s * 11, 0, 0))
rod('yog', -8.8, 4, 2.3, .06, 2.6)
for x in (-9.2, -8.4): cyl('jigar', x, 4, .4, .012, 1.9, n=6)
box('qizil', -8.8, 4, .36, .9, .3, .06, .02)
def lamppost(x, y):
    cyl('qora', x, y, -.25, .07, 3.3, .05, 10); box('qora', x + .25, y, 3.0, .6, .05, .05, .01); ball('sariq', x + .5, y, 2.88, .14)
for x in (-12, 6, 20): lamppost(x, -14.8)
def house2(x, y, a, wall_m, roof_m):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); P = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    box(wall_m, x, y, -.25, 6, 5, 3.6, .05, (0, 0, a))
    for k in (-1, 1): box(roof_m, *P(0, k * 1.4), 4.02, 6.6, 3.35, .16, .03, (-k * 28, 0, a))
    for u in (-3, 3): put(base('prism', 5, 1.4, .1), wall_m, (*P(u * .99, 0), 3.33), (0, 0, a + 90))
    for u in (-1.8, 1.8): box('oyna', *P(u, -2.52), 1.2, 1.1, .06, 1.1, .01, (0, 0, a)); box('oq', *P(u, -2.55), 1.72, 1.2, .04, .07, .008, (0, 0, a))
    box('jigar', *P(0, -2.52), -.2, 1.0, .08, 2.1, .02, (0, 0, a))
house2(-16, -24, 180, 'ichki', 'kok'); house2(-5, -25, 180, 'mato', 'tom'); house2(8, -24, 180, 'devor', 'yashil'); house2(20, -25, 180, 'ichki', 'tom'); house2(-19, 8, 90, 'mato', 'yashil'); house2(19, 12, -90, 'devor', 'kok')
for i in range(26):
    a = i / 26 * 6.283; r = random.uniform(52, 66); ball('tepa', r * math.cos(a), r * math.sin(a), -3, random.uniform(10, 17), (1.4, 1.4, random.uniform(.45, .8)), 3)
for i in range(14):
    x, y, zz = random.uniform(-45, 45), random.uniform(-30, 45), random.uniform(17, 24)
    for k in range(6): ball('bulut', x + k * 1.3 - 3, y + random.uniform(-.8, .8), zz + random.uniform(-.3, .6), random.uniform(.9, 1.8), (1.2, 1, .65), 2)

out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
bpy.context.view_layer.update()
tris = 0
for (g, m), obs in PARTS.items():                    # qavat + material bo'yicha birlashtirish
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = f'{g}__{m}'; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    o.data.calc_loop_triangles(); tris += len(o.data.loop_triangles)
print('uchburchak:', tris, 'obyekt:', len(PARTS))
bpy.ops.wm.save_as_mainfile(filepath=out + '/Uy.blend', compress=True)
bpy.ops.export_scene.gltf(filepath=out + '/uy_raw.glb', export_format='GLB', export_animations=False)
