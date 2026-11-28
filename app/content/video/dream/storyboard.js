const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path = require('path');
(async () => { const out = process.argv[2] || '.'; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 800 } });
  for (const n of [1, 2, 3]) { await p.goto('file://' + path.resolve(__dirname, 'storyboard.html') + '?p=' + n); await p.waitForTimeout(300); await p.screenshot({ path: path.join(out, `storyboard-${n}.png`), fullPage: true }); }
  await b.close(); })();
