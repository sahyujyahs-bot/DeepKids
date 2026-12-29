/* The order lessons come in, and the family's main track and level in each subject. Every screen reads both from here.
   A subject's lessons come in this order:
   1. what the family put first itself (S.next: moved up, chosen, a goal)
   2. the child's own level, with what their interests asked for in between
   3. the levels after it, then the easier ones
   and never before a lesson it builds on, unless the family put it there. A lesson put off (S.later) waits at the end of its level. */
const trackKey = () => (S.unschool ? "unschool" : S.board);
const levelOf = (s) => S.levels?.[s] || 1;
// a level the families on our own tracks chose, a class on a board
const lvlWord = () => (onBoardTrack() ? "Class" : "Level");
// NIOS teaches several classes together: "Level A (Classes 1–3)"; every other board has a book for each class
const bandAt = (board, l) => BOARD_BANDS[board]?.bands.find((x) => l >= x.from && l <= x.to);
const bandSay = (b) => `${b.name} (Classes ${b.from}–${b.to})`;
const classSay = (board, l) => (bandAt(board, l) ? bandSay(bandAt(board, l)) : `Class ${l}`);
// what a lesson's own level is called where it comes from
const lvlOf = (u) =>
  u.board === "cambridge"
    ? `Stage ${u.level}`
    : ["ncert", "nios", "waldorf"].includes(u.board)
      ? classSay(u.board, u.level)
      : `Level ${u.level}`;
// the levels a subject can start at on a board, as [level, name, small print]: NIOS has one for each of its bands, and a board
// that starts a subject late (NCERT Science, at Class 3) offers only the classes it has books for
function lvlChoices(board, boards, s, now) {
  if (BOARD_BANDS[board])
    return BOARD_BANDS[board].bands.map((b) => [
      Math.min(b.to, Math.max(b.from, now)),
      b.name,
      `Classes ${b.from}–${b.to}`,
    ]);
  const L = BOARD_CODES.includes(board) ? boardClasses(boards, s) : [];
  return (L.length ? L : [1, 2, 3, 4, 5]).map((l) => [
    l,
    `${BOARD_CODES.includes(board) || board === "waldorf" ? "Class" : "Level"} ${l}`,
    "",
  ]);
}
// the class or level a subject is at, in the family's own track's words
const levelSay = (s, l = levelOf(s)) => (onBoardTrack() ? classSay(S.board, l) : `Level ${l}`);

// the lessons an interest asked for that are not begun: the child's level first, then higher, then easier. Only our own lessons
// move: a book's chapters keep the book's order, as each needs the ones before it
function intLeads(s) {
  const lv = levelOf(s),
    far = (u) => (u.level >= lv ? u.level - lv : 10 + lv - u.level);
  return [...new Set(intSt().flatMap((x) => (x.queued || []).map((k) => lifeTarget(k).u)))]
    .filter((u) => u?.board === "unit" && u.subj === s && statusOf(u.k) === "none")
    .sort((a, b) => far(a) - far(b));
}
// interest lessons go in after the first two usual ones, then one after every three
function mixIn(list, leads) {
  const out = list.slice(0, 2);
  let at = out.length;
  leads.forEach((u) => {
    out.push(u, ...list.slice(at, at + 3));
    at = Math.min(list.length, at + 3);
  });
  return [...out, ...list.slice(at)];
}
// what a lesson builds on goes before it. `free`: a lesson above the child's level that is there for an interest, or that the
// family added, brings no others with it
function needsFirst(list, lv, free = () => false) {
  const at = new Map(list.map((u) => [u.k, u])),
    out = [],
    put = new Set(),
    later = new Set(Object.values(S.later || {}).flat()),
    go = (u) => {
      if (put.has(u.k)) return;
      put.add(u.k);
      if (!free(u))
        unitLinks(u, "pre").forEach((k) => {
          const p = at.get(k);
          if (p && p.level >= lv && !later.has(k) && !isDone(k)) go(p);
        });
      out.push(u);
    };
  list.forEach(go);
  return out;
}
function plannedNow(s) {
  const lv = levelOf(s),
    own = new Set(S.extra?.[s] || []),
    no = new Set(uxNo().map((id) => "unit|" + id)), // one marked "not for me" is in no plan
    band = new Map(), // the level each lesson waits in: a lesson the family added is in the child's own
    list = [];
  for (let l = lv; l <= 5; l++)
    plannedAt(s, l).forEach((u) => {
      if (band.has(u.k) || no.has(u.k)) return;
      band.set(u.k, own.has(u.k) ? lv : u.board !== "unit" ? l : u.level < lv ? 6 : u.level);
      list.push(u);
    });
  const nx = S.next?.[s] || [],
    later = S.later?.[s] || [],
    front = nx.map((k) => list.find((u) => u.k === k)).filter(Boolean),
    waits = (u) => later.includes(u.k),
    lead = S.unschool ? [] : intLeads(s).filter((u) => band.has(u.k) && !nx.includes(u.k) && !waits(u)),
    rest = list
      .filter((u) => !nx.includes(u.k) && !lead.some((x) => x.k === u.k))
      .sort(
        (a, b) =>
          band.get(a.k) - band.get(b.k) || waits(a) - waits(b) || (waits(a) && later.indexOf(a.k) - later.indexOf(b.k)),
      );
  if (S.unschool)
    return [...front, ...needsFirst([...uwReorder(rest.filter((u) => !waits(u))), ...rest.filter(waits)], lv)];
  return [...front, ...needsFirst(mixIn(rest, lead), lv, (u) => u.level > lv && (own.has(u.k) || lead.includes(u)))];
}
// every lesson of a subject's plan, done or not, in order
const plannedUnits = (s) => drawnOnce("planned|" + s, () => plannedNow(s));
// the lessons that make up a level: when they are all done, the level is
const levelUnits = (s, l) => {
  const no = uxNo();
  return drawnOnce("level|" + s + l, () => plannedAt(s, l)).filter(
    (u) => (u.board !== "unit" || u.level === l) && !no.includes(u.k.slice(5)),
  );
};

