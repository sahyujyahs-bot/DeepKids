/* Interest lenses: things a child notices in something they love (badminton, cooking, music…), each with the unit that
   explains it. lenses.json holds them. A lens is the family's by interest
   alone, never by level: it names the interests on our list it is for, and words find it for one a family typed. */
const lensAll = () => DATA.lenses || [];
const lensMine = () =>
  lensAll().filter((L) =>
    likesNow().some((x) => L.for.includes(x.t) || (!DATA.interests?.[x.t] && ixHas(x.t, L.match))),
  );
const lensKey = (L, m) => `lens:${L.k}:${m.unit}`;
// the unit a moment leads to: the child's level, or the nearest one we have
function lensUnit(m) {
  const lv = S.levels?.[m.unit.split(".")[0]] || 3,
    gap = (id) => Math.abs(+id.slice(-1) - lv);
  return Object.keys(DATA.units || {})
    .filter((id) => id.startsWith(m.unit + ".L"))
    .sort((a, b) => gap(a) - gap(b))[0];
}
// at the top of a unit: the moment from the family's lenses that this unit explains
function lensCard(u) {
  for (const L of lensMine()) {
    const m = L.moments.find((x) => u.id.startsWith(x.unit + ".L"));
    if (m)
      return `<div class="fxlens"><span class="eyebrow">You know this from ${esc(L.name.toLowerCase())}</span><b>${esc(m.see)}</b>${m.try ? `<p class="sm"><b>Try first:</b> ${esc(m.try)}</p>` : ""}</div>`;
  }
  return "";
}
// every lens as a chip, the family's own first
const lensChips = () =>
  `<span class="eyebrow">Learn through something they love</span><span class="row chips">${[...lensMine(), ...lensAll().filter((L) => !lensMine().includes(L))].map((L) => `<button class="chip" data-act="lens" data-k="${L.k}">${esc(L.name)}</button>`).join("")}</span>`;
// Streams → Learn through what you love, and Library → Knowledge Base → Lens: every lens as a card, the family's own first
const LENSCARD = {
  name: "Learn through what you love",
  about: "Cricket, cooking, music and more: things to notice in what you already love, and the lesson behind each.",
  pic: { k: "cards", c: ["🏏", "🍳", "🎵"] },
};
function lensList(inStreams) {
  return `${inStreams ? `<section class="sec pagetop">${shareHead("stream:lens", LENSCARD.name)}<p class="sm muted">${LENSCARD.about}</p></section>` : `<section class="sec"><p class="sm muted">${LENSCARD.about} ★ marks your child's interests.</p></section>`}
   <section class="sec strmlist">${[...lensMine(), ...lensAll().filter((L) => !lensMine().includes(L))]
     .map(
       (L) =>
         `<button class="menurow" data-act="lens" data-k="${L.k}"><span class="heading">${lensMine().includes(L) ? "★" : "☆"}</span><span><b>${esc(L.name)}</b><br><span class="xs muted">${esc(L.about.split(". ")[0].replace(/\.$/, ""))} · ${L.moments.length} things to notice</span></span>${icon("next")}</button>`,
     )
     .join("")}</section>`;
}
// the family's moments that are neither tried nor turned down
const lensLeft = () => lensMine().flatMap((L) => L.moments.filter((m) => !triedOut(lensKey(L, m))).map((m) => [L, m]));
// on Today: one moment from the family's lenses, a different one each day; it opens the lens at that moment
const uwLensPick = (day = dayNo) => {
  const at = ([L, m]) => lensKey(L, m),
    key = uwStay(
      "lens",
      day,
      () => {
        const P = lensLeft(),
          began = P.find((x) => justBegan(at(x))),
          liked = P.filter((x) => likeOn(at(x))),
          from = liked.length ? liked : P;
        const one = began || from[uwSeed(day) % Math.max(1, from.length)];
        return one ? at(one) : null;
      },
      (k) => lensLeft().some((x) => at(x) === k),
    );
  return lensLeft().find((x) => at(x) === key) || [];
};
function uwLens(day = dayNo) {
  const [L, m] = uwLensPick(day);
  const J = L && jnyOf(L.k),
    nx = J && jnyNext(J);
  if (nx)
    return uwTried(
      "k-warm",
      `data-act="jnygo" data-k="${L.k}" data-s="${nx.id}"`,
      `<span class="eyebrow">Learn through ${esc(L.name.toLowerCase())} · session ${J.sessions.indexOf(nx) + 1} of ${J.sessions.length}</span><b>${esc(nx.title)}</b><span class="sm muted">${esc(nx.question)}</span>`,
      lensKey(L, m),
    );
  return L
    ? uwTried(
        "k-warm",
        `data-act="lens" data-k="${L.k}" data-m="${L.moments.indexOf(m)}"`,
        `<span class="eyebrow">Learn through ${esc(L.name.toLowerCase())}</span><b>${esc(m.t)}</b><span class="sm muted">${esc(m.see)}</span>`,
        lensKey(L, m),
      )
    : "";
}
// one lens: each moment is a short card that says what to notice; tapping it opens why, something to try, and the unit
function lensView() {
  if (jnyOf(ui.sheet.k)) return jnyView(jnyOf(ui.sheet.k));
  const L = lensAll().find((x) => x.k === ui.sheet.k),
    M = L.moments.filter((m) => !triedSt().no[lensKey(L, m)]),
    n = M.filter((m) => triedDone(lensKey(L, m))).length;
  setSheetTitle("Learn through an interest");
  return `<section class="sec"><span class="eyebrow">Learn through</span><h2>${esc(L.name)}</h2><p class="sm muted">${M.length} things to notice${n ? ` · ${n} tried` : ""}. Tap one to open it.</p></section>${M.map(
    (m) => {
      const id = lensUnit(m),
        k = lensKey(L, m);
      return `<details class="card lensmo" ${L.moments.indexOf(m) === +ui.sheet.m ? "open" : ""}><summary><b>${triedDone(k) ? "✓ " : ""}${esc(m.t)}</b><span class="sm">${esc(m.see)}</span></summary>
       ${m.why ? `<p class="sm"><span class="eyebrow">Why</span>${esc(m.why)}</p>` : ""}${m.try ? `<p class="sm"><span class="eyebrow">Try</span>${esc(m.try)}</p>` : ""}${triedRow(k, m.t)}
       ${id ? `<button class="menurow" data-act="fxopen" data-u="${esc(id)}"><span><b>${esc(DATA.units[id].title)}</b><br><span class="xs muted">The unit that explains it · ${esc(SUBJ[id.split(".")[0]] || "")} · Class ${id.slice(-1)}</span></span></button>` : ""}</details>`;
    },
  ).join("")}`;
}
Object.assign(ACT, {
  lens(b) {
    const L0 = lensAll().find((x) => x.k === b.dataset.k),
      m0 = L0?.moments[+b.dataset.m];
    if (L0 && m0 && !jnyOf(L0.k)) {
      beganSt()[lensKey(L0, m0)] ||= today;
      save();
    }
    sfx("flip");
    openSheet({ mode: "lens", k: b.dataset.k, m: b.dataset.m ?? -1 });
    // the moment that was tapped is the open one: bring it to the top of the screen
    document.querySelector("details.lensmo[open]")?.scrollIntoView({ block: "start" });
  },
});
