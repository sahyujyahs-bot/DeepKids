/* A slip of the keys still finds things: "elecricity", "volcanoo", "magnatic" find what the right spelling finds; a word that is right is left alone. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const p = await b.newPage({ viewport: { width: 400, height: 900 } });
  p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 160)));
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
        child: "A",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        picked: { sci: 1 },
      }),
    );
  });
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
  const PAIRS = [
    ["elecricity", "electricity"],
    ["volcanoo", "volcano"],
    ["magnatic", "magnetic"],
    ["dinosuar", "dinosaur"],
    ["fotosynthesis", "photosynthesis"],
  ];
  for (const [typo, right] of PAIRS) {
    const r = await p.evaluate(
      ([t, g]) => ({
        typo: topicHits(t).map((x) => x.title),
        right: topicHits(g).map((x) => x.title),
        fixed: searchWords(t),
      }),
      [typo, right],
    );
    // the first letter is kept, so a slip in the first letter ("fotosynthesis") is not fixed; the others must match
    if (typo[0] === right[0] && (r.typo.length === 0 || r.typo[0] !== r.right[0]))
      bad.push(`"${typo}" gave "${r.typo[0]}", "${right}" gives "${r.right[0]}"`);
  }
  const aud = await p.evaluate(() => contentMatches("Audrino", 5).streams.length);
  if (!aud) bad.push('"Audrino" does not find the Arduino projects');
  const same = await p.evaluate(
    () => JSON.stringify(searchWords("electricity magnets")) === JSON.stringify(["electricity", "magnet"]),
  );
  if (!same) bad.push("right spellings were changed");
  await b.close();
  console.log(bad.length ? "spell FAIL\n" + bad.join("\n") : "spell ok");
  process.exit(bad.length ? 1 : 0);
})();
