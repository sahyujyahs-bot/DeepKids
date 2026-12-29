/* The day's plan: lessons, routines, classes and outings, calendars, reminders, prep */
const HINT = {
  wml: "Tell, don't read. Move it first, then draw it, then write it.",
  wart: "Process before product: enjoy the colours and the making.",
  math: "Use real things for every problem (coins, beans, rotis, a ruler) before writing anything down.",
  eng: "Read aloud together, collect new words in a notebook, and ask your child to retell it in their own words.",
  hin: "Read aloud in Hindi, collect new words with meanings, and ask your child to retell it in Hindi.",
  sci: "Look for the idea in your own home or street before reading about it.",
};
const KIND = (n) =>
  /^Read/.test(n)
    ? ["read", "Read", "📖"]
    : /^What to learn/.test(n)
      ? ["learn", "Learn & think", "💡"]
      : /^Worksheet/.test(n)
        ? ["ws", "Worksheet", "✏️"]
        : /^Experiment/.test(n)
          ? ["exp", "Experiment", "🧪"]
          : /^Activit/.test(n)
            ? ["act", "Activity", "🧭"]
            : /^Game/.test(n)
              ? ["game", "Game", "🎲"]
              : /^Project/.test(n)
                ? ["proj", "Project", "🛠️"]
                : ["step", "Step", "⭐"];
function daySteps(u, n, tot) {
  if (u.board === "unit") return fxDaySteps(u, n);
  if (u.c?.p) return packDay(u, n);
  const cap = hpdOf(u.subj);
  if (u.c?.x?.hours) {
    const days = [];
    let cur = [],
      left = cap;
    u.c.x.hours.forEach(([name, h]) => {
      let rem = h,
        part = 1;
      while (rem > 1e-9) {
        const take = Math.min(rem, left);
        cur.push({ name, take, part });
        rem -= take;
        left -= take;
        part++;
        if (left < 1e-9) {
          days.push(cur);
          cur = [];
          left = cap;
        }
      }
    });
    if (cur.length) days.push(cur);
    const parts = {};
    days.flat().forEach((s) => (parts[s.name] = Math.max(parts[s.name] || 0, s.part)));
    return (days[Math.min(n, days.length) - 1] || []).map((s) => {
      const [kind, label, icon] = KIND(s.name);
      return {
        kind,
        label,
        icon,
        title:
          s.name.replace(/^(Experiments?|Activities|Game|Project): /, "") +
          (parts[s.name] > 1 ? ` · part ${s.part} of ${parts[s.name]}` : ""),
        mins: s.take,
        html: stepBody(u, s.name),
      };
    });
  }
  const w = `${esc(u.book)}${chNo(u) ? ", " + chNo(u) : ""}`;
  const A =
    n === 1
      ? [
          [
            "read",
            "Read",
            "📖",
            "Read the chapter together",
            0.6,
            `Read the first part of <b>${w}</b> together. Ask what your child thinks it's about.`,
          ],
          ["act", "Try it", "🧭", "Try a hands-on activity", 0.4, esc(HINT[u.subj])],
        ]
      : n === tot
        ? [
            ["act", "Finish", "🧭", "Last activities", 0.5, `Do the final activities in <b>${w}</b>.`],
            [
              "learn",
              "Review",
              "🎤",
              "Teach it back",
              0.3,
              "Your child explains the chapter to you, as if you were the student.",
            ],
            ["ws", "Mark", "✅", "Mark it done", 0.2, "If it feels solid, mark the chapter finished in Topics."],
          ]
        : [
            ["read", "Continue", "📖", "Continue the chapter", 0.6, `Carry on in <b>${w}</b> from where you stopped.`],
            ["act", "Practice", "🧭", "Practise by doing", 0.3, esc(HINT[u.subj])],
            ["ws", "Note", "📝", "Note what's hard", 0.1, "Write down anything that needs another go."],
          ];
  return A.map(([kind, label, icon, title, f, html]) => ({
    kind,
    label,
    icon,
    title,
    mins: cap * f,
    html,
    generic: true,
  }));
}
// a lesson's warm-up games (words, true or false, odd one out): a DeepKids unit carries its own, written from its ideas; a
// few board chapters carry theirs
const gameSet = (u) => (u?.board === "unit" ? DATA.units?.[u.c.unit]?.warm : u?.c?.x);
// whose games the family plays today: a lesson planned for today if it has games, otherwise the next unit in turn at the
// child's level (or one either side), so they change every day. The choice stays the same all day
function dailyUnit() {
  if (!UNIT_SUBJ.some((s) => S.subjects.includes(s))) return null;
  const g = gamesToday(),
    kept = g.u && unitBy(g.u);
  if (gameSet(kept)) return kept;
  const off = (u) => Math.abs(u.level - levelOf(u.subj)),
    all = DATA.items.filter((u) => gameSet(u) && S.subjects.includes(u.subj)).sort((x, y) => (x.k < y.k ? -1 : 1)),
    near = all.filter((u) => off(u) < 2),
    pool = near.length ? near : all,
    u = lessonsOn(today).find((l) => gameSet(l.u))?.u || pool[dayNo % pool.length] || null;
  if (u) g.u = u.k;
  return u;
}
// the warm-up counts as done on its own once the family has opened a joke's answer and played a game
function warmProgress(part) {
  const g = gamesToday();
  g[part] = true;
  if (g.joke && g.play && !S.tl[today + "|warm"]) {
    S.tl[today + "|warm"] = Date.now();
    toast("Warm-up done ✓");
  }
  save();
}
const gamesToday = () => (S.games[today] = S.games[today] || { g: [], tf: {}, odd: null });
const splitJoke = (j) => {
  const m = j.match(/^(.*?\?)\s*(.*)$/);
  return m ? [m[1], m[2]] : [j, ""];
};
// today's jokes: from the lessons in today's plan first, then from any unit, as [question, answer]. A joke is not told
// again until every joke in the app has been told, so the same topic on the next day still brings new jokes; the day's
// pick stays the same all day
function dayJokes(n = 3) {
  const D = (S.jokeDays = S.jokeDays || {});
  if (D[today]?.length) return D[today];
  const fromUnit = (id) => (DATA.units?.[id]?.jokes || []).map(([q, a]) => [q, a]),
    fromItem = (u) =>
      u?.board === "unit"
        ? fromUnit(u.c.unit)
        : [...(u?.c?.x?.jokes || []).map(splitJoke), ...(u?.c?.units || []).flatMap((x) => fromUnit(x.id))],
    seen = new Set(
      Object.values(D)
        .flat()
        .map((j) => j[0]),
    ),
    seed = Math.floor(parse(today) / 864e5),
    mix = (L) =>
      L.map((j, i) => [((i + 1) * 7919 + seed * 104729) % 1000003, j])
        .sort((a, b) => a[0] - b[0])
        .map((x) => x[1]),
    pools = [
      lessonsOn(today).flatMap((l) => fromItem(l.u)),
      fromUnit(fxWarmUnit(today)),
      mix(Object.keys(DATA.units || {}).flatMap(fromUnit)),
    ],
    pick = [];
  for (const L of pools)
    for (const j of mix(L))
      if (j[0] && !seen.has(j[0]) && !pick.some((p) => p[0] === j[0]) && pick.length < n) pick.push(j);
  // every joke told: start again
  if (!pick.length) pick.push(...mix(pools.flat()).slice(0, n));
  Object.keys(D).forEach((d) => d < addDays(today, -400) && delete D[d]);
  D[today] = pick;
  return pick;
}
// a joke card; the answer shows when tapped
const jokeCard = ([q, a], i) => {
  const k = today + "j" + i;
  return `<button class="joke" data-act="joke" data-j="${k}"><span class="eyebrow">Joke ${i + 1}</span><span class="q">${esc(q)}</span>${ui.jokes[k] ? `<span class="a">${esc(a)}</span>` : `<span class="tap">Tap for the answer</span>`}</button>`;
};
const jokeCards = (J) => `<div class="hs">${J.map(jokeCard).join("")}</div>`;
const taskDone = (k, id) => !!(S.tasks[k] && S.tasks[k][id]);
function chapterTasks(u) {
  const c = u.c;
  return [
    [
      "ws",
      "✏️",
      "Worksheet",
      c.x.wsd.length + " sections: " + c.x.wsd.map((s) => s[0].replace(/^[A-Z]\. /, "")).join(", "),
    ],
    ...c.exp.map((e, i) => ["exp" + i, "🧪", "Experiment " + (i + 1), e]),
    ...c.act.map((e, i) => ["act" + i, "🧭", "Activity " + (i + 1), e]),
    ["game", "🎲", c.game[0], c.game[1]],
    ["proj", "🛠️", c.proj[0], c.proj[1] + " You end up with: " + c.proj[2] + "."],
  ];
}
const todosOn = (date) =>
  (S.todos || []).filter(
    (x) =>
      x.date === date ||
      (date === today && x.date < date && !x.done) ||
      (x.done && x.doneOn === date && x.date !== date),
  );
const eventsOn = (date) =>
  [...(S.events || []), ...(S.cal?.on ? S.cal.ev || [] : [])]
    .filter((e) => !S.evoff?.[date + "|" + e.id])
    .filter((e) => onDate(e, date))
    .sort((a, b) => toMins(a.start) - toMins(b.start));
const ncertWhere = (u, w) =>
  u.board === "ncert" ? w : w.replace(/ or the NCERT PDF \(ncert\.nic\.in\/textbook\.php\)/, "");
function prepFor(u, n, tot) {
  if (u.board === "side") return u.prep;
  if (u.board === "unit") return fxPrep(u, n);
  if (u.c?.p) return packPrep(u, n);
  const kinds = new Set(daySteps(u, n, tot).map((s) => s.kind));
  let L = [];
  if (u.c?.x?.prep) {
    L = u.c.x.prep.filter((p) => kinds.has(p[0]));
    if (n === 1) L = [["guide", 1, "Read this chapter's parent guide (3 min)", "Here, at the top of this list"], ...L];
  } else L = (DATA.prepgen.prep[u.subj] || []).map((p) => [p[0], p[1], p[2], ncertWhere(u, p[3])]);
  return L.map((p, i) => ({ id: `p|${u.k}|${n}|${i}`, kind: p[0], lead: p[1], task: p[2], where: p[3] }));
}
/* Things planned apart from the order of lessons, as sessions the prep lists read like a unit's: a lesson chosen for that day,
   stream builds that were started (or, for Unschooling, the one on the board), the project coming up, a lens moment's unit or
   journey session, and the buy-and-collect to-dos. Only today and tomorrow. */
const sideLead = (L) => L.map((p) => ({ ...p, lead: 1 }));
const BUYTODO = /^(buy|order|get|pick up|collect)\s+(.+)/i;
// a to-do like "Buy glue" is a thing to buy; ticking it in any list ticks the to-do too
const todoPrepId = (t) => `p|todo|${t.id}|0`;
const buyTodos = (date) => todosOn(date).filter((t) => !t.done && BUYTODO.test(t.title));
// the words that name a thing, without its amount or its brackets: "3 bar magnets (small)" is "bar magnet"
const thingWords = (t) =>
  (
    shopKey(t.replace(/^(Gather|Get):? /, ""))
      .replace(/([a-z])([A-Z])/g, "$1 $2")
      .match(/[a-z]{2,}/g) || []
  )
    .filter((w) => !["of", "and", "or", "with", "for", "in", "one", "two", "small", "big"].includes(w))
    .map((w) => w.replace(/(es|s)$/, ""));
// a thing on the HomeShelf is one they have: every word of what the lesson needs is in its name, so "paper" is never "paper plates"
const onShelf = (task) => {
  const need = thingWords(task);
  return !!need.length && (S.inv || []).some((i) => need.every((w) => thingWords(i.name).includes(w)));
};
// is it ready? What the family ticked (or unticked) decides; before that, what is on the HomeShelf counts as ready
const prepGot = (p) => (p.id in S.prep ? !!S.prep[p.id] : onShelf(p.task));
function prepTodoSync(ids) {
  (S.todos || []).forEach((t) => {
    if (ids.includes(todoPrepId(t)) && t.done !== !!S.prep[todoPrepId(t)]) {
      t.done = !!S.prep[todoPrepId(t)];
      t.doneOn = t.done ? today : null;
    }
  });
}
// journeys with a session finished in the last three days are going; the next session's "You need" goes on the list
const jnyGoing = () =>
  (DATA.journeys || []).filter(
    (J) =>
      jnyNext(J) &&
      Object.values(jnySt(J).done).some((d) => d <= today && Math.round((parse(today) - parse(d)) / 864e5) <= 3),
  );
const jnyPrep = (J) =>
  jnyNext(J).blocks.flatMap((b, i) =>
    b.need
      ? [
          {
            id: `p|jny:${J.id}:${jnyNext(J).id}|1|${i}`,
            kind: "act",
            lead: 1,
            task: "Gather: " + b.need,
            where: `For “${jnyNext(J).title}”`,
          },
        ]
      : [],
  );
