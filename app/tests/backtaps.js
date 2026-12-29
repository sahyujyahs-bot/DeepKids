/* Back and Close, tapped the way a child taps: twice, quickly, on a slow phone, and with the browser's own Back and Forward.
   One tap goes one step; a double tap never leaves the app or skips a screen.   node backtaps.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 390, height: 800 } });
  let bad = 0;
  const say = (ok, m, x) => {
    if (!ok) bad++;
    console.log(`backtaps ${m}: ${ok ? "ok" : "FAIL " + JSON.stringify(x)}`);
  };
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (q) => q.abort(),
  );
  const start = async () => {
    await p.goto("about:blank");
    await p.goto(URL);
    await p.evaluate(() => {
      ACC = "t1";
      lsSet("dk-acct", "t1");
      S = {
        ...fresh(),
        child: "Anu",
        age: 8,
        setup: true,
        board: "combined",
        boards: [],
        subjects: ["sci"],
        levels: { sci: 3 },
        guide: { on: false },
        welcomed: 1,
      };
      commit();
    });
    await p.reload();
    await p.waitForTimeout(400);
    await p.click('#nav [data-tab="today"]');
    await p.evaluate(() => (navHist = [])); // the visit starts on Today
    await p.waitForTimeout(100);
  };
  const at = () =>
      p.evaluate(() => [tab, ui.sheet?.mode || "", navHist.length].join()).catch(() => "left the app: " + p.url()),
    tapTab = async (t) => {
      await p.click(`#nav [data-tab="${t}"]`);
      await p.waitForTimeout(80);
    },
    sheetOn = async (m, s) => {
      await p.evaluate(([m, s]) => openSheet({ mode: m, s }), [m, s]);
      await p.waitForTimeout(150);
    };
  // a double tap on Close, on a sheet and on a page
  await start();
  await tapTab("journey");
  const one = await at();
  await sheetOn("sky", "Biology");
  await p.dblclick("#sheetClose");
  await p.waitForTimeout(500);
  say((await at()) === one, "a double tap on Close closes one thing", [one, await at()]);
  await start();
  await sheetOn("profile");
  await p.evaluate(() => (goBack(), goBack(), goBack()));
  await p.waitForTimeout(500);
  say((await at()) === "today,,0", "three quick Backs from the first page stay in the app", await at());
  // a phone too busy to answer at once
  await start();
  await tapTab("journey");
  await tapTab("library");
  await tapTab("stream");
  await p.evaluate(() => {
    goBack();
    const t = Date.now();
    while (Date.now() - t < 600);
  });
  await p.waitForTimeout(600);
  say((await at()).startsWith("library"), "one Back on a slow phone goes one step", await at());
  // the browser's own buttons
  await p.goBack({ waitUntil: "commit" }).catch(() => {});
  await p.waitForTimeout(300);
  say((await at()).startsWith("journey"), "the browser's Back goes one step", await at());
  await p.evaluate(() => history.forward());
  await p.waitForTimeout(300);
  say((await at()).startsWith("journey"), "the browser's Forward never goes back", await at());
  await p.evaluate(() => history.go(-2));
  await p.waitForTimeout(300);
  say((await at()).startsWith("today"), "two steps at once in the browser go two steps", await at());
  // opened again in the middle: Back still works for what is opened after
  await start();
  await tapTab("journey");
  await tapTab("library");
  await p.reload();
  await p.waitForTimeout(400);
  await tapTab("stream");
  await p.evaluate(() => goBack());
  await p.waitForTimeout(400);
  say((await at()).startsWith("library"), "after opening the app again, Back goes one step", await at());
  // every section inside a tab is a step of its own, and the trail at the top goes to the tab's first section
  const pressed = () => p.evaluate(() => document.querySelector("#main .segmain [aria-pressed=true]")?.textContent),
    tapSeg = async (v) => {
      await p.click(`#main .segmain [data-v="${v}"]`);
      await p.waitForTimeout(100);
    },
    back = async () => {
      await p.click("#backTop");
      await p.waitForTimeout(400);
    };
  await start();
  await tapTab("week");
  await tapSeg("cal");
  await tapSeg("shop");
  await tapSeg("shop"); // tapped again: nothing changes, so no step
  await back();
  say((await pressed()) === "Calendar", "Back from Shopping shows Calendar", await pressed());
  await back();
  say((await pressed()) === "Planner", "Back from Calendar shows Planner", await pressed());
  await back();
  say((await at()).startsWith("today"), "Back from Planner shows Today", await at());
  await tapTab("week");
  await tapSeg("cal");
  await p.click('#fxcrumb [data-crumb="0"]');
  await p.waitForTimeout(100);
  say((await pressed()) === "Planner", "the Plan link above the title goes to Planner", await pressed());
  await back();
  say((await pressed()) === "Calendar", "and Back from there shows Calendar", await pressed());
  await start();
  await tapTab("journey");
  await tapSeg("time");
  await back();
  say((await pressed()) === "Overview", "Back from Time in Progress shows Overview", await pressed());
  // a page left by tapping the tab it was opened from
  await start();
  await sheetOn("games");
  await tapTab("today");
  await back();
  say((await at()).startsWith("today,games"), "Back after leaving a page by its tab shows the page again", await at());
  // the kind of lessons chosen in the Library
  await start();
  await tapTab("library");
  const lib = () => p.evaluate(() => [ui.lt || "topics", ui.btrack || "", ui.bb || ""].join());
  const first = await lib();
  await p.evaluate(() => ACT.lt({ dataset: { t: "have" } }));
  await p.evaluate(() => ACT.btrack({ dataset: { v: "board" } }));
  await back();
  say((await lib()).startsWith("have,"), "Back in the Library goes one choice back", await lib());
  await back();
  say((await lib()) === first, "and then to its first list", [first, await lib()]);
  await b.close();
  if (bad) process.exitCode = 1;
})();
