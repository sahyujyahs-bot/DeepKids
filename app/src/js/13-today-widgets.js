/* Today for Unschooling families: no calendar, a board of widgets. Jokes and games first, then the units that best
   match what the child is curious about, what was started, a paper, one new idea outside their interests, and what the
   plan would have held (refresher, projects, check-ins). interests.json says which topics and words each interest means. */
const uxSt = () => (S.ux = S.ux || {});
const uxNo = () => (uxSt().no = uxSt().no || []); // units marked "Not for me": never offered again
const ixHas = (text, words) =>
  words.some((w) => new RegExp("\\b" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).test(text.toLowerCase()));
// the unit-id topic (the middle part of sci.<topic>.<subtopic>.L3) of a ladder topic by its name
const ixSlugOf = (t) => t.levels[0]?.[1]?.[0]?.[0].split(".")[1];
// what an interest means: from interests.json; a topic added later by its name; or just the words typed
function ixMap(name) {
  const m = DATA.interests || {};
  if (Object.hasOwn(m, name)) return m[name]; // a word like "constructor" is no interest of ours
  const t = (DATA.ladder?.sci || []).find((x) => x.name.toLowerCase() === name.toLowerCase());
  return t ? { t: [ixSlugOf(t)], w: [] } : { t: [], w: [name.toLowerCase()] };
}
// how far down the list a unit's level is: the child's own first, then higher ones, then easier ones
const lvGap = (id) => {
  const d = +id.split(".L")[1] - (S.levels?.[id.split(".")[0]] || S.levels?.sci || 1);
  return d >= 0 ? d : 10 - d;
};
const _ixUnits = {};
// the units for an interest, the child's level first and then the others. One on our list has its science units tagged
// (interest_units.json); for words a family typed, or a topic's name, they are found by topic and words
function ixUnits(name) {
  const key = name + "|" + (S.levels?.sci || 3) + "|" + (S.levels?.math || 3);
  if (_ixUnits[key]) return _ixUnits[key];
  const m = ixMap(name),
    near = (a, b) => lvGap(a) - lvGap(b);
  if (m.u) {
    const maths = Object.keys(DATA.units).filter((id) => m.s?.includes(id.split(".")[0]));
    return (_ixUnits[key] = [...m.u, ...maths].sort(near));
  }
  const life = new Set(
      lifeGuess(name)
        .links.map((l) => l.k.replace(/^unit\|/, ""))
        .filter((id) => DATA.units?.[id]),
    ),
    rows = Object.entries(DATA.units || {})
      .map(([id, u]) => {
        const p = id.split("."),
          own = p[0] === "sci" && m.t.includes(p[1]),
          tier = own ? 0 : life.has(id) || ixHas(u.title + " " + (u.subtopic || ""), m.w) ? 1 : 2;
        return { id, tier, order: u.order };
      })
      .filter((r) => r.tier < 2)
      .sort((a, b) => a.tier - b.tier || near(a.id, b.id) || a.order - b.order);
  return (_ixUnits[key] = rows.map((r) => r.id));
}
// a paper is nearer to an interest when its topics are the interest's topics, or its words match
const ixPaperScore = (p) =>
  ixSources().reduce((n, x) => {
    const m = ixMap(x.name);
    return (
      n +
      3 * p.topics.filter((t) => m.t.includes(t.split(".")[1])).length +
      (ixHas(p.title + " " + p.tags.join(" "), m.w) ? 2 : 0)
    );
  }, 0);
/* What feeds a child's topics: the interests, and what the family tells the Planner: things they did, said, places they went,
   classes they take. Each is a name (words are matched to units, and a moment's own topics come with it). */
function ixSources() {
  const own = intSt().map((x) => ({ name: x.t, why: x.t, ids: [], own: true })),
    moments = lifeSt()
      .slice(-12)
      .map((m) => ({
        name: m.title || m.text || "",
        why: (LIFEK[m.kind]?.[1] || "Something they did") + ": " + (m.title || m.text || ""),
        ids: (m.links || []).map((l) => l.k.replace(/^unit\|/, "")).filter((id) => DATA.units?.[id]),
      })),
    classes = [...new Set((S.events || []).map((e) => e.title))]
      .slice(0, 6)
      .map((t) => ({ name: t, why: t + " class", ids: [] })),
    liked = likedUnits()
      .slice(0, 8)
      .map((id) => ({ name: DATA.units[id].title, why: DATA.units[id].title, ids: [id] }));
  return [...own, ...moments, ...classes, ...liked].filter((x) => x.name);
}
const uwState = (id) => fxUnitSt("unit|" + id);
const uwTime = (id) => Object.values(fxSt().time[id] || {}).reduce((a, b) => a + b, 0);
// how many steps Shuffle has gone today: each brings the next day's cards to today, and Back goes one step back
const uwStep = () => (uxSt().step?.date === today ? uxSt().step.n : 0);
// the day's seed: the date, moved on by Shuffle (only for today)
const uwSeed = (day) => day + (day === dayNo ? uwStep() : 0);
const uwTopicOf = (id) => id.split(".")[1];
/* The two lists behind the board. Interest units: what matches what they are curious about (the interests, and what the
   Planner knows), nearest level first but every level. Outside units: the rest, in the old order, with what a board
   covers first and our own "beyond" topics now and then. Neither list offers a unit that is started, done or disliked. */
