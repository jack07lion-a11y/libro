// "Robo" - koddan yasalgan robot va uning riggi. Ko'zgu rejimi: odamning chapi ekranning chapida.
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js";

const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const M = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: .38, metalness: .25, ...o });
const shell = M(0xe9ecf2), accent = M(0xff8a1e, { roughness: .3 }), joint = M(0x2c313d, { metalness: .7 }),
  dark = M(0x10131a, { roughness: .2 }), white = M(0xffffff, { roughness: .15 }),
  glow = M(0x39e6ff, { emissive: 0x1fd2ff, emissiveIntensity: 1.6 }), red = M(0xb8323a, { roughness: .6 });

function add(parent, geo, mat, x = 0, y = 0, z = 0) {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = true; parent.add(m); return m;
}
const ball = (p, r, mat, x, y, z) => add(p, new THREE.SphereGeometry(r, 24, 16), mat, x, y, z);
function rbox(w, h, d, r) {
  const g = new THREE.BoxGeometry(w, h, d, 8, 8, 8), a = g.attributes.position, v = V(), c = V();
  const ix = w / 2 - r, iy = h / 2 - r, iz = d / 2 - r;
  for (let i = 0; i < a.count; i++) {
    v.fromBufferAttribute(a, i);
    c.set(THREE.MathUtils.clamp(v.x, -ix, ix), THREE.MathUtils.clamp(v.y, -iy, iy), THREE.MathUtils.clamp(v.z, -iz, iz));
    v.sub(c).normalize().multiplyScalar(r).add(c); a.setXYZ(i, v.x, v.y, v.z);
  }
  g.computeVertexNormals(); return g;
}

const Y = V(0, 1, 0);
class Bone {           // ikki nuqta orasidagi bo'g'in
  constructor(parent, len, r, mat, jr) {
    this.len = len; this.g = new THREE.Group(); parent.add(this.g);
    add(this.g, new THREE.CapsuleGeometry(r, Math.max(.001, len - r * 2.4), 6, 16), mat, 0, len / 2, 0);
    ball(this.g, jr || r * 1.05, joint);
    this.dir = V(0, -1, 0);
  }
  set(start, target, k) {   // silliq yo'nalish; uchini qaytaradi
    const t = target.clone().normalize();
    if (t.lengthSq() > .5) this.dir.lerp(t, k).normalize();
    this.g.position.copy(start); this.g.quaternion.setFromUnitVectors(Y, this.dir);
    return start.clone().addScaledVector(this.dir, this.len);
  }
}

class Hand {
  constructor(parent, side) {
    this.side = side;
    this.palm = add(parent, rbox(.15, .145, .06, .025), accent);
    const lens = [[.05,.045,.04,.036],[.075,.05,.038,.032],[.075,.056,.042,.034],[.072,.052,.04,.033],[.068,.042,.032,.03]];
    const roots = [[-.045,.025],[-.042,.105],[-.012,.11],[.018,.105],[.046,.095]];
    this.fingers = lens.map((l, f) => ({ root: V(roots[f][0] * side * 1.3, roots[f][1] * 1.25, 0), bones: l.slice(1).map((n, i) => new Bone(parent, n * 1.55, .024 - i * .002, i === 2 ? accent : shell, .023)), first: new Bone(parent, l[0] * (f ? 0.001 : 1), .02, shell) }));
    this.q = new THREE.Quaternion();
  }
  update(wrist, foreDir, pts, k) {
    const local = [];
    let q;
    if (pts) {
      const p = pts.map(l => V(-l.x, -l.y, -l.z * .45));
      const up = p[9].clone().sub(p[0]).normalize();
      const across = p[17].clone().sub(p[5]).multiplyScalar(this.side);
      const x = across.addScaledVector(up, -across.dot(up)).normalize();
      q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, up, x.clone().cross(up)));
      for (let f = 0; f < 5; f++) { const b = 1 + f * 4; local.push([p[b + 1].clone().sub(p[b]), p[b + 2].clone().sub(p[b + 1]), p[b + 3].clone().sub(p[b + 2])]); }
      this.thumbBase = p[1].clone().sub(p[0]);
    } else q = new THREE.Quaternion().setFromUnitVectors(Y, foreDir);
    this.q.slerp(q, k);
    this.palm.quaternion.copy(this.q);
    this.palm.position.copy(wrist).add(V(0, .08, 0).applyQuaternion(this.q));
    this.fingers.forEach((fg, f) => {
      let at = wrist.clone().add(fg.root.clone().applyQuaternion(this.q));
      if (f === 0) at = fg.first.set(at, pts ? this.thumbBase : V(-this.side * .7, .7, .2).applyQuaternion(this.q), k);
      else fg.first.set(at, foreDir, 1);
      fg.bones.forEach((bone, i) => {
        const rest = V(f ? 0 : -this.side * .5, 1, f ? i * .18 : .15).applyQuaternion(this.q);
        at = bone.set(at, pts ? local[f][i] : rest, k);
      });
    });
  }
}

