/* Time passing: the app left open past midnight, a family away for months, and one that does everything planned, every day, for a
   school year, until lessons run out. No error, no broken words, nothing finished comes back, today is always today.
   node longtime.js <app url>   (ONLY=ncert, cambridge, nios, own or unschool runs one family) */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html",
  T0 = Date.parse("2026-12-28T10:00:00+05:30"),
  WAYS = ["ncert", "cambridge", "nios", "own", "unschool"].filter((w) => !process.env.ONLY || w === process.env.ONLY);
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  await Promise.all(
    [0, 1, 2].map(async () => {
      for (let way; (way = WAYS.shift()); ) {
        const p = await b.newPage({ viewport: { width: 390, height: 800 }, timezoneId: "Asia/Kolkata" }),
          errs = [];
        p.setDefaultTimeout(300000);
        p.on("pageerror", (e) => errs.push("page error: " + e.message));
        await p.route(
          (u) => u.hostname !== "127.0.0.1",
          (q) => q.abort(),
        );
        await p.addInitScript((t0) => {
          const D = Date;
          window.__T = t0;
          window.Date = class extends D {
            constructor(...a) {
              super(...(a.length ? a : [window.__T]));
            }
            static now() {
              return window.__T;
            }
          };
        }, T0);
        await p.goto(URL);
        const r = await p.evaluate(
          ([way, T0, days]) => {
            const out = [],
              own = way === "own" || way === "unschool",
              say = (w, m) => out.length < 12 && !out.some((x) => x.endsWith(m)) && out.push(w + ": " + m);
            ACC = "t";
            S = {
              ...fresh(),
              child: "Anu",
              setup: true,
              board: own ? "combined" : way,
              boards: [],
              unschool: way === "unschool",
              subjects: own ? ["sci"] : ["math", "eng", "hin", "sci"],
              levels: { math: 4, eng: 4, hin: 4, sci: 4 },
              guide: { on: false },
              welcomed: 1,
              start: "2026-12-28",
              since: "2026-12-28",
            };
            ["Animals", "Space"].forEach(addInterest);
            const look = (w) => {
                const m = document
                  .getElementById("main")
                  .textContent.match(/.{0,30}(\bundefined\b|\bNaN\b|Invalid Date|\[object ).{0,30}/);
                if (m) say(w, "says " + m[0]);
              },
              screens = (w) => {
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
                  ["journey", "school"],
                  ["journey", "history"],
                  ["library"],
                  ["stream"],
                ])
                  try {
                    tab = t;
                    if (g) ui.seg = { ...(ui.seg || {}), [t]: g };
                    render();
                    look(`${w} ${t} ${g || ""}`);
                  } catch (e) {
                    say(`${w} ${t} ${g || ""}`, e.message + " " + (e.stack || "").split("\n")[1]?.trim());
                  }
                tab = "today";
              };
            const done = new Set(),
              t1 = performance.now();
            let empty = 0;
            for (let d = 0; d < days; d++) {
              window.__T = T0 + d * 864e5 + (d > 150 ? 100 * 864e5 : 0); // after 150 days, 100 days away
              try {
                render();
                if (today !== iso(new Date())) say("day " + d, `today is ${today}, the clock says ${iso(new Date())}`);
                look("day " + d);
                const ks = [
                  ...new Set(
                    dayPlan(today)
                      .filter((i) => i.kind === "lesson" && !i.done)
                      .map((i) => i.u.k),
                  ),
                ];
                ks.forEach((k) => done.has(k) && say("day " + d, k + " came back after it was finished"));
                if (!ks.length) empty++;
                ks.forEach((k) => {
                  const u = unitBy(k),
                    b = document.createElement("button");
                  b.dataset.k = k;
                  if (u.board === "unit") {
                    fxSt().done[u.c.unit] = { ...fxSt().done[u.c.unit], "unit:man": today };
                    commit();
                  } else ACT.cpdone(b, { target: b, preventDefault() {} }, "cpdone", k);
                  done.add(k);
                });
              } catch (e) {
                say("day " + d, e.message + " " + (e.stack || "").split("\n")[1]?.trim());
              }
              if (d % 50 === 49 || d === 151) screens("day " + d);
            }
            const size = JSON.stringify(S).length;
            return {
              out,
              info: `${done.size} lessons done, ${empty} days without one, levels ${JSON.stringify(S.levels)}, saved ${Math.round(size / 1024)} KB, ${Math.round((performance.now() - t1) / 1000)}s`,
            };
          },
          [way, T0, +process.env.DAYS || 300],
        );
        // a window left open overnight: the first tap in the morning belongs to the new day
        const late = await p.evaluate(() => {
          openSheet({ mode: "parent" });
          const eve = today;
          window.__T += 864e5;
          document.getElementById("sheetBody").click();
          return today === eve ? "a tap the next morning still counted for " + eve : "";
        });
        if (late) r.out.push(late);
        const all = [...r.out, ...new Set(errs)];
        bad += all.length;
        console.log(`longtime ${way}: ${all.length ? "FAIL" : "ok"} (${r.info})`);
        all.forEach((x) => console.log("  " + x.slice(0, 260)));
        await p.close();
      }
    }),
  );
  await b.close();
  if (bad) process.exitCode = 1;
})();
