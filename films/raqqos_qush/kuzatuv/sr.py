import ncnn,cv2,numpy as np
z=np.load('rig.npz'); f=286
im=cv2.imread(f'fr/{f:04d}.png'); e=z['eye'][f].astype(int); x0,y0=e[0]-120,e[1]-60; c=im[y0:y0+200,x0:x0+330]; cv2.imwrite('crop.png',c); print(x0,y0,z['eye'][f],z['sh'][f],z['ang'][f])
n=ncnn.Net(); n.opt.num_threads=4; n.load_param('sr/models/realesrgan-x4plus.param'); n.load_model('sr/models/realesrgan-x4plus.bin')
x=n.create_extractor(); A=np.ascontiguousarray(cv2.cvtColor(c,4).astype(np.float32).transpose(2,0,1)/255); M=ncnn.Mat(A).clone(); x.input("data",M); r,o=x.extract('output'); o=np.clip(np.array(o).transpose(1,2,0)*255,0,255).astype(np.uint8)
o=cv2.cvtColor(o,4); b=cv2.resize(c,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4); o=cv2.addWeighted(o,.8,b,.2,0); cv2.imwrite('crop4.png',o); print(o.shape)
