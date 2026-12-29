/* Learning from life: classes, outings, cooking, gardening, something the child said. Each one is kept as a moment,
   linked to the topics it teaches (badminton: forces and materials; music: sound and patterns), counted as hours,
   built up into skills, offered to the queue, and shown in Progress and on the transcript. */
const LIFEK = {
  did: ["🧺", "Did"],
  said: ["💬", "Said or asked"],
  went: ["🚌", "Went somewhere"],
  class: ["🏸", "Class or practice"],
};
const SKILLCAT = {
  sport: "Sport",
  movement: "Movement",
  music: "Music",
  art: "Art and craft",
  language: "Language",
  mind: "Thinking games",
  life: "Life skills",
  other: "Other",
};
const lifeSt = () => (S.moments = S.moments || []);
// the child's interests ("dinosaurs", "stitching"): kept apart from the calendar, each linked to topics
const intSt = () => (S.interests = S.interests || []);
// what the child likes: the interests, and the books and games they have at home
const likesNow = () => [...intSt(), ...(S.inv || []).map((i) => ({ t: i.name.replace(/([a-z])([A-Z])/g, "$1 $2") }))];
// what a family searches for becomes an interest, with its units, even one we have nothing on yet: any track, from Today or the Library
function searchInterest(q) {
  q = (q || "").trim().slice(0, 40);
  if (
    q.length < 3 ||
    isQuestion(q) ||
    q.split(/\s+/).length > 4 ||
    intSt().some((x) => x.t.toLowerCase() === q.toLowerCase())
  )
    return;
  addInterest(q);
  save();
  toast(`“${q}” is now one of ${S.child ? S.child + "'s" : "their"} interests`, 3500);
}
// the box to type a new interest in
const intAddRow = () =>
  `<span class="row nowrap"><input class="inp" maxlength="40" placeholder="Add one, like volcanoes or Lego"><button class="btn soft sm" data-act="intadd">Add</button></span>`;
// the interests as chips to remove, with a box to add one: on Unschooling's Today and in Plan settings
const intBox = () =>
  `<div class="intbox"><span class="eyebrow">What ${esc(S.child || "they")} is curious about</span><span class="row chips">${intSt()
    .map(
      (x) =>
        `<span class="chip uwchip">${esc(x.t)}<button class="plain" data-act="intx" data-id="${x.id}" aria-label="Remove ${esc(x.t)}">×</button></span>`,
    )
    .join("")}</span>${intAddRow()}${lensChips()}${matchAfter("int")}</div>`;
