/* Boards, levels and syllabus: which chapters and topics a child does, in what order */
const boardsOn = () =>
  S.board === "combined"
    ? ["combined", "ncert", "cambridge", "nios"]
    : S.board === "none"
      ? []
      : S.boards?.length
        ? S.boards
        : [S.board];
const modeOf = () => S.mode || (S.board === "none" ? "plus" : S.plus ? "booksplus" : "books");
let SHARED = { topics: [] };
const genUnit = (g) => ({
  k: "gen|" + g.id,
  board: "gen",
  subj: g.subj,
  level: g.level || 1,
  book: "DeepKids track",
  n: "★",
  title: g.name,
  dk: [],
  gen: g,
});
function genUnits(subj, lvl) {
  const ex = (S.extra || {})[subj] || [];
  return SHARED.topics
    .filter(
      (g) =>
        g.subj === subj &&
        ((g.level || 1) === lvl || (lvl === S.levels[subj] && (g.level || 1) < lvl)) &&
        ex.includes("gen|" + g.id),
    )
    .map(genUnit);
}
// the lessons a board keeps for a class: a board with age bands (NIOS Level A, Level B) gives its band's lessons to each class in it
const bandItem = (board, lvl) => (BOARD_CODES.includes(S.board) ? (bandAt(board, lvl)?.item ?? lvl) : lvl);
// the classes a family's boards have lessons for in a subject
const boardClasses = (boards, s) =>
  [1, 2, 3, 4, 5].filter((l) =>
    boards.some((b) => DATA.items.some((i) => i.board === b && i.subj === s && i.level === bandItem(b, l))),
  );
// only a Waldorf family, whose subjects the boards do not write, borrows another board's lessons where its own has none
const BORROW = () => (S.board === "waldorf" ? BOARD_CODES : []);
function collateAt(subj, lvl) {
  const bo = [...boardsOn()];
  if (S.board === "waldorf" && !DATA.items.some((i) => i.subj === subj && i.level === lvl && bo.includes(i.board)))
    for (const f of BORROW())
      if (DATA.items.some((i) => i.subj === subj && i.level === lvl && i.board === f)) {
        bo.push(f);
        break;
      }
  return {
    board: DATA.items.filter((i) => i.subj === subj && bo.includes(i.board) && i.level === bandItem(i.board, lvl)),
    gen: genUnits(subj, lvl),
    ex: addedUnits(subj, lvl),
  };
}
function addedUnits(subj, lvl) {
  if (lvl !== S.levels[subj]) return [];
  // the plan follows one board, so a chapter of another board the family has on is still an extra
  const ex = (S.extra || {})[subj] || [],
    main =
      subjOpen(S.board, boardsOn(), subj) &&
      [...boardsOn(), ...BORROW()].find((b) =>
        DATA.items.some((i) => i.board === b && i.subj === subj && i.level === bandItem(b, lvl)),
      );
  return [...DATA.items, ...myBookItems(), ...liveItems()].filter(
    (i) => i.subj === subj && ex.includes(i.k) && !(i.board === main && i.level >= lvl),
  );
}
// the lessons one level of a subject holds, in teaching order (plannedUnits puts the levels, interests and choices in order)
function plannedAt(s, l) {
  // the DeepKids track follows its own topic list for the class
  const L = S.board === "combined" && DATA.combined?.[s]?.[l];
  if (L) {
    const c = collateAt(s, l),
      m = modeOf(),
      seen = new Set(),
      base = [];
    L.forEach((e) =>
      (e.k ? [e.k] : e.use || []).forEach((k) => {
        const u = unitByK(k);
        if (u && !seen.has(k)) {
          seen.add(k);
          base.push(u);
        }
      }),
    );
    return mixExtra(fxExpand(base), [...c.ex, ...c.gen], m === "plus" ? 1 : 2);
  }
  const c = collateAt(s, l),
    m = modeOf();
  if (!subjOpen(S.board, boardsOn(), s)) return c.ex; // only what the family added
  let base = [];
  for (const b of [...boardsOn(), ...BORROW()]) {
    const u = c.board.filter((i) => i.board === b);
    if (u.length) {
      base = u;
      break;
    }
  }
  if (boardsOn()[0] === "combined") base = fxExpand(base);
  return mixExtra(base, [...c.ex, ...c.gen], m === "plus" ? 1 : 2);
}
// what the family added goes between the level's own lessons, one after every one or two
function mixExtra(base, extra, every) {
  const out = [];
  let j = 0;
  base.forEach((u, i) => {
    out.push(u);
    if ((i + 1) % every === 0 && j < extra.length) out.push(extra[j++]);
  });
  return [...out, ...extra.slice(j)];
}
const everyUnit = () =>
  S.subjects.flatMap((s) =>
    [1, 2, 3, 4, 5].flatMap((l) => {
      const c = collateAt(s, l);
      return [...c.board, ...c.gen, ...c.ex];
    }),
  );
