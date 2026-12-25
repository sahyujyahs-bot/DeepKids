/* Progress has four tabs on every track. Unschooling has Skills and life inside the overview and the school comparison
   under School; other tracks have Skills and life under Skills and photos. An interest lists its started topics (with Finish) and its finished ones. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  for (const [name, extra] of [
    ["Unschooling", { unschool: true }],
    ["DeepKids", {}],
  ]) {
    const state = {
      setup: true,
      board: "combined",
      boards: [],
      child: "Lir",
      age: 8,
      subjects: ["sci"],
      levels: { sci: 3 },
      picked: { sci: 1 },
      ...extra,
    };
    const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
    await p.addInitScript((state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    }, state);
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    const see = (seg) =>
      p.evaluate((seg) => {
        tab = "journey";
        ui.seg = { journey: seg };
        render();
        return {
          tabs: [...document.querySelectorAll(".segmain button")].map((x) => x.textContent.trim()),
          on: document.querySelector(".segmain [aria-pressed=true]")?.textContent.trim(),
          text: document.getElementById("main").innerText,
          going: document.querySelectorAll(".intu.going .btn").length,
          done: document.querySelectorAll(".intu.done").length,
        };
      }, seg);
    await p.evaluate(() => {
      S.guide = { on: false };
      document.getElementById("guide")?.remove();
      addInterest("Space");
      const ids = intSt()[0].links.map((l) => l.k.slice(5));
      fxSt().done[ids[0]] = { "unit:man": today };
      // started, then put off: Progress keeps it in view (Unschooling has it on Today)
      fxSt().done[ids[1]] = { ["open:" + DATA.units[ids[1]].parts[0][0]]: today };
      S.later = { sci: ["unit|" + ids[1]] };
    });
    const un = name === "Unschooling",
      o = await see("overview"),
      l = await p.evaluate(() => {
        tab = "journey";
        render();
        openSheet({ mode: "profile" });
        const rows = [...document.querySelectorAll('#main .menurow[data-act="profile"] b')].map((x) => x.textContent);
        ui.sheet = null;
        render();
        return {
          rows: rows.join(),
          going: document.querySelectorAll("#main [data-act=startedfold] ~ .col .btn").length,
        };
      }),
      c = await see("school"),
      t = await see("time"),
      w = await see("life");
    if (o.tabs.join() !== "Overview,Time,Skills,History") bad.push(name + ": the tabs are " + o.tabs);
    if (!t.text.includes("studied in all")) bad.push(name + ": Time should hold the hours");
    if (!w.text.includes("Only your family can see this page")) bad.push(name + ": Skills should hold the gallery");
    if (w.text.includes("Learning from life") === un) bad.push(name + ": Skills and life is in the wrong place");
    if (!c.text.includes("Download transcript")) bad.push(name + ": School should hold the school report");
    if (o.text.includes("Lists and settings")) bad.push(name + ": Lists and settings is still in the overview");
    if (!o.text.includes("See the comparison") || o.text.includes("of the school year has gone"))
      bad.push(name + ": the overview should only lead to the school comparison");
    if (!c.text.includes("of the school year has gone")) bad.push(name + ": School should hold the comparison");
    if (o.text.includes("Beyond the syllabus") === un) bad.push(name + ": Beyond the syllabus is in the wrong place");
    if (l.rows !== "Child,Parent,Plan settings,App settings,Voice,Subscription")
      bad.push(name + ": the Profile should list its six parts, got " + l.rows);
    // Unschooling shows its started lessons on Today, so Progress lists them only on the other tracks
    if (l.going !== (un ? 0 : 1))
      bad.push(name + ": Progress should list " + (un ? 0 : 1) + " started lesson(s) with Finish, got " + l.going);
    if (c.text.includes("Beyond the syllabus") !== un)
      bad.push(name + ": School should hold Beyond the syllabus for Unschooling only");
    await see("overview");
    if (!un) {
      await p.evaluate("document.querySelector('#main [data-act=startedfold] ~ .col .btn').click()");
      await p
        .waitForSelector("#fxDlg[open], #fxDlg .fxlike, #main .fxc", { timeout: 8000 })
        .catch(() => bad.push(name + ": Finish did not open the unit"));
    }
    await p.close();
  }
  await b.close();
  console.log(bad.length ? "progresstabs FAIL\n" + bad.join("\n") : "progresstabs ok");
  if (bad.length) process.exit(1);
})();
