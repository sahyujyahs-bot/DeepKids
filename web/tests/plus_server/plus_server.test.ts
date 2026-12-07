// The payment function end to end against an in-memory database and a pretend Razorpay:
//   deno test --import-map=web/tests/plus_server/import_map.json --allow-env web/tests/plus_server/plus_server.test.ts
import { DB, USERS } from "./fake_supabase_js.ts";
Deno.env.set("SUPABASE_URL", "http://x"); Deno.env.set("SUPABASE_SERVICE_ROLE_KEY", "k");
Deno.env.set("RAZORPAY_KEY_ID", "rzp_test_x"); Deno.env.set("RAZORPAY_KEY_SECRET", "secret"); Deno.env.set("RAZORPAY_WEBHOOK_SECRET", "hook");
Deno.env.set("MEMBER_PRICES", '[{"months":1,"inr":199},{"months":12,"inr":1999}]'); Deno.env.set("AI_PACKS", '[{"credits":100,"inr":99},{"credits":300,"inr":249}]');
const calls: { m: string; path: string; body: any }[] = [];
let subStatus: any = { id: "sub_1", status: "authenticated", start_at: 0, current_end: null };
const subs: Record<string, any> = {};   // what Razorpay says about a subscription, by id (subStatus for any other)
let made = 0, cancelFails = false;
globalThis.fetch = ((url: string, init: any) => {
  const path = String(url).replace("https://api.razorpay.com/v1", ""), m = init?.method ?? "GET", body = init?.body ? JSON.parse(init.body) : null;
  calls.push({ m, path, body });
  let j: any = {};
  if (path === "/plans") j = { id: "plan_" + body.item.amount };
  if (path === "/subscriptions" && m === "POST") j = { id: "sub_" + ++made };
  if (path.startsWith("/subscriptions/") && m === "GET") j = subs[path.split("/")[2]] ?? subStatus;
  if (path.endsWith("/cancel")) j = { status: "cancelled" };
  if (path.endsWith("/cancel") && cancelFails && path.includes("sub_m")) return Promise.resolve(new Response("{}", { status: 400 }));
  if (path === "/orders") j = { id: "order_" + calls.length };
  return Promise.resolve(new Response(JSON.stringify(j), { status: 200 }));
}) as any;
let handler: (r: Request) => Promise<Response> = () => Promise.reject();
(Deno as any).serve = (h: any) => { handler = h; return {}; };
await import("../../supabase/functions/plus/index.ts");
const hex = async (s: string, d: string) => { const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(s), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]); return [...new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(d)))].map((b) => b.toString(16).padStart(2, "0")).join(""); };
USERS["t1"] = { id: "u1", email: "a@x.in", user_metadata: {} }; USERS["t2"] = { id: "u2", email: "b@x.in", user_metadata: {} };
const post = async (jwt: string, body: unknown) => { const r = await handler(new Request("http://f", { method: "POST", headers: { authorization: "Bearer " + jwt }, body: JSON.stringify(body) })); return { s: r.status, j: await r.json() }; };
const hook = async (ev: unknown, sig?: string) => { const raw = JSON.stringify(ev); const r = await handler(new Request("http://f", { method: "POST", headers: { "x-razorpay-signature": sig ?? await hex("hook", raw) }, body: raw })); return r.status; };
const eq = (a: unknown, b: unknown, m: string) => { if (JSON.stringify(a) !== JSON.stringify(b)) throw new Error(`${m}: got ${JSON.stringify(a)}, wanted ${JSON.stringify(b)}`); };
const ok = (c: unknown, m: string) => { if (!c) throw new Error(m); };
const plan = () => DB.plans.find((r) => r.user_id === "u1")!;

