// IAm teaching a unit by talking, with a stand-in for the AI that sends back scripted replies. It checks the plumbing:
// the button, what IAm is told, how he marks parts done, what is remembered, and picking up in a later sitting.
// (How well IAm teaches needs the real AI and a child.)   node app/tests/tutor.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const ID = "sci.food.healthy-food.L1";
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 320, height: 700 } })).newPage(),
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
            r.show !== undefined && "SHOW: " + r.show,
            r.say !== undefined && "SAY: " + r.say,
            r.done?.length && "DONE: " + r.done.join(" "),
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
        SENT.push({ prompt: (opts?.context || "") + "\n" + prompt, opts });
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
  ok("AI locked: the credits screen opens, no lesson", await p.evaluate(() => ui.sheet?.mode === "billing" && !TUT));
  await p.evaluate(() => goBack());
  await p.waitForTimeout(600);
  await p.evaluate((id) => fxOpen(id), ID);
  await p.waitForTimeout(900);

  // 2. AI on: a first sitting asks the parent once, then IAm starts with the whole unit in front of him
  await p.evaluate(() => (S.aiPlan = "on"));
  const wait = (say, extra = {}) => ({ say, wait: true, move: { do: "stay" }, sum: "x", kid: {}, ...extra });
  await stub([
    wait("Hi {name}! Here's a puzzle. Is there water hiding inside a biscuit?", {
      sum: "Started with the cucumber and biscuit puzzle.",
      kid: { likes: ["space"], hard: [], style: "likes to guess first", notes: [] },
    }),
  ]);
  await p.click('#fxDlg [data-fx="tutor"]');
  await p.waitForTimeout(300);
  ok("parent is told what is sent", /credit/.test((await state()).screen));
  ok("nothing sent before the parent says Start", (await p.evaluate(() => SENT.length)) === 0);
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(400);
  let st = await state();
  const first = await p.evaluate(() => SENT[0]);
  ok("first reply shows, with the child's name filled in", /Hi Liri!/.test(st.screen));
  ok("the name never goes to the AI", !/Liri/.test(first.prompt));
  ok(
    "the cheap model (Haiku), no second consent box",
    first.opts.modelTier === "quick" && first.opts.consented === true,
  );
  ok("logged as the tutor", first.opts.log.kind === "tutor" && first.opts.log.place === "tutor:" + ID);
  const order = await p.evaluate(() => TUT.flow.main.map((s) => s.id));
  ok(
    "the Main flow is the unit page's Main flow tab",
    JSON.stringify(order) ===
      JSON.stringify(
        await p.evaluate(() => fxTabOrder(TUT.u, FXALL.sections, "main").map((i) => FXALL.sections[i].id)),
      ),
  );
  const at = order.map((id) => first.prompt.indexOf("PART " + (order.indexOf(id) + 1) + " - " + id + ":"));
  ok(
    "every Main flow part is in the prompt, in order",
    at.every((n, i) => n > 0 && (i === 0 || n > at[i - 1])),
  );
  ok(
    "each part's own text is in full, not just its name",
    await p.evaluate((pr) => TUT.flow.main.every((s) => pr.includes(tutText(s.id, 5000).slice(0, 80))), first.prompt),
  );
  ok(
    "the optional parts are listed with what each is",
    /OPTIONAL PARTS/.test(first.prompt) && /a1: The Feely Bag[^|]*\) - In this activity/.test(first.prompt),
  );
  ok(
    "IAm is told to teach every part in order",
    /Teach every Main flow part, fully, in the order listed/.test(first.prompt),
  );
  ok("remembers what the child likes", st.kid.likes.includes("space") && st.kid.style === "likes to guess first");

  // 3. a side question that an optional part answers: IAm is handed that part's text
  await stub([wait("Great question.")]);
  await say("can we play the water keeper game");
  const side = await p.evaluate(() => SENT[0].prompt);
  ok("what they said is in the talk", /Child: can we play the water keeper/.test(side));
  const ctxNow = await p.evaluate(() => SENT[0].opts.context);
  ok(
    "the unit goes as a separate part, the same on every turn, so the server can keep it",
    ctxNow === first.opts.context && /PART 1 - /.test(ctxNow),
  );
  ok("what the child says is not in that kept part", !/water keeper/.test(ctxNow) && !/Child:/.test(ctxNow));

  // 4. the parts IAm says he has finished are marked done, whatever they are, and the app knows
  await stub([wait("You've got it.", { done: [order[0], order[1], "nonsense"], sum: "done two" })]);
  await say("so water is inside food");
  st = await state();
  ok(
    "parts he says are done are marked done",
    st.done.includes("man:" + order[0]) && st.done.includes("man:" + order[1]),
  );
  ok("an id that is not in the unit is ignored", !st.done.includes("man:nonsense"));
  await stub([wait("ok")]);
  await say("what now");
  const p2 = await p.evaluate(() => SENT[0].prompt);
  ok("done parts are marked and their text is not sent again", /\[DONE\]/.test(p2));
  ok("IAm is pointed at the next part to teach", new RegExp("The app has you on PART 3").test(p2));

  // 4b. IAm keeps talking by himself until he needs an answer, up to a limit, and the child can cut in
  const part = (t, w = false) => wait(t, { wait: w });
  await stub([
    part("Once upon a time."),
    part("Then the pot."),
    part("Then the rice."),
    part("Now, what did the rice need?"),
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
  await stub([...Array.from({ length: 12 }, (_, i) => part("More story " + i)), part("Shall we go on?", true)]);
  await say("more");
  await p.waitForTimeout(1400);
  sent = await p.evaluate(() => SENT.map((x) => x.prompt));
  ok("there is no limit: he carries on until he needs an answer", sent.length === 13);
  await p.evaluate(() => {
    window.SENT = [];
    let n = 0;
    SAMPLE = async (prompt, o) => {
      SENT.push((o?.context || "") + "\n" + prompt);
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

  // 4c. replies with quotation marks (stories), plain text with no labels, and broken JSON are all still heard
  await stub([
    'SAY: Paati said, "come here, Kavya!" and Kavya ran.\nWAIT: yes\nSUM: story started',
    "Just plain words with no labels at all, ok?",
    '{"say": "She said "hello" and smiled", "wait": true, "sum": "x"}',
  ]);
  await say("tell it");
  await say("and then");
  await say("and then?");
  await p.waitForTimeout(300);
  const rough = (await state()).screen.split("tell it").pop();
  ok("a story with quotation marks is shown whole", /Paati said, "come here, Kavya!" and Kavya ran\./.test(rough));
  ok("a reply with no labels is still said", /Just plain words with no labels at all, ok\?/.test(rough));
  ok("broken JSON is rescued, not lost", /She said "hello" and smiled/.test(rough));
  ok("no lost my words message", !/lost my words/.test(rough));

  // 4d. an empty answer is asked for again once, and words before the labels (or markdown labels) still count
  await stub(["", "Second try worked, ok?"]);
  await say("I don't know");
  ok(
    "an empty reply is asked for again",
    (await state()).screen.includes("Second try worked") && (await p.evaluate(() => SENT.length)) === 2,
  );
  await stub(["Plain start of the reply, ok?\nSUM: something"]);
  await say("hm");
  ok("words before the labels are what he says", (await state()).screen.includes("Plain start of the reply"));
  await stub(["**SAY:** Bold label here, ok?\n**WAIT:** yes"]);
  await say("hm2");
  ok(
    "bold labels are read",
    /Bold label here, ok\?/.test((await state()).screen) && !/\*\*/.test((await state()).screen),
  );

  // 5. a failing AI and an empty reply say so kindly
  await stub([{ fail: "rate_limited" }]);
  await say("hello");
  st = await state();
  ok(
    "a failed call shows an error line",
    /tomorrow|busy|try again|lot/i.test(st.screen.split("\n").slice(-1)[0] + st.screen),
  );
  await stub([""]);
  await say("hello again");
  ok("an empty reply asks to say it again", /say that again/.test((await state()).screen));

  // 6. another sitting: closed, reopened (a new session of the app): IAm knows where they got to and what the child is like
  await p.evaluate(() => document.getElementById("fxTutor").close());
  const saved = await p.evaluate(() => JSON.stringify(S.tutor));
  await p.evaluate(() => {
    TUT = null;
    FXALL = [];
  });
  await p.evaluate((id) => fxOpen(id), ID);
  await p.waitForTimeout(700);
  await stub([wait("Welcome back {name}.", { sum: "Back again." })]);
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
  ok("IAm is told what the child likes", /They love: [^\n]*space/.test(back) && /likes to guess first/.test(back));
  ok("parts done last time are still marked", /\[DONE\]/.test(back));
  ok("memory is saved with the family's data", JSON.parse(saved).units[ID].turns >= 8);
  ok(
    "two devices' memories merge",
    await p.evaluate(() => {
      const side = (updatedAt, tutor) => ({ setup: true, updatedAt, tutor }),
        m = joinFamily(
          null,
          side(2, { kid: { likes: ["a"], hard: [], notes: [], style: "" }, units: { x: { ts: 2, sum: "new" } } }),
          side(1, {
            kid: { likes: ["b"], hard: [], notes: [], style: "" },
            units: { x: { ts: 1, sum: "old" }, y: { ts: 1 } },
          }),
        ).tutor;
      return m.units.x.sum === "new" && !!m.units.y && m.kid.likes.includes("a") && m.kid.likes.includes("b");
    }),
  );

  // IAm offers the lesson when a unit opens, once for each unit while the app stays open
  await p.evaluate(() => (S.tutorMute = false));
  await p.evaluate(() => document.getElementById("fxTutor")?.close());
  await p.waitForTimeout(600);
  await p.evaluate((id) => (ui.tutOffered = new Set()) && fxOpen(id), ID);
  await p.waitForTimeout(900);
  ok(
    "IAm offers the lesson in a cloud, and welcomes the child back",
    await p.evaluate(() => /Welcome back/.test(document.querySelector(".tutoffer .fxm")?.innerText || "")),
  );
  ok(
    "only the lion already on screen asks: no second one",
    await p.evaluate(() => !document.querySelector(".tutoffer .iam") && !!document.getElementById("fxFab")),
  );
  await p.click('#fxDlg [data-fx="tutorno"]');
  ok("Not now takes the cloud away", !(await p.$(".tutoffer")));
  // coming straight into the unit (from Today) he offers too
  await p.evaluate((id) => (ui.tutOffered = new Set()) && fxOpen(id, true), ID);
  await p.waitForTimeout(900);
  ok("he offers when Today sends the child straight in", !!(await p.$(".tutoffer")));
  await p.click('#fxDlg [data-fx="tutorno"], .tutoffer [data-fx="tutorno"]');
  // coming from a button for one part (a project from Today), he offers that part, and the lesson starts on it
  const want = await p.evaluate(async (id) => {
    ui.tutOffered = new Set();
    await fxOpen(id);
    const c =
        FXALL.find((x) => FXALL.sections.find((q) => q.id === x.sec)?.kind === "projects") || FXALL[FXALL.length - 1],
      sec = FXALL.sections.find((q) => q.id === c.sec);
    ui.tutOffered = new Set();
    await fxOpen(id, false, "", c.key);
    window.WANT = sec.id;
    return sec.title;
  }, ID);
  await p.waitForTimeout(900);
  ok(
    "the offer names the part the button led to",
    await p.evaluate((w) => (document.querySelector(".tutoffer .fxm")?.innerText || "").includes("“" + w + "”"), want),
  );
  await p.click('.tutoffer [data-fx="tutoryes"]');
  ok("saying yes starts the lesson on that part", await p.evaluate(() => TUT?.focus?.id === window.WANT));
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.waitForTimeout(300);
  // a button for a part by its id (a project's "Start" on Today) names the part too, and the yes button can be tapped
  const sid = await p.evaluate(async (id) => {
    ui.tutOffered = new Set();
    const sec = FXALL.sections.find((q) => q.kind === "projects") || FXALL.sections[FXALL.sections.length - 1];
    await fxOpen(id, false, "", "", sec.id);
    window.WANT = sec.id;
    return sec.title;
  }, ID);
  await p.waitForTimeout(900);
  ok(
    "a part opened by its id is offered by name, and the yes button is on top",
    await p.evaluate((w) => {
      const yes = document.querySelector('.tutoffer [data-fx="tutoryes"]'),
        r = yes?.getBoundingClientRect(),
        top = r && document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      return (document.querySelector(".tutoffer .fxm")?.innerText || "").includes("“" + w + "”") && yes?.contains(top);
    }, sid),
  );
  await p.evaluate(() => fxChat("", false, iamWhere()));
  await p.waitForTimeout(300);
  ok(
    "IAm's own chat offers that part, and the lesson starts on it",
    await p.evaluate(() => (document.querySelector('#fxChat [data-cx="teach"]')?.innerText || "").includes("“")),
  );
  await p.click('#fxChat [data-cx="teach"]');
  await p.waitForTimeout(400);
  ok("the chat button starts the lesson on that part", await p.evaluate(() => TUT?.focus?.id === window.WANT));
  await p.evaluate(() => document.getElementById("fxTutor").close());
  // the chat with IAm on a unit has a way into the lesson too
  await p.evaluate(() => fxChat("", false, iamWhere()));
  await p.waitForTimeout(300);
  ok(
    "the chat on a unit offers to continue teaching it",
    await p.evaluate(() =>
      /teaching this unit|Teach me/.test(document.querySelector('#fxChat [data-cx="teach"]')?.innerText || ""),
    ),
  );
  ok(
    "the chat has the lesson's header: voice button and chapter line",
    await p.evaluate(
      () => !!document.querySelector('#fxChat [data-cx="mute"]') && !!document.querySelector("#fxChat .iamchap"),
    ),
  );
  const was = await p.evaluate(() => !!S.tutorMute);
  await p.click('#fxChat [data-cx="mute"]');
  ok("its voice button is the same setting as the lesson's", (await p.evaluate(() => !!S.tutorMute)) === !was);
  await p.click('#fxChat [data-cx="mute"]');
  await p.click('#fxChat [data-cx="teach"]');
  await p.waitForTimeout(400);
  ok(
    "it opens the lesson",
    await p.evaluate(() => document.getElementById("fxTutor").open && !document.getElementById("fxChat").open),
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.evaluate((id) => fxOpen(id), ID);
  await p.waitForTimeout(700);
  ok("he does not ask again for the same unit", !(await p.$(".tutoffer")));
  await p.evaluate((id) => (ui.tutOffered = new Set()) && fxOpen(id), ID);
  await p.waitForTimeout(900);
  await p.click('#fxDlg [data-fx="tutoryes"]');
  await p.waitForTimeout(300);
  ok(
    "Yes opens the lesson",
    await p.evaluate(() => document.getElementById("fxTutor").open && !document.querySelector(".tutoffer")),
  );
  // IAm can put a picture, drawing, table or equation from the unit on the child's screen as he talks
  const pic = await p.evaluate(() => {
    const n = FXALL.findIndex((c) => tutIsPic(c)),
      marked = tutCards(FXALL[n].sec).join(" ").includes(`[picture ${n}:`);
    REPLIES.length = 0;
    REPLIES.push(
      { say: "Look at the picture here.", show: String(n), wait: true },
      { say: "Nothing to show now.", show: String(n), wait: true },
    );
    return [n, marked];
  });
  ok("a card that shows something is marked with its number for IAm", pic[0] >= 0 && pic[1]);
  await say("show me");
  await p.waitForTimeout(300);
  ok(
    "a picture IAm points at appears on the board above the chat",
    await p.evaluate(
      (n) => TUT.chat.at(-1).show.includes(n) && document.querySelectorAll("#fxTutor .tutpic").length === 1,
      pic[0],
    ),
  );
  await say("again");
  await p.waitForTimeout(300);
  ok(
    "the same picture is not shown twice, and a picture card keeps no buttons",
    await p.evaluate((n) => TUT.chat.at(-1).show.length === 0 && !/<button/.test(tutPicHtml(n)), pic[0]),
  );
  ok(
    "only the picture is shown, never the card's words",
    await p.evaluate((n) => {
      const h = tutPicHtml(n);
      return /<img|<svg|<table|<figure/.test(h) && !/fxtxt|<h2|<p>/.test(h);
    }, pic[0]),
  );
  ok(
    "IAm is told to say when science has no deeper definition, and that charge is not a push or pull",
    await p.evaluate(
      () =>
        DATA.iam.method.includes("no deeper definition") &&
        DATA.iam.method.includes("not a push or a pull") &&
        DATA.iam.method.includes("say its name") &&
        DATA.iam.method.includes("short quiz") &&
        DATA.iam.method.includes("by microphone") &&
        DATA.iam.method.includes("same question more than twice") &&
        DATA.iam.method.includes("Know the time") &&
        DATA.iam.method.includes("another of the same kind") &&
        tutReply("PART: a1\nSAY: hi").part === "a1" &&
        DATA.iam.method.includes("wait until they say they have them"),
    ),
  );
  ok(
    "a free photo is not described by the drawing brief; a drawing is",
    await p.evaluate(
      () =>
        /real photograph/.test(
          tutPicNote({ html: '<div class="fximg  free"><img alt="a girl and an octopus"></div>' }),
        ) &&
        tutPicNote({ html: '<div class="fximg "><img alt="a girl and an octopus"></div>' }) === "a girl and an octopus",
    ),
  );
  ok(
    "two nos in a row to the same part are counted by the app, so he is not asked again",
    await p.evaluate(() => {
      const keep = TUT.chat.slice(),
        was = TUT.part;
      TUT.part = "zz";
      TUT.chat = [{ r: "me", t: "no", part: "zz" }];
      const r =
        tutStuck("I can't") &&
        !tutStuck("yes please") &&
        /Do NOT ask about it again/.test(tutPrompt("I can't", false, false, false)[1]);
      TUT.chat = keep;
      TUT.part = was;
      return r;
    }),
  );
  ok(
    "his place is kept: parts are found by id, title or number; the app names the part he is on, and a part set aside comes last; unmet parts are named off-limits",
    await p.evaluate(() => {
      const m = TUT.flow.main,
        keep = [TUT.part, TUT.skipped, TUT.met];
      TUT.part = null;
      TUT.skipped = new Set([m[0].id]);
      TUT.met = new Set();
      const pr = tutPrompt("hello", false, false, false).join("\n"),
        r =
          tutPartRef(m[1].id)?.id === m[1].id &&
          tutPartRef(m[1].title)?.id === m[1].id &&
          tutPartRef("PART 2")?.id === m[1].id &&
          new RegExp(
            "The app has you on PART " + (m.indexOf(m.find((x) => x !== m[0] && !tutDone(TUT.u.id, x))) + 1),
          ).test(pr) &&
          /Set aside for now/.test(pr) &&
          /met only these parts/.test(pr);
      [TUT.part, TUT.skipped, TUT.met] = keep;
      return r;
    }),
  );
  // the app keeps the part: finishing it hands over to the next one, and the prompt says so; he sees the last 30 lines
  ok(
    "the app tracks the part: done hands over to the next, the prompt names it, 30 lines of talk go with it",
    await p.evaluate(() => {
      const m = TUT.flow.main,
        keep = [TUT.part, TUT.skipped, TUT.chat],
        D = fxSt().done[TUT.u.id] || (fxSt().done[TUT.u.id] = {}),
        was = { ...D };
      TUT.skipped = null;
      Object.keys(D).forEach((k) => delete D[k]);
      TUT.part = m[0].id;
      const first = tutNow()?.id === m[0].id;
      tutMark([m[0].id]);
      const next = tutNow()?.id === m[1].id;
      TUT.chat = Array.from({ length: 40 }, (_, i) => ({ r: i % 2 ? "ai" : "me", t: "line number " + i }));
      const pr = tutPrompt("hi", false, false, false).join("\n");
      const r =
        first &&
        next &&
        pr.includes("line number 39") &&
        pr.includes("line number 10") &&
        !pr.includes("line number 9\n") &&
        !/\bPOS:/.test(pr) &&
        pr.includes("The app has you on PART 2");
      Object.keys(D).forEach((k) => delete D[k]);
      Object.assign(D, was);
      [TUT.part, TUT.skipped, TUT.chat] = keep;
      return r;
    }),
  );
  // the pictures sit on their own board: arrows go back and forth, and the chat can be scrolled without being pulled back down
  const board = await p.evaluate(() => {
    const keep = TUT.chat.slice(),
      two = FXALL.map((c, i) => i)
        .filter((i) => tutShowable(FXALL[i]))
        .slice(0, 2);
    TUT.live = null;
    TUT.chat.push({ r: "ai", t: "Two pictures.", show: two, part: TUT.part });
    for (let i = 0; i < 30; i++) TUT.chat.push({ r: "ai", t: "A line of words ".repeat(8), show: [] });
    tutDraw();
    const bd = document.querySelector("#fxTutor .tutboard"),
      first = bd.innerHTML,
      out = { shown: !bd.hidden, inChat: !!document.querySelector("#fxTutor .fxmsgs .tutpic") };
    TUT.at = 0;
    tutBoardDraw();
    out.back = bd.innerHTML !== first && /1 of /.test(bd.innerText);
    const box = document.querySelector("#fxTutor .fxmsgs"),
      bottom = () => box.scrollHeight - box.scrollTop - box.clientHeight < 5;
    out.atBottom = bottom();
    box.scrollTop = 0;
    box.dispatchEvent(new Event("scroll"));
    TUT.chat.push({ r: "ai", t: "More words", show: [] });
    tutDraw();
    out.stays = box.scrollTop === 0;
    box.scrollTop = 1e9;
    box.dispatchEvent(new Event("scroll"));
    TUT.chat.push({ r: "ai", t: "Even more", show: [] });
    tutDraw();
    out.follows = bottom();
    TUT.chat = keep;
    tutDraw();
    return out;
  });
  ok(
    "pictures on a board with arrows; scrolling up is not pulled back down; at the bottom it follows",
    board.shown && !board.inChat && board.back && board.atBottom && board.stays && board.follows,
  );
  // equations written in a card's words are found, marked for IAm, and shown large
  const eq = await p.evaluate(() => {
    const t = (h) => tutEqs({ html: h });
    return [
      t("<p>So 3 + 4 = 7 and 12 ÷ 4 = 3.</p>"),
      t("<p>Burn it: 2H₂ + O₂ → 2H₂O</p>"),
      t("<p>We are well - known and it is 5 good.</p>"),
      t("<p>and = say, force E=mc² and speed = distance / time</p>"),
    ];
  });
  ok(
    "equations in words are found, and ordinary words are not",
    eq[0].join("|") === "3 + 4 = 7|12 ÷ 4 = 3" &&
      eq[1][0] === "2H₂ + O₂ → 2H₂O" &&
      eq[2].length === 0 &&
      eq[3].join("|") === "E = mc²|speed = distance / time",
  );
  // the running count of credits in the lesson
  await p.evaluate(() => {
    window.DK_PLATFORM = { plus: () => ({ tutorCredits: window.CR }) };
    window.CR = 100;
    TUT.from = undefined;
    tutDraw();
    window.CR = 97;
    tutDraw();
  });
  ok(
    "the lesson shows credits left and used",
    (await p.evaluate(() => document.querySelector("#fxTutor .tutcr").innerText)) === "97 credits left\n3 used now",
  );
  // the plain IAm chat knows about the lessons
  const recent = await p.evaluate((id) => {
    S.tutor = { kid: { likes: ["space"], hard: [], style: "", notes: [] }, units: {} };
    S.tutor.units[id] = {
      ts: 5,
      last: "2026-12-19",
      sum: "Talked about biscuits and water.",
      tail: [{ r: "ai", t: "So where did the water go?" }],
    };
    return tutRecent();
  }, ID);
  ok(
    "the IAm chat is told about recent lessons",
    /biscuits and water/.test(recent) && /where did the water go/.test(recent) && /newest first/.test(recent),
  );
  // where credits went
  await p.evaluate(() => {
    ui.usage = [
      { kind: "tutor", place: "tutor:" + "sci.food.healthy-food.L1", credits: 3 },
      { kind: "tutor", place: "tutor:" + "sci.food.healthy-food.L1", credits: 2 },
      { kind: "iam", place: "", credits: 4 },
      { kind: "voice", place: "speak", credits: 1.5 },
    ];
  });
  const use = await p.evaluate(() => usageBody());
  ok(
    "credits are listed by lesson and by chat",
    /6.5 AI Tutor credits and 4 AI credits used/.test(use) &&
      /Chatting with IAm/.test(use) &&
      /2 answers/.test(use) &&
      /IAm's deep voice/.test(use),
  );

  // the AI Tutor part of the credits screen: two voices to hear and choose, a forecast for each, one top-up button
  const card = await p.evaluate(() => {
    window.UP = [];
    window.PLAYED = [];
    window.DK_PLATFORM = {
      plus: () => ({
        loaded: true,
        credits: 5,
        tutorCredits: 40,
        tutorPacks: [{ credits: 50, inr: 150 }],
        prices: [],
        history: [],
      }),
      upgrade: async (o) => (UP.push(o.kind), true),
    };
    window.Audio = class {
      constructor(src) {
        PLAYED.push(src);
      }
      play() {
        return Promise.resolve();
      }
      pause() {}
    };
    S.tutorPhone = false;
    return tutorCard(window.DK_PLATFORM.plus()) + voiceBody();
  });
  ok(
    "the AI Tutor card shows credits left, a forecast per voice and one top-up",
    /40 left/.test(card) &&
      /3 credits<\/b> \(about ₹9\)/.test(card) &&
      /23 credits<\/b> \(about ₹69\)/.test(card) &&
      (card.match(/data-act="tutorup"/g) || []).length === 2 &&
      (card.match(/data-act="tutsample"/g) || []).length === 2,
  );
  await p.evaluate(() => {
    ACT.tutchoose({ dataset: { v: "phone" } });
    ACT.tutsample({ dataset: { v: "iam" } });
    ACT.tutorup();
  });
  await p.waitForTimeout(300);
  ok(
    "choosing, hearing and topping up work",
    await p.evaluate(() => S.tutorPhone === true && PLAYED[0] === "media/ui/iam-voice-hall.mp3" && UP[0] === "tutor"),
  );
  // IAm's deep voice comes in five styles; tapping one chooses it and plays its sample
  const sty = await p.evaluate(() => {
    PLAYED.length = 0;
    ACT.tutstyle({ dataset: { s: "warm" } });
    return [S.tutorStyle, PLAYED[0], tutStyle().rate, voiceBody().includes('data-s="deeper"')];
  });
  ok(
    "a voice style can be chosen and heard",
    sty[0] === "warm" && sty[1] === "media/ui/iam-voice-warm.mp3" && sty[2] === 0.8 && sty[3],
  );
  // the phone's voice: the family sets pitch and speed; which voice speaks is the phone's own setting
  const tune = await p.evaluate(() => {
    voxTune("pitch", 0.8);
    voxTune("rate", 0.9);
    const u = voxUtter("hi"),
      card = phoneVoiceTune();
    return [
      u.pitch.toFixed(2),
      u.rate.toFixed(2),
      u.voice,
      card.includes('id="tutPitch"') && card.includes("text-to-speech"),
    ];
  });
  ok(
    "pitch and speed are set in the app, the voice in the phone's settings",
    tune[0] === "0.80" && tune[1] === "0.90" && !tune[2] && tune[3],
  );
  // IAm's opening message and the credits line fit a narrow phone: nothing runs off the side, the count is two whole lines
  const narrow = await p.evaluate(async (id) => {
    document.getElementById("fxTutor")?.close();
    DK_PLATFORM.plus = () => ({ loaded: true, credits: 5, tutorCredits: 100, tutorPacks: [], prices: [], history: [] });
    DK_PLATFORM.speak = async () => new Blob();
    S.tutorPhone = true;
    fxTutor(DATA.units[id]);
    const m = document.querySelector("#fxTutor .fxmsgs"),
      cr = document.querySelector("#fxTutor .tutcr");
    return [
      m.scrollWidth <= m.clientWidth,
      cr.querySelectorAll("b,span").length === 2,
      cr.getBoundingClientRect().height < 60,
    ];
  }, ID);
  ok("the opening message and the credits line fit a narrow screen", narrow.every(Boolean));
  // a lesson without AI Tutor credits sends the parent to the top-up instead of starting
  await p.evaluate((id) => {
    document.getElementById("fxTutor")?.close();
    DK_PLATFORM.plus = () => ({ loaded: true, credits: 5, tutorCredits: 0, tutorPacks: [], prices: [], history: [] });
    fxTutor(DATA.units[id]);
  }, ID);
  ok(
    "no tutor credits: the credits screen opens",
    await p.evaluate(() => !document.getElementById("fxTutor")?.open && ui.sheet?.mode === "billing"),
  );

  console.log(out.join("\n"));
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
  process.exit(out.some((l) => l.startsWith("FAIL")) || errs.length ? 1 : 0);
})();
