// DeepKids membership and AI top-ups.
//   Membership is a subscription that renews by itself, like Netflix (Razorpay Subscriptions: card or UPI AutoPay). A family's
//   free week starts on its first visit; a family can subscribe during it and is charged only when the week ends.
//   AI credits are bought in one-off packs (one credit = one Claude call).
// Secrets (Supabase -> Edge Functions -> Secrets):
//   RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET      from Razorpay Dashboard -> Account & Settings -> API Keys (test keys first)
//   RAZORPAY_WEBHOOK_SECRET   the webhook is REQUIRED for renewals (then turn OFF "Enforce JWT verification" for this function)
//   MEMBER_PRICES JSON, e.g. [{"months":1,"inr":199},{"months":12,"inr":1999}]   what a family pays each period
//   AI_PACKS      JSON, e.g. [{"credits":100,"inr":99},{"credits":300,"inr":249}]
//   TUTOR_PACKS   same shape, for the AI Tutor's own credits (falls back to AI_PACKS)
//   TRIAL_DAYS    free days before membership is needed (default 7)
//   ALLOWED_ORIGINS optional, default https://app.deepkids.in
import { createClient } from "npm:@supabase/supabase-js@2.118.0";

const KEY_ID = Deno.env.get("RAZORPAY_KEY_ID") ?? "";
const KEY_SECRET = Deno.env.get("RAZORPAY_KEY_SECRET") ?? "";
const HOOK_SECRET = Deno.env.get("RAZORPAY_WEBHOOK_SECRET") ?? "";
const ORIGINS = (Deno.env.get("ALLOWED_ORIGINS") ?? "https://app.deepkids.in,https://deepkids.in,http://localhost:8788").split(",").map((s) => s.trim());
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);


// An email to the founder (FOUNDER_EMAIL) about something that happened, sent with formsubmit.co like the lesson requests; it never blocks or fails the family's request
async function emailFounder(subject: string, message: string): Promise<void> {
  const to = Deno.env.get("FOUNDER_EMAIL");
  if (!to) return;
  try {
    await fetch("https://formsubmit.co/ajax/" + encodeURIComponent(to), {
      method: "POST",
      headers: { "content-type": "application/json", accept: "application/json" },
      body: JSON.stringify({ _subject: subject, _template: "box", message }),
    });
  } catch { /* the email is a courtesy */ }
}
async function emailOf(userId: string): Promise<string> {
  const { data } = await admin.auth.admin.getUserById(userId);
  return data?.user?.email ?? userId;
}

const TRIAL_DAYS = Number(Deno.env.get("TRIAL_DAYS") ?? "7");
const GRACE_MS = 2 * 86400000; // a renewal's webhook can arrive a little after the new period starts
type Price = { months: number; inr: number };
type Pack = { credits: number; inr: number };
const list = (name: string) => {
  try { const p = JSON.parse(Deno.env.get(name) ?? "[]"); return Array.isArray(p) ? p : []; } catch { return []; }
};
const prices = (): Price[] => list("MEMBER_PRICES").filter((x) => Number.isInteger(x.months) && x.months > 0 && x.months <= 24 && Number(x.inr) >= 1);
const packs = (): Pack[] => list("AI_PACKS").filter((x) => Number.isInteger(x.credits) && x.credits > 0 && x.credits <= 5000 && Number(x.inr) >= 1);
// AI Tutor credits are sold in their own packs (TUTOR_PACKS); until those are set, the AI packs' sizes and prices are used
const tutorPacks = (): Pack[] => {
  const own = list("TUTOR_PACKS").filter((x) => Number.isInteger(x.credits) && x.credits > 0 && x.credits <= 5000 && Number(x.inr) >= 1);
  return own.length ? own : packs();
};
const planKey = (months: number) => `${months}m`;
const periodName = (months: number) => (months === 1 ? "monthly" : months === 12 ? "yearly" : months + " months");

