import sys;sys.path.insert(0,'.');from lib import *;import pickle
bpy.ops.wm.open_mainfile(filepath=S_+'kuh_act.blend');sc=bpy.context.scene;PB=bpy.data.objects['KUH_Rig'].pose.bones;O={}
for f in range(432):
    sc.frame_set(f)
    for n in['hand.L','hand.R','head']+[f'finger{i}_{j}.{s}' for i in(1,2,3,4) for j in(1,2) for s in'LR']:
        O.setdefault(n,[]).append(np.r_[np.array(PB[n].matrix@PB[n].bone.matrix_local.inverted()).ravel(),np.array(PB[n].head),np.array(PB[n].tail)])
O={k:np.array(v) for k,v in O.items()};pickle.dump(O,open(S_+'rig.pkl','wb'))
for s,b in(('R',150),('L',380)):
    tips=np.mean([O[f'finger{i}_2.{s}'][:,19:22] for i in(1,2,3,4)],0);pal=O['hand.'+s][:,19:22]
    M=O['head'][b][:16].reshape(4,4);print(s,'tips',tips[b].round(2),'palm',pal[b].round(2),'wrist',O['hand.'+s][b,16:19].round(2),'mouth',(M@[-.85,-2.0,6.95,1]).round(2)[:3]);g=98 if s=='R' else 328;print('grab tips',tips[g].round(2),'palm',pal[g].round(2))
