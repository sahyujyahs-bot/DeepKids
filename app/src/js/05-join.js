/* Two copies of a family become one. Each device keeps its own copy and the account keeps another, so the same family can
   change in two places at once. joinFamily is the one place that puts copies together, for every kind of data: what either
   side added or changed stays, and what one side removed stays removed. It can tell "removed here" from "added there" because
   it is also given `base`, the copy both sides last agreed on. With no base (null) nothing is taken as removed.
   New data needs nothing here unless it is one of the special kinds below. */
const JOIN_WHOLE = new Set(["cal", "subjects", "boards", "days", "dayOrder", "rfp"]); // one answer: the newer copy's
const JOIN_ADDS = new Set(["mins", "fx.time", "fx.day", "fx.score"]); // running totals: what each side added is added up
// lists of plain words or of records without an id, in no fixed place; any other such list (the answers on a sheet) keeps its places
const JOIN_BAGS = new Set(
  "next later extra now steps exps fxck ux wb tutor log pace said qzr tests inv notes fx.ref".split(" "),
);
const JOIN_CAPS = { log: 3000, pace: 3000 };
const isRec = (x) => !!x && typeof x === "object" && !Array.isArray(x);
// the same content, whatever order the account gives the fields back in
function sameData(a, b) {
  if (a === b) return true;
  if (!a || !b || typeof a !== "object" || typeof b !== "object" || Array.isArray(a) !== Array.isArray(b)) return false;
  const has = (o) => Object.keys(o).filter((k) => o[k] !== undefined),
    ks = has(a);
  return ks.length === has(b).length && ks.every((k) => sameData(a[k], b[k]));
}
// what tells one entry of a list from another
const joinKey = (x) =>
  isRec(x)
    ? String(
        x.id ??
          x.token ??
          (x.date && x.key
            ? [x.date, x.key, x.kind].join("|")
            : (x.k && !x.date && x.k) ||
              JSON.stringify(
                Object.keys(x)
                  .sort()
                  .map((k) => [k, x[k]]),
              )),
      )
    : JSON.stringify(x);
// when a record was written, if it says so: such a record is one answer and is never mixed from two
const joinAt = (x) => (typeof x.ts === "number" ? x.ts : x.at > 1e12 ? x.at : typeof x.d === "string" ? x.d : null);
// `mine` is the side whose value wins when both sides changed the same thing
function joinData(base, mine, theirs, path) {
  const top = path.split(".")[0],
    two = path.split(".").slice(0, 2).join("."),
    adds = JOIN_ADDS.has(top) || JOIN_ADDS.has(two);
  if (base !== null) {
    if (sameData(mine, base)) return theirs;
    if (sameData(theirs, base)) return mine;
  }
  // the same on both sides, unless it holds totals: ten minutes on each device is twenty, not ten
  if (sameData(mine, theirs) && (base === null || !(adds || path === "" || path === "fx"))) return mine;
  if (mine === undefined) return theirs;
  if (theirs === undefined || JOIN_WHOLE.has(path)) return mine;
  if (typeof mine === "number" && typeof theirs === "number" && adds)
    return base === null ? Math.max(mine, theirs) : Math.round((mine + theirs - (+base || 0)) * 10) / 10;
  if (Array.isArray(mine) && Array.isArray(theirs)) {
    const all = [...mine, ...theirs],
      byId = all.every((x) => isRec(x) && (x.id ?? x.token) != null);
    return byId || JOIN_BAGS.has(top) || JOIN_BAGS.has(two) ? joinList(base, mine, theirs, path) : mine;
  }
  if (!isRec(mine) || !isRec(theirs)) return mine;
  const [m, t] = [joinAt(mine), joinAt(theirs)];
  if (m !== null && t !== null && typeof m === typeof t && m !== t) return m > t ? mine : theirs;
  const out = {};
  for (const k of new Set([...Object.keys(mine), ...Object.keys(theirs)])) {
    const v = joinData(
      base && isRec(base) ? base[k] : base === null ? null : undefined,
      mine[k],
      theirs[k],
      path ? path + "." + k : k,
    );
    if (v !== undefined) out[k] = v;
  }
  return out;
}
// a list as entries by their key: the winning side's order, then what only the other side has
function joinList(base, mine, theirs, path) {
  const by = (L) => new Map((Array.isArray(L) ? L : []).map((x) => [joinKey(x), x])),
    [B, M, T] = [by(base), by(mine), by(theirs)],
    out = [];
  for (const k of new Set([...M.keys(), ...T.keys()])) {
    const v = joinData(base === null ? null : B.get(k), M.get(k), T.get(k), path + ".");
    if (v !== undefined) out.push(v);
  }
  return out;
}
// one family from two copies. `base` is what both last agreed on, or null when this device does not know
function joinFamily(base, a, b) {
  if (!a || !b) return a || b;
  if (sameData(a, b)) return a;
  // a family that was wiped (Delete this profile), or a copy that never got past set-up, is not mixed with a real one
  if (!a.setup || !b.setup) return base?.setup ? (a.setup ? b : a) : a.setup || !b.setup ? a : b;
  const [mine, theirs] = (a.updatedAt || 0) >= (b.updatedAt || 0) ? [a, b] : [b, a],
    out = joinData(base || null, mine, theirs, "");
  // the furthest a lesson got, whichever side it was on
  Object.keys(out.progress || {}).forEach((k) => {
    const [p, q] = [mine.progress?.[k], theirs.progress?.[k]];
    if (p && q && !sameData(p, base?.progress?.[k]) && !sameData(q, base?.progress?.[k]))
      out.progress[k] = {
        ...out.progress[k],
        sessions: Math.max(p.sessions || 0, q.sessions || 0),
        status: rank[p.status] >= rank[q.status] ? p.status : q.status,
      };
  });
  out.log?.sort((x, y) => (x.date < y.date ? 1 : x.date > y.date ? -1 : 0));
  Object.entries(JOIN_CAPS).forEach(
    ([k, n]) => out[k]?.length > n && (out[k] = k === "log" ? out[k].slice(0, n) : out[k].slice(-n)),
  );
  const kid = out.tutor?.kid;
  if (kid) ["likes", "hard", "notes"].forEach((k) => (kid[k] = (kid[k] || []).slice(-TUTOR_KEEP)));
  return out;
}
