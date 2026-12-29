/* Saving and loading, accounts, export and import */
let ACC = null,
  DBR = null,
  UIDR = null,
  unsub = null;
const LSK_GUEST = "dk-state-guest";
const LSK = () => "dk-state-" + (ACC || "guest");
const LSK_BASE = () => "dk-base-" + ACC; // the copy this device and the account last agreed on (05-join.js)
const lsGet = (k) => {
    try {
      return localStorage.getItem(k);
    } catch (e) {
      return null;
    }
  },
  // false when the phone has no room left
  lsSet = (k, v) => {
    try {
      localStorage.setItem(k, v);
      return true;
    } catch (e) {
      return false;
    }
  },
  lsDel = (k) => {
    try {
      localStorage.removeItem(k);
    } catch (e) {}
  };
async function boot() {
  // without signing in the family is always "guest"; signed in, a leftover guest log-in is dropped (its plan is brought
  // into the Google account when that opens)
  const P = window.DK_PLATFORM;
  ACC = P?.guest ? "guest" : lsGet("dk-acct");
  if (ACC === "guest" && P && !P.guest) {
    ACC = null;
    lsDel("dk-acct");
  }
  if (ACC) {
    try {
      const ls = hereRead();
      if (ls) S = familyFrom(JSON.parse(ls));
    } catch (e) {}
  }
  if (P?.visitor) {
    ACC = "guest"; // linkOpen comes next
    return;
  }
  if (!ACC || S.setup) render();
  try {
    const [db, user] = await Promise.all([window.claude?.use?.("db"), window.claude?.use?.("user")]);
    UIDR = db && user ? await user.id() : null;
    DBR = UIDR ? db : null;
  } catch (e) {
    DBR = null;
  }
  if (DBR && !ACC) {
    try {
      const s = await DBR.doc("data/users/" + UIDR + "/session").get();
      if (s.exists && s.data().acct) {
        ACC = String(s.data().acct);
        lsSet("dk-acct", ACC);
      }
    } catch (e) {}
  }
  if (ACC) await openAccount(ACC);
  else render();
}
async function openAccount(acct, name) {
  ACC = acct;
  lsSet("dk-acct", acct);
  if (unsub) {
    try {
      unsub();
    } catch (e) {}
    unsub = null;
  }
  store = null;
  seenAt = "";
  let local = null;
  try {
    const ls = hereRead();
    if (ls) local = JSON.parse(ls);
  } catch (e) {}
  // with no family kept here, the copies it is compared with say nothing: what they hold was not removed, it was never here
  [LSK_BASE(), LSK_SENT()].forEach((k) => {
    delete noRoom[k];
    if (!local?.setup) lsDel(k);
  });
  // the first Google sign-in after using the app without one keeps the family made as a guest
  if (!local && acct.startsWith("g") && acct !== "guest") {
    const gs = lsGet(LSK_GUEST);
    if (gs) {
      try {
        local = { ...JSON.parse(gs), guest: true }; // until it has joined the account
        lsSet(LSK_GUEST + "-kept", gs);
        lsDel(LSK_GUEST);
        padsAdopt(acct);
      } catch (e) {}
    }
  }
  if (!local) {
    const v2 = lsGet("dk-state-v2");
    if (v2 && !lsGet("dk-v2-migrated")) {
      try {
        local = JSON.parse(v2);
      } catch (e) {}
      lsSet("dk-v2-migrated", "1");
    }
  }
  S = familyFrom(local);
  ob = null;
  if (S.setup || !DBR) render();
  // without internet the family opens from this device, and joins its account when the connection is back (backOnline)
  if (DBR && (navigator.onLine || !S.setup)) {
    ui.acctLoading = !S.setup; // until the saved family arrives, don't show set-up
    const endTurn = await tabTurn();
    try {
      // `store` is set only once the two copies are joined: what is done meanwhile is kept here, and is in S by then
      const mine = DBR.doc("data/users/" + UIDR + "/acct_" + acct);
      opening = mine;
      const snap = await mine.get();
      const remote = snap.exists ? snap.data() : null;
      const ks = await DBR.doc("data/users/" + UIDR + "/session")
          .get()
          .catch(() => null),
        known = (ks && ks.exists && ks.data()) || {};
      let legacy = null;
      if (!known.migrated) {
        const old = await DBR.doc("data/users/" + UIDR + "/planner")
          .get()
          .catch(() => null);
        if (old && old.exists) legacy = old.data();
      }
      // a Google account that has no family yet brings in the families saved under the older phone-number screen, so
      // signing in again never starts a family afresh; the fullest family (old or new) is the base and the others merge
      // into it. An account that already has its own family never takes another log-in's family, whatever the session says
      if (opening !== mine) return; // another log-in was opened meanwhile
      const hasOwn = [local, remote, legacy].some((x) => x?.setup),
        older = !known.adopted && !hasOwn && acct.startsWith("g") ? await olderFamilies(acct) : [];
      otherTab();
      if (local) local = S; // with what was done while the account was opening
      // what was done before signing in is added to the family the account has; the child, track and levels stay the account's
      if (S.guest && remote?.setup) local = { ...S, updatedAt: 0 };
      let m = joinFamily(agreedOn(remote), local, remote?.setup !== undefined ? remote : null);
      const more = [legacy, ...older]
        .filter((x) => x?.setup)
        .sort((a, b) => JSON.stringify(b).length - JSON.stringify(a).length);
      if (older.length && more.length) m = joinFamily(null, more.shift(), m);
      more.forEach((x) => (m = joinFamily(null, m, { ...x, updatedAt: 0 }))); // the fullest family's own answers win
      if (m) {
        S = familyFrom(m);
        delete S.guest;
        ob = null;
        keepHere();
      }
      if (remote) copySet(LSK_BASE(), JSON.stringify(remote)); // joined now: joining it again must change nothing
      if (name && !S.parent?.name) S.parent = { ...(S.parent || {}), name };
      S.acct = acct;
      S.updatedAt = older.length ? Date.now() : Math.max(S.updatedAt || 0, 1);
      store = mine;
      opening = null;
      seenAt = atOf(snap);
      endTurn();
      // the older families are marked as brought in only once they are in this account
      if (await writeNow())
        await DBR.doc("data/users/" + UIDR + "/session").set({ acct, at: Date.now(), migrated: true, adopted: true });
      // news from another device: read again in turn with the saving, as this answer may already be older than what was sent since
      unsub = mine.onSnapshot(
        (s) => s.exists && (!s.at || atOf(s) !== seenAt) && writeNow(),
        () => {},
      );
    } catch (e) {
      console.warn("account sync failed", e);
      store = opening = null;
      syncMode = "device";
      setTimeout(backOnline, 15e3); // the connection may be back without the phone saying so
    } finally {
      endTurn();
    }
    ui.acctLoading = false;
    padsLater();
  } else {
    if (name && !S.parent?.name) S.parent = { ...(S.parent || {}), name };
    S.acct = acct;
    keepHere();
  }
  const k = JSON.parse(lsGet("dk-known") || "[]").filter((x) => x.acct !== acct);
  k.unshift({ acct, name: S.parent?.name || name || "", child: S.child || "" });
  lsSet("dk-known", JSON.stringify(k.slice(0, 5)));
  render();
}
// the set-up families this person saved under other log-ins
async function olderFamilies(acct) {
  try {
    const all = await DBR.collection("data/users/" + UIDR).get();
    return all.docs
      .filter((d) => d.id.startsWith("acct_") && d.id !== "acct_" + acct && d.data()?.setup)
      .map((d) => d.data());
  } catch (e) {
    return [];
  }
}
// wipes this log-in's family (plan, progress, classes, notes), so the welcome slides, sign-in and set-up can be tried afresh
// true once this family is gone from the account too; if the account cannot be reached, nothing is deleted anywhere
async function deleteProfile() {
  const acct = ACC,
    was = S;
  clearTimeout(saveTimer);
  S = { ...fresh(), acct, updatedAt: Date.now() };
  if (DBR && !(store && (await writeNow()) && !S.setup)) {
    clearTimeout(saveTimer);
    S = was;
    return false;
  }
  hereWrite(S);
  const { work = [] } = was;
  padsHere().forEach((pad) => lsDel(padKey(pad)));
  work.forEach((w) => (isVoiceHere(w) ? voiceDel(w.id) : ASSETS?.delete(w.id).catch(() => {})));
  lsDel("dk-backup-" + acct);
  lsSet("dk-known", JSON.stringify(JSON.parse(lsGet("dk-known") || "[]").filter((x) => x.acct !== acct)));
  return true;
}
async function logout() {
  if (store) {
    clearTimeout(saveTimer);
    await writeNow().catch(() => {});
  }
  if (unsub) {
    try {
      unsub();
    } catch (e) {}
    unsub = null;
  }
  if (DBR) {
    try {
      await DBR.doc("data/users/" + UIDR + "/session").set({
        acct: null,
        at: Date.now(),
        migrated: true,
        adopted: true,
      });
    } catch (e) {}
  }
  lsDel("dk-acct");
  ACC = null;
  store = null;
  S = fresh();
  ob = null;
  render();
}
let lastSaved = 0,
  opening = null, // the account being opened, until it is joined with what is on this device
  seenAt = ""; // when the account's copy this device last read or wrote was written
