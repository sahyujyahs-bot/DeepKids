/* Plans that are more than one time on one day: a trip over several days, a class every other week or until March, a class
   cancelled or moved, a day the child is unwell. What a parent types is read here into the fields a plan is saved with:
   date (and `to`, the last day of a longer plan), or days with `from`, `until`, `gap` (2 = every other week) and `nth`
   (the 2nd and 4th Saturday of a month; -1 is the last). */
const AWAYW =
  /\b(trips?|holidays?|vacations?|travel\w*|tour|camping|out of (?:town|station)|away|hill station|visit(?:ing)?)\b/i;
const UNWELLW = /\b(unwell|not (?:feeling )?well|sick|fever|ill|chicken ?pox|flu|hospitali[sz]ed)\b/i;
const CANCELW =
  /\b(cancel(?:l?ed|s)?|called off|not happening|no longer|won'?t (?:be|happen|have|go)|is off|are off|skip(?:ped|ping|s)?|missing|no more|stopped|discontinued)\b|^(?:there(?:'s| is| are) )?no\b/i;
const STOPW = /\b(no longer|no more|stopped|discontinued)\b/i;
const MOVEW = /\b(?:(?:is|are) now|moved|shifted|postponed|preponed|rescheduled|changed|pushed)\b/i;
const PASTW =
  /\byesterday\b|\blast (?:night|week|sun|mon|tue|wed|thu|fri|sat)|^(?:(?:we|i|she|he|they) )?(?:went|visited|saw|watched|made|cooked|baked|planted|built|played|finished|attended)\b/i;
const ORD = {
  "1st": 1,
  first: 1,
  "2nd": 2,
  second: 2,
  "3rd": 3,
  third: 3,
  "4th": 4,
  fourth: 4,
  "5th": 5,
  fifth: 5,
  last: -1,
};
const ORDRE = "(?:1st|2nd|3rd|4th|5th|first|second|third|fourth|fifth|last)";
const NUMW = { a: 1, an: 1, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, ten: 10 };
// one day as a parent writes it: "30 December", "Jan 2nd 2027", "24/12", "next Monday", "tomorrow"
const ONEDAY = `(?:the )?(?:\\d{1,2}(?:st|nd|rd|th)?(?: of)? ${MONRE}(?:,? 20\\d\\d)?|${MONRE} \\d{1,2}(?:st|nd|rd|th)?(?:,? 20\\d\\d)?|\\d{1,2}[/.]\\d{1,2}(?:[/.]\\d{2,4})?|(?:next |this |coming )?\\b${DAYNAME}\\b|day after tomorrow|tomorrow|today)`;
const monOf = (d) => addDays(d, -((parse(d).getDay() + 6) % 7));
// is this plan on that day
function onDate(e, d) {
  if (e.rep !== "weekly") return e.to ? d >= e.date && d <= e.to : e.date === d;
  const x = parse(d);
  if (!e.days.includes(x.getDay()) || d < e.from || (e.until && d > e.until)) return false;
  if (e.gap > 1 && Math.round((parse(monOf(d)) - parse(monOf(e.from))) / 6048e5) % e.gap) return false;
  return (
    !e.nth ||
    e.nth.includes(Math.ceil(x.getDate() / 7)) ||
    (e.nth.includes(-1) && parse(addDays(d, 7)).getMonth() !== x.getMonth())
  );
}
const nextOn = (e, from) => Array.from({ length: 62 }, (_, i) => addDays(from, i)).find((d) => onDate(e, d));
// (a plan just read has a `type`, a saved one a `kind`)
// the days lessons wait: a trip, a holiday or a day off that takes the whole day, unless the family said to keep them
const isAway = (e) =>
  !e.days?.length &&
  !e.start &&
  !!e.date &&
  ["off", "outing", "other"].includes(e.kind || e.type) &&
  ((e.kind || e.type) === "off" || AWAYW.test(e.title) || e.to > e.date) &&
  (e.who !== "you" || e.src === "gcal");
const offDays = () =>
  drawnOnce("offdays", () => {
    const D = {};
    [...(S.events || []), ...(S.cal?.on ? S.cal.ev || [] : [])].filter(isAway).forEach((e) => {
      for (let d = e.date, i = 0; i < 120 && d <= (e.to || e.date); i++, d = addDays(d, 1))
        if (!S.evoff?.[d + "|" + e.id] && !S.evkeep?.[e.id]) D[d] = D[d] || e;
    });
    return D;
  });
