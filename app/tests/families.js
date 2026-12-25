/* Pretend families, ten days each: does the plan make sense, whatever they chose and whatever they did? For each day:
   every lesson is at the child's level (or their interest has nothing nearer), nothing comes before what it builds on, what
   the evening before showed for tomorrow is what comes, and nothing comes twice. Then Shuffle, the main level and moving up a
   level, and the "builds on" links of the units.
   node families.js <url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html",
  T0 = Date.parse("2026-12-28T10:00:00+05:30"), // a Monday
  lv = (l) => ({ math: l, eng: l, hin: l, sci: l, sst: l }),
  own = (l, ints) => ({ levels: lv(l), age: 5 + l, ints }),
  board = (b, l, subjects) => ({ board: b, boards: [b], subjects, levels: lv(l), age: 5 + l }),
  FAMILIES = {
    "DeepKids 1": own(1),
    "DeepKids 3": own(3),
    "DeepKids 5": own(5),
    "DeepKids 2 with interests": own(2, ["Space", "Cooking"]),
    "Unschooling 1, two interests": { ...own(1, ["Space", "Animals"]), unschool: true },
    "Unschooling 4, many": {
      ...own(4, ["Space", "Animals", "Cooking", "Music", "Magnets", "Dinosaurs"]),
      unschool: true,
    },
    "Unschooling 2, none": { ...own(2), unschool: true },
    "NCERT 1": board("ncert", 1, ["math", "eng", "sci"]),
    "NCERT 4": board("ncert", 4, ["math", "sci"]),
    "NIOS 4": board("nios", 4, ["math", "sci"]),
    "Cambridge 3": board("cambridge", 3, ["math", "sci"]),
  };
async function open(b, { ints, ...st }) {
  const p = await b.newPage({ viewport: { width: 400, height: 860 }, timezoneId: "Asia/Kolkata" });
  p.errs = [];
  p.on("pageerror", (e) => p.errs.push(e.message.slice(0, 160)));
  await p.clock.install({ time: new Date(T0) });
  await p.clock.setFixedTime(new Date(T0));
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (r) => r.abort(),
  );
  await p.addInitScript(
    (s) => {
      if (localStorage.getItem("dk-acct")) return;
      localStorage.setItem("dk-acct", "9");
      localStorage.setItem("dk-state-9", JSON.stringify(s));
    },
    {
      setup: true,
      boards: [],
      board: "combined",
      subjects: ["sci"],
      child: "Anu",
      parent: { name: "Mia", saved: 1 },
      paceSet: 1,
      paceSeen: true,
      picked: { sci: 1 },
      interests: [],
      start: "2026-12-01",
      since: "2026-12-01",
      ...st,
    },
  );
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S?.setup && DATA?.units");
  await p.evaluate((L) => {
    S.guide = { on: false };
    (L || []).forEach((t) => addInterest(t));
    commit();
  }, ints);
  return p;
}
// one day as the family sees it: what is wrong with it, what came, and what is shown for tomorrow
const look = (d) => {
  const out = [],
    units = (day) =>
      S.unschool ? uwPicks(dayNo + day).map((x) => "unit|" + x.id) : lessonsOn(addDays(today, day)).map((l) => l.u.k),
    now = units(0),
    done = (k) => rank[statusOf(k)] >= 2;
  if (new Set(now).size !== now.length) out.push("the same lesson twice: " + now);
  now.forEach((k) => {
    const u = unitBy(k),
      s = u.subj,
      want = bandAt(u.board, levelOf(s))?.item ?? levelOf(s),
      line = lessonLine(s),
      lists = S.unschool ? uwLists().lists.map((l) => l.ids.filter((id) => !done("unit|" + id))) : [];
    // another level only when their interest has none nearer, or the board has no book for this class
    const nearest = lists.some((L) => L.includes(k.slice(5)) && lvGap(k.slice(5)) === Math.min(...L.map(lvGap)));
    if (
      u.level !== want &&
      !nearest &&
      !intLeads(s).some((x) => x.k === k) &&
      line.some((x) => x.level === want && !done(x.k))
    )
      out.push(`${k} is Level ${u.level}, chosen ${want}`);
    if (u.level === want)
      unitLinks(u, "pre").forEach((x) => {
        if (
          unitBy(x).level >= want &&
          !done(x) &&
          !now.slice(0, now.indexOf(k)).includes(x) &&
          (S.unschool || line.some((y) => y.k === x))
        )
          out.push(`${k} comes before ${x}, which it builds on`);
      });
  });
  const shown = window.tomorrowWas;
  if (shown && shown.join() !== now.join()) out.push(`yesterday showed ${shown} for today, but ${now} came`);
  render();
  const bad = document.getElementById("main").innerText.match(/.{0,40}\b(undefined|NaN|null|Invalid Date)\b.{0,40}/);
  if (bad) out.push("Today says: " + bad[0]);
  // the family finishes one lesson on most days, and none on some
  if (d % 3 !== 2 && now.length) {
    const u = unitBy(now[d % now.length]);
    if (u.board === "unit") fxSt().done[u.c.unit] = { ...fxSt().done[u.c.unit], ["unit:man"]: today };
    else ACT.cpdone({ dataset: {} }, null, "cpdone", u.k);
  }
  commit();
  window.tomorrowWas = units(1);
  return out;
};
(async () => {
  const b = await chromium.launch(),
    bad = [],
    names = Object.keys(FAMILIES),
    one = async (name) => {
      const p = await open(b, FAMILIES[name]);
      for (let d = 0; d < 10; d++) {
        await p.clock.setFixedTime(new Date(T0 + d * 864e5));
        await p.evaluate(() => render()); // the day turns
        (await p.evaluate(look, d)).forEach((m) => bad.push(`${name}, day ${d + 1}: ${m}`));
      }
      p.errs.forEach((e) => bad.push(`${name}: page error ${e}`));
      if (name === "DeepKids 1")
        (
          await p.evaluate(() => {
            const out = [],
              U = DATA.units,
              at = (id) => +id.split(".L")[1],
              fam = (id) => id.split(".L")[0],
              pre = (id) => U[id].links?.pre || [],
              seen = {},
              walk = (id, path) => {
                if (seen[id] === 2) return;
                if (seen[id] === 1) return out.push("units that wait for each other: " + [...path, id].join(" → "));
                seen[id] = 1;
                pre(id).forEach((x) => walk(x, [...path, id]));
                seen[id] = 2;
              };
            Object.keys(U).forEach((id) => {
              walk(id, []);
              const under = Object.keys(U)
                .filter((x) => fam(x) === fam(id) && at(x) < at(id))
                .sort((a, z) => at(z) - at(a))[0];
              if (under && !pre(id).includes(under)) out.push(`${id} does not say it comes after ${under}`);
              pre(id).forEach((x) => at(x) > at(id) && out.push(`${id} waits for a harder unit, ${x}`));
            });
            return out;
          })
        ).forEach((m) => bad.push(m));
      if (name === "DeepKids 3")
        (
          await p.evaluate(() => {
            const out = [],
              say = (ok, m) => ok || out.push(m),
              line = () => plannedUnits("sci").filter((u) => rank[statusOf(u.k)] < 2),
              pic = () =>
                line()
                  .slice(0, 6)
                  .map((u) => u.k)
                  .join(),
              done = Object.keys(fxSt().done).length,
              press = (act, d) => ACT[act]({ dataset: d });
            // Shuffle brings the next day's lesson to today, and back is one step back
            const was = pic(),
              first = () => dayPlan(today).find((i) => i.kind === "lesson" && !i.done)?.u.k,
              a = first();
            press("shufday", { d: "1" });
            const c = first();
            press("shufday", { d: "1" });
            say(c !== a && first() !== c, "Shuffle does not bring another lesson: " + [a, c, first()]);
            press("shufday", { d: "-1" });
            say(first() === c, "back does not go one step back");
            press("shufday", { d: "-1" });
            say(first() === a && pic() === was, "going all the way back does not give the plan as it was");
            // a new main level: the plan follows it, the old one is kept and comes back as it was
            press("lvlset", { s: "sci", l: "4" });
            render();
            say(line()[0].level === 4, "after changing to Level 4 the plan starts at " + line()[0].level);
            say(S.mains?.[0]?.l === 3 && S.main.sci.l === 4, "the level before is not kept");
            press("lvlset", { s: "sci", l: "3" });
            render();
            say(pic() === was, "back on Level 3 the plan is not as it was");
            say(Object.keys(fxSt().done).length === done, "what was done is lost");
            // looking at a lesson of another level changes nothing
            ACT.chapter({ dataset: {} }, null, "chapter", line().find((u) => u.level === 5).k);
            render();
            say(S.levels.sci === 3 && S.main.sci.l === 3, "opening a Level 5 lesson moved the main level");
            // the whole level finished: the next one comes, and Today says so
            levelUnits("sci", 3).forEach((u) => (fxSt().done[u.c.unit] = { "unit:man": today }));
            commit();
            say(S.levels.sci === 4 && line()[0].level === 4, "finishing Level 3 did not bring Level 4");
            tab = "today";
            ui.sheet = null;
            render();
            say(
              /finished Level 3/.test(document.getElementById("main").innerText),
              "Today does not say Level 3 is finished",
            );
            return out;
          })
        ).forEach((m) => bad.push("DeepKids 3: " + m));
      await p.close();
    };
  // three families at a time
  await Promise.all(
    [0, 1, 2].map(async () => {
      for (let n; (n = names.shift()); ) await one(n);
    }),
  );
  await b.close();
  console.log(bad.length ? "families FAIL\n" + bad.join("\n") : "families ok");
  process.exit(bad.length ? 1 : 0);
})();
