// The "You know this from…" card at the top of a unit: a lens made from a journey has no "try" text, and the card must not
// print an empty "Try first:".   node app/tests/lenscard.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(500);
  const out = await p.evaluate(() => {
    const moment = (t) => ({
      t: "A",
      see: "Why do I remember?",
      why: "",
      try: t,
      unit: "sci.mind.thinking-and-memory",
    });
    S.interests = [{ t: "chess" }];
    const card = (t) => {
      DATA.lenses = [{ k: "x", name: "Chess", for: ["chess"], match: [], moments: [moment(t)] }];
      return lensCard({ id: "sci.mind.thinking-and-memory.L3" });
    };
    return [card(""), card("Guess first")];
  });
  const none = out[0].includes("Why do I remember?") && !out[0].includes("Try first");
  const some = out[1].includes("Try first:") && out[1].includes("Guess first");
  console.log(
    none && some
      ? "ok   the card shows Try first only when there is something to try"
      : "FAIL lens card " + JSON.stringify(out),
  );
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
  process.exit(none && some && !errs.length ? 0 : 1);
})();
