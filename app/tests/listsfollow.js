/* The lists follow the family's own plan: each evening, what Shopping, the evening prep and the bell ask for is what tomorrow's
   lessons need, all of it and nothing else, and next morning's lessons need just that. Lived for eight days on every track,
   with a lesson moved to tomorrow, one put first, one not for them and a day off on the way.   node listsfollow.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html",
  T0 = Date.parse("2026-12-28T10:00:00+05:30"),
  board = (b, l) => ({ board: b, boards: [b], subjects: ["math", "sci"], levels: { math: l, sci: l, eng: l } });
const FAMILIES = {
  DeepKids: { board: "combined", subjects: ["sci"], levels: { sci: 2 } },
  Unschooling: { board: "combined", unschool: true, subjects: ["sci"], levels: { sci: 3 }, ints: ["Space", "Cooking"] },
  NCERT: board("ncert", 4),
  Cambridge: board("cambridge", 3),
  NIOS: board("nios", 4),
};
const day = (d) => {
  const out = [],
    tm = addDays(today, 1),
    things = (date) =>
      lessonsOn(date)
        .filter((l) => !l.done)
        .flatMap((l) => prepFor(l.u, l.n, l.tot).map((p) => ({ ...p, of: chT(l.u) })))
        .filter((p) => !LEARNK.has(p.kind)),
    shop = (r) => shopItems(r).flatMap((g) => g.ids);
  const drawing = (on) => (_planMemo = on ? {} : null); // what is asked many times is worked out once, as in a drawing
  // this morning's needs are the ones last evening named
  drawing(1);
  if (window.eve) {
    const now = things(today).map((p) => p.id);
    const miss = now.filter((id) => !window.eve.includes(id));
    if (miss.length) out.push("this morning needs what last evening did not say: " + miss.slice(0, 3));
  }
  // what the family does today: one lesson done on most days, and a change on some
  const L = lessonsOn(today).filter((l) => !l.done),
    s = S.subjects.at(-1);
  if (d % 3 !== 2 && L[0]) {
    const u = L[0].u;
    if (u.board === "unit") fxSt().done[u.c.unit] = { ...fxSt().done[u.c.unit], "unit:man": today };
    else ACT.cpdone({ dataset: {} }, null, "cpdone", u.k);
  }
  const later = plannedUnits(s).filter((u) => rank[statusOf(u.k)] < 1);
  if (d === 1) chooseDay(s, later[8].k, tm);
  if (d === 3) planLesson(s, later[6].k, "first");
  if (d === 4)
    (S.events ||= []).push({
      id: "trip",
      title: "Trip to Jaipur",
      kind: "outing",
      date: addDays(today, 2),
      to: addDays(today, 2),
      away: true,
    });
  if (d === 5 && later[1].board === "unit") {
    uxNo().push(later[1].k.slice(5));
  }
  drawing(0);
  commit();
  // the evening
  drawing(1);
  const need = things(tm),
    week = shop("week"),
    tomo = shop("tomorrow"),
    eve = prepBlock(today, "pm").map((p) => p.id),
    buy = need.filter((p) => p.kind !== "print").map((p) => p.id),
    say = (m, L) => L.length && out.push(`${m}: ${[...new Set(L)].slice(0, 3).join(", ")}`);
  say(
    "tomorrow's lessons need it, Shopping for tomorrow does not have it",
    buy.filter((id) => !tomo.includes(id)),
  );
  say(
    "tomorrow's lessons need it, the evening prep does not say it",
    need.filter((p) => p.lead === 1 && !eve.includes(p.id)).map((p) => p.id),
  );
  const mine = (id) => !/^p\|(todo|jny|side)/.test(id),
    sides = new Set([...sideSessions(tm), ...sideSessions(today)].flatMap((x) => prepFor(x.u, 1, 1).map((p) => p.id)));
  say(
    "Shopping for tomorrow asks for what tomorrow does not need",
    tomo.filter((id) => mine(id) && !sides.has(id) && !buy.includes(id)),
  );
  say(
    "the evening prep asks for what tomorrow does not need",
    eve.filter((id) => mine(id) && !sides.has(id) && !need.some((p) => p.id === id)),
  );
  say(
    "Shopping for tomorrow has it, for this week not",
    tomo.filter((id) => !week.includes(id)),
  );
  const bell = remShop().find(([r]) => r === "tomorrow")?.[1] || 0,
    left = shopItems("tomorrow").filter((g) => !g.got).length;
  if (bell !== left) out.push(`the bell says ${bell} things for tomorrow, Shopping ${left}`);
  window.eve = [...need, ...things(today)].map((p) => p.id); // (what was left today is out already)
  drawing(0);
  return { out, n: need.length };
};
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  await Promise.all(
    Object.entries(FAMILIES).map(async ([name, { ints, ...st }]) => {
      const p = await b.newPage({ viewport: { width: 400, height: 860 }, timezoneId: "Asia/Kolkata" });
      p.on("pageerror", (e) => (bad++, console.log(`listsfollow ${name}: page error ${e.message.slice(0, 200)}`)));
      await p.clock.install({ time: new Date(T0) });
      await p.clock.setFixedTime(new Date(T0));
      await p.route(
        (u) => u.hostname !== "127.0.0.1",
        (r) => r.abort(),
      );
      await p.goto(URL);
      await p.waitForFunction("typeof S !== 'undefined' && DATA?.units");
      await p.evaluate(
        ([st, ints]) => {
          ACC = "9";
          S = { ...fresh(), ...st, child: "Anu", setup: true, start: today, guide: { on: false }, welcomed: 1 };
          (ints || []).forEach(addInterest);
          commit();
        },
        [st, ints],
      );
      let n = 0;
      for (let d = 0; d < 8; d++) {
        await p.clock.setFixedTime(new Date(T0 + d * 864e5));
        await p.evaluate(() => render());
        const r = await p.evaluate(day, d);
        n += r.n;
        r.out.forEach((m) => (bad++, console.log(`listsfollow ${name}, day ${d + 1}: ${m}`)));
      }
      if (n < 8) bad++;
      console.log(`listsfollow ${name}: ${n} things needed over 8 days`);
    }),
  );
  await b.close();
  console.log(bad ? `listsfollow: ${bad} faults` : "listsfollow ok");
  process.exit(bad ? 1 : 0);
})();
