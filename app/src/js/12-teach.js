/* "You're the teacher": the child teaches the unit to someone, in their own words. Without AI it is a voice recording, made
   straight through with nothing interrupting. With AI credits IAm is the student: he listens to the end, then asks about at
   most two things that were mixed up, and says what he learned. Either way it joins the gallery as an entry in S.work with
   kind "taught": { to: who was taught, secs, points: what to listen for, heard: the parent's word on it }, and with IAm
   { talk, learned, check: what was mixed up }. A recording waits on the phone (the "dk-voice" database, id "voice:…") until it
   has reached the account. What was mixed up brings the unit back in the refresher (rfMix). */
const TEACHMAX = 180; // seconds: long enough for a lesson, short enough to send on WhatsApp
const TEACHTO = {
  adult: "A grown-up",
  grand: "A grandparent",
  kin: "Brother or sister",
  friend: "A friend",
  toy: "A toy",
  none: "Just record it",
};
const isTaught = (w) => w.kind === "taught";
const isVoiceHere = (w) => String(w.id).startsWith("voice:");
const taughtOf = (id) => (S.work || []).filter((w) => isTaught(w) && w.k === "unit|" + id);
const clockOf = (s) => `${Math.floor(s / 60)}:${String(Math.round(s) % 60).padStart(2, "0")}`;
// the recordings kept on this phone: one read, write or delete
function voiceDb(mode, act) {
  return new Promise((ok, no) => {
    const o = indexedDB.open("dk-voice", 1);
    o.onupgradeneeded = () => o.result.createObjectStore("v");
    o.onerror = () => no(o.error);
    o.onsuccess = () => {
      const t = o.result.transaction("v", mode),
        q = act(t.objectStore("v"));
      t.oncomplete = () => {
        o.result.close();
        ok(q.result);
      };
      t.onerror = t.onabort = () => {
        o.result.close();
        no(t.error);
      };
    };
  });
}
const voiceDel = (id) => voiceDb("readwrite", (v) => v.delete(id)).catch(() => {});
// the file of a gallery entry, wherever it is kept
async function workBlob(w) {
  if (isVoiceHere(w)) {
    const f = await voiceDb("readonly", (v) => v.get(w.id));
    if (!f) throw new Error("not on this phone");
    return f;
  }
  const r = await fetch("/_blob/" + encodeURIComponent(w.id));
  if (!r.ok) throw new Error("not loaded");
  return r.blob();
}
// recordings that have not reached the account go now; one that can't stays on the phone and is tried again next time
let voiceBusy = false;
async function voicesSend() {
  if (!ASSETS || voiceBusy) return;
  voiceBusy = true;
  const acct = ACC;
  try {
    for (const w of (S.work || []).filter(isVoiceHere)) {
      const f = await workBlob(w).catch(() => null);
      if (!f) continue; // recorded on another phone, which will send it
      const r = await ASSETS.upload(f),
        old = w.id;
      if (ACC !== acct) return;
      const now = S.work.find((x) => x.id === old);
      if (!now) ASSETS.delete(r.id).catch(() => {});
      else now.id = r.id;
      if (await saveNow()) await voiceDel(old);
    }
  } catch (e) {
    // no connection: it stays on the phone
  } finally {
    voiceBusy = false;
  }
}