let _uwSeq = { key: "", ids: [], out: [] };
function uwLists() {
  const src = ixSources(),
    key = src.map((x) => x.name + x.ids.length).join("|") + "|" + uxNo().length + "|" + (S.levels?.sci || 3);
  if (_uwSeq.key === key) return _uwSeq;
  const no = new Set(uxNo()),
    lists = src.map((x) => ({
      why: x.why,
      own: x.own,
      ids: [...new Set([...x.ids, ...ixUnits(x.name)])].filter((id) => !no.has(id)),
    })),
    mine = new Set(lists.flatMap((l) => l.ids)),
    own = new Set(src.flatMap((x) => ixMap(x.name).t)),
    board = [],
    beyond = [];
  (DATA.ladder?.sci || []).forEach((t) =>
    t.levels.forEach(([, us]) =>
      us.forEach(([id, , onBoard]) => {
        if (!DATA.units?.[id] || no.has(id) || mine.has(id) || own.has(uwTopicOf(id))) return;
        (onBoard ? board : beyond).push(id);
      }),
    ),
  );
  const near = (L) => L.slice().sort((a, b) => lvGap(a) - lvGap(b)),
    out = [];
  // three that a board covers, then one of our own
  for (let i = 0, B = near(board), Y = near(beyond); B[i] || Y[Math.floor(i / 3)]; i++) {
    if (B[i]) out.push(B[i]);
    if (i % 3 === 2 && Y[Math.floor(i / 3)]) out.push(Y[Math.floor(i / 3)]);
  }
  const ids = [];
  for (let i = 0; lists.some((l) => l.ids[i]); i++)
    lists.forEach((l) => l.ids[i] && !ids.includes(l.ids[i]) && ids.push(l.ids[i]));
  ids.sort((a, b) => lvGap(a) - lvGap(b));
  return (_uwSeq = { key, lists, ids, out });
}
// the Planner's order of units for an Unschooling family: interests first, a new idea after every two
function uwReorder(list) {
  const { ids, out } = uwLists(),
    seq = [];
  for (let i = 0; ids[i * 2] || out[i]; i++) seq.push(ids[i * 2], ids[i * 2 + 1], out[i]);
  const at = new Map(seq.filter(Boolean).map((id, i) => ["unit|" + id, i]));
  return [
    ...list.filter((u) => at.has(u.k)).sort((a, b) => at.get(a.k) - at.get(b.k)),
    ...list.filter((u) => !at.has(u.k)),
  ];
}
// Today keeps what it picked until that is done, turned down or Shuffled, so a heart (or any tap) never reshuffles the cards.
// A pick is remembered per slot for the day and the Shuffle count; ok(pick) says it still stands
function uwStay(slot, day, pick, ok) {
  if (day !== dayNo) return pick();
  const k = day + "|" + uwStep(),
    St = uxSt(),
    D = St.stay?.k === k ? St.stay : (St.stay = { k, v: {} }),
    old = D.v[slot];
  if (old != null && ok(old)) return old;
  return (D.v[slot] = pick() ?? null);
}
/* The board's days, one after the other: two units and one new idea each, worked out ahead, so that Today, the prep, the
   shopping list and Coming up all show the same ones. A unit that was started is there every day until it is finished or
   turned down; then comes one the family added itself, then what fits the interests. One that was on the board and not opened
   goes to the end of its level's line, so tomorrow brings others. S.ux.board is today's board, S.ux.shown when each was on it. */
