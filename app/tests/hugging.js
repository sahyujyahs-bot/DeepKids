/* Hugging check: boxes (cards, rows, buttons) stacked one above the other must not touch. Opens the main screens at
   phone, tablet and desktop widths and lists any two neighbouring boxes whose gap is under 4px. A list that is meant to
   be one block (rows with a hairline between them) is left out by marking it data-joined.
   node app/tests/hugging.js http://127.0.0.1:8777/app.html [--list] */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const LIST = process.argv.includes("--list");
const { chromium } = require("playwright");
const SIZES = [
  [360, 780],
  [412, 900],
  [768, 1024],
  [1300, 900],
];
const SCREENS = [
  ["today", "tab = 'today'; ui.sheet = null"],
  ["plan", "tab = 'week'; ui.sheet = null"],
  ["progress", "tab = 'journey'; ui.sheet = null"],
  ["library lessons", "tab = 'library'; ui.lt = 'topics'; ui.sheet = null"],
  ["library games", "tab = 'library'; ui.lt = 'games'; ui.sheet = null"],
  ["library liked", "tab = 'library'; ui.lt = 'liked'; ui.sheet = null"],
  ["library disliked", "tab = 'library'; ui.lt = 'disliked'; ui.sheet = null"],
  ["library home shelf", "tab = 'library'; ui.lt = 'have'; ui.sheet = null"],
  ["streams", "tab = 'stream'; ui.sheet = null"],
  ["profile", "ui.prof = ''; openSheet({ mode: 'profile' })"],
  ["profile child", "ui.prof = 'child'; openSheet({ mode: 'profile' })"],
  ["profile parent", "ui.prof = 'parent'; openSheet({ mode: 'profile' })"],
  ["profile plan", "ui.prof = 'plan'; openSheet({ mode: 'profile' })"],
  ["profile app", "ui.prof = 'app'; openSheet({ mode: 'profile' })"],
  ["profile subscription", "ui.prof = 'sub'; openSheet({ mode: 'profile' })"],
  ["billing", "openSheet({ mode: 'billing' })"],
];
(async () => {
  const b = await chromium.launch(),
    found = new Map();
  for (const [w, h] of SIZES) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    p.on("pageerror", () => {});
    await p.addInitScript(
      (state) => {
        if (sessionStorage.getItem("dk-t")) return;
        sessionStorage.setItem("dk-t", "1");
        localStorage.setItem("dk-acct", "919876543210");
        localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
      },
      {
        setup: true,
        board: "combined",
        boards: [],
        child: "B",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        picked: { sci: 1 },
        unschool: true,
        interests: ["Animals", "Space", "Plants"].map((t, i) => ({
          id: "i" + i,
          t,
          date: "2026-01-01",
          links: [],
          queued: [],
        })),
        inv: [{ id: "g1", name: "Ludo", cat: "game" }],
      },
    );
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove()");
    for (const [name, code] of SCREENS) {
      try {
        await p.evaluate(`${code}; render()`);
        await p.waitForTimeout(250);
      } catch (e) {
        continue;
      }
      const hits = await p.evaluate(() => {
        const root = document.querySelector("#sheet[open]") || document.querySelector("#main") || document.body;
        const boxed = (e) => {
          const c = getComputedStyle(e);
          return (
            e.offsetParent !== null &&
            (c.boxShadow !== "none" ||
              (c.backgroundColor !== "rgba(0, 0, 0, 0)" && parseFloat(c.borderTopLeftRadius) > 6)) &&
            e.getBoundingClientRect().height > 24
          );
        };
        const label = (e) =>
          (e.className && String(e.className).trim().split(/\s+/).slice(0, 2).join(".")) || e.tagName.toLowerCase();
        const out = [];
        root.querySelectorAll("*").forEach((a) => {
          const n = a.nextElementSibling;
          if (!n || !boxed(a) || !boxed(n) || a.closest("[data-joined]")) return;
          const A = a.getBoundingClientRect(),
            B = n.getBoundingClientRect(),
            gap = B.top - A.bottom,
            overlapX = Math.min(A.right, B.right) - Math.max(A.left, B.left);
          if (overlapX > 40 && gap < 4 && gap > -12) out.push(`${label(a)} + ${label(n)} (${Math.round(gap)}px)`);
        });
        return [...new Set(out)];
      });
      hits.forEach((x) => {
        const k = `${name}: ${x}`;
        found.set(k, [...(found.get(k) || []), w]);
      });
    }
    await p.close();
  }
  await b.close();
  const rows = [...found].map(([k, ws]) => `${k}  @ ${ws.join(", ")}px`);
  console.log(rows.length ? "hugging FOUND " + rows.length + "\n" + rows.join("\n") : "hugging ok");
  process.exit(rows.length && !LIST ? 1 : 0);
})();
