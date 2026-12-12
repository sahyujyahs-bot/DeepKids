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
    [
      ".uwbar",
      "Start from what they love",
      "Today is built from your child's interests. Tap here to see them and add more.",
    ],
    [
      ".uw-unit",
      "Today's picks",
      "A unit for each of two interests. Below are a paper to read, a project and something new.",
    ],
    [".morebtn", "For spare moments", "Jokes, games, experiments and reading, whenever you have a few minutes."],
    [
      "#nav",
      "Five places",
      "Today is the day. Plan is the calendar and what comes next. Progress shows how it's going. Library has every lesson and book. Streams has things to make by hand.",
    ],
    [
      "#guideBtn",
      "Need help again?",
      "Tap ? any time to see the tips for the screen you're on. Turn the walkthrough off in Profile → App settings (your picture at the top). The bell next to it holds your reminders.",
    ],
  ],
  "week:cal": [
    ['[data-act="pv"]', "See any stretch of time", "Switch between a week, a month or the whole year."],
    [".weeklist", "Calendar", "What is planned for each day. Tap a day to open it."],
  ],
  "week:days": [
    [".plangrid", "Add to your plan", "Type your classes, trips, holidays or worries. DeepKids plans around them."],
    [
      ".fxfold",
      "To-dos, and getting ready for lessons",
      "Things to get ready for coming lessons, and your own to-dos.",
    ],
  ],
  "week:next": [
    [".qtypes", "What comes next", "Lessons, projects, experiments and activities, each in the order they will come."],
    [".qlist", "Change the order", "Drag a lesson up or down to do it sooner or later."],
  ],
  "week:finish": [
    [
      ".qtypes",
      "Started, not finished",
      "Anything your child began and left half-way, a quiz too, waits here until it is done.",
    ],
  ],
  "week:refresh": [
    [
      ".pagetop + .sec",
      "The refresher",
      "A few questions each day from units finished earlier, so they stay remembered. The same quiz shows on Today.",
    ],
  ],
  "week:shop": [
    [
      ".pagetop + .sec",
      "Shop once",
      "Everything coming lessons need. Choose tomorrow, this week, this month or the year, then copy the list.",
    ],
  ],
  "week:family": [
    [
      "#paceSec",
      "Times, subjects and pace",
      "When lessons start, which subjects you do, your child's level, and how fast each subject goes.",
    ],
  ],
  "journey:overview": [
    [
      ".progrid",
      "Each subject",
      "How far each subject has come this year, and how that compares with school. Tap a subject to see every topic.",
    ],
  ],
  "journey:time": [[".tiles", "Time spent learning", "Minutes and study days, by day, week or month."]],
  "journey:life": [
    [
      ".pagetop + .sec",
      "Learning from life",
      "Write down something your child did, made or asked. Cooking, a trip, a big question: it all counts.",
    ],
    ["label.drop", "Photos and files", "Keep pictures, videos and files of what your child made."],
  ],
  "journey:school": [
    [
      ".pagetop + .sec .row",
      "A record for a school",
      "A transcript of everything covered at home, to download or print.",
    ],
    [".exsec", "Entrance test", "Make a practice paper for the school your child is going to."],
  ],
  "library:topics": [
    [".pagetop + .sec .card", "Search", "Search any topic, or browse every chapter below."],
    [
      ".card.fxnew",
      "Full DeepKids lessons",
      "Each unit is a whole lesson to scroll through: story, activities, games, worksheets and a quiz.",
    ],
  ],
  "library:shelf": [
    [
      ".bkgrid",
      "Book recommendations",
      "Tap Want to read to keep a book for later, and Mark as read when you finish. You can unmark any time.",
    ],
  ],
  "library:games": [
    [
      ".pzgrid",
      "Play right here",
      "Puzzles made from your child's units. Below are quick games that need only paper, and games to print.",
    ],
  ],
  "library:research": [
    [
      ".rsgrid",
      "Real research, made easy",
      "What scientists found out, as cards a parent and child can read together.",
    ],
  ],
  "library:have": [
    [
      ".pagetop + .sec .card",
      "What you have at home",
      "Add the books, games and kits you own. Each shows up on the day of the lesson it fits.",
    ],
  ],
  "library:mine": [
    [
      ".card.r-you",
      "Your own notes",
      "Add a PDF or photos of pages. DeepKids reads them and puts each part with the matching lesson.",
    ],
  ],
  stream: [[".strmlist", "Things to make by hand", "Origami, kolam, secret codes and more. Tap one to open it."]],
};
// Tips about a whole page (its tabs): shown with the first of its screens a parent sees, and whenever they tap ?
const GUIDEPAGE = {
  week: [
    [".segmain", "Plan has four tabs", "Calendar, Lessons, Shopping and Settings."],
    [
      ".pagetop > .seg:not(.segmain)",
      "The small switch",
      "Some tabs hold more than one page. Calendar also has the Planner; Lessons has Up next, To finish and the Refresher.",
    ],
  ],
  journey: [
    [
      ".segmain",
      "Progress has four tabs",
      "Overview is each subject. Time is the hours and everything finished. Skills and photos is skills, photos and files. School is the report for a school.",
    ],
  ],
  library: [
    [
      ".segmain",
      "The Library has four tabs",
      "Knowledge Base (lessons, games, research papers, lenses and what you have hearted), HomeShelf (what you have at home, and your notes), Curated and Book Recommendations.",
    ],
    [".tabmenu", "See them all", "Tap the arrow for a list of all four tabs and what each holds."],
    [".pagetop > .seg:not(.segmain)", "The small switch", "A tab with more than one page has a switch like this one."],
  ],
};
// the screen the parent is on, as a key of GUIDE
function guideScreen() {
  if (!S.setup || ob || sheet.open || document.getElementById("fxDlg")?.open) return "";
  if (tab === "week" || tab === "journey") return tab + ":" + seg(tab);
  if (tab === "library") return "library:" + (ui.lt || "topics");
  if (tab === "stream") return ui.strm || ui.strmOpen ? "" : "stream";
  return tab;
}
const guidePage = (key) => key.split(":")[0];
// the page's own tips come first when it is new to the parent (or they asked with ?); only parts on screen count
function guideSteps(key, page = ui.guide ? ui.guide.page : !S.guide?.seen?.[guidePage(key)]) {
  return [...((page && GUIDEPAGE[guidePage(key)]) || []), ...(GUIDE[key] || [])].filter(
    ([sel]) => document.querySelector(sel)?.getClientRects().length,
  );
}
// called after every render: shows the tips for a screen the parent hasn't seen yet
// the walkthrough opens by itself only in a family's first three visits; the help button always opens it
function visitNo() {
  try {
    if (!sessionStorage.getItem("dk-visit")) {
      sessionStorage.setItem("dk-visit", "1");
      S.visits = (S.visits || 0) + 1;
      save();
    } else if (!S.visits) {
      S.visits = 1; // this visit began before the family's data was loaded
      save();
    }
  } catch (x) {}
  return S.visits || 1;
}
function guideCheck() {
  if (visitNo() > 3) return;
  const key = guideScreen();
  if (!key || !(S.guide?.on ?? true) || S.guide?.seen?.[key] || ui.guide) return;
  if (guideSteps(key).length) setTimeout(() => guideStart(key, false), 300);
}
// manual: the parent tapped ?, so show the tips even if the walkthrough is off or this screen was seen
function guideStart(key = guideScreen(), manual = true) {
  const page = manual || !S.guide?.seen?.[guidePage(key)];
  if (!key || guideScreen() !== key || !guideSteps(key, page).length || ui.guide) return;
  if (!manual && (S.guide?.on === false || S.guide?.seen?.[key])) return;
  ui.guide = { key, i: 0, page };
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
    S.guide = { on: S.guide?.on ?? true, seen: { ...(S.guide?.seen || {}), [key]: 1, [guidePage(key)]: 1 } };
    save();
  }
}
function onGuideBtn() {
  sfx("tap");
  if (!guideScreen() || !guideSteps(guideScreen(), true).length) return toast("No tips for this screen yet.");
  guideStart();
}
function guideToggle(on) {
  S.guide = { on, seen: on ? {} : S.guide?.seen || {} };
  commit();
  toast(on ? "Walkthrough on: each screen shows its tips again." : "Walkthrough off.");
}
