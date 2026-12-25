// DeepKids: Claude for the website.
// The app sends { input, images, docs, tier } (docs: PDFs, such as a family's own book); this function checks the signed-in parent, applies a daily limit,
// calls Claude with the server's API key, and returns { text, json }.
// Secrets (Supabase dashboard -> Edge Functions -> Secrets): ANTHROPIC_API_KEY
// REQUIRE_PLUS (default "true"): Claude needs AI credits (bought as top-up packs); each call takes one, and a call that gets no answer (it failed,
//   Claude refused, or the answer was empty) costs the family nothing; refusals are counted in ai_ledger as kind "refused"
// The app asks for a tier; each tier uses the cheapest model that does that job well:
//   quick   (sorting what a parent typed, tagging photos, filing the home shelf)  Claude Haiku 5.5
//   default (questions in a unit, checking work, writing quizzes and topics)      Claude Sonnet 5.5
//   complex (the entrance-test paper)                                              Claude Opus 5.5
// Optional: MODEL_QUICK, MODEL_DEFAULT, MODEL_COMPLEX to change a tier's model, DAILY_CALLS (default 80),
//   ALLOWED_ORIGINS, INVITE_ONLY ("true" to require public.invites)
import Anthropic from "npm:@anthropic-ai/sdk@1.1.0";
import { createClient } from "npm:@supabase/supabase-js@2.118.0";

const MODELS: Record<string, string> = {
  quick: Deno.env.get("MODEL_QUICK") ?? "claude-haiku-5-5",
  default: Deno.env.get("MODEL_DEFAULT") ?? "claude-sonnet-5-5",
  complex: Deno.env.get("MODEL_COMPLEX") ?? "claude-opus-5-5",
};
// One credit pays for about INR_PER_CREDIT rupees of Claude cost, so a long answer or a PDF takes more than one credit and a pack can
// never sell below cost. Prices are USD per million tokens (input, output); an unknown model is priced as Sonnet.
const USD_INR = Number(Deno.env.get("USD_INR") ?? "90");
const INR_PER_CREDIT = Number(Deno.env.get("INR_PER_CREDIT") ?? "2");
const PRICE: Record<string, [number, number]> = { "claude-haiku-5-5": [0.1, 0.5], "claude-sonnet-5-5": [2, 10], "claude-sonnet-5": [2, 10], "claude-opus-5-5": [4, 20] };
// what a call really costs, in credits (a part of one is fine: the tutor is charged this)
function costIn(model: string, inTok: number, outTok: number) {
  let [i, o] = PRICE[model] ?? [2, 10];
  if (model === "claude-haiku-5-5" && inTok > 100000) [i, o] = [0.5, 2.5];
  return ((inTok * i + outTok * o) / 1e6 * USD_INR) / INR_PER_CREDIT;
}
// other AI is sold in whole credits, at least one
export const creditsFor = (model: string, inTok: number, outTok: number) => Math.max(1, Math.ceil(costIn(model, inTok, outTok)));
const DAILY_CALLS = Number(Deno.env.get("DAILY_CALLS") ?? "80");
// IAm teaching a unit by talking is many short turns, so it has its own daily count and never uses up the 80 above
const TUTOR_DAILY_CALLS = Number(Deno.env.get("TUTOR_DAILY_CALLS") ?? "400");
const ORIGINS = (Deno.env.get("ALLOWED_ORIGINS") ?? "https://app.deepkids.in,https://deepkids.in,http://localhost:8788").split(",").map((s) => s.trim());
const INVITE_ONLY = Deno.env.get("INVITE_ONLY") === "true";
const REQUIRE_PLUS = Deno.env.get("REQUIRE_PLUS") !== "false";
const EFFORT: Record<string, "low" | "medium" | "high"> = { quick: "low", default: "medium", complex: "high" };
const anthropic = new Anthropic({ apiKey: Deno.env.get("ANTHROPIC_API_KEY") });
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

function cors(req: Request) {
  const o = req.headers.get("origin") ?? "";
  return {
    "access-control-allow-origin": ORIGINS.includes(o) ? o : ORIGINS[0],
    "access-control-allow-headers": "authorization, apikey, content-type",
    "access-control-allow-methods": "POST, OPTIONS",
    "access-control-max-age": "86400", // the browser remembers the permission check for a day, so each turn skips it
    "vary": "origin",
  };
}
const reply = (req: Request, status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors(req), "content-type": "application/json" } });

