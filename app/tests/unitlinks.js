/* Under a unit: "Before this", "Going further" and "Connects to" list the curriculum's own links (prerequisites, go deeper, go wider) to units that exist, each unit once. */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [];
  await p.addInitScript(() => {
    const T = new Date("2026-10-26T10:00:00+05:30").getTime(),
      D = Date;
    globalThis.Date = class extends D {
      constructor(...a) {
        super(...(a.length ? a : [T]));
      }
      static now() {
        return T;
      }
    };
  });
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) {
    await p.evaluate(() => {
      for (let i = 0; i < 12; i++) {
        const c = [...document.querySelectorAll('[data-oblvl$=":3"]')].find(
          (x) => x.getAttribute("aria-pressed") !== "true",
        );
        if (!c) break;
        c.click();
      }
    });
    const n = await p.$('[data-ob="next"]');
    if (!n) break;
    await n.click();
    await p.waitForTimeout(150);
  }
  await p.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
  }); // walkthrough off: guide.js tests it

  const t = [],
    check = (name, ok) => t.push((ok ? "ok   " : "FAIL ") + name);
  const id = await p.evaluate(() =>
    Object.keys(DATA.units).find((i) => DATA.units[i].links?.wide?.length && DATA.units[i].links?.pre?.length),
  );
  await p.evaluate((id) => fxOpen(id), id);
  await p.waitForTimeout(500);
  const r = await p.evaluate((id) => {
    const L = DATA.units[id].links,
      g = (h) =>
        [...document.querySelectorAll("#fxDlg .fxgroup")].find((x) => x.querySelector("h2")?.textContent === h),
      has = (h, ids) =>
        !!g(h) &&
        ids.every(
          (x) =>
            g(h).querySelector(`[data-u="${x}"]`) ||
            [...document.querySelectorAll("#fxDlg .fxgroup")].some((y) => y.querySelector(`[data-u="${x}"]`)),
        );
    return {
      pre: has("Before this", L.pre),
      wide: has("Connects to", L.wide),
      all: [...document.querySelectorAll("#fxDlg .fxgroup .menurow")].map((b) => b.dataset.u),
    };
  }, id);
  check(`the unit's prerequisites are shown under it (${id})`, r.pre);
  check("what it connects to is shown", r.wide);
  check("no unit is listed twice", new Set(r.all).size === r.all.length);
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `unitlinks: ${bad} problem(s)` : "unitlinks: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
