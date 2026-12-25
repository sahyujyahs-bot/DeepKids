/* What a family does with its plan holds everywhere: Shuffle changes today only and tomorrow is what the evening showed; the
   calendar has the lessons chosen with "Do it now" and "Tomorrow"; "Not for me" and a new level take a lesson off today at once;
   and a tick is quick.   node dayagree.js [url] */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
const START = Date.parse("2026-12-28T10:00:00+05:30"),
  DAY = 864e5;
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  const say = (ok, what, more) => {
    console.log(`dayagree ${what}: ${ok ? "ok" : "FAIL " + JSON.stringify(more)}`);
    if (!ok) bad++;
  };
  const family = async (more) => {
    const ctx = await b.newContext({ viewport: { width: 400, height: 860 }, timezoneId: "Asia/Kolkata" }),
      p = await ctx.newPage();
    p.on("pageerror", (e) => say(false, "page error", e.message));
    await p.clock.install({ time: new Date(START) });
    await p.route(
      (u) => u.hostname !== "127.0.0.1",
      (q) => q.abort(),
    );
    await p.addInitScript(
      (s) => {
        if (localStorage.getItem("dk-acct")) return;
        localStorage.setItem("dk-acct", "9");
        localStorage.setItem("dk-state-9", JSON.stringify(s));
      },
      {
        ...{
          setup: true,
          child: "Anu",
          age: 9,
          levels: { sci: 3, math: 3, eng: 3, hin: 3 },
          board: "combined",
          boards: [],
        },
        ...{ subjects: ["sci"], parent: { name: "Mia", saved: 1 }, paceSet: 1, paceSeen: true, picked: { sci: 1 } },
        ...{ interests: [], start: "2026-12-01", since: "2026-12-01", guide: { on: false } },
        ...more,
      },
    );
    await p.goto(URL);
    await p.waitForFunction(() => typeof S !== "undefined" && S?.setup && DATA?.units);
    await p.evaluate(() => {
      window.act = (name, d = {}, k) => {
        const x = document.createElement("button");
        Object.assign(x.dataset, d, k ? { k } : {});
        ACT[name](x, { target: x, preventDefault() {} }, name, k);
      };
      window.day = (n) => {
        render();
        return dayPlan(addDays(today, n))
          .filter((i) => i.kind === "lesson" && !i.done)
          .map((i) => i.u.k)
          .sort()
          .join();
      };
      window.cal = (n) =>
        (sessMap()[addDays(today, n)] || [])
          .filter((x) => !x.done)
          .map((x) => x.k)
          .sort()
          .join();
    });
    return p;
  };
  const nextDay = async (p, n) => {
    await p.clock.setFixedTime(new Date(START + n * DAY));
    await p.evaluate(() => {
      rollDay();
      render();
    });
  };

  // Shuffle, nothing done; then Shuffle and today's lesson begun
  const p = await family({});
  const a = await p.evaluate(() => {
    const was = day(0);
    act("shufday", { d: "1" });
    return { was, now: day(0), eve: day(1) };
  });
  await nextDay(p, 1);
  let came = await p.evaluate(() => day(0));
  say(a.now !== a.was && a.eve === a.was && came === a.eve, "after Shuffle, tomorrow is what the evening showed", {
    ...a,
    came,
  });
  const c = await p.evaluate(() => {
    act("shufday", { d: "1" });
    const l = lessonsOn(today)[0];
    logSession(l.u, "plan", l.n);
    commit();
    return { did: l.u.k, more: statusOf(l.u.k) === "learning", eve: day(1) };
  });
  await nextDay(p, 2);
  came = await p.evaluate(() => day(0));
  say(came === c.eve && (!c.more || came === c.did), "a shuffled lesson that was begun goes on tomorrow", {
    ...c,
    came,
  });
  const first = await p.evaluate(() => {
    act("shufday", { d: "1" });
    const k = lessonLine("sci").filter((u) => statusOf(u.k) === "none")[6].k;
    act("pin", { s: "sci" }, k);
    return [day(0), k];
  });
  say(first[0] === first[1], "a lesson put first after a Shuffle is first", first);

  // the calendar and the day's list
  const q = await family({}),
    has = await q.evaluate(() => {
      const L = lessonLine("sci"),
        now = L[8].k,
        tom = L[9].k;
      act("fnow", { s: "sci" }, now);
      act("fmorrow", { s: "sci" }, tom);
      return { now, tom, d0: day(0), c0: cal(0), d1: day(1), c1: cal(1) };
    });
  say(has.d0.includes(has.now) && has.d0 === has.c0, "the calendar has a lesson chosen for today", has);
  say(has.d1.includes(has.tom) && has.d1 === has.c1, "the calendar has a lesson chosen for tomorrow", has);
  const no = await q.evaluate((k) => {
    act("uwno", { u: k.slice(5) });
    return [k, day(0), cal(0)];
  }, has.now);
  say(!no[1].includes(no[0]) && !no[2].includes(no[0]), '"Not for me" takes a chosen lesson off today', no);

  // ticks outside a drawing
  const ms = await q.evaluate(() => {
    const t = performance.now();
    render();
    const drawn = performance.now() - t,
      t2 = performance.now();
    dayPlan(today);
    return [Math.round(performance.now() - t2), Math.round(drawn)];
  });
  say(ms[0] < Math.max(200, ms[1] * 1.5), "the day is worked out quickly for a tick", ms);

  // Unschooling: another level, and an interest taken away
  const u = await family({ unschool: true }),
    lv = await u.evaluate(() => {
      addInterest("Birds");
      commit();
      day(0);
      const was = uwPicks().map((x) => x.id);
      act("lvlset", { s: "sci", l: "5" });
      day(0);
      return { was, now: uwPicks().map((x) => x.id) };
    });
  say(
    lv.was.length && lv.now.length && lv.now.every((id) => id.endsWith(".L5")),
    "a new level changes today's cards on Unschooling",
    lv,
  );
  const gone = await u.evaluate(() => {
    const had = uwPicks().filter((x) => x.why === "Birds").length;
    act("inttoggle", { t: "Birds" });
    day(0);
    return { had, left: uwPicks().map((x) => x.why), int: S.interests.length };
  });
  say(gone.had && !gone.int && !gone.left.includes("Birds"), "an interest taken away takes its cards away", gone);
  // a lesson that builds on one the family put first waits for it, even when that one is another day
  const early = await u.evaluate(() => {
    const all = Object.keys(DATA.units).filter((id) => id.startsWith("sci.") && id.endsWith(".L5")),
      pre = (id) => unitLinks(unitBy("unit|" + id), "pre").filter((k) => k.endsWith(".L5")),
      wrong = [];
    let days = 0;
    for (const t of ["Atoms & Particles", "Chemistry", "Space", "Animals"]) {
      addInterest(t);
      commit();
      day(0);
      const seen = new Set(uwLists().ids);
      for (const id of all.filter((x) => pre(x).length && seen.has(x))) {
        S.chosen = [
          ...all
            .filter((x) => !pre(x).length && x !== id)
            .slice(0, 6)
            .map((x) => "unit|" + x),
          ...pre(id),
        ];
        const done = new Set();
        day(0);
        uwDays().forEach((d) => {
          days++;
          d.units.forEach((x) => {
            if (x.id === id && !pre(id).every((k) => done.has(k))) wrong.push(id);
            done.add("unit|" + x.id);
          });
        });
      }
      S.chosen = [];
      act("inttoggle", { t });
    }
    return { wrong, days };
  });
  say(
    early.days > 6 && !early.wrong.length,
    "nothing comes before a lesson it builds on that waits in the plan",
    early,
  );

  // a day that turns into an unwell day after its cards were shown: tomorrow is still what the evening showed
  const ill = await u.evaluate(() => {
    addInterest("Birds");
    commit();
    day(0);
    ui.dump = {};
    localDump("Anu is unwell today");
    addParsed();
    day(0);
    const eve = uwPicks(dayNo + 1).map((x) => x.id);
    return { eve, off: dayOff(today) };
  });
  await u.clock.setFixedTime(new Date(START + DAY));
  const next = await u.evaluate(() => {
    rollDay();
    day(0);
    return uwPicks().map((x) => x.id);
  });
  say(ill.off && next.join() === ill.eve.join(), "after an unwell day comes what that evening showed", { ill, next });

  // a lesson Shuffle brought in goes when the level changes
  const w = await family({ levels: { sci: 5, math: 3, eng: 3, hin: 3 } }),
    after = await w.evaluate(() => {
      day(0);
      act("shufday", { d: "1" });
      act("shufday", { d: "1" });
      act("lvlset", { s: "sci", l: "2" });
      day(0);
      return lessonsOn(today).map((l) => l.u.k);
    });
  say(after.length && after.every((k) => k.endsWith(".L2")), "a shuffled lesson of the old level goes with it", after);
  await b.close();
  process.exit(bad ? 1 : 0);
})();
