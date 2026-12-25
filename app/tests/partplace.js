/* On a phone, a part that is read to its end and closed leaves the family where they opened it, not at the end of the unit.
   In the path, the questions for the day come after How we found out, in every unit. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [],
    p = await b.newPage({ viewport: { width: 400, height: 860 } });
  p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 120)));
  await p.addInitScript(() => {
    localStorage.setItem("dk-acct", "919876543210");
    localStorage.setItem(
      "dk-state-919876543210",
      JSON.stringify({
        setup: true,
        board: "combined",
        boards: [],
        child: "Lir",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        picked: { sci: 1 },
      }),
    );
  });
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
  await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
  await p.evaluate("fxOpen('sci.light.light-carries-messages.L5')");
  await p.waitForSelector("#fxDlg .fxpath .fxpart");
  const place = (s) =>
      p.evaluate(
        (s) => Math.round(document.querySelector(`#fxDlg .fxpart[data-s="${s}"]`).getBoundingClientRect().top),
        s,
      ),
    rows = await p.evaluate("[...document.querySelectorAll('#fxDlg .fxpath .fxpart')].map((e) => e.dataset.s)");
  for (const [n, how] of [
    [1, "arrow"],
    [4, "back"],
    [rows.length - 2, "arrow"],
  ]) {
    const s = rows[n];
    await p.evaluate((s) => {
      const pg = document.querySelector("#fxDlg .fxpage");
      pg.scrollTop += document.querySelector(`#fxDlg .fxpart[data-s="${s}"]`).getBoundingClientRect().top - 300;
    }, s);
    const before = await place(s);
    await p.click(`#fxDlg .fxpart[data-s="${s}"] .fxph`);
    await p.waitForTimeout(700);
    await p.evaluate(
      "document.querySelector('#fxDlg .fxpart.open .fxstack').lastElementChild.scrollIntoView({ block: 'end' })",
    );
    await p.waitForTimeout(300);
    if (how === "arrow") await p.click("#fxDlg .fxpart.open .fxph");
    else await p.evaluate("fxBack(new Event('cancel'))");
    await p.waitForTimeout(500);
    const after = await place(s);
    if (Math.abs(after - before) > 4)
      bad.push(`part ${n + 1} closed by the ${how}: its row was at ${before} px, now at ${after}`);
  }
  // Next part, then close: the part just read is on the screen
  await p.click(`#fxDlg .fxpart[data-s="${rows[1]}"] .fxph`);
  await p.click("#fxDlg .fxnext .fxstart");
  await p.waitForTimeout(700);
  await p.evaluate(
    "document.querySelector('#fxDlg .fxpart.open .fxstack').lastElementChild.scrollIntoView({ block: 'end' })",
  );
  await p.waitForTimeout(300);
  await p.click("#fxDlg .fxpart.open .fxph");
  await p.waitForTimeout(500);
  const next = await place(rows[2]);
  if (next < 0 || next > 700) bad.push("after Next part and close, the row is off the screen: " + next);
  // the order, in the unit's path and in the parts Today and the Plan read
  const kinds = await p.evaluate("fxTabOrder(FXU, FXALL.sections, 'main').map((i) => FXALL.sections[i].kind).join()");
  if (!kinds.includes("how_we_found_out,ask_kids")) bad.push("the path's order is " + kinds);
  const wrong = await p.evaluate(() =>
    Object.entries(DATA.units)
      .filter(([, u]) => {
        const at = (k) => u.parts.findIndex((q) => q[2] === k);
        return at("ask_kids") >= 0 && at("how_we_found_out") >= 0 && at("ask_kids") !== at("how_we_found_out") + 1;
      })
      .map(([id]) => id),
  );
  if (wrong.length) bad.push(`${wrong.length} units have the questions elsewhere: ${wrong.slice(0, 3)}`);
  await b.close();
  console.log(bad.length ? "partplace FAIL\n" + bad.join("\n") : "partplace ok");
  process.exit(bad.length ? 1 : 0);
})();
