// Chumoli: 1-bosqich "Malikaga don". Yorug'lik Cycles'da pishirilgan, chumolilar jonli hisoblanadi.
import * as THREE from './three.module.js';
const Q = new URLSearchParams(location.search), CAPTURE = Q.has('capture');
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 0, 1);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k, ss = k => { k = clamp(k, 0, 1); return k * k * (3 - 2 * k); };
const man = await (await fetch('data/man.json')).json();
const bin = async (n, T) => new T(await (await fetch(`data/${n}.bin`)).arrayBuffer());

// ---------------- chizish
const canvas = document.getElementById('c');
const R = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', preserveDrawingBuffer: CAPTURE });
R.setPixelRatio(CAPTURE ? 1.5 : Math.min(devicePixelRatio, 1.5)); R.setSize(innerWidth, innerHeight, false);
const scene = new THREE.Scene(); scene.background = new THREE.Color(0.006, 0.003, 0.002);
const cam = new THREE.PerspectiveCamera(92, innerWidth / innerHeight, 0.04, 200);
const rt = new THREE.WebGLRenderTarget(1, 1, { type: THREE.HalfFloatType });
rt.depthTexture = new THREE.DepthTexture(1, 1);

// ---------------- yo'l
const P = man.path;
function at(s) {
  const x = clamp((s - P.s0) / P.ds, 0, P.p.length - 1.001), i = x | 0, k = x - i;
  const v = a => V(...a[i]).lerp(V(...a[i + 1]), k);
  const T = v(P.t).normalize(), Rv = v(P.r).normalize();
  return { p: v(P.p), T, R: Rv, U: Rv.clone().cross(T).normalize(), w: lerp(P.w[i], P.w[i + 1], k), h: lerp(P.h[i], P.h[i + 1], k) };
}
const floorAt = (s, lat) => { const a = at(s); return a.p.clone().addScaledVector(a.R, lat); };

// ---------------- pishirilgan dunyo
const tl = new THREE.TextureLoader(); const EXPO = man.expo;
async function geo(o, itemC) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(await bin(o.p, Float32Array), 3));
  g.setIndex(new THREE.BufferAttribute(await bin(o.f, Uint32Array), 1));
  if (o.uv) g.setAttribute('uv', new THREE.BufferAttribute(await bin(o.uv, Float32Array), 2));
  if (o.c) g.setAttribute('color', new THREE.BufferAttribute(await bin(o.c, Float32Array), 3));
  if (o.n) g.setAttribute('normal', new THREE.BufferAttribute(await bin(o.n, Float32Array), 3));
  return g;
}
const world = new THREE.Group(); scene.add(world);
for (const s of man.segs) {
  const tx = await tl.loadAsync('data/' + s.tex); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; tx.wrapS = tx.wrapT = THREE.ClampToEdgeWrapping;
  const m = new THREE.MeshBasicMaterial({ map: tx, side: THREE.DoubleSide }); m.color.setScalar(2 * EXPO);
  world.add(new THREE.Mesh(await geo(s), m));
}
const vm = new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide }); vm.color.setScalar(EXPO);
for (const o of man.meshes) world.add(new THREE.Mesh(await geo(o), vm));

