/* Goals: a learning goal, a habit and a growing goal are each set from nothing, on a phone and on a laptop, then show where
   they should (Planner, Today, the weekend note), and nothing in the plan changes until a goal is set.
     node app/tests/goals.js http://127.0.0.1:8765/app.html [folder for screenshots] */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html",
  SHOTS = process.argv[3];
const LESSONS = ["sci.plants.plant-parts.L3", "sci.sky.moon-phases.L3", "sci.sky.solar-system.L3"].map(
  (x) => "unit|" + x,
);
const FAMILY = {
  setup: true,
  board: "combined",
  boards: [],
  child: "Anu",
  age: 8,
  subjects: ["sci"],
  levels: { sci: 3 },
  picked: { sci: 1 },
  days: { sci: [1, 2, 3, 4, 5] },
  start: "2026-12-01",
};
let bad = 0;
const say = (ok, what, more) => {
  if (!ok) bad++;
  console.log(`goals ${what}: ${ok ? "ok" : "FAIL " + JSON.stringify(more ?? "")}`);
};
async function open(b, width, height, more, at = "2026-12-24T10:00:00") {
  const p = await b.newPage({ viewport: { width, height }, timezoneId: "Asia/Kolkata" });
  p.setDefaultTimeout(8000);
  p.setDefaultNavigationTimeout(30000);
  await p.clock.setFixedTime(new Date(at + "+05:30"));
  p.on("pageerror", (e) => say(false, `no page errors at ${width}`, e.message.slice(0, 200)));
  await p.route(
    (u) => !["localhost", "127.0.0.1"].includes(u.hostname),
    (r) => r.abort(),
  );
  await p.addInitScript(
    (s) => {
      localStorage.setItem("dk-acct", "919876543210");
      if (!localStorage.getItem("dk-state-919876543210"))
        localStorage.setItem("dk-state-919876543210", JSON.stringify(s));
    },
    { ...FAMILY, ...more },
  );
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup");
  await p.evaluate(
    "S.guide = { on: false }; document.getElementById('guide')?.remove(); tab = 'week'; ui.seg = { week: 'days' }; render()",
  );
  p.wide = width > 999;
  return p;
}
const words = (p, sel = "body") => p.evaluate((s) => document.querySelector(s)?.innerText || "", sel);
const tap = (p, sel, text) =>
  (text ? p.locator(sel, { hasText: text }) : p.locator(sel)).locator("visible=true").first().click();
// nothing wider than its place, no button label cut, no label over another
const tidy = (p) =>
  p.evaluate(() => {
    const out = [],
      box = document.querySelector("dialog[open] .sbody") || document.documentElement;
    if (box.scrollWidth > box.clientWidth + 1) out.push("wider than its place");
    for (const e of box.querySelectorAll("button"))
      if (e.offsetWidth && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX !== "visible")
        out.push("cut: " + e.innerText.trim());
    return out;
  });
async function look(p, name) {
  const t = await tidy(p);
  say(!t.length, `${name} fits at ${p.viewportSize().width}`, t);
  if (SHOTS) {
    await p.waitForTimeout(450);
    await p.screenshot({ path: `${SHOTS}/${p.viewportSize().width}-${name}.png` });
  }
}
const planner = async (p) => {
  if (!p.wide && !(await p.evaluate(() => document.querySelector("[data-fold=Goals]").open)))
    await p.locator("[data-fold=Goals] summary").click();
};

