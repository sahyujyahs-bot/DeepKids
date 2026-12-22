/* The family's main track is the one chosen at set-up; they can finish anything on any other track. What is finished on
   another track is done there, and the main track's own lesson on the topic comes next in the queue, to do, skip or only
   revise. What is finished on the main track is done and comes back in the refresher, and the projects and games it had
   left are offered in the plan. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  const say = (ok, name, got = "") => {
    if (!ok) bad++;
    console.log(`othertrack ${name}: ${ok ? "ok" : "FAIL " + JSON.stringify(got)}`);
  };
  const family = async (extra) => {
    const p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage();
    p.on("pageerror", (e) => say(false, "page error", e.message.slice(0, 160)));
    await p.goto(URL);
    await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
    await p.evaluate((extra) => {
      S = {
        ...fresh(),
        setup: true,
        board: "combined",
        child: "Liri",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        start: "2026-06-01",
        guide: { on: false },
        ...extra,
      };
      ob = null;
      ACC = ACC || "guest";
      tab = "today";
      commit();
    }, extra);
    return p;
  };
  const CHAPTER = () =>
    DATA.items.find(
      (i) => i.board === "ncert" && i.subj === "sci" && i.level === 3 && i.title === "Getting to Know Plants",
    ).k;
  // DeepKids family, an NCERT chapter
  for (const [name, extra] of [
    ["DeepKids", {}],
    ["Unschooling", { unschool: true }],
  ]) {
    const p = await family(extra);
    const r = await p.evaluate(`(() => {
      const k = (${CHAPTER})();
      const first = nextUp("sci").u.k;
      ACT.cpdone({ dataset: {} }, null, "cpdone", k);
      const to = S.cross.seen[k]?.to;
      return { k, first, done: statusOf(k), to, mate: to && statusOf(to), next: (S.next.sci || [])[0], up: nextUp("sci").u.k,
        picks: S.unschool ? uwPicksFresh(dayNo + 1).map((x) => "unit|" + x.id) : [], card: document.querySelector(".matecard")?.innerText || "" };
    })()`);
    say(r.done === "completed", name + ": the NCERT chapter is done", r);
    say(r.to?.startsWith("unit|") && r.mate === "none", name + ": its DeepKids unit is not", r);
    say(name === "DeepKids" ? r.up === r.to : r.picks[0] === r.to, name + ": the unit comes next", r);
    say(/Skip/.test(r.card) && /revise/i.test(r.card), name + ": Today offers to skip or revise", r.card);
    const s = await p.evaluate(() => {
      const k = Object.values(S.cross.seen)[0].to;
      document.querySelector('.matecard [data-act="materev"]').click();
      return { st: statusOf(k), rf: rfQueue(tomorrow())[0], card: !!document.querySelector(".matecard"), k };
    });
    say(s.st === "completed" && s.rf?.k === s.k && !s.card, name + ": only revise puts it first in the refresher", s);
    const t = await p.evaluate(() => {
      const u = DATA.items.filter((i) => i.board === "ncert" && i.subj === "sci" && i.level === 3)[6].k;
      ACT.cpdone({ dataset: {} }, null, "cpdone", u);
      const to = S.cross.seen[u].to;
      ACT.cpdone({ dataset: {} }, null, "cpdone", u);
      const undone = !(S.next.sci || []).includes(to) && !S.cross.seen[u];
      ACT.cpdone({ dataset: {} }, null, "cpdone", u);
      document.querySelector('.matecard [data-act="mateskip"]').click();
      return { undone, st: statusOf(to), card: !!document.querySelector(".matecard") };
    });
    say(t.undone, name + ": taking the tick back takes the unit out of the front", t);
    say(t.st === "completed" && !t.card, name + ": skip marks it done", t);
    await p.close();
  }
  // NCERT family, a DeepKids unit
  {
    const p = await family({ board: "ncert", boards: ["ncert"] });
    const r = await p.evaluate(() => {
      const id = plannedAt("sci", 3)[5].c.units.find((x) => x.id.endsWith("L3")).id;
      fxSt().done[id] = { "unit:man": today };
      commit();
      const to = S.cross.seen["unit|" + id].to;
      return {
        done: statusOf("unit|" + id),
        to,
        st: statusOf(to),
        up: nextUp("sci").u.k,
        card: !!document.querySelector(".matecard"),
      };
    });
    say(
      r.done === "completed" && r.to.startsWith("ncert") && r.st === "none",
      "NCERT: the unit is done, its chapter is not",
      r,
    );
    say(r.up === r.to && r.card, "NCERT: the chapter comes next", r);
    // changing the main track asks nothing about what was finished before
    const c = await p.evaluate(() => {
      S.board = "combined";
      S.progress[DATA.items.find((i) => i.board === "ncert" && i.subj === "sci").k] = {
        status: "completed",
        sessions: 1,
      };
      commit();
      return !!document.querySelector(".matecard");
    });
    say(!c, "a change of main track asks nothing about earlier work", c);
    await p.close();
  }
  // DeepKids family, a unit on their own track
  {
    const p = await family({});
    const r = await p.evaluate(() => {
      const u = plannedUnits("sci").find((u) => {
          const K = fxParts(u).map((x) => x[2]);
          return u.board === "unit" && K.includes("projects") && K.includes("games");
        }),
        id = u.c.unit,
        P = fxParts(u),
        D = (fxSt().done[id] = {});
      P.filter((x) => x[10] !== "opt").forEach((x) => (D["man:" + x[0]] = 1));
      P.filter((x) => ["projects", "games"].includes(x[2])).forEach((x) => delete D["man:" + x[0]]);
      D["unit:man"] = today;
      commit();
      const sat = addDays(today, (6 - parse(today).getDay() + 7) % 7 || 7),
        mine = (t) => upList(t).filter((x) => x.u.k === u.k);
      const o = {
        st: statusOf(u.k),
        cross: !!S.cross.seen[u.k],
        rf: rfQueue(tomorrow()).some((x) => x.k === u.k),
        proj: mine("proj").length,
        game: mine("game").length,
        pj: nextProject()?.u.k === u.k,
        first: upList("proj")[0]?.u.k === u.k,
        slot: dayPlan(sat).find((x) => x.id === "game")?.pj.u.k === u.k,
      };
      // Not doing this, and + Queue, work on a unit's own parts
      const g = mine("game")[0],
        left = upList("game").length;
      ACT.qx({ dataset: { ty: "game", r: g.ref, how: "skip" } });
      o.skip = upList("game").length === left - 1;
      const q = upList("proj").at(-1);
      qPut("proj", "sci", q.ref, "first");
      o.queued = upList("proj")[0].ref === q.ref && nextProject().ref === q.ref;
      ACT.qx({ dataset: { ty: "proj", r: q.ref } });
      o.unqueued = !wqList("proj").length;
      return o;
    });
    say(r.st === "completed" && !r.cross && r.rf, "main track: a finished unit is done and comes to the refresher", r);
    say(r.proj && r.game, "main track: its projects and games left are listed", r);
    say(r.pj && r.first, "main track: they come first in the project slot", r);
    say(r.slot, "main track: a game left is on the weekend's plan", r);
    say(r.skip, "Not doing this takes a unit's game off the list", r);
    say(r.queued && r.unqueued, "a unit's project can be queued and taken out", r);
    await p.close();
  }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
