"""Materiallar: eskirgan bo'yoq, po'lat, mis, jez, charm, namat, zamsh, shisha. Tekstura fayli yo'q, hammasi formula."""
import bpy
class N:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.out = s.n('ShaderNodeOutputMaterial'); s.co = s.n('ShaderNodeTexCoord').outputs['Object']
    def n(s, ty, props=None, **inp):
        x = s.t.nodes.new(ty)
        for k, v in (props or {}).items(): setattr(x, k, v)
        for k, v in inp.items(): s.set(x, k.replace('_', ' '), v)
        return x
    def set(s, x, k, v):
        i = x.inputs[int(k[1:])] if k[0] == 'i' and k[1:].isdigit() else x.inputs[k]
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
        else:
            if isinstance(v, tuple) and len(v) == 3 and i.type == 'RGBA': v = (*v, 1)
            i.default_value = v
    def math(s, op, a, b=0., c=0., clamp=False): return s.n('ShaderNodeMath', dict(operation=op, use_clamp=clamp), i0=a, i1=b, i2=c).outputs[0]
    def noise(s, scale, det=4, rough=.55, dist=0., co=None, st=None):
        co = s.co if co is None else co
        if st: co = s.n('ShaderNodeVectorMath', dict(operation='MULTIPLY'), i0=co, i1=st).outputs[0]
        return s.n('ShaderNodeTexNoise', Vector=co, Scale=scale, Detail=float(det), Roughness=rough, Distortion=dist).outputs[0]
    def rng(s, v, a, b, c=0., d=1.): return s.n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), Value=v, From_Min=a, From_Max=b, To_Min=c, To_Max=d).outputs[0]
    def mix(s, f, a, b, mode='MIX'): return s.n('ShaderNodeMix', dict(data_type='RGBA', blend_type=mode), i0=f, i6=a, i7=b).outputs[2]
    def sep(s, co=None): return s.n('ShaderNodeSeparateXYZ', i0=s.co if co is None else co).outputs
    def point(s): return s.n('ShaderNodeNewGeometry').outputs['Pointiness']
    def bump(s, h, st=.3, d=.02, nrm=None):
        x = s.n('ShaderNodeBump', Strength=st, Distance=d, Height=h)
        if nrm: s.set(x, 'Normal', nrm)
        return x.outputs[0]
    def bsdf(s, **k):
        x = s.n('ShaderNodeBsdfPrincipled', **k); s.t.links.new(x.outputs[0], s.out.inputs[0]); return x
def metal(name, base, dark, edge, rough=.36, met=1., wear=.5, sc=1., bump=.18, paint=None, chip=.5):
    """base metal with grime, scratches, bright edges. paint=(colour A, colour B): enamel over it with chips"""
    s = N(name); P = s.point(); g = s.noise(2.6 * sc, 6, .62, .3); f = s.noise(17 * sc, 5, .7); sp = s.noise(60 * sc, 3, .6); scr = s.noise(9 * sc, 4, .7, 1.2, st=(1, 1, 7.))
    col = s.mix(s.rng(g, .36, .66), dark, base); col = s.mix(s.math('MULTIPLY', s.rng(f, .5, .72), .55), col, tuple(c * .45 for c in dark)); col = s.mix(s.math('MULTIPLY', s.rng(scr, .6, .7), .35), col, edge)
    e = s.math('MULTIPLY', s.rng(P, .52, .58), s.rng(f, .30, .58)); crev = s.rng(P, .49, .42); rg = s.math('ADD', s.rng(g, .3, .7, rough + .16, rough - .06), s.rng(sp, .3, .7, -.05, .07))
    h = s.math('ADD', s.math('MULTIPLY', f, .5), s.math('MULTIPLY', sp, .25))
    if paint:
        a, b = paint; pc = s.mix(s.rng(s.noise(1.7 * sc, 5, .6, .5), .38, .64), a, b); pc = s.mix(s.math('MULTIPLY', s.rng(f, .52, .75), .5), pc, tuple(c * .5 for c in a)); pc = s.mix(s.math('MULTIPLY', s.rng(sp, .56, .72), .3), pc, tuple(min(1, c * 1.7) for c in b))
        big = s.noise(3.4 * sc, 9, .72, .2); th = s.math('ADD', big, s.math('MULTIPLY', s.rng(P, .505, .56), .22 * wear * 2)); ch = s.rng(th, .70 - .12 * chip, .72 - .12 * chip)
        col = s.mix(ch, pc, col); m = s.math('MULTIPLY', ch, met); rg = s.mix(ch, (.42,) * 3, (rough + .1,) * 3); rg = s.math('ADD', s.sep(rg)[0], s.rng(f, .3, .7, -.08, .1)); h = s.math('ADD', h, s.math('MULTIPLY', ch, -1.2))
    else: m = met; col = s.mix(s.math('MULTIPLY', e, wear), col, edge)
    col = s.mix(s.math('MULTIPLY', crev, .75), col, (.018, .012, .008)); s.bsdf(Base_Color=col, Metallic=m, Roughness=rg, Normal=s.bump(h, bump, .02), **(dict(Coat_Weight=.25, Coat_Roughness=.25) if paint else {})); return s.m
