/* Hearts: a family likes any unit, chapter or research paper. What they like steers what comes next, on every track.
   S.likes holds a key (unit|id, a chapter's key, paper|id) and the day it was liked. */
const likeSt = () => (S.likes = S.likes || {});
const likeOn = (key) => !!likeSt()[key];
// the heart: plain, no circle; red and filled when liked. attr is how its press is heard (the unit dialog uses data-fx)
// the one button for "this is done", wherever something can be marked done: it reads "Mark as done", then "✓ Done", and a second tap takes it back
const doneBtn = (on, attrs) =>
  `<button class="btn sm donebtn ${on ? "green" : "soft"}" aria-pressed="${on}" ${attrs}>${on ? "✓ Done" : "Mark as done"}</button>`;
const likeBtn = (key, label, cls = "", attr = 'data-act="like"') =>
  `<button class="likebtn ${cls}" ${attr} data-k="${esc(key)}" aria-pressed="${likeOn(key)}" aria-label="${likeOn(key) ? "Liked" : "Like"}: ${esc(label)}">${icon("heart")}</button>`;
function likeToggle(key) {
  const L = likeSt();
  if (L[key]) delete L[key];
  else L[key] = today;
  sfx(L[key] ? "ok" : "tap");
  commit();
}
// papers liked before hearts were for everything move into the one list
function likeMigrate() {
  const old = S.rs?.like;
  if (!old) return;
  Object.keys(old).forEach((id) => old[id] && (likeSt()["paper|" + id] = today));
  delete S.rs.like;
  save();
}
// the units liked, newest first: they join what the family's interests lead to
const likedUnits = () =>
  Object.entries(likeSt())
    .filter(([k]) => k.startsWith("unit|") && DATA.units?.[k.slice(5)])
    .sort((a, b) => (a[1] < b[1] ? 1 : -1))
    .map(([k]) => k.slice(5));
// What a heart or a "not for me" points at, whichever track it was given on: its title, what kind of thing it is and
// the button that opens it. Keys: unit|id, why:n, stream:key, lens:key, paper|id or paper:id, game|unit|game or game:unit|game, make:id, lens:..., triv:pack
const LIKEKINDS = { game: "Games", make: "Things to make", lens: "Lens moments", triv: "Trivia" };
function keyInfo(k) {
  const kind = (k.match(/^(unit|paper|game|make|lens|triv|why|stream)[:|]/) || [])[1],
    rest = k.slice((kind || "").length + 1);
  if (kind === "unit") {
    const u = DATA.units?.[rest];
    return u && { kind, title: u.title, act: `data-act="fxopen" data-u="${esc(rest)}"` };
  }
  if (kind === "game") {
    const [id, gid] = rest.split("|"),
      u = DATA.units?.[id],
      g = u?.games?.find((x) => x.id === gid);
    return (
      g && {
        kind,
        title: g.t,
        sub: "from " + u.title,
        act: `data-act="fxopen" data-u="${esc(id)}" data-part="flow.${esc(gid)}"`,
      }
    );
  }
  if (kind === "make") {
    const B = strmItems().find((x) => x.id === rest);
    return (
      B && {
        kind,
        title: B.name,
        sub: "Streams › " + strmOf(B).name,
        act: `data-act="strmopen" data-id="${esc(B.id)}"`,
      }
    );
  }
  if (kind === "paper") {
    const p = rsBy(rest);
    return p && { kind, title: p.title, act: `data-act="paper" data-p="${esc(rest)}"` };
  }
  if (kind === "why") {
    const x = whyBy(rest);
    return x && { kind, title: x.q, act: `data-act="why" data-n="${x.n}"` };
  }
  if (kind === "stream") {
    const s = STREAMS.find((x) => x.k === rest) || { trivia: TRIVIA, lens: LENSCARD, why: WHYCARD }[rest];
    return s && { kind, title: s.name, act: `data-act="strmpick" data-k="${esc(rest)}"` };
  }
  if (kind === "lens") {
    const whole = lensAll().find((L) => L.k === rest);
    if (whole) return { kind, title: whole.name, act: `data-act="lens" data-k="${esc(rest)}"` };
    for (const L of lensAll()) {
      const i = L.moments.findIndex((m) => lensKey(L, m) === k);
      if (i >= 0)
        return {
          kind,
          title: L.moments[i].t,
          sub: "Learn through " + L.name.toLowerCase(),
          act: `data-act="lens" data-k="${esc(L.k)}" data-m="${i}"`,
        };
    }
    return null;
  }
  if (kind === "triv") {
    const P = (DATA.trivia || []).find((x) => x.k === rest),
      l = P && (trivLevelFor(P, Math.min(5, Math.max(1, S.levels?.sci || 1))) || Object.keys(P.levels)[0]);
    return P && { kind, title: P.name, sub: "Trivia", act: `data-act="trivgo" data-k="${esc(P.k)}" data-l="${l}"` };
  }
  return null;
}
// the one "not for me" control, wherever it is offered: a thumbs-down
const noBtn = (act, attrs, label) =>
  `<button class="plain uwic" data-act="${act}" ${attrs} aria-label="Not for me: ${esc(label)}" title="Not for me">${icon("dislike")}</button>`;
