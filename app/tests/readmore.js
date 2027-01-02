// Core idea cards: "Read more" opens and closes and is read aloud only when open, the pictures stay with their paragraphs, questions
// from Optional cards say so, and an activity that needs the cards comes after them.
//   node app/tests/readmore.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright"),
  fs = require("fs"),
  path = require("path");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const SHOT = process.env.SHOT; // a folder: also save pictures
const DIR = path.join(__dirname, "../units"),
  UNITS = fs
    .readdirSync(DIR)
    .filter((f) => f.endsWith(".json"))
    .map((f) => JSON.parse(fs.readFileSync(path.join(DIR, f), "utf8")))
    .filter((u) => u.explanations);
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })).newPage(),
    errs = [];
  let bad = 0;
  const check = (name, ok, more = "") => {
    console.log((ok ? "ok   " : "FAIL ") + name + (ok ? "" : " " + more));
    if (!ok) bad++;
  };
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8 && (await p.$('[data-ob="next"]')); i++) {
    await p.click('[data-ob="next"]');
    await p.waitForTimeout(150);
  }
  await p.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
    commit();
  });
  // every folded card of every lesson holds all its words and pictures, in order
  const all = await p.evaluate(
    (units) => {
      const out = { folds: 0, wrong: [] },
        plain = (h) => Object.assign(document.createElement("div"), { innerHTML: h });
      for (const u of units)
        u.explanations.forEach((x, i) => {
          if (!x.fold) return;
          out.folds++;
          const el = plain(fxCardBody(u, i)),
            said = [...el.querySelectorAll("p")].map((n) => n.textContent),
            want = [x.description, ...x.more.filter((m) => typeof m === "string")],
            seen = [...el.children].filter((n) => n.tagName === "P").length;
          if (want.some((w) => !said.includes(w)) || seen < 2 || !el.querySelector("details p"))
            out.wrong.push(u.id + " " + (i + 1));
        });
      return out;
    },
    UNITS.filter((u) => u.explanations.some((x) => x.fold)),
  );
  check(
    `folded cards keep every paragraph (${all.folds} cards)`,
    all.folds > 90 && !all.wrong.length,
    all.wrong.join(),
  );
  const id = "sci.the-very-small.inside-the-atom.L5";
  await p.evaluate((id) => fxOpen(id, true, null, "expl"), id);
  await p.waitForTimeout(500);
  const order = await p.evaluate(() => {
    const u = FXU,
      SL = FXALL.sections;
    return fxTabOrder(u, SL, "main").map((i) => SL[i].id || SL[i].kind);
  });
  const ex = order.findIndex((x) => /^expl/.test(x));
  check(
    "the activity and the experiment come after the cards",
    ex >= 0 && order.indexOf("a3") > ex && order.indexOf("e1") > ex,
    order.join(),
  );
  check("the strip of lines is not in the way", !order.includes("a1"), order.join());
  const listed = await p.evaluate(() =>
    Object.values(DATA.units)
      .filter((u) => u.late)
      .filter((u) => {
        const P = u.parts.map(([id, title, kind]) => ({ id, title, kind })),
          ids = fxTabOrder({ id: u.id }, P, "main").map((i) => P[i].id);
        return u.late.some((id) => ids.includes(id) && ids.indexOf(id) < ids.indexOf("explanations"));
      })
      .map((u) => u.id),
  );
  check("the lists on Today and in the Library have the same order", !listed.length, listed.join());
  const at = await p.evaluate(() => FXALL.sections.findIndex((s) => s.kind === "explanations"));
  await p.evaluate((s) => fxGo(s, 0), at);
  await p.waitForTimeout(300);
  const card = p.locator("#fxDlg .fxc", { has: p.locator("details.fxlook summary", { hasText: "Read more" }) }).first(),
    words = () => card.evaluate((sec) => fxCardText(sec).length);
  check("there is a card with Read more", (await card.count()) === 1);
  const shut = await words();
  await card.locator("summary", { hasText: "Read more" }).scrollIntoViewIfNeeded();
  if (SHOT) await p.screenshot({ path: SHOT + "/shut.png" });
  await card.locator("summary", { hasText: "Read more" }).click();
  await p.waitForTimeout(200);
  check("a tap opens it", await card.locator("details.fxlook[open] p").first().isVisible());
  const open = await words();
  check("it is read aloud only when open", open > shut + 100, shut + " " + open);
  if (SHOT) await p.screenshot({ path: SHOT + "/open.png" });
  await card.locator("summary", { hasText: "Read more" }).click();
  check("a second tap closes it", (await words()) === shut);
  const step = await p.evaluate(() => {
    fxGo(
      FXALL.sections.findIndex((s) => s.id === "a3"),
      0,
    );
    const s = FXU.activities.find((x) => x.id === "a3").flow[0],
      sec = [...document.querySelectorAll("#fxDlg .fxc")].find((c) => c.textContent.includes(s.kid));
    return { shown: sec.innerText.includes(s.know), read: fxCardText(sec) === s.know + " " + s.kid };
  });
  check("a step teaches what it needs, and reads it aloud", step.shown && step.read, JSON.stringify(step));
  // what happened and why waits under a step until the child has tried it
  const why = await p.evaluate(() => {
    const u = { ...FXU, id: FXU.id },
      s = { id: "s1", mins: 1, kid: "Try it.", do: "", after: "First reason.\n\nSecond reason." },
      [, card] = fxFlowCards(u, "activities", { id: "zz", title: "T", mins: 1, flow: [s] }),
      sec = document.createElement("section");
    sec.innerHTML = card.html;
    sec.dataset.i = FXCARDS.push(card) - 1;
    const fold = sec.querySelector(".fxafter"),
      shut = fxCardText(sec);
    fold.open = true;
    const open = fxCardText(sec);
    FXCARDS.pop();
    return { name: fold.querySelector("summary").textContent, paras: fold.querySelectorAll("p").length, shut, open };
  });
  check(
    "the why of a step is folded, and read aloud only when open",
    why.name === "Tried it? See why" &&
      why.paras === 2 &&
      why.shut === "Try it." &&
      why.open.endsWith("Second reason."),
    JSON.stringify(why),
  );
  const quiz = UNITS.flatMap((u) =>
    (u.quiz || [])
      .map((q, i) => [u.id + " " + (i + 1), q.card && u.explanations[q.card - 1], i + 1])
      .filter(([, x, n]) => x && (x.tier !== "opt" || !x.quiz?.includes(n)))
      .map(([k]) => k),
  );
  check("each question from an Optional card and its card agree", !quiz.length, quiz.join());
  check("no errors in the page", !errs.length, errs.slice(0, 3).join(" | "));
  await b.close();
  process.exit(bad ? 1 : 0);
})();