def leather(name, a, b, edge, sc=1., rough=.5):
    s = N(name); P = s.point(); g = s.noise(2.2 * sc, 5, .6, .4); vo = s.n('ShaderNodeTexVoronoi', dict(feature='DISTANCE_TO_EDGE'), Vector=s.co, Scale=26. * sc).outputs[0]; f = s.noise(30 * sc, 4, .7); cr = s.noise(6 * sc, 5, .75, 2.)
    col = s.mix(s.rng(g, .35, .66), a, b); col = s.mix(s.math('MULTIPLY', s.rng(f, .5, .75), .4), col, tuple(c * .4 for c in a)); col = s.mix(s.math('MULTIPLY', s.rng(cr, .60, .70), .35), col, edge); col = s.mix(s.math('MULTIPLY', s.rng(P, .51, .57), .7), col, edge); col = s.mix(s.math('MULTIPLY', s.rng(P, .49, .43), .8), col, (.01, .006, .004))
    h = s.math('ADD', s.math('MULTIPLY', s.rng(vo, 0., .14), .5), s.math('ADD', s.math('MULTIPLY', f, .4), s.math('MULTIPLY', cr, .8)))
    s.bsdf(Base_Color=col, Roughness=s.rng(g, .3, .7, rough + .1, rough - .1), Normal=s.bump(h, .32, .02), Specular_IOR_Level=.45); return s.m
def herring(name, a, b, k=1.2):
    """beret: archa naqshli jun mato"""
    s = N(name); x, y, z = s.sep()[:3]; u = s.math('MULTIPLY', s.math('ARCSINE', s.math('MULTIPLY', x, .72)), 1.38); v = s.math('ADD', z, s.math('MULTIPLY', y, .5))
    w = s.noise(2.5, 2, .5); u = s.math('ADD', u, s.math('MULTIPLY', s.math('SUBTRACT', w, .5), .10)); col_w = .19 * k
    tri = s.math('PINGPONG', u, col_w); d = s.math('ADD', v, s.math('MULTIPLY', tri, .8)); st = s.math('SINE', s.math('MULTIPLY', d, 2 * 3.14159 / (.052 * k))); th = s.math('SINE', s.math('MULTIPLY', s.math('SUBTRACT', v, tri), 2 * 3.14159 / (.021 * k))); fz = s.noise(48, 4, .8); g = s.noise(1.8, 4, .6)
    A = s.mix(s.rng(g, .3, .7), a, tuple(c * .72 for c in a)); col = s.mix(s.rng(st, -.7, .7), A, b); col = s.mix(s.math('MULTIPLY', s.rng(fz, .45, .8), .5), col, tuple(min(1, c * 1.5) for c in b))
    h = s.math('ADD', s.math('ADD', s.math('MULTIPLY', st, .5), s.math('MULTIPLY', th, .22)), s.math('MULTIPLY', fz, .9)); s.bsdf(Base_Color=col, Roughness=.92, Normal=s.bump(h, .7, .016), Sheen_Weight=.45, Sheen_Roughness=.4, Sheen_Tint=(.75, .85, .62), Specular_IOR_Level=.15); return s.m
