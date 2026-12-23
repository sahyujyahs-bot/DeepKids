/* What the app notes for the founder's dashboard: set-up opened and finished, and a whole lesson finished, each once. A family
   changing its set-up later is not counted again, and nothing the family typed is ever sent.
     node app/tests/events.js http://127.0.0.1:8765/app.html */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 400, height: 860 } });
  let bad = 0;
  const check = (what, ok, got) => {
    if (!ok) bad++;
    console.log(`${ok ? "ok  " : "FAIL"} ${what}${ok ? "" : " " + JSON.stringify(got)}`);
  };
  await p.goto(URL);
  await p.evaluate(() => {
    window.sent = [];
    window.DK_PLATFORM = { ...window.DK_PLATFORM, visit: (kind, name) => kind === "event" && sent.push(name) };
  });
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "Priya");
  await p.click('[data-act="login"]');
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]:visible');
  await p.click('[data-ob="next"]');
  await p.waitForFunction("S.setup && !ob");
  let sent = await p.evaluate("sent");
  check("a new family: set-up opened, then finished", sent.join() === "setup:open,setup:done", sent);
  await p.evaluate(() => {
    startOnboarding();
    obBuild(true);
  });
  sent = await p.evaluate("sent");
  check("changing the set-up later is not counted again", sent.length === 2, sent);
  const unit = await p.evaluate(() => {
    const id = Object.keys(DATA.units).find((k) => k.endsWith("L3"));
    fxOpen(id);
    return [id, DATA.units[id].title];
  });
  await p.waitForSelector("#fxDlg[open]");
  // every part ticked by the family, then the app looks at the unit twice
  await p.evaluate(([id]) => {
    fxSt().done[id] = Object.fromEntries(DATA.units[id].parts.map((x) => ["man:" + x[0], today]));
    fxStamp(id);
    fxStamp(id);
  }, unit);
  sent = await p.evaluate("sent");
  check("a whole unit finished is noted once", sent.filter((x) => x === "Unit done: " + unit[1]).length === 1, sent);
  const key = await p.evaluate(() => {
    const u = DATA.items.find((i) => i.board === "ncert" && i.subj === "sci");
    for (let i = 0; i < 60 && !logSession(unitBy(u.k), "plan"); i++);
    return u.k;
  });
  sent = await p.evaluate("sent");
  check(
    "a whole board lesson finished is noted once",
    sent.filter((x) => x === "Lesson done: " + key).length === 1,
    sent,
  );
  check("nothing typed is sent", !/Priya|Liri|81234/.test(sent.join()), sent);
  await b.close();
  process.exit(bad ? 1 : 0);
})();
