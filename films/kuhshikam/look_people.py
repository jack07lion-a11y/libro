import pickle,sys;from lib import *
bpy.ops.wm.read_factory_settings(use_empty=True);L=pickle.load(open(S_+'people.pkl','rb'));m=crowd_mat();sc=setup(20)
def add(q,j,loc,rz): o=mesh('p',q['V'][j%q['n']],[q['F3'],q['F4']],dict(rest=q['rest'],C=q['C'],cls=q['cls']),m);o.location=loc;o.rotation_euler=(0,0,rz)
I=[13,0,8,14,2,9,17,22];[add(L[k],i*5,((i-3.5)*1.15,-.0,0),.5-.12*i) for i,k in enumerate(I)]
I=[4,10,15,26,20,5,18,12];[add(L[k],i*4+2,((i-3.5)*1.3,-2.6*-1,0),.5) for i,k in enumerate(I)]
[add(L[28+i],i*4,((i-1.5)*2.9,6,0),1.) for i in range(4)]
mesh('g',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[[(0,1,2,3)]]);cam((0,-9.5,2.2),(0,0,1.15),54,1800,900)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.35,.45,1);light('SUN',(5,-6,8),(0,0,0),3.5,(1,.85,.7),.05)
sc.render.filepath=S_+'people.png';bpy.ops.render.render(write_still=True)