const uwNo = (id) => uxNo().includes(id);
const UWDAYS = 14;
function uwDays() {
  return drawnOnce("uwdays", () => {
    const St = uxSt(),
      lv = S.levels?.sci || 3,
      { lists, ids, out } = uwLists(),
      fresh = (id) => DATA.units?.[id] && uwState(id) === "none" && !uwNo(id),
      whys = {},
      why = (id) => whys[id];
    if (St.board && St.board.date !== today) {
      // the cards of a day that turned into a day off (unwell, a trip) come again, as that evening showed
      if (!dayOff(St.board.date))
        [...St.board.units.map((x) => x.id), St.board.idea].forEach(
          (id) => id && ((St.shown = St.shown || {})[id] = St.board.date),
        );
      St.board = null;
    }
    const going = uwGoingIds()
        .filter((id) => !uwNo(id))
        .map((id) => ({ id, why: "You started this. Finish it" })),
      // what goes deeper into something finished on another track, then what the family added to its plan
      added = new Map([
        ...chosenLeft().map((u) => [u.c?.unit, "You added this"]),
        ...crossNext().map((x) => [x.to.c?.unit, `Goes deeper into ${x.from.title}`]),
      ]),
      first = [...new Set([...crossNext().map((x) => x.to.c?.unit), ...added.keys()])].filter((id) => id && fresh(id)),
      line = [],
      preOf = (id) => unitLinks({ board: "unit", c: { unit: id } }, "pre").map((k) => k.slice(5)),
      // a unit of their own level brings what it builds on with it, even from outside their interests
      add = (id, say) => {
        if (line.includes(id) || !fresh(id) || first.includes(id)) return;
        line.push(id);
        whys[id] = say;
        if (!lvGap(id))
          preOf(id).forEach((k) => !lvGap(k) && add(k, `Gets ready for ${DATA.units[id].title.split(":")[0]}`));
      };
    ids.forEach((id) => add(id, lists.find((l) => l.ids.includes(id))?.why || ""));
    if (!line.length) out.forEach((id) => add(id, ""));
    const ideas = out.filter((id) => fresh(id) && !(St.wait?.[uwTopicOf(id)] > today)),
      // the lessons each interest is at now: those of the child's own level, or the nearest higher one when none is left (a class or an outing is no wish for harder ones)
      near = new Set(
        lists.flatMap((l) => {
          const L = l.ids.filter((id) => line.includes(id)),
            g = l.own ? Math.min(...L.map(lvGap)) : 0;
          return L.filter((id) => lvGap(id) === g);
        }),
      ),
      // the same for all fourteen days, and asked for at every comparison: worked out once for each unit
      once =
        (f, M = new Map()) =>
        (id) =>
          (M.has(id) ? M : M.set(id, f(id))).get(id),
      far = once((id) => (near.has(id) ? 0 : lvGap(id))),
      // where to look for what a unit builds on: what the family put first, and everything for one of their own level, else
      // only its own line
      waitsFor = (x) => [first, ...(lvGap(x) ? [line.includes(x) ? line : ideas] : [line, ideas])],
      early = once((x) => preOf(x).some((k) => lvGap(k) < 10 && waitsFor(x).some((M) => M.includes(k)))),
      // the next one of a line for day d: the nearest level, then not on the board yet, then the longest ago; never before
      // one it builds on that is still to do, unless the family put it there (flat)
      next = (L, shown, d, not, flat) => {
        const id = L.filter((x) => !not.includes(x) && (flat || !early(x))).sort(
          (a, b) =>
            (flat ? 0 : far(a) - far(b)) ||
            not.some((x) => why(x) && why(x) === why(a)) - not.some((x) => why(x) && why(x) === why(b)) || // two interests a day
            (shown[a] || "").localeCompare(shown[b] || ""),
        )[0];
        if (id) shown[id] = d;
        return id;
      },
      fill = (units, shown, d) => {
        const U = [...units],
          has = () => U.map((x) => x.id);
        for (const x of going) if (U.length < 2 && !has().includes(x.id)) U.push(x);
        let id = U.length < 2 && !U.some((x) => first.includes(x.id)) && next(first, shown, d, has(), true);
        if (id) U.push({ id, why: added.get(id) });
        // when an interest's units were all there this week and not opened, something new of the child's level takes the second place;
        // a harder one comes only when the easier ones are done or turned down
        const now = (L) => L.filter((x) => !far(x)),
          rested = (L) => L.filter((x) => !(shown[x] > addDays(d, -7)));
        while (
          U.length < 2 &&
          (id = [
            rested(now(line)),
            ...(U.length ? [rested(now(ideas))] : []),
            now(line),
            now(ideas),
            line,
            ideas,
          ].reduce((x, L) => x || next(L, shown, d, has()), null))
        )
          U.push({ id, why: why(id) });
        return U;
      },
      day = (shown, d) => {
        if (dayOff(d)) return { units: [] }; // a trip or a holiday: the cards wait for the day after
        const units = fill([], shown, d);
        return {
          units,
          idea: next(
            ideas,
            shown,
            d,
            units.map((x) => x.id),
          ),
        };
      };
    const rest = (shown) => Array.from({ length: UWDAYS - 1 }, (_, i) => day(shown, addDays(today, i + 1)));
    if (dayOff(today)) return [{ units: [] }, ...rest({ ...St.shown })];
    // today: what it already shows, or the day that Shuffle brought here
    const n = uwStep();
    // the cards on the board now, or those from before Shuffle when it goes all the way back; another level, chosen today, brings new ones
    let now = [St.board, St.first].find((B) => B?.date === today && B.step === n && (B.lv || lv) === lv);
    if (now) {
      const seen = { ...St.shown };
      // one started somewhere else today takes the place of one not opened yet
      if (!n)
        going.forEach((x) => {
          const at = now.units.findLastIndex((y) => uwState(y.id) !== "learning");
          if (at >= 0 && !now.units.some((y) => y.id === x.id)) now.units[at] = x;
        });
      now.units = fill(
        now.units.filter(
          (x) =>
            !uwNo(x.id) &&
            (uwState(x.id) === "learning" ||
              // one that came for an interest goes when the interest does
              (fresh(x.id) && (!x.why || why(x.id) === x.why || first.includes(x.id)))),
        ),
        seen,
        today,
      );
      if (!fresh(now.idea) || St.wait?.[uwTopicOf(now.idea)] > today)
        now.idea = next(
          ideas,
          seen,
          today,
          now.units.map((x) => x.id),
        );
    } else {
      const seen = { ...St.shown };
      for (let i = 0; i <= n; i++) now = day(seen, addDays(today, i));
      // two started ones fill the board: Shuffle still brings something new beside the first of them
      if (n && going.length > 1) {
        const s2 = { ...St.shown };
        let id;
        for (let i = 0; i < n; i++) id = next(line, s2, addDays(today, i), []) || id;
        if (id) now.units = [now.units[0], { id, why: why(id) }];
      }
      now = { date: today, step: n, lv, ...now };
    }
    St.board = now;
    if (!n) St.first = now;
    const shown = { ...St.shown };
    [...now.units.map((x) => x.id), now.idea].forEach((id) => id && (shown[id] = today));
    return [now, ...rest(shown)];
  });
}
const uwPicks = (day = dayNo) => uwDays()[day - dayNo]?.units || [];
// what an Unschooling family put in its plan itself, in its own order, until it is finished
const chosenLeft = () => (S.chosen || []).map(unitByK).filter((u) => u && !isDone(u.k));
// the book chapters among them (Today's picks are DeepKids units, so these have rows of their own)
const chosenRows = () =>
  chosenLeft()
    .filter((u) => u.board !== "unit")
    .map((u) =>
      taskRow({
        u,
        ty: "les",
        title: chT(u),
        sub: unitTrack(u),
        state: statusOf(u.k) === "learning" ? "going" : "none",
        open: `data-act="chapter" data-k="${esc(u.k)}"`,
        go: statusOf(u.k) === "learning" ? "Go on" : "Start",
      }),
    );
