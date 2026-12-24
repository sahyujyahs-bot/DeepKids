/* Today */
const OURS = (i) => !["event", "todo", "prep", "plan"].includes(i.kind);
const snzd = (i, date) => (S.snz?.[date + "|" + i.id] || 0) > nowMin();
const evPast = (i, date) => i.kind === "event" && !i.done && !i.anytime && date === today && i.at + i.dur <= nowMin();
function pastEvCard(items) {
  const P = items.filter((i) => evPast(i, today));
  if (!P.length) return "";
  return `<section class="card pastev"><span class="eyebrow">Did ${P.length > 1 ? "these" : "this"} happen?</span>${P.map((i) => `<div class="pastrow"><div><b>${esc(i.title)}</b><br><span class="xs muted">${clock(i.at)}${i.ev?.end ? "–" + clock(toMins(i.ev.end)) : ""} · ${esc(evShort(i.ev))}</span></div><div class="row"><button class="btn green sm" data-act="tlcheck" data-id="${i.id}" data-date="${today}">Yes, done</button><button class="btn line sm" data-act="evmiss" data-id="${esc(i.ev.id)}" data-date="${today}">Didn't happen</button></div></div>`).join("")}</section>`;
}
function ioptsView() {
  const { date, id } = ui.sheet,
    it = dayPlan(date).find((i) => i.id === id);
  if (!it) return `<p class="note">That's no longer on the plan.</p>`;
  const L = it.kind === "lesson",
    title = L ? chT(it.u) : it.title,
    day = date === today ? "today" : fmt(date);
  setSheetTitle(title);
  const a = (act, label, sub, cls = "line", extra = "") =>
    `<button class="iopt ${cls}" data-act="${act}" data-id="${it.id}" data-date="${date}" ${extra}><b>${label}</b>${sub ? `<span>${sub}</span>` : ""}</button>`;
  const started = L && stepState(it).some((x) => x.ok);
  let h = `<p class="sm muted">${L ? `${esc(SUBJ[it.s])} · ${lessonPos(it.u, it.n, it.tot)}${started ? " · started" : ""}` : esc(it.sub || "")}</p><div class="col" style="gap:10px">`;
  if (L && foundation(it.u))
    h += `<p class="xs muted">This is a Class ${foundation(it.u)} foundation unit, added so there are no gaps in the ideas. If ${esc(S.child || "your child")} already knows it, choose “Not today” and the plan moves on.</p>`;
  if (L) {
    h +=
      (date === today
        ? a("play", started ? "Keep going" : "Start the lesson", "Opens the step-by-step lesson", "green")
        : "") +
      a("iofin", "We already did it", `Marks this ${lessonWord(it.u)} done${date === today ? " now" : ""}`) +
      (date === today ? a("iosnz", "Later today", "Moves it out of the way for an hour") : "") +
      a(
        "skip",
        "Do it on the next lesson day",
        "Today's slot is freed; the chapter carries on next time",
        "line",
        `data-s="${it.s}"`,
      ) +
      a(
        "ioskip",
        "Skip this part",
        it.u.board === "unit"
          ? "It comes back on the next lesson day, and shows as skipped in the history"
          : `We move on to the next ${lessonWord(it.u)}. The chapter stays unfinished, in To finish, until this one is done`,
        "line warn",
      );
  } else {
    h +=
      (date === today
        ? it.kind === "warm"
          ? a("games", "Start the warm-up", "", "green")
          : it.kind === "refresh"
            ? a("refresh", "Play it", "", "green")
            : ""
        : "") +
      (it.kind === "refresh" ? "" : a("iodone", "We already did it", "")) +
      (date === today ? a("iosnz", "Later today", "Moves it out of the way for an hour") : "") +
      a("ioskipday", `Skip it ${day}`, "It comes back on another day");
  }
  return h + `</div>`;
}
// the top of Today: the time-of-day picture with the greeting and the day's line (who, which day, how much is done)
function todayHero(parts) {
  dayCheer();
  const st = streak(),
    bits = [...parts, ...(st > 1 ? [`<span class="streak" title="${st} days in a row">🔥 ${st} days</span>`] : [])];
  const sky = skyNow();
  return `<section class="thero ${sky}"><img src="${greetPic(sky)}" alt="">${seasonDrift()}<div class="therotxt"><h1>${greetWord()}${pname() ? ", " + esc(pname()) : ""}</h1><p>${bits.map((b) => `<span>${b}</span>`).join("")}</p></div></section>`;
}
function calHead(d) {
  return (TWOMQ.matches ? weekStrip(d) : calHead0(d)) + cancelNote(d);
}
function calHead0(d) {
  const lab =
      d === today
        ? "Today"
        : d === addDays(today, 1)
          ? "Tomorrow"
          : d === addDays(today, -1)
            ? "Yesterday"
            : parse(d).toLocaleDateString(undefined, { weekday: "long" }),
    sub = parse(d).toLocaleDateString(undefined, {
      weekday: d === today || Math.abs(parse(d) - parse(today)) < 2 * 864e5 ? "short" : undefined,
      day: "numeric",
      month: "short",
    });
  return `<div class="calhead"><button class="iconbtn sm" data-act="tday" data-d="-1" aria-label="Previous day">${icon("back")}</button><div class="calt"><b>${lab}</b><span class="xs muted">${sub}</span></div><button class="iconbtn sm" data-act="tday" data-d="1" aria-label="Next day">${icon("next")}</button>${d !== today ? `<button class="link xs" data-act="tday" data-d="0" style="margin-left:auto">Back to today</button>` : `<button class="link xs" data-act="quick" style="margin-left:auto">+ Add</button>`}</div>`;
}
function noLessonNote(d) {
  const wd = parse(d).getDay(),
    DN = ["Sundays", "Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays"],
    SD = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    on = S.subjects.filter((s) => daysOf(s).includes(wd));
  if (on.length) return `<p class="note">Nothing planned yet.</p>`;
  const nx = upcoming().find((x) => x.date > d),
    rng = (a) => {
      const o = [1, 2, 3, 4, 5, 6, 0].filter((x) => a.includes(x));
      return o.join() === "1,2,3,4,5" ? "Mon–Fri" : o.map((x) => SD[x]).join(", ");
    };
  return `<div class="note"><p><b>No lessons on ${DN[wd]}.</b> It's a free day in your plan.</p><ul class="sm" style="margin:6px 0;padding-left:18px">${S.subjects.map((s) => `<li>${esc(SUBJ[s])}: ${rng(daysOf(s))}</li>`).join("")}</ul>${nx ? `<p class="sm">Next lessons: ${esc(fmt(nx.date))}.</p>` : ""}<button class="link sm" data-act="plsheet" data-p="pace">Change lesson days</button></div>`;
}
function otherDay(d) {
  const items = dayPlan(d).filter(isTask),
    past = d < today,
    dn = items.filter((i) => i.done).length;
  return `<section class="sec cal">${calHead(d)}<p class="xs muted">${past ? `${dn} of ${items.length} done that day` : `${items.length} thing${items.length === 1 ? "" : "s"} planned`}</p>
   ${items.length ? `${daySplit(items, d, null)}` : past ? `<p class="note">Nothing was recorded that day.</p>` : noLessonNote(d)}
   ${past ? "" : `<button class="btn soft sm" data-act="quickday" data-d="${d}" style="margin-top:12px">+ Add a plan for this day</button>`}</section>`;
}
// under the item that is up next (or now): its main button, and a way to say it was already done, later or skipped
function upNextActions(it, a, isFocus) {
  const P = itemAction(it, a);
  if (it.kind === "event" && !it.done && !it.anytime && it.at > nowMin())
    P.splice(0, 2, `data-act="evcancel" data-id="${esc(it.ev.id)}" data-date="${today}"`, "Cancel for today");
  const main = P[0].includes("tlcheck")
      ? ""
      : `<button class="btn sm" ${P[0]}>${it.kind === "lesson" ? icon("play") : ""}${P[1]}</button>`,
    alt =
      isFocus && OURS(it) && it.kind !== "exps"
        ? `<button class="tactalt" data-act="iopts" ${a}>Already did it, later, or skip ›</button>`
        : "";
  return main || alt ? `<div class="tact">${main}${alt}</div>` : "";
}
function moreView() {
  setSheetTitle("More for today");
  const open = S.exps.filter((e) => !e.closed),
    li = learnItems().length;
  const oc = openCount(),
    row = (act, ic, label, sub, extra = "") =>
      `<button class="menurow" data-act="${act}" ${extra}><span class="mqi">${icon(ic)}</span><span><b>${label}</b><br><span class="xs muted">${sub}</span></span>${icon("next")}</button>`;
  let h = `${row("quizgo", "spark", "Quick quiz", "A few questions on what was learned")}${row("uploads", "plus", "Add photos", "Work samples and things made")}${row("lifeadd", "plus", "Something they did", "A class, cooking, a question")}${row("gotab", "prep", "Unfinished", oc ? oc + " open" : "All caught up", 'data-tab="week" data-seg="finish"')}${row("gotab", "play", "Up next", "Next chapters", 'data-tab="week" data-seg="next"')}<button class="menurow" data-act="learn">${youBlob("", "calm", 'width="40" height="40"')}<span><b>Parent prep</b><br><span class="xs muted">${li ? li + " things to read or have ready, today and tomorrow" : "What to read and have ready for today and tomorrow"}</span></span>${icon("next")}</button>`;
  h += `<button class="menurow" data-act="games">${blob("var(--gum)", 21, "wow", "", 'width="40" height="40"')}<span><b>Jokes and games</b><br><span class="xs muted">Word of the Day, True or False, Odd One Out</span></span>${icon("next")}</button>`;
  h += jokeCards(dayJokes());
  h += moreJG();
  const strm = strmOngoing(today);
  h += `<section class="card"><b class="heading">🌱 Daily check-ins</b><p class="xs muted">For experiments that take days, like seeds sprouting or crystals growing. Tick once a day and DeepKids counts the days.</p>${
    [
      ...strm.map(
        (e) =>
          `<div class="expi ${e.checks.includes(today) ? "done" : ""}" style="box-shadow:none;padding:6px 0"><span class="daybadge"><span><small>DAY</small>${e.day}</span></span><span style="min-width:0"><b class="subtitle">${esc(e.name)}</b><br><span class="xs muted">${esc(e.look)}</span></span><button class="ck" data-act="check" data-key="${esc(e.key)}" aria-label="Checked today: ${esc(e.name)}">${icon("check")}</button></div>`,
      ),
      ...open.map((e) => {
        const day = Math.round((parse(today) - parse(e.start)) / 864e5) + 1,
          c = e.checks.includes(today);
        return `<div class="expi ${c ? "done" : ""}" style="box-shadow:none;padding:6px 0"><span class="daybadge"><span><small>DAY</small>${day}</span></span><span style="min-width:0"><b class="subtitle">${esc(e.title)}</b><br><span class="xs muted"><button class="link xs" data-act="close" data-e="${e.id}">finish</button></span></span><button class="ck" data-act="check" data-e="${e.id}" aria-label="Checked today: ${esc(e.title)}">${icon("check")}</button></div>`;
      }),
    ].join("") || `<p class="sm"><b>Nothing running yet. Try one of these:</b></p>${ideasHtml()}`
  }<div class="row nowrap"><input class="inp" id="newExp" placeholder="Add your own" maxlength="80"><button class="btn sm" data-act="addexp">Add</button></div></section>`;
  h += `<button class="btn soft sm self-start" data-act="free">We explored something else</button>`;
  return h;
}
function focusOf(items, date) {
  if (date !== today) return null;
  const nm = nowMin(),
    d = daySettings(date),
    real = items.filter((i) => isTask(i) && !i.done && !snzd(i, date) && !evPast(i, date));
  if (!real.length) return null;
  const pm = real.find((i) => i.id === "pm");
  if (pm && nm >= toMins(d.eveAt) - 30) return pm;
  const R = real.filter((i) => i.id !== "pm");
  const now = R.find((i) => !i.anytime && i.at <= nm && nm < i.at + i.dur);
  if (now) return now;
  const next = R.filter((i) => !i.anytime && i.at > nm),
    missed = R.filter((i) => OURS(i) && !i.anytime && i.at + i.dur <= nm);
  if (missed.length && !(next[0] && next[0].at - nm <= 15)) return missed[0];
  return next[0] || missed[0] || R.find((i) => i.anytime && OURS(i)) || R.find((i) => i.anytime) || pm || null;
}
const isMissed = (it, date) =>
  date === today && !it.done && !it.anytime && OURS(it) && isTask(it) && !snzd(it, date) && it.at + it.dur < nowMin();
