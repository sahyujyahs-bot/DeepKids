/* An interest's school chapters belong to the family's board and class: changing either swaps them for the new one's, removing
   the interest takes them out, and what the family added or began themselves always stays.   node interestboard.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage();
  await p.route(
    (u) => u.hostname !== "127.0.0.1",
    (q) => q.abort(),
  );
  await p.goto(URL);
  const bad = await p.evaluate(() => {
    const out = [],
      say = (ok, m) => ok || out.push(m),
      ex = () => Object.values(S.extra || {}).flat(),
      brought = () => ex().filter((k) => !k.startsWith("unit|")),
      start = (board, lv) => {
        S = {
          ...fresh(),
          child: "Anu",
          setup: true,
          board,
          boards: [],
          subjects: ["math", "eng", "sci"],
          levels: { math: lv, eng: lv, sci: lv },
          guide: { on: false },
          welcomed: 1,
        };
        render();
      };
    let tried = 0;
    for (const t of Object.keys(DATA.interests))
      for (const lv of [2, 3]) {
        start("ncert", lv);
        const x = addInterest(t);
        render();
        const old = brought();
        if (!old.length) continue;
        tried++;
        S.board = "nios";
        render();
        say(!brought().some((k) => k.startsWith("ncert|")), `${t} ${lv}: ${brought()} stayed after the change to NIOS`);
        S.board = "ncert";
        render();
        say(brought().sort().join() === old.sort().join(), `${t} ${lv}: back on NCERT ${brought()}, was ${old}`);
        dropInterest(x);
        say(!brought().length, `${t} ${lv}: ${brought()} stayed after the interest was removed`);
        // two interests with the same chapter; one the family added; one begun
        start("ncert", lv);
        planLesson(unitBy(old[0]).subj, old[0]);
        dropInterest(addInterest(t));
        say(ex().includes(old[0]), `${t} ${lv}: ${old[0]}, added by the family, went with the interest`);
        start("ncert", lv);
        const y = addInterest(t);
        S.progress[old[0]] = { status: "learning" };
        S.board = "nios";
        render();
        dropInterest(y);
        say(ex().includes(old[0]), `${t} ${lv}: ${old[0]}, begun, went`);
      }
    if (tried < 5) out.push(`only ${tried} interests brought a chapter: nothing was tested`);
    return out;
  });
  console.log(
    bad.length ? "interestboard FAIL " + bad.length + "\n" + bad.slice(0, 12).join("\n") : "interestboard ok",
  );
  await b.close();
  if (bad.length) process.exitCode = 1;
})();
