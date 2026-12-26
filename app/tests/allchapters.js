/* A school-board family that finishes chapters: one subject done says so and the rest goes on; all done offers DeepKids lessons,
   and starting them brings lessons, keeps what was done, and leaves the way back.   node allchapters.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 390, height: 800 } });
  let bad = 0;
  const say = (ok, m) => {
      if (!ok) bad++;
      console.log(`allchapters ${m}: ${ok ? "ok" : "FAIL"}`);
    },
    main = () => p.evaluate(() => document.getElementById("main").textContent),
    finish = (s) =>
      p.evaluate((s) => {
        for (let l = levelOf(s); l <= 5; l++)
          plannedAt(s, l).forEach((u) => (S.progress[u.k] = { status: "mastered" }));
        commit();
      }, s);
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (q) => q.abort(),
  );
  p.setDefaultTimeout(5000);
  await p.goto(URL);
  for (const board of ["ncert", "nios", "cambridge"]) {
    await p.evaluate((board) => {
      ACC = "t";
      S = {
        ...fresh(),
        child: "Anu",
        setup: true,
        board,
        subjects: ["math", "sci"],
        levels: { math: 4, sci: 4 },
        guide: { on: false },
        welcomed: 1,
      };
      tab = "today";
      commit();
    }, board);
    say(!(await main()).includes("finished every"), `${board}: nothing said before`);
    await finish("math");
    let t = await main();
    say(/finished every Maths chapter/.test(t) && /Science goes on/.test(t), `${board}: Maths done, Science goes on`);
    say(!(await p.$('.allch [data-act="trackset"]')), `${board}: no change of track offered while chapters are left`);
    await p.click('.allch [data-act="allchok"]').catch(() => {});
    say(!(await main()).includes("finished every"), `${board}: Got it puts it away`);
    await finish("sci");
    t = await main();
    say(/finished every chapter/.test(t), `${board}: every chapter done is said`);
    await p.click('.allch [data-act="trackset"]', { timeout: 2000 }).catch(() => {});
    const r = await p.evaluate(() => ({
      board: S.board,
      open: plannedUnits("sci").filter((u) => rank[statusOf(u.k)] < 2).length,
      kept: Object.keys(S.progress).length,
      back: (S.mains || []).length,
    }));
    say(r.board === "combined" && r.open > 5, `${board}: DeepKids lessons start (${r.open} waiting)`);
    say(r.kept > 10 && r.back > 0, `${board}: what was done is kept, with the way back`);
    say(!(await main()).includes("finished every"), `${board}: the message is gone`);
  }
  await b.close();
  if (bad) process.exitCode = 1;
})();
