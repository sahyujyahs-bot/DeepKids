// The gallery and the drawings in it: a drawing made in a worksheet reaches the account and comes back from there, the
// photos given to IAm and the worksheet check are kept, and every post opens, can be named and deleted.
// Usage: node gallery.js <app url> [screenshot folder]
const { chromium } = require("playwright");
const [url, SHOTS] = process.argv.slice(2);
let fails = 0;
const say = (ok, what, more) => {
  if (!ok) fails++;
  console.log(`${ok ? "✓" : "✗ FAIL"} ${what}${ok || more === undefined ? "" : " " + JSON.stringify(more)}`);
};
(async () => {
  const b = await chromium.launch(),
    p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })).newPage(),
    errs = [];
  p.on("pageerror", (e) => errs.push(e.message.slice(0, 160)));
  p.on("dialog", (d) => d.accept());
  // the account's files: what was uploaded is what /_blob gives back
  await p.route("**/_blob/**", async (r) => {
    const id = decodeURIComponent(new URL(r.request().url()).pathname.slice(7)),
      data = await p.evaluate((x) => window.FILES?.[x], id);
    if (!data) return r.fulfill({ status: 404 });
    return r.fulfill({ contentType: "image/jpeg", body: Buffer.from(data.split(",")[1], "base64") });
  });
  await p.goto(url);
  await p.waitForFunction(() => typeof DATA !== "undefined" && DATA?.units);
  await p.evaluate(() => {
    S = {
      ...fresh(),
      setup: true,
      child: "Liri",
      age: 8,
      start: "2026-06-01",
      subjects: ["sci", "math"],
      levels: { sci: 3, math: 3 },
      board: "ncert",
      boards: ["ncert"],
    };
    ob = null;
    ACC = "g1";
    S.guide = { on: false };
    window.FILES = {};
    let n = 0;
    window.useAccount = () => {
      store = { get: async () => ({ exists: false }), set: async () => "", stamp: async () => "" };
      ASSETS = {
        upload: async (f) => {
          const id = "me/" + ++n + ".jpg";
          FILES[id] = await blobUrl(f);
          return { id, contentType: "image/jpeg" };
        },
        delete: async (id) => void delete FILES[id],
      };
    };
    commit();
  });
  // a worksheet question to draw for
  const pad = await p.evaluate(() => {
    for (const i of DATA.items) {
      const u = unitBy(i.k);
      for (const w of u?.c?.p?.worksheets || [])
        for (const [si, s] of w.sections.entries())
          for (const [ii, it] of s[1].entries())
            if (it.t === "draw") return [`${u.k}#${w.id}`, `${si}-${ii}`, u.k, w.id, si];
    }
  });
  const back = async () => {
      await p.evaluate(() => goBack());
      await p.waitForFunction(() => !ui.sheet);
      await p.waitForTimeout(200);
    },
    open = () =>
      p.evaluate(([k, , uk, w, si]) => {
        ui.wsec[k] = si;
        openSheet({ mode: "ws", k: uk, w });
      }, pad),
    sent = async () => {
      await p.waitForTimeout(500);
      await p.waitForFunction(() => !padsHere().length && !padBusy, null, { timeout: 20000 });
      await p.waitForTimeout(300);
    },
    sel = `canvas[data-pad="${pad[0]}|${pad[1]}"]`,
    ink = () =>
      p.$eval(sel, (c) => {
        const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data;
        let n = 0;
        for (let i = 3; i < d.length; i += 4) if (d[i] && d[i - 3] + d[i - 2] + d[i - 1] < 500) n++;
        return n;
      }),
    draw = async (dy) => {
      await p.locator(sel).scrollIntoViewIfNeeded();
      const r = await p.locator(sel).boundingBox();
      await p.mouse.move(r.x + 40, r.y + 30 + dy);
      await p.mouse.down();
      await p.mouse.move(r.x + 200, r.y + 70 + dy, { steps: 8 });
      await p.mouse.up();
    },
    state = () =>
      p.evaluate(
        (pd) => ({
          here: padsHere().length,
          work: (S.work || []).filter((w) => w.pad === pd),
          files: Object.keys(FILES),
        }),
        pad[0] + "|" + pad[1],
      );

  // without an account a drawing stays on the phone, and is in the gallery all the same
  await open();
  await p.waitForTimeout(400);
  await draw(0);
  await p.waitForTimeout(3600);
  let s = await p.evaluate(() => [padsHere().length, (S.work || []).length, galleryItems().length]);
  say(s.join() === "1,0,1", "a guest's drawing stays on the phone and shows in the gallery", s);

  // with one, it goes to the account
  await p.evaluate(() => {
    useAccount();
    padsLater();
  });
  await sent();
  s = await state();
  say(
    !s.here && s.work.length === 1 && s.work[0].k === pad[2] && s.work[0].kind === "drawing" && s.files.length === 1,
    "a drawing kept on the phone moves into the account, with its chapter",
    s,
  );
  const first = s.files[0];
  await back();
  await open();
  await p.waitForTimeout(600);
  const one = await ink();
  say(one > 100, "it comes back from the account into its box", one);
  await draw(40);
  await sent();
  s = await state();
  say(
    (await ink()) > one && s.work.length === 1 && s.files.length === 1 && s.files[0] !== first,
    "drawing more replaces it: one drawing, one file",
    s,
  );
  // drawn on again while the last one is being sent
  await p.evaluate(() => {
    const up = ASSETS.upload;
    ASSETS.upload = async (f) => (await new Promise((r) => setTimeout(r, 1500)), up(f));
    window.fastUp = () => (ASSETS.upload = up);
  });
  await draw(60);
  await p.waitForTimeout(3500);
  await draw(80);
  await sent();
  s = await state();
  say(!s.here && s.work.length === 1 && s.files.length === 1, "strokes made while it is being sent are not lost", s);
  await p.evaluate(() => fastUp());
  // a drawing that can't be loaded can't be drawn over
  await p.evaluate((pd) => (padWork(pd).id = "me/none.jpg"), pad[0] + "|" + pad[1]);
  await back();
  await open();
  await p.waitForTimeout(400);
  await draw(0);
  say((await state()).here === 0, "a drawing that hasn't loaded is never written over");
  await p.click(`[data-act="clearpad"][data-pad="${pad[0]}|${pad[1]}"]`);
  s = await state();
  say(!s.work.length, "Clear removes it from the account too", s);

  // photos given to the worksheet check and to IAm
  await p.evaluate(
    async ([k]) => {
      FILES = {};
      SAMPLE = { json: async () => ({ results: [{ n: 1, verdict: "right", note: "Lovely" }], summary: "Knows it." }) };
      const c = document.createElement("canvas");
      c.width = c.height = 40;
      const f = await new Promise((r) => c.toBlob(r, "image/jpeg"));
      await aiCheckPhoto(k, [f]);
      await new Promise((r) => setTimeout(r, 100));
      ui.aiws = null;
      renderSheet();
    },
    [pad[0]],
  );
  s = await p.evaluate((k) => [S.work.length, S.work[0]?.kind, S.checks[k]?.res.summary], pad[0]);
  say(s.join() === "1,worksheet,Knows it.", "a checked worksheet's photo and the check are kept", s);
  say(
    await p.evaluate(() => document.body.innerText.includes("Knows it.")),
    "the check is there when it is opened again",
  );
  say(
    await p.evaluate(async (k) => {
      const L = folderData().find((c) => c.ws.some((w) => w.k === k));
      return !L || folderBody([L], true).includes("Knows it.");
    }, pad[0]),
    "and in the work folder",
  );

  // the page
  await back();
  await p.evaluate(() => {
    const c = document.createElement("canvas");
    c.width = c.height = 300;
    const x = c.getContext("2d");
    S.work = Array.from({ length: 8 }, (_, i) => {
      x.fillStyle = `hsl(${i * 47} 60% 62%)`;
      x.fillRect(0, 0, 300, 300);
      x.fillStyle = "#fff";
      x.beginPath();
      x.arc(150, 150, 30 + i * 12, 0, 7);
      x.fill();
      const id = "me/g" + i + ".jpg";
      FILES[id] = c.toDataURL("image/jpeg");
      return {
        id,
        type: "image/jpeg",
        date: addDays(today, -i),
        at: i,
        k: "",
        title: "Work " + i,
        kind: i % 3 ? "" : "drawing",
      };
    });
    commit();
    ACT.uploads();
  });
  await p.waitForTimeout(500);
  if (SHOTS) await p.screenshot({ path: SHOTS + "/gallery.png" });
  s = await p.evaluate(() => [
    document.querySelectorAll("#main .uptile img").length,
    document.querySelector(".galfigs").innerText.replace(/\s+/g, " "),
    /Private/.test(document.querySelector(".galtop").innerText),
  ]);
  say(
    s[0] === 8 && s[1] === "8 posts 3 drawings 5 photos" && s[2],
    "the gallery shows every piece, counted, private",
    s,
  );
  await p.click('[data-act="galtab"][data-v="drawing"]');
  say((await p.$$("#main .uptile")).length === 3, "Drawings shows only the drawings");
  await p.click('[data-act="galtab"][data-v="all"]');
  await p.click('.uptile[data-id="me/g1.jpg"]');
  await p.waitForTimeout(300);
  if (SHOTS) await p.screenshot({ path: SHOTS + "/post.png" });
  await p.fill("#postCap", "The moon, by Liri");
  await p.press("#postCap", "Tab");
  await p.click("text=Older ›");
  await p.waitForTimeout(200);
  s = await p.evaluate(() => [ui.sheet.id, S.work[1].title]);
  say(s.join() === "me/g2.jpg,The moon, by Liri", "a post can be named, and leads to the next one", s);
  await p.click('[data-act="postdel"]');
  await p.waitForTimeout(300);
  s = await p.evaluate(() => [S.work.length, !!FILES["me/g2.jpg"], ui.sheet?.mode]);
  say(s.join() === "7,false,uploads", "Delete removes the post and its file, and returns to the gallery", s);
  // the saved copy carries its pictures
  s = await p.evaluate(async () => (await docWithPics('<img src="/_blob/me/g1.jpg">')).slice(0, 23));
  say(s === '<img src="data:image/jp', "a saved copy carries its pictures inside it", s);
  say(!errs.length, "no errors on the way", errs);
  console.log(fails ? `${fails} failed` : "the gallery works");
  await b.close();
  process.exit(fails ? 1 : 0);
})();
