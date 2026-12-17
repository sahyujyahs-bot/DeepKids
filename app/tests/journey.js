// Journeys: a lens with a journey opens its sessions; each block type draws and works (guess, measure, write, sliders, moving
// pictures); finishing a session opens the next; the child's book fills. A small made-up journey stands in for the real ones.
//   node app/tests/journey.js http://127.0.0.1:8765/app.html [folder for screenshots]
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html",
  SHOTS = process.argv[3];
const PIC = {
  k: "anim",
  w: 120,
  h: 80,
  items: [
    ["paper", "M5 70H115"],
    ["fill", "M10 66a4 4 0 1 0 8 0a4 4 0 1 0 -8 0"],
  ],
  moves: [{ item: 1, path: "M14 66Q60 0 110 66", dur: 3 }],
  spins: [{ item: 0, deg: 10, dur: 2 }],
};
const JOURNEY = {
  id: "badminton",
  name: "Badminton",
  about: "A test journey.",
  book: { title: "My Test Book", closing: "You finished." },
  sessions: ["one", "two"].map((id, n) => ({
    id,
    title: "Session " + id,
    question: "What is " + id + "?",
    minutes: 20,
    blocks: [
      { type: "notice", text: "Look at it.", pic: PIC },
      {
        type: "try",
        title: "Drop it",
        need: "a shuttle",
        steps: [{ t: "Drop it." }],
        record: [{ k: "t1", label: "Seconds", unit: "s" }],
      },
      { type: "predict", q: "Which?", options: ["a", "b"], answer: 1, why: "Because b.", pic: PIC },
      {
        type: "play",
        pic: { k: "throw", angle: [10, 80, 45], speed: [5, 40, 20], drag: true },
        do: "Change the angle.",
        see: "It goes far.",
      },
      { type: "play", pic: { k: "swing", length: [0.2, 2, 1] }, do: "Slide.", see: "x" },
      { type: "play", pic: { k: "wave", freq: [1, 10, 3], amp: [1, 10, 5] }, do: "Slide.", see: "x" },
      { type: "play", pic: { k: "lever", load: [1, 10, 5], pivot: [0.1, 0.9, 0.5] }, do: "Slide.", see: "x" },
      {
        type: "play",
        pic: {
          k: "slider",
          label: "Height",
          min: 0,
          max: 100,
          start: 50,
          unit: "cm",
          show: [{ at: [0, 100], say: "ok" }],
        },
        do: "Slide.",
        see: "x",
      },
      { type: "play", pic: { k: "count", items: "🏸", total: 5, pick: "Count." }, do: "Tap.", see: "x" },
      {
        type: "play",
        pic: {
          k: "morph",
          w: 120,
          h: 80,
          label: "Light",
          min: 0,
          max: 10,
          start: 0,
          items: [["fill", "M60 20L60 60L60 20Z", "M50 20L70 60L50 20Z"]],
          text: [[60, 75, "pupil"]],
          show: [{ at: [0, 10], say: "narrower" }],
        },
        do: "Slide.",
        see: "x",
      },
      ...[
        { k: "wheel", a: [3, 16, 8], b: [3, 16, 10] },
        { k: "spin", reach: [0, 10, 10] },
        { k: "balance" },
        { k: "joint", label: "Elbow" },
        { k: "pacer", inn: [2, 8, 4], out: [2, 10, 6] },
        { k: "bits", n: 4 },
        { k: "tree", branch: 2 },
        { k: "grow", what: "Folds", factor: 2, step: "folds", unit: "layers" },
        { k: "shadow", tall: 10, screen: 50 },
        { k: "lens", f: 5 },
        { k: "robot", size: 5, goal: [2, 0], walls: [[1, 1]] },
        { k: "hanoi", n: 3 },
        { k: "scoop", share: 0.3 },
        { k: "float", salt: [0, 250, 0] },
        { k: "standing" },
        { k: "beat", lights: 8 },
        { k: "curve" },
        { k: "board" },
        {
          k: "paint",
          size: [6, 4],
          mirror: true,
          brushes: [
            ["Red", "cdf"],
            ["Blue", "cdgoal"],
          ],
        },
        {
          k: "triangle",
          sides: [
            [1, 20, 3],
            [1, 20, 4],
            [1, 20, 5],
          ],
        },
      ].map((pic) => ({ type: "play", pic, do: "Slide.", see: "x" })),
      { type: "play", pic: { k: "toss", sides: ["Heads", "Tails"], pick: "Toss." }, do: "Toss.", see: "x" },
      {
        type: "know",
        title: "Know",
        text: "You measured {t1} seconds.\n\nSecond paragraph.",
        unit: "sci.forces.flight",
      },
      {
        type: "math",
        title: "Maths",
        text: "Add.",
        worked: [{ t: "Add", eq: "1 + 1 = 2" }],
        ask: [{ q: "You measured {t1}. 1 + 2?", a: "3", hint: "count" }],
      },
      { type: "people", who: "A Person", when: "1900", where: "Pune", text: "Did things.", credit: "Someone" },
      { type: "history", title: "Long ago", when: "1870", text: "It began." },
      { type: "open", q: "Why?", views: [{ who: "Group", view: "Maybe." }] },
      { type: "notebook", prompt: "Write one line.", kind: "write" },
    ],
  })),
};
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [];
  let bad = 0;
  const check = (what, ok) => {
    if (!ok) bad++;
    console.log((ok ? "ok   " : "FAIL ") + what);
  };
  const shot = async (n, y = 0) => {
    if (!SHOTS) return;
    await p.evaluate((y) => window.scrollTo(0, y), y);
    await p.waitForTimeout(400);
    await p.screenshot({ path: `${SHOTS}/${n}.png` });
  };
  p.on("pageerror", (e) => {
    errs.push(e.message);
    console.log("PAGEERROR " + e.message);
  });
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
  // the real journeys: every session of every one opens, with every block drawn and every picture of a known kind
  const real = await p.evaluate(() => (DATA.journeys || []).map((J) => [J.id, J.sessions.length]));
  check("at least one real journey is in the app (" + real.map((x) => x.join(":")).join(", ") + ")", real.length > 0);
  for (const [id, n] of real)
    for (let i = 0; i < n; i++) {
      const r = await p.evaluate(
        ([id, i]) => {
          const J = jnyOf(id),
            s = J.sessions[i];
          openSheet({ mode: "lens", k: id, s: s.id });
          const known = (x) => !x || !x.k || motionKind(x.k) || CODE_PIC[x.k];
          return {
            cards: document.querySelectorAll(".jnyb").length,
            want: s.blocks.length,
            bad: s.blocks.filter((b) => !known(b.pic) || (b.steps || []).some((t) => !known(t.pic))).length,
            empty: [...document.querySelectorAll(".jnyb svg")].filter(
              (v) => !v.innerHTML.trim() && !v.closest(".mosim"),
            ).length,
          };
        },
        [id, i],
      );
      check(
        `${id} session ${i + 1}: ${r.cards} of ${r.want} blocks drawn, pictures known`,
        r.cards === r.want && !r.bad && !r.empty,
      );
    }
  await p.evaluate((J) => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
    DATA.journeys = [J];
    openSheet({ mode: "lens", k: "badminton" });
  }, JOURNEY);
  await p.waitForTimeout(3500);
  const txt = () => p.evaluate(() => document.body.innerText);
  check(
    "home lists two sessions, the second locked",
    (await p.$$eval(".jnyrow", (L) => L.map((x) => x.disabled)).then((d) => d.join())) === "false,true",
  );
  await shot("1-home");
  await p.click('[data-act="jnygo"][data-s="one"]');
  await p.waitForTimeout(300);
  check("session draws all block types", (await p.$$eval(".jnyb", (L) => L.length)) === 37);
  check("the moving drawing has a motion", (await p.$$("animateMotion")).length >= 2);
  check(
    "every slider picture is painted",
    await p.$$eval(".mosim[data-p] .mosay", (L) => L.every((x) => x.textContent.length > 5)),
  );
  const say0 = await p.$eval(".mosim[data-p] .mosay", (e) => e.textContent);
  await p.$eval('.mosim input[name="angle"]', (e) => {
    e.value = 75;
    e.dispatchEvent(new Event("input", { bubbles: true }));
  });
  check(
    "moving a slider changes the sentence",
    (await p.$eval(".mosim[data-p] .mosay", (e) => e.textContent)) !== say0,
  );
  const d0 = await p.$eval('.mosim[data-p*="morph"] path', (e) => e.getAttribute("d"));
  await p.$eval('.mosim[data-p*="morph"] input', (e) => {
    e.value = 10;
    e.dispatchEvent(new Event("input", { bubbles: true }));
  });
  check(
    "a morph picture changes shape with its slider",
    (await p.$eval('.mosim[data-p*="morph"] path', (e) => e.getAttribute("d"))) !== d0,
  );
  check(
    "every moving picture draws something and says something",
    await p.$$eval(".mosim[data-p]:not(.mototss)", (L) =>
      L.every((e) => e.querySelector("svg").children.length && e.querySelector(".mosay").textContent.length > 8),
    ),
  );
  await p.click('.mobtn [data-act="mogo"][data-do="t3"]');
  check(
    "a lamp switched on adds to the number",
    /1 = 1/.test(await p.$eval('.mobtn[data-p*="bits"] .mosay', (e) => e.textContent)),
  );
  await p.click('.mobtn[data-p*="board"] [data-do="rook"]');
  check(
    "a rook on the board reaches 14 squares",
    /14 squares/.test(await p.$eval('.mobtn[data-p*="board"] .mosay', (e) => e.textContent)),
  );
  await p.click('.mobtn[data-p*="paint"] [data-do="c0,0"]');
  check(
    "a stitch on one side is mirrored",
    /Red: 2 squares/.test(await p.$eval('.mobtn[data-p*="paint"] .mosay', (e) => e.textContent)),
  );
  await p.click('.mobtn[data-p*="hanoi"] [data-do="next"]');
  check(
    "the hanoi stack moves one disc",
    /move 1/.test(await p.$eval('.mobtn[data-p*="hanoi"] .mosay', (e) => e.textContent)),
  );
  await p.click('.mobtn[data-p*="robot"] [data-do="right"]');
  check(
    "the robot takes a step",
    /→ \(1 moves\)/.test(await p.$eval('.mobtn[data-p*="robot"] .mosay', (e) => e.textContent)),
  );
  await p.click('.mobtn[data-p*="scoop"] [data-do="s20"]');
  check(
    "a scoop is taken",
    /Last scoop of 20/.test(await p.$eval('.mobtn[data-p*="scoop"] .mosay', (e) => e.textContent)),
  );
  await p.click('[data-act="motoss"][data-n="100"]');
  check("a hundred tosses are counted", /100 tosses/.test(await p.$eval(".mototss .mosay", (e) => e.textContent)));
  await p.click('[data-act="mokeep"]');
  check("a kept path is drawn beside the new one", (await p.$$eval(".mosim[data-p] .cdthread", (L) => L.length)) >= 1);
  await p.click('[data-act="mocross"]');
  check("a tapped thing is crossed off", /Crossed off: 1 of 5/.test(await txt()));
  await p.fill('.jnyin[data-k="t1"]', "2.5");
  await p.fill("textarea.jnyin", "It was slow.");
  await p.click('[data-act="jnypick"][data-o="0"]');
  await p.waitForTimeout(200);
  check("a wrong guess is told kindly with the answer", /Good try/.test(await txt()) && /Because b/.test(await txt()));
  check(
    "what was measured shows in the later text and in a question",
    /You measured 2\.5 seconds/.test(await txt()) && /You measured 2\.5\. 1 \+ 2/.test(await txt()),
  );
  check(
    "what was written is kept after the screen is drawn again",
    (await p.inputValue("textarea.jnyin")) === "It was slow.",
  );
  check("the unit link opens a lesson", (await p.$$('[data-act="fxopen"]')).length === 1);
  await shot("2a-session", 0);
  await shot("2b-session", 900);
  await shot("2c-session", 1700);
  await shot("2d-session", 2600);
  await p.click('[data-act="jnyfinish"]');
  await p.waitForTimeout(300);
  check(
    "finishing opens the next session",
    (await p.$$eval(".jnyrow", (L) => L.map((x) => x.disabled)).then((d) => d.join())) === "false,false",
  );
  await p.click('[data-act="jnygo"][data-s="_book"]');
  await p.waitForTimeout(200);
  check(
    "the book holds the measurement and the line",
    /Seconds: 2\.5 s/.test(await txt()) && /It was slow/.test(await txt()),
  );
  await shot("3-book");
  check("no page errors (" + errs.join("; ") + ")", !errs.length);
  await b.close();
  process.exit(bad ? 1 : 0);
})();
