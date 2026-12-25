// When the free week is over, a family can still save a copy of everything without paying, and that file comes back whole
// (photos too) in the app.   python3 web/build_web.py && node web/tests/test_copy.js
const { chromium } = require("playwright");
const http = require("http"),
  fs = require("fs"),
  path = require("path");
const PUB = path.join(__dirname, "..", "public"),
  FAKE = fs.readFileSync(path.join(__dirname, "fake_supabase.js"), "utf8");
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p === "/") p = "/index.html";
  const f = path.join(PUB, p);
  if (!f.startsWith(PUB) || !fs.existsSync(f)) {
    res.writeHead(404);
    return res.end("nf");
  }
  res.writeHead(200, {
    "content-type": p.endsWith(".js") ? "text/javascript" : "text/html",
  });
  fs.createReadStream(f).pipe(res);
});
const U = "11111111-2222-3333-4444-555555555555",
  DAY = 864e5,
  ME = `data/users/${U}/acct_g${U}`;
let bad = 0;
const check = (n, v) => {
  if (!v) bad++;
  console.log(`copy ${n}: ${v ? "ok" : "FAIL"}`);
};
(async () => {
  await new Promise((r) => server.listen(8790, r));
  const b = await chromium.launch();
  const open = async (seed, over) => {
    const ctx = await b.newContext({
        viewport: { width: 400, height: 860 },
        acceptDownloads: true,
      }),
      p = await ctx.newPage();
    await ctx.route(
      (u) => u.hostname !== "localhost",
      (r) =>
        r.request().url().endsWith("/plus")
          ? r.fulfill({
              status: 200,
              contentType: "application/json",
              headers: {
                "access-control-allow-origin": "*",
                "access-control-allow-headers": "*",
              },
              body: JSON.stringify({
                trial_ends: new Date(
                  Date.now() + (over ? -DAY : 5 * DAY),
                ).toISOString(),
                valid_until: null,
                credits: 0,
                prices: [{ months: 1, inr: 199 }],
                packs: [],
                payments: true,
              }),
            })
          : r.abort(),
    );
    await ctx.addInitScript(
      `if(!localStorage.getItem('fake-sb'))localStorage.setItem('fake-sb',${JSON.stringify(JSON.stringify(seed))});`,
    );
    await ctx.addInitScript(FAKE);
    p.on("dialog", (d) => d.accept());
    await p.goto("http://localhost:8790/");
    await p.waitForTimeout(2500);
    return p;
  };
  const family = {
    setup: true,
    child: "Mira",
    age: 8,
    subjects: ["sci"],
    updatedAt: 1000,
    log: [{ date: "2026-10-20", key: "x", kind: "lesson", title: "Seeds" }],
    work: [
      {
        id: U + "/a.jpg",
        type: "image/jpeg",
        title: "Leaf",
        date: "2026-10-20",
      },
    ],
  };
  const one = await open(
    {
      docs: { [ME]: { path: ME, owner: U, data: family } },
      shared: {},
      files: {
        [U + "/a.jpg"]: {
          type: "image/jpeg",
          size: 3,
          url: "data:image/jpeg;base64," + btoa("pic"),
        },
      },
    },
    true,
  );
  check(
    "the plans page stands in front",
    await one.evaluate(
      () =>
        /free week is over/.test(document.body.innerText) &&
        typeof S === "undefined",
    ),
  );
  const [dl] = await Promise.all([
      one.waitForEvent("download"),
      one.click("#dkCopy"),
    ]),
    text = fs.readFileSync(await dl.path(), "utf8");
  check(
    "a copy is saved without paying",
    JSON.parse(text).state.child === "Mira",
  );
  const two = await open({ docs: {}, shared: {}, files: {} }, false);
  await two.evaluate(
    (t) => dataImport(new File([t], "copy.json", { type: "application/json" })),
    text,
  );
  check(
    "and brought back whole",
    await two.evaluate(
      () =>
        S.child === "Mira" &&
        S.log.length === 1 &&
        S.work.length === 1 &&
        atob(
          JSON.parse(localStorage.getItem("fake-sb")).files[
            S.work[0].id
          ]?.url.split(",")[1] || "",
        ) === "pic",
    ),
  );
  await b.close();
  server.close();
  process.exit(bad ? 1 : 0);
})();
