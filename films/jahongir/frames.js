// node frames.js <ish_papkasi>: SVG -> 1080x1920 JPG (4 ta parallel oyna)
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const dir = process.argv[2];
(async () => {
  const list = fs.readdirSync(dir).filter(f => f.endsWith('.svg')).sort();
  const browser = await chromium.launch();
  await Promise.all([0, 1, 2, 3].map(async w => {
    const page = await browser.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: 1.5 });
    for (let i = w; i < list.length; i += 4) {
      const out = path.join(dir, list[i].replace('.svg', '.jpg'));
      await page.setContent(`<body style="margin:0;overflow:hidden">${fs.readFileSync(path.join(dir, list[i]), 'utf8')}</body>`);
      await page.screenshot({ path: out, type: 'jpeg', quality: 93 });
    }
  }));
  await browser.close();
})();
