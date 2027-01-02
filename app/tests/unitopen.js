/* A unit must open perfectly from anywhere: a library card, a "builds on" or "back to" link, a connected unit, Today, or
   straight by id. On a phone: it starts at the top, nothing is wider than the screen, nothing is scrolled sideways.
   Every unit is opened in turn at 360 px wide, because one long title or word can push a page wider. */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const W = +process.env.W || 360;
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: W, height: 740 } })).newPage(),
    errs = [];
  await p.addInitScript(() => {
    const T = new Date("2026-10-26T10:00:00+05:30").getTime(),
      D = Date;
    globalThis.Date = class extends D {
      constructor(...a) {
        super(...(a.length ? a : [T]));
      }
      static now() {
        return T;
      }
    };
  });
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) {
    await p.evaluate(() => {
      for (let i = 0; i < 12; i++) {
        const c = [...document.querySelectorAll('[data-oblvl$=":3"]')].find(
          (x) => x.getAttribute("aria-pressed") !== "true",
        );
        if (!c) break;
        c.click();
      }
    });
    const n = await p.$('[data-ob="next"]');
    if (!n) break;
    await n.click();
    await p.waitForTimeout(150);
  }
  await p.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
  });

  const t = [],
    check = (name, ok) => t.push((ok ? "ok   " : "FAIL ") + name);
  // what is wrong with the open unit page: not at the top, wider than the screen, or scrolled sideways
  const look = () =>
    p.evaluate((W) => {
      // a row meant to scroll sideways (the tab row, a strip of pictures) may run past the edge
      const inRow = (e, d) => {
        for (let x = e.parentElement; x && x !== d; x = x.parentElement)
          if (/auto|scroll|hidden/.test(getComputedStyle(x).overflowX) && x.scrollWidth > x.clientWidth) return true;
        return false;
      };
      const d = document.getElementById("fxDlg"),
        pg = d?.querySelector(".fxpage");
      if (!d?.open || !pg) return { shut: true };
      const wide = [...d.querySelectorAll("*")]
        .filter((e) => e.getBoundingClientRect().right > W + 1 && !inRow(e, d))
        .slice(0, 3)
        .map((e) => e.tagName.toLowerCase() + "." + String(e.className).split(" ")[0]);
      return {
        top: pg.scrollTop,
        sideways: pg.scrollLeft + d.scrollLeft + document.documentElement.scrollLeft,
        wide: wide.length ? wide.join(" ") : "",
        pageWide: document.documentElement.scrollWidth > W || pg.scrollWidth > pg.clientWidth + 1,
      };
    }, W);
  const ok = (r) => !r.shut && r.top === 0 && !r.sideways && !r.wide && !r.pageWide;
  const show = (r) => JSON.stringify(r);
  const ids = await p.evaluate(() => Object.keys(DATA.units));

  // 1. by id, from a page scrolled well down: the new unit starts at its top
  const id = await p.evaluate(() =>
    Object.keys(DATA.units).find((i) => DATA.units[i].links?.pre?.length && DATA.units[i].links?.wide?.length),
  );
  await p.evaluate((id) => fxOpen(id), id);
  await p.waitForTimeout(500);
  await p.evaluate(() => (document.querySelector("#fxDlg .fxpage").scrollTop = 1500));
  const to = await p.evaluate((id) => DATA.units[id].links.pre[0], id);
  await p.evaluate((to) => fxOpen(to, false, null), to);
  await p.waitForTimeout(500);
  let r = await look();
  check("a unit opened from a scrolled page starts at its top " + show(r), ok(r));

  // 2. a connected unit row, then the way back
  await p.evaluate(() => (document.querySelector("#fxDlg .fxpage").scrollTop = 1500));
  const row = await p.$('#fxDlg .menurow[data-fx="goto"]');
  if (row) {
    await row.scrollIntoViewIfNeeded();
    await row.click();
    await p.waitForTimeout(600);
    r = await look();
    check("a connected unit opens at its top and fits the screen " + show(r), ok(r));
    const back = await p.$('#fxDlg [data-fx="backunit"]');
    check("it has a way back", !!back);
    if (back) {
      const fits = await back.evaluate((e, W) => e.getBoundingClientRect().right <= W, W);
      check("the way-back link fits the screen", fits);
      await back.click();
      await p.waitForTimeout(600);
      r = await look();
      check("going back opens the unit at its top and fits the screen " + show(r), ok(r));
    }
  } else check("a connected unit row exists", false);

  // 3. the "builds on" link in the text
  const bo = await p.evaluate(() => {
    for (const i of Object.keys(DATA.units))
      if (/\.L[2-5]$/.test(i) && typeof fxEarlier === "function" && fxEarlier(DATA.units[i])) return i;
  });
  if (bo) {
    await p.evaluate((i) => fxOpen(i), bo);
    await p.waitForTimeout(500);
    const link = await p.$('#fxDlg .fxbuilds [data-fx="goto"]');
    if (link) {
      await p.evaluate(() => (document.querySelector("#fxDlg .fxpage").scrollTop = 800));
      await link.scrollIntoViewIfNeeded();
      await link.click();
      await p.waitForTimeout(600);
      r = await look();
      check("the 'builds on' link opens its unit at the top and fits the screen " + show(r), ok(r));
    }
  }

  // 4. the pages that list units: a click on any unit button there opens it at the top
  await p.evaluate(() => fxClose?.(true));
  await p.waitForTimeout(300);
  for (const tab of ["today", "library"]) {
    await p.click(`#nav [data-tab="${tab}"]`);
    await p.waitForTimeout(500);
    const btn = await p.$('[data-act="fxopen"]:visible');
    if (!btn) {
      t.push(`     (no unit button on ${tab})`);
      continue;
    }
    await btn.scrollIntoViewIfNeeded();
    await btn.click();
    await p.waitForTimeout(700);
    r = await look();
    check(`a unit opened from ${tab} starts at its top and fits the screen ${show(r)}`, ok(r));
    await p.evaluate(() => fxClose?.(true));
    await p.waitForTimeout(300);
  }

  // 5. every unit, opened by id
  const bad = [];
  let shut = 0;
  for (const i of ids) {
    await p.evaluate((i) => fxOpen(i), i);
    await p.waitForTimeout(40);
    const x = await look();
    if (x.shut) shut++;
    else if (!ok(x)) bad.push(i + " " + show(x));
  }
  check(
    `all ${ids.length} units open at the top and fit a ${W}px screen` + (bad.length ? ` (${bad.length} do not)` : ""),
    !bad.length,
  );
  t.push(`     ${shut} unit(s) did not open at all (locked for this family)`);
  bad.slice(0, 12).forEach((x) => t.push("     " + x));
  // 6. every part of every unit, opened in turn: a card must never push the page wider than the screen
  const wideParts = [];
  for (const i of ids) {
    const n = await p.evaluate((i) => {
      fxOpen(i);
      return document.querySelectorAll("#fxDlg .fxpart").length;
    }, i);
    for (let k = 0; k < n; k++) {
      const r = await p.evaluate((k) => {
        document.querySelectorAll("#fxDlg .fxpart")[k]?.querySelector("[data-fx]")?.click();
        const pg = document.querySelector("#fxDlg .fxpage");
        return pg ? pg.scrollWidth - pg.clientWidth : 0;
      }, k);
      if (r > 1) {
        wideParts.push(`${i} part ${k + 1} is ${r}px too wide`);
        break;
      }
    }
  }
  check(
    `every part of all ${ids.length} units fits a ${W}px screen` +
      (wideParts.length ? ` (${wideParts.length} do not)` : ""),
    !wideParts.length,
  );
  wideParts.slice(0, 12).forEach((x) => t.push("     " + x));
  // 7. every step of every unit shows its note for the parent, and fits the screen with its folded lines open
  const steps = { notes: 0, lost: [], wide: [] };
  for (const i of ids) {
    const r = await p.evaluate(async (i) => {
      await fxOpen(i);
      const pg = document.querySelector("#fxDlg .fxpage"),
        out = { notes: 0, lost: [], wide: [] };
      for (const kind of ["activities", "experiments", "games", "projects", "challenges"])
        for (const x of FXU[kind] || []) {
          const box = document.createElement("div");
          box.innerHTML = fxFlowCards(FXU, kind, x)
            .filter((c) => c.step)
            .map((c) => `<section class="fxc" data-step="${c.step.id}">${c.html}</section>`)
            .join("");
          box.querySelectorAll("details").forEach((d) => (d.open = true));
          pg.append(box);
          for (const s of x.flow.filter((s) => s.parent)) {
            out.notes++;
            const card = box.querySelector(`[data-step="${s.id}"]`);
            const shown = [...card.querySelectorAll("details p")].map((e) => e.textContent);
            if (!s.parent.split("\n\n").every((t) => shown.includes(t))) out.lost.push(`${i} ${x.id}.${s.id}`);
          }
          if (pg.scrollWidth > pg.clientWidth + 1) out.wide.push(`${i} ${x.id}`);
          box.remove();
        }
      return out;
    }, i);
    steps.notes += r.notes;
    steps.lost.push(...r.lost);
    steps.wide.push(...r.wide);
  }
  check(`${steps.notes} notes for the parent are all shown`, steps.notes && !steps.lost.length);
  check(`every step fits a ${W}px screen with its folded lines open`, !steps.wide.length);
  [...steps.lost.slice(0, 8), ...steps.wide.slice(0, 8)].forEach((x) => t.push("     " + x));
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const n = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(n ? `unitopen: ${n} problem(s)` : "unitopen: all ok");
  await b.close();
  process.exit(n ? 1 : 0);
})();
