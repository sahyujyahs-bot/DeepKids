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
  const heads = () =>
    p.evaluate(() => [...document.querySelectorAll(".dkgh")].map((x) => x.querySelector("b").textContent));
  const areas = await heads();
  for (const a of ["Biology", "Chemistry", "Physics", "Environmental science"])
    if (!areas.includes(a)) bad.push("no group for " + a);
  if (await p.$(".fxucard")) bad.push("units show before any group is opened");
  const y0 = await p.evaluate(() => (window.scrollTo(0, 300), scrollY));
  for (const a of areas) {
    await p.evaluate(
      (a) => [...document.querySelectorAll(".dkgh")].find((x) => x.querySelector("b").textContent === a).click(),
      a,
    );
    await p.waitForTimeout(120);
  }
  if ((await p.evaluate(() => scrollY)) !== y0) bad.push("opening a group moved the page");
  const tops = await p.evaluate(() => document.querySelectorAll(".dkt .dkgh").length);
  if (!tops) bad.push("no topic groups inside the areas");
  await p.evaluate(() => document.querySelector(".dkt .dkgh").click());
  await p.waitForTimeout(150);
  if (!(await p.$(".fxucard"))) bad.push("opening a topic shows no units");
  await p.evaluate(() => document.querySelector(".dkt .dkgh").click());
  await p.waitForTimeout(150);
  if (await p.$(".fxucard")) bad.push("a topic does not close");
  await p.evaluate(() => document.querySelector('[data-act="bl"][data-l="3"]').click());
  await p.waitForTimeout(200);
  if ((await heads()).length < 4) bad.push("Level 3: groups missing");
  if (errs.length) bad.push("page errors: " + errs.join("; "));
  console.log(bad.join("\n"));
  console.log(
    bad.length ? `libsubject: ${bad.length} problem(s)` : "libsubject: subject areas, topics and levels all show",
  );
  await b.close();
  process.exit(bad.length ? 1 : 0);
})();