// every project going or queued, or the next one
const projectsNow = () => drawnOnce("projects", projectsGoing);
const projectsGoing = () => {
  const L = workItems(true).filter((x) => x.ty === "proj"),
    q = new Set(wqList("proj").map((x) => x.ref)),
    // one that takes days has its things already once its first day is done
    P = L.filter((x) => (x.state === "going" || q.has(x.ref)) && !ticksOf(x.ref.slice(5)).length);
  return P.length ? P : [nextProject()].filter(Boolean);
};
function sideSessions(date) {
  if (date < today || date > addDays(today, 366)) return [];
  const o = Math.round((parse(date) - parse(today)) / 864e5),
    out = [],
    add = (key, title, guide, prep, subj = "sci") => {
      if (prep.length)
        out.push({
          date,
          subj,
          n: 1,
          tot: 1,
          u: { k: "side|" + key, board: "side", subj, title, guide, prep },
        });
    };
  // a lesson chosen for the day itself ("Do it now", "Tomorrow"), unless its turn comes that day anyway
  nowUnits(date)
    .filter((u) => !upcoming().some((z) => z.date === date && z.u.k === u.k))
    .forEach((u) => {
      const tot = sessionsFor(u);
      out.push({ date, subj: u.subj, u, n: nextPart(u, tot), tot });
    });
  // Unschooling plans its board a week ahead: each day's thing to make and lens moment
  const mk = S.unschool && o < 7 ? uwMakeId(dayNo + o) : null,
    [L, m] = S.unschool && o < 7 ? uwLensPick(dayNo + o) : [],
    lu = m && unitBy("unit|" + lensUnit(m)),
    LJ = L && jnyOf(L.k);
  // what is already going (started builds, projects, lens journeys) is needed from today and tomorrow on
  const going = o < 2;
  strmItems()
    .filter(
      (B) =>
        B.id === mk ||
        (going &&
          !triedOut("make:" + B.id) &&
          !ticksOf("make:" + B.id).length &&
          (justBegan("make:" + B.id) || trackSt()["make:" + B.id])),
    )
    .forEach((B) => add("make:" + B.id, B.name, B.idea || B.about, strmPrep(B)));
  if (going)
    projectsNow().forEach((pj) => {
      if (!pj.u.c?.unit) return;
      const id = pj.u.c.unit,
        part = (DATA.units[id]?.parts || []).find((p) => p[0] === pj.id);
      if (part) add(pj.ref, pj.title, "", sideLead(fxPartPrep(pj.u, part)), pj.u.subj);
    });
  [...new Set([...(LJ && jnyNext(LJ) ? [LJ] : []), ...(going ? jnyGoing() : [])])].forEach((J) =>
    add("jny:" + J.id, J.name, jnyNext(J).question, jnyPrep(J)),
  );
  if (lu && !(LJ && jnyNext(LJ))) add("lens:" + L.k + ":" + m.unit, m.t, m.see, sideLead(fxPrep(lu, 1)));
  add(
    "todos",
    "Your to-dos",
    "Things you noted down to buy or collect.",
    buyTodos(date).map((t) => ({
      id: todoPrepId(t),
      kind: "buy",
      lead: 1,
      task: "Get: " + t.title.match(BUYTODO)[2],
      where: "From your to-dos",
    })),
  );
  return out;
}
let _sess = null;
function upcoming() {
  if (_sess) return _sess;
  const out = [];
  S.subjects.forEach((s) => schedule(s, 12).forEach((x) => out.push(x)));
  return (_sess = out.sort((a, b) =>
    a.date < b.date ? -1 : a.date > b.date ? 1 : SUBJ_KEYS.indexOf(a.subj) - SUBJ_KEYS.indexOf(b.subj),
  ));
}
const LEARNK = new Set(["guide", "read", "learn"]);
function prepBlock(date, when) {
  const items = [],
    seen = new Set();
  [...upcoming(), ...sideSessions(date), ...sideSessions(addDays(date, 1))].forEach((x) => {
    if (x.date < date) return;
    prepFor(x.u, x.n, x.tot).forEach((p) => {
      const due = addDays(x.date, -p.lead);
      let ok = false;
      if (when === "am")
        ok =
          (p.lead === 0 && x.date === date) ||
          (p.lead >= 2 && due === date) ||
          (date === today && due < date && (!prepGot(p) || S.prep[p.id] === today));
      else ok = p.lead === 1 && due === date;
      if (ok && !LEARNK.has(p.kind) && !seen.has(p.id)) {
        seen.add(p.id);
        items.push({ ...p, x, early: p.lead >= 2 && x.date !== date });
      }
    });
  });
  return items;
}
// gathering a thing takes about a minute; a lesson's brief takes three to read
const prepMins = (its) => Math.max(5, Math.ceil(its.reduce((a, p) => a + (p.kind === "guide" ? 3 : 1), 0) / 5) * 5);
// what the family chose to do on a day itself ("Do it now", "Tomorrow"), without what is finished or not for them
const nowUnits = (date) =>
  (S.now?.[date] || []).map(unitBy).filter((u) => u && !lessonDone(u.k) && !uxNo().includes(u.k.slice(5)));
