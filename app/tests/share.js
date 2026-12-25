/* Share: a unit, a stream, a thing to make, a lens, a why question, a paper and a trivia pack each have a Share button that
   sends their public page (the phone's share sheet, or copied); every address the app can make is a page in web/public; and
   a link into the app (dk-from-unit) opens that very thing, once. Run python3 web/build_web.py first. */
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

  // each kind: open it from a link, then press its own Share button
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
    const title = await p.evaluate((k) => {
      window.sent = null;
      localStorage.setItem("dk-from-unit", k);
      ui.sheet = null;
      ui.strm = ui.strmOpen = null;
      tab = "today";
      render();
      linkOpen();
      return keyInfo(k).title;
    }, k);
    await p.waitForTimeout(150);
    if (await p.evaluate("localStorage.getItem('dk-from-unit')")) bad.push(k + ": would open again next time");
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
  const lost = await p.evaluate(
    "localStorage.setItem('dk-from-unit', 'make:nothing'); ui.sheet = null; tab = 'today'; linkOpen(); tab + isPage()",
  );
  if (lost !== "todayfalse") bad.push("a link to a thing that does not exist opened " + lost);
  await b.close();
  console.log(bad.length ? "SHARE FAIL\n" + bad.join("\n") : `share: ok (${all.length} addresses)`);
  process.exit(bad.length ? 1 : 0);
})();
