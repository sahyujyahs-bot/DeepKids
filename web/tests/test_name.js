// The child's name never goes to the AI, not even when the family types it.   python3 web/build_web.py && node web/tests/test_name.js
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const PUB = path.join(__dirname, '..', 'public'), FAKE = fs.readFileSync(path.join(__dirname, 'fake_supabase.js'), 'utf8');
const server = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split('?')[0]); if (p === '/') p = '/index.html'; const f = path.join(PUB, p);
  if (!f.startsWith(PUB) || !fs.existsSync(f)) { res.writeHead(404); return res.end('nf') } res.writeHead(200, { 'content-type': p.endsWith('.js') ? 'text/javascript' : 'text/html' }); fs.createReadStream(f).pipe(res) });
const U = '11111111-2222-3333-4444-555555555555', ME = `data/users/${U}/acct_g${U}`, cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' };
let bad = 0; const check = (n, v, more) => { if (!v) bad++; console.log(`name ${n}: ${v ? 'ok' : 'FAIL ' + (more || '')}`) };
(async () => {
  await new Promise(r => server.listen(8791, r));
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 400, height: 860 } }), p = await ctx.newPage(), sent = [];
  await ctx.route(u => u.hostname !== 'localhost', r => { const u = r.request().url();
    if (r.request().method() === 'OPTIONS') return r.fulfill({ status: 200, headers: cors });
    if (u.endsWith('/claude')) { sent.push(r.request().postDataJSON()); return r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: JSON.stringify({ text: '{"items":[]}', json: { items: [] }, credits: 90 }) }) }
    if (u.endsWith('/plus')) return r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: JSON.stringify({ trial_ends: new Date(Date.now() + 5 * 864e5).toISOString(), credits: 100, tutor_credits: 100, prices: [], packs: [], payments: true }) });
    return r.abort() });
  const family = { setup: true, child: 'Zoravi Nair', age: 8, board: 'combined', subjects: ['sci'], updatedAt: 1000, notes: [{ id: 'n1', text: 'Zoravi is shy with new teachers', date: '2026-10-20', keep: true }], guide: { on: false },
    events: [{ id: 'e1', title: "Zoravi's swimming", kind: 'class', who: 'kid', rep: 'weekly', days: [1], start: '16:00', end: '17:00' }] };
  await ctx.addInitScript(`if(!localStorage.getItem('fake-sb'))localStorage.setItem('fake-sb',${JSON.stringify(JSON.stringify({ docs: { [ME]: { path: ME, owner: U, data: family } }, shared: {}, files: {} }))});localStorage.setItem('dk-ai-ok-'+new Date().toISOString().slice(0,10),'1');`);
  await ctx.addInitScript(FAKE); await p.goto('http://localhost:8791/'); await p.waitForTimeout(3000);
  const has = () => sent.filter(x => /zoravi/i.test(JSON.stringify({ ...x, log: null }))).map(x => JSON.stringify(x).match(/.{40}zoravi.{20}/i)?.[0]);
  await p.evaluate(async () => {
    const say = async (t, o = {}) => { try { await SAMPLE(t, o) } catch (e) {} };
    await say('zoravi nair has chess, and ZORAVI likes maps', { context: "Zoravi's day" });
    await say([{ role: 'user', content: 'My name is Zoravi' }]);
  });
  const acts = await p.evaluate(async () => { const f = new File([new Uint8Array(4)], 'a.png', { type: 'image/png' }), out = [];
    S.inv = [{ id: 'i1', name: 'Kit' }];
    for (const [n, go] of [['box', () => invReadBox('i1', [])], ['did', () => lifeAsk({ kind: 'did', title: 'Zoravi cooked dal', text: 'with zoravi' })]]) try { await go(); out.push(n) } catch (e) { out.push(n + ' ' + e.message) } return out });
  check('everything asked was sent (' + acts + ')', sent.length >= 3, sent.length);
  check('and none of it has the name', !has().length, has().join(' | '));
  check('the words around the name stay', /the child has chess, and the child likes maps/.test(sent[0].input));
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
})();