const dayOff = (d) => offDays()[d];
// what a day says when its lessons wait, or could: with one tap either way
function offNote(d) {
  const e = dayOff(d),
    kept =
      !e &&
      [...(S.events || []), ...(S.cal?.on ? S.cal.ev || [] : [])].find(
        (x) => isAway(x) && onDate(x, d) && S.evkeep?.[x.id],
      );
  if (kept)
    return `<p class="xs muted">Lessons are kept on this day (${esc(kept.title)}). <button class="link xs" data-act="evkeep" data-id="${esc(kept.id)}">Pause them</button></p>`;
  if (!e) return "";
  let nx = d;
  while (dayOff(nx)) nx = addDays(nx, 1);
  const les = S.unschool ? { date: nx } : upcoming().find((x) => x.date >= nx);
  return `<div class="note"><p><b>Lessons are paused: ${esc(e.title)}.</b> ${les ? `They start again on ${esc(fmt(les.date))}, from where you stopped.` : ""}</p><button class="link sm" data-act="evkeep" data-id="${esc(e.id)}">Keep lessons on ${e.to > e.date ? "these days" : "this day"}</button></div>`;
}
// "every other Sat from 10 Jan until 31 Mar", "30 Dec to 4 Jan"
function whenSay(e) {
  if (!e.days?.length) return e.date ? (e.to > e.date ? `${fmt(e.date)} to ${fmt(e.to)}` : fmt(e.date)) : "";
  const o = { 1: "1st", 2: "2nd", 3: "3rd", 4: "4th", 5: "5th", "-1": "last" };
  return (
    (e.gap > 1 ? "Every other " : "") +
    (e.nth ? e.nth.map((n) => o[n]).join(" and ") + " " : "") +
    dayList(e.days) +
    (e.nth ? " of the month" : "") +
    (e.from > today ? ` from ${fmt(e.from)}` : "") +
    (e.until ? ` until ${fmt(e.until)}` : "")
  );
}
// the last day meant by "till March", "until 15 March", "till next week"
function endOf(t) {
  const d = dateWords(t);
  if (d) return d;
  if (/\bnext week\b/.test(t)) return addDays(monOf(today), 13);
  if (/\bthis week\b/.test(t)) return addDays(monOf(today), 6);
  const m = new RegExp(`\\b${MONRE}\\b`).exec(t),
    y = parse(today).getFullYear(),
    mo = /\bnext month\b/.test(t) ? parse(today).getMonth() + 1 : m ? monthOf(m[1]) : -1;
  if (mo < 0) return null;
  const end = iso(new Date(y, mo + 1, 0));
  return end < today ? iso(new Date(y + 1, mo + 1, 0)) : end;
}
/* the dates in one sentence. Gives { rest, … }: rest is the sentence without them, so "2 to 9 January" is not read as a time */
function planDates(seg) {
  const R = {};
  let t = " " + seg.replace(/\s+/g, " ") + " ";
  const take = (re, fn) => {
    const m = new RegExp(re, "i").exec(t);
    if (m && fn(m.map((x) => (x || "").toLowerCase())) !== false)
      t = t.slice(0, m.index) + " " + t.slice(m.index + m[0].length);
    return !!m;
  };
  const SEP = "\\s*(?:to|till|until|through|–|—|-)\\s*",
    away = AWAYW.test(seg) || OUTW.test(seg) || UNWELLW.test(seg) || CANCELW.test(seg),
    span = (a, b) => {
      if (!a || !b) return false;
      if (b < a)
        b = b >= addDays(a, -7) ? addDays(b, 7) : iso(new Date(parse(b).setFullYear(parse(b).getFullYear() + 1)));
      if (b < a || b > addDays(a, 400)) return false;
      [R.date, R.to] = [a, b];
    };
  // the last word pair "2 to 9 January" has one month for both; "30 December to 4 January" has two
  if (
    !take(
      `\\b(?:from |between )?(\\d{1,2})(?:st|nd|rd|th)?(?:${SEP}| and | & )(\\d{1,2})(?:st|nd|rd|th)? ${MONRE}(,? 20\\d\\d)?\\b`,
      (m) => span(dateWords(`${m[1]} ${m[3]}${m[4]}`), dateWords(`${m[2]} ${m[3]}${m[4]}`)),
    ) &&
    !take(
      `\\b(?:from )?${MONRE} (\\d{1,2})(?:st|nd|rd|th)?${SEP}(\\d{1,2})(?:st|nd|rd|th)?(?!\\s*(?:am|pm|:))\\b`,
      (m) => span(dateWords(`${m[2]} ${m[1]}`), dateWords(`${m[3]} ${m[1]}`)),
    )
  )
    take(`\\b(?:from |between )?(${ONEDAY})(?:${SEP}| and (?=\\d))(${ONEDAY})(?=\\W)`, (m) => {
      const b = m[0].match(new RegExp(`${ONEDAY}(?=\\W*$)`, "i"))?.[0].toLowerCase(),
        a = b && m[0].slice(0, -b.length).toLowerCase(),
        names = !/\d|today|tomorrow/.test(m[0]);
      // "Monday to Friday" is every week, unless it is a trip
      return names && !away ? false : span(dateWords(a), dateWords(b));
    });
  take("\\b(?:every |on )?(?:alternate|alternative|every other|other) days?\\b", () => void (R.days = [1, 3, 5]));
  take(
    "\\b(?:on )?(?:every )?(?:alternate|alternative|other)\\s+(?:weeks?\\b)?|\\bfortnightly\\b|\\b(?:every|once in|once every) (?:2|two) weeks\\b",
    () => void (R.gap = 2),
  );
  take(
    `\\b(?:on )?(?:the |every )?(${ORDRE}(?:\\s*(?:,|and|&)\\s*${ORDRE})*)\\s+(?=(?:sun|mon|tue|wed|thu|fri|sat))`,
    (m) => {
      const n = [...m[1].matchAll(new RegExp(ORDRE, "g"))].map((x) => ORD[x[0]]);
      if (n.length < 2 && !/\bmonth|\bevery\b/i.test(seg)) return false;
      R.nth = n;
    },
  );
  if (R.nth) take("\\b(?:of |in )?(?:every|each|the|a) month\\b|\\bmonthly\\b", () => {});
  const EDGE = `(?:end of )?(?:the )?(?:${ONEDAY}|next week|this week|next month|${MONRE}(?! \\d))(?: 20\\d\\d)?`;
  take(`\\b(?:from|starting(?: from| on)?|beginning|starts?(?: from| on)?)\\s+(${EDGE})(?=\\W)`, (m) => {
    const w = m[1],
      d = dateWords(w);
    R.from =
      d ||
      (/next week/.test(w) ? addDays(monOf(today), 7) : /this week/.test(w) ? today : endOf(w)?.slice(0, 8) + "01");
  });
  take(`\\b(?:till|until|upto|up to|ends? (?:on|in))\\s+(${EDGE})(?=\\W)`, (m) => void (R.until = endOf(m[1])));
  take("\\bfor (?:the next )?(\\d{1,2}|an?|one|two|three|four|five|six|seven|ten) (day|week|month)s?\\b", (m) => {
    const n = NUMW[m[1]] || +m[1];
    R.len = m[2] === "day" ? n : m[2] === "week" ? n * 7 : n * 30;
  });
  // "next week" with no day named: the whole of it
  if (!R.date && !R.from && !dayNames(t).length)
    take(
      "\\b(next|this) week\\b",
      (m) =>
        void ([R.date, R.to] =
          m[1] === "next" ? [addDays(monOf(today), 7), addDays(monOf(today), 13)] : [today, addDays(monOf(today), 6)]),
    );
  R.rest = t.trim().replace(/\s+/g, " ");
  return R;
}
// the plan already saved that a sentence is about: the one that shares the most words with it
function planNamed(l) {
  const words = (x) => x.toLowerCase().match(/[a-z]{3,}/g) || [],
    has = new Set(words(l)),
    score = (e) => {
      const W = words(e.title),
        own = W.filter((w) => !/^(class|classes|tuition|lesson|practice|coaching|the|and)$/.test(w));
      return own.length ? own.filter((w) => has.has(w)).length : W.filter((w) => has.has(w)).length / 2;
    };
  return (S.events || [])
    .filter((e) => e.rep === "weekly" || (e.to || e.date) >= today)
    .map((e) => [score(e), e])
    .filter(([n]) => n)
    .sort((a, b) => b[0] - a[0])[0]?.[1];
}
/* sentences that change what is planned, instead of adding to it. Gives { items }, or { miss } when nothing in the plan
   fits, or null when the sentence is an ordinary plan */
