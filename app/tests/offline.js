// The coming week's lessons on the device (app/src/js/18-week-keep.js, web/src/sw.js). Opens the built website (web/public) as a
// family would, lets it get the week ready, takes the internet away, and opens the app and a lesson again.
//   node app/tests/offline.js
const { chromium } = require("playwright"),
  http = require("http"),
  fs = require("fs"),
  path = require("path");
const ROOT = path.join(__dirname, "../../web/public"),
  TYPES = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".svg": "image/svg+xml" };
let asked = [],
  bad = 0;
const ok = (name, yes, more = "") => {
  console.log((yes ? "ok   " : "FAIL ") + name + (yes ? "" : " " + more));
  if (!yes) bad++;
};
const srv = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split("?")[0]),
    f = path.join(ROOT, u.endsWith("/") ? u + "index.html" : u);
  asked.push(u);
  if (!fs.existsSync(f)) return r.writeHead(404).end();
  r.writeHead(200, {
    "content-type": TYPES[path.extname(f)] || "application/octet-stream",
    "cache-control": "no-store",
  });
  fs.createReadStream(f).pipe(r);
});
const FAMILY = {
  setup: true,
  board: "combined",
  boards: [],
  child: "Lir",
  age: 8,
  subjects: ["sci"],
  levels: { sci: 3 },
  picked: { sci: 1 },
  guide: { on: false },
};
// someone signed in whose hour-long pass has run out, as it has whenever the app is opened the next morning
const PASS = {
  access_token: "old",
  refresh_token: "r",
  token_type: "bearer",
  expires_in: 3600,
  expires_at: 1,
  user: { id: "u1", aud: "authenticated", email: "test@example.com", user_metadata: {}, app_metadata: {} },
};
const openLesson = (p, id) =>
  p.evaluate(async (id) => {
    await fxOpen(id);
    const d = document.getElementById("fxDlg"),
      cover = d?.querySelector(".fxcover img");
    await new Promise((r) => setTimeout(r, 1200));
    return { open: !!d?.open, pic: !cover || cover.naturalWidth > 0 };
  }, id);
const isUp = (p, ms = 25000) =>
  p
    .waitForFunction(() => typeof S !== "undefined" && S.setup && document.querySelector("#main h1,#main h2"), null, {
      timeout: ms,
    })
    .then(
      () => true,
      () => false,
    );
const weekIn = (p) =>
  p
    .waitForFunction(() => typeof weekHave !== "undefined" && weekHave.of && weekHave.n === weekHave.of, null, {
      timeout: 40000,
    })
    .then(
      () => true,
      () => false,
    );
