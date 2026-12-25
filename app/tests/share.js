/* Share: a unit, a stream, a thing to make, a lens, a why question, a paper and a trivia pack each have a Share button that
   sends their public page (the phone's share sheet, or copied); every address the app can make is a page in web/public; and
   what a visitor was reading on a public page (dk-from-unit) waits on Today and opens. Run python3 web/build_web.py first. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
const fs = require("fs"),
  path = require("path"),
  PUB = path.join(__dirname, "../../web/public");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
  await p.addInitScript(() => {
    if (sessionStorage.getItem("dk-t")) return;
    sessionStorage.setItem("dk-t", "1");
    localStorage.setItem("dk-acct", "919876543210");
    localStorage.setItem(
      "dk-state-919876543210",
      JSON.stringify({
        setup: true,
        board: "combined",
        boards: [],
        child: "Lir",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        picked: { sci: 1 },
      }),
    );
  });
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
  await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
  const id = "sci.materials.magnetic-materials.L3";
  await p.evaluate(
    `window.sent = null; navigator.share = async (d) => { window.sent = d; }; fxOpen(${JSON.stringify(id)})`,
  );
  await p.waitForSelector('#fxDlg [data-fx="share"]');
  await p.click('#fxDlg [data-fx="share"]');
  const sent = await p.evaluate("window.sent");
  const want = "/learn/" + id.toLowerCase().replace(/\./g, "-") + "/";
  if (!sent || !sent.url.endsWith(want))
    bad.push("share sent " + JSON.stringify(sent) + ", wanted a link ending " + want);
  await p.evaluate("fxExit()");
  await p.waitForFunction("!document.getElementById('fxDlg').open");

  // each kind: open it the way a visitor's card does, then press its own Share button
  const keys = await p.evaluate(() => [
    "stream:origami",
    "stream:why",
    "stream:lens",
    "stream:trivia",
    "make:" + strmAll("origami")[0].id,
    "make:" + strmAll("clay")[0].id,
    "lens:cricket",
    "why:3",
    "paper:" + rsAll()[0].id,
    "triv:space",
  ]);
  for (const k of keys) {
    await p.evaluate((k) => {
      window.sent = null;
      localStorage.setItem("dk-from-unit", k);
      ui.sheet = null;
      ui.strm = ui.strmOpen = null;
      tab = "today";
      render();
    }, k);
    const card = await p.$(".fxlink .fxcont");
    if (!card) {
      bad.push(k + ": no card on Today");
      continue;
    }
    const title = await p.evaluate("document.querySelector('.fxlink b').textContent");
    if (!(await p.evaluate("(async () => { const i = document.querySelector('.fxlink img'); await i.decode().catch(() => {}); return i.naturalWidth > 0; })()")))
      bad.push(k + ": the card's picture is missing");
    await card.click();
    await p.waitForTimeout(150);
    if (await p.evaluate("localStorage.getItem('dk-from-unit')")) bad.push(k + ": the card stays after it is opened");
    const btn = await p.$('#main [data-act="share"], main [data-act="share"]');
    if (!btn) {
      bad.push(k + ": no Share button on its screen");
      continue;
    }
    await btn.click();
    const got = await p.evaluate("window.sent");
    const to = await p.evaluate((k) => sharePath(k), k);
    if (got?.title !== title || !got.url.endsWith(to)) bad.push(k + " shared " + JSON.stringify(got) + ", wanted " + to);
  }
  // every address the app can share is a page that exists
  const all = await p.evaluate(() =>
    [
      ...Object.keys(DATA.units).map((x) => "unit|" + x),
      ...[...STREAMS.map((x) => x.k), "why", "lens", "trivia"].map((x) => "stream:" + x),
      ...strmItems().map((x) => "make:" + x.id),
      ...lensAll().map((x) => "lens:" + x.k),
      ...whyAll().map((x) => "why:" + x.n),
      ...rsAll().map((x) => "paper:" + x.id),
      ...DATA.trivia.map((x) => "triv:" + x.k),
    ].map((k) => [k, sharePath(k), !!keyInfo(k)?.title]),
  );
  all.forEach(([k, to, named]) => {
    const f = path.join(PUB, to, "index.html");
    if (!named) bad.push(k + " has no title");
    if (!fs.existsSync(f)) return bad.push(k + " has no page at " + to);
    if (/^(make|stream:(?!why|lens|trivia)|paper|triv|lens)/.test(k) && !fs.readFileSync(f, "utf8").includes(`/?open=${k}"`))
      bad.push(to + " does not open " + k);
  });
  await p.evaluate("localStorage.setItem('dk-from-unit', 'make:nothing'); ui.sheet = null; tab = 'today'; render()");
  if (await p.$(".fxlink")) bad.push("a card for a thing that does not exist");
  await b.close();
  console.log(bad.length ? "SHARE FAIL\n" + bad.join("\n") : `share: ok (${all.length} addresses)`);
  process.exit(bad.length ? 1 : 0);
})();
