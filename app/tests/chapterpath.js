/* A board-track chapter is one path: the next part is open with a Start button, a part shows its steps, Done moves the
   path on to the next part, and the extras (worksheets…) open and come back. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [],
    K = "ncert|math|1|1";
  const p = await b.newPage({ viewport: { width: 400, height: 1200 } });
  const errs = [];
  p.on("pageerror", (e) => errs.push(e.message.slice(0, 120)));
  await p.goto(URL);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "P");
  await p.click('[data-act="login"]');
  await p.waitForSelector("#obName");
  await p.fill("#obName", "Kid");
  await p.click('[data-age="7"]');
  await p.click('[data-obtrack="board"]');
  await p.waitForTimeout(300);
  if ((await p.getAttribute('[data-obb="ncert"]', "aria-pressed")) !== "true") await p.click('[data-obb="ncert"]');
  for (let i = 0; i < 4 && (await p.evaluate(() => !!ob)); i++) {
    await p.click('[data-ob="next"],[data-ob="done"],[data-ob="finish"]').catch(() => {});
    await p.waitForTimeout(500);
  }
  await p.evaluate((k) => {
    S.guide = { on: false };
    document.getElementById("guide")?.remove();
    openSheet({ mode: "chapter", k });
  }, K);
  const on = (sel) => p.$(sel).then((x) => !!x);
  if (!(await on(".cpn.now"))) bad.push("the path has no open next part");
  if (await on("#sheetBody .seg")) bad.push("the chapter still shows a row of tabs");
  await p.click(".cpn.now button");
  if (!(await on(".cps"))) bad.push("Start Part 1 does not show the part's steps");
  const before = await p.evaluate((k) => done(k), K);
  await p.click('[data-act="partdone"]');
  await p.waitForTimeout(400);
  if ((await p.evaluate((k) => done(k), K)) !== before + 1) bad.push("Done with the part does not count a session");
  if (!(await on(".cpn.now[data-n='2']"))) bad.push("after Part 1, Part 2 is not the open one");
  await p.click('.cpcard[data-t="ws"]');
  if (!(await on(".cpback"))) bad.push("an extra has no way back");
  await p.click(".cpback");
  if (!(await on(".cppath"))) bad.push("back from an extra does not return to the path");
  await p.evaluate(() => openSheet({ mode: "chapter", k: "ncert|sci|3|8" }));
  await p.click('.cpcard[data-t="vid"]');
  if (!(await on(".fxvid .fxb"))) bad.push("a chapter video has no Play here button");
  await p.click(".fxvid .fxb");
  if (!(await on(".fxvid iframe"))) bad.push("Play here does not show the player");
  if (errs.length) bad.push("page errors " + errs.join(" | "));
  await b.close();
  console.log(bad.length ? "chapterpath FAIL\n" + bad.join("\n") : "chapterpath ok");
  process.exit(bad.length ? 1 : 0);
})();
