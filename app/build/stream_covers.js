/* A picture of each thing to make in the streams, for its public page and for the preview a shared link shows in WhatsApp.
   The app draws them itself, so run this after adding or redrawing a build:
     python3 app/build/build_app.py && node app/build/stream_covers.js
   Writes app/content/media/stream/<id>.jpg (800 x 420). */
const { chromium } = require("playwright");
const fs = require("fs"),
  path = require("path");
const APP = path.join(__dirname, ".."),
  OUT = path.join(APP, "content/media/stream");
(async () => {
  fs.rmSync(OUT, { recursive: true, force: true });
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 800, height: 420 } });
  await p.goto("file://" + path.join(APP, "index.html"));
  await p.waitForFunction("typeof strmItems === 'function' && strmItems().length");
  const ids = await p.evaluate(() => {
    document.body.insertAdjacentHTML(
      "beforeend",
      '<div id="cover" style="position:fixed;inset:0;z-index:999999;display:grid;place-items:center;background:var(--surface)"></div>',
    );
    return strmItems().map((B) => B.id);
  });
  for (const id of ids) {
    await p.evaluate((id) => {
      const B = strmItems().find((x) => x.id === id),
        c = document.getElementById("cover");
      c.innerHTML = B.paper ? oriDone(B) : codePic(B.cover, B.name);
      const s = c.querySelector("svg"),
        v = s.viewBox.baseVal,
        k = Math.min(720 / v.width, 370 / v.height);
      s.style.cssText = `width:${v.width * k}px;height:${v.height * k}px;max-width:none;max-height:none`;
      codeFitText(c);
    }, id);
    await p.screenshot({ path: path.join(OUT, id + ".jpg"), type: "jpeg", quality: 82, animations: "disabled" });
  }
  await b.close();
  console.log(ids.length, "covers in", OUT);
})();
