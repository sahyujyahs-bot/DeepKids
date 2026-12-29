/* The reminders bell (a plan that is due, a to-do with no day, shopping not yet marked), the profile picture on the same
   bar, the home-shelf card with lessons to add to the plan, and the interests in Profile set out in folding sets. */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 390, height: 900 } })).newPage(),
    errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.addInitScript(() => {
    if (sessionStorage.getItem("dk-t")) return;
    sessionStorage.setItem("dk-t", "1");
    localStorage.setItem("dk-acct", "919876543210");
    const t = new Date().toISOString().slice(0, 10);
    localStorage.setItem(
      "dk-state-919876543210",
      JSON.stringify({
        setup: true,
        board: "combined",
        boards: [],
        child: "Mira",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        picked: { sci: 1 },
        inv: [{ id: "i1", name: "EscapeGravity", cat: "game" }],
        todos: [{ id: "t1", title: "Buy chart paper", who: "you", date: "", done: false }],
        events: [{ id: "e1", title: "Dentist", kind: "other", date: t, start: "00:01", end: "00:30", rep: "once" }],
      }),
    );
  });
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup");
  const fails = [];
  const check = (name, ok) => ok || fails.push(name);
  await p.evaluate(() => {
    S.guide = { on: false };
    document.getElementById("guide")?.remove();
    render();
  });
  await p.waitForTimeout(400);
  check("the bell counts a due plan, an open to-do and shopping", +(await p.textContent(".remnum")) >= 3);
  check("the profile button shows a picture", (await p.locator("#me .avatar").count()) === 1);
  await p.click("#remBtn");
  await p.waitForTimeout(400);
  check(
    "every row starts closed, and the last one is seen without scrolling",
    await p.evaluate(() => {
      const D = [...document.querySelectorAll(".remlist > details")];
      return D.length >= 3 && D.every((d) => !d.open) && D.at(-1).getBoundingClientRect().bottom < innerHeight;
    }),
  );
  for (const s of await p.locator(".remlist > details > summary").all()) await s.click();
  const txt = await p.locator("#sheetBody").innerText();
  check(
    "reminders list Now, To-dos and Shopping",
    /Now/.test(txt) && /Buy chart paper/.test(txt) && /(Tomorrow|This week|Next week): \d+ to buy/.test(txt),
  );
  await p.click('[data-act="remok"]');
  await p.waitForTimeout(300);
  check("Got it takes the due plan off the Now list", !/Now/.test(await p.locator("#sheetBody").innerText()));
  check("a tap inside leaves the other rows open", (await p.locator('[data-fold="rem-todo"][open]').count()) === 1);
  await p.evaluate(() => {
    sheet.close();
    ui.sheet = null;
    tab = "library";
    ui.lt = "have";
    render();
  });
  await p.waitForTimeout(400);
  check("EscapeGravity finds its lessons by name", (await p.evaluate(() => (shelfUse().i1 || []).length)) > 0);
  await p.locator(".thing details summary").first().click();
  check(
    "a lesson not in the plan can be added from the shelf card",
    (await p.locator(".thing [data-act=qpick]").count()) > 0,
  );
  await p.evaluate(() => {
    ui.prof = "child";
    openSheet({ mode: "profile" });
  });
  await p.waitForTimeout(400);
  check("interests are three folding sets", (await p.locator('[data-act="intset"]').count()) === 3);
  await p.locator('[data-act="inttoggle"]').first().click();
  check("a chip adds the interest", (await p.evaluate(() => S.interests.length)) === 1);
  // a wide screen: the Profile keeps its menu on the left, and Today puts its cards beside the day
  await p.setViewportSize({ width: 1280, height: 900 });
  await p.waitForTimeout(400);
  check(
    "on a wide screen the Profile has a menu beside the page",
    (await p.locator(".profsplit .profnav .menurow").count()) === 6,
  );
  await p.locator('.profnav [data-p="app"]').click();
  await p.waitForTimeout(300);
  check(
    "a menu item opens its page on the right",
    (await p.locator(".profmain").innerText()).includes("Walkthrough") ||
      (await p.locator(".profmain").innerText()).includes("tips"),
  );
  await p.evaluate(() => {
    sheet.close();
    ui.sheet = null;
    tab = "today";
    render();
  });
  await p.waitForTimeout(400);
  const cols = await p.evaluate(() => {
    const a = document.querySelector(".todaygrid")?.getBoundingClientRect(),
      c = document.querySelector(".nudge, .nightbar")?.getBoundingClientRect();
    return a && c ? c.top > a.bottom - 5 : false;
  });
  check("on a wide screen Today's cards come after the day, not above it", cols);
  check("no errors", !errs.length);
  console.log(fails.length ? "reminders: FAILED " + fails.join("; ") : "reminders: all ok", errs.join(" "));
  await b.close();
  process.exit(fails.length ? 1 : 0);
})();