async function learning(b, w, h) {
  const p = await open(b, w, h),
    at = ` (${w})`;
  if (!p.wide) {
    say(!(await p.evaluate(() => document.querySelector("[data-fold=Goals]").open)), "closed at first on a phone" + at);
    say(/None set yet/.test(await words(p, "[data-fold=Goals]")), "says none is set" + at);
    await look(p, "planner-closed");
  }
  await planner(p);
  await look(p, "planner-empty");
  const before = await p.evaluate("JSON.stringify([S.next, S.later, S.extra, dayPlan(today).map((i) => i.id)])");
  await tap(p, "[data-act=goalnew][data-k=learn]");
  say(
    await p.evaluate(() => document.querySelector("[data-act=goalstep][data-step=list]").disabled),
    "nothing chosen at first" + at,
  );
  await look(p, "learn-topics");
  // a lesson each from two topics, and a third through the search
  for (const k of LESSONS.slice(0, 2)) {
    await p.evaluate((x) => {
      const t = goalTopics().find(([, , L]) => L.some((u) => u.k === x));
      window.__t = t[0] + "|" + t[1];
    }, k);
    if ((await p.locator("[data-act=goaltopics]").count()) && (await p.evaluate("ui.sheet.step")) === "pick")
      await tap(p, "[data-act=goaltopics]");
    await p.evaluate(() => document.querySelector(`[data-act=goaltopic][data-t="${CSS.escape(window.__t)}"]`).click());
    await tap(p, `[data-act=goaltick][data-k="${k}"].gtick`);
    await look(p, "learn-topic");
    await p.evaluate("goBack()");
    await p.waitForFunction("ui.sheet?.step === 'pick'");
  }
  await look(p, "learn-topics-chosen");
  await p.locator("#goalQ").pressSequentially("solar system");
  say(
    (await p.evaluate("document.activeElement.id + document.activeElement.value")) === "goalQsolar system",
    "typing keeps its place" + at,
  );
  await look(p, "learn-search");
  await tap(p, `[data-act=goaltick][data-k="${LESSONS[2]}"].gtick`);
  await p.locator("#goalQ").fill("");
  say(
    before === (await p.evaluate("JSON.stringify([S.next, S.later, S.extra, dayPlan(today).map((i) => i.id)])")),
    "the plan waits for the goal to be set" + at,
  );
  await tap(p, "[data-act=goalstep][data-step=list]");
  await p.locator("#goalName").fill("Our January science");
  await look(p, "learn-list");
  if (await p.locator("[data-act=goalprenot]").count()) {
    const n = await p.evaluate("ui.goal.ks.length");
    await tap(p, "[data-act=goalpre]");
    say(await p.evaluate((n) => ui.goal.ks.length === n + 1, n), "a lesson the others build on is added" + at);
    await p.evaluate(
      (L) => ((ui.goal.ks = L), ui.goal.no.push(...unitLinks(unitBy(L[0]), "pre")), renderSheet()),
      LESSONS,
    );
    while (await p.locator("[data-act=goalprenot]").count()) await tap(p, "[data-act=goalprenot]");
  }
  // drag the last lesson to the top
  const hand = p.locator("#sheetBody .qlist .dh"),
    a = await hand.nth(2).boundingBox(),
    z = await hand.nth(0).boundingBox();
  await p.mouse.move(a.x + 10, a.y + 10);
  await p.mouse.down();
  await p.mouse.move(z.x + 10, a.y - 30, { steps: 4 });
  await p.mouse.move(z.x + 10, z.y - 12, { steps: 8 });
  await p.mouse.up();
  const order = await p.evaluate("ui.goal.ks");
  say(order[0] === LESSONS[2] && order.length === 3, "a lesson is dragged to the top" + at, order);
  say((await p.locator("#goalName").inputValue()) === "Our January science", "the name stays after a drag" + at);
  if (!p.wide) await tap(p, "[data-act=goalstep][data-step=date]");
  say(await p.evaluate(() => document.querySelector("[data-act=goalset]").disabled), "no date is chosen at first" + at);
  say(
    /12 study days.*earliest is 8 January/s.test(await words(p, "#sheetBody")),
    "the earliest date" + at,
    await words(p, "#sheetBody"),
  );
  await look(p, "learn-date");
  await tap(p, "[data-act=goalby]", "Pick a date");
  await p.locator("#goalBy").fill("2027-01-06");
  say(
    /6 January is 2 study days short/.test(await words(p, "#sheetBody")),
    "a date too early says so" + at,
    await words(p, "#sheetBody"),
  );
  say(/There are 10 study days until then/.test(await words(p, "#sheetBody")), "how many days there are" + at);
  say(
    await p.evaluate(() => document.querySelector("[data-act=goalset]").disabled),
    "an early date needs an answer" + at,
  );
  await look(p, "learn-early");
  const fixes = await p.locator("[data-act=goalfix]").allInnerTexts();
  say(
    /Finish by 8 January/.test(fixes[0]) &&
      /Saturdays and Sundays: 4 more days/.test(fixes[1]) &&
      /Leave out/.test(fixes[2]),
    "what could change" + at,
    fixes,
  );
  await tap(p, "[data-act=goalfix]", "Saturdays");
  await tap(p, "[data-act=goalset]");
  await p.waitForFunction("!ui.sheet && !sheet.open");
  const g = await p.evaluate(
    "({ g: S.goals.learn, days: upcoming().filter((x) => S.goals.learn.ks.includes(x.u.k)).map((x) => x.date), next: S.next.sci.slice(0, 3), end: goalLearn(S.goals.learn).say, tab })",
  );
  say(g.tab === "week" && g.g.by === "2027-01-06" && g.g.wk === 1, "the goal is set, back on the Planner" + at, g);
  say(g.next.join() === order.join(), "its lessons come first in the plan" + at, g.next);
  say(g.days.includes("2026-12-26") && g.days.at(-1) <= "2027-01-06", "weekends are used for it" + at, g.days);
  say(
    await p.evaluate("!upcoming().some((x) => isWeekend(x.date) && !S.goals.learn.ks.includes(x.u.k))"),
    "weekends are only for the goal" + at,
  );
  await planner(p);
  say(
    /Our January science/.test(await words(p, "#main")) && /0 of 3 lessons done. On time/.test(await words(p, "#main")),
    "the card" + at,
  );
  await p.reload();
  await p.waitForFunction("S?.setup");
  await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove(); tab = 'today'; render()");
  say(/For your goal/.test(await words(p, "#main")), "the lesson is flagged on Today, after a reload too" + at);
  await look(p, "today-learn");
  // a lesson done moves it on; the weekend off again when the goal is changed; a goal stopped gives the plan back
  await p.evaluate((k) => (markLearnt(unitBy(k)), (tab = "week"), commit()), LESSONS[2]);
  await planner(p);
  say(/1 of 3 lessons done/.test(await words(p, "#main")), "a lesson done counts" + at);
  await tap(p, "[data-act=goaledit][data-k=learn]");
  say(
    await p.evaluate(() => /Done/.test(document.querySelector("#sheetBody .gpick").innerText)),
    "Change shows what is done" + at,
  );
  await look(p, "learn-change");
  await tap(p, "[data-act=goalstop]");
  await tap(p, "[data-act=goalstopyes]");
  await p.waitForFunction("!ui.sheet");
  say(
    await p.evaluate(
      "!S.goals.learn && S.goals.past.length === 1 && !(S.next.sci || []).some((k) => S.goals.past[0].ks.includes(k) && !lessonDone(k))",
    ),
    "a goal stopped gives the plan back" + at,
  );
  await planner(p);
  await tap(p, "[data-act=goalpast]");
  say(/1 of 3 lessons done/.test(await words(p, "#sheetBody")), "earlier goals are kept" + at);
  await look(p, "past");
  await p.close();
}

