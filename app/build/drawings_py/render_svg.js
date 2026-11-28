// node app/build/drawings_py/render_svg.js <dir>: turns every .svg in the folder into a .png beside it (800x600)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 800, height: 600 } }); const d = process.argv[2];
  for (const f of fs.readdirSync(d).filter((x) => x.endsWith('.svg'))) { await p.goto('file://' + path.resolve(d, f)); await p.screenshot({ path: path.resolve(d, f.replace('.svg', '.png')) }); }
  await b.close(); })();
