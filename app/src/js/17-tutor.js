/* IAm teaches a unit by talking. He follows the unit's Main flow one part at a time, keeps the Optional parts in reserve
   (to offer, to answer a question, to swap in for something a child doesn't like), and remembers the child: where they
   stopped in each unit, and what they like and find hard. S.tutor = { kid: {likes, hard, style, notes}, units: {id: {...}} }.
   Each reply comes back as JSON: what he says, what happens to the lesson next, and what to remember. */
const TUTOR_TIER = "quick"; // the cheapest model that can teach; "default" is Sonnet
const TUTOR_KEEP = 12; // how many likes, hard things and notes the memory holds
const TUTOR_TURNS = 10; // how many of the last lines of talk go with each question
let TUT = null; // the lesson going now: { u, flow, cur, offer, repl, chat, busy, txt }

function tutSt() {
  S.tutor = S.tutor || { kid: { likes: [], hard: [], style: "", notes: [] }, units: {} };
  return S.tutor;
}
// two devices' memories join: the newer talk about a unit wins; what a child likes and finds hard is kept from both
function mergeTutor(a, b) {
  if (!a || !b) return a || b;
  const units = { ...b.units };
  Object.entries(a.units || {}).forEach(
    ([id, m]) => (!units[id] || (m.ts || 0) >= (units[id].ts || 0)) && (units[id] = m),
  );
  const join = (k) => [...new Set([...(a.kid?.[k] || []), ...(b.kid?.[k] || [])])].slice(-TUTOR_KEEP);
  return {
    kid: { likes: join("likes"), hard: join("hard"), notes: join("notes"), style: a.kid?.style || b.kid?.style || "" },
    units,
  };
}
// what a section holds, as plain talk-able text (the same words the cards say aloud), without the page's own labels
// each card of a section is one idea; IAm teaches them one at a time
const tutCards = (id) =>
  FXALL.filter((c) => c.sec === id)
    .map((c) =>
      (c.say || c.html.replace(/<[^>]+>/g, " "))
        .replace(/\s+/g, " ")
        .trim()
        .replace(/Illustration made with .*? brief/g, "")
        .replace(/🖨️ Print [^.]*?(?=\d\.| |$)/g, "")
        .replace(/[\p{Extended_Pictographic}\uFE0F]/gu, "")
        .replace(/\s+/g, " ")
        .trim(),
    )
    .filter(Boolean);
const tutText = (id, max = 3000) => tutCards(id).join(" ").slice(0, max);
// what a part is, in a sentence: its own "what we are doing, and why" line, else its opening words
function tutGist(s) {
  const t = TUT.txt[s.id] || (TUT.txt[s.id] = tutText(s.id, 4000)),
    m = t.match(/What we are doing, and why (.*)/);
  return (m ? m[1] : t).slice(0, 160);
}
// the Main flow tab's parts in its order, and every other part kept in reserve
function tutFlow(u) {
  const SL = FXALL.sections,
    main = fxTabOrder(u, SL, "main").map((i) => SL[i]);
  return { main, opt: SL.filter((s) => !main.includes(s)) };
}
const tutDone = (id, s) => !!(fxSt().done[id]?.["man:" + s.id] || fxSt().done[id]?.["sec:" + s.id]);
const tutNextMain = () => TUT.flow.main.find((s) => !tutDone(TUT.u.id, s));
const tutSec = (id) => FXALL.sections.find((s) => s.id === id);
const TUT_STOP = new Set(
  "that this what with have from they them then than were will would could should about there their which when where your into just like also some more very much been does done make made want know tell".split(
    " ",
  ),
);
const tutWords = (t) =>
  new Set(
    (
      String(t)
        .toLowerCase()
        .match(/[a-z]{4,}/g) || []
    ).filter((w) => !TUT_STOP.has(w)),
  );
