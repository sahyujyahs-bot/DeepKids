/* A project that runs for days, lived with the real buttons: opening its page does not start it; once started, Today says what to do on
   each of its days, a day missed waits, the plan shows tomorrow's, and the last day finishes it: History, progress and To finish follow.
   Also a one-day project, a thing to make from Streams, and a book chapter's project.   node projects.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const T0 = Date.UTC(2026, 6, 6, 5);
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 390, height: 860 } });
  let bad = 0;
  const say = (L, m) => {
    if (L.length) bad++;
    console.log(`projects ${m}: ${L.length ? "FAIL\n   " + L.join("\n   ") : "ok"}`);
  };
  p.on("pageerror", (e) => say([e.message.slice(0, 200)], "page error"));
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (q) => q.abort(),
  );
  await p.addInitScript((t0) => {
    const D = Date;
    window.__T = t0;
    window.Date = class extends D {
      constructor(...a) {
        super(...(a.length ? a : [window.__T]));
      }
      static now() {
        return window.__T;
      }
    };
  }, T0);
  await p.goto(URL);
  await p.evaluate((T0) => {
    window.family = (x) => {
      window.__T = T0;
      rollDay();
      ACC = "t";
      S = {
        ...fresh(),
        child: "Anu",
        setup: true,
        subjects: ["sci"],
        levels: { sci: 3 },
        guide: { on: false },
        welcomed: 1,
        start: today,
        ...x,
      };
      tab = "today";
      ui.sheet = null;
      commit();
    };
    window.day0 = window.day0 || today;
    window.go = (n) => {
      window.__T = T0 + n * 864e5;
      rollDay();
      commit();
    };
    window.row = (n) => dayPlan(addDays(day0, n)).find((i) => i.kind === "exps");
    // taps a button that is really on the screen
    window.tap = (sel) => {
      const e = document.querySelector(sel);
      if (e) e.click();
      return !!e;
    };
    window.itemsDone = () => doneItems().filter((x) => x.date === today).length;
    window.eq = (out, name, got, want) =>
      JSON.stringify(got) === JSON.stringify(want) ||
      out.push(`${name}: ${JSON.stringify(got)}, should be ${JSON.stringify(want)}`);
  }, T0);
  for (const unschool of [false, true]) {
    const r = await p.evaluate(async (unschool) => {
      const out = [];
      family({ board: "combined", unschool });
      const id = Object.keys(DATA.units).find(
          (id) =>
            /^sci.*L3$/.test(id) &&
            DATA.units[id].parts.some((q) => q[2] === "projects" && q[5] === 4 && q[8].length === 4),
        ),
        part = DATA.units[id].parts.find((q) => q[2] === "projects" && q[5] === 4),
        key = id + "|" + part[0],
        due = (n) => row(n) && checkIns(addDays(day0, n)).map((e) => [e.day, e.look, e.done])[0],
        rows = part[8];
      go(0);
      await fxOpen(id, false, "", "", part[0]);
      await new Promise((f) => setTimeout(f, 400));
      eq(out, "opening its page starts nothing", !!row(0), false);
      if (!tap('#fxDlg [data-act="run"]')) out.push("no Start button on its page");
      eq(out, "day 1", due(0), [1, rows[0][2], false]);
      eq(out, "tomorrow shows day 2", due(1), [2, rows[1][2], false]);
      if (!tap('#fxDlg .runcard [data-act="check"]')) out.push("no tick on its page");
      eq(out, "day 1 ticked", due(0), [1, rows[0][2], true]);
      fxClose();
      eq(out, "the project row is not there twice", dayPlan(today).filter((i) => i.id === "project").length, 0);
      go(1);
      ui.open.exps = true; // the row is folded: open it
      render();
      eq(
        out,
        "Today says what to do",
        document.getElementById("main").innerText.includes(rows[1][2].slice(0, 40)),
        true,
      );
      ui.sheet = null;
      eq(out, "in the reminders", remCheckins().length, 1);
      ACT.tlcheck({ dataset: { id: "exps", date: today } });
      eq(out, "day 2 ticked on Today", due(1), [2, rows[1][2], true]);
      eq(out, "none left in the reminders", remCheckins().length, 0);
      // day 3 is missed for three days: it waits
      go(5);
      eq(out, "a missed day waits", due(5), [3, rows[2][2], false]);
      eq(out, "and is listed as left", checksLeft().length, 1);
      eq(out, "not finished yet", workItems(true).find((x) => x.id === part[0] && x.u.c.unit === id)?.state, "going");
      ACT.check({ dataset: { key, date: today } });
      go(6);
      eq(out, "the last day", due(6), [4, rows[3][2], false]);
      ACT.check({ dataset: { key, date: today } });
      eq(out, "its last tick stays that day", due(6), [4, rows[3][2], true]);
      eq(out, "it is done", fxPS(id, part), "done");
      eq(
        out,
        "in History that day",
        doneItems()
          .filter((x) => x.title === part[1] || x.title.endsWith(part[1]) || x.sub2 === part[1])
          .map((x) => x.date),
        [today],
      );
      eq(
        out,
        "no longer to finish",
        finishItems("proj").filter((x) => x.id === part[0] && x.u.c.unit === id && !x.rest).length,
        0,
      );
      eq(
        out,
        "each day is a day of learning",
        [0, 1, 5, 6].map((n) => ((x) => !!x && learnt(x))(trackData()[addDays(day0, n)])),
        [true, true, true, true],
      );
      // the last tick taken back, and given again
      ACT.check({ dataset: { key, date: today } });
      eq(out, "taken back", [fxPS(id, part), due(6)], ["going", [4, rows[3][2], false]]);
      ACT.check({ dataset: { key, date: today } });
      go(7);
      eq(out, "gone the next day", row(7), undefined);
      return out;
    }, unschool);
    say(r, `four days, ${unschool ? "Unschooling" : "DeepKids track"}`);
  }
  for (const board of ["combined", "ncert"]) {
    const r = await p.evaluate((board) => {
      const out = [];
      family({ board, levels: { sci: 3 } });
      go(0);
      if (board === "ncert") {
        const u = plannedUnits("sci").find((x) => x.c?.p);
        S.log = [];
        for (let n = 1; n < 4; n++) logSession(u, "plan", n);
        commit();
      }
      const it = dayPlan(today).find((i) => i.id === "project");
      if (!it) return ["no project on Today"];
      const ref = it.pj.u.k + "|" + it.pj.id;
      ACT.tlcheck({ dataset: { id: "project", date: today } });
      if (it.pj.days > 1) {
        eq(
          out,
          "one that takes days is started, not finished",
          [running(it.pj.u.c.unit + "|" + it.pj.id), itemsDone()],
          [true, 0],
        );
        eq(
          out,
          "and its first day is on Today",
          checkIns(today).map((e) => [e.day, e.done]),
          [[1, false]],
        );
        return out;
      }
      const now = dayPlan(today).find((i) => i.id === "project");
      eq(out, "the tick stays on it", [now?.pj.u.k + "|" + now?.pj.id, now?.done], [ref, true]);
      eq(
        out,
        "in History",
        doneItems().some(
          (x) => x.date === today && x.u?.k === it.pj.u.k && !x.u.sessions && /proj|exp|act|make|part/i.test(x.ty),
        ),
        true,
      );
      go(1);
      const next = dayPlan(today).find((i) => i.id === "project");
      eq(out, "another one tomorrow", !next || next.pj.u.k + "|" + next.pj.id !== ref, true);
      go(0);
      ACT.tlcheck({ dataset: { id: "project", date: today } });
      const back = dayPlan(today).find((i) => i.id === "project");
      eq(out, "the tick taken back", [back?.pj.u.k + "|" + back?.pj.id, back?.done], [ref, false]);
      return out;
    }, board);
    say(r, `a project ticked on Today, ${board}`);
  }
  const r = await p.evaluate(() => {
    const out = [],
      B = strmItems().find((x) => x.days >= 3 && x.every === 1),
      W = strmItems().find((x) => x.every > 1);
    family({ board: "combined" });
    for (const M of [B, W].filter(Boolean)) {
      go(0);
      strmGo(M.id);
      if (!tap('[data-act="run"]')) out.push("no Start button for " + M.name);
      let ticks = 0;
      for (let n = 0; n < M.days + 2; n++) {
        go(n);
        const e = checkIns(today).find((x) => x.key === "make:" + M.id);
        if (e && e.day !== n + 1) out.push(`${M.name}: day ${e.day} on day ${n + 1}`);
        if (e) ACT.check({ dataset: { key: e.key, date: today } }), ticks++;
      }
      eq(out, `${M.name}: its days`, ticks, Math.ceil(M.days / M.every));
      eq(out, `${M.name}: in History`, doneItems().filter((x) => x.sub2 === M.name).length, 1);
      eq(out, `${M.name}: finished`, triedOut("make:" + M.id), true);
    }
    return out;
  });
  say(r, "things to make from Streams");
  // every part that takes days has something to say on each of its days, and ends
  const all = await p.evaluate(() => {
    const out = [];
    family({ board: "combined" });
    for (const [id, U] of Object.entries(DATA.units))
      for (const q of U.parts || []) {
        if (!(q[5] > 1)) continue;
        const R = runOf(id + "|" + q[0]);
        if (R.rows[0][0] !== 1 || R.rows.some((x, i) => !x[2] || !(x[1] > 0) || (i && x[0] <= R.rows[i - 1][0])))
          out.push(id + " " + q[0] + " " + JSON.stringify(R.rows.map((x) => x[0])));
      }
    return out;
  });
  say(all, "every part that takes days says what to do each day");
  console.log(bad ? `projects: ${bad} FAILED` : "projects: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
