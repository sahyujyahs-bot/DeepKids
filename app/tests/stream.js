// Stream: the fifth tab, after Library. Each stream (origami, coding without a computer, and the rest) has two things to make at
// each of the five levels; one opens with what it is and then every step; Back returns to the list. Prints what it saw.
//   node app/tests/stream.js http://127.0.0.1:8765/app.html [folder for screenshots]
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html",
  SHOTS = process.argv[3];
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [];
  let bad = 0;
  const check = (what, ok) => {
    if (!ok) bad++;
    console.log((ok ? "ok   " : "FAIL ") + what);
  };
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]');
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
  }); // walkthrough off: guide.js tests it
  const tabs = await p.$$eval("#nav button", (L) => L.map((x) => x.textContent.trim()));
  check(
    "Streams is the fifth tab, after Library (" + tabs.join(", ") + ")",
    tabs[4] === "Streams" && tabs[3] === "Library",
  );
  const fits = await p.$$eval("#nav button span", (L) => L.every((x) => x.scrollWidth <= x.parentNode.clientWidth));
  check("all five tab names fit on a phone", fits);
  await p.click('#nav [data-tab="stream"]');
  await p.waitForTimeout(200);
  const picks = await p.$$eval('[data-act="strmpick"]', (L) =>
    L.map((x) => [x.dataset.k, x.querySelector("b").textContent]),
  );
  check(
    "the Stream screen offers every stream there is content for (" + picks.map((x) => x[1]).join(", ") + ")",
    picks.length >= 6 && picks.map((x) => x[0]).join() === (await p.evaluate(() => Object.keys(DATA.stream).join())),
  );
  check(
    "each stream's card has a picture and says what the stream is",
    await p.$$eval('[data-act="strmpick"]', (L) =>
      L.every(
        (x) =>
          x.querySelector("svg :is(polygon, rect, circle, text, path)") &&
          x.querySelector("span").textContent.length > 30,
      ),
    ),
  );
  if (SHOTS) await p.screenshot({ path: `${SHOTS}/streams.png`, fullPage: true });
  const own = await p.evaluate(() => S.levels.sci);
  const ids = await p.evaluate(() => Object.values(DATA.stream).flatMap((L) => L.map((x) => x.id)));
  check("every thing to make has its own id", new Set(ids).size === ids.length);
  for (const [k] of picks) {
    await p.click(`[data-act="strmpick"][data-k="${k}"]`);
    await p.waitForTimeout(100);
    if (k === picks[0][0])
      check(
        "a stream opens on the child's own level (" + own + ")",
        (await p.getAttribute('[data-act="strmlvl"][aria-pressed="true"]', "data-l")) === String(own),
      );
    if (SHOTS) await p.screenshot({ path: `${SHOTS}/stream-${k}.png` });
    const steps = [];
    for (let l = 1; l <= 5; l++) {
      await p.click(`[data-act="strmlvl"][data-l="${l}"]`);
      await p.waitForTimeout(100);
      const cards = await p.$$eval('[data-act="strmopen"]', (L) =>
        L.map((x) => [x.dataset.id, !!x.querySelector("svg :is(polygon, rect, circle, text, path)")]),
      );
      check(
        `${k} level ${l} has two cards, each with its picture (${cards.map((c) => c[0]).join(", ")})`,
        cards.length === 2 && cards.every((c) => c[1]),
      );
      for (const [id] of cards) {
        await p.click(`[data-act="strmopen"][data-id="${id}"]`);
        await p.waitForTimeout(150);
        const seen = await p.evaluate((k) => {
          const cards = [...document.querySelectorAll("#main .card")],
            B = DATA.stream[k].find((x) => x.id === ui.strmOpen),
            step = cards.filter((c) => /^Step \d+ of \d+/.test(c.textContent));
          return {
            first: /what you will (make|do)/.test(cards[0].textContent) && !!cards[0].querySelector("svg"),
            want: B.steps.length,
            words: step.filter((c) => c.querySelector("p").textContent.length > 20).length,
            // every origami step has a picture; in the other streams a step has one wherever the activity gives one
            pics: step.filter((c) => c.querySelector("svg")).length,
            wantPics: B.steps.filter((s) => k === "origami" || s.pic).length,
            wide: document.documentElement.scrollWidth > innerWidth,
            spill: [...document.querySelectorAll("#main .card svg")].some(
              (v) => v.getBoundingClientRect().right > v.closest(".card").getBoundingClientRect().right,
            ),
          };
        }, k);
        check(
          `${id}: what it is first, then ${seen.want} steps with words, ${seen.wantPics} with a picture, all inside the screen`,
          seen.first &&
            seen.words === seen.want &&
            seen.pics === seen.wantPics &&
            seen.wantPics >= seen.want - 3 &&
            !seen.wide &&
            !seen.spill,
        );
        steps.push(seen.want);
        if (SHOTS) await p.screenshot({ path: `${SHOTS}/stream-${l}-${id}.png`, fullPage: true });
        await p.click('[data-act="strmback"]');
        await p.waitForTimeout(250);
        check(
          `${id}: Back returns to the ${k} list, on level ${l}`,
          (await p.getAttribute('[data-act="strmlvl"][aria-pressed="true"]', "data-l")) === String(l) &&
            (await p.textContent("#main h1")) === picks.find((x) => x[0] === k)[1],
        );
      }
    }
    await p.click('[data-act="strmall"]');
    await p.waitForTimeout(100);
    check(`${k}: All streams returns to the ten cards`, (await p.$$('[data-act="strmpick"]')).length === picks.length);
    if (k === "origami") {
      const perLevel = [0, 2, 4, 6, 8].map((i) => steps[i] + steps[i + 1]);
      check(
        "origami builds get longer level by level (" + perLevel.join(", ") + " steps)",
        perLevel.every((n, i) => !i || n > perLevel[i - 1]),
      );
    }
  }
  // the coding puzzles must be true: a walk stays on the grid, off the rocks, and ends on the goal unless it is
  // the one with the bug, which must hit a rock; the trick's cards are even in every row and column
  const puzzles = await p.evaluate(() => {
    const out = [],
      pics = DATA.stream.coding.flatMap((B) => [B.cover, ...B.steps.map((s) => s.pic)].map((x) => [B.id, x]));
    pics.forEach(([id, g]) => {
      if (!g || g.k !== "grid" || !g.path) return;
      let y = g.rows.findIndex((r) => r.includes("S")),
        x = g.rows[y].indexOf("S"),
        hit = -1;
      [...g.path].forEach((m, i) => {
        if (hit >= 0) return;
        x += { L: -1, R: 1 }[m] || 0;
        y += { U: -1, D: 1 }[m] || 0;
        if (!g.rows[y] || !g.rows[y][x] || g.rows[y][x] === "x") hit = i;
      });
      const whole = !g.rows.join("").includes("G") || g.path.length < 5 || (g.rows[y] || "")[x] === "G";
      if (g.bad === undefined ? hit >= 0 || (id !== "robot" && !whole && g.path.length > 4) : hit !== g.bad)
        out.push(id + " " + g.path);
    });
    const even = (rows) =>
      rows.every((r) => [...r].filter((c) => c === "#").length % 2 === 0) &&
      [...rows[0]].every((_, c) => rows.filter((r) => r[c] === "#").length % 2 === 0);
    const par = DATA.stream.coding
      .find((B) => B.id === "parity")
      .steps.map((s) => s.pic)
      .filter(Boolean);
    if (!even(par[2].rows)) out.push("parity: the full square is not even");
    if (even(par[3].rows)) out.push("parity: the flipped square is still even");
    return out;
  });
  // a looped kolam on a full rectangle of dots has as many loops as the biggest number dividing both sides
  await p.click('[data-act="strmpick"][data-k="kolam"]');
  await p.click('[data-act="strmlvl"][data-l="5"]');
  await p.click('[data-act="strmopen"][data-id="predict"]');
  await p.waitForTimeout(150);
  const loops = await p.evaluate(() => {
    const gcd = (a, b) => (b ? gcd(b, a % b) : a);
    return (
      [...document.querySelectorAll("#main .card svg")]
        .map((v) => v.querySelectorAll("path.cdkolam").length)
        .filter(Boolean)
        .join() === [gcd(4, 2), gcd(4, 2), gcd(4, 3), gcd(6, 4)].join()
    );
  });
  check("the kolams drawn for Predict the loops have the number of loops the rule gives", loops);
  await p.click('[data-act="strmback"]');
  await p.waitForTimeout(250);
  check("the coding puzzles work as written" + (puzzles.length ? ": " + puzzles.join(" | ") : ""), !puzzles.length);
  await p.click('[data-act="strmopen"]');
  await p.click('#nav [data-tab="library"]');
  await p.click('#nav [data-tab="stream"]');
  await p.waitForTimeout(150);
  check("coming back to the Stream tab shows the list", !!(await p.$('[data-act="strmlvl"]')));
  // streams and units point at each other: a thing to make names the units behind it, and those units name it back
  const lone = await p.evaluate(() =>
    strmItems()
      .filter((B) => !strmUnits(B).length)
      .map((B) => B.id),
  );
  check("every thing to make has a unit behind it" + (lone.length ? ": not " + lone.join(", ") : ""), !lone.length);
  await p.evaluate(() => strmGo("pinhole"));
  await p.waitForTimeout(200);
  const idea = await p.$$eval('#main [data-act="fxopen"]', (L) => L.map((x) => x.dataset.u));
  check("the pinhole camera names two units on light (" + idea.join(", ") + ")", idea.length === 2);
  await p.click('#main [data-act="fxopen"]');
  await p.waitForTimeout(600);
  check("tapping one opens that unit", await p.evaluate(() => document.getElementById("fxDlg").open));
  const made = await p.$$eval('#fxDlg [data-fx="make"]', (L) => L.map((x) => x.dataset.id));
  check("the unit lists things to make with your hands (" + made.join(", ") + ")", made.length > 0);
  if (SHOTS) await p.screenshot({ path: `${SHOTS}/stream-unitlink.png` });
  await p.evaluate(() => document.querySelector('#fxDlg [data-fx="make"]').click());
  await p.waitForTimeout(400);
  check(
    "tapping one closes the unit and opens it in the Stream",
    await p.evaluate(
      (id) =>
        !document.getElementById("fxDlg").open &&
        tab === "stream" &&
        document.querySelector("#main h1").textContent === strmItems().find((B) => B.id === id).name,
      made[0],
    ),
  );
  if (SHOTS) await p.screenshot({ path: `${SHOTS}/stream-idea.png`, fullPage: true });
  // every interest offered at the start leads somewhere: units, or a stream
  const empty = await p.evaluate(() =>
    Object.keys(DATA.interests).filter((n) => !ixUnits(n).length && !(DATA.interests[n].st || []).length),
  );
  console.log("interests with no unit and no stream yet: " + (empty.join(", ") || "none"));
  check(
    "an Unschooling child who likes origami gets a thing to make on the board",
    await p.evaluate(() => {
      addInterest("Origami");
      return /Make by hand/.test(uwMake());
    }),
  );
  // interest lenses: a child who likes badminton sees it on the board, on its own page, and at the top of the matching unit
  const lens = await p.evaluate(() => {
    addInterest("badminton");
    const bad = DATA.lenses.flatMap((L) => L.moments.filter((m) => !lensUnit(m)).map((m) => L.k + ": " + m.unit));
    return { bad, board: /Learn through badminton/.test(uwLens()), n: DATA.lenses.length };
  });
  check(
    "every lens moment has its unit (" + lens.n + " lenses)" + (lens.bad.length ? ": " + lens.bad.join(", ") : ""),
    !lens.bad.length,
  );
  check("a child who likes badminton gets a badminton moment on the board", lens.board);
  await p.evaluate(() => ACT.lens({ dataset: { k: "badminton" } }));
  await p.waitForTimeout(300);
  check("the badminton page lists its moments", (await p.$$("#sheetBody .lensmo")).length >= 10);
  if (SHOTS) await p.screenshot({ path: SHOTS + "/lens-page.png" });
  await p.click("#sheetBody .lensmo .menurow");
  await p.waitForTimeout(900);
  check(
    "a moment opens its unit, and the unit starts with the moment",
    /You know this from badminton/i.test(await p.$eval("#fxDlg", (d) => (d.open ? d.textContent : ""))),
  );
  if (SHOTS) await p.screenshot({ path: SHOTS + "/lens-unit.png" });
  check("no errors on the page" + (errs.length ? ": " + errs.join(" | ") : ""), !errs.length);
  console.log(bad ? "stream: " + bad + " FAILED" : "stream: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
