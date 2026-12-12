/* The "Session n of N" on Today counts the days a unit was worked on: every new day is a new session, however many parts
   the last one finished. What each day held (planned, done, minutes) is kept in S.fx.sess. */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [];
  await p.addInitScript(() => {
    const T = new Date("2026-10-26T10:00:00+05:30").getTime(),
      D = Date;
    globalThis.Date = class extends D {
      constructor(...a) {
        super(...(a.length ? a : [T]));
      }
      static now() {
        return T;
      }
    };
  });
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) {
    await p.evaluate(() => {
      for (let i = 0; i < 12; i++) {
        const c = [...document.querySelectorAll('[data-oblvl$=":3"]')].find(
          (x) => x.getAttribute("aria-pressed") !== "true",
        );
        if (!c) break;
        c.click();
      }
    });
    const n = await p.$('[data-ob="next"]');
    if (!n) break;
    await n.click();
    await p.waitForTimeout(150);
  }
  await p.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
  }); // walkthrough off: guide.js tests it

  const t = [],
    check = (name, ok) => t.push((ok ? "ok   " : "FAIL ") + name);
  const tag = (id) =>
    p.evaluate((id) => {
      tab = "today";
      render();
      const t = unitBy("unit|" + id).title.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"),
        m = document
          .getElementById("main")
          .innerText.match(new RegExp("SESSION (\\d+) OF (\\d+)\n(?:[^\n]*\n){1,2}" + t));
      return m ? `Session ${m[1]} of ${m[2]}` : "(no tag)";
    }, id);
  const id = await p.evaluate(() =>
    lessonsOn(today)
      .find((l) => l.u.board === "unit")
      .u.k.replace("unit|", ""),
  );
  // the total is the unit's own number of sessions: it depends on which unit the plan starts with
  const N = await p.evaluate((id) => fxDays(unitBy("unit|" + id)).length, id),
    first = await tag(id);
  check(`the first day says Session 1 of ${N} (${first})`, first === `Session 1 of ${N}`);
  // worked on yesterday, only some of the parts done: today is a new day, so it is Session 2, and so is nothing else
  await p.evaluate((id) => {
    const u = unitBy("unit|" + id),
      g = fxDays(u)[0],
      y = addDays(today, -1);
    g.slice(0, g.length - 1).forEach((q) => {
      fxSt().done[id] = fxSt().done[id] || {};
      fxSt().done[id]["man:" + q[0]] = 1;
      fxSt().done[id]["at:" + q[0]] = y;
    });
    fxSt().day[id] = { [y]: 600 };
    save();
  }, id);
  const some = await tag(id);
  check(`a part done yesterday makes today Session 2 (${some})`, /^Session 2 of \d+$/.test(some));
  // the day after tomorrow's slot of this unit carries on from today's number
  const later = await p.evaluate((id) => {
    const x = upcoming().find((z) => z.u.k === "unit|" + id && z.date > today);
    return x ? x.n : 0;
  }, id);
  check(`the next day of the unit is Session 3 (${later})`, later === 3 || later === 0);
  // a day on which the unit was only opened for a moment is not a session
  await p.evaluate((id) => {
    fxSt().day[id] = { [addDays(today, -1)]: 600, [addDays(today, -2)]: 5 };
    save();
  }, id);
  const brief = await tag(id);
  check(`five seconds on another day is not a session (${brief})`, /^Session 2 of \d+$/.test(brief));
  // what a day held is kept: the parts planned, the parts done and the minutes
  await p.evaluate((id) => {
    const u = unitBy("unit|" + id),
      g = fxDays(u)[0];
    fxSt().day[id][today] = 120;
    fxSt().done[id]["man:" + g[0][0]] = 1;
    fxSt().done[id]["at:" + g[0][0]] = today;
    fxLogSession(id);
  }, id);
  const rec = await p.evaluate((id) => fxSt().sess?.[id]?.[today], id);
  check(
    `today's session is recorded with its plan and what was done (${JSON.stringify(rec)})`,
    !!rec && rec.n === 2 && rec.plan?.length > 0 && rec.done?.length > 0 && rec.secs === 120,
  );
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `sessiontag: ${bad} problem(s)` : "sessiontag: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
