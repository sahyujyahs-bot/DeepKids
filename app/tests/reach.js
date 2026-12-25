/* Every button can be reached: on each main screen, in everything its buttons open, and in set-up, each button is scrolled into
   view and must be the thing a finger would touch there (nothing lies over it), and no words run out of their card.
     W=1440 node app/tests/reach.js http://127.0.0.1:8765/app.html */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const W = +process.env.W || 400;
const H = W < 700 ? 800 : W < 1100 ? 1180 : 900;
const day = (n) => new Date(Date.now() + n * 864e5 + 198e5).toISOString().slice(0, 10);
const STATE = {
  setup: true,
  board: "ncert",
  boards: ["ncert"],
  child: "Lir",
  age: 8,
  subjects: ["sci", "math"],
  levels: { sci: 3, math: 3 },
  main: { sci: "deepkids", math: "ncert" },
  startDate: day(-9),
  guide: { on: false },
  days: { start: "09:30", lunch: "13:00" },
  events: [
    {
      id: "e1",
      title: "Swimming with a very long name for a class",
      kind: "class",
      who: "kid",
      rep: "weekly",
      days: [0, 1, 2, 3, 4, 5, 6],
      start: "16:00",
      end: "17:00",
    },
    { id: "e2", title: "Trip to the farm", kind: "outing", who: "both", date: day(2), start: "10:00", end: "13:00" },
  ],
  todos: [{ id: "t1", title: "Buy seeds", date: day(0) }],
  notes: [{ id: "n1", text: "Loves maps", date: day(-1), keep: true }],
  inv: [{ id: "i1", name: "Microscope", cat: "equipment", chapters: [], concepts: [] }],
};
// what is wrong with the buttons and words on show now, in the thing on top
const look = () => {
  const d = [...document.querySelectorAll("dialog[open]")].pop(),
    root = d || document.body,
    bad = [],
    parents = function* (e, c) {
      while ((e = e.parentElement) && e !== c) yield e;
    },
    say = (e) =>
      (e.innerText || e.getAttribute("aria-label") || e.className || "")
        .toString()
        .trim()
        .replace(/\s+/g, " ")
        .slice(0, 40);
  document.querySelectorAll(".toast").forEach((t) => t.remove());
  for (const e of root.querySelectorAll("button, a[href], input, select, textarea, summary")) {
    if (e.disabled || e.closest("[inert]") || !e.checkVisibility({ visibilityProperty: true, opacityProperty: true }))
      continue;
    if (!e.getClientRects().length || getComputedStyle(e).pointerEvents === "none") continue;
    if (e.type === "file" || e.closest(".sr, .skip")) continue;
    e.scrollIntoView({ block: "center", inline: "center", behavior: "instant" });
    const r = e.getClientRects()[0];
    if (r.width < 4 || r.height < 4) continue;
    const x = r.left + r.width / 2,
      y = r.top + r.height / 2,
      top = document.elementFromPoint(x, y);
    if (!top) bad.push(`off the screen: “${say(e)}”`);
    else if (!e.contains(top) && !top.contains(e) && top.closest("label")?.control !== e)
      bad.push(
        `covered: “${say(e)}” by ${top.tagName.toLowerCase()}.${String(top.className?.baseVal ?? top.className).slice(0, 30)} “${say(top).slice(0, 20)}”`,
      );
  }
  for (const c of root.querySelectorAll(".card, .obcard, .lvrow, .btn, .chip, .pill, .menurow")) {
    if (!c.checkVisibility() || getComputedStyle(c).overflowX !== "visible" || c.closest("svg")) continue;
    const box = c.getBoundingClientRect();
    if (box.width < 20) continue;
    for (const q of c.querySelectorAll(".pill, .chip, .btn, .substate")) {
      const o = q.getBoundingClientRect().right - box.right;
      if (o > 2 && q.checkVisibility() && ![...parents(q, c)].some((x) => getComputedStyle(x).overflowX !== "visible"))
        bad.push(`${Math.round(o)} px past its ${c.className.split(" ")[0]}: “${say(q)}”`);
    }
    const w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode()); ) {
      if (!n.data.trim() || !n.parentElement.checkVisibility()) continue;
      if (
        [n.parentElement, ...parents(n.parentElement, c)].some(
          (x) => x !== c && getComputedStyle(x).overflowX !== "visible",
        ) ||
        n.parentElement.closest(".sr")
      )
        continue;
      const g = document.createRange();
      g.selectNodeContents(n);
      const o = Math.max(...[...g.getClientRects()].map((r) => Math.max(r.right - box.right, box.left - r.left)));
      if (o > 2)
        bad.push(
          `words ${Math.round(o)} px out of their ${c.className.split(" ")[0]}: “${n.data.trim().slice(0, 40)}”`,
        );
    }
  }
  return bad;
};
(async () => {
  const b = await chromium.launch(),
    seen = new Map(),
    note = (where, L) => L.forEach((x) => seen.has(x) || seen.set(x, where));
  const open = async (S0) => {
    const p = await (await b.newContext({ viewport: { width: W, height: H }, reducedMotion: "reduce" })).newPage();
    p.on("dialog", (d) => d.dismiss());
    if (S0)
      await p.addInitScript((s) => {
        localStorage.setItem("dk-acct", "919876543210");
        localStorage.setItem("dk-state-919876543210", JSON.stringify(s));
      }, S0);
    await p.goto(URL);
    await p.waitForTimeout(700);
    return p;
  };
  // set-up, each step
  let p = await open(null);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(400);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  for (const t of ['[data-obtrack="board"]', '[data-way="unschool"]', '[data-way="deep"]']) {
    await p.click(t + ":visible");
    await p.waitForTimeout(150);
    note("set-up " + t, await p.evaluate(look));
  }
  await p.context().close();
  p = await open(STATE);
  if (!(await p.evaluate(() => S.setup && S.child === "Lir"))) throw new Error("the family did not open");
  const snap = await p.evaluate(() => JSON.stringify(S));
  const SCREENS = [
    ["today"],
    ["week", "days"],
    ["week", "cal"],
    ["week", "next"],
    ["week", "finish"],
    ["journey"],
    ["library", "topics"],
    ["library", "have"],
    ["library", "read"],
    ["stream"],
    ["unit"],
  ];
  const go = async ([t, sg]) => {
    await p.evaluate(
      async ([t, sg, snap]) => {
        S = JSON.parse(snap);
        document.querySelectorAll("dialog[open]").forEach((d) => d.close());
        ui.sheet = ui.pkeep = ui.psnap = null;
        ui.seg = {};
        tab = t === "unit" ? "library" : t;
        if (t === "week") ui.seg.week = sg;
        if (t === "library") ui.lt = sg;
        render();
        scrollTo(0, 0);
        if (t === "unit") await fxOpen("sci.forces.friction.L3");
      },
      [t, sg, snap],
    );
    await p.waitForTimeout(120);
  };
  const keys = () => {
    const root = document.getElementById("fxDlg")?.open
      ? document.getElementById("fxDlg")
      : document.getElementById("main");
    return [
      ...new Set(
        [...root.querySelectorAll("button[data-act], button[data-fx]")]
          .filter((e) => e.checkVisibility() && !e.disabled)
          .map((e) => e.dataset.act || e.dataset.fx),
      ),
    ];
  };
  for (const sc of SCREENS) {
    await go(sc);
    note(sc.join("/"), await p.evaluate(look));
    for (const k of await p.evaluate(keys)) {
      if (["close", "nav", "signout"].includes(k)) continue;
      await go(sc);
      await p.evaluate((k) => {
        const root = document.getElementById("fxDlg")?.open
          ? document.getElementById("fxDlg")
          : document.getElementById("main");
        [...root.querySelectorAll(`[data-act="${k}"], [data-fx="${k}"]`)].find((e) => e.checkVisibility())?.click();
      }, k);
      await p.waitForTimeout(150);
      note(`${sc.join("/")} > ${k}`, await p.evaluate(look).catch(() => []));
    }
  }
  seen.forEach((where, x) => console.log(`reach ${W} FAIL ${where}: ${x}`));
  if (!seen.size) console.log(`reach ${W} ok`);
  await b.close();
  process.exit(seen.size ? 1 : 0);
})();
