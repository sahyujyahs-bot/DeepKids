// Turns the picks in printables_picks.json into PDFs with the app's own print-outs (fxWsPrintDoc, fxGamePrintDoc).
//   node app/build/make_printables.js <app url> <out dir>
// Worksheets: the sheet, then the answers on its own page. Games: card pages with fronts and backs for printing on both sides.
const { chromium } = require("playwright");
const fs = require("fs"),
  path = require("path");
const [URL, OUT] = process.argv.slice(2);
const ROOT = path.resolve(__dirname, "../..");
const picks = JSON.parse(fs.readFileSync(path.join(ROOT, "app/build/printables_picks.json"), "utf8"));
const slug = (s) =>
  s
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "")
    .slice(0, 60);
(async () => {
  const b = await chromium.launch(),
    page = await b.newPage();
  await page.goto(URL);
  await page.waitForFunction(() => typeof fxWsPrintDoc === "function");
  const made = {};
  for (const [L, P] of Object.entries(picks)) {
    fs.mkdirSync(path.join(OUT, `class-${L}`), { recursive: true });
    made[L] = { worksheets: [], games: [] };
    for (const kind of ["worksheets", "games"]) {
      for (const [n, p] of P[kind].entries()) {
        const u = JSON.parse(fs.readFileSync(path.join(ROOT, "app/units", p.unit + ".json"), "utf8"));
        const html = await page.evaluate(
          ([kind, u, id]) =>
            kind === "worksheets"
              ? fxWsPrintDoc(u, u.worksheets.find((w) => w.id === id))
              : fxGamePrintDoc(u.games.find((g) => g.id === id)),
          [kind, u, p.id],
        );
        const file = `${kind === "games" ? "game" : "worksheet"}-${String(n + 1).padStart(2, "0")}-${slug(p.title)}.pdf`;
        await page.setContent(html, { waitUntil: "load" });
        await page.pdf({ path: path.join(OUT, `class-${L}`, file), format: "A4", printBackground: true, margin: { top: "12mm", bottom: "12mm", left: "12mm", right: "12mm" } });
        made[L][kind].push({ ...p, file: `class-${L}/${file}` });
      }
    }
    console.log("class", L, "done");
  }
  fs.writeFileSync(path.join(OUT, "index.json"), JSON.stringify(made, null, 1));
  await b.close();
})();
