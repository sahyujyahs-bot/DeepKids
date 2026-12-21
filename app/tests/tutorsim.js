// IAm putting a unit's live 3D scene on his board, and the scene card sitting in the unit's Learn part.
// A stand-in answers for the AI.   node app/tests/tutorsim.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const ID = "sci.light.colour.L3";
(async () => {
  const b = await chromium.launch({
      args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"],
    }),
    p = await (await b.newContext({ viewport: { width: 360, height: 740 } })).newPage(),
    errs = [],
    out = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.evaluate(() => {
    Object.assign(S, { setup: true, child: "Liri", age: 8, board: "combined", subjects: ["sci"], levels: { sci: 3 } });
    S.guide = { on: false };
    S.tutorMute = true;
    S.aiPlan = "on";
    ob = null;
    render();
  });
  const ok = (name, v) => out.push(`${v ? "ok  " : "FAIL"} ${name}`);
  await p.evaluate((id) => fxOpen(id), ID);
  await p.waitForTimeout(1500);
  const parts = await p.evaluate(() => fxTabOrder(FXU, FXALL.sections, "main").map((i) => FXALL.sections[i].id));
  ok(
    "the scene card is in the unit, right after the core ideas",
    parts.indexOf("sims") === parts.indexOf("explanations") + 1,
  );
  ok("it is a main-flow part, Recommended", await p.evaluate(() => fxTierOf(FXU.id, "sims") === "rec"));
  const n = await p.evaluate(() => FXALL.findIndex((c) => c.key === "sims"));
  ok(
    "IAm is told about it by number",
    await p.evaluate((n) => tutCards(FXALL[n].sec).join(" ").includes(`[3D scene ${n}:`), n),
  );
  await p.evaluate(() => {
    window.REPLIES = [];
    SAMPLE = async () => ({
      text: "SHOW: " + window.SHOWN + "\nSAY: Turn it.\nWAIT: yes\nSUM: x\nLIKES: \nHARD: \nSTYLE: \nNOTES: ",
    });
  });
  await p.evaluate((n) => (window.SHOWN = n), n);
  await p.click('#fxDlg [data-fx="tutor"]');
  await p.waitForTimeout(400);
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(5000);
  ok(
    "the live scene is on IAm's board",
    await p.evaluate(() => !!document.querySelector("#fxTutor .tutboard .fxsim canvas")),
  );
  const chips = await p.locator('#fxTutor [data-fx="simpick"]').count();
  ok("a unit with several scenes has a chip for each", chips > 1);
  const first = await p.evaluate(() => document.querySelector("#fxTutor .fxsim").dataset.sim);
  await p.locator('#fxTutor [data-fx="simpick"]').nth(1).click();
  await p.waitForTimeout(2500);
  ok(
    "a chip switches the scene",
    (await p.evaluate(() => document.querySelector("#fxTutor .fxsim").dataset.sim)) !== first,
  );
  ok("the scene has its controls on the board", (await p.locator("#fxTutor .simctl").count()) > 0);
  const fits = await p.evaluate(() => {
    const r = document.querySelector("#fxTutor .tutboard").getBoundingClientRect();
    return r.width <= 360 && r.height > 0;
  });
  ok("the board fits a 360px phone", fits);
  await p.evaluate(() => {
    const h = document.querySelector("#fxTutor .fxsim"),
      stop = h.simStop;
    h.simStop = () => ((h.stopped = true), stop?.());
    window.HOST = h;
    document.getElementById("fxTutor").close();
  });
  await p.waitForTimeout(300);
  ok("closing the chat stops the scene", await p.evaluate(() => window.HOST.stopped === true));
  ok("no errors in the page", errs.length === 0);
  console.log(out.join("\n") + (errs.length ? "\n" + errs.join("\n") : ""));
  await b.close();
  if (out.some((l) => l.startsWith("FAIL"))) {
    console.log("tutorsim: FAILED");
    process.exit(1);
  }
  console.log("tutorsim: all ok");
})();
