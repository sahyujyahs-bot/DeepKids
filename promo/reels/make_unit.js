// Records the "one unit" reel (portrait 1080x1920) from the real app: the unit's size, its Main flow, required and
// recommended parts, the optional parts, reading a part together, and IAm teaching it.
//   node make_unit.js <folder holding app.html (the live build), units, media> <output folder> <voice folder>
// The folder is served on :8778 by the caller. Output: a .webm, streams.start and timeline.json, for mux.py.
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const [SITE, OUT, VOICE] = process.argv.slice(2);
const DUR = JSON.parse(fs.readFileSync(path.join(VOICE, "durations.json")));
fs.copyFileSync(path.join(__dirname, "stage.html"), path.join(SITE, "stage.html"));
fs.cpSync(path.join(__dirname, "assets"), path.join(SITE, "assets"), { recursive: true });
const wait = (p, ms) => p.waitForTimeout(ms);
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1080, height: 1920 }, recordVideo: { dir: OUT, size: { width: 1080, height: 1920 } } });
  const p = await c.newPage(), t00 = Date.now();
  await p.goto("http://127.0.0.1:8778/stage.html"); await p.evaluate(() => document.fonts.ready); await wait(p, 800);
  const f = p.frames().find((x) => x.url().endsWith("app.html"));
  await f.waitForSelector("#lgPhone");
  await f.fill("#lgPhone", "81234 56789"); await f.fill("#lgName", "S"); await f.click('[data-act="login"]'); await wait(p, 300);
  await f.fill("#obName", "Liri"); await f.click('[data-age="8"]'); await f.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) { try { await f.click('[data-ob="next"]', { timeout: 1500 }); } catch { break; } await wait(p, 150); }
  await f.evaluate(() => { S.guide = { on: false }; ui.guide = null; document.getElementById("guide")?.remove(); });
  await f.addStyleTag({ content: ".confetti,.toast,#fxFab{display:none!important}" });
  await wait(p, 3500);
  let start = 0; const marks = {}, sfx = [];
  const now = () => (Date.now() - t00) / 1000 - start;
  const cap = (h) => p.evaluate((h) => caption(h), h);
  const say = (key, pad = 300) => { marks[key] = now(); return wait(p, DUR[key] * 1000 + pad); };
  const party = (js, after, sound) => { sfx.push([sound, now() + after / 1000]); return p.evaluate(([js, after]) => { setTimeout(() => new Function(js)(), after); }, [js, after]); };
  // where a thing in the app is, on the stage (the phone is scaled and may be zooming slowly)
  // Playwright already gives a box in stage pixels, whatever the phone's scale or tilt
  const stageXY = async (box) => [box.x + box.width / 2, box.y + box.height / 2];
  const tapBox = async (box) => { const [x, y] = await stageXY(box); await p.evaluate(([x, y]) => tapAt(x, y), [x, y]); sfx.push(["click", now()]); await wait(p, 250); return [x, y]; };
  const tap = async (sel) => { const h = f.locator(sel).first(); const box = await h.boundingBox(); const xy = await tapBox(box); await h.evaluate((e) => e.click()); return xy; };
  const scene = async (html, kind = "wipe", zoom = true) => {
    sfx.push(["swoosh", now()]);
    await p.evaluate((k) => { k === "iris" ? iris() : wipe(); clearStickers(); }, kind); await wait(p, 380);
    await cap(html); if (zoom) await p.evaluate(() => kb());
  };
  const spotOn = async (sel, label, above = false, pad = 12) => {
    const box = await f.locator(sel).first().boundingBox();
    await p.evaluate(([x, y, w, h, l, a]) => spot(x, y, w, h, l, a), [box.x - pad, box.y - pad, box.width + pad * 2, box.height + pad * 2, label, above]);
    sfx.push(["flip", now()]);
  };
  const spotOff = () => p.evaluate(() => spot());
  // one line of voice with the actions that go with it: they start together, and the scene ends when both are done
  const play = (key, actions, pad = 150) => Promise.all([say(key, pad), actions()]);

  const UNIT = "sci.air.air-around-us.L4";
  // scroll the unit page so an element sits `gap` pixels from the top, smoothly
  const pgTo = (sel, gap = 140) => f.evaluate(([s, g]) => { const pg = document.querySelector("#fxDlg .fxpage"), e = document.querySelector(s); if (pg && e) pg.scrollTo({ top: pg.scrollTop + e.getBoundingClientRect().top - g, behavior: "smooth" }); }, [sel, gap]);
  const pgBy = (dy) => f.evaluate((d) => document.querySelector("#fxDlg .fxpage")?.scrollBy({ top: d, behavior: "smooth" }), dy);
  const reopen = () => f.evaluate((id) => { fxClose(); fxOpen(id); }, UNIT);
  await p.evaluate(() => slideIn()); await cap("One unit.<br><em>Everything</em> in it."); await wait(p, 1100);
  start = (Date.now() - t00) / 1000;

  // 1. the unit opens
  await play("hook", async () => {
    await wait(p, 900); await f.evaluate((id) => fxOpen(id), UNIT); await wait(p, 1500);
    await spotOn("#fxDlg .fxtitle h1", "One unit", true); await wait(p, 2600); await spotOff();
  });

  // 2. its size
  await scene("<em>158</em> minutes<br><em>12</em> parts", "wipe", false);
  await play("size", async () => {
    await pgTo(".fxtiles", 150); await wait(p, 900);
    await spotOn("#fxDlg .fxtiles", "Main flow", false); await party("sparkle(300, 900, 20)", 300, "pop"); await wait(p, 1800); await spotOff();
  });

  // 3. the Main flow
  await scene("The <em>main flow</em><small>in the order we teach it</small>", "wipe", false);
  await play("flow", async () => {
    await pgTo(".fxstages", 150); await wait(p, 1100);
    await spotOn("#fxDlg .fxstages", "Learn · Do · Think · Play · Test", false); await wait(p, 3000); await spotOff();
  });

  // 4. required and recommended
  await scene("<em>Required</em> and <em>recommended</em>", "wipe", false);
  await play("tier", async () => {
    await pgTo(".fxpart", 200); await wait(p, 900);
    await spotOn('#fxDlg .fxtier[data-t="req"]', "Required", false); await wait(p, 1600);
    await spotOn('#fxDlg .fxtier[data-t="rec"]', "Recommended", false); await wait(p, 1500);
    await spotOff(); await party("confetti(540, 700, 80, -Math.PI / 2, 2.2, 22)", 0, "chime");
  });

  // 5. optional parts
  await scene("Plus <em>optional</em> parts<small>stories, activities, games, videos</small>", "iris", false);
  await play("optional", async () => {
    await pgTo('[data-fx="tierf"]', 200); await wait(p, 900);
    await spotOn('[data-fx="tierf"]:has-text("Optional")', "Optional", false); await wait(p, 900);
    await tap('[data-fx="tierf"]:has-text("Optional")'); await spotOff(); await wait(p, 600);
    await pgTo(".fxgroup", 150); await wait(p, 1000); await pgBy(700); await wait(p, 1300); await pgBy(700);
  });

  // 6. read a part together
  await scene("Read it <em>together</em>", "wipe", false);
  await play("read", async () => {
    await pgTo(".fxstart", 400); await wait(p, 700);
    await tap("#fxDlg .fxstart"); await wait(p, 1200);
    await f.evaluate(() => document.querySelector("#fxDlg .fxpage")?.scrollBy({ top: 360, behavior: "smooth" })); await wait(p, 1500);
  });

  // 7. IAm teaches it
  await scene("Or have <em>IAm</em> teach it", "wipe", false);
  await reopen(); await wait(p, 600);
  await play("iam", async () => {
    await pgTo(".fxtutor", 300); await wait(p, 800);
    await spotOn('#fxDlg [data-fx="tutor"]', "IAm teaches", true); await wait(p, 900);
    await f.evaluate(() => { S.aiPlan = "on"; }); // IAm's lessons need tutor credits; the demo account has them
    await tap('#fxDlg [data-fx="tutor"]'); await spotOff(); await wait(p, 900);
    await party("sparkle(540, 700, 24)", 0, "pop");
    await spotOn('[data-tut="go"]', "Start", true); await wait(p, 1500); await spotOff();
  });

  // 8. end card
  sfx.push(["swoosh", now()]);
  await p.evaluate(() => { wipe(); clearStickers(); caption(""); setEnd(["Daily plans", "Library", "Streams", "Ask IAm", "Units"], 4, "Try DeepKids"); }); await wait(p, 420);
  await p.evaluate(() => showEnd());
  await party("confetti(70, 1650, 100, -1.15, 0.7, 40); confetti(1010, 1650, 100, -Math.PI + 1.15, 0.7, 40)", 900, "chime");
  await party("confetti(540, 760, 150, -Math.PI / 2, Math.PI * 2, 28)", 2700, "pop");
  await say("end", 1500);
  await c.close(); await b.close();
  fs.writeFileSync(path.join(OUT, "streams.start"), String(start));
  fs.writeFileSync(path.join(OUT, "timeline.json"), JSON.stringify({ voice: marks, sfx }, null, 1));
})();
