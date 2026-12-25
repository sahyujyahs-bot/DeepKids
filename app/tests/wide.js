/* The tablet and laptop layouts: the side menu with a page's own sections, Today with the chosen thing beside the day, the
   week board, the Library's look inside, the sky, and a lesson in columns with IAm beside it.
     node app/tests/wide.js http://127.0.0.1:8765/app.html */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const STATE = {
  setup: true,
  board: "combined",
  boards: [],
  child: "Lir",
  age: 8,
  subjects: ["sci"],
  levels: { sci: 3 },
  picked: { sci: 1 },
  aiPlan: "on",
};
let bad = 0;
const say = (ok, what, more) => {
  if (!ok) bad++;
  console.log(`${ok ? "ok  " : "FAIL"} ${what}${ok ? "" : " " + JSON.stringify(more ?? "")}`);
};
const tidy = () => {
  const out = [],
    page = document.querySelector("#fxDlg[open] .fxpage") || document.documentElement;
  if (page.scrollWidth > page.clientWidth + 1) out.push("wider than its place");
  for (const e of document.querySelectorAll("button"))
    if (e.offsetWidth && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX !== "visible")
      out.push("cut: " + e.innerText.trim());
  return out;
};
async function open(b, width, height) {
  const p = await b.newPage({ viewport: { width, height } });
  p.on("pageerror", (e) => say(false, `${width}: no errors`, e.message));
  await p.route(
    (u) => !["localhost", "127.0.0.1"].includes(u.hostname),
    (r) => r.abort(),
  );
  await p.addInitScript((s) => {
    localStorage.setItem("dk-acct", "919876543210");
    localStorage.setItem("dk-state-919876543210", JSON.stringify(s));
  }, STATE);
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup");
  await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove(); render()");
  return p;
}
const seen = (p, sel) => p.locator(sel).first().isVisible();
async function lesson(b, w, h) {
  const p = await open(b, w, h),
    at = `${w} x ${h}`,
    id = await p.evaluate(
      () =>
        dayPlan(today)
          .concat(dayPlan(addDays(today, 3)))
          .find((i) => i.u?.c?.unit)?.u.c.unit,
    );
  await p.evaluate((x) => fxOpen(x), id || "sci.what-is-life.signs-of-life.L3");
  await p.waitForSelector("#fxDlg[open] .fxplan li button");
  await p.waitForTimeout(1200);
  say(
    (await p.locator(".fxplan .seg button").allInnerTexts()).join() === "The path,Optional,All parts",
    `${at}: the three tabs stand over the lesson's parts`,
  );
  say(await seen(p, ".fxgo [data-fx=tutor]"), `${at}: "Have IAm teach me" is beside Start`);
  say(await seen(p, ".tutoffer"), `${at}: IAm offers to teach when the lesson opens`);
  say(!(await p.evaluate(tidy)).length, `${at}: the lesson's front page fits`, await p.evaluate(tidy));
  const n = await p.locator(".fxplan li button").count();
  await p.click(".fxplan .seg button >> nth=2");
  say((await p.locator(".fxplan li button").count()) > n, `${at}: All parts lists more`);
  await p.click(".fxplan .seg button >> nth=0");
  await p.locator(".fxplan li button").nth(1).click();
  await p.waitForTimeout(500);
  const one = await p.evaluate(() => ({
    open: [...document.querySelectorAll(".fxpart")].filter((e) => e.offsetHeight).length,
    title: document.querySelector(".fxplan .now span").textContent,
    y: document.querySelector(".fxpart.open").getBoundingClientRect().top,
  }));
  say(one.open === 1 && one.y < 200, `${at}: a part opens alone in the middle`, one);
  say(!(await p.evaluate(tidy)).length, `${at}: an open part fits`, await p.evaluate(tidy));
  if (w >= 1200) {
    await p.fill(".fxside [data-fxnote]", "She asked why");
    // a long talk: it scrolls inside the column, down to the last words, and the box to type in stays on the screen
    await p.evaluate(() => {
      S.aiPlan = "on";
      S.iamchat = [...Array(12)].map((_, i) => ({
        r: i % 2 ? "ai" : "me",
        t: "Ink travels up the paper. ".repeat(12),
        at: i,
      }));
    });
    await p.click(".fxside [data-fx=ask] >> nth=-1");
    await p.waitForSelector("#fxChat.beside[open]");
    await p.hover("#fxChat .fxmsgs", { position: { x: 60, y: 60 } });
    await p.mouse.wheel(0, -500);
    await p.waitForTimeout(300);
    const top = await p.evaluate(() => document.querySelector("#fxChat .fxmsgs").scrollTop);
    await p.mouse.wheel(0, 9000);
    await p.waitForTimeout(400);
    const talk = await p.evaluate(() => {
      const m = document.querySelector("#fxChat .fxmsgs"),
        foot = (e) => Math.round(e.getBoundingClientRect().bottom);
      return {
        scrolled: m.scrollTop,
        last: foot(m.lastElementChild),
        type: foot(document.querySelector("#fxChat .fxcin")),
      };
    });
    say(
      talk.scrolled > top && talk.last <= h && talk.type <= h,
      `${at}: a long talk with IAm scrolls to its last words`,
      { top, ...talk },
    );
    await p.locator(".fxplan li button").nth(2).click({ timeout: 3000 });
    say(await seen(p, "#fxChat[open]"), `${at}: IAm's talk stays while the lesson moves on`);
    await p.keyboard.press("Escape");
    say(
      !(await seen(p, "#fxChat")) && (await seen(p, "#fxDlg[open]")),
      `${at}: Escape closes the talk, not the lesson`,
    );
    say(
      (await p.evaluate(() => Object.values(S.fx.note)[0]?.text)) === "She asked why",
      `${at}: a note is kept with the lesson`,
    );
  }
  await p.click(".fxabout");
  await p.waitForTimeout(300);
  say(await seen(p, ".fxhd"), `${at}: About this lesson brings the front page back`);
  await p.click(".fxplan [data-fx=close]");
  await p.waitForTimeout(400);
  say(!(await seen(p, "#fxDlg[open]")), `${at}: Leave this lesson leaves`);
  await p.close();
}
async function pages(b) {
  // the greeting starts at the left, in the day as at night
  for (const hour of [10, 21]) {
    const p = await open(b, 1440, 900);
    await p.evaluate((h) => {
      Date.prototype.getHours = () => h;
      render();
    }, hour);
    const gap = await p.evaluate(() => {
      const x = (s) => document.querySelector(s).getBoundingClientRect().left;
      return Math.round(x(".therotxt") - x(".thero"));
    });
    say(gap < 5, `Today at ${hour}:00: the greeting is at the left`, gap);
    await p.close();
  }
  let p = await open(b, 1440, 900);
  const row = p.locator(".daysplit .tr").nth(1),
    name = (await row.locator(".m b").innerText()).trim();
  await row.locator(".m").click();
  say(
    (await p.locator(".daypane h2").innerText()).trim() === name,
    "Today: a tap opens the thing beside the day",
    name,
  );
  await p.click(".wkd >> nth=0");
  say((await p.locator(".wkd[aria-pressed=true]").count()) === 1, "Today: the week strip goes to a day");
  await p.click("#nav [data-tab=week]");
  await p.click("#nav .navsub >> text=Shopping");
  say(
    (await p.locator("#nav .navsub[aria-pressed=true]").innerText()).trim() === "Shopping",
    "the menu lists the page's own sections",
  );
  await p.click("#nav .navsub >> nth=0");
  say(!(await seen(p, ".wkboard")), "Plan: the week board is in Calendar only, not in the Planner");
  await p.click("#nav .navsub >> text=Calendar");
  await p.click('.seg [data-act=pv][data-v="week"]');
  // next week: the second lesson dragged to the day of the first
  await p.click("[data-act=wk2][data-d='1']");
  const X = await p.evaluate(() => {
    const D = [...document.querySelectorAll(".wkboard .wday")],
      C = D.flatMap((d, i) => [...d.querySelectorAll(".wcard")].map((c) => ({ i, k: c.dataset.k }))),
      to = C.find((c) => c.k !== C[0].k);
    return to && { from: to.i, to: C[0].i, k: to.k, first: C[0].k, was: dayOf(to.k) };
    function dayOf(k) {
      return Object.keys(sessMap())
        .sort()
        .find((d) => sessMap()[d].some((x) => x.k === k));
    }
  });
  if (X) {
    const h = await p.locator(`.wkboard .wday >> nth=${X.from}`).locator(".dh").first().boundingBox(),
      t = await p.locator(".wkboard .wday").nth(X.to).boundingBox();
    await p.mouse.move(h.x + 9, h.y + 9);
    await p.mouse.down();
    await p.mouse.move(t.x + 40, t.y + 140, { steps: 4 });
    await p.mouse.up();
    const L = await p.evaluate(() => lessonOrder("sci").map((u) => u.k));
    say(L.indexOf(X.k) <= L.indexOf(X.first) + 1, "Plan: a lesson dragged to another day comes with the one there", X);
  }
  // days gone by: every lesson worked on is there, ticked only when the day's lesson was done
  await p.evaluate(() => {
    const [a, b, c] = plannedUnits("sci").slice(5, 8),
      F = fxSt(),
      id = (u) => u.k.slice(5);
    F.day[id(a)] = { [addDays(today, -7)]: 660 };
    F.day[id(b)] = { [addDays(today, -7)]: 20 };
    S.log.push({ date: addDays(today, -7), key: c.k, subj: "sci", title: chT(c), n: 1, kind: "plan" });
    ui.week = -1;
    render();
  });
  const past = await p.evaluate(() => {
    const [a, b, c] = plannedUnits("sci").slice(5, 8),
      D = document.querySelector(`.wday[data-d="${addDays(today, -7)}"]`),
      card = (u) => D.querySelector(`.wcard[data-k="${u.k}"]`);
    return {
      worked: card(a)?.innerText || "",
      glance: !!card(b),
      done: card(c)?.innerText || "",
      handles: D.querySelectorAll(".dh").length,
      d: D.dataset.d,
    };
  });
  say(/11 min/.test(past.worked) && !/✓/.test(past.worked), "a day gone by: a lesson worked on is there", past.worked);
  say(!past.glance, "a day gone by: a few seconds' look is not counted");
  say(/✓/.test(past.done) && !past.handles, "a day gone by: a lesson done is ticked, and can't be dragged", past.done);
  await p.click(`.wdayh[data-d="${past.d}"]`);
  say(/11 min/.test(await p.innerText("#main")), "a day gone by: the day itself shows it too");
  await p.evaluate(() => ((ui.week = 0), (ui.pv = "week"), render()));
  // the year: a tapped dot shows its unit in the box, stays there on the way to Open, and only Open opens it
  await p.click("#nav .navsub >> text=Calendar");
  await p.click('.seg [data-act=pv][data-v="year"]');
  const dot = (i) => p.locator(".bead").nth(i).locator("circle"),
    box = async () =>
      (await p.locator("#orbitInfo h3").count()) && (await p.locator("#orbitInfo [data-k]").getAttribute("data-k")),
    dots = await p.locator(".bead").evaluateAll((L) => L.map((g) => g.dataset.k)),
    far = dots.length - 1;
  await dot(far).hover();
  say((await box()) === dots[far], "the year: pointing at a dot shows its unit");
  await dot(far).click();
  await p.waitForTimeout(400);
  say(
    (await box()) === dots[far] && !(await p.evaluate("ui.sheet")),
    "the year: a tap shows it too, and opens nothing",
  );
  await dot(far - 8).hover({ force: true });
  say((await box()) === dots[far], "the year: a tapped dot stays while the pointer crosses others");
  await p.click("#orbitInfo [data-act=chapter]");
  await p.waitForTimeout(500);
  say(await seen(p, "#fxDlg[open] .fxstart"), "the year: Open opens it");
  await p.close();
  p = await open(b, 390, 844);
  await p.click("#nav [data-tab=week]");
  await p.click("#main .seg button >> text=Calendar");
  await p.click('.seg [data-act=pv][data-v="year"]');
  await p.locator(".bead").last().locator("circle").click();
  await p.waitForTimeout(500);
  say(await seen(p, "#fxDlg[open] .fxstart"), "the year on a phone: a tap opens the unit");
  await p.close();
  p = await open(b, 1440, 900);
  await p.click("#nav [data-tab=library]");
  await p.evaluate(() => ((ui.lt = "topics"), render()));
  await p.click(".topict >> nth=0");
  const title = await p.locator(".libbody .fxuc b").first().innerText();
  await p.click(".libbody .fxopenbtn >> nth=0");
  say((await p.locator(".libpeek h3").innerText()) === title, "Library: a tap looks inside the lesson beside the list");
  await p.click(".libpeek [data-act=fxopen]");
  await p.waitForSelector("#fxDlg[open] .fxplan");
  await p.waitForTimeout(1200);
  say(await seen(p, ".tutoffer"), "Library: IAm offers to teach there too");
  await p.close();
}
(async () => {
  const b = await chromium.launch();
  await Promise.all([lesson(b, 1440, 900), lesson(b, 820, 1180), lesson(b, 1024, 768), pages(b)]);
  await b.close();
  process.exit(bad ? 1 : 0);
})();
