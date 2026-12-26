"""Assembles the film scene and renders frames to multilayer EXR.   scene.py <list|a:b:step> <pct> <spp> <outdir> [clay]"""
import sys,time,os,json,pickle;sys.path.insert(0,'.');from lib import *;import act
CLAY='clay' in sys.argv
def build(spp,pct):
    global env,CR,CREA,crea_off,PPL,PM,POOL,CL,CO,LT,TREES,WAT,LFIRE,DEB
    import env as env;K=S_+'kuh_act.blend';bpy.ops.wm.open_mainfile(filepath=K);sc=setup(spp);sc.frame_set(0);J=json.load(open(S_+'creature.json'));CR=np.memmap(S_+'creature.dat',np.float32,'r',shape=(432,J['off'][-1],3));CREA=[]
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    for k,nm in enumerate(J['names']):
        o=bpy.data.objects[nm];mw=o.matrix_world.copy();o.modifiers.clear();o.animation_data_clear()
        if o.data.shape_keys: o.shape_key_clear()
        o.parent=None;o.matrix_world=mw;assert (np.abs(np.array(mw)-np.eye(4)).max()<1e-4),nm;v=o.data.attributes.new('velocity','FLOAT_VECTOR','POINT');CREA.append((o,J['off'][k],J['off'][k+1]))
    for nm in('KUH_Rig','KUH_FACE'): bpy.data.objects.remove(bpy.data.objects[nm])
    env.build();env.sky();env.sst;L=pickle.load(open(S_+'people.pkl','rb'));PPL=pickle.load(open(S_+'runners.pkl','rb'));cm=crowd_mat();PM={}
    CO=[]
    for i,p in enumerate(PPL): o=bpy.data.objects.new(f'P{i}',None if False else bpy.data.meshes.new('e'));sc.collection.objects.link(o);CO.append(o)
    def pmesh(k,j):
        if (k,j) not in PM:
            q=L[k];n=q['n'];vel=(q['V'][(j+1)%n]-q['V'][(j-1)%n])*12.;vel[:,1]-=q['stride']*24/n;l=np.linalg.norm(vel,axis=1,keepdims=True);vel*=np.minimum(1,18/(l+1e-6));PM[k,j]=mesh(f'p{k}_{j}',q['V'][j],[q['F3'],q['F4']],dict(rest=q['rest'],C=q['C'],cls=q['cls'],velocity=vel),cm,True,False)
        return PM[k,j]
    globals()['pmesh']=pmesh
    CL=[]
    for i,c in enumerate(pickle.load(open(S_+'clips.pkl','rb'))): o=mesh(f'clip{i}',c['V'][0],[c['F3'],c['F4']],dict(rest=c['rest'],C=c['C'],cls=c['cls'],velocity=c['V'][0]*0),cm);CL.append((o,c))
    TREES=[(o,np.array(o.rotation_euler),float(np.hypot(o.location.x,o.location.y))) for o in bpy.data.objects if o.name.startswith('tree')]
    w=bpy.data.objects['water'];x=np.empty(len(w.data.vertices)*3,np.float32);w.data.vertices.foreach_get('co',x);WAT=(w,x.reshape(-1,3))
    # clods thrown up by the slams
    DEB=[];q=np.random.default_rng(77);R_=[m for m in bpy.data.meshes if m.name.startswith('rock')]
    for h,(t,k,x_,y_) in enumerate(act.HITS[:4]):
        for i in range(int(46*k)): a=q.random()*6.28;sp=q.uniform(.6,3.2);o=bpy.data.objects.new('clod',R_[q.integers(len(R_))]);sc.collection.objects.link(o);DEB.append((o,t,np.array([x_+.75*math.cos(a),y_+.6*math.sin(a),.05]),np.array([sp*math.cos(a),sp*math.sin(a),q.uniform(2.2,6.2)*k**.5]),q.gamma(1.4,.030)+.018,q.normal(0,6,3)))
    # things that fall out of the mouth : helmet, shield, boot
    import people as P;F=P.Fig();mt=(.30,.31,.33);F.bone('a',None,(0,0,0));F.cur=3;F.add('a',(0,0,0),(0,0,.035),.112,.085,mt,.012);F.add('a',(0,0,.1),(0,0,.15),.03,.006,mt,.03);F.add('a',(0,0,-.03),(0,0,-.025),.122,.122,(.2,.2,.22),.008,(1,1.05,.4));F.build(.012);hel=mesh('helm',F.V,[F.F],dict(rest=F.V,C=F.C,cls=np.full(len(F.V),3.)),cm,True,False)
    F=P.Fig();F.bone('a',None,(0,0,0));F.add('a',(0,0,0),(.01,0,0),.24,.24,(.22,.06,.03),.004,(.13,1,1));F.add('a',(.03,0,0),(.04,0,0),.05,.045,mt,.006);F.build(.014);shd=mesh('shield',F.V,[F.F],dict(rest=F.V,C=F.C,cls=np.full(len(F.V),2.)),cm,True,False)
    F=P.Fig();F.bone('a',None,(0,0,0));F.add('a',(0,0,.16),(0,0,0),.052,.046,(.05,.03,.02),.01);F.add('a',(0,.03,-.045),(0,-.14,-.055),.04,.034,(.05,.03,.02),.02);F.build(.011);boo=mesh('boot',F.V,[F.F],dict(rest=F.V,C=F.C,cls=np.full(len(F.V),2.)),cm,True,False)
    globals()['DROP']=[]
    for me,t,p,v in((hel,act.BR+.10,(-1.5,-2.9,6.5),(-.9,-1.5,.6)),(shd,act.BR+.22,(-.4,-3.0,6.4),(.7,-1.8,.3)),(boo,act.BR+.9,(-1.0,-3.0,6.5),(-.2,-1.2,.2)),(hel,act.BL+.12,(-.2,-3.0,6.5),(.9,-1.6,.6)),(boo,act.BL+.35,(-1.1,-3.0,6.4),(-.5,-1.3,.4))): o=bpy.data.objects.new('drop',me);sc.collection.objects.link(o);DROP.append((o,t,np.array(p),np.array(v)))
    m=np.array(env.MOON);light('SUN',tuple(m*40),(0,0,0),1.7,(.60,.73,1.),.02);light('AREA',(9.5,9,15.5),(0,0,6),5200,(.62,.76,1.),5);light('AREA',(-10,7,12),(0,0,6),1500,(.60,.74,1.),5);light('AREA',(-6,-15,10),(-.5,0,5.),900,(.62,.74,1.),7)
    fl=light('AREA',(.4,-9.5,.8),(-.4,-1,5.2),420,(1.,.55,.24),3.5);co=bpy.data.collections.new('fill_only');[co.objects.link(o) for o,_,_ in CREA];[co.objects.link(o) for o,c in CL if c['kind']=='victim'];fl.light_linking.receiver_collection=co;bl=bpy.data.collections.new('fill_block');[bl.objects.link(o) for o,_,_ in CREA];fl.light_linking.blocker_collection=bl
    LFIRE=[(light('POINT',p,None,1,(1.,.42,.13),.35),700*k,i) for i,(p,k) in enumerate(env.FIRES)]
    cam(env.CAM,env.TGT,env.HF);r=sc.render;r.resolution_percentage=pct;r.use_motion_blur=not CLAY;r.motion_blur_shutter=.42;vl=sc.view_layers[0];vl.use_pass_z=True;r.film_transparent=False
    try: r.image_settings.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    r.image_settings.file_format='OPEN_EXR_MULTILAYER';r.image_settings.color_depth='16';r.image_settings.exr_codec='ZIP'
    sc.cycles.denoising_prefilter='FAST';sc.cycles.denoising_quality='BALANCED' if hasattr(sc.cycles,'denoising_quality') else None;return sc
