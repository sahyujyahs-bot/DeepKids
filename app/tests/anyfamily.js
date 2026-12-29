/* Pretend families nobody chose by hand: a random track, level and interests, and random things done with the plan each day for
   two weeks (finish, Shuffle, "Do it now", "Not for me", another level, a goal, "unwell today"…), with the app closed and opened
   again half-way. Each day checks that the evening showed the next day, no lesson comes before one it builds on, every screen
   agrees, and nothing finished comes back. The same number always gives the same family.
   node anyfamily.js <first number> <how many> [days]   (U=<app url>) */
const { chromium } = require("playwright");
const [A, N, DAYS] = [+process.argv[2] || 1, +process.argv[3] || 3, +process.argv[4] || 14];
const URL = process.env.U || "http://127.0.0.1:8777/app.html",
  T0 = Date.parse("2026-12-28T10:00:00+05:30");
const rng = (s) => () => ((s = (s * 48271) % 2147483647) & 0xffffff) / 0x1000000;
const INTS = [
  "Space",
  "Cooking",
  "Animals",
  "Music",
  "Magnets",
  "Dinosaurs",
  "Cricket",
  "Trains",
  "Plants",
  "Lego",
  "Oceans",
  "Robots",
  "Painting",
  "Football",
  "Birds",
  "Volcanoes",
  "Cars",
  "Insects",
];
function family(r) {
  const pick = (a) => a[Math.floor(r() * a.length)],
    l = 1 + Math.floor(r() * 5),
    way = pick(["dk", "dk", "un", "un", "ncert", "nios", "cambridge"]);
  const lv = () => Math.max(1, Math.min(5, l + Math.floor(r() * 3) - 1));
  const st = {
    child: "Anu",
    age: 5 + l,
    levels: { math: lv(), eng: lv(), hin: lv(), sci: l },
    board: "combined",
    boards: [],
    subjects: ["sci"],
    ints: INTS.filter(() => r() < (way === "un" ? 0.25 : 0.1)),
  };
  if (way === "un") st.unschool = true;
  if (["ncert", "nios", "cambridge"].includes(way)) {
    st.board = way;
    st.boards = [way];
    st.subjects =
      way === "ncert" ? ["math", "eng", "hin", "sci"].filter((s) => s === "sci" || r() < 0.6) : ["math", "sci"];
  }
  st.way = way;
  return st;
}
const PAGE = () => {
  const full = render;
  window.render = () => {
    _planMemo = {};
    _unitIdx = null;
    try {
      sciMerge();
      subjTrim();
      pathSync();
      intSync();
      crossTrack();
      levelUp();
      fixWork();
      fixRoutines();
      fixWho();
      fixAnswers();
      fixMastered();
      dedupeEv();
      rollDay();
      _sess = null;
    } finally {
      _planMemo = null;
    }
  };
  window.playEnter = () => {};
  for (const f of ["workItems", "sideSessions", "projectsNow"]) {
    const o = window[f];
    window[f] = (...a) =>
      _planMemo && a.every((x) => typeof x !== "object") ? drawnOnce("T" + f + a.join("|"), () => o(...a)) : o(...a);
  }
  History.prototype.go = () => {};
  const F = (window.F = { log: [], bad: [], doneEver: {}, no: new Set(), fam: new Set() });
  const say = (m) => F.bad.length < 40 && F.bad.push(`d${F.d} ${m} [after: ${F.log.slice(-3).join(" ; ")}]`);
  const D = (k) => rank[statusOf(k)] >= 2;
  const memo = (f) => {
    const was = _planMemo;
    _planMemo = was || {};
    try {
      return f();
    } finally {
      _planMemo = was;
    }
  };
  const U = (day) =>
    memo(() =>
      S.unschool
        ? uwPicks(dayNo + day).map((x) => "unit|" + x.id)
        : lessonsOn(addDays(today, day))
            .filter((l) => !l.done)
            .map((l) => l.u.k),
    );
  F.U = U;
  const act = (name, d = {}, k) => {
    const b = document.createElement("button");
    Object.assign(b.dataset, d);
    if (k) b.dataset.k = k;
    ACT[name](b, { target: b, preventDefault() {} }, name, k);
  };
  F.act = act;
  const TYPED = [
    "Goa from {a} to {b}",
    "unwell today",
    "holiday tomorrow",
    "Dance class every Tuesday 5 pm",
    "swimming every alternate Saturday 9 am",
    "zoo on Saturday",
    "No lessons on {a}",
    "Karate every Mon and Wed 4 pm till March",
    "doctor tomorrow at 11",
    "We went to the zoo yesterday",
  ];
  const dw = (n) => {
    const x = parse(addDays(today, n));
    return (
      x.getDate() +
      " " +
      [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
      ][x.getMonth()]
    );
  };
  const doneNow = (k) => {
    const u = unitBy(k);
    if (u.board === "unit") {
      fxSt().done[u.c.unit] = { ...fxSt().done[u.c.unit], ["unit:man"]: today };
      commit();
    } else act("cpdone", {}, k);
    F.doneEver[k] = 1;
  };
  F.step = (r) => {
    const pick = (a) => a[Math.floor(r() * a.length)],
      s = pick(S.subjects),
      line = memo(() => lessonLine(s).filter((u) => !D(u.k))),
      any = memo(() =>
        pick(
          DATA.items.filter(
            (i) =>
              i.subj === s &&
              (i.board === "unit"
                ? S.board === "combined" || r() < 0.3
                : S.board !== "combined" && i.board === S.board) &&
              !D(i.k) &&
              unitBy(i.k),
          ),
        ),
      );
    const now = U(0),
      x = r(),
      before = JSON.stringify(S.main),
      t = (n) => {
        F.log.push(n);
        console.debug("F " + n);
      };
    F.levelAct = false;
    if (x < 0.22 && now.length) {
      const k = pick(now);
      t("done " + k);
      F.doneEver[k] = 1;
      doneNow(k);
      if (!D(k)) say(`${k} marked done but its state is ${statusOf(k)}`);
    } else if (x < 0.3 && now.length) {
      const k = pick(now);
      t("begin " + k);
      const u = unitBy(k);
      if (u.board === "unit") {
        const P = DATA.units[u.c.unit];
        fxSt().done[u.c.unit] = { ...fxSt().done[u.c.unit], ["open:" + P.parts[0][0]]: today };
        F.began = k;
        commit();
      } else {
        const it = lessonsOn(today).find((l) => l.u.k === k);
        if (it) {
          logSession(it.u, "plan", it.n);
          commit();
        }
      }
    } else if (x < 0.36 && any) {
      t("doitnow " + any.k);
      const k = any.k;
      chooseDay(any.subj, k, today);
      F.fam.add(k);
      if (!lessonsOn(today).some((l) => l.u.k === k) && !(S.unschool && U(0).includes(k)))
        say(`"Do it now" ${k} is not in today`);
      if (!memo(() => dayPlan(today)).some((i) => i.u?.k === k)) say(`"Do it now" ${k} is not on Today's list`);
    } else if (x < 0.42 && any) {
      t("tomorrow " + any.k);
      const k = any.k;
      act("fmorrow", { s: any.subj }, k);
      F.fam.add(k);
      if (!memo(() => dayPlan(addDays(today, 1))).some((i) => i.u?.k === k))
        say(`"Tomorrow" ${k} is not on tomorrow's list`);
    } else if (x < 0.46 && any) {
      t("later " + any.k);
      act("fqueue", { s: any.subj }, any.k);
      F.fam.add(any.k);
      if (!plannedUnits(any.subj).some((u) => u.k === any.k)) say(`"Later" ${any.k} is not in the plan`);
    } else if (x < 0.5 && now.length && S.board === "combined") {
      const k = pick(now);
      if (k.startsWith("unit|")) {
        t("notforme " + k);
        act("uwno", { u: k.slice(5) });
        F.no.add(k);
        if (U(0).includes(k)) say(`"Not for me" ${k} is still on today`);
      }
    } else if (x < 0.54 && !S.unschool) {
      t("nottoday " + s);
      act("skip", { s });
      if (lessonsOn(today).some((l) => l.s === s && !l.done && !(S.now?.[today] || []).includes(l.u.k)))
        say(`"Not today" for ${s}, but its lesson is still there`);
    } else if (x < 0.61) {
      const p0 = U(0).join(),
        n1 = U(1).join();
      t("shuffle");
      act(S.unschool ? "uwshuffle" : "shufday", { d: "1" });
      const p1 = U(0).join();
      if (r() < 0.5) {
        t("back");
        act(S.unschool ? "uwshuffle" : "shufday", { d: "-1" });
        if (p1 !== p0 && U(0).join() !== p0) say(`Shuffle then back: was ${p0}, now ${U(0)}`);
        if (p1 !== p0 && U(1).join() !== n1) say(`Shuffle then back changes tomorrow: was ${n1}, now ${U(1)}`);
      }
    } else if (x < 0.67) {
      const q = pick(TYPED)
        .replace("{a}", dw(1 + Math.floor(r() * 4)))
        .replace("{b}", dw(6 + Math.floor(r() * 4)));
      t("types " + q);
      ui.dump = {};
      localDump(q);
      addParsed();
      if (/^Goa|unwell|holiday|No lessons/.test(q) && !Object.keys(offDays()).some((d) => d >= today))
        say(`typed "${q}" but no day is paused`);
    } else if (x < 0.72) {
      const l = 1 + Math.floor(r() * 5);
      t(`level ${s} ${l}`);
      act("lvlset", { s, l });
      render();
      F.levelAct = true;
      const n = U(0).filter((k) => !F.fam.has(k) && k.split("|")[0]);
    } else if (x < 0.77) {
      const i = pick(["Space", "Cooking", "Birds", "Magnets", "Music", "Trains", "Kites", "Yoga"]);
      t("interest " + i);
      act("inttoggle", { t: i });
    } else if (x < 0.8 && line.length > 6) {
      const k = line[5].k,
        p = lessonOrder(s).map((u) => u.k);
      t("movefirst " + k);
      act("qput", { ty: "les", s, r: "les:" + k, w: "first" });
      F.fam.add(k);
      const f = lessonLine(s).filter((u) => !D(u.k))[0]?.k;
      if (lessonOrder(s)[0]?.k !== k && !unitsWith(k).length)
        say(`Put first ${k}, but ${lessonOrder(s)[0]?.k} is first`);
    } else if (x < 0.83 && line.length) {
      const k = line[0].k;
      t("last " + k);
      qPlace(s, k, "last");
      commit();
    } else if (x < 0.86) {
      const w = r();
      t("track");
      F.levelAct = true;
      if (S.board === "combined") act("trackset", { t: S.unschool ? "own" : "unschool" });
      else act("trackboard", { b: pick(["ncert", "cambridge", "nios"]) });
      ui.pkeep = null;
      if (sheet.open) sheet.close();
      ui.sheet = null;
      ob = null;
      render();
    } else if (x < 0.9 && line.length > 8 && !S.goals?.learn) {
      const ks = [line[3].k, line[7].k];
      t("goal " + ks);
      act("goalnew", {}, "learn");
      ui.goal.ks = ks;
      ui.goal.by = addDays(today, 30);
      ui.goal.fix = "";
      F.goalWas = JSON.stringify(S.next?.[s] || []);
      F.goalS = s;
      act("goalset");
      ks.forEach((k) => F.fam.add(k));
      if (!S.unschool && lessonOrder(s)[0]?.k !== ks[0])
        say(`Goal set, but ${lessonOrder(s)[0]?.k} is first, not ${ks[0]}`);
      if (sheet.open) sheet.close();
      ui.sheet = null;
    } else if (x < 0.92 && S.goals?.learn) {
      t("goalstop");
      ui.goal = { ...goalDraft("learn"), ...S.goals.learn };
      act("goalstopyes");
    } else if (x < 0.95) {
      t("undo");
      const l = S.log.find((l) => l.date === today);
      if (l) {
        const u = unitByK(l.key);
        if (u) {
          delete F.doneEver[l.key];
          unlogSession(u, today);
          commit();
        }
      }
    }
    if (sheet.open) sheet.close();
    ui.sheet = null;
    render();
    if (!F.levelAct && !S.up) {
      const a = JSON.parse(before || "null"),
        b = S.main;
      if (a)
        Object.keys(a).forEach(
          (s) =>
            (a[s].l !== b?.[s]?.l || a[s].t !== b?.[s]?.t) &&
            say(`main level of ${s} changed by itself ${JSON.stringify(a[s])} -> ${JSON.stringify(b?.[s])}`),
        );
    }
    F.look();
  };
  F.look = () => {
    _planMemo = {};
    try {
      F.look1();
    } finally {
      _planMemo = null;
    }
  };
  F.look1 = () => {
    const now = U(0);
    if (new Set(now).size !== now.length) say("the same lesson twice today: " + now);
    [0, 1, 2].forEach((n) =>
      U(n).forEach((k) => {
        if (D(k)) say(`${k} is finished but is on day +${n}`);
        if (F.no.has(k)) say(`"Not for me" ${k} is on day +${n}`);
      }),
    );
    [0, 1].forEach((n) => {
      const d = addDays(today, n),
        off = dayOff(d),
        L = lessonsOn(d).filter((l) => !l.done),
        ch = S.now?.[d] || [];
      if (off && L.some((l) => !ch.includes(l.u.k))) say(`lessons on ${d}, paused for ${off.title}`);
      // Today's list, the calendar and the unschooling cards say the same
      const p = dayPlan(d)
          .filter((i) => i.kind === "lesson" && !i.done && !(S.unschool && ch.includes(i.u.k) && !U(n).includes(i.u.k)))
          .map((i) => i.u.k)
          .sort()
          .join(),
        c = (sessMap()[d] || [])
          .filter((x) => !x.done)
          .map((x) => x.k)
          .sort()
          .join(),
        q = U(n).slice().sort().join();
      if (p !== q) say(`day +${n}: the day's list has ${p}, the lesson cards ${q}`);
      const ch2 =
        c !== p &&
        p
          .split(",")
          .filter((k) => !ch.includes(k))
          .sort()
          .join() ===
          c
            .split(",")
            .filter((k) => !ch.includes(k))
            .sort()
            .join();
      if (ch2) F.calNow = (F.calNow || 0) + 1;
      else if (c !== p) say(`day +${n}: the calendar has ${c || "nothing"}, the day's list ${p || "nothing"}`);
    });
    now.forEach((k) => {
      const u = unitBy(k),
        s = u.subj,
        want = bandAt(u.board, levelOf(s))?.item ?? levelOf(s),
        line = lessonLine(s),
        chosen =
          F.fam.has(k) ||
          (S.next?.[s] || []).includes(k) ||
          (S.now?.[today] || []).includes(k) ||
          (S.chosen || []).includes(k) ||
          [...F.fam].some(
            (x) =>
              !D(x) &&
              unitLinks(unitBy(x) || {}, "pre").some((y) => y === k || unitLinks(unitBy(y) || {}, "pre").includes(k)),
          );
      const lists = S.unschool ? uwLists().lists.map((l) => l.ids.filter((id) => !D("unit|" + id))) : [],
        near = lists.some((L) => L.includes(k.slice(5)) && lvGap(k.slice(5)) === Math.min(...L.map(lvGap)));
      if (
        u.level !== want &&
        !(u.board === "ncert" && u.level === 3 && want < 3) &&
        !chosen &&
        !near &&
        statusOf(k) === "none" &&
        !intLeads(s).some((x) => x.k === k) &&
        line.some((x) => x.level === want && !D(x.k) && !F.no.has(x.k))
      )
        say(
          `${k} is Level ${u.level}, main level ${want} INFO extra:${(S.extra?.[s] || []).join()} next:${S.next?.[s] || []} chosen:${S.chosen || []} board:${JSON.stringify(S.ux?.board)} own:${plannedNow(
            s,
          )
            .slice(0, 4)
            .map((x) => x.k)} fam:${[...F.fam]}`,
        );
      if (u.level === want && !chosen && statusOf(k) === "none" && !stepsOf(s).length)
        unitLinks(u, "pre").forEach((x) => {
          if (
            unitBy(x).level >= want &&
            !D(x) &&
            !F.no.has(x) &&
            !(S.later?.[s] || []).includes(x) &&
            !now.slice(0, now.indexOf(k)).includes(x) &&
            (S.unschool || line.some((y) => y.k === x))
          )
            say(`${k} comes before ${x}, which it builds on`);
        });
    });
    Object.keys(F.doneEver).forEach((k) => {
      if (!D(k)) {
        say(`${k} was finished, now ${statusOf(k)}`);
        delete F.doneEver[k];
      }
    });
    if (F.fullNow) full();
    const T =
      F.fullNow &&
      document.getElementById("main").innerText.match(/.{0,40}(\bundefined\b|\bNaN\b|Invalid Date|\[object).{0,40}/);
    if (T) say(`${tab} says: ${T[0]}`);
    F.last = U(1).join();
  };
  F.screens = () => {
    const render = full;
    const was = tab;
    [
      ["today"],
      ["week", "cal"],
      ["week", "days"],
      ["week", "next"],
      ["week", "finish"],
      ["week", "shop"],
      ["week", "refresh"],
      ["journey", "overview"],
      ["journey", "time"],
      ["journey", "life"],
      ["journey", "school"],
      ["lib"],
      ["library"],
      ["stream"],
    ].forEach(([t, g]) => {
      if (!document.querySelector(`#nav [data-tab="${t}"]`)) return;
      tab = t;
      if (g) ui.seg = { ...(ui.seg || {}), [t]: g };
      try {
        render();
      } catch (e) {
        say(`${t} ${g} crashed: ${e.message}`);
      }
      const T = document
        .getElementById("main")
        .innerText.match(/.{0,40}(\bundefined\b|\bNaN\b|Invalid Date|\[object).{0,40}/);
      if (T) say(`${t} ${g} says: ${T[0]}`);
      if (document.getElementById("main").innerText.length < 60) say(`${t} ${g} is empty`);
    });
    tab = was;
    render();
  };
};
(async () => {
  const seeds = Array.from({ length: N }, (_, i) => A + i),
    all = [];
  await Promise.all(
    (process.env.W || "012").split("").map(async () => {
      for (let sd; (sd = seeds.shift()); ) {
        const b = await chromium.launch(),
          T1 = Date.now();
        const r = rng(sd * 7919),
          { ints, way, ...st } = family(r),
          p = await b.newPage({ viewport: { width: 400, height: 860 }, timezoneId: "Asia/Kolkata" }),
          errs = [];
        p.on("pageerror", (e) =>
          errs.push(e.message.slice(0, 160) + " " + (e.stack || "").split("\n")[1]?.trim().slice(0, 90)),
        );
        p.on("crash", () => errs.push("PAGE CRASHED"));
        p.on(
          "console",
          (m) => m.text().startsWith("F ") && (errs.lastlog = [...(errs.lastlog || []).slice(-5), m.text()]),
        );
        p.on("dialog", (d) => d.accept());
        await p.addInitScript((T0) => {
          const R = Date;
          window.__T = +sessionStorage.t || T0;
          window.Date = class extends R {
            constructor(...a) {
              a.length ? super(...a) : super(window.__T);
            }
            static now() {
              return window.__T;
            }
          };
        }, T0);
        await p.route(
          (u) => u.hostname !== "127.0.0.1",
          (q) => q.abort(),
        );
        await p.addInitScript(
          (s) => {
            if (localStorage.getItem("dk-acct")) return;
            localStorage.setItem("dk-acct", "9");
            localStorage.setItem("dk-state-9", JSON.stringify(s));
          },
          {
            setup: true,
            parent: { name: "Mia", saved: 1 },
            paceSet: 1,
            paceSeen: true,
            picked: { sci: 1 },
            interests: [],
            start: "2026-12-01",
            since: "2026-12-01",
            guide: { on: false },
            ...st,
          },
        );
        const ready = async () => {
          await p.waitForFunction("typeof S!=='undefined'&&S?.setup&&DATA?.units");
        };
        let mem;
        try {
          await p.goto(URL);
          await ready();
          await p.evaluate((L) => {
            S.guide = { on: false };
            L.forEach((t) => addInterest(t));
            commit();
          }, ints);
          await p.evaluate(PAGE);
          const live = (a, b) =>
            p.evaluate(
              ([a, b, seed]) => {
                let x = seed || 1;
                const r = () => ((x = (x * 48271) % 2147483647) & 0xffffff) / 0x1000000;
                r();
                r();
                const F = window.F,
                  T0 = F.T0;
                for (let d = a; d < b; d++) {
                  F.d = d + 1;
                  window.__T = T0 + d * 864e5;
                  sessionStorage.t = window.__T;
                  const was = F.last;
                  render();
                  const now = F.U(0).join();
                  if (was !== undefined && was !== now)
                    F.bad.push(
                      `d${F.d} the evening showed ${was || "nothing"}, but ${now || "nothing"} came [day before: ${F.log.slice(-4).join(" ; ")}]`,
                    );
                  F.log.push("-- day " + F.d);
                  F.fullNow = 1;
                  F.look();
                  F.fullNow = 0;
                  for (let n = Math.floor(r() * 4); n > 0; n--)
                    try {
                      F.step(r);
                    } catch (e) {
                      F.bad.push(
                        `d${F.d} crashed: ${e.message} ${(e.stack || "")
                          .split("\n")
                          .slice(1, 3)
                          .map((y) => y.trim().slice(0, 60))
                          .join("<")} [${F.log.slice(-2).join(" ; ")}]`,
                      );
                      if (sheet.open) sheet.close();
                      ui.sheet = null;
                    }
                  if (d === 13) F.screens();
                }
              },
              [a, b, Math.floor(r() * 2 ** 30)],
            );
          await p.evaluate((t) => {
            F.T0 = t;
          }, T0);
          await live(0, 7);
          mem = await p.evaluate(() => {
            if (sheet.open) sheet.close();
            ui.sheet = ui.pkeep = ui.psnap = null;
            tab = "today";
            window.F.fullNow = 1;
            window.F.look();
            window.F.fullNow = 0;
            return {
              S: JSON.stringify(keptS()),
              F: {
                log: F.log,
                bad: F.bad,
                doneEver: F.doneEver,
                no: [...F.no],
                fam: [...F.fam],
                last: F.U(1).join(),
                now: F.U(0).join(),
              },
            };
          });
          await p.reload();
          await ready();
          await p.evaluate(PAGE);
          await p.evaluate(
            ([m, t]) => {
              F.T0 = t;
              Object.assign(F, m.F, { d: 7, no: new Set(m.F.no), fam: new Set(m.F.fam) });
              const a = JSON.parse(m.S);
              // a day whose games were only looked at, never played, is tidied away
              for (const G of [a.games, S.games]) for (const d in G || {}) if (!G[d]?.g?.length) delete G[d];
              Object.keys(a).forEach((k) => {
                if (!["updatedAt", "guide", "shows", "tsetup"].includes(k) && !sameData(a[k], S[k]))
                  F.bad.push(
                    `d7 after reopening, ${k} is different: ${Object.keys({ ...a[k], ...S[k] })
                      .filter((q) => JSON.stringify(a[k][q]) !== JSON.stringify(S[k][q]))
                      .map((q) => q + " " + JSON.stringify(a[k][q]) + " => " + JSON.stringify(S[k][q]))
                      .join("; ")
                      .slice(0, 900)}`,
                  );
              });
              render();
              if (F.U(0).join() !== m.F.now) F.bad.push(`d7 after reopening, today was ${m.F.now}, now ${F.U(0)}`);
            },
            [mem, T0],
          );
          await live(7, DAYS);
          const bad = await p.evaluate(() => F.bad);
          all.push([sd, way, st, bad.concat(errs.map((e) => "page error: " + e))]);
        } catch (e) {
          await new Promise((f) => setTimeout(f, 1500));
          errs.push("LOG " + errs.lastlog);
          all.push([sd, way, st, ["RUN " + e.message.slice(0, 300), ...errs]]);
        }
        await b.close().catch(() => {});
        const q = all.pop();
        if (q[3].length) process.exitCode = 1;
        console.log(
          `# ${q[0]} ${q[1]} ${JSON.stringify(q[2].levels)} ${Math.round((Date.now() - T1) / 1000)}s ${q[3].length}`,
        );
        [...new Set(q[3])]
          .slice(0, 14)
          .forEach((x) => console.log("  " + sd + " " + x.slice(0, +process.env.LEN || 420)));
      }
    }),
  );
})();
