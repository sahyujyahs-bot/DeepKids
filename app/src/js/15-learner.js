/* What DeepKids knows about the child: how sure each lesson is and when it may fade, how they learn, what they love, what is
   hard, and the life around it. It is worked out from what was done each time it is shown, on the phone, without AI, so it
   can never go stale. Only the family's corrections are saved: S.kidNo holds the lines they said are wrong. IAm is given
   the same lines (kidSay), never the child's name. */
const kidName = () => S.child || "your child";
// a lesson's name without the line that explains it ("Habitats: the places that…" is Habitats)
const shortT = (u) => chT(u).split(": ")[0];
// a unit's earlier lessons (what it builds on), and the ones that go further
const unitLinks = (u, way) =>
  u.board === "unit"
    ? (DATA.units?.[u.c.unit]?.links?.[way] || []).filter((id) => DATA.units[id]).map((id) => "unit|" + id)
    : [];
// a lesson not begun waits while something it builds on has a question to put right
const shaky = (u) => unitLinks(u, "pre").some((k) => statusOf(k) === "refresh");
// the lessons not begun, in order: when the first is shaky, the next one that is ready goes before it
function readyFirst(L) {
  const first = L[0]?.u;
  if (!first || !shaky(first)) return L;
  const near = [...new Set(L.map((x) => x.u))].slice(1, 6),
    go = near.find((u) => !shaky(u) && !unitLinks(u, "pre").includes(first.k));
  return go ? [...L.filter((x) => x.u === go), ...L.filter((x) => x.u !== go)] : L;
}
// why this lesson, now: one short reason, or "" when it is simply next in the plan
function whyNext(u) {
  const st = statusOf(u.k),
    X = u.board === "unit" ? fxStates(u.c.unit) : [];
  if (st === "learning")
    return X.length ? `Started: ${X.filter((x) => x === "done").length} of ${X.length} parts done` : "";
  const words = new Set(searchWords(chT(u))),
    love = intSt().find((x) => searchWords(x.t).some((w) => words.has(w)));
  if (love) return `Because ${kidName()} loves ${love.t}`;
  const pre = unitLinks(u, "pre"),
    sure = pre.find((k) => statusOf(k) === "mastered") || pre.find((k) => rank[statusOf(k)] >= 2);
  if (sure)
    return `Builds on ${shortT(unitByK(sure))}, ${statusOf(sure) === "mastered" ? "which is mastered" : "now finished"}`;
  const from = learnedUnits().find((x) => unitLinks(x, "deep").includes(u.k));
  return from ? `Goes deeper into ${shortT(from)}` : "";
}
// how they learn, from the parts done, the answers given and the hours kept: [id, the line]. Each needs enough behind it
const KID_KINDS = {
  story: "stories",
  activities: "doing things with their hands",
  experiments: "experiments",
  games: "games",
  projects: "long projects",
  challenges: "challenges",
  maths: "the maths behind things",
};
function kidHow() {
  const out = [],
    F = fxSt(),
    K = {};
  let spent = 0,
    due = 0,
    timed = 0;
  Object.keys(F.time).forEach((id) => {
    const P = DATA.units?.[id]?.parts || [],
      X = fxStates(id);
    if (!X.includes("done")) return;
    P.forEach((p, i) => {
      const g = fxGroup(p[2]),
        t = F.time[id][p[0]] || 0;
      if (KID_KINDS[g]) {
        const k = (K[g] = K[g] || { n: 0, d: 0 });
        k.n++;
        if (X[i] === "done") k.d++;
      }
      if (X[i] === "done" && t && !FXDO.includes(p[2])) {
        spent += t / 60;
        due += p[3] || 1;
        timed++;
      }
    });
  });
  const top = Object.entries(K)
    .filter(([, k]) => k.d >= 3)
    .sort((a, b) => b[1].d / b[1].n - a[1].d / a[1].n || b[1].d - a[1].d)[0];
  if (top) out.push(["kind", `Goes most often for ${KID_KINDS[top[0]]}: ${top[1].d} of ${top[1].n} done`]);
  if (timed >= 8 && spent > due * 1.3) out.push(["pace", "Likes to take longer over a part than the time planned"]);
  const A = Object.values(S.qa || {}).filter((x) => x.n),
    first = A.filter((x) => !x.w).length;
  if (A.length >= 10) out.push(["first", `Right first time on ${first} of ${A.length} questions`]);
  const at = S.log.filter((l) => l.at != null && l.kind !== "skipped").slice(0, 60),
    part = (m) => (m < 720 ? "morning" : m < 1020 ? "afternoon" : "evening"),
    best = ["morning", "afternoon", "evening"].find((t) => at.filter((l) => part(l.at) === t).length > at.length * 0.6);
  if (at.length >= 6 && best) out.push(["time", `Mostly learns in the ${best}`]);
  return out;
}
// everything known, in the order it is shown: { id, sec, t, act } where act is how a wrong line is taken away
function kidLines() {
  const no = S.kidNo || {},
    K = tutSt().kid,
    out = [],
    put = (sec, id, t, act = "kidno") => t && !no[id] && out.push({ sec, id, t, act }),
    told = (sec, key) => K[key].forEach((t) => put(sec, key + ":" + t, t, "kidforget"));
  kidHow().forEach(([id, t]) => put("how", id, t));
  put("how", "style:" + K.style, K.style, "kidforget");
  intSt().forEach((x) => put("love", "int:" + x.t, x.t));
  told("love", "likes");
  told("hard", "hard");
  put("life", "langs", S.parent?.langs && `Speaks at home: ${S.parent.langs}`);
  const cls = [...new Set((S.events || []).filter((e) => e.kind === "class").map((e) => e.title))];
  put("life", "classes", cls.length && `Goes to: ${cls.join(", ")}`);
  told("life", "notes");
  (S.notes || []).forEach((n) => put("life", n.id, n.text, "notedel"));
  return out;
}
// each lesson begun: its state, the questions still wrong in it, and when it may fade
function kidIdeas() {
  const wrong = {};
  Object.values(lastAnswers()).forEach((x) => x.r === 0 && (wrong[x.k] = wrong[x.k] || []).push(x));
  const ord = { refresh: 0, completed: 1, learning: 2, mastered: 3 };
  return learnedUnits()
    .map((u) => ({ u, st: statusOf(u.k), wrong: wrong[u.k] || [], back: rfBack(u.k) }))
    .sort((a, b) => ord[a.st] - ord[b.st] || (a.back || "9").localeCompare(b.back || "9"));
}
const KID_SEC = {
  how: ["How they learn", "This fills up after a few lessons."],
  love: ["What they love", "Add interests in the child's profile, or tell IAm."],
  hard: ["What they find hard", "Nothing so far."],
  life: ["Life around learning", "Languages, classes and anything you tell us."],
};
function kidIdeaRow({ u, st, wrong, back }) {
  const easier = st === "refresh" && unitLinks(u, "pre").find((k) => k !== u.k),
    deeper = st === "mastered" && unitLinks(u, "deep").find((k) => statusOf(k) === "none"),
    way = easier || deeper;
  return `<div class="kididea"><button class="plain" data-act="chapter" data-k="${esc(u.k)}"><b class="sm">${esc(chT(u))}</b></button><div class="row"><span class="pill ${st}">${STATUS[st]}</span>${back ? `<span class="xs muted">Asked again ${back <= today ? "in the next refresher" : fmt(back)}</span>` : ""}</div>
    ${wrong
      .slice(0, 3)
      .map((x) => `<p class="xs">Not sure yet: ${esc(x.q)}</p>`)
      .join("")}
    ${way ? `<button class="link sm" data-act="chapter" data-k="${esc(way)}">${easier ? "An easier way in" : "Go deeper"}</button><span class="xs muted">${esc(chT(unitByK(way)))}</span>` : ""}</div>`;
}
function knowsView() {
  const kid = esc(kidName()),
    L = kidLines(),
    I = kidIdeas();
  setSheetTitle(`What we know about ${kidName()}`);
  return `<p class="sm">DeepKids works this out from what ${kid} does, to choose lessons and bring ideas back in time. IAm is given it too, never the name. If a line is wrong, take it away.</p>
   ${Object.entries(KID_SEC)
     .map(([sec, [name, none]]) => {
       const M = L.filter((x) => x.sec === sec);
       return `<section class="card"><b class="heading">${name}</b>${M.length ? M.map((x) => `<div class="kidline"><span class="sm">${esc(x.t)}</span><button class="iconbtn" data-act="${x.act}" data-id="${esc(x.id)}" aria-label="Take away: ${esc(x.t)}">${icon("close")}</button></div>`).join("") : `<p class="xs muted">${none}</p>`}</section>`;
     })
     .join("")}
   <section class="card"><b class="heading">Tell us something</b><p class="xs muted">What helps, what upsets, what you have at home, what you hope for.</p><textarea class="inp" id="kidTell" rows="2" maxlength="300" aria-label="Something to know about ${kid}"></textarea><button class="btn sm self-start" data-act="kidtell">Save</button></section>
   <section class="sec"><h2>Every idea, and how sure</h2>${I.length ? `<div class="card">${(ui.kidAll ? I : I.slice(0, 8)).map(kidIdeaRow).join("")}${I.length > 8 && !ui.kidAll ? `<button class="link sm" data-act="kidall">Show all ${I.length}</button>` : ""}</div>` : `<p class="note">Lessons show here once they are started.</p>`}</section>`;
}
// lessons finished on or after a day
const finishedSince = (d) =>
  learnedUnits().filter(
    (u) =>
      rank[statusOf(u.k)] >= 2 && (u.board === "unit" ? fxFinishedOn(u.c.unit) : S.progress[u.k]?.updated || "") >= d,
  );
