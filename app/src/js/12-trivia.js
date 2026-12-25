/* Trivia, in the Streams tab: rounds of ten questions taken from the units' own quizzes, by pack (animals, space…) and
   by level. The build chooses the questions (DATA.trivia). Here a round is dealt, answered one at a time, and scored. */
const TRIVIA = {
  name: "Trivia",
  about: "Ten quick questions on animals, plants, space, atoms and more. Each answer says why, and leads to its unit.",
  pic: { k: "cards", c: ["?", "A", "B", "C"] },
};
const TRIVROUND = 10;
const trivPack = (k) => (DATA.trivia || []).find((P) => P.k === k);
// a list in a mixed order that the same seed always repeats
function trivMix(L, R) {
  const A = [...L];
  for (let i = A.length - 1; i > 0; i--) {
    const j = Math.floor(R() * (i + 1));
    [A[i], A[j]] = [A[j], A[i]];
  }
  return A;
}
// the questions of a pack at a level that the child has answered (their places in the list)
const trivSeen = (k, lv) => (triedSt().seen[k + ":" + lv] = triedSt().seen[k + ":" + lv] || []);
// the level to play a pack at: the child's own, or the next one up that still has questions they have not answered
const trivLevelFor = (P, lv) =>
  [lv, lv + 1, lv + 2, lv + 3, lv + 4].find((l) => P.levels[l] && trivSeen(P.k, l).length < P.levels[l].length);
