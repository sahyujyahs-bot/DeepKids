/* Question bank, quick quizzes, the refresher, jokes and games */
const qid = (k, q) => {
  let h = 0;
  const s = k + "|" + q;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0;
  return "q" + (h >>> 0).toString(36);
};
function qBank(u) {
  const P = u.c?.p,
    out = [],
    seen = new Set(),
    add = (o) => {
      const id = qid(u.k, o.q);
      if (seen.has(id)) return;
      seen.add(id);
      out.push({ k: u.k, id, ...o });
    };
  if (P) {
    (P.check || []).forEach((c) => add({ q: c.q, a: c.a, why: c.why, kind: "open" }));
    (P.words || []).forEach(([w, m]) => add({ q: `What does “${w}” mean?`, a: m, kind: "open", rote: true }));
    (P.worksheets || []).forEach((w) =>
      w.sections.forEach(([, its]) =>
        its.forEach((it) => {
          if (it.t === "mcq" && Array.isArray(it.opts) && Number.isInteger(it.a) && it.opts[it.a] != null)
            add({ q: it.p, opts: it.opts, ans: it.a, a: String(it.opts[it.a]), why: it.why, kind: "mcq" });
          else if (it.t === "fill" && it.a?.length)
            add({
              q: it.p,
              a: fillBoxes(it).length > 1 ? fillShow(it) : it.a.join(" / "),
              why: it.why,
              kind: "open",
              rote: true,
            });
          else if (it.t === "match" && it.pairs?.length)
            it.pairs
              .slice(0, 3)
              .forEach(([x, y]) =>
                add({ q: `${String(it.p).replace(/\.$/, "")}: ${x}?`, a: String(y), kind: "open", rote: true }),
              );
        }),
      ),
    );
  }
  (u.c?.x?.quiz || []).forEach(([s, t, why]) =>
    add({
      q: s,
      kind: "tf",
      opts: ["True", "False"],
      ans: t ? 0 : 1,
      a: (t ? "True" : "False") + (why ? ". " + why : ""),
    }),
  );
  (S.qgen?.[u.k] || []).forEach((o) => add({ ...o, kind: o.opts ? "mcq" : "open", gen: true }));
  return out;
}
function learnedUnits() {
  const ks = new Set([
    // a DeepKids unit counts once any part of it is done, or when the family marked the whole of it done
    ...Object.keys(DATA.units || {})
      .filter((id) => fxStates(id).some((x) => x === "done") || rank[fxUnitSt("unit|" + id)] >= 2)
      .map((id) => "unit|" + id),
    ...S.log.filter((l) => l.kind !== "skipped").map((l) => l.key),
    ...Object.keys(S.progress || {}).filter((k) => partsDone(k) > 0 || rank[S.progress[k].status] >= 2),
  ]);
  return [...ks].map(unitByK).filter((u) => u && S.subjects.includes(u.subj) && !bookScience(u));
}
// on the DeepKids track, science quizzes and refreshers come from DeepKids lessons, never from a board book's chapter
const bookScience = (u) =>
  S.board === "combined" && u.subj === "sci" && ["ncert", "cambridge", "nios"].includes(u.board);
/* every answer to every question, from part quizzes, units, trivia, quick quizzes and refreshers; the latest one counts */
function lastAnswers() {
  const M = {};
  Object.entries(S.quiz || {}).forEach(([kk, o]) => {
    const k = kk.slice(0, kk.lastIndexOf("|"));
    Object.values(o || {}).forEach((x) => {
      if (x && x.q != null) {
        const id = qid(k, x.q);
        if (!M[id] || (x.d || "") >= (M[id].d || "")) M[id] = { k, q: x.q, a: x.a, r: x.r, d: x.d || "" };
      }
    });
  });
  Object.entries(S.qa || {}).forEach(([id, x]) => {
    if (x.q != null && (!M[id] || (x.d || "") >= (M[id].d || ""))) M[id] = x;
  });
  // a unit's questions answered wrong before every answer was kept here
  Object.entries(fxSt().ref).forEach(([u, L]) =>
    (L || []).forEach((x) => {
      const k = "unit|" + u,
        id = qid(k, x.q);
      if (x.k && !M[id]) M[id] = { k, q: x.q, a: x.ans, r: 0, d: x.at ? iso(new Date(x.at)) : "" };
    }),
  );
  return M;
}
// The boxes of a fill-in question, each with the answers that are right in it: a box for each gap when every gap has its own
// answer ("The lowest is ____, the highest is ____"); else one box, where any of the answers is right ("5", "five")
function fillBoxes(it) {
  const A = [].concat(it.a),
    gaps = (it.p.match(/_{2,}/g) || []).length;
  return A.length > 1 && gaps === A.length ? A.map((a) => [a]) : [A];
}
const fillShow = (it) =>
  fillBoxes(it)
    .map((A) => A[0])
    .join(" · ");
