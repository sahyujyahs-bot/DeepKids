/* Sign-in and setting up */
function loginView() {
  let known = [];
  try {
    known = JSON.parse(lsGet("dk-known") || "[]");
  } catch (e) {}
  const intro = `<div class="fxintro" id="fxintro">${DATA.welcome.map(([img, t, p, pts, tag]) => `<div class="fxslide2"><img src="media/ui/${img}.jpg" alt=""><h2>${t}</h2><p>${p}</p><div class="fxpts">${pts.map(([b, x]) => `<div><b>${b}</b><span>${x}</span></div>`).join("")}</div>${tag ? `<span class="fxtag">${tag}</span>` : ""}</div>`).join("")}</div><div class="fxdots">${DATA.welcome.map((_, i) => `<i class="${i ? "" : "on"}"></i>`).join("")}</div>`;
  return `<div class="ob">${intro}<div><span class="eyebrow">DeepKids Gurukul</span><h1 class="mt6">Log in</h1><p class="muted mt6">Testing mode, so no OTP yet. The same number always brings back the same family. You stay logged in until you log out.</p></div>
   ${known.length ? `<div class="col" style="gap:8px"><span class="eyebrow">Used on this phone</span>${known.map((k) => `<button class="menurow" data-act="loginas" data-a="${esc(k.acct)}">${youBlob("", "happy", 'width="40" height="40"')}<span><b>${esc(k.name || "Parent")}</b><br><span class="xs muted">+91 ${esc(String(k.acct).slice(2))}${k.child ? " · " + esc(k.child) + "'s family" : ""}</span></span>${icon("next")}</button>`).join("")}</div><span class="eyebrow">Or a different number</span>` : ""}
   <div class="field"><label for="lgPhone">Phone number</label><div class="row nowrap"><span class="chip cc">+91</span><input class="inp" id="lgPhone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="16" placeholder="98765 43210"></div></div>
   <div class="field"><label for="lgName">Your name</label><input class="inp" id="lgName" maxlength="40" autocomplete="given-name" placeholder="Your name"></div>
   <p class="sm err" id="lgErr" ${ui.lgErr ? "" : "hidden"}>${esc(ui.lgErr || "")}</p>
   <button class="btn" data-act="login" ${ui.lgBusy ? "disabled" : ""}>${ui.lgBusy ? "Logging in…" : "Log in"}${icon("next")}</button></div>`;
}
// On the website, Google is the sign-in: a family's first visit opens an account tied to their Google account,
// so there is no second, phone-number log-in. Returns true while that account is opening.
function googleFamily() {
  const g = window.DK_PLATFORM?.user?.();
  if (!g) return false;
  if (!ui.lgBusy) {
    ui.lgBusy = true;
    openAccount("g" + g.id, (g.user_metadata?.full_name || g.user_metadata?.name || "").split(" ")[0]).then(() => {
      ui.lgBusy = false;
      tab = savedTab();
      render();
      linkOpen();
    });
  }
  return true;
}
function accountCard() {
  const ph = !ACC
    ? ""
    : /^91\d{10}$/.test(ACC)
      ? "+91 " + ACC.slice(2, 7) + " " + ACC.slice(7)
      : window.DK_PLATFORM?.user?.()?.email || "";
  const d = ui.saved;
  if (window.DK_PLATFORM?.guest)
    return `<section class="card col"><b class="heading">Sign in to keep your plan safe</b>
   <p class="sm muted">Your plan is only on this device. If it is lost or cleared, the plan goes with it. Signing in keeps it and brings it to any device. Your try-out has ${window.DK_PLATFORM.guestLeft?.() ?? 3} day${window.DK_PLATFORM.guestLeft?.() === 1 ? "" : "s"} left; signing in starts your free trial period.</p><button class="btn sm self-start" data-act="signin">Sign in with Google</button></section>`;
  return `<section class="card col"><span class="eyebrow">Logged in</span><b class="heading">${esc(ph)}</b><button class="btn soft sm self-start" data-act="logout">Log out</button>
   <button class="btn line sm self-start" data-act="checksaved">${ui.savedBusy ? "Reading…" : "Check what's saved"}</button>
   ${
     d
       ? d.err
         ? `<p class="sm err">${esc(d.err)}</p>`
         : `<div class="kv"><span>Read from</span><b>the database, ${new Date(d.at).toLocaleTimeString([], { hour: "numeric", minute: "2-digit", second: "2-digit" })}</b><span>Your name</span><b>${esc(d.v.parent?.name || "(not set)")}</b><span>Wake-up</span><b>${esc((d.v.alarm || {}).time || "(not set)")}</b><span>Child</span><b>${esc(d.v.child || "")}, age ${esc(d.v.age || "")}</b><span>Subjects</span><b>${(d.v.subjects || []).map((s) => SUBJ[s] || s).join(", ")}</b><span>Lessons done</span><b>${(d.v.log || []).length}</b></div>${
             (d.v.log || []).length
               ? `<span class="eyebrow mt8">Last things saved</span><ol class="sm">${d.v.log
                   .slice(0, 6)
                   .map(
                     (l) =>
                       `<li>${esc(fmt(l.date))}${l.at != null ? ", " + clock(l.at) : ""}: ${esc(l.title)}${l.n ? " (part " + l.n + ")" : ""}</li>`,
                   )
                   .join("")}</ol>`
               : ""
           }<div class="kv"><span>Classes and to-dos</span><b>${(d.v.events || []).length + (d.v.todos || []).length}</b><span>Last change</span><b>${d.v.updatedAt ? new Date(d.v.updatedAt).toLocaleString([], { day: "numeric", month: "short", hour: "numeric", minute: "2-digit" }) : "–"}</b></div>`
       : ""
   }</section>`;
}
// the family's set-up as it stands now, to change a part of it (here, or in Plan settings) and build the plan again
const obFromPlan = () =>
  JSON.parse(
    JSON.stringify({
      child: S.child,
      age: S.age,
      board: S.setup ? S.board : "combined", // a new family starts on the DeepKids track; a family changing its set-up keeps its own
      unschool: !!S.unschool,
      interests: (S.interests || []).map((x) => x.t),
      plus: S.plus,
      subjects: S.setup ? S.subjects : S.subjects.filter((x) => subjOpen("combined", [], x)), // new families start on the DeepKids track, with the subjects that are open
      levels: S.levels,
      // a family changing its set-up has already chosen each subject's class, so pressing Build my plan must not reset them to the age's class
      picked: S.setup ? Object.fromEntries([...S.subjects, ...(S.boardSubj || [])].map((x) => [x, 1])) : {},
      hpd: S.hpd || DEF_HPD,
      mode: S.mode || (S.plus ? "booksplus" : "books"),
    }),
  );
