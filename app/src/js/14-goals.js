/* Goals: one of each kind at a time. A learning goal is a few lessons to finish by a date, a habit is something the family
   does often, a growing goal is something they would like to notice more. S.goals holds the three (learn, habit, grow) and the
   ones that are over (past); what a parent noticed is in S.goalNotes, so two phones never lose a line. The lessons of a goal
   sit at the front of the family's own order (S.next), so the day plan needs no rules of its own. No AI: dates are counted
   from the plan itself, and nothing in the plan changes until the family sets the goal. */
const GOALS = {
  learn: ["Learning", "What shall we learn?", "Lessons to finish by a date", "A learning goal"],
  habit: ["Habit", "What shall we do often?", "Something you do together, again and again", "A habit"],
  grow: ["Growing", "What shall we notice?", "Something you would like to see more of", "A growing goal"],
};
const GOAL_HABITS = [
  ["Read together", "iam-read"],
  ["Go outdoors", "day-sport"],
  ["Do an experiment", "day-science"],
  ["Cook together"],
  ["Draw or make something"],
  ["Look after a plant"],
  ["Play music or sing"],
];
const GOAL_GROWS = [
  "Asking “how do we know?”",
  "Trying again after a mistake",
  "Listening to other views",
  "Noticing the living beings around us",
  "Explaining in their own words",
  "Working on their own",
];
// the choices of a habit and of a growing goal: [the question, [value, label]…]
const GOAL_ASKS = {
  often: [
    "How often?",
    ["all", "Every day"],
    ["wd", "Weekdays"],
    ["3", "3 days a week"],
    ["1", "Once a week"],
    ["pick", "Pick days"],
  ],
  mins: ["How long?", ["10", "10 min"], ["20", "20 min"], ["30", "30 min"], ["0", "No set time"]],
  when: ["When in the day?", ["am", "Morning"], ["noon", "After lunch"], ["bed", "Evening"], ["any", "Any time"]],
  len: ["Until when?", ["w", "For a week"], ["m", "For a month"], ["y", "For a year"]],
  span: ["For how long?", ["m", "A month"], ["q", "3 months"], ["y", "A year"]],
  ask: ["When shall we ask what you noticed?", ["6", "Saturday"], ["0", "Sunday"], ["m", "Once a month"]],
};
const goalOf = (kind) => S.goals?.[kind];
const goalDay = (d) => parse(d).toLocaleDateString("en-IN", { day: "numeric", month: "long" });
const goalCount = (n, what) => `${n} ${what}${n === 1 ? "" : "s"}`;
const lessonDone = (k) => rank[statusOf(k)] >= 2;
// the last day of a span that starts on `from`: a week, one or three months, a year
function goalSpan(from, len) {
  if (len === "w") return addDays(from, 6);
  const d = parse(from),
    day = d.getDate();
  d.setDate(1);
  d.setMonth(d.getMonth() + { m: 1, q: 3, y: 12 }[len]);
  d.setDate(Math.min(day, new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); // 31 January and a month is 28 February
  return addDays(iso(d), -1);
}

/* Learning: the lessons, and the dates the plan gives them */
// a goal's lessons, without any the family has since marked "not for me"
const goalUnits = (g) => g.ks.map(unitBy).filter((u) => u && !uxNo().includes(u.k.slice(5)));
// the days the goal's lessons fall on, one list for each subject. `draft` counts as if they were already first in the plan
function goalDates(ks, wk, draft) {
  const left = ks.map(unitBy).filter((u) => u && !lessonDone(u.k));
  return [...new Set(left.map((u) => u.subj))].map((s) => {
    const mine = left.filter((u) => u.subj === s),
      q = planQueue(s),
      queue = draft ? [...mine.flatMap(sessionsLeft), ...q.filter((x) => !ks.includes(x.u.k))] : q,
      need = mine.reduce((n, u) => n + sessionsLeft(u).length, 0),
      dates = schedule(s, 900, queue, wk)
        .filter((x) => ks.includes(x.u.k))
        .map((x) => x.date);
    return { s, need, dates };
  });
}
// the day the last of them is done; "" when that is more than two years away
const goalEnd = (D) =>
  D.some((x) => x.dates.length < x.need)
    ? ""
    : D.map((x) => x.dates.at(-1))
        .sort()
        .at(-1) || today;
const goalStudyDays = (ks) =>
  ks.map(unitBy).reduce((n, u) => n + (u && !lessonDone(u.k) ? sessionsLeft(u).length : 0), 0);
// a goal that may use Saturdays and Sundays until its date, for its own lessons only (schedule asks)
const goalWeekends = () => (goalOf("learn")?.wk ? goalOf("learn") : null);
// where a learning goal stands: the lessons, how many are done, when it will end at this pace, and what to say about it
function goalLearn(g) {
  const L = goalUnits(g),
    left = L.filter((u) => !lessonDone(u.k)),
    end = left.length ? drawnOnce("goalEnd", () => goalEnd(goalDates(g.ks, goalWeekends()))) : "",
    over = left.length && g.by < today,
    late = left.length && !over && (!end || end > g.by),
    how = !left.length
      ? "All done!"
      : over
        ? `${goalDay(g.by)} has passed.`
        : late
          ? end
            ? `At this pace it ends on ${goalDay(end)}.`
            : "At this pace it does not end in time."
          : "On time.";
  return {
    L,
    left,
    fix: over || late,
    say: `${L.length - left.length} of ${goalCount(L.length, "lesson")} done. ${how}`,
  };
}
// the topic a lesson is under: a unit's topic, or the book its chapter is in
let _topicOf = null;
function lessonTopic(u) {
  _topicOf =
    _topicOf ||
    new Map(
      Object.values(DATA.ladder || {})
        .flat()
        .flatMap((t) => t.levels.flatMap(([, L]) => L.map(([id]) => ["unit|" + id, t.name]))),
    );
  return _topicOf.get(u.k) || u.book || unitTrack(u);
}
const goalOpen = (s) => plannedUnits(s).filter((u) => !lessonDone(u.k));
// the topics of the child's own class, in the order the plan brings them: [subject, topic, lessons]
function goalTopics() {
  return S.subjects.flatMap((s) => {
    const by = new Map();
    goalOpen(s)
      .filter((u) => u.level === S.levels[s])
      .forEach((u) => by.set(lessonTopic(u), [...(by.get(lessonTopic(u)) || []), u]));
    return [...by].map(([t, L]) => [s, t, L]);
  });
}
// a lesson joins the goal ahead of anything chosen that builds on it
function goalTake(ks, k) {
  const at = ks.findIndex((x) => unitLinks(unitBy(x), "pre").includes(k));
  return at < 0 ? [...ks, k] : [...ks.slice(0, at), k, ...ks.slice(at)];
}
// something a chosen lesson builds on that is neither done nor chosen
function goalNeeds({ ks, no }) {
  for (const k of ks) {
    const pre = unitLinks(unitBy(k), "pre").find(
      (x) => !ks.includes(x) && !no.includes(x) && !lessonDone(x) && unitBy(x),
    );
    if (pre) return { u: unitBy(k), pre: unitBy(pre) };
  }
  return null;
}
// what can be done about a date that is too early: [id, what the button says]
function goalFixes({ ks, by }, D, end) {
  const out = [["by", `Finish by ${goalDay(end)} instead`]],
    fits = (L, wk) => {
      const e = goalEnd(goalDates(L, wk, true));
      return e && e <= by;
    };
  let days = 0;
  for (let d = today; d <= by; d = addDays(d, 1)) if (isWeekend(d)) days++;
  if (days && fits(ks, { by, ks })) out.push(["wk", `Add Saturdays and Sundays: ${goalCount(days, "more day")}`]);
  const short = Math.max(...D.map((x) => x.dates.filter((d) => d > by).length)),
    drop = ks
      .map(unitBy)
      .filter((u) => u && !lessonDone(u.k) && sessionsLeft(u).length >= short)
      .sort((a, b) => sessionsLeft(a).length - sessionsLeft(b).length)
      .find((u) => ks.length > 1 && fits(ks.filter((k) => k !== u.k)));
  if (drop) out.push(["out:" + drop.k, `Leave out “${shortT(drop)}”: ${goalCount(sessionsLeft(drop).length, "day")}`]);
  return out;
}
// the goal's lessons go to the front of the plan, ahead of everything else. Where the family had put them before is kept
// (`was`: the lessons that came after each one), so stopping the goal puts them back
function goalPlace(g) {
  g.was = {};
  const by = {};
  g.ks.map(unitBy).forEach((u) => u && (by[u.subj] = by[u.subj] || []).push(u.k));
  Object.entries(by).forEach(([s, ks]) => {
    const nx = S.next?.[s] || [];
    nx.forEach((k, i) => ks.includes(k) && (g.was[k] = nx.slice(i + 1)));
    ks.forEach((k) => planLesson(s, k));
    stepEnd(s);
    S.next = { ...S.next, [s]: [...ks, ...nx.filter((k) => !ks.includes(k))] };
    S.later = { ...S.later, [s]: (S.later?.[s] || []).filter((k) => !ks.includes(k)) };
  });
  if (!S.unschool) return;
  g.chose = g.ks.filter((k) => !(S.chosen || []).includes(k));
  S.chosen = [...g.ks, ...(S.chosen || []).filter((k) => !g.ks.includes(k))];
}
function goalUnplace(g) {
  Object.keys(S.next || {}).forEach((s) => {
    const nx = S.next[s].filter((k) => !g.ks.includes(k) || lessonDone(k));
    Object.entries(g.was)
      .reverse()
      .forEach(([k, next]) => {
        if (unitBy(k)?.subj !== s || lessonDone(k)) return;
        const at = nx.findIndex((x) => next.includes(x)); // before the first of what came after it that is still there
        nx.splice(at < 0 ? nx.length : at, 0, k);
      });
    S.next = { ...S.next, [s]: nx };
  });
  if (g.chose) S.chosen = (S.chosen || []).filter((k) => !g.chose.includes(k) || lessonDone(k));
}

/* Habits: the days they fall on, and the ticks (in S.tl, like everything else on a day) */
const habitTicked = (g, date) => !!S.tl[date + "|habit-" + g.id];
const weekFrom = (date) => addDays(date, -((parse(date).getDay() + 6) % 7));
const weekOf = (date) => [...Array(7)].map((_, i) => addDays(weekFrom(date), i));
const habitWeek = (g, date) => weekOf(date).filter((d) => habitTicked(g, d)).length;
function habitOn(g, date) {
  if (date < g.set || date > g.until) return false;
  const wd = parse(date).getDay(),
    n = +g.often;
  if (g.often === "all") return true;
  if (g.often === "wd") return !isWeekend(date);
  if (g.often === "pick") return g.days.includes(wd);
  // some days a week, whichever suit: offered each day until the week has enough, and shown ahead on likely ones
  if (habitTicked(g, date)) return true;
  if (weekFrom(date) === weekFrom(today) && habitWeek(g, today) >= n) return false;
  return date <= today || (n === 3 ? [1, 3, 5] : [6]).includes(wd);
}
// how many days a week asks for: the ones it falls on, or the number chosen
function habitAim(g, date) {
  const W = weekOf(date).filter((d) => d >= g.set && d <= g.until);
  return +g.often ? Math.min(+g.often, W.length) : W.filter((d) => habitOn(g, d)).length;
}
const goalWord = (ask, v) => GOAL_ASKS[ask].slice(1).find(([x]) => x === v)[1];
const habitTitle = (g) => g.title + (+g.mins ? `, ${g.mins} minutes` : "");
const habitSay = (g) =>
  [
    g.often === "pick" ? daysName(g.days) : goalWord("often", g.often),
    goalWord("when", g.when),
    `until ${goalDay(g.until)}`,
  ].join(" · ");
// the time a habit takes on a day: right after lunch or before the evening prep, never on top of a class
function habitAt(g, d, ev, dur) {
  if (g.when === "bed") return toMins(d.eveAt) - 30 - dur;
  let at = toMins(d.lunch) + +d.lunchMin;
  ev.filter((e) => e.start).forEach((e) => {
    const [a, b] = [toMins(e.start), e.end ? toMins(e.end) : toMins(e.start) + 60];
    if (at < b && at + dur > a) at = b;
  });
  return at;
}
// the day's habit, for the day plan: an item, or null. A day gone by shows it only if it was done, also for a goal that is over
function habitItem(date, d, ev) {
  const all = [{ ...goalOf("habit"), kind: "habit" }, ...(S.goals?.past || [])].filter(
      (g) => g.id && g.kind === "habit",
    ),
    g = date < today ? all.find((x) => habitTicked(x, date)) : all[0]?.id === goalOf("habit")?.id && all[0];
  if (!g || (date >= today && !habitOn(g, date))) return null;
  const dur = +g.mins || 15;
  return {
    id: "habit-" + g.id,
    at: g.when === "any" ? 24 * 60 - 1 : g.when === "am" ? null : habitAt(g, d, ev, dur),
    anytime: g.when === "any",
    dur,
    loose: !+g.mins, // no set time: the day keeps a place for it, but shows no minutes
    who: "both",
    kind: "habit",
    title: g.title,
    sub: habitSay(g),
    pic: GOAL_HABITS.find(([t]) => t === g.title)?.[1],
    done: habitTicked(g, date),
  };
}

/* Growing: when to ask, and what was noticed */
const goalNotes = (g) => (S.goalNotes || []).filter((n) => n.g === g.id);
// the day this week's (or month's) question began, when it is still open; "" when it is answered, skipped or not yet due
function growAsks() {
  const g = goalOf("grow");
  if (!g || today > g.until) return "";
  const wd = parse(today).getDay(),
    from = g.ask === "m" ? today.slice(0, 8) + "01" : addDays(today, -((wd - g.ask + 7) % 7));
  if (from < g.set && (g.ask !== "m" || today < addDays(g.set, 6))) return "";
  return g.seen >= from || goalNotes(g).some((n) => n.d >= from) ? "" : from;
}
const growForm = (id) =>
  `<div class="growadd"><textarea class="inp" id="${id}" rows="2" maxlength="300" placeholder="Type${TUT_RECOGNISE ? " or speak" : ""}" aria-label="What you noticed"></textarea><div class="row"><button class="btn sm" data-act="growsave">Save</button>${TUT_RECOGNISE ? `<button class="btn soft sm" data-act="growmic" aria-pressed="false">🎤 Say it</button>` : ""}</div></div>`;

/* The Planner's cards, Today's flags and the weekend note */
const goalMark = (text) => `<span class="gmark">${icon("flag")}${text}</span>`;
const goalHas = (u) => !!goalOf("learn")?.ks.includes(u?.k);
const goalLink = (step, kind, label) =>
  `<button class="link sm self-start" data-act="goaledit" data-k="${kind}" data-step="${step}">${label}</button>`;
const goalNew = (kind, label) =>
  `<button class="btn soft sm self-start" data-act="goalnew" data-k="${kind}">${label}</button>`;
const goalBox = (kind, when, title, body) =>
  `<div class="goal g-${kind}"><div class="gtop"><span>${GOALS[kind][0]}</span><span>${when}</span></div><h3>${esc(title)}</h3>${body}</div>`;
function goalCard(kind) {
  const g = goalOf(kind),
    p = (t) => `<p>${t}</p>`,
    dim = (t) => `<p class="sm muted">${t}</p>`;
  if (!g) return goalBox(kind, "", GOALS[kind][1], dim(GOALS[kind][2]) + goalNew(kind, "+ Set one"));
  if (kind === "learn") {
    const { L, left, fix, say } = goalLearn(g);
    return goalBox(
      kind,
      `By ${goalDay(g.by)}`,
      g.name,
      `<div class="gdots">${L.map((u) => `<i class="${lessonDone(u.k) ? "on" : ""}"></i>`).join("")}</div>${p(say)}${
        left.length
          ? dim(`Next: ${esc(shortT(left[0]))}`) +
            goalLink(fix ? "date" : "list", kind, fix ? "See what could change" : "Change")
          : goalNew(kind, "Set a new one")
      }`,
    );
  }
  const over = today > g.until,
    until = `Until ${goalDay(g.until)}`,
    again = `<div class="row"><button class="btn soft sm" data-act="goalagain" data-k="${kind}">Go on</button>${goalNew(kind, "Set a new one")}</div>`;
  if (kind === "habit") {
    const n = Object.keys(S.tl).filter((k) => k.endsWith("|habit-" + g.id)).length,
      W = weekOf(today).filter((d) => +g.often || habitTicked(g, d) || habitOn({ ...g, set: "", until: "9" }, d));
    return goalBox(
      kind,
      over ? "" : until,
      habitTitle(g),
      over
        ? p(`Done on ${goalCount(n, "day")} in all.`) + again
        : `<div class="gdays">${W.map((d) => `<span><i class="${habitTicked(g, d) ? "on" : ""}">${habitTicked(g, d) ? "✓" : ""}</i>${DAYN[parse(d).getDay()][0]}</span>`).join("")}</div>${p(`${goalCount(habitWeek(g, today), "day")} so far this week.`)}${goalLink("what", kind, "Change")}`,
    );
  }
  const saw = goalNotes(g).at(-1),
    asks = { 6: "We ask you on Saturdays.", 0: "We ask you on Sundays.", m: "We ask you once a month." }[g.ask];
  return goalBox(
    kind,
    over ? "" : until,
    g.title,
    `${saw ? `<p class="gsaw">“${esc(saw.t)}”<br><span class="xs muted">You noticed this on ${goalDay(saw.d)}</span></p>` : ""}${
      over ? p("This one is over.") + again : dim(`No score. ${asks}`) + goalLink("notes", kind, "Add what you noticed")
    }`,
  );
}
// the top of the Planner: three cards side by side on a laptop; on a phone one box, closed until it is tapped
function goalsPart() {
  const cards = `<div class="g3">${Object.keys(GOALS).map(goalCard).join("")}</div>${S.goals?.past?.length ? `<button class="link sm self-start" data-act="goalpast">Earlier goals</button>` : ""}`,
    set = Object.keys(GOALS).filter(goalOf);
  if (TWOMQ.matches)
    return `<section class="sec"><div class="sech"><h2>Goals</h2><span class="xs muted">One of each kind at a time</span></div>${cards}</section>`;
  return planFold(
    "Goals",
    set.length
      ? `<span class="gmini">${set.map((k) => `<span class="g-${k}"><i></i>${esc(k === "learn" ? goalOf(k).name : k === "habit" ? habitTitle(goalOf(k)) : goalOf(k).title)}</span>`).join("")}</span>`
      : "None set yet. Tap to add one.",
    cards,
  );
}
// the goals in the weekend note about the week that ends on Saturday `sat`; `only` leaves just the open question
function goalsWeek(sat, only) {
  const [L, H, G] = Object.keys(GOALS).map(goalOf),
    out = [];
  if (L && !only) {
    const { left, fix, say } = goalLearn(L);
    out.push(
      goalBox(
        "learn",
        `By ${goalDay(L.by)}`,
        L.name,
        `<p>${say}</p>${fix ? goalLink("date", "learn", "See what could change") : left.length ? "" : goalNew("learn", "Set a new one")}`,
      ),
    );
  }
  if (H && !only && H.set <= sat && H.until >= weekFrom(sat))
    out.push(
      goalBox(
        "habit",
        "",
        H.title,
        `<p>${habitWeek(H, sat)} of ${goalCount(habitAim(H, sat), "day")}.${H.same === sat || today > H.until ? "" : " Next week, the same?"}</p>${H.same === sat || today > H.until ? "" : `<div class="row"><button class="btn soft sm" data-act="habitsame" data-d="${sat}">Same</button><button class="btn soft sm" data-act="goaledit" data-k="habit" data-step="what">Change</button></div>`}`,
      ),
    );
  if (growAsks())
    out.push(goalBox("grow", "", G.title, `<p>What did you notice this week?</p>${growForm("growWeek")}`));
  return out.length ? `<div class="g3">${out.join("")}</div>` : "";
}

/* Setting a goal: a few steps in a window. What is being chosen is in ui.goal until it is set, so Back loses nothing. On a
   laptop the steps sit side by side, so there are fewer of them */
const goalSheet = (step, more) => openSheet({ mode: "goal", step, ...more });
const goalDraft = (kind) => ({ kind, ks: [], no: [], days: [], name: "", q: "" });
const goalStep = (n, of) => `<p class="xs muted">Step ${n} of ${of}</p>`;
const goalTick = (u) => {
  const on = ui.goal.ks.includes(u.k);
  return `<button class="plain gtick" data-act="goaltick" data-k="${esc(u.k)}" aria-pressed="${on}"><i>${on ? "✓" : ""}</i><span>${esc(chT(u))}${u.level === S.levels[u.subj] ? "" : `<small>${lvlOf(u)}</small>`}</span><small>${goalCount(sessionsLeft(u).length, "day")}</small></button>`;
};
const goalList = () =>
  `<div class="qlist" data-ty="goal">${ui.goal.ks
    .map(unitBy)
    .map(
      (u) =>
        `<div class="qrow2 gpick" data-r="${esc(u.k)}"><span class="dh" aria-label="Drag to change the order">⠿</span><span>${esc(chT(u))}<small>${lessonDone(u.k) ? "Done" : goalCount(sessionsLeft(u).length, "day")}</small></span><button class="iconbtn sm" data-act="goaltick" data-k="${esc(u.k)}" aria-label="Remove ${esc(shortT(u))}">${icon("close")}</button></div>`,
    )
    .join("")}</div>`;
const goalSum = () => `${goalCount(ui.goal.ks.length, "lesson")}, ${goalCount(goalStudyDays(ui.goal.ks), "study day")}`;
// the foot of a phone's step: what is chosen so far, and the way on
const goalBar = (step, more) =>
  `<div class="goalbar">${ui.goal.ks.length ? `<span><b>${goalSum()}</b>${more}</span>` : `<span class="muted">Nothing chosen yet</span>`}<button class="btn" data-act="goalstep" data-step="${step}" ${ui.goal.ks.length ? "" : "disabled"}>Next</button></div>`;
const goalSee = `<button class="link xs" data-act="goalstep" data-step="list">See what you chose</button>`;
const goalBasket = () =>
  `<aside class="gbasket"><h3>You chose</h3>${ui.goal.ks.length ? `${goalList()}<b>${goalSum()}</b>` : `<p class="sm muted">Nothing yet. Open a topic and tick the lessons you want.</p>`}<button class="btn full" data-act="goalstep" data-step="list" ${ui.goal.ks.length ? "" : "disabled"}>Next</button></aside>`;
function goalPick(wide) {
  const { q, ks, all } = ui.goal,
    W = searchWords(q),
    has = (u) => {
      const T = searchWords(chT(u) + " " + lessonTopic(u));
      return W.every((w) => T.some((t) => t.startsWith(w)));
    },
    T = goalTopics(),
    tile = ([s, t, L]) => {
      const n = L.filter((u) => ks.includes(u.k)).length,
        cr = L[0].board === "unit" && DATA.units[L[0].c.unit]?.cr;
      return `<button class="plain topict" data-act="goaltopic" data-t="${esc(s + "|" + t)}"><img src="${esc(lessonPic(L[0]))}" alt="" loading="lazy">${n ? `<i class="gchose">✓ ${n} chosen</i>` : ""}<span><b>${esc(t)}</b><small>${goalCount(L.length, "lesson")}</small>${cr ? `<small>${esc(cr)}</small>` : ""}</span></button>`;
    },
    found = W.length ? S.subjects.flatMap(goalOpen).filter(has).slice(0, 20) : [],
    list = W.length
      ? `<section class="sec"><h3>Lessons found</h3>${found.length ? `<div>${found.map(goalTick).join("")}</div>` : `<p class="note">Nothing by that name in your plan. Try another word.</p>`}</section>`
      : S.subjects
          .map((s) => {
            const mine = T.filter((x) => x[0] === s),
              shown = all ? mine : mine.slice(0, wide ? 12 : TOPICS_FIRST);
            return mine.length
              ? `<section class="sec"><h3>${esc(levelSay(s))} ${esc(SUBJ[s])}</h3><div class="topicgrid">${shown.map(tile).join("")}</div>${mine.length > shown.length ? `<button class="btn soft sm self-start" data-act="goaltopics">Show all ${mine.length} topics</button>` : ""}</section>`
              : "";
          })
          .join("");
  const none = T.length ? "" : `<p class="note">Your plan has no lessons left to choose from.</p>`,
    main = `${goalStep(1, wide ? 2 : 3)}<h2>What would you like to learn?</h2><p class="sm muted">Open a topic and tick lessons. You can mix topics.</p><input class="inp" id="goalQ" type="search" value="${esc(q)}" placeholder="Search: plants, magnets, the Moon" aria-label="Search lessons">${none}${list}`;
  return wide
    ? `<div class="gtwo"><div class="gcol">${main}</div>${goalBasket()}</div>`
    : main + goalBar("list", goalSee);
}
function goalTopic(wide) {
  const T = goalTopics(),
    [s, t, L] = T.find((x) => x[0] + "|" + x[1] === ui.sheet.t) || T[0],
    every = L.every((u) => ui.goal.ks.includes(u.k)),
    main = `${wide ? "" : goalStep(1, 3)}<div class="sech"><h2>${esc(t)}</h2><button class="link sm" data-act="goalall">${every ? "Clear" : "Choose all"}</button></div><div>${L.map(goalTick).join("")}</div>`;
  if (!wide) return main + goalBar("list", goalSee);
  return `${goalStep(1, 2)}<div class="gthree"><nav class="gtopics" aria-label="Topics">${T.map(([s2, t2, L2]) => {
    const n = L2.filter((u) => ui.goal.ks.includes(u.k)).length;
    return `<button class="plain" data-act="goaltopic" data-t="${esc(s2 + "|" + t2)}" aria-pressed="${s2 === s && t2 === t}"><span>${esc(t2)}</span>${n ? `<em>✓ ${n}</em>` : ""}</button>`;
  }).join("")}</nav><div class="gcol">${main}</div>${goalBasket()}</div>`;
}
// its own name, or else the topic when all are from one, or how many lessons it has
function goalName({ name, ks }) {
  const U = ks.map(unitBy),
    [t, ...more] = new Set(U.map(lessonTopic)),
    s = U.every((u) => u.subj === U[0].subj) ? SUBJ[U[0].subj] + " " : "";
  return (
    name.trim() ||
    (U[0].board === "unit" && !more.length
      ? t
      : goalCount(ks.length, (["Maths ", "Science "].includes(s) ? s.toLowerCase() : s) + "lesson"))
  );
}
function goalOrderPart() {
  const D = ui.goal,
    N = goalNeeds(D);
  return `<h2>Your lessons</h2><p class="sm muted">Drag to change the order.</p>${goalList()}${
    N
      ? `<div class="gnote"><b>“${esc(shortT(N.u))}” builds on “${esc(shortT(N.pre))}”.</b><p class="sm">${esc(S.child || "Your child")} hasn't done that one yet. Add it first?</p><div class="row"><button class="btn sm" data-act="goalpre" data-k="${esc(N.pre.k)}">Add, ${goalCount(sessionsLeft(N.pre).length, "day")}</button><button class="btn soft sm" data-act="goalprenot" data-k="${esc(N.pre.k)}">No, carry on</button></div></div>`
      : ""
  }<button class="link sm self-start" data-act="goalstep" data-step="pick">+ Add more</button><label class="subtitle" for="goalName">Name this goal</label><input class="inp" id="goalName" maxlength="60" value="${esc(D.name)}" placeholder="${esc(D.ks.length ? goalName({ ...D, name: "" }) : "")}">`;
}
// the date: the earliest one the plan can keep, two easy ones after it, or any other. A date too early says what would make it fit
function goalDatePart() {
  const D = ui.goal;
  if (!goalStudyDays(D.ks))
    return `<h2>Finish by when?</h2><p class="sm muted">Choose a lesson that is still to do.</p>`;
  const dates = goalDates(D.ks, null, true),
    end = goalEnd(dates);
  if (!end)
    return `<h2>Finish by when?</h2><p class="sm">These lessons take more than two years. Choose fewer for one goal.</p>`;
  const months = [0, 1, 2, 3]
      .map((i) => iso(new Date(parse(end).getFullYear(), parse(end).getMonth() + i + 1, 0)))
      .filter((d) => d > end)
      .slice(0, 2),
    easy = [end, ...months],
    early = D.by && D.by < end,
    F = early ? goalFixes(D, dates, end) : [],
    worst = dates
      .map((x) => ({ ...x, short: x.dates.filter((d) => d > D.by).length }))
      .sort((a, b) => b.short - a.short)[0],
    own = D.own || (D.by && !easy.includes(D.by)),
    ready = D.by && (!early || F.some(([id]) => id === D.fix));
  return `<h2>Finish by when?</h2><p class="sm">${goalSum()}. ${dates.length === 1 ? `At ${goalCount(daysOf(dates[0].s).length, "day")} a week, the` : "The"} earliest is <b>${goalDay(end)}</b>.</p><div class="row chips">${easy.map((d) => `<button class="chip" data-act="goalby" data-d="${d}" aria-pressed="${!own && D.by === d}">${d === end ? goalDay(d) : "End of " + parse(d).toLocaleDateString("en-IN", { month: "long" })}</button>`).join("")}<button class="chip" data-act="goalby" data-d="" aria-pressed="${!!own}">Pick a date</button></div>${own ? `<input class="inp" type="date" id="goalBy" min="${today}" value="${D.by || ""}" aria-label="Finish by">` : ""}${
    early
      ? `<div class="gnote"><b>${goalDay(D.by)} is ${goalCount(worst.short, "study day")} short</b><p class="sm">There ${worst.need - worst.short === 1 ? "is 1 study day" : `are ${worst.need - worst.short} study days`} until then. What would you like to do?</p>${F.map(([id, t]) => goalRow(t, `data-act="goalfix" data-v="${esc(id)}"`, D.fix === id)).join("")}</div>`
      : `<p class="sm muted">Your other lessons keep their order and start after these. If you pick an earlier date, we show you what could change to make it fit.</p>`
  }<button class="btn full" data-act="goalset" ${ready ? "" : "disabled"}>Set this goal</button>`;
}
const goalRow = (t, attrs, on) =>
  `<button class="plain goalrow" ${attrs} aria-pressed="${!!on}"><span>${esc(t)}</span>${on ? "<span>✓</span>" : ""}</button>`;
const goalAsk = (id, f = id) =>
  `<div class="gask"><b>${GOAL_ASKS[id][0]}</b><div class="row chips">${GOAL_ASKS[id]
    .slice(1)
    .map(
      ([v, n]) =>
        `<button class="chip" data-act="goalopt" data-f="${f}" data-v="${v}" aria-pressed="${ui.goal[f] === v}">${n}</button>`,
    )
    .join("")}</div></div>`;
// a habit or a growing goal, step one: a ready one or their own words
function goalWhat() {
  const D = ui.goal,
    hab = D.kind === "habit",
    L = hab ? GOAL_HABITS.map(([t]) => t) : GOAL_GROWS,
    own = D.title && !L.includes(D.title) ? D.title : "";
  return `<h2>${hab ? "What would you like to do often?" : "What would you like to see grow?"}</h2>${hab ? "" : `<p class="sm muted">Things you notice, not things to score.</p>`}<div class="col">${L.map((t) => goalRow(t, `data-act="goalwhat" data-v="${esc(t)}"`, D.title === t)).join("")}</div><label class="subtitle" for="goalOwn">Or write your own</label><div class="gown"><input class="inp" id="goalOwn" maxlength="60" value="${esc(own)}" placeholder="${hab ? "Speak Telugu at dinner" : "Being patient with a friend"}"><button class="btn soft" data-act="goalown">Use this</button></div>`;
}
// step two: how often and when, or for how long and when to ask. Nothing is chosen for them
function goalHow() {
  const D = ui.goal,
    hab = D.kind === "habit";
  if (!D.title)
    return `<h2>${hab ? "How often, and when" : "How long, and when we ask"}</h2><p class="muted">Pick one first. Then choose here.</p>`;
  const until = D.len && (D.until || goalSpan(today, D.len)),
    ready = D.len && (hab ? D.often && (D.often !== "pick" || D.days.length) && D.mins && D.when : D.ask);
  return `<h2>${esc(D.title)}</h2>${
    hab
      ? `${goalAsk("often")}${D.often === "pick" ? `<div class="dpick">${WK.map((d) => `<button data-act="goalday" data-d="${d}" aria-pressed="${D.days.includes(d)}">${DAYN[d]}</button>`).join("")}</div>` : ""}${goalAsk("mins")}${goalAsk("when")}${goalAsk("len")}`
      : goalAsk("span", "len") + goalAsk("ask")
  }${until ? `<p class="sm">Until <b>${goalDay(until)}</b>.</p>` : ""}${hab ? "" : `<p class="sm muted">One question, one line from you. You can skip it any time. Your notes stay together, so you can look back over them.</p>`}<button class="btn full" data-act="goalset" ${ready ? "" : "disabled"}>${hab ? "Set this habit" : "Set this goal"}</button>`;
}
// what the parent noticed so far, newest first
const goalSaw = (g) =>
  goalNotes(g)
    .map((n) => `<p class="gsaw">${esc(n.t)}<br><span class="xs muted">${goalDay(n.d)}</span></p>`)
    .reverse()
    .join("");
function goalNotesView() {
  const g = goalOf("grow");
  return `<h2>${esc(g.title)}</h2><p class="sm">What did you notice?</p>${growForm("growNew")}<div class="g-grow gcol">${goalSaw(g)}</div>${goalLink("what", "grow", "Change this goal")}`;
}
function goalPastView() {
  setSheetTitle("Earlier goals");
  return S.goals.past
    .map((g) =>
      goalBox(
        g.kind,
        `${goalDay(g.set)} to ${goalDay(g.end)}`,
        g.name || g.title,
        g.kind === "learn"
          ? `<p>${goalLearn({ ...g, by: "9" }).say.split(". ")[0]}.</p>`
          : g.kind === "habit"
            ? `<p>Done on ${goalCount(Object.keys(S.tl).filter((k) => k.endsWith("|habit-" + g.id)).length, "day")}.</p>`
            : goalSaw(g) || `<p class="sm muted">No notes.</p>`,
      ),
    )
    .reverse()
    .join("");
}
// stopping a goal that is set: asked once more before it goes
const goalStop = () =>
  !ui.goal.id
    ? ""
    : ui.goal.stop
      ? `<div class="gnote"><b>Stop this goal?</b><p class="sm">${ui.goal.kind === "learn" ? "Its lessons go back to their own place in the plan." : "What you did stays in Earlier goals."}</p><div class="row"><button class="btn sm" data-act="goalstopyes">Stop it</button><button class="btn soft sm" data-act="goalstop">Keep it</button></div></div>`
      : `<button class="link sm self-start" data-act="goalstop">Stop this goal</button>`;
function goalView() {
  const wide = TWOMQ.matches,
    { step } = ui.sheet;
  if (step === "past") return goalPastView();
  if (!ui.goal) return "";
  const { kind } = ui.goal,
    two = (a, b) => `<div class="ghalf"><div class="gcol">${a}</div><div class="gpane">${b}</div></div>`;
  setSheetTitle(GOALS[kind][3]);
  if (step === "notes") return goalNotesView();
  if (step === "pick") return goalPick(wide);
  if (step === "topic") return goalTopic(wide);
  if (kind === "learn") {
    if (wide) return goalStep(2, 2) + two(goalOrderPart() + goalStop(), goalDatePart());
    return step === "date"
      ? goalStep(3, 3) + goalDatePart()
      : goalStep(2, 3) + goalOrderPart() + goalStop() + goalBar("date", "");
  }
  if (wide) return two(goalWhat() + goalStop(), goalHow());
  return step === "how" ? goalStep(2, 2) + goalHow() : goalStep(1, 2) + goalWhat() + goalStop();
}
// closes every step of the window at once, back to the screen it was opened from
function goalClose() {
  let i = navHist.length;
  while (i && navHist[i - 1].sheet?.mode === "goal") i--;
  const steps = navHist.length - i + 1;
  navHist.length = i;
  ui.goal = null;
  if (!i) return navHome();
  navStep(steps);
}
// a goal that is over or replaced moves to the earlier ones
function goalOver(kind) {
  const g = goalOf(kind);
  if (!g) return;
  if (kind === "learn") goalUnplace(g);
  S.goals = { ...S.goals, past: [...(S.goals.past || []), { ...g, kind, end: today }] };
  delete S.goals[kind];
}
function goalKeep(kind, g) {
  S.goals = { ...S.goals, [kind]: { ...g, at: Date.now() } };
}
// typing in a goal's boxes: the search redraws as you type, the name is only kept
function goalType(e) {
  const { id, value } = e.target;
  if (!ui.goal) return;
  if (id === "goalName") ui.goal.name = value;
  if (id === "goalQ") {
    ui.goal.q = value;
    renderSheet();
  }
  if (id === "goalBy") {
    Object.assign(ui.goal, { by: value < today ? "" : value, fix: "", own: true });
    renderSheet();
  }
}
function goalOrder(ks) {
  ui.goal.ks = ks;
  renderSheet();
}
/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  goalnew(b, e, a, k) {
    ui.goal = goalDraft(k);
    sfx("flip");
    goalSheet(k === "learn" ? "pick" : "what");
  },
  goaledit(b, e, a, k) {
    const g = goalOf(k);
    ui.goal = { ...goalDraft(k), ...JSON.parse(JSON.stringify(g)), fix: g.wk ? "wk" : "" };
    sfx("flip");
    goalSheet(b.dataset.step);
  },
  goalpast() {
    sfx("flip");
    goalSheet("past");
  },
  goalstep(b) {
    sfx("flip");
    goalSheet(b.dataset.step);
  },
  goaltopic(b) {
    ui.goal.q = "";
    sfx("flip");
    if (ui.sheet.step === "topic") {
      ui.sheet.t = b.dataset.t; // on a laptop the topics stay beside the lessons
      renderSheet();
    } else goalSheet("topic", { t: b.dataset.t });
  },
  goaltopics() {
    ui.goal.all = true;
    renderSheet();
  },
  goaltick(b, e, a, k) {
    const { ks } = ui.goal;
    ui.goal.ks = ks.includes(k) ? ks.filter((x) => x !== k) : goalTake(ks, k);
    ui.goal.fix = "";
    renderSheet();
  },
  goalall() {
    const T = goalTopics(),
      L = (T.find((x) => x[0] + "|" + x[1] === ui.sheet.t) || T[0])[2].map((u) => u.k),
      { ks } = ui.goal;
    ui.goal.ks = L.every((k) => ks.includes(k))
      ? ks.filter((k) => !L.includes(k))
      : L.filter((k) => !ks.includes(k)).reduce(goalTake, ks);
    renderSheet();
  },
  goalpre(b, e, a, k) {
    ui.goal.ks = goalTake(ui.goal.ks, k);
    renderSheet();
  },
  goalprenot(b, e, a, k) {
    ui.goal.no.push(k);
    renderSheet();
  },
  goalby(b) {
    Object.assign(ui.goal, { by: b.dataset.d, own: !b.dataset.d, fix: "" });
    renderSheet();
  },
  goalfix(b) {
    ui.goal.fix = b.dataset.v;
    renderSheet();
  },
  goalwhat(b) {
    ui.goal.title = b.dataset.v;
    if (TWOMQ.matches) renderSheet();
    else goalSheet("how");
  },
  goalown(b) {
    const v = document.getElementById("goalOwn").value.trim();
    if (!v) return toast("Write something first");
    b.dataset.v = v;
    ACT.goalwhat(b);
  },
  goalopt(b) {
    const { f, v } = b.dataset;
    ui.goal[f] = v;
    if (f === "len") ui.goal.until = "";
    renderSheet();
  },
  goalday(b) {
    const d = +b.dataset.d,
      { days } = ui.goal;
    ui.goal.days = days.includes(d) ? days.filter((x) => x !== d) : [...days, d];
    renderSheet();
  },
  goalset() {
    const D = ui.goal,
      { kind } = D,
      was = D.id && goalOf(kind),
      g = { id: D.id || newId(), set: D.set || today };
    if (kind === "learn") {
      const end = goalEnd(goalDates(D.ks, null, true));
      Object.assign(g, { ks: D.ks, by: D.by });
      if (D.by < end) {
        if (D.fix === "by") g.by = end;
        if (D.fix === "wk") g.wk = 1;
        if (D.fix.startsWith("out:")) g.ks = D.ks.filter((k) => k !== D.fix.slice(4));
      }
      g.name = goalName({ ...D, ks: g.ks });
      if (was) goalUnplace(was);
      else goalOver(kind);
      goalPlace(g);
    } else {
      if (!was) goalOver(kind);
      Object.assign(g, { title: D.title, len: D.len, until: D.until || goalSpan(today, D.len) });
      if (kind === "habit") Object.assign(g, { often: D.often, days: D.days, mins: D.mins, when: D.when });
      else g.ask = D.ask;
    }
    goalKeep(kind, g);
    smallWin();
    toast(was ? "Goal changed" : "Goal set");
    commit();
    goalClose();
  },
  goalagain(b, e, a, k) {
    const g = goalOf(k);
    goalKeep(k, { ...g, until: goalSpan(today, g.len) });
    smallWin();
    toast("Carrying on");
    commit();
  },
  goalstop() {
    ui.goal.stop = !ui.goal.stop;
    renderSheet();
  },
  goalstopyes() {
    goalOver(ui.goal.kind);
    sfx("flip");
    toast("Goal stopped");
    commit();
    goalClose();
  },
  habitsame(b) {
    goalKeep("habit", { ...goalOf("habit"), same: b.dataset.d });
    smallWin();
    commit();
  },
  growsave(b) {
    const box = b.closest(".growadd").querySelector("textarea"),
      t = box.value.trim();
    if (!t) return toast("Write something first");
    dictateStop();
    S.goalNotes = [...(S.goalNotes || []), { id: newId(), g: goalOf("grow").id, d: today, t }];
    smallWin();
    toast("Saved");
    commit();
    if (ui.sheet) renderSheet(true);
  },
  growmic(b) {
    dictate(b.closest(".growadd").querySelector("textarea"), b);
  },
});
