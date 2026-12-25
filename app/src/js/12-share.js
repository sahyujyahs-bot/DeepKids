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
   the family is loaded, or as soon as a new family finishes set-up; the walkthrough of Today waits until they come back to it.
   Someone with no family here yet (not signed in, or not set up) is a visitor: they get that one thing in full, with a small bar
   that asks them to sign in, and anything else in the app takes them to the sign-in or set-up. Nothing a visitor does is saved */
let VISIT = false;
const visitCame = () => sessionStorage.getItem("dk-link") === "in" && !!lsGet("dk-from-unit");
// a stand-in family, so that every screen has one to draw for
function visitStart() {
  if (!visitCame() || (S.setup && !window.DK_PLATFORM?.visitor)) return;
  VISIT = true;
  unsub?.();
  unsub = store = opening = null;
  S = {
    ...fresh(),
    setup: true,
    board: "combined",
    age: 8,
    subjects: ["sci"],
    levels: { sci: 3 },
    guide: { on: false },
  };
  ob = null;
}
// the thing stays theirs to open again after they join (dk-from-unit is kept)
function visitLeave() {
  sessionStorage.setItem("dk-link", "out");
  location.reload();
}
// where the visitor is: a unit, or the place in the app with the page on top of it
const visitAt = () =>
  document.getElementById("fxDlg")?.open
    ? "unit|" + FXU.id
    : [tab, ui.strm, ui.strmOpen, isPage() ? sheetShareKey() || ui.sheet.mode : ""].join("/").replace(/\/+$/, "");
// how many free days are left without signing in, and the way to sign in: over the linked thing, or at the top of Today
function signBar(over) {
  const P = window.DK_PLATFORM,
    left = P?.guest && P.guestLeft(),
    [title, line, label] = P?.guest
      ? [`${left} free day${left === 1 ? "" : "s"} left`, "Sign in or sign up to keep going.", "Sign in"]
      : ["Enjoying this?", "Make your child's plan. It takes a minute.", "Start"];
  return `<aside class="signbar${over ? " over" : ""}"${over ? ' id="visitBar"' : ""}><div><b>${title}</b><span>${line}</span></div><button class="btn sm" data-act="${over ? "visitgo" : "signin"}">${label}</button>${over ? `<button class="visitx" data-act="visitx" aria-label="Close">${icon("close")}</button>` : ""}</aside>`;
}
// after every drawing: still at the linked thing (or inside it, a build of a linked stream)? The bar shows; anywhere else, they join
function visitCheck() {
  if (!ui.visitAt) return;
  if (!(visitAt() + "/").startsWith(ui.visitAt + "/")) return visitLeave();
  if (ui.visitShut) return;
  const d = document.getElementById("fxDlg"),
    bar = document.getElementById("visitBar") || htmlToEl(signBar(true)).firstElementChild;
  bar.onclick = onAct; // it sits outside the parts of the page that listen for taps
  (d?.open ? d : document.body).append(bar);
}
async function linkOpen() {
  // the account may open during start-up or only after it (googleFamily): whichever ends last opens the link
  if (!ui.booted || !ACC || ui.lgBusy) return;
  visitStart();
  const v = lsGet("dk-from-unit");
  if (!v || !S.setup) return;
  if (!VISIT) lsDel("dk-from-unit");
  if (DATA.units?.[v]) {
    (S.linked ||= {})[v] = today; // a Board family can open this one, and come back to it
    save();
    ui.linkGoing = true;
    await fxOpen(v);
    ui.linkGoing = false;
  } else {
    const at = keyInfo(v);
    if (!at) return VISIT && visitLeave();
    const go = htmlToEl(`<button ${at.act}></button>`).querySelector("button");
    ACT[go.dataset.act](go, null, go.dataset.act, go.dataset.k);
  }
  if (!VISIT) return;
  ui.visitAt = visitAt();
  visitCheck();
}
Object.assign(ACT, {
  share(b) {
    shareKey(b.dataset.k);
  },
  visitgo() {
    visitLeave();
  },
  visitx() {
    ui.visitShut = true;
    document.getElementById("visitBar").remove();
  },
});