def cloth(name, a, b, sc=1., rough=.95, sheen=.4, bump=.4):
    s = N(name); g = s.noise(1.6 * sc, 5, .6); f = s.noise(45 * sc, 4, .8); m = s.noise(9 * sc, 5, .7, .8); P = s.point(); col = s.mix(s.rng(g, .32, .68), a, b); col = s.mix(s.math('MULTIPLY', s.rng(m, .5, .72), .45), col, tuple(c * .6 for c in a)); col = s.mix(s.math('MULTIPLY', s.rng(P, .495, .43), .7), col, tuple(c * .18 for c in a)); col = s.mix(s.math('MULTIPLY', s.rng(f, .5, .8), .4), col, tuple(min(1, c * 1.5) for c in b))
    s.bsdf(Base_Color=col, Roughness=rough, Normal=s.bump(s.math('ADD', f, s.math('MULTIPLY', m, .8)), bump, .02), Sheen_Weight=sheen, Sheen_Roughness=.5, Sheen_Tint=tuple(min(1, c * 2.2) for c in b), Specular_IOR_Level=.15); return s.m
def plain(name, c, rough=.5, met=0., **k): s = N(name); s.bsdf(Base_Color=c, Roughness=rough, Metallic=met, **k); return s.m
def glass(name, tint=(.80, .93, .82), refl=1.):
    """cheap clear glass: tinted see-through plus true Fresnel reflection"""
    s = N(name); fr = s.n('ShaderNodeFresnel', IOR=1.45).outputs[0]; tr = s.n('ShaderNodeBsdfTransparent', Color=tint).outputs[0]; gl = s.n('ShaderNodeBsdfGlossy', Roughness=.03).outputs[0]; x = s.n('ShaderNodeMixShader', i0=s.math('MULTIPLY', fr, refl, clamp=True), i1=tr, i2=gl); s.t.links.new(x.outputs[0], s.out.inputs[0]); return s.m
def eye(name):
    """domed optic: pale green rim, olive iris, teal crescent below, soft glowing pupil"""
    s = N(name); x, y, z = s.sep()[:3]; r = s.math('SQRT', s.math('ADD', s.math('MULTIPLY', x, x), s.math('MULTIPLY', y, y))); ramp = s.n('ShaderNodeValToRGB', Fac=s.math('DIVIDE', r, .36)); cr = ramp.color_ramp
    K = [(0, (.46, .80, .50)), (.13, (.33, .62, .36)), (.27, (.045, .062, .032)), (.62, (.040, .046, .024)), (.76, (.055, .13, .085)), (.85, (.24, .36, .18)), (.94, (.46, .58, .28)), (1, (.18, .24, .11))]
    cr.elements[0].position, cr.elements[0].color = 0, (*K[0][1], 1); cr.elements[1].position, cr.elements[1].color = 1, (*K[-1][1], 1)
    for p, c in K[1:-1]: e = cr.elements.new(p); e.color = (*c, 1)
    th = s.n('ShaderNodeMath', dict(operation='ARCTAN2'), i0=y, i1=x).outputs[0]; fib = s.n('ShaderNodeTexNoise', dict(noise_dimensions='2D'), Vector=s.n('ShaderNodeCombineXYZ', i0=s.math('MULTIPLY', th, 9.), i1=s.math('MULTIPLY', r, 6.)).outputs[0], Scale=2., Detail=3.).outputs[0]
    zone = s.math('MULTIPLY', s.rng(r, .10, .14), s.rng(r, .27, .22)); col = s.mix(s.math('MULTIPLY', zone, s.rng(fib, .45, .75)), ramp.outputs[0], (.10, .15, .07)); cres = s.math('MULTIPLY', s.rng(s.math('SUBTRACT', s.math('MULTIPLY', x, .5), y), .06, .26), s.math('MULTIPLY', s.rng(r, .17, .23), s.rng(r, .30, .25))); col = s.mix(s.math('MULTIPLY', cres, .8), col, (.05, .34, .27))
    s.bsdf(Base_Color=col, Roughness=.18, Coat_Weight=1., Coat_Roughness=.04, Emission_Color=col, Emission_Strength=.4); s.m.cycles.emission_sampling = 'NONE'; return s.m
