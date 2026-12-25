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

/* A visitor who came from a public page (/learn/...) gets what they were reading on top of Today until they open it or close
   the card. platform.js keeps it on the device: a unit's id, or one of the keys above */
function linkKey() {
  try {
    const v = localStorage.getItem("dk-from-unit") || "",
      key = DATA.units?.[v] ? "unit|" + v : v;
    return keyInfo(key) ? key : "";
  } catch (e) {
    return "";
  }
}
function linkDone() {
  try {
    localStorage.removeItem("dk-from-unit");
  } catch (e) {}
}
function linkPic(key) {
  const [kind, id] = key.split(/[:|]/);
  if (kind === "make") return `media/stream/${id}.jpg`;
  if (kind === "paper") return rsBy(id).cover.src;
  if (kind === "stream") return strmAll(id)[0] ? `media/stream/${strmAll(id)[0].id}.jpg` : "media/ui/subj-sci.jpg";
  return unitPic(
    kind === "unit"
      ? id
      : kind === "why"
        ? whyBy(id).u
        : kind === "lens"
          ? lensUnit(lensAll().find((L) => L.k === id).moments[0])
          : Object.values(trivPack(id).levels)[0][0][0],
  );
}
function linkCard() {
  const key = linkKey();
  if (!key) return "";
  const unit = key.startsWith("unit|"),
    started = unit && fxUnitSt(key) !== "none";
  return `<section class="sec fxlink"><button class="fxcont" ${unit ? `data-act="fxopen" data-go="continue" data-u="${esc(key.slice(5))}"` : `data-act="linkopen" data-k="${esc(key)}"`}><img src="${esc(linkPic(key))}" alt=""><span><span class="xs muted">${started ? "Continue this lesson" : unit ? "From the lesson you were reading" : "From the page you were reading"}</span><b>${esc(keyInfo(key).title)}</b><span class="btn sm">${started ? "Continue" : unit ? "Start this lesson" : "Open"}</span></span></button><button class="iconbtn fxlinkx" data-act="linkx" aria-label="Close">${icon("close")}</button></section>`;
}
Object.assign(ACT, {
  share(b) {
    shareKey(b.dataset.k);
  },
  // opens it the way its own button would
  linkopen(b, e) {
    const go = htmlToEl(`<button ${keyInfo(b.dataset.k).act}></button>`).querySelector("button");
    linkDone();
    ACT[go.dataset.act](go, e, go.dataset.act, go.dataset.k);
  },
  linkx() {
    linkDone();
    render();
  },
});
