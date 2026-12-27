import sys; sys.argv = ['x', '/tmp/b', '960', '540', '6', 'M:2.5', '4']; import os, shutil; shutil.rmtree('/tmp/b', True); src = open('render.py').read(); exec(compile(src, 'render.py', 'exec'))
def T(n, **k):
    for a, v in k.items(): o, p = (c, a) if hasattr(c, a) else (r, a); setattr(o, p, v)
    r.filepath = f'/tmp/b/{n}.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('BENCH', n, round(time.time() - t, 1), flush=True)
T('again'); T('b3', max_bounces=3, transmission_bounces=2, diffuse_bounces=1, glossy_bounces=2); T('noblur', use_motion_blur=False); T('nodn', use_denoising=False); r.use_motion_blur = True; c.use_denoising = True; T('spp4', samples=4)
