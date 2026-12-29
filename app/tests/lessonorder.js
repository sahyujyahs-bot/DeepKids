/* The order lessons come in, with the real lessons: on DeepKids' own track every lesson of a level is in that level's plan, once,
   in its own subject, and after the lessons it builds on; on a board the chapters come in the book's order.
   node lessonorder.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 390, height: 800 } });
  let bad = 0;
  const say = (L, m) => {
    if (L.length) bad++;
    console.log(`lessonorder ${m}: ${L.length ? "FAIL " + L.length + " " + L.slice(0, 6).join(", ") : "ok"}`);
  };
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (q) => q.abort(),
  );
  await p.goto(URL);
  const family = (board, l, x = {}) =>
    p.evaluate(
      ([board, l, x]) => {
        ACC = "t";
        S = {
          ...fresh(),
          child: "Anu",
          setup: true,
          board,
          subjects: ["math", "sci"],
          levels: { math: l, sci: l },
          guide: { on: false },
          welcomed: 1,
          ...x,
        };
        tab = "today";
        commit();
      },
      [board, l, x],
    );
  for (const [name, x] of [
    ["DeepKids track", {}],
    [
      "Unschooling",
      { unschool: true, interests: [{ id: "sp", t: "Space and stars", date: "2026-01-01", links: [], queued: [] }] },
    ],
  ])
    for (let l = 1; l <= 5; l++) {
      await family("combined", l, x);
      const r = await p.evaluate((l) => {
        const out = { missing: [], twice: [], wrong: [], early: [] };
        S.subjects.forEach((s) => {
          const q = plannedUnits(s).map((u) => u.k),
            at = new Map(q.map((k, i) => [k, i])),
            own = Object.keys(DATA.units).filter((id) => id.startsWith(s + ".") && id.endsWith(".L" + l));
          if (q.length !== at.size) out.twice.push(s);
          plannedUnits(s).forEach((u) => u.subj !== s && out.wrong.push(u.k));
          if (s === "sci") {
            const L = levelUnits(s, l).map((u) => u.k),
              lev = new Set(L);
            if (L.length !== lev.size) out.twice.push("the level's own list");
            own.forEach((id) => (!at.has("unit|" + id) || !lev.has("unit|" + id)) && out.missing.push(id));
          }
          own.forEach((id) =>
            (DATA.units[id].links?.pre || [])
              .filter((x) => x.endsWith(".L" + l) && DATA.units[x])
              .forEach((x) => !(at.get("unit|" + x) < at.get("unit|" + id)) && out.early.push(id + " before " + x)),
          );
        });
        return out;
      }, l);
      say(r.missing, `${name} Level ${l}: every lesson is in the plan`);
      say([...r.twice, ...r.wrong], `${name} Level ${l}: once each, in its own subject`);
      say(r.early, `${name} Level ${l}: each after what it builds on`);
    }
  for (const board of ["ncert", "nios", "cambridge"])
    for (let l = 1; l <= 5; l++) {
      await family(board, l);
      const r = await p.evaluate(() =>
        S.subjects.flatMap((s) => {
          const q = plannedUnits(s).filter((u) => u.board === S.board);
          return q.flatMap((u, i) =>
            u.subj !== s
              ? [u.k + " is not " + s]
              : i && q[i - 1].level === u.level && Number(q[i - 1].n) >= Number(u.n)
                ? [u.k + " after " + q[i - 1].k]
                : i && q[i - 1].level > u.level
                  ? [u.k + " after a higher class"]
                  : [],
          );
        }),
      );
      say(r, `${board} class ${l}: chapters in the book's order`);
    }
  console.log(bad ? `lessonorder: ${bad} FAILED` : "lessonorder: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
