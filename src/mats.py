import bpy, os, numpy as np
from nodes import G
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache')
GOLD = (.72, .42, .11)
def img(g, name, vec, ext='REPEAT'):
    x = g.t.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(f'{C}/{name}.png', check_existing=True); x.image.colorspace_settings.name = 'Non-Color'; x.extension = ext; g.set(x.inputs[0], vec); return x.outputs[0]
def scale(g, v, s): return g.n('VectorMath', 0, dict(operation='MULTIPLY'), i0=v, i1=s if isinstance(s, tuple) else (s, s, s))
def fabric(name, base, pat='vine', tile=.2, amt=1., trim=.02, weave=1500., rough=.72, sheen=.35, gold=GOLD, trimtile=.05, leather=False, var=.18, cords=1.):
    """cloth/leather with raised metallic embroidery. attributes: uvm (metres), trimd (distance to hem), amt (pattern amount)"""
    g = G(name); uv = g.attr('uvm', 'Vector'); td = g.attr('trimd', 'Fac'); am = g.math('MULTIPLY', g.attr('amt', 'Fac'), amt)
    p = g.math('MULTIPLY', img(g, pat, scale(g, uv, 1 / tile)), am); inT = g.ramp(td, trim + .0006, trim - .0006); p = g.math('MULTIPLY', p, g.math('SUBTRACT', 1, inT))
    pt = img(g, 'vine', scale(g, uv, 1 / trimtile)); cord = g.math('MULTIPLY', g.ramp(g.math('ABSOLUTE', g.math('SUBTRACT', td, trim)), .0024, .0012), 1.); cord2 = g.ramp(td, .0042, .003); cords = g.math('MULTIPLY', g.math('MAXIMUM', cord, cord2), cords)
    n = g.noise(uv, 9, 5); w1 = g.n('TexWave', 'Fac', dict(bands_direction='DIAGONAL'), Vector=uv, Scale=weave / 6.28, Distortion=.3); fine = g.noise(uv, 900, 2)
    if leather: w1 = g.n('TexVoronoi', 0, None, Vector=uv, Scale=520.)
    dirt = g.noise(uv, 3.5, 6, .65); c0 = tuple(b * (1 - var) for b in base); c1 = tuple(min(1, b * (1 + var)) for b in base); col = g.mix(g.ramp(n, .3, .7), c0, c1); col = g.mix(g.math('MULTIPLY', g.ramp(dirt, .52, .75), .25), col, (.18, .12, .07))
    trimc = g.mix(pt, tuple(b * .35 for b in base), gold); col = g.mix(p, col, gold); col = g.mix(inT, col, trimc); col = g.mix(cords, col, tuple(min(1, x * 1.1) for x in gold))
    m = g.math('MAXIMUM', g.math('MAXIMUM', p, g.math('MULTIPLY', inT, pt)), cords); st = g.n('TexWave', 'Fac', None, Vector=uv, Scale=260., Distortion=2.)
    h = g.math('ADD', g.math('MULTIPLY', w1, .16 if not leather else .22), g.math('ADD', g.math('MULTIPLY', m, .85), g.math('ADD', g.math('MULTIPLY', inT, .35), g.math('MULTIPLY', g.math('MULTIPLY', st, m), .3)))); h = g.math('ADD', h, g.math('MULTIPLY', fine, .12))
    rg = g.math('ADD', g.math('MULTIPLY', m, .36 - rough), g.math('ADD', rough - .06, g.math('MULTIPLY', n, .12)))
    g.bsdf(Base_Color=col, Metallic=g.math('MULTIPLY', m, .85), Roughness=rg, Normal=g.bump(h, .75, .0011), Sheen_Weight=sheen, Sheen_Roughness=.35, Sheen_Tint=(1, .95, .9), Coat_Weight=.12 if leather else 0., Coat_Roughness=.3); return g.m
def metal(name, col=GOLD, rough=.24, scale_=90., bump=.35, filigree=0.):
    g = G(name); o = g.n('TexCoord', 3); n = g.noise(o, scale_, 6, .6); n2 = g.noise(o, 14, 5); h = g.math('MULTIPLY', n, .5)
    c = g.mix(g.ramp(n2, .35, .7), tuple(x * .62 for x in col), col)
    if filigree:
        uv = g.attr('uvm', 'Vector'); p = img(g, 'vine', scale(g, uv, 1 / filigree)); h = g.math('ADD', h, g.math('MULTIPLY', p, 1.8)); c = g.mix(g.math('SUBTRACT', 1, p), c, g.mix(.55, c, (.05, .02, .006)))
    g.bsdf(Base_Color=c, Metallic=1., Roughness=g.math('ADD', rough - .08, g.math('MULTIPLY', n2, .2)), Normal=g.bump(h, bump, .0012)); return g.m
