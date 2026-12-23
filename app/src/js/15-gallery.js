/* The gallery: everything a child made, drew or photographed, three to a row like a photo feed, newest first. It is private
   to the family. Each piece is an entry in S.work ({id, type, date, at, k: chapter, kind, title}); its picture is a file in the
   family's own storage, served at /_blob/<id>. A drawing made in the app also has the box it was drawn in (pad, "sheet|question"):
   it waits on the phone (dk-pad-…) until it has reached the account, and a family without a sign-in keeps it there. */
const isImg = (w) => !w.type || w.type.startsWith("image/");
const isVid = (w) => /^video\//.test(w.type || "") || /\.(mp4|mov|webm|m4v)$/i.test(w.name || "");
// a file joins the child's work in the account
async function workAdd(f, about) {
  const r = await ASSETS.upload(f),
    w = { id: r.id, type: r.contentType || f.type || "", date: today, at: Date.now(), k: "", ...about };
  S.work = [...(S.work || []), w];
  save();
  return w;
}

/* Drawings made in the app */
const padKey = (p) => "dk-pad-" + (ACC || "guest") + "-" + p;
const padOf = (p) => p.split(/\|(?=[^|]*$)/); // a drawing box's worksheet and question
const padWork = (pad) => (S.work || []).findLast((w) => w.pad === pad);
// the drawings still only on this phone
function padsHere() {
  try {
    const pre = padKey("");
    return Object.keys(localStorage)
      .filter((x) => x.startsWith(pre))
      .map((x) => x.slice(pre.length));
  } catch (e) {
    return [];
  }
}
// a drawing's picture: the phone's copy is the newer one while there is one
const padSrc = (pad) => lsGet(padKey(pad)) || (padWork(pad) ? "/_blob/" + padWork(pad).id : "");
function padAbout(pad) {
  const [k, id] = padOf(pad),
    v = answerOf(k, id),
    idea = k.endsWith("#idea") && fxSt().idea[k.slice(5, -5)]?.q; // drawn for a unit's opening question
  return {
    k: k.split("#")[0],
    pad,
    kind: "drawing",
    type: "image/jpeg",
    title: String(idea || wsAsked(k, id)?.p || "Drawing").slice(0, 70),
    date: /^\d{4}-\d\d-\d\d$/.test(v) ? v : today,
  };
}
let padTimer,
  padBusy = false;
// sent a few seconds after the last stroke, so one drawing is one upload
function padsLater() {
  clearTimeout(padTimer);
  padTimer = setTimeout(padsSend, 3000);
}
async function padsSend() {
  if (!ASSETS || !store || ui.acctLoading) return;
  if (padBusy) return padsLater();
  padBusy = true;
  const acct = ACC,
    old = [];
  try {
    for (const pad of padsHere()) {
      const key = padKey(pad),
        pic = lsGet(key),
        bytes = Uint8Array.from(atob(pic.split(",")[1]), (c) => c.charCodeAt(0)),
        w = await workAdd(new Blob([bytes], { type: "image/jpeg" }), padAbout(pad));
      if (ACC !== acct) return;
      const now = lsGet(key);
      // drawn on again while it was being sent: the newer one goes next. Cleared: the one just sent goes too
      if (now === pic) lsDel(key);
      const gone = S.work.filter((x) => x.pad === pad && (x !== w || !now));
      S.work = S.work.filter((x) => !gone.includes(x));
      old.push(...gone);
    }
  } catch (e) {
    // no connection: it stays on the phone, and is sent when the app is next opened or drawn in
  } finally {
    padBusy = false;
  }
  if (old.length && (await saveNow())) old.forEach(workFileGone);
}
// the file of a drawing that was replaced or cleared is deleted, unless a showcase the family shared still shows it
function workFileGone(w) {
  if ((S.shows || []).some((s) => !s.ids || s.ids.includes(w.id))) return;
  ASSETS?.delete(w.id).catch(() => {});
}
function padClear(pad) {
  const [k, id] = padOf(pad),
    w = padWork(pad);
  lsDel(padKey(pad)); // the kept picture goes too, or it comes back
  if (S.ans[k]) delete S.ans[k][id];
  if (S.checks) delete S.checks[pad];
  if (!w) return;
  S.work = S.work.filter((x) => x.pad !== pad);
  workFileGone(w);
}
// the drawings a family made before signing in come along to its account
function padsAdopt(acct) {
  try {
    Object.keys(localStorage)
      .filter((x) => x.startsWith("dk-pad-guest-"))
      .forEach((x) => {
        lsSet(x.replace("dk-pad-guest-", "dk-pad-" + acct + "-"), lsGet(x));
        lsDel(x);
      });
  } catch (e) {}
}

