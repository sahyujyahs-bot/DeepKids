/* Searches and interest matches show a board's chapters only to a family on a board; everyone else sees DeepKids units,
   at every level (nothing is cut by level). */
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage(),
    bad = [];
  await p.addInitScript(() => {
    if (sessionStorage.getItem("dk-t")) return;
    sessionStorage.setItem("dk-t", "1");
    localStorage.setItem("dk-acct", "919876543210");
  });
  await p.goto(URL);
  await p.waitForSelector("#obName");
  const r = await p.evaluate(() => {
    const out = {};
    for (const [name, board, unschool] of [
      ["board", "ncert", false],
      ["deepkids", "combined", false],
      ["unschool", "combined", true],
    ]) {
      S.board = board;
      S.boards = board === "ncert" ? ["ncert"] : [];
      S.unschool = unschool;
      const hits = topicHits("plants"),
        life = lifeGuess("plants").links,
        pool = lifePool(),
        units = ixUnits("Plants");
      out[name] = {
        boards: [...new Set(hits.map((u) => u.board))].sort().join("+"),
        links: [...new Set(life.map((l) => l.k.split("|")[0]))].sort().join("+"),
        tags: pool.filter((x) => !x.k.startsWith("unit|")).length,
        levels: [...new Set(units.map((id) => id.split(".L")[1]))].sort().join(""),
      };
    }
    return out;
  });
  if (!/ncert/.test(r.board.boards)) bad.push("a board family should see its board's chapters: " + r.board.boards);
  if (/cambridge|nios|combined/.test(r.board.boards)) bad.push("a board family sees another board: " + r.board.boards);
  for (const k of ["deepkids", "unschool"]) {
    if (r[k].boards !== "unit") bad.push(`${k} search shows ${r[k].boards}, not only DeepKids units`);
    if (/^(?!unit$)/.test(r[k].links)) bad.push(`${k} interest match has ${r[k].links}`);
    if (r[k].tags) bad.push(`${k} can match board tags`);
  }
  if (r.unschool.levels.length < 4) bad.push("Unschooling matches are cut by level: " + r.unschool.levels);
  console.log(JSON.stringify(r));
  console.log(bad.length ? "trackmatch FAIL\n" + bad.join("\n") : "trackmatch ok");
  await b.close();
  process.exit(bad.length ? 1 : 0);
})();