// a short note on the week, on Today from Saturday to Monday until it is closed
function weekNote() {
  const day = parse(today).getDay(),
    sat = addDays(today, -((day + 1) % 7));
  if (![6, 0, 1].includes(day)) return "";
  const kid = kidName(),
    note = (title, body) =>
      `<section class="sec"><div class="card weeknote"><div class="sech"><h3>${title}</h3><button class="iconbtn" data-act="wkclose" data-d="${sat}" aria-label="Close this note">${icon("close")}</button></div>${body}</div></section>`;
  // a question for a growing goal that opened after the note was closed
  if (S.wkSeen === sat) return growAsks() ? note("One question", goalsWeek(sat, true)) : "";
  const from = addDays(sat, -6),
    T = trackData(),
    days = Object.keys(T).filter((d) => d >= from && d <= today && (dTot(T[d]) > 0 || T[d].did.length));
  if (!days.length) return goalsWeek(sat) && note("Your goals", goalsWeek(sat));
  const names = (L) => L.slice(0, 3).map(shortT).join(", ") + (L.length > 3 ? ` and ${L.length - 3} more` : ""),
    fin = finishedSince(from),
    again = stateLists().refresh,
    nx = S.subjects.map(nextUp).find(Boolean)?.u,
    why = nx && whyNext(nx),
    line = (a, b) => `<p class="sm"><b>${a}</b> ${esc(b)}</p>`;
  return note(
    `${esc(kid)}'s week`,
    `<p class="sm">${days.length} day${days.length > 1 ? "s" : ""} of learning, ${hmin(days.reduce((n, d) => n + dTot(T[d]), 0))}.</p>
   ${fin.length ? line("Finished:", names(fin)) : ""}${again.length ? line("Worth another look:", names(again)) : ""}${nx ? line("Next:", shortT(nx) + (why ? `. ${why}.` : "")) : ""}${goalsWeek(sat)}
   <button class="link sm self-start" data-act="knows">What we know about ${esc(kid)}</button>`,
  );
}
// the same knowledge in plain lines for IAm, about the unit open now (if any). Never the child's name
function kidSay(uk) {
  const by = {},
    name = S.child?.trim(),
    I = kidIdeas(),
    here = I.find((x) => x.u.k === uk),
    q = (x) => `"${x.q}" (right answer: ${x.a})`,
    other = I.filter((x) => x.u.k !== uk && x.wrong.length),
    sure = I.filter((x) => x.st === "mastered" && x.u.k !== uk),
    fin = finishedSince(addDays(today, -7)).filter((u) => u.k !== uk);
  kidLines()
    .filter((x) => x.act !== "notedel") // the family's own notes go with every question already
    .forEach((x) => (by[x.sec] = by[x.sec] || []).push(x.t));
  const say = [
    by.how && `How they learn: ${by.how.join("; ")}.`,
    by.love && `They love: ${by.love.slice(0, 15).join("; ")}.`,
    by.hard && `They find hard: ${by.hard.join("; ")}.`,
    by.life && `Their life: ${by.life.join("; ")}.`,
    here?.wrong.length && `Questions they got wrong in this unit: ${here.wrong.slice(0, 5).map(q).join("; ")}.`,
    other.length &&
      `Still unsure from other lessons: ${other
        .slice(0, 3)
        .map((x) => `${chT(x.u)}: ${q(x.wrong[0])}`)
        .join("; ")}.`,
    sure.length &&
      `Sure of: ${sure
        .slice(0, 6)
        .map((x) => chT(x.u))
        .join("; ")}.`,
    fin.length && `Finished in the last week: ${fin.slice(0, 4).map(chT).join("; ")}.`,
  ]
    .filter(Boolean)
    .join("\n");
  if (!say) return "";
  const out = `\nWhat DeepKids knows about the child:\n${say}\n`;
  return name
    ? out.replace(
        new RegExp(`(?<![\\p{L}\\p{N}])${name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}(?![\\p{L}\\p{N}])`, "giu"),
        "the child",
      )
    : out;
}
// IAm's plan for a sitting: what to open with and where to go slowly
const kidPlan = () =>
  "\nBefore you speak, plan this sitting quietly from what DeepKids knows about the child. Open with one real thing from it that fits this unit (something they made or finished, love, or found hard last time), in half a sentence, and never invent one. Teach through what they love and the way they learn best. Go slowly over what they got wrong, from a new side, without saying they were wrong. In SUM, say what they understood and what they did not yet.";
/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  knows() {
    sfx("flip");
    openSheet({ mode: "knows" });
  },
  kidno(b) {
    S.kidNo = { ...(S.kidNo || {}), [b.dataset.id]: 1 };
    sfx("flip");
    toast("Taken away. We won't use it.");
    commit();
    renderSheet();
  },
  kidforget(b) {
    const [, key, t] = b.dataset.id.match(/^(\w+):([^]*)$/),
      K = tutSt().kid;
    K[key] = key === "style" ? "" : K[key].filter((x) => x !== t);
    ACT.kidno(b); // so IAm does not learn the same thing again
  },
  kidtell() {
    const t = document.getElementById("kidTell").value.trim();
    if (!t) return toast("Write something first");
    S.notes = [...(S.notes || []), { id: newId(), text: t, date: today }];
    smallWin();
    toast("Saved. We'll keep it in mind.");
    commit();
    renderSheet(true);
  },
  kidall() {
    ui.kidAll = true;
    renderSheet();
  },
  wkclose(b) {
    S.wkSeen = b.dataset.d;
    if (growAsks()) goalKeep("grow", { ...goalOf("grow"), seen: growAsks() }); // closing the note skips its question
    sfx("tap");
    commit();
  },
});
