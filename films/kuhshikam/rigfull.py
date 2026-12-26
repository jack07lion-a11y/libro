"""World-space rig controls for the CLAY panel : bone lines, control rings, face landmarks."""
import sys;sys.path.insert(0,'.');from lib import *;import pickle
bpy.ops.wm.open_mainfile(filepath=S_+'kuh_act.blend');sc=bpy.context.scene;R=bpy.data.objects['KUH_Rig'];PB=R.pose.bones;names=[b.name for b in PB if not b.name.startswith('LOCK')]
for o in bpy.data.objects:            # only the skeleton is needed, skip the heavy meshes
    if o.type=='MESH': o.modifiers.clear();o.hide_viewport=True
M=np.zeros((432,len(names),4,4),np.float32);L=np.array([PB[n].bone.length for n in names])
for f in range(432):
    sc.frame_set(f)
    for i,n in enumerate(names): M[f,i]=np.array(R.matrix_world@PB[n].matrix)
F=bpy.data.objects['KUH_FACE'];K=[k for k in F.keys() if isinstance(F[k],float)]
pickle.dump(dict(names=names,parent=[PB[n].parent.name if PB[n].parent else None for n in names],M=M,L=L),open(S_+'rigfull.pkl','wb'));print('ok',M.shape,len(K))
