import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js";
import { RoomEnvironment } from "https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/environments/RoomEnvironment.js";
import { Robot } from "./robot.js";
import { Tracker, drawOverlay } from "./track.js";
import { STEPS, medianOf } from "./face.js";

const $ = id => document.getElementById(id);
const msg = t => { $("msg").textContent = t; };
const canvas = $("scene"), video = $("video"), pip = $("pip");

const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
renderer.shadowMap.enabled = true;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x14333a);
scene.fog = new THREE.Fog(0x14333a, 10, 20);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture;
scene.environmentIntensity = .5;
const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 60);
const sun = new THREE.DirectionalLight(0xffdcae, 3.2);
sun.position.set(2.5, 4, 3.5); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0004; sun.shadow.normalBias = .02;
Object.assign(sun.shadow.camera, { left: -2.5, right: 2.5, top: 3.5, bottom: -1 });
scene.add(sun);
const rim = new THREE.DirectionalLight(0x8fd0ff, 2.0); rim.position.set(-3, 2.5, -2.5); scene.add(rim);
const fill = new THREE.DirectionalLight(0xfff0e0, .9); fill.position.set(-.5, 1.8, 4); scene.add(fill);
const floor = new THREE.Mesh(new THREE.CircleGeometry(6, 64), new THREE.MeshStandardMaterial({ color: 0x4a2a14, roughness: .7 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

const robot = new Robot(); scene.add(robot.root);
msg("Robot yuklanmoqda...");
const packed = window.__GLB && Uint8Array.from(atob(window.__GLB), c => c.charCodeAt(0)).buffer;
robot.load(packed).then(() => msg("Hozir robot o'zi qimirlayapti (namoyish)."))
  .catch(e => { console.error(e); msg("Robot yuklanmadi: " + (e.message || e)); });

function resize() {
  renderer.setSize(innerWidth, innerHeight, false);
  camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix();
}
addEventListener("resize", resize); resize();

let tracker = null, data = null, lastVideoTime = -1, showPip = true, full = 1;
let stream = null, busy = false, near = 0, vsize = [16, 9];

async function ensureTracker() {
  if (tracker) return tracker;
  $("load").style.display = "block";
  msg("Kuzatuv modeli yuklanmoqda (taxminan 28 MB, internet kerak)...");
  const t = new Tracker();
  await t.load(p => { $("load").firstElementChild.style.width = (p * 100).toFixed(0) + "%"; });
  $("load").style.display = "none";
  return tracker = t;
}

function stopSource() {
  stream?.getTracks().forEach(t => t.stop()); stream = null;
  video.pause(); video.srcObject = null; video.removeAttribute("src"); video.load();
  data = null; lastVideoTime = -1; pip.style.display = "none";
  $("zero").disabled = true; $("learn").disabled = true; wizard++; $("cam").textContent = "Kamerani yoqish"; $("cam").classList.remove("on");
}

async function start(kind, file) {
  if (busy) return; busy = true;
  stopSource();
  try {
    if (kind === "cam") {
      if (!navigator.mediaDevices?.getUserMedia) throw new DOMException("yo'q", "NotAllowedError");
      msg("Kameraga ruxsat bering. Sahifa yangilansa, tugmani yana bosing.");
      stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "user", width: { ideal: 1280 }, height: { ideal: 720 } }, audio: false });
      video.srcObject = stream;
      video.play().catch(() => {});
    } else {
      video.src = URL.createObjectURL(file); video.loop = true;
    }
    await ensureTracker();
    await video.play();
    $("zero").disabled = false; $("learn").disabled = false;
    if (kind === "cam") { $("cam").textContent = "Kamerani o'chirish"; $("cam").classList.add("on"); }
    msg(kind === "cam" ? "Jonli. Butun tanangiz ko'rinsa, oyoqlar ham ishlaydi." : "Videodagi harakat robotga o'tyapti.");
  } catch (e) {
    console.error(e); stopSource(); $("load").style.display = "none";
    msg(e.name === "NotAllowedError" ? "Kamera bu yerda ochilmadi. Brauzerda ruxsatni tekshiring, yoki video tanlang."
      : e.name === "NotFoundError" ? "Kamera topilmadi. Video tanlab ko'ring."
      : "Ishga tushmadi: " + (e.message || e));
  }
  busy = false;
}
$("cam").onclick = () => stream ? (stopSource(), msg("Kamera o'chdi.")) : start("cam");
$("file").onchange = e => { const f = e.target.files[0]; if (f) start("file", f); e.target.value = ""; };
$("zero").onclick = () => { robot.calibrate(); msg("Hozirgi holat nol qilib olindi."); };
$("peek").onclick = () => { showPip = !showPip; if (!showPip) pip.style.display = "none"; };