function startOnboarding() {
  if (!S.setup) noteEvent("setup:open");
  ob = { d: obFromPlan() };
  // a new family's set-up is a page of its own, so the browser's Back button can leave it (onPopState)
  if (!S.setup && history.state?.dk !== "ob")
    try {
      history.pushState({ dk: "ob" }, "");
    } catch (e) {}
  render();
}
// Leaving set-up: a family changing its set-up goes back to its plan as it was; a new family has no plan yet,
// so it goes back to the welcome screen. Returns false when the parent chose to stay.
function obLeave() {
  if (!confirm(S.setup ? "Leave setup? Your plan stays as it was." : "Go back to the welcome screen?")) return false;
  ob = null;
  if (!S.setup) logOutNow();
  return true;
}
const obCls = (d) => d.cls || Math.min(5, Math.max(1, d.age - 5));
// which account the family is signed in with on the website, and a way to switch (each account has its own plan)
function acctLine() {
  const e = window.DK_PLATFORM?.user?.()?.email;
  return e
    ? `<p class="xs muted">Signed in as <b>${esc(e)}</b> · <button class="link xs" data-act="signout">Use a different account</button></p>`
    : "";
}
// Set-up, one screen per step: 0 who, 1 track, 2 subjects, 3 level per subject, 4 the week, 5 the year at a glance
// what was typed in the name box stays when a choice on the page redraws it
function obKeepName() {
  const n = document.getElementById("obName");
  if (n) ob.d.child = n.value;
}
// the whole set-up is one small form: who is learning and how, with subjects and levels already chosen for the age
// each track in two lines, and the rest, which opens with Read more
const TRACK_SAY = {
  combined: [
    "Your child chooses what to learn, from 800+ units. Covers every board and goes further. Recommended.",
    "Kids are not limited to a set of topics decided by boards. You pick and choose what to learn. 1,000+ science concepts, each told across five levels, with more subjects coming in the same breadth and depth. We cover every concept any board covers, and go well beyond. Every day is planned and delivered in a structured way, and you keep the flexibility to change the plan any time. Every concept comes with stories, printable games, activities, experiments, worksheets, curated videos and open-ended questions that make you think, with multiple perspectives.",
  ],
  board: [
    "Your board's own books, chapter by chapter, with more to do and think about in each.",
    "Follow your chosen board and its books, with add-on content for every chapter: other ways to see it, deep thinking questions, activities, worksheets, experiments and curated videos that help the books stick and go a little deeper. Want learning that draws on all the boards together? Choose the DeepKids track.",
  ],
  unschool: [
    "No fixed timetable. Tell us what your child is curious about, and we bring units on it.",
    "We also slip in new ideas, gently, and go deeper when they take to one. Add interests, or drop the ones they have outgrown, any time. Or tell the app what you are in the mood for today and get related stories, projects, games, activities, experiments, reading and curated videos.",
  ],
  waldorf: ["A way of teaching, not a board: stories, arts and handwork, the Indian way."],
};
// what a board with age bands means for the family's classes
const bandNote = (boards) =>
  boards
    .filter((b) => BOARD_BANDS[b])
    .map((b) => `<p class="xs muted">${BOARD_BANDS[b].note}</p>`)
    .join("");
