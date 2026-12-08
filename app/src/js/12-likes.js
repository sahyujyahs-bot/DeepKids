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
