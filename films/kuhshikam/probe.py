import bpy,time,math,numpy as np
from mathutils import Vector
K='/tmp/claude-0/s/480294628634/scratchpad/kuh/3_code/';t=time.time();bpy.ops.wm.open_mainfile(filepath=K+'kuh_rig.blend');sc=bpy.context.scene;rig=bpy.data.objects['KUH_Rig'];print('open',time.time()-t)
print([ (o.name,len(o.data.vertices)) for o in bpy.data.objects if o.type=='MESH'],[o.name for o in bpy.data.objects if o.type!='MESH'])
for n in('hand.L','hand.R','foot.L','foot.R','head','upperarm.L','upperarm.R','forearm.R','finger1_2.R','finger4_2.R','j_belly','eye1','eye2','j_sac'):
    b=rig.data.bones[n];print(n,[round(x,2) for x in b.head_local],[round(x,2) for x in b.tail_local])
P=np.array([o.matrix_world@v.co for o in [bpy.data.objects['KUH_Body']] for v in o.data.vertices]);print(P.min(0),P.max(0));
T=np.array([v.co for v in bpy.data.objects['KUH_Teeth_Lower'].data.vertices]);print('teeth',T.min(0),T.max(0),T.mean(0))
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);o.location=(0.3,-21,1.5);o.rotation_euler=(math.radians(90+14),0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36/2/math.tan(math.radians(19));sc.camera=o
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.14,.22,1)
def L(loc,e,col,s):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.color=col;l.size=s;q=bpy.data.objects.new('l',l);q.location=loc;q.rotation_euler=(Vector((0,0,6))-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(q)
L((13,6,17),5200,(.62,.75,1),5);L((-10,-14,14),1500,(.75,.85,1),7);L((-3,-10,.6),700,(1,.5,.2),3)
r=sc.render;r.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;r.resolution_x=1080;r.resolution_y=1920;r.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
for k in(1,2):
    t=time.time();rig.pose.bones['COG'].location=(0,0,-.1*k);r.filepath=f'/tmp/claude-0/s/480294628634/scratchpad/pr{k}.png';bpy.ops.render.render(write_still=True);print('render',time.time()-t)
