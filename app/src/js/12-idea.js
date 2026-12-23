/* The loop of a unit: the opening question is asked before anything is explained, asked again when the learning is done, and
   then the child teaches it to someone (12-teach.js). A unit has it when its intro has `again`, the question as it is asked the
   second time, and `answer`, what the unit found out, shown once the child has answered again. What they said is kept in
   S.fx.idea[unit]: { q, first, last, skip, feel, why, check, iam }, where check is how their answer compares ("same", "other" or
   "unsure", their own word or IAm's) and iam is what he said about it. An answer that is not there yet brings the unit back in
   the refresher (rfMix), without a word about mistakes. An answer is
   { t: words, pad: it has a drawing, pic: a photo, d: the day, by: "iam" when it was said to IAm }. */
const loopOn = (u) => !!u.intro?.again;
// a place in a card that is filled when the card is on the screen, and again whenever the child does something in it
const loopBox = (kind) => `<div class="fxloop" data-loop="${kind}"></div>`;
const ideaOf = (id) => fxSt().idea[id] || {};
const ideaPad = (id, w) => `unit|${id}#idea|${w}`;
const IDEAFEEL = {
  changed: "My idea changed",
  more: "I know more now",
  same: "I still think the same",
  unsure: "I'm less sure now",
};
function loopFill() {
  const u = FXU,
    d = document.getElementById("fxDlg");
  if (!u || !d) return;
  d.querySelectorAll(".fxloop").forEach((x) => {
    x.innerHTML = x.dataset.loop === "teach" ? teachHtml(u) : ideaHtml(u, x.dataset.loop);
  });
  if (!d.querySelector('[data-loop="teach"]')) teachStop(); // gone on to another part while recording: what was said is kept
  // what the unit is about, and its picture, wait until the child has said what they think, or skipped it
  const more = d.querySelector(".ideamore"),
    H = ideaOf(u.id);
  if (more) more.hidden = loopOn(u) && !H.first && !H.skip;
  initPads();
}
// the same, when the card has changed so much that the page would jump: the card's start comes back into view
function loopShow() {
  loopFill();
  document.querySelector("#fxDlg .fxpart:has(.fxloop)")?.scrollIntoView({ block: "start" });
}
function ideaShown(u, w) {
  const x = ideaOf(u.id)[w],
    pics = [x.pad && padSrc(ideaPad(u.id, w)), x.pic && "/_blob/" + x.pic].filter(Boolean);
  return `<div class="ideaone"><span class="fxmeta">${w === "first" ? "First" : "Now"} · ${esc(fmt(x.d))}</span>${x.t ? `<p>${esc(x.t)}</p>` : ""}${pics.map((p) => `<img src="${esc(p)}" alt="What they drew">`).join("")}</div>`;
}
function ideaHtml(u, w) {
  const H = ideaOf(u.id),
    draft = (ui.idea || {})[u.id + w];
  if (!draft?.open && (H[w] || (w === "first" && H.skip))) return w === "first" ? ideaKept(u) : ideaBoth(u);
  const words = draft?.t ?? H[w]?.t ?? "";
  return `${
    w === "first"
      ? `<p><b>What do you think?</b> There's no right or wrong yet. We'll ask you this again when you finish learning, so you can see how your idea grew.</p>`
      : `<p>${H.first ? `You answered this on ${esc(fmt(H.first.d))}. Answer it afresh, and then we'll show you what you said.` : "What do you think now?"}</p>`
  }
    <textarea class="inp" rows="3" data-idea="${w}" aria-label="Your idea" placeholder="Type your idea here">${esc(words)}</textarea>
    <div class="fxrow">${TUT_RECOGNISE ? `<button class="btn soft sm" data-fx="dictate" aria-pressed="false">🎤 Say it</button>` : ""}<button class="btn soft sm" data-fx="ideadraw" data-w="${w}">✏️ Draw it</button>${ASSETS ? `<label class="btn soft sm pointer">📷 Photo<input type="file" accept="image/*" data-ideapic="${w}" hidden></label>` : ""}</div>
    ${draft?.draw || H[w]?.pad ? `<canvas class="pad" data-pad="${esc(ideaPad(u.id, w))}"></canvas><button class="link sm" data-fx="ideaclear" data-w="${w}">Clear the drawing</button>` : ""}
    ${draft?.pic || H[w]?.pic ? `<p class="fxsm">📷 Your photo is added.</p>` : ""}
    <div class="fxrow"><button class="btn" data-fx="ideasave" data-w="${w}">Save my idea</button><button class="link" data-fx="ideaskip" data-w="${w}">Skip</button></div>`;
}
// the opening card once it is answered or skipped
function ideaKept(u) {
  const H = ideaOf(u.id);
  if (!H.first) return `<button class="link sm" data-fx="ideaedit" data-w="first">Say what you think</button>`;
  return `${ideaShown(u, "first")}${H.last ? "" : `<p class="fxsm">Kept for later. <button class="link sm" data-fx="ideaedit" data-w="first">Change it</button></p>`}`;
}
// how the child's last answer compares with what the unit found out: by their own reading, or IAm's when he is asked
const IDEACHECK = { same: "Mine says the same", other: "Mine is different", unsure: "I'm not sure" };
function ideaFound(u) {
  const H = ideaOf(u.id);
  return `<div class="ideafound"><b>What we found out</b><p>${esc(u.intro.answer)}</p></div>
    ${
      H.iam
        ? `<div class="teachiam">${iamFace("mini")}<p>${esc(H.iam)}</p></div>`
        : `<p><b>Is that what you said?</b></p><div class="fxrow">${Object.entries(IDEACHECK)
            .map(
              ([k, v]) =>
                `<button class="chip" data-fx="ideacheck" data-v="${k}" aria-pressed="${H.check === k}">${v}</button>`,
            )
            .join("")}</div>${
            H.last.t && fxTutorOn()
              ? `<button class="btn soft sm" data-fx="ideaiam"${ui.ideaBusy ? " disabled" : ""}>${ui.ideaBusy ? "IAm is reading…" : "Ask IAm to check"}</button><p class="fxsm">Your words go to Claude, an AI made by Anthropic, without your name. Uses AI Tutor credits.</p>`
              : ""
          }`
    }
    ${H.check && H.check !== "same" ? `<p>Ideas take time to grow. We'll come back to this one together in the refresher.</p><button class="link sm" data-fx="idealook">Look at the core ideas</button>` : ""}`;
}
// "same" takes back a tap made by mistake, but not what was mixed up when the child taught the unit
function ideaChecked(u, v) {
  const k = "unit|" + u.id;
  fxSt().idea[u.id].check = v;
  if (v !== "same") rfMix(k, true);
  else if (!taughtOf(u.id).some(taughtMixed)) rfMix(k, false);
  save();
}
// the two answers side by side, what the unit found out, and what the child makes of it
function ideaBoth(u) {
  const H = ideaOf(u.id);
  return `<div class="ideatwo">${H.first ? ideaShown(u, "first") : ""}${ideaShown(u, "last")}</div>${ideaFound(u)}
    ${
      H.first
        ? `<p><b>What happened to your idea?</b></p><div class="fxrow">${Object.entries(IDEAFEEL)
            .map(
              ([k, v]) =>
                `<button class="chip" data-fx="ideafeel" data-v="${k}" aria-pressed="${H.feel === k}">${v}</button>`,
            )
            .join(
              "",
            )}</div>${H.feel ? `<label class="fxnote"><b>What made you think so?</b><textarea rows="2" data-idea="why" placeholder="One line is enough">${esc(H.why || "")}</textarea></label>` : ""}`
        : `<p class="fxsm">You skipped this at the start, so there is no first idea to put beside it.</p>`
    }`;
}
// what is being typed is kept as it is typed, so leaving the card does not lose it
function ideaType(e) {
  const w = e.target.dataset?.idea;
  if (!w || !FXU) return;
  if (w === "why") {
    fxSt().idea[FXU.id].why = e.target.value;
    return save();
  }
  ideaDraft(w).t = e.target.value;
}
function ideaDraft(w) {
  ui.idea = ui.idea || {};
  return (ui.idea[FXU.id + w] = ui.idea[FXU.id + w] || { open: true });
}
// one answer joins the record; said to IAm or given on the card, it is kept in the same place
function ideaKeep(u, w, x) {
  fxSt().idea[u.id] = { ...ideaOf(u.id), q: u.intro.again, [w]: { d: today, ...x } };
  if (w === "last") loopDone(u, "again");
  save();
}
// "The same question again" and "You're the teacher" are done when the child has done them, however short a time it took
function loopDone(u, part) {
  const D = (fxSt().done[u.id] = fxSt().done[u.id] || {});
  D["man:" + part] = 1;
  fxStamp(u.id);
  // its Done button, at the foot of the card, says so
  const row = document.querySelector(`#fxDlg .fxc .fxrow:has(> [data-fx="did"][data-id="${part}"])`);
  if (row) row.outerHTML = fxDoneRow(u, { id: part });
}
async function ideaPhoto(e) {
  const w = e.target.dataset?.ideapic,
    f = e.target.files?.[0];
  if (!w || !f) return;
  const u = FXU;
  toast("Saving photo…");
  try {
    ideaDraft(w).pic = (await workAdd(f, { k: "unit|" + u.id, kind: "photo", title: u.intro.again })).id;
    loopFill();
  } catch (err) {
    toast("Couldn't save the photo. Try again.");
  }
}
/* Voice typing: the words the phone hears go into a box, after what is there. It listens through pauses, and stops only when
   the button is tapped again. */