def gem(name, col):
    g = G(name); g.bsdf(Base_Color=col, Roughness=.04, IOR=1.76, Transmission_Weight=.55, Coat_Weight=1., Coat_Roughness=.01); return g.m
def pearl():
    g = G('pearl'); g.bsdf(Base_Color=(.82, .76, .68), Roughness=.18, Coat_Weight=1., Coat_Roughness=.06, Subsurface_Weight=.4, Subsurface_Scale=.003); return g.m
DEEPSKIN = [0]                      # 1: weathered close-up skin (pores, fine lines, mottling, oily zones)
def skin():
    g = G('hskin'); r = g.attr('rest', 'Vector'); c = g.attr('col', 'Vector'); v = g.n('TexVoronoi', 0, None, Vector=r, Scale=620.); n = g.noise(r, 240, 5); m = g.noise(r, 60, 5, .65); big = g.noise(r, 900, 2)
    c = g.mix(g.math('MULTIPLY', g.ramp(m, .45, .75), .22), c, (.34, .105, .06)); c = g.mix(g.math('MULTIPLY', g.ramp(n, .62, .74), .22), c, (.16, .06, .03))
    h = g.math('ADD', g.math('MULTIPLY', g.ramp(v, 0., .55), .7), g.math('ADD', g.math('MULTIPLY', n, .8), g.math('MULTIPLY', big, .3)))
    if DEEPSKIN[0]:
        mt = g.math; blot = g.noise(r, 34, 6, .7); fine = g.noise(r, 170, 4, .6); pr = g.ramp(g.n('TexVoronoi', 0, None, Vector=r, Scale=330.), .0, .42); ln = g.noise(g.n('Mapping', 0, None, Vector=r, Scale=(90, 60, 420)), 1., 4, .6); ln = g.ramp(mt('ABSOLUTE', mt('SUBTRACT', ln, .5)), .0, .05)
        c = g.mix(mt('MULTIPLY', g.ramp(blot, .46, .66), .42), c, (.40, .115, .065)); c = g.mix(mt('MULTIPLY', g.ramp(blot, .50, .34), .38), c, (.20, .090, .050)); c = g.mix(mt('MULTIPLY', g.ramp(g.noise(r, 120, 3), .64, .72), .40), c, (.13, .050, .026)); c = g.mix(mt('MULTIPLY', mt('SUBTRACT', 1., pr), .30), c, (.17, .065, .035))
        h = mt('ADD', mt('MULTIPLY', pr, .55), mt('ADD', mt('MULTIPLY', fine, 1.3), mt('MULTIPLY', ln, .10))); rg = mt('ADD', mt('ADD', g.attr('rgh', 'Fac'), -.10), mt('ADD', mt('MULTIPLY', blot, .22), mt('MULTIPLY', fine, .16)))
        g.bsdf(Base_Color=c, Roughness=rg, Subsurface_Weight=.16, Subsurface_Radius=(1., .30, .14), Subsurface_Scale=.005, Normal=g.bump(h, .52, .0009), Coat_Weight=.10, Coat_Roughness=.32); return g.m
    g.bsdf(Base_Color=c, Roughness=g.math('ADD', g.attr('rgh', 'Fac'), g.math('MULTIPLY', m, .14)), Subsurface_Weight=.22, Subsurface_Radius=(1., .30, .14), Subsurface_Scale=.007, Normal=g.bump(h, .38, .00055), Coat_Weight=.06, Coat_Roughness=.35); return g.m
def eye():
    g = G('reye'); l = g.attr('loc', 'Vector'); x, y, z = g.n('SeparateXYZ', None, None, Vector=l).outputs; q = g.math('SQRT', g.math('ADD', g.math('POWER', x, 2), g.math('POWER', z, 2))); ang = g.math('ARCTAN2', x, z)
    f = g.noise(g.n('CombineXYZ', 0, None, X=g.math('MULTIPLY', ang, 6.), Y=g.math('MULTIPLY', q, 3.)), 3, 4); iris = g.mix(g.ramp(f, .3, .7), (.018, .006, .002), (.13, .050, .015)); iris = g.mix(g.ramp(q, .38, .47), iris, (.006, .003, .002)); vein = g.noise(l, 7, 8, .7, dist=2.)
    sc = g.mix(g.ramp(vein, .60, .70), (.62, .55, .49), (.50, .20, .15)); sc = g.mix(g.ramp(q, .62, .98), sc, (.36, .17, .12)); c = g.mix(g.ramp(q, .455, .49), iris, sc); c = g.mix(g.ramp(q, .175, .20), (.001, .001, .001), c)
    g.bsdf(Base_Color=c, Roughness=.3, Coat_Weight=1., Coat_Roughness=.01, Coat_IOR=1.38, Subsurface_Weight=.08, Subsurface_Scale=.002); return g.m