// has the family begun this lesson? (a unit keeps its own place; a chapter keeps its ticked steps)
const lessonStarted = (it) =>
  it.u.board === "unit" ? fxProgress(it.u.c.unit).started : stepState(it).some((x) => x.ok);
const lessonLabel = (it) => (lessonStarted(it) ? "Continue lesson" : "Start lesson");
// the main thing to do with an item: [the button's attributes, its label]
function itemAction(it, a) {
  return (
    {
      lesson: [`data-act="play" ${a}`, it.kind === "lesson" ? lessonLabel(it) : ""],
      prep: [it.id === "pm" ? `data-act="night"` : `data-act="tlopen" ${a}`, "Open the checklist"],
      warm: [`data-act="games"`, "Start the warm-up"],
      plan: [`data-act="quickplan"`, "Open the Planner"],
      paper: [`data-act="paper" data-p="${it.p?.id}"`, "Read it together"],
      exps: [`data-act="tlcheck" ${a}`, "Checked them all"],
      refresh: [`data-act="refresh" data-date="${today}"`, "Play it"],
      finish: [`data-act="tofinish"`, "Open the list"],
      project: [it.pj?.open || "", it.pj?.state === "going" ? "Continue the project" : "Start the project"],
      mynote: [
        `data-act="${it.unit ? "mbunit" : "chapter"}" data-k="${it.mk}"`,
        it.unit ? "Open the unit" : "Open your notes",
      ],
    }[it.kind] || [`data-act="tlcheck" ${a}`, "Done"]
  );
}
// upNext: the card already shows its main button, so the detail does not repeat it
function itemDetail(it, date, upNext) {
  const isT = date === today;
  if (it.kind === "refresh")
    return `<p class="sm" style="font-weight:700">${esc(it.rf.title)}</p><p class="xs muted">About ${it.dur} minutes, going back over ${(it.rf.topics || []).length ? esc(it.rf.topics.map((t) => chT(unitByK(t.k)) || t.k).join(", ")) : "past lessons"} with quick questions${it.rf.sub ? " · " + esc(it.rf.sub) : ""}.</p><div class="row"><button class="btn sm" data-act="refresh" data-date="${date}">${icon("play")}Play it</button></div>`;
  if (it.kind === "plan")
    return `<p class="sm" style="font-weight:700">${esc(it.sub)}</p><div class="row"><button class="btn sm" data-act="quickplan">Open the Planner</button></div>`;
  if (it.kind === "lesson") {
    // the same thing needed by two parts of the lesson is listed once
    const seen = new Set(),
      prep = prepFor(it.u, it.n, it.tot).filter((p) => {
        const k = shopKey(p.task.replace(/^(Gather|Get):? /, ""));
        return p.lead === 0 && !seen.has(k) && seen.add(k);
      });
    const P = it.u.board === "unit" ? fxProgress(it.u.c.unit) : null;
    return `${P ? `<p class="sm muted dhead">${P.started ? `${P.done} of ${P.parts} parts done` : "Not started yet"}</p>` : ""}
    ${prep.length ? `<div class="sm"><b>Have ready</b><ul class="haveready">${prep.map((p) => `<li>${esc(p.task.replace(/^(Gather|Get):? /, "").replace(/ \(\d+\)$/, ""))}</li>`).join("")}</ul></div>` : ""}
    <div class="row">${isT && it.done ? `<button class="btn sm" data-act="play" data-id="${it.id}">Open it</button>` : ""}${!it.done && !it.bonus ? `<button class="btn soft sm" data-act="swap" data-s="${it.s}">Swap topic</button>` : ""}${isT && !it.done ? (it.bonus ? `<button class="btn line sm" data-act="less" data-s="${it.s}">Not now</button>` : `<button class="btn line sm" data-act="skip" data-s="${it.s}">Not today</button>`) : ""}</div>`;
  }
  if (it.kind === "prep") {
    const more = it.prep.length - 4;
    return `${it.taught?.length ? `<p class="sm">🎓 ${esc(it.taught.map((w) => w.title).join(", "))}: open the prep to give it a listen.</p>` : ""}<div class="col" style="gap:0">${it.prep
      .slice(0, 4)
      .map(
        (p) =>
          `<div class="taskrow ${prepGot(p) ? "done" : ""}"><button class="ckb" data-act="prep" data-id="${p.id}" aria-pressed="${prepGot(p)}" aria-label="Ready: ${esc(p.task)}">${icon("check")}</button><div><b>${esc(p.task)}</b><p class="xs muted">${p.early ? `Needed ${fmt(p.x.date)} · ` : ""}${SUBJ[p.x.subj]} · ${esc(p.x.u.title)} · from ${esc(p.where)}</p></div></div>`,
      )
      .join(
        "",
      )}</div><div class="row">${it.id === "pm" ? `${more > 0 ? `<button class="btn soft sm" data-act="tlopen" data-id="${it.id}" data-date="${date}">See all ${it.prep.length}</button>` : ""}<button class="btn" data-act="night">Get ready for tomorrow</button>` : `<button class="btn soft sm" data-act="tlopen" data-id="${it.id}" data-date="${date}">${more > 0 ? `See all ${it.prep.length}` : "Parent guides"}</button>`}</div>`;
  }
  if (it.kind === "warm") {
    const j = dayJokes()[0];
    return `${j ? `<div class="ask"><span class="eyebrow">Joke 1</span>${esc(j[0])} <i>${esc(j[1])}</i></div>` : ""}${upNext ? "" : `<div class="row"><button class="btn" data-act="games">Jokes and games</button></div>`}`;
  }
  if (it.kind === "exps")
    return `<div class="col" style="gap:16px">${[
      ...S.exps.filter((e) => !e.closed && e.start <= date),
      ...ongoingNow(date),
    ]
      .map((e) => {
        const day = e.day || Math.round((parse(date) - parse(e.start)) / 864e5) + 1,
          did = e.checks.includes(date),
          look = e.look || "Look at it, then draw or write down what has changed since yesterday.";
        return `<div class="col" style="gap:6px"><span><b class="sm">${esc(e.name || e.title)}</b><span class="xs muted"> · day ${day}${e.of ? " of " + e.of : ""}</span></span><span class="sm">What to do today: ${esc(look)}</span><div class="row">${e.open ? `<button class="btn line sm" ${e.open}>Open the project</button>` : ""}<button class="btn sm ${did ? "soft" : ""}" data-act="check" data-date="${date}" ${e.key ? `data-key="${esc(e.key)}"` : `data-e="${e.id}"`}>${did ? "Checked ✓" : "I checked it"}</button></div></div>`;
      })
      .join("")}</div>`;
  if (it.kind === "event") {
    const e = it.ev;
    return `<p class="sm" style="font-weight:700">${clock(toMins(e.start))} to ${clock(toMins(e.end))} · ${ROLE[e.kind === "outing" ? "out" : e.who]}${e.rep === "weekly" ? " · every " + e.days.map((d) => DAYN[d]).join(", ") : ""}${e.note ? " · " + esc(e.note) : ""}</p><div class="row">${it.done || S.tl[date + "|" + it.id] === "missed" ? "" : `<button class="btn line sm" data-act="evmiss" data-id="${esc(e.id)}" data-date="${date}">Didn't go ${isT ? "today" : "this day"}</button>`}<button class="link xs" data-act="delev" data-e="${e.id}">${e.rep === "weekly" ? "Stop this for good" : "Remove it"}</button></div>`;
  }
  if (it.kind === "todo")
    return `<p class="sm" style="font-weight:700">${esc(it.sub)}</p><div class="row"><button class="btn soft sm" data-act="todomove" data-t="${it.td.id}">Move to tomorrow</button><button class="btn line sm" data-act="tododel" data-t="${it.td.id}">Remove</button></div>`;
  // anything else: what it is, and its main button
  const A = itemAction(it, `data-id="${it.id}" data-date="${date}"`);
  return `${it.sub ? `<p class="sm" style="font-weight:700">${esc(it.sub)}</p>` : ""}${upNext ? "" : `<div class="row"><button class="btn sm" ${A[0]}>${it.done ? "Done ✓" : A[1]}</button></div>`}`;
}
// each row's picture: a lesson shows its unit's picture (or its subject's), a research paper its cover, some kinds one
// of the founder's drawings; the rest keep an icon until they have an illustration that fits
const DAYPIC = {
  prep: "prep",
  warm: "jokes",
  finish: "finish",
  project: "science",
  exps: "science",
  paper: "science",
  refresh: "refresh",
  shelf: "other",
  mynote: "other",
  other: "other",
  habit: "other",
};
const DAYICON = { todo: "prep", plan: "week", event: "event" };
// a calendar entry or shelf item shows the drawing for what it is: a sport, a tuition or class, or a game
const evPic = (title) =>
  SPORTW.test(title) ? "sport" : TUITIONW.test(title) ? "tuition" : GAMEW.test(title) ? "games" : "";