// The app's prompts ask for "only JSON"; take the first complete JSON value in the text.
export function extractJson(text: string): unknown {
  const t = text.replace(/^```(?:json)?\s*/i, "").replace(/```\s*$/, "").trim();
  try { return JSON.parse(t); } catch { /* fall through */ }
  const start = t.search(/[\[{]/);
  if (start < 0) return null;
  const open = t[start], close = open === "{" ? "}" : "]";
  let depth = 0, inStr = false, esc = false;
  for (let i = start; i < t.length; i++) {
    const c = t[i];
    if (inStr) { if (esc) esc = false; else if (c === "\\") esc = true; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true;
    else if (c === open) depth++;
    else if (c === close && --depth === 0) { try { return JSON.parse(t.slice(start, i + 1)); } catch { return null; } }
  }
  return null;
}

type Img = { media_type: string; data: string };
const MAX_DOC_B64 = 14_000_000; // about 10 MB of PDF
type Turn = { role: "user" | "assistant"; content: string };

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return reply(req, 405, { code: "bad_request", message: "POST only" });

  // Who is asking (the platform verifies the JWT before this runs; we still read the user)
  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  const { data: who } = await admin.auth.getUser(jwt);
  const user = who?.user;
  if (!user) return reply(req, 401, { code: "not_granted", message: "Please sign in again." });
  if (INVITE_ONLY) {
    const { data: inv } = await admin.from("invites").select("email").eq("email", (user.email ?? "").toLowerCase()).maybeSingle();
    if (!inv) return reply(req, 403, { code: "not_granted", message: "DeepKids is invite-only for now." });
  }

  let body: { input?: string | Turn[]; context?: string; purpose?: string; stream?: boolean; json?: boolean; images?: Img[]; docs?: Img[]; tier?: string; log?: { kind?: string; question?: string; place?: string } };
  try { body = await req.json(); } catch { return reply(req, 400, { code: "bad_request", message: "Bad JSON" }); }
  const tutor = body.log?.kind === "tutor";

  // Daily limit per family: the tutor's turns are counted from its own saved talks (place "tutor:<unit>"), apart from the rest
  const day = new Date().toISOString().slice(0, 10);
  // the checks do not depend on each other, so they are asked together
  const wallet = tutor ? admin.from("tutor_credits").select("credits").eq("user_id", user.id).maybeSingle() : null;
  const [{ data: use }, counted] = await Promise.all([
    admin.from("ai_usage").select("calls,in_tokens,out_tokens").eq("user_id", user.id).eq("day", day).maybeSingle(),
    tutor ? admin.from("iam_chats").select("id", { count: "exact", head: true }).eq("user_id", user.id).like("place", "tutor:%").gte("created_at", day + "T00:00:00Z") : null,
  ]);
  if (tutor) {
    if ((counted?.count ?? 0) >= TUTOR_DAILY_CALLS) return reply(req, 429, { code: "rate_limited", message: "That's a lot of learning for one day. IAm will be back tomorrow." });
  } else if ((use?.calls ?? 0) >= DAILY_CALLS) return reply(req, 429, { code: "rate_limited", message: "That's a lot for one day. Try again tomorrow." });
  const imgs = (body.images ?? []).slice(0, 8).filter((i) => /^image\/(jpeg|png|webp|gif)$/.test(i.media_type) && typeof i.data === "string");
  const docs = (body.docs ?? []).slice(0, 2).filter((d) => d.media_type === "application/pdf" && typeof d.data === "string" && d.data.length <= MAX_DOC_B64);
  const turns: Turn[] = typeof body.input === "string" ? [{ role: "user", content: body.input }] : (body.input ?? []);
  if (!turns.length || turns[turns.length - 1].role !== "user") return reply(req, 400, { code: "bad_request", message: "Nothing to answer" });
  // text that is the same on every call of a conversation (the tutor's unit) goes first and is kept, so it is read once
  const context = typeof body.context === "string" ? body.context.slice(0, 120000) : "";
  const total = turns.reduce((a, t) => a + String(t.content).length, context.length);
  if (total > 150000) return reply(req, 413, { code: "too_large", message: "Message too long" });

  const messages = turns.map((t, i) => {
    const last = i === turns.length - 1;
    if (!last || !(imgs.length || docs.length)) return { role: t.role, content: String(t.content) };
    return {
      role: t.role,
      content: [
        ...docs.map((d) => ({ type: "document" as const, source: { type: "base64" as const, media_type: "application/pdf" as const, data: d.data } })),
        ...imgs.map((im) => ({ type: "image" as const, source: { type: "base64" as const, media_type: im.media_type as "image/jpeg", data: im.data } })),
        { type: "text" as const, text: String(t.content) },
      ],
    };
  });
  if (context) {
    const last = messages[messages.length - 1] as unknown as { content: unknown };
    const rest = typeof last.content === "string" ? [{ type: "text", text: last.content }] : (last.content as unknown[]);
    last.content = [{ type: "text", text: context, cache_control: { type: "ephemeral" } }, ...rest];
  }
  // the tutor may use the quick or default model only, never the costliest
  const tier = tutor && body.tier === "complex" ? "default" : body.tier ?? "default",
    model = MODELS[tier] ?? MODELS.default;

  // one credit per call, taken now and given back if Claude could not answer. IAm's lessons are paid from the AI Tutor wallet
  // instead, by what each reply really costs after it is written, so they only need the wallet not to be empty.
  let credits: number | null = null;
  if (tutor) {
    const { data: tc } = await wallet!;
    if (REQUIRE_PLUS && (!tc || tc.credits <= 0)) return reply(req, 402, { code: "needs_plan", message: "AI Tutor needs credits. Top up to use it." });
  } else if (REQUIRE_PLUS) {
    const { data: left } = await admin.rpc("use_ai_credit", { p_user: user.id });
    if (left === null || left < 0) return reply(req, 402, { code: "needs_plan", message: "AI needs credits. Top up to use it." });
    credits = left;
  }
  const giveBack = async () => {
    if (tutor || credits === null) return;
    const { data: left } = await admin.rpc("add_ai_credits", { p_user: user.id, p_n: 1 });
    if (typeof left === "number") credits = left;
  };

  try {
    const ask = (m: string) => anthropic.beta.messages.stream({
      model: m,
      max_tokens: tier === "complex" || docs.length ? 32000 : 16000,
      // the tutor thinks a little harder than the other quick jobs
      output_config: { effort: tutor && tier === "quick" ? "medium" : EFFORT[tier] ?? "medium" },
      // Sonnet and Opus can hand a refused or overloaded request to a fallback model; Haiku has no fallback
      ...(m.includes("haiku") ? {} : { betas: ["server-side-fallback-2026-07-01"], fallbacks: "default" }),
      messages,
    });
    type Msg = Awaited<ReturnType<ReturnType<typeof ask>["finalMessage"]>>;
    // what was read and written. Text read from the keep costs a tenth, and text put into it a quarter more, than ordinary input
    const tokens = (msg: Msg) => {
      const u = msg.usage as unknown as { input_tokens?: number; output_tokens?: number; cache_read_input_tokens?: number; cache_creation_input_tokens?: number } | undefined;
      return [Math.round((u?.input_tokens ?? 0) + (u?.cache_creation_input_tokens ?? 0) * 1.25 + (u?.cache_read_input_tokens ?? 0) * 0.1), u?.output_tokens ?? 0];
    };
    // the family's own record of where credits went: what it was for and what it cost, never the words
    const record = (kind: string, msg: Msg, used: number) => {
      const [inTok, outTok] = tokens(msg);
      return admin.from("ai_ledger").insert({ user_id: user.id, kind, place: String(body.log?.place || body.purpose || "").slice(0, 120), credits: used, in_tokens: inTok, out_tokens: outTok, model: String(msg.model) }).then(() => {}, () => {});
    };
    // Claude's answer. A refusal is counted; the quick model has no fallback of its own, so its refusal is asked once more of the
    // default model, unless some of the words have already gone out
    const answer = async (onText?: (d: string) => void) => {
      let sent = false;
      const run = async (m: string) => {
        const stream = ask(m);
        if (onText) stream.on("text", (d: string) => { sent = true; onText(d); });
        const msg = await stream.finalMessage();
        if (msg.stop_reason === "refusal") await record("refused", msg, 0);
        return msg;
      };
      const first = await run(model);
      return first.stop_reason === "refusal" && model.includes("haiku") && !sent ? await run(MODELS.default) : first;
    };
    // everything that happens once Claude has finished: totals, credits, the family's record, the saved talk
    const settle = async (msg: Msg) => {
      const [inTok, outTok] = tokens(msg);
      await admin.from("ai_usage").upsert({
        user_id: user.id, day,
        calls: (use?.calls ?? 0) + (tutor ? 0 : 1),
        in_tokens: (use?.in_tokens ?? 0) + inTok,
        out_tokens: (use?.out_tokens ?? 0) + outTok,
      });
      const refused = msg.stop_reason === "refusal",
        text = refused ? "" : msg.content.filter((b) => b.type === "text").map((b) => (b as { text: string }).text).join("\n").trim(),
        done = { refused, text, truncated: msg.stop_reason === "max_tokens", model: msg.model };
      // no answer, no charge; nor for one that was cut off or garbled when the app asked for JSON, as it can do nothing with it
      const unusable = !!text && body.json === true && extractJson(text) === null;
      if (!text || unusable) { await giveBack(); return { ...done, text: "", unusable, credits }; }
      // the credit taken up front covers a typical answer; a costlier one takes the rest now
      if (tutor) {
        const { data: left } = await admin.rpc("charge_tutor", { p_user: user.id, p_amt: costIn(msg.model, inTok, outTok) });
        if (typeof left === "number") credits = left;
      } else if (credits !== null) {
        const more = creditsFor(msg.model, inTok, outTok) - 1;
        if (more > 0) { const { data: left } = await admin.rpc("take_ai_credits", { p_user: user.id, p_n: more }); if (typeof left === "number") credits = left; }
      }
      await record(tutor ? "tutor" : body.log?.kind === "iam" ? "iam" : "other", msg, tutor ? Math.round(costIn(msg.model, inTok, outTok) * 1000) / 1000 : creditsFor(msg.model, inTok, outTok));
      // IAm conversations are kept for the family (and as totals for DeepKids); a failure to save never stops the answer
      if ((body.log?.kind === "iam" || tutor) && body.log?.question)
        await admin.from("iam_chats").insert({ user_id: user.id, place: String(body.log.place ?? "").slice(0, 200), question: String(body.log.question).slice(0, 2000), answer: text.slice(0, 8000) }).then(() => {}, () => {});
      return { ...done, unusable, credits };
    };
    // IAm's lessons ask for a stream: the words go out as they are written, so he can start talking at once
    if (body.stream && tutor) {
      const enc = new TextEncoder(), line = (o: unknown) => enc.encode(JSON.stringify(o) + "\n");
      return new Response(new ReadableStream({
        async start(ctl) {
          try {
            const r = await settle(await answer((d) => ctl.enqueue(line({ d }))));
            if (r.refused) { ctl.enqueue(line({ error: { code: "refused", message: "Claude couldn't help with that one. Try wording it differently." } })); }
            else ctl.enqueue(line({ done: true, text: r.text, truncated: r.truncated, credits: r.credits }));
          } catch (_e) {
            await giveBack();
            ctl.enqueue(line({ error: { code: "unavailable", message: "Claude didn't answer. Try again." } }));
          }
          ctl.close();
        },
      }), { headers: { ...cors(req), "content-type": "application/x-ndjson", "cache-control": "no-store" } });
    }
    const r = await settle(await answer());
    if (r.refused) return reply(req, 422, { code: "refused", message: "Claude couldn't help with that one, so no credits were used. Try wording it differently.", credits: r.credits });
    if (r.unusable) return reply(req, 422, { code: "invalid_json", message: "The answer came back incomplete, so no credits were used. Try again, with a little less in it.", credits: r.credits });
    return reply(req, 200, { text: r.text, json: extractJson(r.text), truncated: r.truncated, model: r.model, credits: r.credits });
  } catch (e) {
    await giveBack();
    if (e instanceof Anthropic.RateLimitError) return reply(req, 429, { code: "rate_limited", message: "Busy right now. Try again in a minute." });
    if (e instanceof Anthropic.BadRequestError) return reply(req, 400, { code: "bad_request", message: e.message });
    if (e instanceof Anthropic.AuthenticationError) return reply(req, 500, { code: "unavailable", message: "The server's Claude key isn't set up." });
    if (e instanceof Anthropic.APIError) return reply(req, 502, { code: "unavailable", message: "Claude didn't answer. Try again." });
    return reply(req, 500, { code: "unavailable", message: "Something went wrong. Try again." });
  }
});
