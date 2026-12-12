/* The shopping list: a shop button only on things the lesson says to buy (never a floor, a balcony or a place where ants
   walk), and one line for the same thing asked for in different words. */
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

  const t = [],
    check = (name, ok) => t.push((ok ? "ok   " : "FAIL ") + name);
  const k = await p.evaluate(() =>
    [
      "paper and a pencil, for the table",
      "a paper and pencil for the table",
      "a sheet of paper and a pencil, for the mat and the table",
      "a pencil",
      "a 5 rupee coin",
      "a 10 rupee coin",
    ].map((x) => (typeof shopKey === "function" ? shopKey(x) : x)),
  );
  check(
    "the same thing in different words is one line (" + k.slice(0, 3).join(" | ") + ")",
    k[0] === k[1] && k[1] === k[2],
  );
  check("different things stay different", k[3] !== k[0] && k[4] !== k[5]);
  const rows = await p.evaluate(() => {
    tab = "week";
    ui.seg = { week: "shop" };
    ui.shopr = "month";
    render();
    return [...document.querySelectorAll("#main .shoprow")].map((r) => ({
      name: r.querySelector("b").innerText,
      key: typeof shopKey === "function" ? shopKey(r.querySelector("b").innerText) : r.querySelector("b").innerText,
      shop: !!r.querySelector("a"),
    }));
  });
  check("the month has a list (" + rows.length + " lines)", rows.length > 5);
  const places = rows.filter((r) => /\b(floor|balcony|window|ants walk|laundry|corridor|terrace)\b/i.test(r.name));
  check(
    "no shop button on places (" + places.length + " such lines)",
    places.every((r) => !r.shop),
  );
  const names = rows.map((r) => r.key);
  check("no line is repeated", new Set(names).size === names.length);
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `shop: ${bad} problem(s)` : "shop: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
