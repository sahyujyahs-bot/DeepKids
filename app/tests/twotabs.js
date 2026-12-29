/* Two tabs of one browser, one family: what is done in each must be there afterwards in both, and in the account, whether the
   family has signed in or not. What one tab removed stays removed.   node twotabs.js <app url> */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
const PATH = "data/users/u1/acct_g1";
const FAMILY = {
  setup: true,
  board: "combined",
  child: "Liri",
  age: 8,
  subjects: ["sci"],
  levels: { sci: 3 },
  updatedAt: 1000,
  log: [],
  likes: { "unit|old": 1 },
  todos: [{ id: "t0", title: "Old to-do", date: "2026-12-01", who: "you" }],
};
let n = 0,
  bad = 0;
(async () => {
  const b = await chromium.launch(),
    db = {},
    wrote = {},
    copy = (x) => JSON.parse(JSON.stringify(x)),
    say = (ok, name, got) => {
      if (!ok) bad++;
      console.log(`twotabs ${name}: ${ok ? "ok" : "FAIL " + JSON.stringify(got)}`);
    };
  const browser = async (signedIn) => {
    const ctx = await b.newContext({ viewport: { width: 400, height: 860 } });
    await ctx.exposeFunction("dbGet", (path) => (path in db ? copy(db[path]) : null));
    await ctx.exposeFunction("dbSet", (path, v, { at = new Date(Date.now() + ++n).toISOString(), was } = {}) => {
      if (was !== undefined && was !== (wrote[path] || "")) return "conflict";
      db[path] = copy(v);
      wrote[path] = at;
    });
    await ctx.exposeFunction("dbStamp", (path) => wrote[path] || "");
    await ctx.addInitScript(
      ([signedIn, family]) => {
        const online = () => {
          if (window.__offline) throw new Error("offline");
        };
        const doc = (path) => ({
          async get() {
            online();
            const v = await window.dbGet(path);
            return { exists: !!v, data: () => v, at: await window.dbStamp(path) };
          },
          async set(v, opt) {
            online();
            if ((await window.dbSet(path, v, opt)) === "conflict") throw { code: "conflict" };
          },
          async stamp() {
            online();
            return window.dbStamp(path);
          },
          onSnapshot(cb) {
            window.__poll = async () =>
              cb({
                exists: true,
                data: (
                  (v) => () =>
                    v
                )(await window.dbGet(path)),
              });
            return () => {};
          },
        });
        if (!signedIn) {
          window.DK_PLATFORM = { guest: true, guestLeft: () => 7, guestDays: () => 7 };
          if (!localStorage.getItem("dk-state-guest")) localStorage.setItem("dk-state-guest", JSON.stringify(family));
          return;
        }
        window.claude = {
          use: async (n) =>
            n === "db" ? { doc, collection: () => ({ get: async () => ({ docs: [] }) }) } : { id: async () => "u1" },
        };
        localStorage.setItem("dk-acct", "g1");
      },
      [signedIn, FAMILY],
    );
    return async () => {
      const p = await ctx.newPage();
      p.on("pageerror", (e) => say(false, "page error", e.message.slice(0, 120)));
      await p.goto(URL);
      await p.waitForFunction((signedIn) => S.setup && (!signedIn || syncMode === "account"), signedIn);
      return p;
    };
  };
  const add = (p, me) =>
      p.evaluate((me) => {
        S.todos = [...S.todos, { id: "t-" + me, title: "From " + me, date: today, who: "you" }];
        S.likes["unit|" + me] = 1;
        logSession(plannedUnits("sci")[me.length % 5], "plan");
        commit();
      }, me),
    list = (F) => [F.todos.map((t) => t.id).sort(), Object.keys(F.likes).sort(), F.log.length].join(" / "),
    seen = (p) => p.evaluate(() => JSON.parse(JSON.stringify(S))).then(list);
  for (const signedIn of [false, true]) {
    db[PATH] = copy(FAMILY);
    db["data/users/u1/session"] = { acct: "g1", migrated: true, adopted: true };
    delete wrote[PATH];
    const tab = await browser(signedIn),
      who = signedIn ? "signed in" : "guest",
      one = await tab(),
      two = await tab();
    // turn by turn, with time to save in between
    await add(one, "a");
    await one.waitForTimeout(900);
    await add(two, "bb");
    await two.waitForTimeout(900);
    await add(one, "ccc");
    await one.evaluate(() => {
      S.todos = S.todos.filter((t) => t.id !== "t0");
      delete S.likes["unit|old"];
      commit();
    });
    await one.waitForTimeout(900);
    // and both within the same moment
    await Promise.all([add(one, "dddd"), add(two, "eeeee")]);
    await one.waitForTimeout(1500);
    const want = "t-a,t-bb,t-ccc,t-dddd,t-eeeee / unit|a,unit|bb,unit|ccc,unit|dddd,unit|eeeee / 5";
    for (const [name, p] of [
      ["first tab", one],
      ["second tab", two],
    ])
      say((await seen(p)) === want, `${who}, ${name} shows the work of both`, await seen(p));
    if (signedIn) say(list(db[PATH]) === want, "the account has the work of both", list(db[PATH]));
    await one.close();
    await two.close();
    const again = await tab();
    say((await seen(again)) === want, `${who}, all there when opened again`, await seen(again));
  }
  console.log(bad ? `twotabs: ${bad} FAILED` : "twotabs: all ok");
  await b.close();
  process.exit(bad ? 1 : 0);
})();
