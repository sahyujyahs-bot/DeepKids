// Steps the animation to exact times and saves every frame. Usage: node render.js outdir fps seconds workers
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const dir = __dirname, out = process.argv[2], fps = +process.argv[3] || 30, secs = +process.argv[4] || 54.7, workers = +process.argv[5] || 3;
const types = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = path.join(dir, q.url === '/' ? 'index.html' : q.url.split('?')[0]); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); });
(async () => {
  await new Promise((r) => srv.listen(0, r)); const port = srv.address().port; fs.mkdirSync(out, { recursive: true });
  const total = Math.round(secs * fps); let next = 0, done = 0;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const work = async () => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await p.goto(`http://localhost:${port}/`); await p.evaluate(() => window.ready);
    for (;;) { const i = next++; if (i >= total) break; await p.evaluate((t) => window.renderAt(t), i / fps); await p.screenshot({ path: path.join(out, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 93 }); if (++done % 60 === 0) console.log(done + '/' + total); }
  };
  await Promise.all(Array.from({ length: workers }, work)); await b.close(); srv.close(); console.log('DONE');
})();
