// node capture.js <chiqish papkasi> story|video   (o'yinning o'z grafikasini yozib oladi)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const out = process.argv[2], mode = process.argv[3], root = __dirname;
const T = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]); if (p === '/') p = '/index.html';
  const f = p === '/three.module.js' ? path.join(root, 'node_modules/three/build/three.module.js') : path.join(root, p);
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
});
const SHOTS = {
  '2_boshlash': { t: 2.1, me: { s: 22.6, lat: 0, speed: 0 }, soldiers: [] },
  '3_yol': { t: 3.4, me: { s: 27.6, lat: -.4, yaw: .3, speed: 3, dist: 5.2 } },
  '4_askarlar': { t: 4.2, me: { s: 28.8, lat: -1.3, yaw: -.08, speed: 2, dist: 8 }, soldiers: [{ s: 31.1, lat: -1.5 }, { s: 32.2, lat: -2.5 }, { s: 32.8, lat: -.6 }], warn: true },
  '5_devor': { t: 5.0, me: { s: 28.2, lat: -.8, th: 1.25, speed: 3, dist: 9 }, soldiers: [{ s: 30.4, lat: -1.6 }, { s: 31.7, lat: -2.7 }, { s: 32.3, lat: -.6 }] },
  '6_malika': { t: 6.2, me: { s: 30.9, lat: .1, yaw: .72, speed: 0 }, act: true },
};
srv.listen(0, async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await b.newPage({ viewport: { width: 720, height: 1280 } });
  pg.on('console', m => console.log('page:', m.text())); pg.on('pageerror', e => console.log('XATO:', e.message));
  await pg.goto(`http://127.0.0.1:${srv.address().port}/?capture`); await pg.waitForFunction('window.ready', null, { timeout: 600000 });
  let t0 = Date.now();
  if (mode === 'log') {
    const log = await pg.evaluate(() => { window.NODRAW = true; scene3.reset(); return Array.from({ length: 165 }, (_, i) => scene3.frame(i / 30, 1 / 30)); });
    fs.writeFileSync(`${out}/log.json`, JSON.stringify(log));
  } else if (mode === 'story') {
    await pg.evaluate(() => scene3.menu()); await pg.screenshot({ path: `${out}/1_menyu.png` });
    for (const [n, o] of Object.entries(SHOTS)) { await pg.evaluate(o => scene3.shot(o), o); await pg.screenshot({ path: `${out}/${n}.png` }); console.log(n, (Date.now() - t0) / 1000); }
  } else {
    await pg.evaluate(() => scene3.reset());
    const log = [];                                    // 5,5 s, 30 kadr/s
    for (let i = 0; i < 165; i++) {
      const r = await pg.evaluate(i => scene3.frame(i / 30, 1 / 30), i); await pg.screenshot({ path: `${out}/f${String(i).padStart(4, '0')}.jpg`, quality: 94 });
      log.push(r); if (i % 15 === 0) console.log(i, JSON.stringify(r), (Date.now() - t0) / 1000);
    }
  }
  await b.close(); srv.close();
});