// a row for one of these: the thing, and a button at its end (the heart to take the like back, or "Bring back")
const likeRow = (k, end) => {
  const I = keyInfo(k);
  return I
    ? `<div class="row likerow"><button class="plain irow" ${I.act}><b>${esc(I.title)}</b>${I.sub ? `<span class="xs muted">${esc(I.sub)}</span>` : ""}</button>${end}</div>`
    : "";
};
const likeSec = (title, body) => `<section class="sec"><div class="sech"><h3>${title}</h3></div>${body}</section>`;
// Library > Liked: everything hearted, on any track, kept together
function likedTab() {
  const L = likeSt(),
    units = likedUnits().map((id) => ({ id })),
    chapters = Object.keys(L)
      .filter((k) => !/^(unit|paper|game|make|lens|triv)[:|]/.test(k))
      .map((k) => unitBy(k))
      .filter(Boolean),
    papers = rsAll().filter((p) => L["paper|" + p.id]),
    others = Object.entries(LIKEKINDS)
      .map(([kind, title]) => [
        title,
        Object.keys(L)
          .filter((k) => k.startsWith(kind + "|") || k.startsWith(kind + ":"))
          .sort((a, b) => (L[a] < L[b] ? 1 : -1))
          .map((k) => likeRow(k, likeBtn(k, "this", "inkheart")))
          .join(""),
      ])
      .filter(([, rows]) => rows);
  return units.length || chapters.length || papers.length || others.length
    ? (units.length ? likeSec("Units", fxUnitBtns(units)) : "") +
        (chapters.length
          ? likeSec(
              "Chapters",
              chapters
                .map(
                  (u) =>
                    `<button class="plain irow" data-act="chapter" data-k="${esc(u.k)}"><b>${esc(chT(u))}</b><span class="xs muted">${esc(SUBJ[u.subj])}</span></button>`,
                )
                .join(""),
            )
          : "") +
        (papers.length ? likeSec("Research papers", `<div class="rsgrid">${papers.map(rsCard).join("")}</div>`) : "") +
        others.map(([title, rows]) => likeSec(title, rows)).join("")
    : `<section class="sec"><div class="card"><p class="sm">Nothing hearted yet. Tap the heart on a unit, a game, a thing to make, a paper or anything on Today and it is kept here.</p></div></section>`;
}
// Library > Disliked: everything marked "not for me", on any track. It is not offered again until it is brought back
const dislikedKeys = () => [...uxNo().map((id) => "unit|" + id), ...Object.keys(triedSt().no || {})];
function dislikedTab() {
  const keys = dislikedKeys(),
    back = (k) => `<button class="btn soft sm" data-act="undislike" data-k="${esc(k)}">Bring back</button>`,
    units = keys.filter((k) => k.startsWith("unit|")),
    papers = keys
      .filter((k) => k.startsWith("paper:"))
      .map((k) => rsAll().find((p) => p.id === k.slice(6)))
      .filter(Boolean),
    others = Object.entries(LIKEKINDS)
      .map(([kind, title]) => [
        title,
        keys
          .filter((k) => k.startsWith(kind + ":"))
          .map((k) => likeRow(k, back(k)))
          .join(""),
      ])
      .filter(([, rows]) => rows),
    unitRows = units.map((k) => likeRow(k, back(k))).join("");
  return unitRows || papers.length || others.length
    ? (unitRows ? likeSec("Units", unitRows) : "") +
        (papers.length
          ? likeSec(
              "Research papers",
              papers
                .map(
                  (p) => `<div class="row likerow"><b class="grow">${esc(p.title)}</b>${back("paper:" + p.id)}</div>`,
                )
                .join(""),
            )
          : "") +
        others.map(([title, rows]) => likeSec(title, rows)).join("")
    : `<section class="sec"><div class="card"><p class="sm">Nothing here yet. Tap the thumbs-down on a card on Today and it is kept here, and not offered again.</p></div></section>`;
}
// what a chapter or research paper open as a sheet or a page is hearted as
const sheetLikeKey = () => {
  const m = ui.sheet?.mode;
  return m === "chapter" ? ui.sheet.k : m === "paper" ? "paper|" + ui.sheet.p : "";
};
// a chapter or paper open in the sheet shows its heart beside the read-aloud button
function sheetLike() {
  const ex = document.getElementById("sheetExtra"),
    key = sheetLikeKey();
  ex?.querySelector(".likebtn")?.remove();
  if (ex && key) ex.insertAdjacentHTML("beforeend", likeBtn(key, "this", "inkheart"));
}
Object.assign(ACT, {
  like(b) {
    likeToggle(b.dataset.k);
    if (ui.sheet) renderSheet();
  },
  undislike(b) {
    const k = b.dataset.k;
    if (k.startsWith("unit|")) S.ux.no = uxNo().filter((id) => id !== k.slice(5));
    else delete triedSt().no[k];
    sfx("ok");
    commit();
  },
});