// ---------------- jonli yorug'lik (chumolilar uchun)
const Qs = 33.2, Qlat = 3.1;
const spot = new THREE.SpotLight(0xffd39a, 420, 30, 0.55, 0.8, 2);
{ const a = at(30), b = at(Qs); spot.position.copy(a.p).addScaledVector(a.R, .5).addScaledVector(UP, 6.8); spot.target.position.copy(b.p).addScaledVector(b.R, Qlat).setZ(1); scene.add(spot, spot.target); }
scene.add(new THREE.HemisphereLight(0xffd2a8, 0x2a1408, .7));
for (const [s, lat, z, col, e] of [[21.5, 0, 2.7, 0xffc090, 14], [25, -.6, 2.8, 0xb8ccff, 14], [28, -3.5, 4.2, 0x9fb4ff, 30], [37, 4.5, 3.5, 0xffa860, 55], [40, .5, 2.4, 0xffb078, 12]]) {
  const l = new THREE.PointLight(col, e, 18, 2); l.position.copy(floorAt(s, lat)).setZ(z); scene.add(l);
}
const fill = new THREE.PointLight(0xffd9bd, 3, 8, 2); scene.add(fill);
// atrof aksi: xonaning o'zidan olinadi, shuning uchun xitin haqiqiy joyni aks ettiradi
{
  const crt = new THREE.WebGLCubeRenderTarget(128, { type: THREE.HalfFloatType }); const cc = new THREE.CubeCamera(.1, 100, crt);
  cc.position.copy(floorAt(31, 0)).setZ(1.6); cc.update(R, scene);
  const pm = new THREE.PMREMGenerator(R); scene.environment = pm.fromCubemap(crt.texture).texture; scene.environmentIntensity = 1.6;
}

