/* Payments and AI credits: the real server functions (web/supabase/functions/plus and claude) with a pretend database, a pretend
   Razorpay and a pretend Claude. Nobody pays twice, what was paid for always arrives, and a failed answer costs nothing.
   node money.mjs */
import { registerHooks } from "node:module";
import { readFileSync } from "node:fs";
import { createHmac } from "node:crypto";
const R = new URL("../../web/supabase/functions/", import.meta.url).href;
// ---- pretend database
let db,
  down = null; // down(op,table) -> true: that one call fails
const T = (n) => (db[n] = db[n] || []);
const key = {
  plans: "user_id",
  ai_credits: "user_id",
  tutor_credits: "user_id",
  subscriptions: "user_id",
  payments: "order_id",
  billing_plans: "plan_key",
  ai_usage: "user_id",
};
function q(table) {
  const f = [];
  let op = "select",
    val,
    ign = false,
    single = false,
    sel = false,
    head = false;
  const o = {
    select(_c, opt) {
      if (op !== "select") sel = true;
      if (opt?.head) head = true;
      return o;
    },
    insert(v) {
      op = "insert";
      val = v;
      return o;
    },
    update(v) {
      op = "update";
      val = v;
      return o;
    },
    upsert(v, p) {
      op = "upsert";
      val = v;
      ign = p?.ignoreDuplicates;
      return o;
    },
    eq(k, v) {
      f.push((r) => r[k] === v);
      return o;
    },
    gt(k, v) {
      f.push((r) => r[k] > v);
      return o;
    },
    like() {
      return o;
    },
    gte() {
      return o;
    },
    order() {
      return o;
    },
    limit() {
      return o;
    },
    maybeSingle() {
      single = true;
      return o;
    },
    then(a, b) {
      return Promise.resolve()
        .then(() => {
          if (down?.(op, table)) return { data: null, error: { message: "db down" } };
          const rows = T(table),
            hit = rows.filter((r) => f.every((x) => x(r)));
          if (op === "select")
            return head
              ? { count: hit.length, data: null }
              : { data: single ? (hit[0] ? { ...hit[0] } : null) : hit.map((r) => ({ ...r })) };
          if (op === "insert") {
            rows.push({ status: "created", ...val });
            return { data: null, error: null };
          }
          if (op === "update") {
            hit.forEach((r) => Object.assign(r, val));
            return { data: sel ? hit.map((r) => ({ ...r })) : null };
          }
          const k = key[table],
            old = rows.find((r) => r[k] === val[k]);
          if (old) {
            if (!ign) Object.assign(old, val);
          } else rows.push({ ...val });
          return { data: null };
        })
        .then(a, b);
    },
  };
  return o;
}
const cr = (t, u, n, z) => {
  let r = T(t).find((x) => x.user_id === u);
  if (!r) T(t).push((r = { user_id: u, credits: 0 }));
  r.credits = Math.max(z ? 0 : -1e9, r.credits + n);
  return r.credits;
};
const admin = {
  from: q,
  auth: {
    getUser: async (j) => ({ data: { user: j ? { id: j, email: j + "@x" } : null } }),
    admin: { getUserById: async () => ({ data: { user: { email: "x" } } }) },
  },
  rpc: async (n, a) => {
    if (down?.("rpc", n)) return { data: null, error: { message: "db down" } };
    if (n === "add_ai_credits") return { data: cr("ai_credits", a.p_user, a.p_n) };
    if (n === "add_tutor_credits") return { data: cr("tutor_credits", a.p_user, a.p_n) };
    if (n === "take_ai_credits") return { data: cr("ai_credits", a.p_user, -a.p_n, 1) };
    if (n === "use_ai_credit") {
      const r = T("ai_credits").find((x) => x.user_id === a.p_user);
      return { data: r && r.credits > 0 ? --r.credits : -1 };
    }
    if (n === "charge_tutor") return { data: cr("tutor_credits", a.p_user, -Math.floor(a.p_amt), 1) };
  },
};
globalThis.__admin = admin;
// ---- pretend Razorpay
let rz;
const sec = () => Math.floor(clock / 1000);
let clock;
const RealNow = Date.now;
Date.now = () => clock;
const RD = Date;
globalThis.Date = class extends RD {
  constructor(...a) {
    a.length ? super(...a) : super(clock);
  }
  static now() {
    return clock;
  }
};
globalThis.fetch = async (u, o = {}) => {
  u = String(u);
  if (!u.includes("razorpay")) return new Response("{}");
  if (rz.down) return new Response("{}", { status: 500 });
  const p = u.split("/v1")[1],
    b = o.body ? JSON.parse(o.body) : {},
    J = (x) => new Response(JSON.stringify(x));
  if (p === "/plans") return J({ id: "plan_" + ++rz.n });
  if (p === "/orders") return J({ id: "order_" + ++rz.n, amount: b.amount });
  if (p === "/subscriptions") {
    const s = { id: "sub_" + ++rz.n, status: "created", ...b, current_end: null, charge_at: b.start_at || null };
    rz.subs[s.id] = s;
    return J(s);
  }
  const m = p.match(/^\/subscriptions\/(\w+)(\/cancel)?/),
    s = rz.subs[m[1]];
  if (!s) return new Response("{}", { status: 404 });
  if (m[2]) {
    if (["cancelled", "completed"].includes(s.status)) return new Response("{}", { status: 400 });
    if (b.cancel_at_cycle_end) s.endcancel = true;
    else s.status = "cancelled";
  }
  return J(s);
};
// ---- pretend Claude
let ai = { reply: "{}", stop: "end_turn", out: 100 };
const msg = async (o) => {
  if (ai.fail) throw new Error("x");
  return {
    stop_reason: ai.stop,
    model: o.model,
    content: ai.reply ? [{ type: "text", text: ai.reply }] : [],
    usage: { input_tokens: 500, output_tokens: ai.out },
  };
};
class Fake {
  constructor() {
    this.beta = { messages: { stream: (o) => ({ on() {}, finalMessage: () => msg(o) }) } };
  }
}
Fake.RateLimitError = class extends Error {};
Fake.APIError = class extends Error {};
Fake.AuthenticationError = class extends Error {};
Fake.BadRequestError = class extends Error {};
globalThis.__Anthropic = Fake;
registerHooks({
  resolve(s, c, n) {
    if (s.startsWith("npm:@anthropic"))
      return {
        url: "data:text/javascript," + encodeURIComponent("export default globalThis.__Anthropic"),
        shortCircuit: true,
      };
    if (s.startsWith("npm:"))
      return {
        url: "data:text/javascript," + encodeURIComponent("export const createClient=()=>globalThis.__admin"),
        shortCircuit: true,
      };
    return n(s, c);
  },
});
const env = {
  RAZORPAY_KEY_ID: "k",
  RAZORPAY_KEY_SECRET: "s",
  RAZORPAY_WEBHOOK_SECRET: "h",
  MEMBER_PRICES: '[{"months":1,"inr":199},{"months":12,"inr":1999}]',
  AI_PACKS: '[{"credits":100,"inr":99}]',
  SUPABASE_URL: "x",
  SUPABASE_SERVICE_ROLE_KEY: "x",
};
let H;
globalThis.Deno = {
  env: { get: (k) => env[k] },
  serve: (h) => {
    H = h;
  },
};
await import(R + "plus/index.ts");
const plus = H;
await import(R + "claude/index.ts");
const claude = H;
const hm = (k, d) => createHmac("sha256", k).update(d).digest("hex");
const call = async (h, b, u = "fam", hd = {}) => {
  const r = await h(
    new Request("http://x", {
      method: "POST",
      headers: { authorization: "Bearer " + u, ...hd },
      body: JSON.stringify(b),
    }),
  );
  return { ...(await r.json().catch(() => ({}))), code: r.status };
};
const P = (b, u) => call(plus, b, u);
const hook = async (ev) => {
  const raw = JSON.stringify(ev);
  const r = await plus(
    new Request("http://x", { method: "POST", headers: { "x-razorpay-signature": hm("h", raw) }, body: raw }),
  );
  return r.status;
};
const DAY = 864e5,
  start = () => {
    db = {};
    rz = { n: 0, subs: {} };
    clock = RD.parse("2026-12-28T05:00:00Z");
    down = null;
    ai = { reply: '{"a":1}', stop: "end_turn", out: 100 };
  };
