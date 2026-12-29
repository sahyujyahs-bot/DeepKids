/* A restless child with the phone: hundreds of taps anywhere, in any order, odd things typed in every box, Back, and the app
   closed and opened again at any moment. After every tap: no error, no broken words on the screen, something to tap, nothing typed
   is run as code; and after opening again, everything is as it was left. The same number always gives the same taps.
   node restless.js <first number> <how many> [taps]   (U=<app url>, W=<width>, H=<height>) */
const { chromium } = require("playwright");
const [A, N, TAPS] = [+process.argv[2] || 1, +process.argv[3] || 3, +process.argv[4] || 250];
const URL = process.env.U || "http://127.0.0.1:8777/app.html",
  T0 = Date.parse("2026-12-28T10:00:00+05:30");
const rng = (s) => () => ((s = (s * 48271) % 2147483647) & 0xffffff) / 0x1000000;
const ODD = [
  "<img src=x onerror=window.HURT=1>",
  "\"'><b onmouseover=window.HURT=1>x</b>",
  "अनु और मैं 🎈🦁",
  'O\'Brien & "Sons"',
  "a".repeat(400),
  "0",
  "-5",
  "99999999",
  "   ",
  "zoo on Saturday 5 pm",
  "31 February",
  "__proto__",
  "constructor",
  "volcano",
  "\\ ` ${1} %s %",
];
// these have checks of their own, and end the visit: signing out, deleting, bringing in a copy, buying
const LEAVE = /logout|delprof|wipe|signout|import|bringin|subscribe|buy|topup|gsign|google/i;
const FAMILIES = [
  { board: "combined", boards: [], subjects: ["sci"], ints: ["Space", "Cooking"] },
  { board: "combined", boards: [], subjects: ["sci"], unschool: true, ints: ["Birds", "Trains", "Music"] },
  { board: "ncert", boards: ["ncert"], subjects: ["math", "eng", "hin", "sci"], ints: ["Cricket"] },
  { board: "cambridge", boards: ["cambridge"], subjects: ["math", "sci"], ints: [] },
  { board: "nios", boards: ["nios"], subjects: ["math", "sci"], ints: ["Magnets"] },
];
const TARGETS =
  "button,[data-act],[data-fx],[data-tab],input,textarea,select,summary,[role=button],[data-seg],a[href^='#'],[data-pick]";
