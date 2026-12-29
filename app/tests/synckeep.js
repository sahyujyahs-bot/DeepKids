/* Nothing a family does is lost, whatever the connection does. Runs the app's own saving and joining code (05-storage.js,
   05-join.js) for up to three pretend devices on one account, in pretend time: each story is a random run of work, removals,
   closing and opening, no internet, slow internet, answers that never come back, (every fifth story) a phone with no room
   left for the family, which then lives in the account only, and (every other one) two tabs of the app open on the laptop. At the end every device and the account
   must hold all of it, each minute counted once, and what was removed must stay removed.
   node synckeep.js [stories]      a story that fails prints its number and what happened; node synckeep.js 1 <number> runs it alone */
const fs = require("fs"),
  path = require("path"),
  vm = require("vm");
const read = (f) => fs.readFileSync(path.join(__dirname, "../src/js", f), "utf8"),
  storage = read("05-storage.js"),
  need = (re, from = storage) => (from.match(re) || [])[0] || fail("the app's code no longer has " + re),
  fail = (m) => {
    throw new Error(m);
  };
const CODE = [
  read("05-join.js"),
  ...`copySet agreedOn openAccount keepHere takeIn writeNow save hereKeep hereRead hereWrite otherTab tabSaved`
    .split(" ")
    .map((n) => need(new RegExp(`^(async )?function ${n}\\([^]*?^}`, "m"))),
  ...["atOf", "LSK_SENT", "deviceId", "sentList", "sentKeep", "noRoom", "hereAt"].map((n) =>
    need(new RegExp(`^const ${n} = [^;]*;`, "m")),
  ),
  need(/^const copyGet = [^]*?^};/m),
  need(/^const tabTurn = [^]*?^  }\);/m),
  need(/^const TABID = [^]*?tabWrote = 0;/m),
  need(/^const familyFrom = [^]*?^}\);/m, read("03-state.js")),
].join("\n");
const copy = (v) => JSON.parse(JSON.stringify(v)),
  START = 1e12,
  NETS = ["ok", "off", "slow", "lost"],
  WORK = `S.todos = [...S.todos, { id: ID, title: ID }]; S.fx.done[ID] = { a: 1 }; S.qa = { ...S.qa, [ID]: { r: 1 } };
    S.fx.time.t = { a: (S.fx.time.t?.a || 0) + 60 }; S.log = [{ date: "2026-12-28", key: ID, kind: "plan" }, ...S.log];
    S.updatedAt = Date.now(); save();`,
  REMOVE = `S.todos.some((t) => t.id === ID) && ((S.todos = S.todos.filter((t) => t.id !== ID)), (S.updatedAt = Date.now()), save(), true)`;

