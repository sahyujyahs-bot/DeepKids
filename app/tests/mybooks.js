// My books: a photo of a book page becomes lessons (with a stand-in for the AI), and those lessons open as chapters,
// give quiz questions, and can be added to the plan.
//   node app/tests/mybooks.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const PNG = Buffer.from(
  "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg==",
  "base64",
);
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 400, height: 860 } })).newPage(),
    errs = [],
    out = [];
  p.on("pageerror", (e) => errs.push(e.message));
  p.on("dialog", (d) => d.accept());
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.evaluate(() => {
    Object.assign(S, {
      setup: true,
      child: "Liri",
      age: 8,
      board: "ncert",
      subjects: ["sci", "math"],
      levels: { sci: 3, math: 3 },
    });
    S.guide = { on: false };
    ob = null;
    // a stand-in for the AI: first the list of lessons, then each lesson
    let calls = 0;
    const lesson = (t) => ({
      title: t,
      summary: "How seeds grow into plants.",
      goals: ["By the end your child can say what a seed needs to grow."],
      words: [["seed", "the part of a plant that grows into a new plant"]],
      kept: ["A seed holds a baby plant.", "Water wakes it."],
      fixed: [{ said: "Seeds need no water", right: "Seeds need water to wake", why: "Water starts growth." }],
      added: ["Warmth helps too."],
      voices: [
        {
          who: "Village farmers",
          status: "accepted",
          idea: "Saving the best seed.",
          then: "Not written down.",
          now: "Seed banks do it.",
          ask: "Why save seed?",
        },
        { who: "x" },
      ],
      days: [
        {
          n: 1,
          title: "Seeds",
          goal: "Look at seeds",
          steps: [{ kind: "read", title: "Read page 2", mins: 10, do: "Read page 2 aloud." }, { kind: "bad" }],
        },
      ],
      worksheets: [
        {
          title: "Seeds",
          sections: [
            [
              "A. Seeds",
              [
                { t: "mcq", p: "What does a seed need?", opts: ["Water", "Sand"], a: 0 },
                { t: "mcq", p: "broken", opts: ["x"], a: 5 },
              ],
            ],
          ],
        },
      ],
      check: [
        { q: "What does a seed need to grow?", a: "Water, air and warmth." },
        { q: "Where is the new plant?", a: "Inside the seed." },
      ],
    });
    // a stand-in for each job the AI is asked to do, told apart by what the prompt asks
    let lessonNo = 0;
    SAMPLE = {
      json: async (prompt) => {
        if (prompt.startsWith("Read the attached"))
          return { title: "Plants", topics: ["seeds", "roots"], text: "Seeds grow into plants. Roots drink water." };
        if (prompt.includes("List the lessons"))
          return {
            lessons: [
              { title: "Seeds", pages: "1-2" },
              { title: "Roots", pages: "3-4" },
            ],
          };
        if (prompt.startsWith("Summarise")) return { summary: "Seeds grow into plants.", points: ["Seeds need water"] };
        if (prompt.startsWith("Write 8 questions")) return { quiz: [{ q: "What do roots drink?", a: "Water" }] };
        if (prompt.startsWith("Check this material"))
          return { fix: [{ said: "Roots eat sun", right: "Roots drink water", why: "Leaves use sun." }] };
        return lesson(++lessonNo === 1 ? "Seeds" : "Roots");
      },
      limits: async () => ({ images: true }),
    };
    // the AI's first answer is sometimes unreadable: the app asks once more
    const real = SAMPLE.json;
    let unreadable = true;
    SAMPLE.json = async (...a) => {
      if (unreadable) {
        unreadable = false;
        throw Object.assign(new Error("No JSON in the answer"), { code: "invalid_json" });
      }
      return real(...a);
    };
    tab = "library";
    ui.lt = "mine";
    render();
  });
  // on a phone the picker takes the page away, and the page draws again as it comes back, before the choice is reported
  const [chooser] = await Promise.all([p.waitForEvent("filechooser"), p.click("label:has(#mbFile)")]);
  await p.evaluate(() => document.dispatchEvent(new Event("visibilitychange")));
  await chooser.setFiles({ name: "back.pdf", mimeType: "application/pdf", buffer: Buffer.from("%PDF-1.4\n%%EOF") });
  await p.waitForTimeout(300);
  out.push("file kept when the page is drawn as the picker closes: " + (await p.evaluate(() => ui.mbFiles?.[0]?.name)));
  // after choosing a file, the button that reads it is on screen, not under the bottom bar
  await p.setInputFiles("#mbFile", {
    name: "notes.pdf",
    mimeType: "application/pdf",
    buffer: Buffer.from("%PDF-1.4\n%%EOF"),
  });
  await p.waitForTimeout(300);
  const seen = await p.evaluate(() => {
    const r = document.querySelector('[data-act="mbmake"]').getBoundingClientRect();
    return r.top > 0 && r.bottom < innerHeight - 90;
  });
  out.push("read button on screen after choosing a file: " + seen);
  // a phone's file picker often gives a PDF with no type: it is still a PDF, and a file we cannot use is said so
  const pick = await p.evaluate(() => {
    const pick = (...f) => onMyBookFiles({ files: f, value: "x" });
    pick(new File(["%PDF-1.4"], "notes.pdf", { type: "" }));
    const pdf = (ui.mbFiles || []).map((f) => f.name + ":" + f.type);
    pick(new File(["x"], "page.JPG", { type: "" }));
    pdf.push(...ui.mbFiles.map((f) => f.name + ":" + f.type));
    pick(new File(["x"], "notes.docx", { type: "" }));
    return [pdf.join(), (ui.mbFiles || []).length, document.querySelector(".toast")?.innerText || ""];
  });
  out.push("pdf without a type: " + JSON.stringify(pick));
  await p.setInputFiles("#mbFile", { name: "plants.png", mimeType: "image/png", buffer: PNG });
  await p.waitForTimeout(200);
  await p.selectOption("#mbSubj", "sci");
  await p.click('[data-act="mbpick"][data-do="lessons"]');
  await p.click('[data-act="mbmake"]');
  await p.waitForTimeout(1200);
  const r = await p.evaluate(() => {
    const L = myBookItems();
    return {
      lessons: L.map(
        (u) =>
          `${u.title}: ${u.c.p.days.length} day, ${u.c.p.days[0].steps.length} step, ${u.c.p.worksheets[0].sections[0][1].length} worksheet question, ${u.c.p.check.length} questions`,
      ),
      found: !!unitByK(L[0]?.k),
      bank: qBank(L[0]).length,
      shown: document.getElementById("main").innerText.includes("Seeds"),
    };
  });
  out.push(JSON.stringify(r));
  // later, from the card: a summary, a quiz and a check for mistakes; the matches are listed
  for (const k of ["summary", "quiz", "fix"]) {
    await p.click(`[data-act="mbdo"][data-do="${k}"]`);
    await p.waitForTimeout(400);
  }
  out.push(
    "card: " +
      (await p.evaluate(() => {
        const x = document.getElementById("main").innerText;
        return JSON.stringify({
          summary: document.getElementById("main").textContent.includes("Seeds grow into plants."),
          quiz: document.getElementById("main").textContent.includes("What do roots drink?"),
          fix: document.getElementById("main").textContent.includes("Roots drink water"),
          matches: [...document.querySelectorAll(".mfold summary")].some((s) =>
            s.innerText.includes("What we have on it"),
          ),
          kept: mbBook(S.mine.books[0].id).text.length > 10,
        });
      })),
  );
  // added to a matching unit, it is one more part at the end of that unit, for this family
  const att = await p.evaluate(async () => {
    const b = S.mine.books[0],
      hits = mbUnitHits(b);
    if (!hits.length) return "no unit matches";
    const id = hits[0].k.slice(5);
    document.querySelector(`[data-act="mbattach"][data-u="${id}"]`).click();
    const u = await fxLoad(id),
      C = fxCards(u),
      s = C.sections[C.sections.length - 1];
    return JSON.stringify({
      part: s.kind + ":" + s.title,
      cards: C.filter((c) => c.sec === s.id).length,
      main: fxTabOrder(u, C.sections, "main").includes(C.sections.length - 1),
    });
  });
  out.push("added to a unit: " + att);
  out.push(
    "lesson without its own questions: " +
      (await p.evaluate(() => {
        const day = { days: [{ steps: [{ do: "Read it" }] }], words: [["seed", "a baby plant"]] },
          bad = (x) => {
            try {
              mbPack(x, { title: "t" });
            } catch (e) {
              return e.message;
            }
          };
        return JSON.stringify([mbPack(day, { title: "t" }).check.length, bad({}), bad({ days: [] })]);
      })),
  );
  if (process.env.SHOT) {
    await p.evaluate(() => document.querySelectorAll(".mbcard details").forEach((d) => (d.open = true)));
    await p.locator(".mbcard").first().screenshot({ path: process.env.SHOT });
  }
  await p.evaluate(() => {
    dkUnitOpen = () => true; // the check is of the part, not of the free week
    return fxOpen(mbUnitHits(S.mine.books[0])[0].k.slice(5), true);
  });
  await p.waitForTimeout(1500);
  out.push(
    "unit opens with the part: " +
      (await p.evaluate(() =>
        [...document.querySelectorAll("dialog[open]")].some((d) => d.innerText.includes("Plants")),
      )),
  );
  await p.evaluate(() => fxClose());
  await p.click('[data-act="chapter"][data-k^="mine|"]');
  await p.waitForTimeout(500);
  out.push(
    "chapter sheet: " +
      (await p.evaluate(
        () => sheet.open && document.getElementById("sheetBody").innerText.slice(0, 120).replace(/\s+/g, " "),
      )),
  );
  out.push(
    "lesson page: " +
      JSON.stringify(
        await p.evaluate(() => {
          const x = document.getElementById("main").innerText;
          return [
            x.includes("Everything from your notes"),
            x.includes("Corrected"),
            x.includes("Added by DeepKids"),
            !!document.querySelector('[data-act="mbteach"]'),
          ];
        }),
      ),
  );
  out.push(
    "IAm teaches the lesson: " +
      JSON.stringify(
        await p.evaluate(() => {
          S.aiPlan = "on";
          document.querySelector('[data-act="mbteach"]').click();
          const [ctx, inp] = tutPrompt("", true);
          return [
            document.getElementById("fxTutor").open,
            TUT.flow.main.map((s) => s.title),
            ctx.includes("A seed holds a baby plant"),
            ctx.includes("Seeds need water to wake"),
          ];
        }),
      ),
  );
  await p.evaluate(() => document.getElementById("fxTutor").close());
  await p.evaluate(() => goBack());
  await p.waitForTimeout(300);
  await p.click('[data-act="mbplan"]');
  await p.waitForTimeout(300);
  out.push(
    "in the plan: " +
      (await p.evaluate(() => {
        const k = myBookItems()[0].k;
        return (S.extra.sci || []).includes(k) + " | scheduled: " + plannedUnits("sci").some((u) => u.k === k);
      })),
  );
  console.log(out.join("\n"));
  console.log("errors", errs.length ? errs.join(" | ") : "none");
  await b.close();
})();