// the family finishes the payment window: Razorpay's side
const approve = (id) => {
  const s = rz.subs[id];
  if (s.status !== "created") return;
  if (s.start_at && s.start_at > sec()) s.status = "authenticated";
  else {
    s.status = "active";
    s.current_end = sec() + 30 * 86400;
  }
};
const verifySub = (id) =>
  P({
    action: "subscribe_verify",
    razorpay_payment_id: "pay1",
    razorpay_subscription_id: id,
    razorpay_signature: hm("s", "pay1|" + id),
  });
const subHook = (id, e) =>
  hook({
    event: "subscription." + e,
    payload: {
      subscription: { entity: rz.subs[id] },
      payment: e === "charged" ? { entity: { id: "pay_" + id + clock, amount: 19900 } } : undefined,
    },
  });
const live = () =>
  Object.values(rz.subs)
    .filter((s) => ["authenticated", "active"].includes(s.status) && !s.endcancel)
    .map((s) => s.id);
const access = async () => {
  const s = await P({ action: "status" });
  return Math.max(...[s.valid_until, s.trial_ends].map((x) => (x ? RD.parse(x) : 0)));
};
let bad = 0;
const say = (name, ok, got) => {
  if (!ok) bad++;
  console.log(`money ${name}: ${ok ? "ok" : "FAIL " + got}`);
};
const credits = () => T("ai_credits")[0]?.credits ?? 0;
const buy = async () => (await P({ action: "order", credits: 100 })).order_id,
  ver = (o) =>
    P({ action: "verify", razorpay_order_id: o, razorpay_payment_id: "p", razorpay_signature: hm("s", o + "|p") }),
  cap = (o) => hook({ event: "payment.captured", payload: { payment: { entity: { id: "p", order_id: o } } } });