// a board track starts with the usual four subjects, less the ones its boards have no books for
// a family coming back to a board gets the subjects it had there (S.boardSubj); any other starts with all the board has
const obBoardSubjects = (d) => {
  const has = ["math", "eng", "hin", "sci"].filter((s) => subjOpen(d.board, d.boards, s)),
    had = onBoardTrack() ? [] : has.filter((s) => S.boardSubj?.includes(s));
  return had.length ? had : has;
};
const obTrack = (d) => {
  const isB = ["ncert", "cambridge", "nios"].includes(d.board),
    cur = d.unschool ? "unschool" : isB ? "board" : d.board,
    [say, more] = TRACK_SAY[cur];
  // Waldorf is not offered to new families for now; a family already on it keeps its button
  const CARD = {
    board: ["Board", "Follow NCERT, Cambridge or NIOS chapter by chapter, made deeper."],
    combined: ["DeepKids", "Our own lessons by topic and level, planned for every day. Recommended."],
    unschool: ["Unschooling", "No fixed timetable. Choose what your child is curious about."],
  };
  const cards = `<div class="trackcards">${[
    ["board", 'data-obtrack="board"'],
    ["combined", 'data-b="combined" data-way="deep"'],
    ["unschool", 'data-b="combined" data-way="unschool"'],
  ]
    .map(
      ([k, a]) =>
        `<button type="button" class="trackcard" aria-pressed="${cur === k}" ${a}><b>${CARD[k][0]}</b><span>${CARD[k][1]}</span></button>`,
    )
    .join("")}</div>`;
  return `<div class="field"><span>Choose your track</span>${cards}<div class="seg trackseg">${[
    ["board", 'data-obtrack="board"', "Board"],
    ["combined", 'data-b="combined" data-way="deep"', "DeepKids"],
    ["unschool", 'data-b="combined" data-way="unschool"', "Unschooling"],
    ...(d.board === "waldorf" ? [["waldorf", 'data-b="waldorf"', "Waldorf"]] : []),
  ]
    .map(([k, a, n]) => `<button type="button" aria-pressed="${cur === k}" ${a}>${n}</button>`)
    .join(
      "",
    )}</div>${more ? `<details class="tracksay"><summary>${say} <span class="link">Read more</span></summary><p>${more}</p></details>` : `<p class="tracksay">${say}</p>`}</div>
    ${
      isB
        ? `<div class="field"><span>Which board?</span><div class="row chips">${[
            ["ncert", "NCERT / CBSE"],
            ["cambridge", "Cambridge Primary"],
            ["nios", "NIOS"],
          ]
            .map(
              ([k, n]) =>
                `<button type="button" class="chip" aria-pressed="${d.boards.includes(k)}" data-obb="${k}">${d.boards.includes(k) ? "✓ " : ""}${n}</button>`,
            )
            .join("")}</div>${bandNote(d.boards)}</div>`
        : ""
    }`;
};
// the subjects each track lists: the DeepKids track is written one subject at a time, so Maths and History wait beside Science
const obSubjects = (b) => (b === "combined" ? ["sci", "math", "hist"] : visSubj(b));
const obSubjName = (x) => (x === "hist" ? "History" : SUBJ[x]);
// subjects and classes in one list: tick a subject in or out, and tap the class beside it
const obSubjClass = (d) =>
  `<section class="obcard"><h2 class="obct">Subjects and ${d.board === "combined" ? "levels" : "classes"}</h2><p class="sm">We chose these for age ${d.age || 8}. Change anything that does not fit ${esc(d.child || "your child")}: tap a ${d.board === "combined" ? "level" : "class"}, or untick a subject. Not sure? Take the quiz.</p>
   <div class="lvlist">${obSubjects(d.board)
     .map((x) => {
       const on = d.subjects.includes(x),
         open = subjOpen(d.board, d.boards, x),
         st = d.board !== "waldorf" ? subjState(d.board, d.boards, x) : null;
       return `<div class="lvrow ${subjClass(x)}${on ? "" : " off"}"><button type="button" class="subjtick" aria-pressed="${on}" aria-label="${obSubjName(x)}"${open ? ` data-s="${x}"` : " disabled"}>${on ? "✓" : ""}</button><span class="lvname"><b>${obSubjName(x)}</b>${on && fxHasPQ(x) ? `<button type="button" class="link xs" data-obquiz="${x}">Quiz</button>` : ""}</span>${
         on
           ? `<div class="row chips lvlrow">${obChoices(d, x)
               .map(
                 ([l, name, sub, on]) =>
                   `<button type="button" class="chip lvlchip" aria-pressed="${on}" data-oblvl="${x}:${l}" aria-label="${name}"><b>${name}</b>${sub ? `<small>${sub}</small>` : ""}</button>`,
               )
               .join("")}</div>`
           : `<span class="xs muted">${open ? "Left out" : "Not open yet"}</span>`
       }${st ? `<span class="substate ${st[1]}">${st[0]}</span>` : ""}</div>`;
     })
     .join("")}</div></section>`;