const atOf = (snap) => (snap.at ? new Date(snap.at).toISOString() : "");
// The copies the family here is compared with (LSK_BASE, LSK_SENT) must never be newer than the family kept beside them: what
// is missing here would look removed, and go from the account too. So when the phone has no room for the family as it is now,
// they stay as they were with it, and the newer ones are held here only while the app is open
const noRoom = {};
let roomHere = true; // whether the family as it is now is kept on this phone
const copyGet = (k) => {
  try {
    return JSON.parse(noRoom[k] ?? lsGet(k));
  } catch (e) {
    return null;
  }
};
function copySet(k, json) {
  noRoom[k] = json;
  if (!roomHere) return;
  if (!json || !lsSet(k, json)) lsDel(k);
  if (!json || lsGet(k)) delete noRoom[k];
}
// DeepKids may be open in two tabs, which share the copy on this phone and may write it at the same moment. So each copy says
// which tab wrote it, as the count of its writes, and the last one of every other tab it was made from (`tabs`). A tab keeps the last few
// copies it wrote or read: the newest of them that the other tab's copy was made from is what the two are compared with
const TABID = Math.random().toString(36).slice(2);
let tabCopies = [], // [{ by, n, json }], oldest first
  tabSeen = {}, // the last copy of each tab that is in this one
  tabWrote = 0;
