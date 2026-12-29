/* Things that take days: a unit's project or experiment, a thing to make from Streams, and what the family tracks of its own.
   The family starts one, and Today then says what to do on each of its days until the last one, which finishes it.
   checkIns(date) is the one place that says what is due; Today, the plan, reminders and To finish all read it, and draw it
   with checkRow(). A unit's part has the key "<unit>|<part>", a thing to make "make:<id>", the family's own "exp:<id>".
   Its days are kept as ticks (S.fxck["<key>|<date>"]): the first tick is its first day's work, and so on. So a day that was
   missed is not lost, it waits; and each later day comes as long after the one before it as it was meant to. */
const ticksOf = (key) =>
  drawnOnce("ticks", () => {
    const T = {};
    Object.entries(S.fxck || {}).forEach(([k, v]) => v?.length && (T[k.slice(0, -11)] ||= []).push(k.slice(-10)));
    Object.values(T).forEach((L) => L.sort());
    return T;
  })[key] || [];
const LOOK = "Look at it, then draw or write down what has changed since the last time.";
// a part's days as [day, minutes, what to do], counted from 1, one row a day
function runRows(p) {
  const L = p[8]?.length ? p[8] : Array.from({ length: p[5] }, (_, i) => [i + 1, 5, LOOK]),
    from = L[0][0] < 1 ? 1 : 0,
    out = [];
  L.forEach(([d, mins, what]) => {
    const same = out.find((r) => r[0] === d + from);
    if (same) same.splice(1, 2, same[1] + +mins, same[2] + " " + what);
    else out.push([d + from, +mins || 5, what]);
  });
  return out;
}
// some things to make are looked at once a week: a row for each day they are due
const makeRows = (B) =>
  Array.from({ length: Math.ceil(B.days / B.every) }, (_, i) => i * B.every + 1).map((d) => {
    const c = B.checks.filter((x) => x[0] <= d).pop();
    return d === 1 ? [1, 5, "Set it up today. Open it and follow the steps."] : [d, +c?.[1] || 5, c?.[2] || LOOK];
  });
