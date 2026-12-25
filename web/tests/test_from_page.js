// A link into the app (/?unit=<id>, or /?open=<key> for a stream, a why question and the rest) opens that very thing: after Google
// sign-in and set-up for a new family, and at once for a family that has the app.   python3 web/build_web.py && node web/tests/test_from_page.js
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
  // signed out until the test says so, as before and after the trip to Google
  await ctx.addInitScript(`if (localStorage.getItem('t-in')) { ${FAKE}\n; window.DK_TEST.ai = 'plus' }`);
  const p = await ctx.newPage(); p.setDefaultTimeout(8000); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8789/learn/' + UNIT.toLowerCase().replace(/\./g, '-') + '/'); await p.waitForTimeout(500);
  const href = await p.getAttribute('.cta a.btn', 'href');
  check('the lesson page links into the app with its unit: ' + href, href === '/?unit=' + UNIT);
  check('the preview names what is inside the app', (await p.$$('.inside li')).length > 5);
  await p.goto('http://localhost:8789' + href); await p.waitForTimeout(1500);
  check('the address is tidied and the unit is kept', (await p.evaluate(() => location.search)) === '' && (await p.evaluate(() => localStorage.getItem('dk-from-unit'))) === UNIT);
  check('signed out, the sign-in page shows', await p.evaluate(() => !window.DK_PLATFORM && !!document.querySelector('.dkgo')));
  await p.evaluate(() => localStorage.setItem('t-in', '1'));
  await p.goto('http://localhost:8789/'); await p.waitForTimeout(1500); // back from Google: the address has nothing of the link
  await p.getByRole('button', { name: 'No thanks' }).click(); // the cookie notice covers the set-up button until it is answered
  await p.fill('#obName', 'Liri'); await p.click('[data-age="8"]'); await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) { await p.evaluate(() => { for (let j = 0; j < 12; j++) { const c = [...document.querySelectorAll('[data-oblvl$=":3"]')].find(x => x.getAttribute('aria-pressed') !== 'true'); if (!c) break; c.click() } }); const n = await p.$('[data-ob="next"]'); if (!n) break; await n.click().catch(() => {}); await p.waitForTimeout(200) }
  await p.waitForTimeout(1500);
  if (process.env.SHOT) await p.screenshot({ path: process.env.SHOT });
  check('set-up done, that unit is open', await p.evaluate(u => S.setup && FXU?.id === u && document.getElementById('fxDlg').open && !document.getElementById('guide'), UNIT));
  await p.goBack(); await p.waitForTimeout(600);
  check('Back leads to Today', await p.evaluate(() => !document.getElementById('fxDlg').open && tab === 'today' && !isPage()));
  await p.waitForTimeout(600);
  check('and there the walkthrough of Today starts', await p.evaluate(() => ui.guide?.key === 'today' && ui.guide.i === 0));
  await p.reload(); await p.waitForTimeout(1500);
  check('and it does not open again', await p.evaluate(() => S.setup && !document.getElementById('fxDlg')?.open && localStorage.getItem('dk-from-unit') === null));
  const LINKS = { '/?unit=sci.light.light-sources.L1': () => FXU?.id === 'sci.light.light-sources.L1' && document.getElementById('fxDlg').open,
    '/?open=make:tangram': () => ui.strmOpen === 'tangram' && !!document.querySelector('[data-act="share"][data-k="make:tangram"]') && document.body.innerText.includes('Step 2 of'),
    '/?open=why:1': () => ui.sheet?.mode === 'why' && document.body.innerText.includes('Why do we have to breathe?'),
    '/?open=stream:origami': () => tab === 'stream' && ui.strm === 'origami', '/?open=lens:cricket': () => ui.sheet?.mode === 'lens' && ui.sheet.k === 'cricket',
    '/?open=paper:aditya-l1-solar-flare': () => ui.sheet?.mode === 'paper', '/?open=triv:space': () => ui.triv?.k === 'space' };
  await p.goto('http://localhost:8789/?open=why:1'); await p.waitForTimeout(1500);
  check('the walkthrough does not cover a page a link opened', await p.evaluate(() => isPage() && !ui.guide && !S.guide?.seen?.today));
  await p.evaluate(() => { S.guide = { on: false }; save() });
  for (const [link, shown] of Object.entries(LINKS)) {
    await p.goto('http://localhost:8789' + link); await p.waitForTimeout(1800);
    check(link + ' opens at once', (await p.evaluate(shown)) && (await p.evaluate(() => location.search)) === '');
  }
  check('no page errors ' + errs.slice(0, 2).join(' | '), !errs.length);
  console.log(bad ? `from-page: ${bad} problem(s)` : `from-page: all ${ok} ok`); await b.close(); server.close(); process.exit(bad ? 1 : 0);
})();
