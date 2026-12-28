// Sayyoh robot (films/robot) va uning riggi. Ko'zgu rejimi: odamning chapi ekranning chapida.
// Hisob Blender o'qlarida (z tepa, old tomoni -y); glTF tuguniga C*M*C^-1 bilan o'tkaziladi.
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js";
import { GLTFLoader } from "https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/loaders/GLTFLoader.js";
import { MeshoptDecoder } from "https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/libs/meshopt_decoder.module.js";

import { FaceProfile, measure, fromShapes } from "./face.js";
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const Q = () => new THREE.Quaternion();
const clamp = THREE.MathUtils.clamp, RAD = Math.PI / 180;
const C = new THREE.Matrix4().makeRotationX(-Math.PI / 2), Ci = C.clone().invert();
const DOWN = V(0, 0, -1), ONE = V(1, 1, 1);
const sfu = (a, b) => Q().setFromUnitVectors(a, b);
const toB = v => V(v.x, -v.z, v.y);                  // kamera o'qlari -> Blender
const toBq = q => Q().set(q.x, -q.z, q.y, q.w);
const rot = (x, y, z, a) => Q().setFromAxisAngle(V(x, y, z), a * RAD);
const UP = 1.15, FORE = 1.0, THIGH = 1.15, SHIN = 1.15, PELV = 3.2, ANK = .84, HIPZ = -.18;

function patch(m, emissive) {      // g'adirlik va metall UV ichida saqlangan
  m.onBeforeCompile = s => {
    s.vertexShader = "varying vec2 vRM;\n" + s.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvRM = uv;");
    s.fragmentShader = "varying vec2 vRM;\n" + s.fragmentShader
      .replace("#include <roughnessmap_fragment>", "float roughnessFactor = clamp(vRM.x, 0.05, 1.0);")
      .replace("#include <metalnessmap_fragment>", "float metalnessFactor = clamp(1.0 - vRM.y, 0.0, 1.0);")
      .replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\n" + emissive);
  };
  m.customProgramCacheKey = () => emissive;
}

export class Robot {
  constructor() {
    this.root = new THREE.Group(); this.J = {}; this.ready = false;
    this.neutral = Q(); this.rawHead = Q(); this.headQ = Q(); this.torsoQ = Q();
    this.v = {}; this.face = new FaceProfile(); this.last = null;
    this.yaw = 0; this.ref = null; this.move = V(); this.src = ""; this.dirs = {}; this.legsSeen = false;
    this.wob = [0, 0]; this.wobV = [0, 0]; this.prevHead = Q();
  }

