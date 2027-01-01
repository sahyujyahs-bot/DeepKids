// Reading aloud marks each word on the screen as it is said: on a card, a step, a whole story, a page and a sheet, with a pretend
// voice that gives word signals and one that gives none.   node app/tests/readalong.js http://127.0.0.1:8765/app.html
const { chromium } = require("playwright");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
const SHOT = process.env.SHOT; // a folder: also save a picture while a word is marked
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
  // each word takes 12 ms; what is marked is noted beside the word being said
  await p.addInitScript(() => {
    window.LOG = [];
    window.FAKE = { signals: true, ms: 12 };
    const marked = () => [...(CSS.highlights.get("reading") || [])].map(String).join("");
    window.marked = marked;
    window.SpeechSynthesisUtterance = class {
      constructor(t) {
        this.text = t;
      }
    };
    let cur = {};
    const synth = {
      getVoices: () => [],
      cancel: () => (cur.dead = true),
      speak(u) {
        const me = (cur = {}),
          words = [...u.text.matchAll(/\S+/g)];
        let i = 0;
        setTimeout(() => !me.dead && u.onstart?.({}), 1);
        const t = setInterval(() => {
          if (me.dead) return clearInterval(t);
          const w = words[i++];
          if (!w) {
            clearInterval(t);
            return u.onend?.({});
          }
          if (FAKE.signals) u.onboundary?.({ name: "word", charIndex: w.index });
          LOG.push([w[0], marked()]);
        }, FAKE.ms);
      },
    };
    Object.defineProperty(window, "speechSynthesis", { value: synth, configurable: true });
  });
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
    S.voiceGap = 0;
    commit();
  });
  // how many of the words said had that very word marked
  const listen = async (ms) => {
    await p.waitForFunction(() => !voxOn, null, { timeout: ms }).catch(() => p.evaluate(() => voxCtl("stop")));
    return p.evaluate(() => {
      const key = (x) => x.toLowerCase().replace(/[^\p{L}\p{M}\p{N}]/gu, ""),
        said = LOG.filter((x) => key(x[0])),
        miss = said.filter(([w, m]) => !m || !key(w).startsWith(key(m)));
      LOG.length = 0;
      return {
        n: said.length,
        part: said.length ? 1 - miss.length / said.length : 0,
        miss: miss.slice(0, 6),
        left: marked(),
      };
    });
  };
  const good = (name, r, least = 0.97) => {
    check(
      `${name}: the word said is the word marked (${r.n} words, ${Math.round(r.part * 100)}%)`,
      r.n > 2 && r.part >= least,
      JSON.stringify(r.miss),
    );
    check(`${name}: no mark is left at the end`, r.left === "", r.left);
  };
  const units = (
    process.env.UNITS || "sci.water.water-cycle.L3,sci.light.shadows.L2,sci.the-very-small.atoms.L5"
  ).split(",");
  for (const id of units) {
    await p.evaluate((id) => fxOpen(id, true, null, "expl"), id);
    await p.waitForTimeout(500);
    const parts = await p.evaluate(() => FXALL.sections.map((s) => s.kind));
    let n = 0,
      sum = 0;
    const miss = [];
    for (let s = 0; s < parts.length; s++) {
      await p.evaluate((s) => fxGo(s, 0), s);
      await p.waitForTimeout(60);
      // every card of the part, its words placed without waiting for a voice
      const r = await p.evaluate(() =>
        [...document.querySelectorAll("#fxDlg .fxc")].map((sec) => {
          const t = fxCardText(sec) || "",
            w = voxPlaces(voxSentences(t), [sec]).flatMap((x) => x.words);
          return {
            n: w.length,
            ok: w.filter((x) => x.g).length,
            key: sec.dataset.key,
            no: w.filter((x) => !x.g).map((x) => x.k),
          };
        }),
      );
      for (const c of r) {
        n += c.n;
        sum += c.ok;
        if (c.ok < c.n * 0.9) miss.push([c.key, c.ok, c.n, c.no.slice(0, 8).join(" ")]);
      }
    }
    check(
      `${id}: every card's words are found on the screen (${sum} of ${n})`,
      sum / n > 0.98 && !miss.length,
      JSON.stringify(miss.slice(0, 12)),
    );
  }
  // a card, by its button
  const go = (k) =>
    p.evaluate((k) => {
      fxOpen("sci.water.water-cycle.L3", true, null, "expl");
      fxGo(
        FXALL.sections.findIndex((s) => s.kind === k),
        0,
      );
    }, k);
  const kinds = await p.evaluate(() => [...new Set(FXALL.sections.map((s) => s.kind))]);
  const cards = kinds.find((k) => /expl|cards/.test(k)) || kinds[1];
  await go(cards);
  await p.waitForTimeout(400);
  await p.click('#fxDlg [data-fx="read"]');
  if (SHOT) {
    await p.waitForTimeout(500);
    await p.screenshot({ path: SHOT + "/card.png" });
  }
  good("a card", await listen(20000));
  // a voice that gives no word signals: the mark still moves, in order, word after word
  await p.evaluate(() => {
    Object.assign(FAKE, { signals: false, ms: 300 });
    voxPace = 0;
  });
  await p.click('#fxDlg [data-fx="read"]');
  await p.waitForTimeout(6000);
  const marks = await p.evaluate(() => [...new Set(LOG.map((x) => x[1]))]);
  check("without word signals the mark still moves", marks.length > 8, marks.join(" "));
  await p.evaluate(() => voxCtl("pause"));
  const held = await p.evaluate(() => marked());
  await p.waitForTimeout(400);
  check("paused: the mark waits on its word", held && held === (await p.evaluate(() => marked())));
  await p.evaluate(() => voxCtl("stop"));
  check("stopped: the mark goes", (await p.evaluate(() => marked())) === "");
  await p.evaluate(() => {
    Object.assign(FAKE, { signals: true, ms: 12 });
    LOG.length = 0;
  });
  // the whole story, over several cards: the page follows the voice
  await p.evaluate(() => {
    for (let s = 0; s < FXALL.sections.length && !document.querySelector('#fxDlg [data-fx="readall"]'); s++) fxGo(s, 0);
  });
  await p.waitForTimeout(600);
  const top = await p.evaluate(() => document.querySelector("#fxDlg .fxpage").scrollTop);
  await p.click('#fxDlg [data-fx="readall"]');
  await p.waitForTimeout(6000);
  const at = await p.evaluate(() => [...(CSS.highlights.get("reading") || [])][0]?.getBoundingClientRect().top);
  check(
    "the story: the page follows the voice",
    (await p.evaluate(() => document.querySelector("#fxDlg .fxpage").scrollTop)) > top + 200 && at > 0 && at < 844,
    "word at " + at,
  );
  good("the whole story", await listen(60000));
  await p.evaluate(() => fxClose());
  await p.waitForTimeout(300);
  const heads = new Set();
  for (const t of ["today", "week", "library", "stream"]) {
    await p.evaluate((t) => {
      if (sheet.open) sheet.close();
      ui.sheet = null;
      tab = t;
      render();
      LOG.length = 0;
      readNow();
    }, t);
    heads.add(await p.evaluate(() => document.getElementById("main").innerText.slice(0, 200)));
    good("the page " + t, await listen(8000), 0.9);
  }
  check("each page read was its own page", heads.size === 4);
  await p.evaluate(() => {
    openSheet({ mode: "reminders" });
    readNow();
  });
  check("a sheet is open", await p.evaluate(() => sheet.open && voxOn));
  good("a sheet", await listen(20000), 0.9);
  check("no errors in the page", !errs.length, errs.slice(0, 3).join(" | "));
  await b.close();
  process.exit(bad ? 1 : 0);
})();
