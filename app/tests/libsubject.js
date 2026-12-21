/* The Library's DeepKids units are grouped by subject area (Biology, Physics, Chemistry, Environmental science…) and topic, with a level filter. */
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 390, height: 860 } })).newPage();
  const errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(400);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "P");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(400);
  await p.fill("#obName", "Kid");
  await p.click('[data-age="8"]');
  await p.waitForTimeout(250);
  await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) {
    const n = await p.$('[data-ob="next"],[data-ob="done"],[data-ob="finish"]');
    if (!n) break;
    await n.click();
    await p.waitForTimeout(250);
  }
  await p.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
  });
  await p.click('#nav button:has-text("Library")');
  await p.waitForTimeout(400);
  const bad = [];
  const state = () =>
    p.evaluate(() => ({
      view: document.querySelector('[data-act="dkv"][aria-pressed="true"]')?.textContent,
      areas: [...document.querySelectorAll('[data-act="dka"]')].map((x) => x.textContent.trim()),
      topics: [...document.querySelectorAll(".fxsh")].length,
      units: document.querySelectorAll(".fxucard").length,
    }));
  await p.evaluate(() => document.querySelector('[data-act="lfilt"]')?.click());
  await p.waitForTimeout(200);
  let s = await state();
  if (s.view !== "By subject") bad.push("By subject is not the default view: " + s.view);
  for (const a of ["Biology", "Chemistry", "Physics", "Environmental science"])
    if (!s.areas.some((x) => x.startsWith(a))) bad.push("no area chip for " + a);
  for (const a of s.areas) {
    await p.evaluate((a) => document.querySelector(`[data-act="dka"][data-a="${a}"]`).click(), a.replace(/ \d+$/, ""));
    await p.waitForTimeout(150);
    s = await state();
    if (!s.units || !s.topics) bad.push(`${a}: nothing shown`);
  }
  await p.evaluate(() => document.querySelector('[data-act="dkl"][data-l="3"]').click());
  await p.waitForTimeout(150);
  s = await state();
  if (!s.units) bad.push("Level 3: nothing shown");
  await p.evaluate(() => document.querySelector('[data-act="dkv"][data-v="level"]').click());
  await p.waitForTimeout(150);
  s = await state();
  if (s.view !== "By level" || !s.units) bad.push("By level view broke");
  if (errs.length) bad.push("page errors: " + errs.join("; "));
  console.log(bad.join("\n"));
  console.log(bad.length ? `libsubject: ${bad.length} problem(s)` : "libsubject: subject areas, topics and levels all show");
  await b.close();
  process.exit(bad.length ? 1 : 0);
})();
