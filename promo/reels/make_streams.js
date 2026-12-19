// Records the "Streams" reel (portrait 1080x1920, about 17 seconds, no sound).
//   node make_streams.js <folder holding app.html, units, media> <output folder>
// The folder is served on :8777 by the caller. Output: streams.webm and streams.start (seconds to trim).
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const [SITE, OUT] = process.argv.slice(2);
fs.copyFileSync(path.join(__dirname, "stage.html"), path.join(SITE, "stage.html"));
const wait = (p, ms) => p.waitForTimeout(ms);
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
  await wait(p, 4200); // confetti and toast fade (hidden anyway)
  const cap = (h) => p.evaluate((h) => caption(h), h);
  const tap = async (sel) => {
    const r = await (await f.$(sel)).boundingBox(), fr = await (await p.$("#app")).boundingBox();
    // iframe is scaled 2x inside the phone; the box from the frame is in its own pixels
    await p.evaluate(([x, y]) => tapAt(x, y), [fr.x + (r.x + r.width / 2) * 2, fr.y + (r.y + r.height / 2) * 2]);
    await wait(p, 250); await f.click(sel);
  };
  const glide = (y, ms) => f.evaluate(([y, ms]) => new Promise((ok) => {
    const a = scrollY, t0 = performance.now(), ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
    (function s(n) { const k = Math.min(1, (n - t0) / ms); scrollTo(0, a + (y - a) * ease(k)); k < 1 ? requestAnimationFrame(s) : ok(); })(t0);
  }), [y, ms]);
  const start = (Date.now() - t00) / 1000;
  // 1. the Streams tab
  await f.evaluate(() => scrollTo(0, 0));
  await cap("Paper. No scissors.<br><em>No glue.</em>");
  await wait(p, 1700);
  await tap('[data-tab="stream"]'); await wait(p, 900);
  await cap("Things to <em>make</em><br>with your hands");
  await wait(p, 1900);
  // 2. origami
  await tap('[data-act="strmpick"][data-k="origami"]'); await wait(p, 900);
  await cap("Origami, a little<br>harder each <em>level</em>");
  await wait(p, 1700);
  await tap('[data-act="strmopen"][data-id="boat"]'); await wait(p, 900);
  // 3. the steps
  await cap("Every step is drawn<br><em>fold by fold</em>");
  await wait(p, 1200);
  await glide(1500, 2200); await wait(p, 600);
  await glide(3000, 2200); await wait(p, 600);
  await cap("And you end up with<br>a <em>real boat</em>");
  const fin = await f.evaluate(() => [...document.querySelectorAll(".eyebrow")].find((e) => e.textContent === "Finished").getBoundingClientRect().top + scrollY - 80);
  await glide(fin, 2600); await wait(p, 1500);
  // 4. end card
  await p.evaluate(() => { caption(""); document.getElementById("end").classList.add("on"); });
  await wait(p, 2800);
  await c.close(); await b.close();
  fs.writeFileSync(path.join(OUT, "streams.start"), String(start));
})();
