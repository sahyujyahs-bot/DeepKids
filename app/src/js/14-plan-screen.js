/* Plan: Calendar (with the Planner), Lessons (Up next, To finish, Refresher), Shopping, Settings, and the work lists behind them */
/* Day times: a usual routine, changes for a weekday, and changes for one date */
const DTF = [
  ["wake", "You wake up at", "time"],
  ["prepAt", "Morning prep", "time"],
  ["start", "Lessons start", "time"],
  ["brk", "Break between", "sel", [0, 10, 15, 20, 30]],
  ["lunch", "Lunch at", "time"],
  ["lunchMin", "Lunch length", "sel", [20, 30, 45, 60, 90]],
  ["endAt", "Learning ends by", "time"],
  ["eveAt", "Evening prep", "time"],
];
// does the busiest day fit? Its study time (the lessons and the 15-minute warm-up) against the day, once lunch and a break after
// each subject are taken out. The refresher has no planned time, so it is not counted.
function dayFit() {
  const d = dayDefaults(),
    worst = [0, 1, 2, 3, 4, 5, 6]
      .map((w) => {
        const L = S.subjects.filter((s) => (daysOf(s) || []).includes(w)),
          lesson = L.reduce((a, s) => a + hpdOf(s) * 60, 0);
        return { w, n: L.length, need: lesson + 15 };
      })
      .sort((a, b) => b.need - a.need)[0];
  return { have: toMins(d.endAt) - toMins(d.start) - +d.lunchMin - (worst?.n || 0) * +d.brk, ...worst };
}
const hmTxt = (m) => (m >= 60 ? Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " min" : "") : m + " min");
function dayFitNote() {
  const f = dayFit();
  if (!f.n || f.need <= f.have) return "";
  return `<div class="needai"><span class="lk">⏰</span><div><b>The day is too short for this plan.</b><p class="sm">On ${DAYFULL[f.w]}s, ${f.n} subject${f.n > 1 ? "s" : ""} and the warm-up make ${hmTxt(f.need)} of study. Your day runs ${dayDefaults().start} to ${dayDefaults().endAt}; after lunch and breaks that leaves ${hmTxt(Math.max(0, f.have))}. Shorten the time for some subjects, spread them over more days, or end the day later.</p></div></div>`;
}
/* Your day (Parent settings). The week is split into groups of days that share their times; the groups are the tabs, and each
   day remembers its group (g), so two groups stay two tabs even when their times are the same. At
   the start all seven days are one group on the usual times. Edit one group: pick its days and set its times; the days
   left out become their own group on the usual times. Up to seven groups, one for each day. */
const WK = [1, 2, 3, 4, 5, 6, 0];
const dayWk = (wd) => ({ ...dayDefaults(), ...((S.dayW || {})[wd] || {}) });
function dayGroups() {
  const G = new Map();
  WK.forEach((d) => {
    const t = dayWk(d),
      k = t.g || 0,
      g = G.get(k) || { days: [], t };
    g.days.push(d);
    G.set(k, g);
  });
  return [...G.values()];
}
// "Mon–Fri", "Sat, Sun", "Mon, Wed–Fri"
function daysName(L) {
  const o = WK.filter((d) => L.includes(d)),
    runs = [];
  o.forEach((d) => {
    const r = runs[runs.length - 1];
    r && WK.indexOf(d) === WK.indexOf(r[r.length - 1]) + 1 ? r.push(d) : runs.push([d]);
  });
  return runs
    .map((r) => (r.length > 2 ? `${DAYN[r[0]]}–${DAYN[r[r.length - 1]]}` : r.map((d) => DAYN[d]).join(", ")))
    .join(", ");
}
function dayTimesCard() {
  const G = dayGroups(),
    ed = ui.dg,
    i = Math.min(ui.dgTab || 0, G.length - 1),
    g = G[i],
    days = ed ? ed.days : g.days,
    t = ed ? ed.t : g.t,
    alarm = ed ? ed.alarm : !!(S.alarm || {}).on,
    off = ed ? "" : " disabled",
    field = ([f, l, ty, opts]) =>
      `<div class="field"><label>${l}</label>${ty === "time" ? `<input class="inp" type="time" data-dg="${f}" value="${t[f]}"${off}>` : `<select class="inp" data-dg="${f}"${off}>${opts.map((x) => `<option value="${x}" ${+t[f] === x ? "selected" : ""}>${x} min</option>`).join("")}</select>`}</div>`;
  return `<div class="sech"><h3>Your day</h3>${ed ? `<button class="link sm" data-act="dgcancel">Cancel</button>` : `<button class="btn sm soft" data-act="dgedit">${icon("edit")}Edit</button>`}</div>
   ${G.length > 1 ? `<div class="row chips">${G.map((x, n) => `<button class="chip" aria-pressed="${n === i}" data-act="dgtab" data-i="${n}"${ed ? " disabled" : ""}>${daysName(x.days)}</button>`).join("")}</div>` : ""}
   <div class="dpick">${WK.map((d) => `<button aria-pressed="${days.includes(d)}" data-act="dgday" data-d="${d}"${ed ? "" : " disabled"}>${DAYN[d]}</button>`).join("")}</div>
   ${ed ? `<p class="xs muted">Pick the days this group covers. The days you leave out get their own group, on the usual times.</p>` : ""}
   <div class="fgrid dgrow">${DTF.map(field).join("")}</div>
   <label class="toggle" style="box-shadow:none;padding:0"><input type="checkbox" data-dgalarm ${alarm ? "checked" : ""}${off}><span><b class="subtitle">Wake-up alarm</b><br><span class="xs muted">Rings only while the app is open on this phone.</span></span></label>`;
}
// Save: this group takes the picked days and times; days it gave up start a group of their own on the usual times
function dgApply() {
  const { days, t, alarm, orig } = ui.dg,
    W = {};
  WK.forEach((d) => (W[d] = dayWk(d)));
  const mine = dayWk(orig[0]).g || 0,
    fresh = Math.max(0, ...WK.map((d) => dayWk(d).g || 0)) + 1;
  orig.filter((d) => !days.includes(d)).forEach((d) => (W[d] = { ...DEF_DAY, wake: "06:30", g: fresh }));
  days.forEach((d) => (W[d] = { ...t, g: mine }));
  S.dayW = W;
  const { wake, ...rest } = W[1];
  delete rest.g;
  S.day = rest;
  S.alarm = { ...(S.alarm || {}), on: alarm, time: wake };
  ui.dg = null;
  ui.dgTab = Math.max(
    0,
    dayGroups().findIndex((x) => x.days.includes(days[0])),
  );
}
/* add by hand: what kind, whose, when, and how it repeats */
const QREP = {
  once: ["Once", null],
  daily: ["Every day", [0, 1, 2, 3, 4, 5, 6]],
  wk: ["Weekdays", [1, 2, 3, 4, 5]],
  we: ["Weekends", [0, 6]],
  pick: ["Pick days", null],
};
/* Queued is a flag on top of an item's own state, so an item can be Not started + Queued or Started + Queued */
const isQ = (u, id) => {
  const w = weekSt()[u.k + "|" + id];
  return !!(w && (w.q || w.st === "planned"));
};
const stPills = (x) =>
  `<span class="pill ${x.st === "going" ? "learning" : ""}" style="font-size:var(--fs-small)">${x.st === "going" ? "Started" : "Not started"}</span>${x.q ? ` <span class="pill st-queued" style="font-size:var(--fs-small)">Queued</span>` : ""}`;
function unQueue(ty, key) {
  const W = weekSt(),
    w = W[key];
  if (w) {
    delete w.q;
    delete w.planned;
    if (w.st === "planned") delete w.st;
  }
  workQueue()[ty] = (workQueue()[ty] || []).filter((x) => x !== ty + ":" + key);
}
const qCtl = (ty, u, id, st) => {
  if (st === "done" || st === "skip") return "";
  const r = ty + ":" + u.k + "|" + id;
  return isQ(u, id)
    ? `<button class="link xs" data-act="qx" data-ty="${ty}" data-r="${esc(r)}">Take out of the queue</button>`
    : qPick(ty, u.subj, r, "+ Queue", "btn xs soft");
};
const qTag = (ty, u, id, st) => {
  if (st === "done" || st === "skip" || !isQ(u, id)) return "";
  const r = ty + ":" + u.k + "|" + id,
    n = wqList(ty).findIndex((x) => x.ref === r) + 1;
  return ` <span class="pill st-queued" style="font-size:var(--fs-small)">Queued${n ? " · no. " + n : ""}</span>`;
};
/* Every worksheet, experiment, activity, project and quiz has its own state, whatever state its lesson is in:
   none (not started) · queued · going (started) · done (finished) · skip (not doing) */
const ISTATE = {
  none: STATUS.none,
  queued: "Queued",
  going: STATUS.learning,
  done: STATUS.completed,
  skip: "Not doing",
};
function itemState(ty, u, id) {
  const W = weekSt(),
    w = W[u.k + "|" + id],
    st = w?.st === "planned" ? null : w?.st;
  if (st === "skip") return "skip";
  if (ty === "ws") {
    const P = u.c?.p,
      x = (P?.worksheets || []).find((z) => z.id === id),
      k2 = u.k + "#" + id;
    if (taskDone(k2, "ws") || st === "done") return "done";
    if ((x && wsCount(k2, x.sections).ans > 0) || st === "started") return "going";
    return "none";
  }
  if (ty === "qz") {
    const n = +id.slice(1),
      Q = quizQ(u, n),
      a = Object.keys(S.quiz?.[u.k + "|" + n] || {}).length;
    if ((Q.length && a >= Q.length) || st === "done") return "done";
    if (a > 0 || st === "started") return "going";
    return "none";
  }
  if (taskDone(u.k, id) || st === "done" || stepTicked(u, id)) return "done";
  if (st === "started") return "going";
  if (ty === "proj") {
    const R = refParts(u, id),
      dn = done(u.k);
    if (R.length && R[0] <= dn && rank[statusOf(u.k)] < 2) return "going";
  }
  return "none";
}
/* the state line shown on a worksheet or quiz wherever it appears */
function stateCtl(ty, u, id) {
  const s = itemState(ty, u, id),
    cls = { going: "started", done: "done", skip: "skip" }[s] || "",
    b = (to, l) =>
      `<button class="link xs" data-act="ist" data-ty="${ty}" data-k="${u.k}" data-id="${id}" data-to="${to}">${l}</button>`;
  return `<div class="wkctl ${cls}"><span class="xs"><b>${ISTATE[s]}${s === "done" ? " ✓" : ""}</b>${qTag(ty, u, id, s)}</span><div class="row" style="gap:8px;flex-wrap:wrap">${qCtl(ty, u, id, s)}${s === "none" && ui.qpick !== ty + ":" + u.k + "|" + id ? b("skip", "Not doing this") : s === "skip" ? b("none", "Undo") : s === "done" && ty === "ws" ? b("undo", "Undo finished") : ""}</div></div>`;
}
// a settings block that stays closed until it is opened: a card with a line on what is inside, and an arrow
// a fold stays as the family left it: opened, it stays open through every tap inside it (the page is drawn again each time)
const planFold = (title, note, html, open) =>
  `<details class="card planfold" data-fold="${esc(title)}"${(ui.folds?.[title] ?? open) ? " open" : ""}><summary><span><b>${title}</b><span class="xs muted">${note}</span></span>${icon("next")}</summary>${html}</details>`;
