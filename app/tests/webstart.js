/* A family that chose its board, way and class on the website's start page (/homeschooling-in-india/) begins set-up with
   those chosen: "By the book" follows the board, the other ways are the DeepKids track, and the class sets the age.
   The choice is used once. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async (start) => {
    const p = await b.newPage({ viewport: { width: 400, height: 860 } });
    await p.addInitScript((start) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      if (start) localStorage.setItem("dk-start", JSON.stringify(start));
    }, start);
    await p.goto(URL);
    await p.waitForSelector("#obName");
    return p;
  };
  const check = async (name, start, board, boards, age, unschool = false) => {
    const p = await open(start);
    const d = await p.evaluate(
      "({ board: ob.d.board, boards: ob.d.boards || [], age: ob.d.age, left: localStorage.getItem('dk-start') })",
    );
    if (d.board !== board) bad.push(`${name}: board is ${d.board}, expected ${board}`);
    if (JSON.stringify(d.boards) !== JSON.stringify(boards))
      bad.push(`${name}: boards are ${JSON.stringify(d.boards)}, expected ${JSON.stringify(boards)}`);
    if (d.age !== age) bad.push(`${name}: age is ${d.age}, expected ${age}`);
    if (d.left) bad.push(`${name}: the choice was not used up`);
    if (!(await p.$eval(`[data-obtrack][aria-pressed="${board !== "combined"}"]`, (e) => !!e).catch(() => false)))
      bad.push(`${name}: the track button does not show the choice`);
    await p.close();
  };
  await check("ncert by the book, class 3", { board: "ncert", way: "book", cls: 3 }, "ncert", ["ncert"], 8);
  await check("nios by the book, class 1", { board: "nios", way: "book", cls: 1 }, "nios", ["nios"], 6);
  await check("deep, class 4", { board: "cambridge", way: "deep", cls: 4 }, "combined", [], 9);
  await check("unschool, class 5", { board: "ncert", way: "unschool", cls: 5 }, "combined", [], 10, true);
  await check("by the book with no board, class 2", { board: "none", way: "book", cls: 2 }, "combined", [], 7);
  const p = await open(null);
  const d = await p.evaluate("({ board: ob.d.board })");
  if (d.board !== "combined") bad.push("no choice: set-up does not start on the DeepKids track");
  await b.close();
  console.log(bad.length ? "webstart FAIL\n" + bad.join("\n") : "webstart ok");
  process.exit(bad.length ? 1 : 0);
})();
