"""kadr render: r.py kadrlar(a:b:st yoki 1,2,3) papka namuna kenglik [soch]"""
import sys,pickle,time,os;ARG=sys.argv;import gpath
from props import *
from edit import *
import summit as SM
from edit import cam
class Film:
    def __init__(s,n=200000):
        s.C=Char(n);s.G,_=glasses(s.C.ao);s.CH,_=chain(P0.astype(float));s.W=SM.Summit();s.S={}
        s.tk=[]
        for n_,o_ in s.C.OB.items():       # front teeth slip behind the lips when the mouth is pushed out
            if n_.startswith('tooth_'):
                if o_.data.shape_keys is None: o_.shape_key_add(name='Basis')
                q_=o_.shape_key_add(name='ichkari');v_=np.array([x.co[:] for x in o_.data.vertices]);q_.data.foreach_set('co',(v_+[0,.16,.09]).astype(np.float32).ravel());s.tk.append(q_)
        def ar(nm,size,col): l=bpy.data.lights.new(nm,'AREA');l.size=size;l.color=col;o=bpy.data.objects.new(nm,l);bpy.context.scene.collection.objects.link(o);return o
        s.fill=ar('fill',3.0,(1.,.90,.78));s.fill.visible_glossy=False;s.rf=ar('rockfill',7.,(1.,.86,.74));s.rf.visible_glossy=False;s.eye=ar('eye',.8,(1,.96,.9));s.rim=ar('rim',1.6,(1.,.80,.56));s.rim.visible_glossy=False
        lc=bpy.data.collections.new('faqat_guncha')
        for o in[*s.C.OB.values(),s.C.H['obj'],*s.G.children,s.CH]:
            if o.type!='ARMATURE': lc.objects.link(o)
        rc=bpy.data.collections.new('faqat_qoya');rc.objects.link(s.W.rock);s.rf.light_linking.receiver_collection=rc
        for o in(s.fill,s.eye,s.rim): o.light_linking.receiver_collection=lc
    def set(s,f,k=None,only=False):
        k=shot_of(f) if k is None else k
        if k not in s.S: s.S={**({1:s.S[1]} if 1 in s.S else {}),k:pickle.load(open(gpath.WORK+f'/s{k:02d}.pkl','rb'))}
        W,B,K_,o=s.S[k][f];[setattr(q_,'value',float(np.clip(K_.get('pucker',0)/.7,0,1))) for q_ in s.tk];s.C.apply(B,K_,o.astype(np.float32));q=SH[k];W=W.astype(float);s.W.look(q['look'],q['sun'])
        s.G.matrix_world=Matrix((W[IX['head']]@INV0[IX['head']]).tolist());s.CH.matrix_world=Matrix((W[IX['chest']]@INV0[IX['chest']]).tolist())
        for x in s.G.children: x.hide_render='g' not in q['acc']
        s.CH.hide_render='c' not in q['acc']
        loc,t,l,ro=cam(f,k);loc=loc.copy();loc[2]=max(loc[2],SM.g(loc[0],loc[1])+.10);c=camera(loc,t,l);c.rotation_euler=((Q(t)-Q(loc)).to_track_quat('-Z','Y')@__import__('mathutils').Quaternion((0,0,1),np.radians(ro))).to_euler();d=c.data;d.sensor_fit='VERTICAL';d.sensor_height=36;d.sensor_width=36;d.clip_end=4000;d.clip_start=.02
        hd=W[IX['head']][:3,3]+W[IX['head']][:3,:3]@R0[IX['head']][:3,:3].T@np.array([0,-.55,.45]);fc=hd if k!=17 else hd*.6+np.array([0,-.3,.4]);d.dof.use_dof=True;d.dof.aperture_fstop=q['fs']*.55;d.dof.focus_distance=max(.06,float((fc-loc)@(np.array(t)-loc)/np.linalg.norm(np.array(t)-loc)))
        d.dof.use_dof=not(k==2 and np.linalg.norm(np.array(t)-loc)<1.4)
        # real camera motion blur, only where the camera is fast
        sc=bpy.context.scene;c.animation_data_clear();c.rotation_mode='QUATERNION';qs=[];sc.frame_set(1);sc.render.use_motion_blur=False
        for j in(-1,0,1):
            l2,t2,_,r2=cam(f+j*.5,k);l2=l2.copy();l2[2]=max(l2[2],SM.g(l2[0],l2[1])+.10);w_=(Q(t2)-Q(l2)).to_track_quat('-Z','Y')@__import__('mathutils').Quaternion((0,0,1),np.radians(r2));qs.append((l2,w_))
        dl=np.linalg.norm(qs[2][0]-qs[0][0])/max(.3,np.linalg.norm(np.array(t)-loc));da=qs[0][1].rotation_difference(qs[2][1]).angle;px=(dl+da)*l/36*1920
        c.rotation_quaternion=qs[1][1];s.px=px
        if px>9 and not only:
            for j,(l2,w_) in enumerate(qs):
                if j and w_.dot(qs[j-1][1])<0: w_.negate()
                c.location=l2;c.rotation_quaternion=w_;c.keyframe_insert('location',frame=1+(j-1)*.5);c.keyframe_insert('rotation_quaternion',frame=1+(j-1)*.5)
            sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.42;sc.frame_set(1)
        D=loc-hd;L=np.linalg.norm(D);n=D/L;r=np.cross([0,0,1.],n);r/=np.linalg.norm(r);sd=1 if s.W.S@r<0 else -1       # fill comes from the side away from the sun
        def put(o,pos,e,tg=hd): o.location=pos;o.rotation_euler=(Q(tg)-Q(pos)).to_track_quat('-Z','Y').to_euler();o.data.energy=e
        ch=W[IX['chest']][:3,3]+np.array([0,0,.25]);put(s.fill,ch+n*3.5+r*sd*1.5+np.array([0,0,.75]),760*(.68 if q['look']=='blue' else 1),ch);put(s.rf,hd+n*7+r*sd*4+np.array([0,0,3.5]),1500,np.array([0,0,-1.2]));put(s.eye,hd+n*3.4-r*sd*1.1+np.array([0,0,1.0]),34);put(s.rim,hd-n*2.6-r*sd*1.8+np.array([0,0,1.7]),420);s.rim.hide_render=k in(1,13,15)
        for x in(s.W.rock,s.W.cl,s.W.mt): x.hide_render=only
        sc=bpy.context.scene;sc.render.film_transparent=only;sc.render.image_settings.color_mode='RGBA' if only else 'RGB'
