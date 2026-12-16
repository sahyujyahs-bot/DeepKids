/* Share: the unit page's Share button sends the unit's public preview link (the phone's share sheet, or copied). */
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
  await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
  const id = "sci.materials.magnetic-materials.L3";
  await p.evaluate(
    `window.sent = null; navigator.share = async (d) => { window.sent = d; }; fxOpen(${JSON.stringify(id)})`,
  );
  await p.waitForSelector('#fxDlg [data-fx="share"]');
  await p.click('#fxDlg [data-fx="share"]');
  const sent = await p.evaluate("window.sent");
  const want = "/learn/" + id.toLowerCase().replace(/\./g, "-") + "/";
  if (!sent || !sent.url.endsWith(want))
    bad.push("share sent " + JSON.stringify(sent) + ", wanted a link ending " + want);
  await b.close();
  console.log(bad.length ? "SHARE FAIL\n" + bad.join("\n") : "share: ok");
  process.exit(bad.length ? 1 : 0);
})();