class Face {
  constructor(head) {
    add(head, rbox(.56, .5, .44, .13), shell, 0, .25, 0);
    add(head, rbox(.48, .42, .04, .02), joint, 0, .245, .215);
    for (const s of [-1, 1]) {
      const ear = add(head, new THREE.CylinderGeometry(.09, .09, .07, 24), accent, s * .31, .25, 0); ear.rotation.z = Math.PI / 2;
      ball(head, .028, glow, s * .352, .25, 0);
    }
    this.antenna = new THREE.Group(); this.antenna.position.set(0, .49, 0); head.add(this.antenna);
    add(this.antenna, new THREE.CylinderGeometry(.012, .012, .15, 8), joint, 0, .075, 0);
    ball(this.antenna, .04, glow, 0, .17, 0);
    this.eyes = [-1, 1].map(s => {
      const g = new THREE.Group(); g.position.set(s * .115, .31, .225); head.add(g);
      ball(g, .08, white).scale.z = .65;
      const iris = new THREE.Group(); g.add(iris);
      ball(iris, .04, glow, 0, 0, .046).scale.z = .35;
      ball(iris, .021, dark, 0, 0, .06).scale.z = .35;
      ball(iris, .007, white, .012, .012, .068);
      const lid = up => {
        const m = add(g, new THREE.SphereGeometry(.087, 32, 16, 0, Math.PI * 2, up ? 0 : Math.PI / 2, Math.PI / 2), accent);
        m.scale.z = .72; return m;
      };
      const top = lid(true), bot = lid(false);
      const ring = add(g, new THREE.TorusGeometry(.09, .012, 8, 32), joint, 0, 0, .002);
      const brow = add(head, rbox(.13, .032, .035, .014), accent, s * .115, .43, .245);
      return { g, iris, top, bot, brow, s };
    });
    this.inside = add(head, new THREE.CircleGeometry(1, 40), dark, 0, .13, .238);
    this.tongue = add(head, new THREE.CircleGeometry(1, 24), red, 0, .11, .239);
    this.teeth = add(head, rbox(1, 1, .01, .004), white, 0, .15, .241);
    this.lips = add(head, new THREE.BufferGeometry(), accent);
    this.cheeks = [-1, 1].map(s => ball(head, .03, M(0xff5d7a, { emissive: 0xff2a55, emissiveIntensity: 0 }), s * .185, .17, .225));
    this.v = {}; this.zero = {}; this.raw = {};
  }
  update(sh, k, t) {
    this.raw = sh;
    const g = n => Math.max(0, (sh[n] || 0) - Math.min(.6, this.zero[n] || 0) * .8);
    const sm = (name, x) => this.v[name] = (this.v[name] ?? x) + (x - (this.v[name] ?? x)) * k;
    const sat = x => THREE.MathUtils.clamp(x, 0, 1);
    this.eyes.forEach(e => {
      const S = e.s < 0 ? "Left" : "Right", O = e.s < 0 ? "Right" : "Left";
      const blink = sm("b" + S, sat((g("eyeBlink" + S) - .28) / .35));
      const wide = sm("w" + S, sat(g("eyeWide" + S) * 2.5));
      const squint = sm("q" + S, sat(g("eyeSquint" + S) * .9));
      e.top.rotation.x = THREE.MathUtils.lerp(-.75 - wide * .4, Math.PI / 2 * .96, blink);
      e.bot.rotation.x = THREE.MathUtils.lerp(.8 - squint * .4, -.15, blink);
      const gx = g("eyeLookOut" + S) - g("eyeLookIn" + S), gy = g("eyeLookUp" + S) - g("eyeLookDown" + S);
      e.iris.rotation.y = sm("gx" + S, gx * e.s * .6); e.iris.rotation.x = sm("gy" + S, -gy * .55);
      e.iris.visible = blink < .75;
      e.g.scale.setScalar(1 + wide * .12);
      const up = sm("bu" + S, g("browOuterUp" + S) * .7 + g("browInnerUp") * .6 - g("browDown" + S) * .8);
      e.brow.position.y = .43 + up * .075;
      e.brow.rotation.z = sm("br" + S, e.s * (g("browDown" + S) * .55 - g("browInnerUp") * .45));
    });
    const open = sm("jaw", sat(g("jawOpen") * 1.5));
    const pucker = sm("puck", sat(Math.max(g("mouthPucker"), g("mouthFunnel") * 1.5)));
    const cl = sm("sl", g("mouthSmileLeft") - g("mouthFrownLeft") * 1.5 - g("mouthPressLeft") * .15);
    const cr = sm("sr", g("mouthSmileRight") - g("mouthFrownRight") * 1.5 - g("mouthPressRight") * .15);
    const wide = sm("mw", sat((g("mouthStretchLeft") + g("mouthStretchRight")) / 2 + Math.max(0, (cl + cr) / 2) * .5));
    const side = sm("ms", (g("mouthRight") - g("mouthLeft")) * .04);
    const w = .105 * (1 + wide * .45 - pucker * .55), h = .008 + open * .085 + pucker * .02, y0 = .125 - open * .015;
    const pts = [];
    for (let i = 0; i < 32; i++) {
      const a = i / 32 * Math.PI * 2, c = Math.cos(a), s = Math.sin(a);
      const corner = c < 0 ? cl : cr;
      pts.push(V(side + c * w, y0 + s * h * (s > 0 ? .7 : 1.15) + corner * .065 * c * c - (cl + cr) * .014, .246));
    }
    this.lips.geometry.dispose();
    this.lips.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), 64, .012 + pucker * .008, 8, true);
    this.inside.position.set(side, y0, .238); this.inside.scale.set(w * .95, h * .9, 1);
    this.tongue.visible = this.teeth.visible = open > .15;
    this.tongue.position.set(side, y0 - h * .62, .239); this.tongue.scale.set(w * .5, h * .3, 1);
    this.teeth.position.set(side, y0 + h * .48, .24); this.teeth.scale.set(w * 1.15, h * .24, 1);
    const puff = sm("puff", sat(g("cheekPuff") * 2.5));
    this.cheeks.forEach(c => { c.scale.set(1 + puff, 1 + puff, .4 + puff); c.material.emissiveIntensity = Math.max(0, (cl + cr) / 2) * .9; });
    this.antenna.rotation.z = Math.sin(t * 5) * .06 + open * .12 * Math.sin(t * 17);
  }
}