def setup(spp,w):
    cycles(spp,(w,w*16//9),5);sc=bpy.context.scene;cy=sc.cycles;cy.use_light_tree=False;cy.denoising_prefilter='ACCURATE';sc.render.use_persistent_data=True;cy.transparent_max_bounces=8;cy.transmission_bounces=2;cy.glossy_bounces=3;cy.diffuse_bounces=2;cy.sample_clamp_indirect=3;cy.sample_clamp_direct=14;sc.view_settings.exposure=.12;sc.view_settings.look='AgX - High Contrast';sc.render.image_settings.color_depth='16'
if __name__=='__main__':
    a=ARG[1];L=list(range(*[int(x) for x in a.split(':')])) if ':' in a else [int(x) for x in a.split(',')];out=ARG[2];os.makedirs(out,exist_ok=True);T=time.time();F=Film(int(ARG[5]) if len(ARG)>5 else 200000);setup(int(ARG[3]),int(ARG[4]));print('built',round(time.time()-T,1),flush=True)
    J=[(f'{f:04d}',f,None,False) for f in L]
    if len(ARG)>6: J+=[(f'a{f:04d}',f,1,True) for f in range(47,55)]+[(f'e{f:04d}',f,1,False) for f in range(73,82)]      # rejissyor o'tishlari
    for nm,f,k,on in J:
        fn=f'{out}/{nm}.png'
        if os.path.exists(fn): continue
        T=time.time();F.set(f,k,on);bpy.context.scene.cycles.samples=int(ARG[3]) if F.px<60 or on else max(5,int(int(ARG[3])*.6));T1=time.time();shot(fn+'.tmp.png');os.replace(fn+'.tmp.png',fn);print('F',nm,round(T1-T,1),round(time.time()-T1,1),round(F.px),flush=True)
