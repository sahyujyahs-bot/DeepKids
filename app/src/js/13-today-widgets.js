/* Today for Unschooling families: no calendar, a board of widgets. Jokes and games first, then the units that best
   match what the child is curious about, what was started, a paper, one new idea outside their interests, and what the
   plan would have held (refresher, projects, check-ins). interests.json says which topics and words each interest means. */
const uxSt = () => (S.ux = S.ux || { skip: [] });
const ixHas = (text, words) =>
  words.some((w) => new RegExp("\\b" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).test(text.toLowerCase()));
// the unit-id topic (the middle part of sci.<topic>.<subtopic>.L3) of a ladder topic by its name
const ixSlugOf = (t) => t.levels[0]?.[1]?.[0]?.[0].split(".")[1];
// what an interest means: from interests.json; a topic added later by its name; or just the words typed
function ixMap(name) {
  const m = DATA.interests?.[name];
  if (m) return m;
  const t = (DATA.ladder?.sci || []).find((x) => x.name.toLowerCase() === name.toLowerCase());
  return t ? { t: [ixSlugOf(t)], w: [] } : { t: [], w: [name.toLowerCase()] };
}
const _ixUnits = {};
// the units for an interest, whatever their level: its own topics before looser matches, the child's level first within each
function ixUnits(name) {
  const lvl = S.levels?.sci || 3,
    key = name + "|" + lvl + "|" + (S.levels?.math || 3);
  if (_ixUnits[key]) return _ixUnits[key];
  const m = ixMap(name),
    L = (id) => +id.split(".L")[1],
    life = new Set(
      lifeGuess(name)
        .links.map((l) => l.k.replace(/^unit\|/, ""))
        .filter((id) => DATA.units?.[id]),
    ),
    rows = Object.entries(DATA.units || {})
      .map(([id, u]) => {
        const p = id.split("."),
          own = (p[0] === "sci" && m.t.includes(p[1])) || m.s?.includes(p[0]),
          tier = own ? 0 : life.has(id) || ixHas(u.title + " " + (u.subtopic || ""), m.w) ? 1 : 2;
        return { id, tier, gap: Math.abs(L(id) - (S.levels?.[p[0]] || 3)), order: u.order };
      })
      .filter((r) => r.tier < 2)
      .sort((a, b) => a.tier - b.tier || a.gap - b.gap || a.order - b.order);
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
  const own = intSt().map((x) => ({ name: x.t, why: x.t, ids: [] })),
    moments = lifeSt()
      .slice(-12)
      .map((m) => ({
        name: m.title || m.text || "",
        why: (LIFEK[m.kind]?.[1] || "Something they did") + ": " + (m.title || m.text || ""),
        ids: (m.links || []).map((l) => l.k.replace(/^unit\|/, "")).filter((id) => DATA.units?.[id]),
      })),
    classes = [...new Set((S.events || []).map((e) => e.title))]
      .slice(0, 6)
      .map((t) => ({ name: t, why: t + " class", ids: [] }));
  return [...own, ...moments, ...classes].filter((x) => x.name);
}
const uwState = (id) => fxUnitSt("unit|" + id);
// units to offer: one from each interest in turn, not yet begun; the first visit shows the closest, later days move along
function uwPicks(n, day = dayNo, first = ui.uxFirst) {
  const lists = ixSources().map((x) => ({
      name: x.why,
      ids: [...new Set([...x.ids, ...ixUnits(x.name)])].filter((id) => uwState(id) === "none"),
    })),
    out = [];
  lists.forEach((l) => {
    const k = first ? 0 : (day * 3) % Math.max(1, l.ids.length);
    l.ids = [...l.ids.slice(k), ...l.ids.slice(0, k)];
  });
  for (let i = 0; out.length < n && lists.some((l) => l.ids[i]); i++)
    lists.forEach((l) => {
      const id = l.ids[i];
      if (id && out.length < n && !out.some((o) => o.id === id)) out.push({ id, why: l.name });
    });
  return out;
}
const uwLvl = (id) => `Level ${id.split(".L")[1]}`;
function uwUnit({ id, why }, i) {
  const u = DATA.units[id],
    gist = u.summary?.text || "";
  return `<button class="uw uw-unit ${["shape0", "shape1", "shape2"][i % 3]}" data-act="fxopen" data-u="${esc(id)}"><img src="${esc(unitPic(id))}" alt="" loading="lazy"><span class="uwb"><span class="eyebrow">${why ? "Because of " + esc(why) : esc(u.topic)}</span><b>${esc(u.title)}</b>${i % 2 ? `<span class="sm muted">${esc(gist.slice(0, 110))}${gist.length > 110 ? "…" : ""}</span>` : ""}<span class="xs muted">${uwLvl(id)} · ${esc(u.topic)}</span></span></button>`;
}
// started and not finished
const uwGoingIds = () =>
  Object.keys(DATA.units || {})
    .filter((id) => uwState(id) === "learning")
    .sort((a, b) => uwTime(b) - uwTime(a))
    .slice(0, 2);
