// Every full page opens as a page (not a popup) and the Back button returns from it. Phone, tablet, desktop.
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch(),
    bad = [];
  for (const w of [390, 820, 1400]) {
    const p = await (await b.newContext({ viewport: { width: w, height: 844 } })).newPage();
    const errs = [];
    p.on("pageerror", (e) => errs.push(String(e).slice(0, 100)));
    await p.goto(URL);
    await p.waitForTimeout(500);
    await p.fill("#lgPhone", "81234 56789");
    await p.fill("#lgName", "S");
    await p.click('[data-act="login"]');
    await p.waitForTimeout(500);
    await p.fill("#obName", "Liri");
    await p.click('[data-age="8"]');
    await p.evaluate(() => document.querySelector("[data-ob=next]").click());
    await p.waitForTimeout(3500);
    const res = await p.evaluate(async () => {
      S.guide = { on: false };
      const w = (ms) => new Promise((r) => setTimeout(r, ms)),
        out = [],
        extra = {
          paper: { p: rsAll()[0]?.id },
          lens: { k: lensAll()[0]?.k, m: 0 },
          refresh: { date: today },
          uwprep: { d: 0 },
          qgame: { u: Object.keys(DATA.units)[0], g: DATA.units[Object.keys(DATA.units)[0]].games?.[0]?.id },
        };
      for (const mode of PAGE_MODES) {
        const errs = [];
        const h = (e) => errs.push(e.message);
        window.addEventListener("error", h);
        try {
          ui.sheet = null;
          tab = "today";
          render();
          await w(80);
          openSheet({ mode, ...(extra[mode] || {}) });
          await w(250);
          const popup = document.getElementById("sheet")?.open;
          const page = isPage();
          const back = !document.getElementById("backTop")?.hidden;
          goBack();
          await w(400);
          const closed = !ui.sheet || ui.sheet.mode !== mode;
          if (popup || !page || !back || !closed)
            out.push(`${mode}: popup=${popup} page=${page} backShown=${back} backWorked=${closed}`);
        } catch (e) {
          out.push(`${mode}: needs data (${String(e.message).slice(0, 50)})`);
        }
        window.removeEventListener("error", h);
      }
      return out;
    });
    res.forEach((r) => bad.push(`[${w}] ${r}`));
    errs.length && bad.push(`[${w}] errors: ${errs.join(" | ")}`);
    await p.context().close();
  }
  console.log(bad.length ? bad.join("\n") : "every page opens as a page and Back works");
  await b.close();
})();
