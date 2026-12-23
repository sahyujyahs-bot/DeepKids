/* Every main screen at each kind of screen (small phone, phone, phone on its side, tablet, laptop, large desktop, wide monitor): nothing runs
   off the side, no button's words are cut, and the menu sits flush with all five tabs in view.
     node app/tests/sizes.js http://127.0.0.1:8765/app.html */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const SIZES = [
  [320, 568],
  [360, 740],
  [375, 667],
  [412, 915],
  [667, 375],
  [844, 390],
  [932, 430],
  [600, 960],
  [768, 1024],
  [820, 1180],
  [1024, 768],
  [1280, 720],
  [1440, 900],
  [1920, 1080],
  [2560, 1440],
];
const STATE = {
  setup: true,
  board: "combined",
  boards: [],
  child: "Lir",
  age: 8,
  subjects: ["sci"],
  levels: { sci: 3 },
  picked: { sci: 1 },
};
const faults = () => {
  const out = [],
    shown = (e) => e.getBoundingClientRect().width && getComputedStyle(e).visibility !== "hidden";
  if (document.documentElement.scrollWidth > innerWidth + 1) out.push("the page is wider than the screen");
  for (const e of document.querySelectorAll("button, .btn"))
    if (shown(e) && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX !== "visible")
      out.push("cut: " + e.innerText.trim());
  const nav = document.getElementById("nav");
  if (nav.getBoundingClientRect().bottom < innerHeight - 1) out.push("the page shows under the menu");
  for (const b of nav.querySelectorAll("button"))
    if (b.getBoundingClientRect().bottom > innerHeight) out.push("tab off the screen: " + b.innerText);
  return out;
};
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  for (const [width, height] of SIZES) {
    const p = await b.newPage({ viewport: { width, height } });
    await p.addInitScript((s) => {
      localStorage.setItem("dk-acct", "919876543210");
      localStorage.setItem("dk-state-919876543210", JSON.stringify(s));
    }, STATE);
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup");
    await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
    const found = [];
    for (const [t, seg] of await p.evaluate(() => [
      ["today"],
      ["stream"],
      ...Object.entries(SEGS).flatMap(([t, l]) => l.map((s) => [t, s[0]])),
      ...LIBT.map((l) => ["library", l[0]]),
    ])) {
      await p.evaluate(
        ([t, seg]) => {
          tab = t;
          if (seg && SEGS[t]) ui.seg = { ...ui.seg, [t]: seg };
          if (t === "library") ui.lt = seg;
          render();
        },
        [t, seg],
      );
      await p.waitForTimeout(60);
      for (const f of await p.evaluate(faults)) found.push(`${t}/${seg || ""}: ${f}`);
    }
    bad += found.length;
    console.log(`${found.length ? "FAIL" : "ok  "} ${width} x ${height}`);
    [...new Set(found)].slice(0, 8).forEach((f) => console.log("     " + f));
    await p.close();
  }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
