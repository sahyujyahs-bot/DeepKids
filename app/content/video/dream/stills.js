// node stills.js <outdir>   -> scene1.png, scene2.png (1080x1920)
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const out = process.argv[2] || '.';
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const s of ['1', '2']) {
    await p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://' + path.resolve(__dirname, 'dream.html') + '?scene=' + s + '&t=0.5');
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(out, `scene${s}.png`) });
  }
  await b.close();
})();
