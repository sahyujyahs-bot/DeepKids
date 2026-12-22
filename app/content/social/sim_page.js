/* A bare page that runs one of the app's 3D scenes (app/src/js/12-sims-*.js) without the rest of the app, with a clock we
   move by hand so every frame of a reel is the same each time. */
const fs = require("fs"),
  path = require("path");
const APP = path.join(__dirname, "../..");
const js = path.join(APP, "src/js");
module.exports.simPage = (body, css) => {
  const three = fs.readFileSync(path.join(APP, "../web/public/vendor/three-0.170.0.js"), "utf8"),
    sims = fs
      .readdirSync(js)
      .filter((f) => /^12-sim(-engine|s-.*)\.js$/.test(f))
      .map((f) => fs.readFileSync(path.join(js, f), "utf8"))
      .join("\n");
  return `<!doctype html><meta charset="utf-8"><style>${css}</style>${body}
<script>
let now = 0, queue = [];
performance.now = () => now;
Date.now = () => now;
window.requestAnimationFrame = (f) => queue.push(f);
window.cancelAnimationFrame = () => {};
window.step = (ms) => { now += ms; const q = queue; queue = []; q.forEach((f) => f(now)); };
const esc = (s) => String(s), motionCalm = () => false, toast = () => {};
</script><script>${three.replace(/<\/script/g, "<\\/script")}</script><script>${sims.replace(/<\/script/g, "<\\/script")}</script>`;
};