const hereAt = () => tabCopies.at(-1)?.json;
function hereKeep(json) {
  const { tabs } = JSON.parse(json);
  tabCopies = [...tabCopies, { by: tabs?.by, n: tabs?.n, json }].slice(-4);
  Object.entries(tabs?.seen || {}).forEach(([k, n]) => (tabSeen[k] = Math.max(tabSeen[k] || 0, n)));
}
function hereRead() {
  const json = lsGet(LSK());
  tabCopies = [];
  if (json) hereKeep(json);
  return json;
}
// false when the phone has no room left
function hereWrite(F) {
  const n = tabWrote + 1,
    others = Object.entries(tabSeen).filter(([k]) => k !== TABID),
    json = JSON.stringify({
      ...F,
      tabs: { by: TABID, n, seen: { ...Object.fromEntries(others.slice(-3)), [TABID]: n } },
    });
  if (!lsSet(LSK(), json)) return false;
  tabWrote = n;
  hereKeep(json);
  return true;
}
// what another tab wrote joins what is here. "over": it was written without this tab's last work, which is to be written again
function otherTab() {
  const now = lsGet(LSK());
  if (!now || now === hereAt() || VISIT) return "";
  const theirs = JSON.parse(now),
    seen = theirs.tabs?.seen || {},
    from = tabCopies.filter((c) => !c.by || seen[c.by] >= c.n).at(-1),
    over = (seen[TABID] || 0) < tabWrote;
  S = familyFrom(joinFamily(from ? familyFrom(JSON.parse(from.json)) : null, S, familyFrom(theirs)));
  hereKeep(now);
  return over ? "over" : "news";
}
// One tab at a time talks to the account, as both compare it with the same copies. Resolves to what ends its turn; a tab that
// has waited 20 seconds (the other may be asleep) goes ahead
const tabTurn = () =>
  new Promise((go) => {
    if (!navigator.locks) return go(() => {});
    const wait = new AbortController(),
      late = setTimeout(() => wait.abort(), 20e3);
    navigator.locks
      .request("dk-save-" + ACC, { signal: wait.signal }, () => {
        clearTimeout(late);
        return new Promise(go);
      })
      .catch(() => go(() => {}));
  });