/* The page */
const GALTABS = {
  all: "All",
  drawing: "Drawings",
  photo: "Photos",
  video: "Videos",
  taught: "Lessons taught",
  file: "Files",
  loose: "No chapter",
};
const workSort = (w) =>
  isTaught(w) ? "taught" : w.kind === "drawing" ? "drawing" : isImg(w) ? "photo" : isVid(w) ? "video" : "file";
function galleryItems() {
  const here = padsHere();
  return [
    ...(S.work || []).filter((w) => !w.pad || !here.includes(w.pad)),
    ...here.map((pad) => ({ ...padAbout(pad), id: "pad:" + pad, here: true })),
  ].sort((a, b) => (b.date || "").localeCompare(a.date || "") || (b.at || 0) - (a.at || 0));
}
const inTab = (w, t) => t === "all" || (t === "loose" ? !w.k : workSort(w) === t);
const workSrc = (w) => (w.here ? lsGet(padKey(w.pad)) : "/_blob/" + esc(w.id));
// one square: the photo, drawing or video itself, or the file's type; tap to open it
function upTile(w) {
  const name = esc(w.title || w.name || "Photo");
  return `<button class="uptile" data-act="post" data-id="${esc(w.id)}" aria-label="${name}, ${esc(fmt(w.date))}">${isImg(w) ? `<img src="${workSrc(w)}" alt="" loading="lazy" onerror="this.replaceWith(Object.assign(document.createElement('span'),{className:'upfile',textContent:'Not loaded'}))">` : isVid(w) ? `<video src="${workSrc(w)}" muted preload="metadata"></video><span class="upplay">▶</span>` : isTaught(w) ? `<span class="upfile uptaught"><i>🎓</i>${name}</span>` : `<span class="upfile">${esc((w.name || "file").split(".").pop().toUpperCase())}</span>`}</button>`;
}
const upGrid = (L) => (L.length ? `<div class="upgrid">${L.map(upTile).join("")}</div>` : "");
function galleryView() {
  setSheetTitle(`${S.child || "Your child"}'s gallery`);
  return galleryBody();
}
function galleryBody() {
  const L = galleryItems(),
    P = ui.up,
    n = (t) => L.filter((w) => inTab(w, t)).length,
    tabs = Object.keys(GALTABS).filter((t) => t === "all" || n(t)),
    on = tabs.includes(ui.gal) ? ui.gal : "all",
    fig = (x, one, many) => `<div><b>${x}</b><span class="xs muted">${x === 1 ? one : many}</span></div>`;
  return `<section class="sec galtop"><div class="galhead"><span class="galface">${meAvatar()}</span><div class="galfigs">${fig(L.length, "post", "posts")}${fig(n("drawing"), "drawing", "drawings")}${fig(n("photo"), "photo", "photos")}</div></div>
   <div><h2>${esc(S.child || "Your child")}</h2><p class="xs muted">🔒 Private. Only your family can see this page.</p></div>
   <div class="row"><label class="btn sm pointer">${icon("plus")}${P ? (P.step === "tag" ? "Filing…" : `Saving ${P.i} of ${P.n}…`) : "Add photos"}<input type="file" id="upFiles" multiple accept="image/*,application/pdf" hidden ${P || !ASSETS ? "disabled" : ""}></label>${L.some((w) => isImg(w) && !w.here) || showSt().length ? `<button class="btn line sm" data-act="showopen">Send to family</button>` : ""}</div>${ASSETS ? "" : `<p class="xs muted">${NOFILES}</p>`}</section>
   <section class="sec">${tabs.length > 2 ? `<div class="row chips">${tabs.map((t) => `<button class="chip" aria-pressed="${t === on}" data-act="galtab" data-v="${t}">${GALTABS[t]} <small>${n(t)}</small></button>`).join("")}</div>` : ""}${upGrid(L.filter((w) => inTab(w, on))) || `<p class="note">Nothing here yet. Photos you add, and drawings made in worksheets, collect here.</p>`}</section>`;
}
// one post, opened: the picture, its caption and chapter, and the ones before and after it
function postView() {
  const L = galleryItems(),
    i = L.findIndex((w) => w.id === ui.sheet.id),
    w = L[i];
  setSheetTitle(w ? (isTaught(w) ? "Lesson taught" : GALTABS[workSort(w)].replace(/s$/, "")) : "Gallery");
  if (!w) return `<p class="note">This one is no longer here.</p>`;
  const u = w.k && unitByK(w.k),
    near = new Map([...(u ? [[u.k, u]] : []), ...upCands(w.date).map((c) => [c.u.k, c.u])]),
    go = (x, name) =>
      `<button class="btn line sm" ${x ? `data-act="postgo" data-id="${esc(x.id)}"` : "disabled"}>${name}</button>`;
  return `<section class="sec"><div class="postpic">${isImg(w) ? `<img src="${workSrc(w)}" alt="${esc(w.title || "Photo")}">` : isVid(w) ? `<video src="${workSrc(w)}" controls playsinline></video>` : isTaught(w) ? `<div class="card">${taughtHtml(w)}${w.heard ? `<p class="sm">${taughtHeard(w)}</p>` : ""}</div>` : `<a class="btn line" href="${workSrc(w)}" target="_blank" rel="noopener">Open the file</a>`}</div>
   <div class="row postnav">${go(L[i - 1], "‹ Newer")}${go(L[i + 1], "Older ›")}</div></section>
   <section class="sec"><div class="card">${
     w.here
       ? `<b class="heading">${esc(w.title)}</b>${u ? `<p class="sm">${esc(chT(u))}</p>` : ""}<p class="xs muted">${esc(fmt(w.date))} · ${ASSETS ? "Being saved to your account" : "On this phone only, until you sign in"}</p>`
       : `<div class="field"><label for="postCap">Caption</label><input class="inp" id="postCap" maxlength="120" data-upt="${esc(w.id)}" value="${esc(w.title || w.name || "")}"></div>
     <div class="field"><label for="postCh">Chapter</label><select class="inp" id="postCh" data-upk="${esc(w.id)}"><option value="">Not linked to a chapter</option>${[...near.values()].map((x) => `<option value="${esc(x.k)}" ${x.k === w.k ? "selected" : ""}>${esc(SUBJ[x.subj])} · ${esc(chT(x))}</option>`).join("")}</select></div>
     <p class="xs muted">${[fmt(w.date), w.kind, ...(w.tags || [])].filter(Boolean).map(esc).join(" · ")}</p>${isImg(w) ? `<button class="btn soft sm self-start" data-act="postsend" data-id="${esc(w.id)}">Send to family</button>` : ""}`
   }<button class="link sm self-start" data-act="postdel" data-id="${esc(w.id)}">Delete</button></div></section>`;
}
Object.assign(ACT, {
  uploads() {
    sfx("flip");
    openSheet({ mode: "uploads" });
  },
  galtab(b) {
    ui.gal = b.dataset.v;
    sfx("tap");
    render();
  },
  post(b) {
    sfx("flip");
    openSheet({ mode: "post", id: b.dataset.id });
  },
  postgo(b) {
    ui.sheet.id = b.dataset.id;
    sfx("flip");
    renderSheet(true);
  },
  postsend(b) {
    ui.show = { ids: [b.dataset.id] };
    ACT.showopen();
  },
  async postdel(b) {
    const w = galleryItems().find((x) => x.id === b.dataset.id);
    if (!w || !confirm("Delete this for good? It can't be brought back.")) return;
    if (isVoiceHere(w)) voiceDel(w.id);
    else if (!w.here && !w.talk)
      try {
        await ASSETS.delete(w.id);
      } catch (e) {
        return toast("Couldn't delete it just now. Check your connection and try again.");
      }
    if (w.pad) padClear(w.pad);
    S.work = (S.work || []).filter((x) => x.id !== w.id);
    toast("Deleted");
    commit();
    goBack();
  },
});
