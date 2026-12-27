import sys;sys.argv=['r.py'];from r import *
import r as R
W=gpath.WORK;F=Film();setup(5,432);d=pickle.load(open(W+'/s04.pkl','rb'));o=d[118];B0=dict(o[2])
print([k.name for k in F.C.OB['body'].data.shape_keys.key_blocks] if 'body' in F.C.OB and F.C.OB['body'].data.shape_keys else list(F.C.OB))
V=[(0,.8,0,0),(.45,.8,0,0),(.95,0,0,0),(.45,.4,.35,0),(0,.35,0,.35),(-.4,.7,0,0),(0,0,0,0)]
os.makedirs(W+'/sv',exist_ok=True)
for i,(p_,fr,sn,pu) in enumerate(V):
    K=dict(B0);K.update({'pucker':p_,'frown.L':fr,'frown.R':fr,'sneer':sn,'puff.L':pu,'puff.R':pu});F.S[4]={118:(o[0],o[1],K,o[3])};F.set(118,4);c=bpy.context.scene.camera;c.data.lens*=1.9;c.data.shift_y=-.0
    shot(f'{W}/sv/{i:04d}.png')