const uwLvl = (id) => `Level ${id.split(".L")[1]}`;
// the tag on a unit from a level above the child's, wherever one is offered
const aboveTag = (level, own) => (level > own ? `<span class="hightag">↑ Higher level</span>` : "");
const highTag = (id) => aboveTag(+id.split(".L")[1], S.levels?.[id.split(".")[0]] || S.levels?.sci || 3);
function uwUnit({ id, why }, i) {
  const u = DATA.units[id],
    gist = u.summary?.text || "";
  return `<div class="uw uw-unit ${subjClass(id.split(".")[0])}"><button class="plain uwopen" data-act="fxopen" data-u="${esc(id)}"><img src="${esc(unitPic(id))}" alt="" loading="lazy"><span class="uwb"><span class="eyebrow">${esc(why || u.topic)}</span><b>${esc(u.title)}</b>${highTag(id)}${i % 2 ? `<span class="sm muted">${esc(gist.slice(0, 110))}${gist.length > 110 ? "…" : ""}</span>` : ""}<span class="xs muted">${uwLvl(id)} · ${esc(u.topic)}</span></span></button>${uwTools("unit|" + id, u.title, { like: "unit|" + id, no: "uwno", done: "uwdone", u: id })}</div>`;
}
// a topic in a list: a small picture, its name, where it sits, and a Start button (the same row as every other list in Plan)
const uwRow = (id) => {
  const u = DATA.units[id];
  return `<div class="trow"><img class="tpic" src="${esc(unitPic(id))}" alt="" loading="lazy"><div class="grow"><b>${esc(u.title)}</b> <span class="pill">${uwState(id) === "learning" ? "Started" : "Not started"}</span> ${highTag(id)}<br><span class="xs muted">${esc(u.topic)} · ${uwLvl(id)}</span></div>${noBtn("uwno", `data-u="${esc(id)}"`, u.title)}<button class="btn xs soft" data-act="fxopen" data-u="${esc(id)}">${uwState(id) === "learning" ? "Go on" : "Start"}</button></div>`;
};
// what was started and is not finished: one widget, to the list
const uwGoingIds = () =>
  Object.keys(DATA.units || {})
    .filter((id) => uwState(id) === "learning")
    .sort((a, b) => uwTime(b) - uwTime(a));
