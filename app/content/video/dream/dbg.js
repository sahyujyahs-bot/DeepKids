const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'reel.html'));
  for (const t of [47.9, 50.5, 53, 57, 60, 64]) { try { await p.evaluate((t) => window.frame(t), t); console.log('ok', t); } catch (e) { console.log('ERR', t, e.message.split('\n').slice(0, 6).join(' | ')); } }
  await b.close(); })();
