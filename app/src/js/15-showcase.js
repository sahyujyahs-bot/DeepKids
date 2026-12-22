/* Showcase: the parent picks photos of the child's work and gets a private link to send to family. The page opens for
   anyone who has the link and for nobody else, and "Stop sharing" ends it. The links made are kept in S.shows; the
   website's sign-in layer (web/src/platform.js, "showcase") stores what each link shows. */
let SHOWCASE = null;
const showSt = () => (S.shows = S.shows || []);
const showUrl = (token) => `${location.origin}/show/#${token}`;
const showPhotos = () => (S.work || []).filter(isImg).sort((a, b) => ((b.date || "") < (a.date || "") ? -1 : 1));
function showCopy(token) {
  navigator.clipboard?.writeText(showUrl(token)).then(
    () => toast("Link copied. Paste it in a message to family.", 4000),
    () => toast(showUrl(token), 8000),
  );
}
function showcaseView() {
  setSheetTitle("Showcase");
  const F = (ui.show = ui.show || { ids: [] }),
    P = showPhotos(),
    kid = esc(S.child || "your child");
  return `<section class="sec"><p class="sm muted">Pick photos of ${kid}'s work and get a private link to send to family. Only people who have the link can see the page. You can stop sharing at any time.</p>
   ${showSt()
     .map(
       (x) =>
         `<div class="card"><b>${esc(x.title)}</b><span class="xs muted">${x.n} photo${x.n === 1 ? "" : "s"} · made ${esc(fmt(x.date))}</span><div class="row"><button class="btn soft sm" data-act="showcopy" data-t="${esc(x.token)}">Copy link</button><button class="btn line sm" data-act="showstop" data-t="${esc(x.token)}">Stop sharing</button></div></div>`,
     )
     .join("")}</section>
   <section class="sec"><h3 class="heading">A new showcase</h3><input class="inp" id="showTitle" maxlength="60" value="${kid}'s work" aria-label="Name of the showcase">
   ${
     P.length
       ? `<p class="xs muted">Tap the photos to show. ${F.ids.length} chosen.</p><div class="upgrid">${P.map((w) => `<button class="uptile showtile" aria-pressed="${F.ids.includes(w.id)}" data-act="showpick" data-id="${esc(w.id)}"><img src="/_blob/${esc(w.id)}" alt="${esc(w.title || "Photo")}" loading="lazy"></button>`).join("")}</div><button class="btn" data-act="showmake" ${F.ids.length && SHOWCASE ? "" : "disabled"}>Create the link</button>`
       : `<p class="note">No photos yet. Add some in the gallery first.</p>`
   }${SHOWCASE ? "" : `<p class="xs muted">${NOFILES}</p>`}</section>`;
}
Object.assign(ACT, {
  showopen() {
    sfx("flip");
    openSheet({ mode: "showcase" });
  },
  showpick(b) {
    const I = ui.show.ids,
      id = b.dataset.id;
    ui.show.ids = I.includes(id) ? I.filter((x) => x !== id) : [...I, id];
    sfx("tap");
    renderSheet();
  },
  async showmake(b) {
    const title = document.getElementById("showTitle").value.trim() || "Our work",
      items = showPhotos()
        .filter((w) => ui.show.ids.includes(w.id))
        .map((w) => ({ id: w.id, cap: w.title || "" }));
    b.disabled = true;
    try {
      const { token } = await SHOWCASE.create({ title, child: S.child || "", items });
      showSt().unshift({ token, title, n: items.length, ids: items.map((x) => x.id), date: today });
      ui.show = null;
      sfx("win");
      commit();
      showCopy(token);
    } catch (e) {
      b.disabled = false;
      toast("Couldn't make the link just now. Check your connection and try again.");
    }
  },
  showcopy(b) {
    showCopy(b.dataset.t);
  },
  async showstop(b) {
    try {
      await SHOWCASE.remove(b.dataset.t);
    } catch (e) {
      return toast("Couldn't stop sharing just now. Check your connection and try again.");
    }
    S.shows = showSt().filter((x) => x.token !== b.dataset.t);
    toast("Sharing stopped. The link no longer opens.");
    commit();
  },
});
