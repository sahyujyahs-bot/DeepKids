// Records the "Streams" reel (portrait 1080x1920, about 30 seconds, no sound): how many projects there are,
// a fast run across subjects (each with the idea it teaches), five levels in one stream, and what each ends with.
//   node make_streams.js <folder holding app.html, units, media> <output folder>
// The folder is served on :8777 by the caller. Output: a .webm and streams.start (seconds to trim from its start).
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const [SITE, OUT] = process.argv.slice(2);
fs.copyFileSync(path.join(__dirname, "stage.html"), path.join(SITE, "stage.html"));
const wait = (p, ms) => p.waitForTimeout(ms);
// subject label, the idea it teaches (taken from the project's own page), the project
const CUTS = [
  ["Light and shadow", "Why a shadow has the shape of your hand", "handshadows"],
  ["Sound and music", "Why a shorter pipe gives a higher note", "tune"],
  ["Kitchen science", "Density: why oil floats on water", "liquidtower"],
  ["Electronics and code", "How a circuit and a program work together", "reaction"],
  ["Kolam patterns", "The hidden rule behind the pattern", "predict"],
  ["Maths you can hold", "Corners − edges + faces is always 2", "solids"],
  ["Measuring", "Find a tree's height from its shadow", "treeheight"],
];
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1080, height: 1920 }, recordVideo: { dir: OUT, size: { width: 1080, height: 1920 } } });
  const p = await c.newPage(), t00 = Date.now();
  await p.goto("http://127.0.0.1:8777/stage.html"); await wait(p, 800);
  const f = p.frames().find((x) => x.url().endsWith("app.html"));
  // sign in as a demo family, then hide the things that sit on top of the screen
  await f.waitForSelector("#lgPhone");
  await f.fill("#lgPhone", "81234 56789"); await f.fill("#lgName", "S"); await f.click('[data-act="login"]'); await wait(p, 300);
  await f.fill("#obName", "Liri"); await f.click('[data-age="8"]'); await f.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) { const n = await f.$('[data-ob="next"]'); if (!n) break; await n.click(); await wait(p, 150); }
  await f.evaluate(() => {
    S.guide = { on: false }; ui.guide = null; document.getElementById("guide")?.remove();
    const st = document.createElement("style");
    st.textContent = '.confetti,.toast,[aria-label^="Talk to IAm"],[aria-label^="Bring IAm"]{display:none!important}';
    document.head.append(st);
  });
  await wait(p, 4200);
  const cap = (h) => p.evaluate((h) => caption(h), h);
  const tap = async (sel) => {
    const r = await (await f.$(sel)).boundingBox(), fr = await (await p.$("#app")).boundingBox();
    await p.evaluate(([x, y]) => tapAt(x, y), [fr.x + (r.x + r.width / 2) * 2, fr.y + (r.y + r.height / 2) * 2]);
    await wait(p, 250); await f.click(sel);
  };
  const glide = (y, ms) => f.evaluate(([y, ms]) => new Promise((ok) => {
    const a = scrollY, t0 = performance.now(), ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
    (function s(n) { const k = Math.min(1, (n - t0) / ms); scrollTo(0, a + (y - a) * ease(k)); k < 1 ? requestAnimationFrame(s) : ok(); })(t0);
  }), [y, ms]);
  // the top (in page pixels) of the card whose small heading is `text`
  const cardTop = (text) => f.evaluate((t) => { const e = [...document.querySelectorAll(".eyebrow")].find((x) => x.textContent === t); return e ? e.getBoundingClientRect().top + scrollY - 40 : 0; }, text);
  const start = (Date.now() - t00) / 1000;

  // 1. how much there is
  await f.evaluate(() => scrollTo(0, 0));
  await tap('[data-tab="stream"]'); await wait(p, 700);
  await cap("<em>23 streams.</em> 229 projects.<small>Science, maths, music, code, craft</small>");
  await glide(1500, 2600); await glide(0, 700); await wait(p, 200);

  // 2. a fast run across subjects, each with the idea it teaches
  for (const [label, idea, id] of CUTS) {
    await cap(`<em>${label}</em><small>${idea}</small>`); await wait(p, 380); // the words change first, then the screen
    await f.evaluate((id) => { strmGo(id); }, id); await wait(p, 250);
    const y = await cardTop("This is what you will do");
    await f.evaluate((y) => scrollTo(0, y), y);
    await wait(p, 450); await glide(y + 90, 800);
  }

  // 3. five levels in one stream
  await f.evaluate(() => { ui.strmOpen = null; ui.strm = "sound"; ui.strmLvl = 1; render(); scrollTo(0, 0); }); await wait(p, 500);
  await cap("Every stream has <em>5 levels</em><small>Level 1: a drum that makes rice jump</small>");
  await wait(p, 1300);
  await tap('[data-act="strmlvl"][data-l="3"]'); await wait(p, 300);
  await cap("Every stream has <em>5 levels</em><small>Level 3: a jal tarang with glasses</small>");
  await wait(p, 1300);
  await tap('[data-act="strmlvl"][data-l="5"]'); await wait(p, 300);
  await cap("Every stream has <em>5 levels</em><small>Level 5: a pan flute that plays a tune</small>");
  await wait(p, 1500);

  // 4. what each project ends with
  await cap("Every project ends with<br>a question to <em>go further</em>"); await wait(p, 380);
  await f.evaluate(() => { strmGo("liquidtower"); }); await wait(p, 300);
  const fin = await f.evaluate(() => document.querySelector(".card.r-you.tint").getBoundingClientRect().top + scrollY - 40);
  await f.evaluate((y) => scrollTo(0, y), fin);
  await wait(p, 1600);
  await cap("And links to the <em>lessons</em><br>that explain why it works"); await wait(p, 380);
  await glide(await f.evaluate(() => document.documentElement.scrollHeight), 1600); await wait(p, 1500);

  // 5. end card
  await p.evaluate(() => { caption(""); document.getElementById("end").classList.add("on"); });
  await wait(p, 2800);
  await c.close(); await b.close();
  fs.writeFileSync(path.join(OUT, "streams.start"), String(start));
})();
