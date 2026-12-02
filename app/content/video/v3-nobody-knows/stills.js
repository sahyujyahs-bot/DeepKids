// Renders chosen moments as PNG stills (the storyboard). Usage: node stills.js outdir T1 T2 ...
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const dir = __dirname, out = process.argv[2], times = process.argv.slice(3).map(Number);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = path.join(dir, q.url.split('?')[0] === '/' ? 'index.html' : q.url.split('?')[0]); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); });
(async () => {
  await new Promise((r) => srv.listen(0, r)); const port = srv.address().port; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', (m) => console.log('console:', m.text())); p.on('pageerror', (e) => console.log('PAGEERR', e.message));
  await p.goto(`http://localhost:${port}/`); await p.evaluate(() => window.ready);
  for (const T of times) { await p.evaluate((t) => window.renderAt(t), T); await p.screenshot({ path: path.join(out, `t${String(T).padStart(5, '0')}.png`) }); console.log('shot', T); }
  await b.close(); srv.close();
})();
