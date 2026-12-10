/* Polish a first-time family would notice: no repeated words on "Have ready", the walkthrough's highlight follows its part,
   a board that starts a subject later starts it there, Settings opens quickly (a slow group is built when opened), the track
   switch and the tab bars fit on a desktop, a part opened low on the screen comes up, and IAm can be tucked away and brought back. */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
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
  await p.click('[data-b="combined"]');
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
  }); // walkthrough off: guide.js tests it

  const t = [],
    check = (name, ok) => t.push((ok ? "ok   " : "FAIL ") + name);
  // 1. "Have ready" says each thing once, and an amount the item already gives is not said again
  const dup = await p.evaluate(async () => {
    const bad = [];
    for (const id of Object.keys(DATA.units)) {
      const u = await fxLoad(id),
        it = unitBy("unit|" + id);
      for (let n = 1; n <= 3; n++)
        fxPrep(it, n).forEach((x) => {
          if (/\)\s\([^()]*\)$/.test(x.task)) bad.push(id + ": " + x.task.slice(0, 70));
        });
    }
    return bad;
  });
  check("no 'Have ready' item repeats its amount in a second bracket (" + dup.length + ")", dup.length === 0);
  // 2. a board that starts a subject later starts it there
  const bd = await p.evaluate(() => {
    startOnboarding();
    const d = ob.d;
    d.board = "ncert";
    d.boards = ["ncert"];
    d.subjects = ["math", "sci"];
    d.levels = { ...d.levels, sci: 2 };
    d.picked = { math: 1, sci: 1 };
    d.child = "Kid";
    d.age = 7;
    document.getElementById("obName") ? (document.getElementById("obName").value = "Kid") : 0;
    obNext();
    return {
      sci: S.levels.sci,
      ncert: [...new Set(DATA.items.filter((u) => u.board === "ncert" && u.subj === "sci").map((u) => u.level))]
        .sort()
        .join(),
    };
  });
  check("NCERT Science (Classes " + bd.ncert + ") picked at Class 2 starts at Class 3", bd.sci === 3);
  await p.evaluate(() => {
    S.guide = { on: false };
    S.board = "combined";
    S.boards = [];
    S.levels = { math: 3, eng: 1, hin: 1, sci: 3 };
    S.subjects = ["math", "sci"];
    S.setup = true;
    commit();
    location.reload;
  });
  // 3. Settings opens without building the slow group; it is built when the group opens, and the sheet keeps its name
  await p.evaluate(() => {
    ui.prof = "app";
    openSheet({ mode: "profile" });
  });
  await p.waitForTimeout(500);
  const st = await p.evaluate(() => {
    const g = document.querySelector('.sgrp[data-lazy="rem"]');
    const before = g ? g.querySelector(".sgbody").innerHTML.length : -1;
    if (g) g.open = true;
    return { lazy: !!g, before };
  });
  await p.waitForTimeout(600);
  const st2 = await p.evaluate(() => ({
    after: document.querySelector('.sgrp[data-lazy="rem"] .sgbody')?.innerHTML.length,
    title: document.querySelector("#sheetTitle, .sheettitle, dialog[open] h2")?.textContent || "",
  }));
  check(
    "the Reminders group is built when it is opened (" + st.before + " -> " + st2.after + ")",
    st.lazy && st.before === 0 && st2.after > 200,
  );
  await p.evaluate(() => document.querySelector("dialog[open]")?.close());
  // 4. desktop: the track switch and the tab bars fit
  await p.setViewportSize({ width: 1280, height: 800 });
  await p.evaluate(() => {
    tab = "library";
    render();
  });
  await p.waitForTimeout(600);
  const fit = await p.evaluate(() => {
    const out = {},
      seg = document.querySelector(".pick.t .seg");
    if (seg) {
      const r = seg.getBoundingClientRect();
      out.track = [...seg.querySelectorAll("button")].every(
        (b) => b.getBoundingClientRect().right <= r.right + 1 && b.scrollWidth <= b.clientWidth + 1,
      );
    }
    const m = document.querySelector(".segmain");
    if (m) {
      const r = m.getBoundingClientRect();
      out.tabs = [...m.querySelectorAll("button")].every((b) => b.getBoundingClientRect().right <= r.right + 1);
    }
    return out;
  });
  check("the track switch shows both choices whole", fit.track === true);
  check("the page's tabs all show on a desktop", fit.tabs === true);
  // 5. the walkthrough's highlight follows its part when the page moves
  await p.evaluate(() => {
    S.guide = { on: true, seen: {} };
    tab = "today";
    render();
  });
  await p.waitForTimeout(1500);
  const ring = await p.evaluate(async () => {
    const gap = () =>
      Math.abs(
        document.querySelector(".ghole").getBoundingClientRect().top +
          6 -
          document.querySelector(".thero").getBoundingClientRect().top,
      );
    if (!document.querySelector(".ghole")) return "no guide";
    const sp = document.createElement("div");
    sp.style.height = "90px";
    document.querySelector(".thero").before(sp);
    await new Promise((r) => setTimeout(r, 900));
    return Math.round(gap());
  });
  check("the highlight stays on its part when the page shifts (" + ring + ")", typeof ring === "number" && ring <= 12);
  await p.evaluate(() => document.getElementById("guide")?.remove());
  await p.evaluate(() => {
    ui.guide = null;
    S.guide = { on: false };
  });
  await p.setViewportSize({ width: 400, height: 800 });
  // 6. a part opened low on the screen comes up
  await p.evaluate((id) => fxOpen(id), "sci.materials.magnetic-materials.L3");
  await p.waitForTimeout(900);
  const low = await p.evaluate(() => {
    const row = [...document.querySelectorAll("#fxDlg .fxpart")][12];
    row.scrollIntoView({ block: "end" });
    (row.querySelector("[data-fx=sec]") || row.querySelector("summary") || row).click();
    return true;
  });
  await p.waitForTimeout(1200);
  const seen = await p.evaluate(() => {
    const c = document.querySelector("#fxDlg .fxpart.open .fxc") || document.querySelector("#fxDlg .fxpart.open");
    const r = c.getBoundingClientRect();
    return r.top < innerHeight * 0.8 && r.top > 0;
  });
  check("a part opened low on the screen comes up into view", low && seen);
  await p.evaluate(() => fxClose());
  // 7. IAm can be tucked away, stays tucked, and the badge brings him back
  await p.evaluate(() => {
    tab = "today";
    render();
  });
  await p.waitForTimeout(500);
  await p.click("#fxFab .iamx");
  await p.waitForTimeout(300);
  const m1 = await p.evaluate(() => ({
    min: document.getElementById("fxFab").classList.contains("min"),
    saved: S.iamMin,
    chat: !!document.getElementById("fxChat")?.open,
  }));
  await p.click("#fxFab");
  await p.waitForTimeout(300);
  const m2 = await p.evaluate(() => ({
    min: document.getElementById("fxFab").classList.contains("min"),
    saved: S.iamMin,
    chat: !!document.getElementById("fxChat")?.open,
  }));
  check("IAm tucks into a badge (kept), without opening the chat", m1.min && m1.saved === 1 && !m1.chat);
  check("the badge brings him back, without opening the chat", !m2.min && m2.saved === 0 && !m2.chat);
  // 8. Morning prep: everything in one list by where to find it, each thing once, a believable time, and a brief that fits the day
  const pr = await p.evaluate(async () => {
    document.querySelectorAll("canvas").forEach((c) => c.remove());
    openSheet({ mode: "prep", date: today, when: "am" });
    await new Promise((r) => setTimeout(r, 2500));
    const body = document.getElementById("sheetBody"),
      rows = [...body.querySelectorAll(".shoprow b")].map((b) => b.textContent.trim().toLowerCase()),
      mins = +(body.textContent.match(/about (\d+) min/) || [])[1];
    return {
      groups: [...body.querySelectorAll("section.card h3.fs5")].map((h) => h.textContent.trim()),
      rows: rows.length,
      unique: new Set(rows).size === rows.length,
      mins,
      briefs: body.querySelectorAll(".prepbrief section").length,
      // every brief says what today holds; the opening question is there when the lesson has one written (a unit's hook,
      // a chapter's parent guide), which most board chapters do not have yet
      asks: [...body.querySelectorAll(".prepbrief")].every(
        (e) =>
          /Today:/.test(e.textContent) && (!unitBy(e.dataset.k)?.c?.x?.guide || /Start by asking:/.test(e.textContent)),
      ),
      noOld: !/Parent guide|Gather:/.test(body.textContent),
    };
  });
  check(
    "the prep list is grouped by where to find things (" + pr.groups.join(", ") + ")",
    pr.groups.length >= 2 && pr.rows > 3,
  );
  check("each thing is on the list once, with no 'Gather:' or generic parent guide", pr.unique && pr.noOld);
  check("the time is believable (" + pr.mins + " min, not hours)", pr.mins > 0 && pr.mins <= 45);
  check("every lesson of the day has its own brief (" + pr.briefs + ")", pr.briefs >= 1 && pr.asks);
  // 9. study time is counted without lunch, breaks and the refresher
  const df = await p.evaluate(() => {
    const keep = [S.subjects, S.hpd, S.days];
    S.subjects = ["math", "sci", "eng"];
    S.hpd = { math: 1, sci: 1, eng: 1 };
    S.days = { math: [0, 1, 2, 3, 4, 5, 6], sci: [0, 1, 2, 3, 4, 5, 6], eng: [0, 1, 2, 3, 4, 5, 6] };
    const f = dayFit();
    [S.subjects, S.hpd, S.days] = keep;
    return f;
  });
  check(
    "three 1-hour subjects are 3 h 15 min of study (with the warm-up), not more (" + df.need + ")",
    df.need === 195,
  );
  check("the day's room for study has lunch and breaks taken out (" + df.have + ")", df.have === 540 - 45 - 3 * 15);
  // 10. skipping a lesson brings it back; picking another unit first lets it come back when that one is done
  const sk = await p.evaluate(() => {
    const s = "math",
      first = () => schedule(s, 8)[0],
      reset = () => {
        S.skips = {};
        S.next = { ...(S.next || {}), [s]: [] };
        _sess = null;
        _planMemo = null;
      };
    reset();
    const k1 = first().u.k;
    S.skips[today + "|" + s] = true;
    _sess = null;
    const r = {
      notToday:
        !dayPlan(today).some((i) => i.kind === "lesson" && i.s === s) &&
        first().u.k === k1 &&
        first().n === 1 &&
        first().date > today,
    };
    reset();
    // by now the family is on a board, so the plan holds chapters: pick any other one that is not done
    const u2 = plannedUnits(s).filter((u) => u.k !== k1 && rank[statusOf(u.k)] < 2)[1];
    S.next[s] = [u2.k];
    _sess = null;
    r.pickedFirst = first().u.k === u2.k;
    const was = S.progress[u2.k];
    S.progress[u2.k] = { ...was, status: "completed" };
    _sess = null;
    r.backAfter = first().u.k === k1;
    if (was) S.progress[u2.k] = was;
    else delete S.progress[u2.k];
    reset();
    return r;
  });
  check("'Not today' moves the same lesson to the next lesson day", sk.notToday);
  check("a unit picked instead goes first", sk.pickedFirst);
  check("the skipped unit is back as soon as the picked one is done", sk.backAfter);
  if (errs.length) check("no page errors " + errs.slice(0, 2).join(" | "), false);
  console.log(t.join("\n"));
  const bad = t.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `polish: ${bad} problem(s)` : "polish: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
