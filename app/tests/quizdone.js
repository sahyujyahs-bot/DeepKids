/* A finished quiz counts as a finished part, and the screen behind a closed unit shows what was just done: a refresher
   question answered right leaves the Plan → Refresher list at once. */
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

  const id = "sci.materials.magnetic-materials.L3",
    t = [],
    check = (name, ok) => t.push((ok ? "ok   " : "FAIL ") + name);
  await p.evaluate((id) => fxOpen(id), id);
  await p.waitForTimeout(800);
  // every question of the quiz answered (one wrong), without ever reading to its last card
  const q = await p.evaluate((id) => {
    const P = DATA.units[id].parts.find((x) => x[0] === "quiz");
    fxGo(
      FXALL.sections.findIndex((s) => s.kind === "quiz"),
      0,
    );
    for (let i = 0; i < P[4]; i++) fxMark(FXU, "quiz." + i, i > 0, "Q" + i);
    return { state: fxPS(id, P), unit: fxUnitSt("unit|" + id) };
  }, id);
  check("a quiz with every question answered is a finished part (" + q.state + ")", q.state === "done");
  // the one wrong answer is on the refresher list; the screen shows it, then answering it right clears the screen too
  const rf = async () => {
    await p.evaluate(() => {
      tab = "week";
      ui.seg = { week: "refresh" };
      render();
    });
    return p.evaluate(() => /Questions to try again/.test(document.getElementById("main").innerText));
  };
  await p.evaluate(() => fxClose());
  check("the refresher list shows the wrong answer", await rf());
  await p.evaluate((id) => fxPractise(id), id);
  await p.waitForTimeout(900);
  await p.evaluate(() => {
    const u = FXPU[document.querySelector('#fxDlg .fxc[data-key="rf"]').dataset.uid] || FXU;
    fxMark(u, "rf.x~" + fxSt().ref[u.id][0].k, true, "q");
    fxClose();
  });
  await p.waitForTimeout(300);
  check(
    "closing the refresher takes the answered question off the list on screen",
    !(await p.evaluate(() => /Questions to try again/.test(document.getElementById("main").innerText))),
  );
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `quizdone: ${bad} problem(s)` : "quizdone: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
