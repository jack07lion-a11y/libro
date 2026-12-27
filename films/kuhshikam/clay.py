"""CLAY panel : same animation, one grey material, soft studio light.   clay.py <frames a:b:step or list> <spp> <outdir>"""
import sys,os,time;sys.argv.append('clay');import scene as S;from lib import *
Y0,Y1=380,1500        # rows of the 1080x1920 frame that are rendered
def build(spp):
    sc=S.build(spp,100);vl=sc.view_layers[0];m=NT('clay');m.b.inputs['Base Color'].default_value=(.56,.545,.54,1);m.b.inputs['Roughness'].default_value=.62;m.b.inputs['Specular IOR Level'].default_value=.3;vl.material_override=m.m
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' or o.name.startswith(('fire','win')): o.hide_render=True
    light('SUN',(-6,-11,12),(0,0,0),2.3,(1.,.985,.97),.12);light('SUN',(9,4,7),(0,0,0),.9,(.95,.97,1.),.3)
    w=bpy.data.worlds.new('grey');sc.world=w;w.use_nodes=True;s=NT.__new__(NT);s.t=w.node_tree;lp=s.n('LightPath').outputs['Is Camera Ray'];s.l(s.mix(lp,(.30,.30,.31,1),(.0075,.007,.0085,1)),s.t.nodes['Background'].inputs[0])
    r=sc.render;r.use_motion_blur=False;r.use_border=True;r.use_crop_to_border=True;r.border_min_x,r.border_max_x=0,1;r.border_min_y,r.border_max_y=1-Y1/1920,1-Y0/1920;sc.view_settings.view_transform='Standard';sc.view_settings.look='None';vl.use_pass_z=False
    try: r.image_settings.media_type='IMAGE'
    except Exception: pass
    r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8';sc.cycles.max_bounces=2;sc.cycles.diffuse_bounces=1;return sc
if __name__=='__main__':
    a,spp,out=sys.argv[1],int(sys.argv[2]),sys.argv[3];fr=list(range(*map(int,a.split(':')))) if ':' in a else [int(x) for x in a.split(',')];os.makedirs(out,exist_ok=True);sc=build(spp);print('BUILT',flush=True)
    for f in fr:
        p=f'{out}/{f:04d}.png'
        if os.path.exists(p): continue
        T=time.time();used=S.update(f);sc.render.filepath=f'{out}/tmp{os.getpid()}.png';bpy.ops.render.render(write_still=True);os.replace(sc.render.filepath,p)
        for k in[k for k in S.PM if k not in used and len(S.PM)>260]:
            if S.PM[k].users==0: bpy.data.meshes.remove(S.PM.pop(k))
        print('F',f,round(time.time()-T,1),flush=True)