def silk():
    """cream cloak, golden flowers outside, ochre lining"""
    g = G('silk'); uv = g.attr('uv01', 'Vector'); um = g.attr('uvm', 'Vector'); x = img(g, 'cloak', uv, 'EXTEND'); s = g.n('SeparateColor', None, None, Color=x).outputs; f, lf, hg = s[0], s[1], s[2]
    ed = g.attr('trimd', 'Fac'); t = g.ramp(ed, .0305, .0290); pt = img(g, 'vine', scale(g, um, 1 / .11)); cord = g.math('MAXIMUM', g.ramp(g.math('ABSOLUTE', g.math('SUBTRACT', ed, .030)), .0030, .0018), g.ramp(ed, .005, .004))
    n = g.noise(um, 4, 5); base = g.mix(n, (.64, .58, .43), (.80, .755, .62)); fl = g.mix(g.noise(um, 45, 3), (.62, .27, .022), (.86, .50, .07))
    c = g.mix(lf, base, (.42, .30, .055)); c = g.mix(f, c, fl); c = g.mix(g.math('MULTIPLY', t, pt), c, GOLD); c = g.mix(cord, c, GOLD); back = g.n('NewGeometry', 6); c = g.mix(back, c, g.mix(n, (.36, .29, .13), (.47, .39, .20)))
    m = g.math('MAXIMUM', g.math('MULTIPLY', t, pt), cord); w = g.n('TexWave', 'Fac', dict(bands_direction='DIAGONAL'), Vector=um, Scale=230., Distortion=.4)
    h = g.math('ADD', g.math('ADD', g.math('MULTIPLY', hg, 1.), g.math('MULTIPLY', m, .9)), g.math('ADD', g.math('MULTIPLY', w, .10), g.math('MULTIPLY', g.noise(um, 26, 5), .5)))
    p = g.bsdf(False, Base_Color=c, Roughness=.46, Metallic=g.math('MULTIPLY', m, .8), Sheen_Weight=.5, Sheen_Roughness=.3, Normal=g.bump(h, .6, .0016), Anisotropic=.3)
    tr = g.n('BsdfTranslucent', 0, None, Color=c); return g.surf(g.n('MixShader', 0, None, i0=.16, i1=p, i2=tr))