(async () => {
  const seeds = Array.from({ length: N }, (_, i) => A + i);
  let bad = 0,
    taps = 0;
  const kinds = {},
    has = (v) => (v && typeof v === "object" ? Object.values(v).some(has) : v !== undefined && v !== ""); // more than an empty shelf
  await Promise.all(
    [0, 1, 2].map(async () => {
      for (let sd; (sd = seeds.shift()); ) {
        const r = rng(sd * 7919),
          pick = (a) => a[Math.floor(r() * a.length)],
          fam = FAMILIES[sd % FAMILIES.length],
          l = 1 + Math.floor(r() * 5),
          b = await chromium.launch(),
          ctx = await b.newContext({
            viewport: { width: +process.env.W || 390, height: +process.env.H || 800 },
            timezoneId: "Asia/Kolkata",
          }),
          p = await ctx.newPage(),
          did = [];
        const say = (m) => {
          bad++;
          const key = m.replace(/\d+/g, "#").slice(0, 110);
          if ((kinds[key] = (kinds[key] || 0) + 1) <= 3)
            console.log(
              `restless ${sd} ${fam.unschool ? "unschool" : fam.board} L${l}: ${m}\n    after ${did.slice(-5).join(" > ")}`,
            );
        };
        p.on("pageerror", (e) =>
          say(
            "error: " +
              e.message.slice(0, 160) +
              " " +
              (e.stack || "")
                .split("\n")
                .slice(1, 4)
                .map((x) => x.trim().slice(0, 60))
                .join(" < "),
          ),
        );
        p.on("crash", () => say("the page crashed"));
        p.on("dialog", (d) => (r() < 0.6 ? d.accept("Anu") : d.dismiss()));
        await p.addInitScript((T0) => {
          const R = Date,
            at = R.now() - 0;
          window.Date = class extends R {
            constructor(...a) {
              a.length ? super(...a) : super(T0 + (R.now() - at));
            }
            static now() {
              return T0 + (R.now() - at);
            }
          };
          window.addEventListener("unhandledrejection", (e) =>
            setTimeout(() => {
              throw new Error("promise: " + (e.reason?.message || e.reason));
            }),
          );
          window.open = () => null;
        }, T0);
        await p.route(
          (u) => u.hostname !== "127.0.0.1",
          (q) => q.abort(),
        );
        ctx.on("page", (q) => q !== p && q.close().catch(() => {}));
        await p.goto(URL);
        await p.evaluate(
          ([fam, l]) => {
            ACC = "t1";
            lsSet("dk-acct", "t1");
            S = {
              ...fresh(),
              ...fam,
              child: "Anu",
              age: 5 + l,
              setup: true,
              levels: { math: l, eng: l, hin: l, sci: l },
              guide: { on: false },
              welcomed: 1,
            };
            commit();
          },
          [fam, l],
        );
        await p.reload();
        await p.waitForTimeout(500);
        for (let i = 0; i < TAPS; i++) {
          taps++;
          const x = r();
          try {
            if (x < 0.015) {
              // closed the way a phone closes it, with no time to finish anything
              const was = await p.evaluate(() => JSON.stringify(S));
              did.push("CLOSED");
              await p.reload();
              await p.waitForTimeout(450);
              const now = await p.evaluate(() => JSON.stringify(S)),
                o = JSON.parse(was),
                n = JSON.parse(now);
              // (what the app chooses by itself for the day is chosen again when Today is drawn)
              delete o.fx?.pos; // where a unit was open: moves as it opens again
              delete n.fx?.pos;
              for (const k of new Set([...Object.keys(o), ...Object.keys(n)]))
                if (
                  !/^(updatedAt|marks|seen|dev|main|mains|ux|games|jokeDays)/.test(k) &&
                  has(o[k]) &&
                  JSON.stringify(o[k]) !== JSON.stringify(n[k])
                )
                  say(
                    `opened again, "${k}" was ${JSON.stringify(o[k])?.slice(0, 160)} and is ${JSON.stringify(n[k])?.slice(0, 160)}`,
                  );
            } else if (x < 0.05) {
              did.push("BACK");
              await p.evaluate(() => history.back()).catch(() => {}); // on the first screen this leaves the app, and the call with it
              await p.waitForTimeout(300);
              if (!(await p.evaluate(() => typeof S !== "undefined").catch(() => false))) {
                await p.goto(URL); // left the app
                await p.waitForTimeout(400);
              }
            } else if (x < 0.12) {
              did.push("scroll");
              await p.mouse.wheel(0, Math.floor(r() * 1600) - 500);
              await p.waitForTimeout(30);
            } else {
              const t = await p.evaluate(
                ([TARGETS, z, leave]) => {
                  const no = new RegExp(leave, "i"),
                    L = [...document.querySelectorAll(TARGETS)].filter((e) => {
                      const q = e.getBoundingClientRect();
                      if (q.width < 4 || q.height < 4 || q.bottom < 2 || q.top > innerHeight - 2 || e.disabled)
                        return false;
                      if (no.test((e.dataset.act || "") + (e.dataset.fx || "") + (e.id || ""))) return false;
                      if (e.type === "file") return false;
                      const X = Math.min(innerWidth - 1, Math.max(1, q.left + q.width / 2)),
                        Y = Math.min(innerHeight - 1, Math.max(1, q.top + q.height / 2)),
                        h = document.elementFromPoint(X, Y);
                      return h && (h === e || e.contains(h) || h.contains(e));
                    });
                  if (!L.length) return null;
                  const e = L[Math.floor(z * L.length)],
                    q = e.getBoundingClientRect();
                  return {
                    x: Math.min(innerWidth - 1, Math.max(1, q.left + q.width / 2)),
                    y: Math.min(innerHeight - 1, Math.max(1, q.top + q.height / 2)),
                    n: `${e.dataset.act || e.dataset.fx || e.dataset.tab || e.id || e.className || e.tagName}${e.dataset.k ? ":" + e.dataset.k : ""} "${(e.innerText || e.value || e.getAttribute("aria-label") || "").trim().replace(/\s+/g, " ").slice(0, 24)}"`,
                    type:
                      e.tagName === "TEXTAREA" ||
                      (e.tagName === "INPUT" && /^(text|search|number|tel|email|)$/.test(e.type))
                        ? "text"
                        : e.tagName === "SELECT"
                          ? "select"
                          : "",
                  };
                },
                [TARGETS, r(), LEAVE.source],
              );
              if (!t) {
                say("nothing on the screen can be tapped");
                await p.reload();
                await p.waitForTimeout(400);
                continue;
              }
              did.push(t.n);
              if (t.type === "text") {
                const w = pick(ODD);
                did[did.length - 1] += " typed " + w.slice(0, 20);
                await p.mouse.click(t.x, t.y);
                await p.keyboard.insertText(w);
                if (r() < 0.6) await p.keyboard.press("Enter");
              } else if (t.type === "select") {
                await p.evaluate(
                  ([x, y, z]) => {
                    const s = document.elementFromPoint(x, y)?.closest("select");
                    if (!s?.options.length) return;
                    s.selectedIndex = Math.floor(z * s.options.length);
                    s.dispatchEvent(new Event("input", { bubbles: true }));
                    s.dispatchEvent(new Event("change", { bubbles: true }));
                  },
                  [t.x, t.y, r()],
                );
              } else await p.mouse.click(t.x, t.y, { clickCount: r() < 0.08 ? 2 : 1 });
              await p.waitForTimeout(r() < 0.15 ? 250 : 15);
            }
            const e = await p.evaluate(() => {
              const top = [...document.querySelectorAll("dialog[open]")].pop() || document.body,
                w = top.innerText || "",
                m = w.match(/.{0,40}(\bundefined\b|\bNaN\b|Invalid Date|\[object |\$\{|&(amp|lt|gt|quot|#39);).{0,40}/);
              return {
                word: m && !/\$\{1\}/.test(m[0]) && !/onerror|onmouse/.test(m[0]) ? m[0] : "",
                empty: w.trim().length < 12,
                hurt: window.HURT,
                wide: document.documentElement.scrollWidth - innerWidth,
              };
            });
            if (e.word) say("the screen says: " + e.word);
            if (e.empty) say("the screen is empty");
            if (e.wide > 2) say(`the page is ${e.wide} px wider than the screen`);
            if (e.hurt) {
              say("typed words ran as code");
              await p.evaluate(() => delete window.HURT);
            }
          } catch (e) {
            if (/Execution context|navigation/.test(e.message)) {
              await p.waitForTimeout(500);
              continue;
            }
            say("stuck: " + e.message.split("\n")[0].slice(0, 140));
            break;
          }
        }
        // the family this made, for olddata.js
        if (process.env.KEEP)
          require("fs").writeFileSync(`${process.env.KEEP}/${sd}.json`, await p.evaluate(() => JSON.stringify(S)));
        await b.close();
      }
    }),
  );
  console.log(
    bad ? `restless: ${bad} faults in ${taps} taps, ${Object.keys(kinds).length} kinds` : `restless ${taps} taps ok`,
  );
  if (bad) process.exitCode = 1;
})();
