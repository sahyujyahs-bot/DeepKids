/* Lists by subject: with two subjects, every list that offers a choice of subject shows only that subject's things, the two
   subjects together make the whole list, and nothing is in it twice.   node subjectlists.js <app url> */
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  await Promise.all(
    ["ncert", "cambridge", "nios"].map(async (board) => {
      const p = await b.newPage({ viewport: { width: 390, height: 800 } });
      p.on("pageerror", (e) => (bad++, console.log(`subjectlists ${board}: page error ${e.message}`)));
      await p.route(
        (u) => u.hostname !== "127.0.0.1",
        (q) => q.abort(),
      );
      await p.goto(URL);
      const r = await p.evaluate((board) => {
        const out = [];
        let seen = 0;
        ACC = "t";
        S = {
          ...fresh(),
          child: "Anu",
          setup: true,
          board,
          subjects: ["math", "sci"],
          levels: { math: 3, sci: 3 },
          guide: { on: false },
          welcomed: 1,
          start: today,
        };
        commit();
        ["Space", "Cricket"].forEach(addInterest);
        // some of each subject finished, begun, with work done and a question got wrong
        S.subjects.forEach((s) => {
          plannedUnits(s)
            .slice(0, 4)
            .forEach((u, i) => {
              if (u.board === "unit") {
                const id = u.k.slice(5),
                  D = (fxSt().done[id] = {});
                fxCoreOf(DATA.units[id].parts)
                  .slice(0, i ? 4 : 99)
                  .forEach((q) => (D["man:" + q[0]] = 1));
                fxStamp(id);
              } else for (let n = 1; n <= (i < 2 ? sessionsFor(u) : 1); n++) logSession(u, "plan", n);
              const P = u.c?.p;
              if (P) {
                (P.worksheets || []).slice(0, 1).forEach((w) => ((S.tasks[u.k + "#" + w.id] ||= {}).ws = today));
                [...(P.experiments || []), ...(P.activities || [])]
                  .slice(0, 1)
                  .forEach((e) => ((S.tasks[u.k] ||= {})[e.id] = today));
              }
            });
        });
        commit();
        const main = document.getElementById("main"),
          // each row's own lesson, by what its button opens
          rows = () =>
            [...main.querySelectorAll("[data-k],[data-u],[data-key]")]
              .map((e) => {
                const k = e.dataset.k || e.dataset.key || e.dataset.u,
                  u =
                    unitByK(k) ||
                    unitByK("unit|" + k) ||
                    unitByK(k?.split("#")[0]) ||
                    unitByK(k?.slice(0, k.lastIndexOf("|")));
                return u && [u.subj, `${e.dataset.act || ""} ${k}`, u.k];
              })
              .filter(Boolean),
          look = (name, set) => {
            const got = {};
            for (const s of ["all", ...S.subjects]) {
              set(s);
              render();
              const R = rows();
              got[s] = new Set(R.map((x) => x[2]));
              seen += R.length;
              if (s !== "all")
                R.filter((x) => x[0] !== s)
                  .slice(0, 3)
                  .forEach((x) => out.push(`${name}, ${SUBJ[s]} chosen: shows ${x[1]}`));
            }
            const both = new Set(S.subjects.flatMap((s) => [...got[s]]));
            // a long list shows its first part, so the whole may hold fewer than the two halves, never something of neither
            const lost = [...got.all].filter((k) => !both.has(k));
            if (lost.length) out.push(`${name}: under All only: ${lost.slice(0, 3)}`);
          };
        tab = "week";
        for (const v of ["next", "finish", "shop", "refresh"]) {
          ui.seg = { week: v };
          ui.qf = "all";
          render();
          const kinds = [...new Set([...main.querySelectorAll('select[data-key="t"] option')].map((o) => o.value))];
          for (const t of kinds.length ? kinds : [""]) {
            const sel = main.querySelector('select[data-key="t"]');
            if (t && sel) ACT[sel.dataset.sel]({ dataset: { ...sel.dataset, t } }, null, sel.dataset.sel);
            // lessons in Up next have a picker of their own, which always has a subject chosen; no picker, nothing to check
            const own = main.querySelector('select[data-key="s"]')?.dataset.sel;
            if (own === "qf") look(`Plan ${v} ${t}`, (s) => (ui.qf = s));
            else if (own) look(`Plan ${v} ${t}`, (s) => s !== "all" && (ui.qs = s));
          }
        }
        tab = "journey";
        ui.seg = { journey: "history" };
        ui.hn = 999;
        look("History", (s) => (ui.hs = s));
        // History: "All" is the two subjects, and what has no subject
        const n = (s) => doneItems().filter((x) => (s ? x.u?.subj === s : !x.u)).length;
        if (doneItems().length !== n("math") + n("sci") + n("")) out.push("History: the subjects do not add up");
        return { out: [...new Set(out)], seen };
      }, board);
      if (r.out.length) bad++;
      console.log(
        `subjectlists ${board} (${r.seen} rows): ${r.out.length ? "FAIL\n   " + r.out.slice(0, 15).join("\n   ") : "ok"}`,
      );
    }),
  );
  console.log(bad ? `subjectlists: ${bad} FAILED` : "subjectlists: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
