/* "Save a copy" holds everything and can be brought back; "Bring in a copy" first saves what is there; "Delete this profile"
   deletes from the account too, and without internet deletes nothing and says so.   node keepcopy.js [url] */
const URL = process.argv[2] || "http://127.0.0.1:8777/app.html";
const { chromium } = require("playwright");
const PATH = "data/users/u1/acct_g1";
const day = new Date().toISOString().slice(0, 10);
const FAMILY = {
  setup: true,
  board: "combined",
  child: "Liri",
  age: 8,
  subjects: ["sci"],
  levels: { sci: 3 },
  interests: [{ id: "i1", t: "Space", date: day, links: [], queued: [] }],
  updatedAt: 2000,
  todos: [{ id: "t1", title: "Buy seeds", who: "you", date: day, done: false }],
  events: [
    { id: "c1", title: "Dance", kind: "class", who: "kid", rep: "once", date: day, start: "16:00", end: "17:00" },
  ],
  likes: { "unit|a": 1 },
  log: [{ date: day, key: "k1", kind: "les" }],
  progress: { k1: "completed" },
  qa: { q1: { r: 1, d: day } },
  goals: {
    habit: { id: "h1", title: "Read", mins: "20", often: "all", when: "bed", set: day, days: [], until: "2099-01-01" },
  },
  notes: [{ id: "n1", text: "Asked why the moon follows us", date: day }],
};
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  const say = (ok, what, more) => {
    console.log(`keepcopy ${what}: ${ok ? "ok" : "FAIL " + JSON.stringify(more)}`);
    if (!ok) bad++;
  };
  const open = async (family) => {
    const ctx = await b.newContext({ viewport: { width: 400, height: 860 }, acceptDownloads: true });
    const db = { [PATH]: family, "data/users/u1/session": { acct: "g1", migrated: true, adopted: true } };
    await ctx.exposeFunction("dbGet", (k) => db[k] || null);
    await ctx.exposeFunction("dbSet", (k, v) => void (db[k] = v));
    await ctx.addInitScript(() => {
      localStorage.setItem("dk-acct", "g1");
      const online = () => {
        if (window.__off) throw new Error("offline");
      };
      const doc = (k) => ({
        async get() {
          online();
          const v = await window.dbGet(k);
          return { exists: !!v, data: () => v };
        },
        async set(v) {
          online();
          return window.dbSet(k, v);
        },
        onSnapshot: () => () => {},
      });
      window.claude = {
        use: async (n) =>
          n === "db"
            ? { doc, collection: () => ({ doc: (id) => doc("shared/" + id), get: async () => ({ docs: [] }) }) }
            : { id: async () => "u1" },
      };
    });
    const pg = await ctx.newPage();
    pg.on("pageerror", (e) => say(false, "page error", e.stack.slice(0, 300)));
    await pg.goto(URL);
    await pg.waitForFunction(() => typeof S !== "undefined" && S.setup && syncMode === "account", null, {
      timeout: 20000,
    });
    return { pg, db };
  };
  const stateIn = (pg, file) =>
    pg.evaluate(
      async (bytes) =>
        JSON.parse(new TextDecoder().decode(readZip(new Uint8Array(bytes).buffer)["deepkids-data.json"])).state,
      [...require("fs").readFileSync(file)],
    );
  const KEYS = Object.keys(FAMILY).filter((k) => k !== "updatedAt");
  const pick = (s) => JSON.stringify(KEYS.map((k) => s[k]));

  const one = await open(FAMILY);
  const before = await one.pg.evaluate(() => JSON.parse(JSON.stringify(S)));
  const [dl] = await Promise.all([one.pg.waitForEvent("download"), one.pg.evaluate(() => ACT.dexport())]);
  const copy = "/tmp/keepcopy-" + process.pid + ".zip";
  await dl.saveAs(copy);
  const inFile = await stateIn(one.pg, copy);
  const missing = Object.keys(before).filter((k) => JSON.stringify(before[k]) !== JSON.stringify(inFile[k]));
  say(!missing.length, "the copy holds everything", missing);

  const two = await open({
    ...FAMILY,
    child: "Someone",
    todos: [{ id: "t9", title: "Old", who: "you", date: day, done: false }],
    likes: {},
    notes: [],
  });
  two.pg.on("dialog", (d) => d.accept());
  const [old] = await Promise.all([
    two.pg.waitForEvent("download", { timeout: 8000 }).catch(() => null),
    two.pg.evaluate(
      async (bytes) => {
        await dataImport(new File([new Uint8Array(bytes)], "copy.zip", { type: "application/zip" }));
        await saveNow();
      },
      [...require("fs").readFileSync(copy)],
    ),
  ]);
  say(
    old && (await stateIn(two.pg, await old.path())).child === "Someone",
    "what was there is saved as a file first",
    !!old,
  );
  say(pick(two.db[PATH]) === pick(before), "the copy comes back whole", [pick(two.db[PATH]), pick(before)]);

  const tapDelete = async () => {
    await two.pg.evaluate(() => ACT.delprofileyes());
    await two.pg.waitForTimeout(700);
  };
  await two.pg.evaluate(() => (window.__off = 1));
  await tapDelete();
  const off = await two.pg.evaluate(() => [S.child, S.setup, ACC, document.querySelector(".toast")?.innerText || ""]);
  say(
    off[0] === "Liri" && off[1] && off[2] && /nothing was deleted/.test(off[3]),
    "no internet: nothing is deleted, and it says so",
    off,
  );
  say(two.db[PATH].setup, "no internet: the account still has the family");
  await two.pg.evaluate(() => (window.__off = 0));
  await tapDelete();
  const left = Object.values(two.db[PATH]).some((v) => /Liri|Buy seeds|Dance|moon/.test(JSON.stringify(v)));
  say(!two.db[PATH].setup && !left, "with internet the account holds nothing of the family", two.db[PATH]);
  const here = await two.pg.evaluate(() =>
    Object.entries(localStorage)
      .filter(([, v]) => /Liri|Buy seeds/.test(v))
      .map(([k]) => k),
  );
  say(!here.length, "nor does the device", here);
  await b.close();
  process.exit(bad ? 1 : 0);
})();