let o, r;
start();
o = await buy();
await Promise.all([ver(o), cap(o), ver(o), cap(o)]);
say("credits: webhook and app together give them once", credits() === 100, credits());
start();
o = await buy();
await cap(o);
say("credits: app closed right after paying", credits() === 100, credits());
start();
o = await buy();
r = await P({ action: "verify", razorpay_order_id: o, razorpay_payment_id: "p", razorpay_signature: "bad" });
say("credits: a false payment gives none", credits() === 0 && r.code === 400, credits());
start();
o = await buy();
r = await P(
  { action: "verify", razorpay_order_id: o, razorpay_payment_id: "p", razorpay_signature: hm("s", o + "|p") },
  "other",
);
say("credits: another family cannot claim it", r.code === 404, r.code);
start();
down = (a, t) => a === "insert" && t === "payments";
r = await P({ action: "order", credits: 100 });
down = null;
if (r.order_id) {
  await ver(r.order_id);
  await cap(r.order_id);
}
say(
  "credits: our database misses the order for a moment, family pays",
  !r.order_id || credits() === 100,
  credits() + " credits after paying",
);
start();
o = await buy();
let k = 0;
down = (a, t) => a === "rpc" && k++ === 0;
await ver(o);
down = null;
await cap(o);
await ver(o);
say(
  "credits: our database hiccups while adding them, then tried again",
  credits() === 100,
  credits() + " credits after paying",
);
start();
o = await buy();
down = () => true;
const st = await cap(o).catch(() => 500);
down = null;
say(
  "credits: our database is down when Razorpay tells us (must ask to be told again)",
  st !== 200,
  "we answer 200, so Razorpay never tells us again",
);
// membership
start();
await P({ action: "status" });
r = await P({ action: "subscribe", months: 1 });
approve(r.subscription_id);
await verifySub(r.subscription_id);
say("free week: first charge only after it", rz.subs[r.subscription_id].start_at * 1000 >= clock + 7 * DAY - 6e4, "");
let a1 = r.subscription_id;
r = await P({ action: "subscribe", months: 1 });
say("subscribing twice is refused", r.code === 409, r.code);
r = await P({ action: "cancel" });
say("cancel in the free week: nothing left to charge", live().length === 0 && r.code === 200, live());
say("cancel in the free week: the week stays", (await access()) >= clock + 7 * DAY - 6e4, "");
{
  const a = await access();
  for (let i = 0; i < 5; i++) {
    r = await P({ action: "subscribe", months: 1 });
    approve(r.subscription_id);
    await verifySub(r.subscription_id);
    await P({ action: "cancel" });
  }
  const b = await access();
  say(
    "subscribe and cancel over and over does not add free days",
    b - a < DAY,
    `${Math.round((b - a) / DAY)} extra free days after 5 times`,
  );
}
start();
await P({ action: "status" });
let A = (await P({ action: "subscribe", months: 1 })).subscription_id,
  B = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
