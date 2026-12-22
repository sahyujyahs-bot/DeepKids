// The app answers a tap: a tick folds its row in place, a picture grows into its unit, a wrong answer gets a clue and one more
// try, confetti is kept for a finished lesson or unit, the picture on Today follows the hour and the season, and all of it is
// still when motion is off. Usage: node alive.js <app url>
const { chromium } = require("playwright");
const url = process.argv[2];
let fails = 0;
const say = (ok, what, more) => {
  if (!ok) fails++;
  console.log(`${ok ? "✓" : "✗ FAIL"} ${what}${ok || more === undefined ? "" : " " + JSON.stringify(more)}`);
};
const UNIT = "sci.what-is-life.signs-of-life.L3";
(async () => {
  const b = await chromium.launch(),
    errs = [];
  const page = async (when, still) => {
    const p = await (
      await b.newContext({ viewport: { width: 400, height: 860 }, reducedMotion: still ? "reduce" : "no-preference" })
    ).newPage();
    p.on("pageerror", (e) => errs.push(e.message.slice(0, 160)));
    await p.clock.install({ time: new Date(when) });
    await p.goto(url);
    await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
    await p.evaluate(() => {
      S = {
        ...fresh(),
        setup: true,
        plus: true,
        child: "Anu",
        age: 8,
        board: "combined",
        mode: "booksplus",
        unschool: false,
        subjects: ["sci"],
        picked: { sci: 1 },
        levels: { sci: 3 },
        start: today,
        guide: { on: false },
      };
      ob = null;
      ACC = "x";
      tab = "today";
      window.cheers = 0;
      confetti = () => window.cheers++;
      render();
    });
    return p;
  };
  // the sky
  const skies = {};
  for (const [w, n] of [
    ["2026-04-10T06:30:00", "dawn vasant"],
    ["2026-07-08T11:00:00", "day varsha"],
    ["2026-05-14T16:40:00", "gold grishma"],
    ["2026-11-20T18:20:00", "dusk hemant"],
    ["2026-01-12T20:30:00", "night shishir"],
    ["2026-09-12T10:30:00", "day sharad"],
  ]) {
    const p = await page(w),
      got = await p.evaluate(() =>
        [document.querySelector(".thero"), document.querySelector(".season")].map((e) => e.classList[1]).join(" "),
      );
    if (got !== n) skies[n] = got;
    await p.context().close();
  }
  say(!Object.keys(skies).length, "Today's picture follows the hour and the season", skies);
  // a tick
  const p = await page("2026-07-08T09:40:00");
  const tick = await p.evaluate(() => {
    const row = [...document.querySelectorAll(".tr:not(.done)")].find((r) => /Warm-up/.test(r.textContent)),
      was = row.offsetHeight;
    row.querySelector(".ck").click();
    const run = row.getAnimations().length;
    row.getAnimations().forEach((a) => a.finish());
    return {
      same: row.isConnected && row.classList.contains("done"),
      run,
      shorter: row.offsetHeight < was,
      sparks: document.querySelectorAll(".sparks i").length,
      cheers: window.cheers,
    };
  });
  say(tick.same && tick.run && tick.shorter, "a ticked row stays, and folds smoothly to one line", tick);
  say(tick.sparks && !tick.cheers, "a small thing done gives sparks, not confetti", tick);
  // the picture grows into the unit
  await p.evaluate((id) => {
    const i = document.createElement("img");
    i.src = "media/ui/greet-day.jpg";
    i.id = "tapme";
    i.style.cssText = "position:fixed;left:20px;top:300px;width:80px;height:80px;z-index:9";
    i.onclick = () => fxOpen(id);
    document.body.append(i);
  }, UNIT);
  await p.waitForFunction(() => document.getElementById("tapme").complete);
  await p.click("#tapme");
  const grew = await p.waitForSelector("#fxDlg .growpic", { state: "attached", timeout: 8000 }).then(
    () => true,
    () => false,
  );
  await p.clock.runFor(1200);
  await p.waitForFunction(() => !document.querySelector(".growpic"), null, { timeout: 5000 }).catch(() => {});
  say(grew && !(await p.$(".growpic")), "a tapped picture grows into the unit's own and is taken away", grew);
  // a wrong answer
  const quiz = await p.evaluate(() => {
    const u = FXU,
      i = FXALL.sections.findIndex((s) => s.kind === "quiz");
    fxGo(i, 0);
    const out = { leaks: 0 };
    const all = [...document.querySelectorAll("#fxDlg .fxq")].filter((q) => q.querySelectorAll(".fxopt").length > 2);
    const q = all[0],
      a = +q.dataset.a,
      opts = [...q.querySelectorAll(".fxopt")],
      wrong = opts.filter((x, j) => j !== a);
    wrong[0].click();
    out.clue = q.querySelector(".fxwhy").textContent;
    out.open = opts.filter((x) => !x.disabled).length === opts.length - 1;
    out.hidden = !q.querySelector(".ok");
    out.kept = fxSt().done[u.id]["q:" + q.dataset.key];
    opts[a].click();
    out.joy = opts[a].matches(".on.ok");
    out.still = fxSt().done[u.id]["q:" + q.dataset.key];
    all.slice(1).forEach((x) => {
      if (fxClue(u, x).toLowerCase().includes(x.querySelectorAll(".fxopt")[+x.dataset.a].textContent.toLowerCase()))
        out.leaks++;
    });
    return out;
  });
  say(/Try again/.test(quiz.clue) && quiz.open && quiz.hidden, "a wrong answer gets a clue and another try", quiz);
  say(quiz.joy && quiz.kept === -1 && quiz.still === -1, "the second try is cheered; the first is what is kept", quiz);
  say(!quiz.leaks, "a clue never gives the answer away", quiz.leaks);
  // finishing the unit
  const end = await p.evaluate(() => {
    const id = FXU.id,
      D = fxSt().done[id],
      parts = fxCoreOf(DATA.units[id].parts).map((x) => x[0]);
    window.cheers = 0;
    parts.slice(0, -1).forEach((x) => (D["man:" + x] = 1));
    fxStamp(id);
    const before = window.cheers;
    D["man:" + parts.at(-1)] = 1;
    fxStamp(id);
    fxStamp(id);
    return { before, after: window.cheers };
  });
  say(!end.before && end.after === 1, "confetti comes once, when the last part of the unit is done", end);
  // motion off
  const q = await page("2026-07-08T09:40:00", true);
  const calm = await q.evaluate(() => {
    const row = [...document.querySelectorAll(".tr:not(.done)")].find((r) => /Warm-up/.test(r.textContent));
    row.querySelector(".ck").click();
    return {
      done: row.classList.contains("done"),
      run: row.getAnimations().length,
      sparks: !!document.querySelector(".sparks"),
      falling: [...document.querySelectorAll(".season i")].some((e) =>
        e.getAnimations().some((a) => a.effect.getComputedTiming().iterations > 1),
      ),
    };
  });
  say(calm.done && !calm.run && !calm.sparks && !calm.falling, "with motion off nothing moves", calm);
  say(!errs.length, "no page errors", errs);
  await b.close();
  process.exit(fails ? 1 : 0);
})();
