/* Every question in every unit shows everything a child needs to answer it: the choices, the things to sort, order or label,
   the words to choose from. Checked on the cards themselves (the same cards the unit dialog shows). */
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

  const r = await p.evaluate(async () => {
    const ids = Object.keys(DATA.units),
      bad = {};
    let n = 0;
    const need = (it) => {
      const out = [];
      for (const k of ["opts", "options", "labels", "bank", "cats"])
        if (Array.isArray(it[k])) out.push(...it[k].filter((x) => typeof x === "string"));
      if (Array.isArray(it.items))
        out.push(...it.items.map((x) => (Array.isArray(x) ? x[0] : x)).filter((x) => typeof x === "string"));
      if (Array.isArray(it.pairs)) out.push(...it.pairs.flat().filter((x) => typeof x === "string"));
      return out;
    };
    const plain = (h) => {
      const d = document.createElement("div");
      d.innerHTML = h;
      return d.textContent.replace(/\s+/g, " ");
    };
    for (const id of ids) {
      const u = await fxLoad(id);
      [...(u.worksheets || []).map((w) => [w.id, w.items || []]), ["quiz", u.quiz || []]].forEach(([wid, items]) =>
        items.forEach((it, i) => {
          n++;
          const text = plain(fxItem(u, wid + "." + i, it, i, items.length));
          const missing = need(it).filter((x) => !text.includes(x));
          if (missing.length)
            (bad[it.t] = bad[it.t] || []).push(id + " " + wid + "." + i + ": " + missing[0].slice(0, 40));
        }),
      );
    }
    return { n, bad: Object.fromEntries(Object.entries(bad).map(([t, l]) => [t, [l.length, l.slice(0, 3)]])) };
  });
  console.log("questions checked:", r.n);
  console.log(Object.keys(r.bad).length ? "MISSING " + JSON.stringify(r.bad, null, 1) : "itemshow: all ok");
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
  process.exit(Object.keys(r.bad).length || errs.length ? 1 : 0);
})();