  async load(data) {
    const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder);
    const gltf = data ? await loader.parseAsync(data, "") : await loader.loadAsync("sayyoh.glb");
    this.morph = [];
    gltf.scene.traverse(o => {
      if (/^J_/.test(o.name)) this.J[o.name.slice(2)] = o;
      if (!o.isMesh) return;
      o.castShadow = o.receiveShadow = true; o.frustumCulled = false;
      if (o.morphTargetDictionary && "smile" in o.morphTargetDictionary) this.morph.push(o);
      const m = o.material;
      if (m.name === "glass") o.material = new THREE.MeshPhysicalMaterial({ color: 0xcdeedb, transparent: true, opacity: .14, roughness: .03, metalness: 0, depthWrite: false }), o.castShadow = false;
      else if (!m.userData.done) {
        m.userData.done = true;
        patch(m, m.name === "eye" ? "totalEmissiveRadiance += diffuseColor.rgb * 0.45;" : m.name === "lid" ? "totalEmissiveRadiance += diffuseColor.rgb * 0.08;" : "");
      }
    });
    this.rest = {}; this.par = {};
    for (const [n, o] of Object.entries(this.J)) {
      o.updateMatrix();
      this.rest[n] = Ci.clone().multiply(o.matrix).multiply(C);
      o.matrixAutoUpdate = false;
      this.par[n] = o.parent?.name?.startsWith("J_") ? o.parent.name.slice(2) : null;
    }
    this.root.add(gltf.scene); this.root.scale.setScalar(.31);
    this.extras();
    this.ready = true;
  }

  calibrate() {
    this.neutral.copy(this.rawHead).invert(); this.ref = null; this.move.set(0, 0, 0);
    if (this.last) this.face.reset(this.last);
  }

  // qosh va kiprik (modelda yo'q edi)
  extras() {
    const hair = new THREE.MeshStandardMaterial({ color: 0x1c0f08, roughness: .75 });
    const mesh = (g, m) => { const o = new THREE.Mesh(g, m); o.castShadow = true; return o; };
    this.brows = [["R", -1], ["L", 1]].map(([S, s]) => {
      const z = V(s * .17, .02, 1).normalize(), x = V(0, 1, 0).cross(z).normalize(), y = z.clone().cross(x);
      const base = new THREE.Group(); base.position.set(s * .69, 1.12, 1.15);      // ko'zoynak markazi
      base.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); this.J.head.add(base);
      const brow = new THREE.Group(); brow.position.y = .62; brow.position.z = .08; base.add(brow);
      const curve = new THREE.CatmullRomCurve3([V(-.34, -.05, .02), V(-.17, .045, .07), V(0, .075, .09), V(.17, .045, .07), V(.34, -.05, .02)]);
      brow.add(mesh(new THREE.TubeGeometry(curve, 32, .07, 10), hair));
      for (let i = 0; i <= 22; i++) {                                             // tuklar
        const u = i / 22, p = curve.getPoint(u), hairTip = mesh(new THREE.ConeGeometry(.034, .16, 6), hair);
        hairTip.position.copy(p).add(V(0, .045, .02)); hairTip.rotation.z = -s * .9 - (u - .5) * .5; brow.add(hairTip);
      }
      return { S, s, brow };
    });
    for (const [S] of [["R"], ["L"]]) for (let i = 0; i <= 10; i++) {              // yuqori qovoqdagi kiprik
      const te = -1.15 + i * .23, R = .44;
      const p = V(R * Math.sin(te), R * Math.cos(te), 0), d = V(Math.sin(te) * .8, Math.cos(te), .45).normalize();
      const lash = mesh(new THREE.ConeGeometry(.017, .13, 5), hair);
      lash.position.copy(p).addScaledVector(d, .055); lash.quaternion.setFromUnitVectors(V(0, 1, 0), d);
      this.J["lu" + S].add(lash);
    }
  }

  // odam ekranda qayerda va qancha uzoqda: oldinga-orqaga, yonga siljish (metr)
  place(d, vw, vh, k) {
    const w = d.world, p = d.pose, f = d.face;
    const ok = i => w && p && (p[i].visibility ?? 1) > .55 && p[i].y < 1.02;
    let s = 0, cx = 0, src = "";
    if (ok(11) && ok(12)) {
      let px = 0, m = 0;
      for (const [a, b] of [[11, 12], [11, 23], [12, 24]]) if (ok(a) && ok(b)) {
        px += Math.hypot((p[a].x - p[b].x) * vw, (p[a].y - p[b].y) * vh); m += Math.hypot(w[a].x - w[b].x, w[a].y - w[b].y);
      }
      if (m > .12) { s = px / m; cx = (p[11].x + p[12].x) / 2 * vw; src = ok(23) && ok(24) ? "body" : "shoulders"; }
    }
    if (!s && f) { s = Math.hypot((f[33].x - f[263].x) * vw, (f[33].y - f[263].y) * vh, (f[33].z - f[263].z) * vw) / .092; cx = f[1].x * vw; src = "face"; }
    if (!s) return;
    const at = V((cx - vw / 2) / s, 0, Math.max(vw, vh) * .8 / s);       // chapga-o'ngga, masofa
    if (!this.ref) { this.ref = at.clone(); this.src = src; }
    if (src !== this.src) { this.ref = V(at.x + this.move.x, 0, at.z + this.move.z); this.src = src; }   // sakramasin
    const to = V(clamp(this.ref.x - at.x, -1.4, 1.4), 0, clamp(this.ref.z - at.z, -3.5, 1.1));
    this.move.lerp(to, k);
    this.root.position.set(this.move.x * 1.1, 0, this.move.z * 1.1);
  }

  // bo'g'imning dunyo matritsasi: ota * tinch holat; q berilsa yo'nalish shu bo'ladi (o'rni va o'lchami qoladi)
  put(W, n, q, pos) {
    const p = this.par[n] ? W[this.par[n]] : null;
    const M = p ? p.clone().multiply(this.rest[n]) : this.rest[n].clone();
    if (q || pos) {
      const t = V(), r = Q(), s = V(); M.decompose(t, r, s);
      M.compose(pos || t, q || r, s);
    }
    return W[n] = M;
  }
  quat(M) { const t = V(), r = Q(), s = V(); M.decompose(t, r, s); return r; }
  // yo'nalishni silliqlash
  dir(key, target, k) {
    const d = this.dirs[key] ||= target.clone().normalize();
    if (target.lengthSq() > 1e-8) d.lerp(target.clone().normalize(), k).normalize();
    return d;
  }
  // ota burilishidan kelib chiqib bo'g'imni d tomonga qaratish
  aim(W, n, d, base = this.quat(W[this.par[n]]), axis = DOWN) {
    const cur = axis.clone().applyQuaternion(base);
    return this.put(W, n, sfu(cur, d).multiply(base));
  }

  update(data, dt, t, vw = 16, vh = 9) {
    if (!this.ready) return;
    const d = data || demo(t);
    const k = 1 - Math.exp(-dt * 18), slow = 1 - Math.exp(-dt * 8);
    const w = d.world, p = d.pose, sh = d.shapes;
    const seen = (...i) => w && p && i.every(n => (p[n].visibility ?? 1) > .55 && p[n].y < 1.02);
    const P = i => V(-w[i].x, -w[i].y, -w[i].z);              // ko'zgu
    const mid = (a, b) => P(a).add(P(b)).multiplyScalar(.5);

    if (data) this.place(data, vw, vh, 1 - Math.exp(-dt * 9)); else this.root.position.set(0, 0, 0);

    // bosh yo'nalishi (kamera o'qlarida)
    if (d.face) {
      const F = i => V(-d.face[i].x * vw, -d.face[i].y * vh, -d.face[i].z * vw);
      const fx = F(33).sub(F(263)).normalize(), fy = F(10).sub(F(152));
      fy.addScaledVector(fx, -fy.dot(fx)).normalize();
      this.rawHead.setFromRotationMatrix(new THREE.Matrix4().makeBasis(fx, fy, fx.clone().cross(fy)));
      this.headQ.slerp(this.neutral.clone().multiply(this.rawHead), k);
    } else if (d.headQ) this.headQ.slerp(d.headQ, k);
    else if (w && p && (p[7].visibility ?? 1) > .4 && (p[8].visibility ?? 1) > .4) {    // yuz ko'rinmasa: quloq va burun
      const r = P(8).sub(P(7)).normalize(), fwd = P(0).sub(mid(7, 8));
      fwd.addScaledVector(r, -fwd.dot(r)).normalize();
      this.headQ.slerp(Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(r, fwd.clone().cross(r), fwd)), slow);
    }
    const head = new THREE.Euler().setFromQuaternion(this.headQ, "YXZ");

    // gavda: butun tana burilishi va qiyaligi
    let yaw = head.y * .3, up = V(0, 1, 0), right = V(1, 0, 0);
    if (seen(11, 12)) {
      right = P(12).sub(P(11)).normalize();
      yaw = Math.atan2(-right.z, right.x);
      yaw = Math.sign(yaw) * Math.max(0, Math.abs(yaw) - .08);
      if (seen(23, 24)) up = mid(11, 12).sub(mid(23, 24)).normalize();
      else up.set(-right.y, right.x, 0).normalize();
    } else up.set(-head.z * .4, 1, head.x * .4);
    this.yaw += Math.atan2(Math.sin(yaw - this.yaw), Math.cos(yaw - this.yaw)) * slow;
    this.root.rotation.y = this.yaw;
    const unyaw = Q().setFromAxisAngle(V(0, 1, 0), -this.yaw);
    up.applyQuaternion(unyaw); up.x = clamp(up.x, -.5, .5); up.z = clamp(up.z * .8, -.45, .45); up.y = Math.max(up.y, .75); up.normalize();
    const x = V(1, 0, 0).addScaledVector(up, -up.x).normalize();
    this.torsoQ.slerp(Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, up, x.clone().cross(up))), slow);
    const torso = toBq(this.torsoQ);
    const R3 = i => P(i).applyQuaternion(unyaw);        // gavdaga nisbatan

    // oyoqlar: ko'rinmasa tik turadi
    this.legsSeen = seen(25, 26, 27, 28);
    const rel = (a, b, fb) => this.legsSeen && seen(a, b) ? toB(R3(b).sub(R3(a))) : fb;
    const legs = [["R", -1, 23, 25, 27, 29, 31], ["L", 1, 24, 26, 28, 30, 32]].map(([S, s, h, kn, an, heel, toe]) => ({
      S, s,
      a: this.dir("th" + S, rel(h, kn, V(0, 0, -1)), k), b: this.dir("sh" + S, rel(kn, an, V(0, 0, -1)), k),
      f: this.dir("ft" + S, rel(heel, toe, V(s * .12, -1, 0)), k),
    }));
    const reach = Math.max(...legs.map(l => -(l.a.z * THIGH + l.b.z * SHIN)), .3);
    const br = Math.sin(t * 2.6) * .012;
    const pz = ANK + reach - HIPZ - PELV - .02 + br;

    const W = {};
    this.put(W, "root");
    this.put(W, "pelvis", Q().slerp(torso, .25), V(0, 0, PELV + pz));
    this.put(W, "torso", torso);
    for (const l of legs) {
      const th = this.aim(W, "thigh" + l.S, l.a);
      this.aim(W, "shin" + l.S, l.b, this.quat(th));
      const M = this.put(W, "foot" + l.S);
      const yaw = clamp(Math.atan2(l.f.x, Math.max(.2, -l.f.y)), -1, 1);
      const high = V().setFromMatrixPosition(M).z > ANK + .15;
      const pitch = high ? clamp(-Math.atan2(l.f.z, Math.hypot(l.f.x, l.f.y)), -.5, .8) : 0;
      this.put(W, "foot" + l.S, rot(0, 0, 1, yaw / RAD).multiply(rot(1, 0, 0, pitch / RAD)));
    }

    // qo'llar va barmoqlar
    for (const [S, s, shI, elI, wrI] of [["R", -1, 11, 13, 15], ["L", 1, 12, 14, 16]]) {
      const pts = s < 0 ? d.lhw : d.rhw;
      let a = seen(elI) ? toB(R3(elI).sub(R3(shI))) : V(s * .28, -.05, -1);
      let b = seen(elI, wrI) || (seen(elI) && pts) ? toB(R3(wrI).sub(R3(elI))) : V(s * .1, -.3, -1);
      a.normalize(); b.normalize();
      if (a.y > -.5 && s * a.x < .18) a.x = s * .18;      // tanaga kirib ketmasin
      a = this.dir("up" + S, a, k); b = this.dir("fo" + S, b, k);
      const tq = this.quat(W.torso), side = V(s * .45, -.15, -.88).normalize();
      const base = sfu(DOWN.clone().applyQuaternion(tq), side).multiply(tq);
      const arm = this.aim(W, "arm" + S, a, base);
      this.aim(W, "fore" + S, b, this.quat(arm));
      const foreQ = this.quat(W["fore" + S]);

      let handQ, seg = null;
      if (pts) {
        const q = pts.map(l => toB(V(-l.x, -l.y, -l.z * .45).applyQuaternion(unyaw)));
        const z = q[0].clone().sub(q[9]).normalize();
        const y = q[17].clone().sub(q[5]); y.addScaledVector(z, -y.dot(z)).normalize();
        handQ = Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(y.clone().cross(z), y, z));
        const e = (i, j) => q[j].clone().sub(q[i]).normalize();
        seg = { f0: [e(5, 6), e(6, 8)], f1: [e(9, 10), e(10, 12)], f2: [e(13, 14).add(e(17, 18)), e(14, 16).add(e(18, 20))], t: [e(1, 3), e(3, 4)] };
      } else handQ = foreQ.clone().multiply(rot(0, 0, 1, -s * 22));
      const hq = (this["hand" + S] ||= handQ.clone()).slerp(handQ, k);
      this.put(W, "hand" + S, hq);
      const curl = { f0: 14, f1: 16, f2: 18, t: 10 };
      for (const [f, ja, jb] of [["f0", "f0a", "f0b"], ["f1", "f1a", "f1b"], ["f2", "f2a", "f2b"], ["t", "ta", "tb"]]) {
        const A = ja + S, B = jb + S;
        const restA = this.put(W, A), ra = this.quat(restA), da = DOWN.clone().applyQuaternion(ra);
        const restDirA = seg ? seg[f][0] : f === "t" ? da : DOWN.clone().applyQuaternion(rot(0, 1, 0, s * curl[f])).applyQuaternion(hq);
        const Ma = this.aim(W, A, this.dir(A, restDirA, k), ra);
        const qa = this.quat(Ma), rb = this.quat(this.put(W, B));
        const db = seg ? seg[f][1] : DOWN.clone().applyQuaternion(rot(0, 1, 0, s * curl[f] * 1.1)).applyQuaternion(qa);
        this.aim(W, B, this.dir(B, db, k), rb);
      }
    }

    // bosh
    const sm = (n, x, r = 25) => this.v[n] = (this.v[n] ?? x) + (x - (this.v[n] ?? x)) * (1 - Math.exp(-dt * r));
    const tq = this.quat(W.torso), rel2 = tq.clone().invert().multiply(toBq(unyaw.clone().multiply(this.headQ)));
    if (rel2.w < 0) rel2.set(-rel2.x, -rel2.y, -rel2.z, -rel2.w);
    const ang = 2 * Math.acos(Math.min(1, rel2.w));
    const headQ = tq.clone().multiply(Q().slerp(rel2, Math.min(1, 1.35 / Math.max(ang, 1e-3))));   // 77 darajagacha
    this.put(W, "neck", tq.clone().slerp(headQ, .5));
    this.put(W, "head", headQ);

    // beret, antenna, xalta: biroz ortda tebranadi
    const delta = this.prevHead.clone().invert().multiply(headQ); this.prevHead.copy(headQ);
    for (const i of [0, 1]) {
      this.wobV[i] += (-this.wob[i] * 120 - this.wobV[i] * 7) * dt + clamp((i ? delta.z : delta.y) * 9, -.6, .6);
      this.wob[i] = clamp(this.wob[i] + this.wobV[i] * dt, -.5, .5);
    }
    const spin = (n, q) => { const M = this.put(W, n); this.put(W, n, this.quat(M).multiply(q)); };
    this.put(W, "beret");
    spin("ant1", rot(0, 1, 0, this.wob[0] * 45).multiply(rot(1, 0, 0, this.wob[1] * 45)));
    spin("ant2", rot(0, 1, 0, this.wob[0] * 60).multiply(rot(1, 0, 0, this.wob[1] * 60)));
    spin("bag", rot(0, 1, 0, this.wob[0] * 12));
    spin("pouch", rot(1, 0, 0, this.wob[1] * 30));

    // ko'z, qovoq, qosh, og'iz
    let e;
    if (d.face) { this.last = measure(d, vw, vh); e = this.face.solve(this.last); }
    else if (data) e = this.lastE || fromShapes({});
    else e = fromShapes(d.shapes);
    this.lastE = e;
    const gx = sm("gx", -e.gx, 30), gy = sm("gy", e.gy, 30);          // ko'zgu: x teskari
    const smile = sm("sml", e.smile, 25);
    for (const [S, s, U] of [["R", -1, "L"], ["L", 1, "R"]]) {        // ekranning chapi = odamning chapi
      spin("eye" + S, rot(0, 1, 0, gx * 24).multiply(rot(1, 0, 0, -gy * 15)));
      const blink = sm("b" + S, e["blink" + U], 45);
      const wide = sm("w" + S, e["wide" + U]);
      const tilt = sm("t" + S, e["tilt" + U], 18), brow = sm("u" + S, e["brow" + U], 22);
      const roll = s * -tilt * 7;
      const up = THREE.MathUtils.lerp(62 + wide * 14, -29, blink);
      const lo = THREE.MathUtils.lerp(62 - smile * 26, -1, blink);
      spin("lu" + S, rot(0, 0, 1, roll).multiply(rot(1, 0, 0, -up)));
      spin("ld" + S, rot(0, 0, 1, roll).multiply(rot(1, 0, 0, lo)));
      const b = this.brows.find(q => q.S === S);
      b.brow.position.y = .62 + clamp(brow * .24, -.12, .26);
      b.brow.rotation.z = s * tilt * .35;                              // ichki uchi tepaga/pastga
    }
    const jaw = sm("jaw", e.jaw, 35), sml = smile;
    const ooh = sm("ooh", clamp(e.pucker - sml, 0, 1));
    const flat = sm("flat", clamp(e.frown - sml - jaw, 0, 1));
    const grin = Math.min(sml, clamp(jaw * 1.5, 0, 1)), o = ooh * (1 - grin);
    const weights = { smile: sml * (1 - grin), grin, ooh: Math.max(o, clamp(jaw - .55, 0, .45) * (1 - sml)), talk: jaw * (1 - sml) * (1 - o), flat: flat * (1 - o) };
    for (const m of this.morph) for (const [n, v] of Object.entries(weights)) m.morphTargetInfluences[m.morphTargetDictionary[n]] = v;

    // dunyodan mahalliy matritsaga
    for (const [n, o2] of Object.entries(this.J)) {
      if (!W[n]) this.put(W, n);
      const L = this.par[n] ? W[this.par[n]].clone().invert().multiply(W[n]) : W[n];
      o2.matrix.copy(C).multiply(L).multiply(Ci);
      o2.matrixWorldNeedsUpdate = true;
    }
  }
}

