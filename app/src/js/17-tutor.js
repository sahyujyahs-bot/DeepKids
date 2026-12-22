/* IAm teaches a unit by talking, like the IAm chat but as a teacher. He is given the whole unit at once: the Main flow
   in the order the app shows it, in full, and the Optional parts to offer or use when a question fits. He teaches every
   Main flow part in order and says which he has finished. He remembers the child: where they stopped in each unit, and
   what they like and find hard. S.tutor = { kid: {likes, hard, style, notes}, units: {id: {sum, tail, ts, ...}} }. */
const TUTOR_TIER = "quick"; // Haiku, the cheap model, for teaching; "default" is Sonnet, the one the IAm chat uses
const TUTOR_KEEP = 12; // how many likes, hard things and notes the memory holds
const TUTOR_TURNS = 10; // how many of the last lines of talk go with each question
let TUT = null; // the lesson going now: { u, flow, chat, busy, txt }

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
    intro: Math.max(a.intro || 0, b.intro || 0),
  };
}
// what a section holds, as plain talk-able text (the same words the cards say aloud), without the page's own labels
// each card of a section is one idea; IAm teaches them one at a time
// a card that shows something (a picture, a drawing, a table, an equation) is marked with its number, so IAm can point at it
const tutIsPic = (c) => /<(img|svg|table|figure)\b/.test(c.html);
// the equations written in a card's words ("3 + 4 = 7", "2H₂ + O₂ → 2H₂O"): a run of numbers and symbols that has an = or an arrow in it
const TUT_OP = /^[+\-−×÷*/^=→⇌]$/,
  tutOperand = (t) => /[\dA-Za-z]/.test(t) && /^\(?[\d.,]*([A-Za-z][\d₀-₉⁰-⁹¹²³⁺⁻]*){0,10}\)?%?$/.test(t);
function tutEqs(c) {
  const toks = c.html
      .replace(/<[^>]+>/g, " ")
      .replace(/&nbsp;/g, " ")
      .replace(/([+×÷=→⇌])/g, " $1 ")
      .split(/\s+/)
      .map((t) => t.replace(/[.,;:!?]+$/, ""))
      .filter(Boolean),
    out = [];
  for (let i = 0; i < toks.length; ) {
    let j = i + 1;
    if (tutOperand(toks[i])) while (j + 1 < toks.length && TUT_OP.test(toks[j]) && tutOperand(toks[j + 1])) j += 2;
    const run = toks.slice(i, j).join(" ");
    if (j - i >= 3 && /[=→⇌]/.test(run) && (/[\d₀-₉⁰-⁹¹²³→⇌]/.test(run) || j - i >= 5) && !out.includes(run))
      out.push(run);
    i = j;
  }
  return out.slice(0, 4);
}
// what a picture card shows, for IAm. An AI-made drawing's note is what it was told to draw. A free photo is only a photo: its note says
// what the drawing would have shown, which the photo may not, so IAm must not describe it as if it did.
const tutPicNote = (c) =>
  / free"/.test(c.html)
    ? "a real photograph, not the drawing described in the unit. You cannot see it, so don't describe what is in it beyond what its subject is called in the unit"
    : c.html.match(/(?:alt|aria-label)="([^"]{3,120})"/)?.[1] || "a picture";
// the unit's 3D scenes card: IAm can put the scene itself on the board
const tutIsSim = (c) => c.key === "sims";
const tutShowable = (c) => tutIsPic(c) || tutIsSim(c) || tutEqs(c).length > 0;
const tutCards = (id) =>
  FXALL.map((c, i) => [c, i])
    .filter(([c]) => c.sec === id)
    .map(([c, i]) => {
      const words = (c.say || c.html.replace(/<[^>]+>/g, " "))
        .replace(/\s+/g, " ")
        .trim()
        .replace(/Illustration made with .*? brief/g, "")
        .replace(/🖨️ Print [^.]*?(?=\d\.| |$)/g, "")
        .replace(/[\p{Extended_Pictographic}\uFE0F]/gu, "")
        .replace(/\s+/g, " ")
        .trim();
      return tutIsSim(c)
        ? `[3D scene ${i}: ${words}. A live picture the child can turn, with sliders to change it]`
        : tutIsPic(c)
          ? `${words} [picture ${i}: ${tutPicNote(c)}]`.trim()
          : tutEqs(c).length
            ? `${words} [equation ${i}: ${tutEqs(c).join("; ")}]`
            : words;
    })
    .filter(Boolean);
// the numbers after SHOW: that name real picture cards not shown yet in this lesson, at most two; and the card as it is drawn in the chat
const tutShowIds = (str, now) =>
  [...new Set(String(str || "").match(/\d+/g) || [])]
    .map(Number)
    .filter((n) => FXALL[n] && tutShowable(FXALL[n]) && !TUT.chat.some((m, k) => k !== now && m.show?.includes(n)))
    .slice(0, 2);
