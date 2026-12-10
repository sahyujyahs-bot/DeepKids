/* Interest lenses: things a child notices in something they love (badminton, cooking, music…), each with the unit that
   explains it. lenses.json holds them. A lens is the family's when one of their interests names it. */
const lensAll = () => DATA.lenses || [];
const lensMine = () => lensAll().filter((L) => intSt().some((x) => L.for.includes(x.t) || ixHas(x.t, L.match)));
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
      return `<div class="fxlens"><span class="eyebrow">You know this from ${esc(L.name.toLowerCase())}</span><b>${esc(m.see)}</b><p class="sm">This unit explains why. First, try this: ${esc(m.try)}</p></div>`;
  }
  return "";
}
// every lens as a chip, the family's own first
const lensChips = () =>
  `<span class="eyebrow">Learn through something they love</span><span class="row chips">${[...lensMine(), ...lensAll().filter((L) => !lensMine().includes(L))].map((L) => `<button class="chip" data-act="lens" data-k="${L.k}">${esc(L.name)}</button>`).join("")}</span>`;
// on the Unschooling board: one moment from the family's lenses, a different one each day
function uwLens(day = dayNo) {
  const P = lensMine().flatMap((L) => L.moments.map((m) => [L, m])),
    [L, m] = P[uwSeed(day) % Math.max(1, P.length)] || [];
  return L
    ? `<button class="uw k-warm" data-act="lens" data-k="${L.k}"><span class="eyebrow">Learn through ${esc(L.name.toLowerCase())}</span><b>${esc(m.t)}</b><span class="sm muted">${esc(m.see)}</span><span class="xs muted">${L.moments.length} things to notice, each with its unit</span></button>`
    : "";
}
// one lens: each thing to notice, why it happens, something to try, and the unit
function lensView() {
  const L = lensAll().find((x) => x.k === ui.sheet.k);
  setSheetTitle("Learn through an interest");
  return `<section class="sec"><span class="eyebrow">Learn through</span><h2>${esc(L.name)}</h2><p class="sm">${esc(L.about)}</p></section>${L.moments
    .map((m) => {
      const id = lensUnit(m);
      return `<section class="card lensmo"><b>${esc(m.t)}</b><p class="sm">${esc(m.see)} ${esc(m.why)}</p><p class="sm"><b>Try:</b> ${esc(m.try)}</p>${id ? `<button class="menurow" data-act="fxopen" data-u="${esc(id)}"><span><b>${esc(DATA.units[id].title)}</b><br><span class="xs muted">The unit that explains it · ${esc(SUBJ[id.split(".")[0]] || "")} · Class ${id.slice(-1)}</span></span></button>` : ""}</section>`;
    })
    .join("")}`;
}
Object.assign(ACT, {
  lens(b) {
    sfx("flip");
    openSheet({ mode: "lens", k: b.dataset.k });
  },
});
