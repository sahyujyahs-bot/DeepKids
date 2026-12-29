/* Tracking: a family ticks, skips and unticks its lessons on Today for two weeks. What it did is counted here separately, and every
   screen that counts it (Tracking, the sky, each subject's page, the school report, the transcript, History) must say the same.
   node tracking.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html",
  T0 = Date.parse("2026-12-28T10:00:00+05:30");
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  await Promise.all(
    ["ncert", "cambridge", "nios", "own", "unschool"].map(async (way) => {
      const p = await b.newPage({ viewport: { width: 390, height: 800 }, timezoneId: "Asia/Kolkata" });
      p.on("pageerror", (e) => (bad++, console.log(`tracking ${way}: page error ${e.message}`)));
      await p.route(
        (u) => u.hostname !== "127.0.0.1",
        (q) => q.abort(),
      );
      await p.addInitScript((t0) => {
        const D = Date;
        window.__T = t0;
        window.Date = class extends D {
          constructor(...a) {
            super(...(a.length ? a : [window.__T]));
          }
          static now() {
            return window.__T;
          }
        };
      }, T0);
      await p.goto(URL);
      const out = await p.evaluate((way) => {
        const own = way === "own" || way === "unschool",
          out = [],
          no = (m, a, b) => String(a) !== String(b) && out.push(`${m}: ${a}, but it was ${b}`),
          FIN = new Set(),
          PARTS = {}, // chapter -> parts done
          DAYS = new Set(),
          hit = (sel) => {
            const e = document.querySelector(sel);
            if (e) e.click();
            return !!e;
          };
        ACC = "t";
        S = {
          ...fresh(),
          child: "Anu",
          setup: true,
          board: own ? "combined" : way,
          unschool: way === "unschool",
          subjects: own ? ["sci"] : ["math", "sci"],
          levels: { math: 3, sci: 3 },
          guide: { on: false },
          welcomed: 1,
          start: today,
          since: today,
        };
        commit();
        for (let n = 0; n < 14; n++) {
          tab = "today";
          ui.sheet = null;
          ui.day = null;
          render();
          const L = dayPlan(today).filter((i) => i.kind === "lesson" && !i.done);
          L.forEach((it, j) => {
            const k = it.u.k;
            if (n === 5) {
              ACT.ioskipday({ dataset: { act: "ioskip", id: it.id, date: today } }, null, "ioskip"); // a day only skipped
              return;
            }
            if (it.u.board === "unit") {
              // a DeepKids lesson is finished by its parts: every second one whole, the others left halfway
              const id = k.slice(5);
              if (n === 7) {
                // "We already did it": the whole lesson is done and does not come back
                ACT.iofin({ dataset: { act: "iofin", id: it.id, date: today } }, null, "iofin");
                if (dayPlan(addDays(today, 1)).some((i) => i.u?.k === k))
                  out.push(k + " comes back after We already did it");
                FIN.add(k);
                PARTS[k] = fxCoreOf(DATA.units[id].parts).length;
                DAYS.add(today);
                return;
              }
              if (n === 8) {
                // the tick: a day of it is done, so it is begun
                if (way === "own" && !hit(`[data-act="tlcheck"][data-id="${it.id}"]`)) out.push("no tick for " + k);
                if (way === "own") {
                  no("a ticked lesson", statusOf(k), "learning");
                  PARTS[k] = PARTS[k] || 0;
                  DAYS.add(today);
                }
                return;
              }
              const D = (fxSt().done[id] = fxSt().done[id] || {}),
                core = fxCoreOf(DATA.units[id].parts);
              core.slice(0, n % 2 ? core.length : 3).forEach((q) => (D["man:" + q[0]] = 1));
              fxStamp(id);
              commit();
              if (n % 2) FIN.add(k);
              const now = n % 2 ? core.length : 3;
              if (now > (PARTS[k] || 0)) DAYS.add(today);
              PARTS[k] = Math.max(now, PARTS[k] || 0);
              return;
            }
            if (!hit(`[data-act="tlcheck"][data-id="${it.id}"]`)) return out.push(`day ${n}: no tick for ${it.id}`);
            if (n === 3 && j === 0) {
              const on = dayPlan(today).find((i) => i.kind === "lesson" && i.done && i.u.k === k);
              if (!hit(`[data-act="tlcheck"][data-id="${on?.id}"]`)) out.push("no way to untick " + it.id);
              return; // unticked again: as if it was never done
            }
            const P = (PARTS[k] = PARTS[k] || new Set());
            P.add(it.n);
            DAYS.add(today);
            if (P.size === sessionsFor(it.u)) FIN.add(k);
          });
          window.__T += 864e5;
          rollDay();
        }
        render();
        const parts = (k) => (PARTS[k]?.size ?? PARTS[k]) || 0,
          bySub = (s) => [...FIN].filter((k) => unitByK(k).subj === s).length,
          text = (h) => {
            const d = document.createElement("div");
            d.innerHTML = h;
            return d;
          },
          tile = (h, name) =>
            [...text(h).querySelectorAll(".tile")].find((t) => t.querySelector("span").textContent.startsWith(name))
              ?.firstChild.textContent;
        if (!FIN.size && way !== "cambridge") out.push("nothing was finished, so this proves little");
        // Tracking
        no("Tracking, lessons finished", tile(trackView(), "topics finished"), FIN.size);
        no("Tracking, study days", tile(trackView(), "study days"), DAYS.size);
        // the sky
        no(
          "Sky, stars lit",
          skyGroups().reduce((a, g) => a + g.D.length, 0),
          FIN.size,
        );
        no(
          "Overview, days of learning",
          +overviewView().match(/<b>(\d+)<\/b><span class="xs muted">days? of/)[1],
          DAYS.size,
        );
        // the school report and the transcript
        const D = schoolData();
        no("School report, study days", D.ds.length, DAYS.size);
        const row = [...text(transcriptDoc()).querySelectorAll("table")][1];
        S.subjects.forEach((s) => {
          const lev = levelUnits(s, levelOf(s)),
            R = D.subs.find((x) => x.s === s),
            x = subjStats(s),
            tr = [...row.querySelectorAll("tr")].find((t) => t.firstChild.textContent === SUBJ[s]);
          no(`${s}: school report, finished`, R.L.filter((c) => c.fin).length, bySub(s));
          no(`${s}: transcript, finished`, tr.children[2].textContent, bySub(s));
          no(
            `${s}: transcript, started`,
            +tr.children[2].textContent + +tr.children[3].textContent,
            Object.keys(PARTS).filter((k) => unitByK(k).subj === s).length,
          );
          no(`${s}: its page, lessons in the level`, x.us.length, lev.length);
          no(`${s}: its page, finished`, x.completed, lev.filter((u) => FIN.has(u.k)).length);
          no(
            `${s}: its page, parts done`,
            x.parts,
            lev.reduce((a, u) => a + parts(u.k), 0),
          );
          if (x.us.some((u) => u.subj !== s)) out.push(`${s}: another subject's lesson on its page`);
          skyGroups().forEach(
            (g) => g.L.length !== new Set(g.L.map((u) => u.k)).size && out.push(`${g.name}: twice in the sky`),
          );
        });
        // History: each thing once, and nothing that was only skipped
        const H = doneItems().filter((x) => x.ty === "les"),
          ids = H.map((x) => x.title + "|" + x.u?.k);
        if (new Set(ids).size !== ids.length) out.push("History has a line twice");
        H.filter((x) => x.date === addDays("2026-12-28", 5)).forEach((x) =>
          out.push(`History has ${x.title} (${x.u?.k}) on the day all was skipped`),
        );
        no("History, lessons finished", H.filter((x) => x.u && !/^Part /.test(x.title)).length, FIN.size);
        // the time adds up: each subject, and each month
        no("Time: subjects add up", Math.round(D.subs.reduce((a, x) => a + x.mins, 0)), Math.round(D.mins));
        no("Time: months add up", Math.round(Object.values(D.months).reduce((a, m) => a + m.m, 0)), Math.round(D.mins));
        // the five lists of states hold each lesson once, where its state says
        const L5 = stateLists(),
          all = Object.entries(L5).flatMap(([st, L]) => L.map((u) => [st, u.k]));
        all.forEach(([st, k]) => statusOf(k) !== st && out.push(`${k} is ${statusOf(k)}, listed as ${st}`));
        no("States, lessons begun", new Set(all.map((x) => x[1])).size, Object.keys(PARTS).length);
        out.unshift(`${Object.keys(PARTS).length} begun, ${FIN.size} finished, ${DAYS.size} days`);
        return out;
      }, way);
      if (out.length > 1) bad++;
      console.log(`tracking ${way} (${out.shift()}): ${out.length ? "FAIL\n   " + out.join("\n   ") : "ok"}`);
    }),
  );
  console.log(bad ? `tracking: ${bad} FAILED` : "tracking: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
