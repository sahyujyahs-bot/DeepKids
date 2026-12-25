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
  // a stand-in for Google's sign-in script: notes that its one-tap card was asked for
  await ctx.route('https://accounts.google.com/gsi/client', r => r.fulfill({ contentType: 'text/javascript', body: 'window.google={accounts:{id:{initialize(o){window.gAsk=o},prompt(){window.gShown=1},renderButton(d){d.innerHTML="<button>Google</button>"}}}}' }));
  const p = await ctx.newPage(); p.setDefaultTimeout(8000); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8789/learn/' + UNIT.toLowerCase().replace(/\./g, '-') + '/'); await p.waitForTimeout(500);
  const href = await p.getAttribute('.cta a.btn', 'href');
  check('the lesson page links into the app with its unit: ' + href, href === '/?unit=' + UNIT);
  check('the preview names what is inside the app', (await p.$$('.inside li')).length > 5);
  await p.goto('http://localhost:8789' + href); await p.waitForTimeout(1500);
  check('the address is tidied and the unit is kept', (await p.evaluate(() => location.search)) === '' && (await p.evaluate(() => localStorage.getItem('dk-from-unit'))) === UNIT);
  const kept = () => p.evaluate(() => Object.keys(localStorage).filter(k => /^dk-(state|acct|known)/.test(k)).join());
  const unitOn = u => p.evaluate(u => FXU?.id === u && document.getElementById('fxDlg').open, u);
  const signInPage = () => p.evaluate(() => !!document.querySelector('.dkgo') && document.body.innerText.includes('Sign in to carry on') && !!document.getElementById('dkGuest'));
  check('not signed in, that unit is open, with the bar to sign in', await unitOn(UNIT) && await p.isVisible('#fxDlg #visitBar'));
  check('their free days have started: ' + await p.innerText('#visitBar b'), (await p.innerText('#visitBar')).includes('3 free days left') && await p.evaluate(() => Date.now() - localStorage.getItem('dk-guest-since') < 60000));
  check('Google offers to sign them in with one tap, over the lesson', await p.evaluate(() => !!window.gShown && !!gAsk.client_id && !!gAsk.nonce));
  check('and none of the rest of the app', await p.evaluate(() => VISIT && document.getElementById('nav').hidden && document.getElementById('me').hidden && !document.getElementById('fxFab')));
  await p.evaluate(() => { fxGo(0, 0); save(); commit() });
  check('a part of it opens, the bar stays, and nothing is saved: ' + await kept(), await unitOn(UNIT) && !!(await p.$('#fxDlg #visitBar')) && (await kept()) === '');
  await p.reload(); await p.waitForTimeout(1500);
  check('a refresh stays on it', await unitOn(UNIT));
  await p.evaluate(() => { fxOpen('sci.light.light-sources.L1') }); await p.waitForTimeout(1500);
  check('another unit asks them to sign in', await signInPage());
  // a refresh or another link does not start the days again, and once they are over a link asks them to sign in
  const since = d => p.evaluate(d => localStorage.setItem('dk-guest-since', String(Date.now() - d * 864e5)), d);
  await since(1.5); await p.goto('http://localhost:8789/?open=make:tangram'); await p.waitForTimeout(1500);
  check('a day later another link opens, and the days go on: ' + await p.innerText('#visitBar b'), await p.evaluate(() => VISIT && ui.strmOpen === 'tangram') && (await p.innerText('#visitBar')).includes('2 free days left'));
  await p.goBack(); await p.waitForTimeout(1500);
  check('Back from it leads to the sign-in page', await signInPage());
  await p.goto('http://localhost:8789/?open=make:tangram'); await p.waitForTimeout(1500); await since(3.01);
  await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForTimeout(1500);
  check('left open past the last free day: coming back to it asks them to sign in', await p.evaluate(() => !!document.querySelector('.dkgo') && !document.getElementById('dkGuest')));
  await since(1.5); await p.evaluate(() => { localStorage.removeItem('dk-from-unit'); sessionStorage.clear(); localStorage.setItem('dk-guest', '1'); localStorage.setItem('dk-state-guest', JSON.stringify({ setup: true, child: 'Liri', board: 'combined', subjects: ['sci'], levels: { sci: 3 }, guide: { on: false } })) });
  await p.goto('http://localhost:8789/'); await p.waitForTimeout(1500);
  check('the app opened directly, not signed in: Today shows the days left', await p.evaluate(() => S.child === 'Liri' && !VISIT && document.querySelector('.signbar')?.innerText.includes('2 free days left') && !!document.querySelector('.signbar [data-act="signin"]')));
  await since(3.01); await p.goto('http://localhost:8789/'); await p.waitForTimeout(1500);
  check('opening the app itself after the free days asks them to sign in too', await p.evaluate(() => !!document.querySelector('.dkgo') && !document.getElementById('dkGuest')));
  await p.evaluate(() => { localStorage.removeItem('dk-guest'); localStorage.removeItem('dk-state-guest') });
  await since(9); await p.goto('http://localhost:8789/?open=make:tangram'); await p.waitForTimeout(1500);
  check('after the free days: the sign-in page, and the link is kept', await p.evaluate(() => !!document.querySelector('.dkgo') && document.body.innerText.includes('free days here are over') && !document.getElementById('dkGuest') && localStorage.getItem('dk-from-unit') === 'make:tangram'));
  await p.evaluate(() => ['dk-guest', 'dk-guest-since', 'dk-state-guest'].forEach(k => localStorage.removeItem(k)));
  for (const [link, inside, away] of [['/?open=stream:origami', () => ACT.strmopen({ dataset: { id: 'dog' } }), () => ACT.strmpick({ dataset: { k: 'maths' } })], ['/?open=why:1', () => render(), () => ACT.why({ dataset: { n: '2' } })]]) {
    await p.goto('http://localhost:8789' + link); await p.waitForTimeout(1500);
    await p.evaluate(inside); await p.waitForTimeout(400);
    const stays = await p.isVisible('#visitBar');
    await p.evaluate(away); await p.waitForTimeout(1500);
    check(link + ' opens too, not signed in; elsewhere asks them to sign in', stays && await signInPage());
  }
  await p.goto('http://localhost:8789' + href); await p.waitForTimeout(1500);
  await p.click('.visitx'); check('the bar can be closed', !(await p.$('#visitBar')));
  await p.reload(); await p.waitForTimeout(1500);
  await p.click('[data-act="visitgo"]'); await p.waitForTimeout(1500);
  check('its button leads to the sign-in page', await signInPage());
  await p.getByRole('button', { name: 'No thanks' }).click(); // the cookie notice, under the lesson until now, covers the set-up button until it is answered
  await p.evaluate(() => localStorage.setItem('t-in', '1'));
  await p.goto('http://localhost:8789' + href); await p.waitForTimeout(1800);
  check('signed in but not set up: a link still opens it', await p.evaluate(() => VISIT && !DK_PLATFORM.guest) && await unitOn(UNIT) && (await p.innerText('#visitBar')).includes('Start'));
  await p.evaluate(() => { save(); commit() }); await p.waitForTimeout(900);
  check('and a visit is never saved to their account', await p.evaluate(() => !Object.values(JSON.parse(localStorage.getItem('fake-sb')).docs).some(d => d.data?.setup)));
  await p.click('[data-act="visitgo"]'); await p.waitForFunction(() => typeof VISIT !== 'undefined' && !VISIT && ob);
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
  await p.waitForTimeout(1500); // the account has the family by now
  const db = await p.evaluate(() => localStorage.getItem('fake-sb')), phone = await b.newContext({ viewport: { width: 400, height: 860 } });
  await phone.addInitScript(d => { if (!localStorage.getItem('fake-sb')) localStorage.setItem('fake-sb', d) }, db);
  await phone.addInitScript(FAKE);
  const q = await phone.newPage(); await q.goto('http://localhost:8789/?open=make:tangram'); await q.waitForTimeout(2500);
  check('a family signing in on a new phone: it opens, as themselves', await q.evaluate(() => S.child === 'Liri' && !VISIT && ui.strmOpen === 'tangram' && !document.getElementById('visitBar')));
  await phone.close();
  await p.evaluate(() => { S.guide = { on: false }; save() });
  await p.evaluate(() => { Object.assign(S, { board: 'ncert', boards: ['ncert'] }); commit() });
  check('a Board family: the unit is not one of theirs', await p.evaluate(() => !dkUnitOpen('sci.light.light-sources.L1')));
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
  check('the unit they were sent stays open to a Board family, and no other', await p.evaluate(() => !!S.linked['sci.light.light-sources.L1'] && dkUnitOpen('sci.light.light-sources.L1') && Object.keys(DATA.units).some(id => !dkUnitOpen(id))));
  check('no page errors ' + errs.slice(0, 2).join(' | '), !errs.length);
  console.log(bad ? `from-page: ${bad} problem(s)` : `from-page: all ${ok} ok`); await b.close(); server.close(); process.exit(bad ? 1 : 0);
})();
