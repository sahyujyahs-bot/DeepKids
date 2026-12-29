/* Reminders: the bell at the top, and the list it opens. It gathers what is due now (a plan or appointment whose time
   has come), the to-dos still open, plans coming up in the week, and shopping not yet marked for tomorrow, this week and
   next week. The bell rings while the app is open when something is due, and wiggles now and then while to-dos wait. */
const remSeen = () => S.remSeen || (S.remSeen = {});
const remKey = (e) => e.id + "|" + today;
// one-off plans that are not classes or meals: outings, appointments, reminders
const remEvents = () =>
  evSorted().filter(
    (e) =>
      (e.kind === "outing" || e.kind === "other") &&
      e.rep !== "weekly" &&
      e.date &&
      e.date >= today &&
      e.date <= addDays(today, 7),
  );
const remDue = (e) => e.date === today && !!e.start && toMins(e.start) <= nowMin() && !remSeen()[remKey(e)];
// to-dos not done that are for today or earlier, or have no day at all
const remTodos = () => (S.todos || []).filter((t) => !t.done && (!t.date || t.date <= today));
const REMSHOP = ["tomorrow", "week", "next"];
const remShop = () => REMSHOP.map((r) => [r, shopItems(r).filter((g) => !g.got).length]).filter(([, n]) => n > 0);
// daily check-ins not yet done today (a plant growing, a multi-day part of a unit), and streams or lens moments that were
// started and not finished: a nudge to come back to them
const remCheckins = () =>
  [
    ...(S.exps || []).filter((e) => !e.closed && e.start <= today && !e.checks.includes(today)),
    ...ongoingNow(today).filter((e) => !(e.checks || []).includes(today)),
  ].slice(0, 6);
const remStarted = () => startedItems().filter((x) => x.stream);
const remCount = () =>
  teachDue().length +
  remEvents().filter(remDue).length +
  remTodos().length +
  remShop().length +
  remCheckins().length +
  remStarted().length;
// the bell: how many things wait, and a ring when one is due
function remBell() {
  const n = remCount();
  return `${icon("bell")}${n ? `<span class="remnum">${n}</span>` : ""}`;
}
function remDraw() {
  const b = document.getElementById("remBtn");
  if (b) b.innerHTML = readOnce(remBell);
}
// after a tap the new screen is shown first, and the bell counts again once it is on
let remTimer;
function remSoon() {
  const b = document.getElementById("remBtn");
  if (b && !b.firstChild) b.innerHTML = icon("bell");
  requestAnimationFrame(() => {
    clearTimeout(remTimer);
    remTimer = setTimeout(remDraw, 400);
  });
}
// every half minute: ring for a plan that has just come due, and wiggle every few minutes while to-dos wait
let remWiggle = 0;
function remTick() {
  const b = document.getElementById("remBtn");
  if (!b || b.hidden || !S?.setup) return;
  remDraw();
  const fresh = remEvents()
    .filter(remDue)
    .filter((e) => !ui.remRang?.[remKey(e)]);
  if (fresh.length) {
    ui.remRang = { ...(ui.remRang || {}), ...Object.fromEntries(fresh.map((e) => [remKey(e), 1])) };
    sfx("ring");
    toast(`Reminder: ${fresh[0].title}`);
  }
  if (fresh.length || (remTodos().length && ++remWiggle % 8 === 0)) {
    b.classList.remove("ring");
    void b.offsetWidth;
    b.classList.add("ring");
  }
}
// the sheet: what is due, then the to-dos, the week's plans and the shopping to mark
function remView() {
  setSheetTitle("Reminders");
  const E = remEvents(),
    due = E.filter(remDue),
    soon = E.filter((e) => !remDue(e) && !remSeen()[remKey(e)]),
    T = remTodos(),
    P = remShop(),
    CK = remCheckins(),
    ST = remStarted(),
    LT = teachDue(),
    // one closed row for each kind, with how many are in it, so all of them are seen without scrolling
    block = (id, title, L, html) => (L.length ? fold("rem-" + id, title, L.length, html) : ""),
    h = [
      block("heard", "Lessons taught, to hear", LT, LT.map(teachAsk).join("")),
      block(
        "now",
        "Now",
        due,
        due
          .map((e) => `${evRow(e)}<button class="btn sm self-start" data-act="remok" data-id="${e.id}">Got it</button>`)
          .join(""),
      ),
      block(
        "check",
        "Check in today",
        CK,
        CK.map(
          (e) =>
            `<div class="trow"><span class="tic">🌱</span><div style="min-width:0;flex:1"><b>${esc(e.name || e.title)}</b><br><span class="xs muted">Look at it and note what changed</span></div><button class="btn sm" data-act="gotab" data-tab="today">Open Today</button></div>`,
        ).join(""),
      ),
      block("going", "Pick up where you left off", ST, ST.map(startedRow).join("")),
      block("todo", "To-dos", T, T.map(tdRow).join("")),
      block(
        "shop",
        "Shopping to mark",
        P,
        P.map(
          ([r, n]) =>
            `<button class="menurow" data-act="gotab" data-tab="week" data-seg="shop" data-shopr="${r}"><span class="heading">🛒</span><span><b>${esc(SHOPR[r][0])}: ${n} to buy or gather</b><br><span class="xs muted">Tick what you have got</span></span>${icon("next")}</button>`,
        ).join(""),
      ),
      block("soon", "Coming up this week", soon, soon.map(evRow).join("")),
    ].join("");
  return h
    ? `<div class="remlist">${h}</div>`
    : `<p class="note">Nothing to remind you of. Plans, to-dos and shopping you add show up here.</p>`;
}
// the bell opens the list, with every row closed
function openReminders() {
  for (const k in ui.folds) if (k.startsWith("rem-")) delete ui.folds[k];
  openSheet({ mode: "reminders" });
}
Object.assign(ACT, {
  remok(b) {
    remSeen()[remKey({ id: b.dataset.id })] = 1;
    sfx("ok");
    commit();
  },
});