r = await verifySub(A);
approve(B);
await verifySub(B);
say(
  "slow first payment, family tries again, both go through",
  live().length === 1,
  `${live().length} live subscriptions; for the first we said "${r.message}"`,
);
await P({ action: "cancel" });
say(
  "...then cancels: nothing left to charge",
  live().length === 0,
  live().length + " still charging, and the app cannot see it",
);
start();
await P({ action: "status" });
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
B = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
approve(B);
await subHook(B, "authenticated");
say(
  "payment window opened twice: the first can no longer be paid, the second counts",
  rz.subs[A].status === "cancelled" && T("subscriptions")[0].status === "authenticated",
  "the app says " + T("subscriptions")[0].status + ", but " + live().length + " will charge",
);
start();
await P({ action: "status" });
clock += 8 * DAY;
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await verifySub(A);
clock += 5 * DAY;
B = (await P({ action: "switch", months: 12 })).subscription_id;
approve(B);
await verifySub(B);
say("switch to yearly: one goes on, the other stops", live().length === 1 && live()[0] === B, live());
start();
await P({ action: "status" });
clock += 8 * DAY;
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await verifySub(A);
clock += 5 * DAY;
B = (await P({ action: "switch", months: 12 })).subscription_id;
approve(B);
await subHook(B, "authenticated");
say(
  "switch to yearly, internet drops right after approving",
  live().length === 1,
  live().length + " live: monthly and yearly will both charge",
);
start();
await P({ action: "status" });
clock += 8 * DAY;
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await verifySub(A);
const paid = rz.subs[A].current_end * 1000;
r = await P({ action: "cancel" });
say("cancel after paying: access until the paid month ends", (await access()) >= paid && live().length === 0, "");
clock = paid + 3 * DAY;
say("...and it does end", (await access()) < clock, "");
start();
await P({ action: "status" });
clock += 8 * DAY;
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await verifySub(A);
clock += 30 * DAY + 3 * DAY;
rz.subs[A].status = "pending";
await subHook(A, "pending");
const acc = (await access()) > clock;
r = await P({ action: "subscribe", months: 1 });
say(
  "renewal fails at the bank: the family can pay again to get back in",
  acc || r.code === 200,
  `shut out, and paying again says "${r.message}"`,
);
start();
await P({ action: "status" });
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await verifySub(A);
clock += 7 * DAY + 6e4;
rz.subs[A].status = "active";
rz.subs[A].current_end = sec() + 30 * 86400;
r = await P({ action: "cancel" });
clock += 3 * DAY;
await subHook(A, "charged");
say(
  "cancels minutes after the first charge, before we heard of it",
  (await access()) > clock,
  "paid for a month, shut out after 2 days",
);
start();
await P({ action: "status" });
clock += 8 * DAY;
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await subHook(A, "activated");
await subHook(A, "charged");
await subHook(A, "charged");
say("app closed after subscribing", (await access()) > clock && T("payments").length === 1, T("payments").length);
const setup = async (d = 0) => {
  start();
  await P({ action: "status" });
  clock += d * DAY;
};
await setup();
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
const RF = globalThis.fetch;
let nocancel = 1;
globalThis.fetch = async (u, o) =>
  nocancel && String(u).endsWith(A + "/cancel") ? new Response("{}", { status: 400 }) : RF(u, o);