const start = async (b, signedIn) => {
  const x = await b.newContext({ viewport: { width: 400, height: 860 } });
  x.net = true;
  // nothing outside this machine is asked; the account answers like an empty one while there is internet
  await x.route(
    (u) => u.hostname !== "localhost",
    (r) => {
      const u = r.request().url();
      if (!x.net || !signedIn || !/supabase\.co/.test(u)) return r.abort();
      const json = (o) => r.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(o) });
      if (/\/token/.test(u))
        return json({ ...PASS, access_token: "new", expires_at: Math.round(Date.now() / 1000) + 3600 });
      if (/functions\/v1\/plus/.test(u)) return json({ trial_ends: "2099-01-01" });
      if (r.request().method() === "GET") return json([]);
      return json({});
    },
  );
  const p = await x.newPage();
  p.errs = [];
  p.on("pageerror", (e) => p.errs.push(e.message));
  await p.addInitScript(
    ([fam, pass, ref]) => {
      if (localStorage.getItem("dk-consent")) return;
      localStorage.setItem("dk-consent", "no");
      if (pass) {
        localStorage.setItem(`sb-${ref}-auth-token`, JSON.stringify(pass));
        localStorage.setItem("dk-acct", "gu1");
        localStorage.setItem("dk-state-gu1", JSON.stringify(fam));
        return;
      }
      localStorage.setItem("dk-guest", "1");
      localStorage.setItem("dk-guest-since", String(Date.now()));
      localStorage.setItem("dk-state-guest", JSON.stringify(fam));
    },
    [
      FAMILY,
      signedIn && PASS,
      /https:\/\/(\w+)\.supabase/.exec(fs.readFileSync(path.join(ROOT, "config.js"), "utf8"))[1],
    ],
  );
  await p.goto(URL0);
  return { x, p };
};
let URL0;
const goOffline = async (x, yes) => {
  x.net = !yes;
  await x.setOffline(yes);
};
async function guest(b) {
  const { x, p } = await start(b);
  ok("opens", await isUp(p));
  ok("the week gets ready by itself", await weekIn(p));
  const ids = await p.evaluate(() => [...unitsNow()]);
  await goOffline(x, true);
  await p.reload().catch(() => {});
  ok("opens without internet", await isUp(p));
  for (const id of ids) {
    const o = await openLesson(p, id).catch((e) => ({ err: e.message }));
    ok("without internet: " + id, o.open && o.pic, JSON.stringify(o));
  }
  const pics = await p
    .evaluate(async (id) => {
      const u = await fxLoad(id),
        L = [...new Set(JSON.stringify(u).match(/media\/(?:img|cards|models)\/[^"\\ )?]+/g))];
      const no = [];
      for (const s of L)
        if (
          !(await fetch(s).then(
            (r) => r.ok,
            () => false,
          ))
        )
          no.push(s);
      return { of: L.length, no: no.slice(0, 3), left: no.length };
    }, ids[0])
    .catch((e) => ({ left: e.message }));
  ok(`every picture of a lesson is there (${pics.of})`, pics.of && pics.left === 0, JSON.stringify(pics));
  // the plan changes in the middle of the week: another lesson comes next
  await goOffline(x, false);
  await p.reload();
  await isUp(p);
  const next = await p.evaluate(() => {
    const kept = weekUnits(), // one that is not on the device yet
      u = plannedUnits("sci").find((u) => u.c?.unit && !kept.includes(u.c.unit));
    ACT.qnext({ dataset: { s: "sci" } }, null, null, u.k);
    return u.c.unit;
  });
  asked = [];
  await p.waitForFunction((id) => unitsNow().has(id), next, { timeout: 5000 }).catch(() => {});
  await p.waitForTimeout(9500);
  ok("after a change, the new lesson is fetched", await weekIn(p));
  const packs = asked.filter((u) => u.endsWith(".bin"));
  const wk = await p.evaluate(() => weekUnits()); // the next project may have changed with it
  ok(
    "and nothing the week does not need",
    packs.some((u) => u.includes(next)) && packs.every((u) => wk.some((id) => u.includes(id))),
    packs.join(),
  );
  await goOffline(x, true);
  await p.reload().catch(() => {});
  await isUp(p);
  const o = await openLesson(p, next).catch((e) => ({ err: e.message }));
  ok("and it opens without internet", o.open && o.pic, JSON.stringify(o));
  ok("no errors", !p.errs.length, p.errs.join(" | "));
  await x.close();
}
async function member(b) {
  const { x, p } = await start(b, true);
  ok("signed in: opens", await isUp(p));
  await weekIn(p);
  for (const how of ["no internet", "a connection that goes nowhere"]) {
    x.net = false;
    await x.setOffline(how === "no internet");
    await p.evaluate((pass) => {
      const k = Object.keys(localStorage).find((k) => /^sb-.+-auth-token$/.test(k));
      if (k) localStorage.setItem(k, JSON.stringify(pass));
    }, PASS);
    const t = Date.now();
    await p.reload().catch(() => {});
    ok(
      `signed in, the next morning, ${how}: opens on the plan`,
      await isUp(p, 20000),
      (await p.title()) + " sign-in screen: " + !!(await p.$("#dkGoogle")),
    );
    console.log("     after " + ((Date.now() - t) / 1000).toFixed(1) + " s");
  }
  // back online: what was done meanwhile reaches the account without opening the app again
  await p.evaluate(() => {
    S.child = "Lir B";
    save();
  });
  const sent = p
    .waitForRequest((r) => r.method() === "POST" && /rest\/v1\/docs/.test(r.url()) && /Lir B/.test(r.postData()), {
      timeout: 45000,
    })
    .then(
      () => true,
      () => false,
    );
  await x.setOffline(true);
  x.net = true;
  await x.setOffline(false);
  ok("back online: what was done is saved to the account", await sent);
  ok("and what was done while the account was opening is kept", (await p.evaluate(() => S.child)) === "Lir B");
  ok("signed in: no errors", !p.errs.length, p.errs.join(" | "));
  await x.close();
}
srv.listen(0, async () => {
  URL0 = `http://localhost:${srv.address().port}/`;
  const b = await chromium.launch();
  await Promise.all([guest(b), member(b)]);
  await b.close();
  srv.close();
  process.exit(bad ? 1 : 0);
});
