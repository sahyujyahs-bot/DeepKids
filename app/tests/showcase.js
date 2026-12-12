// Showcase: a parent picks photos, gets a private link, and can stop sharing it; the link's page shows the photos.
// The server is stood in for here: the app's "showcase" service and the page's request are both answered by the test.
//   node app/tests/showcase.js http://127.0.0.1:8765/app.html [folder for screenshots]
const { chromium } = require("playwright");
const path = require("path");
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html",
  SHOTS = process.argv[3];
const PIC =
  "data:image/svg+xml," +
  encodeURIComponent(
    '<svg xmlns="http://www.w3.org/2000/svg" width="300" height="220"><rect width="300" height="220" fill="#f3c44f"/><circle cx="150" cy="110" r="60" fill="#d83a2d"/></svg>',
  );
(async () => {
  const b = await chromium.launch(),
    c = await b.newContext({ viewport: { width: 400, height: 860 } }),
    p = await c.newPage(),
    errs = [];
  let bad = 0;
  const check = (what, ok) => {
    if (!ok) bad++;
    console.log((ok ? "ok   " : "FAIL ") + what);
  };
  p.on("pageerror", (e) => errs.push(e.message));
  await p.route("**/_blob/**", (r) =>
    r.fulfill({ contentType: "image/svg+xml", body: decodeURIComponent(PIC.split(",")[1]) }),
  );
  await p.goto(URL);
  await p.waitForTimeout(300);
  await p.fill("#lgPhone", "81234 56789");
  await p.fill("#lgName", "S");
  await p.click('[data-act="login"]');
  await p.waitForTimeout(300);
  await p.fill("#obName", "Liri");
  await p.click('[data-age="8"]');
  await p.click('[data-b="combined"]:visible');
  for (let i = 0; i < 8; i++) {
    const n = await p.$('[data-ob="next"]');
    if (!n) break;
    await n.click();
    await p.waitForTimeout(150);
  }
  await p.evaluate(() => {
    S.guide = { on: false };
    ui.guide = null;
    document.getElementById("guide")?.remove();
    S.work = ["a", "b", "c"].map((n, i) => ({
      id: "me/" + n + ".jpg",
      type: "image/jpeg",
      title: "Shadows " + (i + 1),
      date: today,
      k: "x",
    }));
    window.MADE = [];
    SHOWCASE = {
      create: async (o) => (window.MADE.push(o), { token: "tok" + "x".repeat(21) }),
      remove: async (t) => window.MADE.push({ removed: t }),
    };
    openSheet({ mode: "uploads" });
  });
  await p.waitForTimeout(200);
  check("Photos and files offers Showcase once there is a photo", !!(await p.$('#sheetBody [data-act="showopen"]')));
  await p.click('#sheetBody [data-act="showopen"]');
  await p.waitForTimeout(200);
  check(
    "the showcase lists the three photos, and the button waits for a choice",
    (await p.$$(".showtile")).length === 3 && (await p.$eval('[data-act="showmake"]', (x) => x.disabled)),
  );
  await p.click('.showtile[data-id="me/a.jpg"]');
  await p.click('.showtile[data-id="me/c.jpg"]');
  await p.waitForTimeout(100);
  if (SHOTS) await p.screenshot({ path: SHOTS + "/showcase-pick.png" });
  await p.fill("#showTitle", "Liri's shadow week");
  await p.click('[data-act="showmake"]');
  await p.waitForTimeout(300);
  const made = await p.evaluate(() => ({ sent: window.MADE[0], kept: S.shows }));
  check(
    "Create the link sends the title and the two chosen photos, and keeps the link",
    made.sent?.title === "Liri's shadow week" &&
      made.sent.items
        .map((i) => i.id)
        .sort()
        .join() === "me/a.jpg,me/c.jpg" &&
      made.kept.length === 1 &&
      made.kept[0].n === 2,
  );
  check(
    "the new showcase is listed with Copy link and Stop sharing",
    !!(await p.$('#sheetBody [data-act="showcopy"]')) && !!(await p.$('#sheetBody [data-act="showstop"]')),
  );
  if (SHOTS) await p.screenshot({ path: SHOTS + "/showcase-made.png" });
  await p.click('#sheetBody [data-act="showstop"]');
  await p.waitForTimeout(300);
  check(
    "Stop sharing removes the link",
    await p.evaluate(() => S.shows.length === 0 && window.MADE[1].removed.startsWith("tok")),
  );
  check("no errors in the app" + (errs.length ? ": " + errs.join(" | ") : ""), !errs.length);
  // the page the link opens
  const q = await c.newPage(),
    file = "file://" + path.resolve(__dirname, "../../web/src/show.html");
  await q.route("**/config.js", (r) =>
    r.fulfill({
      contentType: "text/javascript",
      body: 'window.DK_CONFIG={supabaseUrl:"https://server.test",supabaseAnonKey:"k"}',
    }),
  );
  await q.route("https://server.test/**", (r) =>
    JSON.parse(r.request().postData()).token === "good".repeat(6)
      ? r.fulfill({
          contentType: "application/json",
          body: JSON.stringify({
            title: "Liri's shadow week",
            child: "Liri",
            items: [
              { url: PIC, cap: "Shadows 1" },
              { url: PIC, cap: "" },
            ],
          }),
        })
      : r.fulfill({ status: 404, contentType: "application/json", body: '{"error":"not_found"}' }),
  );
  await q.route("**/learn/learn.css", (r) => r.fulfill({ path: path.resolve(__dirname, "../../web/src/learn.css") }));
  await q.goto(file + "#" + "good".repeat(6));
  await q.waitForTimeout(500);
  check(
    "the link's page shows the title and both photos",
    (await q.textContent("#title")) === "Liri's shadow week" && (await q.$$("#grid img")).length === 2,
  );
  if (SHOTS) await q.screenshot({ path: SHOTS + "/showcase-page.png" });
  await q.goto("about:blank");
  await q.goto(file + "#" + "wrong".repeat(5));
  await q.waitForTimeout(500);
  check(
    "a wrong or stopped link says the showcase is not here",
    /not here/.test(await q.textContent("#title")) && !(await q.$$("#grid img")).length,
  );
  console.log(bad ? "showcase: " + bad + " FAILED" : "showcase: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