/* Recording */
// the kind of sound file: the one most phones and WhatsApp can play comes first
const VOICETYPES = ["audio/mp4;codecs=mp4a.40.2", "audio/mp4", "audio/webm;codecs=opus", "audio/ogg;codecs=opus"];
let REC = null; // the recording going now: { r, at, tick }
const teachSt = (u) => (ui.teach?.u === u.id ? ui.teach : (ui.teach = { u: u.id, to: "" }));
async function teachStart(u) {
  if (!navigator.mediaDevices?.getUserMedia || !window.MediaRecorder)
    return toast("This browser can't record sound. You can still teach someone, then tap Done.", 6000);
  dictateStop();
  iamHush();
  voxCtl("stop");
  let mic;
  try {
    mic = await navigator.mediaDevices.getUserMedia({ audio: true });
  } catch (e) {
    return toast("Allow the microphone for DeepKids in your browser's settings, then tap Start again.", 6000);
  }
  if (REC || FXU !== u || !document.getElementById("fxDlg")?.open) return mic.getTracks().forEach((t) => t.stop());
  const type = VOICETYPES.find((t) => MediaRecorder.isTypeSupported(t)),
    r = new MediaRecorder(mic, { ...(type ? { mimeType: type } : {}), audioBitsPerSecond: 32000 }),
    bits = [],
    T = teachSt(u);
  REC = { r, at: Date.now() };
  r.ondataavailable = (e) => e.data.size && bits.push(e.data);
  r.onstop = () => {
    mic.getTracks().forEach((t) => t.stop());
    clearInterval(REC.tick);
    T.take = { blob: new Blob(bits, { type: r.mimeType.split(";")[0] }), secs: (Date.now() - REC.at) / 1000 };
    REC = null;
    loopShow();
  };
  r.start(1000);
  REC.tick = setInterval(() => {
    const s = (Date.now() - REC.at) / 1000,
      c = document.querySelector("#fxDlg .teachclock");
    if (c) c.textContent = clockOf(s);
    if (s >= TEACHMAX) teachStop();
  }, 500);
  loopShow();
}
// also when the unit is closed half-way: what was said is kept, and waits there to be listened to
function teachStop() {
  if (REC?.r.state === "recording") REC.r.stop();
}
// the three or four things a lesson should hold, for the parent who listens
const teachPoints = (u) => (u.outcomes || []).slice(0, 4).map(canLine);
function taughtAdd(u, w) {
  const x = {
    date: today,
    at: Date.now(),
    k: "unit|" + u.id,
    kind: "taught",
    title: u.title.split(":")[0].trim(),
    points: teachPoints(u),
    ...w,
  };
  S.work = [...(S.work || []), x];
  loopDone(u, "teach");
  save();
  return x;
}
async function teachKeep(u) {
  const T = teachSt(u),
    { blob, secs } = T.take,
    id = "voice:" + newId();
  try {
    await voiceDb("readwrite", (v) => v.put(blob, id));
  } catch (e) {
    return toast("Couldn't keep it on this phone. Share it now, so it isn't lost.", 6000);
  }
  T.take = null;
  taughtAdd(u, { id, type: blob.type, to: T.to || "none", secs: Math.round(secs) });
  celebrate();
  toast("Kept in the gallery");
  loopShow();
  voicesSend();
}

