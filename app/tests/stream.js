// Stream: the fifth tab, after Library. Origami has two builds at each of the five levels; a build opens with its
// finished picture and then one picture for every step; Back returns to the list. Prints what it saw.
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
    "Stream is the fifth tab, after Library (" + tabs.join(", ") + ")",
    tabs[4] === "Stream" && tabs[3] === "Library",
  );
  const fits = await p.$$eval("#nav button span", (L) => L.every((x) => x.scrollWidth <= x.parentNode.clientWidth));
  check("all five tab names fit on a phone", fits);
  await p.click('#nav [data-tab="stream"]');
  await p.waitForTimeout(200);
  check("the Stream screen shows Origami", (await p.textContent("#main")).includes("Origami"));
  const own = await p.evaluate(() => S.levels.sci);
  check(
    "it opens on the child's own level (" + own + ")",
    (await p.getAttribute('[data-act="orilvl"][aria-pressed="true"]', "data-l")) === String(own),
  );
  if (SHOTS) await p.screenshot({ path: SHOTS + "/stream-list.png" });
  let steps = [];
  for (let l = 1; l <= 5; l++) {
    await p.click(`[data-act="orilvl"][data-l="${l}"]`);
    await p.waitForTimeout(100);
    const cards = await p.$$eval('[data-act="oriopen"]', (L) =>
      L.map((x) => [x.dataset.id, !!x.querySelector("svg polygon")]),
    );
    check(
      "level " + l + " has two builds, each with its picture (" + cards.map((c) => c[0]).join(", ") + ")",
      cards.length === 2 && cards.every((c) => c[1]),
    );
    for (const [id] of cards) {
      await p.click(`[data-act="oriopen"][data-id="${id}"]`);
      await p.waitForTimeout(150);
      const seen = await p.evaluate(() => {
        const cards = [...document.querySelectorAll("#main .card")],
          B = DATA.stream.origami.find((x) => x.id === ui.ori);
        return {
          first: cards[0].textContent.includes("what you will make") && !!cards[0].querySelector("svg polygon"),
          want: B.steps.length,
          drawn: cards.filter(
            (c) =>
              /^Step \d+ of \d+/.test(c.textContent) &&
              c.querySelector("svg polygon") &&
              c.querySelector("p").textContent.length > 20,
          ).length,
          wide: document.documentElement.scrollWidth > innerWidth,
        };
      });
      check(
        id + ": the finished build first, then " + seen.want + " steps, each with a picture and words",
        seen.first && seen.drawn === seen.want && !seen.wide,
      );
      steps.push(seen.want);
      if (SHOTS) await p.screenshot({ path: `${SHOTS}/stream-${l}-${id}.png`, fullPage: true });
      await p.click('[data-act="oriback"]');
      await p.waitForTimeout(250);
      check(
        id + ": Back returns to the list, on level " + l,
        (await p.getAttribute('[data-act="orilvl"][aria-pressed="true"]', "data-l")) === String(l),
      );
    }
  }
  const perLevel = [0, 2, 4, 6, 8].map((i) => steps[i] + steps[i + 1]);
  check(
    "builds get longer level by level (" + perLevel.join(", ") + " steps)",
    perLevel.every((n, i) => !i || n > perLevel[i - 1]),
  );
  await p.click('[data-act="oriopen"]');
  await p.click('#nav [data-tab="library"]');
  await p.click('#nav [data-tab="stream"]');
  await p.waitForTimeout(150);
  check("coming back to the Stream tab shows the list", !!(await p.$('[data-act="orilvl"]')));
  check("no errors on the page" + (errs.length ? ": " + errs.join(" | ") : ""), !errs.length);
  console.log(bad ? "stream: " + bad + " FAILED" : "stream: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
