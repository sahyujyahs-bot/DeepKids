// DeepKids: one showcase, for the page app.deepkids.in/show/#<token>. The page sends { token }; this answers with the
// title, the child's name and, for each photo the parent chose, a link that works for one hour.
// Anyone who has the token may read (deploy with "Verify JWT" off); without it nothing can be listed or guessed.
// Only photos in the parent's own folder are ever handed out, whatever the row says.
// Optional secret: ALLOWED_ORIGINS
import { createClient } from "npm:@supabase/supabase-js@2.118.0";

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
  new Response(JSON.stringify(body), { status, headers: { ...cors(req), "content-type": "application/json", "cache-control": "no-store" } });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors(req) });
  if (req.method !== "POST") return reply(req, 405, { error: "method" });
  const { token } = await req.json().catch(() => ({}));
  if (typeof token !== "string" || !/^[A-Za-z0-9_-]{20,40}$/.test(token)) return reply(req, 404, { error: "not_found" });
  const { data: row } = await admin.from("showcases").select("owner,title,child,items").eq("token", token).maybeSingle();
  if (!row) return reply(req, 404, { error: "not_found" });
  const own = (Array.isArray(row.items) ? row.items : [])
    .filter((i: { id?: unknown }) => typeof i?.id === "string" && i.id.startsWith(row.owner + "/") && !i.id.includes(".."))
    .slice(0, 60);
  const { data: signed } = await admin.storage.from("uploads").createSignedUrls(own.map((i: { id: string }) => i.id), 3600);
  const items = own
    .map((i: { id: string; cap?: string }, n: number) => ({ url: signed?.[n]?.signedUrl ?? "", cap: String(i.cap ?? "") }))
    .filter((i: { url: string }) => i.url);
  return reply(req, 200, { title: row.title, child: row.child ?? "", items });
});
