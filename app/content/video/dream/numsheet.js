const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const out = process.argv[2] || '.';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1620, height: 1020 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  for (const n of [1, 2, 3]) { await p.goto('file://' + path.resolve(__dirname, 'numsheet.html') + '?p=' + n); await p.waitForTimeout(200); await p.screenshot({ path: path.join(out, `nums-${n}.png`) }); }
  await b.close();
})();
