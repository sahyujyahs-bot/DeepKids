/* Walkthrough mode: while it is on, each screen points out its parts one by one the first time a parent sees it.
   The ? in the top bar replays the current screen; Settings turns the mode on or off. */
const GUIDE = {
  today: [
    [".thero", "Your day at a glance", "The date, how much is done today, and the read-aloud button."],
    [
      ".findbar",
      "Follow the plan, or follow your heart",
      "Below is the day DeepKids planned. Or type any topic here, like volcanoes or fractions. Choose Do it now, Tomorrow or Add to queue. If we don't have the lesson yet, we write it for you.",
    ],
    [".calhead", "Today's plan", "Everything planned for today, in time order. Use ‹ and › to look at other days."],
    [
      ".tr.focus",
      "What to do now",
      "The glowing item is what comes next, by the time of day. Tap its button to start. When you finish, tap the tick and the glow moves on.",
    ],
    [
      ".daydrag .tr:has(.dh)",
      "Change the order",
      "Want maths before science today? Hold the ⠿ dots, drag the lesson up or down and let go. The lessons swap times.",
      "drag",
    ],
    [".fxtoday", "This week", "Minutes learned this week, and the units your child is working on."],
    [".morebtn", "For spare moments", "Jokes, games, experiments and reading, whenever you have a few minutes."],
    [
      "#nav",
      "Four places",
      "Today is the day. Plan is the week and what comes next. Progress shows how it's going. Library has every lesson and book.",
    ],
    [
      "#guideBtn",
      "Need help again?",
      "Tap ? any time to see the tips for the screen you're on. Turn the walkthrough off in App settings (the ⚙️ at the top).",
    ],
  ],
  "week:days": [
    [
      ".segmain",
      "Plan has seven tabs",
      "Calendar, Lessons, Shopping and Settings. Calendar also holds the Planner; Lessons holds Up next, To finish and the Refresher.",
    ],
    [".card.dump", "Plan your days", "Type your classes, trips, holidays or worries. DeepKids plans around them."],
    [".fxfold", "To-dos and other plans", "Things to get ready for coming lessons, and your own to-dos."],
  ],
  "week:cal": [
    ['[data-act="pv"]', "See any stretch of time", "Switch between a day, a week, a month or the whole year."],
  ],
  "week:next": [
    [
      ".fxfold",
      "Are we on track?",
      "Whether this year's topics fit before the year ends, and this week's shopping for experiments and projects.",
    ],
    [
      ".qtypes",
      "What comes next",
      "The order of lessons, projects and experiments in each subject. Drag to change it.",
    ],
  ],
  "week:finish": [
    [
      "#finTry",
      "Two lists",
      "Keep going: started but not finished, including a quiz left half-way. Still to try: parts of finished lessons not started yet.",
    ],
  ],
  "week:family": [
    [
      "#paceSec",
      "Times, subjects and pace",
      "When lessons start, which subjects you do, your child's level, and how fast each subject goes.",
    ],
  ],
  journey: [
    [
      ".segmain",
      "Progress",
      "How each subject is going, time spent, finished work with photos, and reports for a school.",
    ],
    [
      ".skyt",
      "Each subject",
      "One star for each unit or chapter this year. A star lights up when it is done. Tap a subject to see them all.",
    ],
  ],
  library: [
    [
      '[data-act="lt"]',
      "The Library",
      "Browse the syllabus, free resources, what you have at home, what's worth buying, and what to read and watch.",
    ],
    [
      ".card.fxnew",
      "Full DeepKids lessons",
      "Each unit is a whole lesson to scroll through: story, activities, games, worksheets and a quiz.",
    ],
  ],
};
// the screen the parent is on, as a key of GUIDE
function guideScreen() {
  if (!S.setup || ob || sheet.open || document.getElementById("fxDlg")?.open) return "";
  if (tab === "week") return "week:" + seg("week");
  return tab;
}
function guideSteps(key) {
  return (GUIDE[key] || []).filter(([sel]) => document.querySelector(sel));
}
// called after every render: shows the tips for a screen the parent hasn't seen yet
function guideCheck() {
  const key = guideScreen();
  if (!key || !(S.guide?.on ?? true) || S.guide?.seen?.[key] || ui.guide) return;
  if (guideSteps(key).length) setTimeout(() => guideStart(key, false), 300);
}
// manual: the parent tapped ?, so show the tips even if the walkthrough is off or this screen was seen
function guideStart(key = guideScreen(), manual = true) {
  if (!key || guideScreen() !== key || !guideSteps(key).length || ui.guide) return;
  if (!manual && (S.guide?.on === false || S.guide?.seen?.[key])) return;
  ui.guide = { key, i: 0 };
  guideShow();
}
let GUIDERO = null;
function guideShow() {
  const g = ui.guide,
    L = guideSteps(g.key),
    st = L[g.i];
  let box = document.getElementById("guide");
  if (!st) return guideEnd();
  iamLook();
  if (!box) {
    box = document.createElement("div");
    box.id = "guide";
    box.addEventListener("click", guideClick);
    document.body.appendChild(box);
  }
  const t = document.querySelector(st[0]);
  box.innerHTML = `<div class="ghole"></div><div class="gbub" role="dialog" aria-label="${esc(st[1])}">
    <span class="eyebrow">${g.i + 1} of ${L.length}</span><b>${esc(st[1])}</b><p>${esc(st[2])}</p>
    <div class="gbtns"><button class="link sm" data-g="off">Turn off walkthrough</button><span class="row">${g.i ? `<button class="btn soft sm" data-g="back">Back</button>` : ""}<button class="btn sm" data-g="next">${g.i === L.length - 1 ? "Got it" : "Next"}</button></span></div></div>`;
  guidePlace(t);
  // pictures and cards that settle after the screen is drawn move things: keep the highlight on its part
  if (!GUIDERO) {
    GUIDERO = new ResizeObserver(() => ui.guide && guideResize());
    GUIDERO.observe(document.body);
  }
  // a finger shows the move: it presses the dots, drags down and lets go, again and again
  if (st[3] === "drag")
    requestAnimationFrame(() => {
      const r = (t.querySelector(".dh") || t).getBoundingClientRect(),
        f = document.createElement("span");
      f.className = "gfinger";
      f.textContent = "👆";
      f.style.left = r.left + r.width / 2 - 14 + "px";
      f.style.top = r.top + r.height / 2 - 6 + "px";
      box.appendChild(f);
    });
}
// put the highlight on the part, and the box wherever it fits whole: below the part, above it, or over it
function guidePlace(t) {
  const box = document.getElementById("guide"),
    bub = box?.querySelector(".gbub"),
    hole = box?.querySelector(".ghole");
  if (!bub || !t?.isConnected) return;
  const vh = window.visualViewport?.height || innerHeight,
    h = bub.offsetHeight,
    gap = 12,
    pad = 6;
  // a part taller than the room left by the box goes to the top of the screen; otherwise it sits in the middle
  t.scrollIntoView({ block: t.offsetHeight > vh - h - gap * 3 ? "start" : "center" });
  requestAnimationFrame(() => {
    const r = t.getBoundingClientRect(),
      top = Math.max(gap, r.top - pad),
      bottom = Math.min(vh - gap, r.bottom + pad);
    Object.assign(hole.style, {
      left: r.left - pad + "px",
      top: top + "px",
      width: r.width + pad * 2 + "px",
      height: Math.max(0, bottom - top) + "px",
    });
    const y = vh - bottom - gap >= h ? bottom + gap : top - gap >= h ? top - gap - h : vh - h - gap;
    bub.style.top = Math.max(gap, y) + "px";
  });
}
function guideResize() {
  const st = ui.guide && guideSteps(ui.guide.key)[ui.guide.i];
  if (st) guidePlace(document.querySelector(st[0]));
}
function guideClick(e) {
  const a = e.target.closest("[data-g]")?.dataset.g;
  if (!a) return;
  sfx("tap");
  if (a === "next") ui.guide.i++;
  if (a === "back") ui.guide.i--;
  if (a === "off") {
    S.guide = { ...(S.guide || {}), on: false };
    commit();
    toast("Walkthrough off. Turn it on again in App settings, or tap ? for this screen.");
    return guideEnd();
  }
  guideShow();
}
function guideEnd() {
  GUIDERO?.disconnect();
  GUIDERO = null;
  const key = ui.guide?.key;
  document.getElementById("guide")?.remove();
  ui.guide = null;
  if (key) {
    S.guide = { on: S.guide?.on ?? true, seen: { ...(S.guide?.seen || {}), [key]: 1 } };
    save();
  }
}
function onGuideBtn() {
  sfx("tap");
  if (!guideScreen() || !guideSteps(guideScreen()).length) return toast("No tips for this screen yet.");
  guideStart();
}
function guideToggle(on) {
  S.guide = { on, seen: on ? {} : S.guide?.seen || {} };
  commit();
  toast(on ? "Walkthrough on: each screen shows its tips again." : "Walkthrough off.");
}
