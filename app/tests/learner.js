// What DeepKids knows about the child: the page and its corrections, why a lesson comes next, the weekly note, and what IAm
// is told (never the child's name). No AI is called. Usage: node learner.js <app url>
const { chromium } = require("playwright");
const url = process.argv[2];
let fails = 0;
const say = (ok, what, more) => {
  if (!ok) fails++;
  console.log(`${ok ? "✓" : "✗ FAIL"} ${what}${ok || more === undefined ? "" : " " + JSON.stringify(more)}`);
};
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [];
  p.on("pageerror", (e) => errs.push(e.message.slice(0, 160)));
  await p.clock.install({ time: new Date("2026-07-11T10:00:00") }); // a Saturday
  await p.goto(url);
  await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
  const r = await p.evaluate(async () => {
    S = {
      ...fresh(),
      setup: true,
      plus: true,
      child: "Sun",
      age: 8,
      board: "combined",
      mode: "booksplus",
      unschool: false,
      subjects: ["sci"],
      picked: { sci: 1 },
      levels: { sci: 3 },
      start: addDays(today, -20),
      guide: { on: false },
      interests: [{ id: "i1", t: "magnets", links: [], queued: [] }],
      parent: { name: "P", langs: "Tamil, English" },
      notes: [{ id: "n1", text: "Sun gets tired after lunch", date: today }],
    };
    ob = null;
    ACC = "x";
    tab = "today";
    const out = {},
      U = Object.values(DATA.units),
      B = U.find((u) => u.id.endsWith(".L3") && (u.links?.pre || []).some((x) => DATA.units[x])),
      A = B.links.pre.find((x) => DATA.units[x]),
      finish = (id) => (fxSt().done[id] = { "unit:man": addDays(today, -2) }),
      ka = "unit|" + A,
      ub = unitByK("unit|" + B.id);
    out.before = whyNext(ub);
    finish(A);
    S.log.unshift({ date: addDays(today, -2), key: ka, subj: "sci", title: "x", kind: "plan", n: 1, at: 600 });
    S.mins = { [addDays(today, -2) + "|sci"]: 45 };
    save();
    render();
    out.builds = whyNext(ub);
    const q = { id: "q1", k: ka, q: "Is the Sun a star?", a: "Yes", fx: "quiz.0" };
    qRecord(q, false);
    save();
    // shaky ground: the next ready lesson goes before one that builds on it
    out.shaky = shaky(ub);
    const free = { u: unitByK("unit|" + U.find((u) => !u.links?.pre?.length && u.id !== A).id) };
    out.order = readyFirst([{ u: ub }, free])[0].u.k !== ub.k;
    out.back = rfQueue(today).some((x) => x.k === ka);
    tutSt().kid = { likes: ["Sun loves crows"], hard: ["long words"], style: "with stories", notes: ["has a sister"] };
    render();
    out.note = document.querySelector(".weeknote")?.textContent || "";
    out.iam = kidSay(ka);
    openSheet({ mode: "knows" });
    const T = document.getElementById("sheetBody")?.textContent || document.getElementById("main").textContent;
    out.page = ["Tamil", "magnets", "long words", "has a sister", "Is the Sun a star?", "tired after lunch"].filter(
      (x) => !T.includes(x),
    );
    document.querySelector('[data-act="kidforget"][data-id="hard:long words"]').click();
    document.querySelector('[data-act="kidno"][data-id="langs"]').click();
    document.querySelector('[data-act="notedel"]').click();
    out.forgot = !/long words|Tamil/.test(kidSay(ka)) && !tutSt().kid.hard.length && !S.notes.length;
    TUT = { u: { id: A }, chat: [] };
    tutRemember({ kid: { hard: ["long words", "big numbers"] } });
    out.again = tutSt().kid.hard.join();
    TUT = null;
    document.getElementById("kidTell").value = "Loves the river";
    document.querySelector('[data-act="kidtell"]').click();
    out.told = S.notes.map((n) => n.text).join();
    // the talk with IAm stays, and a big question starts afresh
    iamChat().push({ r: "me", t: "hello", at: 1 });
    out.chat = iamChat().length === 1 && S.iamchat[0].t === "hello";
    // a family that mastered a lesson the old way keeps it
    S.rfDays = 0;
    S.rfm = {};
    S.qa = Object.fromEntries([0, 1, 2, 3, 4].map((i) => ["m" + i, { k: ka, q: "m" + i, r: 1, rf: 1, rd: today }]));
    _answersBy = null;
    fxSt().ref = {};
    fixMastered();
    out.kept = statusOf(ka);
    if (sheet.open) sheet.close();
    return out;
  });
  say(!r.before && /^Builds on /.test(r.builds), "a lesson says why it comes next", r);
  say(r.shaky && r.order, "a lesson waits while what it builds on is unsure", r);
  say(r.back, "a wrong answer brings the lesson back", r);
  say(/1 day of learning, 45 min/.test(r.note) && /Finished:/.test(r.note), "the weekly note sums up the week", r.note);
  say(!/\bSun\b(?! a star)/i.test(r.iam.replace(/the child/g, "")), "IAm is never told the child's name", r.iam);
  say(
    ["long words", "magnets", "with stories", "right answer: Yes"].every((x) => r.iam.includes(x)),
    "IAm is told what the child loves, finds hard and got wrong",
    r.iam,
  );
  say(!r.page.length, "the page shows all of it", r.page);
  say(r.forgot && r.again === "big numbers", "a line taken away is forgotten, and not learned again", r);
  say(r.told === "Loves the river", "the parent can add something", r.told);
  say(r.chat, "the talk with IAm is kept", r);
  say(r.kept === "mastered", "lessons mastered before stay mastered", r.kept);
  say(!errs.length, "no page errors", errs);
  await b.close();
  process.exit(fails ? 1 : 0);
})();
