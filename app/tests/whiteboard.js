// "Draw it out" on the Speed unit: the button is on the explanation that works a speed sum, the board draws step by
// step while the (pretend) voice speaks, Back/Pause/Again work, and the board closes cleanly.
//   node app/tests/whiteboard.js http://127.0.0.1:8765/app.html [screenshot-folder]
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html",
  SHOTS = process.argv[3];
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [],
    out = [],
    check = (name, ok, extra) => out.push({ name, ok: !!ok, extra });
  p.on("pageerror", (e) => errs.push(e.message));
  // a voice that finishes each line quickly, and records what it was asked to say
  await p.addInitScript(() => {
    window.__said = [];
    const s = window.speechSynthesis;
    s.speak = (u) => {
      window.__said.push(u.text);
      setTimeout(() => u.onend && u.onend(), 40);
    };
    s.getVoices = () => [];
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
  await p.evaluate(() => fxOpen("sci.motion.speed.L4"));
  await p.waitForTimeout(800);
  const card = await p.evaluate(() => {
    const i = FXU.explanations.findIndex((x) => wbHas(x)),
      c = FXALL.find((c) => c.key === "expl." + i),
      s = FXALL.sections.findIndex((x) => x.id === c?.sec),
      ci = FXALL.filter((x) => x.sec === c?.sec).findIndex((x) => x.key === c?.key);
    if (c) fxGo(s, ci);
    return { i, s, ci, n: FXU.explanations.filter((x) => wbHas(x)).length };
  });
  check("the Speed unit has one explanation the board can draw", card.i >= 0 && card.n === 1, JSON.stringify(card));
  await p.waitForTimeout(400);
  check("its card has the Draw it out button", !!(await p.$('#fxDlg [data-fx="wb"]')));
  await p.click('#fxDlg [data-fx="wb"]');
  const html = await p.evaluate(() => document.getElementById("wbDlg").open);
  check("the board opens", html);
  await p.waitForTimeout(900);
  if (SHOTS) await p.screenshot({ path: SHOTS + "/wb-mid.png" });
  await p.waitForFunction(() => WB.over, null, { timeout: 30000 });
  const end = await p.evaluate(() => ({
    said: window.__said,
    steps: WB.steps.length,
    text: [...document.querySelectorAll("#wbDlg .wbboard svg text")].map((t) => t.textContent),
    inks: document.querySelectorAll("#wbDlg .wbboard svg .wbink").length,
  }));
  check(
    "every step was said aloud, in order",
    end.said.length === end.steps && end.said[0].startsWith("Speed is"),
    JSON.stringify(end.said),
  );
  check("the last board shows the question", end.text.includes("?"), JSON.stringify(end.text));
  check("the whole sum was worked on the way (4 steps drawn after the idea)", end.steps === 5, end.steps);
  if (SHOTS) await p.screenshot({ path: SHOTS + "/wb-end.png" });
  const line = await p.evaluate(() => {
    wbShow(3, false);
    return document.querySelectorAll("#wbDlg .wbboard svg .wbink").length;
  });
  if (SHOTS) await p.screenshot({ path: SHOTS + "/wb-sum.png" });
  check("the sum step shows the arrow and its two ends, with the working and the answer", line === 4, line);
  await p.evaluate(() => wbShow(4, false));
  await p.click('#wbDlg [data-wb="back"]');
  await p.waitForTimeout(300);
  await p.click('#wbDlg [data-wb="play"]');
  const paused = await p.evaluate(() => ({
    playing: WB.playing,
    i: WB.i,
    btn: document.querySelector('#wbDlg [data-wb="play"]').textContent,
  }));
  check(
    "Back goes to the step before, Pause stops there",
    !paused.playing && paused.i === 3 && /Play/.test(paused.btn),
    JSON.stringify(paused),
  );
  const sum = await p.evaluate(() => {
    wbClose();
    return { open: document.getElementById("wbDlg").open, wb: WB };
  });
  check("closing puts the board away", !sum.open && sum.wb === null);
  check("no page errors", !errs.length, errs.join(" | "));
  let bad = 0;
  for (const x of out) {
    if (!x.ok) bad++;
    console.log((x.ok ? "ok   " : "FAIL ") + x.name + (x.ok ? "" : " (" + x.extra + ")"));
  }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