// ---------------- chumolilar
const chitin = (color, rough = .3) => new THREE.MeshPhysicalMaterial({ color, roughness: rough, clearcoat: .7, clearcoatRoughness: .15, sheen: .4, sheenColor: 0x8a4a20, side: THREE.DoubleSide });
const KIND = {};
for (const [name, col, max] of [['worker', 0x3a140a, 60], ['soldier', 0x6a1c08, 24], ['queen', 0x5a260c, 1]]) {
  const mat = chitin(col, name === 'queen' ? .24 : .3);
  KIND[name] = [];
  for (const o of man.ants[name]) { const im = new THREE.InstancedMesh(await geo(o), mat, max); im.frustumCulled = false; im.count = 0; scene.add(im); KIND[name].push(im); }
}
const blobTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 4, 32, 32, 31); r.addColorStop(0, 'rgba(0,0,0,.65)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const blobs = new THREE.InstancedMesh(new THREE.PlaneGeometry(2.2, 1.6), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false }), 100); blobs.frustumCulled = false; scene.add(blobs);
const M4 = new THREE.Matrix4(), tmpX = V(), tmpY = V();
let nBlob = 0;
function putAnt(kind, pos, fwd, up, sc, phase) {
  const list = KIND[kind], im = list[((Math.floor(phase * list.length) % list.length) + list.length) % list.length];
  tmpX.copy(fwd).addScaledVector(up, -fwd.dot(up)).normalize(); tmpY.copy(up).cross(tmpX);
  M4.makeBasis(tmpX, tmpY, up).scale(V(sc, sc, sc)).setPosition(pos);
  im.setMatrixAt(im.count++, M4);
  M4.makeBasis(tmpX, tmpY, up).scale(V(sc, sc, sc)).setPosition(pos.clone().addScaledVector(up, .03)); blobs.setMatrixAt(nBlob++, M4);
}
const rnd = (i, k = 1) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
// devordagi (s, th) nuqta
function onWall(s, th) {
  const a = at(s), ct = Math.cos(th), st = Math.sin(th);
  const p = a.p.clone().addScaledVector(a.R, (a.w - .45) * ct).addScaledVector(a.U, Math.max(0, (a.h - .45) * st + .55 * a.h));
  const n = a.R.clone().multiplyScalar(-ct / a.w).addScaledVector(a.U, -st / a.h).normalize(); return { p, n };
}
function crowd(t, soldiers) {
  for (const k in KIND) for (const im of KIND[k]) im.count = 0; nBlob = 0;
  const stand = (kind, s, lat, fx, fy, sc, ph) => { const a = at(s), f = a.T.clone().multiplyScalar(fx).addScaledVector(a.R, fy).normalize(); putAnt(kind, floorAt(s, lat).addScaledVector(a.U, .012 * Math.sin(t * 2.3 + s)), f, a.U, sc, ph); };
  stand('queen', Qs, Qlat, .62, -.78, 3.0, 0);
  [[29.6, 3.9, .9, .4], [31, 1.1, .5, .8], [35.4, 1.3, -.3, 1], [34.8, 2.4, -.9, .5], [31.5, 5.2, .2, -1], [36, 4.2, -1, -.2], [28.6, 4.4, 1, -.1], [33.8, -3.6, .3, .9], [30, -3.2, .5, .7], [22, -1.1, .4, 1], [26, 1.6, -.5, -1]].forEach(([s, l, x, y], i) => stand('worker', s, l, x, y, .78, (i + (rnd(i) > .5 ? Math.sin(t * 6) * .1 : 0)) / 8));
  // ikki tomonga yurayotgan ishchilar
  for (let i = 0; i < 16; i++) {
    const dir = i % 2 ? 1 : -1, v = .9 + rnd(i) * .7, s = 20 + ((rnd(i, 2) * 20 + dir * v * t) % 20 + 20) % 20, a = at(s), lat = (i % 4 < 2 ? -1 : 1) * (a.w * (.55 + .25 * rnd(i, 3))) + .2 * Math.sin(t * 2 + i);
    if (Math.abs(s - Qs) < 2.6 && lat > 0) continue;
    putAnt('worker', floorAt(s, lat), a.T.clone().multiplyScalar(dir).addScaledVector(a.R, .2 * Math.cos(t * 2 + i)), a.U, .7, v * t / .36 + rnd(i));
  }
  // shift va devorda yurayotganlar
  for (let i = 0; i < 9; i++) {
    const s = 25 + rnd(i, 5) * 13 + .5 * t * (i % 2 ? 1 : -1), th = .2 + rnd(i, 6) * 2.7, w = onWall(s, th);
    putAnt('worker', w.p, at(s).T.clone().multiplyScalar(i % 2 ? 1 : -1), w.n, .7, t * 2 + rnd(i));
  }
  for (const q of soldiers) { const a = at(q.s); putAnt('soldier', floorAt(q.s, q.lat), a.T.clone().multiplyScalar(-1).addScaledVector(a.R, q.turn || 0), a.U, 1.05, q.ph); }
  for (const k in KIND) for (const im of KIND[k]) im.instanceMatrix.needsUpdate = true;
  blobs.count = nBlob; blobs.instanceMatrix.needsUpdate = true;
}

// ---------------- o'z mo'ylov va panjalarimiz, og'izdagi don
const heroG = new THREE.Group(); scene.add(heroG);
const heroM = chitin(0x52200c, .26), hairM = new THREE.LineBasicMaterial({ color: 0x9a6434, transparent: true, opacity: .7 });
function part(pts, radii, joints, hairs, seed) {
  const n = 48, sides = 10, c = new THREE.CatmullRomCurve3(pts, false, 'centripetal'), fr = c.computeFrenetFrames(n, false), pos = [], idx = [], hp = [];
  const rad = u => { const x = u * (radii.length - 1), i = Math.min(radii.length - 2, x | 0); let r = lerp(radii[i], radii[i + 1], x - i); if (joints) r *= .8 + .28 * Math.sqrt(Math.abs(Math.sin(Math.PI * u * joints))); return r; };
  for (let i = 0; i <= n; i++) { const p = c.getPointAt(i / n), r = rad(i / n); for (let k = 0; k < sides; k++) { const a = k / sides * 6.2832, d = fr.normals[i].clone().multiplyScalar(Math.cos(a)).addScaledVector(fr.binormals[i], Math.sin(a)); pos.push(p.x + d.x * r, p.y + d.y * r, p.z + d.z * r); } }
  for (let i = 0; i < n; i++) for (let k = 0; k < sides; k++) { const a = i * sides + k, b = i * sides + (k + 1) % sides; idx.push(a, b, a + sides, b, b + sides, a + sides); }
  for (let j = 0; j < hairs; j++) { const u = rnd(j, seed), i = Math.round(u * n), a = rnd(j, seed + 1) * 6.2832, p = c.getPointAt(i / n), d = fr.normals[i].clone().multiplyScalar(Math.cos(a)).addScaledVector(fr.binormals[i], Math.sin(a)), r = rad(u); const q = p.clone().addScaledVector(d, r * .9), e = q.clone().addScaledVector(d, .012 + .022 * rnd(j, seed + 2)).addScaledVector(fr.tangents[i], .02); hp.push(q.x, q.y, q.z, e.x, e.y, e.z); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); heroG.add(new THREE.Mesh(g, heroM));
  const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.Float32BufferAttribute(hp, 3)); heroG.add(new THREE.LineSegments(h, hairM));
}
const grain = new THREE.Mesh(await geo(man.grain), new THREE.MeshPhysicalMaterial({ color: 0xc8862c, roughness: .38, clearcoat: .4, side: THREE.DoubleSide })); grain.geometry.computeVertexNormals(); scene.add(grain);
function hero(t, C, step, sp, carry) {
  for (const o of heroG.children) o.geometry.dispose(); heroG.clear();
  const L = (x, y, z) => C.p.clone().addScaledVector(C.r, x).addScaledVector(C.u, y).addScaledVector(C.f, z);
  for (const g of [1, -1]) {
    const a = Math.sin(t * 7.3 + g) * .5 + Math.sin(t * 3.1 + 2 * g), b = Math.sin(t * 9.7 + 3 * g);
    const elbow = L((.40 + .03 * a) * g, -.46 + .05 * b, 1.0);
    part([L(.07 * g, -.9, .62), L(.24 * g, -.66, .8), elbow], [.046, .032, .044], 0, 160, 3 + g);
    part([elbow, L((.47 + .05 * a) * g, -.33 + .07 * a, 1.2), L((.58 + .11 * b) * g, -.17 + .11 * b, 1.5), L((.66 + .15 * b) * g, .04 + .15 * a, 1.84), L((.64 + .18 * a) * g, .24 + .16 * b, 2.2)], [.030, .019, .024, .027, .014], 10, 220, 7 + g);
    const ph = step / 2 + (g > 0 ? 0 : Math.PI), sw = Math.cos(ph) * .26 * sp, li = Math.max(0, Math.sin(ph)) * .2 * sp;
    const hip = L(.2 * g, -1.0, .3), knee = L((.7 + .05 * sw) * g, -.66 + li * .7, .78 + sw * .5), ankle = L(.5 * g, -.8 + li, 1.22 + sw), tip = L(.38 * g, -.76 + li, 1.5 + sw);
    part([hip, knee], [.052, .03], 0, 90, 11 + g); part([knee, ankle], [.03, .019], 0, 90, 15 + g); part([ankle, L(.44 * g, -.75 + li, 1.36 + sw), tip], [.02, .015, .011], 4.5, 60, 19 + g);
    part([L(.24 * g, -.86, .52), L(.17 * g, -.70, .70), L((carry ? .12 : .045) * g, -.62, .78)], [.055, .034, .006], 0, 30, 31 + g);
  }
  grain.visible = carry;
  if (carry) { grain.position.copy(L(0, -.50 + .012 * Math.sin(step), .84)); grain.quaternion.setFromRotationMatrix(M4.makeBasis(C.r, C.f, C.u)); grain.scale.setScalar(.36); }
}

