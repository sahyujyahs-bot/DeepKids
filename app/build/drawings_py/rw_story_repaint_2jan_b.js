// Takes each painted page of rw_story_repaint_2jan_b.py as a picture: node rw_story_repaint_2jan_b.js <out dir>
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const dir = require('path').resolve(process.argv[2]) + '/';
(async () => {
  const b = await chromium.launch();
  for (const n of ['bag', 't0', 't3', 'b2', 'b3', 'b4']) {
    const p = await b.newPage({ viewport: { width: n[0] === 't' ? 694 : 521, height: n[0] === 't' ? 521 : 391 }, deviceScaleFactor: 2 });
    await p.goto('file://' + dir + n + '.html');
    await p.waitForTimeout(300);
    await p.screenshot({ path: dir + 'new_' + n + '.png' });
  }
  await b.close();
})();
