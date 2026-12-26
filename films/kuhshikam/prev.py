import sys;sys.path.insert(0,'.');from lib import *;import cv2
fr=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and ',' in sys.argv[2] else list(range(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])));tag=sys.argv[1];loc=(0,-16,1.3)
bpy.ops.wm.open_mainfile(filepath=S_+'kuh_act.blend');sc=setup(6);sc.cycles.use_adaptive_sampling=False;sc.cycles.max_bounces=2
for n in('KUH_Moss',): bpy.data.objects[n].hide_render=True
c=cam(loc,(0,0,5.2),44);w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.35,.45,1);light('SUN',(-6,-8,12),(0,0,4),3,(1,.9,.8),.2)
mesh('g',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[[(0,1,2,3)]]);sc.render.resolution_percentage=33
import os
os.makedirs(S_+'pv',exist_ok=True);L=[]
for f in fr:
    sc.frame_set(f);sc.render.filepath=S_+f'pv/{tag}{f:04d}.png';bpy.ops.render.render(write_still=True);im=cv2.imread(sc.render.filepath);cv2.putText(im,f'{f} {f/24:.2f}',(8,28),0,.8,(255,255,255),2);L.append(im)
n=int(sys.argv[5]) if len(sys.argv)>5 else 8
while len(L)%n: L.append(L[0]*0)
cv2.imwrite(S_+f'pv_{tag}.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
