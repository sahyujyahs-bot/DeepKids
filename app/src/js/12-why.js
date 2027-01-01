/* Big why questions: the questions children ask (the public "How and why" pages), each answered by one explanation of one
   unit, in the unit's own words, with the different views side by side. They sit in Streams and in Library next to Lens, and
   come up in every search. DATA.why is [{ n, q, u (the unit), c (the explanation's name), for (the interests it suits) }]. */
const whyAll = () => DATA.why || [];
const WHYCARD = {
  name: "Big why questions",
  about:
    "Why do we breathe? How was the Moon made? The questions children ask, answered plainly, with the different views side by side.",
  pic: { k: "cards", c: ["❓", "🌙", "💨"] },
};
const whyBy = (n) => whyAll().find((x) => x.n === +n);
function whyList(inStreams) {
  return `${inStreams ? `<section class="sec pagetop">${shareHead("stream:why", WHYCARD.name)}<p class="sm muted">${WHYCARD.about}</p></section>` : `<section class="sec"><p class="sm muted">${WHYCARD.about}</p></section>`}
   <section class="sec strmlist">${whyAll()
     .map(
       (x) =>
         `<button class="menurow" data-act="why" data-n="${x.n}"><span class="heading">❓</span><span><b>${esc(x.q)}</b><br><span class="xs muted">${esc(DATA.units?.[x.u]?.title || "")}</span></span>${icon("next")}</button>`,
     )
     .join("")}</section>`;
}
// the explanation behind a question, found in its unit once that has loaded
const WHYU = {};
function whyAnswer(x) {
  const U = WHYU[x.u];
  if (!U) {
    fxLoad(x.u).then(
      (u) => {
        WHYU[x.u] = u;
        if (ui.sheet?.mode === "why") renderSheet();
      },
      () => {},
    );
    return `<p class="note">Getting the answer…</p>`;
  }
  const i = U.explanations.findIndex((y) => y.concept === x.c),
    e = U.explanations[i];
  if (!e) return `<p class="note">Open the unit to read the answer.</p>`;
  const NOT_YET = {
    debated: "Scientists have not agreed on this yet, so the views are shown side by side.",
    idea: "This is an idea that fits the evidence so far. It is not settled.",
  };
  return `${NOT_YET[e.status] ? `<p class="sm muted">${NOT_YET[e.status]}</p>` : ""}${e.definition ? `<p><b>${esc(e.definition)}</b></p>` : ""}${fxCardBody(U, i)}${(e.examples || []).length ? `<ul class="sm">${e.examples.map((t) => `<li>${esc(t)}</li>`).join("")}</ul>` : ""}${(e.perspectives || []).map((p) => `<div class="card"><span class="eyebrow">${esc(p.who || "")}</span><p class="sm">${esc(p.explanation || p.view || "")}</p></div>`).join("")}`;
}
function whyView() {
  const x = whyBy(ui.sheet.n);
  setSheetTitle(x ? x.q : "Why?");
  if (!x) return "";
  return `<section class="sec">${whyAnswer(x)}</section><section class="sec"><button class="menurow" data-act="fxopen" data-u="${esc(x.u)}"><span><b>${esc(DATA.units?.[x.u]?.title || "Open the unit")}</b><br><span class="xs muted">The unit that goes deeper</span></span>${icon("next")}</button></section>`;
}
Object.assign(ACT, {
  why(b) {
    triedSt().done["why:" + b.dataset.n] ||= today;
    save();
    sfx("flip");
    openSheet({ mode: "why", n: +b.dataset.n });
  },
});
