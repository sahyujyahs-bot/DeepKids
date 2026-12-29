/* The day a second subject opens on the DeepKids track: Science's lessons are copied as Maths ones and Maths is opened, and
   the plan, prep, progress, History, search and every screen must treat it as they treat Science.   node newsubject.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html",
  T0 = Date.UTC(2026, 6, 6, 5);
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 390, height: 860 } });
  let bad = 0;
  p.on("pageerror", (e) => (bad++, console.log("newsubject: page error " + e.message.slice(0, 300))));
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
  await p.evaluate(() => {
    const twin = (x) =>
      JSON.parse(
        JSON.stringify(x)
          .replace(/sci\./g, "math.")
          .replace(/\|sci\|/g, "|math|")
          .replace(/"subj":"sci"/g, '"subj":"math"'),
      );
    DATA.combined.math = twin(DATA.combined.sci);
    DATA.ladder.math = twin(DATA.ladder.sci);
    Object.keys(DATA.units)
      .filter((id) => id.startsWith("sci."))
      .forEach((id) => (DATA.units[id.replace("sci.", "math.")] = twin(DATA.units[id])));
    const own = DATA.items.filter((i) => i.board === "unit" && i.subj === "math").map((i) => i.k);
    DATA.items = DATA.items.filter((i) => !own.includes(i.k));
    DATA.items.push(...DATA.items.filter((i) => i.board === "unit" && i.subj === "sci").map(twin));
    DK_OPEN.push("math");
    _ubk = _unitIdx = null;
  });
  for (const unschool of [false, true]) {
    const r = await p.evaluate((unschool) => {
      const out = [],
        seen = {},
        did = {};
      window.__T = Date.UTC(2026, 6, 6, 5);
      rollDay();
      ACC = "t";
      S = {
        ...fresh(),
        child: "Anu",
        setup: true,
        board: "combined",
        unschool,
        subjects: ["math", "sci"],
        levels: { math: 3, sci: 4 },
        guide: { on: false },
        welcomed: 1,
        start: today,
      };
      commit();
      for (let n = 0; n < 12; n++) {
        tab = "today";
        render();
        for (const it of dayPlan(today).filter((i) => i.kind === "lesson")) {
          seen[it.u.subj] = (seen[it.u.subj] || 0) + 1;
          if (it.u.level > S.levels[it.u.subj]) out.push(`${it.u.k} is above the level`);
          const id = it.u.c.unit;
          const left = fxCoreOf(DATA.units[id].parts)
            .filter((q) => fxPS(id, q) !== "done")
            .slice(0, 3);
          left.forEach((q) => partMark(id, q[0]));
          if (isDone(it.u.k)) did[it.u.subj] = (did[it.u.subj] || 0) + 1;
        }
        commit();
        window.__T += 864e5;
        rollDay();
        commit();
      }
      if (!unschool)
        for (const s of ["math", "sci"]) {
          if (!(seen[s] > 3)) out.push(`${s}: only ${seen[s] || 0} lessons in twelve days`);
          if (!did[s]) out.push(`${s}: none finished`);
          const h = doneItems().filter((x) => x.u?.subj === s && x.title.startsWith("The whole lesson")).length;
          if (h !== did[s]) out.push(`${s}: ${did[s]} finished, ${h} in History`);
          const L = plannedUnits(s).filter((u) => !isDone(u.k));
          if (L.some((u) => u.subj !== s)) out.push(`${s}: another subject's lesson in the queue`);
          const prep = [...Array(6).keys()].some((n) =>
            (dayPlan(addDays(today, n)).find((i) => i.kind === "prep")?.prep || []).some((x) => x.x.subj === s),
          );
          if (!prep) out.push(`${s}: nothing to get ready in six days`);
          const U = subjStats(s);
          if (!U) out.push(`${s}: no progress figures`);
        }
      const words = {};
      ["today", "week", "library", "journey", "stream"].forEach((t) => {
        tab = t;
        render();
        words[t] = document.getElementById("main").innerText.length;
        if (words[t] < 60) out.push(`${t}: the screen is empty`);
        if (/undefined|NaN|\[object/.test(document.getElementById("main").innerText))
          out.push(`${t}: undefined on the screen`);
      });
      ui.seg = {};
      for (const t of ["week", "journey"])
        for (const s of SEGS[t]) {
          tab = t;
          ui.seg[t] = s[0];
          render();
          const w = document.getElementById("main").innerText;
          if (/undefined|NaN|\[object/.test(w)) out.push(`${t}/${ui.seg[t]}: undefined on the screen`);
        }
      return { out: [...new Set(out)], seen, did };
    }, unschool);
    if (r.out.length) bad++;
    console.log(
      `newsubject ${unschool ? "Unschooling" : "DeepKids track"}: ${r.out.length ? "FAIL\n   " + r.out.join("\n   ") : "ok"} ${JSON.stringify([r.seen, r.did])}`,
    );
  }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