// every card on Today can be hearted, turned down ("not for me": it leaves Today and a new one comes) or marked done
const uwTools = (key, label, o = {}) =>
  `<span class="uwtools">${o.like ? likeBtn(o.like, label, o.ink ? "inkheart" : "") : ""}${noBtn(o.no || "triedno", `data-k="${esc(key)}" ${o.u ? `data-u="${esc(o.u)}"` : ""}`, label)}${o.done === false ? "" : `<button class="plain uwic" data-act="${o.done || "tried"}" data-k="${esc(key)}" ${o.u ? `data-u="${esc(o.u)}"` : ""} aria-label="Mark as done: ${esc(label)}" title="Mark as done">${icon("check")}</button>`}</span>`;
// a game from one of today's units: opens the game itself, with the unit one step back
function uwGame(picks, day = dayNo) {
  const gm = (uxSt().game = uxSt().game || {}),
    find = (k) => {
      const [id, gid] = String(k || "").split("|"),
        g = DATA.units?.[id]?.games?.find((x) => x.id === gid);
      return g && !triedOut("game:" + k) ? { u: DATA.units[id], g } : null;
    };
  // the game stays the same all day, even after the family opens it and comes back, until it is done or turned down
  let it = find(gm[day]);
  if (!it) {
    const pool = picks
      .flatMap((p) => (DATA.units?.[p.id]?.games || []).map((g) => ({ u: DATA.units[p.id], g })))
      .filter((x) => !triedOut("game:" + x.u.id + "|" + x.g.id) && !uxNo().includes(x.u.id));
    const liked = pool.filter((x) => likeOn("game|" + x.u.id + "|" + x.g.id)),
      from = liked.length ? liked : pool;
    it = from[uwSeed(day) % Math.max(1, from.length)];
    if (it) {
      gm[day] = it.u.id + "|" + it.g.id;
      save();
    }
  }
  if (!it) return "";
  const { u, g } = it,
    key = u.id + "|" + g.id;
  return `<div class="uw uw-game k-games"><button class="plain uwopen" data-act="fxopen" data-u="${esc(u.id)}" data-part="flow.${esc(g.id)}"><span class="eyebrow">Game${g.mins ? " · " + g.mins + " min" : ""}</span><b>${esc(g.t)}</b><span class="xs muted">${g.pl ? esc(g.pl) + " · " : ""}from ${esc(u.title)}</span></button>${uwTools("game:" + key, g.t, { like: "game|" + key, ink: true })}</div>`;
}
// one idea outside their interests: what a board covers most days, our own now and then. If they take to it, it joins their interests
function uwNew(day = dayNo) {
  const id = uwDays()[day - dayNo]?.idea;
  if (!id) return "";
  const u = DATA.units[id],
    t = (DATA.ladder?.sci || []).find((x) => ixSlugOf(x) === uwTopicOf(id)),
    name = t?.name || u.topic;
  return `<div class="uw uw-new k-event"><span class="eyebrow">✨ Something new</span><b>${esc(u.title)}</b>${highTag(id)}<span class="sm">${esc((u.summary?.text || "").slice(0, 120))}…</span><span class="xs muted">Outside what ${esc(S.child || "your child")} picked. If it clicks, ${esc(name)} joins their interests.</span><span class="col uwacts"><button class="btn sm" data-act="uwtry" data-u="${esc(id)}" data-t="${esc(name)}">Try it</button><button class="btn soft sm" data-act="uwskip" data-t="${esc(uwTopicOf(id))}">Later</button></span>${uwTools("unit|" + id, u.title, { like: "unit|" + id, no: "uwno", done: false, u: id, ink: true })}</div>`;
}
// a new idea they spent time on, or finished, becomes an interest
function uwBite() {
  const tr = uxSt().trial;
  if (!tr || (uwTime(tr.id) < 180 && rank[uwState(tr.id)] < 2)) return;
  uxSt().trial = null;
  addInterest(tr.name);
  save();
  toast(`${tr.name} is now one of ${S.child ? S.child + "'s" : "their"} interests. More like it are on the way.`, 5000);
}
// a Today card for a thing to make, a lens moment or a trivia round: tap to open it, or say it is not for them
const uwTried = (cls, act, body, key) =>
  `<div class="uw uwtried ${cls}"><button class="plain uwopen uwgo" ${act}>${body}</button>${uwTools(key, key, { like: key, ink: true })}</div>`;
