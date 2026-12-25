/* Things to make and trivia come at the child's level first, then the nearest, and say so when they are higher; every one is
   tagged with an interest. Lenses and why questions go by interest alone: the same ones at every level, and only those made for that interest. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 400, height: 1000 } }),
    bad = [];
  p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 120)));
  await p.addInitScript(() => {
    localStorage.setItem("dk-acct", "919876543210");
    localStorage.setItem(
      "dk-state-919876543210",
      JSON.stringify({
        setup: true,
        board: "combined",
        boards: [],
        unschool: true,
        child: "Lir",
        age: 6,
        subjects: ["sci"],
        levels: { sci: 1 },
        picked: { sci: 1 },
        interests: [],
      }),
    );
  });
  await p.goto(URL);
  await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
  bad.push(
    ...(await p.evaluate(() => {
      S.guide = { on: false };
      const out = [],
        make = (id) => strmItems().find((B) => B.id === id),
        lenses = {};
      const only = (n) => {
        S.interests = [{ id: "i", t: n, date: today, links: [], queued: [] }];
        S.tried = { done: {}, no: {}, seen: {} };
        S.ux = { skip: [] };
      };
      const wrongTag = (html, high) => html.includes("hightag") !== high;
      for (const lv of [1, 2, 3, 4, 5]) {
        S.levels.sci = lv;
        for (const [n, m] of Object.entries(DATA.interests)) {
          only(n);
          const gap = (id) => Math.abs(make(id).level - lv),
            best = Math.min(...m.st.map(gap)),
            got = Array.from({ length: 14 }, (_, d) => uwMakeId(dayNo + d));
          if (got.some((id) => !m.st.includes(id) || gap(id) !== best)) out.push(`level ${lv}, ${n}: offered ${got}`);
          if (wrongTag(uwMake(), make(uwMakeId()).level > lv))
            out.push(`level ${lv}, ${n}: wrong tag on a thing to make`);
          const L = lensMine().map((x) => x.k) + "";
          if (!L) out.push(n + " has no lens");
          if (lensMine().some((x) => !x.for.includes(n))) out.push(`${n}: a lens not made for them: ${L}`);
          if ((lenses[n] ??= L) !== L) out.push(`${n}: the lenses change with the level`);
          const q = whyAll().find((x) => x.n === +(uwWhy().match(/data-n="(\d+)"/) || [])[1]);
          if (q ? !q.for.includes(n) : whyAll().some((x) => x.for.includes(n)))
            out.push(`${n}: the why question is ${q ? q.q : "missing"}`);
          const t = uwTrivia(),
            tl = t && +t.match(/Trivia · Level (\d)/)[1];
          if (t && wrongTag(t, tl > lv)) out.push(`level ${lv}, ${n}: wrong tag on trivia`);
        }
        S.tried = { done: {}, no: {}, seen: {} };
        const ideas = strmIdeas(3);
        const days = strmItems().filter((B) => B.days && B.level === lv).length;
        if (ideas.filter((B) => B.level === lv).length !== Math.min(3, days))
          out.push(`level ${lv}: longer things to try are ${ideas.map((B) => B.level)}`);
      }
      strmItems().forEach((B) => {
        if (!Object.values(DATA.interests).some((m) => m.st.includes(B.id)))
          out.push(B.id + " is tagged with no interest");
      });
      // a family's own words still find things
      only("clay");
      if (!uwMakePool().length || !lensMine().length) out.push("typed words find nothing");
      // the level changes: today's card follows, but one already begun stays
      S.levels.sci = 1;
      only("Animals");
      const a = uwMakeId();
      S.levels.sci = 4;
      if (make(a).level !== 1 || make(uwMakeId()).level !== 4)
        out.push("today's thing to make did not follow the level");
      const begun = uwMakeId();
      S.tried.began = { ["make:" + begun]: today };
      S.levels.sci = 1;
      if (uwMakeId() !== begun) out.push("a thing already begun left Today");
      return out;
    })),
  );
  // the tag on Today's cards stays on one line, inside its card
  for (const w of [320, 400, 820, 1280]) {
    await p.setViewportSize({ width: w, height: 900 });
    bad.push(
      ...(await p.evaluate((w) => {
        S.interests = [{ id: "i", t: "Inventions & Inventors", date: today, links: [], queued: [] }];
        S.tried = { done: {}, no: {}, seen: {} };
        DATA.interests["Inventions & Inventors"].st
          .filter((id) => strmItems().find((B) => B.id === id).level === 1)
          .forEach((id) => (S.tried.done["make:" + id] = today));
        S.ux = { skip: [] };
        tab = "today";
        render();
        const T = [...document.querySelectorAll(".uwtried .hightag")];
        return T.length
          ? T.filter((e) => {
              const r = e.getBoundingClientRect(),
                c = e.closest(".uwtried").getBoundingClientRect();
              return r.height > 34 || r.right > c.right || e.scrollWidth > e.clientWidth + 1;
            }).map(() => `${w} px: the tag does not fit its card`)
          : [`${w} px: no tag on a higher thing to make`];
      }, w)),
    );
    if (process.env.SHOTS)
      await p
        .locator(".uwtried:has(.hightag)")
        .first()
        .screenshot({ path: `${process.env.SHOTS}/make-${w}.png` });
  }
  await b.close();
  console.log(bad.length ? "kidmakes FAIL\n" + bad.slice(0, 30).join("\n") : "kidmakes ok");
  process.exit(bad.length ? 1 : 0);
})();