/* Shuffle: today's lesson changes places with the next one in the plan, then the one after it. Back goes one step back.
   S.step holds today's steps, so the other days keep their order. A lesson that builds on an earlier one waits for it. */
const stepsOf = (s) => (S.step?.date === today && S.step.k[s]) || [];
function stepped(s, q) {
  const top = stepsOf(s).at(-1);
  return top && q.some((x) => x.u.k === top)
    ? [...q.filter((x) => x.u.k === top), ...q.filter((x) => x.u.k !== top)]
    : q;
}
function stepNext(s) {
  const L = lessonLine(s),
    i = L.findIndex((u) => u.k === stepsOf(s).at(-1));
  return L.find((u, n) => n > Math.max(i, 0) && !unitLinks(u, "pre").some((k) => L.slice(0, n).some((x) => x.k === k)));
}
function stepDay(s, d) {
  const k = S.step?.date === today ? S.step.k : {},
    L = k[s] || [],
    nx = d > 0 && readOnce(() => stepNext(s));
  if (d > 0 ? !nx : !L.length) return false;
  S.step = { date: today, k: { ...k, [s]: d > 0 ? [...L, nx.k] : L.slice(0, -1) } };
  return true;
}
// what the family puts first comes first today too, not after a lesson Shuffle brought in earlier
const stepEnd = (s) => S.step && delete S.step.k[s];
// Shuffle, and beside it, once something was shuffled, a step back
const shufBtn = (act, back, data = "") =>
  `<span class="shufcap">${back ? `<button data-act="${act}" data-d="-1" ${data} aria-label="Shuffle back one step" title="Back one step">${icon("undo")}</button>` : ""}<button data-act="${act}" data-d="1" ${data}>${icon("shuffle")}Shuffle</button></span>`;

/* The main track and level: S.main[subject] is what the plan follows ({ t: track, l: level, from }). It changes only when the
   family changes it in Profile, or when a level is finished. What it was before is kept in S.mains with its own order, and can
   be gone back to; what was done there is always kept. Opening lessons of other levels or tracks changes none of this. */
const pathName = (m) => `${m.t === "unschool" ? "Unschooling" : BOARDN[m.t] || "DeepKids track"}`;
const pathLevel = (m) => (BOARD_CODES.includes(m.t) ? classSay(m.t, m.l) : `Level ${m.l}`);
// how many lessons of a level on a track are finished, and how many there are
function pathCount(m) {
  const L = DATA.items.filter(
    (i) =>
      i.subj === m.s &&
      (BOARD_CODES.includes(m.t)
        ? i.board === m.t && i.level === (bandAt(m.t, m.l)?.item ?? m.l)
        : i.board === "unit" && i.level === m.l),
  );
  return [L.filter((u) => isDone(u.k)).length, L.length];
}
function pathSync() {
  if (!S.setup || ob) return;
  const M = (S.main = S.main || {}),
    t = trackKey();
  S.subjects.forEach((s) => {
    const l = levelOf(s),
      m = M[s],
      old = S.mains || [];
    if (m?.t === t && m.l === l) return;
    const back = old.find((x) => x.s === s && x.t === t && x.l === l),
      kept = old.filter((x) => x !== back);
    // one looked at for a moment, with nothing done in it, is not a second main track
    if (m && (m.from !== today || pathCount({ ...m, s })[0]))
      kept.push({ s, ...m, to: today, next: S.next?.[s] || [], later: S.later?.[s] || [] });
    S.mains = kept;
    M[s] = { t, l, from: back?.from || today };
    const nx = S.next?.[s] || [],
      mine = new Set([...(S.goals?.learn?.ks || []), ...(S.chosen || []), ...(S.extra?.[s] || [])]);
    if (!m) {
      // the first time: the app used to save the whole plan here when one lesson moved, which held every later change back.
      // Of such a long list, what the family chose and the first few of the child's level stay
      if (nx.length > 6) {
        const near = nx.filter((k) => lifeTarget(k).u?.level === l).slice(0, 6);
        S.next = { ...S.next, [s]: nx.filter((k) => mine.has(k) || near.includes(k)) };
      }
      return;
    }
    stepEnd(s); // a lesson Shuffle brought in was from the old level's plan
    // the old order was for the old level: only what the family chose, or set as a goal, stays in front
    S.next = {
      ...S.next,
      [s]: [...new Set([...nx.filter((k) => mine.has(k)), ...(back?.next || [])])],
    };
    S.later = { ...S.later, [s]: back?.later || [] };
    _planMemo = _planMemo && {};
  });
}
// a finished level: the plan goes on to the next one that has lessons left, and Today says so
function levelUp() {
  if (!S.setup || ob || ui.pkeep) return;
  S.subjects.forEach((s) => {
    const l = levelOf(s),
      U = levelUnits(s, l),
      open = (u) => !isDone(u.k);
    if (!U.length || U.some(open)) return;
    const to = [1, 2, 3, 4, 5].find((n) => n > l && levelUnits(s, n).some(open));
    if (!to) return;
    S.levels = { ...S.levels, [s]: to };
    S.up = { s, from: l, to, date: today };
    noteEvent(`Level done: ${s} ${l}`);
    _planMemo = _planMemo && {};
    save();
  });
}
const upCard = () =>
  S.up
    ? `<section class="card plannew"><b class="heading">${esc(S.child || "Your child")} finished ${esc(levelSay(S.up.s, S.up.from))} ${esc(SUBJ[S.up.s])}!</b><p class="sm">The plan now brings ${esc(levelSay(S.up.s, S.up.to))}. Everything done so far is kept in Progress. You can change the ${lvlWord().toLowerCase()} in Plan settings.</p><button class="link xs" data-act="upok">Got it</button></section>`
    : "";