// which track the family chose, and the way to change it
// the family's track in a few words: Unschooling, DeepKids, Waldorf, or the board chosen
const trackName = () => {
  const b = S.board;
  return S.unschool
    ? "Unschooling"
    : b === "combined"
      ? "DeepKids track"
      : b === "waldorf"
        ? BOARDN[b]
        : "Board track · " +
          (boardsOn()
            .map((x) => BOARDN[x])
            .filter(Boolean)
            .join(", ") || BOARDN[b]);
};
// Plan settings: the track, changed right here (no trip back through set-up). The plan is built again from the same choices.
function trackCard() {
  const isB = ["ncert", "cambridge", "nios"].includes(S.board),
    cur = S.unschool ? "unschool" : isB ? "board" : S.board === "waldorf" ? "waldorf" : "combined",
    names = { board: "Board", combined: "DeepKids", unschool: "Unschooling" };
  return `<section class="sec"><div class="sech"><h3>Your track</h3></div><div class="card"><div class="seg">${Object.entries(
    names,
  )
    .map(
      ([k, n]) => `<button type="button" aria-pressed="${cur === k}" data-act="trackset" data-t="${k}">${n}</button>`,
    )
    .join("")}</div><p class="xs muted">${TRACK_SAY[cur].join(" ")}</p>${
    isB
      ? `<div class="row chips">${[
          ["ncert", "NCERT / CBSE"],
          ["cambridge", "Cambridge Primary"],
          ["nios", "NIOS"],
        ]
          .map(
            ([k, n]) =>
              `<button type="button" class="chip" aria-pressed="${S.board === k}" data-act="trackboard" data-b="${k}">${S.board === k ? "✓ " : ""}${n}</button>`,
          )
          .join("")}</div>`
      : ""
  }${S.unschool ? intBox() + planFold("All interests", "The full list, to pick from", profInterests()) : bandNote(boardsOn())}</div></section>`;
}
// the class (or level) each chosen subject starts at: tap one to change it; the plan follows at once
// what changed in the plan settings since the family last pressed Update plan: the snapshot is taken when they first look
// what Plan settings can change; they are put back if the family leaves the page without pressing Update plan
const PLANKEYS = [
  "child",
  "age",
  "board",
  "boards",
  "unschool",
  "interests",
  "plus",
  "subjects",
  "boardSubj",
  "levels",
  "picked",
  "hpd",
  "mode",
  "days",
  "rfs",
  "main",
  "mains",
  "next",
  "later",
  "extra",
  "chosen",
  "intStamp",
];
function planRevert() {
  const keep = ui.pkeep;
  ui.pkeep = ui.psnap = null;
  if (!keep) return;
  PLANKEYS.forEach((k) => (k in keep ? (S[k] = keep[k]) : delete S[k]));
  save();
}
// the family as it is kept: while Plan settings is open, its unconfirmed changes are on the screen only
const keptS = () => {
  if (!ui.pkeep) return S;
  const out = { ...S, ...ui.pkeep };
  PLANKEYS.forEach((k) => k in ui.pkeep || delete out[k]);
  return out;
};
const planSnap = () => ({
  track: trackName(),
  hours: Object.fromEntries(S.subjects.map((s) => [s, hpdOf(s)])),
  days: Object.fromEntries(S.subjects.map((s) => [s, [...daysOf(s)]])),
  rf: RFS(),
  subjects: [...S.subjects],
  levels: { ...S.levels },
  interests: intSt().map((x) => x.t),
});
function planChanges() {
  if (!ui.pkeep)
    ui.pkeep = JSON.parse(JSON.stringify(Object.fromEntries(PLANKEYS.filter((k) => k in S).map((k) => [k, S[k]]))));
  const a = (ui.psnap = ui.psnap || planSnap()),
    b = planSnap(),
    out = [],
    list = (x) => x.join(", ");
  if (a.track !== b.track) out.push(`Track: ${b.track}`);
  b.subjects.filter((x) => !a.subjects.includes(x)).forEach((x) => out.push(`${SUBJ[x]} added`));
  a.subjects.filter((x) => !b.subjects.includes(x)).forEach((x) => out.push(`${SUBJ[x]} left out`));
  b.subjects.forEach((x) => {
    if (a.levels[x] && a.levels[x] !== b.levels[x])
      out.push(`${SUBJ[x]}: ${obLvlWord({ board: S.board })} ${a.levels[x]} → ${b.levels[x]}`);
  });
  const dayList = (L) =>
    [1, 2, 3, 4, 5, 6, 0]
      .filter((d) => L.includes(d))
      .map((d) => DAYN[d])
      .join(" ") || "none";
  b.subjects.forEach((x) => {
    if (a.hours[x] && a.hours[x] !== b.hours[x]) out.push(`${SUBJ[x]}: ${a.hours[x]} h → ${b.hours[x]} h a day`);
    if (a.days[x] && dayList(a.days[x]) !== dayList(b.days[x])) out.push(`${SUBJ[x]} days: ${dayList(b.days[x])}`);
  });
  if (a.rf.mins !== b.rf.mins) out.push(`Refresher: ${b.rf.mins} min a day`);
  if (a.rf.mastered.every !== b.rf.mastered.every)
    out.push(`Mastered topics: first back after ${b.rf.mastered.every} days`);
  if (dayList(a.rf.days) !== dayList(b.rf.days)) out.push(`Refresher days: ${dayList(b.rf.days)}`);
  const add = b.interests.filter((x) => !a.interests.includes(x)),
    drop = a.interests.filter((x) => !b.interests.includes(x));
  if (add.length) out.push(`Interests added: ${list(add)}`);
  if (drop.length) out.push(`Interests removed: ${list(drop)}`);
  return out;
}
// the end of Plan settings: what has changed, and the button that confirms it and shows it on Today
function planUpdateCard() {
  const C = planChanges();
  return `<section class="sec"><div class="card planupdate"><b class="heading">Update plan</b>${
    C.length
      ? `<p class="sm">Press Update plan to keep these changes. Leave without it and nothing changes:</p><ul class="sm">${C.map((c) => `<li>${esc(c)}</li>`).join("")}</ul>`
      : `<p class="sm muted">No changes yet. Change the track, a ${obLvlWord({ board: S.board }).toLowerCase()}, a subject or an interest above, and they show here.</p>`
  }<button class="btn sm self-start" data-act="planupdate" ${C.length ? "" : "disabled"}>Update plan</button></div></section>`;
}
// builds the plan again from the same choices with the track (or board) changed, and stays on this page
function trackApply(d) {
  ob = { d };
  obBuild(true);
  render();
}
// one card for each subject: add it or leave it out, and when it is on, its class, hours a day and days right there
function subjectsCard() {
  const word = obLvlWord({ board: S.board }),
    cards = visSubj(S.board)
      .map((k) => {
        const taught = subjOpen(S.board, boardsOn(), k),
          open = taught || S.subjects.includes(k), // or only the lessons the family added
          on = S.subjects.includes(k),
          st = S.board === "waldorf" ? "" : subjState(S.board, boardsOn(), k)[0],
          head = `<div class="sech"><div style="min-width:0"><h4>${SUBJ[k]}</h4>${st && st !== "Opening soon" ? `<span class="xs muted">${esc(st)}</span>` : ""}</div>${open ? `<button class="btn sm ${on ? "" : "soft"}" aria-pressed="${on}" data-act="subtog" data-s="${k}">${on ? "✓ Added" : "+ Add"}</button>` : `<span class="pill">Opening soon</span>`}</div>`;
        if (!on || !open) return `<div class="card subjset ${subjClass(k)}">${head}</div>`;
        const l = levelOf(k),
          mine = new Set(levelUnits(k, l).map((u) => u.k)),
          cur = schedule(k).filter((x) => mine.has(x.u.k));
        return `<div class="card subjset ${subjClass(k)}">${head}${
          taught
            ? `<div class="row chips lvlrow">${lvlChoices(S.board, boardsOn(), k, l)
                .map(
                  ([n, name, sub]) =>
                    `<button type="button" class="chip lvlchip" aria-pressed="${l === n}" data-act="lvlset" data-s="${k}" data-l="${n}" aria-label="${name}${sub ? ", " + sub : ""}"><b>${name}</b>${sub ? `<small>${sub}</small>` : ""}</button>`,
                )
                .join("")}</div>${pathCard(k, true)}`
            : ""
        }
     <div class="row"><select class="inp" style="width:auto;height:40px" id="hpd-${k}" data-hpd="${k}" aria-label="${SUBJ[k]} hours a day">${[0.25, 0.5, 0.75, 1, 1.5, 2, 3].map((v) => `<option value="${v}" ${hpdOf(k) === v ? "selected" : ""}>${v} h a day</option>`).join("")}</select><div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((dd) => `<button aria-pressed="${daysOf(k).includes(dd)}" data-act="day" data-s="${k}" data-d="${dd}">${DAYN[dd]}</button>`).join("")}</div></div>
     <p class="xs muted">${taught ? `${cur.length} lesson days left at this ${word.toLowerCase()}` : "Only the chapters you added yourself"}${cur.length ? `, finishing around ${fmt(cur[cur.length - 1].date)}` : ""}</p></div>`;
      })
      .join("");
  return `<section class="sec" id="paceSec"><div class="sech"><h3>Subjects</h3><span class="xs muted">Add a subject, then set its level, time and days</span></div><div class="col" style="gap:12px">${cards}</div></section>${S.board === "waldorf" ? `<button class="menurow" data-act="wfguide">${blob("var(--sun)", 31, "happy", "", 'width="40" height="40"')}<span><b>Waldorf at home</b><br><span class="xs muted">Rhythm, festivals, materials and books for each class</span></span>${icon("next")}</button>` : ""}`;
}
// one to-do: tick it, send it to tomorrow, or remove it
const tdRow = (t) => {
  const when = (d) => (d === today ? "Today" : d === addDays(today, 1) ? "Tomorrow" : fmt(d));
  return `<div class="taskrow ${t.done ? "done" : ""}"><button class="ckb" data-act="tdtick" data-t="${t.id}" aria-label="Done: ${esc(t.title)}">${icon("check")}</button><div style="flex:1;min-width:0"><b style="font-weight:700">${esc(t.title)}</b><p class="xs muted">${t.done ? "Done " + fmt(t.doneOn || t.date) : !t.date ? "No day set" : t.date < today ? "From " + fmt(t.date) + " · still open" : when(t.date)}${t.who && ROLE[t.who] ? " · " + esc(ROLE[t.who]) : ""}</p>${t.done ? "" : `<div class="taskacts"><button class="link xs" data-act="todomove" data-t="${t.id}">Tomorrow</button><button class="link xs" data-act="tododel" data-t="${t.id}">Remove</button></div>`}</div></div>`;
};
const WORK_TYPES = {
  les: ["Lessons", "📘"],
  proj: ["Projects", "🧩"],
  exp: ["Experiments", "🧪"],
  act: ["Activities", "✂️"],
  game: ["Games", "🎯"],
  ws: ["Worksheets", "📝"],
  qz: ["Quizzes", "❓"],
};
const workQueue = () => S.wq || (S.wq = {});
function wType(u, id) {
  if (id === "proj") return "proj";
  const P = u.c?.p;
  if (P) {
    if (refParts(u, id).length >= 2) return "proj";
    if ((P.experiments || []).some((e) => e.id === id)) return "exp";
    if ((P.worksheets || []).some((w) => w.id === id)) return "ws";
    return "act";
  }
  return /^exp/.test(id) ? "exp" : "act";
}
function quizQ(u, n) {
  const P = u.c?.p;
  if (!P || u.board === "waldorf") return [];
  const d = pkDay(u, n);
  if (d.steps.some((s) => s.kind === "check") && P.check?.length) return P.check;
  return quickQuiz(P, d);
}
/* a step ticked off during the lesson counts as done */
function stepTicked(u, id) {
  const P = u.c?.p;
  if (!P) return false;
  const names = new Set();
  P.days.forEach((d) =>
    d.steps.forEach((s) => {
      if (s.ref === id) names.add((PKIND[s.kind] || ["act"])[0] + "|" + s.title);
    }),
  );
  if (!names.size) return false;
  return Object.entries(S.steps || {}).some(
    ([key, arr]) => key.replace(/^x/, "").startsWith(u.k + "|") && (arr || []).some((n) => names.has(n)),
  );
}
// the units a family does next, in each subject's order: the work inside them is what Up next lists
const upcomingKeys = () =>
  S.unschool
    ? [...uwGoingIds(), ...uwPicks().map((p) => p.id)].map((id) => "unit|" + id)
    : S.subjects.flatMap((s) => upNext(s).map((u) => u.k));
// the next lessons of a subject that are not finished
const upNext = (s) =>
  plannedUnits(s)
    .filter((u) => rank[statusOf(u.k)] < 2)
    .slice(0, 12);
// the book lessons whose work can be on the list: anything begun, queued or quizzed, and with `all` what is coming up
function boardWorkKeys(all) {
  const refK = (r) => {
    const x = r.slice(r.indexOf(":") + 1);
    return x.slice(0, x.lastIndexOf("|"));
  };
  return new Set([
    ...S.log.map((l) => l.key),
    ...Object.keys(S.progress || {}).filter(
      (k) => (S.progress[k].sessions || 0) > 0 || rank[S.progress[k].status] >= 2,
    ),
    ...Object.keys(weekSt()).map((k) => k.slice(0, k.lastIndexOf("|"))),
    ...Object.values(workQueue()).flat().map(refK),
    ...Object.keys(S.quiz || {}).map((k) => k.slice(0, k.lastIndexOf("|"))),
    ...(all ? upcomingKeys() : []),
  ]);
}
// a book chapter's worksheets, experiments, activities and part quizzes, each handed to add
function chapterWork(u, add) {
  const P = u.c?.p;
  if (!P) return;
  const real = done(u.k),
    dn = rank[statusOf(u.k)] >= 2 ? P.days.length : real,
    from = (d) => (d <= real ? `From Part ${d}, which you've done` : "From a chapter marked done"),
    when = (d) => (d <= dn ? from(d) : `Comes up in Part ${d}`);
  (P.worksheets || []).forEach((w) => {
    const k2 = u.k + "#" + w.id;
    add("ws", u, w.id, w.title, {
      day: w.day || 99,
      dn,
      open: `data-act="ws" data-k="${u.k}" data-w="${esc(w.id)}"`,
      sub: (st) => {
        const c = wsCount(k2, w.sections);
        return st === "going" ? `${c.ans} of ${c.tot} answered` : when(w.day || 99);
      },
    });
  });
  [...(P.experiments || []), ...(P.activities || [])].forEach((e) => {
    const R = refParts(u, e.id),
      a = R[0] || 99,
      z = R[R.length - 1] || 99,
      w0 = weekSt()[u.k + "|" + e.id];
    add(wType(u, e.id), u, e.id, e.title, {
      day: a,
      dn,
      open: `data-act="chapter" data-k="${u.k}" data-t="lab" data-id="${esc(e.id)}"`,
      sub: (st) =>
        st === "going"
          ? w0?.st === "started"
            ? `Started ${fmt(w0.started)}`
            : dn >= z
              ? "All its parts are done · mark it finished"
              : `Parts ${a}–${z} · next check-in Part ${R.find((r) => r > dn)}`
          : when(a),
    });
  });
  for (let n = 1; n <= P.days.length; n++) {
    const Q = quizQ(u, n);
    if (!Q.length) continue;
    add("qz", u, "q" + n, `Quiz · Part ${n}`, {
      day: n,
      dn,
      open: `data-act="qzs" data-k="${u.k}" data-n="${n}"`,
      sub: (st) => {
        const a = Object.keys(S.quiz?.[u.k + "|" + n] || {}).length;
        return st === "going" ? `${a} of ${Q.length} asked` : when(n) + ` · ${Q.length} questions`;
      },
    });
  }
}
function boardWorkItems(all) {
  const out = [];
  const add = (ty, u, id, title, o) => {
    const st = itemState(ty, u, id);
    if (st === "done" || st === "skip") return;
    const reached = o.day <= o.dn,
      q = isQ(u, id),
      pend = st === "none" && reached;
    if (st === "none" && !reached && !q && !all) return;
    out.push({
      ref: ty + ":" + u.k + "|" + id,
      ty,
      u,
      id,
      title,
      st,
      q,
      pend,
      state: st === "going" ? "going" : pend ? "new" : q ? "queued" : "upcoming",
      sub: o.sub(st, reached),
      open: o.open,
      go: st === "going" ? "Continue" : "Start",
    });
  };
  [...boardWorkKeys(all)]
    .map(unitByK)
    .filter(Boolean)
    .forEach((u) => chapterWork(u, add));
  addedWork(out);
  return out;
}
// what the family started or queued by hand and is not in the list yet
function addedWork(out) {
  Object.entries(weekSt()).forEach(([key, w]) => {
    const q = !!(w.q || w.st === "planned");
    if (!(w.st === "started" || q) || ["done", "skip"].includes(w.st)) return;
    const j = key.lastIndexOf("|"),
      u = unitByK(key.slice(0, j)),
      id = key.slice(j + 1);
    if (!u || /^q\d+$/.test(id) || out.some((x) => x.u.k === u.k && x.id === id)) return;
    if (
      u.c?.p &&
      ((u.c.p.worksheets || []).some((x) => x.id === id) ||
        [...(u.c.p.experiments || []), ...(u.c.p.activities || [])].some((x) => x.id === id))
    )
      return;
    const ty = wType(u, id),
      st = w.st === "started" ? "going" : "none";
    out.push({
      ref: ty + ":" + key,
      ty,
      u,
      id,
      title: w.title || wkTitle(u, id, ""),
      st,
      q,
      pend: false,
      state: st === "going" ? "going" : "queued",
      sub: st === "going" ? `Started ${fmt(w.started)}` : "Added by you",
      open: `data-act="chapter" data-k="${u.k}" data-t="lab"`,
      go: "Open",
    });
  });
}
// On the DeepKids and Unschooling tracks the projects, experiments, activities and worksheets are DeepKids' own (parts of
// its units); a board's own come only on that board's track.
// A finished unit still offers what it had left to do with the hands or on paper (left), the unit finished last first
function workItems(all) {
  const out = onBoardTrack() && !S.unschool ? boardWorkItems(all) : [],
    up = new Set(all ? upcomingKeys() : []),
    W = weekSt(),
    queued = new Set(Object.keys(W).flatMap((k) => (W[k].q ? k.slice(0, k.lastIndexOf("|")) : []))),
    left = [];
  Object.keys(DATA.units || {}).forEach((id) => {
    const u = unitBy("unit|" + id);
    if (!u) return;
    const P = DATA.units[id].parts || [],
      X = fxStates(id),
      next = up.has(u.k),
      over = rank[statusOf(u.k)] >= 2;
    if (X.every((x) => x === "none") && !next && !over && !queued.has(id)) return;
    P.forEach((p, i) => {
      const x = X[i],
        w = W[id + "|" + p[0]] || {},
        ty = FXWT[p[2]] || "les",
        rest = over && ["none", "pending"].includes(x) && !["les", "qz"].includes(ty);
      if (w.st === "skip" || !(x === "going" || x === "pending" || rest || (x === "none" && (next || w.q)))) return;
      const multi = (p[5] || 1) > 1;
      (rest ? left : out).push({
        ref: ty + ":" + id + "|" + p[0],
        ty,
        u,
        id: p[0],
        title: p[1],
        st: x === "going" ? "going" : "none",
        q: !!w.q,
        pend: x === "pending" || rest,
        rest,
        state: x === "going" ? "going" : rest || x === "pending" ? "new" : w.q ? "queued" : "upcoming",
        sub: rest
          ? "Left from this unit, which is finished"
          : `Part ${i + 1} of ${P.length}` +
            (x === "pending" ? " · reached the end, questions left" : multi ? ` · runs ${p[5]} days` : ""),
        open: `data-act="fxpart" data-u="${esc(id)}" data-p="${esc(p[0])}"`,
        go: x === "none" ? "Start" : "Continue",
      });
    });
  });
  const on = drawnOnce("finishedOn", () => ({})),
    when = (x) => (on[x.u.k] ??= fxFinishedOn(x.u.c.unit));
  return [...left.sort((a, b) => when(b).localeCompare(when(a))), ...out];
}
// when a lesson was last worked on: the moment for a unit (only the day for older work and for chapters), 0 when not known
function lessonAt(k) {
  const id = k.slice(5),
    F = fxSt(),
    day = k.startsWith("unit|")
      ? [...Object.keys(F.day[id] || {}), ...Object.values(F.done[id] || {})]
          .filter((d) => /^\d{4}-/.test(d))
          .sort()
          .at(-1)
      : S.progress[k]?.updated;
  return F.pos[id]?.t || (day ? +parse(day) : 0);
}
// the day a lesson was begun and the day it was finished, or one part of it, from what was kept of it ("" when not known)
function lessonDates(k, part) {
  const first = (L) => L.filter((d) => /^\d{4}-/.test(d)).sort()[0] || "",
    over = rank[statusOf(k)] >= 2;
  if (!k.startsWith("unit|")) {
    const days = S.log.filter((l) => l.key === k && l.kind !== "skipped").map((l) => l.date),
      P = S.progress[k] || {};
    return [first([...days, P.start]), over ? days.sort().at(-1) || P.updated || "" : ""];
  }
  const id = k.slice(5),
    F = fxSt(),
    D = F.done[id] || {};
  if (part) return [first(["open:", "start:"].map((w) => D[w + part])), D["at:" + part] || ""];
  return [first([...Object.keys(F.day[id] || {}), ...Object.values(D)]), over ? fxFinishedOn(id) : ""];
}
const datesSay = ([from, to]) =>
  from && from === to
    ? "Started and finished " + fmt(to)
    : [from && "Started " + fmt(from), to && "Finished " + fmt(to)].filter(Boolean).join(" · ");
// the same on a line of its own in a row, or nothing when no date is known
const datesLine = (D) => (datesSay(D) ? `<br><span class="xs muted">${datesSay(D)}</span>` : "");
const latestFirst = (L) =>
  L.map((x) => [x, lessonAt(x.u.k)])
    .sort((a, b) => b[1] - a[1])
    .map(([x]) => x);
