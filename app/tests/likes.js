/* Hearts: a unit, a widget card and a research paper can be liked, on any track; old paper likes move over. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async (state) => {
    const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
    await p.addInitScript((state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    }, state);
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
    return p;
  };
  const base = {
    setup: true,
    board: "combined",
    boards: [],
    child: "Lir",
    age: 8,
    subjects: ["sci"],
    levels: { sci: 3 },
    picked: { sci: 1 },
  };
  const ints = ["Animals", "Space", "Plants"].map((t, i) => ({
    id: "i" + i,
    t,
    date: "2026-01-01",
    links: [],
    queued: [],
  }));
  // any research paper that is in the content (the list changes as papers are added)
  const probe = await open({ ...base, interests: ints });
  const PID = await probe.evaluate("rsAll()[0].id");
  await probe.close();
  for (const [name, extra] of [
    ["Unschooling", { unschool: true }],
    ["DeepKids", {}],
  ]) {
    const p = await open({ ...base, ...extra, interests: ints, rs: { read: {}, like: { [PID]: 1 } } });
    await p.evaluate("render()");
    if (!(await p.evaluate(`S.likes && S.likes['paper|${PID}'] && !S.rs.like`)))
      bad.push(name + ": an old paper like did not move over");
    await p.evaluate("fxOpen('sci.sky.moon-phases.L3')");
    await p.waitForSelector("#fxDlg .fxlike");
    await p.evaluate("document.querySelector('#fxDlg .fxlike').click()");
    if (
      !(await p.evaluate(
        "!!S.likes['unit|sci.sky.moon-phases.L3'] && document.querySelector('#fxDlg .fxlike[aria-pressed=true]') !== null",
      ))
    )
      bad.push(name + ": the unit heart did not turn on");
    if (name === "Unschooling") await p.screenshot({ path: "/tmp/claude-0/s/811794123301/scratchpad/heart.png" });
    await p.evaluate("document.querySelector('#fxDlg .fxlike').click()");
    if (await p.evaluate("!!S.likes['unit|sci.sky.moon-phases.L3']"))
      bad.push(name + ": the unit heart did not turn off");
    await p.evaluate(`fxClose(true); openSheet({ mode: 'paper', p: '${PID}', i: 0 })`);
    await p.waitForSelector(".pagehead .likebtn, #sheetExtra .likebtn");
    await p.evaluate("document.querySelector('.pagehead .likebtn, #sheetExtra .likebtn').click()");
    if (await p.evaluate(`!!S.likes['paper|${PID}']`)) bad.push(name + ": the paper heart did not turn off");
    await p.close();
  }
  const p = await open({ ...base, unschool: true, interests: ints });
  await p.evaluate("tab = 'today'; render()");
  const card = await p.evaluate("document.querySelectorAll('.uw-unit .likebtn').length");
  if (card < 2) bad.push("the widget cards have no hearts: " + card);
  await p.evaluate("document.querySelector('.uw-unit .likebtn').click()");
  if (!(await p.evaluate("Object.keys(S.likes).some((k) => k.startsWith('unit|'))")))
    bad.push("a widget heart did not save");
  await p.evaluate("S.likes['unit|sci.sky.moon-phases.L3'] = today; ui.lt = 'liked'; tab = 'library'; render()");
  if (!(await p.evaluate("document.querySelector('#main')?.innerText.includes(' sessions')")))
    bad.push("the Liked list does not show a liked unit");
  await b.close();
  console.log(bad.length ? "likes FAIL\n" + bad.join("\n") : "likes ok");
  process.exit(bad.length ? 1 : 0);
})();