// ---------------- hid izi, chang, nur ustuni
const dot = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 31); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.3, 'rgba(255,255,255,.45)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const points = (n, color, size, op) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); const p = new THREE.Points(g, new THREE.PointsMaterial({ map: dot, color, size, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false })); p.frustumCulled = false; scene.add(p); return p; };
const trail = points(150, new THREE.Color(1.3, .95, .22), .055, .85), dust = points(260, new THREE.Color(1, .75, .45), .016, .4);
function fx(t, me, goal) {
  const tp = trail.geometry.attributes.position;
  for (let i = 0; i < 150; i++) {
    const k = ((i / 150) + t * .06) % 1, s = lerp(me.s + 1.9, goal.s, k), l = lerp(me.lat, goal.lat, ss(k)) + .12 * Math.sin(i * 2.4 + t * 3);
    const v = floorAt(s, l); tp.setXYZ(i, v.x, v.y, v.z + .12 + .07 * Math.sin(i * 5.1 + t * 4));
  }
  tp.needsUpdate = true;
  const dp = dust.geometry.attributes.position;
  for (let i = 0; i < 260; i++) { const s = 27 + rnd(i) * 11 + .1 * Math.sin(t * .7 + i), v = floorAt(s, -3 + rnd(i, 2) * 8 + .15 * Math.sin(t + i * 2)); dp.setXYZ(i, v.x, v.y, (rnd(i, 3) * 6 + t * .08) % 6); }
  dp.needsUpdate = true;
}
{
  const a = spot.position, b = spot.target.position, len = a.distanceTo(b);
  const g = new THREE.CylinderGeometry(.35, 2.6, len, 48, 1, true); g.translate(0, -len / 2, 0); g.rotateX(-Math.PI / 2);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { L: { value: len } },
    vertexShader: 'varying vec3 n,v; varying float z; void main(){ z=position.z; vec4 p=modelViewMatrix*vec4(position,1.); v=-p.xyz; n=normalMatrix*normal; gl_Position=projectionMatrix*p; }',
    fragmentShader: 'uniform float L; varying vec3 n,v; varying float z; void main(){ float e=pow(abs(dot(normalize(n),normalize(v))),2.5); float k=z/L; gl_FragColor=vec4(vec3(1.,.66,.3)*.085*e*(1.-k*.75)*smoothstep(0.,.12,k),1.); }' });
  const cone = new THREE.Mesh(g, m); cone.position.copy(a); cone.lookAt(b); scene.add(cone);
}

