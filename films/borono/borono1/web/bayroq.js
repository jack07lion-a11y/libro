// BAYROQLAR: rasmiy chizma + ipak mato (WebGL: chuqur burmalar, yorug'lik va yaltirash)
const Bayroq=(()=>{const TW=1280,NIS={tj:.5,uz:.5,ru:2/3},tekis={};
  function yulduz(c,x,y,r){c.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,q=i%2?r*.382:r;c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}c.closePath();c.fill()}
  function chiz(k){const h=Math.round(TW*NIS[k]),q=document.createElement('canvas');q.width=TW;q.height=h;const c=q.getContext('2d'),B=(y,hh,f)=>{c.fillStyle=f;c.fillRect(0,y,TW,hh)};
    if(k==='tj'){B(0,183,'#da161e');B(183,274,'#fff');B(457,183,'#1a7c30');const o='#f8c000',P=d=>new Path2D(d);c.fillStyle=o;
      for(const[x,y]of[[640,231],[574.5,247],[705.5,247],[538,291],[742,291],[523.5,347],[756.5,347]])yulduz(c,x,y,21.5);
      c.fill(P('M524 380C545 393 576 390 580 368C596 381 626 379 635.5 351L635.5 314C635 302 621 300 613 309C609 268 671 268 667 309C659 300 645 302 644.5 314L644.5 351C657 379 684 381 700 368C704 390 735 393 756 380L724 428Q640 407 556 428Z'));
      c.fillStyle='#fff';c.fill(P('M546 397C563 400 578 391 583.5 376C599 396 634 391 640.5 358C647 391 681 396 696.5 376C702 391 717 400 734 397L721 413.5Q640 394 558 413.5Z'));c.fill(P('M621.5 298C628 280 652 280 658.5 297C651 297 643 299 640 305C637 299 629 297 621.5 298Z'));
      c.fillStyle=o;for(const[x,y,a]of[[588,397,-.16],[640,391,0],[692,397,.16]]){c.save();c.translate(x,y);c.rotate(a);c.fill(P('M0 -11C6 -6 6 -2 4 1C8 -2 13 -2 16 -1C13 9 5 10 0 8C-5 10 -13 9 -16 -1C-13 -2 -8 -2 -4 1C-6 -2 -6 -6 0 -11Z'));c.restore()}}
    else if(k==='uz'){B(0,h*.32,'#0099b5');B(h*.32,h*.02,'#ce1126');B(h*.34,h*.32,'#fff');B(h*.66,h*.02,'#ce1126');B(h*.68,h*.32,'#1eb53a');c.fillStyle='#fff';c.beginPath();c.arc(154,102,77,0,7);c.fill();c.fillStyle='#0099b5';c.beginPath();c.arc(188,102,77,0,7);c.fill();c.fillStyle='#fff';
      for(const[n,r]of[[3,0],[4,1],[5,2]])for(let i=0;i<n;i++)yulduz(c,461-(n-1-i)*51,51+r*51,15.4)}
    else{B(0,h/3+1,'#fff');B(h/3,h/3+1,'#0039a6');B(h*2/3,h/3+1,'#d52b1e')}return q}
  const tek=k=>tekis[k]||(tekis[k]=chiz(k));
  // --- mato
  const cv=document.createElement('canvas'),gl=cv.getContext('webgl',{premultipliedAlpha:true,antialias:false}),TEX={};let U={};
  if(gl){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},p=gl.createProgram();
    gl.attachShader(p,sh(gl.VERTEX_SHADER,'attribute vec2 a;varying vec2 q;void main(){q=a*.5+.5;q.y=1.-q.y;gl_Position=vec4(a,0.,1.);}'));
    gl.attachShader(p,sh(gl.FRAGMENT_SHADER,`precision highp float;varying vec2 q;uniform sampler2D s;uniform float t,f,n,px;
    // mato balandligi: katta to'lqin, qiya burmalar va mayda g'ijimlar; dasta tomonda tinch
    float H(vec2 p){float e=.22+.78*smoothstep(0.,.55,p.x);float a=p.x*7.2-t*3.6+p.y*2.3+f;float w=sin(a+.7*sin(p.y*4.1+t*1.3+f))*.55;
      w+=sin(p.x*12.5-t*5.1-p.y*5.7+f*2.+1.3*sin(p.x*3.+p.y*2.-t))*.27;float r=sin(p.x*5.3+p.y*11.+sin(p.x*8.-t*2.)*1.6-t*1.9+f);w+=(1.-2.*abs(r))*abs(r)*.34;
      w+=sin(p.x*26.-t*8.+p.y*9.)*.05;return w*e;}
    void main(){vec2 p=(q-vec2(.07,.17))/vec2(.86,.66);float h=H(p);
      vec2 uv=p+vec2(.012*cos(p.x*7.2-t*3.6+f)*p.x,-.085*H(vec2(p.x,.5))*smoothstep(0.,.3,p.x)-.02*h);
      float e=.004,hx=(H(uv+vec2(e,0.))-H(uv-vec2(e,0.)))/(2.*e),hy=(H(uv+vec2(0.,e))-H(uv-vec2(0.,e)))/(2.*e);
      vec3 N=normalize(vec3(-hx*.135,-hy*.135*n,1.)),L=normalize(vec3(-.45,-.6,.66)),V=vec3(0.,0.,1.),M=normalize(L+V);
      float d=max(dot(N,L),0.),sp=pow(max(dot(N,M),0.),26.);vec3 c=texture2D(s,clamp(uv,0.,1.)).rgb;
      c=c*(.36+.95*d)+vec3(sp*.34)+c*pow(1.-N.z,1.5)*.25;c*=1.+.07*h;
      vec2 ed=min(uv,1.-uv)*vec2(1.,n)/px;float al=clamp(min(ed.x,ed.y)+.5,0.,1.);gl_FragColor=vec4(min(c,1.)*al,al);}`));
    gl.linkProgram(p);if(gl.getProgramParameter(p,gl.LINK_STATUS)){gl.useProgram(p);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(p,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);for(const n of['t','f','n','px'])U[n]=gl.getUniformLocation(p,n);U.ok=1}}
  function tex(k){if(TEX[k])return TEX[k];const src=tek(k),q=document.createElement('canvas');q.width=1024;q.height=512;q.getContext('2d').drawImage(src,0,0,1024,512);const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,q);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return TEX[k]=t}
  // x,y,w,h: bayroqning tekis holatdagi o'rni; d: ekran zichligi
  function ciz(g,k,x,y,w,t,faza,d){const n=NIS[k],h=w*n,bw=w/.86,bh=h/.66;
    if(!U.ok||gl.isContextLost()){g.drawImage(tek(k),x,y,w,h);return}
    const W=Math.min(1600,Math.round(bw*d)),H=Math.round(W*bh/bw);if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}gl.viewport(0,0,W,H);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.bindTexture(gl.TEXTURE_2D,tex(k));
    gl.uniform1f(U.t,t);gl.uniform1f(U.f,faza);gl.uniform1f(U.n,n);gl.uniform1f(U.px,1/(W*.86));gl.drawArrays(gl.TRIANGLES,0,3);g.drawImage(cv,x-w*.07/.86,y-h*.17/.66,bw,bh)}
  return{ciz,NIS,tek}})();