// every lesson started and not finished, on any track, board, class or subject, the latest first: it stays until it is done
// or turned down
function lessonsGoing() {
  const keys = [...Object.keys(S.progress), ...Object.keys(DATA.units || {}).map((id) => "unit|" + id)];
  return latestFirst(
    keys
      .filter((k) => statusOf(k) === "learning" && !uxNo().includes(k.slice(5)))
      .map(unitByK)
      .filter(Boolean)
      .map((u) => ({ u })),
  ).map(({ u }) => {
    const id = u.k.startsWith("unit") && DATA.units?.[u.k.slice(5)] ? u.k.slice(5) : "",
      X = id && fxStates(id);
    return {
      ref: "les:" + u.k,
      ty: "les",
      u,
      id: "",
      title: chT(u),
      state: "going",
      sub: id
        ? `${X.filter((x) => x === "done").length} of ${DATA.units[id].parts?.length || 0} parts done · ${fxLogged(id)} of ${sessionsFor(u)} sessions`
        : partsSay(u),
      open: `data-act="chapter" data-k="${u.k}"`,
      go: "Open",
    };
  });
}
function wqList(ty) {
  const its = workItems().filter((x) => x.ty === ty && x.q),
    o = workQueue()[ty] || [],
    pos = (r) => {
      const i = o.indexOf(r);
      return i < 0 ? 1e6 : i;
    };
  return its
    .map((x, i) => ({ x, i }))
    .sort((a, b) => pos(a.x.ref) - pos(b.x.ref) || a.i - b.i)
    .map((z) => z.x);
}
function qItems(t, s) {
  if (t === "les") {
    const ex = (S.extra || {})[s] || [];
    return lessonOrder(s)
      .filter((u, i) => ui.qall || i < 12 || ex.includes(u.k))
      .map((u) => ({
        ref: "les:" + u.k,
        u,
        title: chT(u),
        open: `data-act="chapter" data-k="${u.k}"`,
        rm: ex.includes(u.k),
      }));
  }
  return bySubj(wqList(t)).map((x) => ({ ...x, sub: `${chT(x.u)} · ${SUBJ[x.u.subj]}`, rm: true }));
}
function setOrder(ty, s, refs) {
  if (ty === "goal") return goalOrder(refs);
  if (ty === "les") {
    // only as much of the list as the family changed is kept as theirs; the rest follows the plan as it moves on
    const cur = lessonOrder(s).map((u) => u.k),
      all = refs.map((r) => r.slice(4));
    let n = all.length;
    while (n && all[n - 1] === cur[n - 1]) n--;
    const ks = [...all.slice(0, n), ...(S.next?.[s] || []).filter((k) => !all.slice(0, n).includes(k))];
    S.step = null;
    S.next = { ...(S.next || {}), [s]: ks };
    S.later = { ...(S.later || {}), [s]: ((S.later || {})[s] || []).filter((k) => !ks.includes(k)) };
  } else {
    const all = wqList(ty).map((x) => x.ref),
      slots = all.map((r, i) => (refs.includes(r) ? i : -1)).filter((i) => i >= 0);
    refs.forEach((r, j) => {
      if (slots[j] !== undefined) all[slots[j]] = r;
    });
    workQueue()[ty] = all;
  }
  commit();
}
// topics linked from something the family did come right after what is started; the message says which day the first one comes.
// An interest's topics are spread through the plan instead (intLeads)
function qLinked(units, spread) {
  if (spread) units.filter((u) => S.subjects.includes(u.subj)).forEach((u) => planLesson(u.subj, u.k));
  else [...units].reverse().forEach((u) => qPut("les", u.subj, "les:" + u.k, "soon"));
  _sess = null;
  _planMemo = _planMemo && {};
  const first = units
    .map((u) => schedule(u.subj, 60).find((x) => x.u.k === u.k)?.date)
    .filter(Boolean)
    .sort()[0];
  return `${units.length === 1 ? "Added to the plan" : `${units.length} topics added to the plan`}, after anything already started${first ? `. First lesson: ${first === today ? "today" : fmt(first)}` : ""}`;
}
// a lesson the family chose is part of their plan: its subject comes into the plan if it was not there, and the lesson is
// added if it was not already planned
function planLesson(s, k) {
  if (uxNo().includes(k.slice(5))) S.ux.no = uxNo().filter((id) => id !== k.slice(5)); // chosen after all
  if (s && !S.subjects.includes(s)) {
    S.subjects = [...S.subjects, s];
    S.levels = { ...(S.levels || {}), [s]: S.levels?.[s] || levelOf("sci") };
  }
  if (!plannedUnits(s).some((z) => z.k === k))
    S.extra = { ...(S.extra || {}), [s]: [...new Set([...((S.extra || {})[s] || []), k])] };
}
// puts a lesson in its subject's queue. "first": the very front; "soon": right after whatever is already started, ahead of
// everything not begun; "last": at the end of the child's level. A book chapter brings our units on its topic with it
function qPlace(s, k, where) {
  planLesson(s, k);
  const put = [k, ...unitsWith(k)],
    out = (o) => (o?.[s] || []).filter((x) => !put.includes(x)),
    nx = out(S.next),
    begun = plannedNow(s)
      .map((z) => z.k)
      .filter((x) => !put.includes(x) && statusOf(x) === "learning"),
    last = where === "last";
  if (where === "first") stepEnd(s);
  S.next = {
    ...S.next,
    [s]: last ? nx : where === "first" ? [...put, ...nx] : [...begun, ...put, ...nx.filter((x) => !begun.includes(x))],
  };
  S.later = { ...S.later, [s]: last ? [...out(S.later), ...put] : out(S.later) };
  if (last)
    S.extra = {
      ...S.extra,
      [s]: [...new Set([...(S.extra?.[s] || []), ...put.filter((x) => unitBy(x)?.level !== levelOf(s))])],
    };
  if (S.unschool) {
    const had = (S.chosen || []).filter((x) => !put.includes(x));
    S.chosen = where === "last" ? [...had, ...put] : [...put, ...had];
  }
}
// takes a lesson out of the order the family set; it goes back to its own place in the plan
function qDrop(s, k) {
  S.next = { ...(S.next || {}), [s]: ((S.next || {})[s] || []).filter((x) => x !== k) };
  if (S.chosen) S.chosen = S.chosen.filter((x) => x !== k);
}
function qPut(ty, s, r, where) {
  const key = r.slice(r.indexOf(":") + 1);
  if (ty === "les") {
    qPlace(s, key, where);
    commit();
    return qPos(unitBy(key));
  }
  const W = weekSt(),
    w = { ...(W[key] || {}) };
  if (w.st === "planned") delete w.st;
  W[key] = { ...w, q: true, planned: w.planned || today };
  const all = wqList(ty)
    .map((x) => x.ref)
    .filter((x) => x !== r);
  workQueue()[ty] = where === "first" ? [r, ...all] : [...all, r];
  commit();
  return workQueue()[ty].indexOf(r) + 1;
}
function qPick(ty, s, r, label, cls) {
  const a = (w) => `data-act="qput" data-ty="${ty}" data-s="${s}" data-r="${esc(r)}" data-w="${w}"`;
  if (ui.qpick === r)
    return `<span class="qpick"><button class="btn xs accent" ${a("first")}>${ty === "les" ? "Do it next" : "First in queue"}</button><button class="btn xs soft" ${a("last")}>${ty === "les" ? "End of this level" : "Last in queue"}</button><button class="link xs" data-act="qpick" data-r="">Cancel</button></span>`;
  return `<button class="${cls || "btn sm"}" data-act="qpick" data-r="${esc(r)}">${label}</button>`;
}
function viewTasks() {
  const k = seg("tasks");
  let h = pageHead("To do") + segBar("tasks") + `</section>`;
  return h + (k === "going" ? goingView() : k === "new" ? newView() : queuesView());
}
const taskRow = (x, extra = "") =>
  `<div class="trow"><img class="tpic" src="${esc(lessonPic(x.u))}" alt="" loading="lazy"><div style="min-width:0;flex:1"><b>${esc(x.title)}</b> ${x.ty === "les" ? (x.state === "going" ? `<span class="pill learning" style="font-size:var(--fs-small)">Started</span>` : `<span class="pill">Not started</span>`) : stPills(x)}<br><span class="xs muted">${x.ty === "les" && !x.id ? "" : esc(chT(x.u)) + " · "}${esc(SUBJ[x.u.subj])} · ${esc(x.sub)}</span>${x.state === "going" ? datesLine(lessonDates(x.u.k, x.id)) : ""}${extra}</div><button class="btn xs ${x.state === "going" ? "accent" : "soft"}" ${x.open}>${x.go}</button></div>`;
function grouped(list, empty, rowFn) {
  const by = Object.keys(WORK_TYPES)
    .map((t) => [t, list.filter((x) => x.ty === t)])
    .filter(([, l]) => l.length);
  if (!by.length) return `<section class="sec"><p class="note">${empty}</p></section>`;
  return by
    .map(
      ([t, l]) =>
        `<section class="sec"><div class="sech"><h3 class="heading">${WORK_TYPES[t][1]} ${workName(t)}</h3><span class="pill">${l.length}</span></div><div class="col" style="gap:8px">${l.map(rowFn).join("")}</div></section>`,
    )
    .join("");
}
// what is started and not finished, oldest kind first: a quiz left half-way, then parts and worksheets
function finishList() {
  return [
    ...(S.qzopen ? ["the quick quiz"] : []),
    ...workItems()
      .filter((x) => x.state === "going")
      .map((x) => x.title),
  ];
}
// the units of today and the next seven days
function unitsNow() {
  const ids = new Set();
  if (S.unschool) uwPicks().forEach((p) => ids.add(p.id));
  else
    (typeof upcoming === "function" ? upcoming() : [])
      .filter((x) => x.date <= addDays(today, 7) && x.u?.k?.startsWith("unit|"))
      .forEach((x) => ids.add(x.u.k.slice(5)));
  return ids;
}
// a check-in project is left when it has gone two days without a check-in
const expLeft = (e) =>
  !e.closed &&
  Math.round((parse(today) - parse(e.checks?.length ? e.checks[e.checks.length - 1] : e.start)) / 864e5) >= 2;
/* Everything started and not finished, the latest first. A lesson is always listed, also when the plan holds it for today or
   later this week, so one that was opened can always be found again. (A stream or lens that Today is showing is not.) */
function startedItems() {
  // a started unit once: its lesson row, not also a row for each part of it
  const lessons = lessonsGoing(),
    inLessons = (x) => lessons.some((l) => l.u.k === x.u.k);
  const out = latestFirst([...lessons, ...workItems().filter((x) => x.state === "going" && !inLessons(x))]);
  // streams and lens moments that were started, not done, and are not the one Today is showing
  const shown = new Set(["make:" + (uxSt().stay?.v?.make || "")]);
  strmItems()
    .filter((B) => beganSt()["make:" + B.id] && !triedOut("make:" + B.id) && !shown.has("make:" + B.id))
    .forEach((B) =>
      out.push({
        ty: "proj",
        title: B.name,
        st: "going",
        sub: `Streams › ${strmOf(B).name} · Level ${B.level}`,
        from: beganSt()["make:" + B.id],
        open: `data-act="strmopen" data-id="${esc(B.id)}"`,
        go: "Continue",
        stream: 1,
      }),
    );
  lensAll().forEach((L) =>
    L.moments.forEach((m, i) => {
      const k = lensKey(L, m);
      if (beganSt()[k] && !triedOut(k) && k !== uxSt().stay?.v?.lens)
        out.push({
          ty: "proj",
          title: m.t,
          st: "going",
          sub: `Learn through ${L.name.toLowerCase()}`,
          from: beganSt()[k],
          open: `data-act="lens" data-k="${L.k}" data-m="${i}"`,
          go: "Continue",
          stream: 1,
        });
    }),
  );
  return out;
}
const startedRow = (x) =>
  x.stream
    ? `<div class="trow"><div style="min-width:0;flex:1"><b>${esc(x.title)}</b> <span class="pill learning" style="font-size:var(--fs-small)">Started</span><br><span class="xs muted">${esc(x.sub)}</span>${datesLine([x.from])}</div><button class="btn sm" ${x.open}>${x.go}</button></div>`
    : taskRow(x);
function goingView() {
  const L = bySubj(startedItems().filter((x) => !x.stream)),
    SX = startedItems().filter((x) => x.stream),
    ex = (S.exps || []).filter(expLeft);
  const Q = S.qzopen?.run;
  let h =
    (Q
      ? `<section class="sec"><div class="trow"><span class="tic">🎯</span><div style="min-width:0;flex:1"><b>Quick quiz</b><br><span class="xs muted">${Q.res.length} of ${Q.qs.length} answered · started ${fmt(S.qzopen.date)}</span></div><button class="btn sm" data-act="qzresume">Continue</button></div></section>`
      : "") +
    grouped(
      L,
      "Nothing started yet. When you start a project, experiment, worksheet or quiz, it stays here until it's finished.",
      (x) => taskRow(x),
    );
  if (SX.length)
    h += `<section class="sec"><div class="sech"><h3 class="heading">🎨 Streams and lens</h3><span class="pill">${SX.length}</span></div><div class="col" style="gap:8px">${SX.map(startedRow).join("")}</div></section>`;
  if (ex.length)
    h += `<section class="sec"><div class="sech"><h3 class="heading">🌱 Daily check-ins left</h3><span class="pill">${ex.length}</span></div><div class="col" style="gap:8px">${ex
      .map((e) => {
        const day = Math.round((parse(today) - parse(e.start)) / 864e5) + 1,
          c = e.checks.includes(today);
        return `<div class="trow"><span class="tic">🌱</span><div style="min-width:0;flex:1"><b>${esc(e.title)}</b><br><span class="xs muted">Day ${day}${e.topic ? " · " + esc(e.topic) : ""}${c ? " · checked today" : ""}</span>${datesLine([e.start])}<br>${doneBtn(false, `data-act="close" data-e="${e.id}"`)}</div><button class="btn xs ${c ? "soft" : "accent"}" data-act="check" data-e="${e.id}">${c ? "Checked ✓" : "Check today"}</button></div>`;
      })
      .join("")}</div></section>`;
  return h;
}
const queueExtra = (x) =>
  `<div class="row" style="gap:10px;margin-top:4px">${x.q ? `<button class="link xs" data-act="qx" data-ty="${x.ty}" data-r="${esc(x.ref)}">Take out of the queue</button>` : qPick(x.ty, x.u.subj, x.ref, "+ Queue", "link xs")}${ui.qpick === x.ref ? "" : `<button class="link xs" data-act="qx" data-ty="${x.ty}" data-r="${esc(x.ref)}" data-how="skip">Not doing this</button>`}</div>`;
function newView() {
  const L = bySubj(workItems().filter((x) => x.pend));
  return grouped(
    L,
    "Nothing pending. When you finish a lesson part, its worksheets, quizzes, experiments and activities that weren't started show up here.",
    (x) => taskRow(x, queueExtra(x)),
  );
}
// Unschooling families have topics, not lessons
const workName = (k) => (S.unschool && k === "les" ? "Topics" : WORK_TYPES[k][0]);
// Plan → Lessons: which section (Up next, To finish, Refresher), then the kind of work with how many are in its list, then more
const lessonChips = (t, count, more = "") =>
  `<div class="chipbar">${chipSel(
    "seg",
    "v",
    "Section",
    PLANTABS.find((g) => g[1].includes("next"))[1].map((v) => [v, SEGS.week.find((x) => x[0] === v)[1]]),
    seg("week"),
    "on",
    'data-k="week"',
  )}${
    t
      ? chipSel(
          "tqt",
          "t",
          "Kind of work",
          Object.keys(WORK_TYPES).map((k) => [k, workName(k) + (count(k) == null ? "" : " · " + count(k))]),
          t,
        )
      : ""
  }${more}</div>`;
