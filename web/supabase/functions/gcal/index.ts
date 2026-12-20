// DeepKids: Google Calendar link. A family links its calendar once; Google's long-lasting key for it is kept here (never in the
// browser), and each sync trades it for a short pass, reads the next weeks of events, and sends them to the app. The family allows reading and adding events (calendar.events) and listing calendars.
// The app sends { action: "save", refresh_token } once after Google's consent screen, then { action: "sync", cals, timeMin, timeMax }
// whenever it refreshes, { action: "add", title, date, start, end, days, tz } to put one plan on the calendar, and { action: "unlink" } to stop.
// Secrets (Supabase dashboard -> Edge Functions -> Secrets): GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET, the same OAuth client that
// Google sign-in uses (Google Cloud -> APIs & Services -> Credentials). Google Calendar API must be switched on in that project.
import { createClient } from "npm:@supabase/supabase-js@2.118.0";

const ORIGINS = (Deno.env.get("ALLOWED_ORIGINS") ?? "https://app.deepkids.in,https://deepkids.in,http://localhost:8788").split(",").map((s) => s.trim());
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const API = "https://www.googleapis.com/calendar/v3/";

function cors(req: Request) {
  const o = req.headers.get("origin") ?? "";
  return {
    "access-control-allow-origin": ORIGINS.includes(o) ? o : ORIGINS[0],
    "access-control-allow-headers": "authorization, apikey, content-type",
    "access-control-allow-methods": "POST, OPTIONS",
    "vary": "origin",
  };
}
const send = (req: Request, status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors(req), "content-type": "application/json" } });

// a short pass from the kept key; Google says "invalid_grant" when the family took the access away
async function pass(refresh: string): Promise<string | null> {
  const r = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      client_id: Deno.env.get("GOOGLE_CLIENT_ID") ?? "",
      client_secret: Deno.env.get("GOOGLE_CLIENT_SECRET") ?? "",
      refresh_token: refresh,
      grant_type: "refresh_token",
    }),
  });
  const j = await r.json().catch(() => ({}));
  return r.ok && j.access_token ? j.access_token : null;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return send(req, 405, { code: "bad_request" });
  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  const { data: who } = await admin.auth.getUser(jwt);
  const user = who?.user;
  if (!user) return send(req, 401, { code: "not_granted" });
  let body: {
    action?: string; refresh_token?: string; cals?: string[]; timeMin?: string; timeMax?: string;
    title?: string; date?: string; start?: string; end?: string; days?: number[]; tz?: string;
  };
  try { body = await req.json(); } catch { return send(req, 400, { code: "bad_request" }); }

  if (body.action === "save") {
    const t = String(body.refresh_token ?? "");
    if (!t || t.length > 2000) return send(req, 400, { code: "bad_request" });
    await admin.from("gcal_links").upsert({ user_id: user.id, refresh_token: t, updated_at: new Date().toISOString() });
    return send(req, 200, { ok: true });
  }
  if (body.action === "unlink") {
    await admin.from("gcal_links").delete().eq("user_id", user.id);
    return send(req, 200, { ok: true });
  }
  if (body.action !== "sync" && body.action !== "add") return send(req, 400, { code: "bad_request" });

  const { data: link } = await admin.from("gcal_links").select("refresh_token").eq("user_id", user.id).maybeSingle();
  if (!link) return send(req, 409, { code: "needs_reauth" });
  if (!Deno.env.get("GOOGLE_CLIENT_ID") || !Deno.env.get("GOOGLE_CLIENT_SECRET")) return send(req, 500, { code: "unavailable" });
  const token = await pass(link.refresh_token);
  if (!token) {
    await admin.from("gcal_links").delete().eq("user_id", user.id);
    return send(req, 409, { code: "needs_reauth" });
  }
  if (body.action === "add") {
    // one event on the family's main calendar, marked as ours so a later sync does not bring it back as a second copy
    const ok = /^\d{4}-\d{2}-\d{2}$/.test(String(body.date)) && /^\d{2}:\d{2}$/.test(String(body.start)) && /^\d{2}:\d{2}$/.test(String(body.end));
    const title = String(body.title ?? "").trim().slice(0, 120);
    if (!ok || !title) return send(req, 400, { code: "bad_request" });
    const tz = /^[A-Za-z_]+\/[A-Za-z_\/+-]+$/.test(String(body.tz)) ? String(body.tz) : "Asia/Kolkata";
    const BY = ["SU", "MO", "TU", "WE", "TH", "FR", "SA"];
    const days = (Array.isArray(body.days) ? body.days : []).filter((d) => Number.isInteger(d) && d >= 0 && d <= 6);
    const ev: Record<string, unknown> = {
      summary: title,
      description: "Added from DeepKids",
      start: { dateTime: `${body.date}T${body.start}:00`, timeZone: tz },
      end: { dateTime: `${body.date}T${body.end}:00`, timeZone: tz },
      extendedProperties: { private: { deepkids: "1" } },
    };
    if (days.length) ev.recurrence = [`RRULE:FREQ=WEEKLY;BYDAY=${days.map((d) => BY[d]).join(",")}`];
    const r = await fetch(API + "calendars/primary/events", {
      method: "POST", headers: { authorization: "Bearer " + token, "content-type": "application/json" }, body: JSON.stringify(ev),
    });
    if (r.status === 401 || r.status === 403) return send(req, 409, { code: "needs_reauth" });
    if (!r.ok) return send(req, 502, { code: "unavailable" });
    return send(req, 200, { ok: true });
  }
  const get = async (path: string, q: Record<string, string>) => {
    const r = await fetch(API + path + "?" + new URLSearchParams(q), { headers: { authorization: "Bearer " + token } });
    if (r.status === 401 || r.status === 403) throw "needs_reauth";
    if (!r.ok) throw "unavailable";
    return ((await r.json()).items ?? []) as Record<string, unknown>[];
  };
  try {
    const list = (await get("users/me/calendarList", { minAccessRole: "reader" })).map((c) => ({
      id: String(c.id), name: String(c.summaryOverride ?? c.summary ?? "").slice(0, 60), primary: !!c.primary,
    }));
    const cals = Array.isArray(body.cals) && body.cals.length ? body.cals.slice(0, 10).map(String) : list.filter((c) => c.primary).map((c) => c.id);
    const events: Record<string, unknown>[] = [];
    for (const id of cals) {
      const items = await get(`calendars/${encodeURIComponent(id)}/events`, {
        timeMin: String(body.timeMin ?? new Date().toISOString()),
        timeMax: String(body.timeMax ?? new Date(Date.now() + 60 * 864e5).toISOString()),
        singleEvents: "true", orderBy: "startTime", maxResults: "250",
      });
      for (const e of items) if (!(e.extendedProperties as { private?: { deepkids?: string } } | undefined)?.private?.deepkids) events.push({ id: e.id, status: e.status, summary: e.summary, start: e.start, end: e.end });
    }
    return send(req, 200, { list, cals, events });
  } catch (e) {
    return send(req, e === "needs_reauth" ? 409 : 502, { code: String(e) });
  }
});
