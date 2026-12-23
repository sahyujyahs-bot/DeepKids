/* IAm, the DeepKids Guru: a lion-man with four arms, sitting on a stone step with a book. Tap him to talk (fxChat).
   States are classes on any parent: .iamthink (waiting for an answer: his eyes close), .iamtalk (answering: he speaks).
   The small sizes (big, mini) show his face in a round frame. The one on screen (no size) also has poses, data-pose:
   he reads, turns a page (the reach frame) and shifts on his own (iamIdle), and looks up at the family (iamLook). Between two poses
   he passes through a middle frame (glance, lift), so he moves rather than jumps. */
const IAM_POSES = ["read", "shift", "glance", "reach", "lift"];
function iamFace(cls = "") {
  const poses = cls
    ? ""
    : IAM_POSES.map((p) => `<img class="iampose" data-p="${p}" src="media/ui/iam-${p}.webp" alt="">`).join("");
  return `<span class="iam ${cls}"${cls ? "" : ' data-pose="read"'} aria-hidden="true"><span class="iamframe"><span class="iamfig"><img class="iambody" src="media/ui/iam.webp" alt="">${poses}<img class="iamblink" src="media/ui/iam-blink.webp" alt=""><img class="iammouth" src="media/ui/iam-talk.webp" alt=""></span></span></span>`;
}
// what he does on his own, and for how long (ms); the short ones are the middle frames
const IAM_IDLE = [
  ["read", 6000],
  ["reach", 1300],
  ["read", 7000],
  ["lift", 260],
  ["shift", 8000],
  ["lift", 260],
  ["read", 5000],
  ["reach", 1300],
];
let iamStep = 0,
  iamTimer = 0;
function iamPose(p) {
  const f = document.querySelector("#fxFab .iam:not(.mini)");
  if (f) f.dataset.pose = p;
}
function iamIdle() {
  const [p, ms] = IAM_IDLE[iamStep++ % IAM_IDLE.length];
  iamPose(p);
  iamTimer = setTimeout(iamIdle, ms);
}
// when he is tapped, or the app tells the family something, he looks up for a while, then goes back to his book
function iamLook(ms = 6000) {
  clearTimeout(iamTimer);
  iamPose("glance");
  iamTimer = setTimeout(() => {
    iamPose("look");
    iamTimer = setTimeout(() => {
      iamPose("glance");
      iamStep = 0; // back to his book from the start of the routine
      iamTimer = setTimeout(iamIdle, 220);
    }, ms);
  }, 200);
}
// after an answer arrives, he speaks for about as long as it would take to say it
// the header of every IAm panel (lesson or chat) is the same: his face, the credits left, voice on or off, and under it the chapter
function iamCredits(el, left, from) {
  el.innerHTML = `<b>${left} credits left</b><span>${Math.max(0, from - left)} used now</span>`;
}
// the voice button is the same in both, and one setting (S.tutorMute) turns IAm's voice off everywhere
function iamMuteDraw(b) {
  b.setAttribute("aria-pressed", !!S.tutorMute);
  b.textContent = S.tutorMute ? "🔇" : "🔊";
  b.setAttribute("aria-label", S.tutorMute ? "Turn IAm's voice on" : "Turn IAm's voice off");
}
function iamChapter(d, title) {
  const p = d.querySelector(".iamchap");
  p.hidden = !title;
  p.textContent = title || "";
}
function iamSay(el, text) {
  el.classList.remove("iamthink");
  el.classList.add("iamtalk");
  clearTimeout(el._iamT);
  el._iamT = setTimeout(() => el.classList.remove("iamtalk"), Math.min(7000, 1200 + text.length * 25));
}
// the family can drag him anywhere on the screen; where he sits is kept (as a share of the screen) in S.iamAt
// beside a lesson on a laptop he has a place of his own, at the foot of his column
const iamBeside = () =>
  fxHasSide() && !!document.querySelector("#fxDlg[open] .fxside") && !document.getElementById("fxTutor")?.open;