// the things to make for their interests (tagged in interests.json; for words a family typed, or a book or game at home, found
// by its words) that are neither made nor turned down: the nearest level to the child's that has any left
function uwMakePool() {
  const maps = likesNow().map((x) => ixMap(x.t)),
    fit = strmItems().filter(
      (B) =>
        !triedOut("make:" + B.id) &&
        maps.some((m) => (m.st ? m.st.includes(B.id) : m.w.length && ixHas(B.name + " " + B.idea, m.w))),
    ),
    gap = Math.min(...fit.map(strmGap));
  return fit.filter((B) => strmGap(B) === gap);
}
// the one thing to make from Streams for a day, a different one each day; one that was shown and not made can come back
const uwMakeId = (day = dayNo) =>
  uwStay(
    "make",
    day,
    () => {
      const began = strmItems().find((B) => justBegan("make:" + B.id) && !triedOut("make:" + B.id));
      if (began) return began.id;
      const pool = uwMakePool(),
        liked = pool.filter((x) => likeOn("make:" + x.id)),
        from = liked.length ? liked : pool;
      return from[uwSeed(day) % Math.max(1, from.length)]?.id;
    },
    (x) => !triedOut("make:" + x) && (justBegan("make:" + x) || uwMakePool().some((B) => B.id === x)),
  );
