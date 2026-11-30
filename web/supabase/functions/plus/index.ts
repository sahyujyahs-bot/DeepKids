// DeepKids membership and AI top-ups: a free week on a family's first visit, then paid membership by the month (or more),
// and AI credits bought in packs. Prices, Razorpay orders, payment checks, and the Razorpay webhook.
// Secrets (Supabase -> Edge Functions -> Secrets):
//   RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET      from Razorpay Dashboard -> Account & Settings -> API Keys (test keys first)
//   MEMBER_PRICES JSON, e.g. [{"months":1,"inr":199},{"months":12,"inr":1999}]   (PLUS_PRICES still works as the old name)
//   AI_PACKS      JSON, e.g. [{"credits":100,"inr":99},{"credits":300,"inr":249}]   one credit = one Claude call
//   TRIAL_DAYS    free days before membership is needed (default 7)
//   RAZORPAY_WEBHOOK_SECRET   optional, only if you add the webhook (then turn OFF "Enforce JWT verification" for this function)
//   ALLOWED_ORIGINS optional, default https://app.deepkids.in
import { createClient } from "npm:@supabase/supabase-js@2.118.0";

const KEY_ID = Deno.env.get("RAZORPAY_KEY_ID") ?? "";
const KEY_SECRET = Deno.env.get("RAZORPAY_KEY_SECRET") ?? "";
const HOOK_SECRET = Deno.env.get("RAZORPAY_WEBHOOK_SECRET") ?? "";
const ORIGINS = (Deno.env.get("ALLOWED_ORIGINS") ?? "https://app.deepkids.in,https://deepkids.in,http://localhost:8788").split(",").map((s) => s.trim());
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

const TRIAL_DAYS = Number(Deno.env.get("TRIAL_DAYS") ?? "7");
type Price = { months: number; inr: number };
type Pack = { credits: number; inr: number };
const list = (name: string) => {
  try { const p = JSON.parse(Deno.env.get(name) ?? "[]"); return Array.isArray(p) ? p : []; } catch { return []; }
};
const prices = (): Price[] =>
  (list("MEMBER_PRICES").length ? list("MEMBER_PRICES") : list("PLUS_PRICES")).filter((x) => Number.isInteger(x.months) && x.months > 0 && x.months <= 24 && Number(x.inr) >= 1);
const packs = (): Pack[] => list("AI_PACKS").filter((x) => Number.isInteger(x.credits) && x.credits > 0 && x.credits <= 5000 && Number(x.inr) >= 1);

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

// The family's membership: the free week starts on its first visit (set here, on the server, so it can't be changed from the app)
async function planOf(userId: string) {
  let { data } = await admin.from("plans").select("valid_until,trial_ends").eq("user_id", userId).maybeSingle();
  if (!data) {
    const trial_ends = new Date(Date.now() + TRIAL_DAYS * 86400000).toISOString();
    await admin.from("plans").upsert({ user_id: userId, plan: "trial", trial_ends, updated_at: new Date().toISOString() }, { ignoreDuplicates: true });
    ({ data } = await admin.from("plans").select("valid_until,trial_ends").eq("user_id", userId).maybeSingle());
  }
  return { valid_until: data?.valid_until ?? null, trial_ends: data?.trial_ends ?? null };
}
async function creditsOf(userId: string) {
  const { data } = await admin.from("ai_credits").select("credits").eq("user_id", userId).maybeSingle();
  return data?.credits ?? 0;
}

