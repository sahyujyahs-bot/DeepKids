/* The phone closes the app while the family is in another one: coming back opens the lesson, the card and the page they were
   on. A started lesson is always under "Started, to finish", the latest first, also when the plan holds it for later. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
const LAST = "sci.electricity.special-materials.L5",
  OPENED = ["sci.sky.the-sun.L3", "sci.air.air-around-us.L1", "sci.forces.friction.L3", LAST];
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const family = async (name, extra) => {
    const p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
      is = (ok, what, got) => ok || bad.push(`${name}: ${what}, got ${JSON.stringify(got)}`),
      ready = () => p.waitForFunction("typeof S !== 'undefined' && S?.setup && ui.booted", null, { timeout: 20000 }),
      again = async () => (await p.reload(), await ready(), await p.waitForTimeout(900)),
      unit = () =>
        p.evaluate(() => document.getElementById("fxDlg")?.open && [FXU.id, FXCARDS[FXCUR]?.key || "", FXSI].join());
    p.on("pageerror", (e) => bad.push(name + ": page error " + e.message.slice(0, 160)));
    await p.addInitScript(
      (s) => {
        if (localStorage.getItem("dk-acct")) return;
        localStorage.setItem("dk-acct", "919876543210");
        localStorage.setItem("dk-state-919876543210", JSON.stringify(s));
      },
      {
        setup: true,
        board: "combined",
        boards: [],
        child: "Lir",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        picked: { sci: 1 },
        guide: { on: false },
        interests: [],
        ...extra,
      },
    );
    await p.goto(URL);
    await ready();
    for (const id of OPENED) {
      await p.evaluate(async (id) => {
        if (document.getElementById("fxDlg")?.open) fxClose();
        (S.linked ||= {})[id] = today; // a Board family may open it
        await fxOpen(id, false, "", "expl.0");
      }, id);
      await p.waitForTimeout(250);
    }
    await p.evaluate(() => fxGo(FXSI, 2));
    await p.waitForTimeout(500);
    const was = await unit();
    is(was.startsWith(LAST) && !was.endsWith(",-1"), "the lesson should be open at a card", was);
    await again();
    is((await unit()) === was, "coming back should open " + was, await unit());
    await p.goBack();
    await p.waitForTimeout(500);
    is(!(await unit()), "Back should close the lesson", await unit());
    const L = await p.evaluate(() => {
      tab = "journey";
      ui.seg = { journey: "overview" };
      render();
      return [
        startedItems().map((x) => x.u?.k.slice(5)),
        [...document.querySelectorAll("#main [data-act=startedfold] ~ .col .trow b:first-child")].length,
      ];
    });
    is(L[0].join() === [...OPENED].reverse().join(), "started lessons should be listed, latest first", L[0]);
    await again();
    is(
      (await p.evaluate("tab")) === "journey" && !(await unit()),
      "Progress should stay open",
      await p.evaluate("tab"),
    );
    await p.evaluate(() => {
      tab = "library";
      render();
      openSheet({ mode: "profile" });
    });
    await again();
    const pg = await p.evaluate(() => [tab, ui.sheet?.mode]);
    is(pg.join() === "library,profile", "the page should stay open", pg);
    await p.goBack();
    await p.waitForTimeout(500);
    is(await p.evaluate("tab === 'library' && !ui.sheet"), "Back should close the page", null);
    // the next day starts on the tab, not in yesterday's lesson
    await p.evaluate((id) => fxOpen(id), LAST);
    await p.addInitScript(() => {
      const at = JSON.parse(sessionStorage.getItem("dk-place") || "null");
      if (at) sessionStorage.setItem("dk-place", JSON.stringify({ ...at, day: "2020-01-01" }));
    });
    await again();
    is(!(await unit()), "a new day should not open yesterday's lesson", await unit());
  };
  await Promise.all([
    family("DeepKids", {}),
    family("Unschooling", { unschool: true }),
    family("Board", { board: "ncert", boards: ["ncert"] }),
  ]);
  await b.close();
  console.log(bad.length ? "place FAIL\n" + bad.join("\n") : "place ok");
  process.exit(bad.length ? 1 : 0);
})();
