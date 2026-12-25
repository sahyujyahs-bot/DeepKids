/* Today's cards stay where they are when something is hearted; every card has a heart and a "not for me"; a game opened
   from Today comes back to Today with one Back; what is hearted or turned down is kept together, whichever track it
   was given on (Library > Liked and Disliked). */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async (state) => {
    const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
    p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 120)));
    await p.addInitScript((state) => {
      if (sessionStorage.getItem("dk-t")) return;
      sessionStorage.setItem("dk-t", "1");
      localStorage.setItem("dk-acct", "919876543210");
      localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
    }, state);
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    await p.evaluate("S.guide = { on: false }; document.getElementById('guide')?.remove(); tab = 'today'; render()");
    return p;
  };
  const base = {
    setup: true,
    board: "combined",
    boards: [],
    child: "Lir",
    age: 8,
    subjects: ["sci"],
    levels: { sci: 3 },
    picked: { sci: 1 },
    interests: ["Animals", "Space", "Plants", "Music", "Cooking", "Trivia"].map((t, i) => ({
      id: "i" + i,
      t,
      date: "2026-01-01",
      links: [],
      queued: [],
    })),
  };
  const cards = (p) =>
    p.evaluate(() =>
      [...document.querySelectorAll(".uw")].map((e) => ({
        t: (e.querySelector("b")?.textContent || e.className).slice(0, 36),
        heart: !!e.querySelector(".likebtn"),
        no: !!e.querySelector('[data-act="uwno"],[data-act="triedno"]'),
        cls: e.className,
      })),
    );
  const titles = async (p) => (await cards(p)).map((c) => c.t);

  // 1. hearting a card does not move any card; every suggestion card has a heart and a "not for me"
  for (const [name, extra] of [
    ["Unschooling", { unschool: true }],
    ["DeepKids", {}],
  ]) {
    for (const shuf of [0, 1, 2]) {
      const p = await open({ ...base, ...extra });
      await p.evaluate(`uxSt().step = { date: today, n: ${shuf} }; render()`);
      const before = await titles(p);
      const n = await p.evaluate("document.querySelectorAll('.uw .likebtn').length");
      for (let i = 0; i < n; i++) {
        await p.evaluate((i) => document.querySelectorAll(".uw .likebtn")[i]?.click(), i);
        const after = await titles(p);
        if (JSON.stringify(after) !== JSON.stringify(before))
          bad.push(`${name} shuffle ${shuf}: hearting card ${i} moved the cards\n  ${before}\n  ${after}`);
      }
      if (shuf === 0) {
        const all = await cards(p);
        const need = all.filter((c) => /uw-unit|uw-game|uw-new|uw-paper|uwtried/.test(c.cls));
        need
          .filter((c) => !c.heart || !c.no)
          .forEach((c) => bad.push(`${name}: "${c.t}" lacks a heart or a not-for-me`));
        if (name === "Unschooling" && need.length < 5) bad.push(name + ": only " + need.length + " suggestion cards");
      }
      await p.close();
    }
  }

  // the one "not for me" control is the thumbs-down: no button says it in words
  {
    const p = await open({ ...base, unschool: true });
    const words = await p.evaluate(
      "[...document.querySelectorAll('button')].filter((x) => x.innerText.trim() === 'Not for me').length",
    );
    if (words) bad.push("a text 'Not for me' button is still on Today: " + words);
    if (await p.evaluate("triedRow('make:x', 'x').includes('>Not for me<')"))
      bad.push("a thing to make still has a 'Not for me' in words");
    await p.close();
  }

  // 2. the game card: its heart stays on; a game opened from Today comes back to Today with one Back
  {
    const p = await open({ ...base, unschool: true });
    const game = ".uw-game";
    if (!(await p.$(game))) bad.push("no game card on Today");
    else {
      await p.evaluate(`document.querySelector('${game} .likebtn').click()`);
      const key = await p.evaluate("Object.keys(S.likes).find((k) => k.startsWith('game|'))");
      if (!key) bad.push("the game heart did not save");
      if (!(await p.evaluate(`document.querySelector('${game} .likebtn[aria-pressed=true]') !== null`)))
        bad.push("the game heart is not shown as liked");
      await p.evaluate(`document.querySelector('${game} .uwopen').click()`);
      await p.waitForFunction("document.getElementById('fxDlg')?.open && FXSI >= 0", null, { timeout: 15000 });
      if (!(await p.evaluate("document.querySelector('#fxDlg .fxpbar .likebtn') !== null")))
        bad.push("inside an open part there is no heart for the unit");
      await p.evaluate("fxBack(new Event('cancel'))");
      await p.waitForTimeout(400);
      if (await p.evaluate("!!document.getElementById('fxDlg')?.open"))
        bad.push("Back from a game opened on Today went to the unit's front page, not to Today");
      if (!(await p.evaluate("tab === 'today' && !!document.querySelector('.uw-game .likebtn[aria-pressed=true]')")))
        bad.push("after the game, Today does not show the heart on");
      // a game opened from inside the unit still goes back to the unit first
      await p.evaluate("fxOpen(S.likes && Object.keys(S.likes).find((k) => k.startsWith('game|')).split('|')[1])");
      await p.waitForFunction("document.getElementById('fxDlg')?.open && FXSI === -1", null, { timeout: 15000 });
      await p.evaluate("fxGo(0, 0)");
      await p.evaluate("fxBack(new Event('cancel'))");
      if (!(await p.evaluate("document.getElementById('fxDlg')?.open && FXSI === -1")))
        bad.push("Back from a part of a unit opened normally should show the unit's front page");
    }
    await p.close();
  }

  // 3. turning a card down: it leaves Today, is kept under Library > Disliked, and Bring back returns it
  {
    const p = await open({ ...base, unschool: true });
    const types = [".uw-unit", ".uw-game", ".uw-paper", ".uwtried"];
    for (const sel of types) {
      if (!(await p.$(sel + " [data-act=uwno], " + sel + " [data-act=triedno]"))) continue;
      await p.evaluate(`document.querySelector('${sel} [data-act=uwno], ${sel} [data-act=triedno]').click()`);
    }
    const n = await p.evaluate("(typeof dislikedKeys === 'function' ? dislikedKeys() : []).length");
    if (n < 3) bad.push("turned-down cards were not collected: " + n);
    await p.evaluate("tab = 'library'; ui.lt = 'disliked'; render()");
    const rows = await p.evaluate("document.querySelectorAll('#main .likerow, #main [data-act=undislike]').length");
    if (!rows) bad.push("Library > Disliked shows nothing");
    await p.evaluate("document.querySelector('#main [data-act=undislike]').click()");
    const m = await p.evaluate("dislikedKeys().length");
    if (m !== n - 1) bad.push("Bring back did not return one thing: " + n + " -> " + m);
    await p.close();
  }

  // 4. one family record: a heart given on one track shows on another, and turned-down things stay out of both
  {
    const p = await open({ ...base, unschool: true });
    await p.evaluate("likeToggle('unit|sci.sky.moon-phases.L3'); tab = 'library'; ui.lt = 'liked'; render()");
    const a = await p.evaluate("document.querySelector('#main').innerText.includes(' sessions')");
    await p.evaluate("S.unschool = false; render()");
    await p.evaluate("tab = 'library'; ui.lt = 'liked'; render()");
    const c = await p.evaluate("document.querySelector('#main').innerText.includes(' sessions')");
    if (!a || !c) bad.push("a liked unit is not shown on every track");
    await p.evaluate("uxNo().push('sci.sky.moon-phases.L3'); S.unschool = true; tab = 'today'; render()");
    if (await p.evaluate("uwLists().ids.includes('sci.sky.moon-phases.L3')"))
      bad.push("a turned-down unit is still offered");
    await p.close();
  }
  // 5. the lesson lists in the Library show each unit's heart, so liked ones can be seen while scrolling
  {
    const p = await open({ ...base, unschool: true });
    await p.evaluate("tab = 'library'; ui.lt = 'topics'; render()");
    await p.evaluate("document.querySelector('[data-act=btopic]').click()");
    const n = await p.evaluate("document.querySelectorAll('.fxucard .likebtn').length");
    if (!n) bad.push("the Library lesson list has no hearts");
    else {
      await p.evaluate("document.querySelector('.fxucard .likebtn').click()");
      if (!(await p.evaluate("document.querySelectorAll('.fxucard .likebtn[aria-pressed=true]').length === 1")))
        bad.push("a liked unit is not shown as liked in the list");
    }
    await p.close();
  }
  // 6. the Profile menu on a phone: its rows have a gap between them, not stuck together
  {
    const p = await open({ ...base, unschool: true });
    await p.evaluate("openSheet({ mode: 'profile' })");
    await p.waitForSelector(".profnav .menurow");
    const gaps = await p.evaluate(() => {
      const R = [...document.querySelectorAll(".profnav .menurow")].map((e) => e.getBoundingClientRect());
      return R.slice(1).map((r, i) => Math.round(r.top - R[i].bottom));
    });
    if (!gaps.length || gaps.some((g) => g < 8)) bad.push("the Profile menu rows touch: gaps " + gaps);
    await p.close();
  }
  await b.close();
  console.log(bad.length ? "todaystay FAIL\n" + bad.join("\n") : "todaystay ok");
  process.exit(bad.length ? 1 : 0);
})();