// ---------------- kino effektlari: maydon chuqurligi, nur taralishi, AgX rang
const post = new THREE.ShaderMaterial({
  uniforms: { tc: { value: rt.texture }, td: { value: rt.depthTexture }, px: { value: new THREE.Vector2() }, near: { value: cam.near }, far: { value: cam.far }, focus: { value: 3 }, time: { value: 0 }, fade: { value: 1 } },
  vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }',
  fragmentShader: `
  uniform sampler2D tc,td; uniform vec2 px; uniform float near,far,focus,time,fade; varying vec2 v;
  float lz(vec2 q){ float d=texture2D(td,q).x; return near*far/(far-d*(far-near)); }
  float coc(float z){ return clamp(abs(1./focus-1./z)*2.6, 0., 1.)*0.006*(z<focus?.4:1.); }
  vec3 agx(vec3 c){
    const mat3 a=mat3(.856627,.137319,.11189, .095121,.761242,.0767994, .0482516,.101439,.811302);
    const mat3 b=mat3(1.1271,-.14132,-.14132, -.11060,1.15782,-.11060, -.01649,-.01649,1.25193);
    const mat3 to2020=mat3(.6274,.0691,.0164, .3293,.9195,.088, .0433,.0113,.8956);
    const mat3 to709=mat3(1.6605,-.1246,-.0182, -.5876,1.1329,-.1006, -.0728,-.0083,1.1187);
    c=a*(to2020*c); c=clamp((log2(max(c,1e-10))+12.47393)/16.5,0.,1.);
    vec3 x2=c*c,x4=x2*x2; c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;
    c=b*c; c=pow(max(c,0.),vec3(2.2)); return clamp(to709*c,0.,1.); }
  void main(){
    float z=lz(v), r=coc(z); vec3 s=texture2D(tc,v).rgb; float w=1.; vec3 glow=vec3(0.);
    for(int i=1;i<40;i++){ float f=float(i), a=f*2.39996, q=sqrt(f/40.); vec2 o=vec2(cos(a),sin(a))*q; vec2 u=v+o*r*vec2(px.y/px.x,1.);
      float rr=coc(lz(u)), k=clamp(rr/max(r,1e-5)*1.5,.15,1.); s+=texture2D(tc,u).rgb*k; w+=k;
      glow+=max(texture2D(tc,v+o*.012*vec2(px.y/px.x,1.)).rgb-.9,0.); }
    s=s/w + glow/40.*.22;
    vec3 c=agx(s*1.12); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,1.22); c=pow(max(c,0.),vec3(1.2))*1.14;
    c*=1.-.55*pow(length((v-.5)*vec2(1.,1.15))*1.25,3.);
    c=pow(clamp(c,0.,1.),vec3(1./2.2)); c+=(fract(sin(dot(v+fract(time),vec2(12.9,78.2)))*43758.5)-.5)*.018;
    gl_FragColor=vec4(c*fade,1.); }`
});
const postScene = new THREE.Scene(), postCam = new THREE.OrthographicCamera(); postScene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), post));
function resize() { R.setSize(innerWidth, innerHeight, false); const s = R.getDrawingBufferSize(new THREE.Vector2()); rt.setSize(s.x, s.y); post.uniforms.px.value.copy(s); cam.aspect = s.x / s.y; cam.updateProjectionMatrix(); }
addEventListener('resize', resize); resize();