function lessonsOn(date) {
  const L = [];
  S.subjects.forEach((s) => {
    if (date <= today) {
      S.log
        .filter((l) => l.date === date && l.subj === s && l.kind !== "free")
        .slice()
        .reverse()
        .forEach((l) => {
          const u = unitBy(l.key);
          if (u)
            L.push({
              s,
              u,
              done: true,
              title: l.title,
              at: l.at,
              n: l.n,
              tot: sessionsFor(u),
              skipped: l.kind === "skipped",
            });
        });
      if (date === today && ui.more[s]) {
        const nx = nextUp(s);
        if (nx && !L.some((z) => z.s === s && !z.done)) L.push({ s, u: nx.u, n: nx.n, tot: nx.tot, bonus: true });
      }
    }
    if (!(date === today && ui.more[s]))
      upcoming()
        // one a day, or the two units on an Unschooling board, without the one ticked or skipped today
        .filter((z) => z.subj === s && z.date === date && !L.some((x) => x.done && x.u.k === z.u.k))
        .forEach((x) => L.push({ s, u: x.u, n: x.n, tot: x.tot }));
  });
  // units the family chose to do now or tomorrow (S.now) go in front of the day's other lessons, which move later the same
  // day (past the end of the study day if need be); a unit already done that day is not added again
  nowUnits(date).forEach((u) => {
    if (L.some((z) => z.u.k === u.k && z.done)) return;
    const i = L.findIndex((z) => z.u.k === u.k),
      tot = sessionsFor(u),
      l = i >= 0 ? L.splice(i, 1)[0] : { s: u.subj, u, n: nextPart(u, tot), tot, bonus: true },
      at = L.findIndex((z) => !z.done);
    L.splice(at < 0 ? L.length : at, 0, l);
  });
  return L;
}
// A day is built in steps, each adding its own items to `day`: { date, d (its times), ev (its events), items, lessons,
// place(minutes) (the next free time, after the lunch and the classes), pause(minutes), end() }
function dayClock(d, ev, habit) {
  const fixed = [
    ...(habit?.at && !habit.anytime ? [{ a: habit.at, b: habit.at + habit.dur }] : []),
    { a: toMins(d.lunch), b: toMins(d.lunch) + +d.lunchMin },
    ...ev.filter((e) => e.start).map((e) => ({ a: toMins(e.start), b: e.end ? toMins(e.end) : toMins(e.start) + 60 })),
  ];
  let cur = toMins(d.start);
  const place = (dur) => {
    let moved = true;
    while (moved) {
      moved = false;
      for (const f of fixed) {
        if (cur < f.b && cur + dur > f.a) {
          cur = f.b;
          moved = true;
        }
      }
    }
    const at = cur;
    cur += dur;
    return at;
  };
  return { place, pause: (m) => (cur += m), end: () => cur };
}
function prepItem(id, at, prep, title, sub) {
  return { id, at, dur: prepMins(prep), who: "you", kind: "prep", title, sub, prep, done: prep.every(prepGot) };
}
// the day's opening: something light, then what comes back, what was left half-done, and a project
function openingItems(day) {
  const { date, items, place } = day;
  if (S.board !== "waldorf")
    items.push({
      id: "warm",
      at: place(15),
      dur: 15,
      who: "both",
      kind: "warm",
      title: "Warm-up: jokes and Word of the Day",
      sub: "Start the day laughing",
      done: !!S.tl[date + "|warm"] || (date === today && gamesToday().g.length > 0),
    });
  refresherItem(day);
  // 45 minutes a day to finish what was started, one thing at a time, until the list is empty
  const fin = date >= today ? finishList() : [];
  if (fin.length)
    items.push({
      id: "finish",
      at: place(45),
      dur: 45,
      who: "both",
      kind: "finish",
      title: "Finish what's started",
      sub: fin.length > 1 ? `${fin.length} things started · you choose which to finish` : "One thing left half-done",
      done: !!S.tl[date + "|finish"],
    });
  const pj = date >= today ? projectOn(date) : null;
  if (pj)
    items.push({
      id: "project",
      at: place(30),
      dur: 30,
      who: "both",
      kind: "project",
      title: "Project: " + pj.title,
      sub: `${chT(pj.u)} · ${SUBJ[pj.u.subj]}${pj.days > 1 ? ` · takes ${pj.days} days` : ""}`,
      pj,
      done: !!pj.over,
    });
}
function refresherItem({ date, items }) {
  const rf = !dayOff(date) && rfPlan(date);
  if (rf)
    items.push({
      id: "refresh",
      at: 24 * 60 - 1, // no planned time: do it whenever, or not
      anytime: true,
      dur: rf.mins,
      who: "both",
      kind: "refresh",
      title: "Refresher: " + rf.title,
      sub: rf.sub,
      rf,
      done: rfDone(date),
    });
}
function checkInItems({ date, items, place }) {
  // daily check-ins (a seed sprouting, a multi-day part, a thing to make that takes days) come on any day, with or without lessons
  const open = checkIns(date),
    dur = Math.min(
      30,
      open.reduce((a, e) => a + e.mins, 0),
    );
  if (open.length)
    items.push({
      id: "exps",
      at: place(dur),
      dur,
      who: "both",
      kind: "exps",
      title: "Daily check-ins",
      sub: open.map(checkSay).slice(0, 2).join(" · ") + (open.length > 2 ? ` +${open.length - 2}` : ""),
      done: open.every((e) => e.done),
    });
}
// the home shelf and the family's notes go with the lessons they match: a book is read a few pages each night, a game is
// played at the weekend, anything else fits into the day; a game, a kit and a note are ticked once and then are done
const isWeekend = (date) => [0, 6].includes(parse(date).getDay());
function addOwn({ date, items, place }, id, dur, x, at) {
  if (!items.some((z) => z.id === id))
    items.push({ id, at: at ?? place(dur), dur, who: "both", done: !!S.tl[date + "|" + id], ...x });
}
function addOwnOnce(day, id, dur, x) {
  if (!Object.keys(S.tl).some((k) => k.endsWith("|" + id) && k.slice(0, 10) < day.date)) addOwn(day, id, dur, x);
}
function shelfItems(day, u) {
  shelfFor(u)
    .slice(0, 2)
    .forEach((it) => {
      const id = "shelf-" + it.id + "-" + u.k,
        from = "From your home shelf · goes with " + u.title;
      if (it.cat === "book")
        addOwn(
          day,
          id,
          15,
          { kind: "shelf", title: "Read a few pages: " + it.name, sub: "Tonight, before bed · " + from },
          toMins(day.d.eveAt) + 30,
        );
      else if (it.cat === "game")
        isWeekend(day.date) &&
          addOwnOnce(day, id, 30, { kind: "shelf", title: "Play: " + it.name, sub: "Weekend game · " + from });
      else addOwnOnce(day, id, 15, { kind: "shelf", title: (SHELFDO[it.cat] || "Use") + ": " + it.name, sub: from });
    });
}
// the family's own notes that go with this lesson: on its days until each is ticked once
function noteItems(day, u) {
  mbForUnit(u.c?.unit)
    .slice(0, 2)
    .forEach((b) =>
      addOwnOnce(day, "mat-" + b.id + "-" + u.k, 10, {
        kind: "mynote",
        mk: u.k,
        unit: true,
        title: "Your notes: " + b.title,
        sub: "A part of " + u.title + ", added by you",
      }),
    );
  myNotesFor(u)
    .slice(0, 2)
    .forEach((m) =>
      addOwnOnce(day, "note-" + m.k + "-" + u.k, 20, {
        kind: "mynote",
        mk: m.k,
        title: "From your notes: " + m.title,
        sub: "Goes with " + u.title,
      }),
    );
}
function lessonItems(day) {
  const { d, items, lessons, place } = day;
  lessons.forEach((l, i) => {
    if (l.done && l.at != null) {
      items.push({
        id: "L-" + l.s + "d" + i,
        at: l.at,
        doneAt: l.at,
        dur: lessonMins(l.s),
        who: "both",
        kind: "lesson",
        s: l.s,
        u: l.u,
        n: l.n,
        tot: l.tot,
        title: SUBJ[l.s] + ": " + l.u.title,
        sub: l.skipped ? "Skipped" : "Done ✓",
        skipped: l.skipped,
        done: true,
      });
      return;
    }
    const dur = lessonMins(l.s),
      lastEnd = day.end();
    if (i > 0) day.pause(+d.brk);
    const at = place(dur),
      late = at + dur > toMins(d.endAt || "18:30");
    if (i > 0 && +d.brk && at === lastEnd + +d.brk)
      items.push({
        id: "brk" + i,
        at: lastEnd,
        dur: +d.brk,
        who: "free",
        kind: "brk",
        title: "Break: water, snack, move",
      });
    items.push({
      id: "L-" + l.s + (l.bonus ? "b" : "") + i,
      at: late ? 24 * 60 - 1 : at,
      anytime: late,
      dur,
      who: "both",
      kind: "lesson",
      s: l.s,
      u: l.u,
      n: l.n,
      tot: l.tot,
      bonus: !!l.bonus,
      doneNoTime: !!l.done,
      title:
        (l.bonus ? "Bonus · " : "") +
        SUBJ[l.s] +
        ": " +
        (l.u.subj === "wart" && l.u.c?.p ? pkDay(l.u, l.n).title : l.u.title),
      sub: l.done
        ? "Done ✓"
        : (late ? `Doesn't fit before your day ends at ${d.endAt || "18:30"} · do it any time, or move it · ` : "") +
          lessonPos(l.u, l.n, l.tot) +
          (l.u.c?.x
            ? ` · ${daySteps(l.u, l.n, l.tot)
                .map((z) => z.label)
                .join(", ")}`
            : ""),
      done: !!l.done,
    });
    if (!l.done) {
      shelfItems(day, l.u);
      noteItems(day, l.u);
    }
  });
}
// weekends: a game from a lesson, and the shelf's games that go with what was learnt in the last week
function weekendItems(day) {
  const { date, items } = day;
  if (!isWeekend(date) || dayOff(date)) return;
  const gm = date >= today && weekendGame(date);
  if (gm)
    items.push({
      id: "game",
      at: 24 * 60 - 1,
      anytime: true,
      dur: 20,
      who: "both",
      kind: "project",
      title: "Game: " + gm.title,
      sub: `Weekend game · from ${chT(gm.u)}`,
      pj: gm,
      done: !!gm.over,
    });
  S.log
    .filter((l) => l.kind !== "free" && l.date < date && l.date >= addDays(date, -7))
    .forEach((l) => unitBy(l.key) && shelfItems(day, unitBy(l.key)));
}
function restItems({ d, items, place, pause }) {
  items.push({ id: "lunch", at: toMins(d.lunch), dur: +d.lunchMin, who: "free", kind: "brk", title: "Lunch" });
  pause(15);
  items.push({
    id: "rest",
    at: place(30),
    dur: 30,
    who: "both",
    kind: "rest",
    title: "Do nothing time, together: no screens, no tasks",
  });
}
// classes and outings, to-dos, today's paper, and planning the week on a Sunday
function familyItems({ date, d, ev, items }) {
  ev.forEach((e) => {
    if (e.kind === "off") return; // the day's own note says so
    items.push({
      id: "e-" + e.id,
      at: e.start ? toMins(e.start) : 24 * 60 - 1,
      anytime: !e.start,
      dur: e.start && e.end ? Math.max(15, toMins(e.end) - toMins(e.start)) : 15,
      who: e.kind === "outing" ? "out" : e.who,
      kind: "event",
      ev: e,
      title: e.title,
      sub: evSub(e) + (e.start ? "" : e.allDay || e.to ? " · all day" : " · time not set"),
      done: !!S.tl[date + "|e-" + e.id] && S.tl[date + "|e-" + e.id] !== "missed",
      missed: S.tl[date + "|e-" + e.id] === "missed", // it did not happen: neither done nor still to do
    });
  });
  todosOn(date).forEach((td) =>
    items.push({
      id: "t-" + td.id,
      at: 24 * 60 - 1,
      dur: 15,
      anytime: true,
      who: td.who || "you",
      kind: "todo",
      td,
      title: td.title,
      sub: (td.date < date ? "Carried over from " + fmt(td.date) : "Any time today") + (td.note ? " · " + td.note : ""),
      done: !!td.done && td.doneOn === date,
    }),
  );
  const rs = date === today && rsToday(date);
  if (rs)
    items.push({
      id: "paper",
      at: 24 * 60 - 1,
      dur: rs.p.mins || 6,
      anytime: true,
      who: "both",
      kind: "paper",
      p: rs.p,
      title: "Research paper made easy: " + rs.p.title,
      sub: "A real scientific paper, retold in simple words, picked from what you like · " + rs.p.source.name,
      done: rs.done || !!S.tl[date + "|paper"],
    });
  if (parse(date).getDay() === 0)
    items.push({
      id: "weekplan",
      at: toMins(d.eveAt) - 20,
      dur: 15,
      who: "you",
      kind: "plan",
      title: "Plan next week",
      sub: "Add classes, outings and family plans for the coming week",
      done: !!S.tl[date + "|weekplan"],
    });
}
// a day that has gone shows what was done on it, even for things that are no longer planned
function doneThenItems({ date, items }) {
  const have = new Set(items.map((i) => i.id)),
    add = (id, title, dur, extra = {}) => {
      if (have.has(id)) return;
      have.add(id);
      items.push({
        id,
        at: 9 * 60,
        dur,
        who: "both",
        kind: id.split("-")[0],
        title,
        sub: "Done ✓",
        done: true,
        ...extra,
      });
    };
  Object.entries({
    warm: ["Warm-up: jokes and Word of the Day", 15],
    refresh: ["Refresher", 10],
    finish: ["Finish what's started", 45],
    project: ["Project", 30],
    game: ["Game", 20],
  }).forEach(([id, [t, d]]) => S.tl[date + "|" + id] && add(id, t, d));
  Object.entries(S.rs?.read || {}).forEach(([id, d]) => {
    const p = d === date && rsBy(id);
    if (p) add("paper", "Research paper made easy: " + p.title, 6, { p, kind: "paper" });
  });
}
// a ticked item sits at the time it was ticked
function tickedTimes({ date, items }) {
  items.forEach((it) => {
    if (!it.done || it.kind === "event" || it.kind === "lesson") return;
    const v = S.tl[date + "|" + it.id];
    if (typeof v === "number" && v > 1e12) {
      const x = new Date(v);
      it.at = it.doneAt = x.getHours() * 60 + x.getMinutes();
    } else if (it.kind !== "prep") it.doneNoTime = true;
  });
}
function buildDayPlan(date) {
  const d = daySettings(date),
    ev = eventsOn(date),
    wake = toMins(d.wake),
    am = prepBlock(date, "am"),
    pm = prepBlock(date, "pm"),
    items = [],
    habit = habitItem(date, d, ev),
    day = { date, d, ev, items, lessons: lessonsOn(date), ...dayClock(d, ev, habit) };
  // the parent's first hour after waking is theirs; morning prep starts after it
  items.push({ id: "me-am", at: wake, dur: 60, who: "you", kind: "rest", title: "Your hour: tea, a walk, quiet" });
  const taught = date === today ? teachDue() : [];
  if (am.length || taught.length) {
    const it = prepItem(
      "am",
      Math.max(toMins(d.prepAt), wake + 60),
      am,
      "Your morning prep",
      [
        taught.length && `A lesson ${S.child || "your child"} taught, to hear`,
        am.length && `${am.length} things to get ready` + (am.some((p) => p.early) ? " · includes early starts" : ""),
      ]
        .filter(Boolean)
        .join(" · "),
    );
    items.push({ ...it, taught, done: it.done && !taught.length });
  }
  if (day.lessons.length) {
    openingItems(day);
    day.pause(5);
  }
  if (habit) items.push({ ...habit, at: habit.at ?? day.place(habit.dur) });
  checkInItems(day);
  lessonItems(day);
  weekendItems(day);
  if (day.lessons.length) restItems(day);
  else refresherItem(day);
  const me = myQuietTime(date, items, ev, d);
  if (me) items.push(me);
  familyItems(day);
  if (pm.length)
    items.push(
      prepItem("pm", toMins(d.eveAt), pm, "Prep for tomorrow", `${pm.length} things for ${fmt(addDays(date, 1))}`),
    );
  if (date < today) doneThenItems(day);
  tickedTimes(day);
  return items.sort((a, b) => a.at - b.at || (a.kind === "prep" ? -1 : 1));
}
// half an hour for the parent in the afternoon or evening: while the child is at a class, or in the first gap in the
// parent's own plan and calendar
function myQuietTime(date, items, ev, d) {
  const kidClass = ev.find((e) => e.who === "kid" && e.start && e.end && toMins(e.end) - toMins(e.start) >= 30);
  if (kidClass)
    return {
      id: "me-pm",
      at: toMins(kidClass.start),
      dur: 30,
      who: "you",
      kind: "rest",
      title: `Time for you, while ${kidClass.title} is on`,
    };
  const busy = items
    .filter((i) => !i.anytime && i.who !== "kid" && i.id !== "me-am")
    .map((i) => [i.at, i.at + i.dur])
    .sort((a, b) => a[0] - b[0]);
  let cur = Math.max(13 * 60, ...busy.filter(([a]) => a < 16 * 60).map(([, b]) => b));
  const hi = toMins(d.eveAt) - 15;
  for (const [a, b] of [...busy, [hi, hi]]) {
    if (a - cur >= 30 && cur + 30 <= hi)
      return { id: "me-pm", at: cur, dur: 30, who: "you", kind: "rest", title: "Time for you: nothing to do" };
    cur = Math.max(cur, b);
  }
  return null;
}
// breaks, lunch and rest times are not things to do
const isTask = (i) => i.kind !== "brk" && i.kind !== "rest" && !i.missed;
// what a parent can drag into a different order on Today (classes, outings and prep keep their own times)
const DAYMOVE = new Set(["lesson", "warm", "refresh", "paper", "exps", "mynote", "finish", "project", "habit"]);
// A day's plan; today, snoozed items move to their new time, and a dragged order swaps the time slots
// Drawing a screen asks for the same day several times and each ask takes about 30 ms, so render() keeps each day it has
// worked out until the screen is drawn
let _planMemo = null;
// the same, for any other figure a screen asks for many times: worked out once per drawn screen
const drawnOnce = (key, work) => (_planMemo ? (key in _planMemo ? _planMemo[key] : (_planMemo[key] = work())) : work());
// the same for work outside a drawing (a sheet, the bell, a tap): it must only read, as what it worked out is kept until it ends
function readOnce(work) {
  if (_planMemo) return work();
  _planMemo = {};
  try {
    return work();
  } finally {
    _planMemo = null;
  }
}
const dayPlan = (date) => readOnce(() => (_planMemo[date] ||= planFor(date)));
function planFor(date) {
  const L = buildDayPlan(date);
  if (date !== today) return L;
  L.forEach((i) => {
    const t = S.snz?.[date + "|" + i.id];
    if (t && t > nowMin() && !i.done) {
      i.at = t;
      i.sub = "Moved to later · " + (i.sub || "");
    }
  });
  const O = S.dayOrder?.[date];
  if (O) {
    const M = L.filter((i) => !i.done && !i.anytime && DAYMOVE.has(i.kind)),
      slots = M.map((i) => i.at).sort((a, b) => a - b),
      pos = (i) => (O.includes(i.id) ? O.indexOf(i.id) : O.length + M.indexOf(i));
    M.slice()
      .sort((a, b) => pos(a) - pos(b))
      .forEach((i, k) => (i.at = slots[k]));
  }
  return L.sort((a, b) => a.at - b.at);
}
const MONTHS = {
  jan: 0,
  feb: 1,
  mar: 2,
  apr: 3,
  may: 4,
  jun: 5,
  jul: 6,
  aug: 7,
  sep: 8,
  oct: 9,
  nov: 10,
  dec: 11,
};
const DAYW = { sun: 0, mon: 1, tue: 2, wed: 3, thu: 4, fri: 5, sat: 6 };
const CLASSW =
  /\b(tuition|class|classes|coaching|lesson|lessons|swim\w*|dance|dancing|tabla|music|piano|guitar|keyboard|violin|singing|karate|taekwondo|judo|chess|art|drawing|painting|abacus|robotics|coding|cricket|football|tennis|badminton|skating|yoga|gym|sports?|practice|training|kathak|bharatanatyam|carnatic|hindustani|veena|mridangam|sloka|shloka|vedic|phonics|tutor|camp)\b/i;
