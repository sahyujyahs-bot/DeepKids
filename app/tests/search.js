/* Searching on Today: the little words of a question do not match lessons ("What do we use vinegar for?" must not bring
   up fractions), and a real topic still finds its lessons. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
  p.on("pageerror", (e) => bad.push("page error: " + e.stack.split("\n").slice(0, 3).join(" | ").slice(0, 300)));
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
      boards: [],
      child: "B",
      age: 8,
      subjects: ["sci", "math"],
      levels: { sci: 3, math: 3 },
      picked: { sci: 1, math: 1 },
      unschool: true,
    },
  );
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
  const titles = (q) => p.evaluate((q) => topicHits(q).map((u) => u.title), q);
  const odd = await titles("What do we use vinegar for?");
  if (odd.some((t) => /fraction|halves/i.test(t)))
    bad.push("a question about vinegar found fractions: " + odd.slice(0, 3));
  if ((await titles("what do we use for")).length) bad.push("a question made only of little words found lessons");
  if (!(await titles("fractions")).some((t) => /fraction/i.test(t)))
    bad.push("searching fractions found no fractions lesson");
  if (!(await titles("how do volcanoes erupt")).length) bad.push("a question about volcanoes found nothing");
  await b.close();
  console.log(bad.length ? "search FAIL\n" + bad.join("\n") : "search ok");
  process.exit(bad.length ? 1 : 0);
})();