// a goal that ends leaves the family's own order as it was, whatever they took out of the plan meanwhile
async function orderBack(b) {
  const p = await open(b, 400, 860);
  const bad = await p.evaluate(() => {
    let s = 7,
      bad = 0;
    const r = () => (s = (s * 48271) % 2147483647) / 2147483647,
      keep = JSON.stringify(S),
      all = [...new Set(levelUnits("sci", 3).map((u) => u.k))].filter((k) => !lessonDone(k));
    for (let t = 0; t < 300; t++) {
      const mix = [...all].sort(() => r() - 0.5),
        L = mix.slice(0, 2 + Math.floor(r() * 8)),
        g = { id: "g", set: today, ks: [...L.filter(() => r() < 0.4), ...mix.slice(20, 21)] };
      S.next = { sci: [...L] };
      goalPlace(g);
      const gone = L.filter((k) => !g.ks.includes(k) && r() < 0.4);
      S.next.sci = S.next.sci.filter((k) => !gone.includes(k));
      goalUnplace(g);
      if (S.next.sci.join() !== L.filter((k) => !gone.includes(k)).join()) bad++;
    }
    S = JSON.parse(keep);
    return bad;
  });
  say(!bad, `the order comes back when a goal ends${bad ? ": wrong " + bad + " times of 300" : ""}`);
  await p.close();
}