// Unschooling asks what the child is curious about, in three sets: one open at a time, at least one pick from each
const OB_SETS = [
  [
    "Topics they are curious about",
    [
      ["Living world", ["Animals", "Plants", "Evolution", "Prehistoric Life", "Genetics", "Microorganisms", "Life"]],
      ["Body and mind", ["Body", "Health", "Living Well", "Food & Nutrition", "Brain", "Mind", "Consciousness"]],
      [
        "Matter and energy",
        [
          "Atoms & Particles",
          "Quantum Physics",
          "Chemistry",
          "Material Science",
          "Forces, Motion & Speed",
          "Light & Shadows",
          "How Things Work",
        ],
      ],
      ["Space and Earth", ["Space", "Celestial Bodies", "Earth Science", "Geography", "Sustainability"]],
      ["Numbers and thinking", ["Math", "Geometry", "Algebra", "Scientific Methods"]],
      [
        "People and the past",
        ["History of Civilizations", "Society & Rules", "World Cultures", "Languages", "Politics"],
      ],
    ],
  ],
  [
    "Activities they like to do",
    [
      [
        "Make",
        [
          "Art",
          "Craft",
          "Origami",
          "Stitching",
          "Building Things",
          "Building Hardware",
          "Animation",
          "Coding",
          "Photography",
        ],
      ],
      [
        "Perform and play",
        ["Music", "Dance", "Drama & Theatre", "Magic Tricks", "Chess", "Puzzles", "Trivia", "Debates"],
      ],
      ["Move", ["Sports & Movement", "Yoga & Martial Arts"]],
      ["Grow, cook and care", ["Cooking", "Farming", "Gardening", "Pets"]],
    ],
  ],
  ["What tickles their brain", [["", ["Why Questions", "Mysteries in Science", "Comics", "Fiction", "Sci Fi"]]]],
];
const obSetNames = ([, groups]) => groups.flatMap(([, ns]) => ns);
function obToggleInterest(name) {
  const d = ob.d;
  d.interests = d.interests?.includes(name) ? d.interests.filter((x) => x !== name) : [...(d.interests || []), name];
  render();
}
function obAddInterest() {
  const box = document.getElementById("obOwn"),
    v = (box?.value || "").trim().slice(0, 40);
  if (!v) return;
  const d = ob.d;
  if (!d.interests?.includes(v)) d.interests = [...(d.interests || []), v];
  render();
}
const OB_AGES = { 1: 6, 2: 7, 3: 8, 4: 9, 5: 10 };
// DeepKids and Unschooling say Level, a board says Class; each button shows the age it suits
const obLvlWord = (d) => (d.board === "combined" ? "Level" : "Class");
// the levels a subject can start at in set-up; the one for the age, or the nearest the board has, is chosen to begin with
const obChoices = (d, s) => {
  const now = d.picked[s] ? d.levels[s] : obCls(d),
    C = lvlChoices(d.board, d.boards || [], s, now),
    on = (C.find(([l]) => l >= now) || C[C.length - 1])[0];
  return C.map((c) => [...c, c[0] === on]);
};
// the interest sets as folding lists of chips, the same in set-up and in Profile; chipAt and headAt give each button its data attributes
const intSets = (mine, open, chipAt, headAt) => {
  const chip = (n) =>
    `<button type="button" class="chip" aria-pressed="${mine.includes(n)}" ${chipAt(n)}>${mine.includes(n) ? "✓ " : ""}${esc(n)}</button>`;
  return `${OB_SETS.map((set, i) => {
    const n = obSetNames(set).filter((x) => mine.includes(x)).length;
    return `<div class="obset"><button type="button" class="obsethead" aria-expanded="${open === i}" ${headAt(i)}><b>${set[0]}</b><span class="substate ${n ? "full" : ""}">${n ? n + " picked" : "pick 1 or more"}</span></button>${
      open === i
        ? set[1]
            .map(
              ([g, ns]) =>
                `${g ? `<p class="xs muted obgrp">${g}</p>` : ""}<div class="row chips">${ns.map(chip).join("")}</div>`,
            )
            .join("")
        : ""
    }</div>`;
  }).join("")}${(() => {
    const own = mine.filter((x) => !OB_SETS.some((set) => obSetNames(set).includes(x)));
    return own.length
      ? `<p class="xs muted obgrp">Added by you</p><div class="row chips">${own.map(chip).join("")}</div>`
      : "";
  })()}`;
};
const obInterests = (d) => {
  const mine = d.interests || [],
    open = ob.set ?? 0;
  const level = `<section class="obcard"><h2 class="obct">Level</h2><p class="sm">Level 1 suits about age 6, Level 5 about age 10. Pick the one that feels right for ${esc(d.child || "your child")}. You can change it any time.</p>
   <div class="row chips lvlrow">${[1, 2, 3, 4, 5].map((l) => `<button type="button" class="chip lvlchip" aria-pressed="${(d.picked.sci ? d.levels.sci : obCls(d)) === l}" data-oblvl="sci:${l}" aria-label="Level ${l}, for age ${OB_AGES[l]}"><b>Level ${l}</b><small>age ${OB_AGES[l]}</small></button>`).join("")}</div></section>`;
  return `${level}<section class="obcard"><h2 class="obct">What is ${esc(d.child || "your child")} curious about?</h2><p class="sm">Pick at least one from each of the three sets. You can change them any day.</p>
   ${intSets(
     mine,
     open,
     (n) => `data-obint="${esc(n)}"`,
     (i) => `data-obcat="${i}"`,
   )}
   <div class="row nowrap mt8"><input class="inp" id="obOwn" maxlength="40" placeholder="Something else, like volcanoes or Lego"><button type="button" class="btn soft sm" data-obintadd>Add</button></div></section>`;
};
// wide screens: what has been chosen so far, kept beside the questions
function obSide(d) {
  const isB = ["ncert", "cambridge", "nios"].includes(d.board),
    track = d.unschool ? "Unschooling" : isB ? "Board" : d.board === "combined" ? "DeepKids" : "",
    day = d.unschool
      ? "Two topics a day from what your child loves, plus a game, something to make and something new."
      : isB
        ? "Your board's chapters, planned day by day, with extra depth, activities and games."
        : d.board === "combined"
          ? "Each day: a lesson with its story, an activity or experiment, and a game."
          : "";
  return `<span class="eyebrow">Your plan so far</span>
   <h2 class="obsn">${esc(d.child || "Your child")}${d.age ? ", age " + d.age : ""}</h2>
   <dl class="obsl"><dt>Track</dt><dd>${track || "Not chosen yet"}</dd>${
     !d.unschool && d.board && d.board !== "none"
       ? `<dt>${obLvlWord(d)}</dt><dd>${(obChoices(d, "sci").find((c) => c[3]) || [])[1]} in Science</dd>`
       : ""
   }${d.unschool && (d.interests || []).length ? `<dt>Curious about</dt><dd>${(d.interests || []).length} picked</dd>` : ""}</dl>
   ${day ? `<p class="sm"><b>What a day looks like.</b> ${day}</p>` : ""}
   <p class="sm muted"><b>Why we ask.</b> Age sets the starting level. You can change anything later, any time.</p>`;
}
function viewOnboarding() {
  const d = ob.d;
  d.boards = d.boards || (["ncert", "cambridge", "nios"].includes(d.board) ? [d.board] : []);
  d.picked = d.picked || {};
  if (ob.quiz) return fxObQuiz();
  return `<div class="ob"><aside class="obside" aria-label="Your plan so far">${obSide(d)}</aside><div class="obmain"><h1>Let's plan a year of learning at home</h1>${acctLine()}<div class="obrow"><div class="field"><label for="obName">Who is learning?</label><input class="inp" id="obName" maxlength="40" value="${esc(d.child || "")}" placeholder="Child's name, like Aarav"></div><div class="field"><span>Age</span><div class="ages">${[5, 6, 7, 8, 9, 10, 11].map((a) => `<button type="button" aria-pressed="${d.age === a}" data-age="${a}">${a}</button>`).join("")}</div></div></div>${obTrack(d)}${d.unschool ? obInterests(d) : obSubjClass(d)}${fxObNav(`Build my plan${icon("next")}`)}</div></div>`;
}
// Checks the form, then builds the plan
function obNext() {
  const d = ob.d,
    no = (msg) => {
      sfx("no");
      toast(msg);
    };
  d.child = (document.getElementById("obName")?.value || "").trim();
  if (!d.child) return no("Type your child's name");
  if (!d.age) return no("Pick an age");
  if (!d.board || d.board === "none") return no("Pick how you want to learn");
  if (["ncert", "cambridge", "nios"].includes(d.board) && !d.boards.length) return no("Pick at least one board");
  if (d.board === "combined" || d.board === "waldorf") d.boards = [];
  if (d.unschool && (d.interests || []).length < 3)
    return no("Pick at least 3 things " + d.child + " is curious about");
  if (d.unschool) d.subjects = [...DK_OPEN]; // every unschooling family starts on Science, the subject that is open
  d.subjects = d.subjects.filter((x) => subjStays(d.board, d.boards, x));
  d.mode = "booksplus";
  if (!d.subjects.length) return no("Pick at least one subject");
  if (ob.building) return; // a second tap while the plan is being made does nothing
  ob.building = 1;
  // the plan takes a few seconds to make: show that at once, then build once the screen has drawn it
  document.body.insertAdjacentHTML(
    "beforeend",
    `<div class="building" role="status"><div class="buildgfx"><i></i><i></i><i></i><span>✦</span><span>✦</span><span>✦</span></div><h2>Building ${esc(d.child)}'s plan</h2><div class="buildmsgs"><span>Choosing the topics…</span><span>Laying out the days…</span><span>Packing games, activities and videos…</span></div><div class="buildbar"></div></div>`,
  );
  sfx("flip");
  requestAnimationFrame(() =>
    setTimeout(() => {
      try {
        obBuild();
      } catch (e) {
        document.querySelector(".building")?.remove();
        ob.building = 0;
        toast("Something went wrong. Please try again.");
        throw e;
      }
    }, 60),
  );
}
// makes the plan from what was chosen, and goes into the app
function obBuild(stay) {
  const d = ob.d;
  // a subject whose level was not chosen starts at the class that suits the age
  d.subjects.forEach((x) => {
    if (!d.picked[x]) d.levels[x] = obCls(d);
    d.picked[x] = 1;
  });
  // a board may start a subject later than the class chosen (NCERT Science starts at Class 3): start where the board does
  const moved = [];
  if (["ncert", "cambridge", "nios"].includes(d.board))
    d.subjects.forEach((x) => {
      const L = boardClasses(d.boards, x);
      if (L.length && !L.includes(d.levels[x])) {
        const to = L.find((l) => l > d.levels[x]) ?? L[L.length - 1];
        moved.push(`${BNAME[d.board]} has no ${SUBJ[x]} book before Class ${to}, so ${SUBJ[x]} begins there.`);
        d.levels[x] = to;
      }
    });
  if (d.board === "none") d.mode = "plus";
  d.mode = d.mode || "booksplus";
  d.plus = d.mode !== "books";
  const picks = d.interests || [];
  delete d.interests; // S.interests holds interest records (addInterest), not the names picked here
  if (S.setup && onBoardTrack() && !BOARD_CODES.includes(d.board)) S.boardSubj = S.subjects;
  if (!S.setup) noteEvent("setup:done");
  Object.assign(S, d, { setup: true, since: S.since || today });
  intSt()
    .filter((x) => !picks.includes(x.t))
    .forEach(dropInterest); // unticked
  picks.forEach(addInterest);
  ob = null;
  if (!stay) tab = "today";
  commit();
  document.querySelector(".building")?.remove();
  if (!stay) {
    sfx("win");
    confetti();
  }
  const f = dayFit();
  if (f.n && f.need > f.have)
    setTimeout(
      () =>
        toast(
          `⏰ Your plan has about ${hmTxt(f.need)} of study on a lesson day, but your day has room for ${hmTxt(Math.max(0, f.have))} once breaks and lunch are taken out. Change the times in Plan → Plan settings.`,
          8000,
        ),
      1200,
    );
  if (moved.length) setTimeout(() => toast(moved.join(" "), 8000), 600);
  if (window.DK_PLATFORM?.guest)
    setTimeout(
      () => toast("Your plan is saved on this device only. Sign in any time from App settings to keep it safe.", 7000),
      f.n && f.need > f.have ? 9800 : 1800,
    );
  linkOpen();
}
const FXPQ = {
  math: {
    1: [
      ["What is 7 + 5?", "12"],
      ["Count on in twos: 2, 4, 6, ...", "8"],
      ["Which is more: 14 or 41?", "41"],
    ],
    2: [
      ["What is 46 + 38?", "84"],
      ["What is 52 − 17?", "35"],
      ["How many 10s make 100?", "10"],
    ],
    3: [
      ["What is 6 × 7?", "42"],
      ["Share 24 sweets between 4 children. How many each?", "6"],
      ["What is half of 30?", "15"],
    ],
    4: [
      ["What is 125 × 4?", "500"],
      ["What is 3/4 of 20?", "15"],
      ["Round 4,682 to the nearest hundred.", "4,700"],
    ],
    5: [
      ["What is 0.5 + 0.25?", "0.75"],
      ["What is 15% of 200?", "30"],
      ["A rectangle is 8 cm by 5 cm. What is its area?", "40 square cm"],
    ],
  },
  eng: {
    1: [
      ["Read this word aloud: sun", "sun"],
      ["Which word rhymes with cat: dog, hat, cup?", "hat"],
      ["Say the first sound of 'mango'.", "m"],
    ],
    2: [
      ["Read aloud: The dog ran to the gate.", "read it smoothly"],
      ["What is the plural of 'box'?", "boxes"],
      ["Put in order: the / is / sky / blue", "The sky is blue."],
    ],
    3: [
      ["What does 'enormous' mean?", "very big"],
      ["Find the verb: The girl jumped over the puddle.", "jumped"],
      ["Write the past tense of 'go'.", "went"],
    ],
    4: [
      ["What is a synonym of 'happy'?", "glad, joyful"],
      ["Join with 'because': I stayed home. It rained.", "I stayed home because it rained."],
      ["What is the opposite of 'ancient'?", "modern"],
    ],
    5: [
      ["What is a metaphor? Give one example.", "saying one thing is another: 'The classroom was a zoo.'"],
      ["Change to reported speech: She said, 'I am tired.'", "She said that she was tired."],
      ["What is the main idea of a paragraph?", "what it is mostly about"],
    ],
  },
};
function fxPQ(s, l) {
  if (FXPQ[s]) return FXPQ[s][l] || [];
  const L = DATA.items.filter((i) => i.subj === s && i.level === l && i.c?.p?.check?.length);
  if (!L.length) return [];
  const h = hsh(s + l);
  return [0, 1, 2].map((k) => {
    const u = L[(h + k) % L.length],
      c = u.c.p.check;
    const q = c[(h + k * 7) % c.length];
    return [q.q, q.a];
  });
}
/* The level quiz: three questions at a class; two right moves up a class, fewer moves down, until the level is found.
   Used in set-up and in Quick quiz before any lesson is done. */
