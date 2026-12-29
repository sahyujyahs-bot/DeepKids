/* Journeys: the deep, many-session version of a lens (badminton, cooking…). journeys/<id>.json holds about twelve sessions;
   each is a short run of blocks (look, try, guess, play, learn, maths, people, open question, notebook). A journey belongs to the
   lens with the same key, and opening that lens opens the journey. Format: app/content/JOURNEYS.md.
   S.jny[id] = { done: {session: day}, rec: {"session.key": what the child measured}, pick: {"session.block": option}, note: {"session.block": text} } */
const jnyOf = (k) => (DATA.journeys || []).find((J) => J.id === k);
const jnySt = (J) => ((S.jny = S.jny || {})[J.id] ||= { done: {}, rec: {}, pick: {}, note: {} });
const jnyDone = (J) => J.sessions.filter((s) => jnySt(J).done[s.id]);
// the next session to do: the first not done (a session opens when the one before it is done)
const jnyNext = (J) => J.sessions.find((s) => !jnySt(J).done[s.id]);
const jnyOpen = (J, i) => i === 0 || !!jnySt(J).done[J.sessions[i - 1].id];
// what the child measured, by its key: this session first, then the ones before it
const jnyRec = (J, sid, k) => {
  const rec = jnySt(J).rec,
    at = J.sessions.findIndex((s) => s.id === sid);
  for (let i = at; i >= 0; i--) if (rec[J.sessions[i].id + "." + k]) return rec[J.sessions[i].id + "." + k];
  return "";
};
// text with {key} filled in by what the child measured (or "…" until they have), for the session being drawn
let JNYCTX = {};
const jnyEsc = (t) =>
  esc(t).replace(/\{(\w+)\}/g, (_, k) => `<b>${esc((JNYCTX.J && jnyRec(JNYCTX.J, JNYCTX.sid, k)) || "…")}</b>`);
const jnyText = (t) =>
  String(t || "")
    .split("\n\n")
    .map((x) => `<p>${jnyEsc(x)}</p>`)
    .join("");