// unitBy is called many times on every screen, so its lookup table is built once and dropped when the screen is drawn
// again or the family is saved (the set-up: track, boards, subjects, levels and mode); a unit in the family's own list
// wins over the same key in the full list
let _unitIdx = null;
function unitBy(k) {
  if (!_unitIdx) {
    _unitIdx = new Map(allUnits().map((u) => [u.k, u]));
    const own = new Set();
    everyUnit().forEach((u) => {
      if (!own.has(u.k)) _unitIdx.set(u.k, u);
      own.add(u.k);
    });
  }
  return _unitIdx.get(k);
}
/* The five states of a lesson. How far it got is kept as none, learning (started) or completed (finished). A finished one
   needs a refresher while the latest answer to any of its questions is wrong or something was mixed up when the child taught it, and is mastered once RF_PER different
   refresher questions were answered right. */
function statusOf(k) {
  const got = k.startsWith("unit|") ? fxUnitSt(k) : S.progress[k]?.status || "none";
  if (rank[got] < 2) return got;
  const A = answersBy();
  return A.wrong.has(k) || S.rfm?.[k]?.mix
    ? "refresh"
    : A.right[k] >= RF_PER && S.rfm?.[k]?.days >= RF_DAYS
      ? "mastered"
      : "completed";
}
const done = (k) => (k.startsWith("unit|") ? fxLogged(k.slice(5)) : S.progress[k]?.sessions || 0);
const rank = { none: 0, learning: 1, completed: 2, refresh: 2, mastered: 3 };
const isDone = (k) => rank[statusOf(k)] >= 2; // finished, whatever came after
const daysOf = (s) => S.days[s] || DEF_DAYS[s];
const hpdOf = (s) => (S.hpd && S.hpd[s]) || DEF_HPD[s];
const DEF_UNIT_H = {
  ncert: { math: 8, eng: 5, hin: 4, sci: 8 },
  cambridge: { math: 30, eng: 30, hin: 30, sci: 20 },
  nios: { math: 5, eng: 5, hin: 5, sci: 5 },
};
const estHours = (u) =>
  u.board === "unit"
    ? fxParts(u).reduce((a, p) => a + p[3], 0) / 60
    : u.c?.p
      ? (u.c.p.days.length * u.c.p.day_mins) / 60
      : u.board === "gen"
        ? +u.gen.hours || 3
        : u.c?.x?.hours
          ? u.c.x.hours.reduce((a, h) => a + h[1], 0)
          : DEF_UNIT_H[u.board][u.subj];
