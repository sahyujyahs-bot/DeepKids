// Records the demo video: the real app (desktop size) in a browser window on the night band, with a tap ring and captions.
//   node record.js http://127.0.0.1:8808/app.html <out dir>      (then: ffmpeg turns the .webm into demo.mp4)
const { chromium } = require("playwright");
const fs = require("fs"),
  path = require("path");
const [URL, OUT] = process.argv.slice(2);
const WRAP = (
  src,
) => `<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rozha+One&family=Mukta:wght@400;600;700&display=swap">
<style>*{box-sizing:border-box}body{margin:0;width:1920px;height:1080px;background:#1E1436;overflow:hidden;font-family:Mukta,sans-serif}
.win{position:absolute;left:281px;top:28px;width:1357px;height:884px;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 10px 40px #0009}
.bar{height:36px;background:#e9ebf2;display:flex;align-items:center;gap:8px;padding:0 14px}.bar i{width:11px;height:11px;border-radius:50%;background:#c3c8d8}
.bar span{margin:0 auto;background:#fff;border-radius:99px;font-size:15px;padding:2px 60px;color:#646985}
iframe{border:0;width:1280px;height:800px;transform:scale(1.06);transform-origin:0 0;display:block}
#ring{position:absolute;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;border:5px solid #E8A317;box-shadow:0 0 0 10px #e8a31733;left:-100px;top:-100px;transition:left .7s ease,top .7s ease,transform .15s;pointer-events:none}
#ring.p{transform:scale(.7)}
#cap{position:absolute;left:260px;right:260px;bottom:22px;background:#1e1436e6;border:1px solid #ffffff22;color:#fff;border-radius:16px;padding:16px 26px;font:600 34px/1.3 Mukta;text-align:center;transition:opacity .4s}
#card{position:absolute;inset:0;background:#1E1436;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;transition:opacity .6s}
#card h1{font:400 96px 'Rozha One',serif;margin:0}#card p{font:600 38px Mukta;margin:0;color:#e9e4f5}#card small{font:500 26px Mukta;color:#b9b0d6}
</style><div class="win"><div class="bar"><i></i><i></i><i></i><span>app.deepkids.in</span></div><iframe id="app" src="${src}"></iframe></div>
<div id="ring"></div><div id="cap" style="opacity:0"></div>
<div id="card"><h1>DeepKids</h1><p id="ct">How the app works</p><small id="cs">Two minutes, for parents</small></div>`;
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch({ executablePath: chromium.executablePath() });
  const ctx = await b.newContext({
    viewport: { width: 1920, height: 1080 },
    recordVideo: { dir: OUT, size: { width: 1920, height: 1080 } },
  });
  await ctx.addInitScript(() => {
    const T = new Date("2026-10-26T10:00:00+05:30").getTime(),
      D = Date;
    globalThis.Date = class extends D {
      constructor(...a) {
        super(...(a.length ? a : [T]));
      }
      static now() {
        return T;
      }
    };
  });
  const p = await ctx.newPage();
  await p.setContent(WRAP(URL));
  await p.waitForTimeout(1500);
  const f = p.frames().find((x) => x !== p.mainFrame());
  const wait = (s) => p.waitForTimeout(s * 1000);
  const cap = async (t) => {
    await p.evaluate((t) => {
      const c = document.getElementById("cap");
      c.style.opacity = t ? 1 : 0;
      if (t) c.textContent = t;
    }, t);
  };
  const card = (on, t, s) =>
    p.evaluate(
      ([on, t, s]) => {
        const c = document.getElementById("card");
        if (t) document.getElementById("ct").textContent = t;
        if (s !== undefined) document.getElementById("cs").textContent = s;
        c.style.opacity = on ? 1 : 0;
        c.style.pointerEvents = on ? "auto" : "none";
      },
      [on, t, s],
    );
  // show the ring on an element, press it, and let it go
  const tap = async (sel, doIt = true) => {
    const el = f.locator(sel).first();
    await el.scrollIntoViewIfNeeded().catch(() => {});
    const bb = await el.boundingBox();
    if (!bb) return;
    await p.evaluate(
      ([x, y]) => {
        const r = document.getElementById("ring");
        r.style.left = x + "px";
        r.style.top = y + "px";
      },
      [bb.x + bb.width / 2, bb.y + bb.height / 2],
    );
    await wait(0.9);
    await p.evaluate(() => document.getElementById("ring").classList.add("p"));
    await wait(0.15);
    if (doIt) await el.click({ timeout: 4000 }).catch(() => {});
    await p.evaluate(() => document.getElementById("ring").classList.remove("p"));
    await wait(0.5);
  };
  const park = () => p.evaluate(() => (document.getElementById("ring").style.left = "-100px"));

  // 1. the title
  await wait(5);
  await card(false);
  await wait(1);
  // 2. set up the year (the first-run flow is shortened: log in, name, age, then the plan)
  await cap("DeepKids plans a homeschool year around your family. Set it up in a few minutes.");
  await f.waitForSelector("#lgPhone");
  await f.fill("#lgPhone", "81234 56789");
  await f.fill("#lgName", "Meera");
  await wait(2);
  await tap('[data-act="login"]');
  await wait(1);
  await cap("Tell us your child's name and age.");
  await f.fill("#obName", "Aarav");
  await tap('[data-age="8"]');
  await wait(3);
  await cap("Choose a track: your own board (NCERT, Cambridge, NIOS), or DeepKids' own topic-led track. Or mix both.");
  await wait(5);
  for (let i = 0; i < 8; i++) {
    await f.evaluate(() => {
      for (let i = 0; i < 12; i++) {
        const c = [...document.querySelectorAll('[data-oblvl$=":3"]')].find(
          (x) => x.getAttribute("aria-pressed") !== "true",
        );
        if (!c) break;
        c.click();
      }
    });
    const n = await f.$('[data-ob="next"],[data-ob="done"],[data-ob="finish"]');
    if (!n) break;
    if (i < 2) await wait(2);
    await n.click();
    await wait(0.6);
  }
  await f.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
  });
  await park();
  // 3. Today
  await wait(2);
  await cap(
    "Today is the day. The glowing item is what comes next. Tap it to start, and tap the tick when you finish.",
  );
  await wait(6);
  await cap(
    "Want something else? Type any topic here: volcanoes, fractions, Akbar. We write the lesson if we don't have it.",
  );
  await tap(".findbar input", false);
  await wait(6);
  await cap("Want maths before science? Hold the dots and drag the lesson up or down.");
  await tap(".daydrag .tr:has(.dh) .dh", false);
  await wait(5);
  // 4. Plan
  await cap("Plan shows the week, and what comes next in each subject.");
  await tap('#nav button[data-tab="week"]');
  await wait(6);
  await tap('[data-act="seg"][data-v="next"]');
  await wait(5);
  // 5. open a unit
  await cap("Every topic is a unit: one big idea, followed from your child's hands out to what nobody knows yet.");
  await f.evaluate(() => {
    tab = "library";
    render();
    fxOpen("sci.air.air-around-us.L3");
  });
  await park();
  await wait(2);
  await f.evaluate(() => document.querySelector(".fxpage").scrollTo(0, 200));
  await wait(5);
  await f.evaluate(() => {
    document.querySelector(".fxway")?.scrollIntoView({ block: "start" });
    document.querySelector(".fxpage").scrollBy(0, -150);
  });
  await cap(
    "You don't have to do everything. Required is the core: Learn, one experiment, one activity and the check.",
  );
  await wait(7);
  await cap(
    "Recommended is the deepest thinking: Roots, Think questions and terms. Optional is for interest and mood.",
  );
  await wait(7);
  await f.evaluate(() => {
    document.querySelector(".fxgroup")?.scrollIntoView({ block: "start" });
    document.querySelector(".fxpage").scrollBy(0, -150);
  });
  await cap("Every part carries its tag. Doing the whole unit gives more ways to meet the same ideas.");
  await wait(7);
  await f.evaluate(() => document.querySelector('[data-fx="close"]')?.click());
  await wait(1);
  // 6. Progress, Library, the ? menu
  await cap("Progress shows what your child has learned, and what comes back for a refresher.");
  await tap('#nav button[data-tab="journey"]');
  await wait(6);
  await cap("Library has every lesson and book. Tap ? any time for a walkthrough of the screen you are on.");
  await tap('#nav button[data-tab="library"]', true);
  await wait(3);
  await f.evaluate(() => {
    S.guide = { on: true };
  });
  await tap("#guideBtn");
  await wait(7);
  // 7. end card
  await cap("");
  await card(true, "Start your free week", "app.deepkids.in");
  await wait(6);
  await ctx.close();
  await b.close();
  const v = fs.readdirSync(OUT).find((x) => x.endsWith(".webm"));
  console.log("recorded", v);
})();
