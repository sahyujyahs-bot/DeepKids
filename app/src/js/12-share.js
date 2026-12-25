/* Sharing by link: a unit, a stream, a thing to make, a lens, a why question, a research paper or a trivia pack. Each has a
   free public page on the website under /learn/ (web/*_pages.py writes them), whose button opens the same thing in the app.
   Keys are the ones keyInfo reads: unit|id, make:id, stream:key, lens:key, why:n, paper|id, triv:pack. */
const slugOf = (t) =>
  t
    .toLowerCase()
    .replace(/'/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
const SHAREHUB = { why: "howandwhy/", lens: "through/", trivia: "trivia/" }; // the streams that are not in STREAMS
const SHAREPATH = {
  unit: (id) => slugOf(id) + "/",
  make: (id) => `streams/${strmOf(strmItems().find((B) => B.id === id)).k}/${id}/`,
  stream: (k) => SHAREHUB[k] || `streams/${k}/`,
  lens: (k) => `through/${k}/`,
  why: (n) => `howandwhy/${slugOf(whyBy(n).q)}/`,
  paper: (id) => `research/${id}/`,
  triv: (k) => `trivia/${k}/`,
};
const sharePath = (key) => {
  const [kind, id] = key.split(/[:|]/);
  return "/learn/" + SHAREPATH[kind](id);
};
// the phone's share sheet with the public page; the link is copied where there is no sheet
async function shareKey(key) {
  const { title } = keyInfo(key),
    url = location.origin + sharePath(key);
  try {
    if (navigator.share) return await navigator.share({ title, text: `${title} on DeepKids`, url });
    await navigator.clipboard.writeText(url);
    toast("Link copied. Paste it in a message.", 4000);
  } catch (e) {
    if (e?.name !== "AbortError") toast(url, 8000);
  }
}
const shareBtn = (key, title) =>
  `<button class="likebtn inkheart" data-act="share" data-k="${esc(key)}" aria-label="Share: ${esc(title)}">${icon("share")}</button>`;
// the heading of a screen that can be shared
const shareHead = (key, title) => `<div class="sech"><h1>${esc(title)}</h1>${shareBtn(key, title)}</div>`;
// what a lens, a why question or a paper open as a page is shared as
const sheetShareKey = () => {
  const s = ui.sheet || {};
  return s.mode === "lens" ? "lens:" + s.k : s.mode === "why" ? "why:" + s.n : s.mode === "paper" ? "paper|" + s.p : "";
};

/* A link into the app (/?unit=<id> or /?open=<key>: from a public page, an email, a message) opens that very thing. platform.js
   keeps it on the device as dk-from-unit, a unit's id or one of the keys above, so it outlasts the Google sign-in. It opens once
   the family is loaded, or as soon as a new family finishes set-up; the walkthrough of Today waits until they come back to it */
async function linkOpen() {
  const v = lsGet("dk-from-unit");
  if (!v || !S.setup) return;
  lsDel("dk-from-unit");
  if (DATA.units?.[v]) {
    ui.linkGoing = true;
    await fxOpen(v);
    ui.linkGoing = false;
    return;
  }
  const at = keyInfo(v);
  if (!at) return;
  const go = htmlToEl(`<button ${at.act}></button>`).querySelector("button");
  ACT[go.dataset.act](go, null, go.dataset.act, go.dataset.k);
}
Object.assign(ACT, {
  share(b) {
    shareKey(b.dataset.k);
  },
});