const hoursFor = (u) => S.hrs[u.k] ?? estHours(u);
// what a unit's days are called: a DeepKids unit has parts, and its days are sessions; a chapter's days are its parts
// where a lesson is: a DeepKids unit by its parts (it runs until its Required and Recommended parts are done, however many
// days that takes), a book chapter by its sessions
const lessonPos = (u, n, tot) => {
  if (u?.board !== "unit") return `Part ${n} of ${tot}`;
  const P = DATA.units?.[u.c.unit]?.parts || [],
    core = fxCoreOf(P),
    X = fxStates(u.c.unit);
  return `${core.filter((p) => X[P.indexOf(p)] === "done").length} of ${core.length} parts done`;
};
const lessonWord = (u) => (u?.board === "unit" ? "lesson" : "part");
const sessionsFor = (u) =>
  u.board === "unit"
    ? fxLogged(u.c.unit) + (fxDays(u).length ? fxDaysLeft(u) : 0)
    : u.c?.p
      ? u.c.p.days.length
      : Math.max(1, Math.ceil(hoursFor(u) / hpdOf(u.subj) - 1e-9));
// parts of a chapter the family skipped: they stay to do, and the chapter is not finished until they are done
const skippedParts = (k) => S.progress[k]?.skips || [];
// the part to open next: the first not reached yet, or, once every part has been reached, the first one skipped
const nextPart = (u, tot = sessionsFor(u)) =>
  done(u.k) >= tot && skippedParts(u.k).length ? skippedParts(u.k)[0] : Math.min(done(u.k), tot - 1) + 1;
const partsDone = (k) => Math.max(0, done(k) - skippedParts(k).length);
// "2 of 4 parts done · 1 skipped"
const partsSay = (u) => {
  const sk = skippedParts(u.k).length;
  return `${partsDone(u.k)} of ${sessionsFor(u)} parts done${sk ? ` · ${sk} skipped` : ""}`;
};
// the sessions of a lesson still to come. A chapter with only skipped parts left waits in To finish instead
function sessionsLeft(u) {
  const q = [],
    tot = sessionsFor(u);
  if (isDone(u.k) || (done(u.k) >= tot && skippedParts(u.k).length)) return q;
  for (let n = nextPart(u, tot); n <= tot; n++) q.push({ u, n, tot });
  return q;
}
// every session still to come in a subject, in the plan's order, and the same with today's Shuffle in it
const planQueue = (subj) => pinOrder(subj, plannedUnits(subj).flatMap(sessionsLeft));
const lessonQueue = (subj) => stepped(subj, planQueue(subj));
// the days those sessions fall on. Shuffle changes today only: the days after have the plan's own order again, where a lesson that was
// shuffled in goes on tomorrow once it is begun. `wk` is a learning goal that may use weekends for its own lessons, until its date
function schedule(subj, limitDays = 420, queue = planQueue(subj), wk = goalWeekends()) {
  const out = [];
  if (S.unschool) {
    // the board's own days first, then the rest of the plan, one a day
    const put = new Set();
    uwDays()
      .slice(0, limitDays)
      .forEach((D, o) =>
        D.units.forEach(({ id }) => {
          const u = id.startsWith(subj + ".") && unitBy("unit|" + id),
            tot = u && sessionsFor(u);
          if (!u) return;
          put.add(u.k);
          out.push({ date: addDays(today, o), subj, u, n: nextPart(u, tot), tot });
        }),
      );
    lessonOrder(subj)
      .filter((u) => !put.has(u.k))
      .slice(0, Math.max(0, limitDays - UWDAYS))
      .forEach((u, i) => out.push({ date: addDays(today, UWDAYS + i), subj, u, n: 1, tot: sessionsFor(u) }));
    return out;
  }
  const days = daysOf(subj);
  let d = parse(S.start > today ? S.start : today);
  const doneToday = S.log.some((l) => l.date === today && l.subj === subj),
    off = offDays();
  for (let k = 0; k < limitDays && queue.length; k++) {
    const s = iso(d);
    const on = days.includes(d.getDay()) || (wk && isWeekend(s) && s <= wk.by && wk.ks.includes(queue[0].u.k));
    if (on && !off[s] && !S.skips[s + "|" + subj] && !(s === today && doneToday)) {
      if (s === today) queue = stepped(subj, queue);
      out.push({ date: s, subj, ...fxTake(queue, s) });
      if (s === today && stepsOf(subj).length) queue = planAgain(subj, queue);
    }
    d.setDate(d.getDate() + 1);
  }
  return out;
}
const nextUp = (s) => lessonQueue(s)[0];
// what is started comes before what is not, and a lesson whose groundwork is shaky waits
function pinOrder(s, q) {
  const NX = S.next?.[s] || [],
    N = NX.flatMap((k) => q.filter((x) => x.u.k === k)),
    R = q.filter((x) => !NX.includes(x.u.k)),
    later = S.later?.[s] || [], // "Do later" holds for a started lesson too
    going = (x) => statusOf(x.u.k) === "learning" && !later.includes(x.u.k);
  return [...N, ...R.filter(going), ...readyFirst(R.filter((x) => !going(x)))];
}
// the plan's own order again for what is left after today's shuffled lesson
function planAgain(s, q) {
  const at = new Map(plannedUnits(s).map((u, i) => [u.k, i]));
  return pinOrder(
    s,
    [...q].sort((a, b) => at.get(a.u.k) - at.get(b.u.k)),
  );
}
// the lessons still to do in a subject, in the order they come up; lessonOrder has today's Shuffle in it too
const lessonLine = (s) =>
  pinOrder(
    s,
    plannedUnits(s)
      .filter((u) => !isDone(u.k))
      .map((u) => ({ u })),
  ).map((x) => x.u);
