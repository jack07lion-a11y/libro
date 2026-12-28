// Yuzni o'lchash va egasiga moslash. Natija odamning o'z chapi/o'ngi bo'yicha (L = odamning chapi).
// Profil faqat shu telefonda (localStorage) saqlanadi, hech qayerga yuborilmaydi.
const KEY = "robot-yuz-v1";
const lim01 = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ramp01 = (a, b, x) => { const t = lim01((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const median = a => { const s = [...a].sort((x, y) => x - y); return s[s.length >> 1]; };
export const medianOf = list => Object.fromEntries(Object.keys(list[0]).map(k => [k, median(list.map(m => m[k]))]));

export function measure(d, vw, vh) {
  const F = d.face, s = d.shapes, g = n => s[n] || 0;
  const P = i => [F[i].x * vw, F[i].y * vh, F[i].z * vw];
  const dist = (a, b) => Math.hypot(...P(a).map((v, k) => v - P(b)[k]));
  const ear = (pairs, c) => pairs.reduce((t, [a, b]) => t + dist(a, b), 0) / pairs.length / dist(...c);
  // yuz o'qlari: bosh qiyshaysa ham o'lchov o'zgarmaydi
  const unit = v => { const n = Math.hypot(...v) || 1; return v.map(x => x / n); };
  const sub = (a, b) => P(a).map((v, k) => v - P(b)[k]);
  const dot = (a, b) => a.reduce((t, v, k) => t + v * b[k], 0);
  const X = unit(sub(263, 33)), Yr = sub(152, 10), Y = unit(Yr.map((v, k) => v - X[k] * dot(Yr, X)));   // Y pastga
  const eyes = dist(33, 263);
  const mid = ids => ids.reduce((t, i) => t.map((v, k) => v + P(i)[k] / ids.length), [0, 0, 0]);
  const up = (a, b) => dot(mid(b).map((v, k) => v - mid(a)[k]), Y) / eyes;       // a nuqta b dan qancha tepada
  let gx = (g("eyeLookOutLeft") + g("eyeLookInRight") - g("eyeLookOutRight") - g("eyeLookInLeft")) / 4;
  let gy = (g("eyeLookUpLeft") + g("eyeLookUpRight") - g("eyeLookDownLeft") - g("eyeLookDownRight")) / 4;
  if (F.length >= 478) {                                                          // qorachiq nuqtalari
    const iris = (i, a, b) => { const c = mid([a, b]), r = P(i).map((v, k) => v - c[k]), w = dist(a, b); return [dot(r, X) / w, -dot(r, Y) / w]; };
    const r = iris(468, 33, 133), l = iris(473, 362, 263);
    gx = (r[0] + l[0]) / 2; gy = (r[1] + l[1]) / 2;                               // +x: odamning chapiga, +y: tepaga
  }
  return {
    earR: ear([[160, 144], [159, 145], [158, 153]], [33, 133]), earL: ear([[385, 380], [386, 374], [387, 373]], [362, 263]),
    blL: g("eyeBlinkLeft"), blR: g("eyeBlinkRight"), gx, gy,
    browL: up([334, 296], [386]), browR: up([105, 66], [159]),
    inL: up([336], [362]) - up([300], [263]), inR: up([107], [133]) - up([70], [33]),
    gap: dist(13, 14) / eyes, jaw: g("jawOpen"),
    smile: (g("mouthSmileLeft") + g("mouthSmileRight")) / 2, frown: (g("mouthFrownLeft") + g("mouthFrownRight")) / 2,
    pucker: Math.max(g("mouthPucker"), g("mouthFunnel")),
  };
}

const DEFAULT = { earL: .30, earR: .30, blL: .15, blR: .15, cEarL: .14, cEarR: .14, cBlL: .55, cBlR: .55, jawMax: .6, gapMax: .45, smileMax: .6, browMax: .09 };

export class FaceProfile {
  constructor() {
    this.p = { ...DEFAULT }; this.neutral = null; this.first = []; this.learned = false;
    try { const s = JSON.parse(localStorage.getItem(KEY)); if (s?.p) { Object.assign(this.p, s.p); this.neutral = s.neutral; this.learned = true; } } catch {}
  }
  reset(m) {            // hozirgi holat = tinch yuz
    this.neutral = { ...m };
    if (!this.learned) Object.assign(this.p, { earL: lim01(m.earL, .2, .42), earR: lim01(m.earR, .2, .42), blL: Math.min(m.blL, .35), blR: Math.min(m.blR, .35) });
  }
  learn(r) {            // r: bosqichlar bo'yicha o'lchovlar
    const p = this.p, n = r.neutral;
    p.earL = n.earL; p.earR = n.earR; p.blL = n.blL; p.blR = n.blR;
    for (const [S, wink] of [["L", r.winkL], ["R", r.winkR]]) {
      const ear = Math.min(wink["ear" + S], r.closed["ear" + S] * 1.25), bl = Math.max(wink["bl" + S], r.closed["bl" + S] * .7);
      p["cEar" + S] = Math.min(ear, n["ear" + S] - .05); p["cBl" + S] = Math.max(bl, n["bl" + S] + .12);
    }
    p.jawMax = Math.max(.2, r.open.jaw); p.gapMax = Math.max(.15, r.open.gap - n.gap);
    p.smileMax = Math.max(.2, r.smile.smile);
    p.browMax = Math.max(.035, (r.brow.browL - n.browL + r.brow.browR - n.browR) / 2);
    this.neutral = { ...n }; this.learned = true;
    try { localStorage.setItem(KEY, JSON.stringify({ p, neutral: n })); } catch {}
  }
  solve(m) {
    if (!this.neutral) {                      // o'rgatilmagan bo'lsa: birinchi soniyani tinch holat deb olamiz
      this.first.push(m);
      if (this.first.length >= 20) this.reset(medianOf(this.first));
    }
    const p = this.p, n = this.neutral || { ...m, gap: 0, jaw: 0, smile: 0, frown: 0 };
    const score = S => .55 * (p["ear" + S] - m["ear" + S]) / Math.max(.05, p["ear" + S] - p["cEar" + S])
                     + .45 * (m["bl" + S] - p["bl" + S]) / Math.max(.12, p["cBl" + S] - p["bl" + S]);
    let l = score("L"), r = score("R");
    const both = Math.abs(l - r) < .2, lo = both ? .4 : .3, hi = both ? .88 : .72;   // ikkala ko'z birga: yarim yumuq ham ko'rinsin
    if (l - r > .25) r *= .5; else if (r - l > .25) l *= .5;       // bir ko'z qisilganda ikkinchisi ochiq qolsin
    const rise = (v, base, max) => lim01((v - base) / Math.max(.08, max - base));
    const brow = S => lim01((m["brow" + S] - n["brow" + S]) / p.browMax, -1, 1.2);
    return {
      blinkL: ramp01(lo, hi, l), blinkR: ramp01(lo, hi, r),
      wideL: lim01((m.earL / p.earL - 1.12) * 4), wideR: lim01((m.earR / p.earR - 1.12) * 4),
      gx: lim01((m.gx - n.gx) * 9, -1, 1), gy: lim01((m.gy - n.gy) * 14, -1, 1),
      browL: brow("L"), browR: brow("R"),
      tiltL: lim01((m.inL - n.inL) * 14, -1, 1), tiltR: lim01((m.inR - n.inR) * 14, -1, 1),
      jaw: Math.max(rise(m.jaw, n.jaw + .03, p.jawMax), lim01((m.gap - n.gap - .02) / p.gapMax)),
      smile: rise(m.smile, n.smile + .05, p.smileMax),
      pucker: lim01((m.pucker - n.pucker - .12) / Math.max(.2, .9 - n.pucker)),
      frown: lim01((m.frown - n.frown - .08) * 2.5),
    };
  }
}

// namoyish (kamera yo'q) uchun
export function fromShapes(s) {
  const g = n => s[n] || 0;
  return { blinkL: g("eyeBlinkLeft"), blinkR: g("eyeBlinkRight"), wideL: 0, wideR: 0, gx: 0, gy: 0,
    browL: g("browInnerUp"), browR: g("browInnerUp"), tiltL: 0, tiltR: 0,
    jaw: g("jawOpen"), smile: g("mouthSmileLeft"), pucker: 0, frown: 0 };
}

export const STEPS = [
  ["neutral", "Telefonga to'g'ri qarang, yuzingiz tinch tursin"],
  ["closed", "IKKALA ko'zingizni yuming va signal chalinguncha ochmang"],
  ["winkL", "Faqat CHAP ko'zingizni yuming (signalgacha)"],
  ["winkR", "Faqat O'NG ko'zingizni yuming (signalgacha)"],
  ["open", "Og'zingizni KATTA oching"],
  ["smile", "Keng JILMAYING"],
  ["brow", "Qoshlaringizni TEPAGA ko'taring"],
];