// what comes next in a kind of work: what you queued, then what the planned units hold, in plan order
const upList = (t) => {
  const q = wqList(t),
    seen = new Set(q.map((x) => x.ref));
  return bySubj([...q, ...workItems(true).filter((x) => x.ty === t && x.state !== "going" && !seen.has(x.ref))]);
};
// the one project Today shows: the one already started, else one you queued, else the next in the plan; when it is
// finished the next one takes its place
// the project row counts as done on the day the family started the project (a project that runs several days) or finished it
function projectDoneOn(pj, date) {
  const D = fxSt().done[pj.u.c?.unit] || {},
    pid = pj.id;
  return D["start:" + pid] === date || D["at:" + pid] === date;
}
function nextProject() {
  if (_planMemo && "proj" in _planMemo) return _planMemo.proj;
  const L = workItems(true).filter((x) => x.ty === "proj"),
    pj = L.find((x) => x.state === "going") || wqList("proj")[0] || L[0] || null;
  if (_planMemo) _planMemo.proj = pj;
  return pj;
}
// a game for the weekend: one you queued, else one left over from a finished unit; the game played that day stays, ticked
function weekendGame(date) {
  const L = workItems().filter((x) => x.ty === "game"),
    played = Object.entries(fxSt().done).flatMap(([id, D]) =>
      fxParts({ id })
        .filter((p) => p[2] === "games" && D["at:" + p[0]] === date)
        .map((p) => ({
          id: p[0],
          title: p[1],
          u: unitBy("unit|" + id),
          open: `data-act="fxpart" data-u="${esc(id)}" data-p="${esc(p[0])}"`,
        })),
    )[0];
  return played || wqList("game")[0] || L.find((x) => x.rest) || null;
}
// everything started or reached but not tried, in one list per kind; each row says which it is
const finishItems = (k) => [
  ...(k === "les" ? lessonsGoing() : []),
  ...workItems().filter((x) => x.ty === k && (x.state === "going" || x.pend)),
];
// how many there are in all: the one count every screen shows
const openCount = () => Object.keys(WORK_TYPES).reduce((n, k) => n + finishItems(k).length, S.qzopen?.run ? 1 : 0);
function finishView() {
  const t = WORK_TYPES[ui.tq] ? ui.tq : "les",
    items = (k) => bySubj(finishItems(k));
  let h = `<section class="sec">${lessonChips(t, (k) => items(k).length, subjChips())}`;
  const L = items(t),
    Q = t === "qz" && S.qzopen?.run;
  if (Q)
    h += `<div class="trow"><span class="tic">🎯</span><div style="min-width:0;flex:1"><b>Quick quiz</b> <span class="pill learning" style="font-size:var(--fs-small)">Started</span><br><span class="xs muted">${Q.res.length} of ${Q.qs.length} answered · started ${fmt(S.qzopen.date)}</span></div><button class="btn xs accent" data-act="qzresume">Continue</button></div>`;
  h += L.length
    ? `<div class="col" style="gap:8px">${L.map((x) => taskRow(x, x.state === "going" ? "" : queueExtra(x))).join("")}</div>`
    : Q
      ? ""
      : `<p class="note">Nothing to finish in ${workName(t).toLowerCase()}${qfOf() === "all" ? "" : " for " + SUBJ[qfOf()]}.</p>`;
  return h + `</section>`;
}
function queuesView() {
  const t = WORK_TYPES[ui.tq] ? ui.tq : "les",
    s = S.subjects.includes(ui.qs) ? ui.qs : S.subjects[0];
  const chips = (more) =>
    `<section class="sec">${lessonChips(t, (k) => (k === "les" ? null : upList(k).length), more)}`;
  if (t !== "les") {
    const L = upList(t);
    return (
      chips(subjChips()) +
      (L.length
        ? `<div class="col" style="gap:8px">${L.map((x) => taskRow(x, queueExtra(x))).join("")}</div>`
        : `<p class="note">No ${workName(t).toLowerCase()} coming up${qfOf() === "all" ? "" : " in " + SUBJ[qfOf()]}.</p>`) +
      `</section>`
    );
  }
  if (S.unschool) return chips("") + uwQueue() + "</section>"; // no dated lesson queue: the units matched to their interests
  const L = qItems("les", s),
    first = {};
  schedule(s, 400).forEach((x) => (first[x.u.k] = first[x.u.k] || x.date));
  let h = chips(
    (S.subjects.length > 1
      ? chipSel(
          "qsub",
          "s",
          "Subject",
          S.subjects.map((x) => [x, SUBJ[x]]),
          s,
        )
      : "") + `<span class="chipend">${shufBtn("shufday", stepsOf(s).length, `data-s="${s}"`)}</span>`,
  );
  // the next lesson as a big picture, the rest as rows; ⠿ is dragged, or tapped for buttons that do the same
  const when = (x) => {
      const d = first[x.u.k];
      return d ? (d === today ? "Today" : "Starts " + fmt(d)) : "Later";
    },
    row = (x, i) => {
      const n = sessionsFor(x.u),
        mv = (d, on, name) =>
          `<button class="btn soft sm" data-act="qmv" data-ty="les" data-s="${s}" data-r="${esc(x.ref)}" data-d="${d}" ${on ? "" : "disabled"}>${name}</button>`;
      return `<div class="qrow2${i ? "" : " qfirst"}${x.ref === ui.flash ? " flash" : ""}" data-r="${esc(x.ref)}">${
        i
          ? `<button class="plain qtitle" ${x.open}><img class="qpic" src="${esc(lessonPic(x.u))}" alt="" loading="lazy"><span><b>${esc(x.title)}</b><span class="xs muted">${when(x)} · ${n} day${n > 1 ? "s" : ""}</span></span></button>`
          : bigCard(x.u, `${when(x)} · ${SUBJ[s]}`)
      }<button class="plain dh" data-act="qmove" data-r="${esc(x.ref)}" aria-expanded="${ui.qmove === x.ref}" aria-label="Move: ${esc(x.title)}">⠿</button>${
        ui.qmove === x.ref
          ? `<div class="row qacts">${mv(-1, i > 0, "Up")}${mv(1, i < L.length - 1, "Down")}${x.rm ? `<button class="btn soft sm" data-act="qx" data-ty="les" data-s="${s}" data-r="${esc(x.ref)}">Take out</button>` : ""}</div>`
          : ""
      }</div>`;
    };
  h += L.length
    ? `<div class="qlist" data-ty="les" data-s="${s}">${L.map(row).join("")}</div>`
    : `<p class="note">${allChapters(s) ? `Every ${SUBJ[s]} chapter is finished.` : "No chapters waiting."}</p>`;
  const all = plannedUnits(s).filter((u) => rank[statusOf(u.k)] < 2).length;
  if (all > 12)
    h += `<button class="btn soft sm self-start" data-act="qall">${ui.qall ? "Show only the next 12" : `Show the whole year · ${all - L.length} more`}</button>`;
  return h + `<button class="link self-start" data-act="lt2">Find more in the Library →</button></section>`;
}
function qzsView() {
  const P = ui.sheet,
    u = unitBy(P.k),
    Q = u ? quizQ(u, P.n) : [];
  setSheetTitle(`Quiz · Part ${P.n}`);
  if (!u) return `<p class="note">Not found.</p>`;
  return `<p class="sm"><b>${esc(chT(u))}</b> · ${esc(SUBJ[u.subj])}</p><p class="sm muted">Ask aloud. Let your child answer first, then tap to check.</p>${quizList(u.k, P.n, Q)}`;
}
/* drag to reorder: works with a finger or a mouse, on the ⠿ handle */
function initDrag() {
  if (window._dkDrag) return;
  window._dkDrag = 1;
  let D = null;
  document.addEventListener("pointerdown", (e) => {
    const h = e.target.closest(".qlist .dh, .daydrag .dh");
    if (!h) return;
    const row = h.closest(".qrow2, .tr");
    D = { row, list: row.parentElement, id: e.pointerId, moved: false };
    row.classList.add("drag");
    try {
      h.setPointerCapture(e.pointerId);
    } catch (_) {}
    e.preventDefault();
  });
  document.addEventListener("pointermove", (e) => {
    if (!D || e.pointerId !== D.id) return;
    const rows = [...D.list.children].filter((r) => r !== D.row),
      after = rows.find((r) => {
        const b = r.getBoundingClientRect();
        return e.clientY < b.top + b.height / 2;
      });
    if (after !== D.row.nextElementSibling || (!after && D.row !== D.list.lastElementChild)) {
      D.list.insertBefore(D.row, after || null);
      D.moved = true;
    }
    if (e.clientY < 90) scrollBy(0, -14);
    else if (e.clientY > innerHeight - 130) scrollBy(0, 14);
  });
  const end = (e) => {
    if (!D || (e.pointerId !== undefined && e.pointerId !== D.id)) return;
    const d = D;
    D = null;
    d.row.classList.remove("drag");
    if (!d.moved) return;
    sfx("flip");
    if (d.list.classList.contains("daydrag")) {
      S.dayOrder = { [today]: [...d.list.children].map((r) => r.dataset.r) };
      _sess = null;
      return commit();
    }
    setOrder(
      d.list.dataset.ty,
      d.list.dataset.s,
      [...d.list.children].map((r) => r.dataset.r),
    );
  };
  document.addEventListener("pointerup", end);
  document.addEventListener("pointercancel", end);
}
/* daily check-ins: ideas when there are none */
function trackIdeas(n) {
  const have = new Set((S.exps || []).map((e) => e.title)),
    out = [],
    R =
      /\b(grow(s|ing|th)?|sprout\w*|seeds?|germinat\w*|crystals?|diary|every day|each day|daily|mould\w*|rot(s|ting)?)\b/i;
  const us = [
    ...S.subjects.flatMap((s) => plannedUnits(s).slice(0, 15)),
    ...DATA.items.filter((i) => i.c?.p && S.subjects.includes(i.subj)),
  ];
  for (const pass of [1, 2])
    for (const u of us) {
      const P = u.c?.p;
      if (!P) continue;
      for (const e of [...(P.experiments || []), ...(P.activities || [])]) {
        if (have.has(e.title) || out.some((o) => o.e.title === e.title)) continue;
        const ok =
          pass === 1
            ? R.test(e.title + " " + (e.question || "") + " " + (e.steps || []).join(" ")) &&
              refParts(u, e.id).length >= 1
            : refParts(u, e.id).length >= 2;
        if (ok) {
          out.push({ u, e });
          if (out.length >= n) return out;
        }
      }
    }
  return out;
}
function ideasHtml() {
  if (!onBoardTrack())
    return strmIdeas(3)
      .map(
        (B) =>
          `<div class="trow"><span class="tic">🌱</span><div style="min-width:0;flex:1"><b>${esc(B.name)}</b> ${aboveTag(B.level, ownLevel())}<br><span class="xs muted">Streams › ${esc(strmOf(B).name)} · Level ${B.level} · ${B.days} days</span></div><button class="btn sm line" data-act="strmtrack" data-id="${esc(B.id)}">Start</button></div>`,
      )
      .join("");
  return trackIdeas(3)
    .map(
      ({ u, e }) =>
        `<div class="trow"><span class="tic">🌱</span><div style="min-width:0;flex:1"><b>${esc(e.title)}</b><br><span class="xs muted">${esc(chT(u))} · ${esc(SUBJ[u.subj])}</span></div><button class="btn xs soft" data-act="startexp" data-title="${esc(e.title)}" data-topic="${esc(chT(u))}" data-look="${esc(e.question || "")}">Start</button></div>`,
    )
    .join("");
}
// the family's classes and routines: the weekly ones first, then by time of day
const evSorted = () =>
  (S.events || [])
    .slice()
    .sort((a, b) => (a.rep === "weekly" ? 0 : 1) - (b.rep === "weekly" ? 0 : 1) || toMins(a.start) - toMins(b.start));