/* What was taught, as it is shown on the unit, in the gallery and to the parent */
// what was still mixed up when a lesson with IAm ended
const pupOpenLeft = (w) => (w.check || []).filter((c) => c.now === "open").map((c) => c.look);
// something in this lesson was mixed up, and no parent has said otherwise
const taughtMixed = (w) => (w.heard?.v === "mix" || !!w.check?.length) && w.heard?.v !== "ok";
const teachList = (L) => `<ul>${L.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`;
function taughtHtml(w) {
  return `${
    w.talk
      ? `${w.learned?.length ? `<p><b>What IAm learned</b></p>${teachList(w.learned)}` : ""}${pupOpenLeft(w).length ? `<p><b>To check together</b></p>${teachList(pupOpenLeft(w))}` : ""}<details class="taughttalk"><summary>Read the whole lesson</summary>${w.talk.map((m) => `<p><b>${m.r === "me" ? "Teacher" : "IAm"}:</b> ${esc(m.t)}</p>`).join("")}</details>`
      : `<div class="voicebox"><button class="btn soft sm" data-act="voiceplay" data-id="${esc(w.id)}">▶ Listen${w.secs ? ` · ${clockOf(w.secs)}` : ""}</button></div>`
  }
  <div class="row"><button class="btn line sm" data-act="taughtshare" data-id="${esc(w.id)}">${icon("share")}Share</button><span class="xs muted">Ask a grown-up before you share.</span></div>`;
}
function taughtHeard(w) {
  if (!w.heard) return "";
  return w.heard.v === "ok"
    ? "❤️ A grown-up heard your lesson."
    : "❤️ A grown-up heard your lesson. Let's look at this one again together.";
}
function teachHtml(u) {
  const T = teachSt(u),
    old = taughtOf(u.id);
  if (REC)
    return `<div class="teachrec" role="status"><span class="teachdot"></span><b class="teachclock">0:00</b><p>Take your time. Nobody will interrupt.</p><button class="btn big" data-fx="teachstop">I've finished</button></div>`;
  if (T.take)
    return `<p><b>Listen to your lesson.</b></p><audio controls src="${(T.take.url ||= URL.createObjectURL(T.take.blob))}"></audio><div class="fxrow"><button class="btn" data-fx="teachkeep">Keep it</button><button class="btn soft" data-fx="teachagain">Try again</button></div>`;
  const pics = u.explanations
    .map((x, i) => [x, fxImg(u, "expl." + i, x.concept, "fxsq")])
    .filter(([, p]) => p)
    .slice(0, 4);
  return `${old.map((w) => `<div class="card">${`<b>${w.to === "iam" ? "You taught IAm" : "Your lesson"} · ${esc(fmt(w.date))}</b>`}${taughtHtml(w)}${w.heard ? `<p class="fxsm">${taughtHeard(w)}</p>` : ""}</div>`).join("")}
    <p>${old.length ? "You can teach it again, to someone else." : "Tell someone what you found out, in your own way. You can show them something too: a drawing, a leaf, whatever helps."}</p>
    <p><b>Who will you teach?</b></p>
    <div class="fxrow">${Object.entries(TEACHTO)
      .map(
        ([k, v]) => `<button class="chip" data-fx="teachto" data-v="${k}" aria-pressed="${T.to === k}">${v}</button>`,
      )
      .join("")}</div>
    ${pics.length ? `<p><b>Pictures to help you remember</b></p><div class="teachpics">${pics.map(([x, p]) => `<figure>${p}<figcaption>${esc(x.concept.split(":")[0])}</figcaption></figure>`).join("")}</div>` : ""}
    <button class="btn big" data-fx="teachstart">🎤 Start teaching</button>
    <p class="fxsm">Your voice is recorded, up to ${TEACHMAX / 60} minutes. Only your family can hear it.</p>
    <div class="teachiam">${iamFace("mini")}<div><b>Or teach IAm</b><p class="fxsm">He will be your student. Uses AI Tutor credits.</p><button class="btn soft sm" data-fx="teachiam">Teach IAm</button></div></div>
    ${old.length ? "" : `<button class="link sm" data-fx="teachskip">Skip</button>`}`;
}

/* The parent's listen: the next morning in the prep, on Today and under the bell, for three days */
const teachDue = () =>
  (S.work || []).filter((w) => isTaught(w) && !w.heard && w.date < today && w.date >= addDays(today, -3));
function teachAsk(w) {
  const kid = S.child || "Your child",
    when = w.date === addDays(today, -1) ? "yesterday" : "on " + fmt(w.date);
  return `<section class="card r-you teachask" data-w="${esc(w.id)}"><b class="heading">${esc(kid)} taught ${w.to === "iam" ? "IAm" : "a lesson"} ${when}: ${esc(w.title)}</b>
    <p class="sm">${w.to === "adult" ? "If you were the one being taught, you have heard it already. Was anything mixed up?" : w.talk ? "Read what was said." : "Give it a listen."}</p>
    ${taughtHtml(w)}
    ${w.points?.length ? `<details class="taughttalk"><summary>What to listen for</summary>${teachList(w.points)}</details>` : ""}
    <p class="sm">First tell them one thing you loved. If something was mixed up, talk about it together, and ask before you correct.</p>
    <input class="inp" data-teachnote maxlength="200" aria-label="What was mixed up" placeholder="What was mixed up? (if you like)">
    <div class="row"><button class="btn sm" data-act="taughtheard" data-id="${esc(w.id)}" data-v="ok">No mistakes</button><button class="btn soft sm" data-act="taughtheard" data-id="${esc(w.id)}" data-v="mix">Some mistakes</button><button class="btn line sm" data-act="taughtheard" data-id="${esc(w.id)}" data-v="unsure">Not sure</button></div></section>`;
}
const teachAsks = () => teachDue().map(teachAsk).join("");