// one that takes days, by its key; null when there is no such thing (any more)
function runOf(key) {
  if (key.startsWith("make:")) {
    const B = strmItems().find((x) => "make:" + x.id === key);
    return B?.days
      ? {
          key,
          name: B.name,
          of: B.days,
          rows: makeRows(B),
          start: trackSt()[key],
          over: triedOut(key),
          open: `data-act="strmopen" data-id="${esc(B.id)}"`,
        }
      : null;
  }
  const [id, part] = key.split("|"),
    p = (DATA.units?.[id]?.parts || []).find((x) => x[0] === part),
    D = fxSt().done[id] || {};
  return p?.[5] > 1
    ? {
        key,
        name: p[1],
        of: p[5],
        rows: runRows(p),
        // one from before there was a Start button had begun if a day of it was ticked
        start: D["run:" + part] ?? (ticksOf(key).length ? D["start:" + part] : ""),
        over: !!D["man:" + part],
        open: `data-act="fxpart" data-u="${esc(id)}" data-p="${esc(part)}"`,
      }
    : null;
}
const running = (key) => {
  const R = runOf(key);
  return !!R?.start && !R.over;
};
// everything ever started, whether it goes on or not
const runKeys = () => [
  ...Object.keys(trackSt()),
  ...Object.entries(fxSt().done).flatMap(([id, D]) =>
    Object.keys(D)
      .filter((k) => k.startsWith("run:") || (k.startsWith("start:") && !(k.replace("start:", "run:") in D)))
      .map((k) => id + "|" + k.slice(k.indexOf(":") + 1)),
  ),
];
// which of its days is on `date`: { i, row, did, late (days it has waited) }, or null when nothing is due then
function runDay(R, date) {
  const T = ticksOf(R.key),
    did = T.includes(date),
    before = T.filter((d) => d < date);
  if (!R.start || (R.over && !did)) return null;
  let i = before.length,
    last = before.at(-1);
  const due = () => (i ? addDays(last, R.rows[i][0] - R.rows[i - 1][0]) : R.start),
    from = (d) => (d < today ? today : d);
  // for a day to come, what is due before it is taken as done by then
  while (date > today && R.rows[i] && from(due()) < date && !(from(due()) === today && T.includes(today)))
    (last = from(due())), i++;
  const row = R.rows[i];
  if (!row || (!did && due() > date)) return null;
  return { i, row, did, late: did ? 0 : Math.round((parse(date) - parse(due())) / 864e5) };
}
// what is to be checked on a day: the family's own, then what they started
function checkIns(date) {
  const since = (d) => Math.round((parse(date) - parse(d)) / 864e5),
    own = S.exps
      .filter((e) => !e.closed && e.start <= date)
      .map((e) => ({
        key: "exp:" + e.id,
        name: e.title,
        day: since(e.start) + 1,
        look: e.look || LOOK,
        mins: 5,
        done: e.checks.includes(date),
        late: e.checks.includes(date) ? 0 : since(e.checks.at(-1) || e.start) - (e.checks.length ? 1 : 0),
      })),
    runs = [...new Set(runKeys())].flatMap((key) => {
      const R = runOf(key),
        d = R && runDay(R, date);
      return d
        ? {
            key,
            name: R.name,
            day: d.row[0],
            of: R.of,
            look: d.row[2],
            mins: d.row[1],
            done: d.did,
            late: d.late,
            open: R.open,
          }
        : [];
    });
  return [...own, ...runs];
}
// left: it has waited two days or more
const checksLeft = () => checkIns(today).filter((e) => !e.done && e.late >= 2);
const checkSay = (e) => `${e.name} · day ${e.day}${e.of ? ` of ${e.of}` : ""}`;
// ticks a day's check-in or takes it back. The last day of something finishes it: true then
function checkTick(key, date, on) {
  if (key.startsWith("exp:")) {
    const x = S.exps.find((e) => "exp:" + e.id === key);
    x.checks = [...x.checks.filter((d) => d !== date), ...(on ? [date] : [])].sort();
    return false;
  }
  const R = runOf(key),
    end = runDay(R, date)?.i === R.rows.length - 1;
  S.fxck = { ...S.fxck, [key + "|" + date]: on ? [date] : [] };
  if (end) runEnd(key, on, date);
  return end && on;
}
function runSet(key, on) {
  const [id, part] = key.split("|");
  if (part) (fxSt().done[id] ||= {})["run:" + part] = on ? today : "";
  else if (on) {
    trackSt()[key] = today;
    beganSt()[key] ||= today;
  } else delete trackSt()[key];
  sfx("ok");
  toast(on ? "Started. Today will say what to do each day" : "Stopped. Start it again any time");
}
function runEnd(key, on, date) {
  if (!key.startsWith("make:")) partMark(...key.split("|"), on, date);
  else if (on) triedSt().done[key] = date;
  else delete triedSt().done[key];
}
// one check-in, wherever it is shown: what it is, what to do that day, and its buttons
function checkRow(e, date) {
  const at = `data-key="${esc(e.key)}"`;
  return `<div class="checkrow"><span><b class="sm">${esc(e.name)}</b><span class="xs muted"> · day ${e.day}${e.of ? ` of ${e.of}` : ""}</span></span><span class="sm">What to do ${date === today ? "today" : "that day"}: ${esc(e.look)}</span><div class="row">${e.open ? `<button class="btn line sm" ${e.open}>Open it</button>` : ""}<button class="btn sm ${e.done ? "soft" : ""}" data-act="check" data-fx="check" data-date="${date}" ${at}>${e.done ? "Done ✓" : `Day ${e.day} done`}</button>${e.of ? "" : `<button class="link xs" data-act="close" ${at}>Finished it</button>`}</div></div>`;
}
const checkRows = (L, date = today) => `<div class="checks">${L.map((e) => checkRow(e, date)).join("")}</div>`;
// on the thing's own page: start its days, or see what is next and stop them
function runCard(key) {
  const R = runOf(key);
  if (!R || R.over) return "";
  const e = R.start && checkIns(today).find((x) => x.key === key),
    btn = (label, cls) =>
      `<button class="${cls}" data-act="run" data-fx="run" data-key="${esc(key)}">${label}</button>`;
  return `<div class="card runcard"><span class="eyebrow">Takes ${R.of} days</span>${
    !R.start
      ? `<p class="sm">Start it, and Today tells you what to do on each of its days.</p><div class="row">${btn("Start it", "btn sm accent")}</div>`
      : `${e ? checkRow({ ...e, open: "" }, today) : `<p class="sm">Nothing to do today. Today will show the next step on its day.</p>`}<div class="row">${btn("Stop it", "link xs")}</div>`
  }</div>`;
}
Object.assign(ACT, {
  run(b) {
    const key = b.dataset.key;
    runSet(key, !running(key));
    commit();
    runCardAgain(key);
  },
  check(b) {
    const { key, date = today } = b.dataset;
    if (date > today) return toast("That day isn't here yet");
    const on = !checkIns(date).find((e) => e.key === key)?.done,
      end = checkTick(key, date, on);
    if (end) celebrate();
    else sfx(on ? "ok" : "flip");
    toast(
      end
        ? "The last day is done. It's finished!"
        : !on
          ? "Marked as not done"
          : date === today
            ? "Done for today"
            : `Done for ${fmt(date)}`,
    );
    commit();
    runCardAgain(key);
  },
  close(b) {
    const x = S.exps.find((e) => "exp:" + e.id === b.dataset.key);
    if (!x) return;
    x.closed = true;
    x.end = today;
    celebrate();
    toast("Marked as done");
    commit();
  },
});
// the same buttons inside a unit's page, which listens for data-fx
Object.assign(FXACT, { run: (b) => ACT.run(b), check: (b) => ACT.check(b) });
// a unit's page is not drawn again by commit(), so its card is
function runCardAgain(key) {
  const el = document.querySelector("#fxDlg .runcard");
  if (el) el.outerHTML = runCard(key) || "";
}