const lessonOrder = (s) =>
  stepped(
    s,
    lessonLine(s).map((u) => ({ u })),
  ).map((x) => x.u);
// a book chapter is marked done without going through its parts here, or taken back: one that was begun is begun again
function chapterMark(k, on) {
  const p = S.progress[k] || { sessions: 0 };
  S.progress[k] = { ...p, status: on ? "completed" : p.sessions ? "learning" : "none", updated: today };
}
// the opposite of logSession: the last session ticked off that day goes back to not done; the day's other sessions stay
function unlogSession(u, date) {
  if (u.board === "unit") {
    S.tl[date + "|unticked|" + u.k] = Date.now(); // the unit's clock must not tick it done again
    const D = fxSt().done[u.c.unit];
    if (D?.["unit:man"] === date) delete D["unit:man"]; // "We already did it" had marked it done
  }
  const at = S.log.findIndex((l) => l.date === date && l.key === u.k && l.kind !== "skipped");
  if (at < 0) return;
  const [row] = S.log.splice(at, 1),
    p = u.board !== "unit" && S.progress[u.k];
  if (!p) return;
  if (row.n < (p.sessions || 0)) p.skips = [...new Set([...skippedParts(u.k), row.n])];
  else p.sessions = Math.max(0, (p.sessions || 0) - 1);
  if (!p.sessions) p.status = "none";
  else if (p.status === "completed" && (p.sessions < sessionsFor(u) || p.skips?.length)) p.status = "learning";
}
// one session of a lesson: done ("plan", "more", "free") or "skipped". `n` is the part, when the family opened a given one
// a day of a lesson done. Gives true when that finished the whole lesson
function logSession(u, kind, n) {
  delete S.tl[today + "|unticked|" + u.k];
  const d = new Date(),
    over = isDone(u.k);
  if (u.board === "unit") n = done(u.k) + 1;
  else {
    const p = S.progress[u.k] || { status: "none", sessions: 0 },
      tot = sessionsFor(u),
      was = skippedParts(u.k);
    if (!was.includes(n)) n = done(u.k) >= tot && was.length ? was[0] : (p.sessions || 0) + 1;
    p.sessions = Math.max(p.sessions || 0, n);
    p.skips = was.filter((x) => x !== n);
    if (kind === "skipped") p.skips.push(n);
    if (p.status === "none") p.status = "learning";
    if (p.sessions >= tot && !p.skips.length && p.status === "learning") p.status = "completed";
    p.updated = today;
    S.progress[u.k] = p;
  }
  S.log.unshift({
    date: today,
    key: u.k,
    subj: u.subj,
    title: u.title,
    kind,
    n,
    at: d.getHours() * 60 + d.getMinutes(),
    t: d.getTime(),
  });
  S.log = S.log.slice(0, 3000);
  const now = !over && isDone(u.k);
  if (now && u.board !== "unit") noteEvent("Lesson done: " + u.k); // a unit says so itself (fxStamp)
  return now;
}
function addExp(title, topic, look) {
  if (!S.exps.some((e) => e.title === title && !e.closed))
    S.exps.push({ id: newId(), title, topic, look, start: today, checks: [], closed: false });
}
const htmlToEl = (h) => {
  const t = document.createElement("template");
  t.innerHTML = h.trim();
  return t.content;
};
const chNo = (u) => (/^\d+$/.test(u.n) ? "Ch " + u.n : "");
const sticker = (s) => `<span class="sticker ${s}">${STATUS[s]}</span>`;
const PLV = ["gentle", "core", "stretch"],
  PLN = { gentle: "Gentle", core: "Core", stretch: "Stretch" },
  PDN = { explore: "Explore", deep: "Deep", challenge: "Challenge" };