function cors(req: Request) {
  const o = req.headers.get("origin") ?? "";
  return {
    "access-control-allow-origin": ORIGINS.includes(o) ? o : ORIGINS[0],
    "access-control-allow-headers": "authorization, apikey, content-type",
    "access-control-allow-methods": "POST, OPTIONS",
    "vary": "origin",
  };
}
const reply = (req: Request, status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors(req), "content-type": "application/json" } });

async function hmacHex(secret: string, data: string) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function same(a: string, b: string) {
  if (a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

const rzp = async (method: string, path: string, body?: unknown) => {
  const r = await fetch("https://api.razorpay.com/v1" + path, {
    method,
    headers: { "content-type": "application/json", authorization: "Basic " + btoa(`${KEY_ID}:${KEY_SECRET}`) },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const j = await r.json().catch(() => null);
  return { ok: r.ok, j };
};
const iso = (sec?: number | null) => (sec ? new Date(sec * 1000).toISOString() : null);

// Our own database did not answer: say so by failing, so that the app tries again and Razorpay sends its message again
// (it does for a day), instead of going on as if the family had nothing
function must<T>(r: { data: T; error: unknown }): T {
  if (r.error) throw new Error("database: " + JSON.stringify(r.error));
  return r.data;
}

// The family's access: the free week starts on its first visit (set here, on the server, so it can't be changed from the app)
async function planOf(userId: string) {
  let data = must(await admin.from("plans").select("valid_until,trial_ends").eq("user_id", userId).maybeSingle());
  if (!data) {
    const trial_ends = new Date(Date.now() + TRIAL_DAYS * 86400000).toISOString();
    must(await admin.from("plans").upsert({ user_id: userId, plan: "trial", trial_ends, updated_at: new Date().toISOString() }, { ignoreDuplicates: true }));
    data = must(await admin.from("plans").select("valid_until,trial_ends").eq("user_id", userId).maybeSingle());
  }
  return { valid_until: data?.valid_until ?? null, trial_ends: data?.trial_ends ?? null };
}
async function creditsOf(userId: string) {
  const { data } = await admin.from("ai_credits").select("credits").eq("user_id", userId).maybeSingle();
  return data?.credits ?? 0;
}

async function tutorCreditsOf(userId: string) {
  const { data } = await admin.from("tutor_credits").select("credits").eq("user_id", userId).maybeSingle();
  return data?.credits ?? 0;
}

// An AI pack paid for: the call that flips created -> paid gives the credits, so a webhook and a verify never give them twice.
// If the credits cannot be added, it is flipped back, so the next message about this payment adds them
async function markPaid(orderId: string, paymentId: string) {
  const pay = must(await admin.from("payments").select("*").eq("order_id", orderId).maybeSingle());
  if (!pay || (pay.kind !== "ai" && pay.kind !== "tutor")) return null;
  if (pay.status !== "paid") {
    const flipped = must(await admin.from("payments").update({ status: "paid", payment_id: paymentId, paid_at: new Date().toISOString() }).eq("order_id", orderId).eq("status", "created").select("order_id"));
    if (flipped?.length) {
      const added = await admin.rpc(pay.kind === "tutor" ? "add_tutor_credits" : "add_ai_credits", { p_user: pay.user_id, p_n: pay.credits });
      if (added.error) {
        must(await admin.from("payments").update({ status: "created", payment_id: null, paid_at: null }).eq("order_id", orderId).select("order_id"));
        must(added);
      }
    }
  }
  return await creditsOf(pay.user_id);
}

// Razorpay's plan for a price (made on first use, and again if the price changes)
async function razorpayPlan(p: Price): Promise<string | null> {
  const key = planKey(p.months), amount = Math.round(p.inr * 100);
  const { data: row } = await admin.from("billing_plans").select("razorpay_plan_id,amount").eq("plan_key", key).maybeSingle();
  if (row && row.amount === amount) return row.razorpay_plan_id;
  const yearly = p.months % 12 === 0;
  const { ok, j } = await rzp("POST", "/plans", {
    period: yearly ? "yearly" : "monthly",
    interval: yearly ? p.months / 12 : p.months,
    item: { name: `DeepKids membership, ${periodName(p.months)}`, amount, currency: "INR" },
  });
  if (!ok || !j?.id) return null;
  await admin.from("billing_plans").upsert({ plan_key: key, months: p.months, amount, razorpay_plan_id: j.id, updated_at: new Date().toISOString() });
  return j.id;
}

// What Razorpay says about a subscription becomes the family's row and its access. Access only ever moves forward here;
// when a subscription ends, the family keeps what it paid for until then.
async function applySub(userId: string, e: { status: string; current_end?: number | null; start_at?: number | null; charge_at?: number | null }) {
  const end = iso(e.current_end);
  must(await admin.from("subscriptions").update({ status: e.status, ...(end ? { current_end: end } : {}), updated_at: new Date().toISOString() }).eq("user_id", userId));
  let until: number | null = null;
  if (e.status === "active" && e.current_end) until = e.current_end * 1000 + GRACE_MS;
  else if (e.status === "authenticated" && (e.start_at || e.charge_at)) until = ((e.start_at ?? e.charge_at) as number) * 1000 + GRACE_MS;
  if (until) {
    const cur = (await planOf(userId)).valid_until;
    if (!cur || new Date(cur).getTime() < until) must(await admin.from("plans").update({ plan: "member", valid_until: new Date(until).toISOString(), updated_at: new Date().toISOString() }).eq("user_id", userId));
  }
}
async function syncSub(userId: string, subId: string) {
  const { ok, j } = await rzp("GET", `/subscriptions/${subId}`);
  if (ok && j?.status) await applySub(userId, j);
}

// A new Razorpay subscription for a price, and what the checkout window needs to open it. replaces = the subscription it takes over from.
async function newSubscription(user: { id: string; email?: string | null; user_metadata?: Record<string, string> }, price: Price, planId: string, start_at?: number, replaces?: string) {
  const { ok, j } = await rzp("POST", "/subscriptions", { plan_id: planId, total_count: Math.max(1, Math.floor(120 / price.months)), customer_notify: 1, ...(start_at ? { start_at } : {}), notes: { user_id: user.id, product: "DeepKids membership", plan_key: planKey(price.months), ...(replaces ? { replaces } : {}) } });
  if (!ok || !j?.id) return null;
  return { id: j.id as string, checkout: { key_id: KEY_ID, subscription_id: j.id, what: `DeepKids membership, ${periodName(price.months)}`, free_until: start_at ? new Date(start_at * 1000).toISOString() : null, email: user.email ?? "", name: user.user_metadata?.full_name ?? "" } };
}

const stop = (subId: string, atEnd: boolean) => rzp("POST", `/subscriptions/${subId}/cancel`, { cancel_at_cycle_end: atEnd ? 1 : 0 });
const LIVE = ["active", "authenticated", "pending"];

// A switch is confirmed: the new subscription becomes the family's and the old one is stopped, at the end of its paid period
// (or at once if nothing was charged yet). If the old one cannot be stopped, the new one is too, so nobody is charged twice.
// The app and the webhook can both come here at once: only the one that changes the row goes on to stop the old one.
async function adoptSwitch(userId: string, cur: Sub, j: RzpSub) {
  const mine = (from: string, to: string, plan_key: string) =>
    admin.from("subscriptions").update({ razorpay_subscription_id: to, plan_key, cancel_at_period_end: false }).eq("user_id", userId).eq("razorpay_subscription_id", from).select("user_id");
  if (!must(await mine(cur.razorpay_subscription_id, j.id, j.notes!.plan_key))?.length) return true;
  const stopped = await stop(cur.razorpay_subscription_id, cur.status === "active");
  if (!stopped.ok) {
    await stop(j.id, false);
    must(await mine(j.id, cur.razorpay_subscription_id, cur.plan_key));
    return false;
  }
  await applySub(userId, j);
  return true;
}

// A subscription the family approved that is not the one in its row: a plan switch, or one from an earlier payment window.
// A family has one at a time. It becomes the family's when there is no other live one; else it is stopped. True when it is theirs.
async function claimSub(userId: string, subId: string) {
  const { ok, j } = await rzp("GET", `/subscriptions/${subId}`);
  if (!ok || j?.notes?.user_id !== userId || !["authenticated", "active"].includes(j.status)) return false;
  let cur = await subscriptionOf(userId);
  if (cur?.razorpay_subscription_id === subId) return true;
  if (cur && LIVE.includes(cur.status) && j.notes.replaces === cur.razorpay_subscription_id) return await adoptSwitch(userId, cur, j);
  // one still waiting for its approval may have been approved a moment ago
  if (cur?.status === "created") {
    await syncSub(userId, cur.razorpay_subscription_id);
    cur = await subscriptionOf(userId);
  }
  if (cur && LIVE.includes(cur.status) && !cur.cancel_at_period_end) {
    await stop(subId, false);
    await emailFounder("DeepKids: a second subscription was stopped", `A family approved two subscriptions. The second was stopped.\nFrom: ${await emailOf(userId)}\nStopped: ${subId} (${j.paid_count ? "it had been charged: please refund it in Razorpay" : "it had not been charged"})\nKept: ${cur.razorpay_subscription_id}`);
    return false;
  }
  if (cur?.status === "created") await stop(cur.razorpay_subscription_id, false);
  must(await admin.from("subscriptions").upsert({ user_id: userId, razorpay_subscription_id: subId, plan_key: j.notes.plan_key, status: j.status, current_end: null, cancel_at_period_end: false, updated_at: new Date().toISOString() }));
  await applySub(userId, j);
  return true;
}

type Sub = { razorpay_subscription_id: string; plan_key: string; status: string; current_end: string | null; cancel_at_period_end: boolean; updated_at: string };
type RzpSub = { id: string; status: string; current_end?: number | null; start_at?: number | null; charge_at?: number | null; notes?: Record<string, string> };
async function subscriptionOf(userId: string): Promise<Sub | null> {
  return must(await admin.from("subscriptions").select("razorpay_subscription_id,plan_key,status,current_end,cancel_at_period_end,updated_at").eq("user_id", userId).maybeSingle());
}

Deno.serve(async (req) => {
  try {
    return await handle(req);
  } catch (e) {
    console.error("plus:", e instanceof Error ? e.message : e);
    return reply(req, 500, { code: "unavailable", message: "Couldn't reach DeepKids just now. Try again." });
  }
});
async function handle(req: Request): Promise<Response> {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return reply(req, 405, { code: "bad_request" });

  // Razorpay webhook (server to server): verified by its own signature, not by a user's sign-in
  const hookSig = req.headers.get("x-razorpay-signature");
  if (hookSig) {
    const raw = await req.text();
    if (!HOOK_SECRET || !same(await hmacHex(HOOK_SECRET, raw), hookSig)) return reply(req, 401, { code: "bad_signature" });
    const ev = JSON.parse(raw);
    const pay = ev?.payload?.payment?.entity;
    const sub = ev?.payload?.subscription?.entity;
    if ((ev?.event === "payment.captured" || ev?.event === "order.paid") && pay?.order_id) await markPaid(pay.order_id, pay.id);
    if (typeof ev?.event === "string" && ev.event.startsWith("subscription.") && sub?.id) {
      const rowOf = async () => must(await admin.from("subscriptions").select("user_id,plan_key").eq("razorpay_subscription_id", sub.id).maybeSingle());
      let row = await rowOf();
      // approved, but the app was closed before it could tell us, or it came from an earlier payment window
      if (!row && ["subscription.authenticated", "subscription.activated", "subscription.charged"].includes(ev.event) && sub.notes?.user_id && await claimSub(sub.notes.user_id, sub.id)) row = await rowOf();
      if (row) {
        await applySub(row.user_id, sub);
        if (ev.event === "subscription.charged" && pay?.id) {
          const months = Number(String(row.plan_key).replace("m", "")) || 1;
          must(await admin.from("payments").upsert({ order_id: pay.id, user_id: row.user_id, amount: pay.amount, currency: pay.currency ?? "INR", kind: "member", months, status: "paid", payment_id: pay.id, paid_at: new Date().toISOString() }, { ignoreDuplicates: true }));
          await emailFounder("DeepKids: subscription payment received", `Payment received: ${Math.round((pay.amount ?? 0) / 100)} ${pay.currency ?? "INR"}\nFrom: ${await emailOf(row.user_id)}\nPlan: ${row.plan_key}`);
        }
      }
    }
    return reply(req, 200, { ok: true });
  }

  // what a plan costs is public: a family trying the app sees it before signing in (no user, no data)
  const peek = await req.clone().json().catch(() => ({}));
  if (peek?.action === "plans") return reply(req, 200, { prices: prices(), packs: packs(), tutor_packs: tutorPacks(), trial_days: TRIAL_DAYS });

  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  const { data: who } = await admin.auth.getUser(jwt);
  const user = who?.user;
  if (!user) return reply(req, 401, { code: "not_granted", message: "Please sign in again." });

  let body: { action?: string; months?: number; credits?: number; razorpay_payment_id?: string; razorpay_subscription_id?: string; razorpay_order_id?: string; razorpay_signature?: string; kind?: string };
  try { body = await req.json(); } catch { return reply(req, 400, { code: "bad_request" }); }
  const ready = !!(KEY_ID && KEY_SECRET);

  if (body.action === "status") {
    let sub = await subscriptionOf(user.id);
    // if the webhook is late, ask Razorpay when a period is about to end (or has), at most every half hour
    if (ready && sub && [...LIVE, "created"].includes(sub.status)) {
      const soon = !sub.current_end || new Date(sub.current_end).getTime() - Date.now() < 3 * 86400000;
      if (soon && Date.now() - new Date(sub.updated_at).getTime() > 30 * 60000) { await syncSub(user.id, sub.razorpay_subscription_id); sub = await subscriptionOf(user.id); }
    }
    const { data: history } = await admin.from("payments").select("order_id,amount,kind,months,credits,paid_at").eq("user_id", user.id).eq("status", "paid").order("paid_at", { ascending: false }).limit(12);
    const price = sub ? prices().find((p) => planKey(p.months) === sub!.plan_key) : null;
    return reply(req, 200, {
      ...(await planOf(user.id)),
      credits: await creditsOf(user.id),
      tutor_credits: await tutorCreditsOf(user.id),
      prices: prices(), packs: packs(), tutor_packs: tutorPacks(),
      payments: ready && (prices().length > 0 || packs().length > 0),
      subscription: sub ? { status: sub.status, months: price?.months ?? Number(String(sub.plan_key).replace("m", "")), inr: price?.inr ?? null, current_end: sub.current_end, cancel_at_period_end: sub.cancel_at_period_end } : null,
      history: history ?? [],
    });
  }

  // AI credits: a one-off order. The pack is looked up here by size, so the app can never name its own price.
  if (body.action === "order") {
    if (!ready) return reply(req, 503, { code: "unavailable", message: "Payments aren't set up yet." });
    const tutor = body.kind === "tutor";
    const sold = tutor ? tutorPacks() : packs();
    const pack = sold.find((p) => p.credits === body.credits) ?? sold[0];
    if (!pack) return reply(req, 503, { code: "unavailable", message: "This isn't open for sale yet." });
    const amount = Math.round(pack.inr * 100);
    const { ok, j: order } = await rzp("POST", "/orders", { amount, currency: "INR", receipt: `dk_${user.id.slice(0, 8)}_${Date.now()}`, notes: { user_id: user.id, kind: tutor ? "tutor" : "ai", product: "DeepKids", what: `${pack.credits} ${tutor ? "AI Tutor" : "AI"} credits` } });
    if (!ok || !order?.id) return reply(req, 502, { code: "unavailable", message: "Couldn't start the payment. Try again." });
    // without our own note of the order, a payment for it could not be turned into credits: do not open the payment window
    must(await admin.from("payments").insert({ order_id: order.id, user_id: user.id, amount, currency: "INR", kind: tutor ? "tutor" : "ai", months: 0, credits: pack.credits }));
    return reply(req, 200, { key_id: KEY_ID, order_id: order.id, amount, currency: "INR", what: `${pack.credits} ${tutor ? "AI Tutor" : "AI"} credits`, email: user.email ?? "", name: user.user_metadata?.full_name ?? "" });
  }

  if (body.action === "verify") {
    const { razorpay_order_id: o, razorpay_payment_id: p, razorpay_signature: s } = body;
    if (!o || !p || !s || !KEY_SECRET) return reply(req, 400, { code: "bad_request" });
    const pay = must(await admin.from("payments").select("user_id,kind").eq("order_id", o).maybeSingle());
    if (!pay || pay.user_id !== user.id) return reply(req, 404, { code: "not_found" });
    if (!same(await hmacHex(KEY_SECRET, `${o}|${p}`), s)) return reply(req, 400, { code: "bad_signature", message: "We couldn't confirm that payment." });
    await markPaid(o, p);
    await emailFounder(`DeepKids: ${pay.kind === "tutor" ? "AI Tutor" : "AI"} credits bought`, `A family bought ${pay.kind === "tutor" ? "AI Tutor" : "AI"} credits.\nFrom: ${user.email ?? user.id}\nPayment: ${p}`);
    return reply(req, 200, { ...(await planOf(user.id)), credits: await creditsOf(user.id), tutor_credits: await tutorCreditsOf(user.id) });
  }

  // Membership: start a subscription. During the free week nothing is charged until the week ends.
  if (body.action === "subscribe") {
    if (!ready) return reply(req, 503, { code: "unavailable", message: "Payments aren't set up yet." });
    const price = prices().find((p) => p.months === body.months);
    if (!price) return reply(req, 400, { code: "bad_request", message: "That plan isn't available." });
    let cur = await subscriptionOf(user.id);
    // one that was started and not finished may have been approved since: ask Razorpay
    if (cur?.status === "created") {
      await syncSub(user.id, cur.razorpay_subscription_id);
      cur = await subscriptionOf(user.id);
    }
    if (cur && ["active", "authenticated"].includes(cur.status) && !cur.cancel_at_period_end) return reply(req, 409, { code: "already", message: "You already have a subscription." });
    const planId = await razorpayPlan(price);
    if (!planId) return reply(req, 502, { code: "unavailable", message: "Couldn't set up the plan. Try again." });
    // the one before is stopped first, so that only one can ever be charged: an unfinished one, or one whose renewal keeps failing
    // (an unfinished one that cannot be stopped is caught by claimSub if it is approved after all)
    if (cur && ["created", "pending"].includes(cur.status) && !(await stop(cur.razorpay_subscription_id, false)).ok && cur.status === "pending") return reply(req, 502, { code: "unavailable", message: "Couldn't start the subscription. Try again." });
    const p = await planOf(user.id);
    // a period that was paid for ends on its own day, without the days of grace added to it
    const until = (d: string | null) => (d ? new Date(d).getTime() : 0), paid = until(cur?.current_end ?? null);
    const free = Math.max(until(p.trial_ends), paid && until(p.valid_until) <= paid + GRACE_MS ? paid : until(p.valid_until));
    const start_at = free > Date.now() + 30 * 60000 ? Math.floor(free / 1000) : undefined; // charged when the free time ends
    const made = await newSubscription(user, price, planId, start_at);
    if (!made) return reply(req, 502, { code: "unavailable", message: "Couldn't start the subscription. Try again." });
    must(await admin.from("subscriptions").upsert({ user_id: user.id, razorpay_subscription_id: made.id, plan_key: planKey(price.months), status: "created", current_end: null, cancel_at_period_end: false, updated_at: new Date().toISOString() }));
    return reply(req, 200, made.checkout);
  }

  // Membership: switch plan (monthly to yearly). The new one starts the day the current period ends, so nothing is charged twice;
  // the family's row only changes once the new one is confirmed (subscribe_verify), so closing the payment window changes nothing.
  if (body.action === "switch") {
    if (!ready) return reply(req, 503, { code: "unavailable", message: "Payments aren't set up yet." });
    const price = prices().find((p) => p.months === body.months);
    if (!price) return reply(req, 400, { code: "bad_request", message: "That plan isn't available." });
    const cur = await subscriptionOf(user.id);
    if (!cur || !LIVE.includes(cur.status) || cur.cancel_at_period_end) return reply(req, 404, { code: "not_found", message: "There is no subscription to switch." });
    if (cur.plan_key === planKey(price.months)) return reply(req, 409, { code: "already", message: "You already have that plan." });
    const { j: old } = await rzp("GET", `/subscriptions/${cur.razorpay_subscription_id}`);
    const start_at = Number(old?.status === "active" ? old.current_end : old?.start_at ?? old?.charge_at) || 0;
    if (start_at * 1000 < Date.now() + 30 * 60000) return reply(req, 409, { code: "too_soon", message: "Your plan renews very soon. Switch after it renews." });
    const planId = await razorpayPlan(price);
    if (!planId) return reply(req, 502, { code: "unavailable", message: "Couldn't set up the plan. Try again." });
    const made = await newSubscription(user, price, planId, start_at, cur.razorpay_subscription_id);
    if (!made) return reply(req, 502, { code: "unavailable", message: "Couldn't start the subscription. Try again." });
    return reply(req, 200, made.checkout);
  }

  if (body.action === "subscribe_verify") {
    const { razorpay_payment_id: p, razorpay_subscription_id: s, razorpay_signature: sig } = body;
    if (!p || !s || !sig || !KEY_SECRET) return reply(req, 400, { code: "bad_request" });
    const cur = await subscriptionOf(user.id);
    if (!cur) return reply(req, 404, { code: "not_found" });
    if (!same(await hmacHex(KEY_SECRET, `${p}|${s}`), sig)) return reply(req, 400, { code: "bad_signature", message: "We couldn't confirm that payment." });
    if (cur.razorpay_subscription_id === s) await syncSub(user.id, s);
    else if (!(await claimSub(user.id, s))) return reply(req, 502, { code: "unavailable", message: "You already have a subscription, so this one was stopped." });
    await emailFounder("DeepKids: new subscription", `A family subscribed.\nFrom: ${user.email ?? user.id}\nPlan: ${cur.plan_key}\nSubscription: ${s}`);
    return reply(req, 200, { ...(await planOf(user.id)), credits: await creditsOf(user.id) });
  }

  // Cancel: the family keeps what it has paid for until the period ends. Before the first charge, it just stops.
  if (body.action === "cancel") {
    if (!ready) return reply(req, 503, { code: "unavailable", message: "Payments aren't set up yet." });
    let cur = await subscriptionOf(user.id);
    // the first charge may have been taken minutes ago: ask Razorpay, so that what was paid for is kept
    if (cur && [...LIVE, "created"].includes(cur.status)) {
      await syncSub(user.id, cur.razorpay_subscription_id);
      cur = await subscriptionOf(user.id);
    }
    if (!cur || ![...LIVE, "created"].includes(cur.status)) return reply(req, 404, { code: "not_found", message: "There is no subscription to cancel." });
    const atEnd = cur.status === "active";
    const { j: was } = atEnd ? { j: null } : await rzp("GET", `/subscriptions/${cur.razorpay_subscription_id}`);
    if (!(await stop(cur.razorpay_subscription_id, atEnd)).ok) return reply(req, 502, { code: "unavailable", message: "Couldn't cancel just now. Try again." });
    must(await admin.from("subscriptions").update(atEnd ? { cancel_at_period_end: true, updated_at: new Date().toISOString() } : { status: "cancelled", updated_at: new Date().toISOString() }).eq("user_id", user.id));
    // never charged: the free time ends when it would have, without the days of grace a renewal gets
    if (cur.status === "authenticated" && was?.start_at) must(await admin.from("plans").update({ valid_until: iso(was.start_at) }).eq("user_id", user.id).gt("valid_until", iso(was.start_at)!));
    await emailFounder("DeepKids: subscription cancelled", `A family cancelled.\nFrom: ${user.email ?? user.id}\n${atEnd ? "They keep access until the period ends." : "It had not been charged yet."}`);
    return reply(req, 200, { ok: true, ...(await planOf(user.id)) });
  }

  return reply(req, 400, { code: "bad_request" });
}
