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
        // a phone that refuses a chosen language (but speaks by default), or always refuses
        if (FAKE.alwaysFail || (FAKE.langFail && u.lang)) {
          setTimeout(() => !me.dead && u.onerror?.({ error: "language-unavailable" }), 10);
          return;
        }
        setTimeout(() => !me.dead && u.onstart?.({}), FAKE.startDelay || 10);
        let at = 0;
        words.forEach((w, i) => {
          setTimeout(
            () => !me.dead && FAKE.marks && u.onboundary?.({ name: "word", charIndex: at }),
            (FAKE.startDelay || 0) + 20 + i * 60,
          );
          at += w.length + 1;
        });
        if (!FAKE.noEnd) setTimeout(() => !me.dead && u.onend?.({}), (FAKE.startDelay || 0) + 20 + words.length * 60);
      },
    };
    Object.defineProperty(window, "speechSynthesis", { value: synth, configurable: true });
    window.SpeechRecognition = class {
      start() {
        FAKE.listens++;
        this.t = setTimeout(() => {
          // what the child says is heard once, then there is quiet
          if (FAKE.hear) this.onresult?.({ results: [Object.assign([{ transcript: FAKE.hear }], { isFinal: true })] });
          FAKE.hear = "";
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
    window.TAGGED = (r) => {
      if (typeof r === "string") return { text: r };
      if (!r) return { text: "" };
      const k = r.kid || {};
      return {
        text: [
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
    SAMPLE = async (prompt, o) => {
      SENT.push((o?.context || "") + "\n" + prompt);
      return TAGGED(REPLIES.shift());
    };
  });
  const ok = (name, v) => out.push(`${v ? "ok  " : "FAIL"} ${name}`);
  const reply = (say) =>
    p.evaluate((say) => REPLIES.push({ say, wait: true, move: { do: "stay" }, sum: "x", kid: {} }), say);
  const lastAi = () => p.evaluate(() => [...document.querySelectorAll("#fxTutor .fxm.ai")].pop()?.textContent || "");
  const said = () => p.evaluate(() => SAID.slice());
  const fake = (o) => p.evaluate((o) => Object.assign(FAKE, o), o);
  const open = async () => {
    await p.evaluate((id) => fxOpen(id), ID);
    await p.waitForTimeout(700);
    await p.evaluate(() => fxTutor(FXU));
    await p.evaluate(() => (SAID.length = 0)); // the offer cloud spoke when the unit opened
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

  // 3. typing while he talks pauses him: only what was said shows, and Play lets him go on from there
  const LONG = "This is a long thing to say. It has a second sentence in it too. And a third one at the end.";
  await fake({ marks: true });
  await reply(LONG);
  await p.fill("#fxTutor textarea", "ok");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(700);
  const c0 = await p.evaluate(() => CANCELS);
  await p.type("#fxTutor textarea", "w");
  ok("typing stops IAm mid-sentence", (await p.evaluate(() => CANCELS)) > c0);
  ok("and his line shows only what was said", !(await lastAi()).endsWith("a third one at the end."));
  const pauseBtn = () => p.evaluate(() => document.querySelector('#fxTutor [data-tut="pause"]').textContent);
  ok("the pause button now says Play", (await pauseBtn()) === "▶");
  await p.fill("#fxTutor textarea", "");
  await p.click('#fxTutor [data-tut="pause"]');
  await p.waitForTimeout(2800);
  ok(
    "Play: he says the rest, and the button says Pause again",
    (await lastAi()).endsWith("a third one at the end.") && (await pauseBtn()) === "⏸",
  );

  // 3b. pause, then ask something: he answers, and is told what he had not yet said
  await reply(LONG);
  await p.fill("#fxTutor textarea", "go");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(700);
  await p.click('#fxTutor [data-tut="pause"]');
  await p.evaluate(() => (SAID.length = 0));
  await p.waitForTimeout(500);
  ok("paused: nothing more is said", (await said()).length === 0);
  await reply("A cucumber is mostly water.");
  await p.fill("#fxTutor textarea", "what is a cucumber");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(300);
  ok(
    "the question gets an answer, with what was left unsaid given to him to take up again",
    await p.evaluate(
      () =>
        /cut off/.test(SENT[SENT.length - 1]) && /not yet said: "[^"]*third one at the end/.test(SENT[SENT.length - 1]),
    ),
  );
  await p.waitForTimeout(1500);

  // 3c. leaving the app pauses him, coming back lets him go on
  await reply(LONG);
  await p.fill("#fxTutor textarea", "again");
  await p.click('#fxTutor [data-tut="send"]');
  await p.waitForTimeout(600);
  await p.evaluate(() => {
    Object.defineProperty(document, "hidden", { get: () => true, configurable: true });
    document.dispatchEvent(new Event("visibilitychange"));
  });
  const away = await p.evaluate(() => [TUT.paused, !!TUT.held]);
  await p.waitForTimeout(400);
  const stillAway = await lastAi();
  await p.evaluate(() => {
    Object.defineProperty(document, "hidden", { get: () => false, configurable: true });
    document.dispatchEvent(new Event("visibilitychange"));
  });
  await p.waitForTimeout(2800);
  ok("leaving the screen pauses him", away[0] === "auto" && away[1]);
  ok("nothing is typed while away", !stillAway.endsWith("a third one at the end."));
  ok("coming back lets him carry on to the end", (await lastAi()).endsWith("a third one at the end."));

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
  await p.evaluate(() => (SENT.length = 0));
  await p.click('#fxTutor [data-tut="mic"]');
  await p.waitForTimeout(1200);
  ok(
    "a pause to think does not send half a thought",
    (await p.evaluate(() => SENT.length)) === 0 &&
      (await p.evaluate(() => document.querySelector("#fxTutor textarea").value)).includes("water is inside"),
  );
  await p.waitForTimeout(2200);
  ok(
    "what the child says is sent as their line after a quiet moment",
    await p.evaluate(
      () => SENT.length > 0 && SENT[SENT.length - 1].includes("Child (by microphone): water is inside the cucumber"),
    ),
  );
  await p.waitForTimeout(2000);
  const L = await p.evaluate(() => FAKE.listens);
  ok("when IAm finishes, he listens again by himself", L >= 2);
  // stop the back and forth, and let any answer in flight land
  await p.evaluate(() => {
    TUT.hands = false;
    tutStopTalk();
  });
  await p.waitForTimeout(600);
  // 5b. while he talks the microphone is off, so his own voice is never taken for the child's: nothing is typed or sent by itself
  const LONG3 = "This is a long thing to say. It has a second sentence in it too. And a third one at the end.";
  await fake({ hear: "second sentence in it too", listens: 0 });
  await p.evaluate(() => (TUT.hands = true));
  await reply(LONG3);
  await p.evaluate(() => {
    window.SENT.length = 0;
    document.querySelector("#fxTutor textarea").value = "go";
    tutSend();
  });
  await p.waitForTimeout(1300);
  ok("the microphone is off while he talks", (await p.evaluate(() => FAKE.listens)) === 0);
  ok("he is not cut off by his own voice", (await lastAi()).length > 0 && (await p.evaluate(() => SENT.length)) === 1);
  await p.waitForTimeout(800);
  await p.evaluate(() => {
    TUT.hands = false;
    tutStopTalk();
  });
  await p.waitForTimeout(500);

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

  // 8b. the Test voice button on the first card speaks a sample, so a parent hears it works before starting
  await open();
  await p.evaluate(() => (SAID.length = 0));
  await p.click('#fxTutor [data-tut="hear"]');
  await p.waitForTimeout(200);
  ok(
    "the Test voice button speaks a sample",
    (await said()).some((t) => t.startsWith("Hello Liri, I am, Eye Am. Can you hear me?")),
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.waitForTimeout(100);

  // 8c. a phone that refuses the chosen voice and language but speaks by default: the second try is plain and works
  await fake({ langFail: true, hear: "" });
  await p.evaluate(() => (SAID.length = 0));
  await open();
  await reply("This phone is fussy about voices. Let us see.");
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(900);
  ok(
    "a refused voice is tried again without the choice and then speaks",
    (await said()).length >= 2 && (await p.evaluate(() => !!TUT.say || TUT.chat.length > 0)),
  );
  await p.waitForTimeout(1500);
  ok("and the words still arrive whole", (await lastAi()) === "This phone is fussy about voices. Let us see.");
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.waitForTimeout(100);
  await fake({ langFail: false });

  // 8d. a voice that is slow to start (3 s) is waited for, not given up on
  await fake({ startDelay: 3000 });
  await open();
  await reply("Slow phones take a while to find their voice.");
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(2800);
  ok("before it starts, the bubble shows dots, not the whole line", (await lastAi()) === "…");
  await p.waitForTimeout(2200);
  ok(
    "a slow voice still speaks, and the words follow it",
    (await lastAi()) === "Slow phones take a while to find their voice.",
  );
  ok("and nobody was told it failed", await p.evaluate(() => !document.querySelector(".toast")));
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.waitForTimeout(100);
  await fake({ startDelay: 0 });

  // 8e. a voice that starts but never says it has finished: IAm moves on by himself
  await fake({ noEnd: true });
  await open();
  await reply("Hi there.");
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(6500);
  ok("a voice that never ends does not freeze him", await p.evaluate(() => !TUT.say));
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.waitForTimeout(100);
  await fake({ noEnd: false });

  // 8f. a phone that always refuses: the words show and the parent is told why, once
  await fake({ alwaysFail: true });
  await open();
  await reply("No voice on this phone at all, sorry.");
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(600);
  ok("the words show anyway", (await lastAi()) === "No voice on this phone at all, sorry.");
  ok(
    "and the parent is told why",
    await p.evaluate(() =>
      /couldn't speak \(language-unavailable\)/.test(document.querySelector(".toast")?.textContent || ""),
    ),
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.waitForTimeout(100);
  await fake({ alwaysFail: false });

  // 9. a phone that never starts speaking: the words still show
  await open();
  await fake({ start: false, hear: "" });
  await p.evaluate(() => (S.tutorMute = false));
  await reply("The sound is blocked on this phone but you can still read me.");
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(6600);
  ok(
    "if the voice never starts, the words appear anyway",
    (await lastAi()) === "The sound is blocked on this phone but you can still read me.",
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());

  // 10. a reply that is written word by word: he starts talking at the first sentence, before the rest is written
  await fake({ start: true, marks: true, hear: "" });
  await p.evaluate(() => {
    S.tutorMute = false;
    SAID.length = 0;
    SAMPLE = async (prompt, o) => {
      const full = "SAY: First sentence here. Second sentence follows now. Third one ends it.\nWAIT: yes\nSUM: x";
      for (let n = 12; n < full.length + 12; n += 12) {
        o.onText({ text: full.slice(0, n) });
        await new Promise((r) => setTimeout(r, 90));
      }
      return { text: full, streamed: true };
    };
  });
  await open();
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(500);
  const firstWords = await said();
  ok(
    "he starts on the first sentence while the rest is still being written",
    firstWords[0] === "First sentence here." && !firstWords.includes("Third one ends it."),
  );
  await p.waitForTimeout(4500);
  ok(
    "every sentence is said once, in order",
    JSON.stringify(await said()) ===
      JSON.stringify(["First sentence here.", "Second sentence follows now.", "Third one ends it."]),
  );
  ok(
    "the whole reply is on the screen",
    (await lastAi()) === "First sentence here. Second sentence follows now. Third one ends it.",
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());

  // 11. Google's voice: each sentence is asked for, with the child's name, and played; if it fails, the phone's voice takes over
  await p.evaluate(() => {
    window.ASKED = [];
    window.FAILVOICE = false;
    URL.revokeObjectURL = () => {};
    window.DK_PLATFORM = {
      plus: () => ({ tutorCredits: 50, on: true, loaded: true }),
      speak: async (t) => {
        ASKED.push(t);
        if (FAILVOICE) throw new Error("no");
        return new Blob(["x"]);
      },
    };
    window.Audio = class {
      constructor() {
        window.LASTAUDIO = this;
      }
      pause() {}
      play() {
        if (this.src.startsWith("data:")) return Promise.resolve();
        this.duration = 0.4;
        setTimeout(() => this.onplaying?.(), 20);
        setTimeout(() => this.onended?.(), 420);
        return Promise.resolve();
      }
    };
    SAMPLE = async (prompt, o) =>
      TAGGED({ say: "Hi {name}! Is there water in a biscuit? Think about it.", wait: true });
    SAID.length = 0;
  });
  await open();
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(3000);
  ok(
    "Google's voice is asked for each sentence, with the child's name",
    JSON.stringify(await p.evaluate(() => ASKED)) ===
      JSON.stringify(["Hi Liri!", "Is there water in a biscuit?", "Think about it."]),
  );
  ok("the phone's voice is not used then", (await said()).length === 0);
  ok(
    "his voice is played lower and slower, not just slower",
    await p.evaluate(() => LASTAUDIO.playbackRate === 0.8 && LASTAUDIO.preservesPitch === false),
  );
  ok("the whole reply shows", (await lastAi()) === "Hi Liri! Is there water in a biscuit? Think about it.");
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.evaluate(() => {
    FAILVOICE = true;
    ASKED.length = 0;
    S.tutorPhone = false;
  });
  await open();
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(4500);
  ok("if Google's voice fails, the phone's voice says it", (await said()).length >= 1);
  ok("the words still show", (await lastAi()) === "Hi Liri! Is there water in a biscuit? Think about it.");
  await p.evaluate(() => document.getElementById("fxTutor").close());

  // no credits: the phone's voice takes over at once and says why
  await p.evaluate(() => {
    DK_PLATFORM.speak = async () => {
      throw Object.assign(new Error(), { code: "needs_plan" });
    };
  });
  await open();
  await p.evaluate(() => (SAID.length = 0));
  await p.click('#fxTutor [data-tut="go"]');
  await p.waitForTimeout(3500);
  ok(
    "with no credits the phone's voice is used for the rest of the lesson",
    (await said()).length >= 1 && (await p.evaluate(() => TUT.nog === true)),
  );
  await p.evaluate(() => {
    document.getElementById("fxTutor").close();
    S.tutorPhone = true;
  });
  ok("the parent can choose the phone's free voice", await p.evaluate(() => !tutGoogle()));

  console.log(out.join("\n"));
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
  process.exit(out.some((l) => l.startsWith("FAIL")) || errs.length ? 1 : 0);
})();
