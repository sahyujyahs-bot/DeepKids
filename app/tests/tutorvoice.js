// IAm speaking and listening, with a pretend phone voice and a pretend microphone: each reply is spoken sentence by sentence,
// its words show as they are said, mute and typing stop him, the microphone turns what a child says into their next line,
// and with it on they go back and forth by themselves.   node app/tests/tutorvoice.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const ID = "sci.food.healthy-food.L1";
(async () => {
  const b = await chromium.launch(),
    ctx = await b.newContext({ viewport: { width: 400, height: 860 } }),
    p = await ctx.newPage(),
    errs = [],
    out = [];
  p.on("pageerror", (e) => errs.push(e.message));
  // the pretend voice: every sentence takes 60 ms a word, with a word mark for each word, unless told not to start
  await p.addInitScript(() => {
    window.SAID = [];
    window.CANCELS = 0;
    window.FAKE = { marks: true, start: true, hear: "water is inside the cucumber", listens: 0, aborts: 0 };
    window.SpeechSynthesisUtterance = class {
      constructor(t) {
        this.text = t;
      }
    };
    const synth = {
      speaking: false,
      getVoices: () => [],
      cancel() {
        CANCELS++;
        (synth.cur || {}).dead = true;
        synth.cur = null;
      },
      speak(u) {
        SAID.push(u.text);
        const me = (synth.cur = { dead: false }),
          words = u.text.split(/\s+/);
        if (!FAKE.start) return;
        setTimeout(() => !me.dead && u.onstart?.({}), 10);
        let at = 0;
        words.forEach((w, i) => {
          setTimeout(() => !me.dead && FAKE.marks && u.onboundary?.({ name: "word", charIndex: at }), 20 + i * 60);
          at += w.length + 1;
        });
        setTimeout(() => !me.dead && u.onend?.({}), 20 + words.length * 60);
      },
    };
    Object.defineProperty(window, "speechSynthesis", { value: synth, configurable: true });
    window.SpeechRecognition = class {
      start() {
        FAKE.listens++;
        this.t = setTimeout(() => {
          if (FAKE.hear) this.onresult?.({ results: [Object.assign([{ transcript: FAKE.hear }], { isFinal: true })] });
          this.onend?.();
        }, 50);
      }
      abort() {
        FAKE.aborts++;
        clearTimeout(this.t);
      }
    };
  });
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.evaluate(() => {
    Object.assign(S, { setup: true, child: "Liri", age: 6, board: "combined", subjects: ["sci"], levels: { sci: 1 } });
    S.guide = { on: false };
    S.aiPlan = "on";
    ob = null;
    render();
    window.SENT = [];
    window.REPLIES = [];
    SAMPLE = {
      json: async (prompt) => {
        SENT.push(prompt);
        return REPLIES.shift();
      },
    };
  });
  const ok = (name, v) => out.push(`${v ? "ok  " : "FAIL"} ${name}`);
  const reply = (say) => p.evaluate((say) => REPLIES.push({ say, move: { do: "stay" }, sum: "x", kid: {} }), say);
  const lastAi = () => p.evaluate(() => [...document.querySelectorAll("#fxTutor .fxm.ai")].pop()?.textContent || "");
  const said = () => p.evaluate(() => SAID.slice());
  const fake = (o) => p.evaluate((o) => Object.assign(FAKE, o), o);
  const open = async () => {
    await p.evaluate((id) => fxOpen(id), ID);
    await p.waitForTimeout(700);
    await p.evaluate(() => fxTutor(FXU));
  };
  const LINE = "Hi {name}! Is there water in a biscuit? Think about it, and tell me what you guess.";

  await open();
  ok(
    "the microphone and the voice buttons are there",
    !!(await p.$('#fxTutor [data-tut="mic"]')) && !!(await p.$('#fxTutor [data-tut="mute"]')),
  );
  ok(
    "the lion does not cover the lesson",
    await p.evaluate(() => getComputedStyle(document.getElementById("fxFab")).display === "none"),
  );
  ok(
    "parent is told about the microphone",
    /microphone/.test(await p.evaluate(() => document.querySelector("#fxTutor .fxmsgs").innerText)),
  );

  // 1. a reply is spoken sentence by sentence, with the child's name, and the words arrive as he says them
  await reply(LINE);
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(350);
  const mid = await lastAi();
  ok(
    "midway only some of the words are on the screen",
    mid.length > 0 &&
      mid.length < "Hi Liri! Is there water in a biscuit? Think about it, and tell me what you guess.".length,
  );
  ok(
    "a bubble never shows words from the middle",
    "Hi Liri! Is there water in a biscuit? Think about it, and tell me what you guess.".startsWith(
      mid.replace("…", ""),
    ),
  );
  await p.waitForTimeout(1800);
  ok(
    "at the end all the words are shown",
    (await lastAi()) === "Hi Liri! Is there water in a biscuit? Think about it, and tell me what you guess.",
  );
  ok(
    "it was spoken in three sentences, with the name, and no JSON",
    JSON.stringify(await said()) ===
      JSON.stringify(["Hi Liri!", "Is there water in a biscuit?", "Think about it, and tell me what you guess."]),
  );

  // 2. a phone that gives no word marks: the words still come, at the pace of speech
  await fake({ marks: false });
  await p.evaluate(() => (SAID.length = 0));
  await reply("Let us look at a cucumber together and see what is inside it today.");
  await p.fill("#fxTutor textarea", "ok");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(500);
  const early = await lastAi();
  await p.waitForTimeout(1500);
  const full = await lastAi();
  ok("without word marks the words still arrive over time", early.length > 0 && early.length < full.length);
  ok("and end whole", full === "Let us look at a cucumber together and see what is inside it today.");

  // 3. typing while he talks stops him and shows what he had left
  await fake({ marks: true });
  await reply("This is a long thing to say. It has a second sentence in it too. And a third one at the end.");
  await p.fill("#fxTutor textarea", "ok");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(700);
  const c0 = await p.evaluate(() => CANCELS);
  await p.type("#fxTutor textarea", "w");
  ok("typing stops IAm mid-sentence", (await p.evaluate(() => CANCELS)) > c0);
  ok("and the line shows in full", (await lastAi()).endsWith("a third one at the end."));

  // 4. mute: nothing is spoken and the words are all there at once
  await p.click('#fxTutor [data-tut="mute"]');
  await p.evaluate(() => (SAID.length = 0));
  await reply("Muted, so you only read this.");
  await p.fill("#fxTutor textarea", "go on");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(300);
  ok("muted: nothing is spoken", (await said()).length === 0);
  ok("muted: the words show at once", (await lastAi()) === "Muted, so you only read this.");
  ok("mute is remembered", await p.evaluate(() => S.tutorMute === true));
  await p.click('#fxTutor [data-tut="mute"]');

  // 5. the microphone: tap, say something, and it is sent as their line; with the microphone on they go back and forth
  await p.evaluate(() => (SAID.length = 0));
  await reply("Yes! It drips because water is inside. What else do you think is wet inside?");
  await p.click('#fxTutor [data-tut="mic"]');
  await p.waitForTimeout(500);
  ok(
    "what the child says is sent as their line",
    await p.evaluate(() => SENT[SENT.length - 1].includes("Child: water is inside the cucumber")),
  );
  await p.waitForTimeout(2800);
  const L = await p.evaluate(() => FAKE.listens);
  ok("when IAm finishes, he listens again by himself", L >= 2);
  // stop the back and forth, and let any answer in flight land
  await p.evaluate(() => {
    TUT.hands = false;
    tutStopTalk();
  });
  await p.waitForTimeout(600);
  // 6. nobody speaks: he gives up after a few quiet listens and says so
  await fake({ hear: "", listens: 0 });
  await p.click('#fxTutor [data-tut="mic"]');
  await p.waitForTimeout(2200);
  ok(
    "after quiet listens he stops listening and the microphone goes off",
    (await p.evaluate(() => FAKE.listens)) >= 3 && (await p.evaluate(() => TUT.hands)) === false,
  );
  // 7. tapping the microphone while he is talking stops him so the child can speak
  await fake({ hear: "a banana", listens: 0 });
  await reply(
    "Here is something quite long for you to hear. It goes on for a few sentences so you can interrupt it. Tap the microphone.",
  );
  await p.fill("#fxTutor textarea", "tell me");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(500);
  const c1 = await p.evaluate(() => CANCELS);
  await p.click('#fxTutor [data-tut="mic"]');
  await p.waitForTimeout(150);
  ok(
    "tapping the microphone cuts IAm off and listens",
    (await p.evaluate(() => CANCELS)) > c1 && (await p.evaluate(() => FAKE.listens)) >= 1,
  );
  // 8. closing the lesson stops the voice and the microphone
  await p.waitForTimeout(400);
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.waitForTimeout(150);
  ok("closing stops everything", await p.evaluate(() => !TUT.say && !TUT.rec && !TUT.hands));

  // 9. a phone that never starts speaking: the words still show
  await open();
  await fake({ start: false, hear: "" });
  await p.evaluate(() => (S.tutorMute = false));
  await reply("The sound is blocked on this phone but you can still read me.");
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(2600);
  ok(
    "if the voice never starts, the words appear anyway",
    (await lastAi()) === "The sound is blocked on this phone but you can still read me.",
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());

  console.log(out.join("\n"));
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
  process.exit(out.some((l) => l.startsWith("FAIL")) || errs.length ? 1 : 0);
})();
