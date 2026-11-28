// node sheets.js <outdir> -> sheet-mom.png, sheet-girl.png, sheet-props.png
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const out = process.argv[2] || '.';
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1200 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  for (const s of ['mom', 'girl', 'props']) {
    await p.goto('file://' + path.resolve(__dirname, 'sheets.html') + '?sheet=' + s);
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(out, `sheet-${s}.png`) });
  }
  await b.close();
})();