export class Robot {
  constructor() {
    this.root = new THREE.Group();
    const R = this.root;
    this.hips = new THREE.Group(); this.chest = new THREE.Group(); R.add(this.hips, this.chest);
    add(this.hips, rbox(.36, .17, .24, .07), joint);
    add(this.chest, rbox(.5, .46, .3, .13), shell, 0, .31, 0);
    add(this.chest, rbox(.3, .2, .03, .014), joint, 0, .34, .15);
    this.core = ball(this.chest, .05, glow, 0, .34, .165); this.core.scale.z = .4;
    add(this.chest, rbox(.52, .06, .31, .028), accent, 0, .15, 0);
    add(this.chest, new THREE.CylinderGeometry(.11, .13, .14, 24), joint, 0, .06, 0);
    add(this.chest, new THREE.CylinderGeometry(.06, .07, .12, 16), joint, 0, .57, 0);
    for (const s of [-1, 1]) ball(this.chest, .095, accent, s * .29, .46, 0);
    this.head = new THREE.Group(); R.add(this.head);
    this.face = new Face(this.head);
    this.arms = [-1, 1].map(s => ({ s, upper: new Bone(R, .34, .066, shell, .06), fore: new Bone(R, .32, .072, accent, .065), hand: new Hand(R, s) }));
    this.legs = [-1, 1].map(s => {
      const thigh = new Bone(R, .42, .085, shell, .08), shin = new Bone(R, .42, .09, accent, .075);
      const boot = new THREE.Group(); R.add(boot);
      add(boot, rbox(.17, .11, .3, .048), joint, 0, -.035, .065);
      add(boot, rbox(.18, .035, .31, .016), accent, 0, -.09, .065);
      return { s, thigh, shin, boot };
    });
    this.neutral = new THREE.Quaternion(); this.rawHead = new THREE.Quaternion(); this.headQ = new THREE.Quaternion();
    this.torsoQ = new THREE.Quaternion(); this.legsSeen = false;
  }
  calibrate() { this.neutral.copy(this.rawHead).invert(); this.face.zero = { ...this.face.raw }; }

