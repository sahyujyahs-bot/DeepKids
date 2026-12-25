// Membership and AI credits on the website: a free week, the plans page when it ends, AI locked without credits, Razorpay
// checkout (stubbed), the top-up opening by itself when credits run out, and the app never locked out by a failed status call.
//   python3 web/build_web.py && node web/tests/test_plus.js
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const PUB = path.join(__dirname, '..', 'public'), FAKE = fs.readFileSync(path.join(__dirname, 'fake_supabase.js'), 'utf8');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.webmanifest': 'application/manifest+json', '.png': 'image/png', '.svg': 'image/svg+xml' };
const server = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split('?')[0]); if (p === '/') p = '/index.html'; const f = path.join(PUB, p);
  if (!f.startsWith(PUB) || !fs.existsSync(f)) { res.writeHead(404); return res.end('nf') } res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res) });
const FAKE_RZP = `window.Razorpay=function(o){this.open=()=>{window.__rzp=o;setTimeout(()=>o.handler(o.subscription_id?{razorpay_subscription_id:o.subscription_id,razorpay_payment_id:"pay_test1",razorpay_signature:"sig"}:{razorpay_order_id:o.order_id,razorpay_payment_id:"pay_test1",razorpay_signature:"sig"}),200)};this.on=()=>{}};`;
const NOW = '2026-10-26T10:00:00';
const PRICES = [{ months: 1, inr: 199 }, { months: 12, inr: 1999 }], PACKS = [{ credits: 100, inr: 99 }, { credits: 300, inr: 249 }];
let ok = 0, bad = 0; const check = (n, v) => { v ? ok++ : bad++; console.log((v ? 'ok   ' : 'FAIL ') + n) };
// one family on a stand-in server; the same rules as the real functions: the order is priced by the server, a paid order gives its credits once
async function family({ trial = '2026-11-02T10:00:00Z', until = null, credits = 0, statusFails = false, initialSub = null, closed = false } = {}, run) {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 400, height: 860 } });
  await ctx.clock.install({ time: new Date(NOW) }); await ctx.addInitScript(FAKE); await ctx.addInitScript(() => { window.DK_TEST.ai = 'plus' });
  const st = { trial, until, credits, closed, orders: [], claude: [], sub: initialSub, history: [] };
  const live = () => st.sub && ['active', 'authenticated'].includes(st.sub.status);
  await ctx.route('**/functions/v1/plus', async route => { const body = JSON.parse(route.request().postData()); let j = {};
    if (body.action === 'status') { if (statusFails) return route.fulfill({ status: 500, body: '{}' }); j = { valid_until: st.until, trial_ends: st.trial, credits: st.credits, prices: PRICES, packs: PACKS, payments: !st.closed, subscription: st.sub, history: st.history } }
    if (body.action === 'order') { const item = PACKS.find(p => p.credits === body.credits); st.orders.push({ kind: 'ai', item }); j = { key_id: 'rzp_test_x', order_id: 'order_' + st.orders.length, amount: item.inr * 100, currency: 'INR', what: item.credits + ' AI credits', email: 'parent@example.in', name: 'P' } }
    if (body.action === 'verify') { const o = st.orders[st.orders.length - 1]; st.credits += o.item.credits; st.history.unshift({ paid_at: '2026-10-26T10:00:00Z', amount: o.item.inr * 100, kind: 'ai', credits: o.item.credits }); j = { valid_until: st.until, trial_ends: st.trial, credits: st.credits } }
    if (body.action === 'subscribe') { const item = PRICES.find(p => p.months === body.months); st.orders.push({ kind: 'member', item }); j = { key_id: 'rzp_test_x', subscription_id: 'sub_1', what: 'DeepKids membership', email: 'parent@example.in', name: 'P' } }
    if (body.action === 'switch') { const item = PRICES.find(p => p.months === body.months); st.orders.push({ kind: 'member', item, switched: true }); j = { key_id: 'rzp_test_x', subscription_id: 'sub_2', what: 'DeepKids membership', email: 'parent@example.in', name: 'P' } }
    if (body.action === 'subscribe_verify') { const o = st.orders[st.orders.length - 1], inTrial = new Date(st.trial) > new Date(NOW);
      if (o.switched) st.sub = { status: 'authenticated', months: o.item.months, inr: o.item.inr, current_end: st.sub.current_end, cancel_at_period_end: false };   // the new plan waits for the day the old one ends
      else { st.sub = { status: inTrial ? 'authenticated' : 'active', months: o.item.months, inr: o.item.inr, current_end: inTrial ? null : '2026-11-26T10:00:00Z', cancel_at_period_end: false }; if (!inTrial) st.until = '2026-11-28T10:00:00Z' }
      j = { valid_until: st.until, trial_ends: st.trial, credits: st.credits } }
    if (body.action === 'cancel') { if (st.sub.status === 'active') st.sub.cancel_at_period_end = true; else st.sub.status = 'cancelled'; j = { ok: true } }
    route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(j) }) });
  await ctx.route('**/functions/v1/claude', async route => { const body = JSON.parse(route.request().postData()); st.claude.push(body.input);
    if (st.credits < 1) return route.fulfill({ status: 402, contentType: 'application/json', body: JSON.stringify({ code: 'needs_plan', message: 'AI needs credits.' }) });
    st.credits--; const json = { items: [{ type: 'class', title: 'Swimming', who: 'kid', days: [2, 4], start: '17:00', end: '18:00' }], questions: [] };
    route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ text: JSON.stringify(json), json, credits: st.credits }) }) });
  await ctx.route('https://checkout.razorpay.com/**', route => route.fulfill({ status: 200, contentType: 'text/javascript', body: FAKE_RZP }));
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8788/'); await p.waitForTimeout(1500);
  await run(p, st); check('no page errors ' + errs.slice(0, 2).join(' | '), !errs.length); await b.close();
}
async function setup(p) {
  await p.fill('#obName', 'Liri'); await p.click('[data-age="8"]'); await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) { await p.evaluate(() => { for (let i = 0; i < 12; i++) { const c = [...document.querySelectorAll('[data-oblvl$=":3"]')].find(x => x.getAttribute('aria-pressed') !== 'true'); if (!c) break; c.click() } }); const n = await p.$('[data-ob="next"]'); if (!n) break; await n.click(); await p.waitForTimeout(150) }
  await p.evaluate(() => { S.guide = { on: false }; ui.guide = null; document.getElementById('guide')?.remove() });
}
(async () => {
  await new Promise(r => server.listen(8788, r));
  console.log('A. in the free week: the whole app, no AI');
  await family({}, async (p, st) => { await setup(p);
    check('the app opens (no plans page)', await p.evaluate(() => typeof S !== 'undefined'));
    check('AI is locked without credits', await p.evaluate(() => SAMPLE === null && !fxAIOn()));
    await p.evaluate(() => openSheet({ mode: 'settings' })); await p.waitForTimeout(300);
    check('Settings says how many days of the free week are left', /Free week: 7 days left/.test(await p.evaluate(() => document.body.textContent)));
    check('the old testing unlock is gone', !(await p.$('[data-fxai]')));
    const lock = await p.$('[data-act="plus"]');
    check('Settings has the AI top-up button', !!lock);
    await lock.evaluate(x => x.click()); await p.waitForTimeout(300);
    check('the sheet is about AI credits', /AI credits/.test(await p.evaluate(() => document.querySelector('dialog[open]')?.innerText || '')));
    await p.click('[data-act="plusgo"]'); await p.waitForTimeout(400);
    const opts = await p.$$eval('.dkpay button', x => x.map(e => e.textContent));
    check('the packs and their prices are shown before paying: ' + opts.join(' / '), opts.some(o => /100 AI credits.*₹99/.test(o)) && opts.some(o => /300 AI credits.*₹249/.test(o)));
    await p.click('.dkpay button[data-i="0"]'); await p.waitForTimeout(2500);
    check('the order was for the pack, priced by the server', st.orders.length === 1 && st.orders[0].kind === 'ai' && st.orders[0].item.credits === 100);
    check('credits are on and AI is unlocked', await p.evaluate(() => !!SAMPLE && fxAIOn()));
    check('Settings now shows the credits left', /100 AI credits left/.test(await p.evaluate(() => { openSheet({ mode: 'settings' }); return document.body.textContent })));
    // credits run out while using it: the top-up opens by itself
    st.credits = 0; await p.evaluate(() => { SAMPLE.json('hello', {}).catch(() => {}) }); await p.waitForTimeout(800);
    await p.click('.dk-ai-go').catch(() => {}); await p.waitForTimeout(800);
    check('running out of credits opens the top-up', /AI credits/.test(await p.evaluate(() => document.querySelector('dialog[open]')?.innerText || '')));
  });
  console.log('A2. plan and subscription, in the free week');
  await family({}, async (p, st) => { await setup(p);
    p.on('dialog', d => d.accept());
    await p.evaluate(() => openSheet({ mode: 'settings' })); await p.waitForTimeout(300);
    check('Settings starts with the plan: free week, 7 days left', /Plan and subscription[\s\S]{0,60}Free week: 7 days left/.test(await p.evaluate(() => document.querySelector('dialog[open]').textContent)));
    await p.evaluate(() => document.querySelector('[data-act="billing"]').click()); await p.waitForTimeout(300);
    const t = await p.evaluate(() => document.querySelector('dialog[open]').textContent);
    check('the page lists the plans with prices', /Monthly[\s\S]*₹199/.test(t) && /Yearly[\s\S]*₹1,999/.test(t) && /renews by itself|renew/i.test(t));
    check('the page says ₹5 now sets up auto-pay (refunded) and the full price comes when the free week ends', /₹5 now sets up auto-pay and is refunded[\s\S]*full price is charged on[\s\S]*when your free time ends/.test(t));
    await p.evaluate(() => document.querySelector('[data-act="subscribe"][data-m="1"]').click()); await p.waitForTimeout(2500);
    check('subscribing in the free week made a monthly subscription', st.orders.at(-1)?.kind === 'member' && st.orders.at(-1).item.months === 1 && st.sub?.status === 'authenticated');
    await p.evaluate(() => openSheet({ mode: 'billing' })); await p.waitForTimeout(400);
    const t2 = await p.evaluate(() => document.querySelector('dialog[open]').textContent);
    check('the page says the free week ends and then ₹199 starts', /Free week ends[\s\S]*then ₹199 starts/.test(t2) && /Cancel subscription/.test(t2));
    check('a monthly subscriber can switch to yearly, and is told what happens', /Yearly[\s\S]*₹1,999[\s\S]*Switch to yearly/.test(t2) && /Nothing extra is charged today[\s\S]*₹5, refunded[\s\S]*new plan starts on[\s\S]*when your free week ends/.test(t2));
    await p.evaluate(() => document.querySelector('[data-act="switchplan"][data-m="12"]').click()); await p.waitForTimeout(2500);
    check('switching asked for the yearly plan and the family is now on it', st.orders.at(-1)?.switched === true && st.sub?.months === 12 && st.sub.status === 'authenticated');
    await p.evaluate(() => openSheet({ mode: 'billing' })); await p.waitForTimeout(400);
    const t3 = await p.evaluate(() => document.querySelector('dialog[open]').textContent);
    check('the page now says the free week ends and then ₹1,999 starts, with nothing more to switch to', /Free week ends[\s\S]*then ₹1,999 starts/.test(t3) && !/Switch to/.test(t3));
    await p.evaluate(() => document.querySelector('[data-act="cancelsub"]').click()); await p.waitForTimeout(800);
    check('cancelling in the free week stops it: nothing is charged', st.sub.status === 'cancelled');
    await p.evaluate(() => openSheet({ mode: 'billing' })); await p.waitForTimeout(400);
    check('the plans come back after cancelling', /Subscribe/.test(await p.evaluate(() => document.querySelector('dialog[open]').textContent)));
  });
  console.log('A3. a paying member: renewal date, cancelling at the period end, payments');
  await family({ trial: '2026-10-25T10:00:00Z', until: '2026-11-28T10:00:00Z', initialSub: { status: 'active', months: 1, inr: 199, current_end: '2026-11-26T10:00:00Z', cancel_at_period_end: false } }, async (p, st) => { await setup(p);
    p.on('dialog', d => d.accept()); st.history.push({ paid_at: '2026-10-26T10:00:00Z', amount: 19900, kind: 'member', months: 1 });
    await p.evaluate(async () => { await DK_PLATFORM.refreshPlus(); openSheet({ mode: 'billing' }) }); await p.waitForTimeout(400);
    const t = await p.evaluate(() => document.querySelector('dialog[open]').textContent);
    check('it renews on a date, at ₹199 a month', /Renews[\s\S]*₹199 a month/.test(t));
    check('the payment is listed', /Monthly membership[\s\S]*₹199/.test(t));
    check('it offers the yearly plan and says it starts the day this month ends', /Switch to yearly/.test(t) && /new plan starts on[\s\S]*when your current period ends/.test(t) && !/₹5 now sets up/.test(t));
    await p.evaluate(() => document.querySelector('[data-act="switchplan"][data-m="12"]').click()); await p.waitForTimeout(2500);
    await p.evaluate(() => openSheet({ mode: 'billing' })); await p.waitForTimeout(400);
    const ty = await p.evaluate(() => document.querySelector('dialog[open]').textContent);
    check('after switching, the page shows the yearly plan starting on the renewal date, and no second switch', st.sub.months === 12 && /Yearly starts[\s\S]*₹1,999 a year/.test(ty) && !/Switch to/.test(ty));
    st.sub = { status: 'active', months: 1, inr: 199, current_end: '2026-11-26T10:00:00Z', cancel_at_period_end: false };
    await p.evaluate(async () => { await DK_PLATFORM.refreshPlus(); openSheet({ mode: 'billing' }) }); await p.waitForTimeout(400);
    await p.evaluate(() => document.querySelector('[data-act="cancelsub"]').click()); await p.waitForTimeout(800);
    check('cancelling an active subscription keeps access to the period end', st.sub.cancel_at_period_end === true && /Ends[\s\S]*You keep everything until then/.test(await p.evaluate(() => document.querySelector('dialog[open]').textContent)));
  });
  console.log('A4. a yearly member, or one whose plan is ending, has nothing to switch to');
  await family({ trial: '2026-10-25T10:00:00Z', until: '2027-10-28T10:00:00Z', initialSub: { status: 'active', months: 12, inr: 1999, current_end: '2027-10-26T10:00:00Z', cancel_at_period_end: false } }, async (p) => { await setup(p);
    await p.evaluate(async () => { await DK_PLATFORM.refreshPlus(); openSheet({ mode: 'billing' }) }); await p.waitForTimeout(400);
    check('a yearly member sees no switch', !/Switch to/.test(await p.evaluate(() => document.querySelector('dialog[open]').textContent))) });
  await family({ trial: '2026-10-25T10:00:00Z', until: '2026-11-28T10:00:00Z', initialSub: { status: 'active', months: 1, inr: 199, current_end: '2026-11-26T10:00:00Z', cancel_at_period_end: true } }, async (p) => { await setup(p);
    await p.evaluate(async () => { await DK_PLATFORM.refreshPlus(); openSheet({ mode: 'billing' }) }); await p.waitForTimeout(400);
    const t = await p.evaluate(() => document.querySelector('dialog[open]').textContent);
    check('a plan that is ending offers Resume, not Switch, and the ₹5 note says the full price comes on the day it ends', !/Switch to/.test(t) && /Resume/.test(t) && /₹5 now sets up auto-pay[\s\S]*full price is charged on/.test(t)) });
  console.log('B. the free week is over');
  await family({ trial: '2026-10-25T10:00:00Z' }, async (p, st) => {
    const t = await p.evaluate(() => document.body.innerText);
    check('the plans page stands in front of the app', /Your free week is over/.test(t) && /₹199/.test(t) && /₹1,999/.test(t) && !(await p.evaluate(() => typeof S !== 'undefined')));
    await p.click('.plan[data-i="0"]'); await p.waitForTimeout(3000);
    check('the subscription was for 1 month of membership', st.orders[0]?.kind === 'member' && st.orders[0].item.months === 1 && st.sub?.status === 'active' && !!st.until);
    check('after paying the app opens', await p.evaluate(() => typeof S !== 'undefined'));
  });
  console.log('C. a paid member, and a failed status call');
  await family({ trial: '2026-10-25T10:00:00Z', until: '2026-11-20T10:00:00Z' }, async (p) => { await setup(p);
    check('membership paid: the app opens, Settings says until when', await p.evaluate(() => typeof S !== 'undefined') && /Member until/.test(await p.evaluate(() => { openSheet({ mode: 'settings' }); return document.body.textContent }))) });
  await family({ statusFails: true, trial: '2026-10-25T10:00:00Z' }, async (p) => {
    check('if the status cannot be read, the app is never locked', await p.evaluate(() => typeof S !== 'undefined')) });
  console.log('C2. the free week is over, but payments are not set up yet');
  await family({ trial: '2026-10-25T10:00:00Z', closed: true }, async p => check('nobody is locked out while there is no way to pay', await p.evaluate(() => typeof S !== 'undefined' && !/free week is over/.test(document.body.innerText))));
  console.log('D. trying the app as a guest lasts 3 days');
  for (const [days, shows] of [[1, 'the app'], [4, 'the sign-in page, with no guest button']]) {
    const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 400, height: 860 } });
    await ctx.addInitScript(d => { localStorage.setItem('dk-guest', '1'); localStorage.setItem('dk-guest-since', String(Date.now() - d * 864e5)) }, days);
    const p = await ctx.newPage(); await p.goto('http://localhost:8788/'); await p.waitForTimeout(2500);
    const t = await p.evaluate(() => document.body.innerText), app = await p.evaluate(() => typeof S !== 'undefined');
    if (days === 1) check('day 2 of the try-out: the app opens', app);
    else check('after 3 days: the sign-in page, a message, no guest button', !app && /free days here are over/.test(t) && !(await p.$('#dkGuest')) && !!(await p.$('.dkgo')));
    await b.close();
  }
  { const b = await chromium.launch(), ctx = await b.newContext(), p = await ctx.newPage(); await p.goto('http://localhost:8788/'); await p.waitForTimeout(1500);
    await p.click('#dkGuest'); await p.waitForTimeout(2500);
    check('a first-time guest gets the 3 days from now', await p.evaluate(() => Math.abs(Date.now() - Number(localStorage.getItem('dk-guest-since'))) < 60000) && await p.evaluate(() => typeof S !== 'undefined')); await b.close(); }
  console.log(bad ? `plus: ${bad} problem(s)` : `plus: all ${ok} ok`); server.close(); process.exit(bad ? 1 : 0);
})();