async function others(b, w, h) {
  const p = await open(b, w, h),
    at = ` (${w})`;
  await planner(p);
  await tap(p, "[data-act=goalnew][data-k=habit]");
  say(!(await p.locator("#sheetBody [aria-pressed=true]").count()), "a habit starts with nothing chosen" + at);
  await look(p, "habit-what");
  await tap(p, "[data-act=goalwhat]", "Read together");
  say(
    await p.evaluate(() => document.querySelector("[data-act=goalset]").disabled),
    "a habit asks how often first" + at,
  );
  await look(p, "habit-how");
  await tap(p, "[data-f=often]", "Pick days");
  for (const d of [1, 4]) await tap(p, `[data-act=goalday][data-d="${d}"]`);
  await tap(p, "[data-f=often]", "Weekdays");
  await tap(p, "[data-f=mins]", "20 min");
  await tap(p, "[data-f=when]", "After lunch");
  await tap(p, "[data-f=len]", "For a month");
  await look(p, "habit-ready");
  say(/Until 23 January/.test(await words(p, "#sheetBody")), "the day a month ends" + at, await words(p, "#sheetBody"));
  await tap(p, "[data-act=goalset]");
  await p.waitForFunction("!ui.sheet && !sheet.open");
  await planner(p);
  await tap(p, "[data-act=goalnew][data-k=grow]");
  await look(p, "grow-what");
  await p.locator("#goalOwn").fill("Being patient <b>");
  await tap(p, "[data-act=goalown]");
  await tap(p, "[data-f=len]", "3 months");
  await tap(p, "[data-f=ask]", "Saturday");
  await look(p, "grow-ready");
  await tap(p, "[data-act=goalset]");
  await p.waitForFunction("!ui.sheet && !sheet.open");
  await planner(p);
  say(/Being patient <b>/.test(await words(p, "#main")), "their own words are shown as written" + at);
  await look(p, "planner-set");
  // Today: the habit ticks like anything else
  await p.evaluate("tab = 'today'; render()");
  const it = await p.evaluate(
    "(({ id, at, dur, title }) => ({ id, at, dur, title }))(dayPlan(today).find((i) => i.kind === 'habit'))",
  );
  say(it.dur === 20 && it.at >= 13 * 60 + 45, "the habit comes after lunch" + at, it);
  say(
    await p.evaluate(
      "(L => L.every((a, i) => L.every((b, j) => i <= j || a.at >= b.at + b.dur || b.at >= a.at + a.dur)))(dayPlan(today).filter((i) => ['habit', 'lesson', 'warm'].includes(i.kind) && !i.anytime))",
    ),
    "it sits on nothing else" + at,
  );
  await look(p, "today-habit");
  await tap(p, `[data-act=tlcheck][data-id="${it.id}"]`);
  say(await p.evaluate((id) => !!S.tl[today + "|" + id], it.id), "the habit is ticked" + at);
  await p.evaluate("tab = 'week'; render()");
  await planner(p);
  say(/1 day so far this week/.test(await words(p, "#main")), "the tick shows in the Planner" + at);
  // the weekend: progress, the same again, and one question
  await p.clock.setFixedTime(new Date("2026-12-26T11:00:00+05:30"));
  await p.evaluate("S.goals.habit.set = '2026-12-21'; S.goals.grow.set = '2026-12-21'; save()");
  await p.reload();
  await p.waitForFunction("S?.setup");
  await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove(); tab = 'today'; render()");
  say(
    /1 of 5 days. Next week, the same\?/.test(await words(p, ".weeknote")),
    "the weekend note counts the habit" + at,
    await words(p, ".weeknote"),
  );
  await p.locator(".weeknote").scrollIntoViewIfNeeded();
  await look(p, "weeknote");
  await tap(p, "[data-act=habitsame]");
  say(!/the same\?/.test(await words(p, ".weeknote")), "Same is answered once" + at);
  await p.locator("#growWeek").fill("Waited for a turn at the swing");
  await tap(p, "[data-act=growsave]");
  say(!(await p.locator("#growWeek").count()), "the question goes once it is answered" + at);
  await p.evaluate("tab = 'week'; render()");
  await planner(p);
  say(/Waited for a turn at the swing/.test(await words(p, "#main")), "what they noticed is on the card" + at);
  await tap(p, "[data-act=goaledit][data-step=notes]");
  await look(p, "grow-notes");
  await p.close();
}

