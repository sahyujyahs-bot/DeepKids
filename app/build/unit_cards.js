/* A lesson's cards as the family sees them on a phone, from the content files as they are now (no build needed):
     node app/build/unit_cards.js <unit id> <out dir> all            every card
     node app/build/unit_cards.js <unit id> <out dir> expl.3,step.e1 only the cards whose key starts with one of these
   Writes sheet-1.png, sheet-2.png… (four columns each, read down and then across) and prints which cards are on them.
   Needs app/index.html (python3 app/build/build_app.py). */
const { chromium } = require("playwright");
const fs = require("fs"),
  http = require("http"),
  path = require("path");
const APP = path.join(__dirname, ".."),
  [id, out, want = "all"] = process.argv.slice(2),
  file = (x) => path.join(APP, "content/units", id.split(".")[0], id + x);
const unit = () => {
  const built = path.join(APP, "units", id + ".json"),
    u = { ...(fs.existsSync(built) ? JSON.parse(fs.readFileSync(built)) : {}), ...JSON.parse(fs.readFileSync(file(".json"))) };
  u.img = JSON.parse(fs.readFileSync(file(".art.json")));
  return JSON.stringify(u);
};
const server = http.createServer((q, r) => {
  const p = decodeURIComponent(q.url.split("?")[0]);
  const send = (t, b) => (r.writeHead(200, { "content-type": t }), r.end(b));
  if (p === "/app.html") return send("text/html", '<meta charset="utf-8">' + fs.readFileSync(path.join(APP, "index.html")));
  if (p === `/units/${id}.json`) return send("application/json", unit());
  const f = p.startsWith("/media/") ? path.join(APP, "content", p) : p.startsWith("/units/") ? path.join(APP, p) : "";
  if (f && fs.existsSync(f)) return send(f.endsWith(".json") ? "application/json" : "", fs.readFileSync(f));
  r.writeHead(404).end();
});
(async () => {
  await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
  fs.mkdirSync(out, { recursive: true });
  for (const f of fs.readdirSync(out)) if (/^sheet-\d+\.png$/.test(f)) fs.unlinkSync(path.join(out, f));
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 1700, height: 1800 } });
  await p.goto(`http://127.0.0.1:${server.address().port}/app.html`);
  await p.waitForTimeout(400);
  const keys = await p.evaluate(
    async ([id, want]) => {
      const u = await (await fetch(`/units/${id}.json`)).json(),
        cards = fxCards(u).filter((c) => want === "all" || want.split(",").some((k) => c.key === k || c.key.startsWith(k + ".")));
      document.querySelectorAll("dialog").forEach((d) => d.close());
      document.documentElement.style.cssText = "overflow:visible;height:auto";
      document.body.style.cssText = "display:block;position:static;overflow:visible;height:auto;margin:0;padding:0;max-width:none;width:max-content;background:#888";
      document.body.innerHTML = `<div id="sheet" class="fxdlg" style="all:unset;display:block;columns:390px;column-gap:20px;column-fill:auto;height:1800px;width:390px">${cards
        .map((c) => `<section class="fxcard" style="display:block;height:auto;min-height:0;width:390px;background:#fffdf8;margin:0 0 16px"><small style="background:#333;color:#fff;padding:2px 8px">${c.key}</small>${c.html}</section>`)
        .join("")}</div>`;
      const s = document.querySelector("#sheet");
      s.querySelectorAll("[hidden]").forEach((x) => (x.hidden = false));
      s.querySelectorAll("details").forEach((x) => (x.open = true));
      s.querySelectorAll(".fximg,.fxsetup,.fxvoice,li,h1,h2").forEach((x) => (x.style.breakInside = "avoid"));
      s.querySelectorAll("img").forEach((x) => (x.loading = "eager"));
      await Promise.all([...s.querySelectorAll("img")].map((x) => x.complete || new Promise((ok) => (x.onload = x.onerror = ok))));
      return cards.map((c, i) => [c.key, s.children[i].getClientRects()[0].left]);
    },
    [id, want],
  );
  const wide = await p.evaluate(() => document.querySelector("#sheet").scrollWidth),
    W = 1640;
  for (let i = 0; i * W < wide; i++) {
    await p.evaluate((x) => (document.querySelector("#sheet").style.marginLeft = -x + "px"), i * W);
    await p.screenshot({ path: path.join(out, `sheet-${i + 1}.png`), clip: { x: 0, y: 0, width: W, height: 1800 } });
    console.log(`sheet-${i + 1}.png:`, keys.filter(([, x]) => Math.floor(x / W) === i).map(([k]) => k).join(" "));
  }
  await b.close();
  server.close();
})();