function dayPic(it) {
  const img = (src, cls = "") => `<span class="ic pic ${cls}"><img src="${esc(src)}" alt="" loading="lazy"></span>`;
  if (it.kind === "lesson") return img(lessonPic(it.u));
  if (it.kind === "paper" && it.p?.cover?.src) return img(it.p.cover.src);
  const own = it.kind === "event" || it.kind === "shelf" ? evPic(it.title) : "";
  if (own) return img(`media/ui/day-${own}.webp`, "draw");
  if (it.pic) return img(`media/ui/${it.pic}.webp`, "draw");
  if (DAYPIC[it.kind]) return img(`media/ui/day-${DAYPIC[it.kind]}.webp`, "draw");
  return `<span class="ic">${icon(DAYICON[it.kind] || "spark")}</span>`;
}
// a unit from an earlier class than the one the family chose: the plan adds it so there are no gaps in the ideas
const foundation = (u) => (u?.level && S.levels?.[u.subj] && u.level < S.levels[u.subj] ? u.level : 0);
// a lesson's last finished part and its next one, for its row on the day
function lessonLines(it) {
  if (it.u.board === "unit") {
    const P = fxProgress(it.u.c.unit),
      show = (p) => (p ? (fxKC(p.kind)[0] === p.title ? p.title : `${fxKC(p.kind)[0]}: ${p.title}`) : "");
    return { last: show(P.last), next: show(P.next) };
  }
  const st = stepState(it),
    ok = st.filter((x) => x.ok);
  return { last: ok.length ? ok[ok.length - 1].title : "", next: st.find((x) => !x.ok)?.title || "" };
}
// the colour of a row that is not a lesson: one for each kind of thing, so a day reads at a glance; things the family adds
// (a class, a sport, a game) take the colour of what they are
function kindClass(it) {
  if (it.kind === "event" || it.kind === "shelf") return "k-" + (evPic(it.title) || "event");
  return DAYKIND.has(it.kind) ? "k-" + it.kind : "r-" + it.who;
}
const DAYKIND = new Set(["prep", "warm", "refresh", "finish", "project", "exps", "paper", "todo", "mynote", "habit"]);
/* Today with room to spare: the day stays as a list, and the thing chosen in it (else what is up next) opens beside it */
function daySplit(items, date, focus) {
  const now = items.find((i) => i.id === ui.tsel) || focus || items.find((i) => !i.done) || items[0],
    drag = date === today ? " daydrag" : "";
  if (!TWOMQ.matches) return `<div class="tt compact${drag}">${items.map((i) => tRow(i, date, focus)).join("")}</div>`;
  return `<div class="daysplit"><div class="tt compact${drag}">${items.map((i) => tRow(i, date, focus, now)).join("")}</div>${dayPane(now, date, now === focus)}</div>`;
}
// what is left of a lesson's path that fits today: [title, minutes, colour]
function dayParts(it) {
  if (it.u.board !== "unit")
    return stepState(it)
      .filter((x) => !x.ok)
      .map((x) => [x.title, x.mins, "var(--c)"]);
  const u = { id: it.u.c.unit },
    P = (DATA.units[u.id]?.parts || []).map(([id, title, kind, mins]) => ({ id, title, kind, mins }));
  return fxTodayParts(
    u,
    fxTabOrder(u, P, "main").map((i) => P[i]),
  ).map((s) => [s.title, s.mins, fxKC(s.kind)[2]]);
}
function dayPane(it, date, isFocus) {
  const live = date === today && !it.done,
    a = `data-id="${it.id}" data-date="${date}"`,
    les = it.kind === "lesson",
    parts = les && !it.done ? dayParts(it) : [],
    gist = les && it.u.board === "unit" ? DATA.units[it.u.c.unit]?.summary?.text : "",
    why = les && !it.done ? whyNext(it.u) : "",
    tags = les
      ? [
          SUBJ[it.s],
          it.n && lessonPos(it.u, it.n, it.tot),
          foundation(it.u) && `Foundation · Class ${foundation(it.u)}`,
        ]
      : [it.kind !== "event" && ROLE[it.who]];
  return `<section class="daypane ${les ? subjClass(it.s) : kindClass(it)}" aria-live="polite">${les ? coverPic(it.u) : dayPic(it)}<div class="ltags">${[
    ...tags,
    !it.loose && mins(it.dur / 60),
    it.anytime ? "Any time" : it.done ? "Done" : clock(it.at),
  ]
    .filter(Boolean)
    .map((x) => `<span class="stag soft">${esc(x)}</span>`)
    .join(
      "",
    )}</div><h2>${esc(les ? chT(it.u) : it.title)}</h2>${les && goalHas(it.u) ? goalMark(`For your goal: ${esc(goalOf("learn").name)}`) : it.kind === "habit" ? goalMark("Your habit") : ""}${gist ? `<p>${esc(gist)}</p>` : ""}${why ? `<p class="sm muted">Why this one: ${esc(why)}</p>` : ""}${live ? upNextActions(it, a, isFocus) : les && date !== today ? `<button class="btn soft sm self-start" data-act="chapter" data-k="${esc(it.u.k)}">Look inside</button>` : ""}${parts.length ? `<div class="dparts"><h3>${date === today ? "In today's part" : "What it holds"}</h3><ol>${parts.map(([t, m, c]) => `<li style="--kc:${c}"><span>${esc(t)}</span><em>${m} min</em></li>`).join("")}</ol></div>` : ""}<div class="tdet">${itemDetail(it, date, live)}</div></section>`;
}
// the week across the top of a wide Today: a tap goes to that day
function weekStrip(d) {
  const mon = addDays(d, -((parse(d).getDay() + 6) % 7));
  return `<div class="calhead wkstrip"><button class="iconbtn sm" data-act="tday" data-d="-7" aria-label="The week before">${icon("back")}</button>${[
    ...Array(7),
  ]
    .map((_, i) => {
      const x = addDays(mon, i),
        L = dayPlan(x).filter((t) => t.kind === "lesson"),
        go = Math.round((parse(x) - parse(d)) / 864e5);
      return `<button class="plain wkd${x === today ? " today" : ""}" aria-pressed="${x === d}" data-act="tday" data-d="${go}" ${x === d ? "disabled" : ""}><small>${parse(x).toLocaleDateString("en-IN", { weekday: "short" })}</small><b>${parse(x).getDate()}</b><span class="beads">${L.map((t) => `<i class="${subjClass(t.s)}${t.done ? " ok" : ""}"></i>`).join("")}</span></button>`;
    })
    .join(
      "",
    )}<button class="iconbtn sm" data-act="tday" data-d="7" aria-label="The week after">${icon("next")}</button>${d === today ? `<button class="link xs" data-act="quick">+ Add</button>` : `<button class="link xs" data-act="tday" data-d="0">Back to today</button>`}</div>`;
}
// `pane` is the thing open beside the list on a wide screen; the row itself then never unfolds
function tRow(it, date, focus, pane) {
  const col = it.kind === "lesson" ? subjClass(it.s) : kindClass(it),
    [hh, ap] = it.anytime ? ["Any", "time"] : it.done && it.doneNoTime ? ["Done", ""] : clock(it.at).split(" ");
  if (it.kind === "brk" || it.kind === "rest")
    return `<div class="tr brk ${it.kind === "rest" ? "rest " + col : ""}"><span class="t num">${hh}<small>${ap}</small></span><span class="brkline">${esc(it.title)} · ${mins(it.dur / 60)}</span></div>`;
  const open = !pane && !!ui.open[it.id],
    missed = isMissed(it, date) && it !== focus,
    a = `data-id="${it.id}" data-date="${date}"`;
  const late = isMissed(it, date),
    tag =
      it === focus
        ? late
          ? `<span class="tag now">Pending</span>`
          : `<span class="tag now">${date === today && !it.anytime && it.at <= nowMin() && nowMin() < it.at + it.dur ? "Now" : "Up next"}</span>`
        : evPast(it, date)
          ? `<span class="tag miss">Did it happen?</span>`
          : snzd(it, date)
            ? `<span class="tag">Later today</span>`
            : missed
              ? `<span class="tag miss">Pending</span>`
              : "";
  const drag = date === today && !it.done && !it.anytime && DAYMOVE.has(it.kind),
    L = it.kind === "lesson" ? lessonLines(it) : null,
    why = L && !it.done ? whyNext(it.u) : "",
    mid = L
      ? `<div class="lmid" role="button" tabindex="0" data-act="topen" data-id="${it.id}" aria-expanded="${open}"><div class="ltags"><span class="stag">${esc(SUBJ[it.s])}</span>${it.n ? `<span class="stag soft">${lessonPos(it.u, it.n, it.tot)}</span>` : ""}${foundation(it.u) ? `<span class="stag soft">Foundation · Class ${foundation(it.u)}</span>` : ""}<span class="stag soft">${mins(it.dur / 60)}</span>${tag}</div><button class="m plain" data-act="topen" data-id="${it.id}" aria-expanded="${open}"><b>${esc(chT(it.u))}</b></button>${goalHas(it.u) ? goalMark("For your goal") : ""}${why ? `<p class="xs muted">${esc(why)}</p>` : ""}${!open ? "" : it.done ? `<p class="lline"><b>Done</b> ${it.doneAt != null ? "at " + clock(it.doneAt) : "today"}</p>` : `${L.last ? `<p class="lline"><b>Last done</b> ${esc(L.last)}</p>` : ""}${L.next ? `<p class="lline"><b>Next up</b> ${esc(L.next)}</p>` : ""}`}</div>`
      : "";
  const upNext =
    !pane && (it === focus ? it.kind !== "lesson" || open : it.kind === "lesson" && open) && date === today && !it.done;
  return `<div class="tr ${col} ${it.done ? "done" : ""} ${it === focus ? "focus" : ""} ${missed ? "missed" : ""} ${it === pane ? "sel" : ""}" data-r="${esc(it.id)}"><span class="t num">${drag ? `<span class="dh" aria-label="Drag to change the order">⠿</span>` : ""}${hh}<small>${ap}</small></span><div class="tcard">${dayPic(it)}${mid}${L ? "" : `<button class="m plain" data-act="topen" data-id="${it.id}" aria-expanded="${open}"><b>${esc(it.kind === "lesson" ? chT(it.u) : it.title)}</b>${it.kind === "habit" ? goalMark("Your habit") : ""}<span>${tag}${it.kind === "lesson" ? SUBJ[it.s] + " · " + (it.n ? lessonPos(it.u, it.n, it.tot) + " · " : "") : ""}${S.tl[date + "|" + it.id] === "skip" ? "skipped today" : S.tl[date + "|" + it.id] === "missed" ? "didn't happen" : it.skipped ? "skipped" : it.done && it.doneAt != null ? "done at " + clock(it.doneAt) : it.done && it.doneNoTime ? "done, time not recorded" : it.kind === "event" && it.ev ? evShort(it.ev) : it.kind === "exps" ? esc(it.sub) : esc(ROLE[it.who]) + (it.loose ? "" : " · " + mins(it.dur / 60))}</span></button>`}${(() => {
    const ck = `<button class="ck" data-act="tlcheck" ${a} aria-label="${it.done ? "Done. Tap to mark not done" : "Mark done"}: ${esc(it.title)}" title="${it.done ? "Done. Tap to mark not done" : "Mark done"}">${icon("check")}</button>`;
    return it.kind === "lesson" && it.u?.k
      ? `<span class="tcend">${likeBtn(it.u.k, chT(it.u), "inkheart")}${ck}</span>`
      : ck;
  })()}${upNext ? upNextActions(it, a, it === focus) : ""}${open ? `<div class="tdet">${itemDetail(it, date, upNext)}</div>` : ""}</div></div>`;
}
function timeline(date) {
  const items = dayPlan(date),
    f = focusOf(items, date);
  return items.length
    ? `<div class="tt compact">${items.map((i) => tRow(i, date, f)).join("")}</div>`
    : `<p class="note">${date < today ? "Nothing recorded for this day." : "Nothing planned for this day yet."}</p>`;
}
const tomorrow = () => addDays(today, 1);
function nightItems() {
  const seen = new Set(),
    out = [];
  [...prepBlock(today, "pm"), ...prepBlock(tomorrow(), "am").filter((p) => p.lead === 0)].forEach((p) => {
    if (!seen.has(p.id)) {
      seen.add(p.id);
      out.push(p);
    }
  });
  return out;
}
const nightDue = () => {
  const its = nightItems();
  return (
    S.setup &&
    !(S.night || {})[today] &&
    nowMin() >= toMins(dayDefaults().eveAt) &&
    (its.length > 0 || dayPlan(tomorrow()).some((i) => i.kind === "lesson"))
  );
};
const greetWord = () => {
  const h = new Date().getHours();
  return h < 12 ? "Good morning" : h < 17 ? "Good afternoon" : "Good evening";
};
// Today's picture follows the sun, all drawn by the founder: climbing the tree in the morning sun, the fruit tree with friends,
// dancing under the night star. Dawn, late afternoon and dusk colour the day's picture
function skyNow() {
  const h = new Date().getHours();
  return h < 5 || h >= 19 ? "night" : h < 8 ? "dawn" : h < 16 ? "day" : h < 18 ? "gold" : "dusk";
}
const greetPic = (sky) => `media/ui/greet-${sky === "night" ? "night" : "day"}.jpg`;
// India's six seasons, two months each, drift over the picture: blossom, summer dust, rain, kash-grass seeds, leaves, mist
const RITU = ["shishir", "vasant", "grishma", "varsha", "sharad", "hemant"];
const rituNow = () => RITU[Math.floor(new Date().getMonth() / 2)];
const seasonDrift = () =>
  `<span class="season ${rituNow()}" aria-hidden="true">${Array.from({ length: 14 }, (_, i) => `<i style="--x:${(i * 37) % 100}%;--w:${(i * 53) % 10}"></i>`).join("")}</span>`;
