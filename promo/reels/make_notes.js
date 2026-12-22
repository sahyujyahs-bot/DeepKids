// Records the "HomeShelf notes" reel (portrait 1080x1920): a family's notes go in, and out come the units that match,
// a summary, a quiz, the mistakes, lessons, and the notes added to a unit. It runs the real app; only the AI is a
// stand-in (notes_stub.js), so the example notes and their results are made up, and the matches are the app's own.
//   node make_notes.js <folder holding app.html (the live build), units, media> <output folder> <voice folder>
// The folder is served on :8778 by the caller. Output: a .webm, streams.start and timeline.json, for mux.py.
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const { install } = require("./notes_stub.js");
const [SITE, OUT, VOICE] = process.argv.slice(2);
const DUR = JSON.parse(fs.readFileSync(path.join(VOICE, "durations.json")));
fs.copyFileSync(path.join(__dirname, "stage.html"), path.join(SITE, "stage.html"));
fs.cpSync(path.join(__dirname, "assets"), path.join(SITE, "assets"), { recursive: true });
const PNG = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg==", "base64");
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
  await f.evaluate(install);
  await f.addStyleTag({ content: ".confetti,.toast,#fxFab{display:none!important}" });
  await wait(p, 3500);
  let start = 0; const marks = {}, sfx = [];
  const now = () => (Date.now() - t00) / 1000 - start;
  const cap = (h) => p.evaluate((h) => caption(h), h);
  const say = (key, pad = 300) => { marks[key] = now(); return wait(p, DUR[key] * 1000 + pad); };
  const party = (js, after, sound) => { sfx.push([sound, now() + after / 1000]); return p.evaluate(([js, after]) => { setTimeout(() => new Function(js)(), after); }, [js, after]); };
  // where a thing in the app is, on the stage (the phone is scaled and may be zooming slowly)
  const stageXY = async (box) => { const fr = await (await p.$("#app")).boundingBox(), k = fr.width / 376; return [fr.x + (box.x + box.width / 2) * k, fr.y + (box.y + box.height / 2) * k]; };
  const tapBox = async (box) => { const [x, y] = await stageXY(box); await p.evaluate(([x, y]) => tapAt(x, y), [x, y]); sfx.push(["click", now()]); await wait(p, 250); return [x, y]; };
  const tap = async (sel) => { const h = f.locator(sel).first(); const box = await h.boundingBox(); const xy = await tapBox(box); await h.evaluate((e) => e.click()); return xy; };
  // a fold (a "details" in the card) by its title: tap it open
  const openFold = async (title) => {
    const h = await f.evaluateHandle((t) => [...document.querySelectorAll(".mbcard details > summary")].find((s) => s.textContent.trim().startsWith(t)), title);
    const box = await h.asElement().boundingBox(); const xy = await tapBox(box); await h.asElement().evaluate((e) => e.click()); await wait(p, 250); return xy;
  };
  const foldTop = (t, gap = 150) => f.evaluate(([t, g]) => { const s = [...document.querySelectorAll(".mbcard details > summary")].find((s) => s.textContent.trim().startsWith(t)); if (s) scrollTo({ top: s.getBoundingClientRect().top + scrollY - g, behavior: "smooth" }); }, [t, gap]);
  const closeFolds = () => f.evaluate(() => document.querySelectorAll(".mbcard details").forEach((d) => d.removeAttribute("open")));
  const scrollCard = (extra = 0) => f.evaluate((e) => { const x = document.querySelector(".mbcard"); if (x) scrollTo(0, x.getBoundingClientRect().top + scrollY - 20 + e); }, extra);
  const scrollTo_ = (sel, gap = 20) => f.evaluate(([s, g]) => { const x = document.querySelector(s); if (x) scrollTo(0, x.getBoundingClientRect().top + scrollY - g); }, [sel, gap]);
  const foldCount = (t) => f.evaluate((t) => { const s = [...document.querySelectorAll(".mbcard details > summary")].find((s) => s.textContent.trim().startsWith(t)); return s ? s.textContent.replace(t, "").trim() : ""; }, t);
  const pop = (html, x, y, rot, cls, delay) => { sfx.push(["flip", now() + delay / 1000]); return p.evaluate(([h, x, y, r, c, d]) => sticker(h, x, y, r, c, d), [html, x, y, rot, cls, delay]); };
  const scene = async (html, kind = "wipe") => {
    sfx.push(["swoosh", now()]);
    await p.evaluate((k) => { k === "iris" ? iris() : wipe(); clearStickers(); }, kind); await wait(p, 380);
    await cap(html); await p.evaluate(() => kb());
  };
  const chip = (k) => f.locator(`[data-act="mbdo"][data-do="${k}"]`).first();

  start = (Date.now() - t00) / 1000;
  // 1. the Library, HomeShelf, Notes
  await f.evaluate(() => scrollTo(0, 0));
  await p.evaluate(() => { slideIn(); }); await cap("Your child's notes,<br><em>made useful</em>");
  const hook = say("hook", 200);
  await wait(p, 500); await tap('button[data-tab]:has-text("Library")'); await wait(p, 500);
  await tap('button:text-is("HomeShelf")'); await wait(p, 400);
  await tap('button:text-is("Notes")'); await hook;

  // 2. a photo of handwritten notes goes in
  await scene("A PDF, a chapter,<br>or <em>handwritten notes</em>");
  const upload = say("upload", 100);
  await p.evaluate(() => note("on")); await wait(p, 2600);
  await p.evaluate(() => note("off"));
  await f.setInputFiles("#mbFile", { name: "plants-notes.jpg", mimeType: "image/jpeg", buffer: PNG }); await wait(p, 600);
  await f.fill("#mbTitle", "Photosynthesis notes"); await f.selectOption("#mbSubj", "sci"); await f.selectOption("#mbLevel", "4");
  await upload;

  // 3. read, and every related unit found
  await scene("Reading your notes…<small>one moment</small>");
  const read = say("read", 700);
  await tap('[data-act="mbmake"]'); await wait(p, 2300); // the app's own "Reading it…" panel runs
  await scrollCard(); await wait(p, 200);
  const hit = await f.evaluate(() => ({ all: +(document.querySelector(".mbcard details:last-of-type > summary .pill, .mbcard details:last-of-type > summary span:last-child")?.textContent || 0) }));
  const counts = await f.evaluate(() => {
    const out = {}; [...document.querySelectorAll(".mbcard details > summary")].forEach((s) => { const m = s.textContent.trim().match(/^(.*?)(\d+)$/); if (m) out[m[1].trim()] = +m[2]; }); return out;
  });
  const total = counts["What we have on it"] || 0;
  await cap(`<em><span class="cnt" data-to="${total}">0</span> matches</em> in DeepKids<small>${counts["Units and lessons"] || 0} units and lessons · ${counts["Streams"] || 0} streams · ${counts["Lens"] || 0} lens ideas · ${counts["Games, questions and papers"] || 0} games and papers</small>`);
  await party("confetti(540, 340, 110, -Math.PI / 2, 2.4, 24); pulseCaption()", 200, "chime");
  await openFold("What we have on it"); await openFold("Units and lessons"); await foldTop("What we have on it", 60); await wait(p, 1600);
  await read; await closeFolds();

  // 4. summary
  await scene("A clear <em>summary</em>");
  await scrollCard();
  await tap(`[data-act="mbdo"][data-do="summary"]`); await wait(p, 1100);
  await openFold("Summary"); await foldTop("Summary"); const summary = say("summary", 200); await party("sparkle(740, 425, 18)", 300, "pop"); await summary; await wait(p, 1500); await closeFolds();

  // 5. quiz
  await cap("A <em>quiz</em> to check it<small>8 questions, with answers</small>"); await p.evaluate(() => { clearStickers(); kb(); });
  await scrollCard(); await tap(`[data-act="mbdo"][data-do="quiz"]`); await wait(p, 1100);
  await openFold("Quiz"); await foldTop("Quiz"); const quiz = say("quiz", 200); await party("sparkle(740, 425, 18)", 300, "pop"); await quiz; await wait(p, 1800); await closeFolds();

  // 6. mistakes: the notes come back with the wrong lines circled, then the app explains each
  await scene("<em>Mistakes</em> found<br>and explained");
  await p.evaluate(() => note("on")); await wait(p, 700); await p.evaluate(() => note("on marked")); await wait(p, 2000);
  await p.evaluate(() => note("off")); await scrollCard();
  await tap(`[data-act="mbdo"][data-do="fix"]`); await wait(p, 1200);
  await openFold("Mistakes"); await foldTop("Mistakes"); const fix = say("fix", 200); await party("sparkle(880, 760, 22); sparkle(250, 700, 16)", 300, "pop");
  await fix; await wait(p, 1500); await closeFolds();

  // 7. lessons, matched to the plan
  await scene("Or a set of <em>lessons</em><small>matched to your plan</small>", "iris");
  await scrollCard();
  await tap(`[data-act="mbdo"][data-do="lessons"]`); await wait(p, 3300);
  await openFold("Lessons made"); await foldTop("Lessons made"); const lessons = say("lessons", 200);
  await party("confetti(740, 430, 90, -Math.PI / 2, 2.2, 24)", 200, "chime");
  await lessons; await wait(p, 1200); await closeFolds();

  // 8. added to a matching unit
  await scene("Add it to a <em>unit</em><small>one more part, for your family only</small>");
  await scrollCard();
  await openFold("Add it to a unit"); await foldTop("Add it to a unit", 150); const unit = say("unit", 200); await wait(p, 900);
  const [ax, ay] = await tap('[data-act="mbattach"]'); await wait(p, 300);
  await party(`sparkle(${ax}, ${ay}, 26)`, 0, "pop");
  await pop("Added", 700, 392, 3, "sun", 100);
  await party("confetti(540, 760, 130, -Math.PI / 2, Math.PI * 2, 26)", 500, "chime");
  await unit;

  // 9. end card
  sfx.push(["swoosh", now()]);
  await p.evaluate(() => { wipe(); clearStickers(); caption(""); setEnd(["Daily plans", "Library", "Streams", "Ask IAm", "HomeShelf"], 4, "Try DeepKids"); }); await wait(p, 420);
  await p.evaluate(() => showEnd());
  await party("confetti(70, 1650, 100, -1.15, 0.7, 40); confetti(1010, 1650, 100, -Math.PI + 1.15, 0.7, 40)", 900, "chime");
  await party("confetti(540, 760, 150, -Math.PI / 2, Math.PI * 2, 28)", 2700, "pop");
  await wait(p, 300); await say("end", 1500);
  await c.close(); await b.close();
  fs.writeFileSync(path.join(OUT, "streams.start"), String(start));
  fs.writeFileSync(path.join(OUT, "timeline.json"), JSON.stringify({ voice: marks, sfx }, null, 1));
})();