// ---------------- o'yin holati
const HUD = { title: document.getElementById('menu'), goal: document.getElementById('goal'), dist: document.getElementById('dist'), warn: document.getElementById('warn'), win: document.getElementById('win'), hud: document.getElementById('hud'), en: document.querySelector('#energy i'), knob: document.querySelector('#joy b'), act: document.getElementById('act') };
const GOAL = { s: 31.6, lat: 1.0 };
const me = { s: 23, lat: 0, yaw: 0, th: 0, dist: 0, speed: 0, carry: true, won: 0, energy: 1 };
let soldiers = [];
const newSoldiers = () => [{ s: 37.5, lat: -1.6 }, { s: 39, lat: -2.6 }].map((q, i) => ({ ...q, ph: i * .3, turn: 0 }));
function camera(t) {
  const a = at(me.s), step = me.dist / .55 * 2 * Math.PI, sp = clamp(me.speed / 3, 0, 1);
  let pos, up, look;
  if (Math.abs(me.th) > .01) {
    const th = -Math.PI / 2 - me.th, w = onWall(me.s, th), k = clamp(Math.abs(me.th), 0, 1);
    pos = floorAt(me.s, me.lat).addScaledVector(a.U, .68).lerp(w.p.clone().addScaledVector(w.n, .35), k);
    up = a.U.clone().lerp(w.n, k).normalize(); const b = at(me.s + 3); look = b.p.clone().addScaledVector(b.R, me.lat * (1 - k)).addScaledVector(b.U, .9);
  } else {
    up = a.U; pos = floorAt(me.s, me.lat).addScaledVector(up, .68 + .035 * Math.sin(step) * sp).addScaledVector(a.R, .022 * Math.sin(step / 2) * sp);
    const fwd = a.T.clone().applyAxisAngle(UP, -me.yaw); look = pos.clone().addScaledVector(fwd, 3).addScaledVector(up, -.12);
  }
  const f = look.sub(pos).normalize(), r = f.clone().cross(up).normalize(), u = r.clone().cross(f);
  const roll = .02 * Math.sin(step / 2) * sp; const r2 = r.clone().multiplyScalar(Math.cos(roll)).addScaledVector(u, Math.sin(roll)), u2 = u.clone().multiplyScalar(Math.cos(roll)).addScaledVector(r, -Math.sin(roll));
  cam.position.copy(pos); cam.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(r2, u2, f.clone().negate()));
  return { p: pos, f, r: r2, u: u2, step, sp };
}
function draw(t) {
  const C = camera(t);
  crowd(t, soldiers); hero(t, C, C.step, C.sp, me.carry); fx(t, me, GOAL);
  trail.visible = me.carry;
  fill.position.copy(C.p).addScaledVector(C.u, .45).addScaledVector(C.r, .5);
  const dq = floorAt(Qs, Qlat).setZ(1.4).distanceTo(C.p);
  post.uniforms.focus.value = clamp(dq < 9 ? dq : 3.2, 2.2, 7); post.uniforms.time.value = t;
  if (!window.NODRAW) { R.setRenderTarget(rt); R.render(scene, cam); R.setRenderTarget(null); R.render(postScene, postCam); }
  const d = Math.max(0, Math.hypot(GOAL.s - me.s, GOAL.lat - me.lat));
  HUD.dist.textContent = me.carry ? `Malikagacha ${d.toFixed(0)} sm` : 'Don topshirildi'; HUD.en.style.width = `${me.energy * 100}%`;
}
// boshqaruv
const input = { x: 0, y: 0, climb: false, act: false }, keys = {};
addEventListener('keydown', e => keys[e.code] = true); addEventListener('keyup', e => keys[e.code] = false);
{
  const joy = document.getElementById('joy'); let id = null;
  const move = e => { const b = joy.getBoundingClientRect(), x = clamp((e.clientX - b.x - b.width / 2) / (b.width / 2), -1, 1), y = clamp((e.clientY - b.y - b.height / 2) / (b.height / 2), -1, 1); input.x = x; input.y = -y; };
  joy.addEventListener('pointerdown', e => { id = e.pointerId; joy.setPointerCapture(id); move(e); });
  joy.addEventListener('pointermove', e => { if (e.pointerId === id) move(e); });
  const up = () => { id = null; input.x = input.y = 0; }; joy.addEventListener('pointerup', up); joy.addEventListener('pointercancel', up);
  const hold = (el, k) => { const b = document.getElementById(el); b.addEventListener('pointerdown', () => input[k] = true); for (const ev of ['pointerup', 'pointercancel', 'pointerleave']) b.addEventListener(ev, () => input[k] = false); };
  hold('climb', 'climb'); hold('act', 'act');
  document.getElementById('play').onclick = () => start();
  document.getElementById('again').onclick = () => start();
}
function start() { Object.assign(me, { s: 23, lat: 0, yaw: 0, th: 0, dist: 0, speed: 0, carry: true, won: 0, energy: 1 }); soldiers = newSoldiers(); HUD.title.hidden = true; HUD.win.hidden = true; HUD.hud.hidden = false; playing = true; }
function update(dt, t, inp) {
  const tired = me.energy < .05, v = inp.y * (tired ? 1.6 : 3.4); me.speed = lerp(me.speed, Math.abs(v), 1 - Math.exp(-10 * dt));
  me.yaw = clamp(me.yaw + inp.x * 2.0 * dt, -1.35, 1.35);
  me.s = clamp(me.s + v * Math.cos(me.yaw) * dt, 20.5, 39.5);
  const a = at(me.s); me.lat = clamp(me.lat + v * Math.sin(me.yaw) * dt, -a.w * .72, a.w * .72);
  if (Math.abs(inp.x) < .05) me.yaw = lerp(me.yaw, 0, 1 - Math.exp(-1.2 * dt));
  me.th = lerp(me.th, inp.climb ? 1.25 : 0, 1 - Math.exp(-4 * dt)); me.dist += Math.abs(v) * dt;
  me.energy = clamp(me.energy + (inp.climb ? -.16 : .06 - Math.abs(inp.y) * .07) * dt, 0, 1);
  // malika: ichidan o'tib bo'lmaydi
  const dq = Math.hypot(me.s - Qs, me.lat - Qlat); if (dq < 2.2) { const k = 2.2 / Math.max(dq, .01); me.s = Qs + (me.s - Qs) * k; me.lat = Qlat + (me.lat - Qlat) * k; }
  // askarlar: don bilan yaqin kelsang to'sadi
  let near = false;
  for (const q of soldiers) {
    const d = Math.hypot(q.s - me.s, q.lat - me.lat);
    if (q.s > 24) { q.s -= .9 * dt; q.ph += dt * 2.6; }
    if (d < 4 && me.th < .5 && q.s > me.s - .2) near = true;
    if (d < 1.5 && me.th < .5) { me.s -= (q.s - me.s) * .06; me.lat -= (q.lat - me.lat) * .06; me.energy = clamp(me.energy - .5 * dt, 0, 1); }
  }
  HUD.warn.hidden = !near || !me.carry;
  const reach = Math.hypot(me.s - GOAL.s, me.lat - GOAL.lat) < 1.3;
  HUD.act.classList.toggle('on', reach && me.carry);
  if (reach && inp.act && me.carry) { me.carry = false; me.won = t; }
  if (me.won && t - me.won > 1.2) { HUD.win.hidden = false; playing = false; }
}
let playing = false, last = performance.now(), clock = 0;
function loop(now) {
  const dt = Math.min(.05, (now - last) / 1000); last = now; clock += dt;
  const k = (p, n) => (keys[p] ? 1 : 0) - (keys[n] ? 1 : 0);
  const inp = { x: input.x || k('ArrowRight', 'ArrowLeft'), y: input.y || k('ArrowUp', 'ArrowDown'), climb: input.climb || keys.ShiftLeft, act: input.act || keys.Space };
  if (playing) update(dt, clock, inp);
  HUD.knob.style.transform = `translate(${inp.x * 34}px,${-inp.y * 34}px)`;
  draw(clock); requestAnimationFrame(loop);
}