const COUNTING = "zero one two three four five six seven eight nine ten eleven twelve".split(" ");
// is a typed answer right? The answer must be there as whole words or a whole number: "4 legs", "four" and "leaves" are right
// for "4" and "leaf / leaves", but "14" is not right for "4", nor "1" for "1/2"
function fillOk(typed, answers) {
  const n = (x) =>
      String(x ?? "")
        .toLowerCase()
        .replace(/\([^)]*\p{L}[^)]*\)|[()]/gu, " ") // a remark in brackets goes; a point like (1, 3) keeps its numbers
        .replace(/[½¼¾⅓⅔]/g, (c) => " " + { "½": "1/2", "¼": "1/4", "¾": "3/4", "⅓": "1/3", "⅔": "2/3" }[c])
        .replace(/−/g, "-")
        .replace(/(\d),(?=(?:\d\d,)*\d{3}(?!\d))/g, "$1") // 1,480 and 1,00,000
        .replace(/(\d)\s*([,/])\s*(?=\d)/g, "$1$2")
        .replace(new RegExp(`\\b(${COUNTING.join("|")})\\b`, "g"), (w) => COUNTING.indexOf(w))
        .replace(/\s+/g, " ")
        .trim(),
    v = n(typed);
  return (
    !!v &&
    answers
      .flatMap((a) => String(a).split(/\s\/\s|(?<!\d)\/|\/(?!\d)/))
      .map(n)
      .filter(Boolean)
      .some((a) => {
        const at = a.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"),
          whole = /^\d+\/\d+$/.test(a) ? "|\\d " : ""; // "3 1/2" is not 1/2
        return new RegExp(
          `(?<![\\p{L}\\p{N}]|\\d[.,/]|-${whole})${at}(?:e?s)?(?![\\p{L}\\p{N}]|[.,/]\\d| \\d+/\\d)`,
          "u",
        ).test(v);
      })
  );
}
// the one place an answer is kept, wherever the question was asked. A unit's question got right leaves its "Questions to try
// again" list; got wrong it joins it. `rf` is how it was last answered in a refresher, and `rd` when
function qRecord(o, r, inRefresher) {
  _answersBy = null;
  S.qa = S.qa || {};
  const p = S.qa[o.id];
  S.qa[o.id] = {
    ...p,
    k: o.k,
    q: o.q,
    a: o.a,
    r: r ? 1 : 0,
    d: today,
    n: (p?.n || 0) + 1,
    w: (p?.w || 0) + (r ? 0 : 1),
    ...(inRefresher ? { rf: r ? 1 : 0, rd: today } : {}),
  };
  if (!rfIsDk(o.k)) return;
  const F = fxSt(),
    id = o.k.slice(5),
    same = (x) => (o.fx && x.k === o.fx) || qid(o.k, x.q || x) === o.id;
  if (r) F.ref[id] = (F.ref[id] || []).filter((x) => !same(x));
  else if (o.fx && !(F.ref[id] || []).some(same))
    F.ref[id] = [
      ...(F.ref[id] || []),
      { k: o.fx, q: o.q, sec: o.sec || "", at: Date.now(), ans: o.a, why: o.why || "" },
    ];
}
// for each lesson, whether the latest answer to any of its questions is wrong, and how many refresher questions were right.
// Worked out once and kept until something is saved, because every lesson's state asks for it
let _answersBy = null;
function answersBy() {
  if (_answersBy?.of === S) return _answersBy;
  const right = {};
  Object.values(S.qa || {}).forEach((x) => x.rf === 1 && (right[x.k] = (right[x.k] || 0) + 1));
  const wrong = new Set(
    Object.values(lastAnswers())
      .filter((x) => x.r === 0)
      .map((x) => x.k),
  );
  return (_answersBy = { of: S, wrong, right });
}
// refresher answers used to be kept apart (S.rfq): they join the one record of answers
function fixAnswers() {
  if (!S.rfq) return;
  S.qa = S.qa || {};
  Object.entries(S.rfq).forEach(([id, x]) => {
    if ((x.d || "") >= (S.qa[id]?.rd || "")) S.qa[id] = { ...S.qa[id], k: x.k, rf: x.r, rd: x.d };
  });
  delete S.rfq;
  _answersBy = null;
}
// lessons mastered when five right in one sitting was enough stay mastered
function fixMastered() {
  if (S.rfDays) return;
  S.rfDays = 1;
  Object.entries(answersBy().right).forEach(([k, n]) => {
    if (n >= RF_PER)
      S.rfm = { ...(S.rfm || {}), [k]: { ...(S.rfm?.[k] || {}), days: RF_DAYS, gap: RFS().mastered.every } };
  });
}
// the lessons begun, by state
const BEGUN = ["learning", "completed", "refresh", "mastered"];
function stateLists() {
  const L = Object.fromEntries(BEGUN.map((s) => [s, []]));
  learnedUnits().forEach((u) => (L[statusOf(u.k)] || L.learning).push(u));
  return L;
}
const statePills = () => {
  const L = stateLists();
  return `<div class="row">${BEGUN.map((s) => `<span class="pill ${s}">${STATUS[s]} · ${L[s].length}</span>`).join("")}</div>`;
};
const RFDEF = { mastered: { every: 10 }, mins: 45, days: [0, 1, 2, 3, 4, 5, 6] };
function RFS() {
  const s = S.rfs || {};
  return {
    mastered: { ...RFDEF.mastered, ...(s.mastered || {}) },
    mins: s.mins || RFDEF.mins,
    days: s.days || RFDEF.days,
  };
}
const hsh = (s) => {
  let h = 7;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0;
  return h;
};
/* The refresher. Every unit a child has finished comes back until 5 of its questions are right, none wrong, on two different
   days: then it is mastered, and returns just before it may fade. Each time it goes well the wait grows (2 days, then the
   family's setting, then twice as long each time); a wrong answer brings it back the next day. S.rfm keeps, for each unit,
   { open, ids, last, days: how many days went well, gap: how long to wait }. A unit whose refresher was started and not finished
   comes first the next day, then the ones with a mistake, then the other finished ones that are not mastered; one place a day is
   kept for a mastered unit that is due. A mistake is a wrong answer, or something mixed up when the child taught the unit or
   answered its big question at the end
   (S.rfm[unit].mix, the day it was marked): the whole unit comes back the next day until a refresher goes well. A day's refresher is as long as the family chose, two
   minutes a question, up to 5 questions from each unit, taking turns across the subjects. Questions test ideas: no word meanings, fill-ins or matching. */
const RF_PER = 5,
  RF_DAYS = 2, // right on this many different days before a unit is mastered: once in one sitting may only be a good memory
  RF_SOON = 2, // days until the second time
  RF_FAR = 120; // the longest wait