  update(data, dt, t, vw = 16, vh = 9) {
    const d = data || demo(t);
    const k = 1 - Math.exp(-dt * 18), slow = 1 - Math.exp(-dt * 8);
    const w = d.world, p = d.pose;
    const seen = (...i) => w && p && i.every(n => (p[n].visibility ?? 1) > .55 && p[n].y < 1.02);
    const P = i => V(-w[i].x, -w[i].y, -w[i].z);
    const mid = (a, b) => P(a).add(P(b)).multiplyScalar(.5);

    // gavda
    let up = V(0, 1, 0), right = V(1, 0, 0);
    if (seen(11, 12)) {
      right = P(12).sub(P(11)).normalize();
      if (seen(23, 24)) up = mid(11, 12).sub(mid(23, 24)).normalize();
      else up.set(-right.y, right.x, 0).normalize();   // bel ko'rinmasa faqat yelka qiyaligi
      // gavda haddan tashqari yiqilmasin
      up.x = THREE.MathUtils.clamp(up.x, -.45, .45); up.z = THREE.MathUtils.clamp(up.z * .5, -.3, .3);
      up.y = Math.max(up.y, .8); up.normalize();
      right.y = THREE.MathUtils.clamp(right.y, -.4, .4); right.z = THREE.MathUtils.clamp(right.z, -.6, .6);
      right.x = Math.max(right.x, .6); right.normalize();
    }
    const x = right.addScaledVector(up, -right.dot(up)).normalize();
    const q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, up, x.clone().cross(up)));
    this.torsoQ.slerp(q, slow);

    // oyoqlar (ko'rinmasa tik turadi)
    this.legsSeen = seen(25, 26, 27, 28);
    const rel = (a, b, fallback) => seen(a, b) && this.legsSeen ? P(b).sub(P(a)) : fallback;
    const plan = this.legs.map(leg => {
      const [h, kn, an, heel, toe] = leg.s < 0 ? [23, 25, 27, 29, 31] : [24, 26, 28, 30, 32];
      return { leg, a: rel(h, kn, V(leg.s * .03, -1, 0)), b: rel(kn, an, V(0, -1, 0)), f: rel(heel, toe, V(leg.s * .15, -.1, 1)) };
    });
    let drop = 0;      // eng pastdagi oyoq yerda tursin
    for (const q2 of plan) {
      const a = q2.leg.thigh.dir.clone().lerp(q2.a.clone().normalize(), k).normalize();
      const b = q2.leg.shin.dir.clone().lerp(q2.b.clone().normalize(), k).normalize();
      drop = Math.max(drop, -(a.y * .42 + b.y * .42));
    }
    const hip = V(0, drop + .11, 0);
    this.hips.position.copy(hip); this.chest.position.copy(hip); this.chest.quaternion.copy(this.torsoQ);
    for (const { leg, a, b, f } of plan) {
      const at = hip.clone().add(V(leg.s * .12, -.03, 0));
      const knee = leg.thigh.set(at, a, k), ankle = leg.shin.set(knee, b, k);
      leg.boot.position.copy(ankle);
      const yaw = Math.atan2(f.x, Math.max(.15, f.z));
      const pitch = THREE.MathUtils.clamp(-Math.atan2(f.y, Math.hypot(f.x, f.z)), -.6, .9);
      leg.boot.rotation.set(Math.max(0, ankle.y > .16 ? pitch : 0), THREE.MathUtils.clamp(yaw, -1, 1), 0, "YXZ");
    }

    // qo'llar
    const onBody = v => v.applyQuaternion(this.torsoQ).add(hip);
    for (const arm of this.arms) {
      const [sh, el, wr] = arm.s < 0 ? [11, 13, 15] : [12, 14, 16];
      const hand = arm.s < 0 ? d.lhw : d.rhw;
      const at = onBody(V(arm.s * .31, .46, 0));
      const a = seen(el) ? P(el).sub(P(sh)) : V(arm.s * .22, -1, .02);
      const b = seen(el, wr) || (seen(el) && hand) ? P(wr).sub(P(el)) : V(arm.s * .08, -1, .18);
      const elbow = arm.upper.set(at, a, k), wrist = arm.fore.set(elbow, b, k);
      arm.hand.update(wrist, arm.fore.dir, hand, k);
    }

    // bosh va yuz
    if (d.face) {
      const F = i => V(-d.face[i].x * vw, -d.face[i].y * vh, -d.face[i].z * vw);
      const fx = F(33).sub(F(263)).normalize(), fy = F(10).sub(F(152));
      fy.addScaledVector(fx, -fy.dot(fx)).normalize();
      this.rawHead.setFromRotationMatrix(new THREE.Matrix4().makeBasis(fx, fy, fx.clone().cross(fy)));
      this.headQ.slerp(this.neutral.clone().multiply(this.rawHead), k);
    } else if (d.headQ) this.headQ.slerp(d.headQ, k);
    else this.headQ.slerp(this.torsoQ, slow);
    this.head.position.copy(onBody(V(0, .61, 0))); this.head.quaternion.copy(this.headQ);
    this.face.update(d.shapes, 1 - Math.exp(-dt * 25), t);
    this.core.scale.setScalar(1 + Math.sin(t * 3) * .06); this.core.scale.z = .4;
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
