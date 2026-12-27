import sys; from core import *; import critter as cr
def setup(w=640, h=640, spp=16, th=4):
    S = bpy.context.scene; S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = spp; c.adaptive_threshold = .05; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4; S.render.resolution_x, S.render.resolution_y = w, h; S.render.threads_mode = 'FIXED'; S.render.threads = th; S.view_settings.view_transform = 'AgX'; S.cycles_curves.shape = 'RIBBONS'; return S
def light(p, to, e, size, col):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = size; l.color = col; o = link(bpy.data.objects.new('a', l)); o.matrix_world = tm(p, to); return o
def tm(p, to):
    from mathutils import Matrix, Vector; q = (Vector(to) - Vector(p)).to_track_quat('-Z', 'Y'); return Matrix.Translation(p) @ q.to_matrix().to_4x4()
def cam(p, to, lens):
    c = bpy.data.cameras.new('c'); c.lens = lens; o = link(bpy.data.objects.new('c', c)); o.matrix_world = tm(p, to); bpy.context.scene.camera = o; return o
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); S = setup(560, 700, 12); W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.20, .24, .32, 1)
    k = cr.Critter(cr.MOM if len(sys.argv) > 2 and sys.argv[2] == 'mom' else cr.KID); print(len(k.v), 'verts')
    P = dict(t=0., scale=1., face=dict(gaze=(0., 0.)), M=k.joints({}), tail=np.array([[-.2, 0, .24], [-.38, 0, .15], [-.55, 0, .14], [-.72, .02, .22], [-.82, .03, .42], [-.80, .03, .65], [-.72, .03, .85]]))
    EX = dict(rest={}, sad=dict(face=dict(gaze=(0, .25), sad=1, browin=1, sadm=1), hdp=.25, ear=1.3, ear2=.6, earsp=.5), joy=dict(face=dict(gaze=(0, -.1), smile=1, cheek=1, squint=.5, jaw=.8, brow=.7), earsp=-.1, haL=(.22, .1, .42), haR=(.22, .1, .42)), angry=dict(face=dict(gaze=(0, 0), angry=1, frown=1), haL=(.35, .05, .45), haR=(.2, .12, .36), fdL=(0, -.2, 1), pnL=(1, 0, 0)), blink=dict(face=dict(gaze=(0, 0), blink=1, smile=.5), hdp=.1))[sys.argv[1]]
    a = dict(EX); P['face'].update(a.pop('face', {})); P['M'] = k.joints(a)
    for n, v in k.solve(P).items(): setpos(bpy.data.objects[n], v)
    v = np.array([[-9, -9, 0], [9, -9, 0], [9, 9, 0], [-9, 9, 0.]]); g = G('fl'); g.bsdf(Base_Color=(.25, .24, .23)); mesh('fl', v, [[0, 1, 2, 3]], g.m)
    light((2.5, 2., 2.6), (0, 0, .7), 130, 1.2, (1, .86, .7)); light((-2.2, -1.5, 2.2), (0, 0, .8), 160, .8, (.6, .75, 1)); light((2.5, -2.5, 1.), (0, 0, .7), 25, 2, (.7, .8, 1))
    view = sys.argv[3] if len(sys.argv) > 3 else 'q'; p, to, l = dict(q=((3.4, 1.7, 1.0), (.0, 0, .74), 62), f=((3.6, .0, .8), (0, 0, .76), 62), s=((0, 4, .8), (-.1, 0, .74), 62), b=((-3.4, 1.7, 1.2), (0, 0, .72), 62), c=((2.2, .8, .85), (.1, 0, .78), 85))[view]; cam(p, to, l)
    import time; t = time.time(); S.render.filepath = f'{C}/look_{sys.argv[1]}_{view}.png'; bpy.ops.render.render(write_still=True); print('render', time.time() - t)
