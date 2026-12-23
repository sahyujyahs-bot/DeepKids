/* The website sends the content in parts (app/build/parts.py): first a light list of everything, then the class the family is on,
   then the rest, quietly. A lesson whose part is not here yet says c.p.part, and has its days and titles but nothing inside them.
   Nothing is drawn, planned or saved before the parts it needs are in (partsWait), so no screen ever reads a half lesson. The
   single-file app has all its content inside, and none of this does anything there. */
const PARTS = window.DK_PARTS || {}, // each part and its version
  partsLeft = new Set(Object.keys(PARTS)),
  partsComing = {};
const partUrl = (n) => `/data-${n}.json?v=${PARTS[n]}`;
// one part, fetched once: the start of the page may have asked for it already (platform.js)
const partLoad = (n) =>
  (partsComing[n] ||= (window.DK_PARTS_EARLY?.[n] || partFetch(n))
    .catch(() => partFetch(n))
    .then((d) => partFill(n, d))
    .catch((e) => {
      delete partsComing[n];
      throw e;
    }));
async function partFetch(n) {
  const r = await fetch(partUrl(n));
  if (!r.ok) throw new Error("part " + n);
  return r.json();
}
// puts a part back where it came from: into the very lessons, streams or journeys the app is already using
function partFill(n, d) {
  if (n === "journeys") DATA.journeys.forEach((J) => Object.assign(J, d[J.id]));
  else if (n === "stream") strmItems().forEach((B) => Object.assign(B, d[B.id]));
  else
    DATA.items.forEach((i) => {
      if (!d[i.k]) return;
      Object.assign(i.c.p, d[i.k]);
      delete i.c.p.part;
    });
  partsLeft.delete(n);
}
// the parts the family's own plan and record need: the class of every book lesson they have something in, and of the next
// lessons in each subject
function partsOfFamily() {
  const need = new Set([...JSON.stringify(S).matchAll(/\b(\w+)\|\w+\|(\d)\|/g)].map((m) => m[1] + "-" + m[2]));
  if (S.setup) S.subjects.forEach((s) => upNext(s).forEach((u) => need.add(u.board + "-" + u.level)));
  return [...need].filter((n) => PARTS[n]);
}
// the parts the screen that is open needs as well
function partsOfScreen() {
  const o = ui.sheet || {},
    need = Object.values(o)
      .filter((v) => typeof v === "string")
      .flatMap((v) => (/^(\w+)\|\w+\|(\d)\|/.exec(v) ? [RegExp.$1 + "-" + RegExp.$2] : []));
  if (tab === "stream") need.push("stream");
  if (o.mode === "lens" && jnyOf(o.k)) need.push("journeys");
  return need;
}
// true when the screen has to wait: it says so in `el`, and `draw` is called when everything it needs is in
function partsWait(el, draw) {
  if (!partsLeft.size) return false;
  const own = partsOfFamily(),
    need = [...new Set([...own, ...partsOfScreen()])].filter((n) => partsLeft.has(n));
  if (S.setup) lsSet("dk-parts", own.join()); // asked for at once the next time the app opens
  if (!need.length) {
    partsRest();
    return false;
  }
  const say = (t) =>
    el.replaceChildren(htmlToEl(`<div class="wrap"><p class="muted acctload" role="status">${t}</p></div>`));
  say("Getting this ready…");
  Promise.all(need.map(partLoad)).then(draw, () => {
    say("This needs the internet the first time. It opens by itself when you are back online.");
    setTimeout(draw, 5000);
  });
  return true;
}
// everything else, one part at a time once the first screen is up, so the whole app is on the phone for later. The big ones
// that only their own screens read (streams, journeys) are kept on the phone without being opened
let partsGoing = false;
async function partsRest() {
  if (partsGoing) return;
  partsGoing = true;
  await new Promise((r) => setTimeout(r, 4000));
  try {
    for (const n of [...partsLeft]) await (/\d$/.test(n) ? partLoad(n) : fetch(partUrl(n)).then((r) => r.blob()));
  } catch (e) {
    addEventListener("online", () => (partsGoing = false), { once: true }); // the next screen drawn starts it again
  }
}
