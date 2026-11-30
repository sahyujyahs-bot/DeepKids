// An in-memory stand-in for supabase-js, covering the calls the payment function makes (tables, rpc, auth.getUser).
type Row = Record<string, unknown>;
export const DB: Record<string, Row[]> = {};
export const USERS: Record<string, { id: string; email: string; user_metadata: Record<string, string> }> = {};
const PK: Record<string, string> = { plans: "user_id", subscriptions: "user_id", billing_plans: "plan_key", payments: "order_id", ai_credits: "user_id" };
const tab = (t: string) => (DB[t] ??= []);
class Q {
  f: [string, unknown][] = [];
  op = "select";
  row: Row = {};
  opts: { ignoreDuplicates?: boolean } = {};
  sel = false;
  one = false;
  lim = 1e9;
  constructor(public t: string) {}
  select() { this.sel = true; return this; }
  eq(c: string, v: unknown) { this.f.push([c, v]); return this; }
  order() { return this; }
  limit(n: number) { this.lim = n; return this; }
  maybeSingle() { this.one = true; return this; }
  insert(r: Row) { this.op = "insert"; this.row = r; return this; }
  upsert(r: Row, o: { ignoreDuplicates?: boolean } = {}) { this.op = "upsert"; this.row = r; this.opts = o; return this; }
  update(r: Row) { this.op = "update"; this.row = r; return this; }
  // deno-lint-ignore no-explicit-any
  then(res: any, rej: any) { try { res(this.run()); } catch (e) { rej(e); } }
  run() {
    const rows = tab(this.t), pk = PK[this.t], match = (r: Row) => this.f.every(([c, v]) => r[c] === v);
    if (this.op === "insert") {
      if (pk && rows.some((r) => r[pk] === this.row[pk])) return { data: null, error: { message: "duplicate key" } };
      rows.push({ status: "created", ...this.row }); return { data: null, error: null };   // status has a default in the real table
    }
    if (this.op === "upsert") {
      const ex = rows.find((r) => r[pk] === this.row[pk]);
      if (ex) { if (!this.opts.ignoreDuplicates) Object.assign(ex, this.row); } else rows.push({ ...this.row });
      return { data: null, error: null };
    }
    if (this.op === "update") {
      const hit = rows.filter(match); hit.forEach((r) => Object.assign(r, this.row));
      return { data: this.sel ? hit.map((r) => ({ ...r })) : null, error: null };
    }
    const hit = rows.filter(match).slice(0, this.lim).map((r) => ({ ...r }));
    return { data: this.one ? hit[0] ?? null : hit, error: null };
  }
}
export function createClient() {
  return {
    auth: { getUser: (jwt: string) => Promise.resolve({ data: { user: USERS[jwt] ?? null } }) },
    from: (t: string) => new Q(t),
    rpc: (name: string, a: { p_user: string; p_n?: number }) => {
      const rows = tab("ai_credits"); let r = rows.find((x) => x.user_id === a.p_user);
      if (name === "add_ai_credits") { if (!r) rows.push((r = { user_id: a.p_user, credits: 0 })); r.credits = (r.credits as number) + (a.p_n ?? 0); return Promise.resolve({ data: r.credits, error: null }); }
      if (name === "use_ai_credit") { if (!r || (r.credits as number) < 1) return Promise.resolve({ data: -1, error: null }); r.credits = (r.credits as number) - 1; return Promise.resolve({ data: r.credits, error: null }); }
      return Promise.resolve({ data: null, error: { message: "no rpc " + name } });
    },
  };
}
