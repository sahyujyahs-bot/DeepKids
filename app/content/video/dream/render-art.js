// node render-test.js <outdir> : 75 frames (15 drawings a second for 5 s), 3 pages in parallel
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const N = Math.round(parseFloat(process.argv[3] || '5') * 15), W = 3;
  await Promise.all([...Array(W).keys()].map(async (w) => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    p.on('pageerror', (e) => console.log('ERR', e.message));
    await p.goto('file://' + path.resolve(__dirname, 'art-reel.html'));
    for (let i = w; i < N; i += W) { await p.evaluate((t) => window.frame(t), i / 15 + parseFloat(process.argv[4] || '0')); await p.screenshot({ path: path.join(out, String(i).padStart(3, '0') + '.jpg'), type: 'jpeg', quality: 90 }); }
  }));
  await b.close();
})();
