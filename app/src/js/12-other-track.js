/* A family's main track is the one chosen at set-up (S.board, S.unschool). They can open and finish anything on every other
   track too. What they finish there is marked done in its own place. The main track's own lesson on the same topic is not:
   it comes next in the queue, so the child can go deeper, and Today asks whether to do it, skip it or only revise it. */
// the lessons of the main track that teach what this lesson of another track taught, not begun yet, the closest first
function mainMates(k) {
  const u = unitByK(k);
  if (!u || !S.subjects.includes(u.subj)) return [];
  let L = [];
  if (onBoardTrack() && u.board === "unit") {
    const mine = new Set(plannedUnits(u.subj).map((x) => x.k));
    L = unitChapters(u.c.unit).filter((i) => mine.has(i.k));
  } else if (onDkTrack() && BOARD_CODES.includes(u.board))
    L = (u.c?.units || []).map((x) => unitBy("unit|" + x.id)).filter(Boolean);
  const words = shelfWords(u.title),
    off = (x) => Math.abs(x.level - S.levels[u.subj]),
    alike = (x) => [...shelfWords(x.title)].filter((w) => words.has(w)).length,
    shared = (x) => (x.board === "unit" ? unitChapters(x.c.unit) : x.c.units).length; // fewer links: more about this one
  return L.filter((x) => statusOf(x.k) === "none").sort(
    (a, b) => off(a) - off(b) || alike(b) - alike(a) || shared(a) - shared(b),
  );
}
// a family on the DeepKids track adds a book chapter to its plan: these are our own units on the same topic, the closest
// few, which come right after it. The rest are on the chapter's page
const unitsWith = (k) =>
  onDkTrack() && !k.startsWith("unit|")
    ? mainMates(k)
        .slice(0, 3)
        .map((u) => u.k)
    : [];
const unitsWithSay = (k) => {
  const n = unitsWith(k).length;
  return n ? ` ${n} DeepKids unit${n > 1 ? "s" : ""} on the same topic come${n > 1 ? "" : "s"} right after it.` : "";
};
/* Runs on every draw: notices what was just finished on another track, and puts its lesson on the main track next. S.cross.seen
   keeps each finished lesson with the one it led to (to), whether that was put in the queue here (put), and the family's
   answer (did). What was finished before the family came to this main track is only noted: nothing is asked about it. */
function crossTrack() {
  if (!S.setup || ob || ui.pkeep) return; // Plan settings is open: a track being looked at is not the family's yet
  const main = S.board + (S.unschool ? "|unschool" : ""),
    old = S.cross?.main !== main;
  if (old) S.cross = { main, seen: {} };
  const seen = S.cross.seen,
    finished = (k) => rank[statusOf(k)] >= 2,
    foreign = onBoardTrack() ? Object.keys(fxSt().done).map((id) => "unit|" + id) : Object.keys(S.progress);
  let changed = old;
  Object.keys(seen).forEach((k) => {
    if (finished(k)) return;
    // the tick was taken back: so is the place in the queue it gave
    if (seen[k].put) qDrop(unitByK(k).subj, seen[k].to);
    delete seen[k];
    changed = true;
  });
  foreign.forEach((k) => {
    if (seen[k] || !finished(k)) return;
    const m = !old && mainMates(k)[0];
    seen[k] = m ? { to: m.k, date: today, put: !(S.next?.[m.subj] || []).includes(m.k) } : {};
    if (m) qPlace(m.subj, m.k, "soon");
    changed = true;
  });
  if (!changed) return;
  _planMemo = _planMemo && {};
  _sess = null;
  save();
}
// what was finished on another track and led to a lesson not begun yet, the newest first
const crossNext = () =>
  Object.entries(S.cross?.seen || {})
    .filter(([, x]) => x.to && statusOf(x.to) === "none")
    .sort((a, b) => b[1].date.localeCompare(a[1].date))
    .map(([k, x]) => ({ k, did: x.did, from: unitByK(k), to: unitByK(x.to) }))
    .filter((x) => x.from && x.to);
// Today: the newest of them, and what to do with it
function mateCard() {
  const x = crossNext().find((y) => !y.did); // waits for the family's answer
  if (!x) return "";
  const kid = esc(S.child || "Your child"),
    b = (act, name, cls) => `<button class="btn sm ${cls}" data-act="${act}" data-k="${esc(x.k)}">${name}</button>`;
  return `<section class="card matecard"><p class="sm">${kid} finished <b>${esc(x.from.title)}</b> (${esc(unitTrack(x.from))}). ${x.to.board === "unit" ? "This one goes deeper into it" : "This chapter covers the same topic"}, so it is next in your plan:</p>
   <button class="plain matego" data-act="chapter" data-k="${esc(x.to.k)}"><img class="tpic" src="${esc(lessonPic(x.to))}" alt="" loading="lazy"><b>${esc(x.to.title)}</b></button>
   <div class="row">${b("matenow", S.unschool ? "Start it" : "Do it today", "")}${b("mateskip", "Skip it", "soft")}${rfCan(x.to) ? b("materev", "Only revise", "soft") : ""}${b("mateok", "Keep it next", "soft")}</div>
   <p class="xs muted">Skip marks it as already learnt. Only revise does too, and asks its questions in the next refresher.</p></section>`;
}
const unitTrack = (u) => (u.board === "unit" ? "DeepKids" : `${BNAME[u.board]} · Class ${u.level}`);
// marks a lesson done without working through it, whichever track it is on
function markLearnt(u) {
  if (u.board === "unit") {
    const D = fxSt().done;
    D[u.c.unit] = { ...(D[u.c.unit] || {}), "unit:man": today };
  } else S.progress[u.k] = { sessions: 0, ...(S.progress[u.k] || {}), status: "completed", updated: today };
  qDrop(u.subj, u.k);
}
// the family's answer about the lesson that `k` led to
function mateAnswer(k, did, say) {
  const x = S.cross.seen[k],
    u = unitByK(x.to);
  x.did = did;
  if (did === "skip" || did === "revise") markLearnt(u);
  if (did === "revise") S.rfm = { ...(S.rfm || {}), [u.k]: { ...(S.rfm?.[u.k] || {}), open: today, ids: [] } };
  sfx(did === "keep" ? "tap" : "ok");
  toast(say, 4000);
  if (did === "now" && !S.unschool) chooseDay(u.subj, u.k, today);
  else commit();
  if (did === "now" && S.unschool) fxOpen(u.c.unit); // no timetable to put it in: it starts
}
Object.assign(ACT, {
  matenow(b, e, a, k) {
    mateAnswer(k, "now", S.unschool ? "Here it is" : "Added to today");
  },
  mateskip(b, e, a, k) {
    mateAnswer(k, "skip", "Marked as already learnt");
  },
  materev(b, e, a, k) {
    mateAnswer(k, "revise", "It comes first in the next refresher");
  },
  mateok(b, e, a, k) {
    mateAnswer(k, "keep", "It stays next in your plan");
  },
});
