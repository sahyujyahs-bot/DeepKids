/* "Also try" links and the "From around the web" card: matched to the unit, the interests and the day, on every track. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async (state) => {
    const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
    await p.addInitScript((state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    }, state);
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
    return p;
  };
  const base = {
    setup: true,
    board: "combined",
    boards: [],
    child: "Lir",
    age: 8,
    subjects: ["sci"],
    levels: { sci: 3 },
    picked: { sci: 1 },
  };
  const parked = await (async () => {
    const p = await b.newPage();
    await p.goto(URL);
    const n = await p.evaluate("DATA.web.length");
    await p.close();
    return !n;
  })();
  if (parked) {
    await b.close();
    return console.log("web parked (off in content/web_picks.json)");
  }
  const ints = [{ id: "i1", t: "Space", date: "2026-01-01", links: [], queued: [] }];
  for (const [name, extra] of [
    ["Unschooling", { unschool: true }],
    ["DeepKids", {}],
  ]) {
    const p = await open({ ...base, ...extra, interests: ints });
    await p.evaluate("tab = 'today'; render()");
    const card = await p.evaluate("document.querySelectorAll('.wbcard').length");
    if (card !== 1) bad.push(name + ": the web card shows " + card + " times");
    await p.evaluate("window.open = (u) => (window.__opened = u)");
    await p.evaluate("document.querySelector('[data-act=webgo]').click()");
    const o = await p.evaluate("[window.__opened, Object.keys(S.wb.seen).length]");
    if (!/^https:\/\//.test(o[0] || "") || o[1] !== 1) bad.push(name + ": opening the page did not work: " + o);
    if ((await p.evaluate("document.querySelectorAll('.wbcard').length")) !== 1)
      bad.push(name + ": the card should stay on screen the day it was opened");
    await p.evaluate("document.querySelector('[data-act=webno]').click()");
    if ((await p.evaluate("S.wb.no.length")) !== 1) bad.push(name + ": Not for me was not kept");
    await p.close();
  }
  const p = await open({ ...base, interests: [] });
  await p.evaluate("fxOpen('sci.sky.moon-phases.L3')");
  await p.waitForSelector("#fxDlg[open]");
  const links = await p.$$eval("#fxDlg a[target=_blank]", (a) => a.map((x) => x.href));
  if (!links.some((h) => h.includes("spaceplace.nasa.gov"))) bad.push("a unit shows no Also try links: " + links);
  await b.close();
  console.log(bad.length ? "web FAIL\n" + bad.join("\n") : "web ok");
  process.exit(bad.length ? 1 : 0);
})();
