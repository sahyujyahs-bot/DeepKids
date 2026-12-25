// A visitor who comes from a lesson page (/?unit=<id>, or /?open=<key> for a stream and the rest) finds that lesson on top of Today, after sign-in and set-up,
// until they open it or close the card.   python3 web/build_web.py && node web/tests/test_from_page.js
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const PUB = path.join(__dirname, '..', 'public'), FAKE = fs.readFileSync(path.join(__dirname, 'fake_supabase.js'), 'utf8');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.webp': 'image/webp', '.css': 'text/css' };
const server = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split('?')[0]); if (p === '/') p = '/index.html'; let f = path.join(PUB, p);
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!f.startsWith(PUB) || !fs.existsSync(f)) { res.writeHead(404); return res.end('nf') } res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res) });
let ok = 0, bad = 0; const check = (n, v) => { v ? ok++ : bad++; console.log((v ? 'ok   ' : 'FAIL ') + n) };
const UNIT = 'sci.gravity.falling.L1';
(async () => {
  await new Promise(r => server.listen(8789, r));
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 400, height: 860 } });
  await ctx.addInitScript(FAKE); await ctx.addInitScript(() => { window.DK_TEST.ai = 'plus' });
  const p = await ctx.newPage(); p.setDefaultTimeout(8000); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8789/learn/' + UNIT.toLowerCase().replace(/\./g, '-') + '/'); await p.waitForTimeout(500);
  const href = await p.getAttribute('.cta a.btn', 'href');
  check('the lesson page links into the app with its unit: ' + href, href === '/?unit=' + UNIT);
  check('the preview names what is inside the app', (await p.$$('.inside li')).length > 5);
  await p.goto('http://localhost:8789' + href); await p.waitForTimeout(1500);
  check('the address is tidied and the unit is kept', (await p.evaluate(() => location.search)) === '' && (await p.evaluate(() => localStorage.getItem('dk-from-unit'))) === UNIT);
  await p.getByRole('button', { name: 'No thanks' }).click(); // the cookie notice covers the set-up button until it is answered
  await p.fill('#obName', 'Liri'); await p.click('[data-age="8"]'); await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) { await p.evaluate(() => { for (let j = 0; j < 12; j++) { const c = [...document.querySelectorAll('[data-oblvl$=":3"]')].find(x => x.getAttribute('aria-pressed') !== 'true'); if (!c) break; c.click() } }); const n = await p.$('[data-ob="next"]'); if (!n) break; await n.click().catch(() => {}); await p.waitForTimeout(200) }
  await p.evaluate(() => { S.guide = { on: false }; ui.guide = null; document.getElementById('guide')?.remove(); render() }); await p.waitForTimeout(500);
  check('Today shows the lesson card on top', await p.evaluate(u => !!document.querySelector('.fxlink [data-u="' + u + '"]'), UNIT));
  await p.click('.fxlinkx'); await p.waitForTimeout(300);
  check('closing the card removes it for good', !(await p.$('.fxlink')) && (await p.evaluate(() => localStorage.getItem('dk-from-unit'))) === null);
  await p.evaluate(u => { localStorage.setItem('dk-from-unit', u); render() }, UNIT); await p.waitForTimeout(300);
  await p.click('.fxlink .fxcont'); await p.waitForTimeout(1500);
  check('tapping it opens that unit, and the card is gone', await p.evaluate(u => FXU?.id === u && localStorage.getItem('dk-from-unit') === null, UNIT));
  await p.goto('http://localhost:8789/learn/streams/origami/dog/'); await p.waitForTimeout(300);
  const open = await p.getAttribute('.cta a.btn', 'href');
  await p.goto('http://localhost:8789' + open); await p.waitForTimeout(2000);
  check('a thing to make links in too, and its address is tidied: ' + open, open === '/?open=make:dog' && (await p.evaluate(() => location.search + localStorage.getItem('dk-from-unit'))) === 'make:dog');
  await p.click('.fxlink .fxcont'); await p.waitForTimeout(1500);
  check('tapping it opens every step of it', await p.evaluate(() => document.body.innerText.includes('Fold a dog face') && !!document.querySelector('[data-act="share"][data-k="make:dog"]')));
  check('no page errors ' + errs.slice(0, 2).join(' | '), !errs.length);
  console.log(bad ? `from-page: ${bad} problem(s)` : `from-page: all ${ok} ok`); await b.close(); server.close(); process.exit(bad ? 1 : 0);
})();
