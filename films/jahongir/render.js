// SVG kadrlarni PNG va bitta umumiy varaqqa aylantiradi
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const dir = path.join(__dirname, 'storyboard');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 720, height: 1280 } });
  const svgs = [];
  for (let i = 1; i <= 8; i++) {
    const svg = fs.readFileSync(path.join(dir, `${i}.svg`), 'utf8');
    svgs.push(svg);
    await page.setContent(`<body style="margin:0">${svg}</body>`);
    await page.screenshot({ path: path.join(dir, `${i}.png`) });
  }
  const imgs = svgs.map(s => `<img width=540 height=960 src="data:image/svg+xml;base64,${Buffer.from(s).toString('base64')}">`).join('');
  await page.setViewportSize({ width: 2220, height: 1950 });
  await page.setContent(`<body style="margin:0;padding:10px;background:#111;display:grid;grid-template-columns:repeat(4,540px);gap:13px">${imgs}</body>`);
  await page.screenshot({ path: path.join(dir, 'storibord.jpg'), quality: 90, type: 'jpeg' });
  await browser.close();
})();
