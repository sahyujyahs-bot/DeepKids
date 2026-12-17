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
  const toDraw = [];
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
  // Trivia is the last card: a quiz, not things to make, so it has its own checks further down
  const cards = await p.$$eval('[data-act="strmpick"]', (L) =>
      L.map((x) => [x.dataset.k, x.querySelector("b").textContent]),
    ),
    picks = cards.filter((x) => !["trivia", "lens", "why"].includes(x[0]));
  check(
    "Trivia, the lenses and the why questions are the last three stream cards",
    cards.at(-3)[0] === "trivia" && cards.at(-2)[0] === "lens" && cards.at(-1)[0] === "why",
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
            first: cards.some((c) => /what you will (make|do)/.test(c.textContent) && !!c.querySelector("svg")),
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
          seen.first && seen.words === seen.want && seen.pics === seen.wantPics && !seen.wide && !seen.spill,
        );
        // a step without a picture is a drawing still to do, listed at the end, not a failure of the screen
        if (seen.wantPics < seen.want - 3) toDraw.push(`${id} (${seen.wantPics} pictures for ${seen.want} steps)`);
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
    await p.click('#fxcrumb [data-crumb="0"]');
    await p.waitForTimeout(100);
    check(
      `${k}: All streams returns to the stream cards`,
      (await p.$$('[data-act="strmpick"]')).length === cards.length,
    );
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
      // a program shown only in part (the first arrows, or one an arrow short of the star on purpose) need not end on the goal
      if (
        g.bad === undefined ? hit >= 0 || (id !== "robot" && !g.partial && !whole && g.path.length > 4) : hit !== g.bad
      )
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
        .join() === [gcd(4, 2), gcd(4, 2), gcd(4, 3), gcd(6, 4), gcd(7, 4)].join()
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
  // a unit is named only when its title matches the thing to make; the few with no true match name none
  check("nearly every thing to make has a unit behind it (none for: " + lone.join(", ") + ")", lone.length <= 10);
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
      return /Streams › /.test(uwMake());
    }),
  );
  // interest lenses: a child who likes badminton sees it on the board, on its own page, and at the top of the matching unit
  const lens = await p.evaluate(() => {
    addInterest("badminton");
    const bad = DATA.lenses.flatMap((L) => L.moments.filter((m) => !lensUnit(m)).map((m) => L.k + ": " + m.unit));
    return { bad, board: /Learn through (badminton|origami)/.test(uwLens()), n: DATA.lenses.length };
  });
  check(
    "every lens moment has its unit (" + lens.n + " lenses)" + (lens.bad.length ? ": " + lens.bad.join(", ") : ""),
    !lens.bad.length,
  );
  check("a child who likes badminton or origami gets a lens session on the board", lens.board);
  // every lens now opens as a journey (tests/journey.js covers the sessions)
  await p.evaluate(() => {
    addInterest("cricket");
    ACT.lens({ dataset: { k: "cricket" } });
  });
  await p.waitForTimeout(300);
  check("the cricket lens opens as a journey with its sessions", (await p.$$("#main .jnyrow")).length >= 10);
  if (SHOTS) await p.screenshot({ path: SHOTS + "/lens-page.png" });
  // trivia: a card in Streams, packs by level, a round of ten with why and the unit after each answer, then the score
  await p.evaluate(() => {
    fxClose();
    ui.sheet = null;
    sheet.open && sheet.close();
    tab = "stream";
    ui.strm = ui.strmOpen = null;
    ui.strmLvl = 3;
    render();
  });
  await p.click('[data-act="strmpick"][data-k="trivia"]');
  await p.waitForTimeout(200);
  const packs = await p.$$eval('[data-act="trivgo"]', (L) => L.map((x) => x.querySelector("b").textContent));
  check(
    "Trivia lists its packs at level 3 (" + packs.length + ")",
    packs.length >= 12 && packs.includes("Quantum trivia"),
  );
  if (SHOTS) await p.screenshot({ path: SHOTS + "/trivia-list.png" });
  check(
    "every trivia question names a unit we have and marks one right answer",
    await p.evaluate(() =>
      DATA.trivia.every((P) =>
        Object.values(P.levels).every(
          (Q) => Q.length >= 10 && Q.every((q) => DATA.units[q[0]] && q[2][q[3]] != null && q[4]),
        ),
      ),
    ),
  );
  await p.click('[data-act="trivgo"][data-k="animals"]');
  await p.waitForTimeout(200);
  let right = 0;
  for (let i = 0; i < 10; i++) {
    const nOpts = (await p.$$('[data-act="trivans"]')).length;
    // answer the first three right and the rest with the first choice
    const c = i < 3 ? await p.evaluate(() => ui.triv.qs[ui.triv.i].opts.findIndex((o) => o[1])) : 0;
    right += await p.evaluate((c) => (ui.triv.qs[ui.triv.i].opts[c][1] ? 1 : 0), c);
    await p.click(`[data-act="trivans"][data-c="${c}"]`);
    await p.waitForTimeout(120);
    if (i === 0) {
      check(
        "a question has choices, and answering shows why and its unit",
        nOpts >= 2 && !!(await p.$("#main .qwhy")) && !!(await p.$('#main [data-act="fxopen"]')),
      );
      if (SHOTS) await p.screenshot({ path: SHOTS + "/trivia-question.png" });
    }
    await p.click('[data-act="trivnext"]');
    await p.waitForTimeout(120);
  }
  const score = await p.$eval("#main .card h2", (x) => x.textContent);
  check("after ten questions the score is shown (" + score + ")", score === right + " of 10 right");
  if (SHOTS) await p.screenshot({ path: SHOTS + "/trivia-score.png" });
  await p.click('[data-act="strmback"]');
  await p.waitForTimeout(200);
  check("Back returns to the trivia packs", (await p.$$('[data-act="trivgo"]')).length >= 12);
  check(
    "a child who likes trivia gets a round on the board",
    await p.evaluate(() => {
      addInterest("Trivia");
      return /Trivia · Level/.test(uwTrivia());
    }),
  );
  // what is made, tried or turned down is remembered, and Today moves on
  const mem = await p.evaluate(() => {
    S.tried = { done: {}, no: {}, seen: {} };
    S.interests = [];
    addInterest("Origami");
    const lv = S.levels.sci,
      first = uwMakePool().map((B) => B.id);
    first.forEach((id, i) => (i % 2 ? (S.tried.done["make:" + id] = today) : (S.tried.no["make:" + id] = today)));
    const next = uwMakePool();
    strmItems().forEach((B) => (S.tried.done["make:" + B.id] = today));
    return {
      firstLevels:
        first.length && first.every((id) => [lv, lv - 1].includes(strmItems().find((B) => B.id === id).level)),
      moved: next.length && next.every((B) => B.level === lv + 1 && !first.includes(B.id)),
      gone: uwMake() === "",
      more: /What else might/.test(uwMore()) && intSuggest().length > 0,
    };
  });
  check("the Streams card starts at the child's level and the one below", mem.firstLevels);
  check("things made or marked Not for me are not offered again, and the next level comes", mem.moved);
  check("when everything is made the card goes, and more interests are suggested", mem.gone && mem.more);
  const triv = await p.evaluate(() => {
    S.tried = { done: {}, no: {}, seen: {} };
    const P = trivPack("animals");
    trivStart("animals", 3);
    const a = ui.triv.qs.map((q) => q.n);
    S.tried.seen["animals:3"] = a.slice();
    trivStart("animals", 3);
    const fresh = ui.triv.qs.every((q) => !a.includes(q.n));
    S.tried.seen["animals:3"] = P.levels[3].map((_, n) => n);
    return { fresh, up: trivLevelFor(P, 3) };
  });
  check(
    "a new trivia round brings questions not yet answered, and a finished level moves up",
    triv.fresh && triv.up === 4,
  );
  await p.evaluate(() => {
    S.tried = { done: {}, no: {}, seen: {} };
    strmGo("pinhole");
  });
  await p.waitForTimeout(200);
  await p.click('#main [data-act="tried"]');
  await p.waitForTimeout(200);
  check(
    "We made this marks a thing as made",
    (await p.evaluate(() => triedDone("make:pinhole"))) && /✓/.test(await p.textContent('#main [data-act="tried"]')),
  );
  check(
    "a family on a board sees the cards on Today once they have interests",
    await p.evaluate(() => {
      S.tried = { done: {}, no: {}, seen: {} };
      const was = S.unschool;
      S.unschool = false;
      tab = "today";
      ui.strmOpen = ui.strm = null;
      render();
      const ok = /From Liri's interests/.test(document.getElementById("main").textContent);
      S.unschool = was;
      return ok;
    }),
  );
  await p.setViewportSize({ width: 320, height: 860 });
  check(
    "streams list and a project fit a 320px screen, no picture text clipped",
    await p.evaluate(() => {
      const fits = () => document.documentElement.scrollWidth <= 320;
      const clipped = () =>
        [...document.querySelectorAll("svg.cdsvg text")].some((t) => {
          const r = t.getBoundingClientRect(),
            v = t.ownerSVGElement.getBoundingClientRect();
          return r.width && (r.right > v.right + 1 || r.left < v.left - 1);
        });
      tab = "stream";
      ui.strmOpen = ui.strm = null;
      render();
      const list = fits();
      document.querySelector('[data-act="strmopen"]')?.click();
      document.querySelector('[data-act="strmproj"], [data-act="strmact"]')?.click();
      return list && fits() && !clipped();
    }),
  );
  check("no errors on the page" + (errs.length ? ": " + errs.join(" | ") : ""), !errs.length);
  if (toDraw.length)
    console.log(`to draw: ${toDraw.length} activities have fewer step pictures than steps:\n  ` + toDraw.join("\n  "));
  console.log(bad ? "stream: " + bad + " FAILED" : "stream: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
