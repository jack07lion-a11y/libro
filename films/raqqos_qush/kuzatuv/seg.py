import sys,cv2,numpy as np,onnxruntime as ort,time
k=int(sys.argv[1]); so=ort.SessionOptions(); so.intra_op_num_threads=1
s=ort.InferenceSession('isnet.onnx',so,providers=['CPUExecutionProvider']); nm=s.get_inputs()[0].name
K=[(0,140,212),(.67,140,212),(1,145,195),(1.33,145,185),(1.67,130,198),(2,120,215),(3,140,232),(4,155,235),(5,150,250),(7,140,255),(9,140,255),(11,145,262),(13,145,275),(14,145,268),(15,145,258),(16,140,245),(17,145,245),(18,140,255),(19,120,260),(20,120,262),(20.67,85,250),(21,65,235),(22,60,227)]
K=np.array(K)
for i in range(k,529,4):
    t=i/24; S=224 if t>1.1 else 128
    x=int(np.interp(t,K[:,0],K[:,1])*8/3-S); y=int(np.interp(t,K[:,0],K[:,2])*8/3-S)
    im=cv2.copyMakeBorder(cv2.imread(f'fr/{i:04d}.png'),0,0,300,300,cv2.BORDER_REFLECT)
    c=im[y:y+2*S,x+300:x+300+2*S]
    a=cv2.cvtColor(cv2.resize(c,(1024,1024),interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB).astype(np.float32)
    a=(a/max(a.max(),1)-.5)
    o=s.run(None,{nm:a.transpose(2,0,1)[None]})[0][0,0]; o=(o-o.min())/(o.max()-o.min()+1e-6)
    m=np.zeros((1280,1320),np.float32); m[y:y+2*S,x+300:x+300+2*S]=cv2.resize(o,(2*S,2*S),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'mk/{i:04d}.png',(m[:,300:1020]*255).astype(np.uint8))
print('done',k)
