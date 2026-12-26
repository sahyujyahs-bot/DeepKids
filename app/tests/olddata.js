/* A family that comes back after an app update, or whose saved data lost a piece, still opens everything. Takes families made by
   restless.js, removes each saved thing in turn (and each thing inside it), opens the app on what is left, and visits every main
   screen: no error, no broken words. A piece an older version never had is the same as a missing one.
   node olddata.js <app url> [folder of families, made with KEEP=<folder> restless.js] */
const { chromium } = require("playwright");
const fs = require("fs"),
  path = require("path"),
  os = require("os"),
  { execFileSync } = require("child_process");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
let DIR = process.argv[3];
if (!DIR) {
  DIR = fs.mkdtempSync(path.join(os.tmpdir(), "fam"));
  execFileSync("node", [path.join(__dirname, "restless.js"), "40", "5", "120"], {
    env: { ...process.env, U: URL, KEEP: DIR },
  });
}
(async () => {
  const b = await chromium.launch(),
    files = fs.readdirSync(DIR).filter((f) => f.endsWith(".json"));
  let bad = 0,
    n = 0;
  const seen = {};
  await Promise.all(
    [0, 1, 2].map(async () => {
      for (let f; (f = files.shift()); ) {
        const p = await b.newPage({ viewport: { width: 390, height: 800 } });
        p.setDefaultTimeout(400000);
        await p.route(
          (u) => u.hostname !== "127.0.0.1",
          (q) => q.abort(),
        );
        await p.goto(URL);
        const r = await p.evaluate(
          async (txt) => {
            const out = [];
            let n = 0;
            const full = JSON.parse(txt),
              cases = [["nothing", (s) => s]];
            for (const k of Object.keys(full)) {
              if (/^(setup|child|age|board|acct)$/.test(k)) continue;
              cases.push([`no ${k}`, (s) => (delete s[k], s)]);
              cases.push([`${k} null`, (s) => ((s[k] = null), s)]);
              const v = full[k];
              if (v && typeof v === "object" && !Array.isArray(v)) {
                const ks = Object.keys(v);
                if (ks.length < 25) ks.forEach((x) => cases.push([`no ${k}.${x}`, (s) => (delete s[k][x], s)]));
                else cases.push([`half of ${k}`, (s) => (ks.forEach((x, i) => i % 2 && delete s[k][x]), s)]);
              }
              if (Array.isArray(v) && v[0] && typeof v[0] === "object")
                Object.keys(v[0]).forEach((x) =>
                  cases.push([`no ${k}[].${x}`, (s) => (s[k].forEach((y) => y && delete y[x]), s)]),
                );
            }
            for (const [name, f] of cases) {
              ACC = "old";
              lsSet("dk-acct", "old");
              lsSet("dk-state-old", JSON.stringify(f(JSON.parse(txt))));
              if (sheet.open) sheet.close();
              ui.sheet = null;
              tab = "today";
              S = fresh();
              const go = async (w, fn) => {
                n++;
                try {
                  await fn();
                  const m = document.body.innerText.match(
                    /.{0,30}(\bundefined\b|\bNaN\b|Invalid Date|\[object ).{0,30}/,
                  );
                  if (m) out.push([name, w, "says " + m[0]]);
                } catch (e) {
                  out.push([
                    name,
                    w,
                    e.message +
                      " " +
                      (e.stack || "")
                        .split("\n")
                        .slice(1, 3)
                        .map((x) => x.trim().split(" (")[0])
                        .join(" < "),
                  ]);
                }
              };
              await go("opening", boot);
              if (!S.setup) {
                out.push([name, "opening", "asks to set up again"]);
                continue;
              }
              for (const [t, g] of [
                ["today"],
                ["week", "days"],
                ["week", "cal"],
                ["week", "next"],
                ["week", "finish"],
                ["week", "shop"],
                ["week", "refresh"],
                ["journey", "overview"],
                ["journey", "time"],
                ["journey", "life"],
                ["journey", "school"],
                ["journey", "skills"],
                ["library"],
                ["stream"],
              ])
                await go(t + " " + (g || ""), () => {
                  tab = t;
                  if (g) ui.seg = { ...(ui.seg || {}), [t]: g };
                  render();
                });
              for (const m of ["profile", "folder", "hist", "jsub"])
                await go(m, () => {
                  openSheet({ mode: m, s: S.subjects[0] });
                });
            }
            return { out, n };
          },
          fs.readFileSync(path.join(DIR, f), "utf8"),
        );
        n += r.n;
        r.out.forEach(([name, w, m]) => {
          const key = name.replace(/\d{3,}/g, "#") + m.replace(/\d+/g, "#").slice(0, 60);
          if (seen[key]) return;
          seen[key] = 1;
          bad++;
          console.log(`olddata ${f} [${name}] ${w}: ${m.slice(0, 230)}`);
        });
        await p.close();
      }
    }),
  );
  console.log(bad ? `olddata: ${bad} faults` : `olddata ok, ${n} screens`);
  await b.close();
  if (bad) process.exitCode = 1;
})();
