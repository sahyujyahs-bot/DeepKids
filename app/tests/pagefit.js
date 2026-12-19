/* Every main screen, and everything each of its buttons opens (sheets, dialogs), at one phone or desktop width:
   nothing may be wider than the screen, except a row that is meant to scroll sideways.
   W=320 node app/tests/pagefit.js <url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const W = +process.env.W || 360;
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: W, height: 800 } })).newPage(),
    errs = [];
  p.on("dialog", (d) => d.dismiss());
  p.on("pageerror", (e) => errs.push(e.message));
  await p.addInitScript(() => {
    window.open = () => null;
  });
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
  });
  const snap = await p.evaluate(() => JSON.stringify(S));
  const screens = await p.evaluate(() => {
    const o = [["today", null]];
    for (const [k, v] of Object.entries(SEGS)) for (const s of v) o.push([k, s[0]]);
    for (const l of LIBT) o.push(["library", l[0]]);
    o.push(["stream", null]);
    return o.filter((x, i, a) => a.findIndex((y) => y[0] === x[0] && y[1] === x[1]) === i);
  });
  const go = async ([t, sg]) => {
    await p.evaluate(
      ([t, sg, snap]) => {
        Object.assign(S, JSON.parse(snap));
        if (sheet.open) sheet.close();
        document.getElementById("fxDlg")?.close?.();
        document.getElementById("fxChat")?.close?.();
        ui.seg = ui.seg || {};
        tab = t;
        if (sg && SEGS[t]) ui.seg[t] = sg;
        if (t === "library") ui.lt = sg;
        render();
        scrollTo(0, 0);
      },
      [t, sg, snap],
    );
    await p.waitForTimeout(200);
  };
  // what is wider than the screen right now (rows meant to scroll sideways are allowed to run on)
  const wide = () =>
    p.evaluate((W) => {
      const inRow = (e) => {
        for (let x = e.parentElement; x; x = x.parentElement)
          if (/auto|scroll|hidden/.test(getComputedStyle(x).overflowX) && x.scrollWidth > x.clientWidth) return true;
        return false;
      };
      const out = [];
      if (document.documentElement.scrollWidth > W) out.push("page " + document.documentElement.scrollWidth);
      for (const d of document.querySelectorAll("dialog[open]"))
        for (const s of [d, ...d.querySelectorAll(".fxpage,.sheetbody,#sheetBody")])
          if (s.scrollWidth > s.clientWidth + 1) out.push((d.id || d.className) + " scrolls sideways");
      for (const e of document.body.querySelectorAll("*")) {
        const r = e.getBoundingClientRect();
        if (r.width && r.right > W + 1 && getComputedStyle(e).visibility !== "hidden" && !inRow(e)) {
          out.push(e.tagName.toLowerCase() + "." + String(e.className).split(" ")[0] + " r" + Math.round(r.right));
          if (out.length > 4) break;
        }
      }
      return out;
    }, W);
  const bad = [];
  let looked = 0;
  for (const sc of screens) {
    await go(sc);
    const name = sc.join("/");
    let w = await wide();
    looked++;
    if (w.length) bad.push(`${name}: ${w.join(", ")}`);
    const keys = await p.evaluate(() => {
      const seen = new Set();
      return [...document.getElementById("main").querySelectorAll("button,[data-act]")]
        .filter((e) => e.getBoundingClientRect().width && !e.disabled)
        .map(
          (e) =>
            (e.dataset.act || e.tagName) +
            "|" +
            (e.innerText || e.getAttribute("aria-label") || "").trim().slice(0, 30),
        )
        .filter((k) => !seen.has(k) && seen.add(k))
        .slice(0, 60);
    });
    for (const k of keys) {
      await go(sc);
      await p.evaluate((k) => {
        const e = [...document.getElementById("main").querySelectorAll("button,[data-act]")].find(
          (e) =>
            (e.dataset.act || e.tagName) +
              "|" +
              (e.innerText || e.getAttribute("aria-label") || "").trim().slice(0, 30) ===
            k,
        );
        if (e && !(e.tagName === "A" && e.target === "_blank")) e.click();
      }, k);
      await p.waitForTimeout(150);
      w = await wide();
      looked++;
      if (w.length) bad.push(`${name} → ${k}: ${w.join(", ")}`);
    }
  }
  console.log(`${W}px: looked at ${looked} screens and sheets, ${bad.length} too wide`);
  bad.slice(0, 40).forEach((x) => console.log("  " + x));
  if (errs.length) console.log("  page errors: " + errs.slice(0, 3).join(" | "));
  await b.close();
  process.exit(bad.length ? 1 : 0);
})();