// what a parent's own calendar entry or shelf item is about, so Today can show the fitting drawing
const SPORTW =
  /\b(swim\w*|karate|taekwondo|judo|cricket|football|soccer|tennis|badminton|skating|yoga|gym|gymnastics|sports?|athletics|running|kabaddi|kho-?kho|basketball|volleyball|hockey|dance|dancing|zumba|cycling|training|practice)\b/i;
const TUITIONW = /\b(tuitions?|coaching|tutor(?:ing)?|class(?:es)?|lessons?)\b/i;
const GAMEW = /\b(games?|ludo|chess|carrom|puzzles?|cards|monopoly|scrabble|uno|jenga|snakes)\b/i;
const OUTW =
  /\b(trip|visit|visiting|outing|zoo|museum|park|picnic|party|birthday|wedding|function|holiday|vacation|festival|temple|travel|travelling|going to|movie|show|exhibition|fair|mela|library|farm|beach|grandma|grandpa|nani|dadi|nana|dada|cousin)\b/i;
const APPTW =
  /\b(doctor|dentist|appointment|check-?up|vaccin\w*|hospital|clinic|eye test|haircut|meeting|ptm|interview|exam)\b/i;
const MEALW = /\b(lunch|dinner|breakfast|snack|tiffin|meal)\b/i;
const TODOW =
  /^(buy|get|order|call|pay|book|send|remember|need to|pick up|collect|return|print|fill|submit|renew|fix|clean|pack|bring|make)\b/i;
const HAVEW =
  /^(we\s+(have|own|got|bought)|we've\s+got|i\s+(have|bought)|there(?:'s| is| are)\s+(a|an)?|have\s+(a|an))\s+/i;
const FILLER = new Set([
  "every",
  "each",
  "at",
  "from",
  "to",
  "till",
  "until",
  "on",
  "and",
  "the",
  "next",
  "this",
  "coming",
  "for",
  "an",
  "a",
  "of",
  "in",
  "is",
  "are",
  "will",
  "be",
  "has",
  "have",
  "goes",
  "go",
  "going",
  "does",
  "do",
  "daily",
  "weekly",
  "weekday",
  "weekdays",
  "weekend",
  "weekends",
  "hour",
  "hours",
  "hr",
  "hrs",
  "min",
  "mins",
  "minutes",
  "pm",
  "am",
  "morning",
  "evening",
  "night",
  "afternoon",
  "noon",
  "today",
  "tomorrow",
  "tonight",
  "day",
  "days",
  "between",
  "around",
  "about",
  "by",
  "with",
  "her",
  "his",
  "she",
  "he",
  "they",
  "we",
  "our",
  "my",
  "me",
  "i",
  "there",
  "after",
  "before",
  "then",
  "also",
  "plus",
  "starts",
  "starting",
  "start",
  "ends",
  "ending",
  "time",
  "times",
  "week",
  "month",
  "p.m.",
  "a.m.",
  "o'clock",
  "oclock",
]);
// whole words only: "friend" is not Friday and "money" is not Monday; "in the sun" and "she sat" are not days either
const DAYNAME = "(?:sun|mon|tues?|wed(?:nes)?|thu(?:rs?)?|fri|sat(?:ur)?)(?:day)?s?",
  DAYRE =
    "(?<!\\b(?:the|in|he|she|we|they|i|who) )\\b(sun|mon|tue|wed|thu|fri|sat)(?:day|s|sday|nesday|r|rs|rsday|urday)?s?\\b",
  // "market" is not March and "decoration" is not December
  MONRE =
    "(january|jan|february|feb|march|mar|april|apr|may|june|jun|july|jul|august|aug|september|sept|sep|october|oct|november|nov|december|dec)",
  monthOf = (w) => MONTHS[w.slice(0, 3)];
function dateWords(t) {
  t = t.toLowerCase();
  const now = parse(today);
  if (/\bday after tomorrow\b/.test(t)) return addDays(today, 2);
  if (/\btomorrow\b/.test(t)) return addDays(today, 1);
  if (/\btoday\b|\btonight\b/.test(t)) return today;
  let m, mo, d, y;
  if ((m = new RegExp(`\\b(\\d{1,2})(?:st|nd|rd|th)?\\s+${MONRE}\\b`).exec(t))) [d, mo] = [+m[1], monthOf(m[2])];
  else if ((m = new RegExp(`\\b${MONRE}\\s+(\\d{1,2})(?:st|nd|rd|th)?\\b`).exec(t))) [mo, d] = [monthOf(m[1]), +m[2]];
  else if ((m = /\b(\d{1,2})([/.-])(\d{1,2})\2(\d{4}|\d{2})\b/.exec(t)))
    [d, mo, y] = [+m[1], +m[3] - 1, +m[4] % 100 === +m[4] ? 2000 + +m[4] : +m[4]];
  // without a year, "24/1" is a date, "5-6 pm" and "10.30" are times; "24-1" can only be a date
  else if (
    (m = /\b(\d{1,2})([/-])(\d{1,2})\b(?!\s*(?:am|pm|a\.m|p\.m|o.?clock|hours?|hrs?|cups?))/.exec(t)) &&
    (m[2] === "/" || +m[1] > 12)
  )
    [d, mo] = [+m[1], +m[3] - 1];
  if (mo >= 0 && mo < 12 && d >= 1 && d <= 31) {
    if (y) return iso(new Date(y, mo, d));
    let dt = new Date(now.getFullYear(), mo, d);
    if (iso(dt) < addDays(today, -30)) dt = new Date(now.getFullYear() + 1, mo, d);
    return iso(dt);
  }
  // the weekend is its Saturday (from Sunday morning, today); its Sunday is added in localParse
  if (/\bweekend\b/.test(t)) {
    const wd = now.getDay(),
      sat = addDays(today, wd ? 6 - wd : 0);
    return /\bnext weekend\b/.test(t) ? addDays(sat, wd ? 7 : 6) : sat;
  }
  m = new RegExp(DAYRE).exec(t);
  if (!m) return null;
  let k = (DAYW[m[1]] - now.getDay() + 7) % 7;
  if (k === 0 || /\bnext week\b/.test(t)) k += 7;
  return addDays(today, k);
}
const dayNames = (t) =>
  [...t.toLowerCase().matchAll(new RegExp(DAYRE, "g"))].map((m) => DAYW[m[1]]).filter((v, i, a) => a.indexOf(v) === i);
// "a trip Saturday and Sunday", "this Tue and Thu": days named for one time only
const onceDays = (l) =>
  dayNames(l).length > 1 &&
  !/\b(every|each|weekly)\b|\b(sun|mon|tues|wednes|thurs|fri|satur)days\b/.test(l) &&
  (/\b(this|next|coming)\b/.test(l) || (OUTW.test(l) && !CLASSW.test(l)));
