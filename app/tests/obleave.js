/* A new family can leave set-up for the welcome screen, by the logo or by the browser's Back button.
   A family changing its set-up goes back to its plan. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async (state) => {
    const p = await b.newPage({ viewport: { width: 400, height: 860 } });
    await p.addInitScript((state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      if (state) localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    }, state);
    p.on("dialog", (d) => d.accept());
    await p.goto(URL);
    if (state) await p.evaluate("startOnboarding()"); // as the Change set-up button does
    await p.waitForSelector("#obName");
    return p;
  };
  const atLogin = (p) =>
    p.waitForSelector("#lgPhone", { timeout: 3000 }).then(
      () => true,
      () => false,
    );
  let p = await open(null);
  await p.click("#fxlogo");
  if (!(await atLogin(p))) bad.push("logo on a new family's set-up does not reach the welcome screen");
  p = await open(null);
  await p.goBack();
  if (!(await atLogin(p))) bad.push("browser Back on a new family's set-up does not reach the welcome screen");
  p = await open({
    setup: true,
    board: "combined",
    child: "Liri",
    age: 8,
    subjects: ["sci"],
    levels: { sci: 3 },
    guide: { on: false },
  }); // walkthrough off: it can cover the logo while the page loads
  await p.click("#fxlogo");
  if (await p.$("#obName")) bad.push("logo while changing set-up does not go back to the plan");
  if (!(await p.$("#nav:not([hidden])"))) bad.push("leaving changed set-up does not show the plan");
  await b.close();
  console.log(bad.length ? "obleave FAIL\n" + bad.join("\n") : "obleave ok");
  process.exit(bad.length ? 1 : 0);
})();
