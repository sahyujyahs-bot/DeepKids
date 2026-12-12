/* Small things a new family trips over: the first-week guide names the unit's own subject; the screen for tomorrow says
   tomorrow's date; the school report counts DeepKids units; topics added from something the child did go to the end of the
   queue and push nothing back; an earlier-class unit says it is a foundation; the "of N" in the school comparison does not move
   when a family adds a topic; a unit's days are sessions, a chapter's days are parts. */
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
  const first = await p.evaluate(() => {
    const u = lessonsOn(today).find((l) => l.u.board === "unit").u;
    return { id: u.k.replace("unit|", ""), subj: u.subj, name: SUBJ[u.subj].toLowerCase() };
  });
  // 1. the first-week guide says what the unit is
  const g = await p.evaluate(() => wk1Lesson("")[0]);
  check(
    "the first-week guide names the unit's subject (" + first.name + "): " + g.slice(0, 40),
    new RegExp("Start with an? " + first.name + " unit").test(g),
  );
  // 2. tomorrow's screen
  const tm = await p.evaluate(() => {
    ui.tday = addDays(today, 1);
    tab = "today";
    render();
    const h = document.querySelector(".thero").innerText;
    const r = { h, today: shortDate(), tomorrow: shortDate(addDays(today, 1)) };
    ui.tday = null;
    return r;
  });
  check(
    "tomorrow's screen says tomorrow's date (" + tm.tomorrow + ")",
    tm.h.includes(tm.tomorrow) && !tm.h.includes(tm.today),
  );
  check(
    "and what is planned, not today's done count",
    /planned|nothing planned/.test(tm.h) && !/of \d+ done/.test(tm.h),
  );
  // 3. the school report counts a DeepKids unit that was worked on
  const sr = await p.evaluate((f) => {
    const u = unitBy("unit|" + f.id);
    fxSt().done[f.id] = fxSt().done[f.id] || {};
    fxDays(u)[0]
      .slice(0, 2)
      .forEach((q) => (fxSt().done[f.id]["man:" + q[0]] = 1));
    fxStamp(f.id);
    save();
    const D = schoolData(),
      s = D.subs.find((x) => x.s === u.subj);
    return { chapters: s ? s.L.length : 0, board: BOARDN[u.board] };
  }, first);
  check(
    "the school report lists a DeepKids unit worked on (" + sr.chapters + ", " + sr.board + ")",
    sr.chapters >= 1 && sr.board === "DeepKids unit",
  );
  // 4. foundation: a Class 1 unit in a Class 3 plan says so
  const fd = await p.evaluate((f) => {
    const u = unitBy("unit|" + f.id);
    tab = "today";
    render();
    return { level: u.level, chosen: S.levels[u.subj], text: document.getElementById("main").innerText };
  }, first);
  if (fd.level < fd.chosen)
    check("an earlier-class unit says it is a foundation unit", /FOUNDATION · CLASS \d/i.test(fd.text));
  else check("(this plan's first unit is not from an earlier class)", true);
  // 5. a topic linked to something the child did comes after what is already started, and pushes nothing back
  const q = await p.evaluate(() => {
    const s = "sci",
      order = () => [...new Set(schedule(s, 400).map((x) => x.u.k))],
      u0 = order()[0].replace("unit|", ""),
      D = (fxSt().done[u0] = fxSt().done[u0] || {});
    D["open:intro"] = today; // the first science unit is started, not finished
    _planMemo = null;
    const before = order(),
      cand = Object.values(DATA.units).find(
        (d) =>
          d.id.startsWith("sci.") &&
          d.id.endsWith(".L" + S.levels[s]) &&
          !before.includes("unit|" + d.id) &&
          !(S.next?.[s] || []).includes("unit|" + d.id),
      ),
      k = "unit|" + cand.id,
      started = before.filter((x) => statusOf(x) === "learning"),
      msg = qLinked([unitBy(k)]),
      after = order();
    return {
      started: started.length,
      pos: after.indexOf(k),
      same: JSON.stringify(after.filter((x) => x !== k).slice(0, 12)) === JSON.stringify(before.slice(0, 12)),
      msg,
    };
  });
  check(
    "a linked topic comes right after what is started and pushes nothing back (place " +
      q.pos +
      ", " +
      q.started +
      " started): " +
      q.msg,
    q.started >= 1 && q.pos === q.started && q.same && /after anything already started/.test(q.msg),
  );
  // 6. the "of N" in the school comparison does not move when a topic is added
  const oc = await p.evaluate(() => {
    const total = () => (onTrackView().match(/The total is the (\d+) topics/) || [])[1];
    const before = total(),
      s = S.subjects.includes("math") ? "math" : S.subjects[0],
      cand = Object.values(DATA.units).find(
        (d) => d.id.startsWith(s + ".") && !plannedUnits(s).some((u) => u.k === "unit|" + d.id),
      );
    if (cand) planLesson(s, "unit|" + cand.id);
    return { before, after: total(), added: !!cand };
  });
  check(
    "adding a topic leaves the school comparison's total alone (" + oc.before + " -> " + oc.after + ")",
    oc.before && oc.before === oc.after,
  );
  // 7. a unit's days are sessions, a chapter's are parts
  const pwd = await p.evaluate((f) => [pw(unitBy("unit|" + f.id)), pw({ board: "ncert" })], first);
  check("a unit's days are sessions, a chapter's are parts", pwd[0] === "Session" && pwd[1] === "Part");
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `dayfixes: ${bad} problem(s)` : "dayfixes: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