// kamera yoqilmaganda: salomlashish va mimika
function demo(t) {
  const s = Math.sin, cyc = t % 8;
  const world = Array.from({ length: 33 }, () => ({ x: 0, y: 0, z: 0 }));
  const pose = Array.from({ length: 33 }, () => ({ x: .5, y: .5, visibility: 0 }));
  const set = (i, x, y, z = 0) => { world[i] = { x, y, z }; pose[i].visibility = 1; };
  set(11, .18, -.5); set(12, -.18, -.5); set(23, .1, 0); set(24, -.1, 0);
  set(13, .34, -.24); set(15, .38 + s(t * 2) * .03, 0, -.08);
  const wave = cyc < 4.5;
  set(14, -.45, wave ? -.52 : -.24); set(16, wave ? -.53 + s(t * 7) * .14 : -.38, wave ? -.82 : 0, -.08);
  const shapes = {
    eyeBlinkLeft: (t % 3.3) < .14 ? 1 : 0, eyeBlinkRight: (t % 3.3) < .14 ? 1 : 0,
    mouthSmileLeft: wave ? .7 : .2, mouthSmileRight: wave ? .7 : .2,
    jawOpen: cyc > 5 && cyc < 7 ? Math.abs(s(t * 9)) * .5 : 0, browInnerUp: cyc > 5 ? .5 : 0,
  };
  const headQ = new THREE.Quaternion().setFromEuler(new THREE.Euler(s(t * 1.3) * .08, s(t * .7) * .3, s(t * .9) * .12));
  return { world, pose, shapes, headQ, face: null, lhw: null, rhw: null };
}