// on a school board: every chapter of the subject is finished, in the child's class and the ones after it
const allChapters = (s) => {
  const L = BOARD_CODES.includes(S.board) ? plannedUnits(s) : [];
  return L.length > 0 && L.every((u) => isDone(u.k));
};
// Today says so. When every subject is finished, DeepKids lessons can come next
function allChaptersCard() {
  const over = S.subjects.filter(allChapters),
    left = S.subjects.filter((s) => !over.includes(s)),
    key = S.board + "|" + over.join();
  if (!over.length || S.allchOk === key) return "";
  const names = (L) => L.map((s) => SUBJ[s]).join(" and "),
    kid = esc(S.child || "Your child");
  return `<section class="card plannew allch"><b class="heading">${kid} finished every ${left.length ? names(over) + " " : ""}chapter in ${esc(BOARDS[S.board])}!</b><p class="sm">${
    left.length
      ? `${names(left)} ${left.length > 1 ? "go" : "goes"} on as before.`
      : `Next, the plan can bring DeepKids lessons in ${names(DK_OPEN)}. Everything done so far is kept in Progress, and you can go back to the school chapters in Plan settings.`
  }</p><div class="row">${left.length ? "" : `<button class="btn sm" data-act="trackset" data-t="own">Start DeepKids lessons</button>`}<button class="link xs" data-act="allchok" data-k="${esc(key)}">${left.length ? "Got it" : "Not now"}</button></div></section>`;
}
// under a subject in Plan settings and Progress: the main track and level, and the ones before it
function pathCard(s, change) {
  const m = S.main?.[s],
    L = (S.mains || []).map((x, i) => ({ x, i })).filter((z) => z.x.s === s);
  if (!m || !L.length) return "";
  const line = (x, tag, btn) => {
    const [n, of] = pathCount({ ...x, s });
    return `<div class="pathrow"><span><b class="sm">${esc(pathLevel(x))} · ${esc(pathName(x))}</b><br><span class="xs muted">${tag} · ${n} of ${of} lessons done</span></span>${btn}</div>`;
  };
  return `<div class="paths">${line(m, "Main now", "")}${L.map(({ x, i }) =>
    line(
      x,
      "Before",
      change ? `<button class="btn xs soft" data-act="pathback" data-i="${i}">Go back to it</button>` : "",
    ),
  ).join("")}</div>`;
}

Object.assign(ACT, {
  shufday(b) {
    const d = +b.dataset.d,
      L = (b.dataset.s ? [b.dataset.s] : S.subjects).filter((s) => stepDay(s, d));
    sfx(L.length ? "flip" : "no");
    if (!L.length) return toast("Nothing else is ready to come forward");
    commit();
    const u = readOnce(() => nextUp(L[0]))?.u;
    toast(d > 0 ? `${chT(u)} comes forward to today. The other moves to the next day.` : `Back to ${chT(u)}`, 3500);
  },
  upok() {
    S.up = null;
    commit();
  },
  allchok(b, e, a, k) {
    S.allchOk = k;
    commit();
  },
  pathback(b) {
    const m = S.mains[+b.dataset.i],
      d = obFromPlan();
    d.unschool = m.t === "unschool";
    d.board = d.unschool ? "combined" : m.t;
    d.boards = BOARD_CODES.includes(m.t) ? [m.t] : [];
    if (!d.subjects.includes(m.s)) d.subjects = [...d.subjects, m.s];
    d.levels = { ...d.levels, [m.s]: m.l };
    sfx("tap");
    trackApply(d);
  },
});
