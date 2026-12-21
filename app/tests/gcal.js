// The website's Google Calendar link: Connect goes to Google, events come from the gcal function (stood in for here), and a
// family that took the access away goes back to Connect.   node app/tests/gcal.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 360, height: 760 } })).newPage(),
    errs = [],
    out = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.evaluate(() => {
    Object.assign(S, { setup: true, child: "Liri", age: 6, board: "combined", subjects: ["sci"], levels: { sci: 1 } });
    S.guide = { on: false };
    ob = null;
    window.CALLS = [];
    window.DK_PLATFORM = {
      name: "web",
      gcalLink: async () => CALLS.push("link"),
      gcal: async (q) => {
        CALLS.push(q.action);
        if (window.GONE) throw Object.assign(new Error("gone"), { code: "needs_reauth" });
        return {
          list: [{ id: "me", name: "Me", primary: true }],
          cals: ["me"],
          events: [
            {
              id: "a1",
              summary: "Swimming",
              start: { dateTime: today + "T16:00:00" },
              end: { dateTime: today + "T17:00:00" },
            },
            { id: "a2", summary: "Holiday", start: { date: today }, end: { date: today } },
            {
              id: "a1",
              summary: "Swimming",
              start: { dateTime: today + "T16:00:00" },
              end: { dateTime: today + "T17:00:00" },
            },
          ],
        };
      },
    };
    render();
  });
  const ok = (name, v) => out.push(`${v ? "ok  " : "FAIL"} ${name}`);
  const card = () => p.evaluate(() => calendarCard());
  let c = await card();
  ok("not linked: a Connect button and no 'coming soon'", /Connect Google Calendar/.test(c) && !/coming soon/.test(c));
  await p.evaluate(() => ACT.gcsync({}));
  ok("Connect goes to Google", await p.evaluate(() => CALLS.join() === "link"));
  // coming back from Google, the app syncs and does not go to Google again
  await p.evaluate(() => {
    CALLS.length = 0;
    return gcSync(true);
  });
  ok(
    "coming back syncs, no second trip to Google",
    await p.evaluate(() => CALLS.join() === "sync" && S.cal.on === true),
  );
  await p.evaluate(() => {
    S.cal = { on: false };
    CALLS.length = 0;
  });
  await p.evaluate(() => {
    S.cal = { on: true };
    return gcSync(true);
  });
  const st = await p.evaluate(() => ({
    n: S.cal.ev.length,
    t: S.cal.ev.map((e) => e.title + "@" + e.start),
    on: S.cal.on,
    calls: CALLS.join(),
  }));
  ok(
    "events arrive once each, timed and all-day",
    st.n === 2 && st.t.includes("Swimming@16:00") && st.t.includes("Holiday@null"),
  );
  ok("linked card shows the count", /2 events/.test(await card()));
  await p.evaluate(() => {
    window.GONE = true;
    return gcSync(true);
  });
  c = await card();
  ok(
    "access taken away: back to Connect with a message",
    /Connect Google Calendar/.test(c) && /connecting again/.test(c),
  );
  // a plan with a time gets the Add button; once added it says so, and a weekly one repeats
  await p.evaluate(() => {
    window.GONE = false;
    S.cal = { on: true };
    window.ADDED = [];
    DK_PLATFORM.gcal = async (q) => (ADDED.push(q), CALLS.push(q.action), { ok: true });
    S.events = [
      {
        id: "w1",
        title: "Swimming",
        kind: "class",
        who: "kid",
        start: "16:00",
        end: null,
        rep: "weekly",
        days: [1, 3],
        date: null,
        from: today,
      },
      {
        id: "n1",
        title: "Nothing timed",
        kind: "other",
        who: "you",
        start: null,
        end: null,
        rep: "once",
        date: today,
        days: [],
        from: today,
      },
    ];
  });
  ok(
    "Add button only on a plan with a time",
    await p.evaluate(() => evRow(S.events[0]).includes("evgcal") && !evRow(S.events[1]).includes("evgcal")),
  );
  await p.evaluate(() => ACT.evgcal({ dataset: { id: "w1" } }));
  const added = await p.evaluate(() => ADDED[0]);
  ok(
    "weekly plan goes with its days, an hour long, on its first day",
    added.days.join() === "1,3" &&
      added.end === "17:00" &&
      [1, 3].includes(new Date(added.date + "T00:00").getDay()) &&
      added.date >= new Date().toISOString().slice(0, 10),
  );
  ok(
    "once added it says so",
    await p.evaluate(() => evRow(S.events[0]).includes("In Google Calendar") && !evRow(S.events[0]).includes("evgcal")),
  );
  await p.evaluate(() => ACT.gcoff({}));
  ok("unlinking tells the server", await p.evaluate(() => CALLS.includes("unlink")));
  ok("errors none", errs.length === 0);
  console.log(out.join("\n"), errs.join("\n"));
  await b.close();
})();
