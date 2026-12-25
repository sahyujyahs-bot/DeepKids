/* The loop of a unit: the opening question, the same question again, the child teaching (a recording, or IAm as the student),
   the parent's listen the next morning, and what was mixed up coming back in the refresher.
     node app/tests/loop.js http://127.0.0.1:8765/app.html */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html",
  SHOTS = process.env.SHOTS; // a folder: also writes a picture of each step
const ID = "sci.animal-behaviour.migration.L4";
const out = [];
(async () => {
  const b = await chromium.launch({
      args: [
        "--use-fake-device-for-media-stream",
        "--use-fake-ui-for-media-stream",
        "--autoplay-policy=no-user-gesture-required",
      ],
    }),
    ctx = await b.newContext({
      viewport: { width: 390, height: 844 },
      deviceScaleFactor: SHOTS ? 2 : 1,
      permissions: ["microphone"],
    }),
    p = await ctx.newPage(),
    errs = [];
  p.setDefaultTimeout(8000);
  p.on("pageerror", (e) => errs.push(e.message));
  const ok = (name, v) => out.push(`${v ? "ok  " : "FAIL"} ${name}`),
    wait = (ms) => p.waitForTimeout(ms),
    shot = async (n) => SHOTS && (await wait(500), await p.screenshot({ path: `${SHOTS}/${n}.png` })),
    text = (sel) => p.evaluate((s) => document.querySelector(s)?.innerText || "", sel),
    part = (kind) =>
      p
        .evaluate(
          (k) =>
            fxGo(
              FXALL.sections.findIndex((s) => s.kind === k),
              0,
            ),
          kind,
        )
        .then(() => wait(250));
  await p.goto(URL);
  await wait(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await wait(300);
  await p.evaluate(() => {
    Object.assign(S, { setup: true, child: "Liri", age: 9, board: "combined", subjects: ["sci"], levels: { sci: 4 } });
    S.guide = { on: false };
    S.tutorMute = true;
    ob = null;
    render();
  });
  await p.evaluate((id) => fxOpen(id), ID);
  await wait(700);

  // 1. the opening question
  const order = await p.evaluate(() => fxTabOrder(FXU, FXALL.sections, "main").map((i) => FXALL.sections[i].kind));
  ok("the path ends: the same question, teaching, then the quiz last", order.slice(-3).join() === "again,teach,quiz");
  await part("intro");
  ok(
    "what the unit is about waits for the child's idea",
    await p.evaluate(() => document.querySelector(".ideamore").hidden && !document.querySelector(".fxc > .fximg")),
  );
  ok("it says the question comes back", /ask you this again/.test(await text(".fxloop")));
  ok(
    "reading the card aloud gives nothing away",
    await p.evaluate(() => !/Siberia/.test(fxCardText(document.querySelector(".fxc")))),
  );
  await shot("1-opening-question");
  await p.click('[data-fx="ideasave"]');
  ok("an empty idea is not saved", await p.evaluate((id) => !fxSt().idea[id]?.first, ID));
  await p.fill('[data-idea="first"]', "They sleep in the mud until");
  await p.click('[data-fx="ideadraw"]');
  ok(
    "drawing keeps the words typed so far",
    (await p.inputValue('[data-idea="first"]')) === "They sleep in the mud until",
  );
  await p.locator(".fxloop canvas.pad").scrollIntoViewIfNeeded();
  const c = await p.locator(".fxloop canvas.pad").boundingBox();
  await p.mouse.move(c.x + 40, c.y + 40);
  await p.mouse.down();
  await p.mouse.move(c.x + 160, c.y + 120, { steps: 5 });
  await p.mouse.up();
  await p.fill('[data-idea="first"]', "They sleep in the mud until winter");
  await p.click('[data-fx="ideasave"]');
  await wait(200);
  const first = await p.evaluate((id) => fxSt().idea[id], ID);
  ok(
    "the idea is kept with the question, the words, the drawing and the day",
    /hard and dangerous/.test(first.q) && first.first.t.endsWith("winter") && first.first.pad && !!first.first.d,
  );
  ok("then the card goes on", await p.evaluate(() => !document.querySelector(".ideamore").hidden));
  await shot("2-first-idea-kept");

  // 2. the same question again
  await part("again");
  ok("the first idea is not shown before the second answer", !/sleep in the mud/.test(await text(".fxloop")));
  await shot("3-asked-again");
  await p.fill(
    '[data-idea="last"]',
    "They fly to the far north, where summer days are long and there are many insects.",
  );
  await p.click('[data-fx="ideasave"]');
  await wait(200);
  const both = await text(".fxloop");
  ok("then both ideas are side by side", /sleep in the mud/.test(both) && /far north/.test(both));
  ok("the expected answer is on no screen", !/trip pays off/.test(await text("#fxDlg")));
  const mixed = () => p.evaluate((id) => !!S.rfm?.["unit|" + id]?.mix, ID);
  await p.click('[data-fx="ideafeel"][data-v="unsure"]');
  ok(
    "a child who is not sure gets the unit back in the refresher",
    (await mixed()) && /in the refresher/.test(await text(".fxloop")),
  );
  ok("the word mistake or wrong is never said to the child", !/mistake|wrong/i.test(await text(".fxloop")));
  await shot("4a-not-sure");
  await p.click('[data-fx="ideafeel"][data-v="more"]');
  ok("a tap made by mistake can be taken back", !(await mixed()));
  // with credits, IAm reads the answer and puts it right
  const read = async (now, say) => {
    await p.evaluate(
      ([id, now, say]) => {
        S.aiPlan = "on";
        delete fxSt().idea[id].iam;
        delete fxSt().idea[id].check;
        SAMPLE = async () => ({ text: "" });
        SAMPLE.json = async (t) => {
          window.READ = t;
          if (now === "fail") throw Object.assign(new Error("x"), { code: "unavailable" });
          return { now, say };
        };
        loopFill();
      },
      [ID, now, say],
    );
    await p.click('[data-fx="ideaiam"]');
    await wait(300);
  };
  await read("fail");
  ok(
    "if the AI fails nothing is marked and can be asked again",
    !(await mixed()) && !!(await p.$('[data-fx="ideaiam"]')),
  );
  await read("other", "You saw that food matters. Birds do stop on the way, at lakes, to eat.");
  ok(
    "IAm puts it right on the card, and the unit comes back",
    (await mixed()) && /Birds do stop/.test(await text(".fxloop")),
  );
  ok(
    "he is given the answer and the child's words, not the child's name",
    await p.evaluate(() => /far north/.test(READ) && /trip pays off/.test(READ) && !/Liri/.test(READ)),
  );
  await shot("4b-iam-corrects");
  await read("same", "Yes, the long days and the food are why.");
  ok("a true answer marks nothing", !(await mixed()));
  await p.evaluate(() => {
    S.aiPlan = "off";
  });
  await p.click('[data-fx="ideafeel"][data-v="changed"]');
  await p.fill('[data-idea="why"]', "The globe game");
  await shot("4-both-ideas");
  const last = await p.evaluate((id) => [fxSt().idea[id], fxSt().done[id]["man:again"]], ID);
  ok("the child's own view of it is kept", last[0].feel === "changed" && last[0].why === "The globe game" && !!last[1]);

  // 3. a recording
  await part("teach");
  await p.click('[data-fx="teachto"][data-v="grand"]');
  await shot("5-teacher");
  await p.click('[data-fx="teachstart"]');
  await wait(1700);
  ok("the clock runs while they teach", /0:0[1-9]/.test(await text(".teachclock")));
  ok(
    "the clock and the button to finish are on the screen",
    await p.evaluate(() =>
      [".teachclock", '[data-fx="teachstop"]'].every((q) => {
        const r = document.querySelector(q).getBoundingClientRect();
        return r.top > 60 && r.bottom < innerHeight;
      }),
    ),
  );
  await shot("6-recording");
  await p.click('[data-fx="teachstop"]');
  await wait(400);
  await p.click('[data-fx="teachagain"]');
  await p.click('[data-fx="teachstart"]');
  await wait(1300);
  await part("quiz");
  await wait(400);
  await part("teach");
  ok("going on to another part stops the recording and keeps it", !!(await p.$('[data-fx="teachkeep"]')));
  await p.click('[data-fx="teachagain"]');
  await p.click('[data-fx="teachstart"]');
  await wait(1300);
  await p.evaluate(() => fxClose());
  await wait(500);
  await p.evaluate((id) => fxOpen(id), ID);
  await wait(500);
  await part("teach");
  ok("a unit closed half-way keeps what was said", !!(await p.$('[data-fx="teachkeep"]')));
  await p.click('[data-fx="teachkeep"]');
  await wait(500);
  const w = await p.evaluate(async () => {
    const x = S.work.find((y) => y.kind === "taught");
    return { ...x, size: (await workBlob(x)).size };
  });
  ok(
    "the recording is in the gallery list, with its sound on the phone",
    w.to === "grand" && w.size > 500 && w.points.length === 4,
  );
  await p.click('#fxDlg [data-act="voiceplay"]');
  await wait(400);
  ok("it plays", !!(await p.$("#fxDlg .voicebox audio")));
  await shot("7-kept");
  const shared = await p.evaluate(async () => {
    let got = null;
    navigator.canShare = () => true;
    navigator.share = async (x) => (got = x);
    await ACT.taughtshare(document.querySelector('#fxDlg [data-act="taughtshare"]'));
    return got && { name: got.files[0].name, type: got.files[0].type, size: got.files[0].size };
  });
  ok(`Share hands the sound file to the phone (${shared?.name})`, shared?.size > 500 && /^audio\//.test(shared.type));
  // it goes to the account when it can, and stays on the phone when it can't
  const sent = await p.evaluate(async () => {
    const id = S.work.find((y) => y.kind === "taught").id;
    ASSETS = { upload: async () => Promise.reject(new Error("no")), delete: async () => {} };
    await voicesSend();
    const stay = S.work.some((x) => x.id === id);
    ASSETS = { upload: async (f) => ({ id: "u/1.m4a", contentType: f.type }), delete: async () => {} };
    const sn = saveNow;
    saveNow = async () => true;
    await voicesSend();
    saveNow = sn;
    const left = await voiceDb("readonly", (v) => v.count());
    const r = { stay, now: S.work.find((y) => y.kind === "taught").id, left };
    ASSETS = null;
    return r;
  });
  ok("a recording that can't be sent stays on the phone", sent.stay);
  ok("one that is sent leaves the phone", sent.now === "u/1.m4a" && sent.left === 0);

  // 4. IAm as the student
  const stub = (R) =>
    p.evaluate((R) => {
      window.ASKED = [];
      window.REPLIES = R;
      S.aiPlan = "on";
      SAMPLE = async () => ({ text: "" });
      SAMPLE.json = async (t) => {
        ASKED.push(t);
        const r = REPLIES.shift();
        if (r.fail) throw Object.assign(new Error(r.fail), { code: r.fail });
        return r;
      };
    }, R);
  const teach = async (t) => {
    await p.click('[data-fx="teachiam"]');
    await wait(200);
    await p.fill("#fxPupil textarea", t);
    await p.click('[data-pup="taught"]');
    await wait(400);
  };
  await stub([{ doubts: [], learned: ["I learned that birds burn fat on the way."] }]);
  await p.click('[data-fx="teachiam"]');
  await wait(200);
  await shot("8-iam-listens");
  await p.click('#fxPupil .fxx[data-pup="x"]');
  await teach("The birds fly a long way and they burn fat on the way.");
  ok(
    "no mix-up: he asks nothing and says what he learned",
    /burn fat/.test(await text("#fxPupil")) && !(await p.$("#fxPupil textarea")),
  );
  ok("nothing goes to the refresher", await p.evaluate((id) => !S.rfm?.["unit|" + id]?.mix, ID));
  await p.click('#fxPupil .btn[data-pup="x"]');
  await stub([
    {
      doubts: [
        { said: "they leave because of the cold", doubt: "Some birds stay all winter. How do they manage?" },
        { said: "they never stop", doubt: "What do they do at the lakes on the way?" },
      ],
      learned: ["I learned that birds go north."],
    },
    { fail: "unavailable" },
    {
      results: [
        { n: 1, now: "right", look: "Why birds leave", card: 0 },
        { n: 2, now: "open", look: "What birds do at the lakes on the way", card: 3 },
      ],
      learned: ["I learned that birds go north.", "I learned that food matters most."],
    },
  ]);
  await teach("Birds go north because of the cold and they never stop on the way.");
  ok(
    "a mix-up: he asks one doubt at a time",
    /Some birds stay/.test(await text("#fxPupil")) && !/lakes on the way/.test(await text("#fxPupil")),
  );
  await shot("9-iam-asks");
  await p.fill("#fxPupil textarea", "Oh, they find food, so it is about food.");
  await p.click('.btn[data-pup="answer"]');
  await wait(200);
  await p.click('.link[data-pup="answer"]');
  await wait(400);
  ok("if the AI fails the lesson is safe and can be tried again", /safe in the gallery/.test(await text("#fxPupil")));
  await p.click('[data-pup="retry"]');
  await wait(400);
  const end = await text("#fxPupil");
  ok(
    "he lists what he learned, and only what is open to check",
    /food matters most/.test(end) && /lakes on the way/.test(end) && !/Why birds leave/.test(end),
  );
  await shot("10-iam-learned");
  const mix = await p.evaluate((id) => ({ m: S.rfm["unit|" + id].mix, w: S.work.at(-1), sent: ASKED.join(" ") }), ID);
  ok("what was mixed up is kept and tagged", mix.w.check.length === 2 && mix.w.talk.length === 5);
  ok("the child's name is not sent", !/Liri/.test(mix.sent));
  ok("the unit is marked for the refresher", !!mix.m);
  await p.click('[data-pup="look"]');
  await wait(600);
  ok("Look at it again opens that idea", await p.evaluate(() => FXCARDS[0]?.key.startsWith("expl.")));
  await p.evaluate(() => fxClose());

  // 5. the parent, the next morning
  const kinds = await p.evaluate(() => {
    S.work.filter((x) => x.kind === "taught").forEach((x) => (x.date = addDays(today, -1)));
    render();
    return { n: remCount(), prep: dayPlan(today).find((i) => i.id === "am")?.sub, due: teachDue().length };
  });
  ok(
    "the lessons wait in the morning prep and under the bell",
    kinds.due === 3 && kinds.n >= 3 && /taught, to hear/.test(kinds.prep),
  );
  await p.evaluate(() => openSheet({ mode: "prep", date: today, when: "am" }));
  await wait(300);
  ok("the prep asks for a listen", /Liri taught a lesson yesterday/.test(await text("body")));
  await shot("11-parent");
  const heard = async (i, v) => {
    await p.locator(".teachask").nth(i).locator(`[data-v="${v}"]`).click();
    await wait(300);
  };
  await heard(2, "ok");
  ok("the parent can take IAm's tag away", await p.evaluate((id) => !S.rfm["unit|" + id].mix, ID));
  await p.locator(".teachask").first().locator("[data-teachnote]").fill("Said they never stop");
  await heard(0, "mix");
  ok(
    "Some mistakes tags it, with the note, and brings the unit back",
    await p.evaluate(
      (id) => S.rfm["unit|" + id].mix === today && S.work.some((x) => x.heard?.note === "Said they never stop"),
      ID,
    ),
  );
  await p.evaluate(() => {
    S.work.forEach((x) => delete x.heard);
    S.work.forEach((x) => (x.date = addDays(today, -4)));
  });
  ok("after three days it stops asking", await p.evaluate(() => teachDue().length === 0));
  await p.evaluate(() => openSheet({ mode: "uploads" }));
  await wait(300);
  await shot("12-gallery");
  await p.click('[data-act="galtab"][data-v="taught"]');
  await wait(200);
  await p.locator(".uptile").first().click();
  await wait(300);
  ok("a lesson opens in the gallery", /Share/.test(await text("body")) && /Lesson taught/.test(await text("body")));
  await shot("13-gallery-lesson");

  // 6. the refresher
  const rf = await p.evaluate(async (id) => {
    const k = "unit|" + id,
      ids = Object.keys(DATA.units)
        .filter((x) => x.startsWith("sci.") && x !== id)
        .slice(0, 7),
      day = (n) => addDays(today, n),
      real = today;
    [id, ...ids].forEach((x) => (fxSt().done[x] = { "unit:man": day(-20) }));
    S.qa = {};
    S.rfp = {};
    fxSt().ref = {};
    S.rfm = { [k]: { mix: today } };
    _answersBy = null;
    render();
    const r = {};
    r.state = statusOf(k);
    r.notToday = !rfQueue(today).some((x) => x.k === k);
    // two mastered units, long due
    const mast = ids.slice(0, 2).map((x) => "unit|" + x);
    mast.forEach((m) => {
      S.rfm[m] = { last: day(-30), days: 2, gap: 10 };
      for (let i = 0; i < 5; i++) S.qa[m + i] = { k: m, q: "q" + i, r: 1, rf: 1, d: day(-30), rd: day(-30) };
    });
    _answersBy = null;
    render();
    const pick = rfPick(day(1));
    r.first = pick[0].k === k && pick[0].g === "fix";
    r.kept = pick.filter((x) => x.g === "keep").length === 1 && pick.length === Math.ceil(rfLen() / 5);
    // the next day it goes well: the mark goes
    today = day(1);
    S.rfm[k] = { ...S.rfm[k], open: today, ids: ["a", "b"] };
    rfRecord({ id: "a", k, q: "a", a: "x" }, true);
    r.half = !!S.rfm[k].mix;
    rfRecord({ id: "b", k, q: "b", a: "x" }, true);
    r.clear = !S.rfm[k].mix;
    // it goes badly: the mark stays, and it is back the day after
    S.rfm[k] = { mix: today, open: day(2), ids: ["a", "b"] };
    today = day(2);
    rfRecord({ id: "a", k, q: "a", a: "x" }, true);
    rfRecord({ id: "b", k, q: "b", a: "x" }, false);
    r.stays = !!S.rfm[k].mix && rfBack(k) === addDays(today, 1);
    today = real;
    return r;
  }, ID);
  ok("a unit mixed up in teaching needs a refresher, from the next day", rf.state === "refresh" && rf.notToday);
  ok("a unit with a mistake goes first", rf.first);
  ok("one of the places is kept for a mastered unit", rf.kept);
  ok("the mark goes only when the whole refresher goes well", rf.half && rf.clear && rf.stays);

  // 7. IAm teaching asks the question himself
  await p.evaluate((id) => {
    fxSt().idea = {};
    fxSt().done = {};
    S.tutor = null;
    window.TOLD = [];
    const R = [
      "PART: intro\nSAY: Where were they?\nWAIT: yes",
      "SAY: Thank you. Let's find out.\nIDEA: They hide in caves\nWAIT: yes",
    ];
    SAMPLE = async (t, o) => (TOLD.push(o.context + t), { text: R.shift() });
    return fxOpen(id);
  }, ID);
  await wait(400);
  await p.evaluate(() => fxTutor(FXU));
  await p.click('#fxTutor [data-tut="go"]');
  await wait(400);
  await p.fill("#fxTutor textarea", "They hide in caves");
  await p.click('#fxTutor [data-tut="send"]');
  await wait(400);
  const t = await p.evaluate((id) => ({ i: fxSt().idea[id]?.first, told: TOLD[0], say: TUT.chat.at(-1).t }), ID);
  ok("IAm is told to ask it", /The big question: Flying thousands/.test(t.told) && /not asked yet/.test(t.told));
  ok(
    "what they tell him is kept as their first idea, and not read out",
    t.i?.t === "They hide in caves" && t.i.by === "iam" && !/caves/.test(t.say),
  );
  await p.evaluate((id) => {
    const at = FXALL.sections.find((s) => s.kind === "again").id;
    TUT.part = at;
    S.rfm = {};
    SAMPLE = async (t, o) => (
      TOLD.push(o.context + t),
      { text: "SAY: You know they go far. They stop to eat too.\nIDEA: They never stop\nCHECK: other\nWAIT: yes" }
    );
  }, ID);
  await p.fill("#fxTutor textarea", "They never stop");
  await p.click('#fxTutor [data-tut="send"]');
  await wait(400);
  const t2 = await p.evaluate(
    (id) => ({ i: fxSt().idea[id], mix: S.rfm["unit|" + id]?.mix, told: TOLD.at(-1), say: TUT.chat.at(-1).t }),
    ID,
  );
  ok(
    "when IAm teaches, he puts the last answer right and the unit comes back",
    t2.i.last?.t === "They never stop" &&
      t2.i.check === "other" &&
      !!t2.mix &&
      /trip pays off/.test(t2.told) &&
      !/CHECK/.test(t2.say),
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.evaluate(() => fxOpen("math.patterns.repeating-patterns.L1"));
  await wait(500);
  ok(
    "a unit that is not on trial is as it was",
    await p.evaluate(
      () => !FXALL.sections.some((s) => ["again", "teach"].includes(s.kind)) && !document.querySelector(".fxloop"),
    ),
  );
  if (errs.length) ok("no page errors: " + errs.slice(0, 3).join(" | "), false);
  console.log(out.join("\n"));
  const bad = out.filter((x) => x.startsWith("FAIL")).length;
  console.log(bad ? `loop: ${bad} problem(s)` : "loop: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})().catch((e) => {
  console.log(out.join("\n") + "\nFAIL " + e.message.slice(0, 600));
  process.exit(1);
});