const lvqNew = (s, l) => ({ s, l, i: 0, n: 0, k: 0, best: 0, low: 6 });
function lvqCard(Q, attr) {
  const q = fxPQ(Q.s, Q.l)[Q.i];
  return `<h1>${SUBJ[Q.s]} level quiz</h1><p class="muted">Question ${Q.n + 1}. Ask it out loud. Show the answer only after your child has tried.</p><div class="card"><p class="heading"><b>${esc(q[0])}</b></p><details><summary class="link">Show the answer</summary><p>${esc(q[1])}</p></details></div><div class="row"><button class="btn" ${attr}="1">They knew it</button><button class="btn soft" ${attr}="0">Not yet</button></div><button class="link" ${attr}="stop">Stop the quiz</button>`;
}
// one answer in; returns the level once it is found, else 0
function lvqStep(Q, knew) {
  if (knew) Q.k++;
  Q.i++;
  Q.n++;
  if (Q.i < 3) return 0;
  const passed = Q.k >= 2;
  if (passed) Q.best = Math.max(Q.best, Q.l);
  else Q.low = Math.min(Q.low, Q.l);
  const next = passed ? Q.l + 1 : Q.l - 1;
  if (next >= 1 && next <= 5 && next < Q.low && next > Q.best && Q.n < 12) {
    Q.l = next;
    Q.i = 0;
    Q.k = 0;
    return 0;
  }
  return Math.max(1, Q.best || Math.max(1, Q.low - 1));
}
const fxHasPQ = (s) => [1, 2, 3, 4, 5].every((l) => fxPQ(s, l).length);
const fxObNav = (label) =>
  `<div class="row obnav" style="justify-content:flex-end"><button class="btn" data-ob="next">${label}</button></div>`;
