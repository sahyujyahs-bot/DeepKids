/* What a parent types is read as they meant it, and the days change by it. A sentence and how the app reads it back, on
   Monday 28 December 2026, for a family with a Dance class on Thursdays at 5 pm. node planread.js <url> */
const { chromium } = require("playwright");
const SAID = [
  [
    "Goa from 30 December to 4 January",
    "Goa | outing | outing · Wed, Dec 30 to Mon, Jan 4 · all day · lessons wait, then carry on",
  ],
  ["Dance class cancelled tomorrow", "Dance class | cancel | Cancelled: Tue, Dec 29. The rest stay as they are"],
  ["swimming every alternate Saturday 9 am", "Swimming | class | class · Every other Sat · 9:00 am–10:00 am"],
  ["Tabla every Tuesday 5 pm till March", "Tabla | class | class · Tue until Wed, Mar 31 · 5:00 pm–6:00 pm"],
  [
    "travelling from 2 to 9 January",
    "Travelling | outing | outing · Sat, Jan 2 to Sat, Jan 9 · all day · lessons wait, then carry on",
  ],
  ["Dance moved to Friday", "Dance class | move | This one time: Thu, Dec 31 moves to Fri, Jan 1, 5:00 pm"],
  ["Dance moved to 6", "Dance class | update | Change “Dance class”: 6:00 pm–7:00 pm"],
  [
    "Dance moved from Thursday to Saturday 4 pm",
    "Dance class | move | This one time: Thu, Dec 31 moves to Sat, Jan 2, 4:00 pm",
  ],
  ["No lessons next week", "No lessons | off | Mon, Jan 4 to Sun, Jan 10 · lessons wait, then carry on"],
  ["Chess from 10 January every Sunday 4pm", "Chess | class | class · Sun from Sun, Jan 10 · 4:00 pm–5:00 pm"],
  ["unwell today", "Anu is unwell | off | Mon, Dec 28 · lessons wait, then carry on"],
  ["We went to the zoo yesterday", "Went to the zoo | did | Learning from life · Sun, Dec 27"],
  ["Birthday party 2027 on 5 January 2027", "Birthday party | outing | outing · Tue, Jan 5 · time not set"],
  ["Birthday party on Saturday at 5", "Birthday party | outing | outing · Sat, Jan 2 · 5:00 pm–6:00 pm"],
  ["Swimming every Tue and Thu, 5 to 6 pm", "Swimming | class | class · Tue, Thu · 5:00 pm–6:00 pm"],
  [
    "Trip Saturday and Sunday",
    "Trip | outing | outing · Sat, Jan 2 · all day · lessons wait, then carry on // Trip | outing | outing · Sun, Jan 3 · all day · lessons wait, then carry on",
  ],
  [
    "This weekend trip to Lonavala",
    "Trip Lonavala | outing | outing · Sat, Jan 2 · all day · lessons wait, then carry on // Trip Lonavala | outing | outing · Sun, Jan 3 · all day · lessons wait, then carry on",
  ],
  ["Karate cancelled tomorrow", "- // MISS Karate"],
  [
    "Library every 2nd and 4th Saturday 10 am",
    "Library | outing | outing · 2nd and 4th Sat of the month · 10:00 am–11:00 am",
  ],
  ["Math tuition Monday to Friday 4 to 5 pm", "Math tuition | class | class · Mon–Fri · 4:00 pm–5:00 pm"],
  [
    "Visit nani 24-28 January",
    "Visit nani | outing | outing · Sun, Jan 24 to Thu, Jan 28 · all day · lessons wait, then carry on",
  ],
  ["Holiday on 26 January", "Holiday | outing | outing · Tue, Jan 26 · all day · lessons wait, then carry on"],
  [
    "Winter holidays from 20 December to 2 January",
    "Winter holidays | outing | outing · Sun, Dec 20 to Sat, Jan 2 · all day · lessons wait, then carry on",
  ],
  [
    "Swimming camp 2 to 6 January 9 to 11 am",
    "Swimming camp | class | class · Every day from Sat, Jan 2 until Wed, Jan 6 · 9:00 am–11:00 am",
  ],
  ["Buy chart paper", "Buy chart paper | todo | todo · Mon, Dec 28"],
  ["Doctor appointment on 3 January at 11 am", "Doctor appointment | other | other · Sun, Jan 3 · 11:00 am–12:00 pm"],
  ["Dance stopped", "Dance class | stop | Stops for good from Mon, Dec 28"],
  ["Dance classes are now on Fridays", "Dance class | update | Change “Dance class”: Fri"],
  ["Dance moved to Fridays 5 pm", "Dance class | update | Change “Dance class”: Fri · 5:00 pm–6:00 pm"],
  [
    "Goa trip for 5 days from 3 January",
    "Goa trip | outing | outing · Sun, Jan 3 to Thu, Jan 7 · all day · lessons wait, then carry on",
  ],
  [
    "fever, no lessons for 2 days",
    "Anu is unwell | off | Mon, Dec 28 · lessons wait, then carry on // No lessons | off | Mon, Dec 28 to Tue, Dec 29 · lessons wait, then carry on",
  ],
  ["Cancel the milk", "Cancel milk | todo | todo · Mon, Dec 28"],
  ["Piano practice daily 7 to 7:30 pm", "Piano practice | class | class · Every day · 7:00 pm–7:30 pm"],
  ["Tabla on alternate days 5 pm", "Tabla | class | class · Mon, Wed, Fri · 5:00 pm–6:00 pm"],
  ["Exam on 12/1", "Exam | other | other · Tue, Jan 12 · time not set"],
  [
    "Pottery class for 3 weeks every Wednesday 3 pm",
    "Pottery class | class | class · Wed until Sun, Jan 17 · 3:00 pm–4:00 pm",
  ],
  [
    "We have a microscope and two comics",
    "Microscope | have | Library · equipment // Two comics | have | Library · book",
  ],
  [
    "Dance cancelled on 31 December and 7 January",
    "Dance class | cancel | Cancelled: Thu, Dec 31. The rest stay as they are // Dance class | cancel | Cancelled: Thu, Jan 7. The rest stay as they are",
  ],
  ["Rest 1 hour after dance", "Rest | rest | rest · Thu · 6:00 pm–7:00 pm"],
  [
    "Dentist next Monday 10:30",
    "Dentist | other | other · Mon, Jan 4 · 10:30 am–11:30 am // ASK Is Dentist at 10:30 in the morning or the evening?",
  ],
  [
    "Swimming on Tuesday Thursday 5-6pm and art on Saturday 11am",
    "Swimming | class | class · Tue, Thu · 5:00 pm–6:00 pm // Art | class | class · Sat · 11:00 am–12:00 pm",
  ],
  ["Liri goes to football on weekdays 6 pm", "Football | class | class · Mon–Fri · 6:00 pm–7:00 pm"],
];
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ timezoneId: "Asia/Kolkata" }),
    bad = [];
  p.on("pageerror", (e) => bad.push("page error " + e.message));
  await p.clock.install({ time: new Date("2026-12-28T10:00:00+05:30") });
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (r) => r.abort(),
  );
  await p.addInitScript(() => {
    const day = (d) => ({ rep: "weekly", days: [d], from: "2026-12-01", start: "17:00", end: "18:00" });
    localStorage.setItem("dk-acct", "9");
    localStorage.setItem(
      "dk-state-9",
      JSON.stringify({
        setup: true,
        board: "combined",
        boards: [],
        subjects: ["sci"],
        levels: { sci: 2 },
        child: "Anu",
        parent: { name: "Mia", saved: 1 },
        paceSet: 1,
        picked: { sci: 1 },
        start: "2026-12-01",
        since: "2026-12-01",
        interests: [],
        guide: { on: false },
        events: [{ id: "d1", title: "Dance class", kind: "class", who: "kid", ...day(4) }],
      }),
    );
  });
  await p.goto(process.argv[2] || "http://127.0.0.1:8777/app.html");
  await p.waitForFunction("typeof S !== 'undefined' && S?.setup && DATA?.units");
  const read = await p.evaluate(
    (L) =>
      L.map((t) => {
        const r = readOnPhone(t);
        return [
          ...(r.items.length ? r.items.map((x) => [x.title, x.type, parsedLine(x)].join(" | ")) : ["-"]),
          ...(r.asks.length ? ["ASK " + r.asks.map((a) => a.q).join(";")] : []),
          ...(r.miss.length ? ["MISS " + r.miss] : []),
          ...(r.left.length ? ["LEFT " + r.left] : []),
        ].join(" // ");
      }),
    SAID.map((x) => x[0]),
  );
  SAID.forEach(([t, want], i) => read[i] !== want && bad.push(`"${t}"\n  read as ${read[i]}\n  meant   ${want}`));
  // and the days themselves
  const r = await p.evaluate(() => {
    const say = (t) => {
        ui.dump = {};
        localDump(t);
        addParsed();
      },
      days = () => schedule("sci", 8).map((x) => x.date),
      has = (d, t) => eventsOn(d).some((e) => e.title === t),
      o = { before: days() };
    say("Goa from 30 December to 4 January");
    o.trip = days();
    ACT.evkeep({ dataset: { id: S.events.find((e) => e.title === "Goa").id } });
    o.kept = days();
    say("Dance moved to Friday");
    say("Dance cancelled on 14 January");
    say("Tabla every alternate Tuesday 5 pm till March");
    o.dance = ["2026-12-31", "2027-01-01", "2027-01-07", "2027-01-14", "2027-01-21"].map((d) => has(d, "Dance class"));
    o.tabla = ["2026-12-29", "2027-01-05", "2027-01-12", "2027-03-23", "2027-04-06"].map((d) => has(d, "Tabla"));
    return o;
  });
  const away = (L) => L.some((d) => d >= "2026-12-30" && d <= "2027-01-04");
  if (!away(r.before) || away(r.trip)) bad.push("lessons do not wait for a trip: " + r.trip);
  if (!away(r.kept)) bad.push("“Keep lessons” does not bring them back");
  if (r.dance.join() !== "false,true,true,false,true") bad.push("a class moved once and cancelled once: " + r.dance);
  if (r.tabla.join() !== "true,false,true,true,false") bad.push("every other week until March: " + r.tabla);
  await b.close();
  console.log(bad.length ? "planread FAIL\n" + bad.join("\n") : "planread ok");
  process.exit(bad.length ? 1 : 0);
})();