async function story(seed) {
  let x = seed * 7919 + 13,
    now = START,
    queue = [],
    ids = 0;
  const r = () => ((x = (x * 48271) % 2147483647) & 0xffffff) / 0x1000000,
    pick = (a) => a[Math.floor(r() * a.length)],
    later = (ms, f) => (queue.push({ t: now + ms, id: ++ids, f }), ids),
    sleep = (ms) => new Promise((f) => later(ms, f)),
    settle = async () => {
      for (let i = 0; i < 60; i++) await null;
    },
    until = async (t) => {
      for (;;) {
        await settle();
        queue.sort((a, b) => a.t - b.t || a.id - b.id);
        if (!queue.length || queue[0].t > t) break;
        const e = queue.shift();
        now = Math.max(now, e.t);
        e.f();
      }
      now = t;
    },
    empty = () => ({ updatedAt: 0, todos: [], log: [], fx: { done: {}, time: {} }, qa: {} }),
    account = { data: { ...empty(), setup: true, updatedAt: 1 }, at: "2001-01-01T00:00:00.000Z" },
    trail = [];
  const device = (name, first) => {
    // two tabs share what is kept on the laptop, and each is told when the other writes it
    const ls = first?.ls || {},
      D = { ls, name, net: "ok", life: 0, full: false };
    D.open = () => {
      const life = ++D.life,
        closed = () => life !== D.life;
      D.freed?.();
      // one trip to the account: it can fail before it arrives, or arrive and its answer get lost
      const trip = async (act) => {
        const slow = D.net === "slow",
          lost = D.net === "lost";
        if (D.net === "off") throw new Error("offline");
        await sleep(slow ? 300 + r() * 4000 : 60 + r() * 80);
        if (D.net === "off") throw new Error("offline");
        const v = act();
        if (lost && r() < 0.5) {
          await sleep(3000);
          throw new Error("the answer was lost");
        }
        await sleep(slow ? 300 + r() * 2000 : 60);
        if (D.net === "off") throw new Error("offline");
        return closed() ? new Promise(() => {}) : v;
      };
      const family = {
        get: () =>
          trip(() => {
            const { data, at } = copy(account);
            return { exists: true, data: () => copy(data), at };
          }),
        stamp: () => trip(() => account.at),
        set: (v, { at, was }) => {
          const data = copy(v);
          return trip(() => {
            if (was !== account.at) throw Object.assign(new Error("conflict"), { code: "conflict" });
            Object.assign(account, { data, at });
          });
        },
        onSnapshot(tell) {
          let last = "";
          const look = async () => {
            if (closed()) return;
            try {
              const s = await family.get();
              if (s.at !== last) tell(s);
              last = s.at;
            } catch {}
            D.run.setTimeout(look, 60000);
          };
          look();
          return () => {};
        },
      };
      // the browser's own lock: one tab holds it at a time, and closing the tab frees it
      const Q = (ls.locks ||= []),
        next = () => {
          while (Q[0]?.closed()) Q.shift();
          if (!Q[0] || Q[0].has) return;
          Q[0].has = true;
          const e = Q[0];
          e.f().then(() => (Q[0] === e && Q.shift(), next()));
        },
        locks = {
          request: async (_, o, f) => {
            const e = { closed, f, has: false };
            Q.push(e);
            next();
          },
        };
      D.freed = next;
      D.run = vm.createContext({
        AbortController,
        ...{ ACC: "g1", UIDR: "u1", VISIT: false, S: null, store: null, opening: null, unsub: null, ob: null, ui: {} },
        ...{
          seenAt: "",
          saveTimer: 0,
          saving: Promise.resolve(),
          lastSaved: 0,
          syncMode: "",
          roomTold: false,
          roomHere: true,
        },
        ...{ _answersBy: null, _unitIdx: null, TUTOR_KEEP: 9, LSK_GUEST: "guest", navigator: { onLine: true, locks } },
        rank: { none: 0, learning: 1, completed: 2, mastered: 3 },
        console: { warn() {} },
        LSK: () => "family",
        LSK_BASE: () => "base",
        lsGet: (k) => ls[k] ?? null,
        lsSet(k, v) {
          if (D.full && k === "family") return false;
          ls[k] = v;
          (D.tabs || []).forEach((T) => T !== D && later(5, () => T.run.tabSaved?.({ key: k })));
          return true;
        },
        lsDel: (k) => delete ls[k],
        fresh: empty,
        newId: () => "id-" + name,
        ...{ render() {}, toast() {}, padsLater() {} },
        backOnline: () => D.run.store || D.run.opening || vm.runInContext("openAccount(ACC)", D.run),
        setTimeout: (f, ms) => later(ms, () => closed() || f()),
        clearTimeout: (id) => (queue = queue.filter((e) => e.id !== id)),
        Date: class extends Date {
          constructor(...a) {
            a.length ? super(...a) : super(now);
          }
          static now() {
            return now;
          }
        },
        DBR: {
          doc: (p) =>
            p.endsWith("acct_g1")
              ? family
              : {
                  get: async () => ({ exists: true, data: () => ({ migrated: true, adopted: true }) }),
                  set: async () => {},
                },
        },
      });
      vm.runInContext(CODE + ";const keptS = () => S; openAccount(ACC)", D.run);
    };
    D.open();
    return D;
  };
  const all = ["phone", "laptop", "tablet"].slice(0, 1 + (seed % 3)).map((name) => device(name)),
    has = new Set(),
    gone = new Set(),
    pace = seed % 2 ? 3000 : 30000,
    tight = seed % 5 === 0;
  if (all.length > 1 && !tight && seed % 2) {
    const two = device("laptop's second tab", all[1]);
    all[1].tabs = two.tabs = [all[1], two];
    all.push(two);
  }
  let minutes = 0;
  await until(now + 2000);
  for (let i = 0; i < 14; i++) {
    const D = pick(all),
      what = r();
    if (what < 0.25 && tight) {
      D.full = !D.full;
      trail.push(`${D.name} ${D.full ? "has no room left" : "has room again"}`);
    } else if (what < 0.25) {
      D.net = pick(NETS);
      trail.push(`${D.name}'s internet: ${D.net}`);
    } else if (what < 0.33) {
      if (tight) await until(now + 10000); // with no room and closed before it is sent, there is nowhere it could be
      D.open();
      trail.push(D.name + " closed and opened");
    } else if (what < 0.42 && has.size) {
      D.run.ID = pick([...has]);
      if (vm.runInContext(REMOVE, D.run)) {
        has.delete(D.run.ID);
        gone.add(D.run.ID);
        trail.push(`${D.name} removes ${D.run.ID}`);
      }
    } else {
      has.add((D.run.ID = "w" + i));
      minutes += 60;
      vm.runInContext(WORK, D.run);
      trail.push(`${D.name} does ${D.run.ID}`);
    }
    await until(now + r() * pace);
  }
  all.forEach((D) => (D.net = "ok"));
  await until(now + 400000);
  const wrong = [];
  [["account", account.data], ...all.map((D) => [D.name, copy(D.run.S)])].forEach(([where, s]) => {
    const list = new Set(s.todos.map((t) => t.id)),
      lost = [...has, ...gone].filter(
        (id) => !s.fx.done[id] || !s.qa[id] || !s.log.some((l) => l.key === id) || (has.has(id) && !list.has(id)),
      ),
      back = [...gone].filter((id) => list.has(id)),
      mins = s.fx.time.t?.a || 0;
    if (lost.length) wrong.push(`${where} lost ${lost}`);
    if (back.length) wrong.push(`${where} has ${back} again`);
    // a phone that fills up in the middle of sending may count that one minute twice, but never loses one
    if (tight ? mins < minutes || mins > minutes + 120 : mins !== minutes)
      wrong.push(`${where} counts ${mins} minutes, not ${minutes}`);
  });
  return wrong.length ? `story ${seed}: ${wrong.join("; ")}\n    ${trail.join("; ")}` : "";
}
(async () => {
  const n = +process.argv[2] || 3000,
    from = +process.argv[3] || 1,
    bad = [];
  for (let i = from; i < from + n; i++) {
    const b = await story(i);
    if (b) bad.push(b);
  }
  console.log(
    bad.length ? `synckeep FAIL ${bad.length} of ${n}\n${bad.slice(0, 5).join("\n")}` : `synckeep ok (${n} stories)`,
  );
  process.exit(bad.length ? 1 : 0);
})();
