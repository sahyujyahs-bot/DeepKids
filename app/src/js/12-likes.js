/* Hearts: a family likes any unit, chapter or research paper. What they like steers what comes next, on every track.
   S.likes holds a key (unit|id, a chapter's key, paper|id) and the day it was liked. */
const likeSt = () => (S.likes = S.likes || {});
const likeOn = (key) => !!likeSt()[key];
// the heart: plain, no circle; red and filled when liked. attr is how its press is heard (the unit dialog uses data-fx)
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
// Library > Liked: everything hearted, kept together
function likedTab() {
  const L = likeSt(),
    units = likedUnits().map((id) => ({ id })),
    chapters = Object.keys(L)
      .filter((k) => !k.startsWith("unit|") && !k.startsWith("paper|"))
      .map((k) => unitBy(k))
      .filter(Boolean),
    papers = rsAll().filter((p) => L["paper|" + p.id]),
    sec = (title, body) => `<section class="sec"><div class="sech"><h3>${title}</h3></div>${body}</section>`;
  return units.length || chapters.length || papers.length
    ? (units.length ? sec("Units", fxUnitBtns(units)) : "") +
        (chapters.length
          ? sec(
              "Chapters",
              chapters
                .map(
                  (u) =>
                    `<button class="plain irow" data-act="chapter" data-k="${esc(u.k)}"><b>${esc(chT(u))}</b><span class="xs muted">${esc(SUBJ[u.subj])}</span></button>`,
                )
                .join(""),
            )
          : "") +
        (papers.length ? sec("Research papers", `<div class="rsgrid">${papers.map(rsCard).join("")}</div>`) : "")
    : `<section class="sec"><div class="card"><p class="sm">Nothing hearted yet. Tap the heart on a unit, a chapter or a research paper and it is kept here.</p></div></section>`;
}
// a chapter or paper open in the sheet shows its heart beside the read-aloud button
function sheetLike() {
  const ex = document.getElementById("sheetExtra"),
    m = ui.sheet?.mode,
    key = m === "chapter" ? ui.sheet.k : m === "paper" ? "paper|" + ui.sheet.p : "";
  ex?.querySelector(".likebtn")?.remove();
  if (ex && key) ex.insertAdjacentHTML("beforeend", likeBtn(key, "this", "inkheart"));
}
Object.assign(ACT, {
  like(b) {
    likeToggle(b.dataset.k);
    if (ui.sheet) renderSheet();
  },
});