def make():
    M = {}
    M['steel'] = metal('Polat_toq', (.20, .165, .13), (.075, .058, .045), (.62, .54, .44), .36, wear=.8)
    M['head'] = metal('Bosh_polat', (.40, .325, .24), (.215, .165, .115), (.76, .65, .5), .38, met=.82, wear=.7, sc=.8, bump=.12)
    M['pewter'] = metal('Kumushrang', (.56, .47, .345), (.33, .235, .145), (.85, .77, .63), .46, met=.8, wear=.7, sc=1.3, bump=.35)
    M['copper'] = metal('Mis', (.52, .27, .15), (.24, .11, .06), (.90, .62, .42), .42, wear=.9)
    M['ring'] = metal('Halqa', (.50, .36, .27), (.20, .125, .085), (.93, .78, .62), .27, wear=.9, sc=1.5, bump=.1)
    M['brass'] = metal('Jez', (.83, .56, .13), (.50, .27, .05), (.98, .80, .36), .47, met=.75, wear=.7, sc=1.2, bump=.3)
    M['bronze'] = metal('Bronza', (.50, .315, .15), (.25, .14, .06), (.86, .64, .36), .46, wear=.9, sc=1.6)
    M['green'] = metal('Yashil_boyoq', (.36, .26, .16), (.16, .10, .06), (.7, .58, .4), .5, met=.8, paint=((.060, .115, .062), (.165, .250, .135)), chip=1.0, wear=.7)
    M['sleeve'] = metal('Yeng_yashil', (.52, .41, .25), (.32, .23, .13), (.78, .66, .45), .55, met=.5, paint=((.10, .20, .105), (.24, .355, .19)), chip=1.2, wear=.8, sc=1.3)
    M['rubber'] = metal('Rezina', (.032, .026, .022), (.018, .014, .012), (.10, .08, .065), .5, met=0., wear=.6)
    M['tan'] = leather('Charm_sariq', (.255, .135, .052), (.40, .235, .10), (.60, .42, .22))
    M['red'] = leather('Charm_qizil', (.125, .030, .013), (.235, .064, .026), (.42, .18, .09), 1.7)
    M['band'] = leather('Charm_hoshiya', (.30, .115, .045), (.42, .175, .075), (.62, .36, .2))
    M['brown'] = leather('Charm_jigar', (.075, .038, .022), (.135, .072, .042), (.32, .2, .13))
    M['beret'] = herring('Beret_jun', (.095, .130, .068), (.190, .250, .145))
    M['lid'] = metal('Qovoq', (.62, .40, .22), (.42, .24, .12), (.9, .68, .45), .5, met=.35, wear=.5, sc=1.5, bump=.2); b = next(n for n in M['lid'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value = (.75, .45, .22, 1); b.inputs['Emission Strength'].default_value = .16
    M['roll'] = cloth('Kigiz_yashil', (.075, .13, .052), (.125, .205, .085)); M['suede'] = cloth('Zamsh', (.27, .165, .092), (.40, .265, .16), 1.2, .9, .35, .3)
    M['sock'] = cloth('Paypoq', (.72, .66, .55), (.85, .80, .70)); M['ivory'] = plain('Tish', (.86, .80, .66), .22, Coat_Weight=.6, Subsurface_Weight=.15, Subsurface_Scale=.05); M['mouth'] = plain('Ogiz_ichi', (.050, .012, .009), .55); M['tongue'] = cloth('Til', (.42, .085, .06), (.52, .13, .09), 1.5, .5, .1, .15)
    M['dark'] = plain('Qora', (.010, .008, .007), .7); M['glass'] = glass('Shisha'); M['eye'] = eye('Koz'); M['socket'] = plain('Koz_ichi', (.055, .072, .045), .45); M['map'] = plain('Xarita', (.80, .52, .06), .4, .3, Emission_Color=(.8, .45, .05, 1), Emission_Strength=.25)
    return M