Deno.test("free week, subscribing in it, renewals, cancelling, AI packs", async () => {
  let r = await post("t1", { action: "status" });
  ok(r.s === 200 && r.j.trial_ends && !r.j.valid_until && r.j.credits === 0 && r.j.payments === true && r.j.subscription === null, "new family: a free week, nothing paid");
  const days = (new Date(r.j.trial_ends).getTime() - Date.now()) / 86400000; ok(days > 6.9 && days < 7.1, "the week is 7 days");
  const trial = r.j.trial_ends;
  r = await post("t1", { action: "status" }); eq(r.j.trial_ends, trial, "the week does not restart");

  r = await post("t1", { action: "subscribe", months: 99 }); eq(r.s, 400, "an unknown plan is refused");
  r = await post("t1", { action: "subscribe", months: 1 });
  ok(r.s === 200 && r.j.subscription_id === "sub_1" && r.j.free_until === new Date(Math.floor(new Date(trial).getTime() / 1000) * 1000).toISOString(), "subscribing in the free week starts charging when it ends");
  const made = calls.find((c) => c.path === "/subscriptions")!.body;
  eq([made.plan_id, made.total_count, made.start_at], ["plan_19900", 120, Math.floor(new Date(trial).getTime() / 1000)], "the Razorpay subscription: plan, cycles, start at the end of the week");
  eq(calls.find((c) => c.path === "/plans")!.body.period, "monthly", "a monthly plan");

  // verify: wrong signature refused, right one syncs the status and the family's access moves to the end of the week + grace
  const start = Math.floor(new Date(trial).getTime() / 1000);
  subStatus = { id: "sub_1", status: "authenticated", start_at: start, current_end: null };
  r = await post("t1", { action: "subscribe_verify", razorpay_payment_id: "pay_1", razorpay_subscription_id: "sub_1", razorpay_signature: "bad" }); eq(r.s, 400, "a bad signature is refused");
  r = await post("t1", { action: "subscribe_verify", razorpay_payment_id: "pay_1", razorpay_subscription_id: "sub_1", razorpay_signature: await hex("secret", "pay_1|sub_1") });
  eq(r.s, 200, "verified"); eq(DB.subscriptions[0].status, "authenticated", "mandate set, nothing charged yet");
  ok(new Date(plan().valid_until as string).getTime() === start * 1000 + 2 * 86400000, "access runs to the end of the week plus two days' grace");
  r = await post("t2", { action: "subscribe_verify", razorpay_payment_id: "pay_1", razorpay_subscription_id: "sub_1", razorpay_signature: await hex("secret", "pay_1|sub_1") }); eq(r.s, 404, "another family cannot verify it");

  // the first charge arrives by webhook; replaying it changes nothing
  const end = Math.floor(Date.now() / 1000) + 30 * 86400;
  const ev = { event: "subscription.charged", payload: { subscription: { entity: { id: "sub_1", status: "active", current_end: end } }, payment: { entity: { id: "pay_9", amount: 19900, currency: "INR" } } } };
  eq(await hook(ev, "wrong"), 401, "a webhook with a bad signature is refused");
  eq(await hook(ev), 200, "webhook accepted"); eq(await hook(ev), 200, "replayed");
  ok(new Date(plan().valid_until as string).getTime() === end * 1000 + 2 * 86400000 && plan().plan === "member", "a charge moves membership to the end of the paid month plus grace");
  eq(DB.payments.filter((p) => p.kind === "member").length, 1, "one payment recorded, not two");
  r = await post("t1", { action: "status" }); eq([r.j.subscription.status, r.j.subscription.months, r.j.subscription.inr, r.j.history.length], ["active", 1, 199, 1], "status shows the subscription and its payment");
  r = await post("t1", { action: "subscribe", months: 12 }); eq(r.s, 409, "cannot subscribe twice");

  // cancelling keeps access to the end of the period
  const before = plan().valid_until;
  r = await post("t1", { action: "cancel" });
  eq(r.s, 200, "cancelled"); eq(calls.at(-1)!.body, { cancel_at_cycle_end: 1 }, "cancelled at the end of the period");
  eq([DB.subscriptions[0].cancel_at_period_end, plan().valid_until], [true, before], "access is kept");
  eq(await hook({ event: "subscription.cancelled", payload: { subscription: { entity: { id: "sub_1", status: "cancelled", current_end: end } } } }), 200, "ended");
  eq([DB.subscriptions[0].status, plan().valid_until], ["cancelled", before], "an ended subscription never shortens what was paid for");
  r = await post("t1", { action: "subscribe", months: 12 }); eq(r.s, 200, "can subscribe again after cancelling");
  eq(calls.filter((c) => c.path === "/plans").at(-1)!.body.period, "yearly", "a 12-month price is a yearly plan");

  // AI packs: priced by the server, given once
  r = await post("t1", { action: "order", credits: 300 }); eq([r.s, r.j.amount, r.j.what], [200, 24900, "300 AI credits"], "the pack's price comes from the server");
  const oid = r.j.order_id;
  r = await post("t1", { action: "verify", razorpay_order_id: oid, razorpay_payment_id: "pay_a", razorpay_signature: "bad" }); eq(r.s, 400, "bad signature refused");
  const sig = await hex("secret", oid + "|pay_a");
  r = await post("t1", { action: "verify", razorpay_order_id: oid, razorpay_payment_id: "pay_a", razorpay_signature: sig }); eq(r.j.credits, 300, "credits given");
  r = await post("t1", { action: "verify", razorpay_order_id: oid, razorpay_payment_id: "pay_a", razorpay_signature: sig }); eq(r.j.credits, 300, "verifying twice gives nothing more");
  await hook({ event: "payment.captured", payload: { payment: { entity: { id: "pay_a", order_id: oid } } } }); r = await post("t1", { action: "status" }); eq(r.j.credits, 300, "the webhook after the verify gives nothing more");
  r = await post("t2", { action: "verify", razorpay_order_id: oid, razorpay_payment_id: "pay_a", razorpay_signature: sig }); eq(r.s, 404, "another family cannot use the order");
  r = await post("", { action: "status" }); eq(r.s, 401, "signed out is refused");
});

