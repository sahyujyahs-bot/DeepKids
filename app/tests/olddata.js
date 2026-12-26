/* A family that comes back after an app update, or whose saved data lost a piece, still opens everything. Takes families made by
   restless.js, removes each saved thing in turn (or half of what is inside it, or empties it), opens the app on what is left, and visits every main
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
  execFileSync("node", [path.join(__dirname, "restless.js"), "41", "1", "150"], {
    env: { ...process.env, U: URL, KEEP: DIR },
  });
}
(async () => {
  const b = await chromium.launch(),
    files = fs
      .readdirSync(DIR)
      .filter((f) => f.endsWith(".json"))
      .flatMap((f) => [0, 1, 2].map((part) => [f, part])); // each family in three parts, side by side
  let bad = 0,
    n = 0;
  const seen = {};
  await Promise.all(
    [0, 1, 2].map(async () => {
      for (let one; (one = files.shift()); ) {
        const [f, part] = one;
        const p = await b.newPage({ viewport: { width: 390, height: 800 } });
        p.setDefaultTimeout(400000);
        await p.route(
          (u) => u.hostname !== "127.0.0.1",
          (q) => q.abort(),
        );
        await p.goto(URL);
        const r = await p.evaluate(
          async ([txt, part]) => {
            const out = [];
            let n = 0;
            const full = JSON.parse(txt),
              cases = [["nothing", (s) => s]];
            for (const k of Object.keys(full)) {
              if (/^(setup|child|age|board|acct)$/.test(k)) continue;
              cases.push([`no ${k}`, (s) => (delete s[k], s)]);
              cases.push([`${k} null`, (s) => ((s[k] = null), s)]);
              const v = full[k];
              // (the parts of cross, tried, rs, wb and fx are always made together)
              if (v && typeof v === "object" && !Array.isArray(v) && !/^(cross|tried|rs|wb|fx)$/.test(k)) {
                const ks = Object.keys(v);
                cases.push([`half of ${k}`, (s) => (ks.forEach((x, i) => i % 2 && delete s[k][x]), s)]);
              }
            }
            for (const [name, f] of cases.filter((_, i) => i % 3 === part)) {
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
                  const m = (
                    document.getElementById("main").textContent + document.getElementById("sheet").textContent
                  ).match(/.{0,30}(\bundefined\b|\bNaN\b|Invalid Date|\[object ).{0,30}/);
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
              if (/ null$/.test(name)) continue; // the same as missing once it opens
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
          [fs.readFileSync(path.join(DIR, f), "utf8"), part],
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
