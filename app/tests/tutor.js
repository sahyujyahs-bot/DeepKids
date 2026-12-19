// IAm teaching a unit by talking, with a stand-in for the AI that sends back scripted replies. It checks the plumbing:
// the button, what IAm is told, how each reply moves the lesson, what is remembered, and picking up in a later sitting.
// (How well IAm teaches needs the real AI and a child.)   node app/tests/tutor.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const ID = "sci.food.healthy-food.L1";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [],
    out = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.evaluate(() => {
    Object.assign(S, { setup: true, child: "Liri", age: 6, board: "combined", subjects: ["sci"], levels: { sci: 1 } });
    S.guide = { on: false };
    S.tutorMute = true; // voice has its own test (tutorvoice.js)
    ob = null;
    render();
  });
  const ok = (name, v) => out.push(`${v ? "ok  " : "FAIL"} ${name}`);
  const state = () =>
    p.evaluate((id) => {
      const D = fxSt().done[id] || {};
      return {
        cur: TUT?.cur,
        offer: TUT?.offer,
        repl: TUT?.repl,
        done: Object.keys(D).filter((k) => k.startsWith("man:")),
        mem: S.tutor?.units?.[id],
        kid: S.tutor?.kid,
        screen: document.querySelector("#fxTutor .fxmsgs")?.innerText,
      };
    }, ID);
  // the AI stand-in: records what it was sent and answers from a list
  const stub = (replies) =>
    p.evaluate((replies) => {
      window.SENT = [];
      window.REPLIES = replies.map((r) => (r instanceof Object && !r.fail ? { wait: true, ...r } : r));
      window.TAGGED = (r) => {
        if (typeof r === "string") return { text: r };
        if (!r) return { text: "" };
        const k = r.kid || {};
        return {
          text: [
            r.say !== undefined && "SAY: " + r.say,
            "MOVE: " + (r.move?.do || "stay") + (r.move?.sec ? " " + r.move.sec : ""),
            r.wait && "WAIT: yes",
            "SUM: " + (r.sum || ""),
            "LIKES: " + (k.likes || []).join("; "),
            "HARD: " + (k.hard || []).join("; "),
            "STYLE: " + (k.style || ""),
            "NOTES: " + (k.notes || []).join("; "),
          ]
            .filter(Boolean)
            .join("\n"),
        };
      };
      SAMPLE = async (prompt, opts) => {
        SENT.push({ prompt, opts });
        const r = REPLIES.shift();
        if (r instanceof Object && r.fail) throw Object.assign(new Error(r.fail), { code: r.fail });
        return TAGGED(r);
      };
    }, replies);
  const say = async (text) => {
    await p.fill("#fxTutor textarea", text);
    await p.click('#fxTutor [data-tut="send"]');
    await p.waitForTimeout(250);
  };

  // 1. the button is on the unit's page; with AI locked it opens the Plus page, not a lesson
  await p.evaluate((id) => fxOpen(id), ID);
  await p.waitForTimeout(900);
  ok("button on the unit page", !!(await p.$('#fxDlg [data-fx="tutor"]')));
  await p.click('#fxDlg [data-fx="tutor"]');
  await p.waitForTimeout(300);
  ok(
    "AI locked: Plus page, no lesson",
    await p.evaluate(() => !!document.querySelector("#fxChat [data-cx=plus]") && !TUT),
  );
  await p.evaluate(() => document.getElementById("fxChat").close());

  // 2. AI on: a first sitting asks the parent once, then IAm starts
  await p.evaluate(() => (S.aiPlan = "on"));
  await stub([
    {
      say: "Hi {name}! Here's a puzzle. Is there water hiding inside a biscuit?",
      move: { do: "stay" },
      sum: "Started with the cucumber and biscuit puzzle.",
      kid: { likes: ["space"], hard: [], style: "likes to guess first", notes: [] },
    },
  ]);
  await p.click('#fxDlg [data-fx="tutor"]');
  await p.waitForTimeout(300);
  ok("parent is told what is sent", /one AI credit/.test((await state()).screen));
  ok("nothing sent before the parent says Start", (await p.evaluate(() => SENT.length)) === 0);
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(400);
  let st = await state();
  const first = await p.evaluate(() => SENT[0]);
  ok("first reply shows, with the child's name filled in", /Hi Liri!/.test(st.screen));
  ok("the name never goes to the AI", !/Liri/.test(first.prompt));
  ok(
    "asked for the cheap model, no second consent box",
    first.opts.modelTier === "quick" && first.opts.consented === true,
  );
  ok("logged as the tutor", first.opts.log.kind === "tutor" && first.opts.log.place === "tutor:" + ID);
  ok(
    "IAm is told the Main flow in order and the optional parts",
    /Main flow, in order/.test(first.prompt) &&
      /Optional parts you can offer/.test(first.prompt) &&
      /g1: Wet, Damp or Dry/.test(first.prompt),
  );
  ok(
    "every optional part is described, the first one too",
    /a1: The Feely Bag[^|]*\) - In this activity/.test(first.prompt),
  );
  const order = await p.evaluate(() => TUT.flow.main.map((s) => s.id));
  ok(
    "the Main flow is the unit page's Main flow tab",
    JSON.stringify(order) ===
      JSON.stringify(
        await p.evaluate(() => fxTabOrder(TUT.u, FXALL.sections, "main").map((i) => FXALL.sections[i].id)),
      ),
  );
  ok("starts on the first Main flow part", st.cur === order[0]);
  ok("remembers what the child likes", st.kid.likes.includes("space") && st.kid.style === "likes to guess first");

  // 3. a side question that an optional part answers: IAm is handed that part's text
  await stub([
    {
      say: "Good question. Let's try sorting foods.",
      move: { do: "stay" },
      sum: "Wandered into sorting foods.",
      kid: {},
    },
  ]);
  await say("can we play the water keeper bean counting game");
  const side = await p.evaluate(() => SENT[0].prompt);
  ok(
    "an optional part that fits is given in full",
    /Optional parts that fit what they just said/.test(side) &&
      /Water Keeper/.test(side.split("Optional parts that fit")[1] || ""),
  );
  ok("what they said is in the talk", /Child: can we play the water keeper/.test(side));

  // 4. finishing a part: it is marked done and IAm moves to the next one
  await stub([
    { say: "You've got it. Next, the core ideas.", move: { do: "next" }, sum: "Finished the first part.", kid: {} },
  ]);
  await say("so water is inside food");
  st = await state();
  ok("first part marked done", st.done.includes("man:" + order[0]));
  ok("moved to the second Main flow part", st.cur === order[1]);

  // 4b. IAm keeps talking by himself until he needs an answer, up to a limit, and the child can cut in
  const part = (t, wait = false) => ({ say: t, wait, move: { do: "stay" }, sum: "x", kid: {} });
  await stub([
    part("Once upon a time."),
    part("Then the pot."),
    part("Then the rice."),
    part("Now, what did the rice need?", false),
    part("never"),
  ]);
  await say("tell me the whole story");
  await p.waitForTimeout(600);
  let sent = await p.evaluate(() => SENT.map((x) => x.prompt));
  ok("he carries on by himself until he asks something", sent.length === 4);
  ok(
    "a carry-on is not shown as something the child said",
    /Carry straight on/.test(sent[1]) && !/Carry straight on/.test(sent[0]),
  );
  await stub(Array.from({ length: 14 }, (_, i) => part("More story " + i)));
  await say("more");
  await p.waitForTimeout(900);
  sent = await p.evaluate(() => SENT.map((x) => x.prompt));
  ok("he checks in after a long stretch", sent.length === 9 && /asking if they would like you to go on/.test(sent[8]));
  // a child who speaks while the next piece is still on its way cuts in: that answer is dropped
  await p.evaluate(() => {
    window.SENT = [];
    let n = 0;
    SAMPLE = async (prompt) => {
      SENT.push(prompt);
      const k = n++;
      await new Promise((r) => setTimeout(r, k === 0 ? 400 : 10));
      return TAGGED({
        say: k === 0 ? "OLD PIECE" : "Answer to the interruption.",
        wait: true,
        move: { do: "stay" },
        sum: "x",
        kid: {},
      });
    };
    tutTurn("tell me");
  });
  await p.waitForTimeout(100);
  await p.fill("#fxTutor textarea", "wait, why?");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(700);
  const cut = await state();
  ok(
    "cutting in while he thinks: the old answer is dropped",
    !/OLD PIECE/.test(cut.screen) && /Answer to the interruption/.test(cut.screen),
  );
  ok("and his next turn knows what they said", /Child: wait, why\?/.test(await p.evaluate(() => SENT[1])));

  // 4b2. replies with quotation marks (stories), plain text with no labels, and broken JSON are all still heard
  await stub([
    'SAY: Paati said, "come here, Kavya!" and Kavya ran.\nMOVE: stay\nWAIT: yes\nSUM: story started',
    "Just plain words with no labels at all, ok?",
    '{"say": "She said "hello" and smiled", "wait": true, "move": {"do": "stay"}, "sum": "x"}',
  ]);
  await say("tell it");
  await say("and then");
  await say("and then?");
  await p.waitForTimeout(300);
  const rough = (await state()).screen;
  ok("a story with quotation marks is shown whole", /Paati said, "come here, Kavya!" and Kavya ran\./.test(rough));
  ok("a reply with no labels is still said", /Just plain words with no labels at all, ok\?/.test(rough));
  ok("broken JSON is rescued, not lost", /She said "hello" and smiled/.test(rough));
  ok("no lost my words message", !/lost my words/.test(rough.split("tell it").pop()));

  // 4c. an optional part never starts on its own: without an offer and a yes the lesson stays on the Main flow part
  const kept = (await state()).cur;
  await stub([{ say: "Let me tell you a story.", move: { do: "start", sec: "a3" }, sum: "x", kid: {} }]);
  await say("hmm ok");
  ok("an unasked optional part does not take over", (await state()).cur === kept);

  // 5. an offer: yes starts it, finishing it returns to the Main flow
  await stub([{ say: "Want to play a food sorting game?", move: { do: "offer", sec: "g2" }, sum: "x", kid: {} }]);
  await say("ok I get it");
  ok("offer is pending", (await state()).offer === "g2");
  await stub([{ say: "Brilliant, here we go.", move: { do: "start", sec: "g2" }, sum: "x", kid: {} }]);
  await say("yes");
  st = await state();
  ok("optional part started", st.cur === "g2" && st.mem.opt.g2 === "yes" && !st.offer);
  // a part with several ideas is taught one idea at a time: "next" moves to the next idea, and only the last closes the part
  const ideas = await p.evaluate(() => tutCards("g2").length);
  await stub([{ say: "First idea done.", move: { do: "next" }, sum: "x", kid: {} }]);
  await say("done");
  st = await state();
  ok(
    "one idea done does not close a part that has more",
    ideas < 2 || (st.cur === "g2" && !st.done.includes("man:g2") && (await p.evaluate(() => TUT.pt)) === 1),
  );
  for (let i = 0; i < ideas; i++) {
    await stub([{ say: "That was fun. Back to the core ideas.", move: { do: "next" }, sum: "x", kid: {} }]);
    await say("done");
    if (i === 0 && ideas > 1)
      ok("IAm is shown the idea he is on", /You are on idea 2:/.test(await p.evaluate(() => SENT[0].prompt)));
  }
  st = await state();
  ok("optional part done, back on the Main flow", st.done.includes("man:g2") && st.cur === order[1]);
  await stub([{ say: "Want a story?", move: { do: "offer", sec: "a3" }, sum: "x", kid: {} }]);
  await say("hmm");
  await stub([{ say: "No problem.", move: { do: "decline" }, sum: "x", kid: {} }]);
  await say("no");
  st = await state();
  ok("a no is remembered and not offered again", st.mem.opt.a3 === "no" && !st.offer);
  await stub([{ say: "ok", move: { do: "stay" }, sum: "x", kid: {} }]);
  await say("what next");
  ok("IAm is told what was already declined", /a3 \(no\)/.test(await p.evaluate(() => SENT[0].prompt)));

  // 6. a child who doesn't want the activity: swap in an optional one, and finishing it counts for both
  const act = order.find((id) => /^a\d|^e\d/.test(id));
  await p.evaluate((a) => (TUT.cur = a), act);
  await stub([{ say: "Let's do this one instead.", move: { do: "swap", sec: "a1" }, sum: "x", kid: {} }]);
  await say("I don't want to cut things");
  st = await state();
  ok("swapped for an optional activity", st.cur === "a1" && st.repl === act);
  for (let i = 0; i < (await p.evaluate(() => tutCards("a1").length)); i++) {
    await stub([{ say: "Well done.", move: { do: "next" }, sum: "x", kid: {} }]);
    await say("finished");
  }
  st = await state();
  ok(
    "the swapped-in activity counts for the one it replaced",
    st.done.includes("man:a1") && st.done.includes("man:" + act),
  );

  // 7. a failing AI and a garbled reply say so kindly and don't move the lesson
  const before = (await state()).cur;
  await stub([{ fail: "rate_limited" }]);
  await say("hello");
  st = await state();
  ok(
    "a failed call shows an error line",
    /tomorrow|busy|try again|lot/i.test(st.screen.split("\n").slice(-1)[0] + st.screen),
  );
  await stub([{ oops: 1 }]);
  await say("hello again");
  st = await state();
  ok("a garbled reply asks to say it again", /say that again/.test(st.screen) && st.cur === before);

  // 8. another sitting: closed, reopened (a new session of the app): IAm knows where they got to and what the child is like
  await p.evaluate(() => document.getElementById("fxTutor").close());
  const saved = await p.evaluate(() => JSON.stringify(S.tutor));
  await p.evaluate((id) => {
    TUT = null;
    FXALL = [];
  }, ID);
  await p.evaluate((id) => fxOpen(id), ID);
  await p.waitForTimeout(700);
  await stub([{ say: "Welcome back {name}.", move: { do: "stay" }, sum: "Back again.", kid: {} }]);
  await p.click('#fxDlg [data-fx="tutor"]');
  await p.waitForTimeout(300);
  ok(
    "a returning child is welcomed back",
    /Welcome back/.test((await state()).screen) &&
      /Carry on/.test(await p.evaluate(() => document.querySelector("#fxTutor [data-tut=go]").innerText)),
  );
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(400);
  const back = await p.evaluate(() => SENT[0].prompt);
  ok("IAm is told where they got to last time", /Where you got to last time: /.test(back));
  ok("IAm is shown how the last sitting ended", /How that sitting ended:[\s\S]*You: /.test(back));
  ok("IAm is told never to quiz on an untold story or repeat a question", /Don't repeat a question/.test(back));
  ok("IAm is told what the child likes", /They like: space/.test(back) && /likes to guess first/.test(back));
  ok("done parts are marked in the Main flow", /\[done\]/.test(back));
  ok("memory is saved with the family's data", JSON.parse(saved).units[ID].turns >= 8);
  ok(
    "two devices' memories merge",
    await p.evaluate(() => {
      const m = mergeTutor(
        { kid: { likes: ["a"], hard: [], notes: [], style: "" }, units: { x: { ts: 2, sum: "new" } } },
        { kid: { likes: ["b"], hard: [], notes: [], style: "" }, units: { x: { ts: 1, sum: "old" }, y: { ts: 1 } } },
      );
      return m.units.x.sum === "new" && !!m.units.y && m.kid.likes.length === 2;
    }),
  );

  console.log(out.join("\n"));
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
  process.exit(out.some((l) => l.startsWith("FAIL")) || errs.length ? 1 : 0);
})();