const rfLen = () => Math.max(RF_PER, Math.round(RFS().mins / 2)); // how many questions a day's refresher has
const rfIsDk = (k) => k.startsWith("unit|");
const rfRight = (k) => answersBy().right[k] || 0;
const rfTitle = (k) => {
  const u = unitByK(k);
  return u ? chT(u) : k;
};
// can this lesson be asked about? A DeepKids unit always can; a book chapter only when it has questions on its ideas
const rfCan = (u) => rfIsDk(u.k) || qBank(u).some((x) => !x.rote);
// the day a finished unit is due back ("" before its first refresher). A question got wrong anywhere, or something IAm noticed
// was hard, brings it back the next day
function rfBack(k) {
  const m = S.rfm?.[k];
  if (m?.mix) return addDays(m.mix > (m.last || "") ? m.mix : m.last, 1);
  if (!m?.last) return "";
  const hard = S.tutor?.units?.[k.slice(5)]?.hardOn > m.last;
  return addDays(m.last, hard || statusOf(k) === "refresh" ? 1 : m.gap || RFS().mastered.every);
}
// something was mixed up when the child taught this unit or answered its big question: marked by the parent, the child or IAm,
// or taken back
function rfMix(k, on) {
  S.rfm = { ...(S.rfm || {}), [k]: { ...(S.rfm?.[k] || {}), mix: on ? today : "" } };
}
// the units with a refresher to do: g is open (started, not finished), fix (a mistake to put right), learn (finished, not
// mastered) or keep (mastered, due to keep fresh)
function rfQueue(date) {
  const M = S.rfm || {},
    seen = new Set(),
    out = [];
  const add = (k, subj) => {
    if (seen.has(k) || !S.subjects.includes(subj)) return;
    seen.add(k);
    const m = M[k] || {},
      right = rfRight(k),
      g = m.open ? "open" : { mastered: "keep", refresh: "fix" }[statusOf(k)] || "learn";
    if (g !== "open" && (rfBack(k) || "") > date) return;
    if (!rfCan(unitByK(k) || { k })) return;
    out.push({ k, subj, g, right, last: m.last || "" });
  };
  Object.keys(DATA.units || {}).forEach(
    (id) => rank[fxUnitSt("unit|" + id)] >= 2 && add("unit|" + id, id.split(".")[0]),
  );
  learnedUnits().forEach((u) => u.board !== "unit" && rank[statusOf(u.k)] >= 2 && add(u.k, u.subj));
  Object.keys(M).forEach((k) => M[k].open && add(k, rfIsDk(k) ? k.slice(5).split(".")[0] : unitByK(k)?.subj));
  const ord = { open: 0, fix: 1, learn: 2, keep: 3 };
  return out.sort(
    (a, b) =>
      ord[a.g] - ord[b.g] ||
      a.right - b.right ||
      (a.last < b.last ? -1 : a.last > b.last ? 1 : 0) ||
      hsh(date + a.k) - hsh(date + b.k),
  );
}
// the units for a day: up to 4 (fewer when the daily time is short), taking turns across the subjects. The ones left open and
// the ones with a mistake go first, and one place is kept for a mastered unit that is due
function rfPick(date) {
  const Q = rfQueue(date),
    subs = S.subjects.filter((s) => Q.some((x) => x.subj === s)),
    max = Math.ceil(rfLen() / RF_PER),
    off = subs.length ? Math.floor(parse(date) / 864e5) % subs.length : 0,
    order = [...subs.slice(off), ...subs.slice(0, off)],
    pick = [],
    take = (kinds, upTo) => {
      const by = order.map((s) => Q.filter((x) => x.subj === s && kinds.includes(x.g) && !pick.includes(x)));
      while (pick.length < upTo && by.some((L) => L.length))
        for (const L of by) if (pick.length < upTo && L.length) pick.push(L.shift());
    },
    rest = max > 1 && Q.some((x) => x.g === "keep") ? max - 1 : max;
  take(["open", "fix"], rest);
  take(["learn"], rest);
  take(["keep"], max);
  return pick;
}
// the questions a DeepKids unit can give: the ones the child got wrong first, then its quiz and worksheet questions that can
// be answered by choosing
function rfDkQuestions(u, k, date) {
  const wrong = (fxSt().ref[u.id] || []).filter((r) => r.k).map((r) => r.k),
    all = [...wrong.map((kk) => [kk, fxFindItem(u, kk)]), ...fxDeepItems(u).map((x) => [x.k, x.it])],
    seen = new Set(),
    out = [];
  for (const [kk, it] of all) {
    if (!it || seen.has(kk)) continue;
    seen.add(kk);
    let o = null;
    if (it.t === "mcq" && Array.isArray(it.opts) && Number.isInteger(it.a))
      o = { opts: it.opts, ans: it.a, a: String(it.opts[it.a]) };
    else if (it.t === "truefalse") o = { opts: ["True", "False"], ans: it.a ? 0 : 1, a: it.a ? "True" : "False" };
    if (o) out.push({ id: qid(k, it.p), k, q: it.p, ...o, why: it.why, kind: "mcq", fx: kk });
  }
  return rfOrder(out, k, date);
}
// which questions a refresher asks first: the ones got wrong, then the ones never asked, then those asked longest ago. A
// question got wrong always comes back, whatever its kind: one that can't be answered by choosing shows its answer to check
function rfOrder(L, k, date) {
  const M = lastAnswers(),
    have = new Set(L.map((x) => x.id)),
    pri = (x) => (M[x.id]?.r === 0 ? 0 : M[x.id] ? 2 : 1);
  Object.entries(M).forEach(([id, x]) => {
    if (x.k === k && x.r === 0 && !have.has(id))
      L.push({ id, k, q: x.q, a: String(x.a || "Look it up together in the lesson."), kind: "open" });
  });
  return L.sort(
    (a, b) =>
      pri(a) - pri(b) || (M[a.id]?.d || "").localeCompare(M[b.id]?.d || "") || hsh(date + a.id) - hsh(date + b.id),
  );
}
const rfBookQuestions = (u, date) =>
  rfOrder(
    qBank(u).filter((x) => !x.rote),
    u.k,
    date,
  );
