/* Unschooling starts from the child's level: Today's science picks and the units an interest links to are the nearest level it
   has, a unit from a higher level says so, every science unit is tagged with an interest, a family saved with links of any
   level is put right, and what the family chose or set as a goal stays in the plan. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const names = [
      "Prehistoric Life",
      "Animals",
      "Brain",
      "Light & Shadows",
      "Space",
      "Languages",
      "Photography",
      "Cooking",
    ],
    far = "unit|sci.light.lasers.L5",
    goal = "unit|sci.light.light-tricks.L5",
    chosen = "unit|sci.light.light-fingerprints.L5";
  const open = async (lv, saved) => {
    const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
    p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 120)));
    await p.addInitScript(
      (state) => {
        localStorage.setItem("dk-acct", "919876543210");
        localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
      },
      {
        setup: true,
        board: "combined",
        boards: [],
        unschool: true,
        child: "Lir",
        age: 6,
        subjects: ["sci"],
        levels: { sci: lv },
        picked: { sci: 1 },
        interests: [],
        ...saved,
      },
    );
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    await p.evaluate("S.guide = { on: false }; tab = 'today'; render()");
    return p;
  };
  for (const lv of [1, 3, 5]) {
    const p = await open(lv);
    const r = await p.evaluate((names) => {
      names.forEach(addInterest);
      const gap = (id) => Math.abs(+id.split(".L")[1] - S.levels.sci),
        sci = (id) => id.startsWith("sci."),
        picks = [],
        far = [];
      // two a day, each turned down once seen: each is at the nearest level its interest still has
      for (let d = 0; d < 40; d++) {
        const seen = [S.ux.board?.idea, ...uwPicks().map((x) => x.id), ...uxNo()],
          left = names.map((t) => ixUnits(t).filter((id) => sci(id) && !seen.includes(id)));
        uwPicks(dayNo + 1).forEach((x) => {
          picks.push(x);
          if (sci(x.id) && gap(x.id) && !left.some((L) => L.includes(x.id) && gap(x.id) === Math.min(...L.map(gap))))
            far.push(x.why + ": " + x.id);
          uxNo().push(x.id);
        });
      }
      const tagged = (id) => uwUnit({ id, why: "" }, 0).includes("hightag");
      const L = (t) =>
        intSt()
          .find((x) => x.t === t)
          .links.map((l) => l.k.slice(5));
      // everything at the child's level done: the next level comes
      Object.keys(DATA.units).forEach((id) => sci(id) && !gap(id) && uxNo().push(id));
      return {
        far,
        unserved: names.filter((t) => !picks.some((x) => ixUnits(t).includes(x.id))),
        tags: Object.keys(DATA.units).filter((id) => sci(id) && tagged(id) !== +id.split(".L")[1] > S.levels.sci),
        lost: Object.keys(DATA.units).filter(
          (id) => sci(id) && !Object.values(DATA.interests).some((m) => m.u.includes(id)),
        ),
        light: L("Light & Shadows"),
        photo: L("Photography"),
        next: uwPicks(dayNo + 1).map((x) => gap(x.id)),
      };
    }, names);
    if (r.far.length) bad.push(`level ${lv}: Today passed over a nearer unit: ${r.far.slice(0, 4)}`);
    if (r.unserved.length) bad.push(`level ${lv}: interests not served: ${r.unserved}`);
    if (r.tags.length) bad.push(`level ${lv}: the higher level tag is wrong on ${r.tags.slice(0, 4)}`);
    if (r.lost.length) bad.push("units with no interest in interest_units.json: " + r.lost);
    if (!r.next.length || r.next.some((g) => !g)) bad.push(`level ${lv}: after that level, gaps ${r.next}`);
    for (const t of ["light", "photo"])
      if (!r[t][0]?.endsWith(".L" + lv)) bad.push(`level ${lv}: ${t} links start with ${r[t][0]}`);
    await p.close();
  }
  // a family saved before: the far link leaves the plan; a goal's lesson and one they chose stay
  const all = [far, goal, chosen],
    p = await open(1, {
      intStamp: "1:1",
      interests: [
        { id: "i1", t: "Light & Shadows", date: "2026-01-01", links: all.map((k) => ({ k, why: "" })), queued: all },
      ],
      next: { sci: all },
      extra: { sci: all },
      chosen: [chosen],
      goals: { learn: { id: "g1", kind: "learn", name: "Light", ks: [goal], by: "2099-01-01", was: {} }, past: [] },
    });
  const r = await p.evaluate("({ next: S.next.sci, extra: S.extra.sci, links: S.interests[0].links.map((l) => l.k) })");
  if (r.next.includes(far) || r.extra.includes(far)) bad.push("a saved Level 5 link is still in a Level 1 plan");
  if (!r.links[0].endsWith(".L1")) bad.push("saved links were not found again: " + r.links);
  if (!r.next.includes(goal) || !r.next.includes(chosen)) bad.push("a goal's or a chosen lesson left the plan");
  // the tag on Today, in Coming up and in the Library stays on one line, inside its card, on every screen size
  for (const w of [320, 360, 400, 600, 820, 1280, 1700]) {
    await p.setViewportSize({ width: w, height: 900 });
    const t = await p.evaluate(() => {
      S.chosen = [];
      S.interests = [];
      ["Quantum Physics", "Prehistoric Life"].forEach(addInterest);
      uxSt().board = null;
      const out = [],
        look = (where, sel) => {
          const T = [...document.querySelectorAll(sel + " .hightag")].filter((e) => e.offsetParent);
          if (!T.length) out.push(where + ": no tag");
          T.forEach((e) => {
            const r = e.getBoundingClientRect(),
              c = e.closest(sel).getBoundingClientRect();
            if (r.height > 34 || r.left < c.left || r.right > c.right + 0.5 || e.scrollWidth > e.clientWidth + 1)
              out.push(
                `${where}: the tag is ${Math.round(r.width)} by ${Math.round(r.height)} px in a ${Math.round(c.width)} px card`,
              );
          });
        };
      tab = "today";
      render();
      look("Today", ".uw-unit");
      const box = document.createElement("div");
      document.getElementById("main").append(box);
      box.innerHTML = uwQueue();
      look("Coming up", ".trow");
      box.innerHTML = becauseLikes();
      look("Library", ".likecard");
      box.remove();
      return out;
    });
    t.forEach((x) => bad.push(`${w} px, ${x}`));
  }
  await p.evaluate(() => {
    S.interests = [];
    addInterest("Light & Shadows");
  });
  // the level changes: the links follow
  await p.evaluate("S.levels = { ...S.levels, sci: 4 }; render()");
  const up = await p.evaluate("S.interests[0].links[0].k");
  if (!up.endsWith(".L4")) bad.push("after moving to Level 4 the links start with " + up);
  await b.close();
  console.log(bad.length ? "kidlevel FAIL\n" + bad.join("\n") : "kidlevel ok");
  process.exit(bad.length ? 1 : 0);
})();