function uwMake(day = dayNo) {
  const B = strmItems().find((x) => x.id === uwMakeId(day));
  return B
    ? uwTried(
        "k-project",
        `data-act="strmopen" data-id="${esc(B.id)}"`,
        `<span class="eyebrow">Streams › ${strmOf(B).name} › Level ${B.level}</span><b>${esc(B.name)}</b>${aboveTag(B.level, ownLevel())}<span class="sm muted">${esc(B.idea || B.about)}</span><span class="xs muted">Level ${B.level} · ${B.steps.length} steps · You need: ${esc(B.need)}</span>`,
        "make:" + B.id,
      )
    : "";
}
// interests they might like next: the ones that share a topic or a thing to make with what they already like, and that have
// something to make or a lens waiting
function intSuggest() {
  const mine = intSt().map((x) => x.t),
    maps = mine.map(ixMap),
    near = (m) =>
      (m.t || []).filter((t) => maps.some((x) => x.t.includes(t))).length +
      (m.st || []).filter((k) => maps.some((x) => x.st?.includes(k))).length,
    fresh = (n, m) =>
      (m.st || []).some((id) => !triedOut("make:" + id)) ||
      lensAll().some((L) => L.for.includes(n) && L.moments.some((mo) => !triedOut(lensKey(L, mo))));
  return Object.entries(DATA.interests || {})
    .filter(([n, m]) => !mine.includes(n) && fresh(n, m))
    .map(([n, m]) => [n, near(m)])
    .sort((a, b) => b[1] - a[1])
    .slice(0, 4)
    .map((x) => x[0]);
}
// one big why question made for one of their interests (its "for"), at any level; one the family typed, or a book or game at
// home, is found by its words. The same one stays all day
function uwWhy(day = dayNo) {
  const mine = likesNow().map((x) => x.t),
    words = mine.filter((t) => !DATA.interests?.[t]).flatMap(searchWords),
    L = whyAll().filter(
      (x) =>
        !triedOut("why:" + x.n) &&
        (x.for.some((t) => mine.includes(t)) || words.some((w) => wordIn(x.q.toLowerCase(), w))),
    ),
    n = uwStay(
      "why",
      day,
      () => L[uwSeed(day) % Math.max(1, L.length)]?.n,
      (k) => L.some((x) => x.n === k),
    ),
    x = L.find((q) => q.n === n);
  return x
    ? uwTried(
        "k-warm",
        `data-act="why" data-n="${x.n}"`,
        `<span class="eyebrow">A big question</span><b>${esc(x.q)}</b>`,
        "why:" + x.n,
      )
    : "";
}
// when there is nothing left to make for their interests: a few more interests to add, one tap each
function uwMore() {
  if (uwMakePool().length || (uxSt().moreOff || "") > today) return "";
  const L = intSuggest();
  return L.length
    ? `<div class="uw k-prep"><span class="eyebrow">${intSt().length ? "You have made everything here" : "Things to make"}</span><b>What else might ${esc(S.child || "they")} like?</b><span class="row chips">${L.map((n) => `<button class="chip" data-act="intsuggest" data-t="${esc(n)}">${icon("plus")}${esc(n)}</button>`).join("")}</span><button class="link xs uwno" data-act="uwmoreoff">Not now</button></div>`
    : "";
}
// on Today for families who follow a board or the DeepKids track: the same three cards, once they have added interests
function intToday() {
  const C = [uwMake(), uwLens(), uwWhy(), uwTrivia(), uwMore()].filter(Boolean);
  return likesNow().length && C.length
    ? `<section class="sec"><h3 class="heading">From ${esc(S.child || "their")}${S.child ? "'s" : ""} interests</h3><div class="uwlist">${C.join("")}</div></section>`
    : "";
}
// one research paper, the closest to their interests; Shuffle moves on to the next
function uwPaper() {
  const L = rsForYou(),
    id = uwStay(
      "paper",
      dayNo,
      () => L[uwStep() % Math.max(1, L.length)]?.id,
      (x) => L.some((q) => q.id === x),
    ),
    p = L.find((q) => q.id === id);
  return p
    ? `<div class="uw uw-paper k-paper">${rsCard(p)}${uwTools("paper:" + p.id, p.title, { like: "paper|" + p.id, done: false })}</div>`
    : "";
}
const DAYLABEL = { refresh: "Refresher", project: "Project", exps: "Check-ins", mynote: "Your notes" };
// what the plan holds that is not a unit: the refresher, one project, the experiments they check on each day
function uwPlan() {
  const seen = new Set();
  return dayPlan(today)
    .filter((i) => DAYLABEL[i.kind] && (!i.done || i.kind === "exps") && !seen.has(i.kind) && seen.add(i.kind))
    .map((it) => {
      if (it.kind === "exps")
        return `<div class="uw k-exps"><span class="eyebrow">${DAYLABEL.exps}</span>${checkRows(checkIns(today))}</div>`;
      const [act, label] = itemAction(it, `data-id="${it.id}" data-date="${today}"`);
      return `<button class="uw uw-plan k-${it.kind}" ${act}><span class="eyebrow">${DAYLABEL[it.kind]}</span><b>${esc(it.title.replace(DAYLABEL[it.kind] + ": ", ""))}</b><span class="xs muted">${esc(label.replace(" the project", ""))}</span></button>`;
    });
}
/* Parent prep for Unschooling: what to gather for the units on the board that day */
function uwPrep(day) {
  const ids = uwPicks(day).map((p) => p.id),
    seen = new Set();
  return ids.flatMap((id) => {
    const u = unitBy("unit|" + id);
    return (u ? fxPrep(u, 1) : [])
      .filter((p) => !seen.has(p.id) && seen.add(p.id))
      .map((p) => ({ ...p, unit: DATA.units[id].title }));
  });
}
// Up next for Unschooling: the board's next days, each with its units and its new idea
function uwQueue() {
  const seen = new Set();
  return `<section class="sec"><div class="sech"><h3>Coming up for ${esc(S.child || "your child")}</h3></div><div class="col tight">${chosenRows().join("")}${uwDays()
    .slice(0, 7)
    .map((D, o) => {
      const L = [...D.units.map((x) => x.id), D.idea].filter((id) => id && !seen.has(id) && seen.add(id));
      return L.length
        ? `<h4 class="uwqday">${o ? (o > 1 ? shortDate(addDays(today, o)) : "Tomorrow") : "Today"}</h4>${L.map(uwRow).join("")}`
        : "";
    })
    .join("")}</div></section>`;
}
const uwPrepLeft = (L) => L.filter((p) => !prepGot(p)).length;
const uwDayName = (off) => (off === 0 ? "today" : off === 1 ? "tomorrow" : shortDate(addDays(today, off)));
function uwPrepCard(off = 0) {
  const a = uwPrep(dayNo + off),
    b = uwPrep(dayNo + off + 1),
    n = uwPrepLeft(a),
    m = uwPrepLeft(b);
  return `<button class="uw uw-prep k-prep" data-act="uwprep" data-d="${off}"><span class="eyebrow">Parent prep</span><b>${n ? n + " thing" + (n > 1 ? "s" : "") + " to get ready for " + uwDayName(off) : "Ready for " + uwDayName(off)}</b><span class="xs muted">${m ? m + " for " + uwDayName(off + 1) : "Nothing for " + uwDayName(off + 1) + " yet"} · See the list</span></button>`;
}
// the interests live in a bar above the menu; it opens the list to change
const uwIntView = () => {
  setSheetTitle("Interests");
  return profInterests(); // the same list as in set-up: topics by area, things to do, and what they love
};
const uwIntBar = () =>
  `<button class="uwbar" data-act="uwint"><b>${S.child ? esc(S.child) + "'s" : "Their"} interests</b><span class="pill">${intSt().length}</span><span class="uwbarbtn">See and add ${icon("next")}</span></button>`;
