// The website sends its content in parts (app/build/parts.py, app/src/js/02-parts.js). Checks the built website (web/public) as a
// family meets it: what is asked for first, that nothing is drawn or saved from a half lesson, and slow and missing internet.
//   node app/tests/parts.js
const { chromium } = require("playwright"),
  http = require("http"),
  fs = require("fs"),
  path = require("path");
const ROOT = path.join(__dirname, "../../web/public"),
  TYPES = {
    ".html": "text/html",
    ".js": "text/javascript",
    ".json": "application/json",
    ".css": "text/css",
    ".svg": "image/svg+xml",
  };
let asked = [],
  slow = {},
  gone = new Set(),
  bad = 0;
const srv = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split("?")[0]),
    name = path.basename(u, ".json").replace(/^data-/, ""),
    f = path.join(ROOT, u.endsWith("/") ? u + "index.html" : u);
  if (u.startsWith("/data")) asked.push(name);
  if (gone.has(name)) return q.socket.destroy();
  if (!fs.existsSync(f)) return r.writeHead(404).end();
  setTimeout(() => {
    r.writeHead(200, {
      "content-type": TYPES[path.extname(f)] || "application/octet-stream",
      "cache-control": "no-store",
    });
    fs.createReadStream(f).pipe(r);
  }, slow[name] || 0);
});
const ok = (name, yes, more = "") => {
  console.log((yes ? "ok   " : "FAIL ") + name + (yes ? "" : " " + more));
  if (!yes) bad++;
};
srv.listen(0, async () => {
  const URL = `http://localhost:${srv.address().port}/`,
    b = await chromium.launch();
  // a family that was set up here before, trying the app without signing in
  const open = async (set, wait = true) => {
    asked = [];
    const x = await b.newContext({ viewport: { width: 400, height: 860 }, serviceWorkers: "block" }),
      p = await x.newPage();
    p.errs = [];
    p.on("pageerror", (e) => p.errs.push(e.message));
    await x.route(
      (u) => u.hostname !== "localhost",
      (r) => r.abort(),
    );
    await x.addInitScript((set) => {
      if (localStorage.getItem("dk-guest")) return;
      localStorage.setItem("dk-guest", "1");
      localStorage.setItem("dk-guest-since", String(Date.now()));
      localStorage.setItem("dk-consent", "no");
      if (set) localStorage.setItem("dk-state-guest", JSON.stringify(set));
    }, set);
    await p.goto(URL);
    if (wait) await up(p);
    return p;
  };
  const up = (p) =>
      p.waitForFunction(
        () => typeof S !== "undefined" && S.setup && document.querySelector("#main h1,#main h2"),
        null,
        {
          timeout: 60000,
        },
      ),
    shut = async (p, name) => {
      ok(name + ": no errors", !p.errs.length, p.errs.join(" | "));
      await p.context().close();
    },
    main = (p) => p.evaluate(() => document.getElementById("main").innerText),
    family = (more) => ({
      setup: true,
      child: "Asha",
      age: 8,
      guide: { on: false },
      progress: {},
      log: [],
      updatedAt: Date.now(),
      since: "2026-01-01",
      ...more,
    }),
    book = family({
      board: "ncert",
      boards: ["ncert"],
      subjects: ["math", "sci"],
      levels: { math: 3, sci: 3 },
      progress: { "ncert|math|2|1": { status: "completed", sessions: 5 } },
    }),
    dk = family({ board: "combined", boards: ["combined"], subjects: ["sci"], levels: { sci: 3 } });

  // a family on a school board: its own classes come first, and what it draws is whole
  let p = await open(book);
  ok("own classes asked for", asked.includes("ncert-3") && asked.includes("ncert-2"), asked.join());
  ok("nothing else before Today", !asked.includes("journeys") && !asked.includes("ncert-5"), asked.join());
  ok("today's lessons are whole", await p.evaluate(() => lessonsOn(today).every((l) => !l.u.c?.p?.part)));
  ok("remembered for next time", (await p.evaluate(() => localStorage.getItem("dk-parts"))).includes("ncert-3"));
  // a chapter of another class, opened at once
  await p.evaluate(() =>
    openSheet({ mode: "chapter", k: DATA.items.find((i) => i.board === "ncert" && i.level === 5 && i.c?.p).k }),
  );
  await p.waitForFunction(() => !document.querySelector("#main .acctload,#sheetBody .acctload"));
  ok(
    "a chapter of another class opens whole",
    await p.evaluate(() => !unitBy(ui.sheet.k).c.p.part && unitBy(ui.sheet.k).c.p.days[0].steps.length > 0),
  );
  // everything else follows quietly
  await p.waitForFunction(() => ![...partsLeft].some((n) => /\d$/.test(n)), null, { timeout: 60000 });
  await p.waitForFunction(() => performance.getEntriesByType("resource").some((r) => /journeys/.test(r.name)), null, {
    timeout: 60000,
  });
  ok("every part asked for once", new Set(asked).size === asked.length && asked.length === 20, asked.join());
  await shut(p, "school board");

  // the DeepKids track reads its units from their own files: only the light list before Today
  p = await open(dk);
  ok("DeepKids track needs only the list", asked.join() === "data", asked.join());
  await p.evaluate(() => {
    tab = "stream";
    render();
  });
  await p.waitForFunction(() => document.querySelector(".strmtile svg"));
  ok("streams open with their pictures", await p.evaluate(() => strmItems().every((B) => B.steps[0].t)));
  await p.evaluate(() => {
    const J = DATA.journeys[0];
    openSheet({ mode: "lens", k: J.id, s: J.sessions[0].id });
  });
  await p.waitForFunction(() => document.querySelector(".jnyb"));
  ok("a journey opens whole", await p.evaluate(() => DATA.journeys[0].sessions[0].blocks.every((x) => x.type)));
  await shut(p, "DeepKids track");

  // a slow line: the family waits on one sentence, and what they have done is untouched meanwhile
  slow = { "ncert-3": 4000 };
  p = await open(book, false);
  await p.waitForFunction(() => document.querySelector("#main .acctload"));
  const kept = await p.evaluate(
    () => JSON.parse(localStorage.getItem("dk-state-guest")).progress["ncert|math|2|1"].sessions,
  );
  ok("waits, with the record as it was", kept === 5 && /Getting this ready/.test(await main(p)), await main(p));
  await up(p);
  ok(
    "then opens",
    await p.evaluate(
      () => S.progress["ncert|math|2|1"].sessions === 5 && lessonsOn(today).every((l) => !l.u.c?.p?.part),
    ),
  );
  await shut(p, "slow line");

  // no internet for the family's class: it says so, and opens by itself later
  slow = {};
  gone = new Set(["ncert-3"]);
  p = await open(book, false);
  await p.waitForFunction(() => /needs the internet/.test(document.getElementById("main")?.innerText));
  gone = new Set();
  await up(p);
  ok("opens by itself when the internet is back", true);
  await shut(p, "no internet");

  // a new family: set-up opens on the list alone, and finishing it brings the class
  p = await open(null, false);
  await p.waitForFunction(() => typeof ob !== "undefined" && ob);
  ok("set-up needs only the list", asked.join() === "data", asked.join());
  await p.evaluate((f) => {
    Object.assign(S, f);
    ob = null;
    commit();
  }, book);
  await up(p);
  ok("then its class", await p.evaluate(() => lessonsOn(today).every((l) => !l.u.c?.p?.part)));
  // and a change of class
  await p.evaluate(() => {
    S.levels.math = 4;
    commit();
  });
  await p.waitForFunction(() => !document.querySelector("#main .acctload"));
  ok("a new class is whole too", await p.evaluate(() => upNext("math").every((u) => !u.c?.p?.part)));
  await shut(p, "new family");

  await b.close();
  srv.close();
  process.exitCode = bad ? 1 : 0;
});
