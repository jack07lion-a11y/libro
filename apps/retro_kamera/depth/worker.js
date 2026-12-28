"use strict";
// Masofani hisoblaydigan ishchi: MiDaS small (MIT), onnxruntime-web
importScripts('ort.wasm.min.js');
const base = new URL('./', self.location.href).href;
ort.env.wasm.numThreads = 1;
ort.env.wasm.wasmPaths = base;
let session = null;
const N = 256, mean = [.485,.456,.406], std = [.229,.224,.225];

(async () => {
  try{
    const parts = [];
    for(const [i,f] of ['model1.bin','model2.bin'].entries()){
      const r = await fetch(base+f); if(!r.ok) throw new Error(f+' '+r.status);
      parts.push(new Uint8Array(await r.arrayBuffer()));
      postMessage({progress:(i+1)*40});
    }
    const model = new Uint8Array(parts[0].length+parts[1].length);
    model.set(parts[0]); model.set(parts[1], parts[0].length);
    session = await ort.InferenceSession.create(model, {executionProviders:['wasm']});
    postMessage({ready:true});
  }catch(e){ postMessage({error:String(e.message||e)}); }
})();

onmessage = async e => {
  const {pixels, id} = e.data, x = new Float32Array(3*N*N);
  for(let i=0;i<N*N;i++) for(let c=0;c<3;c++) x[c*N*N+i] = (pixels[i*4+c]/255-mean[c])/std[c];
  try{
    const out = await session.run({[session.inputNames[0]]: new ort.Tensor('float32', x, [1,3,N,N])});
    const depth = new Float32Array(out[session.outputNames[0]].data);
    postMessage({depth, id}, [depth.buffer]);
  }catch(err){ postMessage({error:String(err.message||err)}); }
};
