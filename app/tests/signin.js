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
  await p.click('[data-obtrack="board"]');
  same(await rows(p), ["Maths", "English", "Hindi", "Science"], "Board subjects");
  await p.click('[data-way="unschool"]');
  if (await p.$(".lvrow")) bad.push("Unschooling still lists subjects");
  const feat = await words(p, "[data-obint]");
  if (!feat.some((x) => x.includes("Animals")) || feat.length > 8)
    bad.push("Unschooling: one small group of topics first, got " + feat.length);
  const cats = await words(p, "[data-obcat]");
  if (cats.length < 8 || cats.length > 11) bad.push("Unschooling: about nine groups, got " + cats.length);
  await p.click('[data-obint="Animals"]');
  await p.click('[data-obcat="Making and art"]');
  for (const x of ["Sketching", "Lego building", "Stitching"])
    if (!(await words(p, "[data-obint]")).some((w) => w.includes(x))) bad.push("Making and art lacks " + x);
  await p.click('[data-obint="Lego building"]');
  await p.click('[data-obcat="Sport and movement"]');
  if (!(await words(p, "[data-obint]")).some((w) => w.includes("Cricket"))) bad.push("Sport lacks Cricket");
  await p.fill("#obOwn", "volcanoes");
  await p.click("[data-obintadd]");
  if (!(await words(p, "[data-obint]")).some((x) => x.includes("volcanoes")))
    bad.push("a topic added by hand does not show");
  const lv = await words(p, '[data-oblvl^="sci:"]');
  if (lv.join() !== "Level 1age 6,Level 2age 7,Level 3age 8,Level 4age 9,Level 5age 10")
    bad.push("levels are " + lv.join());
  await p.fill("#obName", "Aarav");
  await p.click('button[data-age="8"]');
  await p.click('[data-ob="next"]');
  await p
    .waitForFunction("S.setup && !ob", null, { timeout: 8000 })
    .catch(() => bad.push("Build my plan did not reach the plan"));
  const s = await p.evaluate(
    "({ board: S.board, unschool: S.unschool, interests: S.interests, subjects: S.subjects, setup: S.setup })",
  );
  if (s.board !== "combined" || !s.unschool || s.subjects.join() !== "sci")
    bad.push("saved set-up is wrong: " + JSON.stringify(s));
  const saved = s.interests.map((x) => x.t).join();
  if (saved !== "Animals,Lego building,volcanoes") bad.push("interests not saved: " + saved);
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
