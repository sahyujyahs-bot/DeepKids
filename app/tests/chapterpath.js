/* A board-track chapter is one page: every part with its questions, activities and worksheets, no tabs, and the extras
   (worksheets…) open and come back. */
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
  if (!(await on(".cpart"))) bad.push("the chapter page shows no parts");
  if (await on("#sheetBody .seg")) bad.push("the chapter still shows a row of tabs");
  if ((await p.$$(".cpi .cptag.deep")).length < 3) bad.push("the page has fewer than 3 go-deeper items");
  if ((await p.$$(".cpi .cptag.stick")).length < 3) bad.push("the page has fewer than 3 make-it-stick items");
  if (!(await on(".cpi .cpq"))) bad.push("no question is shown");
  if (!(await on("header.fxhd .fximg"))) bad.push("the chapter has no picture");
  if (await on(".cptagkey[open]")) bad.push("the tag key should start closed");
  await p.click('.cpfilter [data-f="ws"]');
  if (!(await on('.cpi [data-act="ws"]'))) bad.push("the worksheet has no open button");
  if (!(await on('.cpi [data-act="wspackprint"]'))) bad.push("the worksheet has no Print button");
  await p.click('.cpfilter [data-f="do"]');
  await p.click(".cpi h3 + details.cpread summary");
  if (!(await on(".cpi details[open] ol"))) bad.push("Steps does not open the steps");
  if (await on('[data-act="logk"], [data-act="qnext"]'))
    bad.push("the chapter still has the old log and queue buttons");
  await p.click('[data-act="cpdone"]');
  if (!(await p.textContent('[data-act="cpdone"]')).includes("Marked as done"))
    bad.push("the done button does not mark the chapter");
  await p.click('[data-act="cpdone"]');
  if ((await p.textContent('[data-act="cpdone"]')).includes("Marked as done"))
    bad.push("the done button does not unmark the chapter");
  if (await on('.cpfilter [data-f=""]')) bad.push("the All tab is still there");
  await p.click('.cpfilter [data-f="ws"]');
  await p.evaluate(() => (sheet.scrollTop = 400));
  const before = await p.evaluate(() => sheet.scrollTop);
  await p.evaluate(() => document.querySelector('.cpi [data-act="ws"]').click());
  await p.waitForTimeout(400);
  await p.click("#sheetClose");
  await p.waitForTimeout(600);
  const after = await p.evaluate(() => sheet.scrollTop);
  if (!before || Math.abs(after - before) > 40)
    bad.push(`going back from a worksheet lost the place (${before} to ${after})`);
  await p.click('.cpfilter [data-f="quiz"]');
  if (!(await on(".cpcheck details"))) bad.push("the Quiz tab shows no questions");
  await p.click('.cpfilter [data-f="res"]');
  if (!(await on(".cplink"))) bad.push("the Links tab shows no links");
  await p.click('.cpfilter [data-f="ask"]');
  if (!(await on(".cpart"))) bad.push("back to All does not show the parts");
  await p.evaluate(() => openSheet({ mode: "chapter", k: "ncert|sci|3|8" }));
  await p.click('.cpfilter [data-f="vid"]');
  if (!(await on(".fxvid .fxb"))) bad.push("a chapter video has no Play here button");
  await p.click(".fxvid .fxb");
  if (!(await on(".fxvid iframe"))) bad.push("Play here does not show the player");
  if (errs.length) bad.push("page errors " + errs.join(" | "));
  await b.close();
  console.log(bad.length ? "chapterpath FAIL\n" + bad.join("\n") : "chapterpath ok");
  process.exit(bad.length ? 1 : 0);
})();
