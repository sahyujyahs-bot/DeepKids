// The home shelf in the day plan: a book that goes with a lesson is read a few pages each night, a game is played at the weekend.
//   node app/tests/shelfplan.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const PNG = Buffer.from(
  "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg==",
  "base64",
);
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [],
    out = [];
  p.on("pageerror", (e) => errs.push(e.message));
  p.on("dialog", (d) => d.accept());
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.evaluate(() => {
    Object.assign(S, {
      setup: true,
      child: "Liri",
      age: 8,
      board: "ncert",
      subjects: ["sci", "math"],
      levels: { sci: 3, math: 3 },
    });
    S.guide = { on: false };
    ob = null;
    // a stand-in for the AI: first the list of lessons, then each lesson
    let calls = 0;
    const lesson = (t) => ({
      title: t,
      summary: "How seeds grow into plants.",
      goals: ["By the end your child can say what a seed needs to grow."],
      words: [["seed", "the part of a plant that grows into a new plant"]],
      days: [
        {
          n: 1,
          title: "Seeds",
          goal: "Look at seeds",
          steps: [{ kind: "read", title: "Read page 2", mins: 10, do: "Read page 2 aloud." }, { kind: "bad" }],
        },
      ],
      worksheets: [
        {
          title: "Seeds",
          sections: [
            [
              "A. Seeds",
              [
                { t: "mcq", p: "What does a seed need?", opts: ["Water", "Sand"], a: 0 },
                { t: "mcq", p: "broken", opts: ["x"], a: 5 },
              ],
            ],
          ],
        },
      ],
      check: [
        { q: "What does a seed need to grow?", a: "Water, air and warmth." },
        { q: "Where is the new plant?", a: "Inside the seed." },
      ],
    });
    SAMPLE = {
      json: async () =>
        calls++ === 0
          ? {
              lessons: [
                { title: "Seeds", pages: "1-2" },
                { title: "Roots", pages: "3-4" },
              ],
            }
          : lesson(calls === 2 ? "Seeds" : "Roots"),
      limits: async () => ({ images: true }),
    };
    tab = "today";
    render();
  });
  // a book and a game from the home shelf that go with a lesson: the book is read a few pages each night, the game is played at the weekend
  const r = await p.evaluate(() => {
    const days = Array.from({ length: 14 }, (_, i) => addDays(today, i)),
      has = (d) => dayPlan(d).some((x) => x.kind === "lesson" && !x.done);
    const first = days.find(has);
    const u = dayPlan(first).find((x) => x.kind === "lesson").u;
    S.inv = [
      { id: "b1", name: "Plant Book", cat: "book", chapters: [u.k] },
      { id: "g1", name: "Seed Game", cat: "game", chapters: [u.k] },
    ];
    render();
    const mine = (d) =>
      dayPlan(d)
        .filter((x) => x.kind === "shelf")
        .map((x) => x.title + "@" + x.at);
    const week = days.filter((d) => [1, 2, 3, 4, 5].includes(parse(d).getDay()) && has(d));
    // a lesson learnt on the Thursday before a weekend: that Saturday and Sunday offer the game
    const weekday = week.slice(0, 1).map(mine),
      sat = days.find((d) => parse(d).getDay() === 6);
    S.log = [
      ...(S.log || []),
      { date: addDays(sat, -2), key: u.k, subj: u.subj, kind: "lesson", n: 1, title: u.title },
    ];
    render();
    const satPlan = mine(sat),
      sunPlan = mine(addDays(sat, 1)),
      monPlan = mine(addDays(sat, 2));
    return {
      sat: satPlan,
      sun: sunPlan,
      mon: monPlan,
      eve: toMins(daySettings(first).eveAt),
      weekday,
    };
  });
  console.log(JSON.stringify(r));
  const night = (t) => +t.split("@")[1] > r.eve;
  const okWeek =
    r.weekday.length === 0 ||
    (r.weekday[0].some((t) => /^Read a few pages: Plant Book/.test(t) && night(t)) &&
      !r.weekday[0].some((t) => /^Play:/.test(t)));
  const okEnd =
    r.sat.some((t) => /^Play: Seed Game/.test(t)) &&
    r.sun.some((t) => /^Play: Seed Game/.test(t)) &&
    !r.mon.some((t) => /^Play:/.test(t));
  console.log(
    okWeek && okEnd
      ? "ok   a book is read at night, a game is played at the weekend"
      : "FAIL home shelf plan " + JSON.stringify(r),
  );
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
})();
