/* Two devices, one family: whatever each one did must be there afterwards on both, and what one of them removed must stay removed.
   The two devices are two browser contexts that share one pretend account kept in this script. */
const URL = process.argv[2] || "http://127.0.0.1:8765/app.html";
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
  events: [
    { id: "c0", title: "Old class", kind: "class", who: "kid", rep: "once", date: "2030-01-01", start: "16:00" },
  ],
};
let n = 0;
(async () => {
  const b = await chromium.launch(),
    db = { [PATH]: FAMILY, "data/users/u1/session": { acct: "g1", migrated: true, adopted: true } },
    wrote = {},
    copy = (x) => JSON.parse(JSON.stringify(x)),
    say = (ok, name, got) => console.log(`twodevices ${name}: ${ok ? "ok" : "FAIL " + JSON.stringify(got)}`);
  const device = async () => {
    const ctx = await b.newContext({ viewport: { width: 400, height: 860 } });
    await ctx.exposeFunction("dbGet", (path) => (path in db ? copy(db[path]) : null));
    await ctx.exposeFunction("dbSet", (path, v, { at = new Date(Date.now() + ++n).toISOString(), was } = {}) => {
      if (was !== undefined && was !== (wrote[path] || "")) return "conflict";
      db[path] = copy(v);
      wrote[path] = at;
    });
    await ctx.exposeFunction("dbStamp", (path) => wrote[path] || "");
    await ctx.addInitScript(() => {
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
      window.claude = {
        use: async (n) =>
          n === "db" ? { doc, collection: () => ({ get: async () => ({ docs: [] }) }) } : { id: async () => "u1" },
      };
      localStorage.setItem("dk-acct", "g1");
    });
    const p = await ctx.newPage();
    p.on("pageerror", (e) => console.log("twodevices page error: FAIL", e.message.slice(0, 120)));
    await p.goto(URL);
    await p.waitForFunction(() => syncMode === "account" && S.setup);
    return p;
  };
  const phone = await device(),
    laptop = await device();
  const work = (p, me) =>
    p.evaluate((me) => {
      fxSt().done["u-" + me] = { "man:a1": 1 };
      fxSt().time.both = { a1: (fxSt().time.both?.a1 || 0) + 60 };
      S.qa = { ...(S.qa || {}), ["q-" + me]: { k: "x", q: "x", r: 1, d: today, rf: 1, rd: today } };
      S.likes["unit|" + me] = 1;
      S.todos = [...S.todos, { id: "t-" + me, title: "From " + me, date: today, who: "you" }];
      S.events = [...S.events, { ...S.events[0], id: "c-" + me, title: "Class " + me }];
      S.jny = { ...(S.jny || {}), ["j-" + me]: { done: { s1: today }, rec: {}, pick: {}, note: {} } };
      S.said = [...(S.said || []), { id: "s-" + me, at: Date.now(), text: me }];
      commit();
    }, me);
  const read = (p) =>
    p.evaluate(() => ({
      done: Object.keys(fxSt().done).sort().join(),
      qa: Object.keys(S.qa || {})
        .sort()
        .join(),
      likes: Object.keys(S.likes).sort().join(),
      todos: S.todos
        .map((t) => t.id)
        .sort()
        .join(),
      events: S.events
        .map((t) => t.id)
        .sort()
        .join(),
      jny: Object.keys(S.jny || {})
        .filter((k) => k.startsWith("j-"))
        .sort()
        .join(),
      said: (S.said || []).length,
      time: fxSt().time.both?.a1,
    }));
  // the laptop has no internet while both are used, and the phone removes three old things
  await laptop.evaluate(() => (window.__offline = true));
  await phone.evaluate(() => {
    delete S.likes["unit|old"];
    S.todos = S.todos.filter((t) => t.id !== "t0");
    S.events = S.events.filter((t) => t.id !== "c0");
  });
  await Promise.all([work(phone, "phone"), work(laptop, "laptop")]);
  await phone.waitForTimeout(900);
  await laptop.evaluate(() => {
    window.__offline = false;
    return saveNow();
  });
  await phone.evaluate(() => window.__poll());
  await phone.waitForTimeout(900);
  const want = {
    done: "u-laptop,u-phone",
    qa: "q-laptop,q-phone",
    likes: "unit|laptop,unit|phone",
    todos: "t-laptop,t-phone",
    events: "c-laptop,c-phone",
    jny: "j-laptop,j-phone",
    said: 2,
    time: 120,
  };
  for (const [name, p] of [
    ["laptop", laptop],
    ["phone", phone],
  ]) {
    const got = await read(p);
    say(JSON.stringify(got) === JSON.stringify(want), `${name} has both sides' work`, got);
  }
  // an idle laptop that goes to the background must not put its old copy over the phone's new work
  await phone.evaluate(() => {
    S.likes["unit|later"] = 1;
    commit();
    return saveNow();
  });
  await laptop.evaluate(() => writeNow());
  say(!!db[PATH].likes["unit|later"], "idle device keeps the other's work", db[PATH].likes);
  // closed without internet, opened again with it: the work made meanwhile is still there and reaches the account
  await laptop.evaluate(() => {
    window.__offline = true;
    S.likes["unit|train"] = 1;
    commit();
  });
  await phone.evaluate(() => {
    S.likes["unit|home"] = 1;
    commit();
    return saveNow();
  });
  await laptop.reload();
  await laptop.waitForFunction(() => syncMode === "account" && S.setup);
  await laptop.waitForTimeout(300);
  const L = db[PATH].likes;
  say(L["unit|train"] && L["unit|home"], "reopened after no internet", L);
  // opened only to look, closed, and opened again: what the other device did meanwhile is not taken for something removed here
  await laptop.goto(new global.URL("closed", URL).href);
  await phone.evaluate(() => {
    S.likes["unit|away"] = 1;
    commit();
    return saveNow();
  });
  for (let i = 0; i < 2; i++) {
    await laptop.goto(URL);
    await laptop.waitForFunction(() => syncMode === "account" && S.setup);
    await laptop.waitForTimeout(300);
    say(!!db[PATH].likes["unit|away"], `opened to look, time ${i + 1}, keeps the other's work`, db[PATH].likes);
    if (!i) await laptop.goto(new global.URL("closed", URL).href);
  }
  // a family wiped on one device is not brought back by the other
  await phone.evaluate(() => deleteProfile());
  await laptop.evaluate(() => saveNow());
  say(db[PATH].setup === false, "a deleted profile stays deleted", db[PATH].setup);
  // a phone with no room left says so
  const told = await laptop.evaluate(() => {
    const real = Storage.prototype.setItem;
    Storage.prototype.setItem = () => {
      throw new Error("full");
    };
    store = null;
    save();
    Storage.prototype.setItem = real;
    return document.querySelector(".toast")?.innerText || "";
  });
  say(/room|space/i.test(told), "a full phone is told", told);
  await b.close();
})();
