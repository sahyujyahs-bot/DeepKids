/* The coming week's lessons on this device, so they open at once and without internet (the website only). Nothing is saved about
   which lessons those are: a little after a screen is drawn, the app reads the plan as it is now, fetches what is not here yet
   (nearest day first) and lets go of what is no longer coming up. The service worker (web/src/sw.js) answers from this cache. */
const WEEK_CACHE = "dk-week";
let weekTimer = 0,
  weekBusy = false,
  weekDone = "", // the lessons, and their versions, that were all here when last looked at
  weekHave = { n: 0, of: 0 };
// the units a family may open in the next seven days: the plan's, those its book chapters lead to, the next project's, and
// the last few that were started
function weekUnits() {
  const ids = unitsNow();
  upcoming().forEach((x) => x.date <= addDays(today, 7) && (x.u.c?.units || []).forEach((u) => ids.add(u.id)));
  ids.add(nextProject()?.u.c?.unit);
  uwGoingIds()
    .slice(0, 5)
    .forEach((id) => ids.add(id));
  return [...ids].filter((id) => DATA.units?.[id] && dkUnitOpen(id));
}
const weekFile = (id) => `/units/${id}.json?v=${DATA.units[id].v || ""}`,
  weekPack = (id, end) => `/media/pack/${encodeURIComponent(id)}.${end}`;
function weekKeepSoon() {
  if (!window.DK_PARTS || !window.caches) return;
  clearTimeout(weekTimer);
  weekTimer = setTimeout(weekKeep, 8000);
}
async function weekKeep() {
  if (weekBusy || !S?.setup || ob) return;
  weekBusy = true;
  try {
    const ids = weekUnits(),
      now = ids.map(weekFile).join();
    if (now === weekDone) return;
    const c = await caches.open(WEEK_CACHE),
      here = await Promise.all(ids.map((id) => c.match(weekFile(id))));
    weekHave = { n: here.filter(Boolean).length, of: ids.length };
    if (!navigator.onLine || navigator.connection?.saveData) return;
    await weekShell();
    const keep = new Set();
    weekHave.n = 0;
    for (const id of ids) {
      (await weekUnit(c, id)).forEach((u) => keep.add(u));
      weekHave.n++;
    }
    for (const k of await c.keys()) if (!keep.has(k.url.slice(location.origin.length))) await c.delete(k);
    weekDone = now;
    weekKeepSoon(); // the plan may have changed meanwhile
  } catch (e) {
    // cut off, or no room: the next screen drawn, or being online again, goes on from here
  } finally {
    weekBusy = false;
  }
}
async function weekGet(url, how) {
  const r = await fetch(url, how);
  if (!r.ok) throw new Error(url + " " + r.status);
  return r;
}
// what the app itself needs to open: asked for through the service worker, which keeps it. On a first visit the app was loaded
// before the service worker was there
async function weekShell(more = []) {
  await navigator.serviceWorker.ready;
  for (const u of [
    `/data.json?v=${window.DK_DATAV}`,
    `/app.js?v=${window.DK_APPV}`,
    ...partsOfFamily().map(partUrl),
    ...performance.getEntriesByType("resource").flatMap((r) => (r.name.includes("/media/fonts/") ? [r.name] : [])),
    ...more,
  ])
    if (!(await caches.match(u))) await (await weekGet(u)).blob();
}
// one lesson: its pictures first and its own file last, so a lesson counts as here only when all of it is. Returns its files
async function weekUnit(c, id) {
  const file = weekFile(id),
    old = await c.match(file),
    r = old || (await weekGet(file)),
    text = await r.clone().text(),
    index = weekPack(id, "json"),
    bin = weekPack(id, "bin"),
    cards = [...new Set(text.match(/media\/(?:cards|models)\/[^"\\ )?]+/g))].map((u) => "/" + u);
  // the list of its pictures is small, so it is looked at each time: when it has changed, so have the pictures
  const list = await weekGet(index, { cache: "no-cache" }),
    was = await c.match(index);
  if (!was || !(await c.match(bin)) || (await was.text()) !== (await list.clone().text())) {
    await c.put(bin, await weekGet(bin));
    await c.put(index, list);
  }
  for (const u of cards) if (!old || !(await c.match(u))) await c.put(u, await weekGet(u));
  if (JSON.parse(text).sims?.length) await weekShell([THREE_SRC, window.DK_SCENES]);
  if (!old) await c.put(file, r);
  return [file, index, bin, ...cards];
}
// Profile → App settings
const weekSay = () =>
  !weekHave.of
    ? "The coming week's lessons are kept on this device, so they open without internet."
    : `${weekHave.n} of ${weekHave.of} ${weekHave.of === 1 ? "lesson" : "lessons"} for the coming week ${weekHave.n === 1 ? "is" : "are"} on this device, with the pictures. They open without internet. Videos and IAm still need it.`;
// back online: the account opens again if it could not be reached, and the week goes on
function backOnline() {
  if (ACC && DBR && !store && !opening && S?.setup && !VISIT) openAccount(ACC);
  weekKeepSoon();
}
