// Records the "Streams" reel (portrait 1080x1920): the app's tabs (Streams is one of many things), how much there is,
// five projects (what the child makes and learns, one still card each), five levels in one stream, how a project
// ends, and the end card. Scenes last as long as their spoken line (make_voice.py writes durations.json).
//   node make_streams.js <folder holding app.html, units, media> <output folder> <voice folder>
// The folder is served on :8777 by the caller. Output: a .webm, streams.start (seconds to trim) and timeline.json
// (when each line and sound effect starts, in seconds from the start of the trimmed video) for mux.py.
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const [SITE, OUT, VOICE] = process.argv.slice(2);
const DUR = JSON.parse(fs.readFileSync(path.join(VOICE, "durations.json")));
fs.copyFileSync(path.join(__dirname, "stage.html"), path.join(SITE, "stage.html"));
fs.cpSync(path.join(__dirname, "assets"), path.join(SITE, "assets"), { recursive: true });
const wait = (p, ms) => p.waitForTimeout(ms);
// project id, subject, what the child makes (the project's own title), what they learn
const CUTS = [
  ["handshadows", "Light and shadow", "Make animal shadows with your hand", "You learn: why shadows grow near the light"],
  ["liquidtower", "Kitchen science", "Stack three liquids in a glass", "You learn: density, why oil floats on water"],
  ["reaction", "Electronics and code", "Build a reaction-time game with a light and a button", "You learn: how fast you really react"],
  ["predict", "Kolam and maths", "Find the rule for counting loops in a kolam", "You learn: a rule that counts loops for you"],
  ["treeheight", "Measuring", "Measure a tree by its shadow", "You learn: find a height you cannot reach"],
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
  for (let i = 0; i < 8; i++) { try { await f.click('[data-ob="next"]', { timeout: 1500 }); } catch { break; } await wait(p, 150); }
  await f.evaluate(() => {
    S.guide = { on: false }; ui.guide = null; document.getElementById("guide")?.remove();
    const st = document.createElement("style");
    st.textContent = '.confetti,.toast,[aria-label^="Talk to IAm"],[aria-label^="Bring IAm"]{display:none!important}';
    document.head.append(st);
  });
  await wait(p, 4200);
  let start = 0; const marks = {}, sfx = [];
  const now = () => (Date.now() - t00) / 1000 - start;
  const cap = (h) => p.evaluate((h) => caption(h), h);
  const click = async (sel) => {
    const r = await (await f.$(sel)).boundingBox(), fr = await (await p.$("#app")).boundingBox();
    await p.evaluate(([x, y]) => tapAt(x, y), [fr.x + (r.x + r.width / 2) * 2, fr.y + (r.y + r.height / 2) * 2]);
    sfx.push(["click", now()]); await wait(p, 250); await f.click(sel);
  };
  const glide = (y, ms) => f.evaluate(([y, ms]) => new Promise((ok) => {
    const a = scrollY, t0 = performance.now(), ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
    (function s(n) { const k = Math.min(1, (n - t0) / ms); scrollTo(0, a + (y - a) * ease(k)); k < 1 ? requestAnimationFrame(s) : ok(); })(t0);
  }), [y, ms]);
  const cardTop = (text, gap = 20) => f.evaluate(([t, g]) => { const e = [...document.querySelectorAll(".eyebrow")].find((x) => x.textContent === t); return e ? e.getBoundingClientRect().top + scrollY - g : 0; }, [text, gap]);
  // a spoken line starts now; the scene then lasts as long as the line, plus a breath
  const say = (key, pad = 300) => { marks[key] = now(); return wait(p, DUR[key] * 1000 + pad); };
  // a new scene: the colour bars sweep across, the phone leaves, `fn` changes what it shows, the phone comes back
  const change = async (html, fn) => {
    sfx.push(["swoosh", now()]);
    await p.evaluate(() => { wipe(); clearStickers(); pgState("out"); }); await wait(p, 360);
    await fn(); await cap(html);
    await p.evaluate(() => slideIn()); await wait(p, 380);
  };
  const pop = (html, x, y, rot, cls, delay) => { sfx.push(["flip", now() + delay / 1000]); return p.evaluate(([h, x, y, r, c, d]) => sticker(typeof h === "object" ? meter(h.meter) : h, x, y, r, c, d), [html, x, y, rot, cls, delay]); };

  start = (Date.now() - t00) / 1000;
  // 1. the app does a lot: its tabs, one after another, ending on Streams
  await f.evaluate(() => scrollTo(0, 0));
  await p.evaluate(() => { slideIn(); }); await cap("DeepKids does <em>a lot</em>"); await wait(p, 600);
  await say("feat1", 250);
  for (const [key, label, tab] of [["feat2", "Daily <em>plans</em>", "Plan"], ["feat3", "<em>Progress</em>", "Progress"], ["feat4", "A <em>library</em>", "Library"], ["feat5", "And <em>Streams</em>", "Streams"]]) {
    await cap(label); await click(`button[data-tab]:has-text("${tab}")`); await wait(p, 200);
    await say(key, key === "feat5" ? 350 : 150);
  }

  // 2. how much there is in Streams
  await cap(`<span class="cnt" data-to="23">0</span> streams<br><span class="cnt" data-to="229">0</span> projects to build<small>Streams is one of many things DeepKids offers</small>`);
  const intro = say("intro");
  await wait(p, 900); await glide(1800, DUR.intro * 1000 - 1900); await intro;

  // 3. five projects: what the child makes, and what they learn. Each is one still card, no scrolling.
  for (const [id, subject, name, learn] of CUTS) {
    const level = await f.evaluate((id) => strmItems().find((x) => x.id === id).level, id);
    await change(`<em>${name}</em><small>${learn}</small>`, async () => {
      await f.evaluate((id) => { strmGo(id); }, id); await wait(p, 300);
      await f.evaluate((y) => scrollTo(0, y), await cardTop("This is what you will do"));
    });
    await pop(subject, 70, 392, -4, "paper", 150); await pop({ meter: level }, 560, 392, 3, "paper", 450);
    await say(id);
  }

  // 4. five levels in one stream
  await change("Every stream has <em>5 levels</em><small>Level 1: a drum that makes rice jump</small>", async () => {
    await f.evaluate(() => { ui.strmOpen = null; ui.strm = "sound"; ui.strmLvl = 1; render(); scrollTo(0, 0); }); await wait(p, 300);
  });
  await pop({ meter: 1 }, 560, 392, 3, "paper", 200);
  await say("levels1");
  for (const [lv, text, key] of [[3, "a jal tarang with glasses", "levels3"], [5, "a pan flute that plays a tune", "levels5"]]) {
    await cap(`Every stream has <em>5 levels</em><small>Level ${lv}: ${text}</small>`);
    await p.evaluate(() => clearStickers()); await click(`[data-act="strmlvl"][data-l="${lv}"]`);
    await pop({ meter: lv }, 560, 392, 3, "paper", 300);
    await say(key);
  }

  // 5. how a project ends
  await change("Every project ends with<br>a question to <em>go further</em>", async () => {
    await f.evaluate(() => { strmGo("liquidtower"); }); await wait(p, 300);
    await f.evaluate((y) => scrollTo(0, y), await f.evaluate(() => document.querySelector(".card.r-you.tint").getBoundingClientRect().top + scrollY - 40));
  });
  await pop("?", 880, 392, 8, "sun", 300);
  await say("further");
  await cap("And links to the <em>lessons</em><br>that explain why it works");
  const lessons = say("lessons"); await wait(p, 300);
  await glide(await f.evaluate(() => document.documentElement.scrollHeight), 1500); await lessons;

  // 6. end card
  sfx.push(["swoosh", now()]);
  await p.evaluate(() => { wipe(); clearStickers(); caption(""); }); await wait(p, 420);
  await p.evaluate(() => showEnd());
  await wait(p, 300); await say("end", 1500);
  await c.close(); await b.close();
  fs.writeFileSync(path.join(OUT, "streams.start"), String(start));
  fs.writeFileSync(path.join(OUT, "timeline.json"), JSON.stringify({ voice: marks, sfx }, null, 1));
})();