B = (await P({ action: "subscribe", months: 12 })).subscription_id;
nocancel = 0;
approve(B);
await subHook(B, "authenticated");
approve(A);
await subHook(A, "authenticated");
say(
  "two windows, both approved, the first could not be stopped in time: one stays",
  live().length === 1 && live()[0] === B && T("subscriptions")[0].razorpay_subscription_id === B,
  live(),
);
globalThis.fetch = RF;
await setup(8);
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await verifySub(A);
clock += 5 * DAY;
B = (await P({ action: "switch", months: 12 })).subscription_id;
approve(B);
await Promise.all([verifySub(B), subHook(B, "authenticated"), verifySub(B)]);
say(
  "switch: the app and Razorpay tell us together",
  live().length === 1 && live()[0] === B && rz.subs[A].endcancel,
  live(),
);
await subHook(A, "updated");
await subHook(B, "authenticated");
say("...later messages change nothing", live()[0] === B && rz.subs[A].status === "active", live());
await setup(8);
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
down = (a, t) => t === "subscriptions" && a === "update";
const s1 = await subHook(A, "activated");
down = null;
say("our database is down when a subscription starts: Razorpay is asked to tell us again", s1 === 500, s1);
await subHook(A, "activated");
say("...and then it opens", (await access()) > clock + 29 * DAY, "");
await setup(8);
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
clock += 31 * 6e4;
await P({ action: "status" });
say(
  "approved, no message at all: opening the app finds it",
  T("subscriptions")[0].status === "active",
  T("subscriptions")[0].status,
);
await setup(8);
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
await verifySub(A);
const end1 = rz.subs[A].current_end;
await P({ action: "cancel" });
clock += 10 * DAY;
B = (await P({ action: "subscribe", months: 1 })).subscription_id;
say("cancelled, back in the same month: next charge when the paid month ends", rz.subs[B].start_at === end1, [
  rz.subs[B].start_at,
  end1,
]);
approve(B);
await verifySub(B);
await P({ action: "cancel" });
say("...and cancelled again: the paid month stays", (await access()) >= end1 * 1000, "");
await setup(8);
A = (await P({ action: "subscribe", months: 1 })).subscription_id;
approve(A);
r = await verifySub(A);
say(
  "another family cannot claim a subscription",
  (
    await call(
      plus,
      {
        action: "subscribe_verify",
        razorpay_payment_id: "pay1",
        razorpay_subscription_id: A,
        razorpay_signature: hm("s", "pay1|" + A),
      },
      "other",
    )
  ).code >= 400 && !T("subscriptions").some((x) => x.user_id === "other"),
  "",
);
// AI
const C = (b) => call(claude, { input: "hi", tier: "default", ...b });
const ten = () => {
  start();
  T("ai_credits").push({ user_id: "fam", credits: 10 });
};
ten();
await C();
say("AI: one answer, one credit", credits() === 9, credits());
ten();
ai.fail = 1;
r = await C();
say("AI: no answer costs nothing", credits() === 10, credits());
ten();
ai.stop = "refusal";
r = await C();
say("AI: a refusal costs nothing", credits() === 10, credits());
ten();
ai.reply = "";
r = await C();
say("AI: an empty answer costs nothing", credits() === 10, credits());
ten();
ai.reply = '{"items":[{"title":"cut o';
ai.stop = "max_tokens";
ai.out = 16000;
r = await C({ json: true });
say(
  "AI: an answer cut off halfway, which the app cannot use, costs nothing",
  credits() === 10,
  `${10 - credits()} credits taken, app gets ${JSON.stringify(r.json)}`,
);
start();
T("ai_credits").push({ user_id: "fam", credits: 1 });
r = await Promise.all([C(), C(), C()]);
say(
  "AI: three taps with one credit left: one answer, never below zero",
  credits() === 0 && r.filter((x) => x.code === 200).length === 1,
  credits(),
);
start();
r = await C();
say("AI: no credits says so", r.code === 402, r.code);
process.exit(bad ? 1 : 0);