// the other tab saved: this one shows it too
function tabSaved(e) {
  const got = e.key === LSK() && ACC && S.setup && otherTab();
  if (got === "over") save();
  if (got) render();
}
// the copy on this phone; a phone with no room left says so, once each time the app is open
let roomTold = false;
function keepHere() {
  if (VISIT) return;
  _answersBy = null;
  otherTab();
  roomHere = hereWrite(keptS());
  if (!roomHere) {
    // the family itself comes before the copies it is compared with
    const were = [LSK_BASE(), LSK_SENT()].map((k) => [k, lsGet(k)]);
    were.forEach(([k]) => lsDel(k));
    roomHere = hereWrite(keptS());
    were.forEach(([k, v]) => {
      noRoom[k] ??= v || "";
      if (!roomHere && v) lsSet(k, v);
    });
  }
  if (roomHere) Object.keys(noRoom).forEach((k) => copySet(k, noRoom[k]));
  if (roomHere || roomTold) return;
  roomTold = true;
  toast(
    store
      ? "This phone has no room left, so DeepKids is saving to your account only. Stay online, or free some space."
      : "This phone has no room left, so new work can't be saved. Please free some space.",
    9000,
  );
}
// What this device sent waits here until the account has answered. The answer can be lost on the way, or the app closed first,
// so each device leaves its mark in what it sends (S.marks): when the account's copy carries the mark of one of these, that one
// did arrive, and both sides agree on it
const LSK_SENT = () => LSK_BASE() + "-sent";
const deviceId = () => lsGet("dk-device") || (lsSet("dk-device", newId()), lsGet("dk-device") || "one");
const sentList = () => copyGet(LSK_SENT()) || [];
// the newest few
const sentKeep = (list) => copySet(LSK_SENT(), JSON.stringify(list.slice(-3)));
function agreedOn(r) {
  const base = copyGet(LSK_BASE()),
    mark = (c) => c?.marks?.[deviceId()];
  return mark(base) === mark(r) ? base : sentList().find((c) => mark(c) === mark(r)) || base;
}
// the account's copy joins what is on this device; true when this device had something the account does not
function takeIn(r) {
  if (r.setup === undefined) return !sameData(r, S);
  if (otherTab()) keepHere(); // the copy below may be one the other tab agreed on
  const m = joinFamily(agreedOn(r), S, r),
    news = !sameData(m, S);
  if (news) {
    S = familyFrom(m);
    keepHere();
  }
  copySet(LSK_BASE(), JSON.stringify(r));
  if (news) render();
  return !sameData(m, r);
}
// Every save to the account goes through here, one at a time. It reads the account first, so another device's work is joined
// in and never written over; when another device writes between the reading and the writing, the account says so ("conflict")
// and this starts again
function writeNow() {
  const to = store,
    once = async () => {
      // nothing new in the account since this device last read or wrote it: no need to download the family again
      const same = seenAt && to.stamp && (await to.stamp()) === seenAt,
        snap = same ? { at: seenAt } : await to.get();
      if (store !== to) return;
      if (same && otherTab()) keepHere();
      if (same && sameData(keptS(), copyGet(LSK_BASE()))) return; // nothing new here either
      if (snap.exists && !takeIn(snap.data())) {
        seenAt = atOf(snap);
        return;
      }
      const at = new Date().toISOString();
      S.marks = { ...S.marks, [deviceId()]: at };
      const body = JSON.stringify(keptS());
      sentKeep([...sentList(), JSON.parse(body)]);
      await to.set(JSON.parse(body), { at, was: snap.at || "" });
      if (store !== to) return;
      seenAt = at;
      copySet(LSK_BASE(), body);
      copySet(LSK_SENT(), "");
      // no room for the family as it is now: all that the older copy on this phone holds is in the account, so it is what the
      // two agree on when the app is opened again
      if (!roomHere && lsGet(LSK())) lsSet(LSK_BASE(), lsGet(LSK()));
    },
    p = saving
      .then(async () => {
        const endTurn = await tabTurn();
        try {
          for (let tries = 0; ; tries++)
            try {
              return await once();
            } catch (e) {
              if (e?.code !== "conflict" || tries > 5) throw e;
              seenAt = "";
              sentKeep(sentList().slice(0, -1)); // this one was refused, so it never arrived
            }
        } finally {
          endTurn();
        }
      })
      .then(
        () => {
          syncMode = "account";
          lastSaved = Date.now();
          return true;
        },
        () => {
          syncMode = "device";
          clearTimeout(saveTimer);
          saveTimer = setTimeout(() => store && writeNow(), 15e3); // until it is in the account
          return false;
        },
      );
  saving = p.then(() => {});
  return p;
}
function save() {
  _unitIdx = null;
  if (!ACC) return;
  keepHere();
  if (!store) return;
  clearTimeout(saveTimer);
  saveTimer = setTimeout(writeNow, 600);
}
async function saveNow() {
  _unitIdx = null;
  if (!ACC) return false;
  keepHere();
  if (!store) return false;
  clearTimeout(saveTimer);
  return writeNow();
}
const commit = () => {
  S.updatedAt = Date.now();
  save();
  render();
};
/* A family keeps only the subjects its track or boards have units for, and those it added lessons in; progress in the
   others is kept */
