// MediaPipe Holistic: yuz (mimika bilan), tana va ikkala qo'l bitta modelda
import { FilesetResolver, HolisticLandmarker } from "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.5.0/vision_bundle.mjs";

async function bytes(url, onPart) {
  const r = await fetch(url);
  if (!r.ok) throw new Error(url + " " + r.status);
  const reader = r.body.getReader(), parts = []; let n = 0;
  for (;;) { const { done, value } = await reader.read(); if (done) break; parts.push(value); n += value.length; onPart(n); }
  const out = new Uint8Array(n); let o = 0;
  for (const p of parts) { out.set(p, o); o += p.length; }
  return out;
}

export class Tracker {
  async load(progress) {
    const CDN = "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.5.0/wasm";
    const fileset = await FilesetResolver.forVisionTasks(CDN);      // Google MediaPipe rasmiy fayllari
    let n = 0;
    const model = await bytes("https://storage.googleapis.com/mediapipe-models/holistic_landmarker/holistic_landmarker/float16/latest/holistic_landmarker.task",
      x => progress(Math.min(1, x / 13.7e6)));
    const make = delegate => HolisticLandmarker.createFromOptions(fileset, {
      baseOptions: { modelAssetBuffer: model.slice(), delegate },
      runningMode: "VIDEO", outputFaceBlendshapes: true,
      minHandLandmarksConfidence: .4,
    });
    this.cpu = async () => { this.lm = await make("CPU"); this.onCpu = true; };
    try { this.lm = await make("GPU"); } catch (e) { console.warn("GPU ishlamadi", e); this.lm = await make("CPU"); }
    this.t = 0;
  }
  detect(video, now) {
    this.t = Math.max(this.t + 1, Math.round(now));
    let r;
    try { r = this.lm.detectForVideo(video, this.t); }
    catch (e) {
      console.warn(e);
      if (!this.onCpu && !this.busy) { this.busy = true; this.cpu().finally(() => { this.busy = false; }); }
      return null;
    }
    const shapes = {};
    for (const c of r.faceBlendshapes?.[0]?.categories || []) shapes[c.categoryName] = c.score;
    return {
      face: r.faceLandmarks?.[0] || null, shapes,
      pose: r.poseLandmarks?.[0] || null, world: r.poseWorldLandmarks?.[0] || null,
      lh: r.leftHandLandmarks?.[0] || null, rh: r.rightHandLandmarks?.[0] || null,
      lhw: r.leftHandWorldLandmarks?.[0] || null, rhw: r.rightHandWorldLandmarks?.[0] || null,
    };
  }
}

const HAND = [[0,1,2,3,4],[0,5,6,7,8],[9,10,11,12],[13,14,15,16],[0,17,18,19,20],[5,9,13,17]];
const BODY = [[11,13,15],[12,14,16],[11,12,24,23,11],[23,25,27,31],[24,26,28,32]];
export function drawOverlay(cv, video, d, mirror) {
  const w = 360, h = Math.round(w * (video.videoHeight || video.height) / (video.videoWidth || video.width)) || 200;
  if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
  const g = cv.getContext("2d");
  g.save(); if (mirror) { g.translate(w, 0); g.scale(-1, 1); }
  g.drawImage(video, 0, 0, w, h);
  const lines = (pts, chains, color) => {
    if (!pts) return;
    g.strokeStyle = color; g.lineWidth = 2;
    for (const c of chains) {
      g.beginPath();
      c.forEach((i, k) => g[k ? "lineTo" : "moveTo"](pts[i].x * w, pts[i].y * h));
      g.stroke();
    }
  };
  lines(d.pose, BODY, "#ffd23f"); lines(d.lh, HAND, "#46b4ff"); lines(d.rh, HAND, "#ff8a1e");
  if (d.face) { g.fillStyle = "#7dffb0"; for (let i = 0; i < d.face.length; i += 6) g.fillRect(d.face[i].x * w, d.face[i].y * h, 1.5, 1.5); }
  g.restore();
}