// a day's refresher is done when every one of its questions was answered (older days may hold a tick made by hand)
const rfDone = (date) => {
  const p = S.rfp?.[date];
  return !!S.tl[date + "|refresh"] || !!(p?.built && p.slots.every((s) => S.rfa?.[date]?.[s.q.id]));
};
// today's refresher, built once: its questions are kept, and each unit in it is marked as started
async function rfBuild(date) {
  if (S.rfp?.[date]?.built) return S.rfp[date];
  const picks = rfPick(date),
    spare = rfQueue(date).filter((x) => !picks.some((p) => p.k === x.k)),
    slots = [],
    topics = [],
    used = new Set();
  const take = async (x) => {
    let L = [];
    try {
      L = rfIsDk(x.k) ? rfDkQuestions(await fxLoad(x.k.slice(5)), x.k, date) : rfBookQuestions(unitByK(x.k), date);
    } catch (e) {}
    L = L.filter((y) => !used.has(y.id)).slice(0, Math.min(RF_PER, rfLen() - slots.length));
    L.forEach((y) => {
      used.add(y.id);
      slots.push({ ty: "qz", k: x.k, g: x.g, q: y });
    });
    if (L.length) topics.push({ k: x.k, g: x.g });
  };
  for (const x of picks) await take(x);
  for (const x of spare) if (slots.length < RF_PER) await take(x); // never fewer than 5 questions in all
  if (!slots.length) return null;
  S.rfm = S.rfm || {};
  topics.forEach((t) => {
    const prev = S.rfm[t.k] || {};
    S.rfm[t.k] = { ...prev, open: date, ids: slots.filter((s) => s.k === t.k).map((s) => s.q.id) };
  });
  const n = new Set(topics.map((t) => (rfIsDk(t.k) ? t.k.slice(5).split(".")[0] : unitByK(t.k)?.subj))).size;
  S.rfp = {
    ...(S.rfp || {}),
    [date]: {
      date,
      built: true,
      mins: slots.length * 2,
      topics,
      slots,
      title: "Quick revision quiz",
      sub: `${slots.length} questions from ${topics.length} unit${topics.length > 1 ? "s" : ""}, ${n} subject${n > 1 ? "s" : ""}`,
    },
  };
  save();
  return S.rfp[date];
}
// what the Today list shows: today's built refresher, or what it will be
function rfPlan(date) {
  const p = S.rfp?.[date];
  if (p?.built) return p;
  if (date < today || !RFS().days.includes(parse(date).getDay())) return null; // only on the days the family chose
  const picks = rfPick(date);
  if (!picks.length) return null;
  const n = Math.min(rfLen(), picks.length * RF_PER);
  return {
    date,
    mins: n * 2,
    topics: picks.map((x) => ({ k: x.k, g: x.g })),
    slots: [],
    title: "Quick revision quiz",
    sub: `${n} questions from ${picks.length} unit${picks.length > 1 ? "s" : ""}`,
    lazy: true,
  };
}
// an answer given in a refresher. A unit's refresher is finished when all its questions are answered, and the unit
// is mastered at 5 right, with none left wrong, on two different days
function rfRecord(q, ok) {
  qRecord(q, ok, true);
  const m = (S.rfm || {})[q.k];
  if (!m?.open || !(m.ids || []).every((id) => S.qa[id]?.rd >= m.open)) return;
  const well = (m.ids || []).every((id) => S.qa[id].rf === 1),
    was = m.mix ? Math.min(m.days || 0, RF_DAYS - 1) : m.days || 0, // a unit mixed up in teaching is mastered afresh
    days = well ? was + (m.last === today ? 0 : 1) : Math.min(was, RF_DAYS - 1),
    gap = !well ? 1 : days < RF_DAYS ? RF_SOON : days === RF_DAYS ? RFS().mastered.every : Math.min(RF_FAR, m.gap * 2);
  S.rfm[q.k] = { ...m, open: null, last: today, days, gap, mix: well && m.open > (m.mix || "") ? "" : m.mix };
}
function qCard(q, state) {
  const res = state?.r,
    ch = state?.c;
  window._qmap = window._qmap || {};
  window._qmap[q.id] = q;
  const opts = q.opts
    ? `<div class="col" style="gap:6px">${q.opts.map((o, i) => `<button class="btn sm qopt ${res == null ? "soft" : i === q.ans ? "green" : i === ch ? "bad" : "line"}" data-act="qans" data-id="${q.id}" data-c="${i}" ${res != null ? "disabled" : ""}>${esc(String(o))}</button>`).join("")}</div>`
    : "";
  const open = !q.opts
    ? res == null
      ? `<details><summary class="sm muted">Show the answer</summary><p class="sm">${esc(q.a)}</p></details><div class="row" style="gap:6px"><button class="btn xs accent" data-act="qans" data-id="${q.id}" data-r="1">Got it</button><button class="btn xs soft" data-act="qans" data-id="${q.id}" data-r="0">Not yet</button></div>`
      : `<p class="sm"><b>Answer:</b> ${esc(q.a)}</p>`
    : "";
  return `<div class="qcard"><b class="heading">${esc(q.q)}</b>${opts}${open}${res != null ? `<p class="sm qwhy"><b>${res ? "✓ Right." : "✗ Not yet."}</b>${q.opts ? ` The answer: ${esc(q.a)}.` : ""}${q.why ? ` ${esc(q.why)}` : ""}</p>` : ""}</div>`;
}
/* Quick quiz: any time, on lessons done */
function quizPool(s, focus) {
  const M = lastAnswers(),
    U = learnedUnits().filter((u) => s === "all" || u.subj === s),
    B = U.flatMap(qBankOf),
    { wrong } = answersBy();
  if (focus === "not") return B.filter((q) => wrong.has(q.k));
  if (focus === "even") return B;
  const w = (q) => (M[q.id]?.r === 0 ? 0 : wrong.has(q.k) ? 1 : !M[q.id] ? 2 : 3);
  return B.slice().sort((a, b) => w(a) - w(b));
}
// before any lesson is done: the level quiz, to check each subject's class (the same one as in set-up)
function lvqOffer() {
  const L = S.subjects.filter(fxHasPQ),
    r = ui.lvqDone;
  if (!L.length) return "";
  return `<section class="card"><b class="heading">Check ${esc(S.child || "your child")}'s level</b><p class="sm">A 2-minute quiz per subject. It finds the ${lvlWord().toLowerCase()} your child is at now, so the plan starts in the right place.</p>${r ? `<p class="sm"><b>${SUBJ[r.s]}: ${lvlWord()} ${r.lvl}.</b> ${r.lvl === S.levels[r.s] ? "That's what the plan already uses." : `The plan uses ${lvlWord()} ${S.levels[r.s]}.`}</p>${r.lvl !== S.levels[r.s] ? `<button class="btn sm" data-act="lvqset" data-s="${r.s}" data-l="${r.lvl}">Use ${lvlWord()} ${r.lvl} for ${SUBJ[r.s]}</button>` : ""}` : ""}<div class="row">${L.map((s) => `<button class="btn soft sm" data-act="lvq" data-s="${s}">${SUBJ[s]}</button>`).join("")}</div></section>`;
}
// the questions of a DeepKids unit's finished parts (a quiz part, a worksheet), loaded once when the quiz page opens
const qBankOf = (u) => (rfIsDk(u.k) ? ui.dkq?.[u.k] || [] : qBank(u));
function dkqLoad() {
  ui.dkq = ui.dkq || {};
  learnedUnits()
    .filter((u) => rfIsDk(u.k) && !(u.k in ui.dkq))
    .forEach((u) => {
      ui.dkq[u.k] = [];
      fxLoad(u.k.slice(5)).then(
        (X) => {
          const id = u.k.slice(5),
            P = DATA.units?.[id]?.parts || [],
            St = fxStates(id),
            ok = (p) => St[P.indexOf(p)] === "done",
            doneParts = P.filter(ok),
            over = rank[fxUnitSt(u.k)] >= 2;
          ui.dkq[u.k] = rfDkQuestions(X, u.k, today).filter((q) => {
            if (over) return true; // the whole unit is done, so all of it can be asked
            const kk = q.fx || "";
            if (kk.startsWith("quiz.")) return doneParts.some((p) => p[2] === "quiz");
            const w = kk.split(".")[1];
            return doneParts.some((p) => p[2] === "worksheets" && (p[0] === w || p[0].endsWith(w)));
          });
          if (ui.sheet?.mode === "quizz") renderSheet();
        },
        () => {},
      );
    });
}
function quizzView() {
  setSheetTitle("Quick quiz");
  dkqLoad();
  if (ui.lvq) return lvqCard(ui.lvq, 'data-act="lvqa" data-v');
  if (ui.qrun) return quizRunView();
  if (ui.qzv) return quizPastView();
  const Z = (ui.qz = ui.qz || { s: "all", by: "n", n: 10, m: 10, focus: "mix" }),
    U = learnedUnits(),
    cnt = (s) => U.filter((u) => s === "all" || u.subj === s).flatMap(qBankOf).length,
    seg = (key, vals, lab) =>
      `<div class="seg">${vals.map((v) => `<button aria-pressed="${Z[key] === v}" data-act="qzset" data-key="${key}" data-v="${v}">${lab(v)}</button>`).join("")}</div>`;
  const noBank = S.subjects.filter((s) => U.some((u) => u.subj === s) && !cnt(s));
  return `<p class="sm muted">Questions from every lesson you've done. Ask aloud; your child answers, then you check. Results are saved for the transcript, and anything your child got wrong comes back in the refresher.</p>
   <section class="card"><span class="eyebrow">Subjects</span><div class="row chips">${["all", ...S.subjects].map((s) => `<button class="chip" aria-pressed="${Z.s === s}" data-act="qzset" data-key="s" data-v="${s}">${s === "all" ? "All subjects" : SUBJ[s]} <small>${cnt(s)}</small></button>`).join("")}</div>
    <span class="eyebrow">How long</span>${seg("by", ["n", "m"], (v) => (v === "n" ? "Number of questions" : "Minutes"))}${Z.by === "n" ? seg("n", [5, 10, 15, 20], (v) => v + " questions") : seg("m", [5, 10, 15, 20], (v) => v + " min")}
    <span class="eyebrow">Which questions</span>${seg("focus", ["mix", "not", "even"], (v) => ({ mix: "Weak spots first", not: "Got wrong", even: "Everything" })[v])}
    <button class="btn accent" data-act="qzstart" ${cnt(Z.s) ? "" : "disabled"}>Start the quiz</button>
    ${!U.length ? `<p class="xs muted">Do a lesson or two first. Questions come from lessons you've done.</p>` : !cnt(Z.s) ? `<p class="xs muted">No questions yet for this choice.</p>` : ""}</section>${!U.length ? lvqOffer() : ""}
   ${noBank.length ? `<section class="card"><b>${noBank.map((s) => SUBJ[s]).join(", ")}: no questions yet</b><p class="xs muted">These chapters don't have quiz questions in DeepKids yet.</p>${SAMPLE ? `<button class="btn soft sm" data-act="qgen" ${ui.qgen ? "disabled" : ""}>${ui.qgen ? "Writing questions…" : "Write questions with Claude"}</button>` : `<p class="xs muted">With AI credits, Claude writes questions for them.</p>`}</section>` : ""}
   <section class="card"><div class="sech"><b class="heading">How it's sticking</b><button class="link" data-act="rfset">Lists and refresher settings</button></div>${statePills()}</section>
   ${
     (S.qzr || []).length
       ? `<section class="sec"><div class="sech"><h3 class="heading">Past quizzes</h3></div>${(S.qzr || [])
           .slice()
           .reverse()
           .slice(0, 12)
           .map(
             (r) =>
               `<button class="menurow" data-act="qzpast" data-id="${r.id}"><span style="font-size:var(--fs-title)">🎯</span><span><b>${r.score} of ${r.items.length} right</b><br><span class="xs muted">${esc(fmt(r.date))} · ${esc(r.s === "all" ? "All subjects" : SUBJ[r.s] || "")}</span></span>${icon("next")}</button>`,
           )
           .join("")}</section>`
       : ""
   }`;
}
// a quiz left half-way waits in To finish until it is finished
function qzKeep() {
  const R = ui.qrun;
  if (R && !R.saved && R.i < R.qs.length && R.res.length)
    S.qzopen = { date: today, run: { ...R, cur: null, end: null } };
}
function quizRunView() {
  const R = ui.qrun,
    q = R.qs[R.i],
    left = R.end ? Math.max(0, Math.round((R.end - Date.now()) / 1000)) : null,
    over = R.i >= R.qs.length || left === 0;
  if (over && !R.res.length) {
    if (!R.saved) {
      R.saved = true;
    }
    return `<p class="note">${left === 0 ? "Time's up before any question was answered." : "Stopped before any question was answered."} Nothing was saved.</p><div class="row"><button class="btn accent" data-act="qzagain">Try again</button><button class="btn line" data-act="qzend">Close</button></div>`;
  }
  if (over) {
    if (!R.saved) {
      R.saved = true;
      setTimeout(celebrate, 200);
      delete S.qzopen;
      const items = R.res.map((x) => ({ k: x.q.k, q: x.q.q, a: x.q.a, r: x.r, c: x.c }));
      S.qzr = [
        ...(S.qzr || []),
        {
          id: newId(),
          date: today,
          s: R.s,
          by: R.by,
          items,
          score: items.filter((x) => x.r).length,
        },
      ];
      save();
    }
    const wrong = R.res.filter((x) => !x.r);
    return `<section class="card center"><h2 style="font-size:var(--fs-title)">${R.res.filter((x) => x.r).length} of ${R.res.length} right</h2><p class="sm muted">${left === 0 && R.i < R.qs.length ? "Time's up. " : ""}Saved for the transcript.</p></section>
     ${wrong.length ? `<section class="card"><b>Not yet (${wrong.length})</b><p class="xs muted">These questions come back in the refresher.</p><ol class="sm">${wrong.map((x) => `<li><b>${esc(x.q.q)}</b><br>${esc(x.q.a)} <span class="xs muted">· ${esc(chT(unitByK(x.q.k)))}</span></li>`).join("")}</ol></section>` : `<p class="note">All right. Lovely work!</p>`}
     <div class="row"><button class="btn accent" data-act="qzagain">Another quiz</button><button class="btn line" data-act="qzend">Close</button></div>`;
  }
  const st = R.cur?.id === q.id ? R.cur : null,
    u = unitByK(q.k);
  return `<div class="row" style="justify-content:space-between"><span class="eyebrow">Question ${R.i + 1} of ${R.qs.length}${left != null ? ` · <span id="qzleft">${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}</span> left` : ""}</span><button class="link xs" data-act="qzstop">Stop</button></div>
   <span class="xs muted">${esc(chT(u))} · ${esc(SUBJ[u?.subj] || "")}</span>${qCard(q, st)}${st ? `<button class="btn accent wide" data-act="qznext">${R.i + 1 < R.qs.length ? "Next question" : "See the score"}</button>` : ""}`;
}
function quizPastView() {
  const r = (S.qzr || []).find((x) => x.id === ui.qzv);
  if (!r) {
    ui.qzv = null;
    return quizzView();
  }
  return `<button class="link" data-act="qzback">← Quick quiz</button><h3>${r.score} of ${r.items.length} right · ${esc(fmt(r.date))}</h3><ol class="sm">${r.items.map((x) => `<li><b>${esc(x.q)}</b> ${x.r ? "✓" : "✗"}<br>${esc(x.a)} <span class="xs muted">· ${esc(chT(unitByK(x.k)))}</span></li>`).join("")}</ol>`;
}
/* lists and refresher settings */
const quizBtn = `<button class="btn soft sm self-start" data-act="quizgo">🎯 Choose your questions</button>`;
function rfsetView() {
  setSheetTitle("Refresher");
  return rfsetBody() + quizBtn + rfTiming();
}
// the refresher: what is unfinished, what needs one, what is finished but not mastered, and what is mastered
function rfsetBody() {
  const Q = rfQueue(today),
    row = (k, subj, right) =>
      `<div class="sm">• <b>${esc(rfTitle(k))}</b> <span class="xs muted">${esc(SUBJ[subj] || "")} · ${right} of ${RF_PER} right</span></div>`,
    box = (title, note, L) =>
      `<section class="card"><div class="sech"><b class="heading">${title}</b><span class="pill">${L.length}</span></div><p class="xs muted">${note}</p>${L.length ? `<div class="col" style="gap:4px">${L.join("")}</div>` : `<p class="xs muted">None yet.</p>`}</section>`,
    learn = (needs) => Q.filter((x) => x.g === (needs ? "fix" : "learn")).map((x) => row(x.k, x.subj, x.right)),
    mastered = stateLists().mastered;
  if (!Q.length && !mastered.length)
    return `<p class="note">No finished units to revise yet. When your child finishes a unit, a quick revision quiz from it shows up on Today and here, until they answer ${RF_PER} of its questions right on two different days.</p>`;
  return `<p class="sm">Every unit your child finishes comes back until they answer ${RF_PER} of its questions right on two different days. After that the wait grows each time it goes well. A day's refresher has up to ${rfLen()} questions, ${RF_PER} from each unit, taking turns across all subjects.</p>
   ${box(
     "Refresher not finished",
     "Started in a refresher and left half-way. These come first tomorrow.",
     Q.filter((x) => x.g === "open").map((x) => row(x.k, x.subj, x.right)),
   )}
   ${box(STATUS.refresh, "A question was answered wrong, or something was mixed up when they taught it or answered its big question. It comes back first, until it goes well.", learn(true))}
   ${box(STATUS.completed, `These come back until ${RF_PER} questions are right on two different days.`, learn(false))}
   ${box(
     STATUS.mastered,
     `${RF_PER} questions right, on two different days. They come back just before they may fade: after ${RFS().mastered.every} days, then later and later.`,
     mastered.map((u) => row(u.k, u.subj, rfRight(u.k))),
   )}
`;
}
// how long the daily refresher is, on which days, and how often mastered units come back (Plan → Plan settings)
function rfTiming() {
  const R = RFS(),
    EV = [3, 5, 7, 10, 14, 30];
  return `<section class="card"><b class="heading">Refresher</b><p class="xs muted">Already set for you. Change it only if you want to.</p>
   <div class="row" style="align-items:center"><span class="sm">Each day</span><select class="inp" style="width:auto;height:40px" id="rfmins">${[15, 20, 30, 45, 60].map((v) => `<option value="${v}" ${R.mins === v ? "selected" : ""}>${v} min</option>`).join("")}</select></div><div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button aria-pressed="${R.days.includes(d)}" data-act="rfday" data-d="${d}">${DAYN[d]}</button>`).join("")}</div>
   <div class="row" style="align-items:center"><span class="sm">Mastered units first come back after</span><select class="inp" style="width:auto;height:40px" data-rfe="mastered">${EV.map((v) => `<option value="${v}" ${R.mastered.every === v ? "selected" : ""}>${v} days</option>`).join("")}</select></div></section>`;
}
function quizTranscript() {
  const R = S.qzr || [],
    L = stateLists(),
    M = Object.values(lastAnswers());
  if (!R.length && !M.length) return "";
  const tot = R.reduce((a, r) => a + r.items.length, 0),
    ok = R.reduce((a, r) => a + r.score, 0);
  return `<h2>Quizzes and refreshers</h2><p class="sm">Quick quizzes taken: ${R.length} · Questions: ${tot} · Right: ${ok}${tot ? ` (${Math.round((ok / tot) * 100)}%)` : ""} · Different questions answered in all quizzes and refreshers: ${M.length}, latest answer right for ${M.filter((x) => x.r).length}</p>
   <table><tr><th>State</th><th>Chapters</th></tr>${BEGUN.slice()
     .reverse()
     .map(
       (g) =>
         `<tr><td>${STATUS[g]}</td><td>${L[g].map((u) => esc(chT(u)) + " (" + esc(SUBJ[u.subj]) + ")").join(", ") || "—"}</td></tr>`,
     )
     .join("")}</table>
   ${
     R.length
       ? `<h3>Quick quizzes</h3><table><tr><th>Date</th><th>Subjects</th><th>Score</th></tr>${R.map((r) => `<tr><td>${esc(fmt(r.date))}</td><td>${esc(r.s === "all" ? "All subjects" : SUBJ[r.s] || "")}</td><td>${r.score} / ${r.items.length}</td></tr>`).join("")}</table>
   <h3>Questions and answers</h3><table><tr><th>Date</th><th>Chapter</th><th>Question</th><th>Answer</th><th>Result</th></tr>${R.flatMap((r) => r.items.map((x) => `<tr><td>${esc(fmt(r.date))}</td><td>${esc(chT(unitByK(x.k)))}</td><td>${esc(x.q)}</td><td>${esc(x.a)}</td><td>${x.r ? "Right" : "Not yet"}</td></tr>`)).join("")}</table>`
       : ""
   }`;
}
async function qGen() {
  const U = learnedUnits()
    .filter((u) => !qBank(u).length)
    .slice(0, 6);
  if (!U.length || !SAMPLE) return;
  ui.qgen = true;
  renderSheet();
  const prompt = `You write quiz questions for a home-schooled Indian child aged ${S.age || 8}. Each chapter's class or level is given: keep its questions to that. For each chapter below, write 5 short multiple-choice questions that check what the chapter teaches. Each has 4 options and exactly one right answer. Simple words.\n${U.map((u) => `k: ${u.k} | ${SUBJ[u.subj]} | ${lvlOf(u)} | ${u.book} | ${chT(u)}`).join("\n")}\nReply with only JSON: {"chapters":[{"k":"...","questions":[{"q":"...","opts":["a","b","c","d"],"ans":0}]}]}`;
  try {
    const r = await SAMPLE.json(prompt, { modelTier: "quick" }),
      ok = new Set(U.map((u) => u.k));
    S.qgen = S.qgen || {};
    (r?.chapters || []).forEach((c) => {
      if (!ok.has(c.k)) return;
      const qs = (c.questions || [])
        .filter(
          (q) =>
            q &&
            typeof q.q === "string" &&
            Array.isArray(q.opts) &&
            q.opts.length === 4 &&
            Number.isInteger(q.ans) &&
            q.ans >= 0 &&
            q.ans < 4,
        )
        .map((q) => ({ q: q.q, opts: q.opts.map(String), ans: q.ans, a: String(q.opts[q.ans]) }));
      if (qs.length) S.qgen[c.k] = qs;
    });
    toast("Questions ready");
  } catch (e) {
    toast("Couldn't write questions just now. Try again later.");
  }
  ui.qgen = false;
  commit();
  renderSheet();
}
function rfCard() {
  const it = dayPlan(today).find((i) => i.id === "refresh");
  return `<section class="sec"><div class="sech"><h3>Quizzes and refreshers</h3></div><div class="card">${statePills()}
  <div class="row"><button class="btn accent sm" data-act="quizgo">🎯 Quick quiz</button>${it ? `<button class="btn soft sm" data-act="refresh" data-date="${today}">Today's refresher</button>` : ""}</div></div></section>`;
}
/* More for today: more jokes, and real games from the chapters */
function moreJG() {
  const n = ui.jg || 0;
  if (!n)
    return `<button class="btn soft sm self-start" data-act="morejg">${icon("spark")}More jokes and games</button>`;
  const mine = (i) => S.subjects.includes(i.subj),
    J = DATA.items.filter((i) => mine(i) && i.c?.x?.jokes?.length).flatMap((i) => i.c.x.jokes),
    Gm = DATA.items.filter((i) => mine(i) && Array.isArray(i.c?.game) && i.c.game.length >= 2);
  const pick = (L, c) => {
    const o = [];
    for (let i = 0; i < c && i < L.length; i++) o.push(L[((n - 1) * c + i + dayNo) % L.length]);
    return o;
  };
  return `<section class="card"><b class="heading">More jokes</b><div class="hs">${pick(J, 2)
    .map((j, i) => {
      const [q, a] = splitJoke(j),
        k = "x" + n + "-" + i;
      return `<button class="joke" data-act="joke" data-j="${k}"><span class="eyebrow">Joke</span><span class="q">${esc(q)}</span>${ui.jokes[k] ? `<span class="a">${esc(a)}</span>` : `<span class="tap">Tap for the answer</span>`}</button>`;
    })
    .join("")}</div>
   <b class="heading">Games to play</b>${pick(Gm, 2)
     .map(
       (u) =>
         `<div class="pk"><span class="eyebrow">${esc(chT(u))} · ${esc(SUBJ[u.subj])}</span><b>${esc(u.c.game[0])}</b><p class="sm">${esc(u.c.game[1])}</p></div>`,
     )
     .join("")}
   <button class="btn soft sm self-start" data-act="morejg">${icon("spark")}Two more of each</button></section>`;
}
const RFSTAT = { open: "not finished last time", learn: "finished, still to master", keep: "keeping fresh" };
function refreshAnswersView() {
  const date = ui.sheet.date || today,
    it = dayPlan(date).find((i) => i.id === "refresh");
  setSheetTitle("Refresher");
  if (!it)
    return `<p class="note">No refresher today. Units your child finishes come into the refresher.</p><button class="link" data-act="rfset">Refresher settings and lists →</button>`;
  const r = it.rf;
  if (r.lazy) {
    rfBuild(date).then(() => renderSheet());
    return `<p class="note">Getting your questions…</p>`;
  }
  const ra = S.rfa?.[date] || {};
  return (
    `<p class="sm muted">About ${r.mins} minutes, from: ${r.topics.map((t) => `<b>${esc(rfTitle(t.k))}</b> (${RFSTAT[t.g]})`).join(", ")}.</p>` +
    r.slots
      .map(
        (s, i) =>
          `<section class="card"><span class="eyebrow">${i + 1} of ${r.slots.length} · ${esc(rfTitle(s.k))} · ${rfRight(s.k)} of ${RF_PER} right so far</span>${qCard(s.q, ra[s.q.id])}</section>`,
      )
      .join("") +
    `<div class="row">${doneBtn(!!it.done, `data-act="tlcheck" data-id="refresh" data-date="${date}"`)}</div><button class="link" data-act="rfset">Refresher settings and lists →</button>`
  );
}
function refreshView() {
  return refreshAnswersView();
}
function wordGame(u) {
  const x = gameSet(u),
    word = x.words[dayNo % x.words.length],
    g = gamesToday(),
    won = g.g.includes(word),
    over = won || g.g.length >= 6,
    keys = {};
  g.g.forEach((w) =>
    [...w].forEach((ch, i) => {
      const c = ch === word[i] ? "hit" : word.includes(ch) ? "near" : "miss";
      if (keys[ch] !== "hit" && !(keys[ch] === "near" && c === "miss")) keys[ch] = c;
    }),
  );
  const rows = [...Array(6)]
    .map((_, r) => {
      const w = g.g[r] || (r === g.g.length && !over ? g.cur || "" : "");
      return `<div class="wordrow">${[0, 1, 2, 3, 4]
        .map((i) => {
          const ch = w[i] || "";
          let c = ch ? "f" : "";
          if (g.g[r]) c = ch === word[i] ? "hit" : word.includes(ch) ? "near" : "miss";
          return `<span class="wt ${c}" style="animation-delay:${i * 0.07}s">${esc(ch)}</span>`;
        })
        .join("")}</div>`;
    })
    .join("");
  return `<p class="sm muted center">A five-letter word from “${esc(u.title)}”. Green is the right place, yellow is in the word.</p><div class="wgrid">${rows}</div>${over ? `<p class="center heading">${won ? "You got it: " : "The word was "}${word}</p>` : `<div class="kb">${["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"].map((r, i) => `<div>${i === 2 ? `<button class="w" data-act="wk" data-key="ENTER">Enter</button>` : ""}${[...r].map((c) => `<button class="${keys[c] || ""}" data-act="wk" data-key="${c}">${c}</button>`).join("")}${i === 2 ? `<button class="w" data-act="wk" data-key="DEL" aria-label="Delete">Del</button>` : ""}</div>`).join("")}</div>`}`;
}
function tfGame(u) {
  const g = gamesToday(),
    q = gameSet(u).quiz,
    i = q.findIndex((_, k) => g.tf[k] === undefined),
    right = (k) => (g.tf[k] === 1) === q[k][1],
    sc = q.filter((_, k) => g.tf[k] !== undefined && right(k)).length;
  const dots = `<div class="dots">${q.map((_, k) => `<i class="${g.tf[k] === undefined ? (k === i ? "on" : "") : right(k) ? "ok" : "no"}"></i>`).join("")}</div>`;
  if (i < 0)
    return `${dots}<div class="score">${sc}/${q.length}</div><div class="col">${q.map((x) => `<div class="card" style="padding:14px"><span class="eyebrow">${x[1] ? "True" : "False"}</span><b style="font-weight:400">${esc(x[0])}</b><span class="sm muted">${esc(x[2])}</span></div>`).join("")}</div>`;
  const p = i > 0 ? q[i - 1] : null;
  return `${dots}${p ? `<p class="sm" style="text-align:center;color:${right(i - 1) ? "var(--good)" : "var(--bad)"}">${right(i - 1) ? "Right." : "Not quite."} ${esc(p[2])}</p>` : `<p class="sm muted center">Some of these sound true and aren't.</p>`}<div class="tfq">${esc(q[i][0])}</div><div class="tfrow"><button class="btn yes" data-act="tf" data-i="${i}" data-v="1">True</button><button class="btn no" data-act="tf" data-i="${i}" data-v="0">False</button></div>`;
}
function oddGame(u) {
  const g = gamesToday(),
    o = gameSet(u).odd[dayNo % gameSet(u).odd.length];
  return `<p class="sm muted center">Which one doesn't belong? There may be more than one good answer. Can you defend yours?</p><div class="oddgrid">${o[0].map((w) => `<button class="${g.odd ? (w === o[1] ? "right" : w === g.odd ? "wrong" : "") : ""}" data-act="odd" data-w="${esc(w)}" ${g.odd ? "disabled" : ""}>${esc(w)}</button>`).join("")}</div>${g.odd ? `<p class="center">${g.odd === o[1] ? "Yes. " : "We picked " + esc(o[1]) + ". "}${esc(o[2])}</p>` : ""}`;
}
function jokesAndGames() {
  const u = dailyUnit();
  setSheetTitle("Jokes and games");
  if (!u) return `<p class="note">Games come from the science chapter you're on. Add Science to see them.</p>`;
  const T = { word: ["Word of the Day", wordGame], tf: ["True or False", tfGame], odd: ["Odd One Out", oddGame] };
  return `${jokeCards(dayJokes())}
   <div class="seg">${Object.entries(T)
     .map(([k, [n]]) => `<button aria-pressed="${ui.game === k}" data-act="gtab" data-g="${k}">${n}</button>`)
     .join("")}</div><section class="col">${T[ui.game][1](u)}</section>
`;
}
function gamesView() {
  const id = fxWarmUnit(today),
    I = id && DATA.units[id];
  if (!I || !I.jokes?.length) return jokesAndGames();
  const sg = Object.values(DATA.songs || {}).find(
    (x) => (x.units || []).includes(id) || x.topic_level === I.song?.topic_level,
  );
  const jokes = jokeCards(dayJokes());
  const song = sg ? `<section class="card">${fxSongHtml(sg)}</section>` : "";
  const rest = dailyUnit() ? jokesAndGames().replace(jokeCards(dayJokes()), "") : "";
  return jokes + song + rest;
}
function lanes(date) {
  const items = dayPlan(date),
    d = dayDefaults();
  if (!items.length) return `<p class="note">Nothing on the clock this day.</p>`;
  const t0 = Math.floor((Math.min(toMins(d.prepAt), ...items.map((i) => i.at)) - 20) / 60) * 60,
    t1 = Math.ceil((Math.max(...items.map((i) => i.at + i.dur)) + 20) / 60) * 60,
    ppm = 1.2;
  const hrs = [];
  for (let h = t0; h < t1; h += 60)
    hrs.push(`<div class="hr" style="top:${(h - t0) * ppm}px">${clock(h).replace(":00", "")}</div>`);
  const b = (i) => {
    const lane =
      i.who === "you"
        ? "left:0;width:calc(50% - 3px)"
        : i.who === "kid"
          ? "right:0;width:calc(50% - 3px)"
          : "left:0;right:0";
    const col = i.kind === "lesson" ? subjClass(i.s) : "r-" + i.who;
    return `<div class="blk ${col} ${i.done ? "ok" : ""}" style="top:${(i.at - t0) * ppm + 1}px;height:${Math.max(20, i.dur * ppm - 3)}px;${lane}">${clock(i.at)} · ${esc(i.kind === "lesson" ? SUBJ[i.s] + ": " + i.u.title : i.title)}</div>`;
  };
  return `<div class="calhead"><span></span><span>${youBlob()}You</span><span>${kidBlob()}${esc(S.child || "Child")}</span></div><div class="cal" style="height:${(t1 - t0) * ppm}px">${hrs.join("")}<div class="lanes">${items.map(b).join("")}</div></div><p class="xs muted">Full-width blocks are things you do together.</p>`;
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  lvq(b, e, a, k) {
    ui.lvq = lvqNew(b.dataset.s, S.levels[b.dataset.s] || 3);
    ui.lvqDone = null;
    sfx("flip");
    renderSheet(true);
  },
  lvqa(b, e, a, k) {
    if (b.dataset.v === "stop") ui.lvq = null;
    else {
      const lvl = lvqStep(ui.lvq, b.dataset.v === "1");
      if (lvl) {
        ui.lvqDone = { s: ui.lvq.s, lvl };
        ui.lvq = null;
      }
    }
    sfx("tap");
    renderSheet(true);
  },
  lvqset(b, e, a, k) {
    S.levels = { ...S.levels, [b.dataset.s]: +b.dataset.l };
    ui.lvqDone = null;
    _sess = null;
    sfx("ok");
    toast(`${SUBJ[b.dataset.s]} now plans from ${levelSay(b.dataset.s)}`);
    commit();
    renderSheet();
  },
  morejg(b, e, a, k) {
    ui.jg = (ui.jg || 0) + 1;
    sfx("flip");
    renderSheet();
  },
  quizgo(b, e, a, k) {
    sfx("flip");
    ui.qrun = null;
    ui.qzv = null;
    openSheet({ mode: "quizz" });
  },
  rfset(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "rfset" });
  },
  qzset(b, e, a, k) {
    const Z = (ui.qz = ui.qz || {}),
      v = b.dataset.v;
    Z[b.dataset.key] = /^\d+$/.test(v) ? +v : v;
    sfx("tap");
    renderSheet();
  },
  qzstart(b, e, a, k) {
    const Z = ui.qz,
      N = Z.by === "n" ? Z.n : Z.m * 2,
      P = quizPool(Z.s, Z.focus);
    if (!P.length) return;
    const head = Z.focus === "mix" ? P.slice(0, Math.ceil(N / 2)) : [],
      rest = P.filter((q) => !head.includes(q));
    for (let i = rest.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [rest[i], rest[j]] = [rest[j], rest[i]];
    }
    const qs = [...head, ...rest].slice(0, N);
    for (let i = qs.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [qs[i], qs[j]] = [qs[j], qs[i]];
    }
    ui.qrun = { s: Z.s, by: Z.by, qs, i: 0, res: [], end: Z.by === "m" ? Date.now() + Z.m * 60000 : null };
    clearInterval(ui.qtick);
    if (ui.qrun.end)
      ui.qtick = setInterval(() => {
        const R = ui.qrun;
        if (!R || ui.sheet?.mode !== "quizz" || R.saved) {
          clearInterval(ui.qtick);
          return;
        }
        const e = document.getElementById("qzleft"),
          l = Math.max(0, Math.round((R.end - Date.now()) / 1000));
        if (e) e.textContent = Math.floor(l / 60) + ":" + String(l % 60).padStart(2, "0");
        if (!l) renderSheet();
      }, 1000);
    sfx("ok");
    renderSheet();
  },
  qans(b, e, a, k) {
    const q = (window._qmap || {})[b.dataset.id];
    if (!q) return;
    const c = b.dataset.c != null ? +b.dataset.c : null,
      r = c != null ? c === q.ans : b.dataset.r === "1";
    if (ui.sheet?.mode === "refresh") rfRecord(q, r);
    else qRecord(q, r);
    sfx(r ? "ok" : "flip");
    if (ui.sheet?.mode === "quizz" && ui.qrun) {
      const R = ui.qrun;
      if (R.cur?.id !== q.id) {
        R.cur = { id: q.id, r, c };
        R.res.push({ q, r, c });
      }
      qzKeep();
    } else {
      const d = ui.sheet?.date || today;
      S.rfa = { ...(S.rfa || {}), [d]: { ...((S.rfa || {})[d] || {}), [q.id]: { r, c } } };
    }
    commit();
    renderSheet();
  },
  qznext(b, e, a, k) {
    const R = ui.qrun;
    if (R) {
      R.i++;
      R.cur = null;
      qzKeep();
      save();
    }
    sfx("tap");
    renderSheet();
  },
  qzstop(b, e, a, k) {
    const R = ui.qrun;
    if (R) {
      R.qs = R.qs.slice(0, R.res.length);
      R.i = R.qs.length;
    }
    renderSheet();
  },
  qzagain(b, e, a, k) {
    ui.qrun = null;
    renderSheet();
  },
  qzend(b, e, a, k) {
    ui.qrun = null;
    goBack();
  },
  qzpast(b, e, a, k) {
    ui.qzv = b.dataset.id;
    renderSheet();
  },
  qzback(b, e, a, k) {
    ui.qzv = null;
    renderSheet();
  },
  qgen(b, e, a, k) {
    qGen();
  },
  rfday(b, e, a, k) {
    const R = RFS(),
      d = +b.dataset.d,
      days = R.days.includes(d) ? R.days.filter((x) => x !== d) : [...R.days, d];
    S.rfs = { ...(S.rfs || {}), days };
    delete (S.rfp || {})[today];
    sfx("tap");
    commit();
    renderSheet();
  },
  gtab(b, e, a, k) {
    ui.game = b.dataset.g;
    sfx("tap");
    renderSheet();
  },
  wk(b, e, a, k) {
    const u = dailyUnit();
    if (!u) return;
    const word = gameSet(u).words[dayNo % gameSet(u).words.length],
      g = gamesToday();
    g.cur = g.cur || "";
    const key = b.dataset.key;
    if (g.g.includes(word) || g.g.length >= 6) return;
    if (key === "DEL") {
      g.cur = g.cur.slice(0, -1);
      sfx("key");
    } else if (key === "ENTER") {
      if (g.cur.length === 5) {
        g.g.push(g.cur);
        warmProgress("play");
        const w = g.cur === word;
        g.cur = "";
        sfx(w ? "win" : g.g.length >= 6 ? "no" : "flip");
        if (w) confetti();
        S.updatedAt = Date.now();
        save();
      } else {
        sfx("no");
        toast("Five letters, please");
      }
    } else if (g.cur.length < 5) {
      g.cur += key;
      sfx("key");
    }
    renderSheet();
  },
  tf(b, e, a, k) {
    const u = dailyUnit(),
      q = gameSet(u).quiz[+b.dataset.i];
    gamesToday().tf[b.dataset.i] = +b.dataset.v;
    warmProgress("play");
    sfx((+b.dataset.v === 1) === q[1] ? "ok" : "no");
    if (Object.keys(gamesToday().tf).length === gameSet(u).quiz.length) setTimeout(() => sfx("win"), 300);
    commit();
  },
  odd(b, e, a, k) {
    const u = dailyUnit(),
      o = gameSet(u).odd[dayNo % gameSet(u).odd.length],
      g = gamesToday();
    if (!g.odd) {
      g.odd = b.dataset.w;
      warmProgress("play");
      sfx(g.odd === o[1] ? "win" : "no");
      if (g.odd === o[1]) confetti();
      commit();
    }
  },
});
