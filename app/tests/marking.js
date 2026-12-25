/* Every question in every unit and board lesson is marked right: its own answer is taken as right (typed the ways a child types),
   True and False are the right way round, no answer points at an option that is not there, and nothing on a card reads "undefined".
   node marking.js <app url> */
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage();
  p.setDefaultTimeout(0);
  await p.goto(process.argv[2]);
  await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
  const { bad, n } = await p.evaluate(async () => {
    const bad = [];
    let n = 0;
    const say = (what, where, it) => bad.push(`${what}: ${where}: ${String(it?.p || "").slice(0, 90)}`),
      words = (html) => html.replace(/<[^>]*>/g, " "),
      typed = (a) => String(a).split(" / ")[0],
      fill = (where, it) => {
        if (!Array.isArray(it.a) || !it.a.length) return say("the answer is not a list", where, it);
        const B = fillBoxes(it);
        B.forEach((A) => {
          A.forEach((a) => {
            if (![typed(a), ` ${typed(a).toUpperCase()}.`].every((t) => fillOk(t, A)))
              say(`"${typed(a)}" is marked wrong`, where, it);
            if (/\d\/\d/.test(a) && fillOk(a.split("/")[0], A)) say(`half of ${a} is marked right`, where, it);
          });
          if (fillOk("zz", A)) say("anything is right", where, it);
        });
      };
    S = { ...fresh(), setup: true, board: "combined" };
    for (const id of Object.keys(DATA.units)) {
      const u = await fxLoad(id);
      fxCards(u).forEach((c) => {
        const at = words(c.html).match(/undefined (min|step|question)|\[object|: undefined\b/);
        if (at) say(`"${at[0]}" on a card`, id, { p: c.key });
        if (/\s(points|c[xy]|[xy][12]?|height|d)="[^"]*(NaN|undefined)/.test(c.html))
          say("a chart with no numbers", id, { p: c.key });
      });
      const seen = new Set(),
        test = (it) => {
          n++;
          if (it.t === "fill") fill(id, it);
          const box = document.createElement("div");
          box.innerHTML = fxItem(u, "k", it, 0, 1);
          const q = box.querySelector(".fxq[data-a]");
          if (!q) return;
          const o = [...q.querySelectorAll(".fxopt")].map((x) => x.textContent),
            right = o[+q.dataset.a];
          if (!right || o.length < 2 || new Set(o).size < o.length) say("the options are wrong", id, it);
          if (it.t !== "truefalse") return;
          const says = String(it.why).match(/^(True|False)\b/)?.[1];
          if (right.toLowerCase() !== String(it.a) || (says && says !== right))
            say("True and False the wrong way round", id, it);
        },
        walk = (o) => {
          if (!o || typeof o !== "object" || seen.has(o)) return;
          seen.add(o);
          if (o.t && o.p && "a" in o) test(o);
          else if (Array.isArray(o.options) && "a" in o && o.q) test({ ...o, t: "mcq", p: o.q });
          Object.values(o).forEach(walk);
        };
      walk(u);
      delete FXFULL[id];
    }
    for (const i of DATA.items)
      for (const w of i.c?.p?.worksheets || [])
        for (const it of w.sections.flatMap((s) => s[1])) {
          n++;
          if (it.t === "fill") fill(i.k, it);
          if (it.t === "mcq" && (it.opts || it.options)?.[it.a] == null) say("no such option", i.k, it);
        }
    // what children type
    [
      ["7,400", ["7400"], true],
      ["1,00,000 people", ["100000"], true],
      ["four", ["4"], true],
      ["4 legs", ["4"], true],
      ["14", ["4"], false],
      ["1", ["1/2"], false],
      ["1/2", ["2"], false],
      ["1 / 2", ["1/2"], true],
      ["½", ["1/2"], true],
      ["3½", ["3 1/2"], true],
      ["3 1/2", ["3"], false],
      ["3 1/2", ["1/2"], false],
      ["(1,3)", ["(1, 3)"], true],
      ["1, 3", ["(1, 3)"], true],
      ["3, 1", ["(1, 3)"], false],
      ["-5", ["5"], false],
      ["leaves", ["leaf / leaves"], true],
      ["bird", ["bird (e.g. myna)"], true],
      ["the melting point", ["melting point"], true],
      ["", ["x"], false],
    ].forEach(
      ([t, A, ok]) => fillOk(t, A) === ok || say(`"${t}" for ${A} should be ${ok ? "right" : "wrong"}`, "typing"),
    );
    return { bad, n };
  });
  bad.slice(0, 20).forEach((x) => console.log("marking FAIL " + x));
  console.log(bad.length ? `marking FAIL ${bad.length} of ${n}` : `marking ok (${n} questions)`);
  await b.close();
  process.exit(bad.length ? 1 : 0);
})();
