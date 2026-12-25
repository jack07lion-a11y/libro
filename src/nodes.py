"""Small helper to write shader graphs compactly."""
import bpy
class G:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
        s.out = s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s, typ, _out=0, _props=None, **inp):
        x = s.t.nodes.new('ShaderNode' + typ)
        for k, v in (_props or {}).items(): setattr(x, k, v)
        for k, v in inp.items():
            k = k.replace('_', ' '); so = x.inputs[int(k[1:])] if k[0] == 'i' and k[1:].isdigit() else x.inputs[k]; s.set(so, v)
        return x if _out is None else (x.outputs[_out])
    def set(s, so, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, so)
        elif isinstance(v, (tuple, list)) and so.type == 'RGBA' and len(v) == 3: so.default_value = (*v, 1)
        else: so.default_value = v
    def attr(s, name, what='Color', typ='GEOMETRY'): return s.n('Attribute', what, dict(attribute_name=name, attribute_type=typ))
    def math(s, op, a, b=0., c=None, clamp=False):
        k = dict(i0=a, i1=b); 
        if c is not None: k['i2'] = c
        return s.n('Math', 0, dict(operation=op, use_clamp=clamp), **k)
    def ramp(s, x, a, b, lo=0., hi=1.): return s.n('MapRange', 0, dict(interpolation_type='SMOOTHSTEP'), Value=x, From_Min=a, From_Max=b, To_Min=lo, To_Max=hi)
    def mix(s, f, a, b, mode='MIX'):
        x = s.t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode; s.set(x.inputs[0], f); s.set(x.inputs[6], a); s.set(x.inputs[7], b); return x.outputs[2]
    def noise(s, vec, scale, detail=4., rough=.55, what='Fac', dist=0.):
        x = s.n('TexNoise', None, None, Vector=vec, Scale=scale, Detail=detail, Roughness=rough, Distortion=dist); return x.outputs[0 if what == 'Fac' else 1]
    def bump(s, h, strength=.3, dist=.002, normal=None):
        k = dict(Height=h, Strength=strength, Distance=dist); 
        if normal is not None: k['Normal'] = normal
        return s.n('Bump', 0, None, **k)
    def bsdf(s, link=True, **k):
        o = s.n('BsdfPrincipled', 0, None, **k)
        if link: s.t.links.new(o, s.out.inputs[0])
        return o
    def surf(s, x): s.t.links.new(x, s.out.inputs[0]); return s.m
