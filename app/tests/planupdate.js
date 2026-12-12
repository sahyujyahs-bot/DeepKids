/* Plan settings: class per subject, the full interest list (folded), and the Update plan button with what changed. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
  p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 160)));
  await p.addInitScript(
    (state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    },
    {
      setup: true,
      board: "combined",
      unschool: true,
      boards: [],
      child: "G",
      age: 8,
      subjects: ["sci"],
      levels: { sci: 3 },
      picked: { sci: 1 },
      interests: [],
    },
  );
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
  await p.evaluate(
    "S.guide = { on: false }; document.getElementById('guide')?.remove(); ui.prof='plan'; openSheet({mode:'profile'})",
  );
  const q = (s) => p.$(s);
  if (!(await q("[data-act=lvlset]"))) bad.push("no class/level buttons in Plan settings");
  if (await q("[data-act=planupdate]:not([disabled])")) bad.push("Update plan is on before anything changed");
  const fold = await p.evaluate(() =>
    [...document.querySelectorAll("details.planfold")].find((d) => /All interests/.test(d.innerText)),
  );
  if (!fold) bad.push("no folded list of all interests");
  else if (
    await p.evaluate(
      () => [...document.querySelectorAll("details.planfold")].find((d) => /All interests/.test(d.innerText)).open,
    )
  )
    bad.push("the all-interests list is not folded");
  await p.evaluate(
    "[...document.querySelectorAll('details.planfold')].find((d) => /All interests/.test(d.innerText)).open = true",
  );
  await p.click("details.planfold[open] [data-act=inttoggle]");
  await p.click("[data-act=lvlset][data-l='4']");
  const t = await p.evaluate("document.body.innerText");
  if (!/Level 3 → 4|Class 3 → 4/.test(t)) bad.push("the change list does not show the level change");
  if (!/Interests added/.test(t)) bad.push("the change list does not show the new interest");
  await p.click("[data-act=planupdate]");
  await p.waitForTimeout(200);
  const t2 = await p.evaluate("document.body.innerText");
  if (!t2.includes("Your plan is updated")) bad.push("Today does not say the plan is updated");
  if ((await p.evaluate("S.levels.sci")) !== 4) bad.push("the level was not saved");
  await p.click("[data-act=plannewx]");
  if ((await p.evaluate("document.body.innerText")).includes("Your plan is updated"))
    bad.push("the note did not go away");
  await p.screenshot({ path: process.env.SHOT || "/tmp/planupdate.png" });
  await b.close();
  console.log(bad.length ? "planupdate FAIL\n" + bad.join("\n") : "planupdate ok");
  process.exit(bad.length ? 1 : 0);
})();
