// DeepKids: what a thing the family owns is (a game, a book, a kit), found on the web with Brave Search.
// No AI. The app sends { q }; this answers { title, snippet, link, site } for the best page, or { none: true }.
// Only signed-in families may ask. Each answer is kept (table item_lookups) so the same name is searched once, and
// at most DAILY_NEW new searches are made a day, so the free allowance is never passed.
// Secrets (Supabase dashboard -> Edge Functions -> Secrets): BRAVE_SEARCH_KEY. Optional: DAILY_NEW, ALLOWED_ORIGINS
import { createClient } from "npm:@supabase/supabase-js@2.118.0";

const DAILY_NEW = Number(Deno.env.get("DAILY_NEW") ?? "60");
const ORIGINS = (Deno.env.get("ALLOWED_ORIGINS") ?? "https://app.deepkids.in,https://deepkids.in,http://localhost:8788").split(",").map((s) => s.trim());
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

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

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return reply(req, 405, { code: "bad_request", message: "POST only" });
  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  const { data: who } = await admin.auth.getUser(jwt);
  if (!who?.user) return reply(req, 401, { code: "not_granted", message: "Please sign in again." });

  const { q } = await req.json().catch(() => ({}));
  const key = String(q ?? "").toLowerCase().replace(/\s+/g, " ").trim().slice(0, 80);
  if (key.length < 3) return reply(req, 400, { code: "bad_request", message: "Nothing to look up" });

  const { data: hit } = await admin.from("item_lookups").select("result").eq("q", key).maybeSingle();
  if (hit) return reply(req, 200, hit.result);

  const day = new Date().toISOString().slice(0, 10);
  const { count } = await admin.from("item_lookups").select("q", { count: "exact", head: true }).gte("created_at", day);
  const apiKey = Deno.env.get("BRAVE_SEARCH_KEY");
  if (!apiKey || (count ?? 0) >= DAILY_NEW) return reply(req, 200, { none: true });

  const r = await fetch(`https://api.search.brave.com/res/v1/web/search?count=3&safesearch=strict&q=${encodeURIComponent(key)}`, {
    headers: { accept: "application/json", "x-subscription-token": apiKey },
  });
  if (!r.ok) return reply(req, 200, { none: true });
  const j = await r.json().catch(() => ({}));
  const clean = (t: unknown) => String(t ?? "").replace(/<[^>]*>/g, "").replace(/\s+/g, " ").trim();
  // only a page that mentions every word of the name counts (not the kind of thing, "game" or "book")
  const words = key.split(" ").filter((w) => w.length > 2 && w !== "game" && w !== "book");
  const top = (j.web?.results ?? []).find((i: { title?: string; description?: string }) => {
    const text = (clean(i.title) + " " + clean(i.description)).toLowerCase();
    return clean(i.description).length > 40 && words.every((w) => text.includes(w));
  });
  const result = top
    ? { title: clean(top.title).slice(0, 120), snippet: clean(top.description).slice(0, 280), link: String(top.url ?? ""), site: String(top.meta_url?.hostname ?? "") }
    : { none: true };
  await admin.from("item_lookups").upsert({ q: key, result });
  return reply(req, 200, result);
});
