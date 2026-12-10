/* Screens and sheets: render, tabs, back, breadcrumbs */
/* keep sideways (and inner) scroll positions when the screen redraws, e.g. jokes in a row */
function scrollSnap(root) {
  if (!root) return null;
  const L = [...root.querySelectorAll("div,section,ul,ol,nav")],
    out = [];
  L.forEach((e) => {
    if (e.scrollLeft > 0 || e.scrollTop > 0) {
      const cls = e.className || "",
        i = L.filter((z) => (z.className || "") === cls).indexOf(e);
      out.push({ cls, i, x: e.scrollLeft, y: e.scrollTop });
    }
  });
  return out;
}
function scrollBack(root, snap) {
  if (!root || !snap?.length) return;
  const L = [...root.querySelectorAll("div,section,ul,ol,nav")];
  snap.forEach((s) => {
    const e = L.filter((z) => (z.className || "") === s.cls)[s.i];
    if (e) {
      if (s.x) e.scrollLeft = s.x;
      if (s.y) e.scrollTop = s.y;
    }
  });
}
const SEGS = {
  week: [
    ["days", "Planner", "Tell DeepKids your plans, answer its questions, and see your classes and to-dos."],
    ["cal", "Calendar", "Your plan by day, week, month or year, and where you add classes, trips and to-dos."],
    [
      "next",
      "Up next",
      "What comes next: lessons, projects, experiments, activities, worksheets and quizzes from your planned units.",
    ],
    ["finish", "To finish", "What your child started, and what is still to try, by kind and subject."],
    [
      "shop",
      "Shopping",
      "Everything to buy or gather for the lessons ahead: tomorrow, this week, this month or this year.",
    ],
    ["refresh", "Refresher", "Past topics your child goes back over, so they stick."],
    [
      "family",
      "Settings",
      "Lesson times, subjects, your child's level, how fast each subject goes, and the refresher.",
    ],
  ],
  tasks: [
    ["going", "Started", "Started and not finished yet: lessons, worksheets, quizzes, projects and more"],
    ["new", "Not started", "From lessons you've done: things that weren't started yet"],
    ["queue", "Queues", "What comes next for each kind. Drag or use the arrows to change the order"],
  ],
  journey: [
    ["overview", "Overview", "How each subject is going, chapter by chapter"],
    ["time", "Time", "Hours of learning by day, week or month, and everything finished, newest first"],
    ["life", "Life and work", "Classes, skills and learning from life, and photos and files of what your child made"],
    ["school", "School", "How it compares with school, the report, the entrance test and a folder to send"],
  ],
};
// Plan shows four tabs. A tab that holds more than one section has a small switch between them under the tabs.
const PLANTABS = [
  ["Planner", ["days"], "Tell DeepKids your plans, and see your classes and to-dos"],
  ["Calendar", ["cal"], "Your month and each day, and where you add things"],
  ["Lessons", ["next", "finish", "refresh"], "What is coming up, what is started, and the refresher"],
  ["Shopping", ["shop"], "What to buy or gather for the lessons ahead"],
  ["Settings", ["family"], "Subjects, days, timings and your plan's settings"],
];
const seg = (k) => {
  ui.seg = ui.seg || {};
  const L = SEGS[k];
  return L.some((x) => x[0] === ui.seg[k]) ? ui.seg[k] : L[0][0];
};
function segBar(k) {
  const cur = seg(k),
    attrs = (v) => `data-act="seg" data-k="${k}" data-v="${v}"`;
  if (k !== "week") return pageTabs(SEGS[k], cur, attrs);
  return groupTabs(
    PLANTABS.map((g) => (S.unschool && g[1][0] === "cal" ? ["Each day", g[1], g[2]] : g)),
    SEGS.week,
    cur,
    attrs,
  );
}
const pageHead = (t, extra = "") => `<section class="sec pagetop"><div class="sech"><h1>${t}</h1>${extra}</div>`;
const navSnap = () => ({
  tab,
  lt: ui.lt,
  strm: ui.strm,
  strmOpen: ui.strmOpen,
  pv: ui.pv,
  pday: ui.pday,
  tday: ui.tday,
  sheet: ui.sheet ? JSON.parse(JSON.stringify(ui.sheet)) : null,
  ctab: ui.sheet?.k ? ui.ctab[ui.sheet.k] : undefined,
  y: scrollY,
  sy: sheet.open ? sheet.scrollTop : 0,
});
let navHist = [],
  navRestoring = false;