function subjTrim() {
  if (!S?.setup || S.board === "waldorf" || S.board === "none") return;
  const keep = S.subjects.filter((s) => subjStays(S.board, boardsOn(), s));
  if (keep.length === S.subjects.length) return;
  S.subjects = keep.length ? keep : [...DK_OPEN];
  save();
}
/* Science is one subject again: a family's old "DeepKids Science" subject (dks) moves into Science, once */
function sciMerge() {
  if (!S || !S.setup || S.sciMerged) return;
  S.sciMerged = 1;
  const had = S.subjects.includes("dks");
  S.subjects = S.subjects.filter((s) => s !== "dks");
  if (had && !S.subjects.includes("sci")) S.subjects = [...S.subjects, "sci"];
  const mv = (o) => {
    if (!o?.dks) return o;
    const { dks, ...rest } = o;
    return { ...rest, sci: [...new Set([...(rest.sci || []), ...dks])] };
  };
  S.extra = mv(S.extra);
  S.next = mv(S.next);
  S.later = mv(S.later);
  if (S.levels?.dks) {
    const { dks, ...rest } = S.levels;
    S.levels = { sci: dks, ...rest };
  }
  (S.log || []).forEach((l) => {
    if (l.subj === "dks") l.subj = "sci";
  });
  save();
}
function dataBox() {
  const P = ui.dx;
  return `<p class="xs muted">One file with everything: your plan, progress, answers, routines and photos. Use it to keep a backup, or to move to the DeepKids website. <a href="/privacy.html" target="_blank" rel="noopener">Privacy</a> · <a href="/terms.html" target="_blank" rel="noopener">Terms</a></p>
  <div class="row"><button class="btn soft sm" data-act="dexport" ${P ? "disabled" : ""}>${P?.what === "out" ? esc(P.msg) : "Save a copy"}</button><label class="btn line sm pointer">${P?.what === "in" ? esc(P.msg) : "Bring in a copy"}<input type="file" id="importFile" accept=".zip,.json,application/zip,application/json" hidden ${P ? "disabled" : ""}></label></div>`;
}
// the whole family as one file; true when it was made
async function dataExport() {
  ui.dx = { what: "out", msg: "Packing…" };
  renderSheet();
  const files = [
    {
      name: "deepkids-data.json",
      data: JSON.stringify({ app: "DeepKids", v: 1, exported: new Date().toISOString(), state: S }, null, 1),
    },
  ];
  let miss = 0,
    i = 0;
  const W = (S.work || []).filter((w) => !w.talk); // a lesson taught to IAm has no file: it is in the data
  for (const w of W) {
    i++;
    ui.dx.msg = `Adding photos (${i} of ${W.length})…`;
    renderSheet();
    try {
      files.push({ name: "photos/" + encodeURIComponent(w.id), data: await workBlob(w) });
    } catch (e) {
      miss++;
    }
  }
  try {
    const blob = await makeZip(files),
      name = `DeepKids ${fsafe(S.child || "family")} ${today}.zip`;
    ui.dx = null;
    renderSheet();
    await saveDoc(blob, name);
    if (miss) toast(`${miss} photo${miss > 1 ? "s" : ""} couldn't be added`);
    return true;
  } catch (e) {
    ui.dx = null;
    renderSheet();
    toast("Couldn't make the file");
  }
}
function readZip(buf) {
  const u = new Uint8Array(buf),
    dv = new DataView(buf),
    out = {},
    dec = new TextDecoder();
  let e = u.length - 22;
  while (e >= 0 && dv.getUint32(e, true) !== 0x06054b50) e--;
  if (e < 0) throw new Error("not a zip");
  const n = dv.getUint16(e + 10, true);
  let p = dv.getUint32(e + 16, true);
  for (let k = 0; k < n; k++) {
    const method = dv.getUint16(p + 10, true),
      size = dv.getUint32(p + 20, true),
      nl = dv.getUint16(p + 28, true),
      xl = dv.getUint16(p + 30, true),
      cl = dv.getUint16(p + 32, true),
      lo = dv.getUint32(p + 42, true),
      name = dec.decode(u.subarray(p + 46, p + 46 + nl));
    if (method === 0) {
      const lnl = dv.getUint16(lo + 26, true),
        lxl = dv.getUint16(lo + 28, true),
        st = lo + 30 + lnl + lxl;
      out[name] = u.slice(st, st + size);
    }
    p += 46 + nl + xl + cl;
  }
  return out;
}
async function dataImport(file) {
  let data = null,
    photos = {};
  try {
    if (/\.zip$/i.test(file.name) || file.type.includes("zip")) {
      const Z = readZip(await file.arrayBuffer());
      data = JSON.parse(new TextDecoder().decode(Z["deepkids-data.json"]));
      for (const k in Z) if (k.startsWith("photos/")) photos[decodeURIComponent(k.slice(7))] = Z[k];
    } else {
      data = JSON.parse(await file.text());
      for (const k in data.photos) photos[k] = Uint8Array.from(atob(data.photos[k]), (c) => c.charCodeAt(0));
    }
  } catch (e) {
    toast("That isn't a DeepKids file");
    return;
  }
  const st = data?.state;
  if (!st || st.setup === undefined) {
    toast("That isn't a DeepKids file");
    return;
  }
  if (
    !confirm(
      `Bring in ${st.child || "this family"}'s data? It replaces what is here now, on all your devices.${S.setup ? " A copy of what is here now is saved as a file first." : ""}`,
    )
  )
    return;
  if (S.setup && !(await dataExport())) return;
  ui.dx = { what: "in", msg: "Bringing it in…" };
  renderSheet();
  const W = st.work || [],
    ids = Object.keys(photos);
  let i = 0,
    miss = 0;
  if (ids.length && ASSETS) {
    for (const w of W) {
      const b = photos[w.id];
      if (!b) {
        continue;
      }
      i++;
      ui.dx.msg = `Photos (${i} of ${ids.length})…`;
      renderSheet();
      try {
        const r = await ASSETS.upload(new Blob([b], { type: w.type || "image/jpeg" }));
        w.id = r.id;
      } catch (e) {
        miss++;
      }
    }
  } else if (ids.length) miss = ids.length;
  S = { ...familyFrom(st), acct: S.acct };
  ui.dx = null;
  sfx("win");
  toast(miss ? `Brought in. ${miss} photo${miss > 1 ? "s" : ""} couldn't be added here.` : "All brought in");
  commit();
}
/* Today always opens on today: leaving the tab, or the app, resets a day you browsed to */
let hiddenAt = 0;
let DBH = null,
  UID = null,
  _all = null,
  ACCT = "";

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  dexport(b, e, a, k) {
    dataExport();
  },
});
