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
    ["days", "Planner"],
    ["cal", "Calendar"],
    ["next", "Up next"],
    ["finish", "To finish"],
    ["shop", "Shopping"],
    ["refresh", "Refresher"],
  ],
  tasks: [
    ["going", "Started"],
    ["new", "Not started"],
    ["queue", "Queues"],
  ],
  journey: [
    ["overview", "Overview"],
    ["time", "Time"],
    ["life", "Skills"],
    ["school", "School"],
    ["history", "History"],
  ],
};
// Plan shows four tabs. Lessons holds three sections, chosen with the first chip under the tabs (lessonChips).
const PLANTABS = [
  ["Planner", ["days"]],
  ["Calendar", ["cal"]],
  ["Lessons", ["next", "finish", "refresh"]],
  ["Shopping", ["shop"]],
];
const seg = (k) => {
  ui.seg = ui.seg || {};
  const L = SEGS[k];
  return L.some((x) => x[0] === ui.seg[k]) ? ui.seg[k] : L[0][0];
};
// the tabs of a page, [value, name], and the chosen one. Plan's hold more than one section each; School is a page of its own,
// opened from Progress. On a laptop the same tabs stand in the side menu (navSubs)
const segTabs = (k) =>
  k === "week"
    ? [PLANTABS.map(([n, vs]) => [vs[0], n]), PLANTABS.find((g) => g[1].includes(seg(k)))[1][0]]
    : [SEGS[k].filter((x) => x[0] !== "school"), seg(k) === "school" ? "overview" : seg(k)];
const segAttrs = (k) => (v) => `data-act="seg" data-k="${k}" data-v="${v}"`;
const segBar = (k) => pageTabs(...segTabs(k), segAttrs(k));
function navSubs(k) {
  if (k !== tab || isPage() || !["week", "journey"].includes(k)) return "";
  const [L, cur] = segTabs(k);
  return L.map(
    ([v, n]) => `<button class="navsub" aria-pressed="${cur === v}" ${segAttrs(k)(v)}><span>${n}</span></button>`,
  ).join("");
}
const pageHead = (t, extra = "") => `<section class="sec pagetop"><div class="sech"><h1>${t}</h1>${extra}</div>`;
// what is open inside each tab: a step back must bring all of it back, so a new choice that adds a step is named here
const NAVKEEP = ["seg", "lt", "btopic", "btrack", "bb", "bs", "bl", "strm", "strmOpen", "pv", "pday", "tday"];
const navSnap = () => ({
  tab,
  on: Object.fromEntries(NAVKEEP.map((k) => [k, k === "seg" ? { ...ui.seg } : ui[k]])),
  sheet: ui.sheet ? JSON.parse(JSON.stringify(ui.sheet)) : null,
  ctab: ui.sheet?.k ? ui.ctab[ui.sheet.k] : undefined,
  y: scrollY,
  sy: sheet.open ? sheet.scrollTop : 0,
});
/* The phone may close the app while the family is in another one, and start it afresh when they come back. Where they were
   (the tab, the page, the open lesson and its card) is kept for this browser tab when they leave, and opened again that day */
function placeKeep() {
  if (!ACC || !S.setup || ob || VISIT) return;
  const unit = document.getElementById("fxDlg")?.open &&
    FXU &&
    FXSI >= -1 && { id: FXU.id, card: FXSI >= 0 ? FXCARDS[FXCUR]?.key : "", list: ui.fxF };
  try {
    sessionStorage.setItem("dk-place", JSON.stringify({ ...navSnap(), acct: ACC, day: today, page: isPage(), unit }));
  } catch (e) {}
}
async function placeBack() {
  if (!ACC || !S.setup || ob || VISIT) return; // the family is not here yet: asked again once it is
  const at = JSON.parse(sessionStorage.getItem("dk-place") || "null");
  sessionStorage.removeItem("dk-place");
  if (at?.acct !== ACC || at.day !== today || lsGet("dk-from-unit") || location.hash === "#new-units") return;
  tab = at.tab;
  Object.assign(ui, at.on);
  try {
    if (at.page) {
      navPush();
      ui.sheet = at.sheet;
    }
    render();
  } catch (e) {
    ui.sheet = null; // a page that cannot be drawn again without what it was opened with
    render();
  }
  requestAnimationFrame(() => scrollTo(0, at.y));
  if (!at.unit) return;
  ui.fxF = at.unit.list;
  await fxOpen(at.unit.id, false, "", at.unit.card);
  FXDIRECT = false;
}
let navHist = [],
  navRestoring = false,
  navGoing = false; // a step back was asked of the browser and has not come yet