// the units an interest links to: for one on our list, the three units tagged with it nearest the child's level
function intLinks(t) {
  const L = lifeGuess(t).links,
    ours = (k) => k.startsWith("unit|");
  if (!DATA.interests?.[t]) return L;
  const near = ixUnits(t)
    .map((id) => "unit|" + id)
    .slice(0, 3);
  return [...near.map((k) => ({ k, why: L.find((l) => l.k === k)?.why || "" })), ...L.filter((l) => !ours(l.k))];
}
// an interest finds its topics and spreads them through Up next, so there is nothing more to do
function addInterest(t) {
  t = t.trim();
  if (!t || intSt().some((x) => x.t.toLowerCase() === t.toLowerCase())) return;
  const x = { id: newId(), t, date: today, links: intLinks(t), queued: [] };
  intSt().push(x);
  intQueue(x);
  return x;
}
// the interest's topics not yet in the plan go in, spread through it (intLeads). `put` keeps which chapter each topic tag
// brought into the plan (none if it was there already), as another board or class has another chapter for it
function intQueue(x) {
  const own = familyExtras();
  const L = x.links.filter((l) => !x.queued.includes(l.k) && lifeTarget(l.k).u),
    U = L.map((l) => lifeTarget(l.k).u);
  U.filter((u) => S.subjects.includes(u.subj)).forEach((u) => planLesson(u.subj, u.k));
  _sess = null;
  _planMemo = _planMemo && {};
  x.queued = [...x.queued, ...L.map((l) => l.k)];
  intPut(x, own);
  return U;
}
// the lessons added to the plan by the family, not by an interest
function familyExtras() {
  const put = new Set(intSt().flatMap((x) => Object.values(x.put || {})));
  return new Set(
    Object.values(S.extra || {})
      .flat()
      .filter((k) => !put.has(k)),
  );
}
function intPut(x, own) {
  const extra = Object.values(S.extra || {}).flat();
  x.queued.forEach((k) => {
    const { u, tag } = lifeTarget(k);
    if (tag) x.put = { ...x.put, [k]: u && extra.includes(u.k) && !own.has(u.k) ? u.k : "" }; // "": nothing to put in
  });
}
// takes an interest's lessons (`ks`: its units, and the chapters it put in) out of the plan: those not begun, and not there
// for another interest, something they did, a goal or because the family chose them
function intUnqueue(ks) {
  const keep = new Set([
      ...[...intSt(), ...lifeSt()].flatMap((y) => (y.queued || []).map((k) => lifeTarget(k).u?.k)),
      ...(S.goals?.learn?.ks || []),
      ...(S.chosen || []),
    ]),
    gone = new Set(ks.filter((k) => !keep.has(k) && statusOf(k) === "none")),
    out = (o) => Object.fromEntries(Object.entries(o || {}).map(([s, L]) => [s, L.filter((k) => !gone.has(k))]));
  S.next = out(S.next);
  S.extra = out(S.extra);
}
function dropInterest(x) {
  S.interests = intSt().filter((y) => y !== x);
  intUnqueue([...x.queued, ...Object.values(x.put || {})]);
}
// when units are written or the child's track or level changes, each interest's links are found again: new ones go into Up next
// ahead of the usual spread, and those that no longer fit leave it. The first time, only interests the family already queued are filled in
function intSync() {
  if (!S?.setup) return;
  const stamp = [Object.keys(DATA.units || {}).length, DATA.items.length, trackKey(), JSON.stringify(S.levels)].join(
    ":",
  );
  if (S.intStamp === stamp) return;
  const had = !!S.intStamp,
    first = !S.intStamp?.includes("{"), // saved before `put` was kept: what is in the plan now is what they put there
    fresh = [],
    gone = [];
  S.intStamp = stamp;
  intSt().forEach((x) => {
    const L = intLinks(x.t),
      has = (k) => L.some((l) => l.k === k),
      more = L.some((l) => !x.queued.includes(l.k) && lifeTarget(l.k).u),
      fill = more && (had || x.queued.length);
    gone.push(...x.queued.filter((k) => !has(k)));
    x.queued = x.queued.filter(has);
    x.links = L;
    if (first) intPut(x, new Set());
    const moved = Object.keys(x.put || {}).filter((k) => !x.queued.includes(k) || lifeTarget(k).u?.k !== x.put[k]);
    gone.push(...moved.map((k) => x.put[k]));
    x.queued = x.queued.filter((k) => !moved.includes(k));
    if (moved.length) x.put = Object.fromEntries(Object.entries(x.put).filter(([k]) => !moved.includes(k)));
    if (fill || moved.length) fresh.push(x);
  });
  intUnqueue(gone);
  const count = () => Object.values(S.extra || {}).flat().length,
    more = fresh.filter((x) => {
      const n = count();
      intQueue(x);
      return count() > n;
    });
  save();
  if (more.length)
    toast(
      `New topics for ${more.length > 3 ? "their interests" : more.map((x) => x.t).join(", ")} are in Up next`,
      5000,
    );
}
const lifeBy = (id) => lifeSt().find((m) => m.id === id);
// the topics a moment can link to: every DeepKids unit, and the maths, English, Hindi and social topic tags
// (app/content/life/tags.json), each of which stands for its chapters in every board
function lifePool() {
  return [
    ...Object.entries(DATA.units || {}).map(([id, x]) => ({ k: "unit|" + id, s: id.split(".")[0], t: x.title })),
    ...(onBoardTrack() ? DATA.life?.tags || [] : []).map((t) => ({ k: t.id, s: t.subj, t: t.name })),
  ];
}
// what a link points to: a unit, or a tag and the chapter that teaches it on the family's board, nearest the child's level
function lifeTarget(k) {
  const tag = (DATA.life?.tags || []).find((t) => t.id === k);
  if (!tag) return { u: unitBy(k), name: unitBy(k) && chT(unitBy(k)) };
  const lv = S.levels?.[tag.subj] || 3,
    u = tag.chapters
      .map(unitBy)
      .filter((x) => x && boardsOn().includes(x.board) && S.subjects.includes(x.subj))
      .sort((a, b) => Math.abs(a.level - lv) - Math.abs(b.level - lv))[0];
  return { u, tag, name: tag.name };
}
const lifeSubj = (k) => {
  const x = lifeTarget(k);
  return SUBJ[x.u?.subj || x.tag?.subj] || (x.tag?.subj === "social" ? "Social studies" : "");
};
// only what happened: "Did not cook dosa; we watched a movie instead" keeps the movie, "space but not dinosaurs"
// keeps space. A clause that says it didn't happen is dropped.
const LIFE_NOT = /\b(not|never|no|nothing|without|skipped|didn'?t|couldn'?t|wasn'?t|weren'?t|won'?t|cannot)\b/;
const lifeHappened = (text) =>
  text
    .split(/[;.,\n]|\bbut\b|\bexcept\b|\binstead\b/i)
    .filter((c) => !LIFE_NOT.test(c.toLowerCase()))
    .join(". ");
// the units and tags whose title, topic or summary share the most words with these (skipping keys already chosen);
// with topics named, only units in those topics, so "pressure" in a cooker never lands on blood pressure
function lifeUnitsFor(words, chosen, n, topics) {
  const W = [...words].filter((w) => !SHELF_SKIP.has(w));
  if (!W.length) return [];
  return (
    lifePool()
      .filter((p) => !topics || topics.includes(DATA.units?.[p.k.slice(5)]?.topic))
      .map((p) => {
        const x = DATA.units?.[p.k.slice(5)],
          head = shelfWords([p.t, x?.topic, x?.subtopic].join(" ")),
          about = shelfWords([x?.summary?.text, ...(x?.parts || []).map((q) => q[1])].join(" "));
        return { k: p.k, n: W.filter((w) => head.has(w)).length * 2 + W.filter((w) => about.has(w)).length };
      })
      // one shared word in a long summary is chance, not a match: it takes a word in the title or topic, or two in the summary
      .filter((p) => p.n >= 2 && !chosen.some((l) => l.k === p.k))
      .sort((a, b) => b.n - a.n)
      .slice(0, n)
      .map((p) => p.k)
  );
}
// one slip of the keyboard still matches ("atheletics" is "athletics"): the same but for one letter more, fewer, different or swapped
const lifeNear = (a, b) => {
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  while (i < a.length && a[i] === b[i]) i++;
  return (
    a.slice(i + 1) === b.slice(i + 1) ||
    a.slice(i + 1) === b.slice(i) ||
    a.slice(i) === b.slice(i + 1) ||
    (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2))
  );
};
// the library first (activities parents write about, each with its topics), then the parent's words against what
// each unit and tag is about
function lifeGuess(text) {
  text = lifeHappened(text);
  if (!text.trim()) return { skill: null, cat: null, links: [], known: true };
  const t = text.toLowerCase(),
    words = t.match(/[a-z]{7,}/g) || [],
    has = (w) =>
      new RegExp("\\b" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b").test(t) ||
      (w.length >= 7 && !w.includes(" ") && words.some((x) => lifeNear(x, w))),
    A = (DATA.life?.acts || [])
      .map((a) => ({
        a,
        n:
          a.words.filter(has).length +
          (has(a.name.toLowerCase()) ? 2 : 0) +
          // a one- or two-word interest ("art", "space") also matches the activities named after it
          (t.split(/\s+/).length <= 2 && a.name.toLowerCase().split(/\W+/).includes(t.trim()) ? 1 : 0),
      }))
      .filter((x) => x.n)
      .sort((x, y) => y.n - x.n)
      .slice(0, 2)
      .map((x) => x.a),
    links = [];
  // a board's chapters are matched only for a family on a board; everyone else gets DeepKids units
  A.forEach((a) =>
    a.links.forEach(
      (l) =>
        (onBoardTrack() || l.k.startsWith("unit|")) &&
        (links.some((x) => x.k === l.k) || links.push({ k: l.k, why: l.why || "" })),
    ),
  );
  if (links.length < 3)
    lifeUnitsFor(shelfWords(text), links, 3 - links.length).forEach((k) => links.push({ k, why: "" }));
  return {
    skill: A.find((a) => a.skill)?.skill || null,
    cat: A.find((a) => a.skillcat)?.skillcat || null,
    links: links.slice(0, 6),
    known: A.length > 0,
  };
}
// the library's topics first; with AI on, DeepKids also explains what they did, and the units whose ideas it names follow
async function lifeLink(m) {
  const given = m.links || [],
    g = lifeGuess(m.title + " " + (m.text || ""));
  m.cat = m.cat || g.cat;
  if (m.kind === "class" || m.kind === "did") m.skill = m.skill || g.skill;
  m.links = g.links;
  await lifeAsk(m);
  // a link the caller already knew (a photo filed under a chapter) stays first
  m.links = [...given, ...m.links.filter((l) => !given.some((x) => x.k === l.k))].slice(0, 6);
}
// AI explains what they did (how the pressure cooker works, why unsoaked dal takes longer) and names the ideas in it;
// the app, not the AI, finds the units that teach those ideas
async function lifeAsk(m) {
  delete m.noExplain;
  if (!SAMPLE || !fxAIOn()) {
    m.noExplain = "plus";
    return;
  }
  const prompt = `A parent home-schooling a child aged ${S.age || "6 to 10"} in India told us about this:
Kind: ${LIFEK[m.kind][1]}. Title: ${m.title}. Details: ${m.text || "(none)"}. Time: ${m.mins || 0} minutes.
Explain the actual thing they did, as a great teacher would to the parent and child together. Use only what really happened: if they say something did not happen, or was only talked about, leave it out. If it was rest or sleep, explain why the body needs it.
Write 3 to 5 short parts. Each has a plain heading that is a question or a name for the idea (for example "How does a pressure cooker cook faster?" or "Why does dal that was not soaked take longer than rice?") and 2 to 4 plain sentences that really explain it, with the true reason, using what is in their kitchen, home or street. Go specific to this activity, not general facts about the topic.
Rules: no baby talk and no false simplifying; say "we think" or "some people say" where people disagree; credit Indian knowledge and the people who did the work where it fits; any living being, and cells, germs and other life, is "who" or "she/he/they", never "it".
Then list 3 to 6 science or maths ideas the explanation used, each in one to three plain words ("pressure", "boiling point", "fermentation"), and name the 1 to 3 subjects below that teach them, copied exactly: ${[...new Set(Object.values(DATA.units || {}).map((x) => x.topic))].join("; ")}.
If this is a skill the child is building (a sport, instrument, art, dance, language, a game like chess, cooking), name the skill in one or two words ("Badminton", "Carnatic singing") and pick its kind: sport, movement, music, art, language, mind, life or other. Otherwise the skill is null.
Reply with only JSON: {"explain":[{"h":"<heading>","p":"<text>"}],"concepts":["<idea>"],"topics":["<subject>"],"skill":null,"cat":null}`;
  try {
    const r = await SAMPLE.json(prompt, { modelTier: "default", cache: false }),
      E = (r?.explain || []).filter((x) => x?.h && x?.p).slice(0, 5);
    if (E.length) m.explain = E.map((x) => ({ h: String(x.h).slice(0, 120), p: String(x.p).slice(0, 700) }));
    const U = lifeUnitsFor(
      shelfWords((r?.concepts || []).slice(0, 6).join(" ")),
      m.links,
      6,
      r?.topics?.length ? r.topics : null,
    );
    // the units for this activity's ideas come before the library's wider guesses
    m.links = [...U.map((k) => ({ k, why: "" })), ...m.links].slice(0, 6);
    if (r?.skill && !m.skill) m.skill = String(r.skill).slice(0, 40);
    if (r?.cat && SKILLCAT[r.cat]) m.cat = r.cat;
  } catch (e) {
    m.noExplain = aiError(e);
  }
}
// a class or practice builds a skill named after it; tuition in a school subject doesn't
const lifeSkillOf = (title) =>
  /tuition|coaching|homework|maths|math|science|english|hindi|school/i.test(title) ? null : title.trim().slice(0, 40);
// shows a moment in place of the form or check-in that saved it, so Back returns to where the parent was
function lifeShow(id, busy) {
  if (!sheet.open) return openSheet({ mode: "moment", id, busy });
  ui.sheet = { mode: "moment", id, busy };
  sheet.close(); // the moment is a page: the form's window closes under it
  render();
  scrollTo(0, 0);
  updBack();
}
// saves a moment and finds its topics; quiet (a class just marked done) skips showing them
async function lifeRecord(m, quiet) {
  m = { id: newId(), date: today, links: [], queued: [], ...m };
  if (m.kind === "class" && !m.skill) m.skill = lifeSkillOf(m.title);
  // checking in on the same class again replaces that day's moment
  S.moments = lifeSt().filter((x) => x.id !== m.id && !(m.ev && x.ev === m.ev && x.date === m.date));
  S.moments.push(m);
  commit();
  if (!quiet) lifeShow(m.id, true);
  await lifeLink(m);
  if (ui.sheet?.id === m.id) ui.sheet.busy = false;
  commit();
  if (ui.sheet?.mode === "moment") renderSheet();
}
// every skill: its kind, sessions, hours and the dates it ran
function lifeSkills() {
  const K = {};
  lifeSt().forEach((m) => {
    if (!m.skill) return;
    const x = (K[m.skill.toLowerCase()] = K[m.skill.toLowerCase()] || {
      name: m.skill,
      cat: m.cat,
      n: 0,
      mins: 0,
      from: m.date,
      to: m.date,
    });
    x.n++;
    x.mins += +m.mins || 0;
    x.cat = x.cat || m.cat;
    if (m.date < x.from) x.from = m.date;
    if (m.date > x.to) x.to = m.date;
  });
  return Object.values(K).sort((a, b) => b.mins - a.mins);
}
// a topic's name opens its lesson (Back returns to the list)
const lifeOpen = (x) =>
  x.u
    ? `<button class="plain lifeopen" data-act="chapter" data-k="${esc(x.u.k)}" aria-label="Open ${esc(x.name)}"><b>${esc(x.name)}</b> ${icon("next")}</button>`
    : `<b>${esc(x.name)}</b>`;
// where the topic's lesson stands: done, coming up soon, later in the plan, or not in the plan
const lifeWhen = (k) => {
  const u = lifeTarget(k).u,
    has = (L) => L.some((z) => z.k === u.k);
  return !u ? "" : isDone(u.k) ? "done" : has(upNext(u.subj)) ? "soon" : has(plannedUnits(u.subj)) ? "later" : "new";
};
// the topics a moment links to that can still be brought forward
const lifeNew = (m) => m.links.filter((l) => !m.queued.includes(l.k) && ["later", "new"].includes(lifeWhen(l.k)));
// ...and of those, the ones still ticked (all of them until the family unticks one)
const lifeToAdd = (m) => lifeNew(m).filter((l) => !(ui.lifeOff || {})[m.id + ":" + l.k]);
// one topic of a moment: a tick box (locked and ticked when it is done or coming up), its name, and where it stands
function lifeLinkRow(m, l) {
  const x = lifeTarget(l.k);
  if (!x.name) return "";
  const q = m.queued.includes(l.k),
    when = lifeWhen(l.k),
    have = q || when === "done" || when === "soon",
    on = have || !(ui.lifeOff || {})[m.id + ":" + l.k],
    say = q
      ? "In Up next"
      : {
          done: "Already done",
          soon: "Coming up soon",
          later: "Later in your plan",
          new: "Not in your plan yet",
          "": "",
        }[when];
  return `<div class="lifelink"><label class="lifetick"><input type="checkbox" data-act="lifetick" data-id="${m.id}" data-k="${esc(l.k)}" ${on ? "checked" : ""} ${have || !x.u ? "disabled" : ""} aria-label="${esc(x.name)}"></label><div>${lifeOpen(x)} <span class="xs muted">${esc(lifeSubj(l.k))}${x.tag && x.u ? " · " + esc(chT(x.u)) : ""}</span>${l.why ? `<p class="sm">${esc(l.why)}</p>` : ""}</div><span class="xs lifesay ${have ? "have" : ""}">${say}</span></div>`;
}
function momentView() {
  const m = lifeBy(ui.sheet.id);
  setSheetTitle("What this taught");
  if (!m) return "";
  const sk = m.skill && lifeSkills().find((x) => x.name.toLowerCase() === m.skill.toLowerCase()),
    left = lifeToAdd(m),
    linked = m.links.some((l) => lifeTarget(l.k).u);
  return `<section class="sec"><span class="eyebrow">${LIFEK[m.kind][0]} ${esc(LIFEK[m.kind][1])} · ${esc(fmt(m.date))}${m.mins ? " · " + hmin(m.mins) : ""}</span><h2>${esc(m.title)}</h2>${m.text ? `<p class="sm">${esc(m.text)}</p>` : ""}
   ${sk ? `<p class="sm lifeskill">Counts towards <b>${esc(sk.name)}</b> · ${sk.n} session${sk.n === 1 ? "" : "s"}, ${hmin(sk.mins)} so far</p>` : ""}${ui.sheet.busy ? "" : `<div class="row"><button class="link sm" data-act="lifeedit" data-id="${m.id}">Edit</button><button class="link sm err" data-act="lifedel" data-id="${m.id}">Remove</button></div>`}</section>
   ${m.explain ? `<section class="sec lifeexplain">${m.explain.map((x) => `<h3>${esc(x.h)}</h3><p class="sm">${esc(x.p)}</p>`).join("")}</section>` : m.noExplain && !ui.sheet.busy ? `<section class="sec"><p class="sm muted">${m.noExplain === "plus" ? `A short explanation of exactly what they did comes with DeepKids Plus. <button class="link" data-act="plus" data-r="chat">See Plus</button>` : esc(m.noExplain)}</p></section>` : ""}
   <section class="sec"><h3>Topics it links to</h3>${ui.sheet.busy ? `<div class="lifethink" role="status">${youBlob("bl bob", "happy", 'width="44" height="44"')}<span class="sm muted">Finding the learning in this<i></i><i></i><i></i></span></div>` : ""}${m.links.length ? `<div class="card lifelinks">${m.links.map((l) => lifeLinkRow(m, l)).join("")}</div>` : ui.sheet.busy ? "" : `<p class="sm muted">No topic found for this one. It still counts in hours${m.skill ? " and in the skill" : ""}.</p>`}
   <section class="sec">${matchPanel((m.title + " " + (m.text || "")).trim(), { units: false, ai: !linked })}</section>
   ${lifeNew(m).length ? (left.length ? `<button class="btn" data-act="lifeq" data-id="${m.id}">Add ${left.length === 1 ? "“" + esc(lifeTarget(left[0].k).name.split(":")[0]) + "”" : left.length + " topics"} to Up next</button><p class="xs muted">They come up right after anything already started, so the next lessons build on what they did.</p>` : `<p class="sm muted">Nothing ticked. Tick a topic to add it to Up next.</p>`) : linked && !ui.sheet.busy ? `<p class="sm muted">Every topic here is done or already coming up. Tap one to open it.</p>` : ""}</section>`;
}
// what an interest taught the app: its topics, each with the day its lesson comes up
function interestView() {
  const x = intSt().find((y) => y.id === ui.sheet.id);
  setSheetTitle("Topics for this interest");
  if (!x) return "";
  const T = x.links.map((l) => ({ l, ...lifeTarget(l.k) })).filter((t) => t.name);
  return `<section class="sec"><span class="eyebrow">💡 Interest</span><h2>${esc(x.t)}</h2>
   ${
     T.length
       ? `<p class="sm">${x.queued.length ? "These are in Up next, spread through the plan so the usual lessons carry on between them." : "These topics follow from it."}</p><div class="card lifelinks">${T.map(
           (t) => {
             const d = t.u && x.queued.includes(t.l.k) ? schedule(t.u.subj, 90).find((z) => z.u.k === t.u.k)?.date : "";
             return `<div class="lifelink"><div>${lifeOpen(t)} ${t.u?.board === "unit" ? highTag(t.u.c.unit) : ""} <span class="xs muted">${esc(lifeSubj(t.l.k))}${d ? " · " + (d === today ? "today" : esc(fmt(d))) : ""}</span>${t.l.why ? `<p class="sm">${esc(t.l.why)}</p>` : ""}</div></div>`;
           },
         ).join("")}</div>`
       : `<p class="sm muted">We have no topic for this yet. It is kept, and when we write one, it goes into Up next on its own.</p>`
   }
   ${T.some((t) => t.u && !x.queued.includes(t.l.k)) ? `<button class="btn" data-act="intq" data-id="${x.id}">Add the rest to Up next</button>` : ""}</section>`;
}
function lifeAddView() {
  const F = (ui.lf = ui.lf || { kind: "did" });
  setSheetTitle("Something they did");
  return `<section class="sec"><p class="sm muted">Anything counts: cooking with you, watering the plants, a class, a trip, a question they asked. DeepKids finds the learning in it and links it to topics.</p>
   <div class="row chips">${Object.entries(LIFEK)
     .map(
       ([k, [e, n]]) =>
         `<button class="chip" aria-pressed="${F.kind === k}" data-act="lifekind" data-k="${k}">${e} ${n}</button>`,
     )
     .join("")}</div>
   <div class="field"><label for="lfTitle">${F.kind === "said" ? "What did they say or ask?" : F.kind === "class" ? "Which class or practice?" : F.kind === "went" ? "Where did you go?" : "What did they do?"}</label><input class="inp" id="lfTitle" maxlength="80" value="${esc(F.title || "")}" placeholder="${{ did: "Made rotis with me", said: "Why does the moon follow our car?", went: "Visited the planetarium", class: "Badminton" }[F.kind]}"></div>
   <div class="field"><label for="lfText">Anything more? (optional)</label><textarea class="inp" id="lfText" rows="3" placeholder="What happened, what they noticed, what they asked">${esc(F.text || "")}</textarea></div>
   <div class="fgrid"><div class="field"><label for="lfDate">When</label><input class="inp" id="lfDate" type="date" max="${today}" value="${F.date || today}"></div><div class="field"><label for="lfMins">How long</label><select class="inp" id="lfMins">${[
     ...new Set([0, 15, 30, 45, 60, 90, 120, 180, F.mins || 0]),
   ]
     .sort((p, q) => p - q)
     .map(
       (x) =>
         `<option value="${x}" ${(F.mins ?? (F.kind === "said" ? 0 : 30)) === x ? "selected" : ""}>${x ? hmin(x) : "Not timed"}</option>`,
     )
     .join("")}</select></div></div>
   <button class="btn green" data-act="lifesave">Save and find the learning</button></section>`;
}
function lifeSave() {
  const v = (id) => (document.getElementById(id)?.value || "").trim(),
    title = v("lfTitle");
  if (!title) return toast("Write what happened first");
  const F = ui.lf || { kind: "did" };
  ui.lf = null;
  const now = { kind: F.kind, title, text: v("lfText"), date: v("lfDate") || today, mins: +v("lfMins") || 0 },
    was = lifeBy(F.id);
  // a new date or length keeps the learning already found; new words are read again
  if (was && ["kind", "title", "text"].every((k) => (was[k] || "") === now[k])) {
    Object.assign(was, now);
    commit();
    return lifeShow(was.id);
  }
  lifeRecord({ ...now, ...(was ? { id: was.id, queued: was.queued, work: was.work, ev: was.ev } : {}) });
}
function lifeQueue(id) {
  const m = lifeBy(id);
  if (!m) return;
  const L = lifeToAdd(m);
  const msg = qLinked(L.map((l) => lifeTarget(l.k).u));
  m.queued = [...m.queued, ...L.map((l) => l.k)];
  ui.qs = L[0] && lifeTarget(L[0].k).u?.subj; // Up next opens on the subject the topic went into, with it at the top
  smallWin();
  toast(msg, 4500);
  commit();
  renderSheet();
}
/* Profile: everything about the family in one place. The hub lists its parts (ui.prof says which is open); it opens
   from the four-square button at the top and from the face at the top of Progress */
const PROF = {
  child: ["Child", () => `${S.child || "Your child"}${S.age ? ", " + S.age : ""} · interests and classes`],
  parent: ["Parent", () => `${pname() || "You"} · wake-up and prep times, languages at home`],
  plan: ["Plan settings", () => `${trackName()} · subjects, timetable and pace`],
  app: ["App settings", () => "Walkthrough, sounds, calendar link, your data"],
  voice: ["Voice", () => "How IAm sounds, reading aloud, AI Tutor credits"],
  sub: ["Subscription", () => "Your plan and AI credits"],
};
// the interests: the ones added (tap × to remove), then ours to add with a tap, and a box for any other
function profInterests() {
  return `<div class="intbox">${intSets(
    intSt().map((x) => x.t),
    ui.pset ?? 0,
    (n) => `data-act="inttoggle" data-t="${esc(n)}"`,
    (i) => `data-act="intset" data-i="${i}"`,
  )}${intAddRow()}</div>`;
}
// the profile button and the Child page: their photo, or a friendly drawing of a smiling face
const AVATAR = `<svg class="avatar" viewBox="0 0 48 48" role="img" aria-label="Profile"><circle cx="24" cy="24" r="24" fill="#ffd9a8"/><path d="M8 48c1-9 8-13 16-13s15 4 16 13z" fill="#e8564a"/><circle cx="24" cy="21" r="10" fill="#8a5a3c"/><circle cx="24" cy="23" r="8.5" fill="#f2b98d"/><path d="M14.5 21c0-7 5-10 10-10s9 3 9 9c-4-1-9-4-12-6-2 3-4 6-7 7z" fill="#3b2a24"/><circle cx="20.5" cy="23.5" r="1.3" fill="#3b2a24"/><circle cx="27.5" cy="23.5" r="1.3" fill="#3b2a24"/><path d="M20.5 27c2 2 5 2 7 0" stroke="#3b2a24" stroke-width="1.4" fill="none" stroke-linecap="round"/><circle cx="18" cy="26.5" r="1.6" fill="#f08a7a" opacity=".6"/><circle cx="30" cy="26.5" r="1.6" fill="#f08a7a" opacity=".6"/></svg>`;
const meAvatar = () => (S.photo ? `<img class="avatar" src="${esc(S.photo)}" alt="Profile">` : AVATAR);
async function setPhoto(file) {
  S.photo = await shrinkPhoto(file, 160);
  sfx("ok");
  commit();
}
function profChild() {
  const C = evSorted().filter((e) => e.kind === "class" || e.kind === "online");
  return `<div class="card"><div class="avrow">${meAvatar()}<div class="col"><label class="btn soft sm pointer">${icon("plus")}${S.photo ? "Change photo" : "Add a photo"}<input type="file" accept="image/*" data-selfpic hidden></label>${S.photo ? `<button class="link sm self-start" data-act="photodel">Use the drawing</button>` : ""}</div></div><div class="fgrid"><div class="field"><label for="sName">Name</label><input class="inp" id="sName" maxlength="40" value="${esc(S.child)}"></div><div class="field"><label for="sAge">Age</label><input class="inp" id="sAge" type="number" min="3" max="18" value="${esc(S.age || "")}"></div></div><button class="btn sm self-start" data-act="saveset">Save</button></div>
   ${planFold("Interests", `${intSt().length} added. They choose the lessons, things to make and trivia.`, profInterests(), true)}
   ${planFold("Classes", `${C.length} added: tuitions, activity classes, online school`, `${C.length ? C.map(evRow).join("") : `<p class="note">None yet. Add a tuition, a swimming or music class, or an online school, with its days and times.</p>`}<button class="btn soft sm self-start" data-act="toplan">+ Add a class</button>`)}`;
}
// Plan settings, in the order a family thinks about it: the track, the subjects, the day's rhythm, and when it begins
function profPlan() {
  return `<div class="planstack">
   <section class="sec">${trackCard()}${dayFitNote()}</section>
   ${subjectsCard()}
   <section class="sec">${rfTiming()}</section>
   ${planUpdateCard()}
   ${acctLine()}</div>`;
}
// one row of the Profile menu: the hub on a phone, the left menu on a wide screen
const profRow = ([p, [name, sub]], now) =>
  `<button class="menurow" data-act="profile" data-p="${p}" ${now === p ? 'aria-current="true"' : ""}>${p === "child" ? kidBlob("", "happy", 'width="40" height="40"') : p === "parent" ? youBlob("", "happy", 'width="40" height="40"') : icon(p === "sub" ? "spark" : p === "voice" ? "sound" : "grid")}<span><b>${name}</b><br><span class="xs muted">${esc(sub())}</span></span>${icon("next")}</button>`;
// a guest sees the sign-in first; once signed in, the log-in sits under Subscription
const profMenu = (now) =>
  `${window.DK_PLATFORM?.guest ? accountCard() : ""}${Object.entries(PROF)
    .map((x) => profRow(x, now))
    .join("")}${delGrp()}`;
const WIDEMQ = matchMedia("(min-width: 900px)");
function profileView() {
  const wide = WIDEMQ.matches,
    k = PROF[ui.prof] ? ui.prof : wide ? "child" : "";
  setSheetTitle(k ? PROF[k][0] : "Profile");
  if (!k) return `<div class="profnav">${profMenu("")}</div>`;
  const body = {
    child: profChild,
    parent: parentView,
    plan: profPlan,
    app: appSetBody,
    voice: voiceBody,
    sub: subBody,
  }[k]();
  // a wide screen keeps the menu on the left and opens each part on the right
  if (wide)
    return `<div class="profsplit"><nav class="profnav" aria-label="Profile">${profMenu(k)}</nav><div class="profmain">${body}</div></div>`;
  return body;
}
// Progress → Skills and life: each skill with its hours, and every moment, newest first
function lifeTab() {
  const K = lifeSkills(),
    M = lifeSt()
      .slice()
      .sort((a, b) => (a.date < b.date ? 1 : -1)),
    mx = Math.max(1, ...K.map((x) => x.mins));
  return `<section class="sec"><div class="sech"><h3>Skills</h3><span class="xs muted">from classes and practice</span></div>${
    K.length
      ? `<div class="col">${K.map((x) => `<div class="hbar"><span class="sm"><b>${esc(x.name)}</b> · ${esc(SKILLCAT[x.cat] || "Skill")} · ${x.n} session${x.n === 1 ? "" : "s"}, ${hmin(x.mins)} since ${esc(fmt(x.from))}</span><div class="hb"><i style="width:${(x.mins / mx) * 100}%"></i></div></div>`).join("")}</div>`
      : `<p class="sm muted">Swimming, badminton, music, art, yoga: mark a class done on Today, or add one here, and its hours build up as a skill.</p>`
  }</section>
   <section class="sec"><div class="sech"><h3>Learning from life</h3><button class="link sm" data-act="lifeadd">＋ Add one</button></div>${
     M.length
       ? `<div class="card flush">${M.map((m) => `<button class="menurow" data-act="lifeopen" data-id="${m.id}"><span class="heading">${LIFEK[m.kind][0]}</span><span><b>${esc(m.title)}</b><br><span class="xs muted">${esc(fmt(m.date))}${m.mins ? " · " + hmin(m.mins) : ""}${m.links.length ? ` · ${m.links.length} topic${m.links.length === 1 ? "" : "s"}` : ""}</span></span>${icon("next")}</button>`).join("")}</div>`
       : `<p class="note">Nothing yet. Cooking, gardening, a trip, a big question: add it and see what it teaches.</p>`
   }</section>`;
}
// books, games and kits from the home shelf, ticked off next to the lesson they went with (07-day-plan)
function shelfUsed() {
  return Object.keys(S.tl || {})
    .map((k) => k.match(/^(\d{4}-\d\d-\d\d)\|shelf-([^-]+)-(.+)$/))
    .filter(Boolean)
    .map(([, date, id, uk]) => ({ date, it: (S.inv || []).find((i) => i.id === id), u: unitBy(uk) }))
    .filter((x) => x.it)
    .sort((a, b) => (a.date < b.date ? -1 : 1));
}
// the transcript's sections: skills, learning outside lessons with the topics each one links to, and the home shelf
function lifeTranscript() {
  const I = intSt(),
    B = shelfUsed(),
    K = lifeSkills(),
    M = lifeSt()
      .slice()
      .sort((a, b) => (a.date < b.date ? -1 : 1));
  return (
    (I.length ? `<h2>Interests</h2><p>${I.map((x) => esc(x.t)).join(", ")}</p>` : "") +
    (K.length
      ? `<h2>Skills and activities</h2><table><tr><th>Skill</th><th>Kind</th><th>Sessions</th><th>Time</th><th>From</th><th>To</th></tr>${K.map((x) => `<tr><td>${esc(x.name)}</td><td>${esc(SKILLCAT[x.cat] || "")}</td><td>${x.n}</td><td>${hmin(x.mins)}</td><td>${esc(fmt(x.from))}</td><td>${esc(fmt(x.to))}</td></tr>`).join("")}</table>`
      : "") +
    (M.length
      ? `<h2>Learning outside lessons</h2><table><tr><th>Date</th><th>What</th><th>Time</th><th>Topics it links to</th></tr>${M.map(
          (m) =>
            `<tr><td>${esc(fmt(m.date))}</td><td>${esc(m.title)}</td><td>${m.mins ? hmin(m.mins) : ""}</td><td>${m.links
              .map((l) => lifeTarget(l.k).name)
              .filter(Boolean)
              .map(esc)
              .join("; ")}</td></tr>`,
        ).join("")}</table>`
      : "") +
    (B.length
      ? `<h2>Books, games and kits used</h2><table><tr><th>Date</th><th>What</th><th>With the lesson</th></tr>${B.map((x) => `<tr><td>${esc(fmt(x.date))}</td><td>${esc(x.it.name)}</td><td>${x.u ? esc(chT(x.u)) : ""}</td></tr>`).join("")}</table>`
      : "")
  );
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  intset(b) {
    ui.pset = ui.pset === +b.dataset.i ? -1 : +b.dataset.i;
    sfx("tap");
    render();
  },
  inttoggle(b) {
    const x = intSt().find((y) => y.t === b.dataset.t);
    if (x) dropInterest(x);
    else addInterest(b.dataset.t);
    sfx(x ? "flip" : "win");
    commit();
  },
  photodel() {
    delete S.photo;
    sfx("flip");
    commit();
  },
  lifeadd(b, e, a, k) {
    ui.lf = { kind: b.dataset.k || "did", title: b.dataset.title || "" };
    openSheet({ mode: "lifeadd" });
  },
  lifeedit(b) {
    const { id, kind, title, text, date, mins } = lifeBy(b.dataset.id);
    ui.lf = { id, kind, title, text, date, mins };
    openSheet({ mode: "lifeadd" });
  },
  lifedel(b) {
    const m = lifeBy(b.dataset.id);
    if (!m || !confirm(`Remove “${m.title}” from what ${S.child || "your child"} has done?`)) return;
    S.moments = lifeSt().filter((x) => x !== m);
    sfx("flip");
    toast("Removed");
    commit();
    goBack();
  },
  lifekind(b, e, a, k) {
    ui.lf = {
      ...ui.lf,
      kind: b.dataset.k,
      title: document.getElementById("lfTitle")?.value,
      text: document.getElementById("lfText")?.value,
      date: document.getElementById("lfDate")?.value,
      mins: +document.getElementById("lfMins")?.value,
    };
    renderSheet();
  },
  lifesave(b, e, a, k) {
    lifeSave();
  },
  lifeopen(b, e, a, k) {
    openSheet({ mode: "moment", id: b.dataset.id });
  },
  intq(b, e, a, k) {
    const U = intQueue(intSt().find((y) => y.id === b.dataset.id));
    sfx("ok");
    if (U.length) toast(linkedSay(U), 4500);
    commit();
    if (ui.sheet?.mode === "interest") renderSheet();
  },
  intadd(b) {
    const v = (b.closest(".intbox")?.querySelector("input")?.value || "").trim().slice(0, 40);
    if (!v) return;
    addInterest(v);
    ui.mq = { k: "int", q: v };
    sfx("ok");
    commit();
  },
  profile(b) {
    ui.prof = b.dataset.p || "";
    sfx("flip");
    openSheet({ mode: "profile" });
  },
  intx(b, e, a, k) {
    dropInterest(intSt().find((y) => y.id === b.dataset.id));
    sfx("flip");
    toast("Removed");
    commit();
  },
  lifeq(b, e, a, k) {
    lifeQueue(b.dataset.id);
  },
  lifetick(b) {
    const o = (ui.lifeOff = ui.lifeOff || {}),
      key = b.dataset.id + ":" + b.dataset.k;
    if (b.checked) delete o[key];
    else o[key] = 1;
    sfx("tap");
    renderSheet();
  },
});
