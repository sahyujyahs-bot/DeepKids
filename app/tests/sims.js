/* The 3D scenes (app/src/js/12-sim-engine.js, 12-sims-*.js): every scene listed in a unit opens from its card, draws
   something on the canvas, moves when a slider moves, and throws no error. On a phone, 360 px wide. */
const { chromium } = require("playwright");
const fs = require("fs"),
  path = require("path");
// every topic that lists scenes (content/sims/map*.json); ONLY=a,b limits the check to those scene ids
const MAP = {},
  ONLY = process.env.ONLY && process.env.ONLY.split(",");
for (const f of fs.readdirSync(path.join(__dirname, "../content/sims")).filter((f) => /^map.*\.json$/.test(f)))
  for (const [t, l] of Object.entries(JSON.parse(fs.readFileSync(path.join(__dirname, "../content/sims", f)))))
    if (!ONLY || l.some((m) => ONLY.includes(m.id))) MAP[t] = (MAP[t] || []).concat(l);
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const SHOTS = process.env.SHOTS; // a folder: also save a picture of each scene
(async () => {
  const b = await chromium.launch({
      args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"],
    }),
    p = await (await b.newContext({ viewport: { width: 360, height: 740 }, deviceScaleFactor: 1 })).newPage(),
    errs = [],
    t = [],
    check = (name, ok) => t.push((ok ? "ok   " : "FAIL ") + name);
  p.on("pageerror", (e) => errs.push(e.message));
  p.on("console", (m) => m.type() === "error" && errs.push(m.text()));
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

  // every unit that lists scenes, and every scene it lists
  const units = await p.evaluate(
    (topics) => topics.map((t) => Object.keys(DATA.units).find((i) => i.replace(/\.L\d$/, "") === t)).filter(Boolean),
    Object.keys(MAP),
  );
  check("every topic with scenes has a unit", units.length === Object.keys(MAP).length);
  const done = new Set();
  for (const id of units) {
    await p.evaluate((id) => fxOpen(id, true, null, "sims"), id);
    await p.waitForTimeout(500);
    const ids = await p.evaluate(() => [...document.querySelectorAll("#fxDlg .fxsim")].map((e) => e.dataset.sim));
    for (const sim of ids) {
      if (done.has(sim) || (ONLY && !ONLY.includes(sim))) continue;
      done.add(sim);
      const card = p.locator(`#fxDlg .fxsim[data-sim="${sim}"]`);
      await card.scrollIntoViewIfNeeded();
      await card.locator('[data-fx="sim"]').click();
      await p.waitForSelector(`#fxDlg .fxsim[data-sim="${sim}"] .simcv`, { timeout: 8000 }).catch(() => {});
      await p.waitForTimeout(800);
      const draw = () =>
        p.evaluate((sim) => {
          const cv = document.querySelector(`#fxDlg .fxsim[data-sim="${sim}"] .simcv`);
          if (!cv || !cv.width) return null;
          const c = document.createElement("canvas");
          c.width = cv.width;
          c.height = cv.height;
          const x = c.getContext("2d");
          x.drawImage(cv, 0, 0);
          const d = x.getImageData(0, 0, c.width, c.height).data;
          let h = 0,
            lit = 0;
          for (let i = 0; i < d.length; i += 4) {
            h = (h * 31 + d[i] + d[i + 1] * 3 + d[i + 2] * 7) >>> 0;
            if (d[i + 3] > 0) lit++;
          }
          return { hash: h, lit, w: cv.width, h: cv.height };
        }, sim);
      const a = await draw();
      check(`${sim}: draws something`, !!a && a.lit > 2000);
      const sl = card.locator('input[type="range"]');
      const n = await sl.count();
      check(`${sim}: has controls`, n > 0);
      for (let i = 0; i < n; i++) {
        const before = await draw();
        await sl.nth(i).evaluate((e) => {
          e.value = (+e.value - +e.min) / (+e.max - +e.min) > 0.5 ? e.min : e.max; // the far end from where it is
          e.dispatchEvent(new Event("input", { bubbles: true }));
        });
        await p.waitForTimeout(250);
        const after = await draw();
        check(`${sim}: slider ${i + 1} changes the picture`, !!after && after.hash !== before.hash);
      }
      check(`${sim}: says what it shows`, ((await card.locator(".simsay").textContent()) || "").length > 10);
      const wide = await card.evaluate((e) => e.getBoundingClientRect().right <= 361);
      check(`${sim}: fits the screen`, wide);
      if (SHOTS) await card.locator(".sim3d").screenshot({ path: `${SHOTS}/${sim}.png` });
      await card.locator('[data-fx="simreset"]').click();
      await p.waitForTimeout(300);
      const r = await draw();
      check(`${sim}: starts again`, !!r && r.lit > 2000);
    }
  }
  check("no errors in the page", errs.length === 0);
  console.log(t.join("\n"));
  if (errs.length) console.log(errs.slice(0, 5).join("\n"));
  await b.close();
  process.exit(t.some((x) => x.startsWith("FAIL")) ? 1 : 0);
})();