// the board's widgets in the order they are shown: a joke and a game, parent prep, what is going, two interests, a thing to make, a lens moment, a trivia round, a paper, the plan's extras, something new
function uwWidgets(picks, day = dayNo) {
  const now = day === dayNo;
  return [
    ...(now ? dayJokes(1) : []).map((j, i) => `<div class="uw uw-joke k-warm">${jokeCard(j, i)}</div>`),
    uwGame(picks, day),
    uwPrepCard(day - dayNo),
    ...picks.map(uwUnit),
    uwMake(day),
    uwLens(day),
    uwWhy(day),
    uwTrivia(day),
    now && uwMore(),
    now && uwPaper(),
    now && wbCard(),
    ...(now ? uwPlan() : []),
    uwNew(day),
    now &&
      `<button class="uw uw-more" data-act="moresheet">${icon("grid")}<b>More for today</b><span class="xs muted">quiz, photos, your reading</span></button>`,
  ].filter(Boolean);
}
// Plan, for Unschooling: what is planned for one day as a list, with arrows to the days either side
function uwPlanList() {
  const off = Math.max(0, Math.min(13, ui.uwday || 0));
  return `<section class="sec"><div class="row uwdays"><button class="btn soft sm" data-act="uwday" data-d="-1" aria-label="The day before" ${off ? "" : "disabled"}>${icon("back")}</button><h3>${off ? shortDate(addDays(today, off)) : "Today"}</h3><button class="btn soft sm" data-act="uwday" data-d="1" aria-label="The day after" ${off < 13 ? "" : "disabled"}>${icon("next")}</button></div>${offNote(addDays(today, off))}${dayOff(addDays(today, off)) ? "" : `<div class="uwlist">${uwWidgets(uwPicks(dayNo + off), dayNo + off).join("")}</div>`}</section>`;
}
function unschoolToday() {
  ui.uxFirst = ui.uxFirst ?? !uxSt().seen;
  uwBite();
  const off = dayOff(today),
    W = off ? [] : uwWidgets(uwPicks()),
    habit = dayPlan(today).find((i) => i.kind === "habit");
  uxSt().seen = 1;
  save();
  return `${findBar()}${
    ui.uxFirst && !uwStep() && !off
      ? `<section class="sec"><h2 class="uwhi">The best matches for ${esc(S.child || "your child")}'s interests</h2><p class="sm muted">Start anywhere. Tomorrow brings something different.</p></section>`
      : ""
  }${offNote(today)}${off ? "" : `<div class="daytools">${shufBtn("uwshuffle", uwStep())}</div>`}${habit ? `<div class="tt compact">${tRow(habit, today, null)}</div>` : ""}${chosenRows().length ? `<section class="sec"><h2>From your plan</h2><div class="col" style="gap:8px">${chosenRows().join("")}</div></section>` : ""}<div class="uwall">${[0, 1].map((c) => `<div class="uwcol">${W.filter((_, i) => i % 2 === c).join("")}</div>`).join("")}</div>${uwIntBar()}`;
}
Object.assign(ACT, {
  uwprep(b) {
    sfx("flip");
    openSheet({ mode: "uwprep", d: +b.dataset.d || 0 });
  },
  uwint() {
    sfx("flip");
    openSheet({ mode: "uwint" });
  },
  uwday(b) {
    ui.uwday = Math.max(0, Math.min(13, (ui.uwday || 0) + +b.dataset.d));
    sfx("flip");
    render();
    playEnter();
  },
  uwshuffle(b) {
    const n = uwStep() + +b.dataset.d;
    if (n < 0) return;
    uxSt().step = { date: today, n };
    sfx("flip");
    save();
    render();
    playEnter();
  },
  intsuggest(b) {
    addInterest(b.dataset.t);
    sfx("win");
    toast(`${b.dataset.t} added to ${S.child || "their"} interests`, 3500);
    commit();
  },
  uwmoreoff() {
    uxSt().moreOff = addDays(today, 7);
    sfx("flip");
    commit();
  },
  uwdone(b) {
    unitMarked(b.dataset.u);
    sfx("ok");
    toast("Marked as done");
    commit();
  },
  uwno(b) {
    uxNo().push(b.dataset.u);
    delete likeSt()["unit|" + b.dataset.u];
    sfx("flip");
    toast("Okay, we won't suggest that one again");
    commit();
  },
  uwtry(b) {
    uxSt().trial = { id: b.dataset.u, name: b.dataset.t };
    save();
    fxOpen(b.dataset.u);
  },
  uwskip(b) {
    uxSt().wait = { ...uxSt().wait, [b.dataset.t]: addDays(today, 21) };
    sfx("flip");
    toast("Okay, that topic can come back in three weeks");
    commit();
  },
});