function uwGoing() {
  return uwGoingIds().map((id) => {
    const X = fxStates(id),
      pct = Math.round((100 * X.filter((z) => z === "done").length) / Math.max(1, X.length));
    return `<button class="uw uw-go" data-act="fxopen" data-u="${esc(id)}"><span class="eyebrow">Finish what you started</span><b>${esc(DATA.units[id].title)}</b><span class="fxbar"><i style="width:${pct}%"></i></span><span class="xs muted">${pct}% done · Continue</span></button>`;
  });
}
const uwTime = (id) => Object.values(fxSt().time[id] || {}).reduce((a, b) => a + b, 0);
// a game from one of the units that match: opens the unit
function uwGame(picks) {
  const u = picks.map((p) => DATA.units[p.id]).find((x) => x.games?.length),
    g = u?.games[dayNo % u.games.length];
  return g
    ? `<button class="uw uw-game" data-act="fxopen" data-u="${esc(u.id)}"><span class="eyebrow">Game${g.mins ? " · " + g.mins + " min" : ""}</span><b>${esc(g.t)}</b><span class="xs muted">${g.pl ? esc(g.pl) + " · " : ""}from ${esc(u.title)}</span></button>`
    : "";
}
// one idea outside what they chose; if they take to it, it becomes an interest
function uwNew() {
  const own = new Set(intSt().flatMap((x) => ixMap(x.t).t)),
    skip = uxSt().skip,
    lvl = S.levels?.sci || 3,
    T = (DATA.ladder?.sci || []).filter((t) => {
      const s = ixSlugOf(t);
      return (
        s && !own.has(s) && !skip.includes(s) && Object.keys(DATA.units).some((id) => id.startsWith("sci." + s + "."))
      );
    });
  if (!T.length) return "";
  const t = T[(dayNo * 7) % T.length],
    slug = ixSlugOf(t),
    id = Object.keys(DATA.units)
      .filter((x) => x.startsWith("sci." + slug + ".") && uwState(x) === "none")
      .sort((a, b) => Math.abs(+a.split(".L")[1] - lvl) - Math.abs(+b.split(".L")[1] - lvl))[0];
  if (!id) return "";
  const u = DATA.units[id];
  return `<div class="uw uw-new"><span class="eyebrow">✨ Something new</span><b>${esc(u.title)}</b><span class="sm">${esc((u.summary?.text || "").slice(0, 120))}…</span><span class="xs muted">Outside what ${esc(S.child || "your child")} picked. If it clicks, ${esc(t.name)} joins their interests.</span><span class="row nowrap"><button class="btn sm" data-act="uwtry" data-u="${esc(id)}" data-t="${esc(t.name)}">Try it</button><button class="btn soft sm" data-act="uwskip" data-t="${esc(slug)}">Not now</button></span></div>`;
}
// a new idea they spent time on, or finished, becomes an interest
function uwBite() {
  const tr = uxSt().trial;
  if (!tr || (uwTime(tr.id) < 180 && rank[uwState(tr.id)] < 2)) return;
  uxSt().trial = null;
  addInterest(tr.name);
  save();
  toast(`${tr.name} is now one of ${S.child || "their"} interests. More like it are on the way.`, 5000);
}
// what the plan would have held that is not a lesson: refresher, a paper, projects, check-ins, notes
function uwPlan() {
  return dayPlan(today)
    .filter((i) => ["refresh", "paper", "finish", "project", "exps", "mynote"].includes(i.kind) && !i.done)
    .map((it) => {
      const [act, label] = itemAction(it, `data-id="${it.id}" data-date="${today}"`);
      return it.kind === "paper" && it.p
        ? `<div class="uw uw-paper">${rsCard(it.p)}</div>`
        : `<button class="uw uw-plan" ${act}><span class="eyebrow">${esc(DAYLABEL[it.kind] || "Today")}</span><b>${esc(it.title)}</b><span class="xs muted">${esc(label)}</span></button>`;
    });
}
const DAYLABEL = {
  refresh: "Refresher",
  finish: "Finish",
  project: "Project",
  exps: "Check-ins",
  mynote: "Your notes",
};
const uwInterests = () => `<div class="uw uw-int">${intBox()}</div>`;
/* Parent prep for Unschooling: what to gather for the units on the board today and the ones that come tomorrow */
const uwDay = (day) => (day === dayNo ? uwPicks(ui.uxFirst ? 6 : 4) : uwPicks(4, day, false));
// the two units at the top of each day's board are the ones to get ready for; the rest are there to browse
const uwFocus = (day) => uwDay(day).slice(0, 2);
function uwPrep(day) {
  const ids = [...(day === dayNo ? uwGoingIds() : []), ...uwFocus(day).map((p) => p.id)],
    seen = new Set();
  return ids.flatMap((id) => {
    const u = unitBy("unit|" + id);
    return (u ? fxPrep(u, 1) : [])
      .filter((p) => !seen.has(p.id) && seen.add(p.id))
      .map((p) => ({ ...p, unit: DATA.units[id].title }));
  });
}
// the plan's sessions for the shopping list: a family's lessons, or for Unschooling each day's top two units
const planSessions = () =>
  S.unschool
    ? [0, 1, 2, 3, 4, 5, 6].flatMap((d) =>
        uwFocus(dayNo + d).map((p) => ({
          date: addDays(today, d),
          subj: p.id.split(".")[0],
          u: unitBy("unit|" + p.id),
          n: 1,
          tot: 1,
        })),
      )
    : upcoming();