const jnyPic = (p, says) => (!p ? "" : motionKind(p.k) ? motionSim(p, says) : codePic({ ...p, fit: true }, says));
const jnyUnit = (u) => {
  const id = u && lensUnit({ unit: u });
  return id
    ? `<button class="menurow" data-act="fxopen" data-u="${esc(id)}"><span><b>${esc(DATA.units[id].title)}</b><br><span class="xs muted">The full lesson · ${esc(SUBJ[id.split(".")[0]] || "")} · ${uwLvl(id)}</span></span></button>`
    : "";
};
const jnyHead = (t, eyebrow) => `<span class="eyebrow">${esc(eyebrow)}</span>${t ? `<h3>${esc(t)}</h3>` : ""}`;
// one block of a session by its type; J, s and i say where it is, so what the child types can be kept
const JNYB = {
  notice: (b) => `${jnyHead("", "Look closely")}${jnyText(b.text)}${jnyPic(b.pic, b.text)}`,
  try: (b, J, s) =>
    `${jnyHead(b.title, "Try it")}${b.need ? `<p class="sm"><b>You need:</b> ${jnyEsc(b.need)}</p>` : ""}<ol class="jnysteps">${(b.steps || []).map((x) => `<li>${jnyEsc(x.t)}${jnyPic(x.pic, x.t)}</li>`).join("")}</ol>${b.safety ? `<p class="sm jnysafe">${jnyEsc(b.safety)}</p>` : ""}${(b.record || []).map((r) => `<label class="morow"><span>${jnyEsc(r.label)}</span><input class="jnyin" data-jny="rec" data-s="${s.id}" data-k="${esc(r.k)}" inputmode="decimal" value="${esc(jnySt(J).rec[s.id + "." + r.k] || "")}"><b>${esc(r.unit || "")}</b></label>`).join("")}`,
  predict: (b, J, s, i) => {
    const got = jnySt(J).pick[s.id + "." + i],
      shown = got !== undefined;
    return `${jnyHead("", "Guess first")}<p><b>${jnyEsc(b.q)}</b></p>${jnyPic(b.pic, b.q)}<div class="jnyopts">${b.options.map((o, n) => `<button class="btn soft jnyopt" ${shown ? "disabled" : ""} aria-pressed="${got === n}" data-act="jnypick" data-k="${J.id}" data-s="${s.id}" data-i="${i}" data-o="${n}">${jnyEsc(o)}</button>`).join("")}</div>${shown ? `<p class="jnyans ${got === b.answer ? "right" : "wrong"}"><b>${got === b.answer ? "Yes!" : `Good try. It is “${jnyEsc(b.options[b.answer])}”.`}</b> ${jnyEsc(b.why)}</p>` : ""}`;
  },
  play: (b) =>
    `${jnyHead("", "Play with it")}${jnyPic(b.pic, b.do)}<p><b>${jnyEsc(b.do)}</b></p><details class="jnysee"><summary>What to notice</summary>${jnyText(b.see)}</details>`,
  know: (b, J, s) => `${jnyHead(b.title, "Now you know")}${jnyText(b.text)}${jnyPic(b.pic, b.title)}${jnyUnit(b.unit)}`,
  math: (b, J, s) =>
    `${jnyHead(b.title, "Maths")}${jnyText(b.text)}${(b.worked || []).length ? `<ul class="jnyworked">${b.worked.map((x) => `<li>${jnyEsc(x.t)}${x.eq ? `<br><b>${jnyEsc(x.eq)}</b>` : ""}</li>`).join("")}</ul>` : ""}${jnyPic(b.pic, b.title)}${(b.ask || []).map((a) => `<details class="jnysee"><summary>${jnyEsc(a.q)}</summary>${a.hint ? `<p class="sm">Hint: ${jnyEsc(a.hint)}</p>` : ""}<p><b>${jnyEsc(a.a)}</b></p></details>`).join("")}${jnyUnit(b.unit)}`,
  people: (b) =>
    `${jnyHead(b.who, "A person")}<p class="xs muted">${esc([b.when, b.where].filter(Boolean).join(" · "))}</p>${jnyText(b.text)}${b.credit ? `<p class="sm"><b>Credit:</b> ${jnyEsc(b.credit)}</p>` : ""}`,
  history: (b) =>
    `${jnyHead(b.title, "History")}${b.when ? `<p class="xs muted">${esc(b.when)}</p>` : ""}${jnyText(b.text)}`,
  open: (b) =>
    `${jnyHead("", "Still open")}<p><b>${jnyEsc(b.q)}</b></p>${(b.views || []).map((v) => `<p class="sm"><b>${esc(v.who)}:</b> ${jnyEsc(v.view)}</p>`).join("")}`,
  notebook: (b, J, s, i) =>
    `${jnyHead("", b.kind === "draw" ? "In your notebook: draw" : b.kind === "measure" ? "In your notebook: measure" : "In your notebook")}<p>${jnyEsc(b.prompt)}</p><textarea class="jnyin" rows="3" data-jny="note" data-s="${s.id}" data-i="${i}" placeholder="${b.kind === "draw" ? "Draw it on paper, then write a line about it" : "Write here"}">${esc(jnySt(J).note[s.id + "." + i] || "")}</textarea>`,
};
function jnySession(J, s) {
  const n = J.sessions.indexOf(s) + 1,
    done = jnySt(J).done[s.id];
  setSheetTitle(J.name);
  return `<section class="sec pagetop"><button class="link" data-act="jnygo" data-k="${J.id}">‹ ${esc(J.name)}</button><span class="eyebrow">Session ${n} of ${J.sessions.length} · about ${s.minutes} minutes</span><h2>${esc(s.title)}</h2><p class="lead">${esc(s.question)}</p></section>
   <section class="sec">${((JNYCTX = { J, sid: s.id }), s.blocks.map((b, i) => (JNYB[b.type] ? `<div class="card jnyb jnyb-${b.type}">${JNYB[b.type](b, J, s, i)}</div>` : "")).join(""))}${((JNYCTX = {}), "")}
   <div class="row"><button class="btn ${done ? "soft" : ""}" data-act="jnyfinish" data-k="${J.id}" data-s="${s.id}">${done ? "✓ Done. Back to the journey" : "I finished this session"}</button></div></section>`;
}
// the child's own book: what they wrote and measured in each session so far
function jnyBook(J) {
  const st = jnySt(J),
    all = jnyDone(J).length === J.sessions.length;
  setSheetTitle(J.name);
  return `<section class="sec pagetop"><button class="link" data-act="jnygo" data-k="${J.id}">‹ ${esc(J.name)}</button><span class="eyebrow">Your book</span><h2>${esc(J.book.title)}</h2>${all ? `<p class="lead">${esc(J.book.closing)}</p>` : ""}</section>
   <section class="sec">${
     jnyDone(J)
       .map((s) => {
         const notes = s.blocks
             .map((b, i) =>
               b.type === "notebook" && st.note[s.id + "." + i] ? `<p>${esc(st.note[s.id + "." + i])}</p>` : "",
             )
             .join(""),
           rec = s.blocks
             .flatMap((b) =>
               (b.record || [])
                 .filter((r) => st.rec[s.id + "." + r.k])
                 .map((r) => `<li>${esc(r.label)}: <b>${esc(st.rec[s.id + "." + r.k])} ${esc(r.unit || "")}</b></li>`),
             )
             .join("");
         return `<div class="card"><span class="eyebrow">Session ${J.sessions.indexOf(s) + 1}</span><b>${esc(s.title)}</b>${rec ? `<ul>${rec}</ul>` : ""}${notes}</div>`;
       })
       .join("") || `<p class="sm muted">Finish a session and what you write and measure comes here.</p>`
   }</section>`;
}
function jnyHome(J) {
  const n = jnyDone(J).length,
    next = jnyNext(J);
  setSheetTitle(J.name);
  return `<section class="sec"><p class="sm muted">${esc(J.about)}</p>
   <div class="jnybar" role="img" aria-label="${n} of ${J.sessions.length} sessions done"><i style="width:${Math.round((n / J.sessions.length) * 100)}%"></i></div>
   <p class="xs muted">${n} of ${J.sessions.length} sessions done</p>
   ${next ? `<button class="btn" data-act="jnygo" data-k="${J.id}" data-s="${next.id}">${n ? "Continue" : "Start"}: session ${J.sessions.indexOf(next) + 1}</button>` : ""}
   ${n ? `<button class="btn soft" data-act="jnygo" data-k="${J.id}" data-s="_book">${esc(J.book.title)}</button>` : ""}</section>
   <section class="sec">${J.sessions
     .map(
       (s, i) =>
         `<button class="menurow jnyrow" ${jnyOpen(J, i) ? `data-act="jnygo" data-k="${J.id}" data-s="${s.id}"` : "disabled"}><span class="heading">${jnySt(J).done[s.id] ? "✓" : jnyOpen(J, i) ? i + 1 : "🔒"}</span><span><b>${esc(s.title)}</b><br><span class="xs muted">${esc(s.question)} · ${s.minutes} min</span></span>${icon("next")}</button>`,
     )
     .join("")}</section>`;
}
function jnyView(J) {
  const s = J.sessions.find((x) => x.id === ui.sheet.s);
  return ui.sheet.s === "_book" ? jnyBook(J) : s ? jnySession(J, s) : jnyHome(J);
}
// what a child types is kept as they type (a number they measured, a line for their book)
function jnyType(e) {
  const t = e.target,
    J = t.dataset?.jny && jnyOf(ui.sheet?.k);
  if (!J) return;
  const st = jnySt(J);
  if (t.dataset.jny === "rec") st.rec[t.dataset.s + "." + t.dataset.k] = t.value.trim();
  else st.note[t.dataset.s + "." + t.dataset.i] = t.value;
  if (e.type === "change") save();
}
Object.assign(ACT, {
  jnygo(b) {
    sfx("flip");
    openSheet({ mode: "lens", k: b.dataset.k, s: b.dataset.s || null });
  },
  jnypick(b) {
    jnySt(jnyOf(b.dataset.k)).pick[b.dataset.s + "." + b.dataset.i] = +b.dataset.o;
    sfx("tap");
    commit();
  },
  jnyfinish(b) {
    const J = jnyOf(b.dataset.k),
      st = jnySt(J);
    if (!st.done[b.dataset.s]) {
      st.done[b.dataset.s] = today;
      sfx("win");
      toast(jnyNext(J) ? "Session done. The next one is open." : "The whole journey is done!");
      S.updatedAt = Date.now();
      save();
    }
    ACT.jnygo({ dataset: { k: J.id } });
  },
});
