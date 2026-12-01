/* The "Session n of N" on Today counts a unit's parts done, not the days logged: parts done over several days move it on,
   a few parts of a session leave it where it is, and the total never changes. */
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
  await p.click('[data-b="combined"]');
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
        m = document.getElementById("main").innerText.match(new RegExp("SESSION (\\d+) OF (\\d+)\n(?:[^\n]*\n){1,2}" + t));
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
  // all but one part of the first session done on an earlier day: still session 1, same total
  await p.evaluate((id) => {
    const u = unitBy("unit|" + id),
      g = fxDays(u)[0];
    g.slice(0, g.length - 1).forEach((q) => {
      fxSt().done[id] = fxSt().done[id] || {};
      fxSt().done[id]["man:" + q[0]] = 1;
      fxSt().done[id]["at:" + q[0]] = addDays(today, -1);
    });
    save();
  }, id);
  const some = await tag(id);
  check(`all but one part of the first session done: still Session 1 of ${N} (${some})`, some === `Session 1 of ${N}`);
  // the whole first session done over two days, nothing logged: it is session 2
  await p.evaluate((id) => {
    const u = unitBy("unit|" + id),
      g = fxDays(u)[0];
    g.forEach((q) => {
      fxSt().done[id]["man:" + q[0]] = 1;
      fxSt().done[id]["at:" + q[0]] = addDays(today, -1);
    });
    save();
  }, id);
  const next = await tag(id);
  check(`the first session's parts done over two days: Session 2 of ${N} (${next})`, next === `Session 2 of ${N}`);
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `sessiontag: ${bad} problem(s)` : "sessiontag: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
