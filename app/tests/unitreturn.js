/* On a big screen a unit opened from a sheet (What this taught → a linked topic) is not a pop-up. Closing it with the
   close button or with the back icon beside the logo brings back the sheet it was opened from. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 1300, height: 900 } });
  const errs = [];
  p.on("pageerror", (e) => errs.push(e.message.slice(0, 120)));
  await p.goto(URL);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "P");
  await p.click('[data-act="login"]');
  await p.waitForSelector("#obName");
  await p.fill("#obName", "Kid");
  await p.click('[data-age="8"]');
  await p.click('[data-ob="next"],[data-ob="done"],[data-ob="finish"]').catch(() => {});
  await p.waitForTimeout(800);
  await p.evaluate(() => {
    S.guide = { on: false };
    document.getElementById("guide")?.remove();
    lifeSt().push({
      id: "t1",
      kind: "did",
      title: "cooked okra",
      date: today,
      mins: 30,
      links: [{ k: "unit|sci.air.air-around-us.L1", why: "heat" }],
      queued: [],
    });
    tab = "journey";
    render();
  });
  const sheetUp = () => p.evaluate(() => sheet.open && ui.sheet?.mode === "moment");
  const unitUp = () => p.evaluate(() => !!document.getElementById("fxDlg")?.open);
  for (const how of ["close button", "back icon"]) {
    await p.evaluate(() => openSheet({ mode: "moment", id: "t1" }));
    await p.click(".lifeopen");
    await p.waitForFunction(() => document.getElementById("fxDlg")?.open);
    if (await sheetUp()) bad.push(how + ": the sheet stayed open under the unit");
    if (how === "close button") await p.click('#fxDlg [data-fx="close"]');
    else await p.click("#backTop");
    await p.waitForTimeout(300);
    if (await unitUp()) bad.push(how + ": the unit did not close");
    if (!(await sheetUp())) bad.push(how + ": the sheet it was opened from did not come back");
    await p.evaluate(() => sheet.open && sheet.close());
  }
  if (errs.length) bad.push("page errors " + errs.join(" | "));
  await b.close();
  console.log(bad.length ? "unitreturn FAIL\n" + bad.join("\n") : "unitreturn ok");
  process.exit(bad.length ? 1 : 0);
})();