// Up next for Unschooling: the units that best match the interests, not a dated queue
const uwQueue = () =>
  `<section class="sec"><div class="sech"><h3>Matched to their interests</h3></div><div class="uwlist">${uwPicks(12, dayNo, true).map(uwUnit).join("")}</div></section>`;
const uwPrepLeft = (L) => L.filter((p) => !S.prep[p.id]).length;
function uwPrepCard() {
  const a = uwPrep(dayNo),
    b = uwPrep(dayNo + 1),
    n = uwPrepLeft(a),
    m = uwPrepLeft(b);
  return `<button class="uw uw-prep" data-act="uwprep"><span class="eyebrow">Parent prep</span><b>${n ? n + " thing" + (n > 1 ? "s" : "") + " to get ready for today" : "Today is ready"}</b><span class="xs muted">${m ? m + " for tomorrow" : "Nothing for tomorrow yet"} · See the list</span></button>`;
}
function uwPrepView() {
  setSheetTitle("Parent prep");
  const part = (title, L) =>
    `<section class="card r-you tint"><div class="sech"><h3>${title}</h3><span class="pill">${L.length - uwPrepLeft(L)} of ${L.length}</span></div>${
      L.length
        ? `<div class="col" style="gap:0">${L.map((p) => `<div class="taskrow ${S.prep[p.id] ? "done" : ""}"><button class="ckb" data-act="prep" data-id="${p.id}" aria-label="Ready: ${esc(p.task)}">${icon("check")}</button><div><b>${esc(p.task)}</b><p class="xs muted">${esc(p.unit)} · ${esc(p.where)}</p></div></div>`).join("")}</div>`
        : `<p class="note">Nothing to get ready.</p>`
    }</section>`;
  return part("For today's units", uwPrep(dayNo)) + part("For tomorrow's units", uwPrep(dayNo + 1));
}
// the board's widgets in the order they are shown
function uwWidgets(picks) {
  return [
    ...dayJokes(2).map((j, i) => `<div class="uw uw-joke">${jokeCard(j, i)}</div>`),
    uwGame(picks),
    uwPrepCard(),
    ...uwGoing(),
    ...picks.map((p, i) => uwUnit(p, i)),
    ...uwPlan(),
    uwNew(),
    uwInterests(),
    `<button class="uw uw-more" data-act="moresheet">${icon("grid")}<b>More for today</b><span class="xs muted">quiz, photos, your reading</span></button>`,
  ].filter(Boolean);
}
// Plan, for Unschooling: the same widgets as one list, one under another, with tomorrow's units after them
function uwPlanList() {
  const tm = uwDay(dayNo + 1);
  return `<section class="sec"><div class="sech"><h3>Planned for today</h3></div><div class="uwlist">${uwWidgets(uwDay(dayNo)).join("")}</div></section>
   <section class="sec"><div class="sech"><h3>Coming tomorrow</h3></div><div class="uwlist">${tm.map((p, i) => uwUnit(p, i)).join("")}${uwPrepCard()}</div></section>`;
}
function unschoolToday() {
  ui.uxFirst = ui.uxFirst ?? !uxSt().seen;
  uwBite();
  const W = uwWidgets(uwPicks(ui.uxFirst ? 6 : 4));
  uxSt().seen = 1;
  save();
  return `${lessonLinkCard()}${findBar()}${
    ui.uxFirst
      ? `<section class="sec"><h2 class="uwhi">The best matches for ${esc(S.child || "your child")}'s interests</h2><p class="sm muted">Start anywhere. Tomorrow brings something different.</p></section>`
      : ""
  }<div class="uwall">${[0, 1].map((c) => `<div class="uwcol">${W.filter((_, i) => i % 2 === c).join("")}</div>`).join("")}</div>`;
}
Object.assign(ACT, {
  uwprep() {
    sfx("flip");
    openSheet({ mode: "uwprep" });
  },
  uwtry(b) {
    uxSt().trial = { id: b.dataset.u, name: b.dataset.t };
    save();
    fxOpen(b.dataset.u);
  },
  uwskip(b) {
    uxSt().skip.push(b.dataset.t);
    sfx("flip");
    commit();
  },
});