// the browser's place in its own history, counted from the first screen; each step kept here knows its place (at)
const navPlace = () => +history.state?.dk || 0;
function navPush() {
  if (navRestoring) return;
  const at = navPlace() + 1;
  navHist.push({ ...navSnap(), at });
  if (navHist.length > 40) navHist.shift();
  try {
    history.pushState({ dk: at }, "");
  } catch (e) {}
  updBack();
}
function navBack() {
  if (!navHist.length) return;
  if (document.getElementById("fxDlg")?.open) fxClose(); // Back from a unit closes the unit first
  const s = navHist.pop();
  navRestoring = true;
  tab = s.tab;
  Object.assign(ui, s.on);
  if (s.sheet) {
    if (s.sheet.k) {
      if (s.ctab) ui.ctab[s.sheet.k] = s.ctab;
      else delete ui.ctab[s.sheet.k];
    }
    ui.sheet = s.sheet;
    if (isPage()) {
      if (sheet.open) sheet.close();
    } else {
      if (!sheet.open) sheet.showModal();
      renderSheet(true);
    }
    render();
  } else {
    ui.sheet = null;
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
// the browser moved, by its own buttons or by navStep: the screen goes back to the same place, however many steps that is, and
// stays when it is there already. During a new family's set-up, Back offers the way to the welcome screen
function onPopState() {
  navGoing = false;
  if (!ob || S.setup) {
    const place = navPlace();
    while (navHist.at(-2)?.at > place) navHist.pop();
    if (navHist.at(-1)?.at > place) navBack();
    return;
  }
  if (!obLeave()) history.pushState({ dk: "ob" }, "");
}
// the Today home screen is the one place with nothing to go back to
const navAtRoot = () =>
  (!!ob && !ob.quiz) || // set-up has its own steps
  (!navHist.length &&
    tab === "today" &&
    !ui.tday &&
    !ui.strm &&
    !ui.strmOpen &&
    !isPage() &&
    !sheet.open &&
    !ob?.quiz &&
    !document.getElementById("fxDlg")?.open);
// no earlier step is kept: close what is open, one layer at a time, and the last step is Today
function navHome() {
  if (sheet.open) return sheet.close();
  if (isPage()) ui.sheet = null;
  else if (ui.strmOpen) ui.strmOpen = null;
  else if (ui.strm) ui.strm = null;
  else if (ui.tday) ui.tday = null;
  else tab = "today";
  render();
  scrollTo(0, 0);
}
function goBack() {
  if (!navHist.length) return navHome();
  sfx("tap");
  navStep(1);
}
// takes the browser back as many steps, and its popstate brings the screen back; a browser that gives no step gets it here.
// (Something opened in between has put a new step on top, and must not be closed.) A second tap before the first has been
// answered is the same tap, not one more step, which could leave the app
function navStep(steps) {
  if (navGoing) return;
  const last = navHist.at(-1);
  navGoing = true;
  try {
    history.go(-steps);
    setTimeout(() => {
      if (!navGoing) return;
      navGoing = false;
      if (navHist.at(-1) === last) navBack();
    }, 250);
  } catch (e) {
    navGoing = false;
    navBack();
  }
}
function updBack() {
  const b = document.getElementById("backTop");
  if (b) b.hidden = !ACC || navAtRoot();
  const c = document.getElementById("sheetClose"),
    top = navHist[navHist.length - 1];
  if (c && sheet.open) {
    const bk = !!top?.sheet;
    c.innerHTML = bk ? icon("back") : icon("close");
    c.setAttribute("aria-label", bk ? "Back" : "Close");
  }
}
// one folding box of settings
const setGrp = (id, t, sub, body, open) =>
  `<details class="card sgrp" ${open || ui.sopen === id ? "open" : ""}><summary><b>${t}</b><span class="xs muted">${sub}</span></summary><div class="sgbody">${body}</div></details>`;
// Profile → App settings: the switches, then the calendar link, what was asked, and the family's data
function appSetBody() {
  return `<div class="setstack"><div class="card"><label class="zrow"><input type="checkbox" data-act="guidetoggle" ${S.guide?.on === false ? "" : "checked"}><span>Show tips on each screen</span></label><p class="xs muted">Turning it on again shows every screen's tips once more. The ? at the top shows the tips for the screen you're on at any time.</p><label class="zrow"><input type="checkbox" data-act="sndtoggle" ${soundOn ? "checked" : ""}><span><b class="sm">Sounds</b><br><span class="xs muted">Little chimes when things are done</span></span></label><label class="zrow"><input type="checkbox" data-act="stilltoggle" ${S.still ? "" : "checked"}><span>Moving cards, buttons and bars</span></label><p class="xs muted">Turn off for a calm, still app. Phones set to reduce motion are always still.</p></div>
  ${window.DK_PARTS ? setGrp("week", "Without internet", "This week's lessons, kept on this device", `<p class="sm">${weekSay()}</p>`) : ""}
  ${setGrp("cal", "Calendar link", S.cal?.on ? "Google Calendar linked" : "Not linked", calendarCard())}
  ${setGrp("iam", "What you asked IAm", "Kept privately for you; delete any time", iamLogCard())}
  ${setGrp("data", "Your data", "Save a copy, or bring one in from another device", dataBox())}
<p class="xs muted">${syncMode === "account" ? `Everything is saved privately to your claude.ai account${lastSaved ? " · last saved " + new Date(lastSaved).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }) : ""}. It follows you to any device where you're signed in.` : store ? "Couldn't reach your account just now. Saved on this device; it will retry." : "Saved in this browser only."}</p></div>`;
}
// Profile → Subscription: the membership, AI credits and the log-in
function subBody() {
  return `<div class="setstack">${billingBody()}${window.DK_PLATFORM?.guest ? "" : accountCard()}
  ${setGrp("ai", "AI features", fxAIOn() ? "Unlocked" : "Locked", fxAIRow())}</div>`;
}
// the last thing on the Profile: wipe this family and start again
function delGrp() {
  return `${setGrp(
    "delete",
    "Delete this profile",
    "Start again from the welcome screens",
    ui.delAsk
      ? `<p class="sm">This wipes ${esc(S.child || "this family")}'s plan, progress, classes, notes, photos and drawings from this log-in, then signs you out. It cannot be undone. Use “Save a copy” under Your data first if you want one.${subGoesOn() ? " Your subscription goes on until you cancel it under Subscription." : ""}</p><div class="row"><button class="btn bad sm" data-act="delprofileyes">Yes, delete everything</button><button class="btn soft sm" data-act="delprofileno">Keep it</button></div>`
      : `<p class="sm">Wipe this log-in's family and sign out, then try the welcome screens, sign-in and set-up from the start.</p><button class="btn line sm" data-act="delprofile">Delete this profile…</button>`,
    ui.delAsk,
  )}`;
}
const sheet = document.getElementById("sheet");
// these sheets are whole pages: they take the place of the tab's screen, and Back returns to it
const PAGE_MODES = new Set([
  "why",
  "jr",
  "quizz",
  "qzs",
  "refresh",
  "rfset",
  "profile",
  "uwprep",
  "lens",
  "more",
  "uwint",
  "paper",
  "chapter",
  "ws",
  "wsv",
  "qgame",
  "puzzle",
  "moment",
  "games",
  "prep",
  "night",
  "showcase",
  "uploads",
  "post",
  "exam",
  "track",
  "school",
  "wfguide",
  "player",
]);
const isPage = () => PAGE_MODES.has(ui.sheet?.mode);
// a page: the screen of its sheet, under a heading with the sheet's title
function pageView() {
  const v = sheetViews()[ui.sheet.mode](),
    t = document.getElementById("sheetTitle").textContent;
  return `<section class="sec pagetop pagehead"><div class="sech">${t ? `<h1>${esc(t)}</h1>` : ""}<button class="readbtn" data-act="readnow" aria-label="Read this page aloud">🔊</button>${sheetLikeKey() ? likeBtn(sheetLikeKey(), t, "inkheart") : ""}${sheetShareKey() ? shareBtn(sheetShareKey(), t) : ""}</div></section>${v}`;
}
function openSheet(o) {
  track("Sheet: " + o.mode);
  navPush();
  ui.sheet = o;
  if (PAGE_MODES.has(o.mode)) {
    if (sheet.open) sheet.close();
    render();
    scrollTo(0, 0);
  } else {
    if (!sheet.open) sheet.showModal();
    renderSheet(true);
  }
  updBack();
}
// The open sheet: keeps the reader's scroll place, then the edit layer and edit button
function renderSheet(top) {
  if (isPage()) {
    // a page is drawn in the screen, never in the window: if the window is still open it closes (render would call this again)
    if (sheet.open) sheet.close();
    return render();
  }
  const body = document.getElementById("sheetBody");
  if (partsWait(body, () => ui.sheet && renderSheet(true))) return;
  const place = top ? null : scrollSnap(body);
  renderSheetBody(top);
  scrollBack(body, place);
  applyAll();
  motionStart(body);
  codeFitText(body);
  editBtn();
}
// every sheet by its mode: the screen it shows
const sheetViews = () => ({
  why: whyView,
  more: moreView,
  pl: plView,
  jr: jrView,
  sky: skyView,
  learn: learnView,
  knows: knowsView,
  goal: goalView,
  player: playerView,
  chapter: () => `<div class="col">${chapterView()}</div>`, // a page has no gap of its own between its parts
  ws: wsView,
  todo: todoView,
  folder: folderView,
  plus: plusView,
  qzs: qzsView,
  quizz: quizzView,
  rfset: rfsetView,
  wfguide: wfGuideView,
  wsv: wsViewSheet,
  iopts: ioptsView,
  evpre: evpreView,
  evdone: evdoneView,
  exam: examView,
  told: toldView,
  reminders: remView,
  uploads: galleryView,
  post: postView,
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
  billing: billingView,
  night: nightView,
  uwprep: learnView,
  uwint: uwIntView,
  lens: lensView,
  profile: profileView,
  showcase: showcaseView,
  parent: parentView,
  swap: swapView,
  jsub: jsubView,
});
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
        : m === "goal"
          ? " goalsheet"
          : "");
  const V = sheetViews();
  const h = readOnce(V[m] || profileView);
  updBack();
  const kept = top ? null : keepInputs(b);
  if (top) b.replaceChildren(htmlToEl(h));
  else redraw(b, h);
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
// a refresh comes back to the section that was open (kept for this browser tab only)
const savedTab = () => {
  const t = sessionStorage.getItem("dk-tab");
  return NAV.some(([k]) => k === t) ? t : "today";
};
// The whole screen: the daily profile check, the main view (keeping its scroll place), then the
// edit layer, the AI button and the way-finding bar
function render() {
  // Plan settings are a draft: leaving that page without Update plan puts the plan back as it was
  if (ui.pkeep && !(isPage() && ui.sheet.mode === "profile" && ui.prof === "plan")) planRevert();
  _planMemo = {};
  _unitIdx = null;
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
  const main = document.getElementById("main");
  if (partsWait(main, render)) return;
  pathSync();
  intSync();
  crossTrack();
  levelUp();
  const place = scrollSnap(main);
  renderMain();
  scrollBack(main, place);
  segIntoView();
  applyAll();
  motionStart(main);
  codeFitText(main);
  editBtn();
  requestAnimationFrame(initPads);
  try {
    if (ACC && !VISIT) fxFab();
  } catch (e) {}
  try {
    fxWay();
  } catch (e) {}
  guideCheck();
  weekKeepSoon();
  if (VISIT) visitCheck();
}
function renderMain() {
  if (tab === "today" && ui.lastTab && ui.lastTab !== "today") ui.tday = null;
  if (ui.lastTab !== tab) track(tab);
  ui.lastTab = tab;
  fixWork();
  fixRoutines();
  fixWho();
  fixAnswers();
  fixMastered();
  dedupeEv();
  rollDay();
  _sess = null;
  const m = document.getElementById("main"),
    nav = document.getElementById("nav");
  if (!ACC) {
    nav.hidden = true;
    document.getElementById("me").hidden = true;
    document.getElementById("remBtn").hidden = true;
    document.getElementById("guideBtn").hidden = true;
    document.getElementById("snd").hidden = true;
    document.getElementById("hello").innerHTML = `<div><b>Welcome</b><span>DeepKids home planner</span></div>`;
    ui.lastPage = null;
    m.replaceChildren(
      htmlToEl(`<div class="wrap">${googleFamily() ? `<p class="note">Opening your family…</p>` : loginView()}</div>`),
    );
    if (sheet.open) sheet.close();
    return;
  }
  document.getElementById("snd").hidden = false;
  if (!S.setup && !ob && ui.acctLoading) {
    ui.lastPage = null;
    m.replaceChildren(htmlToEl(`<div class="wrap"><p class="muted acctload">Opening your family's plan…</p></div>`));
    return;
  }
  if (!S.setup && !ob) return startOnboarding();
  nav.hidden = document.getElementById("me").hidden = document.getElementById("remBtn").hidden = !!ob || VISIT;
  remSoon();
  document.getElementById("guideBtn").hidden = !!ob || VISIT;
  document.getElementById("snd").innerHTML = icon(soundOn ? "sound" : "mute");
  document.getElementById("snd").setAttribute("aria-label", soundOn ? "Turn sound off" : "Turn sound on");
  document.getElementById("me").innerHTML = meAvatar();
  document.getElementById("hello").innerHTML =
    `<div style="min-width:0"><b>${ob ? "Hello!" : pname() ? "Hi, " + esc(pname()) : "Hi there!"}</b><span>${ob ? "Let's set up your year" : (S.child ? esc(S.child) + "'s learning · " : "") + (S.board === "none" ? "DeepKids Plus" : S.board === "combined" ? "Combined boards" : BOARDS[S.board])}</span></div>`;
  sessionStorage.setItem("dk-tab", tab);
  nav.innerHTML = NAV.map(
    ([k, n]) =>
      `<button data-tab="${k}" ${tab === k && !isPage() ? 'aria-current="page"' : ""}>${icon(k)}<span>${n}</span></button>${navSubs(k)}`,
  ).join("");
  const sx = [...m.querySelectorAll(".hs")].map((x) => x.scrollLeft);
  const banner =
    !ob && nightDue()
      ? `<button class="nightbar" data-act="night">${blob("var(--sun)", 17, "sleepy", "", 'width="34" height="34"')}<span><b>Get ready for tomorrow</b><br><span class="xs">${nightItems().filter((p) => !prepGot(p)).length} things to set up tonight for tomorrow's lessons · tap to see them</span></span>${icon("next")}</button>`
      : "";
  const vk = ob ? "ob" : tab,
    kept = ui.lastView === vk ? keepInputs(m) : null,
    page = ob || !isPage() ? vk : [vk, ui.sheet.mode, ui.sheet.k, ui.sheet.id].join(),
    h = `<div class="wrap">${banner}${tab === "today" && !ob && !isPage() && window.DK_PLATFORM?.guest && !VISIT ? signBar() : ""}${ob ? viewOnboarding() : isPage() ? pageView() : { today: viewToday, week: viewPlanner, tasks: viewTasks, library: viewLibrary, stream: viewStream, journey: viewJourneyTabs, newunits: viewNewUnits }[tab]()}</div>`;
  ui.lastView = vk;
  // the same screen again changes only where it differs; another screen is drawn whole
  if (ui.lastPage === page) redraw(m, h);
  else m.replaceChildren(htmlToEl(h));
  ui.lastPage = page;
  if (kept) restoreInputs(m, kept);
  m.querySelectorAll(".hs").forEach((x, i) => {
    if (sx[i]) x.scrollLeft = sx[i];
  });
  if (ui.sheet && sheet.open) renderSheet();
}
/* onboarding progress reads as steps, not as something to swipe */
/* topic chips: no "?" when a topic has no chapter number */
// where the family is, as one trail on every screen: the tab, its section, then whatever is open on top.
// Each part but the last is a button that goes back to that level; CRUMBGO holds what each one does.
let CRUMBGO = [];
function navTrail() {
  const names = {
      today: "Today",
      week: "Plan",
      journey: "Progress",
      library: "Library",
      stream: "Streams",
      newunits: "New units",
    },
    T = [],
    leave = () => {
      if (isPage()) ui.sheet = null;
      ui.strmOpen = null;
    },
    root = () => ({
      t: names[tab] || "Today",
      go: () => {
        const page = isPage();
        leave();
        ui.strm = null;
        ui.tday = null;
        // from one of its sections, the tab's name goes to its first one
        if (ui.seg) delete ui.seg[tab];
        if (tab === "library" && !page) ui.lt = "topics";
        render();
        scrollTo(0, 0);
      },
    }),
    grouped = (G, L, cur, pick) => {
      const g = G.find((x) => x[1].includes(cur));
      if (!g) return;
      T.push({
        t: g[0],
        go: () => {
          leave();
          pick(g[1][0]);
          render();
          scrollTo(0, 0);
        },
      });
      if (g[1].length > 1) T.push({ t: (L.find((x) => x[0] === cur) || [])[1] || "" });
    };
  if (isPage() && ui.sheet.mode === "profile") {
    const k = PROF[ui.prof] ? ui.prof : WIDEMQ.matches ? "child" : "";
    T.push({
      t: "Profile",
      go: () => {
        ui.prof = "";
        render();
        scrollTo(0, 0);
      },
    });
    if (k) T.push({ t: PROF[k][0] });
    return T;
  }
  T.push(root());
  if (tab === "today" && ui.tday && ui.tday !== today) T.push({ t: fmt(ui.tday) });
  if (tab === "week") grouped(PLANTABS, SEGS.week, seg("week"), (v) => ((ui.seg = ui.seg || {}).week = v));
  if (tab === "journey") T.push({ t: (SEGS.journey.find((x) => x[0] === seg("journey")) || [])[1] || "" });
  if (tab === "library" && !isPage()) T.push({ t: LIBT.find((x) => x[0] === (ui.lt || "topics"))[1] });
  if (tab === "stream" && !isPage()) {
    const tr = strmTrail();
    T.length = 0;
    tr.forEach((c, i) => T.push(i < tr.length - 1 ? { t: c.t, go: () => strmCrumb(c.s || "", c.l) } : { t: c.t }));
  }
  if (isPage()) T.push({ t: document.getElementById("sheetTitle")?.textContent || "" });
  // the section a page was opened from has no other way to go: the page is put away
  T.forEach(
    (c) =>
      (c.go ||= () => {
        leave();
        render();
        scrollTo(0, 0);
      }),
  );
  return T;
}
function fxCrumbs() {
  if (!ACC) return "";
  if (ob) return "<b>Set up</b>";
  const T = navTrail().filter((c) => c.t);
  if (T.length < 2) return "";
  CRUMBGO = T.map((c) => c.go);
  // the page's own heading names where you are, so the trail holds only the ways back
  return T.slice(0, -1)
    .map((c, i) => `<button class="fxcr" data-crumb="${i}">${esc(c.t)}</button>`)
    .join("<i>›</i>");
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
  const trail = fxCrumbs();
  c.innerHTML = trail ? `<div class="wrap">${trail}</div>` : "";
  const b = document.getElementById("backTop");
  if (b) b.hidden = !ACC || navAtRoot();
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
    deleteProfile().then((gone) => {
      if (gone) return logOutNow();
      toast("Couldn't reach your account, so nothing was deleted. Try again with internet.");
      renderSheet();
    });
  },
  seg(b, e, a, k) {
    if (seg(b.dataset.k) !== b.dataset.v) navPush();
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
    const g = (id) => document.getElementById(id)?.value;
    if (g("sName") != null) S.child = g("sName").trim();
    if (+g("sAge")) S.age = +g("sAge");
    sfx("ok");
    S.updatedAt = Date.now();
    render();
    saveNow().then((ok) =>
      toast(ok || !store ? "Saved" : "Couldn't reach your account. Saved on this phone; it will retry."),
    );
  },
  trackset(b) {
    const d = obFromPlan(),
      way = b.dataset.t;
    track("Track: " + way);
    if (way === "board") {
      d.unschool = false;
      d.boards = d.boards?.length ? d.boards : ["ncert"];
      d.board = d.boards[0];
      d.subjects = obBoardSubjects(d);
    } else {
      d.board = "combined";
      d.unschool = way === "unschool";
      d.subjects = [...DK_OPEN];
    }
    sfx("tap");
    trackApply(d);
    if (way === "unschool" && (S.interests || []).length < 3)
      toast(
        "Add at least 3 things " + (S.child || "your child") + " is curious about, and Today fills with them.",
        6000,
      );
  },
  trackboard(b) {
    track("Board: " + b.dataset.b);
    const d = obFromPlan();
    d.boards = [b.dataset.b];
    d.board = b.dataset.b;
    d.subjects = obBoardSubjects(d);
    sfx("tap");
    trackApply(d);
  },
});
