import sys, time; from core import *; import stage as look, world, critter
bpy.ops.wm.read_factory_settings(use_empty=True); S = look.setup(768, 432, 8); t0 = time.time(); W = world.World(); W.finish(); print('build', time.time() - t0)
p, cam, to, lens, out = float(sys.argv[1]), *[eval(a) for a in sys.argv[2:4]], float(sys.argv[4]), sys.argv[5]
W.state(p, 0., cam); W.lamp('key', (2, -5, 6), (0, 0, 0), 300 * (1 - p), 4, (.6, .75, 1)); W.lamp('rim', (0, 0, 9), (0, 0, 0), 0, 1, (1, 1, 1)); W.lamp('fill', (0, 0, 9), (0, 0, 0), 0, 1, (1, 1, 1))
for n, v in {**W.flags(0., 1.), **W.bell(None), 'cloud': W.clouds(0.)}.items(): setpos(bpy.data.objects[n], v)
look.cam(cam, to, lens); S.camera.data.clip_end = 5000; S.render.filepath = f'{C}/{out}.png'; t0 = time.time(); bpy.ops.render.render(write_still=True); print('render', time.time() - t0)