// Mark an order paid once: membership is extended from today (or from its current end date); an AI pack adds its credits
async function markPaid(orderId: string, paymentId: string) {
  const { data: pay } = await admin.from("payments").select("*").eq("order_id", orderId).maybeSingle();
  if (!pay) return null;
  const done = async () => ({ ...(await planOf(pay.user_id)), credits: await creditsOf(pay.user_id) });
  if (pay.status === "paid") return await done();
  // only the call that flips created -> paid goes on to give what was bought, so a webhook and a verify never give it twice
  const { data: flipped } = await admin.from("payments").update({ status: "paid", payment_id: paymentId, paid_at: new Date().toISOString() }).eq("order_id", orderId).eq("status", "created").select("order_id");
  if (!flipped?.length) return await done();
  if (pay.kind === "ai") await admin.rpc("add_ai_credits", { p_user: pay.user_id, p_n: pay.credits });
  else {
    const cur = (await planOf(pay.user_id)).valid_until;
    const from = cur && new Date(cur) > new Date() ? new Date(cur) : new Date();
    const until = new Date(from);
    until.setMonth(until.getMonth() + pay.months);
    await admin.from("plans").update({ plan: "member", valid_until: until.toISOString(), updated_at: new Date().toISOString() }).eq("user_id", pay.user_id);
  }
  return await done();
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return reply(req, 405, { code: "bad_request" });

  // Razorpay webhook (server to server): verified by its own signature, not by a user's sign-in
  const hookSig = req.headers.get("x-razorpay-signature");
  if (hookSig) {
    const raw = await req.text();
    if (!HOOK_SECRET || !same(await hmacHex(HOOK_SECRET, raw), hookSig)) return reply(req, 401, { code: "bad_signature" });
    const ev = JSON.parse(raw);
    const p = ev?.payload?.payment?.entity;
    if ((ev?.event === "payment.captured" || ev?.event === "order.paid") && p?.order_id) await markPaid(p.order_id, p.id);
    return reply(req, 200, { ok: true });
  }

  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  const { data: who } = await admin.auth.getUser(jwt);
  const user = who?.user;
  if (!user) return reply(req, 401, { code: "not_granted", message: "Please sign in again." });

  let body: { action?: string; kind?: string; months?: number; credits?: number; razorpay_order_id?: string; razorpay_payment_id?: string; razorpay_signature?: string };
  try { body = await req.json(); } catch { return reply(req, 400, { code: "bad_request" }); }

  if (body.action === "status") {
    return reply(req, 200, { ...(await planOf(user.id)), credits: await creditsOf(user.id), prices: prices(), packs: packs(), payments: !!(KEY_ID && KEY_SECRET && (prices().length || packs().length)) });
  }

  if (body.action === "order") {
    if (!KEY_ID || !KEY_SECRET) return reply(req, 503, { code: "unavailable", message: "Payments aren't set up yet." });
    // what is being bought is looked up here, by kind and size, so the app can never name its own price
    const ai = body.kind === "ai";
    const item = ai ? packs().find((p) => p.credits === body.credits) ?? packs()[0] : prices().find((p) => p.months === body.months) ?? prices()[0];
    if (!item) return reply(req, 503, { code: "unavailable", message: "This isn't open for sale yet." });
    const amount = Math.round(item.inr * 100);
    const what = ai ? `${(item as Pack).credits} AI credits` : `${(item as Price).months} month${(item as Price).months > 1 ? "s" : ""} of membership`;
    const r = await fetch("https://api.razorpay.com/v1/orders", {
      method: "POST",
      headers: { "content-type": "application/json", authorization: "Basic " + btoa(`${KEY_ID}:${KEY_SECRET}`) },
      body: JSON.stringify({ amount, currency: "INR", receipt: `dk_${user.id.slice(0, 8)}_${Date.now()}`, notes: { user_id: user.id, kind: ai ? "ai" : "member", product: "DeepKids", what } }),
    });
    const order = await r.json().catch(() => null);
    if (!r.ok || !order?.id) return reply(req, 502, { code: "unavailable", message: "Couldn't start the payment. Try again." });
    await admin.from("payments").insert({ order_id: order.id, user_id: user.id, amount, currency: "INR", kind: ai ? "ai" : "member", months: ai ? 0 : (item as Price).months, credits: ai ? (item as Pack).credits : null });
    return reply(req, 200, { key_id: KEY_ID, order_id: order.id, amount, currency: "INR", what, email: user.email ?? "", name: user.user_metadata?.full_name ?? "" });
  }

  if (body.action === "verify") {
    const { razorpay_order_id: o, razorpay_payment_id: p, razorpay_signature: s } = body;
    if (!o || !p || !s || !KEY_SECRET) return reply(req, 400, { code: "bad_request" });
    const { data: pay } = await admin.from("payments").select("user_id").eq("order_id", o).maybeSingle();
    if (!pay || pay.user_id !== user.id) return reply(req, 404, { code: "not_found" });
    if (!same(await hmacHex(KEY_SECRET, `${o}|${p}`), s)) return reply(req, 400, { code: "bad_signature", message: "We couldn't confirm that payment." });
    return reply(req, 200, await markPaid(o, p));
  }

  return reply(req, 400, { code: "bad_request" });
});
