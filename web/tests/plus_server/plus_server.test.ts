// The payment function end to end against an in-memory database and a pretend Razorpay:
//   deno test --import-map=web/tests/plus_server/import_map.json --allow-env web/tests/plus_server/plus_server.test.ts
import { DB, USERS } from "./fake_supabase_js.ts";
Deno.env.set("SUPABASE_URL", "http://x"); Deno.env.set("SUPABASE_SERVICE_ROLE_KEY", "k");
Deno.env.set("RAZORPAY_KEY_ID", "rzp_test_x"); Deno.env.set("RAZORPAY_KEY_SECRET", "secret"); Deno.env.set("RAZORPAY_WEBHOOK_SECRET", "hook");
Deno.env.set("MEMBER_PRICES", '[{"months":1,"inr":199},{"months":12,"inr":1999}]'); Deno.env.set("AI_PACKS", '[{"credits":100,"inr":99},{"credits":300,"inr":249}]');
const calls: { m: string; path: string; body: any }[] = [];
let subStatus: any = { id: "sub_1", status: "authenticated", start_at: 0, current_end: null };
globalThis.fetch = ((url: string, init: any) => {
  const path = String(url).replace("https://api.razorpay.com/v1", ""), m = init?.method ?? "GET", body = init?.body ? JSON.parse(init.body) : null;
  calls.push({ m, path, body });
  let j: any = {};
  if (path === "/plans") j = { id: "plan_" + body.item.amount };
  if (path === "/subscriptions" && m === "POST") j = { id: "sub_1" };
  if (path.startsWith("/subscriptions/") && m === "GET") j = subStatus;
  if (path.endsWith("/cancel")) j = { status: "cancelled" };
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