Deno.test("switching plan: the new one starts when the old period ends, and the old one stops only once the new one is set", async () => {
  USERS["t3"] = { id: "u3", email: "c@x.in", user_metadata: {} }; USERS["t4"] = { id: "u4", email: "d@x.in", user_metadata: {} };
  const row = (u: string) => DB.subscriptions.find((r) => r.user_id === u)!;
  const cancels = (id: string) => calls.filter((c) => c.path === `/subscriptions/${id}/cancel`);
  const sig = (p: string, s: string) => hex("secret", `${p}|${s}`);

  // a paying monthly family, renewing in 20 days
  await post("t3", { action: "status" });
  const end = Math.floor(Date.now() / 1000) + 20 * 86400, endIso = new Date(end * 1000).toISOString();
  DB.subscriptions.push({ user_id: "u3", razorpay_subscription_id: "sub_m", plan_key: "1m", status: "active", current_end: endIso, cancel_at_period_end: false });
  DB.plans.find((r) => r.user_id === "u3")!.valid_until = new Date(end * 1000 + 2 * 86400000).toISOString();
  subs["sub_m"] = { id: "sub_m", status: "active", current_end: end };

  let r = await post("t3", { action: "switch", months: 1 }); eq(r.s, 409, "switching to the plan it already has is refused");
  r = await post("t3", { action: "switch", months: 99 }); eq(r.s, 400, "an unknown plan is refused");
  r = await post("t2", { action: "switch", months: 12 }); eq(r.s, 404, "a family with no subscription has nothing to switch");
  r = await post("t3", { action: "switch", months: 12 });
  ok(r.s === 200 && r.j.free_until === endIso, "the yearly plan is set to start the day the month ends");
  const body = calls.filter((c) => c.path === "/subscriptions").at(-1)!.body;
  eq([body.plan_id, body.start_at, body.notes.replaces, body.notes.plan_key, body.notes.user_id], ["plan_199900", end, "sub_m", "12m", "u3"], "the new subscription starts at the old period's end and names what it replaces");
  eq([row("u3").razorpay_subscription_id, cancels("sub_m").length], ["sub_m", 0], "until it is paid for, nothing changes: still monthly, not cancelled");
  const newId = r.j.subscription_id;

  // the family confirms auto-pay: the new one replaces the old, which ends with its paid month
  subs[newId] = { id: newId, status: "authenticated", start_at: end, notes: { user_id: "u3", replaces: "sub_m", plan_key: "12m" } };
  r = await post("t3", { action: "subscribe_verify", razorpay_payment_id: "pay_s", razorpay_subscription_id: newId, razorpay_signature: "bad" }); eq(r.s, 400, "a bad signature is refused");
  eq(row("u3").razorpay_subscription_id, "sub_m", "still monthly after a refused confirmation");
  r = await post("t2", { action: "subscribe_verify", razorpay_payment_id: "pay_s", razorpay_subscription_id: newId, razorpay_signature: await sig("pay_s", newId) }); eq(r.s, 404, "another family cannot confirm it");
  r = await post("t3", { action: "subscribe_verify", razorpay_payment_id: "pay_s", razorpay_subscription_id: newId, razorpay_signature: await sig("pay_s", newId) }); eq(r.s, 200, "confirmed");
  eq([row("u3").razorpay_subscription_id, row("u3").plan_key, row("u3").status, row("u3").current_end, row("u3").cancel_at_period_end], [newId, "12m", "authenticated", endIso, false], "the family now has the yearly subscription, starting when the month ends");
  eq(cancels("sub_m").map((c) => c.body), [{ cancel_at_cycle_end: 1 }], "the monthly one is stopped at the end of its paid month");
  ok(new Date(DB.plans.find((x) => x.user_id === "u3")!.valid_until as string).getTime() === end * 1000 + 2 * 86400000, "access is not shortened");
  r = await post("t3", { action: "status" }); eq([r.j.subscription.months, r.j.subscription.inr, r.j.subscription.status], [12, 1999, "authenticated"], "status shows the yearly plan");
  eq(await hook({ event: "subscription.cancelled", payload: { subscription: { entity: { id: "sub_m", status: "cancelled", current_end: end } } } }), 200, "the old subscription ending");
  eq(row("u3").razorpay_subscription_id, newId, "the old subscription's news does not touch the new row");
  r = await post("t3", { action: "subscribe_verify", razorpay_payment_id: "pay_s", razorpay_subscription_id: "sub_other", razorpay_signature: await sig("pay_s", "sub_other") }); eq([r.s, row("u3").razorpay_subscription_id], [502, newId], "a subscription that replaces nothing of theirs is refused and changes nothing");

  // the Razorpay call to stop the old one fails: the new one is stopped too, so the family is never charged twice
  await post("t4", { action: "status" });
  DB.subscriptions.push({ user_id: "u4", razorpay_subscription_id: "sub_m2", plan_key: "1m", status: "active", current_end: endIso, cancel_at_period_end: false });
  subs["sub_m2"] = { id: "sub_m2", status: "active", current_end: end };
  r = await post("t4", { action: "switch", months: 12 }); const id4 = r.j.subscription_id;
  subs[id4] = { id: id4, status: "authenticated", start_at: end, notes: { user_id: "u4", replaces: "sub_m2", plan_key: "12m" } };
  cancelFails = true; DB.subscriptions.find((x) => x.user_id === "u4")!.razorpay_subscription_id = "sub_m"; subs["sub_m"] = { id: "sub_m", status: "active", current_end: end };
  subs[id4].notes.replaces = "sub_m";
  r = await post("t4", { action: "subscribe_verify", razorpay_payment_id: "pay_t", razorpay_subscription_id: id4, razorpay_signature: await sig("pay_t", id4) });
  eq(r.s, 502, "when the old one cannot be stopped the switch is not made");
  eq([row("u4").razorpay_subscription_id, cancels(id4).length], ["sub_m", 1], "the family stays on the old plan and the new one is cancelled");
  cancelFails = false;

  // a renewal in the next few minutes is too close to schedule a start
  DB.subscriptions.find((x) => x.user_id === "u4")!.razorpay_subscription_id = "sub_m3";
  subs["sub_m3"] = { id: "sub_m3", status: "active", current_end: Math.floor(Date.now() / 1000) + 600 };
  r = await post("t4", { action: "switch", months: 12 }); eq(r.s, 409, "too close to the renewal to switch");

  // in the free week (authenticated, nothing charged yet): the yearly one starts when the free week ends, and the monthly one stops at once
  await post("t1", { action: "status" });
  DB.subscriptions.find((x) => x.user_id === "u4")!.status = "authenticated";
  DB.subscriptions.find((x) => x.user_id === "u4")!.razorpay_subscription_id = "sub_free";
  subs["sub_free"] = { id: "sub_free", status: "authenticated", start_at: end };
  r = await post("t4", { action: "switch", months: 12 }); eq(r.s, 200, "switching in the free week");
  eq(calls.filter((c) => c.path === "/subscriptions").at(-1)!.body.start_at, end, "it starts when the free week ends");
  const id5 = r.j.subscription_id; subs[id5] = { id: id5, status: "authenticated", start_at: end, notes: { user_id: "u4", replaces: "sub_free", plan_key: "12m" } };
  r = await post("t4", { action: "subscribe_verify", razorpay_payment_id: "pay_u", razorpay_subscription_id: id5, razorpay_signature: await sig("pay_u", id5) }); eq(r.s, 200, "confirmed");
  eq(cancels("sub_free").map((c) => c.body), [{ cancel_at_cycle_end: 0 }], "nothing was charged yet, so the monthly one stops at once");
});
