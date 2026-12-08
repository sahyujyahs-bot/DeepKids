/* "Also try": good pages on other websites, picked by hand (app/content/web_picks.json) and matched to a unit, to the
   child's interests and to what the day holds. They open in their own tab; a family sees each one once. */
const wbAll = () => DATA.web || [];
const wbSt = () => (S.wb = S.wb || { seen: {}, no: [] });
const wbLine = (id) => id.replace(/\.L\d+$/, "");
// the units on today's plan, for any track
function wbTodayIds() {
  if (S.unschool) return uwDay(dayNo).map((p) => p.id);
  return dayPlan(today)
    .filter((i) => i.kind === "lesson" && !i.done && i.u)
    .flatMap((i) => (i.u.c?.unit ? [i.u.c.unit] : (i.u.c?.units || []).map((x) => x.id)));
}
// units' own picks: the same lesson line first, then the same topic
const wbForUnit = (id) => {
  const L = wbAll().filter((p) => !wbSt().no.includes(p.id));
  return [
    ...L.filter((p) => p.topics.includes(wbLine(id))),
    ...L.filter((p) => !p.topics.includes(wbLine(id)) && p.topics.some((t) => t.split(".")[1] === id.split(".")[1])),
  ];
};
// today's pick: what is nearest the interests, or the lessons of the day, or both; one stays on screen all day
function wbToday() {
  const st = wbSt(),
    lines = wbTodayIds().map(wbLine),
    score = (p) => ixPaperScore(p) + 4 * p.topics.filter((t) => lines.includes(t)).length;
  return (
    wbAll()
      .filter((p) => !st.no.includes(p.id) && (!st.seen[p.id] || st.seen[p.id] === today) && score(p) > 0)
      .sort((a, b) => score(b) - score(a))[0] || null
  );
}
const wbCard = () => {
  const p = wbToday();
  return p
    ? `<div class="uw wbcard k-event"><button class="plain wbopen" data-act="webgo" data-w="${esc(p.id)}"><span class="eyebrow">From around the web · ${esc(p.site)}</span><b>${esc(p.title)}</b><span class="sm">${esc(p.blurb)}</span><span class="xs muted">Opens ${esc(p.site)} in its own tab. Best with a grown-up.</span></button><button class="link xs uwno" data-act="webno" data-w="${esc(p.id)}">Not for me</button></div>`
    : "";
};
// at the end of a unit
function fxAlso(u) {
  const L = wbForUnit(u.id).slice(0, 3);
  return L.length
    ? `<section class="fxgroup"><h2>Also try</h2><div class="col">${L.map((p) => `<a class="menurow" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer"><span><b>${esc(p.title)}</b><br><span class="xs muted">${esc(p.site)} · opens in its own tab</span></span></a>`).join("")}</div></section>`
    : "";
}
Object.assign(ACT, {
  webgo(b) {
    const p = wbAll().find((x) => x.id === b.dataset.w);
    if (!p) return;
    wbSt().seen[p.id] = today;
    save();
    sfx("ok");
    window.open(p.url, "_blank", "noopener");
  },
  webno(b) {
    wbSt().no.push(b.dataset.w);
    sfx("flip");
    toast("Okay, we won't suggest that one again");
    commit();
  },
});
