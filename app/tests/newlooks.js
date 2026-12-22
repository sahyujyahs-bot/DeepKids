/* The time on a unit's Start button, the Up next list's handle, the night sky and the Library's Carry on card say what is true. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
  let bad = 0;
  const say = (ok, name, got = "") => {
    if (!ok) bad++;
    console.log(`newlooks ${name}: ${ok ? "ok" : "FAIL " + JSON.stringify(got)}`);
  };
  p.on("pageerror", (e) => say(false, "page error", e.message.slice(0, 160)));
  await p.goto(URL);
  await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
  await p.evaluate(() => {
    S = {
      ...fresh(),
      setup: true,
      board: "combined",
      child: "Liri",
      age: 8,
      subjects: ["sci"],
      levels: { sci: 3 },
      start: "2026-06-01",
      guide: { on: false },
    };
    ob = null;
    ACC = ACC || "guest";
    tab = "today";
    commit();
  });
  const start = (id, set) =>
    p.evaluate(
      async ([id, set]) => {
        eval(set);
        await fxOpen(id);
        await new Promise((r) => setTimeout(r, 500));
        const t = document.querySelector("#fxDlg .fxstart").textContent;
        fxClose();
        return t;
      },
      [id, set],
    );
  const [A, B] = await p.evaluate(() =>
    plannedUnits("sci")
      .slice(0, 2)
      .map((u) => u.c.unit),
  );
  let t = await start(A, "S.hpd = { sci: 0.75 }");
  say(t === "Start · 45 min today", "Start shows the family's daily minutes", t);
  t = await start(A, "S.hpd = { sci: 0.5 }");
  say(t === "Start · 30 min today", "it follows Plan settings", t);
  t = await start(A, `fxSt().day[${JSON.stringify(B)}] = { [today]: 1200 }`);
  say(t === "Start · 10 min today", "less what was done today in the subject", t);
  t = await start(A, `fxSt().day[${JSON.stringify(B)}] = { [today]: 1800 }`);
  say(t === "Start", "no time once the day's is used", t);
  // every part of the path but the first one is done, so only that part's minutes are left
  const path = await p.evaluate(async (id) => {
    await fxOpen(id);
    await new Promise((r) => setTimeout(r, 500));
    const L = fxTabOrder(FXU, FXALL.sections, "main").map((i) => FXALL.sections[i].id);
    fxClose();
    return L;
  }, A);
  t = await start(
    A,
    `fxSt().day = {}; fxSt().done[${JSON.stringify(A)}] = ${JSON.stringify(Object.fromEntries(path.slice(1).map((x) => ["man:" + x, "2026-01-01"])))}`,
  );
  say(/^Continue · (5|10|15|20|25) min today$/.test(t), "never more than what is left in the unit", t);
  t = await start(A, `fxSt().done[${JSON.stringify(A)}]["unit:man"] = today`);
  say(t === "Look at it again", "a finished unit is not started again", t);
  // Up next: the handle's buttons move a lesson, and the list is in the order of the calendar
  const q = await p.evaluate(() => {
    tab = "week";
    ui.seg = { week: "next" };
    ui.tq = "les";
    render();
    const rows = () => [...document.querySelectorAll(".qlist .qrow2")].map((x) => x.dataset.r),
      was = rows(),
      dates = (first) => schedule("sci", 60).map((x) => "les:" + x.u.k)[0] === first;
    document.querySelectorAll('[data-act="qmove"]')[2].click();
    document.querySelector('.qacts [data-act="qmv"][data-d="-1"]').click();
    const up = rows();
    qPlace(
      "sci",
      "unit|" +
        Object.keys(DATA.units).find(
          (id) =>
            id.startsWith("sci.") &&
            id.endsWith("L3") &&
            !was.includes("les:unit|" + id) &&
            statusOf("unit|" + id) === "none",
        ),
      "first",
    );
    commit();
    const far = rows();
    return { moved: up[1] === was[2] && up[2] === was[1], order: dates(far[0]), changed: far[0] !== up[0] };
  });
  say(q.moved, "Up moves a lesson one place", q);
  say(q.order && q.changed, "a lesson put first is first in the list and on the calendar", q);
  // the sky and Carry on
  const s = await p.evaluate(() => {
    const done = Object.keys(DATA.units)
      .filter((id) => /^sci\..*L[24]$/.test(id))
      .slice(0, 5);
    done.forEach((id) => (fxSt().done[id] = { "unit:man": today }));
    fxSt().time["x"] = {};
    const g = plannedUnits("sci").find((u) => statusOf(u.k) === "none").c.unit;
    fxSt().time[g] = { [DATA.units[g].parts[0][0]]: 90 };
    fxSt().day[g] = { [today]: 90 };
    tab = "journey";
    ui.seg.journey = "overview";
    commit();
    const lit = document.querySelectorAll(".skyc .on").length,
      all = Object.keys(fxSt().done).filter((id) => rank[statusOf("unit|" + id)] >= 2).length,
      head = document.querySelector(".skybox h2").textContent;
    document.querySelector(".skyc").click();
    const list = document.querySelectorAll(".lessonrow").length;
    if (sheet.open) sheet.close();
    tab = "library";
    ui.lt = "topics";
    render();
    return { lit, all, head, list, card: document.querySelector(".bigcard")?.dataset.k === "unit|" + g };
  });
  say(s.lit === s.all && s.head === `${s.all} stars lit`, "a star for every finished lesson, planned or not", s);
  say(s.list > 0, "a cluster opens to its lessons", s);
  say(s.card, "the Library carries on with the unit worked on last", s);
  await b.close();
  process.exit(bad ? 1 : 0);
})();