// ---------------- yozib olish va storibord (o'yinning o'zi, faqat barmoq o'rniga ssenariy)
window.scene3 = {
  menu() { Object.assign(me, { s: 26.6, lat: -.8, yaw: .28, carry: true, speed: 0, th: 0, dist: 0 }); soldiers = []; HUD.title.hidden = false; HUD.hud.hidden = true; HUD.win.hidden = true; draw(1.3); },
  shot(o) { start(); Object.assign(me, o.me); soldiers = (o.soldiers || []).map((q, i) => ({ turn: 0, ph: i * .3, ...q })); HUD.warn.hidden = !o.warn; HUD.act.classList.toggle('on', !!o.act); HUD.win.hidden = !o.win; document.getElementById('climb').classList.toggle('on', me.th > .5); playing = false; draw(o.t); },
  // 5 soniyalik o'yin: fps kadr bilan ketma-ket
  reset() { start(); playing = false; soldiers = [{ s: 28.4, lat: -.6, ph: 0, turn: 0 }, { s: 30.0, lat: -1.9, ph: .4, turn: 0 }, { s: 31.3, lat: -.9, ph: .7, turn: 0 }]; Object.assign(me, { s: 22.0, lat: -.3, speed: 2.8 }); },
  frame(t, dt) {
    const inp = { x: 0, y: .82, climb: t > 1.35 && t < 2.95, act: t > 4.45 };
    // ssenariy: yugurish, askarlar ustidan devorga chiqib o'tish, tushib malikaga borish
    const ds = GOAL.s - me.s, dl = GOAL.lat - me.lat, d = Math.hypot(ds, dl);
    const want = t < 1.35 ? -.05 : t < 2.95 ? -.08 : d > .7 ? clamp(Math.atan2(dl, Math.max(ds, .1)), -.6, .7) : Math.atan2(Qlat - me.lat, Qs - me.s);
    inp.x = clamp((want - me.yaw) * 5, -1, 1);
    if (t > 2.95) inp.y = d > .7 ? clamp(d / 3.2, .25, .85) : 0;
    if (t > 4.3 && d < 1.3) inp.y = 0;
    update(dt, t, inp); if (me.won) { HUD.win.hidden = t - me.won < .35; }
    HUD.knob.style.transform = `translate(${inp.x * 34}px,${-inp.y * 34}px)`; document.getElementById('climb').classList.toggle('on', inp.climb); HUD.act.classList.toggle('press', inp.act);
    draw(t);
    return { s: me.s, lat: me.lat, carry: me.carry, dist: me.dist, speed: me.speed, th: me.th, warn: !HUD.warn.hidden, win: !HUD.win.hidden };
  }
};
document.getElementById('load').hidden = true;
if (!CAPTURE) requestAnimationFrame(loop); else draw(0);
window.ready = true;
