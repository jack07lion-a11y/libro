"""Jannat materiallari: oltin, kumush, marvarid, zumrad, yoqut, nur."""
import numpy as np, bpy, tex
from lib import G, image
IM = {}
def tx(g, k, uv, ch='Color'):
    if not IM:
        l, h, f, r = tex.star(); IM['star'] = image('star', np.stack([l, h, f], -1)); IM['ros'] = image('ros', r); m, h = tex.vine(); IM['vine'] = image('vine', np.stack([m, h, m], -1)); a, b, c = tex.brick(); IM['brick'] = image('brick', np.stack([a, b, c], -1)); IM['lat'] = image('lat', tex.lattice())
    n = g.t.nodes.new('ShaderNodeTexImage'); n.image = IM[k]; n.interpolation = 'Cubic'; g.set(n.inputs[0], uv); s = g.n('SeparateColor', None, None, Color=n.outputs[0]); return s.outputs
GOLD, GOLD2, SILV, PEARL = (1., .66, .24), (.98, .50, .13), (.90, .92, .95), (.93, .89, .84)
def uvs(g, s=1.): u = g.n('UVMap', 0, dict(uv_map='uv')); return g.n('Mapping', 0, None, Vector=u, Scale=(s, s, 1)) if s != 1 else u
def all():
    R = {}
    def mk(k): g = G('J_' + k); R[k] = g.m; return g
    g = mk('gold'); p = g.n('TexCoord', 3); n = g.noise(p, .8, 5); g.bsdf(Base_Color=g.mix(n, GOLD, GOLD2), Metallic=1., Roughness=g.ramp(n, .3, .7, .16, .34), Normal=g.bump(g.noise(p, 3., 4), .12, .05))
    g = mk('goldvine'); u = uvs(g); v = tx(g, 'vine', u); g.bsdf(Base_Color=g.mix(v[0], (.80, .40, .10), (1., .74, .34)), Metallic=1., Roughness=g.ramp(v[0], 0, 1, .42, .17), Normal=g.bump(v[1], .9, .35))
    g = mk('pearl'); p = g.n('TexCoord', 3); n = g.noise(p, .25, 5, .6, dist=1.5); g.bsdf(Base_Color=g.mix(n, (.95, .90, .84), (.86, .88, .93)), Roughness=.22, Coat_Weight=.8, Coat_Roughness=.05, Specular_IOR_Level=.7, Thin_Film_Thickness=430., Thin_Film_IOR=1.6)
    g = mk('pearlvine'); u = uvs(g); v = tx(g, 'vine', u); n = g.noise(u, 3., 4); g.bsdf(Base_Color=g.mix(v[0], g.mix(n, (.95, .90, .83), (.85, .88, .93)), GOLD), Metallic=v[0], Roughness=g.ramp(v[0], 0, 1, .2, .22), Coat_Weight=.6, Coat_Roughness=.05, Thin_Film_Thickness=430., Thin_Film_IOR=1.5, Normal=g.bump(v[1], .7, .25))
    g = mk('pearlstar'); u = uvs(g); v = tx(g, 'star', u); r = tx(g, 'ros', u); base = g.mix(v[2], (.94, .90, .84), (.86, .90, .95)); base = g.mix(r[0], base, (.02, .36, .20)); g.bsdf(Base_Color=g.mix(v[0], base, GOLD), Metallic=v[0], Roughness=.2, Coat_Weight=.7, Coat_Roughness=.04, Normal=g.bump(v[1], .7, .25))
    g = mk('brick'); u = uvs(g); b = tx(g, 'brick', u); c = g.mix(b[1], g.mix(b[2], GOLD, (.95, .55, .18)), g.mix(b[2], SILV, (.80, .84, .90))); g.bsdf(Base_Color=g.mix(b[0], (.10, .045, .03), c), Metallic=b[0], Roughness=g.math('ADD', .2, g.math('MULTIPLY', b[2], .14)), Normal=g.bump(b[0], .8, .3))
    for k, c1, c2 in (('emer', (.0, .20, .10), (.01, .42, .22)), ('ruby', (.35, .0, .02), (.65, .02, .05)), ('saph', (.0, .07, .30), (.02, .22, .55))):
        g = mk(k); p = g.n('TexCoord', 3); g.bsdf(Base_Color=g.mix(g.noise(p, .7, 4, dist=1.), c1, c2), Roughness=.08, Coat_Weight=1., Coat_Roughness=.02, Specular_IOR_Level=.8)
    g = mk('enamel'); u = uvs(g); v = tx(g, 'vine', u); g.bsdf(Base_Color=g.mix(v[0], g.mix(g.noise(u, 2., 3), (.0, .26, .24), (.02, .42, .38)), GOLD), Metallic=v[0], Roughness=.16, Coat_Weight=.9, Coat_Roughness=.03, Normal=g.bump(v[1], .7, .25))
    g = mk('glow'); u = uvs(g); l = tx(g, 'lat', u); sx = g.n('SeparateXYZ', None, None, Vector=u).outputs; e = g.n('Emission', 0, None, Color=g.mix(g.noise(u, 1.3, 2), (1., .50, .20), (1., .70, .40)), Strength=g.math('MULTIPLY', l[0], g.ramp(g.noise(g.n('TexCoord', 3), .06, 2), .42, .68, .10, 2.2))); b = g.bsdf(False, Base_Color=GOLD, Metallic=1., Roughness=.3); g.surf(g.n('MixShader', 0, None, i0=l[0], i1=b, i2=e)); g.m.cycles.emission_sampling = 'NONE'
    g = mk('light'); g.surf(g.n('Emission', 0, None, Color=(1., .80, .50), Strength=9.)); g.m.cycles.emission_sampling = 'NONE'
    return R
ORDER = ['gold', 'goldvine', 'pearl', 'pearlvine', 'pearlstar', 'brick', 'emer', 'ruby', 'saph', 'enamel', 'glow', 'light']
I = {k: i for i, k in enumerate(ORDER)}
