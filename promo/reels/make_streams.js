// Records the "Streams" reel (portrait 1080x1920, no sound): how much there is, five projects (what the child makes
// and what they learn, each as a still card), five levels in one stream, and how each project ends.
// Timing follows the voice: a scene lasts as long as its spoken line (make_voice.py writes durations.json).
//   node make_streams.js <folder holding app.html, units, media> <output folder> <voice folder>
// The folder is served on :8777 by the caller. Output: a .webm and timeline.json (when each line starts, in seconds
// from the start of the trimmed video; streams.start is the seconds to trim from the .webm).
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const [SITE, OUT, VOICE] = process.argv.slice(2);
const DUR = JSON.parse(fs.readFileSync(path.join(VOICE, "durations.json")));
for (const f of ["stage.html", "icon-512.png"]) fs.copyFileSync(path.join(__dirname, f), path.join(SITE, f));
const wait = (p, ms) => p.waitForTimeout(ms);
// project id, what the child makes (the project's own title), what they learn
const CUTS = [
  ["handshadows", "Make animal shadows with your hand", "You learn: why a shadow has your hand's shape"],
  ["liquidtower", "Stack three liquids in a glass", "You learn: density, why oil floats on water"],
  ["reaction", "Build a reaction-time game with a light and a button", "You learn: how a circuit and code work together"],
  ["predict", "Find the rule for counting loops in a kolam", "You learn: a hidden rule in patterns"],
  ["treeheight", "Measure a tree by its shadow", "You learn: shadows and proportion"],
];
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1080, height: 1920 }, recordVideo: { dir: OUT, size: { width: 1080, height: 1920 } } });
  const p = await c.newPage(), t00 = Date.now();
  await p.goto("http://127.0.0.1:8777/stage.html"); await p.evaluate(() => document.fonts.ready); await wait(p, 800);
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
  const cardTop = (text, gap = 40) => f.evaluate(([t, g]) => { const e = [...document.querySelectorAll(".eyebrow")].find((x) => x.textContent === t); return e ? e.getBoundingClientRect().top + scrollY - g : 0; }, [text, gap]);
  const start = (Date.now() - t00) / 1000, marks = {};
  // a spoken line starts now; the scene then lasts as long as the line, plus a breath
  const say = (key) => { marks[key] = (Date.now() - t00) / 1000 - start; return wait(p, DUR[key] * 1000 + 450); };

  // 1. how much there is
  await f.evaluate(() => scrollTo(0, 0));
  await tap('[data-tab="stream"]'); await wait(p, 500);
  await cap("<em>23 streams.</em><br>229 projects to build<small>Science, maths, music, code, craft</small>");
  const intro = say("intro");
  await wait(p, 600); await glide(1800, DUR.intro * 1000 - 1800); await intro;

  // 2. five projects: what the child makes, and what they learn. Each is one still card, no scrolling.
  for (const [id, name, learn] of CUTS) {
    await cap(`<em>${name}</em><small>${learn}</small>`); await wait(p, 380);
    await f.evaluate((id) => { strmGo(id); }, id); await wait(p, 300);
    await f.evaluate((y) => scrollTo(0, y), await cardTop("This is what you will do", 20));
    await say(id);
  }

  // 3. five levels in one stream
  await cap("Every stream has <em>5 levels</em><small>Level 1: a drum that makes rice jump</small>"); await wait(p, 380);
  await f.evaluate(() => { ui.strmOpen = null; ui.strm = "sound"; ui.strmLvl = 1; render(); scrollTo(0, 0); }); await wait(p, 300);
  await say("levels1");
  await cap("Every stream has <em>5 levels</em><small>Level 3: a jal tarang with glasses</small>");
  await tap('[data-act="strmlvl"][data-l="3"]'); await say("levels3");
  await cap("Every stream has <em>5 levels</em><small>Level 5: a pan flute that plays a tune</small>");
  await tap('[data-act="strmlvl"][data-l="5"]'); await say("levels5");

  // 4. how a project ends
  await cap("Every project ends with<br>a question to <em>go further</em>"); await wait(p, 380);
  await f.evaluate(() => { strmGo("liquidtower"); }); await wait(p, 300);
  await f.evaluate((y) => scrollTo(0, y), await f.evaluate(() => document.querySelector(".card.r-you.tint").getBoundingClientRect().top + scrollY - 40));
  await say("further");
  await cap("And links to the <em>lessons</em><br>that explain why it works");
  const lessons = say("lessons"); await wait(p, 300);
  await glide(await f.evaluate(() => document.documentElement.scrollHeight), 1500); await lessons;

  // 5. end card
  await p.evaluate(() => { caption(""); document.getElementById("end").classList.add("on"); });
  await say("end"); await wait(p, 400);
  await c.close(); await b.close();
  fs.writeFileSync(path.join(OUT, "streams.start"), String(start));
  fs.writeFileSync(path.join(OUT, "timeline.json"), JSON.stringify(marks, null, 1));
})();