function iamPlace(b) {
  const p = S.iamAt;
  b.classList.toggle("beside", iamBeside());
  if (iamBeside()) return b.removeAttribute("style");
  if (!p) return;
  b.style.left = Math.min(Math.max(0, p.x * innerWidth), innerWidth - b.offsetWidth) + "px";
  b.style.top = Math.min(Math.max(0, p.y * innerHeight), innerHeight - b.offsetHeight) + "px";
  b.style.right = b.style.bottom = "auto";
}
function iamDrag(b) {
  let st = null;
  b.addEventListener("pointerdown", (e) => {
    if (iamBeside()) return;
    const r = b.getBoundingClientRect();
    st = { x: e.clientX, y: e.clientY, dx: e.clientX - r.left, dy: e.clientY - r.top, moved: false };
    b.setPointerCapture(e.pointerId);
  });
  b.addEventListener("pointermove", (e) => {
    if (!st || (!st.moved && Math.hypot(e.clientX - st.x, e.clientY - st.y) < 8)) return;
    if (!st.moved) {
      st.moved = true;
      b.classList.remove("land");
      b.classList.add("lift");
      iamLook();
    }
    // he leans the way he is being carried; the last movement is kept so he can glide on when let go
    st.vx = e.clientX - (st.lx ?? e.clientX);
    st.vy = e.clientY - (st.ly ?? e.clientY);
    st.lx = e.clientX;
    st.ly = e.clientY;
    b.style.setProperty("--tilt", Math.max(-14, Math.min(14, st.vx * 1.5)) + "deg");
    S.iamAt = { x: (e.clientX - st.dx) / innerWidth, y: (e.clientY - st.dy) / innerHeight };
    iamPlace(b);
  });
  b.addEventListener("pointerup", () => {
    // a drag is not a tap: the click that follows it does not open the chat
    if (st?.moved) {
      b.dataset.dragged = 1;
      iamGlide(b, st.vx || 0, st.vy || 0);
    }
    st = null;
  });
}
// follow-through: he slides on, slowing down, bounces softly off the screen's edge, then lands
function iamGlide(b, vx, vy) {
  const cap = (v) => Math.max(-18, Math.min(18, v));
  vx = cap(vx);
  vy = cap(vy);
  const step = () => {
    const r = b.getBoundingClientRect();
    let x = r.left + vx,
      y = r.top + vy;
    if (x < 0 || x > innerWidth - r.width) vx = -vx * 0.4;
    if (y < 0 || y > innerHeight - r.height) vy = -vy * 0.4;
    x = Math.min(Math.max(0, x), innerWidth - r.width);
    y = Math.min(Math.max(0, y), innerHeight - r.height);
    S.iamAt = { x: x / innerWidth, y: y / innerHeight };
    iamPlace(b);
    vx *= 0.8;
    vy *= 0.8;
    if (Math.hypot(vx, vy) > 0.6) return requestAnimationFrame(step);
    b.classList.remove("lift");
    b.classList.add("land");
    setTimeout(() => b.classList.remove("land"), 700);
    save();
  };
  requestAnimationFrame(step);
}
function iamReplace() {
  const b = document.getElementById("fxFab");
  if (b) iamPlace(b);
}
// where the family is when they tap IAm: the screen or open panel, the words in the middle of the screen,
// and a few questions that suit that place
const IAM_ASKS = {
  unit: ["Explain this simply", "Give me a real-life example", "Ask me a question about it"],
  sheet: ["Explain this simply", "Give me an idea to try"],
  today: ["What should we start with today?", "Make today's lesson more fun"],
  week: ["Help me plan this week", "We have a trip coming. What changes?"],
  journey: ["How is my child doing?", "What should we go over again?"],
  library: ["What should we learn next?", "Find something about space"],
};
function iamWhere() {
  const top = [...document.querySelectorAll("dialog[open]")].filter((d) => d.id !== "fxChat").pop(),
    mid = document.elementFromPoint(innerWidth / 2, innerHeight / 2);
  let el = mid;
  while (el && el !== top && el !== document.body && (el.innerText || "").trim().length < 80) el = el.parentElement;
  const about = (el && el !== document.body ? el.innerText : "").trim().slice(0, 1500);
  if (top?.id === "fxDlg" && FXU) return { kind: "unit", where: `the unit “${FXU.title}”`, about };
  if (top) {
    const h = top.querySelector("h1,h2,h3,b")?.innerText?.trim();
    return { kind: "sheet", where: h ? `“${h.slice(0, 60)}”` : "this page", about };
  }
  const name = NAV.find(([k]) => k === tab)?.[1] || "the app";
  return { kind: IAM_ASKS[tab] ? tab : "today", where: `the ${name} screen`, about };
}
// one IAm on screen: he moves into whichever panel is open on top, so he is always there to tap
function iamFollow() {
  const b = document.getElementById("fxFab");
  if (!b) return;
  const top = [...document.querySelectorAll("dialog[open]")].filter((d) => d.id !== "fxChat").pop() || document.body;
  if (b.parentElement !== top) top.appendChild(b);
  iamPlace(b);
}
// what the family asked IAm is kept for them under their account: they can read it here and delete it all
function iamLogCard() {
  const L = ui.iamlog;
  return `<p class="sm">Every question you ask IAm, and his answer, is kept privately under your account. DeepKids uses totals, such as which topics many families ask about, to decide what to write next. You can read it here and delete it any time.</p>
  <button class="btn sm line" data-act="iamlog">${L ? "Refresh" : "Show what I asked"}</button>${
    L
      ? L.length
        ? `<div class="col">${L.map((r) => `<section class="card"><p class="xs muted">${new Date(r.created_at).toLocaleDateString()}${r.place ? " · " + esc(r.place) : ""}</p><b class="sm">${esc(r.question)}</b><p class="sm">${esc(r.answer || "")}</p></section>`).join("")}</div><button class="btn sm soft" data-act="iamclear">${ui.iamSure ? "Yes, delete it all" : "Delete all of it"}</button>`
        : `<p class="sm muted">Nothing yet.</p>`
      : ""
  }`;
}
Object.assign(ACT, {
  async iamlog() {
    const C = await window.claude?.use?.("chats");
    if (!C) return toast("Sign in with Google to keep and read what you ask IAm");
    try {
      ui.iamlog = await C.list();
    } catch (e) {
      return toast("Couldn't read it just now. Please try again in a moment");
    }
    ui.iamSure = false;
    ui.sopen = "iam";
    renderSheet();
  },
  async iamclear() {
    if (!ui.iamSure) {
      ui.iamSure = true;
      ui.sopen = "iam";
      return renderSheet();
    }
    try {
      await (await window.claude.use("chats")).clear();
    } catch (e) {
      return toast("Couldn't delete it just now. Please try again in a moment");
    }
    ui.iamlog = [];
    S.iamchat = [];
    save();
    ui.iamSure = false;
    toast("Deleted");
    renderSheet();
  },
});