// one class, outing or routine: how it reads, or its boxes while it is being changed
const evRow = (e) =>
  ui.ted === e.id
    ? `<div class="pk"><input class="inp" data-evf="title" data-id="${e.id}" value="${esc(e.title)}" aria-label="Name"><div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button aria-pressed="${(e.rep === "weekly" ? e.days : []).includes(d)}" data-act="evday" data-id="${e.id}" data-d="${d}">${DAYS3[d]}</button>`).join("")}</div><div class="row"><label class="xs">From <input class="inp" type="time" data-evf="start" data-id="${e.id}" value="${e.start || ""}" style="width:auto"></label><label class="xs">to <input class="inp" type="time" data-evf="end" data-id="${e.id}" value="${e.end || ""}" style="width:auto"></label></div><div class="whos">${[
        ["you", "Mine"],
        ["kid", S.child ? esc(S.child) + "'s" : "Child's"],
        ["both", "Together"],
      ]
        .map(
          ([k, n]) =>
            `<button type="button" aria-pressed="${e.who === k}" data-act="evwho" data-id="${e.id}" data-w="${k}">${n}</button>`,
        )
        .join(
          "",
        )}</div><div class="row"><button class="btn sm" data-act="ted" data-id="">Close</button><button class="link sm err" data-act="evdel" data-id="${e.id}">Remove</button></div></div>`
    : `<div class="pk ${e.start || isAway(e) ? "" : "warn"}"><span class="eyebrow">${esc(EVK[e.kind] || "Plan")}${e.src === "gcal" ? " · Google Calendar" : ""}</span><b>${esc(e.title)}</b><p class="sm">${esc(evLine(e))}${e.who === "kid" ? ` · ${esc(S.child || "child")} alone` : e.who === "both" ? " · together" : ""}</p>${e.start || isAway(e) ? "" : `<p class="xs err">Add a time so the day plan can work around it.</p>`}${e.src === "gcal" ? "" : `<div class="row"><button class="link sm" data-act="ted" data-id="${e.id}">Change</button>${gcAddBtn(e)}</div>`}</div>`;
// Planner → Plans added: what is still to come (classes, outings, appointments, reminders, to-dos)
function plansAdded() {
  const E = evSorted().filter((e) => (e.rep === "weekly" ? !(e.until < today) : !e.date || (e.to || e.date) >= today)),
    T = (S.todos || []).filter((t) => !t.done).sort((a, b) => ((a.date || "") < (b.date || "") ? -1 : 1));
  return `${E.length ? E.map(evRow).join("") : `<p class="note">Nothing coming up. Add a class, an outing, an appointment or a reminder above.</p>`}
   <span class="eyebrow">To-dos</span>${T.length ? `<div class="col" style="gap:8px">${T.map(tdRow).join("")}</div>` : `<p class="note">No open to-dos. Things you add without a time land here, like “buy chart paper”.</p>`}`;
}
// Planner → Past plans: outings and classes that have been, and to-dos that are done; an outing can become a place they went
function plansPast() {
  const E = evSorted().filter((e) => (e.rep === "weekly" ? e.until < today : e.date && (e.to || e.date) < today)),
    T = (S.todos || []).filter((t) => t.done);
  return E.length || T.length
    ? `${E.map((e) => `${evRow(e)}${e.kind === "outing" ? `<button class="link sm" data-act="lifeadd" data-k="went" data-title="${esc(e.title)}">+ Add the place they went</button>` : ""}`).join("")}${T.length ? `<div class="col" style="gap:8px">${T.map(tdRow).join("")}</div>` : ""}`
    : `<p class="note">Nothing yet. Plans that have passed come here.</p>`;
}
// what the family asked DeepKids to keep in mind, as the Planner and IAm read it when AI is used, without the child's name
const keepInMind = () =>
  (S.notes || []).length
    ? `\nThe family asked us to keep in mind:\n${S.notes
        .slice(-20)
        .map((n) => "- " + nameOut(n.text).slice(0, 300))
        .join("\n")}\n`
    : "";
// said where a parent agrees to AI, only when there is something to send. Only IAm is given what DeepKids knows of the child
const keepInMindSay = () =>
  (S.notes || []).length ? " The notes you asked DeepKids to keep in mind go along with it." : "";
const kidGoesToo = () =>
  " What DeepKids knows about how your child learns goes along too, never their name. You can see and correct it in Progress." +
  keepInMindSay();
// Planner → Notes you added through chat: what DeepKids keeps in mind, and what you said
function plansNotes() {
  const N = S.notes || [],
    L = (S.said || []).slice().reverse();
  return `${N.length ? N.map((n) => `<div class="pk"><p class="sm">${esc(n.text)}</p><p class="xs muted">${esc(fmt(n.date))}</p><div class="row"><button class="link sm err" data-act="notedel" data-id="${n.id}">Remove</button></div></div>`).join("") : `<p class="note">No notes.</p>`}
   ${L.length ? `<span class="eyebrow">What you said</span>${L.map((x) => `<details class="card"><summary><b class="sm">${esc(fmt(x.date))} · ${esc(new Date(x.at).toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" }))}</b><br><span class="sm">${esc(x.text.split("\n")[0].slice(0, 120))}</span></summary><div class="chat mt8"><div class="bub me">${esc(x.text).replace(/\n/g, "<br>")}</div>${(x.chat || []).map((c) => `<div class="bub cl">${esc(c.q)}</div><div class="bub me">${esc(c.a)}</div>`).join("")}</div>${x.added?.length ? `<p class="xs muted">Added to the plan:</p><ul class="sm">${x.added.map((a) => `<li>${esc(a)}</li>`).join("")}</ul>` : ""}</details>`).join("")}` : ""}`;
}
// the Planner's lists, each in its own fold (the sheet "told" shows the same)
const plansFolds = () =>
  planFold("Plans added", "Classes, outings, appointments, reminders and to-dos still to come", plansAdded(), true) +
  planFold("Past plans", "What has been", plansPast()) +
  planFold(
    "Notes you added through chat",
    "What DeepKids keeps in mind, and what you said. The Planner and IAm read the notes when you use AI.",
    plansNotes(),
  );
function toldView() {
  setSheetTitle("Your plans");
  return plansFolds();
}
const quizList = (k, n, Q) =>
  `<ol class="sm qzl">${Q.map((q, qi) => `<li><b>${esc(q.q)}</b><details><summary class="xs muted">Answer</summary><p class="sm">${esc(q.a)}</p></details>${quizBtns(k, n, qi, q)}</li>`).join("")}</ol>${((u) => (u ? stateCtl("qz", u, "q" + n) : ""))(unitByK(k))}`;
/* a worksheet's questions: how many there are, how many are answered, and the multiple-choice ones right */
function wsCount(k, W) {
  let tot = 0,
    ans = 0,
    mq = 0,
    mr = 0;
  W.forEach(([_, its], si) =>
    its.forEach((it, ii) => {
      tot++;
      const v = answerOf(k, si + "-" + ii);
      if (v !== undefined && v !== "" && !(typeof v === "object" && !Object.keys(v).length)) ans++;
      if (it.t === "mcq" && v !== undefined) {
        mq++;
        if (v === it.a) mr++;
      }
    }),
  );
  return { tot, ans, mq, mr };
}
function refParts(u, id) {
  const P = u.c?.p;
  if (!P) return [];
  return P.days.filter((d) => d.steps.some((s) => s.ref === id)).map((d) => d.n);
}
function openWork() {
  const seen = new Set([
      ...S.log.map((l) => l.key),
      ...Object.keys(S.progress || {}).filter((k) => (S.progress[k].sessions || 0) > 0),
    ]),
    us = [...seen].map(unitByK).filter(Boolean),
    O = { wsGoing: [], wsMissed: [], going: [], finish: [], soon: [], started: [], planned: [] },
    held = new Set();
  us.forEach((u) => {
    const P = u.c?.p,
      dn = done(u.k);
    (P?.worksheets || []).forEach((w) => {
      const k = u.k + "#" + w.id;
      if (taskDone(k, "ws")) return;
      const c = wsCount(k, w.sections);
      if (c.ans > 0) O.wsGoing.push({ u, w, ...c });
      else if ((w.day || 99) <= dn) O.wsMissed.push({ u, w, ...c });
    });
    if (u.c?.x?.wsd && !taskDone(u.k, "ws")) {
      const c = wsCount(u.k, u.c.x.wsd);
      if (c.ans > 0) O.wsGoing.push({ u, w: { id: "", title: "Chapter worksheet", tier: "" }, ...c });
    }
    [...(P?.experiments || []), ...(P?.activities || [])].forEach((e) => {
      const R = refParts(u, e.id);
      if (R.length < 2 || taskDone(u.k, e.id) || ["planned", "skip"].includes(weekSt()[u.k + "|" + e.id]?.st)) return;
      const a = R[0],
        z = R[R.length - 1];
      if (a <= dn && dn < z) {
        O.going.push({ u, e, a, z, next: R.find((r) => r > dn) });
        held.add(u.k + "|" + e.id);
      } else if (dn >= z) {
        O.finish.push({ u, e, a, z });
        held.add(u.k + "|" + e.id);
      }
    });
  });
  Object.entries(weekSt()).forEach(([key, w]) => {
    if (held.has(key) || w.st === "done") return;
    const j = key.lastIndexOf("|"),
      u = unitByK(key.slice(0, j));
    if (!u) return;
    const x = { u, id: key.slice(j + 1), w };
    if (w.st === "started") O.started.push(x);
    else if (w.st === "planned") O.planned.push(x);
  });
  S.subjects.forEach((s) =>
    schedule(s, 28).forEach((x) => {
      const P = x.u.c?.p;
      if (!P) return;
      [...(P.experiments || []), ...(P.activities || [])].forEach((e) => {
        const R = refParts(x.u, e.id);
        if (R.length >= 2 && R[0] === x.n && !taskDone(x.u.k, e.id) && !weekSt()[x.u.k + "|" + e.id])
          O.soon.push({ u: x.u, e, date: x.date, n: x.n, z: R[R.length - 1], prep: pkDay(x.u, x.n).prep || [] });
      });
    }),
  );
  O.soon.sort((a, b) => (a.date < b.date ? -1 : 1));
  return O;
}
function todoView() {
  setSheetTitle("To finish");
  const O = openWork(),
    ex = (S.exps || []).filter((e) => !e.closed),
    wsRow = (x, miss) =>
      `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · ${esc(SUBJ[x.u.subj])}</span><b>${esc(x.w.title)}${x.w.tier ? ` <span class="xs muted">(${esc(TIER[x.w.tier] || "")})</span>` : ""}</b><p class="xs muted">${miss ? `Planned for Part ${x.w.day}, which you've done · not started` : `${x.ans} of ${x.tot} questions answered`}</p><div class="row"><button class="btn accent sm" data-act="ws" data-k="${x.u.k}" ${x.w.id ? `data-w="${esc(x.w.id)}"` : ""}>${miss ? "Start it" : "Continue"}</button></div></div>`;
  const sec = (t, n, body, empty) =>
      `<section class="sec"><div class="sech"><h3 class="heading">${t}</h3><span class="pill">${n}</span></div>${n ? body : `<p class="xs muted">${empty}</p>`}</section>`,
    wkRow = (x) =>
      `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · ${esc(SUBJ[x.u.subj])}</span><b>${esc(x.w.title || wkTitle(x.u, x.id, ""))}</b>${taskLine(x.u, x.id, x.w.title)}<div class="row"><button class="link xs" data-act="chapter" data-k="${x.u.k}" data-t="lab">Open in the chapter</button></div></div>`;
  let h = `<p class="sm muted">Everything left open, in one place. Tick things off where they are, or open them from here.</p><button class="link self-start" data-act="folder">Work folder: everything finished, with answers →</button>`;
  h += sec("Worksheets started", O.wsGoing.length, O.wsGoing.map((x) => wsRow(x, false)).join(""), "None half-done.");
  h += sec(
    "Worksheets missed",
    O.wsMissed.length,
    O.wsMissed.map((x) => wsRow(x, true)).join(""),
    "No worksheets left behind from finished parts.",
  );
  h += sec(
    "Projects underway",
    O.going.length + O.started.length + ex.length + O.finish.length,
    [
      ...O.started.map(wkRow),
      ...O.going.map(
        (x) =>
          `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · Parts ${x.a}–${x.z}</span><b>${esc(x.e.title)}</b><p class="xs muted">Runs from Part ${x.a}. Next check-in: Part ${x.next}.</p>${taskLine(x.u, x.e.id, x.e.title)}</div>`,
      ),
      ...O.finish.map(
        (x) =>
          `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · Parts ${x.a}–${x.z}</span><b>${esc(x.e.title)}</b><p class="xs muted">All its parts are done. Mark it finished when the result is recorded.</p>${taskLine(x.u, x.e.id, x.e.title)}</div>`,
      ),
      ...ex.map((e) => {
        const day = Math.round((parse(today) - parse(e.start)) / 864e5) + 1,
          c = e.checks.includes(today);
        return `<div class="pk"><span class="eyebrow">Tracking daily · day ${day}</span><b>${esc(e.title)}</b><p class="xs muted">${esc(e.topic || "")}${c ? " · checked today" : ""}</p><div class="row"><button class="btn soft sm" data-act="check" data-e="${e.id}">${c ? "Checked today ✓" : "Check today"}</button>${doneBtn(false, `data-act="close" data-e="${e.id}"`)}</div></div>`;
      }),
    ].join(""),
    "No projects running right now.",
  );
  h += sec(
    "Your pipeline",
    O.planned.length,
    O.planned.map(wkRow).join(""),
    "Nothing saved for later. Tap “+ Pipeline” on any activity, experiment or project to keep it here.",
  );
  h += sec(
    "Projects coming up",
    O.soon.length,
    O.soon
      .map(
        (x) =>
          `<div class="pk"><span class="eyebrow">${esc(fmt(x.date))} · ${esc(chT(x.u))} · ${x.z > x.n ? `Parts ${x.n}–${x.z}` : `Part ${x.n}`}</span><b>${esc(x.e.title)}</b>${x.e.time ? `<p class="xs muted">${esc(x.e.time)}</p>` : ""}${x.e.need?.length ? `<p class="xs"><b>Get ready:</b> ${x.e.need.map(esc).join(", ")}</p>` : ""}${x.prep.map((q) => `<p class="xs"><b>Prep (${esc(q.when)}):</b> ${esc(q.task)}</p>`).join("")}${taskLine(x.u, x.e.id, x.e.title)}</div>`,
      )
      .join(""),
    "Nothing multi-part starts in the next four weeks.",
  );
  return h;
}
const PLAN_TITLES = {
  events: "Classes, outings and to-dos",
  calendar: "Bring in your calendars",
  day: "Your day",
  pace: "Pace",
  asks: "DeepKids asks",
};
function plView() {
  const p = ui.sheet.p;
  setSheetTitle(PLAN_TITLES[p] || "Planner");
  if (p === "calendar") return calendarCard();
  return plPart(p) || `<p class="note">Nothing here yet.</p>`;
}
function plPart(p) {
  let h = "";
  if (p === "asks") {
    const Q = askList();
    if (Q.length)
      h += `<section class="sec"><div class="sech"><h3>DeepKids asks</h3></div><div class="col" style="gap:8px">${Q.map(([q, id, kind]) => `<div class="askitem"><button class="askq" data-act="askq" data-a="${id}" data-k="${kind}" aria-expanded="${ui.askOpen === id}">${blob("var(--sun)", 8, "wow", "", 'width="34" height="34"')}<span>${q}</span>${icon("next")}</button>${ui.askOpen === id ? `<div class="askbox">${askAnswer(id, kind)}</div>` : ""}</div>`).join("")}</div></section>`;
  }
  if (p === "events") {
    const evs = S.events || [],
      tds = (S.todos || []).filter((x) => !x.done);
    h += `<section class="sec"><div class="sech"><h3>Classes, outings and to-dos</h3><button class="link" data-act="toplan">+ Add</button></div>${evs.length || tds.length ? `<div class="tt">${evs.map((e) => `<div class="tcard ${e.kind === "outing" ? "r-out" : "r-" + e.who}"><span class="ic">${icon("event")}</span><span class="m"><b>${esc(e.title)}</b><span>${clock(toMins(e.start))} · ${e.rep === "weekly" ? "every " + e.days.map((d) => DAYN[d]).join(", ") : fmt(e.date)} · ${ROLE[e.kind === "outing" ? "out" : e.who]}</span></span><button class="iconbtn" style="width:38px;height:38px" data-act="delev" data-e="${e.id}" aria-label="Remove ${esc(e.title)}">${icon("close")}</button></div>`).join("")}${tds.map((x) => `<div class="tcard r-${x.who}"><span class="ic">${icon("prep")}</span><span class="m"><b>${esc(x.title)}</b><span>${fmt(x.date)} · any time · ${ROLE[x.who]}</span></span><button class="iconbtn" style="width:38px;height:38px" data-act="tododel" data-t="${x.id}" aria-label="Remove ${esc(x.title)}">${icon("close")}</button></div>`).join("")}</div>` : `<p class="note">Nothing yet. Type them in “Plan your days” above, or add them by hand.</p>`}</section>`;
  }
  return h;
}
const qPos = (u) => lessonOrder(u.subj).findIndex((z) => z.k === u.k) + 1;
const PLAN_VIEWS = { year: "Year", month: "Month", week: "Week" };
function firstDates() {
  const m = {};
  S.subjects.forEach((s) =>
    schedule(s, 400).forEach((x) => {
      if (!m[x.u.k]) m[x.u.k] = x.date;
    }),
  );
  S.log.forEach((l) => {
    if (!m[l.key] || l.date < m[l.key]) m[l.key] = l.date;
  });
  return m;
}
/* The year in words: month by month, each month's weeks, and what each week covers in each subject (with the parts).
   This month opens by itself. */
function yearList(m0) {
  const M = [...Array(12)].map((_, i) => new Date(m0.getFullYear(), m0.getMonth() + i, 1)),
    key = (d) => d.getFullYear() * 12 + d.getMonth(),
    now = key(parse(today)),
    all = S.subjects.flatMap((s) => schedule(s, 400)),
    wk = (d) => addDays(d, -((parse(d).getDay() + 6) % 7));
  return `<section class="yearlist">${M.map((md) => {
    const inM = all.filter((x) => key(parse(x.date)) === key(md));
    if (!inM.length) return "";
    const weeks = [...new Set(inM.map((x) => wk(x.date)))].sort();
    return `<details ${key(md) === now ? "open" : ""}><summary><b>${md.toLocaleString("en-IN", { month: "long", year: "numeric" })}</b> <span class="xs muted">${new Set(inM.map((x) => x.u.k)).size} topics</span></summary>${weeks
      .map((w) => {
        const W = inM.filter((x) => wk(x.date) === w);
        return `<div class="ylweek"><span class="eyebrow">Week of ${fmt(w)}</span>${S.subjects
          .map((s) => {
            const T = new Map();
            W.filter((x) => x.subj === s).forEach((x) => T.set(x.u.k, [...(T.get(x.u.k) || []), x]));
            return [...T.values()]
              .map((L) => {
                const u = L[0].u,
                  parts = L.length === 1 ? `part ${L[0].n}` : `parts ${L[0].n}–${L[L.length - 1].n}`;
                return `<button class="plain ylrow ${subjClass(s)}" data-act="chapter" data-k="${u.k}">${esc(chT(u))} <span class="xs muted">· ${SUBJ[s]} · ${parts} of ${L[0].tot}</span></button>`;
              })
              .join("");
          })
          .join("")}</div>`;
      })
      .join("")}</details>`;
  }).join("")}</section>`;
}
function yearOrbit() {
  const W = 360,
    c = 180,
    fd = firstDates(),
    st0 = parse([S.start, ...S.log.map((l) => l.date)].sort()[0] || today);
  const m0 = new Date(st0.getFullYear(), st0.getMonth(), 1);
  const ang = (ds) => {
    const d = parse(ds);
    return (
      (((d.getFullYear() - m0.getFullYear()) * 12 + d.getMonth() - m0.getMonth() + (d.getDate() - 1) / 31) / 12) *
        Math.PI *
        2 -
      Math.PI / 2
    );
  };
  const pt = (a, r) => [c + Math.cos(a) * r, c + Math.sin(a) * r];
  let o = "";
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2 - Math.PI / 2,
      [x, y] = pt(a + Math.PI / 12, 166),
      [x1, y1] = pt(a, 52),
      [x2, y2] = pt(a, 156),
      md = new Date(m0.getFullYear(), m0.getMonth() + i, 1);
    o += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="2 5"/><text x="${x}" y="${y + 4}" text-anchor="middle" font-family="Fredoka,sans-serif" font-size="11" font-weight="600" fill="var(--muted)">${md.toLocaleDateString(undefined, { month: "short" })}</text>`;
  }
  S.subjects.forEach((s, i) => {
    const r = 66 + i * 24;
    o += `<circle class="ringbg ${subjClass(s)}" cx="${c}" cy="${c}" r="${r}" fill="none" stroke-width="10"/>`;
    plannedUnits(s).forEach((u) => {
      const d = fd[u.k];
      if (!d) return;
      const a = ang(d);
      if (a > Math.PI * 1.5) return;
      const [x, y] = pt(a, r),
        cs = statusOf(u.k),
        dn = rank[cs] >= 2,
        lr = cs === "learning";
      o += `<g class="${subjClass(s)} bead ${lr ? "pulse" : ""}" data-act="orbit" data-k="${u.k}" role="button" aria-label="${esc(u.title)}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${lr ? 7.5 : 6}" fill="${dn || lr ? "var(--c)" : "var(--surface)"}" stroke="var(--c)" stroke-width="2.5"/>${dn ? `<path d="M${(x - 3).toFixed(1)} ${y.toFixed(1)}l2 2 4-4" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>` : ""}</g>`;
    });
  });
  const [nx, ny] = pt(ang(today), 158);
  o += `<line class="orbnow" x1="${c}" y1="${c}" x2="${nx.toFixed(1)}" y2="${ny.toFixed(1)}" stroke="var(--tang)" stroke-width="2.5" stroke-linecap="round"/><circle class="orbnow" cx="${nx.toFixed(1)}" cy="${ny.toFixed(1)}" r="5" fill="var(--tang)"/>`;
  return `<div class="orbitwide"><div><div class="orbit"><svg viewBox="0 0 ${W} ${W}" role="img" aria-label="The year's plan as orbits">${o}${kidBlob("bob", "happy", `x="${c - 26}" y="${c - 26}" width="52" height="52"`)}</svg></div>${calLegend()}<p class="xs muted center">Each ring is a subject; each bead is a topic, in the month it starts. The red line is today. Tap a bead to see it.</p></div><aside class="orbitinfo" id="orbitInfo">${orbitInfo(null)}</aside></div>${yearList(m0)}`;
}
// the box beside the year picture: the unit under the pointer, on a wide screen
// the unit pointed at or tapped on the year's rings: its picture, subject, first line, when it starts, and how to open it
function orbitInfo(k) {
  const u = k && unitByK(k);
  if (!u) return `<p class="sm muted">Point at a dot, or tap it, to see the unit here, with its picture.</p>`;
  const d = firstDates()[k],
    n = sessionsFor(u);
  return `<div class="orbitcard ${subjClass(u.subj)}"><span class="oimg"><img src="${esc(lessonPic(u))}" alt="" loading="lazy"></span><span class="stag">${esc(SUBJ[u.subj] || "")}</span><h3 class="heading">${esc(chT(u))}</h3><p class="sm muted">${esc(firstSentence(summaryOf(u)))}</p><p class="xs">${STATUS[statusOf(k)]}${d ? ` · starts ${fmt(d)}` : ""} · ${n} session${n === 1 ? "" : "s"}</p><button class="btn sm" data-act="chapter" data-k="${esc(k)}">Open</button></div>`;
}
function orbitHover(e) {
  const g = e.target.closest?.(".bead[data-k]"),
    box = document.getElementById("orbitInfo");
  if (!box) return;
  // a tapped dot stays in the box while the pointer crosses the others on its way to Open
  if (!e.target.closest?.(".orbit")) delete box.dataset.held;
  if (g && !box.dataset.held) box.innerHTML = orbitInfo(g.dataset.k);
}
function sessMap() {
  const by = {};
  S.subjects.forEach((s) =>
    schedule(s, 120).forEach((x) =>
      (by[x.date] = by[x.date] || []).push({ s: x.subj, t: chT(x.u), k: x.u.k, n: x.n, tot: x.tot }),
    ),
  );
  // lessons the family chose for a day come first in it, as lessonsOn has them
  Object.keys(S.now || {})
    .filter((d) => d >= today)
    .forEach((d) =>
      nowUnits(d).forEach((u) => {
        const L = (by[d] ||= []),
          i = L.findIndex((x) => x.k === u.k),
          tot = sessionsFor(u);
        if (d === today && S.log.some((l) => l.date === d && l.key === u.k)) return;
        L.unshift(i >= 0 ? L.splice(i, 1)[0] : { s: u.subj, t: chT(u), k: u.k, n: nextPart(u, tot), tot });
      }),
    );
  S.log.forEach((l) => {
    if (l.date <= today)
      (by[l.date] = by[l.date] || []).push({ s: l.subj, t: l.title, k: unitByK(l.key) && l.key, done: 1 });
  });
  // a lesson worked on for part of its time is not ticked off, but the day still shows it
  const F = fxSt();
  new Set([...Object.keys(F.day), ...Object.keys(F.done)]).forEach((id) => {
    const u = unitBy("unit|" + id);
    if (!u) return;
    fxWorkedDays(id).forEach((d) => {
      if (d > today || by[d]?.some((x) => x.k === u.k)) return;
      const mins = Math.round((F.day[id]?.[d] || 0) / 60);
      (by[d] = by[d] || []).push({ s: u.subj, t: chT(u), k: u.k, done: 1, some: mins ? hmin(mins) : "worked on" });
    });
  });
  return by;
}
// one lesson on a day: a card with its picture on the laptop's board, a line elsewhere
function dayLesson(x, board) {
  const part = `${SUBJ[x.s]}${x.some ? ` · ${x.some}` : x.n ? ` · part ${x.n} of ${x.tot}` : ""}`,
    name = (x.done && !x.some ? "✓ " : "") + esc(x.t);
  return board && x.k
    ? `<div class="wcard ${subjClass(x.s)}" data-k="${esc(x.k)}"><img src="${esc(lessonPic(unitByK(x.k)))}" alt="" loading="lazy">${x.done ? "" : `<span class="dh" aria-label="Drag to another day">⠿</span>`}<button class="plain" data-act="chapter" data-k="${esc(x.k)}"><b>${name}</b><span class="xs muted">${part}</span></button></div>`
    : `<button class="plain wrow ${subjClass(x.s)} ${x.done ? "ok" : ""}" ${x.k ? `data-act="chapter" data-k="${esc(x.k)}"` : ""}>${name} <span class="xs muted">· ${part}</span></button>`;
}
// the same key under every calendar view: one colour per subject, everywhere in the app
const calLegend = () =>
  `<div class="callegend">${S.subjects.map((s) => `<span class="${subjClass(s)}"><i></i>${SUBJ[s]}</span>`).join("")}<span><i class="todo" style="--c:var(--muted)"></i>planned</span><span><i style="--c:var(--muted)"></i>done</span><span><i class="dia"></i>class or outing</span></div>`;
function monthView() {
  const by = sessMap(),
    b = new Date(parse(today));
  b.setDate(1);
  b.setMonth(b.getMonth() + (ui.pm || 0));
  const m = b.getMonth(),
    start = new Date(b);
  start.setDate(1 - ((b.getDay() + 6) % 7));
  let rows = "";
  for (let w = 0; w < 6; w++) {
    let cells = "";
    for (let i = 0; i < 7; i++) {
      const d = new Date(start);
      d.setDate(start.getDate() + w * 7 + i);
      const ds = iso(d),
        inM = d.getMonth() === m,
        L = by[ds] || [],
        ev = eventsOn(ds).length;
      cells += `<button class="mday ${inM ? "" : "out"} ${ds === today ? "today" : ""}" data-act="pday" data-d="${ds}"><b>${d.getDate()}</b><span class="beads">${L.map((x) => `<i class="${subjClass(x.s)} ${x.done ? "ok" : ""}"></i>`).join("")}${ev ? `<i class="ev"></i>` : ""}</span></button>`;
    }
    rows += `<div class="mrow">${cells}</div>`;
    if (new Date(start.getFullYear(), start.getMonth(), start.getDate() + (w + 1) * 7).getMonth() !== m && w >= 3)
      break;
  }
  return `<div class="pager"><button class="iconbtn" data-act="pmon" data-d="-1" aria-label="Previous month">${icon("back")}</button><h3 class="heading">${b.toLocaleDateString(undefined, { month: "long", year: "numeric" })}</h3><button class="iconbtn" data-act="pmon" data-d="1" aria-label="Next month">${icon("next")}</button></div><div class="mhead">${["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].map((x) => `<span>${x}</span>`).join("")}</div><div class="month">${rows}</div>${calLegend()}<p class="xs muted center">Tap a day to see it.</p>`;
}
/* On a wide screen a lesson is moved by its handle from one day of the week to another. Lessons keep to their subject's days, so
   it takes the turn of the lesson that is there */
function weekDrag(e) {
  const h = e.target.closest(".wkboard .dh");
  if (!h) return;
  e.preventDefault();
  const card = h.closest(".wcard"),
    from = card.closest(".wday"),
    dayAt = (v) => document.elementFromPoint(v.clientX, v.clientY)?.closest(".wday"),
    move = (v) => {
      card.style.translate = `${v.clientX - e.clientX}px ${v.clientY - e.clientY}px`;
      document.querySelectorAll(".wday.over").forEach((d) => d.classList.remove("over"));
      dayAt(v)?.classList.add("over");
    },
    end = (v) => {
      document.removeEventListener("pointermove", move);
      ["pointerup", "pointercancel"].forEach((n) => document.removeEventListener(n, end));
      const to = v.type === "pointerup" && dayAt(v);
      card.classList.remove("drag");
      card.style.translate = "";
      document.querySelectorAll(".wday.over").forEach((d) => d.classList.remove("over"));
      if (to && to !== from) weekDrop(card.dataset.k, from.dataset.d, to.dataset.d);
    };
  card.classList.add("drag");
  document.addEventListener("pointermove", move);
  ["pointerup", "pointercancel"].forEach((n) => document.addEventListener(n, end));
}
function weekDrop(k, from, to) {
  const u = unitByK(k),
    s = u.subj,
    day = DAYFULL[parse(to).getDay()],
    there = to >= today && (sessMap()[to] || []).find((x) => x.s === s && !x.done && x.k !== k);
  if (!there) {
    sfx("no");
    return toast(to < today ? "That day has passed" : `No other ${SUBJ[s]} lesson on ${day} to change places with`);
  }
  const L = lessonOrder(s)
      .map((x) => x.k)
      .filter((x) => x !== k),
    at = L.indexOf(there.k) + (to > from || there.n > 1 ? 1 : 0); // a lesson already on its way is finished first
  L.splice(at, 0, k);
  sfx("flip");
  setOrder(
    "les",
    s,
    L.slice(0, at + 1).map((x) => "les:" + x),
  );
  const first = Object.entries(sessMap())
    .filter(([, X]) => X.some((x) => x.k === k && !x.done))
    .map(([d]) => d)
    .sort()[0];
  toast(`${chT(u)} starts on ${fmt(first || to)}${first > to ? `, after ${there.t}` : ""}`, 3500);
}
// The week: a list, one day under the other, each lesson with its part; on a wide screen a board, the days side by side
function weekView() {
  const by = sessMap(),
    m = parse(monday());
  m.setDate(m.getDate() + 7 * (ui.week || 0));
  const days = [...Array(7)].map((_, i) => {
    const d = new Date(m);
    d.setDate(m.getDate() + i);
    return iso(d);
  });
  const board = TWOMQ.matches;
  return `<div class="pager"><button class="iconbtn" data-act="wk2" data-d="-1" aria-label="Previous week">${icon("back")}</button><h3 class="heading">${ui.week ? "Week of " + fmt(days[0]) : "This week"}</h3><button class="iconbtn" data-act="wk2" data-d="1" aria-label="Next week">${icon("next")}</button></div><div class="weeklist${board ? " wkboard" : ""}">${days
    .map((d) => {
      const L = by[d] || [],
        ev = eventsOn(d),
        td = todosOn(d).filter((x) => !x.done),
        empty = !L.length && !ev.length && !td.length;
      return `<div class="wday ${d === today ? "today" : ""}" data-d="${d}"><button class="plain wdayh" data-act="pday" data-d="${d}"><b>${DAYFULL[parse(d).getDay()]}</b> <span class="xs muted">${board ? parse(d).toLocaleDateString("en-IN", { day: "numeric", month: "short" }) : fmt(d)}${d === today ? " · today" : ""}</span></button>${L.map((x) => dayLesson(x, board)).join("")}${ev.map((e) => `<span class="wrow r-out">◆ ${e.start ? clock(toMins(e.start)) + " " : ""}${esc(e.title)}</span>`).join("")}${td.map((x) => `<span class="wrow r-you">☐ ${esc(x.title)}</span>`).join("")}${empty ? `<span class="xs muted">${d < (S.start || today) ? "Before your plan began" : d < today ? "Nothing recorded" : "Free day"}</span>` : ""}</div>`;
    })
    .join("")}</div>${calLegend()}`;
}
function dayView() {
  const d = ui.pday || today,
    some = (d < today && sessMap()[d]?.filter((x) => x.some)) || [];
  return `${ui.pv === "day" ? `<button class="link sm" data-act="pv" data-v="month">‹ Back to the month</button>` : ""}<div class="pager"><button class="iconbtn" data-act="pdd" data-d="-1" aria-label="Previous day">${icon("back")}</button><h3 class="heading">${d === today ? "Today" : fmt(d)}</h3><button class="iconbtn" data-act="pdd" data-d="1" aria-label="Next day">${icon("next")}</button></div>${some.map((x) => dayLesson(x)).join("")}${some.length && !dayPlan(d).length ? "" : timeline(d)}`;
}
// questions DeepKids asks: [text, id, what answering opens]. Each is answered right under it, then it goes away
function askList() {
  const Q = [],
    done = S.asked || {},
    add = (q, id, kind) => done[id] || Q.push([q, id, kind]);
  if (!S.parent?.name) add("What should we call you?", "name", "parent");
  if (!(S.events || []).some((e) => e.kind === "class" || e.kind === "online"))
    add(
      `Does ${esc(S.child || "your child")} go to any classes or tuitions? Tell us the days and times.`,
      "classes",
      "class",
    );
  if (!(S.alarm || {}).time && !S.day?.wake) add("When do you usually wake up?", "wake", "parent");
  add("Any holidays, trips or family events coming up this month?", "trips", "outing");
  if (boardsOn().includes("nios")) add("Are you planning to register for NIOS exams this year?", "nios", "remind");
  add(`What does ${esc(S.child || "your child")} love doing these days?`, "loves", "interest");
  return Q.slice(0, 3);
}
// the answer, under the question: a form for the kind of thing it asks about
function askAnswer(id, kind) {
  if (kind === "remind" && !ui.askYes)
    return `<div class="row"><button class="btn sm" data-act="askyes">Yes, remind me</button><button class="btn soft sm" data-act="askskip" data-a="${id}">Not this year</button></div>`;
  return `${quickAdd(today, true)}<button class="link xs" data-act="askskip" data-a="${id}">Not now</button>`;
}
// "Type or speak": write plans in a sentence or send a photo of a timetable, and DeepKids sorts them into the plan
function dumpCard() {
  const D_ = ui.dump || {};
  if (!fxAIOn())
    return `<button class="dumpline" data-act="plus" data-r="chat">${iamFace("mini")}<span class="dlt">Add by chatting with IAm</span><span class="dlplus">🔒 AI</span></button>`;
  return `<div class="dump"><p class="xs muted">Type or speak your plans, or send a photo of a timetable. DeepKids adds them to your plan.</p>
   ${D_.chat?.length || D_.items ? `<div class="chat">${D_.text ? `<div class="bub me">${esc(D_.text.split("\n")[0].slice(0, 200))}${D_.text.includes("\n") ? "…" : ""}</div>` : ""}</div>` : ""}
   ${D_.items ? `<div class="col" style="gap:8px"><span class="xs muted">Here's what we found. Untick anything that's wrong.</span>${D_.items.map((it, i) => `<div class="parsed ${it.keep ? "" : "off"}"><button class="ck ${it.keep ? "on" : ""}" data-act="dkeep" data-i="${i}" aria-label="Keep">${icon("check")}</button><div><input class="ptitle" data-pi="${i}" value="${esc(it.title)}" maxlength="80" aria-label="Name (tap to change)"><p class="xs muted">${esc(parsedLine(it))}</p></div><button class="pill" data-act="dwho" data-i="${i}">${it.type === "have" ? "We have it" : it.type === "interest" ? "Interest" : ROLE[it.who] || "For you"}</button></div>`).join("")}${dumpChat(D_)}<div class="row"><button class="btn green" data-act="dadd">${icon("check")}Add ${D_.items.filter((x) => x.keep).length} to my plan</button><button class="btn line sm" data-act="dclear">Clear</button></div></div>` : dumpChat(D_)}
   ${D_.err ? `<p class="sm err">${esc(D_.err)}</p>` : ""}
   ${needAICard(D_)}
   ${D_.files?.length ? `<div class="row" style="gap:6px"><span class="chip" style="pointer-events:none">${icon("plus")}${D_.files.length} photo${D_.files.length > 1 ? "s" : ""} attached</span><button class="link xs" data-act="dnofiles">Remove</button></div>` : ""}
   <div class="composer tall ${D_.busy ? "busy" : ""}">${IMGOK && SAMPLE ? `<label class="cbtn" aria-label="Add a photo or screenshot">📷<input type="file" id="dumpImg" accept="image/*" multiple hidden></label>` : lockBtn("photo", "cbtn", "📷")}<textarea class="inp" id="dumpText" rows="3" placeholder="${D_.items || D_.chat?.length ? "Add more…" : "Swimming every Tue and Thu, 5 to 6 pm"}">${esc(D_.items ? "" : D_.text || "")}</textarea><button class="send" data-act="dump" aria-label="Sort it into my plan" ${D_.busy ? "disabled" : ""}>${D_.busy ? `<span class="dots"><i></i><i></i><i></i></span>` : icon("next")}</button></div>
   ${D_.busy ? `<p class="xs muted">Reading it and putting it on your plan…</p>` : ""}
   ${SAMPLE ? "" : `<p class="xs muted">Read on this phone, however long: classes, trips, times, days, dates, rest, to-dos and things you own. Reading a photo 📷 uses AI credits.</p>`}
</div>`;
}
// a found item's name can be changed before it goes in
function ptitleInput(e) {
  const t = e.target.closest?.(".ptitle");
  if (t && ui.dump?.items?.[+t.dataset.pi]) ui.dump.items[+t.dataset.pi].title = t.value.trim().slice(0, 80);
}
function parsedLine(it) {
  if (it.type === "have") return "Library · " + (it.category || "other");
  if (it.type === "interest") return "An interest · linked to topics, not put on the calendar";
  if (it.type === "did" || it.type === "said") return "Learning from life · " + fmt(it.date || today);
  if (it.type === "update") {
    const e = (S.events || []).find((z) => z.id === it.id);
    return (
      "Change" +
      (e ? ` “${e.title}”` : "") +
      ": " +
      [
        it.days?.length ? dayList(it.days) : "",
        it.start ? clock(toMins(it.start)) + (it.end ? "–" + clock(toMins(it.end)) : "") : "",
      ]
        .filter(Boolean)
        .join(" · ")
    );
  }
  const when = whenSay(it) || "Today",
    clk = it.start ? ", " + clock(toMins(it.start)) : "";
  if (it.type === "cancel") return `Cancelled: ${when}. The rest stay as they are`;
  if (it.type === "stop") return `Stops for good from ${when}`;
  if (it.type === "off") return `${when} · lessons wait, then carry on`;
  if (it.type === "move")
    return `This one time: ${it.to === it.date ? "" : `${fmt(it.date)} moves to `}${fmt(it.to)}${clk}`;
  return [
    it.type === "tuition" ? "class" : it.type,
    when,
    it.start
      ? clock(toMins(it.start)) + (it.end ? "–" + clock(toMins(it.end)) : "")
      : it.type === "todo" || it.type === "note"
        ? ""
        : isAway(it)
          ? "all day · lessons wait, then carry on"
          : "time not set",
    it.note,
  ]
    .filter(Boolean)
    .join(" · ");
}
// One part of the Plan screen; the tabs below put these together
function planPart(k) {
  const v = ui.pv || "week";
  // adding to the plan: one card, picking what it is or typing it (Plus); then DeepKids' questions and everything you've added
  if (k === "add") {
    const Q = askList();
    return (
      `<div class="plangrid"><section class="sec"><div class="card"><h3 class="heading">Add to your plan</h3><p class="xs muted">Classes, outings, to-dos, reminders. Two ways to add them:</p><div class="seg addmode">${[
        ["pick", "Quick add"],
        ["say", "Type or speak"],
      ]
        .map(
          ([m, n]) =>
            `<button aria-pressed="${(ui.addmode || "pick") === m}" data-act="addmode" data-m="${m}">${n}</button>`,
        )
        .join(
          "",
        )}</div>${ui.addmode === "say" ? dumpCard() : ui.askOpen ? `<p class="xs muted">Answering a question below.</p>` : quickAdd(ui.pday || today)}</div></section>` +
      `<div class="plancol">${Q.length ? plPart("asks") : ""}</div></div>`
    );
  }
  // how the plan is made: times, subjects, levels, pace and the refresher (Plan settings)
  if (k === "cal")
    return `<section class="sec"><div class="seg">${Object.entries(PLAN_VIEWS)
      .map(([kk, nm]) => `<button aria-pressed="${v === kk}" data-act="pv" data-v="${kk}">${nm}</button>`)
      .join(
        "",
      )}</div>${v === "month" ? `<div class="monthwide"><div>${monthView()}</div><div class="monthday">${dayView()}</div></div>` : { year: yearOrbit, week: weekView, day: dayView }[v]()}</section>`;
  if (k === "queue")
    return (
      queuesView() +
      ((WORK_TYPES[ui.tq] ? ui.tq : "les") === "les"
        ? `<section class="sec"><button class="link self-start" data-act="pacego">Pace and class for each subject →</button></section>`
        : "")
    );
  if (k === "pending") return newView();
  return goingView();
}
/* Shopping: everything the planned lessons need, for tomorrow, the week, the month or the year. The same thing needed by
   several lessons is one line. Ticking it ticks it in the prep lists too. */
const SHOPR = {
  tomorrow: ["Tomorrow", 1],
  week: ["This week", 7],
  next: ["Next week", 14],
  month: ["This month", 31],
  year: ["This year", 366],
};
// "paper and a pencil, for the table" and "a sheet of paper and a pencil, for the mat" are one line: what is needed, not what for
const shopName = (name) => name.replace(/(\s*,\s+(to|so that|for (the|a)) |\s+for (the|a) ).*$/i, ""); // what it is for is left off
const shopKey = (name) =>
  shopName(name)
    .toLowerCase()
    .replace(/\(.*?\)/g, "")
    .replace(/\b(a|an|the|some|sheets? of)\b/g, " ")
    .replace(/\s+/g, " ")
    .trim();
// Unschooling plans two units a day a week ahead, so it has no month or year
const shopRanges = () => Object.entries(SHOPR).filter(([k]) => !S.unschool || k === "tomorrow" || k === "week");
function shopItems(r) {
  const [, days] = SHOPR[r],
    from = r === "tomorrow" ? addDays(today, 1) : r === "next" ? addDays(today, 8) : today,
    to = addDays(today, days),
    G = new Map();
  [
    ...S.subjects.flatMap((s) => schedule(s, days + 1)),
    ...Array.from({ length: days + 1 }, (_, i) => sideSessions(addDays(today, i))).flat(),
  ].forEach((x) => {
    if (x.date < from || x.date > to) return;
    prepFor(x.u, x.n, x.tot).forEach((p) => {
      if (LEARNK.has(p.kind) || p.kind === "print") return;
      const name = shopName(p.task.replace(/^(Get|Gather):? /, "")),
        key = shopKey(name) || name.toLowerCase(),
        g = G.get(key) || { name, url: p.url, buy: false, ids: [], got: true, first: x.date, lessons: new Set() };
      g.ids.push(p.id);
      g.got = g.got && prepGot(p);
      g.buy = g.buy || p.kind === "buy";
      g.lessons.add(chT(x.u));
      G.set(key, g);
    });
  });
  return [...G.values()];
}
function shopView() {
  const r = shopRanges().some(([k]) => k === ui.shopr) ? ui.shopr : "week",
    L = shopItems(r),
    row = (g) =>
      `<div class="shoprow ${g.got ? "done" : ""}"><button class="ckb" data-act="shoptick" data-ids="${esc(g.ids.join("~"))}" aria-pressed="${g.got}" aria-label="${g.got ? "Got it" : "Mark as got"}: ${esc(g.name)}">${icon("check")}</button><div><b>${esc(g.name)}</b><p class="xs muted">${fmt(g.first)} · ${esc([...g.lessons].slice(0, 2).join(", "))}${g.lessons.size > 2 ? ` and ${g.lessons.size - 2} more` : ""}</p></div>${g.buy ? `<a class="btn soft xs" href="${esc(g.url || AZ(g.name.replace(/\s*\(.*\)$/, "")))}" target="_blank" rel="noopener">🛒 Shop</a>` : ""}</div>`,
    buy = L.filter((g) => g.buy),
    home = L.filter((g) => !g.buy),
    left = L.filter((g) => !g.got),
    kind =
      ui.shopk === "home" && home.length
        ? "home"
        : ui.shopk === "buy" && buy.length
          ? "buy"
          : buy.length
            ? "buy"
            : "home";
  return `<section class="sec"><p class="sm muted">Everything your lessons need, so you can shop once. Tick what you have; it ticks off in the daily prep too. Things on your HomeShelf are ticked already.</p><div class="seg">${shopRanges()
    .map(([k, [n]]) => `<button aria-pressed="${r === k}" data-act="shopr" data-r="${k}">${n}</button>`)
    .join("")}</div></section>
   <section class="sec">${
     L.length
       ? `<div class="seg">${[
           ["buy", "To buy", buy],
           ["home", "To gather", home],
         ]
           .map(
             ([k, n, G]) =>
               `<button aria-pressed="${kind === k}" data-act="shopk" data-k="${k}">${n} · ${G.filter((g) => !g.got).length} left</button>`,
           )
           .join(
             "",
           )}</div><div class="card" style="gap:0">${(kind === "buy" ? buy : home).map(row).join("") || `<p class="note">Nothing here for ${SHOPR[r][0].toLowerCase()}.</p>`}</div>
   ${left.length ? `<div class="row"><button class="btn sm" data-act="shopcopy" data-r="${r}">Copy the list</button></div><p class="xs muted">Paste it into WhatsApp, BigBasket or Amazon. Each 🛒 opens that item on Amazon, to add to your cart.</p>` : `<p class="sm">You have everything for ${SHOPR[r][0].toLowerCase()}.</p>`}`
       : `<p class="note">Nothing to buy or gather for ${SHOPR[r][0].toLowerCase()}.</p>`
   }</section>`;
}
// Plan: one section at a time; segBar groups them under four tabs
function viewPlanner() {
  const k = seg("week"),
    head = pageHead("Plan") + segBar("week") + `</section>`;
  // Planner: tell DeepKids the week, its questions, your classes and to-dos
  if (k === "days") return `${head}${goalsPart()}${planPart("add")}${plansFolds()}`;
  if (k === "cal" && S.unschool) return head + uwPlanList();
  if (k === "cal") {
    ui.pv = ui.pv || "week";
    return head + planPart("cal");
  }
  // Up next: the order of what comes next
  if (k === "next") return head + planPart("queue");
  // To finish: one subject filter, then the two lists one after the other
  if (k === "finish") return head + finishView();
  if (k === "refresh")
    return (
      head +
      `<section class="sec">${lessonChips()}<div class="sech"><h3>Today's refresher</h3></div>${rfsetBody()}</section>` +
      fxPractiseAll() +
      `<section class="sec">${quizBtn}</section>`
    );
  return head + shopView();
}
async function runDump() {
  const ta = document.getElementById("dumpText"),
    D_ = (ui.dump = ui.dump || {}),
    typed = (ta?.value || "").trim(),
    text = (
      D_.items && typed && D_.text && !D_.text.includes(typed) ? D_.text + "\n" + typed : typed || D_.text || ""
    ).trim();
  D_.text = text;
  // the phone reads it first, for everyone; AI only for a photo, or a part the phone can't read
  if (!SAMPLE || (text && !D_.files?.length && !readOnPhone(text).left.length)) {
    if (!text) {
      D_.err = "Type something first.";
      sfx("no");
      return render();
    }
    localDump(text);
    return;
  }
  if (!text && !D_.files?.length) {
    D_.err = "Type something or add a photo first.";
    sfx("no");
    return render();
  }
  D_.busy = true;
  D_.err = "";
  render();
  const prompt = `You are the planning helper inside DeepKids, a homeschool planner used by a parent in India. Today is ${new Date().toLocaleDateString("en-IN", { weekday: "long" })} ${today}. The child is ${S.age} years old. The day's lessons start at ${dayDefaults().start}; lunch is at ${dayDefaults().lunch}.
Routines and classes already in the plan:
${routinesText()}${keepInMind()}
The parent wrote the message below${D_.files?.length ? " and attached photos (they may be WhatsApp screenshots, notes, timetables or receipts)" : ""}${D_.chat?.length ? ". It ends with their answers to your earlier questions" : ""}.
Pull out every class, tuition, online class, outing, rest or nap, meal, chore, to-do, exam, reminder, and every learning item the family owns (books, games, electronics, equipment, tools). Also pull out anything the child already did, made or experienced (cooked, gardened, built, visited, watched, played): type "did"; and anything the child said or asked: type "said". Give these their date and, if told, "mins".
Rules:
- Anything that repeats ("every day", "weekdays", "on Mondays") is weekly, with "days" as numbers, 0 = Sunday to 6 = Saturday. "Every day" is [0,1,2,3,4,5,6]; "weekdays" is [1,2,3,4,5]. Never make a repeating thing a todo. Only "every weekend" or "weekends" repeats. "This weekend", "next weekend" and a trip on Saturday and Sunday happen once: one item for each day, with its "date" and "days" null.
- Rest, naps, sleep and meals are type "rest" or "meal" with a start and end. A time given relative to something ("1 hour rest after tuition") gets real times worked out from that thing's end time, on the same days.
- Times are 24-hour HH:MM. "4pm-5pm" is 16:00–17:00. If only a length is given, set end from it.
- If an item is already in the list above, leave it out. If the message changes one (new time, new days), return {"type":"update","id":"<its id>", with the new fields}.
- "who" is "you" (the parent alone), "kid" (the child alone, parent free), or "both". Classes, tuition, online classes and exams are the child's ("kid") unless the message clearly says the parent goes (like "my yoga class").
- Resolve dates like "tomorrow" or "next Friday" to YYYY-MM-DD.
- A trip or holiday over several days is one item: "date" its first day and "to" its last. A repeating thing that starts later or ends has "from" and "until". Every other week is "gap":2.
- One class cancelled is {"type":"cancel","id":"<its id>","title":"","date":"<that day>"}, with "to" for several days. One class moved is {"type":"move","id":"<its id>","title":"","date":"<its usual day>","to":"<the new day>","start":null,"end":null}. A day with no lessons, or the child unwell, is {"type":"off","title":"","date":"","to":null}.
- A "todo" is a one-off task with no fixed time. A "note" is only for facts that can't go on a calendar.
- Ask a question only when a needed time or day is really missing and can't be worked out. Never ask about something already in the list above. One short question per gap, at most 3.
- Never invent details.
Reply with only JSON: {"items":[{"type":"class|tuition|online|outing|rest|meal|chore|todo|exam|reminder|have|note|update|cancel|move|off|did|said","mins":null,"id":null,"title":"short title","who":"you|kid|both","date":null,"to":null,"days":null,"from":null,"until":null,"gap":null,"start":null,"end":null,"note":"","category":"book|game|electronics|equipment|tool|other"}],"questions":["..."]}
Message:
"""${text.slice(0, 6000)}"""`;
  try {
    const opt = { modelTier: "quick", cache: false };
    if (D_.files?.length) opt.images = D_.files;
    const r = await SAMPLE.json(prompt, opt);
    D_.items = (Array.isArray(r?.items) ? r.items : [])
      .filter((x) => x && (x.title || x.id))
      .map((x) => ({
        ...x,
        title: x.title || (S.events || []).find((e) => e.id === x.id)?.title || "Change",
        who: ["you", "kid", "both"].includes(x.who)
          ? x.who
          : ["rest", "class", "tuition", "online", "exam"].includes(x.type)
            ? "kid"
            : "you",
        keep: true,
      }))
      .map(fixItem);
    D_.questions = Array.isArray(r?.questions) ? r.questions.filter((q) => typeof q === "string").slice(0, 3) : [];
    if (D_.items.length) clearIn("dumpText");
    if (!D_.items.length && !D_.questions.length) D_.err = "We couldn't find plans in that. Try adding days and times.";
    sfx(D_.items.length ? "ok" : "no");
  } catch (e) {
    D_.err = aiError(e, "Use quick add below.");
    sfx("no");
  }
  D_.busy = false;
  render();
}
function addParsed() {
  clearIn("dumpText");
  const D_ = ui.dump;
  if (!D_?.items) return;
  let n = 0;
  const got = [];
  D_.items
    .filter((x) => x.keep)
    .forEach((x) => {
      n++;
      const id = newId();
      got.push(x.title + " · " + parsedLine(x));
      if (x.type === "have") {
        S.inv = [...(S.inv || []), { id, name: x.title, cat: x.category || "other", note: x.note || "", from: "told" }];
        return;
      }
      if (x.type === "interest") {
        addInterest(x.title);
        return;
      }
      if (x.type === "did" || x.type === "said") {
        lifeRecord(
          { kind: x.type, title: x.title, text: x.note || "", date: x.date || today, mins: +x.mins || 0 },
          true,
        );
        return;
      }
      if (x.type === "note") {
        S.notes = [...(S.notes || []), { id, text: x.title + (x.note ? ": " + x.note : ""), date: today }];
        return;
      }
      const was = (S.events || []).find((z) => z.id === x.id);
      if (x.type === "cancel") {
        for (let d = x.date; was && d <= (x.to || x.date); d = addDays(d, 1))
          if (onDate(was, d)) S.evoff = { ...(S.evoff || {}), [d + "|" + was.id]: Date.now() };
        return;
      }
      if (x.type === "stop") {
        if (was?.rep === "weekly") was.until = addDays(x.date, -1);
        else S.events = (S.events || []).filter((e) => e !== was);
        return;
      }
      // one class of a weekly one moved to another day or time: that day's is cancelled, and it comes once on the new one
      if (x.type === "move" || (x.type === "update" && was?.rep === "weekly" && x.date && !x.days?.length)) {
        const day = x.type === "move" ? x.to : x.date,
          from = x.type === "move" ? x.date : nextOn(was, monOf(day) > today ? monOf(day) : today);
        if (was?.rep !== "weekly") Object.assign(was || {}, { date: day, start: x.start, end: x.end });
        else {
          if (from) S.evoff = { ...(S.evoff || {}), [from + "|" + was.id]: Date.now() };
          S.events = [
            ...S.events,
            {
              ...was,
              id,
              rep: "once",
              days: [],
              date: day,
              start: x.start || was.start,
              end: x.end || was.end,
              gcal: false,
            },
          ];
        }
        return;
      }
      if (x.type === "update") {
        const e = was;
        if (e) {
          if (x.start) e.start = x.start;
          if (x.end) e.end = x.end;
          if (x.days?.length) {
            e.days = x.days;
            e.rep = "weekly";
            e.date = null;
          }
          if (x.date && !x.days?.length) {
            e.date = x.date;
          }
          if (x.title && x.title !== "Change") e.title = x.title;
        }
        return;
      }
      const kind =
          {
            class: "class",
            tuition: "class",
            online: "online",
            outing: "outing",
            off: "off",
            rest: "rest",
            meal: "meal",
          }[x.type] || "other",
        rep = x.days?.length ? "weekly" : "once";
      if (x.start || rep === "weekly" || kind !== "other") {
        const end = x.start ? (x.end && toMins(x.end) > toMins(x.start) ? x.end : clock24(toMins(x.start) + 60)) : null;
        S.events = [
          ...(S.events || []),
          {
            id,
            title: x.title,
            kind,
            who: x.who,
            start: x.start || null,
            end,
            rep,
            date: rep === "weekly" ? null : x.date || today,
            ...(rep === "weekly"
              ? { until: x.until || null, gap: x.gap || 1, nth: x.nth || null }
              : { to: x.to || null }),
            days: x.days || [],
            from: (rep === "weekly" && x.from) || today,
            note: x.note || "",
          },
        ];
      } else
        S.todos = [
          ...(S.todos || []),
          { id, title: x.title, who: x.who, date: x.date || today, note: x.note || "", done: false },
        ];
    });
  S.said = [
    ...(S.said || []),
    {
      id: newId(),
      at: Date.now(),
      date: today,
      text: (D_.text || "").slice(0, 2000),
      chat: D_.chat || [],
      added: got,
    },
  ].slice(-300);
  ui.dump = {};
  sfx("win");
  toast(`Added ${n} to your plan · see Plan → Calendar → Planner`);
  commit();
}
const clock24 = (m) => String(Math.floor(m / 60) % 24).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0");

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  qsub(b, e, a, k) {
    ui.qs = b.dataset.s;
    sfx("tap");
    render();
  },
  qlater(b, e, a, k) {
    const s = b.dataset.s;
    S.later = { ...(S.later || {}), [s]: [...((S.later || {})[s] || []).filter((x) => x !== k), k] };
    S.next = { ...(S.next || {}), [s]: ((S.next || {})[s] || []).filter((x) => x !== k) };
    sfx("flip");
    toast("Moved to later");
    commit();
  },
  qrem(b, e, a, k) {
    const s = b.dataset.s;
    S.extra = { ...(S.extra || {}), [s]: ((S.extra || {})[s] || []).filter((x) => x !== k) };
    S.next = { ...(S.next || {}), [s]: ((S.next || {})[s] || []).filter((x) => x !== k) };
    sfx("flip");
    toast("Taken out of Up next");
    commit();
  },
  qadd(b, e, a, k) {
    ui.flash = k;
    setTimeout(() => {
      ui.flash = null;
    }, 2500);
    setTimeout(() => document.querySelector(".flash")?.scrollIntoView({ block: "center", behavior: "smooth" }), 120);
    const s = b.dataset.s;
    S.extra = { ...(S.extra || {}), [s]: [...new Set([...((S.extra || {})[s] || []), k])] };
    sfx("ok");
    commit();
    toast(`Added to the ${SUBJ[s]} queue as no. ${qPos(unitBy(k)) || "–"}. Find it in Plan → Lessons.`, 5000);
    if (sheet.open) renderSheet();
  },
  lt2(b, e, a, k) {
    ui.lt = "topics";
    tab = "library";
    render();
    scrollTo(0, 0);
  },
  // a dot on the year's rings: its unit in the box beside them; a phone has no box, so there the unit opens
  orbit(b, e, a, k) {
    const box = document.getElementById("orbitInfo");
    if (!box.offsetHeight)
      return k.startsWith("unit|") ? fxOpen(k.slice(5), fxUnitSt(k) === "learning") : ACT.chapter(b, e, a, k);
    box.dataset.held = 1;
    box.innerHTML = orbitInfo(k);
  },
  chapter(b, e, a, k) {
    sfx("flip");
    if (b.dataset.t) ui.ctab[k] = b.dataset.t;
    openSheet({ mode: "chapter", k });
    if (b.dataset.id) pkShow(b.dataset.id);
  },
  tododel(b, e, a, k) {
    S.todos = (S.todos || []).filter((z) => z.id !== b.dataset.t);
    sfx("flip");
    toast("Removed from your list");
    commit();
  },
  pv(b, e, a, k) {
    ui.pv = b.dataset.v;
    sfx("tap");
    render();
  },
  pday(b, e, a, k) {
    ui.pday = b.dataset.d;
    // on a wide screen the month stays and the day opens beside it
    if (!(ui.pv === "month" && matchMedia("(min-width: 900px)").matches)) ui.pv = "day";
    sfx("tap");
    render();
  },
  pdd(b, e, a, k) {
    ui.pday = addDays(ui.pday || today, +b.dataset.d);
    sfx("tap");
    render();
  },
  pmon(b, e, a, k) {
    ui.pm = (ui.pm || 0) + +b.dataset.d;
    sfx("tap");
    render();
  },
  wk2(b, e, a, k) {
    ui.week = (ui.week || 0) + +b.dataset.d;
    sfx("tap");
    render();
  },
  dump(b, e, a, k) {
    sfx("tap");
    runDump();
  },
  dkeep(b, e, a, k) {
    const it = ui.dump.items[+b.dataset.i];
    it.keep = !it.keep;
    sfx("tap");
    render();
  },
  dwho(b, e, a, k) {
    const it = ui.dump.items[+b.dataset.i];
    if (it.type !== "have") {
      it.who = { you: "kid", kid: "both", both: "you" }[it.who] || "you";
      sfx("tap");
      render();
    }
  },
  dadd(b, e, a, k) {
    addParsed();
  },
  dclear(b, e, a, k) {
    ui.dump = {};
    render();
  },
  // a question opens its answer right under it; parent questions open the parent sheet
  askq(b, e, a, k) {
    const id = b.dataset.a,
      kind = b.dataset.k;
    if (kind === "parent") return openSheet({ mode: "parent" });
    ui.askOpen = ui.askOpen === id ? null : id;
    ui.askYes = false;
    ui.qkind = kind;
    ui.qdraft = kind === "remind" ? { t: "Register for NIOS exams" } : null;
    sfx("tap");
    render();
  },
  askyes(b, e, a, k) {
    ui.askYes = true;
    render();
  },
  askskip(b, e, a, k) {
    S.asked = { ...(S.asked || {}), [b.dataset.a]: 1 };
    ui.askOpen = null;
    toast("Okay, we won't ask about this again");
    commit();
  },
  ted(b, e, a, k) {
    ui.ted = b.dataset.id;
    if (!b.dataset.id) {
      sfx("ok");
      commit();
    } else render();
  },
  evday(b, e, a, k) {
    const ev = (S.events || []).find((x) => x.id === b.dataset.id);
    if (ev) {
      const d = +b.dataset.d,
        set = new Set(ev.rep === "weekly" ? ev.days : []);
      set.has(d) ? set.delete(d) : set.add(d);
      if (!set.size && ev.rep === "weekly") {
        sfx("no");
        return toast("It needs at least one day. To stop it, tap Remove");
      }
      if (set.size) {
        ev.days = [...set];
        ev.rep = "weekly";
        ev.date = null;
      } else {
        ev.rep = "once";
        ev.days = [];
        ev.date = ev.date || today;
      }
      sfx("tap");
      commit();
    }
  },
  evwho(b, e, a, k) {
    const ev = (S.events || []).find((x) => x.id === b.dataset.id);
    if (ev) {
      ev.who = b.dataset.w;
      sfx("tap");
      commit();
    }
  },
  evgcal(b, e, a, k) {
    gcAdd((S.events || []).find((x) => x.id === b.dataset.id));
  },
  evdel(b, e, a, k) {
    S.events = (S.events || []).filter((x) => x.id !== b.dataset.id);
    ui.ted = "";
    sfx("flip");
    toast("Removed");
    commit();
  },
  notedel(b, e, a, k) {
    S.notes = (S.notes || []).filter((x) => x.id !== b.dataset.id);
    sfx("flip");
    toast("Note deleted");
    commit();
  },
  toplan(b, e, a, k) {
    const dl = document.getElementById("sheet");
    ui.sheet = null;
    if (dl?.open) dl.close();
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "days" };
    render();
    setTimeout(() => {
      // the typing box is there only in "Type or speak"; otherwise go to the Quick add card
      const t = document.getElementById("dumpText");
      (t || document.querySelector(".plangrid .card"))?.scrollIntoView({ block: t ? "center" : "start" });
      t?.focus();
    }, 200);
  },
  shopk(b, e, a, k) {
    ui.shopk = b.dataset.k;
    sfx("tap");
    render();
  },
  shopr(b, e, a, k) {
    ui.shopr = b.dataset.r;
    sfx("tap");
    render();
  },
  shoptick(b, e, a, k) {
    const ids = b.dataset.ids.split("~"),
      got = b.getAttribute("aria-pressed") === "true";
    S.prep = { ...S.prep, ...Object.fromEntries(ids.map((id) => [id, got ? 0 : today])) };
    prepTodoSync(ids);
    sfx(got ? "tap" : "tick");
    commit();
  },
  shopcopy(b, e, a, k) {
    const L = shopItems(b.dataset.r).filter((g) => !g.got),
      txt = `${SHOPR[b.dataset.r][0]}, for ${S.child || "our"} lessons:\n` + L.map((g) => "• " + g.name).join("\n");
    navigator.clipboard?.writeText(txt).then(
      () => toast("Copied. Paste it anywhere."),
      () => toast("Couldn't copy here"),
    );
  },
  addmode(b, e, a, k) {
    ui.addmode = b.dataset.m;
    sfx("tap");
    render();
  },
  dnofiles(b, e, a, k) {
    if (ui.dump) ui.dump.files = [];
    sfx("flip");
    render();
  },
  qpick(b, e, a, k) {
    ui.qpick = b.dataset.r || null;
    sfx("tap");
    render();
    if (sheet.open) renderSheet();
  },
  qput(b, e, a, k) {
    const ty = b.dataset.ty,
      r = b.dataset.r,
      n = qPut(ty, b.dataset.s, r, b.dataset.w);
    ui.qpick = null;
    ui.flash = r;
    setTimeout(() => {
      ui.flash = null;
    }, 2500);
    sfx("ok");
    toast(
      `${b.dataset.w === "first" ? "Put first" : "Added at the end"}: no. ${n} in the ${ty === "les" ? SUBJ[b.dataset.s] : WORK_TYPES[ty][0].toLowerCase()} list.${ty === "les" ? unitsWithSay(r.slice(4)) : ""} See Plan → Lessons.`,
      4500,
    );
    render();
    if (sheet.open) renderSheet();
  },
  qmv(b, e, a, k) {
    const ty = b.dataset.ty,
      s = b.dataset.s,
      L = qItems(ty, s).map((x) => x.ref),
      i = L.indexOf(b.dataset.r),
      j = i + +b.dataset.d;
    if (i < 0 || j < 0 || j >= L.length) return;
    [L[i], L[j]] = [L[j], L[i]];
    ui.flash = b.dataset.r;
    setTimeout(() => {
      ui.flash = null;
    }, 1500);
    sfx("tap");
    setOrder(ty, s, L);
  },
  qx(b, e, a, k) {
    const ty = b.dataset.ty,
      r = b.dataset.r,
      key = r.slice(r.indexOf(":") + 1);
    if (ty !== "les" && b.dataset.how !== "skip") {
      unQueue(ty, key);
      sfx("flip");
      commit();
      if (sheet.open) renderSheet();
      toast("Taken out of the queue");
      return;
    }
    if (ty === "les") {
      const s = b.dataset.s;
      S.extra = { ...(S.extra || {}), [s]: ((S.extra || {})[s] || []).filter((x) => x !== key) };
      S.next = { ...(S.next || {}), [s]: ((S.next || {})[s] || []).filter((x) => x !== key) };
    } else {
      const W = weekSt();
      W[key] = { ...(W[key] || {}), st: "skip" };
      workQueue()[ty] = (workQueue()[ty] || []).filter((x) => x !== r);
    }
    sfx("flip");
    commit();
    toast("Taken out. You can bring it back from its chapter.");
  },
  tdtick(b, e, a, k) {
    const x = (S.todos || []).find((z) => z.id === b.dataset.t);
    if (x) {
      x.done = !x.done;
      x.doneOn = x.done ? today : null;
      S.prep[todoPrepId(x)] = x.done ? today : 0;
      sfx(x.done ? "tick" : "flip");
      commit();
    }
  },
  lvlset(b) {
    const s = b.dataset.s;
    S.levels = { ...S.levels, [s]: +b.dataset.l };
    sfx("tick");
    commit();
  },
  planupdate() {
    ui.planNew = planChanges();
    ui.psnap = ui.pkeep = null;
    S.updatedAt = Date.now();
    save();
    sfx("win");
    ui.sheet = null;
    if (sheet.open) sheet.close();
    tab = "today";
    render();
    scrollTo(0, 0);
  },
  subtog(b, e, a, k) {
    const s = b.dataset.s,
      on = S.subjects.includes(s);
    if (!on && !subjOpen(S.board, boardsOn(), s)) return toast(`${SUBJ[s]} is not open on this track yet`);
    if (on && S.subjects.length < 2) {
      sfx("no");
      toast("Keep at least one subject");
      return;
    }
    S.subjects = on ? S.subjects.filter((x) => x !== s) : SUBJ_KEYS.filter((x) => x === s || S.subjects.includes(x));
    if (!on) {
      S.levels = { ...S.levels, [s]: S.main?.[s]?.l || Math.max(...S.subjects.filter((x) => x !== s).map(levelOf)) };
    }
    sfx(on ? "flip" : "ok");
    commit();
    toast(
      on ? `${SUBJ[s]} left out. Its progress is kept.` : `${SUBJ[s]} added. It's in Today and in Plan → Lessons now.`,
    );
  },
  pacego(b, e, a, k) {
    ui.prof = "plan";
    sfx("flip");
    openSheet({ mode: "profile" });
    setTimeout(() => document.getElementById("paceSec")?.scrollIntoView({ behavior: "smooth", block: "start" }), 60);
  },
  ist(b, e, a, k) {
    const key = k + "|" + b.dataset.id,
      W = weekSt(),
      w = W[key] || {},
      to = b.dataset.to;
    if (to === "none") {
      if (w.st !== "planned") delete w.st;
      W[key] = w;
    } else if (to === "skip") W[key] = { ...w, st: "skip" };
    else if (to === "undo") {
      if (S.tasks[k + "#" + b.dataset.id]) delete S.tasks[k + "#" + b.dataset.id].ws;
      delete w.st;
      W[key] = w;
    }
    sfx("flip");
    commit();
    if (sheet.open) renderSheet();
    toast(to === "skip" ? "Marked not doing" : to === "undo" ? "Back to not finished" : "Done");
  },
  qall(b, e, a, k) {
    ui.qall = !ui.qall;
    sfx("tap");
    render();
  },
  qzresume(b, e, a, k) {
    sfx("flip");
    ui.qrun = { ...S.qzopen.run, i: S.qzopen.run.res.length, cur: null };
    ui.qzv = null;
    openSheet({ mode: "quizz" });
  },
  dgedit() {
    const g = dayGroups()[Math.min(ui.dgTab || 0, dayGroups().length - 1)];
    ui.dg = { days: [...g.days], orig: [...g.days], t: { ...g.t }, alarm: !!(S.alarm || {}).on };
    sfx("tap");
    render();
    ui.pdirty = true;
    document.querySelector('[data-act="psave"]')?.removeAttribute("disabled");
  },
  dgcancel() {
    ui.dg = null;
    sfx("flip");
    render();
  },
  dgtab(b) {
    ui.dgTab = +b.dataset.i;
    sfx("tap");
    render();
  },
  dgday(b) {
    const d = +b.dataset.d,
      L = new Set(ui.dg.days);
    L.has(d) ? L.size > 1 && L.delete(d) : L.add(d);
    ui.dg.days = WK.filter((x) => L.has(x));
    sfx("tap");
    render();
  },
  wfguide(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "wfguide" });
  },
  qf(b) {
    ui.qf = b.dataset.s;
    sfx("tap");
    render();
  },
  qmove(b) {
    ui.qmove = ui.qmove === b.dataset.r ? null : b.dataset.r;
    sfx("tap");
    render();
  },
  tqt(b, e, a, k) {
    ui.tq = b.dataset.t;
    ui.qpick = null;
    sfx("tap");
    render();
  },
  qzs(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "qzs", k, n: +b.dataset.n });
  },
  day(b, e, a, k) {
    const s = b.dataset.s,
      d = +b.dataset.d,
      cur = new Set(daysOf(s));
    cur.has(d) ? cur.delete(d) : cur.add(d);
    if (cur.size) {
      S.days = { ...S.days, [s]: [...cur].sort() };
      sfx("tap");
      commit();
    }
  },
  close(b, e, a, k) {
    const x = S.exps.find((x) => x.id === b.dataset.e);
    if (x) {
      x.closed = true;
      x.end = today;
      sfx("win");
      confetti();
      toast("Marked as done");
      commit();
    }
  },
});