function navPush() {
  if (navRestoring) return;
  navHist.push(navSnap());
  if (navHist.length > 40) navHist.shift();
  try {
    history.pushState({ dk: navHist.length }, "");
  } catch (e) {}
  updBack();
}
function navBack() {
  if (!navHist.length) return;
  const s = navHist.pop();
  navRestoring = true;
  tab = s.tab;
  ui.lt = s.lt;
  ui.strm = s.strm;
  ui.strmOpen = s.strmOpen;
  ui.pv = s.pv;
  ui.pday = s.pday;
  ui.tday = s.tday;
  if (s.sheet) {
    if (s.sheet.k) {
      if (s.ctab) ui.ctab[s.sheet.k] = s.ctab;
      else delete ui.ctab[s.sheet.k];
    }
    ui.sheet = s.sheet;
    if (!sheet.open) sheet.showModal();
    renderSheet(true);
    render();
  } else {
    if (sheet.open) sheet.close();
    else render();
  }
  requestAnimationFrame(() => {
    scrollTo(0, s.y || 0);
    if (s.sheet) sheet.scrollTop = s.sy || 0;
  });
  navRestoring = false;
  updBack();
}
// the browser's Back button: during a new family's set-up it offers the way back to the welcome screen
function onPopState() {
  if (!ob || S.setup) return navBack();
  if (!obLeave()) history.pushState({ dk: "ob" }, "");
}
function goBack() {
  if (!navHist.length) {
    if (sheet.open) sheet.close();
    return;
  }
  sfx("tap");
  try {
    history.back();
  } catch (e) {
    navBack();
  }
}
function updBack() {
  const b = document.getElementById("backTop");
  if (b) b.hidden = !navHist.length || !ACC;
  const c = document.getElementById("sheetClose"),
    top = navHist[navHist.length - 1];
  if (c && sheet.open) {
    const bk = !!top?.sheet;
    c.innerHTML = bk ? icon("back") : icon("close");
    c.setAttribute("aria-label", bk ? "Back" : "Close");
  }
}
// a group's body can be given as a function: it is built when the group is opened, so a slow one does not hold up opening Settings
const SGLAZY = {};
function sgroupOpen(e) {
  const d = e.target;
  if (!d.matches?.(".sgrp[data-lazy]") || !d.open || d.dataset.done) return;
  d.querySelector(".sgbody").innerHTML = SGLAZY[d.dataset.lazy]();
  d.dataset.done = 1;
  setSheetTitle("App settings"); // building a group can name the sheet after itself
}
function settingsView() {
  const grp = (id, t, sub, body, open) => {
    const now = open || ui.sopen === id || typeof body !== "function";
    if (!now) SGLAZY[id] = body;
    return `<details class="card sgrp" ${open || ui.sopen === id ? "open" : ""} ${now ? "" : `data-lazy="${id}"`}><summary><b>${t}</b><span class="xs muted">${sub}</span></summary><div class="sgbody">${now ? (typeof body === "function" ? body() : body) : ""}</div></details>`;
  };
  const R = S.rem || {},
    out = `<button class="menurow" data-act="profile">${kidBlob("", "happy", 'width="40" height="40"')}<span><b>Profile</b><br><span class="xs muted">${esc(S.child || "Your child")}, what they love, and you</span></span>${icon("next")}</button>${billingCard()}${accountCard()}
  ${grp(
    "you",
    "You and your child",
    `${pname() ? esc(pname()) : "Your profile"} · ${esc(S.child || "child")}, ${S.age || ""}`,
    `<section class="card r-you tint"><div class="row" style="flex-wrap:nowrap;gap:12px">${youBlob("", "happy", 'width="48" height="48"')}<div><b class="h5">${pname() ? esc(pname()) : "Your profile"}</b><p class="xs muted">${S.parent?.saved || S.parent?.name ? `Wakes ${clock(toMins((S.alarm || {}).time || "06:30"))} · prep ${clock(toMins(dayDefaults().prepAt))} and ${clock(toMins(dayDefaults().eveAt))}` : "Not set up yet"}</p></div></div><button class="btn soft sm self-start" data-act="parent">Edit my profile</button></section>
    <div class="field"><label for="sName">Child's name</label><input class="inp" id="sName" maxlength="40" value="${esc(S.child)}"></div><div class="field"><label for="sStart">Plan starts on</label><input class="inp" id="sStart" type="date" value="${S.start}"></div><button class="btn sm self-start" data-act="saveset">Save</button>`,
  )}
  ${grp(
    "guide",
    "Walkthrough",
    S.guide?.on === false ? "Off" : "On: each screen shows its tips the first time",
    `<label class="zrow"><input type="checkbox" data-act="guidetoggle" ${S.guide?.on === false ? "" : "checked"}><span>Show tips on each screen</span></label><p class="xs muted">Turning it on again shows every screen's tips once more. The ? at the top shows the tips for the screen you're on at any time.</p>`,
  )}
  ${grp(
    "motion",
    "Animations",
    S.still ? "Off" : "On",
    `<label class="zrow"><input type="checkbox" data-act="stilltoggle" ${S.still ? "" : "checked"}><span>Moving cards, buttons and bars</span></label><p class="xs muted">Turn off for a calm, still app. Phones set to reduce motion are always still.</p>`,
  )}
  ${grp("day", "Plan settings", `Lessons from ${clock(toMins(dayDefaults().start))} · lunch ${clock(toMins(dayDefaults().lunch))}`, `<p class="sm">Lesson times, your week, subjects, level and pace are all in one place: Plan → Settings.</p><button class="btn soft sm self-start" data-act="gotab" data-tab="week" data-seg="family">Open Plan settings</button>`)}
  ${grp("ai", "AI features", fxAIOn() ? "Unlocked" : "Locked", fxAIRow())}
  ${grp("iam", "What you asked IAm", "Kept privately for you; delete any time", iamLogCard())}
  ${grp("cal", "Calendar link", S.cal?.on ? "Google Calendar linked" : "Not linked", calendarCard())}
  ${grp("rem", "Reminders", R.time ? `Daily at ${clock(toMins(R.time))}` : "Free-time nudges on Today", () => remView())}
  ${grp("data", "Your data", "Save a copy, or bring one in from another device", dataBox())}
  ${grp(
    "delete",
    "Delete this profile",
    "Start again from the welcome screens",
    ui.delAsk
      ? `<p class="sm">This wipes ${esc(S.child || "this family")}'s plan, progress, classes and notes from this log-in, then signs you out. It cannot be undone. Use “Save a copy” under Your data first if you want one.</p><div class="row"><button class="btn bad sm" data-act="delprofileyes">Yes, delete everything</button><button class="btn soft sm" data-act="delprofileno">Keep it</button></div>`
      : `<p class="sm">Wipe this log-in's family and sign out, then try the welcome screens, sign-in and set-up from the start.</p><button class="btn line sm" data-act="delprofile">Delete this profile…</button>`,
    ui.delAsk,
  )}
  ${grp("sound", "Sound and reading aloud", `${soundOn ? "Sounds on" : "Sounds off"} · ${S.autoRead ? "reads each step aloud" : "read aloud on tap"}`, `<label class="zrow"><input type="checkbox" data-act="sndtoggle" ${soundOn ? "checked" : ""}><span><b class="sm">Sounds</b><br><span class="xs muted">Little chimes when things are done</span></span></label><label class="zrow"><input type="checkbox" data-act="autoread" ${S.autoRead ? "checked" : ""}><span><b class="sm">Read each lesson step aloud</b><br><span class="xs muted">Or tap 🔊 on any screen to hear it</span></span></label>`)}
  <p class="xs muted">${syncMode === "account" ? `Everything is saved privately to your claude.ai account${lastSaved ? " · last saved " + new Date(lastSaved).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }) : ""}. It follows you to any device where you're signed in.` : store ? "Couldn't reach your account just now. Saved on this device; it will retry." : "Saved in this browser only."}</p>`;
  setSheetTitle("App settings");
  return out;
}
const sheet = document.getElementById("sheet");
function openSheet(o) {
  navPush();
  ui.sheet = o;
  if (!sheet.open) sheet.showModal();
  renderSheet(true);
  updBack();
}
// The open sheet: keeps the reader's scroll place, then the edit layer and edit button
function renderSheet(top) {
  const body = document.getElementById("sheetBody"),
    place = top ? null : scrollSnap(body);
  renderSheetBody(top);
  scrollBack(body, place);
  applyAll();
  editBtn();
}
function renderSheetBody(top) {
  if (!ui.sheet) return;
  {
    const ex = document.getElementById("sheetExtra");
    if (ex && !ex.querySelector(".readbtn"))
      ex.innerHTML = `<button class="readbtn" data-act="readnow" aria-label="Read this page aloud">🔊</button>`;
  }
  const b = document.getElementById("sheetBody"),
    y = sheet.scrollTop;
  _sess = null;
  const m = ui.sheet.mode;
  sheet.className =
    "sheet" +
    (m === "player"
      ? " colored " + subjClass(ui.sheet.s)
      : m === "chapter" || m === "ws"
        ? " " + subjClass(unitBy(ui.sheet.k)?.subj || "") + (m === "chapter" ? " pagewide" : "")
        : "");
  const V = {
    more: moreView,
    pl: plView,
    jr: jrView,
    learn: learnView,
    player: playerView,
    chapter: chapterView,
    ws: wsView,
    todo: todoView,
    folder: folderView,
    plus: plusView,
    qzs: qzsView,
    quizz: quizzView,
    rfset: rfsetView,
    wfguide: wfGuideView,
    wsv: wsViewSheet,
    rem: remView,
    iopts: ioptsView,
    evpre: evpreView,
    evdone: evdoneView,
    exam: examView,
    told: toldView,
    uploads: uploadsView,
    paper: paperView,
    qgame: qgameView,
    puzzle: puzzleView,
    moment: momentView,
    interest: interestView,
    lifeadd: lifeAddView,
    qadd: qaddView,
    track: trackView,
    school: schoolView,
    refresh: refreshView,
    prep: prepView,
    games: gamesView,
    settings: settingsView,
    billing: billingView,
    night: nightView,
    uwprep: uwPrepView,
    uwint: uwIntView,
    lens: lensView,
    profile: profileView,
    showcase: showcaseView,
    parent: parentView,
    swap: swapView,
    jsub: jsubView,
  };
  const h = (V[m] || settingsView)();
  updBack();
  const kept = top ? null : keepInputs(b);
  b.replaceChildren(htmlToEl(h));
  sheetLike();
  if (kept) restoreInputs(b, kept);
  sheet.scrollTop = top ? 0 : y;
  requestAnimationFrame(initPads);
}
// replays the screen's entrance: cards rise in one after another, titles slide in, bars and stars fill
function playEnter() {
  const m = document.getElementById("main");
  m.classList.remove("enter");
  void m.offsetWidth;
  m.classList.add("enter");
  setTimeout(() => m.classList.remove("enter"), 1400);
}
const NAV = [
  ["today", "Today"],
  ["week", "Plan"],
  ["journey", "Progress"],
  ["library", "Library"],
  ["stream", "Streams"],
];
// The whole screen: the daily profile check, the main view (keeping its scroll place), then the
// edit layer, the AI button and the way-finding bar
function render() {
  _planMemo = {};
  try {
    drawAll();
  } finally {
    _planMemo = null;
  }
}
function drawAll() {
  document.documentElement.classList.toggle("still", !!S.still);
  likeMigrate();
  sciMerge();
  subjTrim();
  intSync();
  const main = document.getElementById("main"),
    place = scrollSnap(main);
  renderMain();
  scrollBack(main, place);
  segIntoView();
  applyAll();
  editBtn();
  try {
    if (ACC) fxFab();
  } catch (e) {}
  try {
    fxWay();
  } catch (e) {}
  guideCheck();
}
function renderMain() {
  if (tab === "today" && ui.lastTab && ui.lastTab !== "today") ui.tday = null;
  if (ui.lastTab !== tab) track(tab);
  ui.lastTab = tab;
  fixWork();
  fixRoutines();
  fixWho();
  dedupeEv();
  rollDay();
  _sess = null;
  const m = document.getElementById("main"),
    nav = document.getElementById("nav");
  if (!ACC) {
    nav.hidden = true;
    document.getElementById("me").hidden = true;
    document.getElementById("guideBtn").hidden = true;
    document.getElementById("snd").hidden = true;
    document.getElementById("hello").innerHTML =
      `${youBlob("bl bob")}<div><b>Welcome</b><span>DeepKids home planner</span></div>`;
    m.replaceChildren(
      htmlToEl(`<div class="wrap">${googleFamily() ? `<p class="note">Opening your family…</p>` : loginView()}</div>`),
    );
    if (sheet.open) sheet.close();
    return;
  }
  document.getElementById("snd").hidden = false;
  if (!S.setup && !ob && ui.acctLoading) {
    m.replaceChildren(htmlToEl(`<div class="wrap"><p class="muted acctload">Opening your family's plan…</p></div>`));
    return;
  }
  if (!S.setup && !ob) return startOnboarding();
  nav.hidden = !!ob;
  document.getElementById("me").hidden = !!ob;
  document.getElementById("guideBtn").hidden = !!ob;
  document.getElementById("snd").innerHTML = icon(soundOn ? "sound" : "mute");
  document.getElementById("snd").setAttribute("aria-label", soundOn ? "Turn sound off" : "Turn sound on");
  document.getElementById("me").innerHTML = icon("grid");
  document.getElementById("hello").innerHTML =
    `${youBlob("bl bob")}<div style="min-width:0"><b>${ob ? "Hello!" : pname() ? "Hi, " + esc(pname()) : "Hi there!"}</b><span>${ob ? "Let's set up your year" : (S.child ? esc(S.child) + "'s learning · " : "") + (S.board === "none" ? "DeepKids Plus" : S.board === "combined" ? "Combined boards" : BOARDS[S.board])}</span></div>`;
  nav.innerHTML = NAV.map(
    ([k, n]) =>
      `<button data-tab="${k}" ${tab === k ? 'aria-current="page"' : ""}>${icon(k)}<span>${n}</span></button>`,
  ).join("");
  const sx = [...m.querySelectorAll(".hs")].map((x) => x.scrollLeft);
  const banner =
    !ob && nightDue()
      ? `<button class="nightbar" data-act="night">${blob("var(--peri)", 17, "sleepy", "", 'width="34" height="34"')}<span><b>Get ready for tomorrow</b><br><span class="xs">${nightItems().filter((p) => !S.prep[p.id]).length} things to set up tonight for tomorrow's lessons · tap to see them</span></span>${icon("next")}</button>`
      : "";
  const vk = ob ? "ob" : tab,
    kept = ui.lastView === vk ? keepInputs(m) : null;
  ui.lastView = vk;
  m.replaceChildren(
    htmlToEl(
      `<div class="wrap">${banner}${ob ? viewOnboarding() : { today: viewToday, week: viewPlanner, tasks: viewTasks, library: viewLibrary, stream: viewStream, journey: viewJourneyTabs, newunits: viewNewUnits }[tab]()}</div>`,
    ),
  );
  if (kept) restoreInputs(m, kept);
  m.querySelectorAll(".hs").forEach((x, i) => {
    if (sx[i]) x.scrollLeft = sx[i];
  });
  if (ui.sheet && sheet.open) renderSheet();
}
/* onboarding progress reads as steps, not as something to swipe */
/* topic chips: no "?" when a topic has no chapter number */
function fxCrumbs() {
  if (!ACC) return "";
  if (ob) {
    return "<b>Set up</b>";
  }
  const T = {
      today: "Today",
      week: "Plan",
      journey: "Progress",
      library: "Library",
      stream: "Streams",
      newunits: "New units",
    },
    parts = [T[tab] || "Today"];
  if (tab === "today" && ui.tday && ui.tday !== today) parts.push(fmt(ui.tday));
  if (parts.filter(Boolean).length < 2) return ""; // a main tab on its own is already marked in the tab bar
  return parts
    .filter(Boolean)
    .map((p, i, a) =>
      i < a.length - 1 ? `<button class="fxcr" data-fxcr="${i}">${esc(p)}</button><i>›</i>` : `<b>${esc(p)}</b>`,
    )
    .join("");
}
function fxWay() {
  const w = document.querySelector("header.top .wrap");
  if (!w) return;
  if (!document.getElementById("fxlogo")) {
    const a = document.createElement("button");
    a.id = "fxlogo";
    a.setAttribute("aria-label", "DeepKids Gurukul home");
    a.innerHTML = `<span>Deep</span>Kids <small>Gurukul</small>`;
    w.prepend(a);
  }
  let c = document.getElementById("fxcrumb");
  if (!c) {
    c = document.createElement("nav");
    c.id = "fxcrumb";
    c.setAttribute("aria-label", "You are here");
    document.querySelector("header.top").after(c);
  }
  c.innerHTML = fxCrumbs();
  const b = document.getElementById("backTop");
  if (b) b.hidden = !ACC || (tab === "today" && !ui.tday && !navHist.length && !ob?.quiz);
}
const fxHome = () => {
  if (ob && (!obLeave() || !S.setup)) return;
  if (sheet.open) sheet.close();
  fxClose();
  ui.tday = null;
  tab = "today";
  render();
  scrollTo(0, 0);
};

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  delprofileno(b, e, a, k) {
    ui.delAsk = a === "delprofile";
    renderSheet();
  },
  delprofileyes(b, e, a, k) {
    ui.delAsk = false;
    deleteProfile().then(logOutNow);
  },
  seg(b, e, a, k) {
    navPush();
    ui.seg = { ...(ui.seg || {}), [b.dataset.k]: b.dataset.v };
    sfx("tap");
    render();
    scrollTo(0, 0);
  },
  stilltoggle(b) {
    S.still = !b.checked;
    commit();
    renderSheet();
  },
  guidetoggle(b, e, a, k) {
    guideToggle(b.checked);
    renderSheet();
  },
  sndtoggle(b, e, a, k) {
    document.getElementById("snd")?.click();
    setTimeout(() => {
      if (ui.sheet) renderSheet();
    }, 50);
  },
  saveset(b, e, a, k) {
    S.child = document.getElementById("sName").value.trim();
    const v = document.getElementById("sStart").value;
    if (v) S.start = v;
    sfx("ok");
    S.updatedAt = Date.now();
    render();
    saveNow().then((ok) =>
      toast(ok || !store ? "Saved" : "Couldn't reach your account. Saved on this phone; it will retry."),
    );
  },
  redo(b, e, a, k) {
    sheet.close();
    startOnboarding();
  },
});