const defLvl = (s) => {
  const l = S.levels?.[s] || 1;
  return l <= 2 ? "gentle" : l >= 5 ? "stretch" : "core";
};
// how worksheets are picked for a subject: from the level of its class, unless a saved choice says otherwise
function profOf(s) {
  const p = (S.prof || {})[s] || {};
  return { lvl: p.lvl || defLvl(s), depth: p.depth || "deep" };
}
const BNAME = {
  combined: "Combined",
  ncert: "NCERT",
  cambridge: "Cambridge",
  nios: "NIOS",
  waldorf: "Waldorf",
  gen: "DeepKids",
};
function unitLabel(u) {
  if (!u) return "";
  const L = ["unit", "combined", "gen", "mine", "live"].includes(u.board) ? "" : lvlOf(u);
  const n =
    u.board === "ncert"
      ? "Ch " + u.n
      : u.board === "cambridge"
        ? /^\d+$/.test(u.n)
          ? "Unit " + u.n
          : u.n
        : u.board === "nios"
          ? "Lesson " + u.n
          : u.n;
  return `${BNAME[u.board] || ""}${L ? " " + L : ""} · ${u.subj === "sci" ? (u.board === "cambridge" ? "Science" : "EVS") : SUBJ[u.subj] || ""} · ${n} ${u.title}`;
}
let _ubk = null;
const unitByK = (k) => {
  if (!_ubk) {
    _ubk = new Map();
    allUnits().forEach((u) => _ubk.set(u.k, u));
  }
  return _ubk.get(k) || unitBy(k);
};
function chapterRank(u) {
  const mine = boardsOn().includes(u.board) ? 0 : 1,
    lv = S.levels?.[u.subj] || 3;
  return mine * 10 + Math.abs((u.level || lv) - lv);
}
function allUnits() {
  const n = [SHARED.topics.length, myBookItems().length, JSON.stringify(S.live || {}).length].join("|");
  if (_all && _all.n === n) return _all.u;
  const u = [...DATA.items, ...SHARED.topics.map(genUnit), ...myBookItems(), ...liveItems()];
  _all = { n, u };
  return u;
}
const MODES = {
  books: [
    "Syllabus books",
    "Read the board's books, with a summary and curated resources for every chapter.",
    "var(--sky)",
  ],
  booksplus: [
    "Books + DeepKids Plus",
    "The books, plus our lesson plans, big questions, worksheets and games for each topic.",
    "var(--tang)",
  ],
  plus: [
    "DeepKids Plus first",
    "All syllabuses combined and more. Lesson plans lead; the books become suggested reading.",
    "var(--gum)",
  ],
};