/* Teaching IAm */
let PUP = null; // the lesson going now: { u, step, said, doubts, at, talk, w, busy, err }
const pupBox = () => document.getElementById("fxPupil");
function pupOpen(u) {
  if (!fxTutorOn()) {
    toast("Teaching IAm uses AI Tutor credits. Top them up here.", 5000);
    fxClose();
    return openSheet({ mode: "billing" });
  }
  let d = pupBox();
  if (!d) {
    d = document.createElement("dialog");
    d.id = "fxPupil";
    d.className = "fxchat";
    document.body.appendChild(d);
    d.addEventListener("click", (e) => {
      const b = e.target.closest("[data-pup]");
      if (b) PUPACT[b.dataset.pup](b);
    });
    d.addEventListener("click", taughtTap);
    d.addEventListener("close", () => {
      dictateStop();
      iamHush();
      loopFill();
    });
  }
  PUP = { u, step: "listen", doubts: [], at: 0, talk: [] };
  pupDraw();
  d.showModal();
}
function pupDraw() {
  const P = PUP,
    d = pupBox(),
    mic = TUT_RECOGNISE ? `<button class="btn soft" data-pup="mic" aria-pressed="false">🎤 Speak</button>` : "",
    box = (hint) => `<textarea class="inp" rows="6" aria-label="${hint}" placeholder="${hint}"></textarea>`,
    name = esc(P.u.title.split(":")[0]);
  const body = P.busy
    ? `<p class="fxm ai">${P.step === "listen" ? "Thank you, teacher. Let me think about what you said…" : "Hmm, let me think…"}</p>`
    : P.err
      ? `<p class="fxm ai">${esc(P.err)}</p><p class="sm">Your lesson is safe in the gallery.</p><button class="btn" data-pup="retry">Try again</button><button class="link" data-pup="x">Close</button>`
      : P.step === "listen"
        ? `<h2 class="tuttitle">Today you teach me about “${name}”</h2><p>Tell me everything in your own way. I won't say a word until you tap the red button.</p>${box("Speak or type your lesson here")}${mic}<button class="btn big" data-pup="taught">I've finished teaching</button><p class="tutnote">Your child's words go to Claude (an AI made by Anthropic) and, for IAm's voice, to Google. We never send your child's name. The microphone uses your browser's own voice typing.</p>`
        : P.step === "doubt"
          ? `<p class="fxm ai">${esc(P.doubts[P.at].doubt)}</p>${box("Speak or type your answer")}${mic}<button class="btn big" data-pup="answer">Tell IAm</button><button class="link" data-pup="answer" data-v="skip">I'm not sure</button>`
          : `<h2 class="tuttitle">Thank you, teacher!</h2><p>${P.w.learned.length ? "Here is what I learned from you today:" : "I loved listening to you today."}</p>${P.w.learned.length ? teachList(P.w.learned) : ""}
            ${pupOpenLeft(P.w).length ? `<p><b>Let's check this together later:</b></p>${teachList(pupOpenLeft(P.w))}<button class="btn soft sm" data-pup="look">Look at it again</button>` : ""}
            <button class="btn big" data-pup="x">Finish</button><button class="link" data-act="taughtshare" data-id="${esc(P.w.id)}">Share what IAm learned</button>`;
  d.innerHTML = `<div class="fxcbox"><div class="fxchead">${iamFace("big")}<b>IAm, your student</b><span class="fxsm"></span><button class="fxx" data-pup="x" aria-label="Close">✕</button></div><div class="fxmsgs pupil">${body}</div></div>`;
}
// what the unit says is so, for telling a mix-up from a different way of saying it
function pupFacts(u) {
  return `UNIT: ${u.title}. ${u.summary.text}
WHAT THE UNIT TEACHES:
${u.explanations.map((x, i) => `[${i}] ${x.concept}: ${String(x.definition || "")} ${String(x.description || "").slice(0, 700)}`).join("\n")}
STILL ARGUED ABOUT OR NOT KNOWN (any view on these is fine, never a mistake): ${[...(u.challenging || []).map((c) => c.claim), ...(u.open_questions || []).map((q) => q.q)].filter(Boolean).join(" | ")}`;
}
const PUPSTUDENT = (age) =>
  `You are IAm, and today you are the STUDENT. A child of about ${age} has just taught you a lesson they learned. You are curious, warm and grateful. You speak in short, plain sentences to the child, as "you". A living being is "she", "he", "they" or "who", never "it". Never say "wrong", "mistake" or "incorrect". The child's words were often typed by a phone that mishears, above all Indian accents.`;
async function pupAskAI(u, prompt, said) {
  return SAMPLE.json(prompt, {
    modelTier: "default",
    consented: true,
    purpose: "IAm will read what your child said and answer, using Claude, an AI model made by Anthropic.",
    log: { kind: "tutor", question: said.slice(0, 500), place: "tutor:" + u.id },
  });
}
// IAm reads the child's last answer to the unit's big question: the idea counts, never the wording
const iamReads = (u, said) =>
  pupAskAI(
    u,
    `You are IAm, a warm teacher. A child of about ${S.age || 8} has finished a unit and answered its big question. Speak to the child as "you", in short, plain sentences. A living being is "she", "he", "they" or "who", never "it". Never say "wrong", "mistake" or "incorrect". The words were often typed by a phone that mishears, above all Indian accents.

${pupFacts(u)}

THE BIG QUESTION: ${u.intro.again}
THE IDEA A TRUE ANSWER HOLDS (for you only): ${u.intro.answer}
THE CHILD'S ANSWER: """${said}"""

Judge only whether the child has the idea. There are many true ways to say it: other words, another example, only part of it, or a short answer are all fine, and nothing has to match the wording above.
"now": "same" if the heart of the idea is there and nothing goes against it. A view on anything still argued about is "same" too. "other" if something in it goes against the idea. "unsure" if they say they don't know, or you can't tell what they meant.
"say": 2 to 4 short sentences. First the part they have understood, in their own words. Then, only if something is mixed up, say plainly how it really is and why, reminding them of something they did or saw in this unit. If it is all true, add nothing to correct. No question at the end.
Return only JSON: {"now":"same","say":"…"}`,
    said,
  );
const pupLines = (L, n) =>
  (Array.isArray(L) ? L : [])
    .map((x) => String(x).trim().slice(0, 240))
    .filter(Boolean)
    .slice(0, n);
// the lesson is over: is there anything to ask? Nothing mixed up means nothing is asked
async function pupListen() {
  const P = PUP,
    r = await pupAskAI(
      P.u,
      `${PUPSTUDENT(S.age || 8)}

${pupFacts(P.u)}

THE CHILD'S LESSON, in full:
"""${P.said}"""

Find only what the child said that goes against what the unit teaches. Something left out is not a mix-up. A simple way of saying it, a view, or anything on the "still argued about" list is not a mix-up. If you are not sure, it is not a mix-up. Keep at most the two that matter most.
For each, write "said" (the child's own words, short) and "doubt": one question a student would really ask, 1 to 3 short sentences, that reminds them of something they met in this unit and helps them see it for themselves. Never give the answer. If the words look misheard by the phone, make the doubt "Did you say …?".
"learned": 2 to 4 short sentences, each starting "I learned that", of true things the child really said. Leave out anything mixed up, and add nothing they did not say.
Return only JSON: {"doubts":[{"said":"…","doubt":"…"}],"learned":["…"]}`,
      P.said,
    );
  P.doubts = (Array.isArray(r?.doubts) ? r.doubts : [])
    .filter((x) => x?.doubt)
    .slice(0, 2)
    .map((x) => ({ said: String(x.said || "").slice(0, 200), doubt: String(x.doubt).slice(0, 400) }));
  P.w.learned = pupLines(r?.learned, 4);
}
// the doubts are answered: which are clear now, and which are left open to look at together
async function pupClose() {
  const P = PUP,
    r = await pupAskAI(
      P.u,
      `${PUPSTUDENT(S.age || 8)}

${pupFacts(P.u)}

THE CHILD'S LESSON:
"""${P.said}"""

You asked about these, and the child answered:
${P.doubts.map((x, i) => `${i + 1}. They had said: "${x.said}". You asked: "${x.doubt}" They answered: "${x.answer}"`).join("\n")}

For each number say "now": "right" (the child has put it right), "misheard" (it was only the phone's typing, they never meant it) or "open" (still mixed up, or they are not sure). Also "look": one short, kind sentence naming what to look at again together, without giving the answer and without blame, such as "Where the birds find food in winter", and "card": the [number] of the unit's idea it belongs to.
"learned": 2 to 5 short sentences, each starting "I learned that", of true things the child said in the lesson or the answers. Nothing that is still open, and nothing they did not say.
Return only JSON: {"results":[{"n":1,"now":"right","look":"…","card":0}],"learned":["…"]}`,
      P.doubts.map((x) => x.answer).join(" | "),
    );
  P.w.check = P.doubts
    .map((x, i) => {
      const o = (Array.isArray(r?.results) ? r.results : []).find((y) => +y?.n === i + 1) || {};
      return {
        said: x.said,
        now: ["right", "misheard"].includes(o.now) ? o.now : "open",
        look: String(o.look || x.said).slice(0, 200),
        card: P.u.explanations[+o.card] ? +o.card : 0,
      };
    })
    .filter((c) => c.now !== "misheard");
  P.w.learned = pupLines(r?.learned, 5);
  if (P.w.check.length) rfMix(P.w.k, true);
}
async function pupThink(step) {
  const P = PUP;
  P.busy = true;
  P.err = "";
  pupDraw();
  try {
    if (!SAMPLE) throw Object.assign(new Error(), { code: "none" });
    await step();
    P.step = step === pupListen && P.doubts.length ? "doubt" : "end";
  } catch (e) {
    P.err =
      e?.code === "needs_plan"
        ? "The AI Tutor credits have run out. A grown-up can top them up in Settings, under Plan and subscription."
        : aiError(e);
    P.again = step;
  }
  P.busy = false;
  P.w.talk = P.talk;
  save();
  if (PUP !== P || !pupBox().open) return;
  pupDraw();
  if (P.err) return;
  if (P.step === "doubt") pupSay();
  else {
    celebrate();
    iamSpeak(["Thank you, teacher!", ...P.w.learned].join(" "));
  }
}
function pupSay() {
  const t = PUP.doubts[PUP.at].doubt;
  PUP.talk.push({ r: "ai", t });
  iamSpeak(t);
}
const pupWords = () => pupBox().querySelector("textarea").value.trim();
const PUPACT = {
  x: () => pupBox().close(),
  mic: (b) => dictate(pupBox().querySelector("textarea"), b),
  retry() {
    iamUnlock();
    pupThink(PUP.again);
  },
  taught() {
    const t = pupWords();
    if (t.split(/\s+/).length < 5) return toast("Tell IAm a little more first.");
    dictateStop();
    iamUnlock();
    PUP.said = t;
    PUP.talk.push({ r: "me", t });
    PUP.w = taughtAdd(PUP.u, {
      id: newId(),
      type: "text/plain",
      to: "iam",
      talk: PUP.talk,
      learned: [],
      check: [],
    });
    pupThink(pupListen);
  },
  answer(b) {
    const P = PUP,
      t = b.dataset.v === "skip" ? "I'm not sure." : pupWords();
    if (!t) return toast("Say or type your answer, or tap I'm not sure.");
    dictateStop();
    iamUnlock();
    P.doubts[P.at].answer = t;
    P.talk.push({ r: "me", t });
    if (++P.at < P.doubts.length) {
      pupDraw();
      return pupSay();
    }
    pupThink(pupClose);
  },
  look() {
    const c = PUP.w.check.find((x) => x.now === "open"),
      id = PUP.u.id;
    pupBox().close();
    fxOpen(id, false, "", "expl." + c.card);
  },
};
Object.assign(FXACT, {
  teachto(b, { u }) {
    teachSt(u).to = b.dataset.v;
    sfx("tap");
    loopFill();
  },
  teachstart(b, { u }) {
    teachStart(u);
  },
  teachstop() {
    teachStop();
  },
  teachkeep(b, { u }) {
    teachKeep(u);
  },
  teachagain(b, { u }) {
    teachSt(u).take = null;
    loopShow();
  },
  teachskip(b, { u }) {
    loopDone(u, "teach");
    save();
    document.querySelector("#fxDlg .fxnext .btn")?.click();
  },
  teachiam(b, { u }) {
    pupOpen(u);
  },
});
// Listen and Share where the app's own click listener does not reach: inside a unit, and in the lesson with IAm
function taughtTap(e) {
  const b = e.target.closest('[data-act="voiceplay"],[data-act="taughtshare"]');
  if (b) ACT[b.dataset.act](b);
}
const taughtBy = (b) => (S.work || []).find((w) => w.id === b.dataset.id);
Object.assign(ACT, {
  async voiceplay(b) {
    const w = taughtBy(b);
    b.disabled = true;
    try {
      const a = new Audio(URL.createObjectURL(await workBlob(w)));
      a.controls = true;
      b.replaceWith(a);
      a.play().catch(() => {});
    } catch (e) {
      b.disabled = false;
      toast(
        w && isVoiceHere(w)
          ? "This recording is still on the phone it was made on. Open DeepKids there to send it."
          : "Couldn't load it just now. Check your connection and try again.",
        5000,
      );
    }
  },
  // the phone's own share sheet (WhatsApp and the rest); where it can't take a sound file, the file is saved to send by hand
  async taughtshare(b) {
    const w = taughtBy(b);
    if (!w) return;
    try {
      if (w.talk) {
        const text = [
          `My lesson: ${w.title}`,
          ...(w.learned?.length
            ? ["What IAm learned from me:", ...w.learned.map((x) => "• " + x)]
            : w.talk.filter((m) => m.r === "me").map((m) => m.t)),
        ].join("\n");
        if (navigator.share) return await navigator.share({ title: w.title, text });
        await navigator.clipboard.writeText(text);
        return toast("Copied. Paste it in a message.", 4000);
      }
      const blob = await workBlob(w),
        ext = { "audio/mp4": "m4a", "audio/webm": "webm", "audio/ogg": "ogg" }[blob.type.split(";")[0]] || "m4a",
        file = new File([blob], `My lesson - ${w.title.replace(/[^\p{L}\p{N} ]/gu, "")}.${ext}`, { type: blob.type });
      if (navigator.canShare?.({ files: [file] })) return await navigator.share({ files: [file], title: w.title });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = file.name;
      a.click();
      toast("Saved to this phone. Attach it in WhatsApp or any message.", 5000);
    } catch (e) {
      if (e?.name === "NotAllowedError") return toast("It's ready. Tap Share once more.");
      if (e?.name !== "AbortError") toast("Couldn't share it just now. Try again.");
    }
  },
  taughtheard(b) {
    const w = taughtBy(b),
      v = b.dataset.v;
    if (!w) return;
    const note = b.closest(".teachask")?.querySelector("[data-teachnote]")?.value.trim();
    w.heard = { v, d: today, ...(note ? { note } : {}) };
    // the parent's word settles this lesson; another mix-up in the unit still brings it back
    if (v === "ok" && !taughtOf(w.k.slice(5)).some(taughtMixed) && !ideaMixed(w.k.slice(5))) rfMix(w.k, false);
    if (v === "mix") rfMix(w.k, true);
    v === "ok" ? smallWin() : sfx("ok");
    toast(
      {
        ok: `${S.child || "Your child"} will see that you listened`,
        mix: "This unit comes back in the refresher",
        unsure: "Here are the core ideas, to read together",
      }[v],
      4000,
    );
    commit();
    if (v === "unsure") fxOpen(w.k.slice(5), false, "", "", "explanations");
  },
});
