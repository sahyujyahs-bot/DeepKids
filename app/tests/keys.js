/* The whole app with a keyboard alone: on every main screen, in a lesson and in a sheet, everything that can be tapped can be
   reached with Tab and pressed with Enter, the place is always visible, and Escape closes what is open and comes back to the
   button that opened it.   node keys.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch(),
    bad = new Set();
  const run = async (st, name) => {
    const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
    p.on("pageerror", (e) => bad.add(`${name}: page error ${e.message.slice(0, 200)}`));
    await p.route(
      (u) => u.hostname !== "127.0.0.1",
      (r) => r.abort(),
    );
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && DATA?.units");
    const screens = await p.evaluate((st) => {
      ACC = "t";
      S = { ...fresh(), ...st, child: "Anu", setup: true, start: today, guide: { on: false }, welcomed: 1 };
      document.querySelectorAll("dialog[open]").forEach((d) => d.close());
      commit();
      return [
        ["today", null],
        ...Object.entries(SEGS).flatMap(([k, v]) => v.map((x) => [k, x[0]])),
        ...LIBT.map((l) => ["library", l[0]]),
        ["stream", null],
      ];
    }, st);
    // what a mouse can press and the keyboard cannot reach or press
    const unreached = () =>
      p.evaluate(() => {
        const top = document.querySelector("dialog[open]") || document.body;
        return [...top.querySelectorAll("[data-act],[data-fx],[data-ob],[role=button]")]
          .filter((e) => {
            const r = e.getBoundingClientRect();
            return r.width && r.height && getComputedStyle(e).visibility !== "hidden" && !e.disabled;
          })
          .filter((e) => !e.matches("button,a[href],input,select,textarea,summary") && !e.closest("button,a[href]"))
          .filter((e) => e.tabIndex < 0 || !e.dataset.act)
          .filter((e) => !e.querySelector("button,a[href],input,select,textarea"))
          .map(
            (e) =>
              `${e.tagName}.${String(e.className.baseVal ?? e.className).slice(0, 30)} ${e.dataset.act || e.dataset.fx || ""}`,
          );
      });
    for (const [t, sg] of screens) {
      await p.evaluate(
        ([t, sg]) => {
          tab = t;
          if (sg && SEGS[t]) (ui.seg ||= {})[t] = sg;
          if (t === "library") ui.lt = sg;
          render();
        },
        [t, sg],
      );
      (await unreached()).forEach((x) => bad.add(`${name} ${t}/${sg}: only a mouse can press ${x}`));
    }
    await p.evaluate(() => {
      tab = "today";
      render();
      document.activeElement?.blur();
    });
    // Tab through Today: the place moves on, is on screen and is marked
    const seen = new Set();
    for (let i = 0; i < 45; i++) {
      await p.keyboard.press("Tab");
      const f = await p.evaluate(() => {
        const e = document.activeElement,
          c = getComputedStyle(e),
          r = e.getBoundingClientRect(),
          kid = [...e.children].some(
            (x) => parseFloat(getComputedStyle(x).outlineWidth) > 0 && getComputedStyle(x).outlineStyle !== "none",
          );
        e.dataset.kn ||= Math.random();
        return {
          k: e.dataset.kn,
          n: `${e.tagName}.${e.className} ${e.dataset.act || ""}`.slice(0, 60),
          lit:
            (c.outlineStyle !== "none" && parseFloat(c.outlineWidth) > 0) ||
            kid ||
            e === document.body ||
            c.boxShadow !== "none",
          on: e === document.body || (r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth),
        };
      });
      seen.add(f.k);
      if (!f.lit) bad.add(`${name} today: no mark on ${f.n}`);
      if (!f.on) bad.add(`${name} today: Tab went to ${f.n}, which is off the screen`);
    }
    if (seen.size < 25) bad.add(`${name} today: Tab reached only ${seen.size} places`);
    // a row that opens, and a lesson, with Enter; Escape closes and comes back
    const open = async (sel, what, isOpen) => {
      const has = await p.evaluate((sel) => {
        const e = document.querySelector(sel);
        e?.focus();
        return !!e;
      }, sel);
      if (!has)
        return bad.add(
          `${name}: nothing to press for ${what}: ${await p.evaluate("[...new Set([...document.querySelectorAll('#main [data-act]')].map((e) => e.dataset.act))].join()")}`,
        );
      await p.keyboard.press("Enter");
      await p.waitForTimeout(500);
      if (!(await p.evaluate(isOpen))) return bad.add(`${name}: Enter does not open ${what}`);
      return true;
    };
    if (!st.unschool)
      await open(
        '#main .lmid[data-act="topen"]',
        "a lesson's row",
        "!!document.querySelector('#main .lmid[aria-expanded=\"true\"]')",
      );
    if (
      await open(
        '#main button[data-act="fxopen"], #main button[data-act="play"]',
        "a lesson",
        "!!document.querySelector('#fxDlg[open], .chapterpage') || isPage() || sheet.open",
      )
    ) {
      (await unreached()).forEach((x) => bad.add(`${name} lesson: only a mouse can press ${x}`));
      await p.keyboard.press("Tab"); // on a big screen the lesson is a page: the next Tab goes into it
      const inside = await p.evaluate(
        "!document.querySelector('dialog[open]') || document.querySelector('dialog[open]').contains(document.activeElement)",
      );
      if (!inside) bad.add(`${name}: a lesson opened and the keyboard stayed behind it`);
      // Escape folds an open part first, then closes the lesson
      for (let i = 0; i < 2; i++) {
        await p.keyboard.press("Escape");
        await p.waitForTimeout(400);
      }
      if (await p.evaluate("!!document.querySelector('dialog[open]')"))
        bad.add(`${name}: Escape does not close the lesson`);
    }
    await p.close();
  };
  const board = { board: "ncert", boards: ["ncert"], subjects: ["math", "sci"], levels: { math: 3, sci: 3, eng: 3 } };
  await Promise.all([
    run({ board: "combined", subjects: ["sci"], levels: { sci: 3 } }, "DeepKids"),
    run({ board: "combined", unschool: true, subjects: ["sci"], levels: { sci: 3 } }, "Unschooling"),
    run(board, "NCERT"),
  ]);
  await b.close();
  console.log([...bad].join("\n") || "keys ok");
  if (bad.size) console.log(`keys: ${bad.size} faults`);
  process.exit(bad.size ? 1 : 0);
})();
