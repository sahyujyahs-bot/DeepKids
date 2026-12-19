/* Library > Books to read: books for the child's age, marking Want to read and Mark as read (and unmarking), the filters, and that marks are kept. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
  await p.addInitScript(() => {
    if (sessionStorage.getItem("dk-t")) return;
    sessionStorage.setItem("dk-t", "1");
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
  await p.evaluate(
    "S.guide = { on: false }; document.getElementById('guide')?.remove(); ui.lt = 'suggest'; tab = 'library'; render()",
  );
  const count = () => p.locator(".bkcard").count();
  const mine = await count();
  if (!mine) bad.push("no books for age 8");
  await p.click('[data-act="shelffilter"][data-k="age"][data-v="all"]');
  const all = await count();
  if (all <= mine) bad.push(`All ages (${all}) should show more than age 8 (${mine})`);
  await p.click('[data-act="shelffilter"][data-k="kind"][data-v="Maths"]');
  const maths = await count();
  if (!maths || maths >= all) bad.push(`Maths filter shows ${maths} of ${all}`);
  await p.locator('.bkcard [data-s="want"]').first().click();
  await p.locator('.bkcard [data-s="read"]').nth(1).click();
  const marks = await p.evaluate("JSON.stringify(Object.values(S.shelf))");
  if (marks !== '["want","read"]') bad.push("marks are " + marks);
  // a book marked as read says so, and has a clear way back
  const readCard = p.locator(".bkcard").nth(1);
  if (!/We have read it/.test(await readCard.innerText())) bad.push("a read book should say We have read it");
  await readCard.locator("button.link", { hasText: "Unmark" }).click();
  if ((await p.evaluate("JSON.stringify(Object.values(S.shelf))")) !== '["want"]') bad.push("Unmark should clear Read");
  if (!/Mark as read/.test(await p.locator(".bkcard").nth(1).innerText()))
    bad.push("after Unmark the button says Mark as read");
  await p.click('[data-act="shelffilter"][data-k="st"][data-v="want"]');
  if ((await count()) !== 1) bad.push("Want to read should list 1 book");
  const href = await p.locator(".bkcard a.link").first().getAttribute("href");
  if (!/^https:\/\/www\.amazon\.in\/s\?k=/.test(href)) bad.push("bad Find it link " + href);
  await b.close();
  if (bad.length) {
    console.log("bookshelf FAIL\n" + bad.join("\n"));
    process.exit(1);
  }
  console.log("bookshelf ok");
})();
