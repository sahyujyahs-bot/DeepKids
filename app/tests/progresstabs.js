/* Progress: Unschooling has Skills and life inside the overview and the school comparison as its own section; other
   tracks keep the Skills and life tab. An interest lists its started topics (with Finish) and its finished ones. */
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
      fxSt().done[ids[1]] = { ["open:" + DATA.units[ids[1]].parts[0][0]]: today };
    });
    const un = name === "Unschooling",
      o = await see("overview"),
      l = await see(un ? "overview" : "life"),
      c = await see("compare");
    if (o.tabs.includes("Skills and life") === un) bad.push(name + ": Skills and life tab is wrong: " + o.tabs);
    if (o.tabs.includes("School comparison") !== un) bad.push(name + ": School comparison tab is wrong: " + o.tabs);
    if (o.text.includes("Lists and settings")) bad.push(name + ": Lists and settings is still in the overview");
    if (o.text.includes("How we compare with school") === un) bad.push(name + ": the comparison is in the wrong place");
    if (o.text.includes("Beyond the syllabus") === un) bad.push(name + ": Beyond the syllabus is in the wrong place");
    if (l.going !== 1 || l.done !== 1)
      bad.push(name + `: the interest should list 1 started (Finish) and 1 done, got ${l.going} and ${l.done}`);
    if (un && !(c.on === "School comparison" && c.text.includes("Beyond the syllabus")))
      bad.push(name + ": School comparison does not hold the comparison and Beyond the syllabus");
    await see(un ? "overview" : "life");
    await p.evaluate("document.querySelector('.intu.going .btn').click()");
    await p
      .waitForSelector("#fxDlg[open], #fxDlg .fxlike", { timeout: 8000 })
      .catch(() => bad.push(name + ": Finish did not open the unit"));
    await p.close();
  }
  await b.close();
  console.log(bad.length ? "progresstabs FAIL\n" + bad.join("\n") : "progresstabs ok");
  if (bad.length) process.exit(1);
})();