function nightView() {
  const tm = tomorrow(),
    its = nightItems(),
    dn = its.filter(prepGot).length,
    tp = dayPlan(tm).filter(isTask),
    d = daySettings(tm),
    al = S.alarm || { on: false, time: "06:30" };
  setSheetTitle("Tomorrow · " + fmt(tm));
  return `<section class="card r-you tint"><div class="sech"><h3>Things to get ready</h3><span class="pill">${dn} of ${its.length}</span></div>${its.length ? `<div class="col" style="gap:0">${its.map((p) => `<div class="taskrow ${prepGot(p) ? "done" : ""}"><button class="ckb" data-act="prep" data-id="${p.id}" aria-pressed="${prepGot(p)}" aria-label="Ready: ${esc(p.task)}">${icon("check")}</button><div><b>${esc(p.task)}</b><p class="xs muted">${SUBJ[p.x.subj]} · ${esc(p.x.u.title)} · from ${esc(p.where)}</p></div></div>`).join("")}</div>` : `<p class="note">Nothing to get ready tonight.</p>`}</section>
   <section class="card"><h3 class="heading">Tomorrow's plan</h3>${tp.length ? tp.map((i) => `<div class="row sm ${i.kind === "lesson" ? subjClass(i.s) : "r-" + i.who}" style="flex-wrap:nowrap;font-weight:700"><span class="dotc"></span><span class="muted num" style="min-width:64px">${i.anytime ? "Any time" : clock(i.at)}</span><span>${esc(i.kind === "lesson" ? SUBJ[i.s] + ": " + i.u.title : i.title)}</span></div>`).join("") : `<p class="note">Nothing planned yet.</p>`}</section>
   <section class="card"><h3 class="heading">Your morning</h3><div class="fgrid"><div class="field"><label for="nWake">I'll wake up at</label><input class="inp" id="nWake" type="time" value="${d.wake}" data-over="${tm}" data-of="wake"></div><div class="field"><label for="nStart">Start learning with ${esc(S.child || "my child")} at</label><input class="inp" id="nStart" type="time" value="${d.start}" data-over="${tm}"></div></div>
     <label class="toggle" style="box-shadow:none;padding:0"><input type="checkbox" id="nAlarm" ${al.on ? "checked" : ""} data-alarm="on"><span><b class="subtitle">Wake-up alarm</b><br><span class="xs muted">Rings only while DeepKids is open on this phone. For a sure wake-up, also set your phone's alarm for ${clock(toMins(al.time))}.</span></span></label></section>
   <section class="card"><h3 class="heading">Any other plans tomorrow?</h3>${quickAdd(tm)}</section>
   <button class="btn green" data-act="nightdone">${icon("check")}${(S.night || {})[today] ? "Tomorrow is ready" : "All set for tomorrow"}</button>`;
}
// Add by hand: pick what it is, fill in only what that kind needs, and it goes where it does its job
const ADDK = [
  ["class", "🏸", "Class", "Swimming, Science tuition, tabla"],
  ["interest", "💡", "Interest", "Dinosaurs, stitching, space"],
  ["todo", "✅", "To-do", "Buy chart paper"],
  ["outing", "🚌", "Outing or plan", "Zoo trip, cousin's wedding", "Outing"],
  ["did", "🧺", "Something they did", "Made rotis, planted beans", "They did"],
  ["went", "📍", "Place they went", "Planetarium, the beach", "Went to"],
  ["remind", "⏰", "Reminder", "Pay the tuition fees"],
  ["rest", "🍽️", "Rest or meal", "Lunch, nap, quiet time", "Rest, meal"],
  ["other", "🩺", "Appointment", "Dentist, parent-teacher meet"],
  ["have", "📚", "Something we own", "Microscope, Lego, Tinkle comics", "We own"],
];
const ADDJOB = {
  class: "It goes on the calendar every week. Mark it done on Today and the hours build up as a skill.",
  interest: "Kept for your child, linked to topics you can add to the plan. Not put on the calendar.",
  todo: "It shows on that day's list on Today.",
  outing:
    "It goes on the calendar, once or every weekend. Afterwards DeepKids asks how it went and counts it as learning.",
  did: "Counted as learning: linked to the topics it teaches, in hours, in History and on the transcript.",
  went: "Counted as learning: linked to the topics it teaches, in hours, in History and on the transcript.",
  remind: "It shows on Today at that time.",
  rest: "A routine on the calendar. Lessons are planned around it.",
  other: "It goes on the calendar, and lessons fit around it.",
  have: "It goes on HomeShelf, in the Library, and shows up next to the lessons it fits. Separate several with commas.",
};
// the kind chosen in Add by hand, with who and how often it repeats (the kind's own default until changed)
function qaPick() {
  const kd = ui.qkind || "class",
    repeats = ["class", "outing", "remind", "rest", "other"].includes(kd);
  return {
    kd,
    repeats,
    w: ui.qwho || (kd === "class" ? "kid" : kd === "remind" || kd === "other" ? "you" : "both"),
    r: repeats ? ui.qrep || (kd === "class" ? "pick" : kd === "rest" ? "daily" : "once") : "once",
  };
}
// keeps what was typed in Add by hand while a chip re-draws the form
function qaKeep(b) {
  const f = b.closest(".addbox");
  if (f) ui.qdraft = Object.fromEntries(["t", "s", "e", "d"].map((k) => [k, f.querySelector("#qa-" + k)?.value]));
}
// the kind chosen in the Plan screen's list: keep what was typed, show that kind's form
function qaSetKind(sel) {
  qaKeep(sel);
  ui.qkind = sel.value;
  ui.qrep = ui.qwho = null;
  ui.qdays = [];
  sfx("tap");
  render();
  if (sheet.open) renderSheet();
}
function quickAdd(date, one) {
  const Q = ui.qdraft || {},
    { kd, repeats, w, r } = qaPick(),
    K = ADDK.find((x) => x[0] === kd),
    days = ui.qdays || [],
    timed = ["class", "outing", "remind", "rest", "other"].includes(kd),
    dated = !["interest", "have"].includes(kd) && !(repeats && r !== "once"),
    life = kd === "did" || kd === "went";
  return `<div class="addbox">
   ${one ? "" : `<label class="sm" for="qkindSel"><b>What are you adding?</b></label><select class="inp" id="qkindSel">${ADDK.map(([k, e, n]) => `<option value="${k}"${kd === k ? " selected" : ""}>${e} ${n}</option>`).join("")}</select>`}
   <div class="addform"><label class="sm" for="qa-t"><b>${K[2]}</b></label><input class="inp" id="qa-t" maxlength="${kd === "have" ? 300 : 80}" value="${esc(Q.t || "")}" placeholder="${esc(K[3])}">
   ${
     timed
       ? `<div class="whos">${[
           ["kid", S.child ? esc(S.child) + "'s" : "Child's"],
           ["you", "Mine"],
           ["both", "Together"],
         ]
           .map(
             ([k, n]) => `<button type="button" aria-pressed="${w === k}" data-act="qwho" data-w="${k}">${n}</button>`,
           )
           .join("")}</div>`
       : ""
   }
   ${
     repeats
       ? `<div class="row chips">${Object.entries(QREP)
           .map(
             ([k, [n]]) =>
               `<button type="button" class="chip" aria-pressed="${r === k}" data-act="qrep" data-r="${k}">${n}</button>`,
           )
           .join(
             "",
           )}</div>${r === "pick" ? `<div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button type="button" aria-pressed="${days.includes(d)}" data-act="qday" data-d="${d}">${DAYN[d]}</button>`).join("")}</div>` : ""}`
       : ""
   }
   <div class="addrow">${dated ? `<label class="sm">${life ? "When" : "On"} <input class="inp" id="qa-d" type="date" value="${Q.d || date}" ${life ? `max="${today}"` : ""}></label>` : ""}${timed ? `<label class="sm">${kd === "remind" ? "At" : "From"} <input class="inp" id="qa-s" type="time" value="${Q.s || ""}"></label>${kd === "remind" ? "" : `<label class="sm">to <input class="inp" id="qa-e" type="time" value="${Q.e || ""}"></label>`}` : ""}${life ? `<label class="sm">How long <select class="inp" id="qa-m">${[0, 15, 30, 45, 60, 90, 120, 180].map((x) => `<option value="${x}" ${x === 30 ? "selected" : ""}>${x ? hmin(x) : "Not timed"}</option>`).join("")}</select></label>` : ""}</div>
   <button class="btn" data-act="qaddq">Add ${K[2].toLowerCase()}</button><p class="xs muted">${ADDJOB[kd]}</p></div></div>`;
}
// saves what Add by hand describes, each kind where it does its job
function quickSave(root) {
  const g = (q) => root?.querySelector(q)?.value || "",
    t = g("#qa-t").trim(),
    s = g("#qa-s"),
    e = g("#qa-e"),
    d = g("#qa-d") || today,
    { kd, w, r } = qaPick(),
    days = r === "pick" ? ui.qdays || [] : QREP[r][1] || [],
    id = newId(),
    no = (m) => (sfx("no"), toast(m));
  if (!t) return no("Write what it is first");
  if (kd === "interest") {
    const x = addInterest(t);
    if (x) openSheet({ mode: "interest", id: x.id });
    else toast(`${t} is already one of the interests`);
  } else if (kd === "have") {
    const L = invLocal(t);
    S.inv = [
      ...(S.inv || []),
      ...L.map((x) => ({
        id: newId(),
        name: x.name,
        cat: x.cat,
        note: "",
        from: "told",
      })),
    ];
    toast(
      L.length === 1
        ? `${L[0].name} added to HomeShelf, in the Library`
        : `${L.length} things added to HomeShelf, in the Library`,
    );
  } else if (kd === "did" || kd === "went") {
    ui.qdraft = null;
    lifeRecord({ kind: kd, title: t, date: d > today ? today : d, mins: +g("#qa-m") || 0 });
    clearIn("qa-t");
    return true;
  } else if (kd === "todo") {
    S.todos = [...(S.todos || []), { id, title: t, who: "you", date: d, note: "", done: false }];
    toast("To-do added for " + fmt(d));
  } else {
    if (r !== "once" && !s) return no("Add the time, for something that repeats");
    if (r === "pick" && !days.length) return no("Pick the days");
    const end = s ? (e && toMins(e) > toMins(s) ? e : clock24(toMins(s) + (kd === "remind" ? 15 : 60))) : null,
      title = kd === "remind" ? "⏰ " + t : t,
      kind = kd === "remind" ? "other" : kd;
    // the same thing twice is one thing: a weekly class, or one on the same day, with the same name and time
    const dup = (S.events || []).find(
      (x) =>
        x.title.toLowerCase() === title.toLowerCase() &&
        (x.start || "") === (s || "") &&
        (x.rep === "weekly" ? r !== "once" || x.days.includes(parse(d).getDay()) : r === "once" && x.date === d),
    );
    if (dup) return no(`${t} is already in your plan`);
    S.events = [
      ...(S.events || []),
      r === "once"
        ? { id, title, kind, who: w, start: s || null, end, rep: "once", date: d, days: [], from: today, note: "" }
        : { id, title, kind, who: w, start: s, end, rep: "weekly", days: [...days].sort(), from: today, note: "" },
    ];
    toast(
      r === "once"
        ? `${t}: ${fmt(d)}${s ? ", " + clock(toMins(s)) : ""}`
        : `${t}: ${days.length === 7 ? "every day" : days.map((x) => DAYN[x]).join(", ")}, ${clock(toMins(s))}`,
    );
  }
  sfx("ok");
  ui.qdays = [];
  ui.qdraft = null;
  commit();
  ["qa-t", "qa-s", "qa-e"].forEach(clearIn);
  return true;
}
// Add from Today: a sheet that first lists the kinds, then shows only the form of the one chosen
function qaddView() {
  const k = ui.sheet.kind;
  if (!k) {
    setSheetTitle("Add to today");
    return `<div class="addlist">${ADDK.map(([id, e, n, ex]) => `<button type="button" class="addpick" data-act="addkind" data-k="${id}"><span class="e">${e}</span><span class="m"><b>${n}</b><span class="xs muted">${ex}</span></span></button>`).join("")}</div>`;
  }
  setSheetTitle("Add " + ADDK.find((x) => x[0] === k)[2].toLowerCase());
  return `<button type="button" class="link sm" data-act="qback">‹ All kinds</button>${quickAdd(today, true)}`;
}
function parentView() {
  const p = S.parent || {};
  setSheetTitle("About you");
  return `<section class="card r-you tint" style="text-align:center;justify-items:center">${youBlob("bob", "happy", 'width="90" height="90"')}<h2 class="heading">DeepKids is your planning partner</h2><p class="sm muted">It plans your mornings, evenings and the lessons in between. A few things about you help it plan better.</p></section>
   <section class="card pform"><div class="field"><label for="pName">What should we call you?</label><input class="inp" id="pName" maxlength="40" value="${esc(p.name || pname())}" placeholder="Your name"></div>
   <div class="field"><label for="pLang">Languages spoken at home</label><input class="inp" id="pLang" maxlength="80" value="${esc(p.langs || "")}" placeholder="Tamil, English"></div>
   ${dayTimesCard()}
   <button class="btn" data-act="psave"${ui.dg || ui.pdirty ? "" : " disabled"}>Save</button></section>`;
}
function offers() {
  return S.subjects
    .filter((s) => !ui.more[s])
    .map((s) => ({ s, nx: nextUp(s) }))
    .filter((x) => x.nx);
}
function offerList() {
  const L = offers();
  return L.length
    ? `<div class="col" style="gap:8px">${L.map(({ s, nx }) => `<div class="offer ${subjClass(s)}">${sblob(s)}<span style="min-width:0"><b class="subtitle">${esc(chT(nx.u))}</b><br><span class="xs muted">${SUBJ[s]} · ${lessonPos(nx.u, nx.n, nx.tot)}</span><br><span class="xs est">${estTxt(nx.u, nx.n, nx.tot)}</span></span><button class="btn sm" data-act="more" data-s="${s}">Start</button></div>`).join("")}</div>`
    : `<p class="sm muted">Everything planned is done. Explore anything you like.</p>`;
}
/* Now and then, one small thing to try, so a family finds what the app can do: tell us about the week, save a photo,
   ask a why. One at a time, not every day, and never on the first day. [id, title, what, the button's attributes,
   done already without a tick] */
const EXPLORE = [
  [
    "photo",
    "Save a photo of your child's work",
    "A drawing, a model, a worksheet. It goes into the gallery in Progress.",
    'data-act="uploads"',
  ],
  [
    "interests",
    "Add what your child loves",
    "Interests choose the lessons, things to make and trivia you see. Add a few.",
    'data-act="profile" data-p="child"',
    () => intSt().length >= 6,
  ],
  [
    "week",
    "Add a class or an outing to your plan",
    "Swimming on Tuesdays, a trip on Sunday. Lessons fit around them.",
    'data-act="toplan"',
    () => S.events.length > 0,
  ],
  [
    "shelf",
    "Add something to your HomeShelf",
    "Books, kits and games you already have. We match them to your lessons.",
    'data-act="gotab" data-tab="library" data-lt="have"',
  ],
  [
    "books",
    "See books worth reading",
    "Book recommendations and free books to read online.",
    'data-act="gotab" data-tab="library" data-lt="suggest"',
  ],
  [
    "games",
    "Check out a game",
    "Our own games, played right in the app.",
    'data-act="gotab" data-tab="library" data-lt="games"',
  ],
  [
    "iam",
    "Ask the Guru a “why”",
    "Children ask one every day. Tap the lion in the corner and ask it together.",
    'data-act="exploreiam"',
  ],
  [
    "streams",
    "Make something from Streams",
    "Pick one thing to make with what you have at home.",
    'data-act="gotab" data-tab="stream"',
  ],
  [
    "parent",
    "Tell us about you",
    "Your name, wake-up and prep times, so the plan fits your day.",
    'data-act="parent"',
    () => !!S.parent?.saved,
  ],
  [
    "child",
    "Complete your child's profile",
    "A photo and the right age help us pick the right lessons.",
    'data-act="profile" data-p="child"',
    () => !!S.photo,
  ],
  [
    "print",
    "Print a worksheet",
    "Ten minutes at the table, away from the screen. Find one in the Library.",
    'data-act="gotab" data-tab="library"',
  ],
  [
    "progress",
    "See how far you've come",
    "Open Progress: what is done, and how it matches the board.",
    'data-act="gotab" data-tab="journey"',
  ],
];
function exploreCard() {
  if (!S.setup) return "";
  if (!S.since) S.since = today;
  if (S.since === today) return "";
  const N = (S.nx = S.nx || { done: {}, snooze: {}, pick: null, last: "" }),
    again = (i) => !N.done[i] && !(N.snooze[i] > today),
    auto = (x) => x[4]?.();
  // every other visit: the one picked for this visit stays all visit, and the next is two visits on
  const v = visitNo();
  let x = N.pick?.v === v ? EXPLORE.find((e) => e[0] === N.pick.id) : null;
  if (!x) {
    if (N.lastV && v - N.lastV < 2) return "";
    x = EXPLORE.find((e) => again(e[0]) && !auto(e));
    if (!x) return "";
    N.pick = { v, id: x[0] };
    N.lastV = v;
  }
  if (!again(x[0]) || auto(x)) return "";
  return `<section class="card explore"><span class="eyebrow">Something to try</span><h3>${x[1]}</h3><p class="sm">${x[2]}</p><div class="row">${x[3] ? `<button class="btn sm" ${x[3]}>Show me</button>` : ""}<button class="btn soft sm" data-act="exploredone" data-k="${x[0]}">${icon("check")} Done</button><button class="link xs" data-act="exploresnooze" data-k="${x[0]}">Not now</button></div></section>`;
}
// search at the top of Today: a topic in, the units we have out, each one to do now, tomorrow or later
function findBar() {
  const q = (ui.fq || "").trim();
  return `<section class="sec findbar"><div class="row nowrap"><input class="inp" id="fq" placeholder="What shall we learn? volcanoes, fractions, Akbar…" value="${esc(ui.fq || "")}" maxlength="80"><button class="btn sm" data-act="ffind">${findIsClear(q, "fq") ? "Clear" : "Find"}</button></div>${
    q ? matchPanel(q) : ""
  }</section>`;
}
// a family that pressed Build my plan with the standard settings is shown where to change them, for its first two weeks
const paceNudgeDue = () =>
  S.setup && !S.paceSeen && !!S.since && Math.round((parse(today) - parse(S.since)) / 864e5) <= 14;
function viewToday() {
  const items = dayPlan(today),
    real = items.filter(isTask),
    f = focusOf(items, today);
  const lessons = real.filter((i) => i.kind === "lesson"),
    lessonsDone = lessons.length > 0 && lessons.every((i) => i.done);
  // the greeting says what day is on screen: today, or the day being looked at (its date, and what is planned or done)
  const other = ui.tday && ui.tday !== today ? ui.tday : null,
    shown = other ? dayPlan(other).filter(isTask) : real,
    shownDone = shown.filter((i) => i.done).length;
  let h = todayHero([
    ...(S.child ? [esc(S.child) + "'s day"] : []),
    ...(S.setup ? [esc(trackName())] : []),
    shortDate(other),
    ...(S.unschool
      ? []
      : [
          shown.length
            ? other > today
              ? `${shown.length} planned`
              : `${shownDone} of ${shown.length} done`
            : "nothing planned",
        ]),
  ]);
  if (ui.planNew?.length)
    h += `<section class="card plannew"><b class="heading">Your plan is updated</b><ul class="sm">${ui.planNew.map((c) => `<li>${esc(c)}</li>`).join("")}</ul><p class="xs muted">What you see below already follows these changes.</p><button class="link xs" data-act="plannewx">Got it</button></section>`;
  if (S.setup && !S.parent?.saved && !S.parent?.name)
    h += `<button class="nudge" data-act="parent">${youBlob("", "happy", 'width="36" height="36"')}<span>${pname() ? "Set your wake-up and prep times" : "Tell us your name and wake-up time"}</span>${icon("next")}</button>`;
  if (paceNudgeDue() && !S.unschool)
    h += `<button class="nudge" data-act="pacenudge">${youBlob("", "happy", 'width="36" height="36"')}<span>Your plan uses the standard settings. Choose your days, hours and classes</span>${icon("next")}</button>`;
  else if (S.setup && !intSt().length)
    h += `<button class="nudge" data-act="uwint">${youBlob("", "happy", 'width="36" height="36"')}<span>Add what ${esc(S.child || "your child")} loves, to get things to make and trivia</span>${icon("next")}</button>`;
  if (!ui.tday || ui.tday === today) h += weekNote() + mateCard();
  if (S.unschool) return h + unschoolToday();
  if (ui.tday && ui.tday !== today) return h + otherDay(ui.tday);
  h += lessonLinkCard() + findBar() + readyCard() + (wbToday() ? `<section class="sec">${wbCard()}</section>` : "");
  // the first-week guide on top, then what to do next, then the day as a list; the week's numbers sit below it
  h += `<div class="todaygrid">${exploreCard()}<section class="sec cal">${pastEvCard(real)}${nudgeCard()}${calHead(today)}`;
  if (lessonsDone || !real.length)
    h += `<section class="donecard">${blob("var(--sun)", 4, "happy", "mascot bob")}<h2>${lessons.length ? "Lessons done! Keep going?" : "Want to start something?"}</h2>${offerList()}</section>`;
  if (real.length) h += daySplit(real, today, f);
  h += `</section>${real.some((i) => !i.done) ? "" : fxTodayTop(!window.FXANIMED)}`; // "Continue learning" only comes once everything planned is done
  window.FXANIMED = 1;
  h += intToday();
  h += `<button class="morebtn" data-act="moresheet">${icon("grid")}<span>More for today</span><span class="xs muted">quiz, photos, jokes, games, your reading</span></button></div>`;
  return h;
}
/* A visitor who came from a lesson page on the website (/learn/...) gets that lesson on top of Today until they open it or close the card */
const lessonLinkId = () => {
  try {
    const id = localStorage.getItem("dk-from-unit");
    return id && DATA.units?.[id] ? id : "";
  } catch (e) {
    return "";
  }
};
function lessonLinkDone() {
  try {
    localStorage.removeItem("dk-from-unit");
  } catch (e) {}
}
function lessonLinkCard() {
  const id = lessonLinkId();
  if (!id) return "";
  const started = fxUnitSt("unit|" + id) !== "none";
  return `<section class="sec fxlink"><button class="fxcont" data-act="fxopen" data-go="continue" data-u="${esc(id)}"><img src="${esc(unitPic(id))}" alt=""><span><span class="xs muted">${started ? "Continue this lesson" : "From the lesson you were reading"}</span><b>${esc(DATA.units[id].title)}</b><span class="btn sm">${started ? "Continue" : "Start this lesson"}</span></span></button><button class="iconbtn fxlinkx" data-act="lessonlinkx" aria-label="Close">${icon("close")}</button></section>`;
}
function fxTodayTop(animate) {
  const units = Object.keys(DATA.units || {}).map((id) => ({
    id,
    st: fxUnitSt("unit|" + id),
    t: Object.values(fxSt().time[id] || {}).reduce((a, b) => a + b, 0),
  }));
  const going = units.filter((x) => x.st === "learning").sort((a, b) => b.t - a.t);
  const c = going[0];
  let cont = "";
  if (c) {
    const I = DATA.units[c.id],
      X = fxStates(c.id),
      pct = Math.round((100 * X.filter((z) => z === "done").length) / Math.max(1, X.length));
    cont = `<button class="fxcont" data-act="fxopen" data-go="continue" data-u="${esc(c.id)}"><img src="${esc(unitPic(c.id))}" alt=""><span><span class="xs muted">Continue learning</span><b>${esc(I.title)}</b><span class="fxbar"><i style="width:${pct}%"></i></span><span class="xs muted">${pct}% done</span></span></button>`;
  }
  const L = dayPlan(today).filter((x) => x.kind === "lesson"),
    pic = !L.length
      ? ["empty-rest", "No lessons today. Rest, play outside, wonder about something."]
      : L.every((x) => x.done)
        ? ["empty-done", "All of today's lessons are done. Well learned!"]
        : null;
  const em = pic ? `<div class="fxempty"><img src="media/ui/${pic[0]}.jpg" alt=""><p>${pic[1]}</p></div>` : "";
  return em || cont ? `<section class="sec fxtoday${animate ? " fxanim" : ""}">${em}${cont}</section>` : "";
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  plannewx() {
    ui.planNew = null;
    render();
  },
  lessonlinkx() {
    lessonLinkDone();
    render();
  },
  ffind() {
    sfx("tap");
    if (findIsClear(ui.fq, "fq")) clearFind("fq", "fq");
    else findTopic((document.getElementById("fq")?.value || "").trim());
  },
  topen(b, e, a, k) {
    const id = b.dataset.id,
      cur = !!ui.open[id];
    if (b.closest(".daysplit")) {
      ui.tsel = id;
      sfx("tap");
      return render();
    }
    ui.open[id] = !cur;
    sfx(cur ? "tap" : "flip");
    render();
  },
  play(b, e, a, k) {
    const it = findItem(b.dataset.id);
    if (it) {
      sfx("flip");
      playItem(it);
    }
  },
  more(b, e, a, k) {
    const s = b.dataset.s;
    ui.more[s] = true;
    sfx("tick");
    _sess = null;
    const it = dayPlan(today).find((i) => i.kind === "lesson" && i.s === s && !i.done);
    render();
    if (it) playItem(it);
  },
  less(b, e, a, k) {
    ui.more[b.dataset.s] = false;
    sfx("flip");
    toast("Okay, the extra lesson is hidden for today. You can bring it back with More for today.", 4500);
    render();
  },
  skip(b, e, a, k) {
    S.skips[today + "|" + b.dataset.s] = true;
    sfx("flip");
    toast("Moved to the next lesson day");
    commit();
  },
  swap(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "swap", s: b.dataset.s });
  },
  tday(b, e, a, k) {
    // the day changes in place: the day header stays where it was on the screen, only the list below it changes
    const d = b.dataset.d,
      top = document.querySelector(".calhead")?.getBoundingClientRect().top;
    ui.tday = d === "0" ? null : addDays(ui.tday || today, +d);
    ui.tsel = null;
    if (ui.tday === today) ui.tday = null;
    sfx("tap");
    render();
    const el = document.querySelector(".calhead");
    if (el && top != null) scrollBy(0, el.getBoundingClientRect().top - top);
  },
  quickday(b, e, a, k) {
    navPush();
    ui.pday = b.dataset.d;
    ui.pv = "day";
    tab = "week";
    render();
    scrollTo(0, 0);
  },
  moresheet(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "more" });
  },
  plsheet(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "pl", p: b.dataset.p });
  },
  learn(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "learn" });
  },
  quickplan(b, e, a, k) {
    tab = "week";
    render();
    scrollTo(0, 0);
  },
  free(b, e, a, k) {
    openPicker();
  },
  games(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "games" });
  },
  night(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "night" });
  },
  nightdone(b, e, a, k) {
    S.night = { ...(S.night || {}), [today]: 1 };
    sfx("win");
    toast("All set. Sleep well!");
    sheet.close();
    commit();
  },
  pacenudge(b, e, a, k) {
    S.paceSeen = true;
    commit();
    ACT.pacego(b, e, a, k);
  },
  parent(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "parent" });
  },
  psave(b, e, a, k) {
    const g = (id) => document.getElementById(id).value;
    S.parent = {
      ...(S.parent || {}),
      name: g("pName").trim(),
      langs: g("pLang").trim(),
      saved: Date.now(),
    };
    if (ui.dg) dgApply();
    ui.pdirty = false;
    sfx("win");
    S.updatedAt = Date.now();
    if (ui.sheet?.mode === "profile") ui.prof = "";
    else sheet.close();
    render();
    saveNow().then((ok) =>
      toast(
        ok
          ? S.parent.name
            ? "Saved. Hi, " + S.parent.name + "!"
            : "Saved to your account"
          : store
            ? "Couldn't reach your account. Saved on this phone; it will retry."
            : "Saved",
      ),
    );
  },
  quick(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "qadd" });
  },
  addkind(b, e, a, k) {
    ui.qkind = b.dataset.k;
    ui.qrep = ui.qwho = null;
    ui.qdays = [];
    ui.qdraft = null;
    ui.sheet.kind = b.dataset.k;
    sfx("tap");
    renderSheet(true);
  },
  qback(b, e, a, k) {
    ui.sheet.kind = null;
    sfx("tap");
    renderSheet(true);
  },
  qwho(b, e, a, k) {
    ui.qwho = b.dataset.w;
    b.parentElement.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b));
    sfx("tap");
  },
  qaddq(b, e, a, k) {
    const ok = quickSave(b.closest(".addbox"));
    if (ok && ui.sheet?.mode === "qadd") sheet.close();
    if (ok && ui.askOpen) {
      S.asked = { ...(S.asked || {}), [ui.askOpen]: 1 };
      ui.askOpen = null;
      commit();
    }
  },
  qrep(b, e, a, k) {
    qaKeep(b);
    ui.qrep = b.dataset.r;
    sfx("tap");
    render();
    if (sheet.open) renderSheet();
  },
  qday(b, e, a, k) {
    qaKeep(b);
    const d = +b.dataset.d,
      days = ui.qdays || [];
    ui.qdays = days.includes(d) ? days.filter((x) => x !== d) : [...days, d];
    sfx("tap");
    render();
    if (sheet.open) renderSheet();
  },
  todomove(b, e, a, k) {
    const x = (S.todos || []).find((z) => z.id === b.dataset.t);
    if (x) {
      x.date = tomorrow();
      sfx("flip");
      toast("Moved to tomorrow");
      commit();
    }
  },
  tlcheck(b, e, a, k) {
    const date = b.dataset.date,
      it = dayPlan(date).find((i) => i.id === b.dataset.id);
    if (!it) return;
    if (it.kind === "event" && evGate(it, date)) return;
    // the refresher ticks itself when its questions are answered, so its tick opens it
    if (it.kind === "refresh") return ACT.refresh(b);
    if (it.kind === "warm") {
      const key = date + "|" + it.id;
      if (it.done) delete S.tl[key];
      else S.tl[key] = Date.now();
      it.done ? sfx("flip") : smallWin();
      toast(it.done ? "Marked as not done" : "Marked as done");
      commit();
      return;
    }
    if (it.kind === "prep") {
      const all = it.prep.every(prepGot);
      it.prep.forEach((p) => {
        S.prep[p.id] = all ? 0 : today;
      });
      all ? sfx("flip") : smallWin();
    } else if (it.kind === "exps") {
      if (date > today) return toast("That day isn't here yet");
      S.exps.filter((x) => !x.closed && x.start <= date).forEach((x) => expTick(x, date, !it.done));
      ongoingNow(date).forEach((x) => fxTick(x.key, !it.done));
      it.done ? sfx("flip") : smallWin();
    } else if (it.kind === "lesson") {
      if (it.done) {
        unlogSession(it.u, date);
        sfx("flip");
        toast("Marked as not finished");
        commit();
        return;
      }
      if (date !== today) {
        openSheet({ mode: "chapter", k: it.u.k });
        return;
      }
      logSession(it.u, "plan", it.n) ? celebrate() : smallWin();
      toast("Marked as done");
      commit();
      return;
    } else if (it.kind === "todo") {
      const x = it.td;
      if (x.done && x.doneOn === date) {
        x.done = false;
        delete x.doneOn;
        sfx("flip");
      } else {
        x.done = true;
        x.doneOn = date;
        smallWin();
      }
    } else {
      const key = date + "|" + it.id;
      if (S.tl[key]) delete S.tl[key];
      else {
        S.tl[key] = Date.now();
        smallWin();
      }
    }
    commit();
  },
  tlopen(b, e, a, k) {
    const date = b.dataset.date,
      it = dayPlan(date).find((i) => i.id === b.dataset.id);
    if (!it) return;
    sfx("tap");
    if (it.kind === "prep") return openSheet({ mode: "prep", date, when: it.id });
    if (it.kind === "lesson") return it.done ? openSheet({ mode: "chapter", k: it.u.k }) : playItem(it);
    if (it.kind === "warm") return openSheet({ mode: "games" });
  },
  prep(b, e, a, k) {
    const id = b.dataset.id,
      got = b.getAttribute("aria-pressed") === "true";
    S.prep[id] = got ? 0 : today;
    if (!got) sfx("tick");
    prepTodoSync([id]);
    commit();
  },
  delev(b, e, a, k) {
    const ev = (S.events || []).find((x) => x.id === b.dataset.e);
    if (ev?.rep === "weekly" && !confirm(`Stop ${ev.title} for good? It will no longer show on any day.`)) return;
    S.events = (S.events || []).filter((x) => x.id !== b.dataset.e);
    sfx("flip");
    toast(ev ? `Removed ${ev.title}` : "Removed");
    commit();
  },
  refresh(b, e, a, k) {
    sfx("flip");
    const date = b.dataset.date || today;
    // today's refresher is built first (a DeepKids unit's questions are loaded), then it opens with its first question
    if (date === today) rfBuild(date).then(() => openSheet({ mode: "refresh", date }));
    else openSheet({ mode: "refresh", date });
  },
  iopts(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "iopts", date: b.dataset.date, id: b.dataset.id });
  },
  evmiss(b, e, a, k) {
    const date = b.dataset.date,
      id = b.dataset.id;
    S.evlog = { ...(S.evlog || {}), [date + "|" + id]: { went: false, at: Date.now() } };
    S.tl[date + "|e-" + id] = "missed";
    sfx("flip");
    toast("Noted: didn't happen");
    commit();
  },
  exploredone(b) {
    S.nx = { ...(S.nx || {}), done: { ...(S.nx?.done || {}), [b.dataset.k]: today } };
    sfx("win");
    toast("Lovely. We'll suggest something else another day.");
    commit();
  },
  exploresnooze(b) {
    S.nx = { ...(S.nx || {}), snooze: { ...(S.nx?.snooze || {}), [b.dataset.k]: addDays(today, 5) } };
    sfx("flip");
    commit();
  },
  exploreiam() {
    document.getElementById("fxFab")?.click();
  },
  gotab(b, e, a, k) {
    navPush();
    if (b.dataset.qs) {
      ui.qs = b.dataset.qs;
      ui.tq = "les";
    }
    // go to the tab: a page open over it (More for today) or a popup is put away first
    const dl = document.getElementById("sheet");
    ui.sheet = null;
    if (dl?.open) dl.close();
    tab = b.dataset.tab;
    if (b.dataset.shopr) ui.shopr = b.dataset.shopr;
    if (b.dataset.seg) ui.seg = { ...(ui.seg || {}), [tab]: b.dataset.seg };
    if (b.dataset.lt) ui.lt = b.dataset.lt;
    sfx("flip");
    render();
    scrollTo(0, 0);
    // a "Show me" can point at one box on that screen
    const f = b.dataset.focus && document.getElementById(b.dataset.focus);
    if (f) {
      f.scrollIntoView({ block: "center" });
      f.focus({ preventScroll: true });
    }
  },
  tofinish(b, e, a, k) {
    navPush();
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "finish" };
    sfx("flip");
    render();
    scrollTo(0, 0);
  },
  check(b, e, a, k) {
    const x = S.exps.find((x) => x.id === b.dataset.e),
      key = b.dataset.key,
      date = b.dataset.date || today,
      on = !(key ? S.fxck?.[key]?.length : x.checks.includes(date));
    if (date > today) return toast("That day isn't here yet");
    if (key) fxTick(key, on);
    else expTick(x, date, on);
    sfx(on ? "ok" : "flip");
    toast(!on ? "Check-in taken back" : date === today ? "Checked for today ✓" : `Checked for ${fmt(date)} ✓`);
    commit();
  },
  addexp(b, e, a, k) {
    const v = document.getElementById("newExp").value.trim();
    if (v) {
      addExp(v, "Our own experiment");
      sfx("ok");
      toast("Added to your experiments");
      commit();
      clearIn("newExp");
    }
  },
});