// deal a round: questions not yet answered come first; ten of the pack's questions at this level, the choices mixed (True and False keep their order)
function trivStart(k, lv) {
  const R = rng((ui.trivN = (ui.trivN || 0) + 1) * 31 + lv),
    marked = (opts, a) => opts.map((t, i) => [t, i === a]),
    seen = trivSeen(k, lv);
  ui.triv = {
    k,
    lv,
    i: 0,
    pick: null,
    score: 0,
    qs: trivMix(
      trivPack(k).levels[lv].map((q, n) => [...q, n]),
      R,
    )
      .sort((x, y) => seen.includes(x[5]) - seen.includes(y[5]))
      .slice(0, TRIVROUND)
      .map(([u, p, opts, a, why, n]) => ({
        u,
        p,
        why,
        n,
        opts: opts[0] === "True" ? marked(opts, a) : trivMix(marked(opts, a), R),
      })),
  };
}
// the packs that have questions at the level chosen
function trivList() {
  const lv = strmLevel();
  return `<section class="sec pagetop">${shareHead("stream:trivia", TRIVIA.name)}<p class="sm muted">${TRIVIA.about}</p></section>
   <section class="sec">${strmLevelBar(lv)}
   <div class="grid2">${(DATA.trivia || [])
     .filter((P) => P.levels[lv])
     .map(
       (P) =>
         `<button class="strmcard" data-act="trivgo" data-k="${P.k}" data-l="${lv}"><b>${esc(P.name)}</b><span class="sm muted">${esc(P.about)}</span><span class="xs muted">${TRIVROUND} questions a round</span></button>`,
     )
     .join("")}</div></section>`;
}
// one question of the round; once answered, why, the unit it is from, and the way on. After the last one, the score
function trivRound() {
  const T = ui.triv,
    P = trivPack(T.k),
    n = T.qs.length,
    q = T.qs[T.i],
    top = `<section class="sec pagetop">${shareHead("triv:" + P.k, P.name)}`;
  if (!q)
    return `${top}<p class="sm muted">Level ${T.lv}</p></section><section class="sec"><div class="card r-you tint"><h2>${T.score} of ${n} right</h2><p>${T.score === n ? "Every one. Try the next level up." : "Each round brings different questions."}</p></div>
   <div class="col"><button class="btn" data-act="trivgo" data-k="${T.k}" data-l="${T.lv}">Another round</button><button class="btn soft" data-act="strmback">Back to all trivia</button>${likeBtn("triv:" + T.k, "this trivia", "inkheart")}${triedSt().no["triv:" + T.k] ? "" : noBtn("triedno", `data-k="triv:${T.k}"`, "this trivia")}</div></section>`;
  const done = T.pick != null;
  return `${top}<p class="sm muted">Level ${T.lv} · Question ${T.i + 1} of ${n} · ${T.score} right so far</p></section>
   <section class="sec"><div class="card"><b class="heading">${esc(q.p)}</b><div class="col">${q.opts.map(([t, ok], i) => `<button class="btn sm qopt ${!done ? "soft" : ok ? "green" : i === T.pick ? "bad" : "line"}" data-act="trivans" data-c="${i}" ${done ? "disabled" : ""}>${esc(t)}</button>`).join("")}</div>
   ${
     done
       ? `<p class="sm qwhy"><b>${q.opts[T.pick][1] ? "✓ Right." : "✗ Not this time."}</b> ${esc(q.why)}</p><button class="menurow" data-act="fxopen" data-u="${esc(q.u)}"><span><b>${esc(DATA.units[q.u].title)}</b><br><span class="xs muted">The unit this is from · Class ${q.u.slice(-1)}</span></span></button><button class="btn" data-act="trivnext">${T.i + 1 < n ? "Next question" : "See the score"}</button>`
       : ""
   }</div></section>`;
}
const trivView = () => (ui.triv && ui.strmOpen === ui.triv.k ? trivRound() : trivList());
// on Today: a round on something they like (any pack, for a child who likes trivia), with one question to taste. A pack
// they have played right through at their level moves up a level, and one with nothing left is not offered; packs that still
// have questions at the child's level come first
function uwTrivia(day = dayNo) {
  const maps = intSt().map((x) => ixMap(x.t)),
    all = intSt().some((x) => x.t === "Trivia"),
    lv = ownLevel(),
    fit = (DATA.trivia || []).filter(
      (P) =>
        !triedSt().no["triv:" + P.k] &&
        trivLevelFor(P, lv) &&
        (all || P.topics.some((t) => maps.some((m) => m.t.includes(t)))),
    ),
    low = Math.min(...fit.map((P) => trivLevelFor(P, lv))),
    pool = fit.filter((P) => trivLevelFor(P, lv) === low),
    k = uwStay(
      "trivia",
      day,
      () => {
        const liked = pool.filter((x) => likeOn("triv:" + x.k)),
          from = liked.length ? liked : pool;
        return from[uwSeed(day) % Math.max(1, from.length)]?.k;
      },
      (x) => pool.some((q) => q.k === x),
    ),
    P = pool.find((q) => q.k === k),
    l = P && trivLevelFor(P, lv);
  return P
    ? uwTried(
        "k-games",
        `data-act="trivgo" data-k="${P.k}" data-l="${l}"`,
        `<span class="eyebrow">Trivia · Level ${l}</span><b>${esc(P.name)}</b>${aboveTag(l, lv)}<span class="sm muted">${esc(P.levels[l][uwSeed(day) % P.levels[l].length][1])}</span><span class="xs muted">${TRIVROUND} questions</span>`,
        "triv:" + P.k,
      )
    : "";
}
Object.assign(ACT, {
  trivgo(b) {
    if (ui.strmOpen !== b.dataset.k || tab !== "stream") navPush();
    tab = "stream";
    ui.strm = "trivia";
    ui.strmOpen = b.dataset.k;
    trivStart(b.dataset.k, +b.dataset.l);
    sfx("tap");
    render();
    scrollTo(0, 0);
  },
  trivans(b) {
    const T = ui.triv,
      q = T.qs[T.i],
      ok = q.opts[(T.pick = +b.dataset.c)][1],
      seen = trivSeen(T.k, T.lv);
    if (!seen.includes(q.n)) seen.push(q.n);
    const k = "unit|" + q.u;
    qRecord({ id: qid(k, q.p), k, q: q.p, a: q.opts.find((o) => o[1])[0] }, ok);
    save();
    T.score += ok ? 1 : 0;
    sfx(ok ? "ok" : "no");
    render();
  },
  trivnext() {
    const T = ui.triv;
    T.i++;
    T.pick = null;
    if (T.i === T.qs.length) {
      triedSt().rounds = [
        ...(triedSt().rounds || []),
        { id: newId(), k: T.k, lv: T.lv, r: T.score, n: T.qs.length, d: today },
      ];
      save();
    }
    sfx(T.i < T.qs.length ? "flip" : "win");
    render();
    scrollTo(0, 0);
  },
});