// the other days of a plan for one time only: the weekend's Sunday, or the later days named
function moreDates(t, first) {
  const l = t.toLowerCase();
  if (!first) return [];
  if (/\bweekend\b/.test(l)) return parse(first).getDay() === 6 ? [addDays(first, 1)] : [];
  if (!onceDays(l)) return [];
  return dayNames(l)
    .map((d) => addDays(first, (d - parse(first).getDay() + 7) % 7))
    .filter((d) => d !== first)
    .sort();
}
function recurring(t) {
  const l = t.toLowerCase();
  if (/\bevery ?day\b|\bdaily\b|\beach day\b/.test(l)) return [0, 1, 2, 3, 4, 5, 6];
  if (/\bweek ?days\b|\bmon(day)?\s*(-|–|to)\s*fri(day)?\b/.test(l)) return [1, 2, 3, 4, 5];
  if (/\bweekends\b|\b(every|each) weekend\b/.test(l)) return [0, 6]; // "this weekend" is one weekend, not every one
  const D = dayNames(l);
  if (onceDays(l)) return null;
  if (
    D.length &&
    (/\bevery\b|\beach\b|\bweekly\b|\b(sun|mon|tues|wednes|thurs|fri|satur)days\b/.test(l) || D.length > 1)
  )
    return D;
  if (D.length && CLASSW.test(l) && !/\bnext\b|\bthis\b|\bcoming\b|\bon\s+\d/.test(l)) return D;
  return null;
}
function titleOf(seg) {
  const kid = (S.child || "").toLowerCase();
  let t = seg
    .replace(/\b(after|before)\b.*$/i, "")
    .replace(/\b20\d\d\b/g, " ")
    .replace(/\b\d{1,2}([:.]\d{2})?\s*(am|pm|a\.m\.|p\.m\.)?\b/gi, " ")
    .replace(/\b(\d{1,2})(st|nd|rd|th)\b/gi, " ")
    .replace(/[–—\-\/,:;()!?]/g, " ");
  const W = t
    .split(/\s+/)
    .filter(Boolean)
    .filter((w) => {
      const l = w.toLowerCase().replace(/'s$/, "");
      if (FILLER.has(l)) return false;
      if (kid && l === kid) return false;
      if (/^(sun|mon|tue|tues|wed|wednes|thu|thur|thurs|fri|sat|satur)(day|days|s)?$/.test(l)) return false;
      if (new RegExp(`^${MONRE}$`).test(l)) return false;
      if (/^(one|two|three|half|an)$/.test(l)) return false;
      return true;
    });
  const s = W.slice(0, 6).join(" ").trim();
  return s ? s[0].toUpperCase() + s.slice(1) : "";
}
function splitPlans(text) {
  const out = [];
  const add = (s) => {
    s = s.trim().replace(/[.!]+$/, "");
    if (!s) return;
    if (out.length && !titleOf(s) && !HAVEW.test(s)) out[out.length - 1] += " " + s;
    else out.push(s);
  };
  text.split(/\n+|(?<=[.!?])\s+(?=[A-Z])|;\s*/).forEach((sent) => {
    if (HAVEW.test(sent.trim())) add(sent);
    else
      sent
        // "swimming on Tuesday 5 pm and art on Saturday" is two plans; "Tuesday and Thursday at 5" is one
        .split(
          new RegExp(
            `(?<=\\b(?:on|every|at)\\b.*)\\s+and\\s+(?!\\b${DAYNAME}\\b)(?=[a-z]+(?: [a-z]+){0,3} (?:on|every|at)\\b)|,\\s+`,
            "i",
          ),
        )
        .forEach((x) => x && add(x));
  });
  return out;
}
function ampmGuess(t, w) {
  const l = t.toLowerCase();
  if (!w.start || /\d\s*(am|pm|a\.m\.|p\.m\.)|\b(am|pm|noon)\b/.test(l)) return null;
  const h = +w.start.slice(0, 2);
  if (/\b(morning)\b/.test(l)) return h >= 12 ? clock24(toMins(w.start) - 720) : null;
  if (/\b(evening|night|afternoon)\b/.test(l)) return h < 12 ? clock24(toMins(w.start) + 720) : null;
  if (h >= 1 && h <= 6) return "pm";
  if (h >= 7 && h <= 11) return "ask";
  return null;
}
/* "I have a microscope, two comics and a globe": one shelf item per thing named, sorted into a category */
const HAVE_CATEGORY = [
  [/\b(book|books|comic|comics|story|novel|encyclopedia|atlas)\b/i, "book"],
  [GAMEW, "game"],
  [/\b(tablet|laptop|computer|ipad|phone|kindle|tv|speaker)\b/i, "electronics"],
  [/\b(microscope|magnifying|telescope|globe|kit|magnet|lens|thermometer|binoculars)\b/i, "equipment"],
];
function haveItems(list) {
  return list
    .split(/,\s*|\s+and\s+/)
    .map((s) => s.replace(/^(a|an|the|some)\s+/i, "").trim())
    .filter(Boolean)
    .map((n) => ({
      type: "have",
      title: n[0].toUpperCase() + n.slice(1),
      who: "you",
      category: (HAVE_CATEGORY.find(([re]) => re.test(n)) || [0, "other"])[1],
      keep: true,
    }));
}
/* what kind of plan a sentence describes: the first rule that matches wins; timed = it has a time or days */
function planType(seg, timed, start) {
  const l = seg.toLowerCase();
  const type = RESTW.test(l)
    ? "rest"
    : MEALW.test(l)
      ? "meal"
      : TODOW.test(seg)
        ? "todo"
        : APPTW.test(l)
          ? "other"
          : CLASSW.test(l)
            ? "class"
            : OUTW.test(l)
              ? "outing"
              : timed
                ? "class"
                : "todo";
  return type === "todo" && start && !TODOW.test(seg) ? "other" : type;
}
/* who a plan is for: the parent, the child, or both */
function planWho(l, type) {
  if (/\b(i|me|my)\b/.test(l) && !CLASSW.test(l)) return "you";
  if (["class", "rest"].includes(type)) return "kid";
  if (/\b(we|us|together|family)\b/.test(l)) return "both";
  return type === "todo" ? "you" : "both";
}
function localParse(text) {
  const items = [],
    asks = [];
  const miss = [];
  splitPlans(text).forEach((said) => {
    const ch = !HAVEW.test(said) && changeParse(said);
    if (ch) {
      items.push(...(ch.items || []));
      if (ch.miss) miss.push(ch.miss);
      return;
    }
    const D = planDates(said),
      seg = D.rest,
      l = seg.toLowerCase();
    const hv = HAVEW.exec(seg);
    if (hv) {
      items.push(...haveItems(seg.slice(hv[0].length)));
      return;
    }
    let w = whenOf(seg),
      days = D.days || (D.gap || D.nth ? dayNames(seg) : recurring(seg));
    // named days and "till March", or a class at a time on each day of a longer plan: it repeats
    if (!days && (D.until || D.from) && dayNames(seg).length) days = dayNames(seg);
    if (!days && D.to && w.start) days = [0, 1, 2, 3, 4, 5, 6];
    let date = days ? null : D.date || D.from || dateWords(seg);
    const title = titleOf(seg);
    if (!title) return;
    let type = planType(seg, w.start || days, w.start);
    const long =
      !days && (D.to || (D.until && AWAYW.test(seg) && D.until) || (D.len && addDays(date || today, D.len - 1)));
    if (long && !w.start && type !== "todo") type = "outing";
    if (long && type === "todo" && !TODOW.test(seg)) type = "outing";
    if (long) date = date || today;
    const who = planWho(l, type);
    const it = {
      type,
      title,
      who,
      date: days ? null : date || (type === "todo" ? today : null),
      to: long && long > date ? long : null,
      days: days || null,
      ...(days && {
        from: D.from || D.date || null,
        until: D.until || D.to || (D.len ? addDays(D.from || today, D.len - 1) : null),
        gap: D.gap,
        nth: D.nth,
      }),
      start: w.start || null,
      end: w.end || null,
      note: "",
      keep: true,
      _src: said,
    };
    if (!it.start && /\bafter\b/.test(l)) {
      const fx = fixItem({ ...it, note: seg });
      if (fx.start) {
        it.start = fx.start;
        it.end = fx.end || null;
        if (fx.days?.length) it.days = fx.days;
      }
    }
    const ap = ampmGuess(seg, it);
    if (ap === "pm") {
      it.start = clock24(toMins(it.start) + 720);
      if (it.end && toMins(it.end) < toMins(it.start)) it.end = clock24(toMins(it.end) + 720);
    } else if (ap === "ask")
      asks.push({
        i: items.length,
        need: "ampm",
        q: `Is ${title} at ${clock(toMins(it.start))
          .replace(/:00/, "")
          .replace(/ ?(am|pm)/, "")} in the morning or the evening?`,
      });
    else if (ap) it.start = ap;
    if (it.start && !it.end) {
      const d = w.dur || (type === "meal" ? 45 : 60);
      it.end = clock24(toMins(it.start) + d);
    }
    if (["class", "rest", "meal", "outing"].includes(type)) {
      if (!it.days && !it.date)
        asks.push({
          i: items.length,
          need: "days",
          q: `Which days is ${title}? (e.g. Tue and Thu, every day, or a date)`,
        });
      if (!it.start && type !== "outing")
        asks.push({ i: items.length, need: "time", q: `What time is ${title}? (e.g. 5 to 6 pm)` });
    }
    items.push(it, ...(days || long || type === "todo" ? [] : moreDates(seg, date)).map((d) => ({ ...it, date: d })));
  });
  return { items, asks, miss };
}
function pendingWork() {
  const out = [],
    O = openWork();
  O.wsGoing.forEach((x) =>
    out.push({
      t: x.w.title,
      sub: `${chT(x.u)} · ${x.tot - x.ans} questions left`,
      m: Math.min(25, Math.max(5, Math.round((x.tot - x.ans) * 1.5))),
      act: `data-act="ws" data-k="${x.u.k}" ${x.w.id ? `data-w="${esc(x.w.id)}"` : ""}`,
      go: "Continue",
    }),
  );
  (S.todos || [])
    .filter((t) => !t.done && t.date <= today)
    .forEach((t) =>
      out.push({
        t: t.title,
        sub: t.date < today ? "To-do from " + fmt(t.date) : "To-do for today",
        m: 10,
        act: `data-act="told"`,
        go: "Open",
      }),
    );
  O.started.forEach((x) =>
    out.push({
      t: x.w.title || wkTitle(x.u, x.id, ""),
      sub: `${chT(x.u)} · started ${fmt(x.w.started)}`,
      m: 15,
      act: `data-act="todo"`,
      go: "Open",
    }),
  );
  O.wsMissed.forEach((x) =>
    out.push({
      t: x.w.title,
      sub: `${chT(x.u)} · not started`,
      m: Math.min(25, Math.max(8, Math.round(x.tot * 1.5))),
      act: `data-act="ws" data-k="${x.u.k}" ${x.w.id ? `data-w="${esc(x.w.id)}"` : ""}`,
      go: "Start",
    }),
  );
  return out;
}
function freeNow() {
  const nm = nowMin(),
    d = daySettings(today),
    its = dayPlan(today).filter((i) => isTask(i) && !i.anytime && !i.done && !evPast(i, today) && !snzd(i, today));
  if (its.some((i) => i.at <= nm && nm < i.at + i.dur)) return 0;
  if (its.some((i) => OURS(i) && i.at + i.dur <= nm)) return 0;
  const nx = its.filter((i) => i.at > nm).sort((a, b) => a.at - b.at)[0],
    end = nx ? nx.at : Math.max(nm, toMins(d.eveAt || "20:30"));
  return Math.max(0, Math.min(end - nm, 180));
}
const REM = () => S.rem || (S.rem = { nudge: true, notif: false });
function nudgeCard() {
  if (REM().nudge === false || (S.nudgeOff?.[today] || 0) > Date.now()) return "";
  const free = freeNow();
  if (free < 10) return "";
  const P = pendingWork()
    .filter((p) => p.m <= free)
    .slice(0, 2);
  if (!P.length) return "";
  return `<section class="card nudge-card"><div class="row nowrap">${blob("var(--sun)", 6, "wow", "nb", 'width="40" height="40"')}<div><b class="heading">${free >= 120 ? "Free time now" : `${hmin(free)} free now`}. Finish one?</b><p class="xs muted">Nothing else is planned${free < 120 ? " until then" : ""}.</p></div></div>
    ${P.map((p) => `<div class="row nrow"><div class="grow"><b class="sm">${esc(p.t)}</b><br><span class="xs muted">${esc(p.sub)} · ≈ ${hmin(p.m)}</span></div><button class="btn sm" ${p.act}>${p.go}</button></div>`).join("")}
    <div class="row" style="gap:16px"><button class="link sm" data-act="nudgeoff">Not now</button></div></section>`;
}
let lastNote = 0;
function paceFactor() {
  const R = (S.pace || [])
    .filter((p) => p.est > 0 && p.took > 0)
    .slice(-60)
    .map((p) => p.took / p.est)
    .filter((r) => r > 0.2 && r < 4)
    .sort((a, b) => a - b);
  if (R.length < 5) return null;
  return Math.min(2, Math.max(0.5, R[Math.floor(R.length / 2)]));
}
function estMins(u, n, tot) {
  let m = 0;
  try {
    const st = stepState({ u, n, tot });
    m = st.filter((x) => !x.ok).reduce((a, x) => a + (x.mins || 0), 0) * 60;
  } catch (e) {}
  if (!m) m = lessonMins(u.subj);
  const f = paceFactor();
  return { m: Math.max(5, Math.round((m * (f || 1)) / 5) * 5), own: !!f };
}
const estTxt = (u, n, tot) => `≈ ${hmin(estMins(u, n, tot).m)}`;
function dedupeEv() {
  const seen = new Set(),
    E = S.events || [],
    F = E.filter((e) => {
      const k = [
        String(e.title || "").toLowerCase(),
        e.start,
        e.end,
        e.rep,
        (e.days || []).slice().sort().join(),
        e.date || "",
        e.to || "",
      ].join("|");
      if (seen.has(k)) return false;
      seen.add(k);
      return true;
    });
  if (F.length !== E.length) S.events = F;
}
const evShort = (e) =>
  e.who === "kid"
    ? `${S.child || "Child"} ${e.kind === "rest" ? "rests" : "goes"}`
    : e.who === "both"
      ? "Together"
      : "You";
const evAsk = (e) => ["class", "online", "outing"].includes(e.kind) || /tuition|class|coaching|lesson/i.test(e.title);
function evGate(it, date) {
  const e = it.ev;
  if (!e || it.done) return false;
  if (date > today || (date === today && !it.anytime && nowMin() < it.at)) {
    openSheet({ mode: "evpre", date, id: e.id });
    return true;
  }
  if (evAsk(e)) {
    ui.evf = {};
    openSheet({ mode: "evdone", date, id: e.id });
    return true;
  }
  return false;
}
const evFind = (id) => [...(S.events || []), ...(S.cal?.ev || [])].find((e) => e.id === id);
function evpreView() {
  const { date, id } = ui.sheet,
    e = evFind(id);
  setSheetTitle(e ? e.title : "Plan");
  if (!e) return "";
  const day = date === today ? "today" : fmt(date);
  return `<div class="exdone">${kidBlob("mascot")}<h2 class="heading">${esc(e.title)}</h2><p>${e.start ? `Starts at <b>${clock(toMins(e.start))}</b> ${esc(day)}.` : ""} You can mark it done once it has started.</p><div class="col" style="width:100%"><button class="btn line" data-act="evcancel" data-id="${esc(id)}" data-date="${date}">Cancel it for ${esc(day)}</button><button class="btn" data-act="texit">Keep it</button></div><p class="xs muted">Cancelling frees the time for lessons that day. You can undo it.</p></div>`;
}
const MOODS = [
  ["great", "Went well"],
  ["ok", "Okay"],
  ["hard", "Was hard"],
];
function evdoneView() {
  const { date, id } = ui.sheet,
    e = evFind(id),
    F = ui.evf || (ui.evf = {});
  setSheetTitle(e ? e.title : "Check-in");
  if (!e) return "";
  const kid = esc(S.child || "your child");
  return `<p class="sm muted">${esc(fmt(date))}${e.start ? " · " + clock(toMins(e.start)) + (e.end ? "–" + clock(toMins(e.end)) : "") : ""}. A few quick questions so DeepKids knows what happened. Skip any.</p>
  <div class="chat"><div class="bub cl">Did ${kid} go?</div><div class="row tight"><button class="chip" aria-pressed="${F.went !== false}" data-act="evf" data-k="went" data-v="1">Yes, went</button><button class="chip" aria-pressed="${F.went === false}" data-act="evf" data-k="went" data-v="0">Missed it</button></div>
  ${
    F.went === false
      ? `<div class="bub cl">What happened?</div><div class="qa"><input class="inp" id="evf-note" placeholder="Unwell, teacher on leave, holiday…" value="${esc(F.note || "")}"></div>`
      : `<div class="bub cl">What did they cover?</div><div class="qa"><textarea class="inp" id="evf-covered" rows="2" placeholder="e.g. Plants: parts of a flower, did a worksheet">${esc(F.covered || "")}</textarea></div>
  <div class="bub cl">How did it go?</div><div class="row tight">${MOODS.map(([k, l]) => `<button class="chip" aria-pressed="${F.mood === k}" data-act="evf" data-k="mood" data-v="${k}">${l}</button>`).join("")}</div>
  <div class="bub cl">Any homework?</div><div class="qa"><input class="inp" id="evf-hw" placeholder="Leave empty if none" value="${esc(F.hw || "")}"></div>
  <div class="bub cl">Anything the teacher said, or to follow up?</div><div class="qa"><input class="inp" id="evf-note" placeholder="Optional" value="${esc(F.note || "")}"></div>`
  }</div>
  <div class="row" style="margin-top:10px"><button class="btn green" data-act="evsave">Save</button><button class="link sm" data-act="evsave" data-quick="1">Just mark it done</button></div>`;
}
function evSave(quick) {
  const { date, id } = ui.sheet,
    e = evFind(id),
    F = ui.evf || {},
    v = (k) => (document.getElementById("evf-" + k)?.value || "").trim();
  if (!e) return;
  const rec = quick
    ? { went: true, at: Date.now() }
    : {
        went: F.went !== false,
        covered: v("covered"),
        mood: F.mood || "",
        hw: v("hw"),
        note: v("note"),
        at: Date.now(),
      };
  S.evlog = { ...(S.evlog || {}), [date + "|" + id]: rec };
  S.tl[date + "|e-" + id] = rec.went ? Date.now() : "missed";
  if (rec.hw)
    S.todos = [
      ...(S.todos || []),
      {
        id: newId(),
        title: `${e.title} homework: ${rec.hw}`.slice(0, 120),
        who: "kid",
        date: addDays(date, 1),
        note: "From " + fmt(date),
        done: false,
      },
    ];
  ui.evf = null;
  sfx(rec.went ? "ok" : "flip");
  toast(rec.went ? (rec.hw ? "Saved · homework added for tomorrow" : "Saved") : "Marked as missed");
  if (!rec.went || quick) goBack();
  commit();
  // a class or outing is learning too: it counts in hours and skills, linked to the topics it teaches
  if (rec.went)
    lifeRecord(
      {
        kind: e.kind === "outing" ? "went" : "class",
        title: e.title,
        text: [rec.covered, rec.note].filter(Boolean).join(". "),
        date,
        mins: e.start && e.end ? Math.max(15, toMins(e.end) - toMins(e.start)) : 60,
        ev: id,
      },
      quick,
    );
}
function cancelNote(d) {
  const C = [...(S.events || []), ...(S.cal?.ev || [])].filter((e) => S.evoff?.[d + "|" + e.id]);
  return C.length
    ? `<p class="xs muted" style="margin:6px 0 0">Cancelled ${d === today ? "today" : "this day"}: ${C.map((e) => `${esc(e.title)} <button class="link xs" data-act="evundo" data-id="${esc(e.id)}" data-date="${d}">Undo</button>`).join(" · ")}</p>`
    : "";
}
function evLogLine(x) {
  const r = x.r;
  return `<li>${esc(x.title)}: ${r.went ? `${r.covered ? esc(r.covered) : "went"}${r.mood ? ` <span class="xs muted">(${esc(MOODS.find((m) => m[0] === r.mood)?.[1] || "")})</span>` : ""}${r.hw ? ` · homework: ${esc(r.hw)}` : ""}${r.note ? ` · ${esc(r.note)}` : ""}` : `missed${r.note ? " (" + esc(r.note) + ")" : ""}`}</li>`;
}
const DAYS3 = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const dayList = (a) => {
  const o = [1, 2, 3, 4, 5, 6, 0].filter((x) => (a || []).includes(x)),
    j = o.join();
  return j === "1,2,3,4,5,6,0"
    ? "Every day"
    : j === "1,2,3,4,5"
      ? "Mon–Fri"
      : j === "1,2,3,4,5,6"
        ? "Mon–Sat"
        : j === "6,0"
          ? "Weekends"
          : o.map((x) => DAYS3[x]).join(", ");
};
const EVK = {
  off: "No lessons",
  class: "Class",
  online: "Online class",
  outing: "Outing",
  rest: "Rest",
  meal: "Meal",
  other: "",
};
function evSub(e) {
  const who =
    e.who === "kid"
      ? (e.kind === "rest" ? `${S.child || "Child"} rests` : `${S.child || "Child"} goes`) + " · you're free"
      : e.who === "both"
        ? "Together"
        : "";
  return [EVK[e.kind] ?? "", e.rep === "weekly" ? whenSay(e) : "", who].filter(Boolean).join(" · ");
}
function evLine(e) {
  return `${whenSay(e)}${e.start ? ` · ${clock(toMins(e.start))}${e.end ? "–" + clock(toMins(e.end)) : ""}` : e.to || e.kind === "off" ? " · all day" : " · time not set"}`;
}
function routinesText() {
  return (
    (S.events || [])
      .map(
        (e) =>
          `- id ${e.id}: "${e.title}" (${e.kind}, ${e.who}) ${e.rep === "weekly" ? "every " + dayList(e.days) + (e.until ? " until " + e.until : "") : "on " + e.date + (e.to ? " to " + e.to : "")} ${e.start || "?"}–${e.end || "?"}`,
      )
      .join("\n") || "(none yet)"
  );
}
/* old bad sorts saved repeating things as to-dos: turn them into timed routines */
/* earlier sorting marked some tuition and classes as the parent's: they are the child's */
function fixWho() {
  if (S.fixW1) return;
  S.fixW1 = 1;
  (S.events || []).forEach((e) => {
    if (e.who === "you" && /tuition|coaching|class|lesson|exam/i.test(e.title) && !/\bmy\b/i.test(e.title))
      e.who = "kid";
  });
}
function fixRoutines() {
  if (S.fixR1 || !S.todos?.length) return;
  S.fixR1 = 1;
  const E = [...(S.events || [])],
    rep = /every ?day|daily|weekdays?|every (mon|tue|wed|thu|fri|sat|sun)/i;
  S.todos = S.todos.filter((td) => {
    const txt = td.title + " " + (td.note || "");
    if (!rep.test(txt)) return true;
    if (E.some((e) => e.title.toLowerCase() === td.title.toLowerCase())) return false;
    const m = /after (?:returning from |coming from |coming back from )?(.+?)(?:,|$| every| daily)/i.exec(txt),
      ref =
        m &&
        E.find(
          (e) =>
            txt.toLowerCase().includes(e.title.toLowerCase()) ||
            e.title.toLowerCase().includes(m[1].trim().toLowerCase()),
        ),
      hrs = +(/(\d+(?:\.\d+)?) ?(?:hour|hr)/i.exec(txt) || [])[1] || 1;
    if (ref && ref.end) {
      if (E.some((e) => e.start === ref.end && (e.days || []).join() === (ref.days || []).join() && e.kind !== "class"))
        return false;
      E.push({
        id: newId(),
        title: td.title.replace(/ for \d+ hours?/i, ""),
        kind: /rest|nap|sleep/i.test(txt) ? "rest" : "other",
        who: td.who || "kid",
        start: ref.end,
        end: clock24(toMins(ref.end) + hrs * 60),
        rep: ref.rep,
        date: ref.date,
        days: [...(ref.days || [])],
        from: today,
        note: "",
      });
      return false;
    }
    return true;
  });
  S.events = E;
}
/* safety net: whatever Claude returns, anything with a time or a repeat lands on the calendar */
function whenOf(txt) {
  const t = " " + String(txt || "").toLowerCase() + " ",
    T = [];
  t.replace(/(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm|a\.m\.|p\.m\.)?/g, (m, h, mm, ap, off) => {
    if (+h > 23) return m;
    const prev = t.slice(Math.max(0, off - 8), off),
      next = t.slice(off + m.length, off + m.length + 8);
    if (!ap && !mm && !/(at|from|to|till|until|-|–)\s*$/.test(prev) && !/^\s*(to|-|–|till)\s*\d/.test(next)) return m;
    let H = +h;
    if (ap) {
      const p = ap[0] === "p";
      if (p && H < 12) H += 12;
      if (!p && H === 12) H = 0;
    }
    T.push([H, +(mm || 0), !!ap]);
    return m;
  });
  if (T.length === 2 && !T[0][2] && T[1][2] && T[1][0] >= 12 && T[0][0] < 12 && T[0][0] + 12 <= T[1][0]) T[0][0] += 12;
  const f = (x) => String(x[0]).padStart(2, "0") + ":" + String(x[1]).padStart(2, "0"),
    W = { one: 1, an: 1, a: 1, two: 2, three: 3, half: 0.5 },
    hx = /(\d+(?:\.\d+)?|one|two|three|an|a|half)\s*(?:hours?|hrs?)/.exec(t),
    dur = /half an hour/.test(t) ? 30 : hx ? (W[hx[1]] ?? +hx[1]) * 60 : +(/(\d+)\s*min/.exec(t) || [])[1] || 0;
  return { start: T[0] ? f(T[0]) : null, end: T[1] ? f(T[1]) : null, dur };
}
const RESTW = /\b(nap|naps|napping|sleep|sleeps|sleeping|rest|rests|resting)\b/i;
function fixItem(x) {
  if (["have", "update", "cancel", "move", "off", "stop"].includes(x.type) || x.to) return x;
  const txt = [x.title, x.note].join(" "),
    w = whenOf(txt),
    days = x.date ? null : recurring(txt);
  if (RESTW.test(txt) && ["todo", "note", "chore", "reminder"].includes(x.type)) x.type = "rest";
  if (!x.days?.length && days) x.days = days;
  if (!x.start && w.start) {
    x.start = w.start;
    if (!x.end && w.end) x.end = w.end;
  }
  if (!x.start) {
    const m =
        /after\s+(?:returning from |coming (?:back )?from |coming home from )?(?:the |her |his )?(.+?)(?:[,.;]|$| every| daily| on )/i.exec(
          txt,
        ),
      E = S.events || [],
      ref =
        m &&
        (E.find((e) => m[1].toLowerCase().includes(e.title.toLowerCase())) ||
          E.find((e) => e.title.toLowerCase().includes(m[1].trim().toLowerCase().split(" ")[0])));
    if (ref?.end) {
      x.start = ref.end;
      if (ref.rep === "weekly") x.days = [...ref.days];
      else if (ref.date) x.date = ref.date;
    }
  }
  if (x.start && !x.end && w.dur) x.end = clock24(toMins(x.start) + w.dur);
  if ((x.type === "todo" && x.days?.length && x.start) || (x.type === "note" && x.start))
    x.type = RESTW.test(txt) ? "rest" : "other";
  return x;
}
const GOOGLE_CAL = "Google Calendar";
let MCP = null,
  MCPT = false;
async function mcpH() {
  if (!MCPT) {
    MCPT = true;
    try {
      MCP = (await window.claude?.use?.("mcp")) || null;
    } catch (e) {
      MCP = null;
    }
  }
  return MCP;
}
function findArr(x, d = 0) {
  if (x == null || d > 5) return null;
  if (typeof x === "string") {
    try {
      return findArr(JSON.parse(x), d + 1);
    } catch (e) {
      return null;
    }
  }
  if (Array.isArray(x)) {
    if (x.some((o) => o && typeof o === "object" && (o.start || o.summary || o.start_time || o.startTime))) return x;
    for (const y of x) {
      const r = findArr(y, d + 1);
      if (r) return r;
    }
    return null;
  }
  if (typeof x === "object") {
    for (const k of ["events", "items", "data", "results", "result"])
      if (x[k] != null) {
        const r = findArr(x[k], d + 1);
        if (r) return r;
      }
    for (const v of Object.values(x)) {
      const r = findArr(v, d + 1);
      if (r) return r;
    }
  }
  return null;
}
function calArr(x, d = 0) {
  if (x == null || d > 5) return [];
  if (typeof x === "string") {
    try {
      return calArr(JSON.parse(x), d + 1);
    } catch (e) {
      return [];
    }
  }
  if (Array.isArray(x)) return x.filter((o) => o && typeof o === "object" && o.id && (o.summary || o.name || o.title));
  if (typeof x === "object") {
    for (const v of Object.values(x)) {
      const r = calArr(v, d + 1);
      if (r.length) return r;
    }
  }
  return [];
}
const tOf = (v) => (typeof v === "string" ? v : v?.dateTime || v?.date_time || v?.date || null);
function gcMap(o) {
  const s = tOf(o.start || o.start_time || o.startTime),
    e = tOf(o.end || o.end_time || o.endTime);
  if (!s || o.status === "cancelled") return null;
  const allDay = /^\d{4}-\d{2}-\d{2}$/.test(s),
    sd = allDay ? parse(s) : new Date(s);
  if (isNaN(sd)) return null;
  const ed = e ? (allDay ? parse(e) : new Date(e)) : null,
    hh = (d) => String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0");
  return {
    id:
      "g" +
      String(o.id || o.eventId || s + (o.summary || ""))
        .replace(/[^\w-]/g, "")
        .slice(-40),
    title: String(o.summary || o.title || o.name || "Busy").slice(0, 80),
    date: iso(sd),
    to: allDay && ed > sd ? addDays(iso(ed), -1) : null, // Google ends an all-day event on the day after
    start: allDay ? null : hh(sd),
    end: allDay || !ed || isNaN(ed) ? null : hh(ed),
    who: "you",
    kind: "other",
    note: "Google Calendar",
    src: "gcal",
    allDay,
  };
}
// the next 60 days, as Google wants them
const gcSpan = () => [new Date(parse(today)).toISOString(), new Date(parse(addDays(today, 60))).toISOString()];
async function gcInput(cal) {
  let props = {};
  try {
    const d = await MCP.describeTool(GOOGLE_CAL, "list_events");
    props = d?.inputSchema?.properties || {};
  } catch (e) {}
  const K = Object.keys(props),
    used = new Set(),
    pick = (re) => {
      const k = K.find((k) => !used.has(k) && re.test(k));
      if (k) used.add(k);
      return k;
    },
    inp = {};
  const cid = pick(/^calendar_?id$|^calendar$/i) || pick(/calendar/i);
  if (cid && cal) inp[cid] = cal;
  const a = pick(/^time_?min$/i) || pick(/^(start|from|after)|min_?time|start_?time/i) || "timeMin",
    b = pick(/^time_?max$/i) || pick(/^(end|to|until|before)|max_?time|end_?time/i) || "timeMax";
  [inp[a], inp[b]] = gcSpan();
  const mx = pick(/max|limit|page_?size/i);
  if (mx) inp[mx] = 250;
  const se = pick(/single|expand/i);
  if (se && props[se]?.type === "boolean") inp[se] = true;
  const ob = pick(/order/i);
  if (ob && se) inp[ob] = "startTime";
  return inp;
}
async function gcSync(manual) {
  if (!ACC) return;
  // on the website the gcal function reads the calendar with the key kept when the family allowed it; in claude.ai the connector does
  const web = window.DK_PLATFORM?.name === "web",
    m = web ? null : await mcpH();
  if (!web && !m) {
    S.cal = { ...(S.cal || {}), err: "nomcp" };
    if (manual) render();
    return;
  }
  ui.gcBusy = true;
  if (manual) render();
  try {
    if (web) {
      const [timeMin, timeMax] = gcSpan(),
        r = await window.DK_PLATFORM.gcal({ action: "sync", cals: S.cal?.cals, timeMin, timeMax }),
        seen = new Set(),
        all = r.events
          .map(gcMap)
          .filter((e) => e && !seen.has(e.id) && seen.add(e.id))
          .sort((a, b) => (a.date < b.date ? -1 : 1))
          .slice(0, 400);
      S.cal = { ...(S.cal || {}), list: r.list, cals: r.cals, on: true, ev: all, at: Date.now(), err: "" };
      if (manual) {
        sfx("ok");
        toast(
          all.length
            ? `${all.length} events from Google Calendar`
            : "Connected. Nothing on your calendar in the next 60 days.",
        );
      }
      commit();
      return;
    }
    if (!S.cal?.list) {
      try {
        const r = await m.callTool(GOOGLE_CAL, "list_calendars", {});
        const L = calArr(r.payload).map((c) => ({
          id: String(c.id),
          name: String(c.summary || c.name || c.title).slice(0, 60),
          primary: !!c.primary,
        }));
        S.cal = { ...(S.cal || {}), list: L, cals: S.cal?.cals || L.filter((c) => c.primary).map((c) => c.id) };
      } catch (e) {
        if (
          [
            "server_not_connected",
            "needs_reauth",
            "not_in_manifest",
            "approval_required",
            "consent_required",
            "blocked_by_policy",
            "selection_required",
          ].includes(e?.code)
        )
          throw e;
      }
    }
    const cals = S.cal?.cals?.length ? S.cal.cals : [null];
    let all = [];
    for (const c of cals) {
      const r = await m.callTool(GOOGLE_CAL, "list_events", await gcInput(c), { cache: false });
      all = all.concat((findArr(r.payload) || []).map(gcMap).filter(Boolean));
    }
    const seen = new Set();
    all = all
      .filter((e) => !seen.has(e.id) && seen.add(e.id))
      .sort((a, b) => (a.date < b.date ? -1 : 1))
      .slice(0, 400);
    S.cal = { ...(S.cal || {}), on: true, ev: all, at: Date.now(), err: "" };
    if (manual) {
      sfx("ok");
      toast(
        all.length
          ? `${all.length} events from Google Calendar`
          : "Connected. Nothing on your calendar in the next 60 days.",
      );
    }
    commit();
  } catch (e) {
    // a family that took the access away in Google goes back to the Connect button
    S.cal = {
      ...(S.cal || {}),
      on: web && e?.code === "needs_reauth" ? false : S.cal?.on,
      err: e?.code || "upstream_error",
    };
    if (manual) render();
  } finally {
    ui.gcBusy = false;
    if (manual) render();
  }
}
// "Add to Google Calendar" on a class, outing or reminder, once the calendar is linked on the website; a weekly one repeats there too
const gcAddBtn = (e) =>
  window.DK_PLATFORM?.name !== "web" || !S.cal?.on || !e.start || e.gap || e.nth || e.until
    ? ""
    : e.gcal
      ? `<span class="xs muted">✓ In Google Calendar</span>`
      : `<button class="link sm" data-act="evgcal" data-id="${e.id}" ${ui.gcBusy ? "disabled" : ""}>Add to Google Calendar</button>`;
async function gcAdd(e) {
  if (!e || ui.gcBusy) return;
  const first =
    e.rep === "weekly"
      ? [0, 1, 2, 3, 4, 5, 6].map((i) => addDays(today, i)).find((d) => (e.days || []).includes(parse(d).getDay()))
      : e.date;
  ui.gcBusy = true;
  render();
  try {
    await window.DK_PLATFORM.gcal({
      action: "add",
      title: e.title.replace(/^⏰ /, ""),
      date: first || today,
      start: e.start,
      end: e.end || clock24(toMins(e.start) + 60),
      days: e.rep === "weekly" ? e.days : [],
      tz: Intl.DateTimeFormat().resolvedOptions().timeZone,
    });
    e.gcal = true;
    sfx("ok");
    toast("Added to Google Calendar");
    commit();
  } catch (x) {
    if (x?.code === "needs_reauth") S.cal = { on: false, err: "needs_reauth" };
    toast(x?.code === "needs_reauth" ? "Connect Google Calendar again to allow adding" : "Couldn't add it. Try again.");
  } finally {
    ui.gcBusy = false;
    render();
  }
}
const GCERR = {
  nomcp: "Live calendars work when DeepKids is open in claude.ai.",
  server_not_connected: "Add Google Calendar in claude.ai Settings → Connectors, then tap Connect again.",
  selection_required:
    "Pick which Google Calendar account to use in the prompt claude.ai shows, then tap Connect again.",
  needs_reauth: "Google Calendar needs connecting again. Tap Connect Google Calendar.",
  not_in_manifest: "DeepKids needs your OK to read your calendar. Tap Connect and choose Allow.",
  approval_required: "DeepKids needs your OK to read your calendar. Tap Connect and choose Allow.",
  consent_required: "DeepKids needs your OK to read your calendar. Tap Connect and choose Allow.",
  blocked_by_policy: "Your organisation doesn't allow calendar access here.",
  server_unavailable: "Google Calendar didn't answer. Try again in a minute.",
  tool_error: "Google Calendar couldn't send the events. Try Refresh.",
};
const lessonMins = (s) => hpdOf(s) * 60;
function parseICS(txt) {
  const lines = txt.replace(/\r?\n[ \t]/g, "").split(/\r?\n/),
    ev = [];
  let cur = null;
  for (const l of lines) {
    if (l === "BEGIN:VEVENT") cur = {};
    else if (l === "END:VEVENT") {
      if (cur) ev.push(cur);
      cur = null;
    } else if (cur) {
      const i = l.indexOf(":");
      if (i < 0) continue;
      cur[l.slice(0, i).split(";")[0]] = l.slice(i + 1);
    }
  }
  const P = (v) => {
    const m = (v || "").match(/^(\d{4})(\d{2})(\d{2})(?:T(\d{2})(\d{2})(\d{2})?(Z)?)?/);
    if (!m) return null;
    return {
      d: m[4]
        ? m[7]
          ? new Date(Date.UTC(+m[1], m[2] - 1, +m[3], +m[4], +m[5]))
          : new Date(+m[1], m[2] - 1, +m[3], +m[4], +m[5])
        : new Date(+m[1], m[2] - 1, +m[3]),
      allDay: !m[4],
    };
  };
  const BY = { SU: 0, MO: 1, TU: 2, WE: 3, TH: 4, FR: 5, SA: 6 },
    lim = addDays(today, 90),
    hh = (d) => String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0"),
    out = [];
  ev.forEach((e) => {
    const s = P(e.DTSTART),
      en = P(e.DTEND);
    if (!s) return;
    const rr = e.RRULE || "",
      nth = [...rr.matchAll(/(-1|[1-5])(?:SU|MO|TU|WE|TH|FR|SA)/g)].map((x) => +x[1]),
      weekly = /FREQ=(WEEKLY|DAILY)/.test(rr) || (/FREQ=MONTHLY/.test(rr) && nth.length > 0),
      until = (rr.match(/UNTIL=(\d{8})/) || [])[1],
      last = en?.allDay && addDays(iso(en.d), -1), // an all-day event ends the day before the date in the file
      ds = iso(s.d);
    if (!weekly && ((last || ds) < today || ds > lim)) return;
    if (weekly && until && until < today.replace(/-/g, "")) return;
    let days = null;
    if (weekly) {
      days = /DAILY/.test(rr)
        ? [0, 1, 2, 3, 4, 5, 6]
        : ((rr.match(/BYDAY=([A-Z0-9,+-]+)/) || [])[1] || "")
            .split(",")
            .map((x) => BY[x.replace(/[^A-Z]/g, "")])
            .filter((x) => x !== undefined);
      if (!days.length) days = [s.d.getDay()];
    }
    const title = (e.SUMMARY || "Calendar event")
      .replace(/\\,/g, ",")
      .replace(/\\n/g, " ")
      .replace(/\\;/g, ";")
      .slice(0, 80);
    out.push({
      type: "calendar",
      title,
      who: "you",
      date: weekly ? null : ds,
      to: !weekly && last > ds ? last : null,
      days,
      ...(weekly && {
        from: ds,
        until: until ? until.replace(/(....)(..)(..)/, "$1-$2-$3") : null,
        gap: +(rr.match(/INTERVAL=(\d+)/) || [])[1] || 1,
        nth: nth.length ? nth : null,
      }),
      start: s.allDay ? null : hh(s.d),
      end: en && !en.allDay ? hh(en.d) : null,
      note: "From your calendar",
      keep: true,
    });
  });
  return out.slice(0, 80);
}
function calendarCard() {
  const C = S.cal || {},
    busy = ui.gcBusy,
    err = C.err
      ? `<p class="sm err">${esc(GCERR[C.err] || "Couldn't read your calendar (" + C.err + "). Try Refresh.")}</p>`
      : "";
  const ics = `<details class="mt6"><summary class="link sm pointer">Use Apple or Outlook? Import a file instead</summary><p class="xs muted">Export an .ics file and pick it here. You choose what to keep. A file doesn't update by itself.</p><label class="btn soft sm pointer self-start">${icon("plus")}Choose an .ics file<input type="file" id="icsFile" accept=".ics,text/calendar" hidden></label></details>`;
  if (C.on) {
    const n = (C.ev || []).filter((e) => e.date >= today).length,
      L = C.list || [];
    return `<section class="card"><div class="row nowrap">${blob("var(--sky)", 14, "happy", "", 'width="46" height="46"')}<div><h3 class="heading">Google Calendar is linked</h3><p class="xs muted">${n} event${n === 1 ? "" : "s"} in the next 60 days${C.at ? " · updated " + new Date(C.at).toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" }) : ""}. It refreshes by itself while DeepKids is open, and the day plan works around it.</p></div></div>
    ${L.length > 1 ? `<div class="col tight"><span class="xs muted">Calendars to show</span><div class="row">${L.map((c) => `<button class="chip" aria-pressed="${(C.cals || []).includes(c.id)}" data-act="gccal" data-id="${esc(c.id)}">${esc(c.name)}</button>`).join("")}</div></div>` : ""}
    ${err}<div class="row"><button class="btn soft sm" data-act="gcsync" ${busy ? "disabled" : ""}>${busy ? "Refreshing…" : "Refresh now"}</button><button class="link sm" data-act="gcoff">Unlink</button></div>${ics}</section>`;
  }
  return `<section class="card"><div class="row nowrap">${blob("var(--sky)", 14, "happy", "", 'width="46" height="46"')}<div><h3 class="heading">Link your calendar</h3><p class="xs muted">Classes, tuitions, outings and busy times flow in by themselves and stay up to date. DeepKids reads your calendar and only adds something when you tell it to.</p></div></div>
    <button class="btn accent sm self-start" data-act="gcsync" ${busy ? "disabled" : ""}>${busy ? "Connecting…" : "Connect Google Calendar"}</button>${err}<p class="xs muted">${window.DK_PLATFORM?.name === "web" ? "Google asks once to let DeepKids read your calendar. After that it stays linked." : "First time: claude.ai asks you to add Google Calendar under Settings → Connectors and to allow DeepKids to read it."}</p>${ics}</section>`;
}
const PREP_KW = [
  "magnifying glass",
  "magnifier",
  "magnet",
  "kitchen scale",
  "measuring tape",
  "ruler",
  "stopwatch",
  "thermometer",
  "Betadine",
  "food colour",
  "balloons",
  "straws",
  "clay",
  "seeds",
  "glitter",
  "lattu",
  "phone sound meter",
];
function preppedTasks() {
  return Object.keys(S.prep || {})
    .filter((id) => S.prep[id])
    .map((id) => {
      const p = id.split("|"),
        i = +p[p.length - 1],
        n = +p[p.length - 2],
        u = unitBy(p.slice(1, -2).join("|"));
      if (!u) return "";
      const x = prepFor(u, n, sessionsFor(u))[i];
      return x ? x.task : "";
    })
    .filter(Boolean);
}
// where in the house a thing is usually found, so one round of the house gets everything for the day
const PLACES = [
  ["buy", "To buy", null],
  [
    "kitchen",
    "From the kitchen",
    /\b(spoons?|plates?|tumblers?|glass|glasses|cups?|bowls?|steel|vessels?|pans?|pots?|jugs?|bottles?|lids?|rice|dal|lentils?|chana|rajma|atta|flour|salt|sugar|jaggery|oil|ghee|milk|curd|buttermilk|tea|lemons?|vinegar|tomato(es)?|onions?|potato(es)?|bananas?|apples?|mangoes|mango|fruits?|vegetables?|idli|roti|chapati|bread|biscuits?|eggs?|water|ice|freezer|fridge|kitchen|masala|turmeric|spices?|foil|tissue|knife|tongs|sieve|strainer|funnel)\b/i,
  ],
  [
    "craft",
    "Paper, pens and craft",
    /\b(paper|pencils?|pens?|crayons?|colou?rs?|chart|markers?|scissors|glue|tape|rulers?|notebooks?|diary|cards?|cardboard|string|thread|rubber bands?|clips?|clay|chalk|stickers?|envelopes?|sheets?|board)\b/i,
  ],
  [
    "outside",
    "From outside",
    /\b(leaf|leaves|soil|mud|sand|stones?|pebbles?|flowers?|plants?|seeds?|twigs?|sticks?|feathers?|grass|trees?|garden|balcony|terrace|window|outdoors?|outside|shells?|bark)\b/i,
  ],
  ["wash", "Bathroom and washing", /\b(buckets?|towels?|soap|basin|mugs?|bath|sponges?|cloth|detergent|brush)\b/i],
  ["other", "Around the house", null],
];
const placeOf = (name, buy) => (buy ? "buy" : (PLACES.find(([, , re]) => re?.test(name)) || PLACES.at(-1))[0]);
// a thing's name as the parent reads it: no "Gather:", and a quantity of one left out
const prepName = (task) =>
  task
    .replace(/^(Gather|Get):? /, "")
    .replace(/ \(1\)$/, "")
    .replace(/ \((\d+)\)$/, " ×$1");
// a long item says what it is first; the rest (which ones, how many) goes under it
const prepSplit = (name) => {
  const at = [": ", " such as ", " (", ", "]
    .map((m) => [name.indexOf(m, 8), m.length])
    .filter(([i]) => i > 0)
    .sort((x, y) => x[0] - y[0])[0];
  return at && name.length > 40
    ? [name.slice(0, at[0]), name.slice(at[0] + (name[at[0]] === " " ? 1 : at[1])).replace(/^such as /, "such as ")]
    : [name, ""];
};
// what and for which lesson, in a couple of words: "Science · Mirror teeth"
const prepFor2 = (p) => {
  const t = (String(p.where || "").match(/“(.+)”/)?.[1] || p.x.u.title).split(/[:—–(]/)[0].trim();
  return `${SUBJ[p.x.subj]} · ${t.length <= 34 ? t : t.split(/\s+/).slice(0, 5).join(" ") + "…"}`;
};
// a lesson's brief for the day, from what the lesson holds: how to start, what today holds, what the child will be able to do
const PREPBRIEF = {};
async function prepBriefHtml(u, n, tot) {
  const steps = daySteps(u, n, tot),
    line = (k, v) => (v ? `<p class="sm"><b>${k}</b> ${esc(v)}</p>` : "");
  let ask = "",
    can = "";
  if (u.board === "unit") {
    try {
      const d = await fxLoad(u.c.unit);
      ask = d.intro?.hook || d.warmup?.[0]?.q || "";
      can = (d.outcomes?.[0] || "").replace(/^By the end,? /i, "").replace(/^I can /i, ""); // written as "I can ...": said of the child
    } catch (e) {}
  } else ask = u.c?.x?.guide || "";
  const today = steps
    .slice(0, 4)
    .map(
      (x) =>
        `${x.label || ""}${x.title && x.title !== x.label ? ": " + String(x.title).split(/[:—–]/)[0].trim() : ""}${x.mins ? " (" + Math.round(x.mins * 60) + " min)" : ""}`,
    )
    .join(" · ");
  return `<section class="card ${subjClass(u.subj)} snug"><div class="row tight"><span class="dotc"></span><span class="eyebrow">${esc(SUBJ[u.subj])} · ${lessonPos(u, n, tot)}</span></div><b class="heading">${esc(chT(u))}</b>
    ${line("Start by asking:", ask)}${line("Today:", today)}${line("By the end, your child can:", can)}</section>`;
}
function prepFillBriefs() {
  document.querySelectorAll(".prepbrief:not([data-done])").forEach(async (el) => {
    const u = unitBy(el.dataset.k),
      key = el.dataset.k + "|" + el.dataset.n;
    if (!u) return;
    PREPBRIEF[key] = PREPBRIEF[key] || (await prepBriefHtml(u, +el.dataset.n, +el.dataset.t));
    if (el.isConnected) {
      el.innerHTML = PREPBRIEF[key];
      el.dataset.done = 1;
    }
  });
}
function prepView() {
  const { date, when } = ui.sheet,
    its = prepBlock(date, when),
    lessons = dayPlan(date).filter((i) => i.kind === "lesson" && !i.done);
  setSheetTitle((when === "am" ? "Morning prep" : "Prep for tomorrow") + " · " + fmt(date));
  const asks = when === "am" && date === today ? teachAsks() : "";
  if (!its.length && !lessons.length) return asks || `<p class="note">Nothing to prepare. Enjoy the calm.</p>`;
  // one line for each thing, however many lessons need it
  const G = new Map();
  its.forEach((p) => {
    const name = prepName(shopName(p.task)),
      key = shopKey(p.task.replace(/^(Gather|Get):? /, "")) || name.toLowerCase(),
      g = G.get(key) || { name, ids: [], got: true, uses: new Set(), url: p.url, buy: false };
    g.ids.push(p.id);
    g.got = g.got && prepGot(p);
    g.buy = g.buy || p.kind === "buy";
    g.uses.add(prepFor2(p) + (p.early ? ` (for ${fmt(p.x.date)})` : ""));
    G.set(key, g);
  });
  const list = [...G.values()].map((g) => ({
      ...g,
      place: placeOf(g.name, g.buy),
    })),
    dn = list.filter((g) => g.got).length,
    row = (g) =>
      `<div class="shoprow ${g.got ? "done" : ""}"><button class="ckb" data-act="shoptick" data-ids="${esc(g.ids.join("~"))}" aria-pressed="${g.got}" aria-label="${g.got ? "Got it" : "Mark as got"}: ${esc(g.name)}">${icon("check")}</button><div><b>${esc(prepSplit(g.name)[0])}</b>${prepSplit(g.name)[1] ? `<p class="xs">${esc(prepSplit(g.name)[1])}</p>` : ""}<p class="xs muted">${esc([...g.uses].slice(0, 2).join(", "))}${g.uses.size > 2 ? ` and ${g.uses.size - 2} more` : ""}</p></div>${g.buy ? `<a class="btn soft xs" href="${esc(g.url || AZ(g.name.replace(/\s*\(.*\)$/, "")))}" target="_blank" rel="noopener">🛒 Shop</a>` : ""}</div>`;
  const places = PLACES.map(([k, label]) => [label, list.filter((g) => g.place === k)]).filter(([, L]) => L.length);
  const briefs = lessons.map((l) => {
    const key = l.u.k + "|" + l.n;
    return `<div class="prepbrief" data-k="${esc(l.u.k)}" data-n="${l.n}" data-t="${l.tot}">${PREPBRIEF[key] || `<p class="xs muted">Getting the brief for ${esc(chT(l.u))}…</p>`}</div>`;
  });
  setTimeout(prepFillBriefs, 0);
  return (
    asks +
    (list.length
      ? `<section class="card r-you"><div class="sech"><h3>${dn} of ${list.length} gathered</h3><span class="xs muted">about ${prepMins(its)} min</span></div><div class="bar"><span style="width:${(dn / list.length) * 100}%"></span></div><p class="xs muted">Everything for ${when === "am" ? "today" : "tomorrow"} in one list, by where to find it. Tick as you collect.</p></section>` +
        places
          .map(
            ([label, L]) =>
              `<section class="card flush"><div class="sech"><h3 class="heading">${label}</h3><span class="pill">${L.length}</span></div>${L.map(row).join("")}</section>`,
          )
          .join("")
      : `<section class="card r-you"><p class="sm">Nothing to gather for ${when === "am" ? "today" : "tomorrow"}.</p></section>`) +
    (briefs.length
      ? `<section class="sec"><div class="sech"><h3>Know before you start</h3><span class="xs muted">${lessons.length} lesson${lessons.length > 1 ? "s" : ""}</span></div>${briefs.join("")}</section>`
      : "")
  );
}
// on the website AI is paid for with credits; elsewhere it can be switched on by hand for testing
const fxAIRow = () =>
  window.DK_PLATFORM
    ? `<div class="field"><label>AI features (chat, checking a photo of a worksheet)</label><p class="sm">${fxAIOn() ? `<b>${window.DK_PLATFORM.plus().credits}</b> AI credits left. Each AI answer uses one.` : "No AI credits yet. Lessons, plans and worksheets work without them."}</p><div class="row"><button class="btn soft sm" data-act="plus" data-r="chat">Top up AI credits</button><button class="btn line sm" data-act="billing">AI Tutor and where credits went</button></div></div>`
    : `<div class="field"><label>AI features (chat, checking a photo of a worksheet)</label><button class="chip" data-fxai="1">${fxAIOn() ? "🔓 Unlocked" : "🔒 Locked"}</button><p class="xs muted">For testing.</p></div>`;

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  gcsync(b, e, a, k) {
    // on the website, the first tap goes to Google to ask; coming back, the app syncs by itself (22-startup.js)
    if (window.DK_PLATFORM?.name !== "web" || S.cal?.on) return gcSync(true);
    window.DK_PLATFORM.gcalLink
      ? window.DK_PLATFORM.gcalLink()
      : toast("Sign in with Google first, then link your calendar.");
  },
  gcoff(b, e, a, k) {
    window.DK_PLATFORM?.gcal?.({ action: "unlink" }).catch(() => {});
    S.cal = { on: false };
    sfx("flip");
    toast("Calendar unlinked");
    commit();
  },
  gccal(b, e, a, k) {
    const c = S.cal || {},
      id = b.dataset.id,
      set = new Set(c.cals || []);
    set.has(id) ? set.delete(id) : set.add(id);
    S.cal = { ...c, cals: [...set] };
    gcSync(true);
  },
  told(b, e, a, k) {
    sfx("flip");
    ui.ted = "";
    if (tab === "week" && seg("week") === "cal" && !sheet.open) {
      render();
      document
        .querySelector('#main [data-act="ted"]')
        ?.closest("section")
        ?.scrollIntoView({ behavior: "smooth", block: "start" });
      return;
    }
    openSheet({ mode: "told" });
    render();
  },
  texit(b, e, a, k) {
    goBack();
  },
  evcancel(b, e, a, k) {
    const dk = b.dataset.date + "|" + b.dataset.id;
    S.evoff = { ...(S.evoff || {}), [dk]: Date.now() };
    sfx("flip");
    toast("Cancelled · undo it under the day's date");
    if (ui.sheet?.mode === "evpre") goBack();
    commit();
  },
  evundo(b, e, a, k) {
    const o = { ...(S.evoff || {}) };
    delete o[b.dataset.date + "|" + b.dataset.id];
    S.evoff = o;
    sfx("tap");
    toast("Put back on the plan");
    commit();
  },
  evf(b, e, a, k) {
    const F = (ui.evf = ui.evf || {});
    ["covered", "hw", "note"].forEach((k) => {
      const el = document.getElementById("evf-" + k);
      if (el) F[k] = el.value;
    });
    F[b.dataset.k] = b.dataset.k === "went" ? b.dataset.v === "1" : b.dataset.v;
    sfx("tap");
    render();
  },
  evsave(b, e, a, k) {
    evSave(!!b.dataset.quick);
  },
  nudgeoff(b, e, a, k) {
    S.nudgeOff = { ...(S.nudgeOff || {}), [today]: Date.now() + 2 * 36e5 };
    sfx("flip");
    toast("Okay. We'll check again later.");
    commit();
  },
  todo(b, e, a, k) {
    navPush();
    const dl = document.getElementById("sheet");
    if (dl?.open) {
      ui.sheet = null;
      dl.close();
    }
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "finish" };
    sfx("flip");
    render();
    scrollTo(0, 0);
  },
  joke(b, e, a, k) {
    ui.jokes[b.dataset.j] = !ui.jokes[b.dataset.j];
    sfx(ui.jokes[b.dataset.j] ? "ok" : "flip");
    if (ui.jokes[b.dataset.j]) warmProgress("joke");
    sheet.open ? renderSheet() : render();
  },
});
