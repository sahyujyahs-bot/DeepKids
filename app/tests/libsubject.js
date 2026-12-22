/* The Library's DeepKids units are grouped by subject area (Biology, Physics, Chemistry, Environmental science…) and topic; each group opens and closes. The filters are the original ones. */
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
  await p.evaluate(() => document.querySelector('[data-act="lfilt"]')?.click());
  await p.waitForTimeout(200);
  if (await p.$('[data-act="dkv"][data-v="subject"], [data-act="dka"]'))
    bad.push("a subject view or area filter is back");
  const tiles = () =>
      p.evaluate(() => [...document.querySelectorAll('[data-act="btopic"] b')].map((x) => x.textContent)),
    tap = async (sel) => {
      await p.evaluate((sel) => document.querySelector(sel).click(), sel);
      await p.waitForTimeout(200);
    };
  const few = await tiles();
  if (few.length !== 8) bad.push("eight topics should show first, got " + few.length);
  if (await p.$(".fxucard")) bad.push("units show before any topic is opened");
  await tap('[data-act="btall"]');
  const heads = await p.evaluate(() =>
    [...document.querySelectorAll(".libpanel ~ * .fxsh, .fxsh")].map((x) => x.textContent),
  );
  for (const a of ["Biology", "Chemistry", "Physics", "Environmental science"])
    if (!heads.includes(a)) bad.push("no heading for " + a);
  const all = await tiles(),
    want = await p.evaluate(
      () =>
        DATA.ladder.sci.filter((t) =>
          t.levels.some(([l, us]) => +l === S.levels.sci && us.some(([id]) => DATA.units[id])),
        ).length,
    );
  if (all.length !== want) bad.push(`Show all: ${all.length} topics of ${want}`);
  await tap('[data-act="btopic"][data-t="Animals"]');
  if (!(await p.$(".fxucard"))) bad.push("opening a topic shows no units");
  await tap('[data-act="btopic"][data-t=""]');
  if (await p.$(".fxucard")) bad.push("a topic does not close");
  await tap('[data-act="btopic"][data-t="Animals"]');
  await p.click("#backTop");
  await p.waitForTimeout(200);
  if (await p.$(".fxucard")) bad.push("Back does not close a topic");
  await tap('[data-act="bl"][data-l="3"]');
  if ((await tiles()).length < 40) bad.push("Level 3: topics missing");
  if (errs.length) bad.push("page errors: " + errs.join("; "));
  console.log(bad.join("\n"));
  console.log(
    bad.length ? `libsubject: ${bad.length} problem(s)` : "libsubject: subject areas, topics and levels all show",
  );
  await b.close();
  process.exit(bad.length ? 1 : 0);
})();
