// DeepKids: IAm's voice. The app sends { text, voice }; this function checks the signed-in family, needs credits, asks Google's
// speech model to say it, charges the family's AI Tutor wallet for the seconds spoken, and returns the sound (a WAV). The child's name is never in the
// text (the app takes it out first).
// Secret (Supabase dashboard -> Edge Functions -> Secrets): GEMINI_API_KEY. Optional: SPEAK_MODEL, SPEAK_VOICE, SPEAK_DAILY,
// VOICE_USD_PER_M (Google's Lite price for a million seconds-of-sound tokens: 6 until 2026-12-31, 12 after; the higher one is used so a credit never costs more than it pays), USD_INR, INR_PER_CREDIT
import { createClient } from "npm:@supabase/supabase-js@2.118.0";

const MODEL = Deno.env.get("SPEAK_MODEL") ?? "gemini-3.8-flash-lite-tts";
// IAm is a man: the deeper, firmer voices of Google's set
const VOICES = ["Charon", "Orus", "Alnilam", "Algenib", "Gacrux", "Rasalgethi", "Sadaltager", "Fenrir", "Puck", "Iapetus", "Umbriel", "Enceladus", "Schedar", "Achird", "Zubenelgenubi", "Sadachbia"];
const VOICE = Deno.env.get("SPEAK_VOICE") ?? "Charon";
const DAILY = Number(Deno.env.get("SPEAK_DAILY") ?? "1500");
// one credit pays for this many seconds of sound: Google charges 25 tokens a second
const USD_INR = Number(Deno.env.get("USD_INR") ?? "90");
const INR_PER_CREDIT = Number(Deno.env.get("INR_PER_CREDIT") ?? "2");
const USD_PER_M = Number(Deno.env.get("VOICE_USD_PER_M") ?? "12");
const SECS_PER_CREDIT = INR_PER_CREDIT / (25 * USD_PER_M / 1e6 * USD_INR);
const ORIGINS = (Deno.env.get("ALLOWED_ORIGINS") ?? "https://app.deepkids.in,https://deepkids.in,http://localhost:8788").split(",").map((s) => s.trim());
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

function cors(req: Request) {
  const o = req.headers.get("origin") ?? "";
  return {
    "access-control-allow-origin": ORIGINS.includes(o) ? o : ORIGINS[0],
    "access-control-allow-headers": "authorization, apikey, content-type",
    "access-control-allow-methods": "POST, OPTIONS",
    "access-control-expose-headers": "x-credits",
    "vary": "origin",
  };
}
const fail = (req: Request, status: number, code: string, message: string) =>
  new Response(JSON.stringify({ code, message }), { status, headers: { ...cors(req), "content-type": "application/json" } });

// Google answers with raw 16-bit sound at 24,000 a second (or a finished WAV); a browser needs the WAV header
function wav(pcm: Uint8Array, rate = 24000): Uint8Array {
  const h = new DataView(new ArrayBuffer(44));
  const s = (o: number, t: string) => [...t].forEach((c, i) => h.setUint8(o + i, c.charCodeAt(0)));
  s(0, "RIFF"); h.setUint32(4, 36 + pcm.length, true); s(8, "WAVE"); s(12, "fmt ");
  h.setUint32(16, 16, true); h.setUint16(20, 1, true); h.setUint16(22, 1, true); h.setUint32(24, rate, true);
  h.setUint32(28, rate * 2, true); h.setUint16(32, 2, true); h.setUint16(34, 16, true); s(36, "data"); h.setUint32(40, pcm.length, true);
  const out = new Uint8Array(44 + pcm.length);
  out.set(new Uint8Array(h.buffer)); out.set(pcm, 44);
  return out;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return fail(req, 405, "bad_request", "POST only");
  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  const { data: who } = await admin.auth.getUser(jwt);
  const user = who?.user;
  if (!user) return fail(req, 401, "not_granted", "Please sign in again.");
  let body: { text?: string; voice?: string };
  try { body = await req.json(); } catch { return fail(req, 400, "bad_request", "Bad JSON"); }
  const text = String(body.text ?? "").replace(/\s+/g, " ").trim();
  if (!text || text.length > 700) return fail(req, 400, "bad_request", "Nothing to say, or too long");
  const voice = VOICES.includes(String(body.voice)) ? String(body.voice) : VOICE;
  const key = Deno.env.get("GEMINI_API_KEY");
  if (!key) return fail(req, 500, "unavailable", "The voice isn't set up.");

  // the voice is paid for from the AI Tutor wallet: none left, no voice
  const { data: cr } = await admin.from("tutor_credits").select("credits").eq("user_id", user.id).maybeSingle();
  if (!cr || cr.credits <= 0) return fail(req, 402, "needs_plan", "IAm's voice needs credits.");
  const day = new Date().toISOString().slice(0, 10);
  const { count } = await admin.from("ai_ledger").select("id", { count: "exact", head: true }).eq("user_id", user.id).eq("kind", "voice").gte("at", day + "T00:00:00Z");
  if ((count ?? 0) >= DAILY) return fail(req, 429, "rate_limited", "IAm's voice is resting for today.");

  try {
    const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent`, {
      method: "POST",
      headers: { "content-type": "application/json", "x-goog-api-key": key },
      body: JSON.stringify({
        contents: [{ parts: [{ text }] }],
        generationConfig: { responseModalities: ["AUDIO"], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: voice } } } },
      }),
    });
    if (!r.ok) return fail(req, r.status === 429 ? 429 : 502, "unavailable", "The voice didn't answer.");
    const j = await r.json();
    const part = j?.candidates?.[0]?.content?.parts?.find((p: { inlineData?: unknown }) => p.inlineData)?.inlineData as { data: string; mimeType?: string } | undefined;
    if (!part?.data) return fail(req, 502, "unavailable", "The voice didn't answer.");
    const bytes = Uint8Array.from(atob(part.data), (c) => c.charCodeAt(0));
    const sound = /wav|wave/i.test(part.mimeType ?? "") || String.fromCharCode(...bytes.slice(0, 4)) === "RIFF" ? bytes : wav(bytes);
    // charge the seconds spoken: a credit covers many, so the part of a credit not yet charged is kept (charge_tutor)
    const secs = Math.max(0, (sound.length - 44) / 48000);
    const { data: left } = await admin.rpc("charge_tutor", { p_user: user.id, p_amt: secs / SECS_PER_CREDIT });
    // only that a voice was used and what it cost, never the words
    await admin.from("ai_ledger").insert({ user_id: user.id, kind: "voice", place: "speak", credits: Math.round(secs / SECS_PER_CREDIT * 100) / 100, in_tokens: text.length, out_tokens: Math.round(secs * 25), model: MODEL }).then(() => {}, () => {});
    return new Response(sound, { headers: { ...cors(req), "content-type": "audio/wav", "cache-control": "no-store", "x-credits": String(left ?? "") } });
  } catch (_e) {
    return fail(req, 502, "unavailable", "The voice didn't answer.");
  }
});
