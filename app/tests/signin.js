/* Set-up offers Board, DeepKids and Unschooling (not Waldorf). Each lists its own subjects. Unschooling asks what the
   child is curious about, with topics in a few groups, one open at a time, and room to add one. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async (state) => {
    const p = await b.newPage({ viewport: { width: 400, height: 1100 } });
    await p.addInitScript((state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      if (state) localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    }, state);
    await p.goto(URL);
    if (state) await p.evaluate("startOnboarding()");
    await p.waitForSelector("#obName");
    return p;
  };
  const words = (p, sel) => p.$$eval(sel, (es) => es.map((e) => e.textContent.trim()));
  const rows = (p) => p.$$eval(".lvrow .lvname b", (es) => es.map((e) => e.textContent.trim()));
  let p = await open(null);
  const tracks = await words(p, ".seg button");
  if (tracks.join() !== "Board,DeepKids,Unschooling") bad.push("ways are " + tracks.join());
  const same = (got, want, name) =>
    got.join() !== want.join() && bad.push(`${name}: ${got.join()} (wanted ${want.join()})`);
  same(await rows(p), ["Science", "Maths", "History"], "DeepKids subjects");
  const dis = await p.$$eval(".lvrow .subjtick", (es) => es.map((e) => e.disabled));
  if (dis.join() !== "false,true,true") bad.push("DeepKids: only Science should be open, got " + dis.join());
  if ((await words(p, '[data-oblvl^="sci:"]')).some((x) => /age/.test(x)))
    bad.push("DeepKids level buttons show an age");
  await p.click('[data-obtrack="board"]:visible');
  same(await rows(p), ["Maths", "English", "Hindi", "Science"], "Board subjects");
  await p.click('[data-way="unschool"]:visible');
  if (await p.$(".lvrow")) bad.push("Unschooling still lists subjects");
  // Level sits above the interests, and opening a set does not move the screen away from it
  const order = await p.evaluate(
    "[...document.querySelectorAll('.obcard h2')].map((h) => h.textContent.trim().slice(0, 5)).join()",
  );
  if (!order.startsWith("Level,What")) bad.push("Unschooling: Level should come before interests: " + order);
  const moved = await p.evaluate(() => {
    const h = document.querySelector('[data-obcat="1"]');
    h.scrollIntoView({ block: "center", behavior: "instant" });
    const t0 = h.getBoundingClientRect().top;
    h.click();
    return Math.abs(document.querySelector('[data-obcat="1"]').getBoundingClientRect().top - t0);
  });
  if (moved > 4) bad.push("opening a set moved the screen by " + moved);
  await p.click('[data-obcat="0"]');
  const heads = await words(p, "[data-obcat]");
  if (heads.length !== 3) bad.push("Unschooling: three sets, got " + heads.length);
  // a build with nothing picked is refused, and one missing a set is refused too
  await p.fill("#obName", "Aarav");
  await p.click('button[data-age="8"]');
  await p.click('[data-ob="next"]');
  if (!(await p.evaluate("!!ob"))) bad.push("Build my plan went ahead with no interests");
  await p.click('[data-obint="Animals"]');
  await p.click('[data-ob="next"]');
  if (!(await p.evaluate("!!ob"))) bad.push("Build my plan went ahead with one set only");
  await p.click('[data-obcat="1"]');
  for (const x of ["Cooking", "Stitching", "Building Things", "Music", "Sports & Movement"])
    if (!(await words(p, "[data-obint]")).some((w) => w.includes(x))) bad.push("Activities lack " + x);
  await p.click('[data-obint="Stitching"]');
  await p.click('[data-obcat="2"]');
  await p.click('[data-obint="Comics"]');
  await p.fill("#obOwn", "volcanoes");
  await p.click("[data-obintadd]");
  if (!(await words(p, "[data-obint]")).some((x) => x.includes("volcanoes")))
    bad.push("a topic added by hand does not show");
  const lv = await words(p, '[data-oblvl^="sci:"]');
  if (lv.join() !== "Level 1age 6,Level 2age 7,Level 3age 8,Level 4age 9,Level 5age 10")
    bad.push("levels are " + lv.join());
  // the button answers at once: a building screen shows, and pressing it again does nothing
  await p.evaluate(
    "document.querySelector('[data-ob=next]').click(); document.querySelector('[data-ob=next]')?.click()",
  );
  if (!(await p.evaluate("!!document.querySelector('.building')"))) bad.push("no building screen after Build my plan");
  await p.screenshot({ path: "/tmp/claude-0/s/811794123301/scratchpad/building.png" });
  await p
    .waitForFunction("S.setup && !ob", null, { timeout: 8000 })
    .catch(() => bad.push("Build my plan did not reach the plan"));
  if (await p.evaluate("!!document.querySelector('.building')")) bad.push("the building screen stayed on");
  const s = await p.evaluate(
    "({ board: S.board, unschool: S.unschool, interests: S.interests, subjects: S.subjects, setup: S.setup })",
  );
  if (s.board !== "combined" || !s.unschool || s.subjects.join() !== "sci")
    bad.push("saved set-up is wrong: " + JSON.stringify(s));
  // Unschooling's Today is a board of widgets, with no calendar, and the first visit leads with the best matches
  const uw = await p.evaluate(
    "({ w: document.querySelectorAll('.uw').length, cal: !!document.querySelector('.calhead, .tt'), units: document.querySelectorAll('.uw-unit').length, joke: !!document.querySelector('.uw-joke'), prep: !!document.querySelector('.uw-prep') })",
  );
  if (uw.cal || uw.w < 6 || uw.units !== 2 || !uw.joke || !uw.prep)
    bad.push("Unschooling Today is wrong: " + JSON.stringify(uw));
  // Plan settings shows the interests with a box to add more, and what the family tells the Planner feeds the topics too
  const feed = await p.evaluate(`(() => {
    S.moments = [{ id: "m1", kind: "went", title: "Visited the planetarium", date: today, links: [{ k: "unit|" + Object.keys(DATA.units).find((x) => x.startsWith("sci.sky.")) }], queued: [] }];
    return { box: /class="intbox"/.test(trackCard()), src: ixSources().some((x) => x.name === "Visited the planetarium" && x.ids.length) };
  })()`);
  if (!feed.box || !feed.src) bad.push("Plan settings interests or Planner feed missing: " + JSON.stringify(feed));
  // Plan shows the widgets as a list, not a calendar, and the parent prep opens
  const pl = await p.evaluate(
    `(() => { ui.seg = { week: "cal" }; tab = "week"; render(); return { list: document.querySelectorAll(".uwlist .uw").length, cal: !!document.querySelector(".monthwide, .calhead, .weekgrid") }; })()`,
  );
  if (pl.list < 5 || pl.cal) bad.push("Plan for Unschooling is not a widget list: " + JSON.stringify(pl));
  // the day list moves a day at a time, with the parent prep in it
  await p.evaluate("document.querySelector('[data-act=uwday][data-d=\"1\"]').click()");
  const nx = await p.evaluate(
    `({ days: document.querySelectorAll(".uwdays h3")[0]?.textContent, prep: !!document.querySelector(".uwlist .uw-prep") })`,
  );
  if (nx.days === "Today" || !nx.prep) bad.push("Plan day arrows are wrong: " + JSON.stringify(nx));
  // the parent prep is one page: Today and Tomorrow, with its title shown once
  await p.evaluate("openSheet({ mode: 'uwprep' })");
  const pp = await p.evaluate(
    `(() => { const h = [...document.querySelectorAll("#main h1,#main h2,#main h3")].map((x) => x.textContent.trim()); return { title: h.filter((x) => x === "Parent prep").length, days: h.filter((x) => x === "Today" || x === "Tomorrow").length }; })()`,
  );
  if (pp.title !== 1 || pp.days !== 2) bad.push("parent prep screen is wrong: " + JSON.stringify(pp));
  // the interests sit in a bar, which opens the list
  await p.evaluate("goBack?.()");
  await p.evaluate("tab = 'today'; render()");
  await p.evaluate("document.querySelector('.uwbar').click()");
  if (!(await p.evaluate("!!document.querySelector('#main .intbox')"))) bad.push("interests bar did not open the list");
  // the Animations switch in App settings stills the whole app
  await p.evaluate("ACT.stilltoggle({ checked: false })");
  if (!(await p.evaluate("document.documentElement.classList.contains('still') && !document.getAnimations().length")))
    bad.push("the Animations switch did not stop the motion");
  await p.evaluate("ACT.stilltoggle({ checked: true })");
  if (await p.evaluate("!!document.querySelector('.nudge[data-act=pacenudge]')"))
    bad.push("standard-settings nudge shows on Unschooling");
  await p.evaluate("goBack?.()");
  const saved = s.interests.map((x) => x.t).join();
  if (saved !== "Animals,Stitching,Comics,volcanoes") bad.push("interests not saved: " + saved);
  // a family already on Waldorf keeps its button; nobody else sees it
  p = await open({
    setup: true,
    board: "waldorf",
    child: "Liri",
    age: 8,
    subjects: ["wml", "hin", "wart", "sci"],
    levels: { sci: 3 },
    guide: { on: false },
  });
  if (!(await words(p, ".seg button")).includes("Waldorf")) bad.push("a Waldorf family lost its Waldorf button");
  await b.close();
  console.log(bad.length ? "signin FAIL\n" + bad.join("\n") : "signin ok");
  process.exit(bad.length ? 1 : 0);
})();
