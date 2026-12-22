// A tick, a filter or a saved answer changes only its own part of the screen, and what is left is exactly what a fresh
// drawing would show. Usage: node redraw.js <app url>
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
  const r = await p.evaluate(() => {
    const box = document.createElement("div");
    document.body.append(box);
    const from = (h) => ((box.innerHTML = h), [...box.querySelectorAll("*")]),
      to = (h) => {
        redraw(box, h);
        const t = document.createElement("div");
        t.innerHTML = h;
        return box.isEqualNode(t);
      },
      out = {};
    // random lists, changed at random, always end as a fresh drawing would
    let seed = 7;
    const rnd = (n) => (seed = (seed * 48271) % 2147483647) % n,
      el = (n) => {
        const k = rnd(9);
        return k < 2
          ? `text ${n}`
          : `<${["p", "div", "section"][k % 3]} class="c${rnd(4)}" ${k > 6 ? `data-x="${n}"` : ""}>${k % 2 ? n : `<b>${n}</b><i>${rnd(5)}</i>`}</${["p", "div", "section"][k % 3]}>`;
      },
      list = () => Array.from({ length: rnd(14) }, (_, i) => el(i)).join("");
    out.random = 0;
    for (let i = 0; i < 600; i++) {
      from(`<div>${list()}</div>`);
      if (!to(`<div>${list()}</div>`)) out.random++;
    }
    const rows = (L) => L.map((x) => `<div class="row"><b>${x}</b></div>`).join("");
    from(rows([1, 2, 3, 4]));
    const four = box.lastChild;
    to(rows([1, 3, 4]));
    out.removed = box.lastChild === four;
    to(rows([0, 1, 3, 4]));
    out.added = box.lastChild === four;
    from(
      `<img src="data:,"><button class="tick" aria-pressed="false">Tick</button><video></video><div class="bar"><span style="width:10%"></span></div>`,
    );
    const [img, tick, vid, , fill] = box.querySelectorAll("*");
    to(
      `<img src="data:,"><button class="tick on" aria-pressed="true">Tick</button><video></video><div class="bar"><span style="width:60%"></span></div>`,
    );
    out.kept =
      [img, tick, vid, fill].every((e) => box.contains(e)) &&
      tick.className === "tick on" &&
      fill.style.width === "60%";
    // a word typed in a box that goes back to empty when the screen says so
    from(`<input value=""><p>1</p>`);
    box.firstChild.value = "typed";
    to(`<input value=""><p>2</p>`);
    out.field = box.firstChild.value === "";
    box.remove();
    // the real screens of a family: every one, redrawn after a change, against a fresh drawing
    S = {
      ...fresh(),
      setup: true,
      child: "Liri",
      age: 8,
      start: today,
      subjects: ["sci", "math"],
      board: "combined",
      plus: true,
      levels: { sci: 3, math: 3 },
    };
    ACC = "x";
    ob = null;
    const real = redraw,
      bad = [];
    window.redraw = (root, h) => {
      real(root, h);
      const t = document.createElement("div");
      t.append(htmlToEl(h));
      if (
        ![...root.childNodes].every((x, i) => x.isEqualNode(t.childNodes[i])) ||
        root.childNodes.length !== t.childNodes.length
      )
        bad.push(tab + "/" + (ui.sheet?.mode || ""));
    };
    const card = {};
    for (const t of ["today", "week", "journey", "library", "stream"]) {
      tab = t;
      ui.sheet = null;
      render();
      const was = document.querySelector("#main .wrap").lastElementChild;
      S.tl[today + "|warm"] = Date.now();
      (S.todos ??= []).push({ id: "t" + t, title: "Buy seeds " + t, date: today, who: "you" });
      commit();
      card[t] = document.contains(was);
      S.child = S.child + "a";
      commit();
      delete S.tl[today + "|warm"];
      commit();
    }
    out.bad = bad;
    out.card = card;
    return out;
  });
  say(r.random === 0, "600 random changes all end as a fresh drawing would", r.random);
  say(r.removed && r.added, "taking a row away or adding one leaves the others in place", r);
  say(r.kept, "pictures, videos, a ticked button and a growing bar stay the same things on the screen");
  say(r.field, "a box is emptied when the screen says it is empty");
  say(!r.bad.length, "every tab, redrawn after a change, is what a fresh drawing shows", r.bad);
  say(Object.values(r.card).every(Boolean), "a change on a tab does not rebuild it", r.card);
  say(!errs.length, "no page errors", errs);
  await b.close();
  process.exit(fails ? 1 : 0);
})();