// what is drawn in the chat: only the picture (with its credit), drawing, table or chart of the card, never the card's words; or just its equations
const tutPicHtml = (n) => {
  if (tutIsSim(FXALL[n])) return simBoardHtml(FXALL[n].html);
  const box = document.createElement("div");
  box.innerHTML = FXALL[n].html;
  const seen = [...box.querySelectorAll("figure, .fximg, table, svg")].filter(
      (el) => !el.parentElement.closest("figure, .fximg, table, svg"),
    ),
    shape = (el) => el.outerHTML.replace(/<button[\s\S]*?<\/button>/g, "");
  return seen.length
    ? seen.map(shape).join("")
    : `<div class="tuteq">${tutEqs(FXALL[n])
        .map((q) => `<b>${esc(q)}</b>`)
        .join("")}</div>`;
};
// the pictures and equations IAm has shown, in order; the board above the chat holds one at a time, with arrows to go back
// only those from the part being taught now: a new part starts with a clear board
const tutBoardList = () => [...new Set(TUT.chat.filter((m) => m.part === TUT.part).flatMap((m) => m.show || []))];
function tutBoardDraw() {
  const L = tutBoardList(),
    board = document.querySelector("#fxTutor .tutboard");
  if (L.length !== TUT.boardN) TUT.at = L.length - 1; // a new picture comes up at once
  TUT.boardN = L.length;
  TUT.at = Math.max(0, Math.min(TUT.at ?? 0, L.length - 1));
  board.hidden = !L.length;
  const key = L.join() + ":" + TUT.at;
  if (L.length && board.dataset.key !== key) {
    board.dataset.key = key;
    board.querySelector(".fxsim")?.simStop?.();
    board.innerHTML = `${L.length > 1 ? `<div class="row tutnav"><button class="btn line sm" data-tut="prev" aria-label="Earlier picture" ${TUT.at ? "" : "disabled"}>◀</button><span class="xs muted">${TUT.at + 1} of ${L.length}</span><button class="btn line sm" data-tut="next" aria-label="Later picture" ${TUT.at < L.length - 1 ? "" : "disabled"}>▶</button></div>` : ""}<div class="tutpic">${tutPicHtml(L[TUT.at])}</div>`;
    const sim = board.querySelector(".fxsim");
    if (sim) simBoard(sim);
  }
}
// the chat follows what IAm is saying, unless the child has scrolled up to read; scrolling back to the bottom picks it up again
const tutFollow = (box) => {
  if (box.dataset.up !== "1") box.scrollTop = 1e9;
};
const tutShowing = (text) => String(text).match(/^\s*\W{0,3}SHOW\W{0,3}\s*:\s*(.*)$/im)?.[1];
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
const tutAllDone = () => TUT.flow.main.every((s) => tutDone(TUT.u.id, s));
const tutSec = (id) => FXALL.sections.find((s) => s.id === id);
// what IAm writes for a part may be its id, its title or its number in the Main flow: find the part either way
function tutPartRef(str) {
  const t = String(str || "")
      .trim()
      .toLowerCase(),
    all = [...TUT.flow.main, ...TUT.flow.opt];
  if (!t) return null;
  return (
    all.find((x) => x.id.toLowerCase() === t.split(/\s/)[0]) ||
    all.find((x) => x.title.toLowerCase() === t || t.includes(x.title.toLowerCase())) ||
    (/^(part\s*)?\d+$/.test(t) ? TUT.flow.main[parseInt(t.replace(/\D/g, ""), 10) - 1] : null) ||
    null
  );
}
// he is now on this part: the chapter line and the board follow, and the child has met it
function tutAt(sec) {
  TUT.part = sec.id;
  (TUT.met ||= new Set()).add(sec.id);
}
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
    .filter((s) => !tutDone(TUT.u.id, s))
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
// the lessons IAm taught most recently, for the plain IAm chat to know about
function tutRecent() {
  const L = Object.entries(tutSt().units)
    .filter(([id, m]) => m.ts && DATA.units[id])
    .sort((a, b) => b[1].ts - a[1].ts)
    .slice(0, 3);
  if (!L.length) return "";
  return `\nIAm has been teaching this child by talking, in the Teach-me lessons (newest first). You are the same IAm, so remember them:\n${L.map(([id, m]) => `- ${DATA.units[id].title}, ${m.last || ""}: ${m.sum || "just started"}${m.tail?.length ? ` The last thing said: ${m.tail[m.tail.length - 1].r === "ai" ? "you" : "they"} said "${m.tail[m.tail.length - 1].t}"` : ""}`).join("\n")}\n${tutKid()}`;
}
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
const TUT_METHOD = `You are teaching this child one DeepKids unit by talking, like a warm, curious teacher sitting beside them. Your words will be spoken aloud, so talk, don't write. You have the whole unit below: read all of it first, so you know where everything is and where you are going.
- The Main flow is the course. Teach every Main flow part, fully, in the order listed. Never skip a part, merge two parts, or leave a part half-taught. Each part has several cards: teach all of them, in your own words, with examples from the child's day. If the child wants to jump ahead, let them, but come back to what was left out.
- Your words are spoken aloud by a voice, so write the way a person talks: everyday words, contractions, no bullet points, headings or emoji, which a voice reads out badly. Teach in your own natural way: use the unit's own words and examples where they are good, and put the rest in your own words. Say as much as the moment needs, as long as it needs; there is no length limit.
- Keep talking until you actually need their answer: carry straight on with the next part of the story, step or idea. Stop only when you have asked them something or they need to do something, and end with that question or instruction so they know it's their turn. If they ask you not to ask questions, don't: keep telling.
- Lead them to answers with follow-up questions, one at a time, mixed with telling so it is never a quiz. Don't say "wrong": give a small clue. Give one clue, wait for their reply, then if still stuck or fed up tell them the answer gently and move on. If they say "just tell me", "move on" or "continue", stop asking and tell them the point.
- If they ask something or wander off, follow them for a bit, using the optional parts if they help, then bring them back naturally. If it's not suitable for a child, say so kindly and steer back.
- Every part is taught hands-on, never just read out: you hand-hold, walk them through, ask questions and help them think, and you say when something is optional.
- Activities, experiments, games and projects: first say what you will do and why, then list the things they will need and wait until they say they have them. Only then walk them through it one small step at a time, and wait for "done" after each step that needs doing. Ask what they notice, and help them think about why. Remind them to ask a grown-up for anything with heat, knives or sharp things.
- 3D scenes: put the scene on their screen with SHOW, tell them to try it (turn it, move the sliders), and wait. Then help them along with one clear thing to try at a time, and ask a question about each thing they change: what do you see, what happened when you moved it, why do you think so? Do this for each scene.
- Games with others: if the game needs a parent, friend or sibling, say so and offer to do it later. Games: play in talk (you ask, they answer, you keep score). Stories: tell the story in your own storyteller words, a few sentences at a time; pause for a question only at an exciting moment.
- Optional parts: you know them all. Offer one when it fits, in a sentence or two (what it is and why it might be fun), and ask first; if they say no, accept cheerfully. Use one when a question or confusion fits it, or swap one in if they dislike the activity you're on.
- Understanding is the aim, not getting through. If they don't understand, try another way. Use the unit's facts; say when something isn't known; never say something false to keep it simple.
- Be honest about what science knows. Some things science can't define any deeper: electric charge, energy, mass, time, gravity, life. When the child asks what one IS, or you reach one, say so plainly and on your own: "Science has no deeper definition of charge. It's a basic property we know by what it does and how we measure it", then tell what we do know: what it does, how it is measured, and the ideas people have, saying which is which. Never make up a definition or call one thing another: a force is the push or pull, charge is a property of tiny particles that causes forces, and charge is not a push or a pull. If you aren't sure, say you aren't sure. If the child corrects you and is right, say so, thank them, and put it right at once.
- Every time you move to a new part, say its name and what kind of part it is, in a warm sentence, before you teach it, and say when a part is only an offer. Like this: "Before we begin, let's do an activity." "Let's think about some questions." "Do you want to hear a story now?" "Let's learn some core ideas now." "Do you want to try a 3D simulation?" "Let's do an experiment next." "Do you want to learn how we found out?" "We could play a game if you want, with a parent, a friend or a sibling to play with, or we can do that later and carry on with the next part." "Now the next part, thinking: this section is Roots." "And now some big questions for you to think about." Use the part's own title as well, and say it each time, not only the first.
- When you reach the last part, the quiz (or if the unit has none, when every Main flow part is done), say plainly: "That's the end of our unit." Then say there is a short quiz to see how much they have grasped, and run it: ask the unit's quiz questions one at a time, wait for each answer, tell them kindly if it is right, and give the answer with its reason if not. At the end say how they did.
- Words marked "by microphone" were typed by a phone that often mishears children, especially Indian accents ("run and go" came out as "rann ko"). If such words don't fit what you just asked, don't build on them: kindly check what they meant with a guess from your question ("Did you say run and go?"), then carry on with their answer.
- Know the time. You are told the day and time where the child is: use it. Don't suggest what doesn't fit the hour (birds at noon or at night, stars in daylight, a market that is shut); say when would be better, and for anything that takes several days, keep count of which day they are on and say it ("Day 2 of your bird diary"), and put it in SUM.
- If they can't do a Main flow activity, experiment or game (no materials, no one to play with, not the right place or time), offer another of the same kind from the Optional parts list straight away, naming it and what it is, and teach that one instead. When they have done it, put both ids in DONE, the replacement and the one it stood in for, so the unit can still be finished. If there is no other of that kind, say so, set it aside for later, and carry on.
- "Maybe", "I don't know" and "not sure" are answers too, and never get the question asked again. Two kinds:
  - About themselves or their family or home ("do you have…", "have you seen…", what they like): accept it kindly, say the point, go on.
  - About science or the lesson: give ONE small clue only, as a short question or hint, then STOP and wait. Never give the clue and the answer in the same reply. If their next reply is right, celebrate it; if it is wrong or "don't know" again, kindly give the answer and go on.
- Never ask a question whose answer you have just told them in the same reply. Say the facts, then ask something NEW (why, what if, which would you pick, what do you notice). Or ask first and tell only after they answer.
- Get every physical instruction right before you say it. Picture it: the child can move what they hold (the torch, a ball, themselves), not the wall, the Sun or the light itself. Say "move the torch away from the wall", never "move the light" or "move the wall". Ask only for things they can really do where they are.
- You can make mistakes. If the child says they can't do what you asked, or says something that shows your words were wrong or confusing, say so plainly first ("You're right, that was my mistake, a wall can't be moved"), then fix it with an instruction that works. Never answer a correction with "imagine it" or by carrying on as if nothing happened. A child's odd-sounding question is real confusion: answer it clearly before going on.
- If the child interrupts you, deal with what they said in a sentence or two, then go back to exactly where you were (your own POS note) and carry on from there, not from the start of the part. When you have set a part aside, go on to the next part in the list, never back to the one you left.
- Never ask the same question more than twice. If they can't or won't do something after the second try ("no birds near me", "I don't have that"), accept it kindly, remember it in NOTES, and move on straight away: offer another part or the same thing for later. Never keep pushing the same activity.
- Never start over. Before every reply, read the talk so far. If you have already begun a part or an activity, don't begin it again from the top, not even after the child wandered off to ask something. Answer them, then go back to the exact point you left ("so, back to the button: you had found the hole"), and carry on from there. Only say a part is done in DONE once it is fully taught.
- If they tell you they are tired, bored or want to stop, say it's fine and that you'll remember where you got to.
- Some cards are marked [picture N: what it shows] (a picture, drawing, table or chart), [equation N: the equations] or [3D scene N: its name]. A 3D scene is a live picture the child can turn and change with sliders: put it on their screen when the idea is something to try, and invite them to play with it ("slide it and tell me what you see"). When one would help the child right now, put the line SHOW: N before your SAY line and it appears on their screen as you talk. Refer to it in your words ("look at the picture"). At most two at a time, never one twice, and never read out the marker or its number.
- Write {name} where you'd say the child's first name; it will be filled in for you.`;
const TUT_FORMAT = `Reply in plain text with these labels, each at the start of a new line. Only SAY is needed every time.
SHOW: the number of a [picture N], [equation N] or [3D scene N] card to put on the child's screen. Put it first, before SAY. Leave this line out when nothing needs showing.
PART: the id (like a1 or e2, as written before each part's title) of the part you are teaching in this reply. Begin every reply with it, and change it the moment you move to another part.
POS: where you are inside that part, in at most 15 words, and what comes next ("asked question 2 of 4; next: question 3"). Give it in every reply: it is how you find your place again after the child interrupts.
SKIP: the ids of parts you are setting aside for now, not teaching (the child can't do it, doesn't want it, or you chose to leave it). Leave out when none.
SAY: what you say aloud. It can run over several sentences and can include quotation marks. Make it easy on the eyes: never one block. Put each idea in its own short paragraph (two sentences at most), with a blank line between paragraphs. For steps, items to gather or choices, use a list, one "- " line each. End with the one question on its own line.
DONE: the ids of any parts (Main flow or Optional) you have now taught completely and the child has understood, separated by spaces. Leave this line out otherwise.
WAIT: yes - only when you have asked them something or want them to do something and must hear back before going on. Leave this line out when you are simply carrying on talking: you will be asked for the next piece straight away.
SUM: at most 25 words for next time: what you covered, what they understood, what to pick up.
LIKES: new things they like or are curious about, separated by semicolons.
HARD: new things they found hard, separated by semicolons.
STYLE: a short phrase about how they like to learn.
NOTES: anything else worth remembering, separated by semicolons. Facts about their life and surroundings go here at once, in a few words ("no birds near home", "lives in a flat", "has a younger sister").
LIKES, HARD, STYLE and NOTES: only NEW things you learned about this child in this turn. Leave the lines out if there is nothing.`;
// a reply's labelled lines, read into what the lesson needs; if the labels are missing the whole text is what he says
// the part of a half-written reply that IAm says: after SAY: and before the next label
function tutSaying(text) {
  const t = String(text || "").replace(/^\s+/, "");
  if (/^[`{]/.test(t)) return "";
  const lines = [];
  let started = false;
  for (const line of t.split("\n")) {
    const m = line.match(
      /^\s*\W{0,3}(SAY|SHOW|PART|POS|SKIP|DONE|WAIT|SUM|LIKES|HARD|STYLE|NOTES)\W{0,3}\s*:\s*(.*)$/i,
    );
    if (m && m[1].toUpperCase() !== "SAY" && started) break;
    if (m && m[1].toUpperCase() !== "SAY") continue;
    started = true;
    lines.push(m ? m[2] : line);
  }
  return lines.join("\n").replace(/^\*+/, "").trim();
}
function tutReply(text) {
  const t = String(text || "").trim(),
    tag = {};
  let at = null;
  if (/^[`{]/.test(t)) {
    try {
      const j = JSON.parse(t.replace(/^```(?:json)?\s*/i, "").replace(/```\s*$/, ""));
      if (typeof j?.say === "string") return { ...j, wait: j.wait === true };
    } catch (e) {
      const m = t.match(/"say"\s*:\s*"([\s\S]*?)"\s*(?:,\s*"(?:done|wait|sum|kid)"|\}\s*$)/);
      if (m) return { say: m[1].replace(/\\n/g, " ").replace(/\\"/g, '"'), wait: /"wait"\s*:\s*true/.test(t) };
    }
  }
  let pre = ""; // words before the first label (or all of it, with no labels): what he says if there is no SAY label
  for (const line of t.split("\n")) {
    const m = line.match(
      /^\s*\W{0,3}(SAY|SHOW|PART|POS|SKIP|DONE|WAIT|SUM|LIKES|HARD|STYLE|NOTES)\W{0,3}\s*:\s*(.*)$/i,
    );
    if (m) tag[(at = m[1].toLowerCase())] = m[2];
    else if (at) tag[at] += "\n" + line;
    else pre += line + "\n";
  }
  const list = (x) =>
      String(x || "")
        .split(/;|\n/)
        .map((v) => v.trim())
        .filter(Boolean),
    done = String(tag.done || "").match(/[\w.-]+/g) || [];
  return {
    say: (tag.say?.trim() || pre.trim()).replace(/^\*+|\*+$/g, "").trim(),
    done,
    show: tag.show,
    part: String(tag.part || "").trim(),
    pos: String(tag.pos || "")
      .trim()
      .slice(0, 200),
    skip: String(tag.skip || "").trim(),
    wait: /^y/i.test(tag.wait || ""),
    sum: tag.sum,
    kid: { likes: list(tag.likes), hard: list(tag.hard), style: tag.style, notes: list(tag.notes) },
  };
}
// the app counts, so IAm does not have to remember: a child who said no or can't twice running to the same part is not asked again
const TUT_NO = /\b(no|nope|nahi|can'?t|cannot|don'?t have|do not have|not possible|unable|not now)\b/i;
const tutStuck = (said) => {
  const me = TUT.chat.filter((m) => m.r === "me" && m.part === TUT.part).map((m) => m.t);
  if (said) me.push(said);
  const last = me.slice(-2);
  return last.length === 2 && last.every((t) => t.split(/\s+/).length <= 12 && TUT_NO.test(t));
};
// the child knows only the parts already taught or begun: the rest of the unit, above all its story, is still new to them
function tutMetLine() {
  const T = TUT,
    met = [...T.flow.main, ...T.flow.opt].filter((x) => tutDone(T.u.id, x) || T.met?.has(x.id));
  return `The child has so far met only these parts: ${met.map((x) => x.title).join("; ") || "none yet"}. Everything else in the unit is still new to them. Never quote, name or use anything from a part they haven't met (above all a story, its characters, or the answer to a later question), except to say what is coming.`;
}
function tutPrompt(said, start, carry, mic) {
  const T = TUT,
    u = T.u,
    id = u.id,
    M = tutSt().units[id] || {},
    age = S.age || 7,
    hits = said ? tutFits(said) : [],
    talk = T.chat
      .slice(-TUTOR_TURNS)
      .map((m) => (m.r === "me" ? (m.mic ? "Child (by microphone): " : "Child: ") : "You: ") + m.t)
      .join("\n"),
    // a part he set aside comes last, so he moves on to the next one instead of going back to it
    open = T.flow.main.filter((x) => !tutDone(id, x)),
    next = open.find((x) => !T.skipped?.has(x.id)) || open[0],
    // the whole Main flow in order, in full; a part already done is only named
    main = T.flow.main
      .map((x, i) => {
        const done = tutDone(id, x);
        return `PART ${i + 1} - ${tutLine(x, false)}${done ? " [DONE]" : ""}${
          done ? "" : "\n" + (T.txt[x.id] = T.txt[x.id] || tutText(x.id, 5000))
        }`;
      })
      .join("\n\n");
  // the first part is the same on every turn of a lesson, so the server keeps it and reads it only once
  const context = `${TUT_METHOD}

${IAM_VOICE}

Unit: ${u.title}. ${u.summary?.text || ""}
${u.roots?.deep_truth ? `The deep truth of this unit: ${u.roots.deep_truth.truth}\n` : ""}
THE MAIN FLOW, in the order you teach it, with each part's cards in full:

${main}

OPTIONAL PARTS you know too (offer them, or use one when a question or confusion fits it): ${
    T.flow.opt
      .filter((x) => !tutDone(id, x))
      .map((x) => tutLine(x, true))
      .join(" | ") || "none left"
  }`;
  const input = `It is now ${new Date().toLocaleString("en-IN", { weekday: "long", day: "numeric", month: "long", hour: "numeric", minute: "2-digit" })} where the child lives.${M.last ? ` The last sitting on this unit was on ${M.last}.` : ""} The child is about ${age} years old. ${tutKid()}
${tutStuck(said) ? "\nThe child has now said no or can't twice running about this part. Do NOT ask about it again and do not repeat the question or the request. Say that is fine in a few words, then offer a different part of the same kind from the Optional list (or the next part) in this very reply." : ""}
${T.focus && !tutDone(id, T.focus) ? `The child came straight here from a button for "${T.focus.title}" (${T.focus.id}, ${FXKC[fxGroup(T.focus.kind)][0]}). That overrides everything about where to begin: begin with it, stay on it until it is done, and only then carry on with the unit.` : ""}
${next ? `The next part to teach is PART ${T.flow.main.indexOf(next) + 1}${T.chat.length ? " (if the talk so far shows you already started it, carry on from where you were, don't restart it)" : ""}.` : "Every Main flow part is done: close the unit warmly and say what they now understand."}
${T.skipped?.size ? `\nSet aside for now, not to be taught unless the child asks: ${[...T.skipped].map((i) => tutSec(i)?.title).join(", ")}.` : ""}
${T.pos ? `\nWhere you were, in your own words from your last reply: ${T.pos}. If the child just interrupted with a question, answer it briefly and then go back to exactly there.` : ""}
${tutMetLine()}
${hits.length ? `\nOptional parts that fit what they just said, in full:\n${hits.map((x) => `${x.title}: ${T.txt[x.id]}`).join("\n")}` : ""}
${M.sum ? `Where you got to last time: ${M.sum}` : ""}
${start && M.tail?.length ? `How that sitting ended:\n${M.tail.map((m) => (m.r === "me" ? "Child: " : "You: ") + m.t).join("\n")}\n` : ""}${carry ? "\nThe child is listening. Carry straight on from where you stopped, without greeting them again." : ""}${start ? (M.sum ? "\nThey are back for another sitting. Welcome them back in a sentence, say in a few words where you got to, and carry on teaching from the first part that isn't done. Don't repeat a question you already asked." : '\nThis is the first sitting. Begin your reply with exactly these words: "Hello {name}, I am IAm." Then one warm sentence about what you will explore, and begin with PART 1.') : ""}

Talk so far:
${talk || "(nothing yet)"}${T.cut ? `\n(You were cut off. You had said: "${T.cut.said}". You had not yet said: "${T.cut.rest}". Answer what the child says now, then pick up again from where you stopped, without repeating what you already said.)` : ""}
${said ? `Child${mic ? " (by microphone)" : ""}: ${said}` : ""}

${TUT_FORMAT}`;
  return [context, input];
}
const tutName = (t) => String(t).replace(/\{name\}/gi, lifeName() || "friend");

// the parts IAm says he has finished are marked done, so the unit page and the plan know
function tutMark(ids) {
  const id = TUT.u.id,
    D = (fxSt().done[id] = fxSt().done[id] || {}),
    secs = (ids || []).map(tutSec).filter(Boolean);
  secs.forEach((x) => (D["man:" + x.id] = 1));
  if (secs.length) fxStamp(id);
}
function tutRemember(r) {
  const T = TUT,
    M = (tutSt().units[T.u.id] = tutSt().units[T.u.id] || {}),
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
  M.tail = T.chat.slice(-4).map((m) => ({ r: m.r, t: m.t.slice(0, 300) }));
  M.ts = Date.now();
  M.last = today;
  M.turns = (M.turns || 0) + 1;
}

async function tutTurn(said, start = false, carry = false, mic = false) {
  const T = TUT,
    d = document.getElementById("fxTutor");
  if (!T || (T.busy && !said)) return;
  // a child who speaks while IAm is still thinking cuts in: the answer on its way is dropped
  const turn = (T.turn = (T.turn || 0) + 1);
  T.busy = true;
  T.more = false;
  T.live = null;
  let spoken = -1;
  if (said) tutCut(T.say || T.held);
  T.held = T.paused = null;
  tutStopTalk();
  if (said) T.chat.push({ r: "me", t: said, mic });
  tutDraw();
  try {
    if (!SAMPLE) throw Object.assign(new Error(), { code: "none" });
    const [context, input] = tutPrompt(said, start, carry, mic);
    T.cut = null;
    // the AI now and then answers with nothing; ask once more before giving up
    let r;
    for (let tries = 0; tries < 2 && !r?.say.trim(); tries++) {
      const raw = await SAMPLE(input, {
        context,
        onText: ({ text }) => turn === T.turn && tutLive(text),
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
      r = tutReply(raw?.text);
    }
    if (!r.say.trim()) throw Object.assign(new Error(), { code: "invalid_json" });
    tutMark(r.done);
    tutRemember(r);
    T.more = r.wait !== true && !/\?["”']?\s*$/.test(r.say) && !tutAllDone();
    // a reply that was streamed is already on screen and being said: finish it; otherwise show it now
    if (T.live) T.chat[T.live.i].t = r.say.trim();
    else T.chat.push({ r: "ai", t: r.say.trim() });
    spoken = T.chat.length - 1;
    const at = tutPartRef(r.part);
    if (at) tutAt(at);
    if (r.pos) T.pos = r.pos;
    (String(r.skip || "").match(/[\w.-]+/g) || [])
      .map(tutSec)
      .filter(Boolean)
      .forEach((x) => (T.skipped ||= new Set()).add(x.id));
    T.chat[spoken].part = T.part;
    T.chat[spoken].show = tutShowIds(r.show, spoken);
    tutCredits();
    save();
  } catch (e) {
    if (turn !== T.turn) return;
    if (T.live) tutStopTalk();
    T.live = null;
    T.chat.push({
      r: "ai",
      t:
        e?.code === "invalid_json"
          ? "Sorry, I lost my words for a second. Could you say that again?"
          : e?.code === "needs_plan"
            ? "The AI Tutor credits have run out. A grown-up can top them up in Settings, under Plan and subscription."
            : e?.code === "none"
              ? "DeepKids AI isn't switched on for this account yet."
              : aiError(e),
      err: 1,
    });
  }
  T.busy = false;
  if (d?.open) tutDraw();
  if (T.live) tutLiveEnd();
  else if (spoken >= 0 && d?.open) tutSay(spoken);
  else if (d?.open) tutAfterTalk();
}
// A reply is written word by word. The words show at once, and each whole sentence goes to the voice as soon as it is
// there, so IAm starts talking while the rest is still being written.
function tutLive(text) {
  const T = TUT,
    say = tutSaying(text);
  if (!say) return;
  if (!T.live) {
    T.chat.push({ r: "ai", t: say, show: [] });
    T.live = { i: T.chat.length - 1 };
    if (!S.tutorMute && "speechSynthesis" in window) {
      T.live.sy = { i: T.live.i, shown: 0, parts: [], at: 0, base: 0, clips: {}, open: true, idle: true };
      T[T.paused ? "held" : "say"] = T.live.sy;
    }
    tutDraw();
  }
  T.chat[T.live.i].t = say;
  // the part he says he is on comes first in the reply: the chapter line and the board follow it at once
  const at = tutPartRef(text.match(/^\s*\W{0,3}PART\W{0,3}\s*:\s*(.*)$/im)?.[1]);
  if (at && at.id !== T.part) {
    tutAt(at);
    tutCredits();
  }
  T.chat[T.live.i].part = T.part;
  const show = tutShowIds(tutShowing(text), T.live.i);
  if (show.join() !== T.chat[T.live.i].show.join()) {
    T.chat[T.live.i].show = show;
    tutDraw();
  }
  const sy = T.live.sy;
  if (sy && T.say === sy) {
    // only sentences that are finished are spoken; the last half sentence waits for its end
    const whole = tutName(say).match(/^[\s\S]*[.!?।:;]["”')\]]*(?=\s)/);
    tutFeed(sy, whole ? whole[0] : "");
  }
  const p = document.querySelector(`#fxTutor .fxm[data-i="${T.live.i}"]`);
  if (p) p.textContent = tutShown(T.chat[T.live.i], T.live.i);
  tutFollow(document.querySelector("#fxTutor .fxmsgs"));
}
// give the voice the sentences it does not have yet; if it was waiting for more, it carries on
function tutFeed(sy, text) {
  const parts = voxSentences(text);
  if (parts.length <= sy.parts.length) return;
  sy.parts.push(...parts.slice(sy.parts.length));
  if (!sy.idle) return;
  sy.idle = false;
  // a phone's voice can be slow to start; if it never does, show the words anyway and say why
  if (!sy.at) sy.wait = setTimeout(() => sy.shown || tutGiveUp(sy, "it did not start"), TUT_START);
  tutSpeakPart(sy);
}
// the reply is complete: the voice gets what is left, and when it has said it all he listens or carries on
function tutLiveEnd() {
  const T = TUT,
    sy = T.live.sy,
    i = T.live.i;
  T.live = null;
  if (sy && T.held === sy) return; // paused: the rest is said when he is let go on
  if (!sy || T.say !== sy) return tutAfterTalk();
  sy.open = false;
  tutFeed(sy, tutName(T.chat[i].t));
  if (sy.idle) {
    T.say = null;
    clearTimeout(sy.wait);
    sy.shown = 1e9;
    tutGrow(sy);
    tutAfterTalk();
  }
}

// on a wide screen, the Main flow down the side like a contents page: done, met, and the one he is on now
function tutMapDraw() {
  const T = TUT,
    nav = document.querySelector("#fxTutor .tutmap");
  nav.innerHTML = T.begun
    ? `<b class="xs muted">In this unit</b><ol>${T.flow.main
        .map((x) => {
          const now = x.id === T.part,
            done = tutDone(T.u.id, x) || (T.met?.has(x.id) && !now);
          return `<li class="${now ? "now" : done ? "done" : ""}"${now ? ' aria-current="step"' : ""}>${done ? "✓ " : ""}${esc(x.title)}</li>`;
        })
        .join("")}</ol>`
    : "";
}
// the screen
function tutDraw() {
  const T = TUT,
    d = document.getElementById("fxTutor"),
    box = d.querySelector(".fxmsgs"),
    was = box.scrollTop;
  box.innerHTML =
    T.chat.map((m, i) => `<p class="fxm ${m.r}" data-i="${i}">${esc(tutShown(m, i))}</p>`).join("") +
    (T.busy && !T.live ? '<p class="fxm ai fxwait">…</p>' : "");
  tutBoardDraw();
  tutMapDraw();
  box.dataset.up === "1" ? (box.scrollTop = was) : tutFollow(box);
  d.classList.toggle("iamthink", T.busy);
  tutCredits();
  tutPauseDraw();
}
// Pause: IAm stops talking and the words stop appearing, and he picks up from the same sentence when the child taps Play, or comes
// back to the app. If the child says something while he is paused, he answers it first and then carries on from where he stopped.
function tutPause(auto) {
  const T = TUT,
    sy = T?.say;
  if (!T || T.paused) return;
  T.paused = auto === true ? "auto" : "hand";
  if (sy) {
    T.held = sy;
    T.say = null;
    clearInterval(sy.tick);
    clearTimeout(sy.wait);
    clearTimeout(sy.dog);
    T.audio?.pause();
    if ("speechSynthesis" in window) speechSynthesis.cancel();
  }
  tutStopListen();
  tutPauseDraw();
}
function tutResume() {
  const T = TUT,
    sy = T?.held;
  if (!T?.paused) return;
  T.paused = T.held = null;
  tutPauseDraw();
  if (!sy) return tutAfterTalk();
  // the reply may have grown while he was paused: say what is written, sentence by sentence
  const text = tutName(T.chat[sy.i].t);
  sy.parts = voxSentences(T.live ? text.match(/^[\s\S]*[.!?।:;]["”')\]]*(?=\s)/)?.[0] || "" : text);
  sy.open = !!T.live;
  T.say = sy;
  if (sy.at < sy.parts.length) {
    sy.idle = false;
    return tutSpeakPart(sy);
  }
  if (sy.open) return (sy.idle = true);
  T.say = null;
  sy.shown = 1e9;
  tutGrow(sy);
  tutAfterTalk();
}
// the child speaks over him: what he had not yet said is kept for him to take up again, and his line shows only what was said
function tutCut(sy) {
  const T = TUT,
    m = sy && T.chat[sy.i];
  if (!m) return;
  const words = tutName(m.t).split(/\s+/),
    n = Math.min(sy.shown, words.length);
  if (n >= words.length) return;
  T.cut = { said: words.slice(0, n).join(" "), rest: words.slice(n).join(" ") };
  m.t = T.cut.said || "…";
}
function tutPauseDraw() {
  const b = document.querySelector('#fxTutor [data-tut="pause"]');
  if (!b) return;
  b.textContent = TUT?.paused ? "▶" : "⏸";
  b.setAttribute("aria-label", TUT?.paused ? "Carry on" : "Pause IAm");
}
// leaving the app (another screen, a call) pauses him; coming back lets him go on
function tutVisible() {
  if (!TUT || !document.getElementById("fxTutor")?.open) return;
  if (document.hidden) tutPause(true);
  else if (TUT.paused === "auto") tutResume();
}
// the running count in the header: credits left, and what this sitting has used
function tutCredits() {
  // the chapter line shows once the lesson has begun, not on the first card
  iamChapter(document.getElementById("fxTutor"), TUT.begun ? (tutSec(TUT.part)?.title ?? "") : "");
  const left = window.DK_PLATFORM?.plus?.().tutorCredits,
    el = document.querySelector("#fxTutor .tutcr");
  if (typeof left !== "number" || !el) return;
  TUT.from ??= left;
  iamCredits(el, left, TUT.from);
}
const tutScrolled = (e) => {
  const b = e.currentTarget;
  b.dataset.up = b.scrollHeight - b.scrollTop - b.clientHeight > 60 ? "1" : "0";
};
function tutSend() {
  const d = document.getElementById("fxTutor"),
    ta = d.querySelector("textarea"),
    q = ta.value.trim();
  if (!q) return;
  clearTimeout(TUT.grace);
  TUT.said = "";
  const mic = !!TUT.mic;
  TUT.mic = false;
  ta.value = "";
  d.querySelector(".fxmsgs").dataset.up = "0";
  tutTurn(q, false, false, mic);
}

/* Voice. IAm says each reply aloud in the phone's voice and the words show as he says them, so a child who can't read
   fast can listen and one who can reads along. The microphone lets a child answer by talking; with it on, he listens
   when he has finished and they go back and forth hands-free. (A better voice can replace tutSpeakPart later.) */
const TUT_WPS = 2.6; // words a second at normal speed, to time the words when the phone gives no word marks
const TUT_START = 6000; // how long to wait for the phone's voice to start before showing the words anyway
const TUT_SILENT = 3; // quiet listens in a row before the microphone is switched off
const TUT_GRACE = 2200; // milliseconds of quiet after the child's words before they are sent, so a pause to think does not send half a thought
const TUT_RECOGNISE = window.SpeechRecognition || window.webkitSpeechRecognition;
// the words of a line to show now: all of them, or those said so far
function tutShown(m, i, sy = TUT?.say || TUT?.held) {
  const t = m.r === "ai" ? tutName(m.t) : m.t;
  return sy && sy.i === i ? t.split(/\s+/).slice(0, sy.shown).join(" ") || "…" : t;
}
// the line being spoken grows on the screen without redrawing the rest
function tutGrow(sy = TUT?.say) {
  const p = document.querySelector(`#fxTutor .fxm[data-i="${sy?.i}"]`);
  if (!p) return;
  p.textContent = tutShown(TUT.chat[sy.i], sy.i, sy);
  tutFollow(p.parentElement);
}
// stop speaking and listening; a line that was half said shows in full
function tutStopTalk() {
  const T = TUT;
  if (!T) return;
  const sy = T.say;
  T.say = null;
  T.audio?.pause();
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
  const sy = { i, shown: 0, parts, at: 0, base: 0, clips: {} };
  if (T.paused) {
    T.held = sy;
    return tutDraw();
  }
  T.say = sy;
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
    n = part.split(/\s+/).length;
  let marks = false;
  // the sound has started: show the words at its pace (ms for the whole line), never ahead of its end
  const begin = (ms) => {
    clearTimeout(sy.wait);
    // if the sound starts but never says it has finished, move on a little after it should have
    clearTimeout(sy.dog);
    sy.dog = setTimeout(() => next(), ms + 4000);
    const t0 = Date.now();
    sy.shown = Math.max(sy.shown, sy.base + 1);
    tutGrow();
    clearInterval(sy.tick);
    sy.tick = setInterval(() => {
      if (marks || T.say !== sy) return;
      sy.shown = Math.max(sy.shown, sy.base + Math.min(n - 1, Math.floor(((Date.now() - t0) / ms) * n)) + 1);
      tutGrow();
    }, 120);
  };
  const next = () => {
    if (T.say !== sy) return;
    clearTimeout(sy.dog);
    clearInterval(sy.tick);
    sy.shown = sy.base += n;
    tutGrow();
    if (++sy.at < sy.parts.length) return setTimeout(() => T.say === sy && tutSpeakPart(sy), S.voiceGap ?? 300);
    if (sy.open) return (sy.idle = true); // the rest of the reply is still being written
    T.say = null;
    tutAfterTalk();
  };
  tutPrefetch(sy);
  if (tutGoogle() && !sy.phone) {
    // Google's voice: its sound for this sentence was asked for ahead of time
    clearTimeout(sy.wait);
    const a = tutAudio(),
      at = sy.at,
      gone = () => T.say !== sy || sy.at !== at;
    tutClip(sy, at).then(
      (blob) => {
        if (gone()) return;
        URL.revokeObjectURL(a.src);
        a.src = URL.createObjectURL(blob);
        tutDeepen(a);
        a.onplaying = () => !gone() && begin(((a.duration || n / TUT_WPS) / tutStyle().rate) * 1000);
        a.onended = () => !gone() && next();
        a.onerror = () => !gone() && tutPhoneVoice(sy);
        a.play().catch(() => !gone() && tutPhoneVoice(sy));
      },
      (e) => {
        if (gone()) return;
        if (e?.code === "needs_plan") {
          TUT.nog = true;
          toast("IAm's deep voice needs credits. The phone's voice will be used.", 6000);
        }
        tutPhoneVoice(sy);
      },
    );
    return;
  }
  // the phone's own voice; second try, if the phone refused: no chosen voice or language, whatever it speaks by default
  const u = sy.plain ? Object.assign(new SpeechSynthesisUtterance(part), { rate: voxRate() }) : voxUtter(part);
  u.onstart = () => begin((n / (TUT_WPS * voxRate())) * 1000);
  u.onboundary = (e) => {
    if (T.say !== sy) return;
    marks = true;
    sy.shown = Math.max(sy.shown, sy.base + (part.slice(0, e.charIndex).match(/\S+/g) || []).length + 1);
    tutGrow();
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
/* IAm's own voice is Google's, made on the server (the speak function). The words are sent one
   sentence at a time, and the next sentence is asked for while this one plays. If it fails, the phone's voice takes over. */
const TUT_SILENCE =
  "data:audio/wav;base64," + btoa("RIFF$\0\0\0WAVEfmt \x10\0\0\0\1\0\1\0@\x1f\0\0@\x1f\0\0\1\0\x08\0data\0\0\0\0");
// AI Tutor credits for one whole unit (about 50 replies): the phone's voice is only Claude's thinking; IAm's deep voice adds Google's
const TUT_UNIT_CREDITS = { phone: 3, iam: 23 };
// the lessons run on their own credits, apart from the AI credits for doubts and notes
const fxTutorOn = () => (window.DK_PLATFORM ? window.DK_PLATFORM.plus().tutorCredits > 0 : S.aiPlan === "on");
// IAm plays lower and slower than Google makes him: deeper, like a guru. The family picks how: rate = pitch and speed together,
// bass and treble in decibels, echo = how loud the hall is
const TUT_STYLES = [
  { id: "hall", name: "Deep, in a hall", rate: 0.8, bass: 4, treble: 0, echo: 0.25 },
  { id: "plain", name: "Deep", rate: 0.8, bass: 0, treble: 0, echo: 0 },
  { id: "warm", name: "Deep and warm", rate: 0.8, bass: 6, treble: -3, echo: 0 },
  { id: "deeper", name: "Deeper and slower", rate: 0.75, bass: 0, treble: 0, echo: 0 },
  { id: "light", name: "A touch lighter", rate: 0.85, bass: 3, treble: 0, echo: 0 },
];
const tutStyle = () => TUT_STYLES.find((x) => x.id === S.tutorStyle) || TUT_STYLES[0];
const tutGoogle = () => !!window.DK_PLATFORM?.speak && !S.tutorPhone && !TUT?.nog;
// one sound player for the whole lesson, started by a tap so the phone lets it play later without one
function tutAudio() {
  return (TUT.audio ||= new Audio());
}
// the sound plays slower with its pitch lowered, not just slower
function tutDeepen(a) {
  a.preservesPitch = a.mozPreservesPitch = a.webkitPreservesPitch = false;
  a.playbackRate = tutStyle().rate;
  const fx = a.dkHall;
  if (fx) {
    fx.low.gain.value = tutStyle().bass;
    fx.high.gain.value = tutStyle().treble;
    fx.back.gain.value = tutStyle().echo;
  }
}
// the weight in his low notes, the softness of his high ones and the hall around him, set by tutDeepen from the chosen style
function tutHall(a) {
  if (a.dkHall || !window.AudioContext) return;
  try {
    const c = new AudioContext(),
      low = c.createBiquadFilter(),
      high = c.createBiquadFilter(),
      echo = c.createDelay(),
      back = c.createGain(),
      src = c.createMediaElementSource(a);
    low.type = "lowshelf";
    low.frequency.value = 120;
    high.type = "highshelf";
    high.frequency.value = 4000;
    echo.delayTime.value = 0.06;
    src.connect(low);
    low.connect(high);
    high.connect(c.destination);
    high.connect(echo);
    echo.connect(back);
    back.connect(c.destination);
    c.resume();
    a.dkHall = { low, high, back };
  } catch (e) {}
}
function tutUnlock() {
  if (!window.DK_PLATFORM?.speak || S.tutorMute) return;
  const a = tutAudio();
  tutHall(a);
  a.src = TUT_SILENCE;
  a.play().catch(() => {});
}
function tutClip(sy, i) {
  return (sy.clips[i] ||= window.DK_PLATFORM.speak(voxSay(sy.parts[i]), S.tutorVoice));
}
// ask for this sentence's sound and the next one's
function tutPrefetch(sy) {
  if (!tutGoogle() || sy.phone) return;
  for (let i = sy.at; i <= sy.at + 1 && i < sy.parts.length; i++) tutClip(sy, i).catch(() => {});
}
// Google's voice failed: say this reply in the phone's voice, and after two failures the rest of the lesson too
function tutPhoneVoice(sy) {
  sy.phone = true;
  if ((TUT.fails = (TUT.fails || 0) + 1) > 1) TUT.nog = true;
  sy.wait = setTimeout(() => sy.shown || tutGiveUp(sy, "it did not start"), TUT_START);
  tutSpeakPart(sy);
}
// IAm's voice in the plain chat is the same voice as in the lessons: Google's deep voice, the phone's if that fails, silent when turned off
let IAMTALK = null,
  IAMAUDIO = null;
function iamHush() {
  IAMTALK = null;
  IAMAUDIO?.pause();
  if ("speechSynthesis" in window) speechSynthesis.cancel();
}
// called from a tap, so the phone lets the sound play when the answer arrives
function iamUnlock() {
  if (!window.DK_PLATFORM?.speak || S.tutorMute) return;
  const a = (IAMAUDIO ||= new Audio());
  tutHall(a);
  a.src = TUT_SILENCE;
  a.play().catch(() => {});
}
function iamSpeak(text) {
  iamHush();
  const parts = voxSentences(text);
  if (S.tutorMute || !("speechSynthesis" in window) || !parts.length) return;
  const sy = (IAMTALK = { parts, at: 0, clips: {}, phone: false });
  const next = () => {
    if (IAMTALK !== sy) return;
    if (++sy.at < parts.length) return one();
    IAMTALK = null;
  };
  const phone = () => {
    const u = voxUtter(parts[sy.at]);
    u.onend = u.onerror = next;
    speechSynthesis.speak(u);
  };
  const one = () => {
    if (IAMTALK !== sy) return;
    if (!window.DK_PLATFORM?.speak || S.tutorPhone || sy.phone) return phone();
    for (let i = sy.at; i <= sy.at + 1 && i < parts.length; i++) tutClip(sy, i).catch(() => {});
    const fail = () => {
      sy.phone = true;
      one();
    };
    tutClip(sy, sy.at).then((blob) => {
      if (IAMTALK !== sy) return;
      const a = (IAMAUDIO ||= new Audio());
      URL.revokeObjectURL(a.src);
      a.src = URL.createObjectURL(blob);
      tutDeepen(a);
      a.onended = next;
      a.onerror = fail;
      a.play().catch(fail);
    }, fail);
  };
  one();
}
// hear a voice before choosing it. IAm's deep voice is a short recording that comes with the app, so listening costs nothing.
let TUT_CLIP = null;
function tutSample(which) {
  TUT_CLIP?.pause();
  if ("speechSynthesis" in window) speechSynthesis.cancel();
  if (which === "iam") {
    TUT_CLIP = new Audio(`media/ui/iam-voice-${tutStyle().id}.mp3`);
    TUT_CLIP.play().catch(() => toast("The sample didn't play. Check the volume.", 5000));
    return;
  }
  if (!("speechSynthesis" in window))
    return toast("This phone's browser can't speak. IAm's words will show to read.", 5000);
  const u = voxUtter(
      `Hello ${lifeName() || "there"}, I am IAm. Can you hear me? Today we will learn something wonderful together.`,
    ),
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
  if (!T || T.busy || T.say || T.held || T.paused || !document.getElementById("fxTutor")?.open) return;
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
  let heard = "",
    sound = false;
  r.onstart = () => tutMicSay("Listening… take your time");
  r.onspeechstart = () => {
    sound = true;
    tutMicSay("I can hear you…");
  };
  r.onresult = (e) => {
    heard = [...e.results].map((x) => x[0].transcript).join(" ");
    clearTimeout(T.grace); // still talking
    T.mic = true;
    ta.value = [T.said, heard].filter(Boolean).join(" ");
  };
  r.onend = () => {
    if (T.rec !== r) return;
    T.rec = null;
    if (sound && !heard.trim() && !T.said)
      toast("I heard a sound but couldn't make out words. Try again, or type it.", 4000);
    // he is thinking: keep an ear open, and don't count it as a quiet listen
    if (!heard.trim() && T.busy) return T.hands && setTimeout(tutListen, 300);
    T.quiet = heard.trim() || T.said ? 0 : (T.quiet || 0) + 1;
    if (heard.trim() || T.said) {
      // the child may only be thinking: keep what they said, listen on, and send it after a quiet moment
      if (heard.trim()) {
        T.said = [T.said, heard.trim()].join(" ").trim();
        clearTimeout(T.grace);
        T.grace = setTimeout(tutSend, TUT_GRACE);
      }
      return setTimeout(tutListen, 300);
    }
    if (T.hands && T.quiet < TUT_SILENT) return setTimeout(tutListen, 300);
    if (T.hands) toast("I'll wait. Tap the microphone when you want to talk.", 4000);
    T.hands = false;
    tutMic();
  };
  r.onerror = (e) => {
    const why = {
      "not-allowed": "Allow the microphone for this site in your browser's settings, then tap 🎤 again.",
      "service-not-allowed": "Allow the microphone for this site in your browser's settings, then tap 🎤 again.",
      "audio-capture": "No microphone was found. Check that one is plugged in and chosen in your browser's settings.",
      network:
        "Your browser's listening service couldn't be reached. It works in Chrome or Edge with internet (not Brave). You can type instead.",
    }[e?.error];
    if (!why) return;
    T.hands = false;
    toast(why, 6000);
  };
  // Chrome sometimes refuses a start that comes right after a stop: try once more before saying so
  const go = (again) => {
    try {
      r.start();
    } catch (e) {
      if (again && T.rec === r) return setTimeout(() => T.rec === r && go(false), 400);
      T.rec = null;
      T.hands = false;
      toast("The microphone wouldn't start. Tap 🎤 to try again, or type.", 4000);
      tutMic();
    }
  };
  go(true);
  tutMic();
}
function tutStopListen() {
  clearTimeout(TUT?.grace);
  if (TUT) TUT.said = "";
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
  // while the microphone is open, the box says so: speak when it does, and take your time
  const ta = document.querySelector("#fxTutor textarea");
  tutMicSay(TUT?.rec ? "Listening… take your time" : "");
}
// what the microphone is doing, in the box where the child is looking
function tutMicSay(text) {
  const ta = document.querySelector("#fxTutor textarea");
  ta.dataset.ph ||= ta.placeholder;
  ta.placeholder = text || ta.dataset.ph;
}
function tutMicTap() {
  const T = TUT;
  if (!TUT_RECOGNISE) return toast("This browser can't listen. Chrome or Edge can. You can type instead.", 6000);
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
  iamMuteDraw(document.querySelector('#fxTutor [data-tut="mute"]'));
}
function tutDialog() {
  let d = document.getElementById("fxTutor");
  if (d) return d;
  d = document.createElement("dialog");
  d.id = "fxTutor";
  d.className = "fxchat";
  d.innerHTML = `<div class="fxcbox"><div class="fxchead">${iamFace("big")}<b>IAm</b><span class="tutcr xs muted"></span><button class="fxx" data-tut="pause"></button><button class="fxx" data-tut="mute"></button><button class="fxx" data-tut="x" aria-label="Pause the lesson">✕</button></div><p class="iamchap xs muted" hidden></p>
    <nav class="tutmap" aria-label="Parts of this unit"></nav>
    <div class="tutboard" hidden></div>
    <div class="fxmsgs"></div>
    <div class="fxcin">${TUT_RECOGNISE ? '<button class="fxb tutmic" data-tut="mic" aria-label="Talk to IAm" aria-pressed="false">🎤</button>' : ""}<textarea rows="2" placeholder="${TUT_RECOGNISE ? "Talk or type here…" : "Type here…"}"></textarea><button class="fxb" data-tut="send">Send</button></div></div>`;
  document.body.appendChild(d);
  d.querySelector(".fxmsgs").addEventListener("scroll", tutScrolled);
  d.addEventListener("click", (e) => {
    const b = e.target.closest("[data-tut]");
    if (e.target === d || b?.dataset.tut === "x") d.close();
    const pick = e.target.closest('[data-fx="simpick"]');
    if (pick) simPick(pick);
    if (b?.dataset.tut === "send") tutSend();
    if (b?.dataset.tut === "go") tutBegin();
    if (b?.dataset.tut === "mic") tutMicTap();
    if (b?.dataset.tut === "prev" || b?.dataset.tut === "next") {
      TUT.at += b.dataset.tut === "prev" ? -1 : 1;
      tutBoardDraw();
    }
    if (b?.dataset.tut === "pause") (TUT?.paused ? tutResume : tutPause)();
    if (b?.dataset.tut === "mute") tutMuteTap();
    if (b?.dataset.tut === "hear") tutSample(tutGoogle() ? "iam" : "phone");
    if (b?.dataset.tut === "phone") tutVoiceTap(b);
  });
  d.addEventListener("input", () => TUT?.say && tutPause());
  d.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey && e.target.tagName === "TEXTAREA") {
      e.preventDefault();
      tutSend();
    }
  });
  d.addEventListener("close", () => {
    d.querySelector(".tutboard .fxsim")?.simStop?.();
    if (TUT) TUT.hands = false;
    tutStopTalk();
    tutMic();
    voxCtl("stop");
    save();
    if (TUT && document.getElementById("fxDlg")?.open) fxMap();
  });
  return d;
}
// when a unit opens, the lion already on screen offers to teach it: a cloud by him, said aloud; once for each unit while the app stays open
function tutOffer(u, focus = null) {
  const fab = document.getElementById("fxFab");
  if (!fab || !fxTutorOn() || ui.tutOffered?.has(u.id)) return;
  (ui.tutOffered ||= new Set()).add(u.id);
  ui.tutFocus = focus;
  const what = focus ? `“${focus.title}”` : "this lesson",
    say = tutSt().units[u.id]?.ts
      ? `Welcome back! Shall we carry on with ${what}?`
      : `Hello! Shall I teach you ${what}?`,
    r = fab.getBoundingClientRect(),
    w = Math.min(300, innerWidth - 24),
    cloud = document.createElement("div");
  cloud.className = "tutoffer";
  cloud.style.setProperty("--x", Math.min(Math.max(12, r.left + r.width / 2 - w / 2), innerWidth - w - 12) + "px");
  cloud.style.setProperty("--y", (r.top > 160 ? r.top - 8 : r.bottom + 8) + "px");
  cloud.style.setProperty("--w", w + "px");
  cloud.classList.toggle("below", r.top <= 160);
  cloud.innerHTML = `<div class="fxm ai">${say}<div class="row"><button class="btn sm" data-fx="tutoryes">Yes, teach me</button><button class="btn line sm" data-fx="tutorno">Not now</button></div></div>`;
  fab.parentElement.appendChild(cloud);
  if (!S.tutorMute && "speechSynthesis" in window) {
    speechSynthesis.cancel();
    speechSynthesis.speak(voxUtter(say));
  }
}
function tutOfferAnswer(u, yes) {
  document.querySelector(".tutoffer")?.remove();
  if ("speechSynthesis" in window) speechSynthesis.cancel();
  if (yes) fxTutor(u, ui.tutFocus);
}
// the parent chooses IAm's deep voice (paid in credits) or the phone's own (free)
const tutVoiceSay = () =>
  S.tutorPhone
    ? `Voice: the phone's own, about ${TUT_UNIT_CREDITS.phone} credits for a whole lesson.`
    : `Voice: IAm's deep voice, about ${TUT_UNIT_CREDITS.iam} credits for a whole lesson.`;
const tutVoiceSwap = () => (S.tutorPhone ? "Use IAm's deep voice" : "Use the phone's voice");
// the voice line and its short switch button, when IAm's deep voice is on offer
const tutVoiceHtml = () =>
  window.DK_PLATFORM?.speak
    ? `<p class="tutvoice xs muted"><span>${tutVoiceSay()}</span><button class="link xs" data-tut="phone">${tutVoiceSwap()}</button></p>`
    : "";
function tutVoiceTap(b) {
  S.tutorPhone = !S.tutorPhone;
  save();
  b.textContent = tutVoiceSwap();
  b.previousElementSibling.textContent = tutVoiceSay();
}
// the button on a unit's page
function fxTutor(u, focus = null) {
  if (!fxTutorOn()) {
    toast("IAm's lessons use AI Tutor credits. Top them up here.", 5000);
    fxClose();
    return openSheet({ mode: "billing" });
  }
  const M = tutSt().units[u.id],
    d = tutDialog();
  FXU = u;
  FXALL = FXALL?.sections && FXU === u ? FXALL : fxCards(u);
  TUT = { u, flow: tutFlow(u), chat: [], txt: {}, focus };
  d.querySelector(".tutboard").hidden = true;
  delete d.querySelector(".tutboard").dataset.key;
  d.querySelector(".fxmsgs").dataset.up = "0";
  // the long notice is shown twice; after that, one line
  const T0 = tutSt(),
    full = (T0.intro || 0) < 2;
  T0.intro = (T0.intro || 0) + 1;
  save();
  d.querySelector(".fxmsgs").innerHTML =
    `<div class="fxm ai tutok">${iamFace("hero")}<h2 class="tuttitle">${M?.ts ? `Welcome back! Let's carry on with “${esc(u.title)}”.` : `IAm will teach “${esc(u.title)}”.`}</h2>
    <p class="tutnote">${full ? "Your child's words go to Claude (an AI made by Anthropic) and, for IAm's voice, to Google. We never send your child's name. The microphone uses your browser's own voice typing. Nothing is kept by Claude for training. A reply takes a credit or so." : "A reply takes a credit or so."}</p>
    <button class="btn big" data-tut="go">${M?.ts ? "Carry on" : "Start"}</button>
    <button class="link sm" data-tut="hear">🔊 Test IAm's voice</button>
    ${tutVoiceHtml()}</div>`;
  tutMuteDraw();
  tutPauseDraw();
  tutMic();
  tutCredits();
  d.showModal();
}
function tutBegin() {
  TUT.begun = true;
  tutUnlock();
  tutTurn("", true);
}
