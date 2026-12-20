/* Prep and shopping also gather what a started stream build and the coming project need, today and tomorrow. */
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
  const r = await p.evaluate(() => {
    const B = strmItems()[0];
    beganSt()["make:" + B.id] = today;
    _sess = null;
    ui.shopr = "tomorrow";
    const shop = shopItems("tomorrow").map((g) => g.name.toLowerCase()),
      prep = learnItems().map((i) => i.task),
      sheet = (() => {
        ui.sheet = null;
        return learnView();
      })();
    return {
      need: B.need.toLowerCase(),
      name: B.name,
      shopHas: shop.some((n) => n.includes(shopName(B.need).toLowerCase())),
      prepHas: prep.some((x) => x.includes(B.need)),
      sheetHas: sheet.includes(B.name),
    };
  });
  check("a started stream build's things are on the shopping list (" + r.need + ")", r.shopHas);
  check("and on today's parent prep", r.prepHas);
  check("and the parent prep page names it", r.sheetHas);
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `sideprep: ${bad} problem(s)` : "sideprep: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