def seti(m,k,a): m.attributes[k].data.foreach_set('vector',np.ascontiguousarray(a,np.float32).ravel())
def update(f):
    f%=432;t=f/24;env.set_time(f);w0=2*math.pi*f/432
    for o,a,b in CREA:
        X=np.array(CR[f,a:b]);V=(CR[(f+1)%432,a:b]-CR[(f-1)%432,a:b])*12.;o.data.vertices.foreach_set('co',X.ravel());seti(o.data,'velocity',V);o.data.update()
    for o,p in zip(CO,PPL):
        x,y=p['X'][f];d=y-env.CAM[1];v=d>.3 and abs(x-env.CAM[0])<d*.43+2.5 and y<40;o.hide_render=not v
        if v: o.data=pmesh(p['k'],p['ph'][f]);o.location=(x,y,p['Z'][f]-.01);o.rotation_euler=(0,0,p['h'][f]);o.scale=(p['s'],)*3
    used={(p['k'],p['ph'][f]) for o,p in zip(CO,PPL) if not o.hide_render}
    for o,c in CL:
        i=(f-c['f0'])%432;ok=i<c['N'];o.hide_render=not ok
        if ok: V=c['V'];o.data.vertices.foreach_set('co',V[i].ravel());vel=(V[min(i+1,c['N']-1)]-V[max(i-1,0)])*12.;l=np.linalg.norm(vel,axis=1,keepdims=True);seti(o.data,'velocity',vel*np.minimum(1,14/(l+1e-6)));o.data.update()
    sh=act.shake(t)
    for i,(o,r0,d) in enumerate(TREES):
        ph=i*2.399;k=.011;late=act.shake((t-d/60.)%18)*.030*math.exp(-d/38);o.rotation_euler=(r0[0]+k*math.sin(5*w0+ph)+.5*k*math.sin(11*w0+ph*2)+late,r0[1]+k*math.sin(4*w0+ph*1.3)+.5*k*math.sin(13*w0+ph)+late*.7,r0[2])
    o,X=WAT;rg_=np.zeros(len(X),np.float32)
    for h,k,hx,hy in act.HITS[:4]:
        d=(t-h)%18
        if d<3.5: R=np.hypot(X[:,0]-hx,X[:,1]-hy);rg_+=2.2*k*np.exp(-d*1.1)*np.sin(R*7.5-d*26)*np.exp(-((R-d*3.6)/2.2)**2)
    o.data.attributes['ring'].data.foreach_set('value',rg_);o.data.update()
    for l,e,i in LFIRE: l.data.energy=e*(1+.14*math.sin(31*w0+i*1.9)+.10*math.sin(53*w0+i*4.1)+.08*math.sin(83*w0+i))
    for o,t0,p,v,r_,av in DEB:
        d=(t-t0)%18;ok=d<4.5;o.hide_render=not ok
        if ok:
            tl=(v[2]+math.sqrt(v[2]**2+2*9.8*p[2]))/9.8;dd=min(d,tl);q=p+v*dd+np.array([0,0,-4.9*dd*dd]);q[2]=max(q[2],0)+float(env.H(q[0],q[1]))+r_*.3;s_=r_*(1 if d<3.6 else max(0,1-(d-3.6)/.9));o.location=q;o.scale=(s_,)*3;o.rotation_euler=av*dd
    for j,(o,t0,p,v) in enumerate(DROP):
        d=(t-t0)%18;ok=d<11;o.hide_render=not ok
        if ok:
            q=p.copy();u=v.copy();h=1/120.;a=0.
            for _ in range(int(min(d,4)*120)):
                u[2]-=9.8*h;q=q+u*h;g=float(0.12)+0*q[0]
                if q[2]<g and u[2]<0: q[2]=g;u=u*np.array([.55,.55,-.34]);u[2]=0 if u[2]<.35 else u[2]
                a+=np.linalg.norm(u)*h*(1.8 if q[2]>g+.01 else 1.)
            q[2]+=float(env.H(q[0],q[1]))-.02;o.location=q;o.rotation_euler=(a*1.7+j,a*1.1,j*1.3);o.scale=(.72,)*3
    return used
def main():
    fr=sys.argv[1];fr=[int(x) for x in fr.split(',')] if ':' not in fr else list(range(*[int(x) for x in fr.split(':')]));pct,spp,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];os.makedirs(out,exist_ok=True);T=time.time();sc=build(spp,pct);B=os.environ.get('CROP')
    if B: r=sc.render;r.use_border=True;r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,B.split(','))
    print('BUILT',round(time.time()-T),flush=True)
    for f in fr:
        p=f'{out}/{f:04d}.exr'
        if os.path.exists(p): continue
        T=time.time();used=update(f);a=time.time()-T;sc.render.filepath=out+f'/tmp_{f:04d}.exr';bpy.ops.render.render(write_still=True);os.replace(sc.render.filepath,p)
        for k in[k for k in PM if k not in used and len(PM)>260]:
            if PM[k].users==0: bpy.data.meshes.remove(PM.pop(k))
        print('F',f,'upd',round(a,1),'tot',round(time.time()-T,1),flush=True)
if __name__=='__main__': main()