/* yuzni o'rgatish */
let wizard = 0, audio = null;
const wait = ms => new Promise(r => setTimeout(r, ms));
function beep(f = 880) {
  if (!audio) return;
  const o = audio.createOscillator(), g = audio.createGain();
  o.frequency.value = f; g.gain.value = .15; o.connect(g); g.connect(audio.destination); o.start(); o.stop(audio.currentTime + .18);
}
$("learn").onclick = async () => {
  try { audio ||= new (window.AudioContext || window.webkitAudioContext)(); audio.resume(); } catch {}
  const me = ++wizard, got = {}, big = $("big");
  $("learn").disabled = true;
  for (const [i, [key, text]] of STEPS.entries()) {
    big.style.display = "block";
    for (let c = 3; c > 0; c--) { big.textContent = `${i + 1}/${STEPS.length}. ${text}... ${c}`; await wait(800); if (me !== wizard) return (big.style.display = "none"); }
    beep(600);
    const list = [];
    for (let t = 0; t < 30 && list.length < 14; t++) { await wait(100); if (me !== wizard) return (big.style.display = "none"); if (data?.face && robot.last) list.push({ ...robot.last }); }
    beep(1000);
    if (list.length < 3) { big.textContent = "Yuz ko'rinmadi. Qaytadan bosing."; await wait(2500); big.style.display = "none"; $("learn").disabled = false; return; }
    got[key] = medianOf(list);
    if (key === "neutral") { robot.face.neutral = { ...got[key] }; robot.calibrate(); }
  }
  robot.face.learn(got);
  big.textContent = "Tayyor! Yuzingiz eslab qolindi."; await wait(2000); big.style.display = "none";
  $("learn").disabled = false;
};

/* yozib olish */
let recorder = null, chunks = [], blob = null, downloads = null;
window.claude?.use?.("downloads").then(d => { downloads = d; }).catch(() => {});
if (canvas.captureStream && window.MediaRecorder) $("rec").disabled = false;
$("rec").onclick = () => {
  if (recorder) { recorder.stop(); return; }
  const type = ["video/mp4", "video/webm;codecs=vp9", "video/webm"].find(t => MediaRecorder.isTypeSupported(t));
  chunks = [];
  recorder = new MediaRecorder(canvas.captureStream(30), { mimeType: type, videoBitsPerSecond: 8e6 });
  recorder.ondataavailable = e => e.data.size && chunks.push(e.data);
  recorder.onstop = () => {
    blob = new Blob(chunks, { type }); recorder = null;
    $("rec").textContent = "Yozib olish"; $("rec").classList.remove("on"); $("save").hidden = false;
    msg("Yozildi (" + (blob.size / 1e6).toFixed(1) + " MB).");
  };
  recorder.start(500);
  $("rec").textContent = "To'xtatish"; $("rec").classList.add("on"); $("save").hidden = true;
};
$("save").onclick = async () => {
  const name = "robot." + (blob.type.includes("mp4") ? "mp4" : "webm");
  try {
    if (downloads) await downloads.save({ filename: name, data: blob });
    else { const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name; a.click(); }
    msg("Saqlandi.");
  } catch (e) { msg("Saqlab bo'lmadi: " + (e.message || e.code || e)); }
};

// yozilgan video: oldin ag'darib olamiz, shunda robot videodagidek (ko'zgusiz) takrorlaydi
const flip = document.createElement("canvas");
function source() {
  if (stream) return video;
  const w = video.videoWidth, h = video.videoHeight;
  if (flip.width !== w || flip.height !== h) { flip.width = w; flip.height = h; }
  const g = flip.getContext("2d"); g.setTransform(-1, 0, 0, 1, w, 0); g.drawImage(video, 0, 0);
  return flip;
}

let prev = performance.now();
renderer.setAnimationLoop(now => {
  const dt = Math.min((now - prev) / 1000, .1); prev = now;
  if (tracker && (stream || video.src) && video.readyState >= 2 && video.currentTime !== lastVideoTime) {
    lastVideoTime = video.currentTime;
    const src = source();
    data = tracker.detect(src, now);
    if (showPip) { pip.style.display = "block"; drawOverlay(pip, src, data, true); }
  }
  robot.update(data, dt, now / 1000, video.videoWidth, video.videoHeight);
  // yuz yaqin va qo'llar ko'rinmasa: robotning yuziga yaqinlashamiz
  const F = data?.face;
  const close = F && !data.lhw && !data.rhw && !robot.legsSeen && Math.abs(F[454].x - F[234].x) * video.videoWidth > .3 * Math.min(video.videoWidth, video.videoHeight);
  near += ((close ? 1 : 0) - near) * Math.min(1, dt * 2.5);
  full += ((robot.legsSeen || !data ? 1 : 0) - full) * Math.min(1, dt * 2);
  const tall = Math.max(1, .95 / camera.aspect);
  const y = THREE.MathUtils.lerp(1.62, 1.2, full), d = THREE.MathUtils.lerp(4.8, 6.1, full) * tall;
  const lift = camera.aspect < 1 ? .1 + .25 * full : 0;     // telefonda tugmalar oyoqni to'smasin
  const p = robot.root.position, L = THREE.MathUtils.lerp;
  camera.position.set(L(0, p.x, near), L(y + .12 - lift, 1.82, near), L(d, p.z + 2.9 * tall, near));
  camera.lookAt(L(0, p.x, near), L(y - .08 - lift, 1.66, near), L(0, p.z, near));
  renderer.render(scene, camera);
});
window.__robot = { robot, get data() { return data; }, ready: true };