function fxObQuiz() {
  return `<div class="ob">${lvqCard(ob.quiz, "data-obqa")}</div>`;
}

/* Today: the week strip is gone (the calendar below already moves day by day) */

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  login(b, e, a, k) {
    const ph = (document.getElementById("lgPhone").value || "").replace(/\D/g, "").replace(/^(91|0)(?=\d{10}$)/, ""),
      nm = (document.getElementById("lgName").value || "").trim();
    if (
      ph.length !== 10 ||
      !/^[6-9]/.test(ph) ||
      /^(\d)\1{9}$/.test(ph) ||
      "01234567890".includes(ph) ||
      "98765432109".includes(ph)
    ) {
      ui.lgErr = "Enter a real 10-digit mobile number. Indian mobile numbers start with 6, 7, 8 or 9.";
      sfx("no");
      render();
      return;
    }
    ui.lgErr = "";
    ui.lgBusy = true;
    render();
    openAccount("91" + ph, nm).then(() => {
      ui.lgBusy = false;
      tab = "today";
      ui.tday = null;
      sfx("win");
      toast(S.setup ? "Welcome back" + (pname() ? ", " + pname() : "") + "!" : "Logged in. Let's set up your year.");
      render();
    });
  },
  loginas(b, e, a, k) {
    ui.lgBusy = true;
    openAccount(b.dataset.a).then(() => {
      ui.lgBusy = false;
      tab = "today";
      ui.tday = null;
      sfx("win");
      toast("Welcome back" + (pname() ? ", " + pname() : "") + "!");
      render();
    });
  },
  logout(b, e, a, k) {
    logOutNow();
  },
  signin() {
    signInHere();
  },
  checksaved(b, e, a, k) {
    if (!store) {
      ui.saved = { err: "This view isn't connected to your account, so data is only on this device." };
      renderSheet();
      return;
    }
    ui.savedBusy = true;
    renderSheet();
    store
      .get()
      .then((sn) => {
        ui.saved = sn.exists ? { v: sn.data(), at: Date.now() } : { err: "Nothing saved yet for this number." };
      })
      .catch(() => {
        ui.saved = { err: "Couldn't read the database just now. Try again." };
      })
      .finally(() => {
        ui.savedBusy = false;
        renderSheet();
      });
  },
  signout(b, e, a, k) {
    window.DK_PLATFORM?.signOut?.();
  },
});
