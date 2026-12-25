// The rules behind the screens: what counts as done, what is kept, what the plan does and what the quizzes remember.
// Usage: node logic.js <app url>
const { chromium } = require("playwright");
const url = process.argv[2];
let fails = 0;
const say = (ok, what, more) => {
  if (!ok) fails++;
  console.log(`${ok ? "✓" : "✗ FAIL"} ${what}${ok || more === undefined ? "" : " " + JSON.stringify(more)}`);
};
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [];
  p.on("pageerror", (e) => errs.push(e.message.slice(0, 160)));
  await p.goto(url);
  await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
  // a new family on the page: { board, unschool, … } over a Class 3 science family
  const family = (extra = {}) =>
    p.evaluate((extra) => {
      if (sheet.open) sheet.close();
      ui.sheet = ui.pkeep = ui.psnap = null;
      S = {
        ...fresh(),
        setup: true,
        child: "Liri",
        age: 8,
        start: "2026-06-01",
        subjects: ["sci"],
        levels: { sci: 3 },
        board: "combined",
        boards: ["combined"],
        ...extra,
      };
      ob = null;
      ACC = ACC || "guest";
      S.guide = { on: false };
      tab = "today";
      commit();
    }, extra);
  const NCERT = { board: "ncert", boards: ["ncert"] };

  // plan settings
  await family();
  await p.evaluate(() => {
    ui.prof = "plan";
    openSheet({ mode: "profile" });
  });
  await p.selectOption("select[data-hpd=sci]", "2");
  await p.click('[data-act="day"][data-s="sci"][data-d="6"]');
  let r = await p.evaluate(() => ({
    say: document.querySelector(".planupdate").innerText,
    off: document.querySelector('[data-act="planupdate"]').disabled,
    kept: JSON.parse(localStorage.getItem(LSK())).hpd?.sci,
  }));
  say(/2 h a day/.test(r.say) && /Science days/.test(r.say) && !r.off, "Plan settings lists changed hours and days", r);
  say(r.kept !== 2, "nothing is kept before Update plan, even if the page reloads", r);
  await p.click('[data-act="planupdate"]');
  r = await p.evaluate(() => [hpdOf("sci"), JSON.parse(localStorage.getItem(LSK())).hpd.sci]);
  say(r[0] === 2 && r[1] === 2, "Update plan keeps the new hours", r);
  r = await p.evaluate(() => {
    S.cross = { main: "combined", seen: { x: 1 } };
    const was = JSON.stringify(S.cross);
    ui.prof = "plan";
    openSheet({ mode: "profile" });
    document.querySelector('[data-act="trackset"][data-t="unschool"]').click();
    const kept = JSON.parse(localStorage.getItem(LSK()));
    ui.sheet = null;
    render();
    return { keptUnschool: !!kept.unschool, now: !!S.unschool, same: S.cross.main === JSON.parse(was).main };
  });
  say(!r.keptUnschool && !r.now && r.same, "looking at another track and leaving changes nothing", r);

  // what counts as done
  await family();
  r = await p.evaluate(() => {
    const id = Object.keys(DATA.units).find((x) => DATA.units[x].parts.some((q) => q[4] > 3)),
      D = (fxSt().done[id] = {});
    DATA.units[id].parts.forEach((q) => {
      for (let i = 0; q[6] && i < q[4]; i++) D[`q:${q[6]}.${i}`] = -1;
    });
    render();
    const wrong = fxUnitSt("unit|" + id);
    fxCoreOf(DATA.units[id].parts).forEach((q) => (D["man:" + q[0]] = 1));
    render();
    return { wrong, all: fxUnitSt("unit|" + id) };
  });
  say(rankOK(r.wrong) < 2, "a unit with every question answered wrong is not finished", r);
  say(rankOK(r.all) >= 2, "a unit whose Required and Recommended parts are done is finished", r);
  await family(NCERT);
  r = await p.evaluate(() => {
    const u = plannedUnits("sci").find((x) => sessionsFor(x) > 2),
      tot = sessionsFor(u);
    for (let i = 0; i < tot; i++) logSession(u, "skipped");
    render();
    const o = {
      skipped: statusOf(u.k),
      learned: learnedUnits().some((x) => x.k === u.k),
      next: nextUp("sci").u.k !== u.k,
    };
    o.finish = startedItems().find((x) => x.u?.k === u.k)?.sub;
    o.cov = chScore(u).cov;
    o.fin = chScore(u).fin;
    for (let i = 1; i <= tot; i++) logSession(u, "plan", i);
    return { ...o, done: statusOf(u.k), row: S.log[0].n };
  });
  say(r.skipped === "learning" && !r.fin && r.cov === 0, "a chapter with every part skipped is not completed", r);
  say(!r.learned, "a skipped lesson does not count as learned", r);
  say(r.next && /skipped/.test(r.finish || ""), "it waits in To finish, with its skipped parts named", r);
  say(r.done === "completed", "doing the skipped parts completes it", r);
  r = await p.evaluate(() => {
    const u = plannedUnits("sci").find((x) => rank[statusOf(x.k)] < 1 && sessionsFor(x) > 2);
    logSession(u, "plan");
    ACT.cpdone({ dataset: {} }, null, "cpdone", u.k);
    ACT.cpdone({ dataset: {} }, null, "cpdone", u.k);
    return statusOf(u.k);
  });
  say(r === "learning", "undoing “done” on a started chapter leaves it started", r);
  r = await p.evaluate(() => {
    S.log = [];
    const u = plannedUnits("sci").find((x) => rank[statusOf(x.k)] < 1 && sessionsFor(x) > 3);
    for (let i = 0; i < 3; i++) logSession(u, "plan");
    unlogSession(u, today);
    return [S.log.length, done(u.k)];
  });
  say(r[0] === 2 && r[1] === 2, "undoing one session takes back one session", r);
  r = await p.evaluate(() => {
    S.mins = {};
    const u = plannedUnits("sci").find((x) => rank[statusOf(x.k)] < 1);
    openSheet({ mode: "player", s: "sci", k: u.k, n: 1, tot: sessionsFor(u), i: 0 });
    stepSecs();
    stepT.t0 -= 9 * 3600e3;
    document.querySelector('[data-act="pdone"]').click();
    const m = S.mins[today + "|sci"];
    sheet.close();
    ui.sheet = null;
    return m;
  });
  say(r <= 90, "a step left open for nine hours does not count as nine hours", r);

  // what stays
  await family(NCERT);
  r = await p.evaluate(() => {
    const u = plannedUnits("sci")[0];
    logSession(u, "plan");
    const has = () => startedItems().some((x) => x.u?.k === u.k),
      o = [has()];
    S.levels = { sci: 5 };
    commit();
    o.push(has());
    S.board = "combined";
    S.boards = ["combined"];
    commit();
    o.push(has());
    return o;
  });
  say(r.every(Boolean), "a started chapter stays in To finish after a change of class or track", r);
  await family({ unschool: true });
  r = await p.evaluate(() => {
    const ids = Object.keys(DATA.units)
      .filter((x) => x.startsWith("sci."))
      .slice(0, 4);
    ids.forEach((id) => (fxSt().time[id] = { [DATA.units[id].parts[0][0]]: 30 }));
    commit();
    const now = unitsNow(),
      L = startedItems().map((x) => x.u?.k);
    return {
      missing: ids.filter((id) => !now.has(id) && !L.includes("unit|" + id)),
      twice: L.length - new Set(L).size,
    };
  });
  say(!r.missing.length && !r.twice, "every started unit is listed, once", r);
  await family();
  r = await p.evaluate(() => {
    const u = plannedUnits("sci")[1];
    uxNo().push(u.c.unit);
    commit();
    const out = !plannedUnits("sci").some((x) => x.k === u.k) && dislikedKeys().includes(u.k);
    qPut("les", "sci", "les:" + u.k, "first");
    return { out, back: plannedUnits("sci").some((x) => x.k === u.k), pos: qPos(unitBy(u.k)) };
  });
  say(r.out, "“Not for me” keeps a unit out of the plan on every track, and in Disliked", r);
  say(r.back && r.pos === 1, "putting it first brings it back, as no. 1", r);

  // the plan
  await family(NCERT);
  r = await p.evaluate(() => {
    S.levels = { sci: 3 };
    const L = plannedUnits("sci"),
      far = L.filter((u) => u.level > 3)[4];
    logSession(L[2], "plan");
    const n = qPut("les", "sci", "les:" + far.k, "first");
    S.next = {};
    const before = nextUp("sci").u.k === L[2].k;
    S.later = { sci: [L[2].k] };
    commit();
    return { n, before, after: nextUp("sci").u.k !== L[2].k };
  });
  say(r.n === 1, "“Put first” is no. 1, whatever class it is from", r);
  say(r.before && r.after, "“Do later” works on a started chapter", r);
  r = await p.evaluate(() => {
    const u = plannedUnits("sci")[0],
      est = Math.round(stepState({ u, n: 1, tot: sessionsFor(u) })[0].mins * 60);
    S.pace = Array.from({ length: 20 }, () => ({ k: u.k, est, took: est * 1.5, date: today }));
    return paceFactor();
  });
  say(Math.abs(r - 1.5) < 0.1, "the family's own pace is learned", r);
  r = await p.evaluate(() => {
    const u = plannedUnits("sci")[0];
    S.log = [];
    for (let i = 1; i <= 14; i++) {
      const d = addDays(today, -i);
      if (daysOf("sci").includes(parse(d).getDay())) S.log.push({ date: d, key: u.k, subj: "sci", kind: "plan", n: 1 });
    }
    const all = [S.log.length, streak()];
    S.log.splice(3, 1);
    return [...all, streak()];
  });
  say(r[0] === r[1] && r[2] === 3, "rest days do not break the run of days, a missed lesson day does", r);

  // a started lesson takes the day; the planned one is next again once it is finished
  await family(NCERT);
  r = await p.evaluate(() => {
    const planned = nextUp("sci").u,
      other = plannedUnits("sci").find((u) => u.k !== planned.k && u.level > 3);
    logSession(other, "plan", 1);
    qPut("les", "sci", "les:" + other.k, "first");
    const during = nextUp("sci").u.k;
    for (let i = 2; i <= sessionsFor(other); i++) logSession(other, "plan", i);
    S.log.forEach((l) => (l.date = addDays(today, -1)));
    commit();
    return [during === other.k, nextUp("sci").u.k === planned.k];
  });
  say(r.every(Boolean), "the lesson planned for today comes back once the started one is done", r);

  // check-ins
  r = await p.evaluate(() => {
    const y = addDays(today, -1);
    S.exps = [{ id: "e1", title: "Beans", start: addDays(today, -3), checks: [], closed: false }];
    commit();
    const it = (d) => dayPlan(d).find((i) => i.kind === "exps"),
      tap = (d) => ACT.tlcheck({ dataset: { date: d, id: it(d).id } }),
      o = [];
    tap(y);
    o.push(S.exps[0].checks.join() === y);
    tap(today);
    o.push(it(today).done);
    tap(today);
    o.push(!it(today).done && S.exps[0].checks.join() === y);
    return o;
  });
  say(r.every(Boolean), "a check-in can be taken back, and yesterday's is kept as yesterday's", r);

  // the Planner's dates
  r = await p.evaluate(() => {
    const y = +today.slice(0, 4),
      wd = (t) => (dateWords(t) ? parse(dateWords(t)).getDay() : null);
    return {
      none: [
        "lunch with a friend",
        "no money left",
        "cousin's wedding",
        "satisfied with maths",
        "buy sunglasses",
        "monkey show",
        "music class 5-6 pm",
        "dentist 10.30 am",
        "10.30",
        "play in the sun",
        "buy 5 marbles",
        "go to the market 2 times",
      ].filter((t) => dateWords(t) || recurring(t)),
      days: ["school play on Friday", "swim Wed", "zoo next Saturday", "Tues class", "Thursday test"].map(wd),
      dates: [`trip 24/1/${y + 1}`, "wedding 24 Jan", "January 24th fair", `fair 24-01-${y + 1}`, "fair 24-1"].map(
        (t) => dateWords(t)?.slice(5),
      ),
      title: titleOf("go to the market"),
    };
  });
  say(!r.none.length, "ordinary words and times are not read as days or dates", r.none);
  say(r.days.join() === "5,3,6,2,4" && r.dates.every((d) => d === "01-24"), "real days and dates still are", r);
  say(/market/i.test(r.title), "“market” stays in the title", r.title);

  // quizzes
  r = await p.evaluate(() => [
    fillOk("14", ["4"]),
    fillOk("1.4", ["4"]),
    fillOk("a", ["leaf"]),
    fillOk("4", ["4"]),
    fillOk(" 4 legs", ["4"]),
    fillOk("The Leaves", ["leaf / leaves"]),
    fillOk("roots", ["root"]),
    fillOk("oxygen", ["oxygen (a gas)"]),
  ]);
  say(
    r.join() === "false,false,false,true,true,true,true,true",
    "typed answers: 14 is not 4, a whole word is right",
    r,
  );
  await family();
  r = await p.evaluate(async () => {
    const id = Object.keys(DATA.units).find(
        (x) => x.startsWith("sci.") && DATA.units[x].parts.some((q) => q[2] === "quiz"),
      ),
      k = "unit|" + id,
      u = await fxLoad(id),
      ref = () => (fxSt().ref[id] || []).length,
      o = {};
    fxSt().done[id] = { "unit:man": today };
    commit();
    o.learned = learnedUnits().some((x) => x.k === k);
    FXALL = fxCards(u);
    fxRecordAnswer(u, "quiz.0", false, "");
    o.wrong = ref();
    fxRecordAnswer(u, "quiz.0", true, "");
    o.second = [ref(), fxSt().score[id].r, fxSt().score[id].w, S.qa[Object.keys(S.qa)[0]].r];
    const q = rfDkQuestions(u, k, today)[0];
    qRecord(q, 0);
    o.quick = ref();
    qRecord({ id: q.id, k, q: q.q, a: q.a }, 1); // as Trivia records it
    o.trivia = ref();
    const days = [0, 1, 2].map((n) => {
      const L = rfDkQuestions(u, k, addDays(today, n)).slice(0, 5);
      L.forEach((x) => qRecord(x, 1));
      return L.map((x) => x.id).join();
    });
    o.different = new Set(days).size;
    S.qa = {};
    S.quiz = {};
    await rfBuild(today);
    render();
    const it = () => dayPlan(today).find((i) => i.kind === "refresh");
    o.before = it().done;
    S.rfp[today].slots.forEach((s) => (S.rfa = { [today]: { ...(S.rfa?.[today] || {}), [s.q.id]: { r: 0 } } }));
    commit();
    o.after = it().done;
    delete S.rfa;
    commit();
    ACT.tlcheck({ dataset: { date: today, id: "refresh" } });
    await new Promise((f) => setTimeout(f, 300));
    o.tick = [it().done, ui.sheet?.mode];
    return o;
  });
  say(r.learned, "a unit marked done whole is asked about in Quick quiz", r);
  say(r.wrong === 1 && r.second.join() === "0,1,0,1", "a question put right the second time is right", r);
  say(r.quick === 1, "a wrong Quick quiz answer joins Questions to try again", r);
  say(r.trivia === 0, "getting it right in Trivia clears it", r);
  say(r.different === 3, "the refresher asks different questions each time", r);
  say(!r.before && r.after, "answering the whole refresher ticks it on Today", r);
  say(!r.tick[0] && r.tick[1] === "refresh", "its tick opens it instead of skipping it", r);
  await family(NCERT);
  r = await p.evaluate(() => {
    const u = plannedUnits("sci").find((x) => x.c?.p && qBank(x).length),
      q = qBank(u)[0];
    qRecord(q, 0);
    ACT.qz({ dataset: { n: "1", i: "0", q: q.q, a: q.a, r: "1" } }, null, "qz", u.k);
    return lastAnswers()[q.id].r;
  });
  say(r === 1, "a chapter quiz answer counts after a Quick quiz the same day", r);

  // buttons
  r = await p.evaluate(() => {
    const u = DATA.items.find((i) =>
        i.c?.p?.worksheets?.some((w) => w.sections.some(([, L]) => L.some((x) => x.t === "match"))),
      ),
      w = u.c.p.worksheets.find((x) => x.sections.some(([, L]) => L.some((y) => y.t === "match")));
    ui.wsec[u.k + "#" + w.id] = w.sections.findIndex(([, L]) => L.some((y) => y.t === "match"));
    openSheet({ mode: "ws", k: u.k, w: w.id });
    const l = document.querySelector('[data-act="mleft"]'),
      x = l.dataset.x;
    l.click();
    document.querySelector(`[data-act="mright"][data-id="${l.dataset.id}"]`).click();
    const ok = [...document.querySelectorAll('[data-act="mleft"]')]
      .find((z) => z.dataset.x === x)
      .innerText.includes("→");
    sheet.close();
    ui.sheet = null;
    return ok;
  });
  say(r, "a matching question shows the pair as soon as it is tapped", r);
  r = await p.evaluate(async () => {
    const id = Object.keys(DATA.units).find((x) => DATA.units[x].games?.some((y) => !y.quick)),
      g = DATA.units[id].games.find((y) => !y.quick),
      d = document.createElement("div");
    d.innerHTML = contentGroups(contentMatches(g.t, 50))
      .find(([k]) => k === "games")[2]
      .join("");
    const row = d.querySelector(`[data-g="${g.id}"][data-u="${id}"]`);
    if (!row) return "not found";
    main.append(d);
    row.click();
    for (let i = 0; i < 40 && !document.querySelector("#fxDlg")?.open; i++)
      await new Promise((f) => setTimeout(f, 100));
    d.remove();
    return !!document.querySelector("#fxDlg")?.open;
  });
  say(r === true, "tapping a game in search opens it", r);
  // the Done button at the foot of a part waits a minute too, and wakes by itself
  r = await p.evaluate(async () => {
    const id = Object.keys(DATA.units).find((x) => x.startsWith("sci.") && fxSt().time[x] === undefined),
      u = await fxLoad(id),
      q = { id: DATA.units[id].parts[0][0] };
    const html = (t) => ((fxSt().time[id] = { [q.id]: t }), fxDoneRow(u, q));
    return [/ disabled/.test(html(20)), / disabled/.test(html(60))];
  });
  say(r[0] && !r[1], "a part can be marked done only after a minute in it", r);
  await p.evaluate(() => document.getElementById("fxDlg")?.close());

  // shopping, prep and the HomeShelf
  await family();
  r = await p.evaluate(async () => {
    const at = (id) => DATA.units[id].parts.flatMap((q) => fxPartPrep(unitBy("unit|" + id), q)).filter((q) => q.url);
    const id = Object.keys(DATA.units).find((x) => x.startsWith("sci.") && at(x).length > 1),
      u = await fxLoad(id),
      x = u.buy.find((z) => at(id).some((q) => q.url === z.url)),
      mine = () =>
        at(id)
          .filter((q) => q.url === x.url)
          .every(prepGot),
      tick = (on) => fxBuyTick({ checked: on, dataset: { fxbought: id + "|" + x.item, url: x.url } }),
      o = [fxBought(u, x), mine()];
    tick(true);
    o.push(mine(), fxBought(u, x));
    at(id).forEach((q) => (S.prep[q.id] = 0));
    o.push(fxBought(u, x));
    S.inv = [{ id: "i1", name: "A magnifying glass", cat: "tool" }];
    const have = [
      "Get: magnifying glass",
      "Gather: a magnifying glass (small)",
      "Gather: a glass of water",
      "Get: glass",
    ].map((task) => prepGot({ id: "x|" + task, task }));
    S.prep["x|Get: magnifying glass"] = 0;
    have.push(prepGot({ id: "x|Get: magnifying glass", task: "Get: magnifying glass" }));
    return { o, have };
  });
  say(r.o.join() === "false,false,true,true,false", "“What to buy” in a unit and Shopping are one list", r.o);
  say(
    r.have.join() === "true,true,false,true,false",
    "a thing on the HomeShelf is already ticked, and can be unticked",
    r.have,
  );

  // life diary, interests, notes
  r = await p.evaluate(async () => {
    const o = {};
    await lifeRecord({ kind: "did", title: "Made rotis", text: "", mins: 50, queued: ["unit|x"] }, true);
    const id = lifeSt()[0].id;
    lifeShow(id);
    document.querySelector('[data-act="lifeedit"]').click();
    o.form = [document.getElementById("lfTitle").value, document.getElementById("lfMins").value];
    document.getElementById("lfTitle").value = "Made dosas";
    document.querySelector('[data-act="lifesave"]').click();
    await new Promise((f) => setTimeout(f, 300));
    o.after = lifeSt().map((m) => [m.id === id, m.title, m.mins, m.queued.length]);
    const T = trackData();
    o.chart = /Learning from life/.test(trackChart(T, [today]));
    window.confirm = () => true;
    document.querySelector('[data-act="lifedel"]').click();
    o.left = lifeSt().length;
    return o;
  });
  say(r.form.join() === "Made rotis,50", "“Something they did” opens for editing as it was saved", r);
  say(JSON.stringify(r.after) === '[[true,"Made dosas",50,1]]', "saving changes that entry and adds no other", r);
  say(r.chart, "learning from life is on the time chart", r);
  say(r.left === 0, "it can be removed", r);
  await family();
  r = await p.evaluate(() => {
    const before = JSON.stringify(plannedUnits("sci").map((u) => u.k));
    addInterest("volcanoes");
    const x = intSt()[0],
      had = x.queued.filter((k) => plannedUnits("sci").findIndex((u) => u.k === k) < 30).length;
    addInterest("rocks");
    const both = intSt()[1].queued;
    dropInterest(x);
    const left = intLeads("sci").filter((u) => x.queued.includes(u.k) && !both.includes(u.k)).length;
    dropInterest(intSt()[0]);
    searchInterest("zzqqxx");
    return {
      had,
      left,
      same: before === JSON.stringify(plannedUnits("sci").map((u) => u.k)),
      kept: intSt().map((y) => y.t),
    };
  });
  say(r.had > 0 && r.left === 0, "removing an interest takes its lessons out of the queue", r);
  say(r.same, "with every interest gone the plan is as it was", r);
  say(r.kept.join() === "zzqqxx", "a search we have nothing for is still an interest", r);
  r = await p.evaluate(async () => {
    const was = [SAMPLE, ASSETS],
      o = [];
    SAMPLE = null;
    const add = async () => {
      ui.mbFiles = [new File(["x"], "leaf notes.pdf", { type: "application/pdf" })];
      await myBooksAdd();
      return (S.mine?.books || []).map((b) => (b.files || []).length).join();
    };
    ASSETS = null;
    o.push(await add());
    ASSETS = { upload: async () => ({ id: "f1" }) };
    o.push(await add(), /href="\/_blob\/f1"/.test(myBooksTab()));
    [SAMPLE, ASSETS] = was;
    return o;
  });
  say(r.join("|") === "|1|true", "notes added without AI are kept as files, or the app says they weren't", r);
  r = await p.evaluate(() => {
    S.notes = [{ id: "n", text: "Liri is left-handed", date: today }];
    return keepInMind();
  });
  say(/left-handed/.test(r) && !/Liri/.test(r), "notes to keep in mind reach the AI without the child's name", r);

  // history and a second board
  r = await p.evaluate(() => {
    const id = Object.keys(DATA.units).find((x) => x.startsWith("sci."));
    fxSt().done[id] = { "unit:man": today };
    commit();
    return [
      doneItems().filter((x) => x.u?.k === "unit|" + id).length,
      trackData()[today]?.did.some((x) => x.u?.k === "unit|" + id),
    ];
  });
  say(r[0] === 1 && r[1], "a unit marked done whole is in History and is a learning day", r);
  await family({ board: "ncert", boards: ["ncert", "icse"] });
  r = await p.evaluate(() => {
    const planned = new Set(plannedUnits("sci").map((u) => u.k)),
      x = DATA.items.find((i) => i.board === "icse" && i.subj === "sci" && i.level === 3 && !planned.has(i.k));
    return x ? [qPut("les", "sci", "les:" + x.k, "first"), qPos(unitBy(x.k)), nextUp("sci").u.k === x.k] : "none";
  });
  say(r === "none" || (r[1] === 1 && r[2]), "a chapter from the family's second board can be added to the queue", r);
  // one plan: a book chapter added on the DeepKids track goes in the queue with our units on its topic
  await family();
  r = await p.evaluate(() => {
    const k = DATA.items.find((i) => i.board === "ncert" && i.level === 3 && i.title === "Getting to Know Plants").k,
      n = qPut("les", "sci", "les:" + k, "first"),
      top = lessonOrder("sci").slice(0, 4);
    return {
      n,
      k,
      top: top.map((u) => u.k),
      say: unitsWithSay(k),
      links: unitBy(k).c.units.map((x) => "unit|" + x.id),
    };
  });
  say(
    r.n === 1 && r.top[0] === r.k && r.top.slice(1).every((k) => r.links.includes(k)) && /3 DeepKids units/.test(r.say),
    "a board chapter on the DeepKids track is no. 1, our units on it next",
    r,
  );
  r = await p.evaluate(() => {
    const m = DATA.items.find((i) => i.board === "ncert" && i.subj === "math" && i.level === 3).k,
      n = qPut("les", "math", "les:" + m, "first");
    ui.prof = "plan";
    openSheet({ mode: "profile" });
    const card = document.querySelector('[data-act="subtog"][data-s="math"]')?.closest(".card").innerText;
    sheet.close();
    return [n, S.subjects.join(), plannedUnits("math").length, card];
  });
  say(
    r[0] === 1 && r[1] === "sci,math" && r[2] === 1 && /chapters you added yourself/.test(r[3]),
    "a Maths chapter joins a DeepKids plan alone, without the rest of the book",
    r,
  );
  await family({ unschool: true });
  r = await p.evaluate(() => {
    const k = DATA.items.find((i) => i.board === "ncert" && i.level === 3 && i.title === "Getting to Know Plants").k;
    qPut("les", "sci", "les:" + k, "last");
    render();
    const today_ = document.querySelector("#main").innerText;
    return [/Getting to Know Plants/.test(today_), uwPicks(dayNo + 1)[0], /Getting to Know Plants/.test(uwQueue())];
  });
  say(r[0] && r[1].why === "You added this" && r[2], "an Unschooling family sees the chapter and its units too", r);

  // back to a board: the subjects and classes the family had there
  await family({ ...NCERT, subjects: ["math", "sci"], levels: { math: 2, sci: 3 } });
  for (const t of ["combined", "board"]) {
    await p.evaluate(() => {
      ui.prof = "plan";
      openSheet({ mode: "profile" });
    });
    await p.click(`[data-act="trackset"][data-t="${t}"]`);
    r = await p.evaluate(() => document.querySelector(".planupdate").innerText);
    await p.click('[data-act="planupdate"]');
  }
  const back = await p.evaluate(() => [S.subjects.join(), S.levels.math]);
  say(/Maths added/.test(r) && back[0] === "math,sci" && back[1] === 2, "back on a board, Maths is offered again", [
    r,
    back,
  ]);

  // weekends: one, or every one
  r = await p.evaluate(() => {
    const f = (t) =>
      localParse(t)
        .items.map((x) => [x.type, x.date ? parse(x.date).getDay() : "", (x.days || []).join("")].join(":"))
        .join(" ");
    return [
      "Goa this weekend",
      "trip Saturday and Sunday",
      "Swimming every weekend 5 pm",
      "Buy shoes this weekend",
      "Chess Sat and Sun 5 pm",
    ].map(f);
  });
  say(
    /^todo:\d:$/.test(r[0]) &&
      /^outing:6: outing:0:$/.test(r[1]) &&
      r[2] === "class::06" &&
      /^todo:\d:$/.test(r[3]) &&
      r[4] === "class::60",
    '"this weekend" is one weekend, "every weekend" repeats',
    r,
  );
  await p.evaluate(() => {
    ui.qkind = "outing";
    ui.qrep = null;
    openSheet({ mode: "qadd", kind: "outing" });
  });
  say(
    await p.$('#sheet [data-act="qrep"][data-r="we"], dialog [data-act="qrep"][data-r="we"]'),
    "an outing can repeat on weekends",
  );
  await p.evaluate(() => sheet.close());

  // a chapter marked done by hand is on the transcript, and says so
  await family(NCERT);
  r = await p.evaluate(() => {
    const u = plannedUnits("sci")[0];
    markLearnt(u);
    const D = transcriptDoc();
    return [
      D.includes(esc(chT(u))),
      D.includes("Marked done by the parent"),
      D.includes("NaN") || D.includes("undefined"),
    ];
  });
  say(r[0] && r[1] && !r[2], "a chapter marked done by hand is on the transcript", r);

  // a payment, and a message that waited for credits
  r = await p.evaluate(() => [payFailMsg({ code: "paid_unconfirmed" }), payFailMsg()]);
  say(
    /checking your payment/.test(r[0]) && !/Nothing was charged/.test(r.join()),
    "a payment is never called not charged",
    r,
  );
  r = await p.evaluate(() => {
    const was = SAMPLE;
    let ran = 0;
    SAMPLE = { json: async () => (ran++, { items: [] }) };
    S.aiPlan = "on";
    S.pendAI = { text: "Something odd", at: 1 };
    tab = "week";
    ui.seg = { week: "days" };
    ui.addmode = "say";
    commit();
    const ask = document.querySelector("#main").innerText.includes("Shall AI read this message?");
    document.querySelector('[data-act="penddrop"]').click();
    const gone = !S.pendAI && !document.querySelector('[data-act="pendread"]');
    SAMPLE = was;
    delete S.aiPlan;
    ui.addmode = null;
    return [ask, ran, gone];
  });
  say(r[0] && r[1] === 0 && r[2], "a message that waited for credits is read only when the parent says so", r);

  // clearing a drawing clears the kept picture
  r = await p.evaluate(() => {
    const pad = "ncert|x|3|1#w1|0-2";
    lsSet(padKey(pad), "data:,x");
    setA("ncert|x|3|1#w1", "0-2", today);
    ACT.clearpad({ dataset: { pad } });
    return [lsGet(padKey(pad)), answerOf("ncert|x|3|1#w1", "0-2")];
  });
  say(!r[0] && !r[1], "Clear removes the kept drawing", r);

  // the five states: a finished unit needs a refresher while an answer is wrong, and is mastered at 5 right with none wrong,
  // on two different days
  r = await p.evaluate(async () => {
    const id = Object.keys(DATA.units).find((x) => x.startsWith("sci") && fxUnitSt("unit|" + x) === "none"),
      k = "unit|" + id,
      out = [statusOf(k)];
    fxSt().done[id] = { ["open:" + DATA.units[id].parts[0][0]]: today };
    out.push(statusOf(k));
    DATA.units[id].parts.forEach((x) => (fxSt().done[id][x[0]] = 1));
    fxSt().done[id]["unit:man"] = today;
    save();
    out.push(statusOf(k));
    const q = { id: qid(k, "Why?"), k, q: "Why?", a: "Because" };
    qRecord(q, false);
    out.push(statusOf(k), rfDkQuestions(await fxLoad(id), k, today)[0].id === q.id);
    const sit = (ok = true) => {
      S.rfm = {
        ...S.rfm,
        [k]: { ...S.rfm?.[k], open: today, last: "2020-01-01", ids: ["t0", "t1", "t2", "t3", "t4"] },
      };
      for (let i = 0; i < RF_PER; i++) rfRecord({ id: "t" + i, k, q: "t" + i }, ok || i > 0);
    };
    const wait = () => Math.round((parse(rfBack(k)) - parse(today)) / 864e5);
    sit();
    out.push(statusOf(k), wait());
    qRecord(q, true);
    out.push(statusOf(k), wait());
    sit();
    out.push(statusOf(k), wait());
    sit();
    out.push(wait());
    sit(false);
    out.push(statusOf(k), wait());
    sit();
    out.push(statusOf(k), wait());
    S.rfm = {};
    delete fxSt().done[id];
    S.qa = {};
    save();
    return [...out, Object.values(STATUS).join()];
  });
  say(
    r.join() ===
      "none,learning,completed,refresh,true,refresh,1,completed,2,mastered,10,20,refresh,1,mastered,10,Not started,Started,Finished,Needs refresher,Mastered",
    "a lesson goes through the five states, and a wrong answer always comes back first",
    r,
  );

  say(!errs.length, "no errors on the way", errs);
  console.log(fails ? `${fails} failed` : "all the rules hold");
  await b.close();
  process.exit(fails ? 1 : 0);
})();
const rankOK = (s) => ({ none: 0, learning: 1, completed: 2, refresh: 2, mastered: 3 })[s];
