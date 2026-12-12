/* HomeShelf: a thing can have several photos (the box from different sides). With AI on they are read at once and the
   thing matches more lessons; without AI the photos are just kept. A photo can be taken off. */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
const PNG = Buffer.from(
  "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==",
  "base64",
);
(async () => {
  const b = await chromium.launch(),
    bad = [];
  const open = async () => {
    const p = await b.newPage({ viewport: { width: 400, height: 1000 } });
    p.on("pageerror", (e) => bad.push("page error: " + e.message.slice(0, 160)));
    await p.addInitScript(
      (state) => {
        if (sessionStorage.getItem("dk-t")) return;
        sessionStorage.setItem("dk-t", "1");
        localStorage.setItem("dk-acct", "919876543210");
        localStorage.setItem("dk-state-919876543210", JSON.stringify(state));
      },
      {
        setup: true,
        board: "combined",
        boards: [],
        child: "Lir",
        age: 8,
        subjects: ["sci"],
        levels: { sci: 3 },
        picked: { sci: 1 },
        inv: [{ id: "g1", name: "EscapeGravity", cat: "game" }],
      },
    );
    await p.goto(URL);
    await p.waitForFunction("typeof S !== 'undefined' && S && S.setup", null, { timeout: 15000 });
    await p.evaluate(
      "S.guide = { on: false }; document.getElementById('guide')?.remove(); tab = 'library'; ui.lt = 'have'; render()",
    );
    return p;
  };
  const files = [1, 2].map((n) => ({ name: `side${n}.png`, mimeType: "image/png", buffer: PNG }));

  // with AI: both photos are kept and read; the thing matches more lessons
  {
    const p = await open();
    await p.evaluate(() => {
      window.__imgs = 0;
      IMGOK = true;
      SAMPLE = {
        limits: async () => ({ images: true }),
        json: async (prompt, opt) => {
          window.__imgs = (opt.images || []).length;
          return {
            name: "Escape Gravity",
            by: "A maker",
            kind: "board game",
            ages: "8+",
            note: "A board game for 2 to 4 players about rockets.",
            chapters: everyUnit()
              .filter((u) => !(shelfUse().g1 || []).some((x) => x.k === u.k))
              .slice(0, 2)
              .map((u) => u.k),
            concepts: [],
          };
        },
      };
    });
    const before = await p.evaluate("(shelfUse().g1 || []).length");
    await p.setInputFiles('input[data-invpic="g1"]', files);
    await p
      .waitForFunction("S.inv[0].chapters?.length > 0", null, { timeout: 10000 })
      .catch(() => bad.push("the box was not read"));
    const s = await p.evaluate(
      "({ n: S.inv[0].imgs?.length, img: !!S.inv[0].img, note: S.inv[0].note, kind: S.inv[0].kind, ages: S.inv[0].ages, sent: window.__imgs, reading: !!ui.readingBox?.g1 })",
    );
    if (s.n !== 2 || !s.img) bad.push("expected 2 photos kept, saw " + s.n);
    if (s.sent !== 2) bad.push("the AI was sent " + s.sent + " photos, not 2");
    if (!s.note || s.kind !== "board game" || s.ages !== "8+")
      bad.push("the details were not kept: " + JSON.stringify(s));
    if (s.reading) bad.push("still showing 'Reading the box'");
    const after = await p.evaluate("(shelfUse().g1 || []).length");
    if (after <= before) bad.push(`the thing should match more lessons after reading (${before} -> ${after})`);
    if ((await p.$$(".thingpics .thingph")).length !== 2) bad.push("the photos are not shown on the card");
    await p.evaluate("document.querySelector('.thingph button').click()");
    if ((await p.evaluate("S.inv[0].imgs.length")) !== 1) bad.push("a photo could not be removed");
    await p.close();
  }

  // without AI: the photos are kept, nothing is read
  {
    const p = await open();
    await p.evaluate("SAMPLE = null; IMGOK = false");
    await p.setInputFiles('input[data-invpic="g1"]', files);
    await p
      .waitForFunction("S.inv[0].imgs?.length === 2", null, { timeout: 10000 })
      .catch(() => bad.push("photos were not kept without AI"));
    if (await p.evaluate("!!S.inv[0].note")) bad.push("details appeared without AI");
    await p.close();
  }
  await b.close();
  console.log(bad.length ? "shelfphotos FAIL\n" + bad.join("\n") : "shelfphotos ok");
  process.exit(bad.length ? 1 : 0);
})();