def warboot(name='tboot'):
    """a worn riding boot over dark wool trousers. sh: metres below the knee along the shin, ca: metres around the leg, rp: rest position"""
    g = G(name); sh = g.attr('sh', 'Fac'); ca = g.attr('ca', 'Fac'); rp = g.attr('rp', 'Vector'); mt = g.math
    vec = lambda x, y: g.n('CombineXYZ', 0, None, X=x, Y=y, Z=0.); CUFF = .085; wv = mt('MULTIPLY', mt('SUBTRACT', g.noise(rp, 9, 3), .5), .012); s = mt('ADD', sh, wv); isb = g.ramp(s, CUFF - .0012, CUFF + .0012)
    band = mt('MULTIPLY', isb, g.ramp(s, CUFF + .046, CUFF + .044)); pat = mt('MULTIPLY', img(g, 'vine', vec(mt('DIVIDE', ca, .062), mt('DIVIDE', mt('SUBTRACT', s, CUFF), .046))), band)
    line = lambda x, c, w: g.ramp(mt('ABSOLUTE', mt('SUBTRACT', x, c)), w, w * .5); rope = mt('MAXIMUM', line(s, CUFF + .003, .0028), line(s, CUFF + .045, .0022)); dash = g.ramp(g.n('TexWave', 'Fac', None, Vector=vec(mt('ADD', ca, s), 0.), Scale=36.), .35, .5)
    seam = mt('MULTIPLY', line(mt('ABSOLUTE', ca), .004, .0011), mt('MULTIPLY', isb, dash)); groove = mt('MULTIPLY', line(ca, 0., .0022), isb)
    # creases: rings that break and wander, deep over the ankle, soft on the calf
    q = vec(mt('MULTIPLY', ca, 9.), mt('MULTIPLY', s, 46.)); cr = g.noise(q, 1., 5, .55, dist=.8); crease = mt('MULTIPLY', g.ramp(mt('ABSOLUTE', mt('SUBTRACT', cr, .5)), .055, .0), mt('MULTIPLY', isb, g.ramp(s, .10, .34, .45, 1.))); swell = g.noise(q, .45, 2)
    grain = g.n('TexVoronoi', 0, None, Vector=rp, Scale=330.); pore = g.noise(rp, 900, 2); wear = g.ramp(g.noise(rp, 22, 7, .7), .50, .70); scr = g.ramp(g.noise(g.n('Mapping', 0, None, Vector=rp, Scale=(30, 160, 24), Rotation=(.3, .2, .5)), 3, 4), .66, .74); mud = g.ramp(mt('ADD', g.noise(rp, 13, 8, .72), mt('MULTIPLY', s, .55)), .66, .86)
    hide = g.mix(g.noise(rp, 7, 4), (.010, .0062, .0040), (.030, .0155, .0085)); hide = g.mix(mt('MULTIPLY', wear, .5), hide, (.070, .038, .020)); hide = g.mix(mt('MULTIPLY', scr, .5), hide, (.10, .062, .036)); hide = g.mix(mt('MULTIPLY', crease, .8), hide, (.004, .0028, .002)); hide = g.mix(band, hide, (.045, .010, .008))
    metal = mt('MULTIPLY', mt('MAXIMUM', pat, rope), .85); hide = g.mix(metal, hide, GOLD); hide = g.mix(seam, hide, (.24, .17, .09)); hide = g.mix(mt('MULTIPLY', mud, .85), hide, g.mix(g.noise(rp, 60, 4), (.030, .021, .014), (.075, .054, .036)))
    fold = g.noise(vec(mt('MULTIPLY', ca, 26.), mt('MULTIPLY', s, 7.)), 1., 3, .5, dist=.6); weave = mt('MULTIPLY', g.n('TexWave', 'Fac', None, Vector=vec(ca, 0.), Scale=260.), g.n('TexWave', 'Fac', None, Vector=vec(s, 0.), Scale=260.)); wool = g.mix(g.noise(rp, 40, 5), (.016, .015, .018), (.040, .036, .036)); col = g.mix(isb, wool, hide)
    H = mt('ADD', mt('MULTIPLY', grain, .10), mt('MULTIPLY', pore, .04)); H = mt('SUBTRACT', H, mt('MULTIPLY', crease, .9)); H = mt('ADD', H, mt('MULTIPLY', swell, 1.1)); H = mt('ADD', H, mt('MULTIPLY', mt('ADD', band, mt('ADD', pat, rope)), .55)); H = mt('SUBTRACT', H, mt('MULTIPLY', groove, .7)); H = mt('ADD', H, mt('MULTIPLY', mt('MULTIPLY', mud, g.noise(rp, 120, 5)), .8)); Hc = mt('ADD', mt('MULTIPLY', fold, 3.2), mt('MULTIPLY', weave, .12)); h = g.n('Mix', 0, None, Factor=isb, A=Hc, B=H)
    rg = mt('ADD', .46, mt('ADD', mt('MULTIPLY', wear, .16), mt('MULTIPLY', mud, .22))); rg = g.n('Mix', 0, None, Factor=isb, A=.92, B=rg)
    g.bsdf(Base_Color=col, Metallic=mt('MULTIPLY', metal, isb), Roughness=rg, Normal=g.bump(h, .5, .0024), Coat_Weight=mt('MULTIPLY', isb, .06), Coat_Roughness=.35, Specular_IOR_Level=.38, Sheen_Weight=g.n('Mix', 0, None, Factor=isb, A=.5, B=0.)); return g.m
def legcoord(v, J):
    """(sh, ca) of every boot vertex from the joints of its own leg"""
    v = np.asarray(v, float); sh = np.zeros(len(v)); ca = np.zeros(len(v)); best = np.full(len(v), 1e9); nz = lambda x: x / np.linalg.norm(x, axis=-1, keepdims=True)
    for s in 'LR':
        H, K, A_ = (np.asarray(J(j + s), float) for j in 'HKA')
        for P0, P1, off in ((H, K, None), (K, A_, 0.)):
            e = P1 - P0; L = np.linalg.norm(e); e = e / L; t = (v - P0) @ e; tc = np.clip(t, 0, L * (1.4 if off == 0. else 1.)); r = v - P0 - tc[:, None] * e; d = np.linalg.norm(r, axis=1); m = d < best; best[m] = d[m]; sh[m] = (tc if off == 0. else tc - L)[m]
            back = nz(np.cross(np.cross(e, nz(np.cross(H - K, A_ - K))), e)); fw = nz(np.cross(back, e)); ca[m] = (np.arctan2(r @ back, r @ fw) * .058)[m]
    return sh, ca