let DICT = null;
function dictateStop() {
  const D = DICT;
  DICT = null;
  D?.b.setAttribute("aria-pressed", false);
  try {
    D?.r.stop();
  } catch (e) {}
}
function dictate(ta, b) {
  const again = DICT?.b === b;
  dictateStop();
  if (again) return;
  iamHush();
  const D = (DICT = { b, base: ta.value.trim() });
  b.setAttribute("aria-pressed", true);
  const listen = () => {
    const r = (D.r = new TUT_RECOGNISE());
    r.lang = "en-IN";
    r.interimResults = true;
    r.onresult = (e) => {
      ta.value = [
        D.base,
        [...e.results]
          .map((x) => x[0].transcript)
          .join(" ")
          .trim(),
      ]
        .filter(Boolean)
        .join(" ");
      ta.dispatchEvent(new Event("input", { bubbles: true }));
    };
    r.onerror = (e) => {
      if (["no-speech", "aborted"].includes(e.error)) return;
      toast("The microphone couldn't listen. Allow it in your browser's settings, or type instead.", 5000);
      if (DICT === D) dictateStop();
    };
    r.onend = () => {
      if (DICT !== D) return;
      if (!ta.isConnected) return dictateStop();
      D.base = ta.value.trim();
      setTimeout(() => DICT === D && listen(), 250);
    };
    try {
      r.start();
    } catch (e) {
      dictateStop();
    }
  };
  listen();
}
Object.assign(FXACT, {
  dictate(b) {
    dictate(b.closest(".fxloop").querySelector("textarea"), b);
  },
  ideadraw(b) {
    ideaDraft(b.dataset.w).draw = true;
    dictateStop();
    loopFill();
  },
  ideaclear(b, { u }) {
    padClear(ideaPad(u.id, b.dataset.w));
    save();
    loopFill();
  },
  ideasave(b, { u }) {
    const w = b.dataset.w,
      D = ideaDraft(w),
      old = ideaOf(u.id)[w] || {},
      t = (D.t ?? old.t ?? "").trim(),
      pad = !!padSrc(ideaPad(u.id, w)),
      pic = D.pic || old.pic || "";
    if (!t && !pad && !pic) return toast("Say, type or draw what you think first.");
    dictateStop();
    delete ui.idea[u.id + w];
    ideaKeep(u, w, { t, pad, pic });
    smallWin();
    loopShow();
  },
  ideaskip(b, { u }) {
    const w = b.dataset.w;
    dictateStop();
    if (ui.idea) delete ui.idea[u.id + w];
    if (w === "first") fxSt().idea[u.id] = { ...ideaOf(u.id), skip: today };
    else if (!ideaOf(u.id).last) {
      loopDone(u, "again");
      save();
      return document.querySelector("#fxDlg .fxnext .btn")?.click();
    }
    save();
    loopFill();
  },
  ideaedit(b) {
    ideaDraft(b.dataset.w);
    loopFill();
  },
  ideacheck(b, { u }) {
    ideaChecked(u, b.dataset.v);
    b.dataset.v === "same" ? smallWin() : sfx("tap");
    loopFill();
  },
  idealook(b, { u }) {
    fxOpen(u.id, false, "", "", "explanations");
  },
  async ideaiam(b, { u }) {
    const H = ideaOf(u.id);
    ui.ideaBusy = true;
    loopFill();
    try {
      const r = await iamReads(u, H.last.t);
      if (!r?.say) throw new Error("empty");
      fxSt().idea[u.id].iam = String(r.say).slice(0, 700);
      ideaChecked(u, IDEACHECK[r.now] ? r.now : "unsure");
    } catch (e) {
      toast(aiError(e), 5000);
    }
    ui.ideaBusy = false;
    loopFill();
  },
  ideafeel(b, { u }) {
    fxSt().idea[u.id].feel = b.dataset.v;
    save();
    sfx("tap");
    loopFill();
  },
});