function changeParse(seg) {
  const l = seg.toLowerCase(),
    D = planDates(seg),
    kid = S.child || "your child",
    one = (it) => ({
      items: [{ who: "both", keep: true, start: null, end: null, days: null, note: "", ...it, _src: seg }],
    });
  const M = MOVEW.exec(l);
  if (M) {
    const e = planNamed(l);
    if (!e) return { miss: titleOf(l.slice(0, M.index)) || seg };
    const after = l
        .slice(M.index + M[0].length)
        .replace(/^.*?\b(?:to|for|at|on)\s+(?!.*\bto\s+(?:sun|mon|tue|wed|thu|fri|sat|\d+ [a-z]))/, " "),
      before = l.slice(0, l.length - after.length),
      w = whenOf(" at " + after.trim()),
      len = e.start && e.end ? toMins(e.end) - toMins(e.start) : 60,
      always = /\bfrom now|permanent|\bevery\b|\b(?:sun|mon|tues|wednes|thurs|fri|satur)days\b/.test(l),
      day = dateWords(after);
    let start = w.start;
    // "to 6" for an evening class is 6 in the evening
    if (start && !/\d\s*(am|pm)/.test(after) && +start.slice(0, 2) < 12 && toMins(e.start || "16:00") >= 720)
      start = clock24(toMins(start) + 720);
    const end = start ? clock24(toMins(start) + len) : null;
    if (e.rep === "weekly" && (always || (!day && start && !dateWords(before))))
      return one({
        type: "update",
        id: e.id,
        title: e.title,
        days: always && dayNames(after).length ? dayNames(after) : null,
        start,
        end,
      });
    if (!day && !start) return null;
    const near =
        day && e.rep === "weekly" && !dateWords(before) ? nextOn(e, monOf(day) > today ? monOf(day) : today) : null,
      from = e.rep === "weekly" ? dateWords(before) || near || day || nextOn(e, today) : e.date;
    return one({
      type: "move",
      id: e.id,
      title: e.title,
      date: from,
      to: day || from,
      start: start || e.start,
      end: end || e.end,
    });
  }
  const range = (dflt) => {
    const date = D.date || D.from || dateWords(D.rest) || dflt,
      to = D.to || D.until || (D.len ? addDays(date, D.len - 1) : null);
    return { date, to: to > date ? to : null };
  };
  if (UNWELLW.test(l) && !APPTW.test(l) && !PASTW.test(l))
    return one({ type: "off", title: `${kid[0].toUpperCase() + kid.slice(1)} is unwell`, ...range(today) });
  if (CANCELW.test(l)) {
    const e = planNamed(l);
    if (e && STOPW.test(l))
      return one({ type: "stop", id: e.id, title: e.title, date: D.from || dateWords(D.rest) || today });
    const two = new RegExp(`\\b(${ONEDAY}) and (${ONEDAY})(?=\\W|$)`, "i").exec(l), // two dates, not the days between
      each = two && [two[1], two[0].slice(two[1].length + 5)].map(dateWords);
    if (e && each?.every(Boolean))
      return { items: each.flatMap((date) => one({ type: "cancel", id: e.id, title: e.title, date }).items) };
    if (e) return one({ type: "cancel", id: e.id, title: e.title, ...range(nextOn(e, today) || today) });
    if (/\b(lessons?|school|classes|study|studies|learning)\b/.test(l))
      return one({ type: "off", title: "No lessons", ...range(today) });
    if (/^(cancel|skip)\b/.test(l)) return null; // "cancel the milk" is a to-do
    return { miss: titleOf(D.rest.replace(new RegExp(CANCELW, "gi"), " ")) || seg };
  }
  if (PASTW.test(l)) {
    const wd = /\blast (sun|mon|tue|wed|thu|fri|sat)/.exec(l),
      back = wd
        ? ((parse(today).getDay() - DAYW[wd[1]] + 6) % 7) + 1
        : /\byesterday\b|\blast night\b/.test(l)
          ? 1
          : /\blast week\b/.test(l)
            ? 7
            : 0,
      title = seg
        .replace(/\b(?:yesterday|today|last (?:night|week|\w+day)|(?:this )?(?:morning|evening|afternoon))\b/gi, " ")
        .replace(/^\s*(?:we|i|she|he|they)\s+/i, "")
        .replace(/\s+/g, " ")
        .trim();
    return title && one({ type: "did", title: title[0].toUpperCase() + title.slice(1), date: addDays(today, -back) });
  }
  return null;
}
Object.assign(ACT, {
  evkeep(b) {
    const K = { ...(S.evkeep || {}) },
      id = b.dataset.id;
    K[id] ? delete K[id] : (K[id] = 1);
    S.evkeep = K;
    sfx("flip");
    toast(K[id] ? "Lessons stay on these days" : "Lessons paused. They move forward");
    commit();
  },
});
