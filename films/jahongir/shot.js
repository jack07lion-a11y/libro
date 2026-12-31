// node shot.js kirish.svg chiqish.jpg : 1080x1920
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: 1.5 });
  await p.setContent(`<body style="margin:0">${fs.readFileSync(process.argv[2], 'utf8')}</body>`);
  await p.screenshot({ path: process.argv[3], type: 'jpeg', quality: 95 });
  await b.close();
})();