// the rules that need no taps
async function rules(b) {
  const p = await open(b, 390, 844);
  const R = await p.evaluate((L) => {
    const out = {},
      base = {
        id: "h",
        title: "Read together",
        mins: "20",
        when: "any",
        set: "2026-12-21",
        until: "2027-12-31",
        days: [],
      };
    S.goals = { habit: { ...base, often: "3" } };
    const on = (d) => habitOn(S.goals.habit, d);
    out.offered = on(today);
    ["2026-12-21", "2026-12-22", "2026-12-23"].forEach((d) => (S.tl[d + "|habit-h"] = 1));
    out.enough = !on(today) && !on("2026-12-26") && on("2026-12-22");
    out.nextWeek = ["2026-12-28", "2026-12-29", "2026-12-30"].map(on).join() === "true,false,true";
    render();
    out.past = dayPlan("2026-12-22").some((i) => i.kind === "habit" && i.done);
    out.missed = !dayPlan("2026-12-20").some((i) => i.kind === "habit");
    goalOver("habit");
    render();
    out.stopped =
      dayPlan("2026-12-22").some((i) => i.kind === "habit") && !dayPlan(today).some((i) => i.kind === "habit");
    out.span = [goalSpan("2027-01-31", "m"), goalSpan("2026-12-24", "w"), goalSpan("2026-12-24", "y")].join();
    // once a month: asked on the 1st or after, never in the first days of a new goal
    S.goals.grow = { id: "g", title: "x", ask: "m", set: "2026-12-24", until: "2027-12-01" };
    out.monthEarly = growAsks();
    // two phones: each noticed something, and one of them stopped the learning goal
    S.goalNotes = [];
    const A = JSON.parse(JSON.stringify(S)),
      base2 = JSON.parse(JSON.stringify(S)),
      B = JSON.parse(JSON.stringify(S));
    A.goalNotes.push({ id: "a", g: "g", d: today, t: "one" });
    B.goalNotes.push({ id: "b", g: "g", d: today, t: "two" });
    B.goals.habit = { ...base, often: "all", at: 5 };
    A.updatedAt = 10;
    B.updatedAt = 20;
    const m = joinFamily(base2, A, B);
    out.join = m.goalNotes.length === 2 && !!m.goals.habit;
    // a goal set and stopped leaves the plan as it was
    S.goals = {};
    S.next = { sci: [L[1], L[0]] };
    const was = JSON.stringify(schedule("sci", 60).map((x) => x.u.k));
    const g = { id: "l", ks: [L[2], L[0]], by: "2027-02-01", set: today, name: "x" };
    goalPlace(g);
    goalKeep("learn", g);
    out.first = schedule("sci", 60)[0].u.k === L[2];
    goalOver("learn");
    out.back = JSON.stringify(schedule("sci", 60).map((x) => x.u.k)) === was;
    return out;
  }, LESSONS);
  say(R.offered && R.enough && R.nextWeek, "three days a week is offered until there are three", R);
  say(R.past && R.missed && R.stopped, "past days show only what was done", R);
  say(R.span === "2027-02-27,2026-12-30,2027-12-23", "how long a goal lasts", R.span);
  say(R.monthEarly === "", "a new goal is not asked about at once", R.monthEarly);
  say(R.join, "two phones keep both notes", R);
  say(R.first && R.back, "stopping a goal puts the plan back", R);
  await p.close();
}

async function unschooling(b, w, h) {
  const p = await open(b, w, h, { unschool: true });
  await p.evaluate((L) => {
    const g = { id: "l", ks: L, by: "2027-02-01", set: today, name: "Our January science" };
    goalPlace(g);
    goalKeep("learn", g);
    goalKeep("habit", {
      id: "h",
      title: "Go outdoors",
      often: "all",
      mins: "0",
      when: "any",
      len: "m",
      until: "2027-01-23",
      set: today,
      days: [],
    });
    ui.uw = null;
    tab = "today";
    commit();
  }, LESSONS);
  say(/Go outdoors/.test(await words(p, "#main")), `Unschooling shows the habit (${w})`);
  await look(p, "unschool");
  await tap(p, "[data-act=tlcheck][data-id=habit-h]");
  say(await p.evaluate("!!S.tl[today + '|habit-h']"), `and it ticks (${w})`);
  await p.close();
}
(async () => {
  const b = await chromium.launch();
  await Promise.all([
    rules(b),
    unschooling(b, 390, 844).then(() => unschooling(b, 1440, 900)),
    learning(b, 390, 844),
    learning(b, 1440, 900),
  ]);
  await orderBack(b);
  await Promise.all([others(b, 390, 844), others(b, 1440, 900), others(b, 820, 1180)]);
  await b.close();
  console.log(bad ? `goals FAIL (${bad})` : "goals ok");
  process.exit(bad ? 1 : 0);
})().catch((e) => {
  console.log("goals FAIL", e.message.slice(0, 700));
  process.exit(1);
});