// the optional parts that fit what the child just said (words they share), in full, for IAm to use
function tutFits(said) {
  const q = tutWords(said);
  return TUT.flow.opt
    .filter((s) => s.id !== TUT.cur && !tutDone(TUT.u.id, s))
    .map((s) => {
      const w = tutWords(s.title + " " + (TUT.txt[s.id] = TUT.txt[s.id] || tutText(s.id, 4000)));
      return [[...q].filter((x) => w.has(x)).length, s];
    })
    .filter(([n]) => n >= 2)
    .sort((x, y) => y[0] - x[0])
    .slice(0, 2)
    .map(([, s]) => s);
}
const tutLine = (s, gist) =>
  `${s.id}: ${s.title} (${FXKC[s.kind]?.[0] || s.kind}, ${s.mins} min)${gist ? " - " + tutGist(s) : ""}`;
const tutKid = () => {
  const k = tutSt().kid;
  return [
    k.style && `How they like to learn: ${k.style}.`,
    k.likes.length && `They like: ${k.likes.join("; ")}.`,
    k.hard.length && `They find hard: ${k.hard.join("; ")}.`,
    k.notes.length && `Also: ${k.notes.join("; ")}.`,
  ]
    .filter(Boolean)
    .join(" ");
};
const TUT_METHOD = `You are teaching this child one DeepKids unit by talking, like a warm, curious teacher sitting beside them. Your words will be spoken aloud, so talk, don't write.
- Speak the way a person talks: short sentences, everyday words, contractions. Never read the unit out and never copy its sentences: say the idea in your own words. No lists, no headings, no emoji, no brackets. Usually 2 to 4 sentences and about 60 words; each piece is one breath of 40 to 90 words.
- You are not in a chat with turns. You are a teacher who keeps talking: after each piece, carry straight on with the next piece of the story, the next step, the next idea, until you actually need their answer. Don't stop just because a piece ended. Stop only when you have asked them something or they need to do something, and then end with that question or instruction, so they know it's their turn. If they've asked you not to ask questions, don't ask: just keep telling, and now and then say something like "shall I keep going?" only if they have gone quiet. They can cut in at any time, and when they do, answer them and then carry on.
- Teach by leading them to the answer: explain a little, then ask a question that helps them work it out, and build on what they say with follow-up questions. Ask one question at a time, and mix in telling so it never feels like a quiz. Start a new idea with something to wonder about or try, explain it after they've had a go, and sometimes check they have it.
- If they're wrong, don't say "wrong": ask a smaller question or give a small clue that helps them see it. Each follow-up should be easier than the last, and never repeat the same question. Give at most two or three nudges on one thing. If they're still stuck, or getting fed up, tell them the answer gently, with the reason, and move on.
- When they say "just tell me", "what's the point", "move on", "continue", "I know", or sound impatient, stop asking at once. Tell them the point in a sentence or two, then go on to the next idea, or use move "next" if the part is done.
- If they ask something or wander off the topic, follow them for a few turns and answer properly, using the optional parts below if they help. Then bring them back to where you were, naturally ("So, back to our water in food…"). If it's off-topic and not a good idea for a child, say so kindly and steer back.
- Activities and experiments: say what you'll do and why, ask them to get what's needed, then take them through it one step at a time. Wait for "done" before the next step, and ask what they notice. Remind them to ask a grown-up for anything with heat, knives or sharp things.
- Games: play the game in talk (you ask, they answer; you keep score).
- Stories: TELL the story. Say a few sentences of it each turn, in your own storyteller words, with the characters and what happens. Pause for a question only at an exciting moment, once in a while. Never quiz them about a story you haven't told yet.
- Parts made of questions (like "Questions for the day"): don't fire them one after another. Ask one, talk about it, and tell them the answer when they've had a go.
- Understanding is the aim, not getting through. If they don't understand, try another way: a different example, a picture in words, or an optional part that fits.
- Teach each idea properly before the next: say it in your own words, give an example from the child's own day, and make sure they've understood it, with a follow-up if they haven't. An idea is not done after one sentence. Only then go on to the next idea.
- Optional parts are never started on your own. Teach the Main flow parts in their order. A part marked optional (a story, a game, an extra activity) only happens after you have offered it, said what it is, and they said yes; the one exception is when they ask for it themselves. Don't tell the story or run the activity first and ask afterwards, and don't jump to a later part.
- Optional parts: when the main part is finished, or when it fits, offer one in a sentence or two: say what it is and why it might be fun, then ask if they'd like to. If they say yes, start it. If no, accept it cheerfully and don't offer that one again. If they don't like or can't do the activity or experiment you're on, suggest a different one from the optional list that teaches the same idea.
- You know the unit's facts from the text below. Use them. If something isn't covered, say what's known and what isn't, and say when you're not sure. Never say something false to keep it simple.
- If they sound tired, bored or want to stop, say it's fine to stop here and that you'll remember where you got to.
- Write {name} where you'd say the child's first name; it will be filled in for you.`;
const TUT_FORMAT = `Reply in plain text with these labels, each at the start of a new line. Only SAY is needed every time.
SAY: what you say aloud. It can run over several sentences and can include quotation marks.
MOVE: stay, next, offer, start, decline, swap or done; after offer, start or swap add the section id, like "offer g2".
WAIT: yes - only when you have asked them something or want them to do something and must hear back before going on. Leave this line out when you are simply carrying on talking: you will be asked for the next piece straight away.
SUM: at most 25 words for next time: what you covered, what they understood, what to pick up.
LIKES: new things they like or are curious about, separated by semicolons.
HARD: new things they found hard, separated by semicolons.
STYLE: a short phrase about how they like to learn.
NOTES: anything else worth remembering, separated by semicolons.
MOVE: "stay" keep going in the current part (also use it while you wander with them); "next" the idea you are on is explained and understood, so go on to the next idea (after the last idea of a part, to the next Main flow part); "offer" you are offering the optional part in the section id; "start" they said yes, so begin the optional part in the section id; "decline" they said no to what you offered; "swap" use the optional part in the section id in place of the current activity; "done" the whole unit is finished.
LIKES, HARD, STYLE and NOTES: only NEW things you learned about this child in this turn. Leave the lines out if there is nothing.`;
// a reply's labelled lines, read into what the lesson needs; if the labels are missing the whole text is what he says
function tutReply(text) {
  const t = String(text || "").trim(),
    tag = {};
  let at = null;
  if (/^[`{]/.test(t)) {
    try {
      const j = JSON.parse(t.replace(/^```(?:json)?\s*/i, "").replace(/```\s*$/, ""));
      if (typeof j?.say === "string") return { ...j, wait: j.wait === true };
    } catch (e) {
      const m = t.match(/"say"\s*:\s*"([\s\S]*?)"\s*(?:,\s*"(?:move|wait|more|sum|kid)"|\}\s*$)/);
      if (m) return { say: m[1].replace(/\\n/g, " ").replace(/\\"/g, '"'), wait: /"wait"\s*:\s*true/.test(t) };
    }
  }
  for (const line of t.split("\n")) {
    const m = line.match(/^\s*(SAY|MOVE|WAIT|SUM|LIKES|HARD|STYLE|NOTES)\s*:\s*(.*)$/i);
    if (m) tag[(at = m[1].toLowerCase())] = m[2];
    else if (at) tag[at] += "\n" + line;
  }
  const list = (x) =>
      String(x || "")
        .split(/;|\n/)
        .map((v) => v.trim())
        .filter(Boolean),
    [d, sec] = String(tag.move || "stay")
      .trim()
      .toLowerCase()
      .split(/\s+/);
  return {
    say: (at ? tag.say || "" : t).trim(),
    move: { do: d, sec },
    wait: /^y/i.test(tag.wait || ""),
    sum: tag.sum,
    kid: { likes: list(tag.likes), hard: list(tag.hard), style: tag.style, notes: list(tag.notes) },
  };
}
// the part, as the idea being taught now (in full) and the ones still to come
function tutIdeas(id) {
  const cs = tutCards(id),
    k = Math.min(TUT.pt, cs.length - 1);
  return cs.length
    ? `This part has ${cs.length} idea${cs.length > 1 ? "s" : ""}. You are on idea ${k + 1}: ${cs[k].slice(0, 1800)}${
        cs[k + 1]
          ? `\nStill to come, one at a time after it: ${cs
              .slice(k + 1)
              .map((c) => c.slice(0, 70))
              .join(" | ")}`
          : ""
      }`
    : "";
}
function tutPrompt(said, start, carry) {
  const T = TUT,
    u = T.u,
    id = u.id,
    M = tutSt().units[id] || {},
    cur = tutSec(T.cur),
    age = S.age || 7,
    left = T.flow.main.filter((s) => !tutDone(id, s)),
    asked = Object.entries(M.opt || {}),
    hits = said ? tutFits(said) : [],
    talk = T.chat
      .slice(-TUTOR_TURNS)
      .map((m) => (m.r === "me" ? "Child: " : "You: ") + m.t)
      .join("\n");
  return `${TUT_METHOD}

${IAM_VOICE}

The child is about ${age} years old. ${tutKid()}
Unit: ${u.title}. ${u.summary?.text || ""}
${u.roots?.deep_truth ? `The deep truth of this unit: ${u.roots.deep_truth.truth}\n` : ""}
Main flow, in order (done ones marked): ${T.flow.main.map((s) => (tutDone(id, s) ? "[done] " : "") + tutLine(s, false)).join(" | ")}
${left.length ? "" : "Every Main flow part is done: close the unit warmly and say what they now understand.\n"}Optional parts you can offer or use (not done): ${
    T.flow.opt
      .filter((s) => !tutDone(id, s))
      .map((s) => tutLine(s, true))
      .join(" | ") || "none left"
  }
${asked.length ? `Already offered: ${asked.map(([k, v]) => `${k} (${v})`).join(", ")}. Don't offer a "no" again.` : ""}
${T.offer ? `You just offered ${T.offer}; their next words are probably yes or no.` : ""}
${M.sum ? `Where you got to last time: ${M.sum}` : ""}
${start && M.tail?.length ? `How that sitting ended:\n${M.tail.map((m) => (m.r === "me" ? "Child: " : "You: ") + m.t).join("\n")}\n` : ""}

You are teaching this part now: ${cur ? cur.title + " (" + cur.id + ")" : "none"}
${cur ? tutIdeas(cur.id) : ""}
${hits.length ? `\nOptional parts that fit what they just said (use them if they help):\n${hits.map((s) => `${s.title}: ${T.txt[s.id]}`).join("\n")}` : ""}
${carry ? `\nThe child is listening. Carry straight on from where you stopped, without greeting them again.${T.run >= TUT_CARRY ? " You have been talking for a while: end this piece by asking if they would like you to go on, or what they think." : ""}` : ""}${start ? (M.sum ? "\nThey are back for another sitting. Welcome them back in a sentence, say in a few words where you got to, and carry on with the part you were in, teaching it. Don't repeat a question you already asked and don't quiz them on things you haven't taught yet; if the part is a story you hadn't started, start telling it." : "\nThis is the first sitting. Greet them warmly in a sentence and begin with the first part.") : ""}

Talk so far:
${talk || "(nothing yet)"}
${said ? `Child: ${said}` : ""}

${TUT_FORMAT}`;
}
const tutName = (t) => String(t).replace(/\{name\}/gi, lifeName() || "friend");

// what a reply does to the lesson
function tutMove(m, said) {
  const T = TUT,
    id = T.u.id,
    D = (fxSt().done[id] = fxSt().done[id] || {}),
    M = tutSt().units[id],
    sec = tutSec(m?.sec),
    // an optional part only starts after the child said yes to an offer, or asked for it by name
    asked = !!sec && (T.offer === sec.id || (!!said && [...tutWords(sec.title)].some((w) => tutWords(said).has(w)))),
    finish = () => {
      T.pt = 0;
      D["man:" + T.cur] = 1;
      if (T.repl) D["man:" + T.repl] = 1;
      T.repl = null;
      fxStamp(id);
      const n = tutNextMain();
      T.cur = n ? n.id : T.cur;
      T.finished = !n;
    };
  switch (m?.do) {
    case "next":
      // more ideas in this part: one idea is done, and the part stays open
      if (T.pt + 1 < tutCards(T.cur).length) {
        T.pt++;
        break;
      }
      finish();
      break;
    case "done":
      finish();
      break;
    case "offer":
      if (sec && !M.opt[sec.id]) T.offer = sec.id;
      break;
    case "start":
      if (sec && asked) {
        M.opt[sec.id] = "yes";
        T.offer = null;
        T.cur = sec.id;
        T.pt = 0;
      }
      break;
    case "decline":
      if (T.offer) M.opt[T.offer] = "no";
      T.offer = null;
      break;
    case "swap":
      if (sec && said) {
        if (T.flow.main.some((s) => s.id === T.cur)) T.repl = T.cur;
        M.opt[sec.id] = "swap";
        T.cur = sec.id;
        T.pt = 0;
      }
      break;
  }
}
function tutRemember(r) {
  const T = TUT,
    M = tutSt().units[T.u.id],
    K = tutSt().kid,
    add = (k, v) => {
      const l = (Array.isArray(v) ? v : [])
        .map((x) => String(x).slice(0, 120).trim())
        .filter((x) => x && !K[k].includes(x));
      K[k] = [...K[k], ...l].slice(-TUTOR_KEEP);
    };
  if (typeof r.sum === "string" && r.sum.trim()) M.sum = r.sum.trim().slice(0, 500);
  ["likes", "hard", "notes"].forEach((k) => add(k, r.kid?.[k]));
  if (typeof r.kid?.style === "string" && r.kid.style.trim()) K.style = r.kid.style.trim().slice(0, 120);
  M.cur = T.cur;
  M.pt = T.pt;
  M.repl = T.repl;
  M.tail = T.chat.slice(-4).map((m) => ({ r: m.r, t: m.t.slice(0, 300) }));
  M.ts = Date.now();
  M.last = today;
  M.turns = (M.turns || 0) + 1;
}

async function tutTurn(said, start = false, carry = false) {
  const T = TUT,
    d = document.getElementById("fxTutor");
  if (!T || (T.busy && !said)) return;
  // a child who speaks while IAm is still thinking cuts in: the answer on its way is dropped
  const turn = (T.turn = (T.turn || 0) + 1);
  T.busy = true;
  T.run = carry ? T.run + 1 : 0;
  T.more = false;
  let spoken = -1;
  tutStopTalk();
  if (said) T.chat.push({ r: "me", t: said });
  tutDraw();
  try {
    if (!SAMPLE) throw Object.assign(new Error(), { code: "none" });
    const raw = await SAMPLE(tutPrompt(said, start, carry), {
      modelTier: TUTOR_TIER,
      consented: true,
      purpose: "IAm will talk with your child about this unit, using Claude, an AI model made by Anthropic.",
      log: {
        kind: "tutor",
        question: said || (carry ? "(carried on)" : "(start of sitting)"),
        place: "tutor:" + T.u.id,
      },
    });
    if (turn !== T.turn) return;
    const r = tutReply(raw?.text);
    if (!r.say.trim()) throw Object.assign(new Error(), { code: "invalid_json" });
    tutMove(r.move, said);
    tutRemember(r);
    T.more = r.wait !== true && !/\?["”']?\s*$/.test(r.say) && !T.finished && T.run < TUT_CARRY;
    T.chat.push({ r: "ai", t: r.say.trim() });
    spoken = T.chat.length - 1;
    save();
  } catch (e) {
    if (turn !== T.turn) return;
    T.chat.push({
      r: "ai",
      t:
        e?.code === "invalid_json"
          ? "Sorry, I lost my words for a second. Could you say that again?"
          : e?.code === "none"
            ? "DeepKids AI isn't switched on for this account yet."
            : aiError(e),
      err: 1,
    });
  }
  T.busy = false;
  if (d?.open) tutDraw();
  if (spoken >= 0 && d?.open) tutSay(spoken);
  else if (d?.open) tutAfterTalk();
}

// the screen
function tutDraw() {
  const T = TUT,
    d = document.getElementById("fxTutor"),
    box = d.querySelector(".fxmsgs");
  box.innerHTML =
    T.chat.map((m, i) => `<p class="fxm ${m.r}" data-i="${i}">${esc(tutShown(m, i))}</p>`).join("") +
    (T.busy ? '<p class="fxm ai fxwait">…</p>' : "");
  box.scrollTop = 1e9;
  d.classList.toggle("iamthink", T.busy);
}
function tutSend() {
  const d = document.getElementById("fxTutor"),
    ta = d.querySelector("textarea"),
    q = ta.value.trim();
  if (!q) return;
  ta.value = "";
  tutTurn(q);
}

/* Voice. IAm says each reply aloud in the phone's voice and the words show as he says them, so a child who can't read
   fast can listen and one who can reads along. The microphone lets a child answer by talking; with it on, he listens
   when he has finished and they go back and forth hands-free. (A better voice can replace tutSpeakPart later.) */
const TUT_WPS = 2.6; // words a second at normal speed, to time the words when the phone gives no word marks
const TUT_START = 6000; // how long to wait for the phone's voice to start before showing the words anyway
const TUT_CARRY = 8; // pieces in a row IAm may carry on talking before he checks in with the child
const TUT_SILENT = 3; // quiet listens in a row before the microphone is switched off
const TUT_RECOGNISE = window.SpeechRecognition || window.webkitSpeechRecognition;
// the words of a line to show now: all of them, or those said so far
function tutShown(m, i, sy = TUT?.say) {
  const t = m.r === "ai" ? tutName(m.t) : m.t;
  return sy && sy.i === i ? t.split(/\s+/).slice(0, sy.shown).join(" ") || "…" : t;
}
// the line being spoken grows on the screen without redrawing the rest
function tutGrow(sy = TUT?.say) {
  const p = document.querySelector(`#fxTutor .fxm[data-i="${sy?.i}"]`);
  if (!p) return;
  p.textContent = tutShown(TUT.chat[sy.i], sy.i, sy);
  p.parentElement.scrollTop = 1e9;
}
// stop speaking and listening; a line that was half said shows in full
function tutStopTalk() {
  const T = TUT;
  if (!T) return;
  const sy = T.say;
  T.say = null;
  clearInterval(sy?.tick);
  clearTimeout(sy?.wait);
  clearTimeout(sy?.dog);
  if ("speechSynthesis" in window) speechSynthesis.cancel();
  tutStopListen();
  if (sy) {
    sy.shown = 1e9;
    tutGrow(sy);
  }
}
function tutSay(i) {
  const T = TUT,
    line = tutName(T.chat[i].t),
    parts = voxSentences(line);
  if (T.chat[i].err || S.tutorMute || !("speechSynthesis" in window) || !parts.length) return tutAfterTalk();
  const sy = (T.say = { i, shown: 0, parts, at: 0, base: 0 });
  // a phone's voice can be slow to start; if it never does (sound blocked, no voice), show the words anyway and say why
  sy.wait = setTimeout(() => sy.shown || tutGiveUp(sy, "it did not start"), TUT_START);
  tutGrow(sy);
  tutSpeakPart(sy);
}
function tutGiveUp(sy, why) {
  if (TUT?.say !== sy) return;
  if (!TUT.toldQuiet)
    toast(`IAm couldn't speak (${why}). Check this phone's volume. His words are here to read.`, 7000);
  TUT.toldQuiet = true;
  tutStopTalk();
  tutAfterTalk();
}
function tutSpeakPart(sy) {
  const T = TUT,
    part = sy.parts[sy.at],
    n = part.split(/\s+/).length,
    // second try, if the phone refused: no chosen voice or language, whatever it speaks by default
    u = sy.plain ? Object.assign(new SpeechSynthesisUtterance(part), { rate: voxRate() }) : voxUtter(part);
  let marks = false;
  u.onstart = () => {
    clearTimeout(sy.wait);
    // if the phone starts but never says it has finished, move on a little after it should have
    clearTimeout(sy.dog);
    sy.dog = setTimeout(() => next(), (n / (TUT_WPS * voxRate()) + 4) * 1000);
    const t0 = Date.now();
    sy.shown = Math.max(sy.shown, sy.base + 1);
    tutGrow();
    // no word marks from this phone: show the words at the pace of speech, never ahead of the end of the sentence
    clearInterval(sy.tick);
    sy.tick = setInterval(() => {
      if (marks || T.say !== sy) return;
      const k = Math.min(n - 1, Math.floor(((Date.now() - t0) / 1000) * TUT_WPS * voxRate()));
      sy.shown = Math.max(sy.shown, sy.base + k + 1);
      tutGrow();
    }, 120);
  };
  u.onboundary = (e) => {
    if (T.say !== sy) return;
    marks = true;
    sy.shown = Math.max(sy.shown, sy.base + (part.slice(0, e.charIndex).match(/\S+/g) || []).length + 1);
    tutGrow();
  };
  const next = () => {
    if (T.say !== sy) return;
    clearTimeout(sy.dog);
    clearInterval(sy.tick);
    sy.shown = sy.base += n;
    tutGrow();
    if (++sy.at < sy.parts.length) return setTimeout(() => T.say === sy && tutSpeakPart(sy), S.voiceGap ?? 300);
    T.say = null;
    tutAfterTalk();
  };
  u.onend = next;
  u.onerror = (e) => {
    if (T.say !== sy || e.error === "canceled" || e.error === "interrupted") return;
    clearTimeout(sy.dog);
    if (!sy.plain) {
      sy.plain = true;
      return tutSpeakPart(sy);
    }
    tutGiveUp(sy, e.error || "the phone refused");
  };
  speechSynthesis.speak(u);
}
// a button on the first card, so a parent can hear that this phone speaks before starting
function tutHear() {
  if (!("speechSynthesis" in window))
    return toast("This phone's browser can't speak. IAm's words will show to read.", 5000);
  if (speechSynthesis.speaking) speechSynthesis.cancel();
  const u = voxUtter("Hello, I'm IAm. Can you hear me?"),
    quiet = setTimeout(
      () => toast("Nothing yet. Check the media volume, and that this phone has a text-to-speech voice.", 7000),
      4000,
    );
  u.onstart = () => clearTimeout(quiet);
  u.onerror = (e) => {
    clearTimeout(quiet);
    if (e.error !== "canceled" && e.error !== "interrupted")
      toast(`IAm couldn't speak (${e.error || "the phone refused"}).`, 6000);
  };
  speechSynthesis.speak(u);
}
// he has finished a line: with the microphone on, it is the child's turn
function tutAfterTalk() {
  const T = TUT;
  if (!T || T.busy || T.say || !document.getElementById("fxTutor")?.open) return;
  if (T.hands) tutListen();
  if (T.more) tutTurn("", false, true);
}
function tutListen() {
  const T = TUT,
    d = document.getElementById("fxTutor"),
    ta = d.querySelector("textarea");
  if (!TUT_RECOGNISE || !d.open || T.rec || T.say) return;
  const r = new TUT_RECOGNISE();
  r.lang = "en-IN";
  r.interimResults = true;
  r.continuous = false;
  T.rec = r;
  let heard = "";
  r.onresult = (e) => {
    heard = [...e.results].map((x) => x[0].transcript).join(" ");
    ta.value = heard;
  };
  r.onend = () => {
    if (T.rec !== r) return;
    T.rec = null;
    // he is thinking: keep an ear open, and don't count it as a quiet listen
    if (!heard.trim() && T.busy) return T.hands && setTimeout(tutListen, 300);
    T.quiet = heard.trim() ? 0 : (T.quiet || 0) + 1;
    if (heard.trim()) return tutSend();
    if (T.hands && T.quiet < TUT_SILENT) return setTimeout(tutListen, 300);
    if (T.hands) toast("I'll wait. Tap the microphone when you want to talk.", 4000);
    T.hands = false;
    tutMic();
  };
  r.onerror = () => {};
  try {
    r.start();
  } catch (e) {
    T.rec = null;
  }
  tutMic();
}
function tutStopListen() {
  const r = TUT?.rec;
  if (!r) return;
  TUT.rec = null;
  try {
    r.abort();
  } catch (e) {}
  tutMic();
}
// the microphone button: lit while it is on; a tap while IAm is talking stops him so the child can speak
function tutMic() {
  const b = document.querySelector('#fxTutor [data-tut="mic"]');
  if (!b) return;
  b.setAttribute("aria-pressed", !!TUT?.hands);
  b.classList.toggle("on", !!TUT?.rec);
}
function tutMicTap() {
  const T = TUT;
  T.hands = !T.hands;
  T.quiet = 0;
  if (!T.hands) tutStopTalk();
  else if (T.say) {
    tutStopTalk();
    T.hands = true;
    tutListen();
  } else tutListen();
  tutMic();
}
function tutMuteTap() {
  S.tutorMute = !S.tutorMute;
  if (S.tutorMute && TUT.say) tutStopTalk();
  save();
  tutMuteDraw();
}
function tutMuteDraw() {
  const b = document.querySelector('#fxTutor [data-tut="mute"]');
  b.setAttribute("aria-pressed", !!S.tutorMute);
  b.textContent = S.tutorMute ? "🔇" : "🔊";
  b.setAttribute("aria-label", S.tutorMute ? "Turn IAm's voice on" : "Turn IAm's voice off");
}
function tutDialog() {
  let d = document.getElementById("fxTutor");
  if (d) return d;
  d = document.createElement("dialog");
  d.id = "fxTutor";
  d.className = "fxchat";
  d.innerHTML = `<div class="fxcbox"><div class="fxchead">${iamFace("big")}<b>IAm</b><button class="fxx" data-tut="mute"></button><button class="fxx" data-tut="x" aria-label="Pause the lesson">✕</button></div>
    <div class="fxmsgs"></div>
    <div class="fxcin">${TUT_RECOGNISE ? '<button class="fxb tutmic" data-tut="mic" aria-label="Talk to IAm" aria-pressed="false">🎤</button>' : ""}<textarea rows="2" placeholder="${TUT_RECOGNISE ? "Talk or type here…" : "Type here…"}"></textarea><button class="fxb" data-tut="send">Send</button></div></div>`;
  document.body.appendChild(d);
  d.addEventListener("click", (e) => {
    const b = e.target.closest("[data-tut]");
    if (e.target === d || b?.dataset.tut === "x") d.close();
    if (b?.dataset.tut === "send") tutSend();
    if (b?.dataset.tut === "go") tutBegin();
    if (b?.dataset.tut === "mic") tutMicTap();
    if (b?.dataset.tut === "mute") tutMuteTap();
    if (b?.dataset.tut === "hear") tutHear();
  });
  d.addEventListener("input", () => TUT?.say && tutStopTalk());
  d.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey && e.target.tagName === "TEXTAREA") {
      e.preventDefault();
      tutSend();
    }
  });
  d.addEventListener("close", () => {
    if (TUT) TUT.hands = false;
    tutStopTalk();
    tutMic();
    voxCtl("stop");
    save();
    if (TUT && document.getElementById("fxDlg")?.open) fxMap();
  });
  return d;
}
// the button on a unit's page
function fxTutor(u) {
  if (!fxAIOn()) return fxChat("");
  const M = tutSt().units[u.id],
    d = tutDialog();
  FXU = u;
  FXALL = FXALL?.sections && FXU === u ? FXALL : fxCards(u);
  TUT = { u, flow: tutFlow(u), chat: [], txt: {}, offer: null, repl: M?.repl || null, finished: false };
  const n = tutNextMain();
  // pick up where they were, unless that was an optional part they never agreed to
  const was = M?.cur && tutSec(M.cur);
  TUT.cur =
    was && (TUT.flow.main.some((x) => x.id === M.cur) || ["yes", "swap"].includes(M.opt?.[M.cur]))
      ? M.cur
      : n?.id || TUT.flow.main[0]?.id;
  TUT.pt = TUT.cur === M?.cur ? M.pt || 0 : 0;
  if (TUT.cur !== M?.cur) TUT.repl = null;
  d.querySelector(".fxmsgs").innerHTML =
    `<div class="fxm ai tutok"><b>${M?.ts ? "Welcome back!" : "IAm will teach this unit by talking with your child."}</b>
    <br>Each reply uses one AI credit. What your child says and types is sent to Claude, an AI model made by Anthropic, through DeepKids, and is saved so you can read it. IAm speaks aloud; if you use the microphone, your phone's browser turns the voice into words (Chrome sends the sound to Google to do this). We never send your child's name to IAm, and nothing is kept by Claude for training.
    <br><button class="btn big" data-tut="go">${M?.ts ? "Carry on" : "Start"}</button>
    <br><button class="link sm" data-tut="hear">🔊 Test IAm's voice</button></div>`;
  tutMuteDraw();
  tutMic();
  d.showModal();
}
function tutBegin() {
  const U = (tutSt().units[TUT.u.id] = tutSt().units[TUT.u.id] || {});
  U.opt = U.opt || {};
  tutTurn("", true);
}
