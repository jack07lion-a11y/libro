"""Keys the performance on the rig, bakes jiggle bones, then runs the skin-wide flesh wave simulation.  usage: bakeact.py"""
import sys,time;sys.path.insert(0,'.');from lib import *;import act,types
from mathutils import Matrix
K=S_+'kuh/3_code/';bpy.ops.wm.open_mainfile(filepath=K+'kuh_rig.blend');sc=bpy.context.scene;sc.render.fps=24;rig=bpy.data.objects['KUH_Rig'];fc=bpy.data.objects['KUH_FACE'];PB=rig.pose.bones
KT=types.ModuleType('KT');exec(open(K+'KUH_tools.py').read(),KT.__dict__);T0=time.time()
for p in PB: p.rotation_mode='QUATERNION' if not p.name.startswith('eye') else 'XYZ'
def rq(n,Rm): L=PB[n].bone.matrix_local.to_3x3();return (L.inverted()@Rm@L).to_quaternion()
R=lambda a,ax:Matrix.Rotation(math.radians(a),3,ax);lastq={}
F0,F1=-100,440;EXTRA=set()
def setpose(f):
    P,Rt,H,Fa=act.pose(f/24)
    for n,v in P.items(): PB[n].location=PB[n].bone.matrix_local.to_3x3().inverted()@Vector(v);PB[n].keyframe_insert('location',frame=f)
    def kq(n,q):
        if n in lastq and lastq[n].dot(q)<0: q.negate()
        lastq[n]=q.copy();PB[n].rotation_quaternion=q;PB[n].keyframe_insert('rotation_quaternion',frame=f)
    for n,v in Rt.items(): kq(n,rq(n,R(v[2],'Z')@R(v[1],'Y')@R(v[0],'X')))
    for s,(w,y,c) in H.items():
        kq('IK_hand.'+s,rq('IK_hand.'+s,R(y,'Z')@R(w,'X')))
        for i in(1,2,3,4):
            sp=(i-2.5)*(-1 if s=='R' else 1)*4*max(0,-c/30);kq(f'finger{i}_1.{s}',rq(f'finger{i}_1.{s}',R(sp,'Y')@R(c*(1+.06*i),'X')));kq(f'finger{i}_2.{s}',rq(f'finger{i}_2.{s}',R(c*1.05,'X')))
    for k,v in Fa.items(): fc[k]=float(v);fc.keyframe_insert(f'["{k}"]',frame=f)
for f in range(F0,F1+1): setpose(f)
print('keys',time.time()-T0,flush=True)
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
for it in range(3):          # keep planted hands within reach: let the mass follow
    ms=[]
    for f in range(0,432,2):
        sc.frame_set(f);v=[(PB['IK_hand.'+s].head-PB['hand.'+s].head) for s in'RL'];ms.append(np.array(max(v,key=lambda q:q.length)))
    ms=np.repeat(np.array(ms),2,0);l=np.linalg.norm(ms,axis=1);print('miss',it,round(l.max(),3),flush=True)
    if l.max()<.012: break
    d=ms/(l[:,None]+1e-6)*np.maximum(l-.002,0)[:,None]*1.25;big=np.stack([np.where(np.abs(maximum_filter1d(d[:,k],25,mode='wrap'))>np.abs(maximum_filter1d(-d[:,k],25,mode='wrap')),maximum_filter1d(d[:,k],25,mode='wrap'),-maximum_filter1d(-d[:,k],25,mode='wrap')) for k in range(3)],1);cor=gaussian_filter1d(big,6,axis=0,mode='wrap')
    Li=PB['COG'].bone.matrix_local.to_3x3().inverted();old={}
    for f in range(F0,F1+1): sc.frame_set(f);old[f]=PB['COG'].location.copy()
    for f in range(F0,F1+1): PB['COG'].location=old[f]+Li@Vector(cor[f%432]);PB['COG'].keyframe_insert('location',frame=f)
sc.frame_set(0);KT.bake_jiggle(F0,F1);print('jiggle',time.time()-T0,flush=True)
sc.frame_start=0;sc.frame_end=431;bpy.ops.wm.save_as_mainfile(filepath=S_+'kuh_act.blend',compress=False)
# reach report: how far the wrist is from its control
dg=[]
for f in range(0,432,6):
    sc.frame_set(f);dg.append([round((PB['hand.'+s].head-PB['IK_hand.'+s].head).length,2) for s in'RL'])
print('reach miss R/L',[(i*6,d) for i,d in enumerate(dg) if max(d)>.05]);print(time.time()-T0)
