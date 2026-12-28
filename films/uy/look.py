"""Sifat sinovi: bolalar xonasining bir burchagi, kino yorug'ligi (Cycles).
python3 look.py <chiqish.png> <eni> <namuna> <films/robot papkasi (claude/friendly-gauss tarmog'i)>"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector, Matrix, Euler, noise
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- materiallar ----------
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
    return m, t, t.nodes['Principled BSDF']
def N(t, kind, inp={}, **props):
    n = t.nodes.new(kind)
    for k, v in props.items(): setattr(n, k, v)
    for k, v in inp.items():
        s = n.inputs[k]
        if hasattr(v, 'is_linked'): t.links.new(v, s)
        else: s.default_value = v
    return n
def ramp(t, f, stops):
    n = N(t, 'ShaderNodeValToRGB', {'Fac': f}); e = n.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for el, (p, c) in zip(e, stops): el.position = p; el.color = (*c, 1)
    return n.outputs['Color']
def mapped(t, scale):
    co = N(t, 'ShaderNodeTexCoord'); oi = N(t, 'ShaderNodeObjectInfo')
    add = N(t, 'ShaderNodeVectorMath', {0: co.outputs['Object']}, operation='ADD'); k = N(t, 'ShaderNodeVectorMath', {0: (17.3, 9.1, 5.7), 'Scale': oi.outputs['Random']}, operation='SCALE')
    t.links.new(k.outputs[0], add.inputs[1])
    return N(t, 'ShaderNodeMapping', {'Vector': add.outputs[0], 'Scale': scale}).outputs[0]
def noise_(t, v, s, d=8, r=.6, dist=0.): return N(t, 'ShaderNodeTexNoise', {'Vector': v, 'Scale': s, 'Detail': d, 'Roughness': r, 'Distortion': dist}).outputs['Fac']
def bumpy(t, b, h, st, dist=.01): b.inputs['Normal'].default_value = (0, 0, 0); t.links.new(N(t, 'ShaderNodeBump', {'Height': h, 'Strength': st, 'Distance': dist}).outputs[0], b.inputs['Normal'])
def wood(name, c1, c2, rough=.38, along='x'):
    m, t, b = nodes(name); v = mapped(t, (1.2, 14, 14) if along == 'x' else (14, 1.2, 14))
    g = noise_(t, v, 2.2, 10, .65, 1.6); fine = noise_(t, v, 18, 3)
    t.links.new(ramp(t, g, [(.34, c1), (.5, c2), (.66, c1)]), b.inputs['Base Color'])
    t.links.new(N(t, 'ShaderNodeMapRange', {'Value': noise_(t, mapped(t, (1, 1, 1)), 3, 6), 'To Min': rough - .12, 'To Max': rough + .22}).outputs[0], b.inputs['Roughness'])
    bumpy(t, b, fine, .25, .004); return m
def plaster(name, c1, c2):
    m, t, b = nodes(name); v = mapped(t, (1, 1, 1))
    t.links.new(ramp(t, noise_(t, v, 1.1, 9, .62), [(.3, c1), (.72, c2)]), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .88; bumpy(t, b, noise_(t, v, 28, 6), .5, .012); return m
def cloth(name, c, rough=.95, weave=240, sheen=.35):
    m, t, b = nodes(name); v = mapped(t, (1, 1, 1))
    w = N(t, 'ShaderNodeTexVoronoi', {'Vector': v, 'Scale': weave}).outputs['Distance']
    t.links.new(ramp(t, noise_(t, v, 5, 8, .7), [(.3, tuple(x * .72 for x in c)), (.75, tuple(min(1, x * 1.18) for x in c))]), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Tint'].default_value = (*[min(1, x * 2.5 + .1) for x in c], 1)
    bumpy(t, b, w, .6, .003); return m
def paint(name, c, rough=.35, metal=0.):
    m, t, b = nodes(name); v = mapped(t, (1, 1, 1))
    t.links.new(ramp(t, noise_(t, v, 7, 10, .7), [(.36, tuple(x * .6 for x in c)), (.55, c)]), b.inputs['Base Color'])
    t.links.new(N(t, 'ShaderNodeMapRange', {'Value': noise_(t, v, 14, 8), 'To Min': rough - .1, 'To Max': rough + .3}).outputs[0], b.inputs['Roughness'])
    b.inputs['Metallic'].default_value = metal; bumpy(t, b, noise_(t, v, 60, 4), .2, .003); return m
def glow(name, c, power):
    m, t, b = nodes(name); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = power; return m

floor_w = [wood(f'pol{i}', tuple(x * k for x in (.11, .052, .02)), tuple(x * k for x in (.25, .13, .052)), .34) for i, k in enumerate((1, .78, 1.2, .9))]
oak = wood('eman', (.13, .062, .024), (.30, .16, .065), .36); dark = wood('toq', (.045, .022, .01), (.11, .055, .025), .3); oak_y = wood('eman_y', (.13, .062, .024), (.30, .16, .065), .36, 'y')
wall = plaster('devor', (.055, .105, .10), (.085, .15, .14)); trim = paint('rom', (.55, .47, .35), .42)
linen = cloth('oq_mato', (.55, .48, .38)); blanket = cloth('adyol', (.045, .075, .16), .98, 130, .6); ochre = cloth('xantal', (.42, .21, .035)); brick = cloth('gisht', (.27, .045, .028))
curtain = cloth('parda', (.45, .27, .09), .9, 300, .5); rug1 = cloth('gilam1', (.22, .04, .028), 1, 60, .8); rug2 = cloth('gilam2', (.40, .30, .17), 1, 60, .8); rug3 = cloth('gilam3', (.035, .07, .09), 1, 60, .8)
red = paint('qizil', (.33, .025, .018)); blue = paint('kok', (.025, .07, .17)); yellow = paint('sariq', (.55, .29, .02)); green = paint('yashil', (.05, .14, .07)); cream = paint('krem', (.62, .53, .38))
brass = paint('jez', (.55, .34, .10), .28, 1); iron = paint('temir', (.16, .16, .17), .35, 1)
paper = cloth('qogoz', (.60, .52, .38), .8, 500, 0)
leaf = paint('barg', (.07, .15, .03), .6); bark = plaster('pustloq', (.035, .018, .009), (.09, .05, .025))

# ---------- shakllar ----------
def link(me, m, name='o'):
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(m); return o
def smooth(o):
    for p in o.data.polygons: p.use_smooth = True
def box(m, c, d, bev=.012, rot=(0, 0, 0), seg=3):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=d, verts=bm.verts); me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free()
    o = link(me, m); o.location = c; o.rotation_euler = [math.radians(a) for a in rot]
    if bev > 0:
        mod = o.modifiers.new('bv', 'BEVEL'); mod.width = min(bev, min(d) * .45); mod.segments = seg; smooth(o); mod.harden_normals = False
    return o
def lathe(m, prof, c, n=64, rot=(0, 0, 0), sub=0):
    V, F = [], []
    for i in range(n):
        a = i / n * 2 * math.pi
        V += [(r * math.cos(a), r * math.sin(a), z) for r, z in prof]
    k = len(prof)
    for i in range(n):
        for j in range(k - 1):
            a, b_ = i * k + j, ((i + 1) % n) * k + j; F.append((a, b_, b_ + 1, a + 1))
    me = bpy.data.meshes.new('l'); me.from_pydata(V, [], F); o = link(me, m); o.location = c; o.rotation_euler = [math.radians(a) for a in rot]; smooth(o)
    if sub: md = o.modifiers.new('s', 'SUBSURF'); md.render_levels = sub
    return o
def sheet(m, fn, nu, nv, thick=0., sub=1):
    V = [tuple(fn(i / nu, j / nv)) for i in range(nu + 1) for j in range(nv + 1)]
    F = [(i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1) for i in range(nu) for j in range(nv)]
    me = bpy.data.meshes.new('s'); me.from_pydata(V, [], F); o = link(me, m); smooth(o)
    if thick: md = o.modifiers.new('t', 'SOLIDIFY'); md.thickness = thick; md.offset = 0
    if sub: md = o.modifiers.new('s', 'SUBSURF'); md.render_levels = sub
    return o
def pillow(m, c, w, d, h, rot=(0, 0, 0), puff=.45):
    o = box(m, c, (w, d, h), 0, rot); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=14, use_grid_fill=True)
    for v in bm.verts:
        x, y = abs(v.co.x) / (w / 2), abs(v.co.y) / (d / 2); k = (max(0, 1 - x ** 4) * max(0, 1 - y ** 4)) ** puff
        v.co.z *= .14 + .86 * k; v.co.x *= 1 - .06 * (1 - y * y); v.co.y *= 1 - .06 * (1 - x * x)
        v.co.z += .06 * h * noise.noise(v.co * 9 + Vector(c))
    bm.to_mesh(o.data); bm.free(); smooth(o); md = o.modifiers.new('s', 'SUBSURF'); md.render_levels = 1; return o
def tube(m, pts, r, res=6):
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    for p, q in zip(s.bezier_points, pts): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
    o = bpy.data.objects.new('c', cu); sc.collection.objects.link(o); cu.materials.append(m); return o

# ---------- xona: orqa devor y=+2 (deraza), chap devor x=-2.6 ----------
x = -2.7
while x < 3.2:                                                   # pol taxtalari
    w = .17; y = -3.4 + random.uniform(-1.5, 0)
    while y < 2.0:
        L = random.uniform(1.0, 2.2); box(random.choice(floor_w), (x, y + L / 2, -.02 - random.uniform(0, .002)), (w - .006, L - .006, .04), .004, seg=2); y += L
    x += w
box(dark, (.2, -.7, -.06), (6, 5.6, .03), 0)
WX, WZ0, WZ1, WW = -.35, .85, 2.35, 1.5
def wallpart(x0, x1, z0, z1): box(wall, ((x0 + x1) / 2, 2.08, (z0 + z1) / 2), (x1 - x0, .16, z1 - z0), 0)
wallpart(-2.8, WX - WW / 2, 0, 3.1); wallpart(WX + WW / 2, 3.4, 0, 3.1); wallpart(WX - WW / 2, WX + WW / 2, 0, WZ0); wallpart(WX - WW / 2, WX + WW / 2, WZ1, 3.1)
box(wall, (-2.68, -.7, 1.55), (.16, 5.6, 3.1), 0)
for z, h_, t_ in ((.07, .14, .03), (.155, .02, .045), (2.82, .06, .05)):
    box(trim, (.3, 2.0 - t_ / 2, z), (5.9, t_, h_), .008); box(trim, (-2.6 + t_ / 2, -.7, z), (t_, 5.4, h_), .008)
# deraza
for dx in (-WW / 2, 0, WW / 2): box(trim, (WX + dx, 2.03, (WZ0 + WZ1) / 2), (.08 if dx else .045, .1, WZ1 - WZ0), .01)
for z in (WZ0, (WZ0 + WZ1) / 2 + .12, WZ1): box(trim, (WX, 2.03, z), (WW + .1, .1, .07 if z != (WZ0 + WZ1) / 2 + .12 else .04), .01)
box(trim, (WX, 1.93, WZ0 - .05), (WW + .24, .24, .05), .014); box(trim, (WX, 1.975, WZ1 + .08), (WW + .22, .06, .09), .014)
tube(dark, [(WX - 1.12, 1.9, 2.55), (WX + 1.12, 1.9, 2.55)], .018)
for s in (-1, 1):
    lathe(brass, [(0, 0), (.035, .01), (.04, .035), (0, .07)], (WX + s * 1.12, 1.9, 2.55), 24, (0, s * 90, 0))
    def drape(u, v, s=s):
        z = 2.53 - v * 2.3; tie = math.exp(-((z - 1.15) / .28) ** 2)
        width = .46 * (1 - .55 * tie) + .08 * v; xx = WX + s * (1.0 - .04 * tie) - s * width * (u - .5)
        fold = math.sin(u * 8 * math.pi + 2 * noise.noise(Vector((u * 3, z, s)))) * (.035 + .02 * v)
        return (xx, 1.9 + fold * (1 - .5 * tie), z)
    sheet(curtain, drape, 90, 60, .006)
    lathe(brick, [(.135, -.03), (.15, 0), (.135, .03)], (WX + s * .97, 1.9, 1.15), 32)
# tashqari manzara: daraxtlar va tepalik
for _ in range(1100):
    cx, cy, cz = random.choice([(-1.9, 6.5, 1.9), (1.7, 7.5, 2.1), (.2, 9, .4), (-.8, 8.5, .2), (1.2, 8, .1)])
    p = Vector((cx, cy, cz)) + Vector((random.gauss(0, .42), random.gauss(0, .3), random.gauss(0, .38)))
    box(leaf, p, (.19, .11, .012), 0, (random.uniform(0, 180), random.uniform(0, 180), random.uniform(0, 180)))
for tx, ty in ((-1.9, 6.5), (1.7, 7.5)): tube(bark, [(tx, ty, -2), (tx + .1, ty, .6), (tx - .05, ty, 2)], .13)

# ---------- karavot (chapda) ----------
bx, by = -1.85, .25
for sx in (-.6, .6):
    for sy, hh in ((-1.05, .72), (1.05, 1.12)):
        lathe(oak, [(0, 0), (.05, 0), (.065, .05), (.052, .1), (.052, hh - .14), (.072, hh - .11), (.04, hh - .07), (.078, hh - .02), (.06, hh + .045), (0, hh + .065)], (bx + sx, by + sy, 0), 32)
for sy, z in ((1.05, .9), (-1.05, .55)):
    box(oak, (bx, by + sy, z), (1.16, .05, .12), .02); box(oak, (bx, by + sy, .36), (1.16, .045, .14), .014)
    for i in range(7): lathe(oak, [(0, 0), (.018, 0), (.027, (z - .42) / 2), (.018, z - .42), (0, z - .42)], (bx - .48 + i * .16, by + sy, .42), 16)
for s in (-1, 1): box(oak_y, (bx + s * .6, by, .33), (.05, 2.1, .2), .016)
pillow(linen, (bx, by, .46), 1.17, 2.04, .24, puff=.18)
pillow(linen, (bx - .02, by + .68, .67), .78, .46, .24, (7, 0, -4)); pillow(ochre, (bx + .22, by + .5, .76), .4, .36, .17, (28, -8, 14))
def quilt(u, v):
    xx = -.76 + u * 1.52; y = -1.0 + v * 1.32
    z = .615 + .04 * noise.noise(Vector((xx * 4, y * 4, 0))) + .025 * noise.noise(Vector((xx * 11, y * 9, 3))) + .012 * math.sin(xx * 14) * math.sin(y * 14)
    over = max(0, abs(xx) - .56)
    if over > 0: z -= over * 1.75; xx = math.copysign(.56 + .075 * (1 - math.exp(-over * 14)) + .006 * math.sin(y * 9 + xx), xx)
    return (bx + xx, by + y, z)
sheet(blanket, quilt, 70, 70, .022)
sheet(linen, lambda u, v: (bx - .575 + u * 1.15, by + .26 + v * .16, .652 + .012 * math.sin(v * 3.14) + .012 * noise.noise(Vector((u * 9, v * 4, 1)))), 50, 10, .02)

# ---------- stol, stul, chiroq (deraza tagida) ----------
tx, ty = .0, 1.62
box(oak, (tx, ty, .72), (1.35, .6, .045), .012)
for sx in (-.61, .61):
    for sy in (-.23, .23): lathe(oak, [(0, 0), (.022, 0), (.026, .05), (.036, .55), (.03, .62), (.042, .66), (.042, .71), (0, .71)], (tx + sx, ty + sy, 0), 24)
box(oak, (tx, ty - .24, .645), (1.2, .025, .1), .006); lathe(brass, [(0, 0), (.02, .005), (.022, .018), (0, .03)], (tx, ty - .255, .645), 20, (90, 0, 0))
lx, ly = tx - .48, ty + .08
lathe(brass, [(0, 0), (.11, 0), (.115, .015), (.05, .03), (.02, .06)], (lx, ly, .743)); tube(brass, [(lx, ly, .78), (lx - .03, ly, 1.0), (lx + .07, ly - .02, 1.13)], .012)
lathe(green, [(.165, -.02), (.16, 0), (.11, .09), (.03, .125), (0, .128)], (lx + .11, ly - .03, 1.06), 48, (0, 14, 0))
lathe(glow('lampochka', (1, .55, .2), 14), [(0, -.035), (.035, -.02), (.04, .005), (.02, .04), (0, .045)], (lx + .11, ly - .03, 1.05), 24)
def book(c, w, d, h, m, rz):
    r = Euler((0, 0, math.radians(rz))).to_matrix(); c = Vector(c)
    for dz in (-h / 2 + .004, h / 2 - .004): box(m, c + Vector((0, 0, dz)), (w, d, .008), .002, (0, 0, rz))
    box(m, c + r @ Vector((-w / 2 + .006, 0, 0)), (.012, d, h), .005, (0, 0, rz)); box(paper, c + r @ Vector((.006, 0, 0)), (w - .022, d - .014, h - .016), .001, (0, 0, rz))
z = .743
for m, h_, rz in ((red, .045, 8), (blue, .035, -5), (cream, .03, 14)): book((tx + .42, ty + .08, z + h_ / 2), .26, .19, h_, m, rz); z += h_
for i, (dx, dy, rz) in enumerate(((-.12, -.08, 9), (.1, -.12, -17), (.02, .02, 3))):
    box(paper, (tx + dx, ty + dy, .744 + i * .0012), (.21, .29, .0012), 0, (0, 0, rz))
lathe(blue, [(0, 0), (.045, 0), (.05, .005), (.05, .12), (.043, .12), (.043, .01), (0, .01)], (tx + .22, ty + .14, .743), 32)
for i in range(7):
    a, l = random.uniform(0, 6.28), random.uniform(.05, .12)
    tube(random.choice([red, yellow, green, blue, cream]), [(tx + .22, ty + .14, .76), (tx + .22 + math.cos(a) * l * .5, ty + .14 + math.sin(a) * l * .5, .93 + random.uniform(0, .04))], .0075, 2)
# stul
cx, cy = .28, .98
box(oak, (cx, cy, .45), (.42, .4, .04), .016, (0, 0, -22)); pillow(brick, (cx, cy, .495), .36, .34, .07, (0, 0, -22))
R_ = Euler((0, 0, math.radians(-22))).to_matrix(); P = lambda u, v, z: Vector((cx, cy, 0)) + R_ @ Vector((u, v, 0)) + Vector((0, 0, z))
for u in (-.17, .17):
    tube(oak, [P(u * 1.12, -.19, 0), P(u, -.17, .44), P(u, -.2, .9)], .022)
    tube(oak, [P(u * 1.12, .19, 0), P(u, .16, .44)], .022)
tube(oak, [P(-.18, -.2, .86), P(0, -.23, .875), P(.18, -.2, .86)], .032); tube(oak, [P(-.17, -.195, .68), P(0, -.22, .69), P(.17, -.195, .68)], .018)

# ---------- javon (o'ngda) ----------
sx0 = 1.55
for s in (-.45, .45): box(dark, (sx0 + s, 1.84, .85), (.04, .3, 1.7), .008)
box(dark, (sx0, 1.985, .85), (.9, .015, 1.7), 0)
for z in (.06, .46, .88, 1.3, 1.69): box(dark, (sx0, 1.84, z), (.93, .31, .035), .008)
for z in (.078, .478, .898, 1.318):
    u = -.41
    while u < .34:
        if random.random() < .12: u += .1; continue
        w, h_ = random.uniform(.028, .062), random.uniform(.22, .34); m = random.choice([red, blue, green, yellow, cream, dark])
        lean = random.choice([0] * 6 + [8, -7])
        box(m, (sx0 + u + w / 2, 1.82 + random.uniform(-.02, .03), z + h_ / 2), (w * .9, .2, h_), .008, (0, lean, 0))
        for k in (.82, .7): box(brass, (sx0 + u + w / 2, 1.718 + .0, z + h_ * k), (w * .7, .006, .008), 0, (0, lean, 0))
        u += w
def globe_(c, r):
    m, t, b = nodes('globus'); t.links.new(ramp(t, noise_(t, mapped(t, (1, 1, 1)), 14, 8, .65, .5), [(.47, (.03, .09, .15)), (.53, (.35, .24, .08))]), b.inputs['Base Color']); b.inputs['Roughness'].default_value = .3
    lathe(m, [(r * math.sin(a / 24 * math.pi), -r * math.cos(a / 24 * math.pi)) for a in range(25)], c, 64); lathe(brass, [(r + .012, -.004), (r + .022, 0), (r + .012, .004)], c, 64, (90, 20, 0))
    lathe(dark, [(0, 0), (.08, 0), (.085, .02), (.015, .035), (.012, .06)], (c[0], c[1], c[2] - r - .07), 32)
globe_((sx0 - .12, 1.82, 1.9), .12)
def raketa(c, k):
    lathe(cream, [(0, 0), (.06 * k, 0), (.085 * k, .08 * k), (.09 * k, .18 * k), (.075 * k, .28 * k), (.052 * k, .34 * k)], c, 48)
    lathe(red, [(.052 * k, .34 * k), (.03 * k, .40 * k), (0, .45 * k)], c, 48)
    for a in (20, 140, 260): box(red, Vector(c) + Vector((math.cos(math.radians(a)) * .095 * k, math.sin(math.radians(a)) * .095 * k, .05 * k)), (.09 * k, .014 * k, .15 * k), .006, (0, 0, a))
    lathe(brass, [(.02 * k, 0), (.028 * k, .006 * k), (.022 * k, .012 * k)], Vector(c) + Vector((0, -.088 * k, .2 * k)), 32, (90, 0, 0))
raketa((sx0 + .26, 1.82, 1.71), .75); raketa((.95, 1.55, 0), 1.25)

# ---------- gilam va pol ustidagi o'yinchoqlar ----------
for r0, r1, m, z in ((0, .42, rug3, .012), (.42, .62, rug2, .011), (.62, .95, rug1, .01), (.95, 1.02, rug2, .009)):
    lathe(m, [(r0, z), (r1 - .004, z), (r1, z - .008)], (.0, -.15, 0), 128)
for i in range(1400):
    a = random.uniform(0, 6.283); r_ = 1.02 + random.uniform(-.004, .004)
    tube(rug2, [(r_ * math.cos(a), -.15 + r_ * math.sin(a), .006), ((r_ + .05) * math.cos(a + random.uniform(-.02, .02)), -.15 + (r_ + .05) * math.sin(a), .002)], .0017, 0) if i % 3 == 0 else None
def cube(c, rz, m):
    box(oak, c, (.17, .17, .17), .016, (0, 0, rz)); r = Euler((0, 0, math.radians(rz))).to_matrix()
    for off, rot in (((0, -.0862, 0), (90, 0, rz)), ((.0862, 0, 0), (90, 0, rz + 90))):
        p = Vector(c) + r @ Vector(off); box(m, p, (.13, .13, .002), 0, rot); lathe(cream, [(.028, 0), (.035, .005), (.042, 0)], p, 40, rot)
cube((.62, -.55, .097), 18, red); cube((.82, -.42, .097), -12, blue); cube((.71, -.49, .267), 33, yellow); cube((.45, -.92, .097), 52, green)
def ball_(c, r):
    m, t, b = nodes('koptok'); co = N(t, 'ShaderNodeTexCoord'); sep = N(t, 'ShaderNodeSeparateXYZ', {0: co.outputs['Object']})
    t.links.new(ramp(t, N(t, 'ShaderNodeMapRange', {'Value': sep.outputs['Z'], 'From Min': -r, 'From Max': r}).outputs[0], [(.38, (.35, .025, .018)), (.39, (.62, .5, .3)), (.6, (.62, .5, .3)), (.61, (.03, .08, .2))]), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .32; bumpy(t, b, noise_(t, mapped(t, (1, 1, 1)), 90, 3), .15, .003)
    o = lathe(m, [(r * math.sin(a / 24 * math.pi), -r * math.cos(a / 24 * math.pi)) for a in range(25)], c, 64); o.rotation_euler = (.5, .3, 0)
ball_((-.78, -.72, .16), .15)
# temir yo'l va poyezd
Cx, Cy = .05, -.2
for r_ in (.70, .80): tube(iron, [(Cx + r_ * math.cos(a / 40 * 6.283), Cy + r_ * math.sin(a / 40 * 6.283), .032) for a in range(41)], .0065, 3)
for i in range(44):
    a = i / 44 * 6.283; box(dark, (Cx + .75 * math.cos(a), Cy + .75 * math.sin(a), .022), (.17, .032, .012), .003, (0, 0, math.degrees(a)))
for i, m in enumerate((dark, red, yellow, blue)):
    a = -1.25 - i * .25; rz = math.degrees(a) - 90; c = Vector((Cx + .75 * math.cos(a), Cy + .75 * math.sin(a), .0)); r = Euler((0, 0, math.radians(rz))).to_matrix()
    box(m, c + Vector((0, 0, .088)), (.16, .1, .05), .01, (0, 0, rz))
    if i == 0:
        lathe(red, [(0, -.06), (.042, -.055), (.042, .05), (0, .055)], c + r @ Vector((.02, 0, 0)) + Vector((0, 0, .135)), 32, (0, 90, rz)); box(blue, c + r @ Vector((-.05, 0, 0)) + Vector((0, 0, .16)), (.06, .095, .09), .008, (0, 0, rz))
        lathe(brass, [(.012, 0), (.012, .04), (.024, .065), (0, .066)], c + r @ Vector((.05, 0, 0)) + Vector((0, 0, .165)), 24)
    else: pillow(cream if i == 2 else m, c + Vector((0, 0, .135)), .12, .08, .055, (0, 0, rz))
    for u in (-.052, .052):
        for v in (-.054, .054): lathe(brass, [(0, -.008), (.028, -.007), (.031, 0), (.028, .007), (0, .008)], c + r @ Vector((u, v, 0)) + Vector((0, 0, .06)), 24, (90, 0, rz))
# devordagi rasm va chiroqchalar
for c, w, h_, m in (((-2.59, .2, 1.75), .55, .72, blue), ((-2.59, 1.1, 1.62), .38, .46, brick)):
    box(dark, c, (.035, w, h_), .01); box(paper, (c[0] + .019, c[1], c[2]), (.004, w - .08, h_ - .08), 0); lathe(m, [(0, 0), (min(w, h_) * .22, 0)], (c[0] + .023, c[1], c[2] + .04), 40, (0, 90, 0))
pts = [(-2.55 + i * .33, 1.95, 2.78 - .14 * math.sin(i / 3 * math.pi) ** 2) for i in range(5)]
tube(dark, pts, .004, 2); bulb = glow('gulchiroq', (1, .5, .15), 25)
for i in range(1, 12):
    xx = -2.55 + i * .11; zz = 2.78 - .14 * math.sin(i * .11 / .99 * math.pi) ** 2
    lathe(bulb, [(0, -.022), (.014, -.008), (.01, .012), (0, .016)], (xx, 1.93, zz - .025), 16)

# ---------- robotimiz (to'liq sifatli model) ----------
d = sys.argv[4]; sys.path.insert(0, d); old = os.getcwd(); os.chdir(d); before = set(bpy.data.objects)
import robot
robot.build(); os.chdir(old)
class dst: objects = [o for o in bpy.data.objects if o not in before]
root = bpy.data.objects['J_root']; root.animation_data_clear(); root.location = (0, 0, 0); root.rotation_mode = 'XYZ'; root.rotation_euler = (0, 0, 0)
bpy.context.view_layer.update()
def bounds():
    P = [o.matrix_world @ Vector(c) for o in dst.objects if o and o.type == 'MESH' for c in o.bound_box]
    return [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]
lo, hi = bounds(); k = 1.08 / (hi[2] - lo[2]); root.scale = [s * k for s in root.scale]; bpy.context.view_layer.update(); lo, hi = bounds()
for o in dst.objects:
    for sd in 'LR':
        for nm, ang in (('J_lu', -58), ('J_ld', 58)):
            if o.name == nm + sd: o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = o.rotation_quaternion @ Euler((math.radians(ang), 0, 0)).to_quaternion()
root.rotation_euler.z = math.radians(14); bpy.context.view_layer.update(); lo, hi = bounds()
root.location = Vector((-.22 - (lo[0] + hi[0]) / 2, -.18 - (lo[1] + hi[1]) / 2, .012 - lo[2])); bpy.context.view_layer.update()

# ---------- yorug'lik, kamera ----------
w = bpy.data.worlds.new('osmon'); sc.world = w; w.use_nodes = True; t = w.node_tree
tc = N(t, 'ShaderNodeTexCoord'); sep = N(t, 'ShaderNodeSeparateXYZ', {0: tc.outputs['Generated']})
t.links.new(ramp(t, sep.outputs['Z'], [(-.0, (.30, .22, .12)), (.08, (1.0, .62, .30)), (.35, (.30, .45, .72))]), t.nodes['Background'].inputs['Color']); t.nodes['Background'].inputs['Strength'].default_value = .75
def light(kind, loc, power, color, look=None, **kw):
    l = bpy.data.lights.new(kind, kind); l.energy = power; l.color = color
    for k_, v in kw.items(): setattr(l, k_, v)
    o = bpy.data.objects.new(kind, l); o.location = loc; sc.collection.objects.link(o)
    if look: o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
light('SUN', (1.6, 6, 4), 9.0, (1.0, .60, .30), look=(-.6, .0, .3), angle=math.radians(1.2))
light('AREA', (WX, 2.02, 1.65), 28, (.60, .74, 1.0), look=(WX, 0, 1.0), size=1.4, size_y=1.4, shape='RECTANGLE')
light('AREA', (1.0, -2.2, 1.7), 20, (1.0, .82, .62), look=(-.3, -.2, .7), size=.8)
light('AREA', (2.6, -2.6, 2.3), 22, (.55, .66, 1.0), look=(-.4, .2, .5), size=2.2)
light('POINT', (lx + .11, ly - .05, .98), 9, (1.0, .52, .2), shadow_soft_size=.04)
light('POINT', (-2.0, 1.75, 2.55), 6, (1.0, .5, .2), shadow_soft_size=.1)
# quyosh nurida chang
vm = bpy.data.materials.new('tuman'); vm.use_nodes = True; t = vm.node_tree; t.nodes.remove(t.nodes['Principled BSDF'])
pv = N(t, 'ShaderNodeVolumePrincipled', {'Density': .022, 'Anisotropy': .55, 'Color': (1, .9, .78, 1)}); t.links.new(pv.outputs[0], t.nodes['Material Output'].inputs['Volume'])
box(vm, (0, -.2, 1.45), (5.0, 4.3, 2.8), 0)
cam = bpy.data.cameras.new('kamera'); cam.lens = 39; cam.sensor_width = 36
co = bpy.data.objects.new('kamera', cam); sc.collection.objects.link(co); sc.camera = co; co.location = (.95, -2.75, 1.05)
co.rotation_euler = (Vector((-.36, .42, .66)) - co.location).to_track_quat('-Z', 'Y').to_euler()
cam.dof.use_dof = True; cam.dof.focus_distance = (Vector((-.22, -.2, .7)) - co.location).length; cam.dof.aperture_fstop = 1.4
r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = int(sys.argv[3]); c.use_adaptive_sampling = True; c.adaptive_threshold = .02
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.volume_bounces = 0; c.sample_clamp_indirect = 6
r.resolution_x = int(sys.argv[2]); r.resolution_y = r.resolution_x * 9 // 16
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25
r.filepath = os.path.abspath(sys.argv[1]); bpy.ops.render.render(write_still=True)
