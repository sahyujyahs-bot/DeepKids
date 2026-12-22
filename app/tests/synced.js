/* Whatever a child does, on either track, must be known everywhere: History, Tracking and the transcript show every activity,
   and an answer given in one place counts in every other. */
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const { chromium } = require("playwright");
const DO = {
  "a thing made": () => ACT.tried({ dataset: { k: "make:" + strmItems()[0].id } }),
  "a lens moment": () => ACT.tried({ dataset: { k: lensKey(lensAll()[0], lensAll()[0].moments[0]) } }),
  "a why question": () => ACT.why({ dataset: { n: "1" } }),
  "a trivia round": () => {
    const P = DATA.trivia[0];
    ACT.trivgo({ dataset: { k: P.k, l: Object.keys(P.levels)[0] } });
    while (ui.triv.i < ui.triv.qs.length) {
      ACT.trivans({ dataset: { c: "0" } });
      ACT.trivnext();
    }
  },
  "a journey session": () => ACT.jnyfinish({ dataset: { k: DATA.journeys[0].id, s: DATA.journeys[0].sessions[0].id } }),
  "a research paper": () => rsMarkRead(DATA.research[0].id),
  "a book": () => ACT.shelfmark({ dataset: { id: DATA.books[0].id, s: "read" } }),
  "a unit part": () => {
    const id = Object.keys(DATA.units).find((x) => x.startsWith("sci.") && x.endsWith("L3"));
    fxSt().done[id] = { ["man:" + DATA.units[id].parts[0][0]]: 1 };
    fxStamp(id);
  },
};
(async () => {
  const b = await chromium.launch();
  for (const board of ["combined", "ncert"]) {
    const p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
      say = (ok, name, got = "") => console.log(`synced ${board}, ${name}: ${ok ? "ok" : "FAIL " + got}`);
    p.on("pageerror", (e) => say(false, "page error", e.message.slice(0, 120)));
    await p.goto(URL);
    await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
    await p.evaluate((board) => {
      S = {
        ...fresh(),
        setup: true,
        board,
        boards: ["ncert"],
        child: "Liri",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        start: "2026-06-01",
      };
      ob = null;
      commit();
    }, board);
    const seen = () =>
      p.evaluate(() => {
        if (sheet.open) sheet.close();
        commit();
        return [doneItems().length, trackData()[today]?.did.length || 0, transcriptDoc().length];
      });
    let was = await seen();
    for (const [name, act] of Object.entries(DO)) {
      await p.evaluate(`(${act})()`);
      const now = await seen(),
        missed = ["History", "Tracking", "Transcript"].filter((_, i) => now[i] <= was[i]);
      say(!missed.length, name, "not in " + missed.join(", "));
      was = now;
    }
    // a unit's question got wrong is to go over again; got right in a quiz, it is not
    const [wrong, right] = await p.evaluate(async () => {
      const id = Object.keys(fxSt().done).find((x) => Object.keys(fxSt().done[x]).length),
        k = "unit|" + id,
        u = await fxLoad(id),
        it = u.quiz[0],
        not = () => masteryLists().not.some((x) => x.k === k) && fxSt().ref[id].length === 1;
      fxRecordAnswer(u, "quiz.0", false, it.p);
      const a = not();
      qRecord({ id: qid(k, it.p), k, q: it.p, a: "", fx: "quiz.0" }, 1);
      return [a, !masteryLists().not.some((x) => x.k === k) && !fxSt().ref[id].length];
    });
    say(wrong, "a unit's wrong answer counts everywhere");
    say(right, "got right in a quiz, it is cleared everywhere");
  }
  await b.close();
})();
