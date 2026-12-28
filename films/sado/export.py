"""python3 export.py outdir : the child and the mother as two ordinary .blend files (no set, no fog, a calm standing pose, studio light, camera)"""
import sys, os; from core import *; import film as F, world as wd, stage
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True); wd.World.finish = lambda s: None
for who, name, seen in (('kid', 'Quyoncha_bola', 'qizil sharf'), ('mom', 'Quyoncha_ona', 'yashil sharf, fonar')):
    bpy.ops.wm.read_factory_settings(use_empty=True); S = stage.setup(1000, 1000, 24); film = F.Film(1.); c, sc = (film.kid, film.ks) if who == 'kid' else (film.mom, film.ms)
    a0 = dict(pos=(0, 0, 0), yaw=0., face=dict(gaze=(0., 0.), smile=.75, cheek=.35, jaw=-.14), ear=.06, ear2=.10, earsp=.04, tail=0., haL=(.17, .26, .30), haR=(.17, .26, .30) if who == 'kid' else (.26, .32, .62))
    dyn = F.Dyn(c, lambda t: dict(a0), 'A', 1.2, .12, sc.rib); O, M = film.pose(c, dyn, dict(a0), 1., sc); keep = list(c.objs) + [sc.loop] + list(sc.o)
    if who == 'mom': h = M['haR'] @ np.r_[c.J['tip'] * [1, -1, 1] - [0, 0, .02], 1]; O.update(film.lan.solve(h[:3], 0., sw=0.)); keep += [film.lan.m, film.lan.g]
    for n, v in O.items(): setpos(bpy.data.objects[n], v)
    for o in list(bpy.data.objects):
        if o not in keep: bpy.data.objects.remove(o)
        else: o.hide_render = False
    k = bpy.data.collections.new(name); S.collection.children.link(k); S.name = name
    for o in keep:
        for q in list(o.users_collection): q.objects.unlink(o)
        k.objects.link(o)
        if o.data and o.data.attributes.get('velocity'): o.data.attributes.remove(o.data.attributes['velocity'])
    k.asset_mark(); k.asset_data.description = f'{name}: {seen}'
    W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.20, .24, .32, 1)
    stage.light((2.5, 2., 2.6), (0, 0, .7), 130, 1.2, (1, .86, .7)); stage.light((-2.2, -1.5, 2.2), (0, 0, .8), 160, .8, (.6, .75, 1)); stage.light((2.5, -2.5, 1.), (0, 0, .7), 25, 2, (.7, .8, 1)); stage.cam((3.7, 1.5, 1.05), (0, 0, .74), 78)
    v = np.array([[-9, -9, 0], [9, -9, 0], [9, 9, 0], [-9, 9, 0.]]); g = G('pol'); g.bsdf(Base_Color=(.25, .24, .23)); mesh('pol', v, [[0, 1, 2, 3]], g.m); S.view_settings.exposure = .3
    for _ in range(3): bpy.data.orphans_purge(do_recursive=True)
    f = f'{out}/{name}.blend'; bpy.ops.wm.save_as_mainfile(filepath=f, compress=True); print('OK', name, len(keep), 'objects', round(os.path.getsize(f) / 1e6, 1), 'MB', flush=True)
