import sys,time;sys.path.insert(0,'.');from lib import *;import env,json
tag=sys.argv[1];pct=int(sys.argv[2]);spp=int(sys.argv[3]);T=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);sc=setup(spp);env.build();env.sky();cam(env.CAM,env.TGT,env.HF);env.set_time(100);print('built',time.time()-T)
m=np.array(env.MOON);light('SUN',tuple(m*40),(0,0,0),1.1,(.62,.74,1.),.02)
for p,k in env.FIRES: light('POINT',p,None,950*k,(1.,.42,.13),.35)
sc.render.resolution_percentage=pct;sc.render.filepath=S_+f'env_{tag}.png';T=time.time();bpy.ops.render.render(write_still=True);print('render',time.time()-T)
