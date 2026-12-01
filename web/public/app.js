
/* Content and fixed tables: DATA (filled in by the build), subjects, boards, defaults */
const DATA = window.DK_DATA;
// the build puts all content here (app/build/data.json)
// a track teaches only the subjects it has units for: the DeepKids track is written one subject at a time, and a board
// only the subjects it has books for (boards is the list the family picked; the plan follows the first)
const DK_OPEN = ["sci"];
const BOARD_CODES = ["ncert", "cambridge", "nios"];
const subjOpen = (board, boards, s) =>
  board === "combined"
    ? DK_OPEN.includes(s)
    : BOARD_CODES.includes(board)
      ? (boards?.length ? boards : [board]).some((b) => DATA.items.some((i) => i.board === b && i.subj === s))
      : true;
// boards that teach by age band, not class: each band serves these classes (our levels) with the lessons kept at `item`
const BOARD_BANDS = {
  nios: {
    bands: [
      { from: 1, to: 3, item: 3 },
      { from: 4, to: 5, item: 5 },
    ],
    note: "NIOS teaches in levels, not classes. Level A is the same as Class 3 (children join from age 7) and Level B the same as Class 5 (from age 9). We use Level A for Classes 1 to 3 and Level B for Classes 4 and 5.",
  },
};
// what a board has for a subject: its chapters, and how many have a full day plan or a DeepKids lesson to teach from
const boardSay = (xs) => {
  const plans = xs.filter((i) => i.c?.p).length,
    units = xs.filter((i) => i.c?.units?.length).length;
  return (
    `${xs.length} chapters` +
    (plans === xs.length
      ? ", each with a full plan"
      : plans
        ? ` · ${plans} with full plans`
        : units
          ? ` · ${units} with DeepKids lessons`
          : " · lesson plans coming soon")
  );
};
// the words beside a subject: how much there is to teach from, or that this track has none yet
const subjState = (board, boards, s) => {
  const bs = boards?.length ? boards : [board],
    units = Object.keys(DATA.units || {}).filter((id) => id.startsWith(s + ".")).length;
  if (subjOpen(board, boards, s))
    return [
      board === "combined"
        ? `${units} in-depth units across levels`
        : boardSay(DATA.items.filter((i) => i.subj === s && bs.includes(i.board))),
      "full",
    ];
  if (board !== "combined") return [`${bs.map((b) => CBN[b]).join(" and ")} has none yet`, "soon"];
  return [units ? `${units} in-depth units · opening soon` : "Opening soon", "soon"];
};
const SUBJ = { ...DATA.subjects, sci: "Science", wml: "Main lesson", wart: "Arts & handwork" },
  SUBJ_KEYS = Object.keys(SUBJ),
  UNIT_SUBJ = [...new Set(Object.keys(DATA.units || {}).map((id) => id.split(".")[0]))]; // subjects that have DeepKids units
DATA.prepgen.guide.wml =
  "Prepare tomorrow's story the night before so you can tell it in your own words. Keep the rhythm: circle, recall, new content, Main Lesson Book, practice, closing.";
DATA.prepgen.guide.wart =
  "Lay out the materials before you begin: a cloth on the table, water, the paper soaked for painting.";
DATA.prepgen.prep.wml = [
  ["read", 1, "Read tomorrow's story or lesson and practise telling it (10 min)", "The day plan in DeepKids"],
];
DATA.prepgen.prep.wart = [["act", 0, "Lay out today's art materials", "Around the house"]];
const BOARDS = {
  ncert: "NCERT / CBSE",
  cambridge: "Cambridge Primary",
  nios: "NIOS (Open Basic Education)",
  waldorf: "Waldorf",
};
const STATUS = { none: "Not started", learning: "Learning", completed: "Completed", mastered: "Mastered" };
const DAYN = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const DAYFULL = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
const DEF_DAYS = {
  math: [1, 2, 3, 4, 5],
  eng: [1, 2, 4, 5],
  hin: [2, 4],
  sci: [1, 2, 3, 4, 5],
  wml: [1, 2, 3, 4, 5],
  wart: [1, 2, 3, 4, 5],
};
const DEF_HPD = { math: 1, eng: 0.75, hin: 0.5, sci: 0.75, wml: 1.5, wart: 0.75 };
const DEF_DAY = {
  prepAt: "07:30",
  start: "09:30",
  brk: 15,
  lunch: "13:00",
  lunchMin: 45,
  eveAt: "20:30",
  endAt: "18:30",
};
(DATA.resources || []).forEach((r) => {
  r.concepts = r.concepts || [];
  r.strands = r.strands || [];
  r.subj = [].concat(r.subj || "sci");
});

/* Dates and times */
const iso = (d) => {
  const x = new Date(d);
  return x.getFullYear() + "-" + String(x.getMonth() + 1).padStart(2, "0") + "-" + String(x.getDate()).padStart(2, "0");
};
const parse = (s) => {
  const [y, m, d] = s.split("-").map(Number);
  return new Date(y, m - 1, d);
};
const fmt = (s) => parse(s).toLocaleDateString(undefined, { weekday: "short", day: "numeric", month: "short" });
const monday = () => {
  const d = new Date();
  d.setDate(d.getDate() - ((d.getDay() + 6) % 7));
  return iso(d);
};
const toMins = (s) => {
  const [h, m] = String(s || "0:0")
    .split(":")
    .map(Number);
  return h * 60 + (m || 0);
};
const clock = (m) => {
  m = Math.round(m);
  let h = Math.floor(m / 60) % 24,
    mm = String(m % 60).padStart(2, "0");
  const ap = h < 12 ? "am" : "pm";
  h = h % 12 || 12;
  return `${h}:${mm} ${ap}`;
};
const dayDefaults = () => ({ ...DEF_DAY, ...(S.day || {}) });
const daySettings = (date) => ({
  ...dayDefaults(),
  ...((S.dayW || {})[parse(date).getDay()] || {}),
  ...((S.dayOver || {})[date] || {}),
});
const addDays = (s, n) => {
  const d = parse(s);
  d.setDate(d.getDate() + n);
  return iso(d);
};
const shortDate = (d) =>
  (d ? parse(d) : new Date()).toLocaleDateString(undefined, { weekday: "short", day: "numeric", month: "short" });
const nowMin = () => {
  const d = new Date();
  return d.getHours() * 60 + d.getMinutes();
};
const mmss = (s) => `${Math.floor(s / 60)}:${String(Math.max(0, Math.round(s % 60))).padStart(2, "0")}`;

/* The family's saved state (S) and the screen's passing state (ui) */
let today = iso(new Date()),
  dayNo = Math.floor(parse(today) / 864e5);
function rollDay() {
  const t = iso(new Date());
  if (t === today) return false;
  today = t;
  dayNo = Math.floor(parse(today) / 864e5);
  _sess = null;
  ui.more = {};
  ui.jokes = {};
  ui.open = {};
  return true;
}
const fresh = () => ({
  setup: false,
  child: "",
  age: 6,
  board: "ncert",
  plus: true,
  subjects: ["math", "eng", "hin", "sci"],
  levels: { math: 1, eng: 1, hin: 1, sci: 1 },
  start: monday(),
  days: DEF_DAYS,
  hpd: DEF_HPD,
  progress: {},
  log: [],
  exps: [],
  skips: {},
  hrs: {},
  games: {},
  steps: {},
  tasks: {},
  ans: {},
  events: [],
  prep: {},
  tl: {},
  day: DEF_DAY,
  hideHow: false,
  updatedAt: 0,
});
let S = fresh(),
  store = null,
  saving = Promise.resolve(),
  saveTimer = null,
  syncMode = "device",
  tab = "today",
  ob = null;
const ui = {
  open: {},
  pm: 0,
  pv: "week",
  dump: {},
  ctab: {},
  qi: {},
  wsec: {},
  game: "word",
  jokes: {},
  more: {},
  sheet: null,
  back: null,
  sel: {},
  week: 0,
  wday: null,
  wview: "lanes",
  timer: null,
};
const answerOf = (k, id) => (S.ans[k] || {})[id];
function setA(k, id, v) {
  S.ans[k] = S.ans[k] || {};
  S.ans[k][id] = v;
}
let lastTap = 0;
const pname = () => (S.parent && S.parent.name) || ACCT;
const sid = (x) => x.kind + "|" + x.title;
let lastMin = -1,
  rang = {};

/* What every button does, by its data-act name. Each feature file adds its own buttons with Object.assign(ACT, {...});
   the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k). */
const ACT = {};
/* Shared pieces of UI: icons, the blob friends, pills, sounds, toasts, little celebrations */
const esc = (s) =>
  String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const fmtHours = (h) => (Math.round(h * 4) / 4).toString();
const mins = (h) => {
  const m = Math.round(h * 60);
  return m >= 60 ? `${fmtHours(m / 60)} h` : `${m} min`;
};
let audioCtx = null,
  soundOn = true;
function tone(f, t0, d, type = "sine", g = 0.12) {
  const o = audioCtx.createOscillator(),
    v = audioCtx.createGain(),
    t = audioCtx.currentTime + t0;
  o.type = type;
  o.frequency.setValueAtTime(f, t);
  v.gain.setValueAtTime(0, t);
  v.gain.linearRampToValueAtTime(g, t + 0.01);
  v.gain.exponentialRampToValueAtTime(0.001, t + d);
  o.connect(v).connect(audioCtx.destination);
  o.start(t);
  o.stop(t + d + 0.02);
}
const SFX = {
  tap: () => tone(660, 0, 0.07, "triangle", 0.08),
  tick: () => {
    tone(784, 0, 0.08);
    tone(1046, 0.07, 0.12);
  },
  ok: () => {
    tone(523, 0, 0.1);
    tone(659, 0.09, 0.1);
    tone(784, 0.18, 0.18);
  },
  no: () => {
    tone(220, 0, 0.18, "square", 0.05);
    tone(180, 0.12, 0.2, "square", 0.05);
  },
  flip: () => {
    tone(400, 0, 0.06, "triangle", 0.06);
    tone(600, 0.05, 0.08, "triangle", 0.06);
  },
  win: () => [523, 659, 784, 1046, 1318].forEach((f, i) => tone(f, i * 0.08, 0.22, "triangle", 0.1)),
  key: () => tone(900, 0, 0.03, "square", 0.03),
};
// counts every sound asked for, so onAct can tell a tap that made none
let sfxCount = 0;
function sfx(k) {
  sfxCount++;
  if (!soundOn || !SFX[k]) return;
  try {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === "suspended") audioCtx.resume();
    SFX[k]();
  } catch (e) {}
}
// which screen or lesson is open, for the website's visit counts (nothing the family typed is sent; absent elsewhere)
function track(screen, extra) {
  if (window.gtag) window.gtag("event", "screen_view", { screen_name: screen, ...extra });
}
// how long the app was on screen, sent each time it goes to the background or is closed (seconds only)
let visibleSince = Date.now();
function trackVisibleTime() {
  if (!document.hidden) {
    visibleSince = Date.now();
    return;
  }
  const seconds = Math.round((Date.now() - visibleSince) / 1000);
  if (window.gtag && seconds >= 3) window.gtag("event", "time_on_app", { seconds, transport_type: "beacon" });
}
// finishing something: the winning tune and confetti
function celebrate() {
  sfx("win");
  confetti();
}
// confetti and ribbons over the whole screen for about three seconds: a burst from the middle and a rain from the
// top. Drawn inside an open pop-up when there is one (a pop-up sits above everything else on the page)
function confetti() {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const c = document.createElement("canvas"),
    W = innerWidth,
    H = innerHeight;
  c.className = "confetti";
  c.width = W;
  c.height = H;
  (document.querySelector("dialog[open]") || document.body).appendChild(c);
  const x = c.getContext("2d"),
    cols = ["#F2603F", "#FFB21E", "#38A862", "#3E86F5", "#8C5CF0", "#F06BA8"],
    R = Math.random,
    P = [
      ...Array.from({ length: 70 }, () => ({
        x: W / 2,
        y: H * 0.55,
        vx: (R() - 0.5) * 16,
        vy: -R() * 16 - 6,
        ribbon: R() < 0.3,
      })),
      ...Array.from({ length: 90 }, () => ({
        x: R() * W,
        y: -R() * H * 0.6,
        vx: (R() - 0.5) * 2,
        vy: R() * 3 + 2,
        ribbon: R() < 0.45,
      })),
    ].map((p) => ({ ...p, r: R() * 6 + 5, c: cols[(R() * 6) | 0], a: R() * 6, w: R() * 6 }));
  let n = 0;
  (function f() {
    x.clearRect(0, 0, W, H);
    P.forEach((p) => {
      p.x += p.vx + Math.sin(p.w + n / 9) * (p.ribbon ? 1.6 : 0.6);
      p.y += p.vy;
      p.vy = Math.min(p.vy + 0.32, p.ribbon ? 4 : 7);
      p.vx *= 0.98;
      p.a += p.ribbon ? 0.05 : 0.2;
      x.save();
      x.translate(p.x, p.y);
      x.rotate(p.a);
      x.fillStyle = x.strokeStyle = p.c;
      if (p.ribbon) {
        x.lineWidth = 4;
        x.lineCap = "round";
        x.beginPath();
        for (let k = 0; k <= 6; k++) x.lineTo(Math.sin(k + n / 5 + p.w) * 5, k * 5 - 15);
        x.stroke();
      } else x.fillRect(-p.r / 2, -p.r / 2, p.r, p.r * 0.6);
      x.restore();
    });
    if (++n < 190) requestAnimationFrame(f);
    else c.remove();
  })();
}
function toast(m, ms) {
  document.querySelectorAll(".toast").forEach((t) => t.remove());
  const t = document.createElement("div");
  t.className = "toast";
  t.textContent = m;
  // inside the open dialog on top (a sheet, the chat, a unit), or the message would be hidden behind it
  ([...document.querySelectorAll("dialog[open]")].pop() || document.body).appendChild(t);
  setTimeout(() => t.remove(), ms || Math.max(2200, m.length * 60));
  iamLook();
}
const ICONS = {
  grid: '<rect x="4" y="4" width="7" height="7" rx="2.5"/><rect x="13" y="4" width="7" height="7" rx="2.5"/><rect x="4" y="13" width="7" height="7" rx="2.5"/><circle cx="16.5" cy="16.5" r="3.5"/>',
  today:
    '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
  week: '<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h2M12 14h2M16 14h.5"/>',
  library: '<path d="M4 4.5h4.5v15H4zM10 4.5h4.5v15H10zM16 5.5l3.8-1 3 14.2-3.8 1z" transform="translate(-1 0)"/>',
  tasks:
    '<path d="M10 6.5h10M10 12h10M10 17.5h10"/><path d="M3.5 6.5l1.6 1.6 2.7-2.9M3.5 12l1.6 1.6 2.7-2.9M3.5 17.5l1.6 1.6 2.7-2.9"/>',
  journey: '<path d="M3 20l6.5-11 4.5 7 2.5-3.5L21 20z"/><path d="M9.5 9V3.5l4 1.5-4 1.5"/>',
  read: '<path d="M3.5 5.5c0-.8.7-1.5 1.5-1.5h6v16H5a1.5 1.5 0 0 1-1.5-1.5zM20.5 5.5c0-.8-.7-1.5-1.5-1.5h-6v16h6c.8 0 1.5-.7 1.5-1.5z"/>',
  learn:
    '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.6 10.8c.7.5 1.1 1.3 1.1 2.2h5c0-.9.4-1.7 1.1-2.2A6 6 0 0 0 12 3z"/>',
  ws: '<path d="M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3"/>',
  exp: '<path d="M9 3h6M10 3v6l-5.2 9.1A2 2 0 0 0 6.5 21h11a2 2 0 0 0 1.7-2.9L14 9V3M7.2 15h9.6"/>',
  act: '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
  game: '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M9 9h.01M15 15h.01M15 9h.01M9 15h.01M12 12h.01" stroke-width="3"/>',
  proj: '<path d="M14 3.5l6.5 6.5-3 3L11 6.5zM11.5 7l-8 8 4 4 8-8"/>',
  prep: '<path d="M9 3.5h6v3H9zM7 5H5v16h14V5h-2M8.5 13l2.5 2.5 4.5-5"/>',
  event: '<path d="M5 21V4h11.5l-2.2 4 2.2 4H5"/>',
  warm: '<circle cx="12" cy="12" r="9"/><path d="M8.5 14a4 4 0 0 0 7 0M9 9.5h.01M15 9.5h.01" stroke-width="2.2"/>',
  brk: '<path d="M5 9h11v4a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5zM16 10.5h1.5a2 2 0 0 1 0 4H16M8.5 3.5v2.5M12 3.5v2.5"/>',
  exps: '<path d="M12 21v-8M12 13c0-4-3-6.5-7.5-6.5 0 4.2 3 6.5 7.5 6.5zM12 11c0-3.5 2.4-6.5 7-6.5 0 3.5-2.4 6.5-7 6.5z"/>',
  check: '<path d="M5 12.5l4.5 4.5L19 7.5" stroke-width="2.4"/>',
  close: '<path d="M6 6l12 12M18 6L6 18"/>',
  filter: '<path d="M4 6h16M7 12h10M10 18h4"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  again: '<path d="M4.5 12a7.5 7.5 0 1 0 2.4-5.5M4.5 4v4.5H9"/>',
  next: '<path d="M9 6l6 6-6 6"/>',
  back: '<path d="M15 6l-6 6 6 6"/>',
  sound: '<path d="M4 9.5v5h3.5L13 19V5L7.5 9.5zM16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>',
  mute: '<path d="M4 9.5v5h3.5L13 19V5L7.5 9.5zM17 9.5l4.5 5M21.5 9.5L17 14.5"/>',
  play: '<path d="M8 5.5v13l10.5-6.5z"/>',
  pause: '<path d="M9 5.5v13M15 5.5v13" stroke-width="2.4"/>',
  spark: '<path d="M12 3l2.2 6.3L20.5 12l-6.3 2.2L12 20.5l-2.2-6.3L3.5 12l6.3-2.7z"/>',
  words:
    '<rect x="3.5" y="5" width="17" height="14" rx="3"/><path d="M7 15.5l2.5-7 2.5 7M7.9 13h3.2M14.5 15.5v-4.5M14.5 12.5a2 2 0 1 1 0 .1"/>',
  puzzle:
    '<path d="M5 9h3a2 2 0 1 1 4 0h3v3a2 2 0 1 1 0 4v3h-3a2 2 0 1 0-4 0H5v-3a2 2 0 1 0 0-4z" transform="translate(1 -1.5)"/>',
  quiz: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01" stroke-width="2.2"/>',
  maths: '<path d="M7 4.5v5M4.5 7h5M14.5 7h5M5 15l4 4M9 15l-4 4M14.5 15.5h5M14.5 18.5h5"/>',
  song: '<path d="M9 18V6l10-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="16.5" cy="16" r="2.5"/>',
  roots:
    '<path d="M12 12V3.5M12 7c-2.5-2.5-5-2.5-6.5-2 .3 2.3 3 4 6.5 3.5M12 7c2.5-2.5 5-2.5 6.5-2-.3 2.3-3 4-6.5 3.5M4 12h16M12 12v4l-3 4M12 16l3 4M9 14l-3 2M15 14l3 2"/>',
};
const icon = (n, c = "") =>
  `<svg class="ico ${c}" viewBox="0 0 24 24" aria-hidden="true">${ICONS[n] || ICONS.spark}</svg>`;
const KIND_LABELS = {
  read: "Read together",
  learn: "Learn & think",
  ws: "Worksheet",
  exp: "Experiment",
  act: "Activity",
  game: "Game",
  proj: "Project",
  step: "Step",
};
// who a thing on the day is for: the parent, both together, or the child (by name)
const ROLE = {
  you: "For parent",
  both: "Together",
  get kid() {
    return S.child || "Child";
  },
  out: "Outing",
  free: "Break",
};
const pillS = (s) => `<span class="pill ${s}">${STATUS[s]}</span>`;
const subjClass = (s) => "s-" + s;
/* a short random id for anything the family adds (an event, a note, a book…) */
const newId = () => Math.random().toString(36).slice(2, 9);
const setSheetTitle = (t) => (document.getElementById("sheetTitle").textContent = t);
const MTIPS = [
  "Tap Start when you're both ready. No rush.",
  "Did it already? Tap the tick and choose.",
  "Busy day? Later today moves it out of the way.",
  "Photos of work go in Add photos.",
  "Tell me plans in the Planner, like a message.",
  "Small steps every day add up.",
  "Need a break? That's part of learning too.",
];
function streak() {
  const ds = new Set(S.log.filter((l) => l.kind !== "skipped").map((l) => l.date));
  let n = 0,
    d = ds.has(today) ? today : addDays(today, -1);
  while (ds.has(d)) {
    n++;
    d = addDays(d, -1);
  }
  return n;
}
// the type scale for documents that open in their own window (printables), which don't get the app's stylesheet
const FSVARS = ":root{--fs-1:11px;--fs-2:12px;--fs-3:14px;--fs-4:16px;--fs-5:18px;--fs-6:22px;--fs-7:28px;--fs-8:34px}";
// a tab strip that scrolls sideways keeps its chosen tab fully in view, in the middle when there is room
function segIntoView() {
  document.querySelectorAll(".seg").forEach((s) => {
    const on = s.querySelector('[aria-pressed="true"]');
    if (!on || s.scrollWidth <= s.clientWidth) return;
    const a = s.getBoundingClientRect(),
      b = on.getBoundingClientRect();
    s.scrollLeft += b.left - a.left - (a.width - b.width) / 2;
  });
}
// when the last of the day's DeepKids items is ticked, cheer once for the day
function dayCheer() {
  const it = dayPlan(today).filter((i) => isTask(i) && OURS(i)),
    p = it.length ? it.filter((i) => i.done).length / it.length : 0,
    prev = ui.dayShare ?? p;
  ui.dayShare = p;
  if (p === 1 && prev < 1 && Date.now() - lastTap < 5000 && !(S.cel || {})[today]) {
    S.cel = { [today]: 1 };
    setTimeout(() => {
      sfx("win");
      confetti();
      toast(`All done for today! ${S.child || ""} did great.`.replace(" !", "!"));
    }, 500);
    setTimeout(save, 0);
  }
}
const CHEER = ["Nice!", "Shabash!", "Well done!", "Lovely!", "One more done!", "Super!"];
function burst(x, y, txt) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const e = document.createElement("div");
  e.className = "burst";
  e.textContent = txt;
  e.style.left = x + "px";
  e.style.top = y + "px";
  document.body.appendChild(e);
  setTimeout(() => e.remove(), 900);
}
function keepInputs(root) {
  const o = {};
  root.querySelectorAll("input[id],textarea[id],select[id]").forEach((e) => {
    if (e.dataset.dirty && e.type !== "file") o[e.id] = e.type === "checkbox" ? e.checked : e.value;
  });
  const a = document.activeElement;
  return {
    o,
    focus: a && root.contains(a) && a.id ? a.id : null,
    sel: a && typeof a.selectionStart === "number" ? a.selectionStart : null,
  };
}
function restoreInputs(root, k) {
  Object.entries(k.o).forEach(([id, v]) => {
    const e = root.querySelector("#" + CSS.escape(id));
    if (!e) return;
    if (e.type === "checkbox") e.checked = v;
    else e.value = v;
    e.dataset.dirty = "1";
  });
  if (k.focus) {
    const e = root.querySelector("#" + CSS.escape(k.focus));
    if (e && document.activeElement !== e) {
      e.focus({ preventScroll: true });
      try {
        if (k.sel != null) e.setSelectionRange(k.sel, k.sel);
      } catch (x) {}
    }
  }
}
function clearIn(id) {
  document.querySelectorAll("#" + CSS.escape(id)).forEach((e) => {
    e.value = "";
    delete e.dataset.dirty;
  });
}
function rng(seed) {
  let s = (seed * 9973) % 233280 || 7;
  return () => (s = (s * 9301 + 49297) % 233280) / 233280;
}
function blobD(seed, cx = 50, cy = 56, r = 37, n = 7) {
  const R = rng(seed),
    P = [...Array(n)].map((_, i) => {
      const a = (i / n) * Math.PI * 2 - Math.PI / 2,
        k = 0.86 + R() * 0.26;
      return [cx + Math.cos(a) * r * k, cy + Math.sin(a) * r * k];
    });
  const f = (v) => v.toFixed(1);
  let d = `M${f(P[0][0])},${f(P[0][1])}`;
  for (let i = 0; i < n; i++) {
    const p0 = P[(i - 1 + n) % n],
      p1 = P[i],
      p2 = P[(i + 1) % n],
      p3 = P[(i + 2) % n];
    d += ` C${f(p1[0] + (p2[0] - p0[0]) / 6)},${f(p1[1] + (p2[1] - p0[1]) / 6)} ${f(p2[0] - (p3[0] - p1[0]) / 6)},${f(p2[1] - (p3[1] - p1[1]) / 6)} ${f(p2[0])},${f(p2[1])}`;
  }
  return d + "Z";
}
function blob(col, seed = 1, mood = "happy", cls = "bl", attrs = "") {
  const k = "#2B2340";
  const eyes =
    mood === "sleepy"
      ? `<path d="M35 52q6 5 12 0M53 52q6 5 12 0" stroke="${k}" stroke-width="3.4" fill="none" stroke-linecap="round"/>`
      : `<ellipse cx="41" cy="51" rx="4.3" ry="5.4" fill="${k}"/><ellipse cx="59" cy="51" rx="4.3" ry="5.4" fill="${k}"/><circle cx="42.5" cy="48.8" r="1.6" fill="#fff"/><circle cx="60.5" cy="48.8" r="1.6" fill="#fff"/>`;
  const mouth =
    mood === "wow"
      ? `<ellipse cx="50" cy="64" rx="4" ry="5" fill="${k}"/>`
      : mood === "calm"
        ? `<path d="M45 63h10" stroke="${k}" stroke-width="3.4" stroke-linecap="round"/>`
        : `<path d="M43 61q7 7.5 14 0" stroke="${k}" stroke-width="3.4" fill="none" stroke-linecap="round"/>`;
  return `<svg class="${cls}" ${attrs} viewBox="0 0 100 100" aria-hidden="true"><path d="${blobD(seed)}" fill="${col}"/><circle cx="32" cy="61" r="4.6" fill="#FF6F9F" opacity=".45"/><circle cx="68" cy="61" r="4.6" fill="#FF6F9F" opacity=".45"/>${eyes}${mouth}</svg>`;
}
const PAL = ["var(--aqua)", "var(--gum)", "var(--sun)", "var(--pist)", "var(--peri)", "var(--tang)", "var(--sky)"];
const SUBJ_BLOB = {
  math: ["var(--aqua)", 3],
  eng: ["var(--gum)", 7],
  hin: ["var(--tang)", 11],
  sci: ["var(--forest)", 5],
  wml: ["var(--sun)", 13],
  wart: ["var(--gum)", 17],
};
function sblob(s, mood = "happy", cls = "bl", attrs = "") {
  const b = SUBJ_BLOB[s] || ["var(--peri)", 2];
  return blob(b[0], b[1], mood, cls, attrs);
}
const kidBlob = (cls = "bl", mood = "happy", attrs = "") => blob("var(--sky)", 13, mood, cls, attrs);
const youBlob = (cls = "bl", mood = "happy", attrs = "") => blob("var(--peri)", 17, mood, cls, attrs);
function flower(x, y, col, i, bloomed, isNow) {
  if (!bloomed)
    return `<g class="${isNow ? "bob" : "sway"}"><path d="M${x} ${y}v-16" stroke="var(--forest)" stroke-width="3" stroke-linecap="round"/><path d="M${x} ${y - 8}q-9-2-11-10q9 0 11 8zM${x} ${y - 11}q9-3 10-11q-9 1-10 9z" fill="var(--forest)"/>${isNow ? `<path d="M${x + 13} ${y - 34}l2.2 4.4 4.4 2.2-4.4 2.2-2.2 4.4-2.2-4.4-4.4-2.2 4.4-2.2z" fill="#fff"/>` : ""}</g>`;
  const h = 34 + (i % 3) * 9,
    cy = y - h,
    pet = [0, 72, 144, 216, 288]
      .map((a) => {
        const r = (a * Math.PI) / 180,
          px = x + Math.cos(r) * 9.5,
          py = cy + Math.sin(r) * 9.5;
        return `<ellipse cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" rx="8" ry="6.2" transform="rotate(${a} ${px.toFixed(1)} ${py.toFixed(1)})" fill="${col}"/>`;
      })
      .join("");
  return `<g class="bloom" style="animation-delay:${(i * 0.07).toFixed(2)}s"><g class="sway" style="animation-delay:${(i * 0.3).toFixed(1)}s"><path d="M${x} ${y}V${cy}" stroke="var(--forest)" stroke-width="3.2" stroke-linecap="round"/><path d="M${x} ${y - 12}q-12-2-14-12q12 0 14 10z" fill="var(--forest)"/>${pet}<circle cx="${x}" cy="${cy}" r="7.5" fill="var(--sun)"/><circle cx="${x - 2.6}" cy="${cy - 1}" r="1.3" fill="#2B2340"/><circle cx="${x + 2.6}" cy="${cy - 1}" r="1.3" fill="#2B2340"/><path d="M${x - 2.6} ${cy + 2.2}q2.6 2.6 5.2 0" stroke="#2B2340" stroke-width="1.3" fill="none" stroke-linecap="round"/></g></g>`;
}
function pathMap(units) {
  const n = units.length;
  if (!n) return "";
  const step = 118,
    top = 56,
    H = top + n * step,
    xs = [50, 78, 50, 22];
  const P = units.map((u, i) => [xs[i % 4], top + i * step]);
  let d = `M${P[0][0]} ${P[0][1]}`;
  for (let i = 1; i < n; i++)
    d += ` C${P[i - 1][0]} ${P[i - 1][1] + step * 0.55} ${P[i][0]} ${P[i][1] - step * 0.55} ${P[i][0]} ${P[i][1]}`;
  const nextI = units.findIndex((u) => rank[statusOf(u.k)] < 2);
  const deco = units
    .map((u, i) =>
      i % 3 === 1
        ? `<div style="position:absolute;left:${100 - xs[i % 4] > 50 ? 88 : 6}%;top:${P[i][1] - 30}px;width:34px">${blob(PAL[(i + 2) % PAL.length], 40 + i, "sleepy", "", 'width="34" height="34"')}</div>`
        : "",
    )
    .join("");
  return `<div class="pathmap" style="height:${H}px"><svg viewBox="0 0 100 ${H}" preserveAspectRatio="none" aria-hidden="true"><path d="${d}" fill="none" stroke="var(--soil)" stroke-width="26" stroke-linecap="round" vector-effect="non-scaling-stroke"/><path d="${d}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round" vector-effect="non-scaling-stroke" opacity=".8"/></svg>${deco}
   ${units
     .map((u, i) => {
       const cs = statusOf(u.k),
         ts = u.c?.x ? chapterTasks(u) : null,
         td = ts ? ts.filter((a) => taskDone(u.k, a[0])).length : 0;
       return `<button class="node ${subjClass(u.subj)} ${cs} ${i === nextI ? "next" : ""}" style="left:${P[i][0]}%;top:${P[i][1] + 12}px" data-act="chapter" data-k="${u.k}">${i === nextI ? kidBlob("", "happy", 'width="34" height="34" style="margin-bottom:-10px"') : ""}<span class="dot">${rank[cs] >= 2 ? `<svg width="28" height="28" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z" fill="#fff"/></svg>` : /^\d+$/.test(u.n) ? u.n : esc(u.n)}</span><span class="lbl">${esc(u.title)}</span><span class="sub">${ts ? `${td}/${ts.length} tasks · ` : ""}${STATUS[cs]}</span></button>`;
     })
     .join("")}</div>`;
}

/* Saving and loading, accounts, export and import */
let ACC = null,
  DBR = null,
  UIDR = null,
  unsub = null;
const LSK_GUEST = "dk-state-guest";
const LSK = () => "dk-state-" + (ACC || "guest");
const lsGet = (k) => {
    try {
      return localStorage.getItem(k);
    } catch (e) {
      return null;
    }
  },
  lsSet = (k, v) => {
    try {
      localStorage.setItem(k, v);
    } catch (e) {}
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
      const ls = lsGet(LSK());
      if (ls) S = { ...fresh(), ...JSON.parse(ls) };
    } catch (e) {}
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
  let local = null;
  try {
    const ls = lsGet(LSK());
    if (ls) local = JSON.parse(ls);
  } catch (e) {}
  // the first Google sign-in after using the app without one keeps the family made as a guest
  if (!local && acct.startsWith("g") && acct !== "guest") {
    const gs = lsGet(LSK_GUEST);
    if (gs) {
      try {
        local = JSON.parse(gs);
        lsSet(LSK_GUEST + "-kept", gs);
        lsDel(LSK_GUEST);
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
  S = { ...fresh(), ...(local || {}) };
  ob = null;
  if (S.setup || !DBR) render();
  if (DBR) {
    ui.acctLoading = !S.setup; // until the saved family arrives, don't show set-up
    try {
      store = DBR.doc("data/users/" + UIDR + "/acct_" + acct);
      const snap = await store.get();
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
      const hasOwn = [local, remote, legacy].some((x) => x?.setup),
        older = !known.adopted && !hasOwn && acct.startsWith("g") ? await olderFamilies(acct) : [];
      let cands = [local, remote, legacy]
        .filter((x) => x && x.setup !== undefined)
        .sort((a, b) => (b.updatedAt || 0) - (a.updatedAt || 0));
      if (older.length)
        cands = [...older, ...cands.filter((x) => x.setup)].sort(
          (a, b) => JSON.stringify(b).length - JSON.stringify(a).length,
        );
      if (cands.length) {
        let m = cands[0];
        cands.slice(1).forEach((c) => (m = mergeIn(m, c)));
        S = { ...fresh(), ...m };
        ob = null;
      }
      if (name && !S.parent?.name) S.parent = { ...(S.parent || {}), name };
      S.acct = acct;
      S.updatedAt = older.length ? Date.now() : Math.max(S.updatedAt || 0, 1);
      await store.set(JSON.parse(JSON.stringify(S)));
      await DBR.doc("data/users/" + UIDR + "/session").set({ acct, at: Date.now(), migrated: true, adopted: true });
      lsSet(LSK(), JSON.stringify(S));
      syncMode = "account";
      lastSaved = Date.now();
      unsub = store.onSnapshot(
        (s) => {
          const r = s.exists ? s.data() : null;
          if (r && r.setup !== undefined && (r.updatedAt || 0) > (S.updatedAt || 0)) {
            S = { ...fresh(), ...r };
            lsSet(LSK(), JSON.stringify(S));
            render();
          }
        },
        () => {},
      );
    } catch (e) {
      console.warn("account sync failed", e);
      store = null;
      syncMode = "device";
    }
    ui.acctLoading = false;
  } else {
    if (name && !S.parent?.name) S.parent = { ...(S.parent || {}), name };
    S.acct = acct;
    lsSet(LSK(), JSON.stringify(S));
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
// two copies of a list of records with ids (work photos, moments): every record, the newer copy's fields winning
function mergeById(a, b) {
  if (!Array.isArray(a) && !Array.isArray(b)) return a;
  const m = new Map();
  [...(Array.isArray(b) ? b : []), ...(Array.isArray(a) ? a : [])].forEach(
    (w) => w && w.id && m.set(w.id, { ...(m.get(w.id) || {}), ...w }),
  );
  return [...m.values()];
}
function mergeIn(a, b) {
  const key = (l) => l.date + "|" + l.key + "|" + l.kind,
    seen = new Set((a.log || []).map(key));
  const log = [...(a.log || []), ...(b.log || []).filter((l) => !seen.has(key(l)))]
    .sort((x, y) => (x.date < y.date ? 1 : x.date > y.date ? -1 : 0))
    .slice(0, 3000);
  const progress = { ...(b.progress || {}), ...(a.progress || {}) };
  Object.entries(b.progress || {}).forEach(([k, q]) => {
    const p = (a.progress || {})[k];
    if (p && (q.sessions || 0) > (p.sessions || 0))
      progress[k] = { ...p, sessions: q.sessions, status: rank[q.status] > rank[p.status] ? q.status : p.status };
  });
  const keep = (o) => Object.fromEntries(Object.entries(o || {}).filter(([, v]) => v !== "" && v != null));
  return {
    ...a,
    log,
    progress,
    steps: { ...(b.steps || {}), ...(a.steps || {}) },
    prep: { ...(b.prep || {}), ...(a.prep || {}) },
    tasks: { ...(b.tasks || {}), ...(a.tasks || {}) },
    ans: { ...(b.ans || {}), ...(a.ans || {}) },
    games: { ...(b.games || {}), ...(a.games || {}) },
    wk: { ...(b.wk || {}), ...(a.wk || {}) },
    quiz: { ...(b.quiz || {}), ...(a.quiz || {}) },
    work: mergeById(a.work, b.work),
    moments: mergeById(a.moments, b.moments),
    interests: mergeById(a.interests, b.interests),
    mins: (() => {
      const m = { ...(b.mins || {}) };
      Object.entries(a.mins || {}).forEach(([k, v]) => {
        m[k] = Math.max(v, m[k] || 0);
      });
      return m;
    })(),
    cal: (a.cal?.at || 0) >= (b.cal?.at || 0) ? a.cal : b.cal,
    school: { ...(b.school || {}), ...(a.school || {}) },
    evlog: { ...(b.evlog || {}), ...(a.evlog || {}) },
    evoff: { ...(b.evoff || {}), ...(a.evoff || {}) },
    snz: { ...(b.snz || {}), ...(a.snz || {}) },
    rem: { ...(b.rem || {}), ...(a.rem || {}) },
    parent: { ...keep(b.parent), ...keep(a.parent) },
  };
}
// wipes this log-in's family (plan, progress, classes, notes), so the welcome slides, sign-in and set-up can be tried afresh
async function deleteProfile() {
  const acct = ACC;
  clearTimeout(saveTimer);
  S = fresh();
  S.acct = acct;
  S.updatedAt = Date.now();
  lsSet(LSK(), JSON.stringify(S));
  lsDel("dk-backup-" + acct);
  lsSet("dk-known", JSON.stringify(JSON.parse(lsGet("dk-known") || "[]").filter((x) => x.acct !== acct)));
  if (store) await writeNow().catch(() => {});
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
let lastSaved = 0;
function writeNow() {
  const body = JSON.parse(JSON.stringify(S));
  const p = saving
    .then(() => store.set(body))
    .then(
      () => {
        syncMode = "account";
        lastSaved = Date.now();
        return true;
      },
      () => {
        syncMode = "device";
        return false;
      },
    );
  saving = p.then(() => {});
  return p;
}
function save() {
  if (!ACC) return;
  lsSet(LSK(), JSON.stringify(S));
  if (!store) return;
  clearTimeout(saveTimer);
  saveTimer = setTimeout(writeNow, 600);
}
async function saveNow() {
  if (!ACC) return false;
  lsSet(LSK(), JSON.stringify(S));
  if (!store) return false;
  clearTimeout(saveTimer);
  return writeNow();
}
const commit = () => {
  S.updatedAt = Date.now();
  save();
  render();
};
/* A family keeps only the subjects its track or boards have units for; progress in the others is kept */
function subjTrim() {
  if (!S?.setup || S.board === "waldorf" || S.board === "none") return;
  const keep = S.subjects.filter((s) => subjOpen(S.board, boardsOn(), s));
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
  <div class="row" style="gap:10px;flex-wrap:wrap"><button class="btn soft sm" data-act="dexport" ${P ? "disabled" : ""}>${P?.what === "out" ? esc(P.msg) : "Save a copy"}</button><label class="btn line sm pointer">${P?.what === "in" ? esc(P.msg) : "Bring in a copy"}<input type="file" id="importFile" accept=".zip,.json,application/zip,application/json" hidden ${P ? "disabled" : ""}></label></div>`;
}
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
  const W = S.work || [];
  for (const w of W) {
    i++;
    ui.dx.msg = `Adding photos (${i} of ${W.length})…`;
    renderSheet();
    try {
      const r = await fetch("/_blob/" + encodeURIComponent(w.id));
      if (!r.ok) throw 0;
      files.push({ name: "photos/" + encodeURIComponent(w.id), data: await r.blob() });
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
    } else data = JSON.parse(await file.text());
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
      `Bring in ${st.child || "this family"}'s data? It replaces what's on this device now. Your current data is kept as a backup file first.`,
    )
  )
    return;
  try {
    const bk = JSON.stringify({ app: "DeepKids", v: 1, exported: new Date().toISOString(), state: S });
    lsSet("dk-backup-" + (ACC || "guest"), bk);
  } catch (e) {}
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
  S = { ...fresh(), ...st, acct: S.acct };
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

/* Boards, levels and syllabus: which chapters and topics a child does, in what order */
const boardsOn = () =>
  S.board === "combined"
    ? ["combined", "ncert", "cambridge", "nios"]
    : S.board === "none"
      ? []
      : S.boards?.length
        ? S.boards
        : [S.board];
const modeOf = () => S.mode || (S.board === "none" ? "plus" : S.plus ? "booksplus" : "books");
let SHARED = { topics: [] };
const genUnit = (g) => ({
  k: "gen|" + g.id,
  board: "gen",
  subj: g.subj,
  level: g.level || 1,
  book: "DeepKids track",
  n: "★",
  title: g.name,
  dk: [],
  gen: g,
});
function genUnits(subj, lvl) {
  const ex = (S.extra || {})[subj] || [];
  return SHARED.topics
    .filter(
      (g) =>
        g.subj === subj &&
        ((g.level || 1) === lvl || (lvl === S.levels[subj] && (g.level || 1) < lvl)) &&
        ex.includes("gen|" + g.id),
    )
    .map(genUnit);
}
// the lessons a board keeps for a class: a board with age bands (NIOS Level A, Level B) gives its band's lessons to each class in it
const bandItem = (board, lvl) =>
  BOARD_CODES.includes(S.board)
    ? (BOARD_BANDS[board]?.bands.find((b) => lvl >= b.from && lvl <= b.to)?.item ?? lvl)
    : lvl;
// the classes a family's boards have lessons for in a subject
const boardClasses = (boards, s) =>
  [1, 2, 3, 4, 5].filter((l) =>
    boards.some((b) => DATA.items.some((i) => i.board === b && i.subj === s && i.level === bandItem(b, l))),
  );
// only a Waldorf family, whose subjects the boards do not write, borrows another board's lessons where its own has none
const BORROW = () => (S.board === "waldorf" ? BOARD_CODES : []);
function collateAt(subj, lvl) {
  const bo = [...boardsOn()];
  if (S.board === "waldorf" && !DATA.items.some((i) => i.subj === subj && i.level === lvl && bo.includes(i.board)))
    for (const f of BORROW())
      if (DATA.items.some((i) => i.subj === subj && i.level === lvl && i.board === f)) {
        bo.push(f);
        break;
      }
  return {
    board: DATA.items.filter((i) => i.subj === subj && bo.includes(i.board) && i.level === bandItem(i.board, lvl)),
    gen: genUnits(subj, lvl),
    ex: addedUnits(subj, lvl),
  };
}
function addedUnits(subj, lvl) {
  if (lvl !== S.levels[subj]) return [];
  const ex = (S.extra || {})[subj] || [];
  return [...DATA.items, ...myBookItems(), ...liveItems()].filter(
    (i) => i.subj === subj && ex.includes(i.k) && !(boardsOn().includes(i.board) && i.level >= lvl),
  );
}
const collate = (s) => collateAt(s, S.levels[s]);
function plannedAt(s, l) {
  // the DeepKids track follows its own topic list for the class
  const L = S.board === "combined" && DATA.combined?.[s]?.[l];
  if (L) {
    const c = collateAt(s, l),
      m = modeOf(),
      seen = new Set(),
      base = [];
    L.forEach((e) =>
      (e.k ? [e.k] : e.use || []).forEach((k) => {
        const u = unitByK(k);
        if (u && !seen.has(k)) {
          seen.add(k);
          base.push(u);
        }
      }),
    );
    // a class's own units first; the earlier-class units of its topics follow, so the plan starts at the class they chose
    const all = fxExpand(base),
      early = (u) => u.board === "unit" && u.level < l;
    return orderUnits(
      s,
      [...all.filter((u) => !early(u)), ...all.filter(early)],
      [...c.ex, ...c.gen],
      m === "plus" ? 1 : 2,
    );
  }
  const c = collateAt(s, l),
    m = modeOf();
  let base = [];
  for (const b of [...boardsOn(), ...BORROW()]) {
    const u = c.board.filter((i) => i.board === b);
    if (u.length) {
      base = u;
      break;
    }
  }
  if (boardsOn()[0] === "combined") base = fxTrack(base, s, l);
  return orderUnits(s, base, [...c.ex, ...c.gen], m === "plus" ? 1 : 2);
}
function orderUnits(s, base, extra, every) {
  const later = (S.later || {})[s] || [],
    nx = (S.next || {})[s] || [];
  let b = (S.shuffle || {})[s] ? smartShuffle(base, s) : base;
  const out = [];
  if (!b.length || !extra.length) out.push(...b, ...extra);
  else {
    let j = 0;
    b.forEach((u, i) => {
      out.push(u);
      if ((i + 1) % every === 0 && j < extra.length) out.push(extra[j++]);
    });
    out.push(...extra.slice(j));
  }
  const front = nx.map((k) => out.find((u) => u.k === k)).filter(Boolean),
    back = out.filter((u) => later.includes(u.k) && !nx.includes(u.k));
  return [...front, ...out.filter((u) => !nx.includes(u.k) && !later.includes(u.k)), ...back];
}
function smartShuffle(list, s) {
  const R = rng(((S.seed || {})[s] || 7) + list.length),
    left = [...list],
    out = [],
    placed = new Set(),
    inList = new Set(list.map((u) => u.k));
  while (left.length) {
    const ok = left.filter((u) => prereqOf(u).every((k) => placed.has(k) || !inList.has(k) || rank[statusOf(k)] >= 2));
    const pool = ok.length ? ok : [left[0]],
      pick = pool[Math.floor(R() * pool.length)];
    out.push(pick);
    placed.add(pick.k);
    left.splice(left.indexOf(pick), 1);
  }
  return out;
}
function plannedUnits(s) {
  const o = [];
  for (let l = S.levels[s]; l <= 5; l++) o.push(...plannedAt(s, l));
  // a unit that sits in the plan of more than one level is one unit
  return [...new Map(o.map((u) => [u.k, u])).values()];
}
const everyUnit = () =>
  S.subjects.flatMap((s) =>
    [1, 2, 3, 4, 5].flatMap((l) => {
      const c = collateAt(s, l);
      return [...c.board, ...c.gen, ...c.ex];
    }),
  );
// unitBy is called many times on every screen, so its lookup table is built once for each set-up (track, boards, subjects,
// levels and mode); a unit in the family's own list wins over the same key in the full list
let _unitIdx = null,
  _unitSig = "";
function unitBy(k) {
  const sig = [
    S.board,
    (S.boards || []).join(),
    S.subjects.join(),
    JSON.stringify(S.levels),
    S.plus ? 1 : 0,
    S.mode || "",
    allUnits().length,
  ].join("|");
  if (!_unitIdx || sig !== _unitSig) {
    _unitIdx = new Map(allUnits().map((u) => [u.k, u]));
    const own = new Set();
    everyUnit().forEach((u) => {
      if (!own.has(u.k)) _unitIdx.set(u.k, u);
      own.add(u.k);
    });
    _unitSig = sig;
  }
  return _unitIdx.get(k);
}
const statusOf = (k) => (k.startsWith("unit|") ? fxUnitSt(k) : S.progress[k]?.status || "none");
const done = (k) => (k.startsWith("unit|") ? fxLogged(k.slice(5)) : S.progress[k]?.sessions || 0);
const rank = { none: 0, learning: 1, completed: 2, mastered: 3 };
const daysOf = (s) => S.days[s] || DEF_DAYS[s];
const hpdOf = (s) => (S.hpd && S.hpd[s]) || DEF_HPD[s];
const DEF_UNIT_H = {
  ncert: { math: 8, eng: 5, hin: 4, sci: 8 },
  cambridge: { math: 30, eng: 30, hin: 30, sci: 20 },
  nios: { math: 5, eng: 5, hin: 5, sci: 5 },
};
const estHours = (u) =>
  u.board === "unit"
    ? fxParts(u).reduce((a, p) => a + p[3], 0) / 60
    : u.c?.p
      ? (u.c.p.days.length * u.c.p.day_mins) / 60
      : u.board === "gen"
        ? +u.gen.hours || 3
        : u.c?.x?.hours
          ? u.c.x.hours.reduce((a, h) => a + h[1], 0)
          : DEF_UNIT_H[u.board][u.subj];
const hoursFor = (u) => S.hrs[u.k] ?? estHours(u);
// what a unit's days are called: a DeepKids unit has parts, and its days are sessions; a chapter's days are its parts
const pw = (u) => (u?.board === "unit" ? "Session" : "Part");
const sessionsFor = (u) =>
  u.board === "unit"
    ? fxLogged(u.c.unit) + fxDays(u).length
    : u.c?.p
      ? u.c.p.days.length
      : Math.max(1, Math.ceil(hoursFor(u) / hpdOf(u.subj) - 1e-9));
function schedule(subj, limitDays = 420, fromTomorrow = false) {
  const q = [];
  plannedUnits(subj).forEach((u) => {
    if (rank[statusOf(u.k)] >= 2) return;
    const tot = sessionsFor(u);
    for (let i = Math.min(done(u.k), tot - 1); i < tot; i++) q.push({ u, n: i + 1, tot });
  });
  const queue = pinOrder(subj, q);
  const out = [];
  const days = daysOf(subj);
  let d = parse(S.start > today ? S.start : today);
  const doneToday = S.log.some((l) => l.date === today && l.subj === subj);
  for (let k = 0; k < limitDays && queue.length; k++) {
    const s = iso(d);
    if (
      days.includes(d.getDay()) &&
      fxWT(d.getDay()) !== "free" &&
      !S.skips[s + "|" + subj] &&
      !(s === today && (doneToday || fromTomorrow))
    )
      out.push({ date: s, subj, ...fxTake(queue, s) });
    d.setDate(d.getDate() + 1);
  }
  return out;
}
const nextUp = (s) => {
  const q = [];
  plannedUnits(s).forEach((u) => {
    if (rank[statusOf(u.k)] >= 2) return;
    const tot = sessionsFor(u);
    for (let i = Math.min(done(u.k), tot - 1); i < tot; i++) q.push({ u, n: i + 1, tot });
  });
  return pinOrder(s, q)[0];
};
function pinOrder(s, q) {
  const pin = S.pin && S.pin[s],
    NX = (S.next || {})[s] || [],
    P = q.filter((x) => x.u.k === pin),
    N = NX.flatMap((k) => q.filter((x) => x.u.k === k && x.u.k !== pin)),
    R = q.filter((x) => x.u.k !== pin && !NX.includes(x.u.k));
  return [
    ...P,
    ...N,
    ...R.filter((x) => statusOf(x.u.k) === "learning"),
    ...R.filter((x) => statusOf(x.u.k) !== "learning"),
  ];
}
function logSession(u, kind) {
  if (u.board === "unit") {
    const d = new Date();
    S.log.unshift({
      date: today,
      key: u.k,
      subj: u.subj,
      title: u.title,
      kind,
      n: done(u.k),
      at: d.getHours() * 60 + d.getMinutes(),
      t: d.getTime(),
    });
    S.log = S.log.slice(0, 3000);
    return;
  }
  const p = S.progress[u.k] || { status: "none", sessions: 0 };
  p.sessions = (p.sessions || 0) + 1;
  if (p.status === "none") p.status = "learning";
  if (p.sessions >= sessionsFor(u) && p.status === "learning") p.status = "completed";
  p.updated = today;
  S.progress[u.k] = p;
  {
    const d = new Date();
    S.log.unshift({
      date: today,
      key: u.k,
      subj: u.subj,
      title: u.title,
      kind,
      n: p.sessions,
      at: d.getHours() * 60 + d.getMinutes(),
      t: d.getTime(),
    });
  }
  S.log = S.log.slice(0, 3000);
}
function addExp(title, topic, look) {
  if (!S.exps.some((e) => e.title === title && !e.closed))
    S.exps.push({ id: newId(), title, topic, look, start: today, checks: [], closed: false });
}
const htmlToEl = (h) => {
  const t = document.createElement("template");
  t.innerHTML = h.trim();
  return t.content;
};
const chNo = (u) => (/^\d+$/.test(u.n) ? "Ch " + u.n : "");
const lvlLabel = (l) => {
  const x = DATA.levels[l];
  return `Level ${l} · Class ${x.cls} · age ${x.age}`;
};
const sticker = (s) => `<span class="sticker ${s}">${STATUS[s]}</span>`;
const PLV = ["gentle", "core", "stretch"],
  PLN = { gentle: "Gentle", core: "Core", stretch: "Stretch" },
  PDN = { explore: "Explore", deep: "Deep", challenge: "Challenge" };
const defLvl = (s) => {
  const l = S.levels?.[s] || 1;
  return l <= 2 ? "gentle" : l >= 5 ? "stretch" : "core";
};
// how worksheets are picked for a subject: from the level of its class, unless a saved choice says otherwise
function profOf(s) {
  const p = (S.prof || {})[s] || {};
  return { lvl: p.lvl || defLvl(s), depth: p.depth || "deep" };
}
const BNAME = {
  combined: "Combined",
  ncert: "NCERT",
  cambridge: "Cambridge",
  nios: "NIOS",
  waldorf: "Waldorf",
  gen: "DeepKids",
};
function unitLabel(u) {
  if (!u) return "";
  const L =
    u.board === "ncert" || u.board === "waldorf"
      ? "Class " + u.level
      : u.board === "cambridge"
        ? "Stage " + u.level
        : u.board === "nios"
          ? "Level " + (u.level <= 3 ? "A" : "B")
          : "";
  const n =
    u.board === "ncert"
      ? "Ch " + u.n
      : u.board === "cambridge"
        ? /^\d+$/.test(u.n)
          ? "Unit " + u.n
          : u.n
        : u.board === "nios"
          ? "Lesson " + u.n
          : u.n;
  return `${BNAME[u.board] || ""}${L ? " " + L : ""} · ${u.subj === "sci" ? (u.board === "cambridge" ? "Science" : "EVS") : SUBJ[u.subj] || ""} · ${n} ${u.title}`;
}
let _ubk = null;
const unitByK = (k) => {
  if (!_ubk) {
    _ubk = new Map();
    allUnits().forEach((u) => _ubk.set(u.k, u));
  }
  return _ubk.get(k) || unitBy(k);
};
function chapterRank(u) {
  const mine = boardsOn().includes(u.board) ? 0 : 1,
    lv = S.levels?.[u.subj] || 3;
  return mine * 10 + Math.abs((u.level || lv) - lv);
}
function allUnits() {
  const n = [SHARED.topics.length, myBookItems().length, JSON.stringify(S.live || {}).length].join("|");
  if (_all && _all.n === n) return _all.u;
  const u = [...DATA.items, ...SHARED.topics.map(genUnit), ...myBookItems(), ...liveItems()];
  _all = { n, u };
  return u;
}
const MODES = {
  books: [
    "Syllabus books",
    "Read the board's books, with a summary and curated resources for every chapter.",
    "var(--sky)",
  ],
  booksplus: [
    "Books + DeepKids Plus",
    "The books, plus our lesson plans, big questions, worksheets and games for each topic.",
    "var(--tang)",
  ],
  plus: [
    "DeepKids Plus first",
    "All syllabuses combined and more. Lesson plans lead; the books become suggested reading.",
    "var(--gum)",
  ],
};

/* The day's plan: lessons, routines, classes and outings, calendars, reminders, prep */
const HINT = {
  wml: "Tell, don't read. Move it first, then draw it, then write it.",
  wart: "Process before product: enjoy the colours and the making.",
  math: "Use real things for every problem (coins, beans, rotis, a ruler) before writing anything down.",
  eng: "Read aloud together, collect new words in a notebook, and ask your child to retell it in their own words.",
  hin: "Read aloud in Hindi, collect new words with meanings, and ask your child to retell it in Hindi.",
  sci: "Look for the idea in your own home or street before reading about it.",
};
const KIND = (n) =>
  /^Read/.test(n)
    ? ["read", "Read", "📖"]
    : /^What to learn/.test(n)
      ? ["learn", "Learn & think", "💡"]
      : /^Worksheet/.test(n)
        ? ["ws", "Worksheet", "✏️"]
        : /^Experiment/.test(n)
          ? ["exp", "Experiment", "🧪"]
          : /^Activit/.test(n)
            ? ["act", "Activity", "🧭"]
            : /^Game/.test(n)
              ? ["game", "Game", "🎲"]
              : /^Project/.test(n)
                ? ["proj", "Project", "🛠️"]
                : ["step", "Step", "⭐"];
function daySteps(u, n, tot) {
  if (u.board === "unit") return fxDaySteps(u, n);
  if (u.c?.p) return packDay(u, n);
  const cap = hpdOf(u.subj);
  if (u.c?.x?.hours) {
    const days = [];
    let cur = [],
      left = cap;
    u.c.x.hours.forEach(([name, h]) => {
      let rem = h,
        part = 1;
      while (rem > 1e-9) {
        const take = Math.min(rem, left);
        cur.push({ name, take, part });
        rem -= take;
        left -= take;
        part++;
        if (left < 1e-9) {
          days.push(cur);
          cur = [];
          left = cap;
        }
      }
    });
    if (cur.length) days.push(cur);
    const parts = {};
    days.flat().forEach((s) => (parts[s.name] = Math.max(parts[s.name] || 0, s.part)));
    return (days[Math.min(n, days.length) - 1] || []).map((s) => {
      const [kind, label, icon] = KIND(s.name);
      return {
        kind,
        label,
        icon,
        title:
          s.name.replace(/^(Experiments?|Activities|Game|Project): /, "") +
          (parts[s.name] > 1 ? ` · part ${s.part} of ${parts[s.name]}` : ""),
        mins: s.take,
        html: stepBody(u, s.name),
      };
    });
  }
  const w = `${esc(u.book)}${chNo(u) ? ", " + chNo(u) : ""}`;
  const A =
    n === 1
      ? [
          [
            "read",
            "Read",
            "📖",
            "Read the chapter together",
            0.6,
            `Read the first part of <b>${w}</b> together. Ask what your child thinks it's about.`,
          ],
          ["act", "Try it", "🧭", "Try a hands-on activity", 0.4, esc(HINT[u.subj])],
        ]
      : n === tot
        ? [
            ["act", "Finish", "🧭", "Last activities", 0.5, `Do the final activities in <b>${w}</b>.`],
            [
              "learn",
              "Review",
              "🎤",
              "Teach it back",
              0.3,
              "Your child explains the chapter to you, as if you were the student.",
            ],
            ["ws", "Mark", "✅", "Mark it done", 0.2, "If it feels solid, mark the chapter Completed in Topics."],
          ]
        : [
            ["read", "Continue", "📖", "Continue the chapter", 0.6, `Carry on in <b>${w}</b> from where you stopped.`],
            ["act", "Practice", "🧭", "Practise by doing", 0.3, esc(HINT[u.subj])],
            ["ws", "Note", "📝", "Note what's hard", 0.1, "Write down anything that needs another go."],
          ];
  return A.map(([kind, label, icon, title, f, html]) => ({
    kind,
    label,
    icon,
    title,
    mins: cap * f,
    html,
    generic: true,
  }));
}
// a lesson's warm-up games (words, true or false, odd one out): a DeepKids unit carries its own, written from its ideas; a
// few board chapters carry theirs
const gameSet = (u) => (u?.board === "unit" ? DATA.units?.[u.c.unit]?.warm : u?.c?.x);
// whose games the family plays today: a lesson planned for today if it has games, otherwise the next unit in turn, so
// they change every day. The choice stays the same all day
function dailyUnit() {
  if (!UNIT_SUBJ.some((s) => S.subjects.includes(s))) return null;
  const g = gamesToday(),
    kept = g.u && unitBy(g.u);
  if (gameSet(kept)) return kept;
  const pool = DATA.items.filter(gameSet).sort((x, y) => (x.k < y.k ? -1 : 1)),
    u = lessonsOn(today).find((l) => gameSet(l.u))?.u || pool[dayNo % pool.length] || null;
  if (u) g.u = u.k;
  return u;
}
// the warm-up counts as done on its own once the family has opened a joke's answer and played a game
function warmProgress(part) {
  const g = gamesToday();
  g[part] = true;
  if (g.joke && g.play && !S.tl[today + "|warm"]) {
    S.tl[today + "|warm"] = Date.now();
    toast("Warm-up done ✓");
  }
  save();
}
const gamesToday = () => (S.games[today] = S.games[today] || { g: [], tf: {}, odd: null });
const splitJoke = (j) => {
  const m = j.match(/^(.*?\?)\s*(.*)$/);
  return m ? [m[1], m[2]] : [j, ""];
};
// today's jokes: from the lessons in today's plan first, then from any unit, as [question, answer]. A joke is not told
// again until every joke in the app has been told, so the same topic on the next day still brings new jokes; the day's
// pick stays the same all day
function dayJokes(n = 3) {
  const D = (S.jokeDays = S.jokeDays || {});
  if (D[today]?.length) return D[today];
  const fromUnit = (id) => (DATA.units?.[id]?.jokes || []).map(([q, a]) => [q, a]),
    fromItem = (u) =>
      u?.board === "unit"
        ? fromUnit(u.c.unit)
        : [...(u?.c?.x?.jokes || []).map(splitJoke), ...(u?.c?.units || []).flatMap((x) => fromUnit(x.id))],
    seen = new Set(
      Object.values(D)
        .flat()
        .map((j) => j[0]),
    ),
    seed = Math.floor(parse(today) / 864e5),
    mix = (L) =>
      L.map((j, i) => [((i + 1) * 7919 + seed * 104729) % 1000003, j])
        .sort((a, b) => a[0] - b[0])
        .map((x) => x[1]),
    pools = [
      lessonsOn(today).flatMap((l) => fromItem(l.u)),
      fromUnit(fxWarmUnit(today)),
      mix(Object.keys(DATA.units || {}).flatMap(fromUnit)),
    ],
    pick = [];
  for (const L of pools)
    for (const j of mix(L))
      if (j[0] && !seen.has(j[0]) && !pick.some((p) => p[0] === j[0]) && pick.length < n) pick.push(j);
  // every joke told: start again
  if (!pick.length) pick.push(...mix(pools.flat()).slice(0, n));
  Object.keys(D).forEach((d) => d < addDays(today, -400) && delete D[d]);
  D[today] = pick;
  return pick;
}
// a row of joke cards; the answer shows when tapped
const jokeCards = (J) =>
  `<div class="hs">${J.map(([q, a], i) => {
    const k = today + "j" + i;
    return `<button class="joke" data-act="joke" data-j="${k}"><span class="eyebrow">Joke ${i + 1}</span><span class="q">${esc(q)}</span>${ui.jokes[k] ? `<span class="a">${esc(a)}</span>` : `<span class="tap">Tap for the answer</span>`}</button>`;
  }).join("")}</div>`;
const taskDone = (k, id) => !!(S.tasks[k] && S.tasks[k][id]);
function chapterTasks(u) {
  const c = u.c;
  return [
    [
      "ws",
      "✏️",
      "Worksheet",
      c.x.wsd.length + " sections: " + c.x.wsd.map((s) => s[0].replace(/^[A-Z]\. /, "")).join(", "),
    ],
    ...c.exp.map((e, i) => ["exp" + i, "🧪", "Experiment " + (i + 1), e]),
    ...c.act.map((e, i) => ["act" + i, "🧭", "Activity " + (i + 1), e]),
    ["game", "🎲", c.game[0], c.game[1]],
    ["proj", "🛠️", c.proj[0], c.proj[1] + " You end up with: " + c.proj[2] + "."],
  ];
}
const todosOn = (date) =>
  (S.todos || []).filter(
    (x) =>
      x.date === date ||
      (date === today && x.date < date && !x.done) ||
      (x.done && x.doneOn === date && x.date !== date),
  );
const eventsOn = (date) =>
  [...(S.events || []), ...(S.cal?.on ? S.cal.ev || [] : [])]
    .filter((e) => !S.evoff?.[date + "|" + e.id])
    .filter((e) => (e.rep === "weekly" ? e.days.includes(parse(date).getDay()) && date >= e.from : e.date === date))
    .sort((a, b) => toMins(a.start) - toMins(b.start));
const ncertWhere = (u, w) =>
  u.board === "ncert" ? w : w.replace(/ or the NCERT PDF \(ncert\.nic\.in\/textbook\.php\)/, "");
function prepFor(u, n, tot) {
  if (u.board === "unit") return fxPrep(u, n);
  if (u.c?.p) return packPrep(u, n);
  const kinds = new Set(daySteps(u, n, tot).map((s) => s.kind));
  let L = [];
  if (u.c?.x?.prep) {
    L = u.c.x.prep.filter((p) => kinds.has(p[0]));
    if (n === 1) L = [["guide", 1, "Read this chapter's parent guide (3 min)", "Here, at the top of this list"], ...L];
  } else L = (DATA.prepgen.prep[u.subj] || []).map((p) => [p[0], p[1], p[2], ncertWhere(u, p[3])]);
  return L.map((p, i) => ({ id: `p|${u.k}|${n}|${i}`, kind: p[0], lead: p[1], task: p[2], where: p[3] }));
}
let _sess = null;
function upcoming() {
  if (_sess) return _sess;
  const out = [];
  S.subjects.forEach((s) => schedule(s, 12).forEach((x) => out.push(x)));
  return (_sess = out.sort((a, b) =>
    a.date < b.date ? -1 : a.date > b.date ? 1 : SUBJ_KEYS.indexOf(a.subj) - SUBJ_KEYS.indexOf(b.subj),
  ));
}
const LEARNK = new Set(["guide", "read", "learn"]);
function prepBlock(date, when) {
  const items = [];
  upcoming().forEach((x) => {
    if (x.date < date) return;
    prepFor(x.u, x.n, x.tot).forEach((p) => {
      const due = addDays(x.date, -p.lead);
      let ok = false;
      if (when === "am")
        ok =
          (p.lead === 0 && x.date === date) ||
          (p.lead >= 2 && due === date) ||
          (date === today && due < date && (!S.prep[p.id] || S.prep[p.id] === today));
      else ok = p.lead === 1 && due === date;
      if (ok && !LEARNK.has(p.kind)) items.push({ ...p, x, early: p.lead >= 2 && x.date !== date });
    });
  });
  return items;
}
// gathering a thing takes about a minute; a lesson's brief takes three to read
const prepMins = (its) => Math.max(5, Math.ceil(its.reduce((a, p) => a + (p.kind === "guide" ? 3 : 1), 0) / 5) * 5);
function lessonsOn(date) {
  const L = [];
  S.subjects.forEach((s) => {
    if (date <= today) {
      S.log
        .filter((l) => l.date === date && l.subj === s && l.kind !== "free")
        .slice()
        .reverse()
        .forEach((l) => {
          const u = unitBy(l.key);
          if (u)
            L.push({
              s,
              u,
              done: true,
              title: l.title,
              at: l.at,
              n: l.n,
              tot: sessionsFor(u),
              skipped: l.kind === "skipped",
            });
        });
      if (date === today && ui.more[s]) {
        const nx = nextUp(s);
        if (nx && !L.some((z) => z.s === s && !z.done)) L.push({ s, u: nx.u, n: nx.n, tot: nx.tot, bonus: true });
      }
    }
    const x = upcoming().find((z) => z.subj === s && z.date === date);
    if (x && !(date === today && ui.more[s])) L.push({ s, u: x.u, n: x.n, tot: x.tot });
  });
  // units the family chose to do now or tomorrow (S.now) go in front of the day's other lessons, which move later the same
  // day (past the end of the study day if need be); a unit already done that day is not added again
  (S.now?.[date] || []).forEach((k) => {
    const u = unitBy(k);
    if (!u || rank[statusOf(k)] >= 2 || L.some((z) => z.u.k === k && z.done)) return;
    const i = L.findIndex((z) => z.u.k === k),
      tot = sessionsFor(u),
      l = i >= 0 ? L.splice(i, 1)[0] : { s: u.subj, u, n: Math.min(done(k), tot - 1) + 1, tot, bonus: true },
      at = L.findIndex((z) => !z.done);
    L.splice(at < 0 ? L.length : at, 0, l);
  });
  return L;
}
function buildDayPlan(date) {
  const d = daySettings(date),
    items = [],
    ev = eventsOn(date),
    isT = date === today;
  const am = prepBlock(date, "am"),
    pm = prepBlock(date, "pm"),
    wake = toMins((S.alarm || {}).time || "06:30");
  // the parent's first hour after waking is theirs; morning prep starts after it
  items.push({ id: "me-am", at: wake, dur: 60, who: "you", kind: "rest", title: "Your hour: tea, a walk, quiet" });
  if (am.length)
    items.push({
      id: "am",
      at: Math.max(toMins(d.prepAt), wake + 60),
      dur: prepMins(am),
      who: "you",
      kind: "prep",
      title: "Your morning prep",
      sub: `${am.length} things to get ready` + (am.some((p) => p.early) ? " · includes early starts" : ""),
      prep: am,
      done: am.every((p) => S.prep[p.id]),
    });
  const lessons = lessonsOn(date);
  const fixed = [
    { a: toMins(d.lunch), b: toMins(d.lunch) + +d.lunchMin },
    ...ev.filter((e) => e.start).map((e) => ({ a: toMins(e.start), b: e.end ? toMins(e.end) : toMins(e.start) + 60 })),
  ];
  let cur = toMins(d.start);
  const place = (dur) => {
    let moved = true;
    while (moved) {
      moved = false;
      for (const f of fixed) {
        if (cur < f.b && cur + dur > f.a) {
          cur = f.b;
          moved = true;
        }
      }
    }
    const at = cur;
    cur += dur;
    return at;
  };
  if (lessons.length) {
    if (S.board !== "waldorf")
      items.push({
        id: "warm",
        at: place(15),
        dur: 15,
        who: "both",
        kind: "warm",
        title: "Warm-up: jokes and Word of the Day",
        sub: "Start the day laughing",
        done: !!S.tl[date + "|warm"] || (isT && gamesToday().g.length > 0),
      });
    const rf = rfPlan(date);
    if (rf)
      items.push({
        id: "refresh",
        at: 24 * 60 - 1, // no planned time: do it whenever, or not
        anytime: true,
        dur: rf.mins,
        who: "both",
        kind: "refresh",
        title: "Refresher: " + rf.title,
        sub: rf.sub,
        rf,
        done: !!S.tl[date + "|refresh"],
      });
    // 45 minutes a day to finish what was started, one thing at a time, until the list is empty
    const fin = date >= today ? finishList() : [];
    if (fin.length)
      items.push({
        id: "finish",
        at: place(45),
        dur: 45,
        who: "both",
        kind: "finish",
        title: "Finish what's started",
        sub: fin.length > 1 ? `${fin.length} things started · you choose which to finish` : "One thing left half-done",
        done: !!S.tl[date + "|finish"],
      });
    const pj = date >= today ? nextProject() : null;
    if (pj)
      items.push({
        id: "project",
        at: place(30),
        dur: 30,
        who: "both",
        kind: "project",
        title: "Project: " + pj.title,
        sub: `${chT(pj.u)} · ${SUBJ[pj.u.subj]}`,
        pj,
        done: !!S.tl[date + "|project"] || projectDoneOn(pj, date),
      });
    const open = [...S.exps.filter((e) => !e.closed && e.start <= date), ...fxOngoing(date)];
    if (open.length)
      items.push({
        id: "exps",
        at: place(fxOM(open)),
        dur: fxOM(open),
        who: "both",
        kind: "exps",
        title: "Daily check-ins",
        sub:
          open
            .map((e) => (e.fx ? `${e.name} · day ${e.day} of ${e.of}` : e.name || e.title))
            .slice(0, 2)
            .join(" · ") + (open.length > 2 ? ` +${open.length - 2}` : ""),
        done: isT && open.every((e) => e.checks.includes(today)),
      });
    cur += 5;
  }
  lessons.forEach((l, i) => {
    if (l.done && l.at != null) {
      items.push({
        id: "L-" + l.s + "d" + i,
        at: l.at,
        doneAt: l.at,
        dur: lessonMins(l.s),
        who: "both",
        kind: "lesson",
        s: l.s,
        u: l.u,
        n: l.n,
        tot: l.tot,
        title: SUBJ[l.s] + ": " + l.u.title,
        sub: l.skipped ? "Skipped" : "Done ✓",
        skipped: l.skipped,
        done: true,
      });
      return;
    }
    const dur = lessonMins(l.s),
      lastEnd = cur;
    if (i > 0) cur += +d.brk;
    const at = place(dur),
      late = at + dur > toMins(d.endAt || "18:30");
    if (i > 0 && +d.brk && at === lastEnd + +d.brk)
      items.push({
        id: "brk" + i,
        at: lastEnd,
        dur: +d.brk,
        who: "free",
        kind: "brk",
        title: "Break: water, snack, move",
      });
    items.push({
      id: "L-" + l.s + (l.bonus ? "b" : "") + i,
      at: late ? 24 * 60 - 1 : at,
      anytime: late,
      dur,
      who: "both",
      kind: "lesson",
      s: l.s,
      u: l.u,
      n: l.n,
      tot: l.tot,
      bonus: !!l.bonus,
      doneNoTime: !!l.done,
      title:
        (l.bonus ? "Bonus · " : "") +
        SUBJ[l.s] +
        ": " +
        (l.u.subj === "wart" && l.u.c?.p ? pkDay(l.u, l.n).title : l.u.title),
      sub: l.done
        ? "Done ✓"
        : (late ? `Doesn't fit before your day ends at ${d.endAt || "18:30"} · do it any time, or move it · ` : "") +
          `${pw(l.u)} ${l.n} of ${l.tot}` +
          (l.u.c?.x
            ? ` · ${daySteps(l.u, l.n, l.tot)
                .map((z) => z.label)
                .join(", ")}`
            : ""),
      done: !!l.done,
    });
    // a book, game or kit from the home shelf, and the family's own notes, that go with this lesson: on its days
    // until each is ticked once
    if (!l.done) {
      const add = (id, dur, x) =>
        Object.keys(S.tl).some((k) => k.endsWith("|" + id) && k.slice(0, 10) < date) ||
        items.push({ id, at: place(dur), dur, who: "both", done: !!S.tl[date + "|" + id], ...x });
      shelfFor(l.u)
        .slice(0, 2)
        .forEach((it) =>
          add("shelf-" + it.id + "-" + l.u.k, 15, {
            kind: "shelf",
            title: (SHELFDO[it.cat] || "Use") + ": " + it.name,
            sub: "From your home shelf · goes with " + l.u.title,
          }),
        );
      myNotesFor(l.u)
        .slice(0, 2)
        .forEach((m) =>
          add("note-" + m.k + "-" + l.u.k, 20, {
            kind: "mynote",
            mk: m.k,
            title: "From your notes: " + m.title,
            sub: "Goes with " + l.u.title,
          }),
        );
    }
  });
  if (!lessons.length) {
    const rf = rfPlan(date);
    if (rf)
      items.push({
        id: "refresh",
        at: 24 * 60 - 1, // no planned time: do it whenever, or not
        anytime: true,
        dur: rf.mins,
        who: "both",
        kind: "refresh",
        title: "Refresher: " + rf.title,
        sub: rf.sub,
        rf,
        done: !!S.tl[date + "|refresh"],
      });
  }
  if (lessons.length) {
    items.push({ id: "lunch", at: toMins(d.lunch), dur: +d.lunchMin, who: "free", kind: "brk", title: "Lunch" });
    cur += 15;
    items.push({
      id: "rest",
      at: place(30),
      dur: 30,
      who: "both",
      kind: "rest",
      title: "Do nothing time, together: no screens, no tasks",
    });
  }
  const me = myQuietTime(date, items, ev, d);
  if (me) items.push(me);
  ev.forEach((e) =>
    items.push({
      id: "e-" + e.id,
      at: e.start ? toMins(e.start) : 24 * 60 - 1,
      anytime: !e.start,
      dur: e.start && e.end ? Math.max(15, toMins(e.end) - toMins(e.start)) : 15,
      who: e.kind === "outing" ? "out" : e.who,
      kind: "event",
      ev: e,
      title: e.title,
      sub: evSub(e) + (e.start ? "" : e.allDay ? " · all day" : " · time not set"),
      done: !!S.tl[date + "|e-" + e.id],
    }),
  );
  todosOn(date).forEach((td) =>
    items.push({
      id: "t-" + td.id,
      at: 24 * 60 - 1,
      dur: 15,
      anytime: true,
      who: td.who || "you",
      kind: "todo",
      td,
      title: td.title,
      sub: (td.date < date ? "Carried over from " + fmt(td.date) : "Any time today") + (td.note ? " · " + td.note : ""),
      done: !!td.done && td.doneOn === date,
    }),
  );
  const rs = date === today && rsToday(date);
  if (rs)
    items.push({
      id: "paper",
      at: 24 * 60 - 1,
      dur: rs.p.mins || 6,
      anytime: true,
      who: "both",
      kind: "paper",
      p: rs.p,
      title: "Research paper made easy: " + rs.p.title,
      sub: "A real scientific paper, retold in simple words, picked from what you like · " + rs.p.source.name,
      done: rs.done || !!S.tl[date + "|paper"],
    });
  if (parse(date).getDay() === 0)
    items.push({
      id: "weekplan",
      at: toMins(d.eveAt) - 20,
      dur: 15,
      who: "you",
      kind: "plan",
      title: "Plan next week",
      sub: "Add classes, outings and family plans for the coming week",
      done: !!S.tl[date + "|weekplan"],
    });
  if (pm.length)
    items.push({
      id: "pm",
      at: toMins(d.eveAt),
      dur: prepMins(pm),
      who: "you",
      kind: "prep",
      title: "Prep for tomorrow",
      sub: `${pm.length} things for ${fmt(addDays(date, 1))}`,
      prep: pm,
      done: pm.every((p) => S.prep[p.id]),
    });
  // a day that has gone shows what was done on it, even for things that are no longer planned
  if (date < today) {
    const have = new Set(items.map((i) => i.id)),
      add = (id, title, dur, extra = {}) => {
        if (have.has(id)) return;
        have.add(id);
        items.push({
          id,
          at: 9 * 60,
          dur,
          who: "both",
          kind: id.split("-")[0],
          title,
          sub: "Done ✓",
          done: true,
          ...extra,
        });
      };
    Object.entries({
      warm: ["Warm-up: jokes and Word of the Day", 15],
      refresh: ["Refresher", 10],
      finish: ["Finish what's started", 45],
      project: ["Project", 30],
    }).forEach(([id, [t, d]]) => S.tl[date + "|" + id] && add(id, t, d));
    Object.entries(S.rs?.read || {}).forEach(([id, d]) => {
      const p = d === date && rsBy(id);
      if (p) add("paper", "Research paper made easy: " + p.title, 6, { p, kind: "paper" });
    });
  }
  items.forEach((it) => {
    if (!it.done || it.kind === "event" || it.kind === "lesson") return;
    const v = S.tl[date + "|" + it.id];
    if (typeof v === "number" && v > 1e12) {
      const x = new Date(v);
      it.at = it.doneAt = x.getHours() * 60 + x.getMinutes();
    } else if (it.kind !== "prep") it.doneNoTime = true;
  });
  return items.sort((a, b) => a.at - b.at || (a.kind === "prep" ? -1 : 1));
}
// half an hour for the parent in the afternoon or evening: while the child is at a class, or in the first gap in the
// parent's own plan and calendar
function myQuietTime(date, items, ev, d) {
  const kidClass = ev.find((e) => e.who === "kid" && e.start && e.end && toMins(e.end) - toMins(e.start) >= 30);
  if (kidClass)
    return {
      id: "me-pm",
      at: toMins(kidClass.start),
      dur: 30,
      who: "you",
      kind: "rest",
      title: `Time for you, while ${kidClass.title} is on`,
    };
  const busy = items
    .filter((i) => !i.anytime && i.who !== "kid" && i.id !== "me-am")
    .map((i) => [i.at, i.at + i.dur])
    .sort((a, b) => a[0] - b[0]);
  let cur = Math.max(13 * 60, ...busy.filter(([a]) => a < 16 * 60).map(([, b]) => b));
  const hi = toMins(d.eveAt) - 15;
  for (const [a, b] of [...busy, [hi, hi]]) {
    if (a - cur >= 30 && cur + 30 <= hi)
      return { id: "me-pm", at: cur, dur: 30, who: "you", kind: "rest", title: "Time for you: nothing to do" };
    cur = Math.max(cur, b);
  }
  return null;
}
// breaks, lunch and rest times are not things to do
const isTask = (i) => i.kind !== "brk" && i.kind !== "rest";
// what a parent can drag into a different order on Today (classes, outings and prep keep their own times)
const DAYMOVE = new Set(["lesson", "warm", "refresh", "paper", "exps", "mynote", "finish", "project"]);
// A day's plan; today, snoozed items move to their new time, and a dragged order swaps the time slots
// Drawing a screen asks for the same day several times and each ask takes about 30 ms, so render() keeps each day it has
// worked out until the screen is drawn
let _planMemo = null;
// the same, for any other figure a screen asks for many times: worked out once per drawn screen
const drawnOnce = (key, work) => (_planMemo ? (key in _planMemo ? _planMemo[key] : (_planMemo[key] = work())) : work());
function dayPlan(date) {
  if (_planMemo?.[date]) return _planMemo[date];
  const L = planFor(date);
  if (_planMemo) _planMemo[date] = L;
  return L;
}
function planFor(date) {
  const L = buildDayPlan(date);
  if (date !== today) return L;
  L.forEach((i) => {
    const t = S.snz?.[date + "|" + i.id];
    if (t && t > nowMin() && !i.done) {
      i.at = t;
      i.sub = "Moved to later · " + (i.sub || "");
    }
  });
  const O = S.dayOrder?.[date];
  if (O) {
    const M = L.filter((i) => !i.done && !i.anytime && DAYMOVE.has(i.kind)),
      slots = M.map((i) => i.at).sort((a, b) => a - b),
      pos = (i) => (O.includes(i.id) ? O.indexOf(i.id) : O.length + M.indexOf(i));
    M.slice()
      .sort((a, b) => pos(a) - pos(b))
      .forEach((i, k) => (i.at = slots[k]));
  }
  return L.sort((a, b) => a.at - b.at);
}
const MONTHS = {
  jan: 0,
  feb: 1,
  mar: 2,
  apr: 3,
  may: 4,
  jun: 5,
  jul: 6,
  aug: 7,
  sep: 8,
  sept: 8,
  oct: 9,
  nov: 10,
  dec: 11,
};
const DAYW = { sun: 0, mon: 1, tue: 2, tues: 2, wed: 3, thu: 4, thur: 4, thurs: 4, fri: 5, sat: 6 };
const CLASSW =
  /\b(tuition|class|classes|coaching|lesson|lessons|swim\w*|dance|dancing|tabla|music|piano|guitar|keyboard|violin|singing|karate|taekwondo|judo|chess|art|drawing|painting|abacus|robotics|coding|cricket|football|tennis|badminton|skating|yoga|gym|sports?|practice|training|kathak|bharatanatyam|carnatic|hindustani|veena|mridangam|sloka|shloka|vedic|phonics|tutor|camp)\b/i;
// what a parent's own calendar entry or shelf item is about, so Today can show the fitting drawing
const SPORTW =
  /\b(swim\w*|karate|taekwondo|judo|cricket|football|soccer|tennis|badminton|skating|yoga|gym|gymnastics|sports?|athletics|running|kabaddi|kho-?kho|basketball|volleyball|hockey|dance|dancing|zumba|cycling|training|practice)\b/i;
const TUITIONW = /\b(tuitions?|coaching|tutor(?:ing)?|class(?:es)?|lessons?)\b/i;
const GAMEW = /\b(games?|ludo|chess|carrom|puzzles?|cards|monopoly|scrabble|uno|jenga|snakes)\b/i;
const OUTW =
  /\b(trip|visit|visiting|outing|zoo|museum|park|picnic|party|birthday|wedding|function|holiday|vacation|festival|temple|travel|travelling|going to|movie|show|exhibition|fair|mela|library|farm|beach|grandma|grandpa|nani|dadi|nana|dada|cousin)\b/i;
const APPTW =
  /\b(doctor|dentist|appointment|check-?up|vaccin\w*|hospital|clinic|eye test|haircut|meeting|ptm|interview|exam)\b/i;
const MEALW = /\b(lunch|dinner|breakfast|snack|tiffin|meal)\b/i;
const TODOW =
  /^(buy|get|order|call|pay|book|send|remember|need to|pick up|collect|return|print|fill|submit|renew|fix|clean|pack|bring|make)\b/i;
const HAVEW =
  /^(we\s+(have|own|got|bought)|we've\s+got|i\s+(have|bought)|there(?:'s| is| are)\s+(a|an)?|have\s+(a|an))\s+/i;
const FILLER = new Set([
  "every",
  "each",
  "at",
  "from",
  "to",
  "till",
  "until",
  "on",
  "and",
  "the",
  "next",
  "this",
  "coming",
  "for",
  "an",
  "a",
  "of",
  "in",
  "is",
  "are",
  "will",
  "be",
  "has",
  "have",
  "goes",
  "go",
  "going",
  "does",
  "do",
  "daily",
  "weekly",
  "weekday",
  "weekdays",
  "weekend",
  "weekends",
  "hour",
  "hours",
  "hr",
  "hrs",
  "min",
  "mins",
  "minutes",
  "pm",
  "am",
  "morning",
  "evening",
  "night",
  "afternoon",
  "noon",
  "today",
  "tomorrow",
  "tonight",
  "day",
  "days",
  "between",
  "around",
  "about",
  "by",
  "with",
  "her",
  "his",
  "she",
  "he",
  "they",
  "we",
  "our",
  "my",
  "me",
  "i",
  "there",
  "after",
  "before",
  "then",
  "also",
  "plus",
  "starts",
  "starting",
  "start",
  "ends",
  "ending",
  "time",
  "times",
  "week",
  "month",
  "p.m.",
  "a.m.",
  "o'clock",
  "oclock",
]);
function dateWords(t) {
  t = t.toLowerCase();
  const now = parse(today);
  if (/\bday after tomorrow\b/.test(t)) return addDays(today, 2);
  if (/\btomorrow\b/.test(t)) return addDays(today, 1);
  if (/\btoday\b|\btonight\b/.test(t)) return today;
  let m = /\b(\d{1,2})(?:st|nd|rd|th)?\s+(jan|feb|mar|apr|may|jun|jul|aug|sept?|oct|nov|dec)[a-z]*\b/.exec(t) || null,
    mo,
    d;
  if (m) {
    d = +m[1];
    mo = MONTHS[m[2]];
  } else if (
    (m = /\b(jan|feb|mar|apr|may|jun|jul|aug|sept?|oct|nov|dec)[a-z]*\s+(\d{1,2})(?:st|nd|rd|th)?\b/.exec(t))
  ) {
    mo = MONTHS[m[1]];
    d = +m[2];
  } else if ((m = /\b(\d{1,2})[\/.-](\d{1,2})(?:[\/.-](\d{2,4}))?\b/.exec(t))) {
    d = +m[1];
    mo = +m[2] - 1;
    if (m[3]) {
      const y = +m[3] < 100 ? 2000 + +m[3] : +m[3];
      return iso(new Date(y, mo, d));
    }
  }
  if (mo !== undefined && d >= 1 && d <= 31) {
    let dt = new Date(now.getFullYear(), mo, d);
    if (iso(dt) < addDays(today, -30)) dt = new Date(now.getFullYear() + 1, mo, d);
    return iso(dt);
  }
  m = /\b(?:next|this|coming|on)?\s*(sun|mon|tues?|wed|thu(?:rs?)?|fri|sat)[a-z]*\b/.exec(t);
  if (m) {
    const wd = DAYW[m[1]] ?? DAYW[m[1].slice(0, 3)];
    let k = (wd - now.getDay() + 7) % 7;
    if (k === 0 || (/\bnext\b/.test(t) && k < 7 && /\bnext week\b/.test(t))) k += 7;
    return addDays(today, k);
  }
  return null;
}
const dayNames = (t) =>
  [...t.toLowerCase().matchAll(/\b(sun|mon|tues?|wed(?:nes)?|thu(?:rs?)?|fri|sat(?:ur)?)(?:days?|s|\.)?\b/g)]
    .map((m) => DAYW[m[1].slice(0, 3)])
    .filter((v, i, a) => v !== undefined && a.indexOf(v) === i);
function recurring(t) {
  const l = t.toLowerCase();
  if (/\bevery ?day\b|\bdaily\b|\beach day\b/.test(l)) return [0, 1, 2, 3, 4, 5, 6];
  if (/\bweek ?days\b|\bmon(day)?\s*(-|–|to)\s*fri(day)?\b/.test(l)) return [1, 2, 3, 4, 5];
  if (/\bweekends?\b/.test(l)) return [0, 6];
  const D = dayNames(l);
  if (
    D.length &&
    (/\bevery\b|\beach\b|\bweekly\b|\b(sun|mon|tues|wednes|thurs|fri|satur)days\b/.test(l) || D.length > 1)
  )
    return D;
  if (D.length && CLASSW.test(l) && !/\bnext\b|\bthis\b|\bcoming\b|\bon\s+\d/.test(l)) return D;
  return null;
}
function titleOf(seg) {
  const kid = (S.child || "").toLowerCase();
  let t = seg
    .replace(/\b(after|before)\b.*$/i, "")
    .replace(/\b\d{1,2}([:.]\d{2})?\s*(am|pm|a\.m\.|p\.m\.)?\b/gi, " ")
    .replace(/\b(\d{1,2})(st|nd|rd|th)\b/gi, " ")
    .replace(/[–—\-\/,:;()!?]/g, " ");
  const W = t
    .split(/\s+/)
    .filter(Boolean)
    .filter((w) => {
      const l = w.toLowerCase().replace(/'s$/, "");
      if (FILLER.has(l)) return false;
      if (kid && l === kid) return false;
      if (/^(sun|mon|tue|tues|wed|wednes|thu|thur|thurs|fri|sat|satur)(day|days|s)?$/.test(l)) return false;
      if (/^(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*$/.test(l)) return false;
      if (/^(one|two|three|half|an)$/.test(l)) return false;
      return true;
    });
  const s = W.slice(0, 6).join(" ").trim();
  return s ? s[0].toUpperCase() + s.slice(1) : "";
}
function splitPlans(text) {
  const out = [];
  const add = (s) => {
    s = s.trim().replace(/[.!]+$/, "");
    if (!s) return;
    if (out.length && !titleOf(s) && !HAVEW.test(s)) out[out.length - 1] += " " + s;
    else out.push(s);
  };
  text.split(/\n+|(?<=[.!?])\s+(?=[A-Z])|;\s*/).forEach((sent) => {
    if (HAVEW.test(sent.trim())) add(sent);
    else sent.split(/,\s+/).forEach(add);
  });
  return out;
}
function ampmGuess(t, w) {
  const l = t.toLowerCase();
  if (!w.start || /\d\s*(am|pm|a\.m\.|p\.m\.)|\b(am|pm|noon)\b/.test(l)) return null;
  const h = +w.start.slice(0, 2);
  if (/\b(morning)\b/.test(l)) return h >= 12 ? clock24(toMins(w.start) - 720) : null;
  if (/\b(evening|night|afternoon)\b/.test(l)) return h < 12 ? clock24(toMins(w.start) + 720) : null;
  if (h >= 1 && h <= 6) return "pm";
  if (h >= 7 && h <= 11) return "ask";
  return null;
}
/* "I have a microscope, two comics and a globe": one shelf item per thing named, sorted into a category */
const HAVE_CATEGORY = [
  [/\b(book|books|comic|comics|story|novel|encyclopedia|atlas)\b/i, "book"],
  [GAMEW, "game"],
  [/\b(tablet|laptop|computer|ipad|phone|kindle|tv|speaker)\b/i, "electronics"],
  [/\b(microscope|magnifying|telescope|globe|kit|magnet|lens|thermometer|binoculars)\b/i, "equipment"],
];
function haveItems(list) {
  return list
    .split(/,\s*|\s+and\s+/)
    .map((s) => s.replace(/^(a|an|the|some)\s+/i, "").trim())
    .filter(Boolean)
    .map((n) => ({
      type: "have",
      title: n[0].toUpperCase() + n.slice(1),
      who: "you",
      category: (HAVE_CATEGORY.find(([re]) => re.test(n)) || [0, "other"])[1],
      keep: true,
    }));
}
/* what kind of plan a sentence describes: the first rule that matches wins; timed = it has a time or days */
function planType(seg, timed, start) {
  const l = seg.toLowerCase();
  const type = RESTW.test(l)
    ? "rest"
    : MEALW.test(l)
      ? "meal"
      : TODOW.test(seg)
        ? "todo"
        : APPTW.test(l)
          ? "other"
          : CLASSW.test(l)
            ? "class"
            : OUTW.test(l)
              ? "outing"
              : timed
                ? "class"
                : "todo";
  return type === "todo" && start && !TODOW.test(seg) ? "other" : type;
}
/* who a plan is for: the parent, the child, or both */
function planWho(l, type) {
  if (/\b(i|me|my)\b/.test(l) && !CLASSW.test(l)) return "you";
  if (["class", "rest"].includes(type)) return "kid";
  if (/\b(we|us|together|family)\b/.test(l)) return "both";
  return type === "todo" ? "you" : "both";
}
function localParse(text) {
  const items = [],
    asks = [];
  splitPlans(text).forEach((seg) => {
    const l = seg.toLowerCase();
    const hv = HAVEW.exec(seg);
    if (hv) {
      items.push(...haveItems(seg.slice(hv[0].length)));
      return;
    }
    let w = whenOf(seg),
      days = recurring(seg),
      date = days ? null : dateWords(seg);
    const title = titleOf(seg);
    if (!title) return;
    const type = planType(seg, w.start || days, w.start),
      who = planWho(l, type);
    const it = {
      type,
      title,
      who,
      date: days ? null : date || (type === "todo" ? today : null),
      days: days || null,
      start: w.start || null,
      end: w.end || null,
      note: "",
      keep: true,
      _src: seg,
    };
    if (!it.start && /\bafter\b/.test(l)) {
      const fx = fixItem({ ...it, note: seg });
      if (fx.start) {
        it.start = fx.start;
        it.end = fx.end || null;
        if (fx.days?.length) it.days = fx.days;
      }
    }
    const ap = ampmGuess(seg, it);
    if (ap === "pm") {
      it.start = clock24(toMins(it.start) + 720);
      if (it.end && toMins(it.end) < toMins(it.start)) it.end = clock24(toMins(it.end) + 720);
    } else if (ap === "ask")
      asks.push({
        i: items.length,
        need: "ampm",
        q: `Is ${title} at ${clock(toMins(it.start))
          .replace(/:00/, "")
          .replace(/ ?(am|pm)/, "")} in the morning or the evening?`,
      });
    else if (ap) it.start = ap;
    if (it.start && !it.end) {
      const d = w.dur || (type === "meal" ? 45 : 60);
      it.end = clock24(toMins(it.start) + d);
    }
    if (["class", "rest", "meal", "outing"].includes(type)) {
      if (!it.days && !it.date)
        asks.push({
          i: items.length,
          need: "days",
          q: `Which days is ${title}? (e.g. Tue and Thu, every day, or a date)`,
        });
      if (!it.start && type !== "outing")
        asks.push({ i: items.length, need: "time", q: `What time is ${title}? (e.g. 5 to 6 pm)` });
    }
    items.push(it);
  });
  return { items, asks };
}
function pendingWork() {
  const out = [],
    O = openWork();
  O.wsGoing.forEach((x) =>
    out.push({
      t: x.w.title,
      sub: `${chT(x.u)} · ${x.tot - x.ans} questions left`,
      m: Math.min(25, Math.max(5, Math.round((x.tot - x.ans) * 1.5))),
      act: `data-act="ws" data-k="${x.u.k}" ${x.w.id ? `data-w="${esc(x.w.id)}"` : ""}`,
      go: "Continue",
    }),
  );
  (S.todos || [])
    .filter((t) => !t.done && t.date <= today)
    .forEach((t) =>
      out.push({
        t: t.title,
        sub: t.date < today ? "To-do from " + fmt(t.date) : "To-do for today",
        m: 10,
        act: `data-act="told"`,
        go: "Open",
      }),
    );
  O.started.forEach((x) =>
    out.push({
      t: x.w.title || wkTitle(x.u, x.id, ""),
      sub: `${chT(x.u)} · started ${fmt(x.w.started)}`,
      m: 15,
      act: `data-act="todo"`,
      go: "Open",
    }),
  );
  O.wsMissed.forEach((x) =>
    out.push({
      t: x.w.title,
      sub: `${chT(x.u)} · not started`,
      m: Math.min(25, Math.max(8, Math.round(x.tot * 1.5))),
      act: `data-act="ws" data-k="${x.u.k}" ${x.w.id ? `data-w="${esc(x.w.id)}"` : ""}`,
      go: "Start",
    }),
  );
  return out;
}
function freeNow() {
  const nm = nowMin(),
    d = daySettings(today),
    its = dayPlan(today).filter((i) => isTask(i) && !i.anytime && !i.done && !evPast(i, today) && !snzd(i, today));
  if (its.some((i) => i.at <= nm && nm < i.at + i.dur)) return 0;
  if (its.some((i) => OURS(i) && i.at + i.dur <= nm)) return 0;
  const nx = its.filter((i) => i.at > nm).sort((a, b) => a.at - b.at)[0],
    end = nx ? nx.at : Math.max(nm, toMins(d.eveAt || "20:30"));
  return Math.max(0, Math.min(end - nm, 180));
}
const REM = () => S.rem || (S.rem = { nudge: true, notif: false });
function nudgeCard() {
  if (REM().nudge === false || (S.nudgeOff?.[today] || 0) > Date.now()) return "";
  const free = freeNow();
  if (free < 10) return "";
  const P = pendingWork()
    .filter((p) => p.m <= free)
    .slice(0, 2);
  if (!P.length) return "";
  return `<section class="card nudge-card"><div class="row" style="flex-wrap:nowrap;gap:10px">${blob("var(--sun)", 6, "wow", "nb", 'width="40" height="40"')}<div><b class="h5">${free >= 120 ? "Free time now" : `${hmin(free)} free now`}. Finish one?</b><p class="xs muted">Nothing else is planned${free < 120 ? " until then" : ""}.</p></div></div>
    ${P.map((p) => `<div class="row nrow"><div style="flex:1;min-width:0"><b class="sm">${esc(p.t)}</b><br><span class="xs muted">${esc(p.sub)} · ≈ ${hmin(p.m)}</span></div><button class="btn sm" ${p.act}>${p.go}</button></div>`).join("")}
    <div class="row" style="gap:16px"><button class="link sm" data-act="nudgeoff">Not now</button><button class="link sm" data-act="rem">Reminders on my phone</button></div></section>`;
}
/* phone reminders go through the phone's own calendar: a repeating event with an alert */
function freeSlots(days = 7) {
  const out = [];
  for (let k = 0; k < days; k++) {
    const d = addDays(today, k),
      D0 = daySettings(d),
      its = dayPlan(d)
        .filter((i) => i.kind !== "brk" && !i.anytime)
        .sort((a, b) => a.at - b.at),
      lo = toMins(D0.start || "09:30"),
      hi = toMins(D0.eveAt || "20:30") - 30;
    let cur = lo;
    const lastL = Math.max(lo, ...its.filter((i) => i.kind === "lesson").map((i) => i.at + i.dur));
    for (const i of [...its, { at: hi, dur: 0 }]) {
      if (i.at - cur >= 25 && cur >= lastL) {
        out.push({ d, at: Math.ceil(cur / 15) * 15 });
        break;
      }
      cur = Math.max(cur, i.at + i.dur);
    }
  }
  return out;
}
function suggestRemTime() {
  const dd = REM().days || [1, 2, 3, 4, 5],
    S2 = freeSlots(7).filter((x) => dd.includes(parse(x.d).getDay())),
    c = {};
  S2.forEach((x) => {
    c[x.at] = (c[x.at] || 0) + 1;
  });
  const best = Object.entries(c).sort((a, b) => b[1] - a[1] || a[0] - b[0])[0];
  return best ? clock24(+best[0]) : "16:30";
}
const BYD = ["SU", "MO", "TU", "WE", "TH", "FR", "SA"];
function remLinks() {
  const R = REM(),
    t = R.time || suggestRemTime(),
    days = R.days || [1, 2, 3, 4, 5],
    [h, m] = t.split(":").map(Number),
    start = new Date(parse(today));
  start.setHours(h, m, 0, 0);
  if (start < new Date()) start.setDate(start.getDate() + 1);
  while (!days.includes(start.getDay())) start.setDate(start.getDate() + 1);
  const f = (d) =>
      `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, "0")}${String(d.getDate()).padStart(2, "0")}T${String(d.getHours()).padStart(2, "0")}${String(d.getMinutes()).padStart(2, "0")}00`,
    end = new Date(start.getTime() + 20 * 6e4),
    rr = `RRULE:FREQ=WEEKLY;BYDAY=${days.map((x) => BYD[x]).join(",")}`,
    title = "DeepKids: a few minutes to finish what's open",
    body = "Open DeepKids to see what's waiting: worksheets, projects and anything you skipped.";
  let tz = "";
  try {
    tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
  } catch (e) {}
  const g = `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(title)}&dates=${f(start)}/${f(end)}&details=${encodeURIComponent(body)}&recur=${encodeURIComponent(rr)}${tz ? "&ctz=" + encodeURIComponent(tz) : ""}`;
  const ics = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//DeepKids//Reminders//EN",
    "BEGIN:VEVENT",
    "UID:dk-rem-" + Date.now() + "@deepkids",
    "DTSTAMP:" + f(new Date()),
    "DTSTART:" + f(start),
    "DURATION:PT20M",
    rr,
    "SUMMARY:" + title,
    "DESCRIPTION:" + body,
    "BEGIN:VALARM",
    "ACTION:DISPLAY",
    "DESCRIPTION:" + title,
    "TRIGGER:PT0M",
    "END:VALARM",
    "END:VEVENT",
    "END:VCALENDAR",
  ].join("\r\n");
  return { g, ics, t, days };
}
async function saveIcs() {
  const { ics } = remLinks(),
    name = "DeepKids reminder.ics";
  try {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([ics], { type: "text/calendar" }));
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    toast("Saved. Open it to add the reminder to your calendar.");
  } catch (e) {
    toast("Couldn't save the file here");
  }
}
function remView() {
  setSheetTitle("Reminders");
  const R = REM(),
    L = remLinks(),
    NOK = typeof Notification !== "undefined";
  return `<p class="sm muted">DeepKids reminds you only when the day has free time and something is waiting to be finished.</p>
  <section class="card"><span class="eyebrow">On your phone</span><b class="h5">A daily reminder in your calendar</b><p class="xs muted">Your phone's calendar alerts you, even when DeepKids is closed. We picked a time that's usually free in your plan.</p>
    <div class="row" style="gap:10px;align-items:center"><label class="sm">At <input class="inp" type="time" data-remf="time" value="${L.t}" style="width:auto;height:40px"></label></div>
    <div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button aria-pressed="${L.days.includes(d)}" data-act="remday" data-d="${d}">${DAYS3[d]}</button>`).join("")}</div>
    <div class="row" style="gap:10px;flex-wrap:wrap"><a class="btn accent sm" href="${esc(L.g)}" target="_blank" rel="noopener">Add to Google Calendar</a><button class="btn soft sm" data-act="remics">Apple or other calendar</button></div>
    <p class="xs muted">Google Calendar opens with the reminder filled in: tap Save. Changed the time? Delete the old one in your calendar and add again.</p></section>
  <section class="card"><span class="eyebrow">While DeepKids is open</span><label class="zrow"><input type="checkbox" data-remck="notif" ${R.notif && NOK && Notification.permission === "granted" ? "checked" : ""} ${NOK ? "" : "disabled"}><span><b class="sm">Pop-up when there's free time</b><br><span class="xs muted">${NOK ? "Even if you've switched to another app, as long as DeepKids is still open." : "This phone or view doesn't allow pop-ups from DeepKids."}</span></span></label>
    <label class="zrow"><input type="checkbox" data-remck="nudge" ${R.nudge !== false ? "checked" : ""}><span><b class="sm">A card on Today when you open the app</b><br><span class="xs muted">Shows one or two things that fit the free time.</span></span></label></section>`;
}
let lastNote = 0;
function paceFactor() {
  const R = (S.pace || [])
    .filter((p) => p.est > 0 && p.took > 0)
    .slice(-60)
    .map((p) => (p.took * 60) / p.est)
    .filter((r) => r > 0.2 && r < 4)
    .sort((a, b) => a - b);
  if (R.length < 5) return null;
  return Math.min(2, Math.max(0.5, R[Math.floor(R.length / 2)]));
}
function estMins(u, n, tot) {
  let m = 0;
  try {
    const st = stepState({ u, n, tot });
    m = st.filter((x) => !x.ok).reduce((a, x) => a + (x.mins || 0), 0) * 60;
  } catch (e) {}
  if (!m) m = lessonMins(u.subj);
  const f = paceFactor();
  return { m: Math.max(5, Math.round((m * (f || 1)) / 5) * 5), own: !!f };
}
const estTxt = (u, n, tot) => `≈ ${hmin(estMins(u, n, tot).m)}`;
function dedupeEv() {
  const seen = new Set(),
    E = S.events || [],
    F = E.filter((e) => {
      const k = [
        String(e.title || "").toLowerCase(),
        e.start,
        e.end,
        e.rep,
        (e.days || []).slice().sort().join(),
        e.date || "",
      ].join("|");
      if (seen.has(k)) return false;
      seen.add(k);
      return true;
    });
  if (F.length !== E.length) S.events = F;
}
const evShort = (e) =>
  e.who === "kid"
    ? `${S.child || "Child"} ${e.kind === "rest" ? "rests" : "goes"}`
    : e.who === "both"
      ? "Together"
      : "You";
const evAsk = (e) => ["class", "online", "outing"].includes(e.kind) || /tuition|class|coaching|lesson/i.test(e.title);
function evGate(it, date) {
  const e = it.ev;
  if (!e || it.done) return false;
  if (date > today || (date === today && !it.anytime && nowMin() < it.at)) {
    openSheet({ mode: "evpre", date, id: e.id });
    return true;
  }
  if (evAsk(e)) {
    ui.evf = {};
    openSheet({ mode: "evdone", date, id: e.id });
    return true;
  }
  return false;
}
const evFind = (id) => [...(S.events || []), ...(S.cal?.ev || [])].find((e) => e.id === id);
function evpreView() {
  const { date, id } = ui.sheet,
    e = evFind(id);
  setSheetTitle(e ? e.title : "Plan");
  if (!e) return "";
  const day = date === today ? "today" : fmt(date);
  return `<div class="exdone">${kidBlob("mascot")}<h2 class="fs6">${esc(e.title)}</h2><p>${e.start ? `Starts at <b>${clock(toMins(e.start))}</b> ${esc(day)}.` : ""} You can mark it done once it has started.</p><div class="col" style="gap:10px;width:100%"><button class="btn line" data-act="evcancel" data-id="${esc(id)}" data-date="${date}">Cancel it for ${esc(day)}</button><button class="btn" data-act="texit">Keep it</button></div><p class="xs muted">Cancelling frees the time for lessons that day. You can undo it.</p></div>`;
}
const MOODS = [
  ["great", "Went well"],
  ["ok", "Okay"],
  ["hard", "Was hard"],
];
function evdoneView() {
  const { date, id } = ui.sheet,
    e = evFind(id),
    F = ui.evf || (ui.evf = {});
  setSheetTitle(e ? e.title : "Check-in");
  if (!e) return "";
  const kid = esc(S.child || "your child");
  return `<p class="sm muted">${esc(fmt(date))}${e.start ? " · " + clock(toMins(e.start)) + (e.end ? "–" + clock(toMins(e.end)) : "") : ""}. A few quick questions so DeepKids knows what happened. Skip any.</p>
  <div class="chat"><div class="bub cl">Did ${kid} go?</div><div class="row" style="gap:8px"><button class="chip" aria-pressed="${F.went !== false}" data-act="evf" data-k="went" data-v="1">Yes, went</button><button class="chip" aria-pressed="${F.went === false}" data-act="evf" data-k="went" data-v="0">Missed it</button></div>
  ${
    F.went === false
      ? `<div class="bub cl">What happened?</div><div class="qa"><input class="inp" id="evf-note" placeholder="Unwell, teacher on leave, holiday…" value="${esc(F.note || "")}"></div>`
      : `<div class="bub cl">What did they cover?</div><div class="qa"><textarea class="inp" id="evf-covered" rows="2" placeholder="e.g. Plants: parts of a flower, did a worksheet">${esc(F.covered || "")}</textarea></div>
  <div class="bub cl">How did it go?</div><div class="row" style="gap:8px">${MOODS.map(([k, l]) => `<button class="chip" aria-pressed="${F.mood === k}" data-act="evf" data-k="mood" data-v="${k}">${l}</button>`).join("")}</div>
  <div class="bub cl">Any homework?</div><div class="qa"><input class="inp" id="evf-hw" placeholder="Leave empty if none" value="${esc(F.hw || "")}"></div>
  <div class="bub cl">Anything the teacher said, or to follow up?</div><div class="qa"><input class="inp" id="evf-note" placeholder="Optional" value="${esc(F.note || "")}"></div>`
  }</div>
  <div class="row" style="gap:10px;margin-top:10px"><button class="btn green" data-act="evsave">Save</button><button class="link sm" data-act="evsave" data-quick="1">Just mark it done</button></div>`;
}
function evSave(quick) {
  const { date, id } = ui.sheet,
    e = evFind(id),
    F = ui.evf || {},
    v = (k) => (document.getElementById("evf-" + k)?.value || "").trim();
  if (!e) return;
  const rec = quick
    ? { went: true, at: Date.now() }
    : {
        went: F.went !== false,
        covered: v("covered"),
        mood: F.mood || "",
        hw: v("hw"),
        note: v("note"),
        at: Date.now(),
      };
  S.evlog = { ...(S.evlog || {}), [date + "|" + id]: rec };
  S.tl[date + "|e-" + id] = Date.now();
  if (rec.hw)
    S.todos = [
      ...(S.todos || []),
      {
        id: newId(),
        title: `${e.title} homework: ${rec.hw}`.slice(0, 120),
        who: "kid",
        date: addDays(date, 1),
        note: "From " + fmt(date),
        done: false,
      },
    ];
  ui.evf = null;
  sfx(rec.went ? "ok" : "flip");
  toast(rec.went ? (rec.hw ? "Saved · homework added for tomorrow" : "Saved") : "Marked as missed");
  if (!rec.went || quick) goBack();
  commit();
  // a class or outing is learning too: it counts in hours and skills, linked to the topics it teaches
  if (rec.went)
    lifeRecord(
      {
        kind: e.kind === "outing" ? "went" : "class",
        title: e.title,
        text: [rec.covered, rec.note].filter(Boolean).join(". "),
        date,
        mins: e.start && e.end ? Math.max(15, toMins(e.end) - toMins(e.start)) : 60,
        ev: id,
      },
      quick,
    );
}
function cancelNote(d) {
  const C = [...(S.events || []), ...(S.cal?.ev || [])].filter((e) => S.evoff?.[d + "|" + e.id]);
  return C.length
    ? `<p class="xs muted" style="margin:6px 0 0">Cancelled ${d === today ? "today" : "this day"}: ${C.map((e) => `${esc(e.title)} <button class="link xs" data-act="evundo" data-id="${esc(e.id)}" data-date="${d}">Undo</button>`).join(" · ")}</p>`
    : "";
}
function evLogLine(x) {
  const r = x.r;
  return `<li>${esc(x.title)}: ${r.went ? `${r.covered ? esc(r.covered) : "went"}${r.mood ? ` <span class="xs muted">(${esc(MOODS.find((m) => m[0] === r.mood)?.[1] || "")})</span>` : ""}${r.hw ? ` · homework: ${esc(r.hw)}` : ""}${r.note ? ` · ${esc(r.note)}` : ""}` : `missed${r.note ? " (" + esc(r.note) + ")" : ""}`}</li>`;
}
const DAYS3 = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const dayList = (a) => {
  const o = [1, 2, 3, 4, 5, 6, 0].filter((x) => (a || []).includes(x)),
    j = o.join();
  return j === "1,2,3,4,5,6,0"
    ? "Every day"
    : j === "1,2,3,4,5"
      ? "Mon–Fri"
      : j === "1,2,3,4,5,6"
        ? "Mon–Sat"
        : j === "6,0"
          ? "Weekends"
          : o.map((x) => DAYS3[x]).join(", ");
};
const EVK = { class: "Class", online: "Online class", outing: "Outing", rest: "Rest", meal: "Meal", other: "" };
function evSub(e) {
  const who =
    e.who === "kid"
      ? (e.kind === "rest" ? `${S.child || "Child"} rests` : `${S.child || "Child"} goes`) + " · you're free"
      : e.who === "both"
        ? "Together"
        : "";
  return [EVK[e.kind] ?? "", e.rep === "weekly" ? dayList(e.days) : "", who].filter(Boolean).join(" · ");
}
function evLine(e) {
  return `${e.rep === "weekly" ? dayList(e.days) : e.date ? fmt(e.date) : ""}${e.start ? ` · ${clock(toMins(e.start))}${e.end ? "–" + clock(toMins(e.end)) : ""}` : " · time not set"}`;
}
function routinesText() {
  return (
    (S.events || [])
      .map(
        (e) =>
          `- id ${e.id}: "${e.title}" (${e.kind}, ${e.who}) ${e.rep === "weekly" ? "every " + dayList(e.days) : "on " + e.date} ${e.start || "?"}–${e.end || "?"}`,
      )
      .join("\n") || "(none yet)"
  );
}
/* old bad sorts saved repeating things as to-dos: turn them into timed routines */
/* earlier sorting marked some tuition and classes as the parent's: they are the child's */
function fixWho() {
  if (S.fixW1) return;
  S.fixW1 = 1;
  (S.events || []).forEach((e) => {
    if (e.who === "you" && /tuition|coaching|class|lesson|exam/i.test(e.title) && !/\bmy\b/i.test(e.title))
      e.who = "kid";
  });
}
function fixRoutines() {
  if (S.fixR1 || !S.todos?.length) return;
  S.fixR1 = 1;
  const E = [...(S.events || [])],
    rep = /every ?day|daily|weekdays?|every (mon|tue|wed|thu|fri|sat|sun)/i;
  S.todos = S.todos.filter((td) => {
    const txt = td.title + " " + (td.note || "");
    if (!rep.test(txt)) return true;
    if (E.some((e) => e.title.toLowerCase() === td.title.toLowerCase())) return false;
    const m = /after (?:returning from |coming from |coming back from )?(.+?)(?:,|$| every| daily)/i.exec(txt),
      ref =
        m &&
        E.find(
          (e) =>
            txt.toLowerCase().includes(e.title.toLowerCase()) ||
            e.title.toLowerCase().includes(m[1].trim().toLowerCase()),
        ),
      hrs = +(/(\d+(?:\.\d+)?) ?(?:hour|hr)/i.exec(txt) || [])[1] || 1;
    if (ref && ref.end) {
      if (E.some((e) => e.start === ref.end && (e.days || []).join() === (ref.days || []).join() && e.kind !== "class"))
        return false;
      E.push({
        id: newId(),
        title: td.title.replace(/ for \d+ hours?/i, ""),
        kind: /rest|nap|sleep/i.test(txt) ? "rest" : "other",
        who: td.who || "kid",
        start: ref.end,
        end: clock24(toMins(ref.end) + hrs * 60),
        rep: ref.rep,
        date: ref.date,
        days: [...(ref.days || [])],
        from: today,
        note: "",
      });
      return false;
    }
    return true;
  });
  S.events = E;
}
/* safety net: whatever Claude returns, anything with a time or a repeat lands on the calendar */
function whenOf(txt) {
  const t = " " + String(txt || "").toLowerCase() + " ",
    T = [];
  t.replace(/(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm|a\.m\.|p\.m\.)?/g, (m, h, mm, ap, off) => {
    if (+h > 23) return m;
    const prev = t.slice(Math.max(0, off - 8), off),
      next = t.slice(off + m.length, off + m.length + 8);
    if (!ap && !mm && !/(at|from|to|till|until|-|–)\s*$/.test(prev) && !/^\s*(to|-|–|till)\s*\d/.test(next)) return m;
    let H = +h;
    if (ap) {
      const p = ap[0] === "p";
      if (p && H < 12) H += 12;
      if (!p && H === 12) H = 0;
    }
    T.push([H, +(mm || 0), !!ap]);
    return m;
  });
  if (T.length === 2 && !T[0][2] && T[1][2] && T[1][0] >= 12 && T[0][0] < 12 && T[0][0] + 12 <= T[1][0]) T[0][0] += 12;
  const f = (x) => String(x[0]).padStart(2, "0") + ":" + String(x[1]).padStart(2, "0"),
    W = { one: 1, an: 1, a: 1, two: 2, three: 3, half: 0.5 },
    hx = /(\d+(?:\.\d+)?|one|two|three|an|a|half)\s*(?:hours?|hrs?)/.exec(t),
    dur = /half an hour/.test(t) ? 30 : hx ? (W[hx[1]] ?? +hx[1]) * 60 : +(/(\d+)\s*min/.exec(t) || [])[1] || 0;
  let days = null;
  if (/every ?day|daily|each day/.test(t)) days = [0, 1, 2, 3, 4, 5, 6];
  else if (/week ?days|mon(day)?\s*(-|–|to)\s*fri/.test(t)) days = [1, 2, 3, 4, 5];
  else if (/weekends?/.test(t)) days = [0, 6];
  else {
    const D = [
      ["sun", 0],
      ["mon", 1],
      ["tue", 2],
      ["wed", 3],
      ["thu", 4],
      ["fri", 5],
      ["sat", 6],
    ]
      .filter(([k]) => new RegExp("\\b" + k + "[a-z]*").test(t))
      .map((x) => x[1]);
    if (D.length && (/every|on |\b(mon|tue|wed|thu|fri|sat|sun)[a-z]*s\b/.test(t) || D.length > 1)) days = D;
  }
  return { start: T[0] ? f(T[0]) : null, end: T[1] ? f(T[1]) : null, days, dur };
}
const RESTW = /\b(nap|naps|napping|sleep|sleeps|sleeping|rest|rests|resting)\b/i;
function fixItem(x) {
  if (["have", "update"].includes(x.type)) return x;
  const txt = [x.title, x.note].join(" "),
    w = whenOf(txt);
  if (x.date && !/every|daily/i.test(txt)) w.days = null;
  if (RESTW.test(txt) && ["todo", "note", "chore", "reminder"].includes(x.type)) x.type = "rest";
  if (!x.days?.length && w.days) x.days = w.days;
  if (!x.start && w.start) {
    x.start = w.start;
    if (!x.end && w.end) x.end = w.end;
  }
  if (!x.start) {
    const m =
        /after\s+(?:returning from |coming (?:back )?from |coming home from )?(?:the |her |his )?(.+?)(?:[,.;]|$| every| daily| on )/i.exec(
          txt,
        ),
      E = S.events || [],
      ref =
        m &&
        (E.find((e) => m[1].toLowerCase().includes(e.title.toLowerCase())) ||
          E.find((e) => e.title.toLowerCase().includes(m[1].trim().toLowerCase().split(" ")[0])));
    if (ref?.end) {
      x.start = ref.end;
      if (ref.rep === "weekly") x.days = [...ref.days];
      else if (ref.date) x.date = ref.date;
    }
  }
  if (x.start && !x.end && w.dur) x.end = clock24(toMins(x.start) + w.dur);
  if ((x.type === "todo" && x.days?.length && x.start) || (x.type === "note" && x.start))
    x.type = RESTW.test(txt) ? "rest" : "other";
  return x;
}
const GOOGLE_CAL = "Google Calendar";
let MCP = null,
  MCPT = false;
async function mcpH() {
  if (!MCPT) {
    MCPT = true;
    try {
      MCP = (await window.claude?.use?.("mcp")) || null;
    } catch (e) {
      MCP = null;
    }
  }
  return MCP;
}
function findArr(x, d = 0) {
  if (x == null || d > 5) return null;
  if (typeof x === "string") {
    try {
      return findArr(JSON.parse(x), d + 1);
    } catch (e) {
      return null;
    }
  }
  if (Array.isArray(x)) {
    if (x.some((o) => o && typeof o === "object" && (o.start || o.summary || o.start_time || o.startTime))) return x;
    for (const y of x) {
      const r = findArr(y, d + 1);
      if (r) return r;
    }
    return null;
  }
  if (typeof x === "object") {
    for (const k of ["events", "items", "data", "results", "result"])
      if (x[k] != null) {
        const r = findArr(x[k], d + 1);
        if (r) return r;
      }
    for (const v of Object.values(x)) {
      const r = findArr(v, d + 1);
      if (r) return r;
    }
  }
  return null;
}
function calArr(x, d = 0) {
  if (x == null || d > 5) return [];
  if (typeof x === "string") {
    try {
      return calArr(JSON.parse(x), d + 1);
    } catch (e) {
      return [];
    }
  }
  if (Array.isArray(x)) return x.filter((o) => o && typeof o === "object" && o.id && (o.summary || o.name || o.title));
  if (typeof x === "object") {
    for (const v of Object.values(x)) {
      const r = calArr(v, d + 1);
      if (r.length) return r;
    }
  }
  return [];
}
const tOf = (v) => (typeof v === "string" ? v : v?.dateTime || v?.date_time || v?.date || null);
function gcMap(o) {
  const s = tOf(o.start || o.start_time || o.startTime),
    e = tOf(o.end || o.end_time || o.endTime);
  if (!s || o.status === "cancelled") return null;
  const allDay = /^\d{4}-\d{2}-\d{2}$/.test(s),
    sd = allDay ? parse(s) : new Date(s);
  if (isNaN(sd)) return null;
  const ed = e ? (allDay ? parse(e) : new Date(e)) : null,
    hh = (d) => String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0");
  return {
    id:
      "g" +
      String(o.id || o.eventId || s + (o.summary || ""))
        .replace(/[^\w-]/g, "")
        .slice(-40),
    title: String(o.summary || o.title || o.name || "Busy").slice(0, 80),
    date: iso(sd),
    start: allDay ? null : hh(sd),
    end: allDay || !ed || isNaN(ed) ? null : hh(ed),
    who: "you",
    kind: "other",
    note: "Google Calendar",
    src: "gcal",
    allDay,
  };
}
async function gcInput(cal) {
  let props = {};
  try {
    const d = await MCP.describeTool(GOOGLE_CAL, "list_events");
    props = d?.inputSchema?.properties || {};
  } catch (e) {}
  const K = Object.keys(props),
    used = new Set(),
    pick = (re) => {
      const k = K.find((k) => !used.has(k) && re.test(k));
      if (k) used.add(k);
      return k;
    },
    inp = {};
  const cid = pick(/^calendar_?id$|^calendar$/i) || pick(/calendar/i);
  if (cid && cal) inp[cid] = cal;
  const a = pick(/^time_?min$/i) || pick(/^(start|from|after)|min_?time|start_?time/i) || "timeMin",
    b = pick(/^time_?max$/i) || pick(/^(end|to|until|before)|max_?time|end_?time/i) || "timeMax";
  inp[a] = new Date(parse(today)).toISOString();
  inp[b] = new Date(parse(addDays(today, 60))).toISOString();
  const mx = pick(/max|limit|page_?size/i);
  if (mx) inp[mx] = 250;
  const se = pick(/single|expand/i);
  if (se && props[se]?.type === "boolean") inp[se] = true;
  const ob = pick(/order/i);
  if (ob && se) inp[ob] = "startTime";
  return inp;
}
async function gcSync(manual) {
  if (!ACC) return;
  const m = await mcpH();
  if (!m) {
    S.cal = { ...(S.cal || {}), err: "nomcp" };
    if (manual) render();
    return;
  }
  ui.gcBusy = true;
  if (manual) render();
  try {
    if (!S.cal?.list) {
      try {
        const r = await m.callTool(GOOGLE_CAL, "list_calendars", {});
        const L = calArr(r.payload).map((c) => ({
          id: String(c.id),
          name: String(c.summary || c.name || c.title).slice(0, 60),
          primary: !!c.primary,
        }));
        S.cal = { ...(S.cal || {}), list: L, cals: S.cal?.cals || L.filter((c) => c.primary).map((c) => c.id) };
      } catch (e) {
        if (
          [
            "server_not_connected",
            "needs_reauth",
            "not_in_manifest",
            "approval_required",
            "consent_required",
            "blocked_by_policy",
            "selection_required",
          ].includes(e?.code)
        )
          throw e;
      }
    }
    const cals = S.cal?.cals?.length ? S.cal.cals : [null];
    let all = [];
    for (const c of cals) {
      const r = await m.callTool(GOOGLE_CAL, "list_events", await gcInput(c), { cache: false });
      all = all.concat((findArr(r.payload) || []).map(gcMap).filter(Boolean));
    }
    const seen = new Set();
    all = all
      .filter((e) => !seen.has(e.id) && seen.add(e.id))
      .sort((a, b) => (a.date < b.date ? -1 : 1))
      .slice(0, 400);
    S.cal = { ...(S.cal || {}), on: true, ev: all, at: Date.now(), err: "" };
    if (manual) {
      sfx("ok");
      toast(
        all.length
          ? `${all.length} events from Google Calendar`
          : "Connected. Nothing on your calendar in the next 60 days.",
      );
    }
    commit();
  } catch (e) {
    S.cal = { ...(S.cal || {}), err: e?.code || "upstream_error" };
    if (manual) render();
  } finally {
    ui.gcBusy = false;
    if (manual) render();
  }
}
const GCERR = {
  nomcp: "Linking Google Calendar is coming soon on the website. Use the reminder file or calendar import below for now.",
  server_not_connected: "Add Google Calendar in claude.ai Settings → Connectors, then tap Connect again.",
  selection_required:
    "Pick which Google Calendar account to use in the prompt claude.ai shows, then tap Connect again.",
  needs_reauth: "Google Calendar needs signing in again: claude.ai Settings → Connectors → Google Calendar.",
  not_in_manifest: "DeepKids needs your OK to read your calendar. Tap Connect and choose Allow.",
  approval_required: "DeepKids needs your OK to read your calendar. Tap Connect and choose Allow.",
  consent_required: "DeepKids needs your OK to read your calendar. Tap Connect and choose Allow.",
  blocked_by_policy: "Your organisation doesn't allow calendar access here.",
  server_unavailable: "Google Calendar didn't answer. Try again in a minute.",
  tool_error: "Google Calendar couldn't send the events. Try Refresh.",
};
const lessonMins = (s) => hpdOf(s) * 60;
function parseICS(txt) {
  const lines = txt.replace(/\r?\n[ \t]/g, "").split(/\r?\n/),
    ev = [];
  let cur = null;
  for (const l of lines) {
    if (l === "BEGIN:VEVENT") cur = {};
    else if (l === "END:VEVENT") {
      if (cur) ev.push(cur);
      cur = null;
    } else if (cur) {
      const i = l.indexOf(":");
      if (i < 0) continue;
      cur[l.slice(0, i).split(";")[0]] = l.slice(i + 1);
    }
  }
  const P = (v) => {
    const m = (v || "").match(/^(\d{4})(\d{2})(\d{2})(?:T(\d{2})(\d{2})(\d{2})?(Z)?)?/);
    if (!m) return null;
    return {
      d: m[4]
        ? m[7]
          ? new Date(Date.UTC(+m[1], m[2] - 1, +m[3], +m[4], +m[5]))
          : new Date(+m[1], m[2] - 1, +m[3], +m[4], +m[5])
        : new Date(+m[1], m[2] - 1, +m[3]),
      allDay: !m[4],
    };
  };
  const BY = { SU: 0, MO: 1, TU: 2, WE: 3, TH: 4, FR: 5, SA: 6 },
    lim = addDays(today, 90),
    hh = (d) => String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0"),
    out = [];
  ev.forEach((e) => {
    const s = P(e.DTSTART),
      en = P(e.DTEND);
    if (!s) return;
    const rr = e.RRULE || "",
      weekly = /FREQ=(WEEKLY|DAILY)/.test(rr),
      until = (rr.match(/UNTIL=(\d{8})/) || [])[1],
      ds = iso(s.d);
    if (!weekly && (ds < today || ds > lim)) return;
    if (weekly && until && until < today.replace(/-/g, "")) return;
    let days = null;
    if (weekly) {
      days = /DAILY/.test(rr)
        ? [0, 1, 2, 3, 4, 5, 6]
        : ((rr.match(/BYDAY=([A-Z0-9,+-]+)/) || [])[1] || "")
            .split(",")
            .map((x) => BY[x.replace(/[^A-Z]/g, "")])
            .filter((x) => x !== undefined);
      if (!days.length) days = [s.d.getDay()];
    }
    const title = (e.SUMMARY || "Calendar event")
      .replace(/\\,/g, ",")
      .replace(/\\n/g, " ")
      .replace(/\\;/g, ";")
      .slice(0, 80);
    out.push({
      type: "calendar",
      title,
      who: "you",
      date: weekly ? null : ds,
      days,
      start: s.allDay ? null : hh(s.d),
      end: en && !en.allDay ? hh(en.d) : null,
      note: "From your calendar",
      keep: true,
    });
  });
  return out.slice(0, 80);
}
function calendarCard() {
  // on the website, Google Calendar waits for Google sign-in scopes; the artifact links it through claude.ai connectors
  if (window.DK_PLATFORM?.name === "web")
    return `<section class="card"><div class="row" style="flex-wrap:nowrap;gap:12px">${blob("var(--sky)", 14, "happy", "", 'width="46" height="46"')}<div><h3 class="fs5">Your calendars</h3><p class="xs muted">Live Google Calendar linking is coming soon. For now, bring in a calendar file: you choose what to keep.</p></div></div><p class="xs muted">Google Calendar on a computer: Settings → Import & export → Export, then unzip. Apple Calendar on a Mac: File → Export.</p><label class="btn soft sm" style="cursor:pointer;justify-self:start">${icon("plus")}Choose an .ics file<input type="file" id="icsFile" accept=".ics,text/calendar" hidden></label></section>`;
  const C = S.cal || {},
    busy = ui.gcBusy,
    err = C.err
      ? `<p class="sm err">${esc(GCERR[C.err] || "Couldn't read your calendar (" + C.err + "). Try Refresh.")}</p>`
      : "";
  const ics = `<details class="mt6"><summary class="link sm pointer">Use Apple or Outlook? Import a file instead</summary><p class="xs muted">Export an .ics file and pick it here. You choose what to keep. A file doesn't update by itself.</p><label class="btn soft sm" style="cursor:pointer;justify-self:start">${icon("plus")}Choose an .ics file<input type="file" id="icsFile" accept=".ics,text/calendar" hidden></label></details>`;
  if (C.on) {
    const n = (C.ev || []).filter((e) => e.date >= today).length,
      L = C.list || [];
    return `<section class="card"><div class="row" style="flex-wrap:nowrap;gap:12px">${blob("var(--sky)", 14, "happy", "", 'width="46" height="46"')}<div><h3 class="fs5">Google Calendar is linked</h3><p class="xs muted">${n} event${n === 1 ? "" : "s"} in the next 60 days${C.at ? " · updated " + new Date(C.at).toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" }) : ""}. It refreshes by itself while DeepKids is open, and the day plan works around it.</p></div></div>
    ${L.length > 1 ? `<div class="col" style="gap:6px"><span class="xs muted">Calendars to show</span><div class="row">${L.map((c) => `<button class="chip" aria-pressed="${(C.cals || []).includes(c.id)}" data-act="gccal" data-id="${esc(c.id)}">${esc(c.name)}</button>`).join("")}</div></div>` : ""}
    ${err}<div class="row"><button class="btn soft sm" data-act="gcsync" ${busy ? "disabled" : ""}>${busy ? "Refreshing…" : "Refresh now"}</button><button class="link sm" data-act="gcoff">Unlink</button></div>${ics}</section>`;
  }
  return `<section class="card"><div class="row" style="flex-wrap:nowrap;gap:12px">${blob("var(--sky)", 14, "happy", "", 'width="46" height="46"')}<div><h3 class="fs5">Link your calendar</h3><p class="xs muted">Classes, tuitions, outings and busy times flow in by themselves and stay up to date. DeepKids only reads your calendar; it never changes it.</p></div></div>
    <button class="btn accent sm self-start" data-act="gcsync" ${busy ? "disabled" : ""}>${busy ? "Connecting…" : "Connect Google Calendar"}</button>${err}<p class="xs muted">First time: claude.ai asks you to add Google Calendar under Settings → Connectors and to allow DeepKids to read it.</p>${ics}</section>`;
}
const PREP_KW = [
  "magnifying glass",
  "magnifier",
  "magnet",
  "kitchen scale",
  "measuring tape",
  "ruler",
  "stopwatch",
  "thermometer",
  "Betadine",
  "food colour",
  "balloons",
  "straws",
  "clay",
  "seeds",
  "glitter",
  "lattu",
  "phone sound meter",
];
function preppedTasks() {
  return Object.keys(S.prep || {})
    .map((id) => {
      const p = id.split("|"),
        i = +p[p.length - 1],
        n = +p[p.length - 2],
        u = unitBy(p.slice(1, -2).join("|"));
      if (!u) return "";
      const x = prepFor(u, n, sessionsFor(u))[i];
      return x ? x.task : "";
    })
    .filter(Boolean);
}
// where in the house a thing is usually found, so one round of the house gets everything for the day
const PLACES = [
  ["buy", "To buy", null],
  [
    "kitchen",
    "From the kitchen",
    /\b(spoons?|plates?|tumblers?|glass|glasses|cups?|bowls?|steel|vessels?|pans?|pots?|jugs?|bottles?|lids?|rice|dal|lentils?|chana|rajma|atta|flour|salt|sugar|jaggery|oil|ghee|milk|curd|buttermilk|tea|lemons?|vinegar|tomato(es)?|onions?|potato(es)?|bananas?|apples?|mangoes|mango|fruits?|vegetables?|idli|roti|chapati|bread|biscuits?|eggs?|water|ice|freezer|fridge|kitchen|masala|turmeric|spices?|foil|tissue|knife|tongs|sieve|strainer|funnel)\b/i,
  ],
  [
    "craft",
    "Paper, pens and craft",
    /\b(paper|pencils?|pens?|crayons?|colou?rs?|chart|markers?|scissors|glue|tape|rulers?|notebooks?|diary|cards?|cardboard|string|thread|rubber bands?|clips?|clay|chalk|stickers?|envelopes?|sheets?|board)\b/i,
  ],
  [
    "outside",
    "From outside",
    /\b(leaf|leaves|soil|mud|sand|stones?|pebbles?|flowers?|plants?|seeds?|twigs?|sticks?|feathers?|grass|trees?|garden|balcony|terrace|window|outdoors?|outside|shells?|bark)\b/i,
  ],
  ["wash", "Bathroom and washing", /\b(buckets?|towels?|soap|basin|mugs?|bath|sponges?|cloth|detergent|brush)\b/i],
  ["other", "Around the house", null],
];
const placeOf = (name, buy) => (buy ? "buy" : (PLACES.find(([, , re]) => re?.test(name)) || PLACES.at(-1))[0]);
// a thing's name as the parent reads it: no "Gather:", and a quantity of one left out
const prepName = (task) =>
  task
    .replace(/^(Gather|Get):? /, "")
    .replace(/ \(1\)$/, "")
    .replace(/ \((\d+)\)$/, " ×$1");
// a long item says what it is first; the rest (which ones, how many) goes under it
const prepSplit = (name) => {
  const at = [": ", " such as ", " (", ", "]
    .map((m) => [name.indexOf(m, 8), m.length])
    .filter(([i]) => i > 0)
    .sort((x, y) => x[0] - y[0])[0];
  return at && name.length > 40
    ? [name.slice(0, at[0]), name.slice(at[0] + (name[at[0]] === " " ? 1 : at[1])).replace(/^such as /, "such as ")]
    : [name, ""];
};
// what and for which lesson, in a couple of words: "Science · Mirror teeth"
const prepFor2 = (p) => {
  const t = (String(p.where || "").match(/“(.+)”/)?.[1] || p.x.u.title).split(/[:—–(]/)[0].trim();
  return `${SUBJ[p.x.subj]} · ${t.length <= 34 ? t : t.split(/\s+/).slice(0, 5).join(" ") + "…"}`;
};
// a lesson's brief for the day, from what the lesson holds: how to start, what today holds, what the child will be able to do
const PREPBRIEF = {};
async function prepBriefHtml(u, n, tot) {
  const steps = daySteps(u, n, tot),
    line = (k, v) => (v ? `<p class="sm"><b>${k}</b> ${esc(v)}</p>` : "");
  let ask = "",
    can = "";
  if (u.board === "unit") {
    try {
      const d = await fxLoad(u.c.unit);
      ask = d.intro?.hook || d.warmup?.[0]?.q || "";
      can = (d.outcomes?.[0] || "").replace(/^By the end,? /i, "").replace(/^I can /i, ""); // written as "I can ...": said of the child
    } catch (e) {}
  } else ask = u.c?.x?.guide || "";
  const today = steps
    .slice(0, 4)
    .map(
      (x) =>
        `${x.label || ""}${x.title && x.title !== x.label ? ": " + String(x.title).split(/[:—–]/)[0].trim() : ""}${x.mins ? " (" + Math.round(x.mins * 60) + " min)" : ""}`,
    )
    .join(" · ");
  return `<section class="card ${subjClass(u.subj)}" style="gap:4px"><div class="row" style="gap:8px"><span class="dotc"></span><span class="eyebrow">${esc(SUBJ[u.subj])} · ${pw(u)} ${n} of ${tot}</span></div><b class="h5">${esc(chT(u))}</b>
    ${line("Start by asking:", ask)}${line("Today:", today)}${line("By the end, your child can:", can)}</section>`;
}
function prepFillBriefs() {
  document.querySelectorAll("#sheet .prepbrief:not([data-done])").forEach(async (el) => {
    const u = unitBy(el.dataset.k),
      key = el.dataset.k + "|" + el.dataset.n;
    if (!u) return;
    PREPBRIEF[key] = PREPBRIEF[key] || (await prepBriefHtml(u, +el.dataset.n, +el.dataset.t));
    if (el.isConnected) {
      el.innerHTML = PREPBRIEF[key];
      el.dataset.done = 1;
    }
  });
}
function prepView() {
  const { date, when } = ui.sheet,
    its = prepBlock(date, when),
    lessons = dayPlan(date).filter((i) => i.kind === "lesson" && !i.done);
  setSheetTitle((when === "am" ? "Morning prep" : "Prep for tomorrow") + " · " + fmt(date));
  if (!its.length && !lessons.length) return `<p class="note">Nothing to prepare. Enjoy the calm.</p>`;
  // one line for each thing, however many lessons need it
  const G = new Map();
  its.forEach((p) => {
    const name = prepName(shopName(p.task)),
      key = shopKey(p.task.replace(/^(Gather|Get):? /, "")) || name.toLowerCase(),
      g = G.get(key) || { name, ids: [], uses: new Set(), url: p.url, buy: false };
    g.ids.push(p.id);
    g.buy = g.buy || p.kind === "buy";
    g.uses.add(prepFor2(p) + (p.early ? ` (for ${fmt(p.x.date)})` : ""));
    G.set(key, g);
  });
  const list = [...G.values()].map((g) => ({
      ...g,
      got: g.ids.every((id) => S.prep[id]),
      place: placeOf(g.name, g.buy),
    })),
    dn = list.filter((g) => g.got).length,
    row = (g) =>
      `<div class="shoprow ${g.got ? "done" : ""}"><button class="ckb" data-act="shoptick" data-ids="${esc(g.ids.join("~"))}" aria-pressed="${g.got}" aria-label="${g.got ? "Got it" : "Mark as got"}: ${esc(g.name)}">${icon("check")}</button><div><b>${esc(prepSplit(g.name)[0])}</b>${prepSplit(g.name)[1] ? `<p class="xs">${esc(prepSplit(g.name)[1])}</p>` : ""}<p class="xs muted">${esc([...g.uses].slice(0, 2).join(", "))}${g.uses.size > 2 ? ` and ${g.uses.size - 2} more` : ""}</p></div>${g.buy ? `<a class="btn soft xs" href="${esc(g.url || AZ(g.name.replace(/\s*\(.*\)$/, "")))}" target="_blank" rel="noopener">🛒 Shop</a>` : ""}</div>`;
  const places = PLACES.map(([k, label]) => [label, list.filter((g) => g.place === k)]).filter(([, L]) => L.length);
  const briefs = lessons.map((l) => {
    const key = l.u.k + "|" + l.n;
    return `<div class="prepbrief" data-k="${esc(l.u.k)}" data-n="${l.n}" data-t="${l.tot}">${PREPBRIEF[key] || `<p class="xs muted">Getting the brief for ${esc(chT(l.u))}…</p>`}</div>`;
  });
  setTimeout(prepFillBriefs, 0);
  return (
    (list.length
      ? `<section class="card r-you"><div class="sech"><h3>${dn} of ${list.length} gathered</h3><span class="xs muted">about ${prepMins(its)} min</span></div><div class="bar"><span style="width:${(dn / list.length) * 100}%"></span></div><p class="xs muted">Everything for ${when === "am" ? "today" : "tomorrow"} in one list, by where to find it. Tick as you collect.</p></section>` +
        places
          .map(
            ([label, L]) =>
              `<section class="card" style="gap:0"><div class="sech"><h3 class="fs5">${label}</h3><span class="pill">${L.length}</span></div>${L.map(row).join("")}</section>`,
          )
          .join("")
      : `<section class="card r-you"><p class="sm">Nothing to gather for ${when === "am" ? "today" : "tomorrow"}.</p></section>`) +
    (briefs.length
      ? `<section class="sec"><div class="sech"><h3>Know before you start</h3><span class="xs muted">${lessons.length} lesson${lessons.length > 1 ? "s" : ""}</span></div>${briefs.join("")}</section>`
      : "")
  );
}
const FXWT0 = { 0: "free", 1: "full", 2: "full", 3: "full", 4: "full", 5: "full", 6: "full" };
// a lesson day ("full") or a free day with no lessons
const fxWT = (wd) => ((S.weekType || FXWT0)[wd] === "free" ? "free" : "full");
function fxWeekRow() {
  const N = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    L = { full: "Lessons", free: "Free" };
  return `<div class="field"><label>Your week (tap a day to change it)</label><div class="row" style="gap:6px;flex-wrap:wrap">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button class="chip fxwt-${fxWT(d)}" data-fxwt="${d}">${N[d]} · ${L[fxWT(d)]}</button>`).join("")}</div><p class="xs muted">Free: no lessons that day.</p></div>`;
}
// on the website AI is paid for with credits; elsewhere it can be switched on by hand for testing
const fxAIRow = () =>
  window.DK_PLATFORM
    ? `<div class="field"><label>AI features (chat, checking a photo of a worksheet)</label><p class="sm">${fxAIOn() ? `<b>${window.DK_PLATFORM.plus().credits}</b> AI credits left. Each AI answer uses one.` : "No AI credits yet. Lessons, plans and worksheets work without them."}</p><button class="btn soft sm self-start" data-act="plus" data-r="chat">Top up AI credits</button></div>`
    : `<div class="field"><label>AI features (chat, checking a photo of a worksheet)</label><button class="chip" data-fxai="1">${fxAIOn() ? "🔓 Unlocked" : "🔒 Locked"}</button><p class="xs muted">For testing.</p></div>`;

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  gcsync(b, e, a, k) {
    gcSync(true);
  },
  gcoff(b, e, a, k) {
    S.cal = { on: false };
    sfx("flip");
    toast("Calendar unlinked");
    commit();
  },
  gccal(b, e, a, k) {
    const c = S.cal || {},
      id = b.dataset.id,
      set = new Set(c.cals || []);
    set.has(id) ? set.delete(id) : set.add(id);
    S.cal = { ...c, cals: [...set] };
    gcSync(true);
  },
  told(b, e, a, k) {
    sfx("flip");
    ui.ted = "";
    if (tab === "week" && seg("week") === "cal" && !sheet.open) {
      render();
      document
        .querySelector('#main [data-act="ted"]')
        ?.closest("section")
        ?.scrollIntoView({ behavior: "smooth", block: "start" });
      return;
    }
    openSheet({ mode: "told" });
    render();
  },
  texit(b, e, a, k) {
    goBack();
  },
  evcancel(b, e, a, k) {
    const dk = b.dataset.date + "|" + b.dataset.id;
    S.evoff = { ...(S.evoff || {}), [dk]: Date.now() };
    sfx("flip");
    toast("Cancelled · undo it under the day's date");
    if (ui.sheet?.mode === "evpre") goBack();
    commit();
  },
  evundo(b, e, a, k) {
    const o = { ...(S.evoff || {}) };
    delete o[b.dataset.date + "|" + b.dataset.id];
    S.evoff = o;
    sfx("tap");
    toast("Put back on the plan");
    commit();
  },
  evf(b, e, a, k) {
    const F = (ui.evf = ui.evf || {});
    ["covered", "hw", "note"].forEach((k) => {
      const el = document.getElementById("evf-" + k);
      if (el) F[k] = el.value;
    });
    F[b.dataset.k] = b.dataset.k === "went" ? b.dataset.v === "1" : b.dataset.v;
    sfx("tap");
    render();
  },
  evsave(b, e, a, k) {
    evSave(!!b.dataset.quick);
  },
  rem(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "rem" });
  },
  remday(b, e, a, k) {
    const R = REM(),
      d = +b.dataset.d,
      set = new Set(R.days || [1, 2, 3, 4, 5]);
    set.has(d) ? set.delete(d) : set.add(d);
    if (set.size) {
      R.days = [...set];
      sfx("tap");
      commit();
    }
  },
  remics(b, e, a, k) {
    saveIcs();
  },
  nudgeoff(b, e, a, k) {
    S.nudgeOff = { ...(S.nudgeOff || {}), [today]: Date.now() + 2 * 36e5 };
    sfx("flip");
    toast("Okay. We'll check again later.");
    commit();
  },
  todo(b, e, a, k) {
    navPush();
    const dl = document.getElementById("sheet");
    if (dl?.open) {
      ui.sheet = null;
      dl.close();
    }
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "finish" };
    sfx("flip");
    render();
    scrollTo(0, 0);
  },
  joke(b, e, a, k) {
    ui.jokes[b.dataset.j] = !ui.jokes[b.dataset.j];
    sfx(ui.jokes[b.dataset.j] ? "ok" : "flip");
    if (ui.jokes[b.dataset.j]) warmProgress("joke");
    sheet.open ? renderSheet() : render();
  },
});

/* A lesson: chapter page, steps, lesson packs, the lesson player */
const stepKey = (it) => (it.bonus ? "x" : "") + it.u.k + "|" + it.n;
/* step bodies used by the lesson player */
const taskLine = (u, id, text) => {
  if (WKID(id)) return workCtl(u, id, text);
  const d = taskDone(u.k, id);
  return `<button class="tline ${d ? "done" : ""}" data-act="task" data-k="${u.k}" data-id="${id}"><span class="ck">${icon("check")}</span><span>${esc(text)}</span></button>`;
};
function stepBody(u, name) {
  const c = u.c,
    x = c.x,
    k = KIND(name)[0],
    L = (a) => `<ul>${a.map((i) => `<li>${esc(i)}</li>`).join("")}</ul>`;
  if (k === "read")
    return `<p>Read <b>${esc(u.book)}, ${chNo(u)}</b> together. Let your child read parts aloud.</p><div class="ask"><span class="eyebrow">Stop and ask</span>${esc(x.deep[0].q)}</div>`;
  if (k === "learn")
    return `${L(x.learn)}<button class="btn soft sm" data-act="chapter" data-k="${u.k}" data-t="questions">Open the big questions</button>`;
  if (k === "ws")
    return `<p>${x.wsd.length} sections and ${x.wsd.reduce((a, s) => a + s[1].length, 0)} questions: drawing, tables, sorting, matching and thinking.</p><div class="row"><button class="btn accent sm" data-act="ws" data-k="${u.k}">Open the worksheet</button></div><div class="tasks-inline">${taskLine(u, "ws", "Worksheet finished")}</div>`;
  if (k === "exp")
    return `<p class="sm muted">Tick each one when it's done.</p><div class="tasks-inline">${c.exp.map((e, i) => taskLine(u, "exp" + i, e)).join("")}</div>`;
  if (k === "act")
    return `<p class="sm muted">Tick each one when it's done.</p><div class="tasks-inline">${c.act.map((e, i) => taskLine(u, "act" + i, e)).join("")}</div>`;
  if (k === "game")
    return `<p><b>${esc(c.game[0])}.</b> ${esc(c.game[1])}</p><div class="tasks-inline">${taskLine(u, "game", "We played it")}</div>`;
  if (k === "proj")
    return `<p><b>${esc(c.proj[0])}.</b> ${esc(c.proj[1])}</p><p class="sm muted">You end up with: ${esc(c.proj[2])}.</p><div class="row"><button class="btn soft sm" data-act="startexp" data-title="${esc(c.proj[0])}" data-topic="${esc(u.title)}">Track as an ongoing project</button></div><div class="tasks-inline">${taskLine(u, "proj", "Project finished")}</div>`;
  return "";
}
/* plan order comes from DATA.combined[subj][class]; a topic without its Combined lesson yet uses the board chapters for it */
const CBN = { ncert: "NCERT", cambridge: "Cambridge", nios: "NIOS" };
const amz = (b) => `https://www.amazon.in/s?k=${encodeURIComponent(b.title + " " + b.author)}`;
function combTabBasic(u, t) {
  const P = u.c.p;
  if (!P?.big) return "";
  if (t === "overview")
    return `<section class="card"><span class="eyebrow">Builds on</span><p class="sm">${esc(P.builds_on)}</p>
    <details class="mt6"><summary class="sm"><b>What each board teaches in this topic</b></summary><p class="xs muted">This covers what these boards teach in Class ${u.level}:</p>${(u.c.boards || []).map((x) => `<div class="sm"><b>${CBN[x.b] || x.b}</b> ${esc(x.ref)} · ${esc(x.title)}</div>`).join("")}</details></section>`;
  if (t === "think")
    return `<section class="card"><span class="eyebrow">Big questions</span>${P.big.map((q) => `<p class="sm">• ${esc(q)}</p>`).join("")}<p class="xs muted">No right answers. Ask "How could we find out?"</p></section>
    <section class="card"><span class="eyebrow">Is the usual story right?</span>${P.challenge.map((c) => `<details><summary class="sm"><b>${esc(c.q)}</b></summary><p class="sm">${esc(c.hint)}</p></details>`).join("")}</section>
    <section class="card"><span class="eyebrow">Other ways of seeing it</span>${P.perspectives.map((x) => `<p class="sm"><b>${esc(x.who)}.</b> ${esc(x.view)}</p>`).join("")}</section>`;
  if (t === "game") {
    const g = P.game,
      pr = P.project;
    return `<section class="card"><span class="eyebrow">Printable ${g.kind === "cards" ? "card" : "board"} game · ${esc(g.players)} players</span><h3 class="fs6">${esc(g.title)}</h3><ol class="sm">${g.rules.map((r) => `<li>${esc(r)}</li>`).join("")}</ol>${g.need?.length ? `<p class="xs muted">You need: ${esc(g.need.join(", "))}</p>` : ""}<div class="row"><button class="btn sm accent" data-act="cgprint" data-k="${u.k}">🖨️ Print the game</button><button class="link sm" data-act="cgview" data-k="${u.k}">Preview</button></div></section>
    <section class="card"><span class="eyebrow">Project${pr.days?.length ? ` · days ${pr.days.join(" and ")}` : ""}</span><h3 class="fs6">${esc(pr.title)}</h3><ol class="sm">${pr.steps.map((s) => `<li>${esc(s)}</li>`).join("")}</ol><p class="xs muted">You end up with: ${esc(pr.outcome)}</p></section>`;
  }
  if (t === "books")
    return `<section class="card" style="gap:0"><span class="eyebrow" style="margin-bottom:6px">Books on this topic</span>${P.books.map((b) => `<a class="res" href="${esc(amz(b))}" target="_blank" rel="noopener"><div style="min-width:0"><b>${esc(b.title)}</b><span class="xs muted"> · ${esc(b.author)}</span><p class="xs">${esc(b.for[0].toUpperCase() + b.for.slice(1))} · ages ${esc(b.age)}. ${esc(b.why)}</p></div><span class="xs">amazon.in ↗</span></a>`).join("")}<p class="xs muted mt6">Links open an amazon.in search for the book. Many are also in libraries.</p></section>`;
  return "";
}
function combTabWithBook(u, t) {
  let h = combTabBasic(u, t);
  const P = u.c.p;
  if (t === "overview" && P?.book) {
    const L = wsOf(u),
      i = L.findIndex((w) => w.id === P.book),
      w = L[i];
    if (w)
      h =
        `<section class="card ${subjClass(u.subj)}"><span class="eyebrow">This lesson uses a Mission book</span><h3 class="fs6">${esc(w.title)}</h3><p class="sm">${esc(w.blurb || "")}</p><p class="xs muted">The day-by-day steps tell you which station to do. Print it before Day 1.</p><div class="row"><button class="btn sm accent" data-act="wsprint" data-k="${u.k}" data-i="${i}">🖨️ Print the book</button><button class="link sm" data-act="wsview" data-k="${u.k}" data-i="${i}">Preview</button></div></section>` +
        h;
  }
  return h;
}
function combTab(u, t) {
  const P = u.c.p;
  if (!P?.big) return "";
  if (t === "story")
    return P.story
      ? `<section class="card">${storyHtml(P.story)}</section><details class="card"><summary class="sm"><b>For you: the idea hidden in this story</b></summary><p class="sm">${esc(P.story.epiphany)}</p></details>`
      : "";
  if (t === "think")
    return (
      `${P.ideas?.length ? `<section class="card"><span class="eyebrow">Big ideas</span>${P.ideas.map((x) => `<p class="sm"><b>${esc(x.idea)}</b> ${esc(x.more)}</p>`).join("")}</section>` : ""}${P.unknowns?.length ? `<section class="card"><span class="eyebrow">Nobody knows yet</span>${P.unknowns.map((q) => `<p class="sm">❓ ${esc(q)}</p>`).join("")}<p class="xs muted">Science isn't finished. Maybe your child will answer one of these.</p></section>` : ""}` +
      combTabWithBook(u, t)
    );
  return combTabWithBook(u, t);
}
/* the printable game is a worksheet page: rules, then the board or the cards to cut out */
function gameSheet(u) {
  const g = u.c.p.game;
  return {
    id: u.k + "|game",
    title: g.title,
    kind: "game",
    mins: 20,
    blocks: [
      { type: "rules", title: "How to play", items: g.rules, need: g.need || [] },
      g.kind === "cards"
        ? { type: "cards", title: "Cut out the cards", cards: g.cards }
        : { type: "board", title: "The board", squares: g.squares },
    ],
  };
}
function isNextUp(u) {
  return ((S.next || {})[u.subj] || [])[0] === u.k;
}
function nextMsg(s, k) {
  _sess = null;
  const sc = schedule(s, 60)[0],
    u = unitBy(k);
  if (sc && sc.u.k === k)
    return sc.date === today
      ? `Done. Today's ${SUBJ[s]} lesson is now ${chT(sc.u)}, ${pw(sc.u)} ${sc.n} of ${sc.tot}.`
      : `Done. ${chT(sc.u)} is your next ${SUBJ[s]} lesson, on ${fmt(sc.date)}.`;
  return `Done. ${chT(u)} is now first in the ${SUBJ[s]} queue.`;
}
const ACTN = {
  read: "reading",
  talk: "talking",
  think: "thinking",
  warmup: "warm-up",
  do: "activity",
  act: "activity",
  outdoor: "outdoor activity",
  exp: "experiment",
  ws: "worksheet",
  check: "quiz",
  review: "review",
  game: "game",
  watch: "video",
};
function srcOf(s) {
  const t = (s.title || "") + " · " + (s.do || ""),
    m = [...t.matchAll(/\b(?:pages?|pp?\.?)\s?(\d{1,3})(?:\s*(?:–|-|to|and)\s*(\d{1,3}))?/gi)],
    raw = [...new Set(m.map((x) => (x[2] ? x[1] + "–" + x[2] : x[1])))],
    rng = raw.filter((p) => p.includes("–")).map((p) => p.split("–").map(Number)),
    pages = raw.filter((p) => p.includes("–") || !rng.some(([a, b]) => +p >= a && +p <= b));
  return {
    book:
      (pages.length > 0 || /\bthe book['’]s\b|\bActivity \d+\.\d+|\bin the book\b|\bLearner['’]s Book\b/i.test(t)) &&
      !/\bwithout the book\b/i.test(t),
    pages,
  };
}
function srcLine(s) {
  const { book, pages } = srcOf(s),
    a = ACTN[s.kind] || "step",
    pg = pages.length ? ` · page${pages.length > 1 || pages[0].includes("–") ? "s" : ""} ${pages.join(", ")}` : "";
  return book
    ? `<div class="src book"><b>📖 Book step${pg}</b><span>Open the textbook now${pages.length ? " at " + (pages.length > 1 || pages[0].includes("–") ? "these pages" : "this page") : ""}.</span></div>`
    : `<div class="src dk"><b>✨ DeepKids step · ${a}</b><span>Book closed for this one. Everything is on this screen.</span></div>`;
}
function chT(u) {
  if (!u) return "";
  const pre =
    u.board === "waldorf"
      ? u.subj === "wart"
        ? ""
        : "Block " + u.n
      : u.board === "ncert"
        ? "Ch " + u.n
        : u.board === "cambridge"
          ? /^\d+$/.test(u.n)
            ? "Unit " + u.n
            : ""
          : u.board === "nios"
            ? "Lesson " + u.n
            : "";
  return (pre ? pre + " · " : "") + u.title;
}
let stepT = null;
const stepKeyNow = () => (ui.sheet?.mode === "player" ? ui.sheet.k + "|" + ui.sheet.n + "|" + ui.sheet.i : "");
function stepSecs() {
  const k = stepKeyNow();
  if (!k) return 0;
  if (!stepT || stepT.k !== k) stepT = { k, t0: Date.now() };
  return (Date.now() - stepT.t0) / 1000;
}
const SECS = [
    ["book", "The lesson"],
    ["ideas", "Big ideas"],
    ["lab", "Try it"],
    ["views", "Other views"],
    ["ws", "Worksheet"],
    ["quiz", "Quick quiz"],
  ],
  SECN = Object.fromEntries(SECS);
function stepSec(u, s) {
  const [g] = s.ref ? pkFind(u, s.ref) : [];
  if (g === "worksheets") return "ws";
  if (g === "voices") return "views";
  if (g === "experiments" || g === "activities") return "lab";
  if (s.kind === "check" || s.kind === "review") return "quiz";
  if (s.kind === "ws") return "ws";
  if (s.kind === "think") return "ideas";
  if (["exp", "act", "game", "outdoor"].includes(s.kind)) return "lab";
  if (s.kind === "do") return /page/i.test(s.do) ? "book" : "lab";
  return "book";
}
function secBar(st, i) {
  const ord = SECS.map((s) => s[0]),
    G = [];
  st.forEach((x, j) => {
    const s = x.sec || "book";
    let g = G.find((g) => g.s === s);
    if (!g) G.push((g = { s, first: j, n: 0, ok: 0 }));
    g.n++;
    if (x.ok) g.ok++;
  });
  G.sort((a, b) => ord.indexOf(a.s) - ord.indexOf(b.s));
  const cur = i >= st.length ? "fin" : st[i].sec || "book";
  return `<div class="secbar">${G.map((g, k) => `<button class="secchip ${g.s === cur ? "on" : ""} ${g.ok === g.n ? "ok" : ""}" data-act="pjump" data-i="${g.first}"><span class="n">${g.ok === g.n ? "✓" : k + 1}</span><span class="l">${SECN[g.s]}</span><small>${g.ok}/${g.n}</small></button>`).join("")}<button class="secchip ${cur === "fin" ? "on" : ""}" data-act="pjump" data-i="${st.length}"><span class="n">★</span><span class="l">Finish</span></button></div>`;
}
const hubSec = (id, title, count, body, open) =>
  body
    ? `<details class="card hub" ${open ? "open" : ""}><summary><b>${title}</b>${count != null ? `<span class="pill">${count}</span>` : ""}</summary><div class="hubb">${body}</div></details>`
    : "";
function chapterHub(u) {
  const P = u.c?.p,
    x = u.c?.x,
    c = u.c || {},
    res = resSort(resourcesFor(u)),
    shelf = shelfFor(u);
  let h = `<div class="sech mt6"><h3 class="fs5">Everything for this chapter</h3></div>` + printSheets(u);
  const ideas = [
    P ? `<p class="sm">${esc(P.summary)}</p>` : c.covers ? `<p class="sm">${esc(c.covers)}</p>` : "",
    P?.goals?.length
      ? `<span class="eyebrow">By the end your child can</span>${pkList(P.goals.map((g) => g.replace(/^By the end your child can\s*/i, "")))}`
      : "",
    x?.learn
      ? `<span class="eyebrow">Big ideas</span>${x.learn.map((l, i) => `<div class="idea"><span class="k">${i + 1}</span><p class="sm">${esc(l)}</p></div>`).join("")}`
      : "",
    P?.words?.length
      ? `<span class="eyebrow">Key words</span><div class="kv">${P.words.map(([w, m]) => `<span>${esc(w)}</span><b style="font-weight:400">${esc(m)}</b>`).join("")}</div>`
      : "",
  ].join("");
  h += hubSec("ideas", "Big ideas and key words", null, ideas, false);
  const pv = (x?.deep || [])
    .map(
      (d) =>
        `<div class="pk"><span class="eyebrow">Big question</span><b>${esc(d.q)}</b><p class="sm">${esc(d.why)}</p>${(d.views || []).map(([w, v]) => `<p class="sm"><b>${esc(w)}:</b> ${esc(v)}</p>`).join("")}${d.tryit ? `<p class="sm"><b>Try this:</b> ${esc(d.tryit)}</p>` : ""}</div>`,
    )
    .join("");
  h += hubSec("plus", "DeepKids view and big questions", x?.deep?.length || null, pv, false);
  if (P?.voices?.length)
    h += hubSec(
      "voices",
      "Other scientists and challenging views",
      P.voices.length,
      `<p class="xs muted">Some were laughed at and later proved right; some are still argued over; some turned out wrong.</p>${P.voices.map(pkVoice).join("")}`,
      false,
    );
  const ws = [
    ...(P?.worksheets || []).map((w) => pkWs(u, w)),
    x?.wsd
      ? `<div class="pk"><span class="eyebrow">Chapter worksheet</span><b>${x.wsd.length} sections</b><div class="row"><button class="btn accent sm" data-act="ws" data-k="${u.k}">Open the worksheet</button></div></div>`
      : "",
  ].join("");
  h += hubSec("ws", "Worksheets", (P?.worksheets?.length || 0) + (x?.wsd ? 1 : 0) || null, ws, false);
  const lab = [
    ...(P?.experiments || []).map((e) => pkExp(u, e)),
    ...(P?.activities || []).map((a) => pkAct(u, a)),
    ...(!P
      ? (c.exp || []).map(
          (e) => `<div class="pk"><span class="eyebrow">Experiment</span><p class="sm">${esc(e)}</p></div>`,
        )
      : []),
    ...(!P
      ? (c.act || []).map(
          (e) => `<div class="pk"><span class="eyebrow">Activity</span><p class="sm">${esc(e)}</p></div>`,
        )
      : []),
    c.game
      ? `<div class="pk"><span class="eyebrow">Game</span><b>${esc(c.game[0])}</b><p class="sm">${esc(c.game[1])}</p></div>`
      : "",
    c.proj
      ? `<div class="pk"><span class="eyebrow">Project</span><b>${esc(c.proj[0])}</b><p class="sm">${esc(c.proj[1])}</p></div>`
      : "",
  ].join("");
  h += hubSec("lab", "Experiments, activities and games", null, lab, false);
  const rs = [
    shelf.length ? `<div class="sm"><b>From your shelf:</b> ${shelf.map((i) => esc(i.name)).join(" · ")}</div>` : "",
    ...res
      .slice(0, ui.hubres ? 99 : 6)
      .map(
        (r) =>
          `<a class="res" href="${esc(r.url)}" target="_blank" rel="noopener"><span class="xs muted">${RTYPE[r.type]} · ages ${r.ages[0]}–${r.ages[1]} · ${esc(r.source)} ↗</span><b>${esc(r.title)}</b><span class="xs">${esc(r.desc)}</span></a>`,
      ),
    res.length > 6 && !ui.hubres
      ? `<button class="link xs self-start" data-act="hubres">Show all ${res.length}</button>`
      : "",
    ...(c.read || []).map((r) => `<div class="res"><span class="xs muted">Book</span><b>${esc(r)}</b></div>`),
  ].join("");
  h += hubSec(
    "res",
    "Resources, books and your shelf",
    res.length + shelf.length + (c.read?.length || 0) || null,
    rs,
    false,
  );
  if (P) h += hubSec("days", "All parts of this chapter", P.days.length + " parts", packTab(u, "days"), false);
  if (P?.check?.length)
    h += hubSec(
      "check",
      "End-of-chapter check",
      P.check.length,
      `<ol class="sm">${P.check.map((q) => `<li>${esc(q.q)}<details><summary class="xs muted">Answer</summary><p class="sm">${esc(q.a)}</p></details></li>`).join("")}</ol>`,
      false,
    );
  if (x?.guide) h += hubSec("guide", "Parent guide", null, `<p class="sm">${esc(x.guide)}</p>`, false);
  return h;
}
const PKIND = {
  warmup: ["learn", "Warm-up"],
  read: ["read", "Read"],
  talk: ["learn", "Talk"],
  do: ["act", "Do"],
  exp: ["exp", "Experiment"],
  act: ["act", "Activity"],
  ws: ["ws", "Worksheet"],
  game: ["game", "Game"],
  think: ["learn", "Think"],
  watch: ["read", "Watch"],
  outdoor: ["act", "Outdoors"],
  review: ["learn", "Review"],
  check: ["ws", "Check"],
};
const TIER = { core: "Core", stretch: "Stretch", challenge: "Challenge" };
const VST = {
  accepted: "Now accepted",
  debated: "Still debated",
  minority: "Minority view",
  rejected: "Evidence went against it",
};
const PLEAD = {
  morning: 0,
  "night before": 1,
  "day before": 1,
  "2 days before": 2,
  "3 days before": 3,
  "1 week before": 7,
  "week before": 7,
};
const pkDay = (u, n) => {
  const D = u.c.p.days;
  return D[Math.min(Math.max(n, 1), D.length) - 1];
};
const pkFind = (u, id) => {
  const P = u.c.p;
  for (const g of ["worksheets", "experiments", "activities", "voices"]) {
    const x = (P[g] || []).find((z) => z.id === id);
    if (x) return [g, x];
  }
  return [null, null];
};
/* the day's quick quiz: the chapter's check questions on its last day, else three of its words */
const quickQuiz = (P, d) => {
  const last = d.n === P.days.length,
    W = P.words || [];
  return last && P.check?.length
    ? P.check.slice(0, 5)
    : W.length
      ? [0, 1, 2]
          .map((i) => W[((d.n - 1) * 3 + i) % W.length])
          .filter((w, i, a) => a.indexOf(w) === i)
          .map(([w, m]) => ({ q: `What does “${w}” mean?`, a: m }))
      : [];
};
function packDay(u, n) {
  const P = u.c.p,
    d = pkDay(u, n),
    last = d.n === P.days.length,
    refs = new Set(d.steps.map((s) => s.ref).filter(Boolean));
  const out = d.steps.map((s, i) => {
    const [kind, label] = PKIND[s.kind] || ["act", "Step"];
    return {
      kind,
      label,
      title: s.title,
      mins: s.mins / 60,
      bk: srcOf(s),
      html:
        srcLine(s) +
        packStep(u, s) +
        (s.kind === "check" && P.check?.length ? quizList(u.k, d.n, P.check) : "") +
        (stepSec(u, s) === "lab" && !s.ref ? workCtl(u, "st" + d.n + "_" + i, s.title) : ""),
      name: `pk:${d.n}:${i}`,
      sec: stepSec(u, s),
    };
  });
  const W = P.words || [];
  if (!out.some((x) => x.sec === "ideas") && !(u.board === "waldorf" && (u.subj !== "wml" || d.n > 1))) {
    const k = W.length ? ((d.n - 1) * 3) % W.length : 0,
      ws = W.length ? [0, 1, 2].map((i) => W[(k + i) % W.length]).filter((w, i, a) => a.indexOf(w) === i) : [];
    out.push({
      kind: "learn",
      label: "Big ideas",
      title: d.n === 1 ? "What this chapter is about" : "Today's big idea and key words",
      mins: 5 / 60,
      sec: "ideas",
      name: "pkx:ideas",
      html:
        srcLine({ kind: "think" }) +
        (d.n === 1
          ? `${fmtPts(P.summary, 1)}${P.goals?.length ? `<p class="sm"><b>By the end, your child can:</b></p>${pkList(P.goals.map((g) => g.replace(/^By the end your child can\s*/i, "")))}` : ""}`
          : `<p><b>Today:</b> ${esc(d.goal)}</p>${ws.length ? `<p class="sm"><b>Key words to use today:</b></p><div class="kv">${ws.map(([w, m]) => `<span>${esc(w)}</span><b style="font-weight:400">${esc(m)}</b>`).join("")}</div><p class="sm muted">Ask your child to use each word in a sentence about today's lesson.</p>` : ""}`),
    });
  }
  (P.voices || [])
    .filter((v) => v.day === d.n && !refs.has(v.id))
    .forEach((v) =>
      out.push({
        kind: "learn",
        label: "Other views",
        title: "Other views: " + v.who.split(/[,(]/)[0].trim(),
        mins: 5 / 60,
        sec: "views",
        name: "pkx:v:" + v.id,
        html: srcLine({ kind: "read" }) + pkVoice(v),
      }),
    );
  (P.worksheets || [])
    .filter((w) => w.day === d.n && !refs.has(w.id))
    .forEach((w) =>
      out.push({
        kind: "ws",
        label: "Worksheet",
        title: "Worksheet: " + w.title,
        mins: 10 / 60,
        sec: "ws",
        name: "pkx:w:" + w.id,
        html: srcLine({ kind: "ws" }) + pkWs(u, w),
      }),
    );
  if (!out.some((x) => x.sec === "quiz") && u.board !== "waldorf") {
    const Q = quickQuiz(P, d);
    if (Q.length)
      out.push({
        kind: "ws",
        label: "Quick quiz",
        title: last ? "End-of-chapter quiz" : "Quick quiz",
        mins: 5 / 60,
        sec: "quiz",
        name: "pkx:quiz",
        html:
          srcLine({ kind: "check" }) +
          `<p class="sm">Ask aloud. Let your child answer first, then tap to check.</p>${quizList(u.k, d.n, Q)}`,
      });
  }
  const ord = SECS.map((s) => s[0]),
    srt = out
      .map((x, i) => ({ x, i }))
      .sort((a, b) => ord.indexOf(a.x.sec) - ord.indexOf(b.x.sec) || a.i - b.i)
      .map((o) => o.x),
    F = srt.map((x) => ({ title: x.title, bk: !!x.bk?.book, pages: x.bk?.pages || [] }));
  return srt.map((x, j) => ({ ...x, html: (j === 0 ? pkHead(d, F) : "") + x.html }));
}
function packStepByName(u, name) {
  if (!u.c?.p) return "";
  const [, dn, i] = name.split(":"),
    d = pkDay(u, +dn),
    s = d?.steps[+i];
  return s ? packStep(u, s) : "";
}
const pkHead = (d, F) => {
  const L = (F || []).map((x, i) => ({ ...x, i: i + 1 })),
    bk = L.filter((x) => x.bk),
    isBook = (n) => /text ?book|learner['’]s book|book pages?|^pages? \d/i.test(n),
    need = (d.need || []).filter((n) => !(bk.length && isBook(n)));
  let pages = [...new Set(bk.flatMap((x) => x.pages))];
  if (bk.length && !pages.length)
    pages = [...new Set((d.need || []).filter(isBook).flatMap((n) => srcOf({ title: n }).pages))];
  const sh = (t) => (t.length > 26 ? t.slice(0, 25).trim() + "…" : t);
  return `<div class="phead"><p class="sm"><b>Today:</b> ${esc(d.goal)}</p>${L.length ? `<div class="flow" aria-label="Today's steps">${L.map((x) => `<span class="fl ${x.bk ? "bk" : "dk"}"><i>${x.i}</i>${x.bk ? "📖" : "✨"} ${esc(sh(x.title))}</span>`).join("")}</div><p class="xs muted">✨ DeepKids step: book closed, follow the screen. 📖 Book step: open the textbook where it says.</p>` : ""}
   ${bk.length ? `<p class="sm"><b>📖 Textbook${pages.length ? ", page" + (pages.length > 1 || pages[0].includes("–") ? "s " : " ") + pages.join(", ") : ""}</b> · for step${bk.length > 1 ? "s" : ""} ${bk.map((x) => x.i).join(", ")}</p>` : `<p class="sm"><b>✨ No textbook today.</b> Every step is on screen.</p>`}${need.length ? `<p class="sm"><b>Get ready:</b> ${need.map(esc).join(", ")}</p>` : ""}</div>`;
};
const packStep = (u, s) => `${fmtPts(s.do)}${s.ref ? pkRef(u, s.ref) : ""}`;
function pkRef(u, id) {
  const [g, x] = pkFind(u, id);
  if (!x) return "";
  if (g === "worksheets") return pkWs(u, x);
  if (g === "experiments") return pkExp(u, x);
  if (g === "activities") return pkAct(u, x);
  return pkVoice(x);
}
const pkList = (a, tag = "ul") =>
  a?.length ? `<${tag} class="sm">${a.map((i) => `<li>${esc(i)}</li>`).join("")}</${tag}>` : "";
const pkWs = (u, w) =>
  `<div class="pk"><span class="eyebrow">${TIER[w.tier] || ""} worksheet</span><b>${esc(w.title)}</b><p class="xs muted">${w.sections.length} sections · ${w.sections.reduce((a, s) => a + s[1].length, 0)} questions</p><div class="row"><button class="btn accent sm" data-act="ws" data-k="${u.k}" data-w="${esc(w.id)}">${taskDone(u.k + "#" + w.id, "ws") ? "Open again (finished)" : itemState("ws", u, w.id) === "going" ? "Continue the worksheet" : "Open the worksheet"}</button></div>${stateCtl("ws", u, w.id)}</div>`;
const pkExp = (u, e) =>
  `<div class="pk" data-i="${esc(e.id)}"><span class="eyebrow">Experiment${e.time ? " · " + esc(e.time) : ""}</span><b>${esc(e.title)}</b><p class="sm"><i>${esc(e.question)}</i></p>${e.need?.length ? `<p class="sm"><b>You need:</b> ${e.need.map(esc).join(", ")}</p>` : ""}${pkList(e.steps, "ol")}<div class="ask"><span class="eyebrow">Guess first</span>${esc(e.predict)}</div><p class="sm"><b>Look for:</b> ${esc(e.observe)}</p><details><summary class="sm">Why it happens</summary>${fmtPts(e.why)}</details>${e.safety ? `<p class="sm err"><b>Safety:</b> ${esc(e.safety)}</p>` : ""}<div class="tasks-inline">${taskLine(u, e.id, "Experiment done")}</div></div>`;
// scroll the chapter's Experiments tab to one experiment, activity or project and light it up, so it is plain which one it is
function pkShow(id) {
  setTimeout(() => {
    const el = document.querySelector(`#sheetBody .pk[data-i="${CSS.escape(id)}"]`);
    if (!el) return;
    el.scrollIntoView({ block: "start" });
    el.classList.add("pkflash");
  }, 80);
}
const pkAct = (u, a) =>
  `<div class="pk" data-i="${esc(a.id)}"><span class="eyebrow">Activity${a.mins ? " · " + a.mins + " min" : ""}</span><b>${esc(a.title)}</b>${a.need?.length ? `<p class="sm"><b>You need:</b> ${a.need.map(esc).join(", ")}</p>` : ""}${pkList(a.steps, "ol")}${a.outcome ? `<p class="sm"><b>You end up with:</b> ${esc(a.outcome)}</p>` : ""}<div class="tasks-inline">${taskLine(u, a.id, "Activity done")}</div></div>`;
const pkVoice = (v) =>
  `<div class="pk voicecard"><span class="vst ${esc(v.status)}">${VST[v.status] || esc(v.status)}</span><b>${esc(v.who)}</b>${fmtPts(v.idea, 1)}<span class="eyebrow">Back then</span>${fmtPts(v.then, 1)}<span class="eyebrow">Today</span>${fmtPts(v.now, 1)}<div class="ask"><span class="eyebrow">Ask your child</span>${esc(v.ask)}</div></div>`;
function packPrep(u, n) {
  const P = u.c.p,
    d = pkDay(u, n),
    L = [];
  if (n === 1)
    L.push(["guide", 1, `Skim the ${P.days.length}-day plan for ${u.title} (3 min)`, "The chapter page → Day plan"]);
  (d.prep || []).forEach((q) =>
    L.push(["get", PLEAD[String(q.when).toLowerCase()] ?? 1, q.task, `Part ${d.n} of the chapter`]),
  );
  if (d.need?.length) L.push(["get", 1, "Gather: " + d.need.join(", "), "Around the house"]);
  return L.map((p, i) => ({ id: `p|${u.k}|${n}|${i}`, kind: p[0], lead: p[1], task: p[2], where: p[3] }));
}
function packOverview(u) {
  const P = u.c.p;
  return `<section class="card ${subjClass(u.subj)}"><p class="sm">${esc(P.summary)}</p>${P.goals?.length ? `<span class="eyebrow mt6">By the end your child can</span>${pkList(P.goals.map((g) => g.replace(/^By the end your child can\s*/i, "")))}` : ""}<p class="xs muted mt6">${esc(P.source)}</p></section>
   ${P.words?.length ? `<details class="card"><summary><b>Key words</b> <span class="xs muted">${P.words.length} words</span></summary><div class="kv">${P.words.map(([w, m]) => `<span>${esc(w)}</span><b style="font-weight:400">${esc(m)}</b>`).join("")}</div></details>` : ""}
   ${P.check?.length ? `<details class="card"><summary><b>End-of-chapter check</b> <span class="xs muted">${P.check.length} questions</span></summary><ol class="sm">${P.check.map((c) => `<li>${esc(c.q)}<details><summary class="xs muted">Answer</summary><p class="sm">${esc(c.a)}</p></details></li>`).join("")}</ol></details>` : ""}`;
}
function packTab(u, t) {
  const P = u.c.p;
  if (t === "days") {
    const cur = Math.min(done(u.k) + 1, P.days.length);
    return (
      `<p class="sm muted">This chapter has ${P.days.length} parts of about ${P.day_mins} minutes. Each lesson is one part; anything left unticked moves to the next day.</p>` +
      P.days
        .map(
          (
            d,
          ) => `<details class="card pkday" ${d.n === cur ? "open" : ""}><summary><b>Part ${d.n}</b> · ${esc(d.title)} <span class="xs muted">${d.steps.reduce((a, s) => a + s.mins, 0)} min${d.n < cur ? " · done" : d.n === cur ? " · next" : ""}</span></summary>
      <p class="sm">${esc(d.goal)}</p>${d.need?.length ? `<p class="sm muted">You need: ${d.need.map(esc).join(", ")}</p>` : ""}${(d.prep || []).map((q) => `<p class="sm muted">Prep (${esc(q.when)}): ${esc(q.task)}</p>`).join("")}
      ${d.steps
        .map((s) => {
          const [, lab] = PKIND[s.kind] || ["", "Step"],
            [, x] = s.ref ? pkFind(u, s.ref) : [];
          return `<div class="pkstep"><span class="chip">${lab} · ${s.mins} min</span> <b>${esc(s.title)}</b><p class="sm">${esc(s.do)}</p>${x ? `<p class="xs muted">Uses: ${esc(x.title || x.who)}</p>` : ""}</div>`;
        })
        .join("")}</details>`,
        )
        .join("")
    );
  }
  if (t === "ws")
    return (
      printSheets(u) +
      `<p class="sm muted">Three levels: core for everyone, stretch to apply it, challenge to think harder.</p>` +
      P.worksheets
        .map(
          (w) => `<section class="card">${pkWs(u, w)}<p class="xs muted">Planned for day ${w.day || "–"}</p></section>`,
        )
        .join("")
    );
  if (t === "lab")
    return `<span class="eyebrow">Experiments</span>${P.experiments.map((e) => pkExp(u, e)).join("")}<span class="eyebrow" style="margin-top:10px">Activities</span>${P.activities.map((a) => pkAct(u, a)).join("")}`;
  if (t === "voices")
    return `<p class="sm muted">Other scientists and challenging views. Some were laughed at and later proved right; some are still argued over; some turned out wrong. Read one together and ask what evidence would change your mind.</p>${P.voices.map(pkVoice).join("")}`;
  return "";
}
function planOptions(u) {
  const c = u.c,
    x = c?.x,
    g = u.gen;
  if (g?.plans)
    return {
      full: (g.plans.full || []).slice(0, 3).map((o, i) => genOpt(o, "f" + (i + 1))),
      busy: (g.plans.busy || []).slice(0, 3).map((o, i) => genOpt(o, "b" + (i + 1))),
    };
  const game = c?.game?.[0] || "The topic game",
    gameHow = c?.game?.[1] || "Play a quick game about the topic.",
    act = c?.act?.[0] || "A hands-on activity about the topic.",
    exp = c?.exp?.[0] || "A small experiment or observation.",
    bq = x?.deep?.[0]?.q || "What do you already know about this, and how do you know it?";
  const P = (kind, title, f, body) => ({ kind, label: KIND_LABELS[kind] || "Step", title, f, body });
  return {
    full: [
      {
        id: "f1",
        name: x ? "DeepKids plan" : "Chapter day",
        idea: x
          ? "Our full plan: read, think, worksheet, experiments, activities, game and project."
          : "Read the chapter together, talk about it, then try it with your hands.",
        real: true,
      },
      {
        id: "f2",
        name: "Story and play day",
        idea: "Start with a story, play the chapter game, end with something to make.",
        placeholder: true,
        parts: [
          P("read", "Story time", 0.3, "Tell or read the story of this topic in your own words."),
          P("game", game, 0.4, gameHow),
          P("act", "Make it real", 0.3, act),
        ],
      },
      {
        id: "f3",
        name: "Outdoor and make day",
        idea: "Take it outside: observe, collect, build.",
        placeholder: true,
        parts: [
          P("exp", "Go and look", 0.4, exp),
          P("proj", "Make something", 0.4, c?.proj?.[1] || "Build a small model or poster."),
          P("learn", "Talk it over", 0.2, bq),
        ],
      },
    ],
    busy: [
      {
        id: "b1",
        name: "30-minute core",
        idea: "The one idea that matters most, then a quick check.",
        placeholder: true,
        parts: [
          P("read", "The key idea", 0.5, x?.learn?.[0] || c?.covers || "Read the main part of the chapter."),
          P("learn", "One big question", 0.3, bq),
          P("game", "Quick check", 0.2, "Three quick questions, said aloud."),
        ],
      },
      {
        id: "b2",
        name: "Game-only day",
        idea: "Learn by playing. Nothing to write.",
        placeholder: true,
        parts: [
          P("game", game, 0.8, gameHow),
          P("learn", "What did we learn?", 0.2, "Each of you says one thing the game taught."),
        ],
      },
      {
        id: "b3",
        name: "Talk and walk",
        idea: "A walk and a conversation. No screens, no books.",
        placeholder: true,
        parts: [
          P("act", "Walk and spot", 0.6, "On a short walk, look for this topic around you."),
          P("learn", "The big question", 0.4, bq),
        ],
      },
    ],
  };
}
function genOpt(o, id) {
  const parts = (Array.isArray(o.steps) ? o.steps : []).slice(0, 6).map((s) => ({
    kind: KIND_LABELS[s.kind] ? s.kind : "act",
    label: KIND_LABELS[s.kind] || "Step",
    title: String(s.title || "").slice(0, 80),
    mins: Math.max(5, Math.min(90, +s.mins || 10)),
    body: String(s.how || "").slice(0, 600),
  }));
  return {
    id,
    name: String(o.name || "Plan").slice(0, 40),
    idea: String(o.idea || "").slice(0, 200),
    parts,
    gen: true,
  };
}
// the plan picked for a chapter: one of its full plans or its short (about 30 minutes) plans
const pickOf = (u) => {
  const O = planOptions(u),
    P = [...O.full, ...O.busy],
    id = ((S.planPick || {})[u.k] || {}).full;
  return P.find((o) => o.id === id) || P[0];
};
function bookSteps(u, n, tot) {
  const cap = hpdOf(u.subj),
    w = `${esc(u.book)}${chNo(u) ? ", " + chNo(u) : ""}`,
    res = u.c?.read?.[0];
  const L =
    n === 1
      ? [
          [
            "read",
            "Read",
            "Read the chapter",
            0.6,
            `Read the first part of <b>${w}</b> together. Ask what your child thinks it's about.`,
          ],
          ["act", "Try it", "Try it out", 0.4, esc(HINT[u.subj])],
        ]
      : n === tot
        ? [
            ["act", "Finish", "Finish the chapter", 0.5, `Do the last exercises in <b>${w}</b>.`],
            ["learn", "Review", "Teach it back", 0.5, "Your child explains the chapter to you."],
          ]
        : [
            ["read", "Continue", "Continue the chapter", 0.6, `Carry on in <b>${w}</b>.`],
            ["act", "Practice", "Practice", 0.4, esc(HINT[u.subj]) + (res ? ` More: ${esc(res)}.` : "")],
          ];
  return L.map(([kind, label, title, f, html]) => ({ kind, label, title, mins: cap * f, html, name: "" }));
}
function optionSteps(u, n, tot, date) {
  const o = pickOf(u);
  if (!o || o.real) return daySteps(u, n, tot);
  const total = o.id[0] === "b" ? Math.min(30, lessonMins(u.subj)) : lessonMins(u.subj);
  return o.parts.map((p) => ({
    kind: p.kind,
    label: p.label,
    title: p.title,
    mins: (p.mins || p.f * total) / 60,
    html: `<p>${esc(p.body)}</p>${o.placeholder ? `<p class="xs muted">Placeholder plan: “${esc(o.name)}”. The full version is being written.</p>` : ""}`,
    name: "opt:" + o.id,
  }));
}
function stepState(it) {
  const tk = new Set(S.steps[stepKey(it)] || []),
    u = it.u;
  const carried = ((S.carry || {})[u.k] || [])
    .filter((c) => c.forN === it.n)
    .map((c) => ({
      kind: c.kind,
      label: c.label,
      title: "From last time: " + c.title,
      mins: c.mins,
      html: c.name?.startsWith("pk:")
        ? packStepByName(u, c.name)
        : u.c?.x && c.name && !c.name.startsWith("opt:")
          ? stepBody(u, c.name)
          : `<p>${esc(c.title)}</p>`,
      name: c.name,
      carried: true,
    }));
  const base = u.c?.p
    ? daySteps(u, it.n, it.tot)
    : modeOf() === "books" && u.board !== "gen"
      ? bookSteps(u, it.n, it.tot)
      : optionSteps(u, it.n, it.tot, today);
  return [...carried, ...base].map((x, i) => ({ ...x, ok: tk.has(sid(x)) }));
}
function findItem(id) {
  return dayPlan(today).find((i) => i.id === id);
}
function playerView() {
  const P = ui.sheet,
    it = { u: unitBy(P.k), n: P.n, tot: P.tot, bonus: P.bonus };
  if (!it.u) return "";
  const st = stepState(it),
    pct = Math.min(100, (st.filter((x) => x.ok).length / st.length) * 100);
  setSheetTitle(`${chT(it.u)} · ${pw(it.u)} ${P.n} of ${P.tot}`);
  let h = `<div class="ptrack"><span style="width:${pct}%"></span>${sblob(P.s, "happy", "rider", `style="left:${Math.max(5, pct)}%"`)}</div>`;
  h += secBar(st, P.i);
  if (P.i >= st.length) {
    const okN = st.filter((x) => x.ok).length,
      all = okN === st.length;
    h += `<section class="stage finish">${sblob(P.s, all ? "happy" : "calm", "bob", 'width="120" height="120"')}<div class="stars">${[0, 1, 2].map((i) => `<svg width="44" height="44" viewBox="0 0 24 24" style="transform:rotate(${(i - 1) * 12}deg)"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5L2.5 9.3l6.6-.8z" fill="${i < Math.max(1, Math.round((okN / st.length) * 3)) ? "var(--sun)" : "var(--line)"}"/></svg>`).join("")}</div><h2>${all ? "Congrats!" : "Nearly there"}</h2><p class="muted">${esc(chT(it.u))} · ${all ? "every step done." : `${st.length - okN} step${st.length - okN > 1 ? "s" : ""} still open. They move to the next lesson day automatically.`}</p>${photoBtn(P.k, "Add a photo of today's work")}</section>`;
    return (
      h +
      `<details class="card hub"><summary><b>Want more? Everything for this chapter</b></summary><div class="hubb">${chapterHub(it.u)}</div></details><p class="sm muted center">Looked through everything? Then finish today\'s lesson.</p><div class="row" style="justify-content:center"><button class="btn green" data-act="finish">${icon("check")}Finish the lesson</button><button class="btn soft" data-act="pstep" data-d="-1">Back</button></div>`
    );
  }
  const x = st[P.i];
  h += `<section class="stage"><div class="kind"><span class="k">${icon(x.kind === "step" ? "spark" : x.kind)}</span><span>${SECN[x.sec || "book"]} · step ${P.i + 1} of ${st.length}</span><button class="readbtn" data-act="readnow" aria-label="Read this step aloud">🔊 Read aloud</button></div><h2>${esc(x.title)}</h2>
   <div class="spent"><span class="xs muted">Take your time. Time on this step<br><button class="link xs" data-act="autoread">${S.autoRead ? "✓ Reading each step aloud" : "Read each step aloud as we go"}</button></span><b class="num" id="spent">${mmss(stepSecs())}</b></div>
   <div class="body">${x.html}</div>
   <div class="row"><button class="btn soft" data-act="pstep" data-d="-1" ${P.i === 0 ? "disabled" : ""} aria-label="Previous step">${icon("back")}</button><button class="btn green wide" data-act="pdone">${x.ok ? "Next" : "Done! Next step"}${icon("next")}</button></div></section>`;
  return h;
}
function chapterPage() {
  const u = unitBy(ui.sheet.k);
  if (!u) return "";
  const c = u.c,
    x = c?.x,
    cs = statusOf(u.k),
    m = modeOf();
  setSheetTitle(u.title);
  const tabs = c?.p
    ? {
        overview: "Overview",
        days: "Parts",
        ws: "Worksheets",
        lab: "Experiments",
        voices: "Other voices",
        ...(c.p.big
          ? { ...(c.p.story ? { story: "Story" } : {}), think: "Think deeper", game: "Game & project", books: "Books" }
          : {}),
        ...(resourcesFor(u).length ? { res: "Resources" } : {}),
        ...(x ? { questions: "Big questions", play: "Play" } : {}),
        ...(c.read ? { read: "Read more" } : {}),
      }
    : m === "books"
      ? {
          overview: "Overview",
          ...(c ? { read: "Read more" } : {}),
          ...(resourcesFor(u).length ? { res: "Free resources" } : {}),
        }
      : x
        ? {
            overview: "Overview",
            plans: "Lesson plans",
            questions: "Big questions",
            tasks: "Tasks",
            worksheet: "Worksheet",
            play: "Play",
            read: "Read more",
          }
        : c
          ? {
              overview: "Overview",
              plans: "Lesson plans",
              ...(c.game && c.exp && c.act && c.proj ? { tasks: "Tasks" } : {}),
              read: "Read more",
              ...(resourcesFor(u).length ? { res: "Free resources" } : {}),
            }
          : {
              overview: "Overview",
              plans: "Lesson plans",
              ...(resourcesFor(u).length ? { res: "Free resources" } : {}),
            };
  const t = tabs[ui.ctab[u.k]] ? ui.ctab[u.k] : "overview",
    inPlan = everyUnit().some((z) => z.k === u.k) && plannedUnits(u.subj).some((z) => z.k === u.k),
    // a DeepKids-track topic is in the plan through its units, which are what Today schedules
    viaUnits =
      !inPlan &&
      u.board === "combined" &&
      (c?.units || []).some((x) => plannedUnits(u.subj).some((z) => z.k === "unit|" + x.id));
  let h = `<section class="chero ${subjClass(u.subj)}"><span class="eyebrow">${u.board === "gen" ? "DeepKids track · Level " + u.level : esc(u.book)}</span><h1>${esc(u.title)}</h1><span class="sticker ${cs} self-start">${STATUS[cs]}${cs === "learning" && done(u.k) ? ` · Part ${done(u.k)} of ${sessionsFor(u)}` : ""}</span><p>${c?.p ? `${c.p.days.length} parts · about ${c.p.day_mins} minutes each` : `${fmtHours(hoursFor(u))} hours in all · ${sessionsFor(u)} lesson days at ${fmtHours(hpdOf(u.subj))} h a day`}</p>${sblob(u.subj, "happy", "mascot sway")}</section>
   ${u.board === "gen" && !u.gen.reviewed ? `<p class="note">Written by Claude when a parent searched for it. Not yet reviewed by DeepKids.</p>` : ""}
   <div class="row">${inPlan ? `<span class="pill completed" style="align-self:center">✓ ${isNextUp(u) ? "Next up" : "In the plan · no. " + qPos(u)} in ${SUBJ[u.subj]}</span>${isNextUp(u) ? "" : `<button class="btn sm" data-act="qnext" data-s="${u.subj}" data-k="${u.k}">Do this next</button>`}<button class="btn line sm" data-act="gotab" data-tab="week" data-seg="next" data-qs="${u.subj}">See the queue</button>` : viaUnits ? `<span class="pill completed" style="align-self:center">✓ In your plan, through its units</span><button class="btn line sm" data-act="gotab" data-tab="week" data-seg="next" data-qs="${u.subj}">See the queue</button>` : u.board === "unit" && !dkUnitOpen(u.c?.unit) ? `<span class="xs muted">🔒 On the DeepKids track</span>` : qPick("les", u.subj, "les:" + u.k, icon("plus") + "Add to the plan")}</div>
   
   ${
     Object.keys(tabs).length > 1
       ? `<div class="seg" role="tablist">${Object.entries(tabs)
           .map(
             ([k, v]) =>
               `<button aria-pressed="${t === k}" data-act="ctab" data-k="${u.k}" data-t="${k}">${v}</button>`,
           )
           .join("")}</div>`
       : ""
   }`;
  if (t === "overview") {
    if (c?.p) h += packOverview(u);
    {
      const sh = shelfFor(u);
      if (sh.length)
        h += `<section class="card"><span class="eyebrow">From your shelf</span>${sh.map((i) => `<div class="sm"><b>${esc(i.name)}</b>${i.note ? ` · <span class="muted">${esc(i.note)}</span>` : ""}</div>`).join("")}</section>`;
    }
    h += topicOverview(u, !!c?.p);
    if (x && m !== "books")
      h += `<section class="card ${subjClass(u.subj)}"><span class="eyebrow">What to learn</span>${x.learn.map((l, i) => `<div class="idea"><span class="k">${i + 1}</span><p>${esc(l)}</p></div>`).join("")}</section>`;
    if (m === "books" && c?.x?.cur)
      h += `<section class="card" style="gap:0"><span class="eyebrow" style="margin-bottom:6px">Curated resources</span>${c.x.cur.map(([w, src, url, how]) => `<a class="res" href="${esc(url)}" target="_blank" rel="noopener"><span class="xs muted">${esc(src)} ↗</span><b>${esc(w)}</b></a>`).join("")}</section>`;
    h += `<button class="btn line sm self-start" data-act="logk" data-k="${u.k}">Log a session today</button>${rank[cs] < 2 ? `<button class="link xs self-start" data-act="status" data-k="${u.k}" data-s="completed">Already knows this? Mark it done</button>` : ""}`;
  }
  if (t === "plans") h += plansTab(u);
  if (c?.p) h += packTab(u, t) + combTab(u, t);
  if (t === "res") h += resTab(u);
  if (t === "questions") {
    const qi = Math.min(ui.qi[u.k] || 0, x.deep.length - 1),
      d = x.deep[qi],
      key = "think" + qi;
    h += `<section class="qcard"><span class="eyebrow">Big question ${qi + 1} of ${x.deep.length}</span><h2>${esc(d.q)}</h2><p>${esc(d.why)}</p></section>
     <p class="sm muted">Ask your child first and really listen. Then read the voices together. Which is strongest? Which would you argue against?</p>
     <div class="col">${d.views.map(([w, v], j) => `<div class="voice" style="--c:${PAL[(j * 2 + 1) % PAL.length]}">${blob(PAL[(j * 2 + 1) % PAL.length], 30 + j + qi * 3, ["happy", "calm", "wow"][j % 3])}<div class="say"><b>${esc(w)}</b>${esc(v)}</div></div>`).join("")}</div>
     <section class="mission"><b>Try this</b><span>${esc(d.tryit)}</span></section>
     <div class="field"><label for="th-${u.k}-${qi}">What does ${esc(S.child || "your child")} think?</label><textarea class="inp" id="th-${u.k}-${qi}" data-ans="${u.k}|${key}" placeholder="Write their words, not yours">${esc(answerOf(u.k, key) || "")}</textarea></div>
     <div class="pager"><button class="btn line sm" data-act="qi" data-k="${u.k}" data-d="-1" ${qi === 0 ? "disabled" : ""}>${icon("back")}Previous</button><span class="xs muted">${qi + 1} / ${x.deep.length}</span><button class="btn sm" data-act="qi" data-k="${u.k}" data-d="1" ${qi === x.deep.length - 1 ? "disabled" : ""}>Next${icon("next")}</button></div>`;
  }
  if (t === "tasks") {
    const ts = x
      ? chapterTasks(u)
      : [
          ["game", "", c.game[0], c.game[1]],
          ...c.exp.map((e, i) => ["exp" + i, "", "Experiment " + (i + 1), e]),
          ...c.act.map((e, i) => ["act" + i, "", "Activity " + (i + 1), e]),
          ["proj", "", c.proj[0], c.proj[1]],
        ];
    const dn = ts.filter((a) => taskDone(u.k, a[0])).length,
      H = x?.hours || [];
    const hh = (id) => {
      const re = { ws: /^Worksheet/, exp0: /^Experiment/, act0: /^Activit/, game: /^Game/, proj: /^Project/ }[id];
      const r = re && H.find((a) => re.test(a[0]));
      return r ? `<span class="chip">${mins(r[1])}${r[2] > 1 ? ` over ${r[2]} days` : ""}</span>` : "";
    };
    h += `<section class="card ${subjClass(u.subj)}"><div class="sech"><h3>${dn} of ${ts.length} done</h3></div><div class="bar"><span style="width:${(dn / ts.length) * 100}%;background:var(--c)"></span></div></section><section class="card" style="gap:0">${ts
      .map(([id, , ttl, desc]) => {
        const d = taskDone(u.k, id),
          kind = id.replace(/\d+$/, "");
        return `<div class="taskrow ${d ? "done" : ""}"><button class="ckb" data-act="task" data-k="${u.k}" data-id="${id}" aria-label="${d ? "Mark not done" : "Mark done"}: ${esc(ttl)}">${icon("check")}</button><div><div class="row" style="gap:8px">${icon(kind)}<b>${esc(ttl)}</b></div><p class="sm" style="margin-top:4px">${esc(desc)}</p><div class="meta">${hh(id)}${kind === "ws" ? `<button class="btn xs" data-act="ws" data-k="${u.k}">Open worksheet</button>` : ""}${kind === "proj" ? `<button class="btn xs soft" data-act="startexp" data-title="${esc(ttl)}" data-topic="${esc(u.title)}">Track it daily</button>` : ""}${photoBtn(u.k, "Photo")}</div></div></div>`;
      })
      .join("")}</section>`;
  }
  if (t === "worksheet") {
    const q = x.wsd.reduce((a, s) => a + s[1].length, 0);
    h += `<section class="card"><span class="eyebrow">Worksheet</span><h3 class="fs6">${x.wsd.length} sections, ${q} questions</h3><div class="col" style="gap:6px">${x.wsd.map(([t2, its]) => `<div class="row" style="justify-content:space-between"><span>${esc(t2)}</span><span class="xs muted">${its.length} questions</span></div>`).join("")}</div><button class="btn" data-act="ws" data-k="${u.k}">${taskDone(u.k, "ws") ? "Open again (finished)" : "Start the worksheet"}</button></section>`;
  }
  if (t === "play")
    h += `<section class="qcard" style="background:var(--gum)"><span class="eyebrow">Chapter game</span><h2>${esc(c.game[0])}</h2><p>${esc(c.game[1])}</p></section><section class="card" style="gap:0"><span class="eyebrow" style="margin-bottom:6px">Curated from around the world</span>${x.cur.map(([w, src, url, how]) => `<a class="res" href="${esc(url)}" target="_blank" rel="noopener"><span class="xs muted">${esc(src)} ↗</span><b>${esc(w)}</b><span class="sm muted">${esc(how)}</span></a>`).join("")}</section>`;
  if (t === "read")
    h += `<section class="card" style="gap:0">${[`${u.book}${chNo(u) ? ", " + chNo(u) : ""}`, ...(c.links || []), ...(c.read || [])].map((r) => `<div class="res"><b>${esc(r)}</b></div>`).join("")}</section>`;
  return h;
}
// A topic page has two parts, said plainly: the topic's own lesson (short parts that cover the whole topic) first, then
// the units that go deeper into single ideas
function chapterView() {
  const u = unitBy(ui.sheet.k);
  if (u?.live) return liveView(u.live);
  const U = u?.c?.units || [],
    M = u?.c?.more || [],
    V = u?.c?.vids || [],
    more = (V.length ? chapterVideos(V) : "") + (M.length ? moreFromOtherSites(M) : "");
  const unwritten =
    u && u.board !== "combined" && !U.length && !u.c?.p && ["eng", "hin", "math"].includes(u.subj)
      ? `<section class="card fxnew"><span class="eyebrow">Guide being written</span><p class="sm">We're still writing the guide for this chapter. For now: read it together, talk about it, and let ${esc(S.child || "your child")} retell it in their own words.</p></section>`
      : "";
  if (!U.length) return unwritten + chapterPage() + more;
  // a topic whose units are all written shows only the units: its older topic lesson is not shown (build marks c.full)
  if (u.board === "combined" && u.c.full) {
    setSheetTitle(u.title);
    return `<section class="card fxnew"><span class="eyebrow">Lessons in this topic</span><p class="sm">Do them in order, or pick the one you are curious about.</p>${fxUnitBtns(U)}</section>${more}`;
  }
  const n = u.c?.p?.days?.length,
    own = u.board === "combined";
  return (
    `<section class="card fxnew"><span class="eyebrow">How this topic works</span><p class="sm"><b>1. The topic lesson</b>${n ? ` (${n} short parts)` : ""}: ${own ? "our own lesson that covers the whole topic" : "follows the book's chapter"}. Start here.</p><p class="sm"><b>2. Units</b> (${U.length}): each one goes deep into a single idea from this topic. Do them after the lesson, or whenever you want more.</p></section>` +
    chapterPage() +
    `<section class="card fxnew"><span class="eyebrow">Units: go deeper</span>${fxUnitBtns(U)}</section>` +
    more
  );
}
// free sheets made by others for this chapter, as links to their own sites (content/curriculum/free_worksheets.json)
// videos made for this chapter's book and class, opening on YouTube
const chapterVideos = (V) =>
  `<section class="card"><span class="eyebrow">Watch together</span><p class="xs muted">Videos made for this chapter. They open on YouTube.</p>${V.map((v) => `<a class="res" href="https://www.youtube.com/watch?v=${esc(v.id)}" target="_blank" rel="noopener"><b>${esc(v.title)}</b><br><span class="xs muted">${esc(v.channel)} · ${v.mins} min${v.why ? " · " + esc(v.why) : ""}</span></a>`).join("")}</section>`;
const moreFromOtherSites = (M) =>
  `<section class="card"><span class="eyebrow">More from other sites</span><p class="xs muted">Free sheets made by others for this chapter. They open on their own site.</p>${M.map((w) => `<a class="res" href="${esc(w.url)}" target="_blank" rel="noopener"><b>${esc(w.title)}</b><br><span class="xs muted">${esc(w.publisher)}${w.age ? " · " + esc(w.age) : ""}${w.what ? " · " + esc(w.what) : ""}</span></a>`).join("")}</section>`;

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  pstep(b, e, a, k) {
    ui.sheet.i = Math.max(0, ui.sheet.i + +b.dataset.d);
    sfx("tap");
    renderSheet(true);
    autoRead();
  },
  readnow(b, e, a, k) {
    readNow();
  },
  autoread(b, e, a, k) {
    S.autoRead = !S.autoRead;
    save();
    toast(S.autoRead ? "Each step will be read aloud as you go." : "Steps won't be read automatically.");
    renderSheet();
  },
  pdone(b, e, a, k) {
    const P = ui.sheet,
      it = { u: unitBy(P.k), n: P.n, tot: P.tot, bonus: P.bonus },
      x = stepState(it)[P.i],
      key = stepKey(it),
      set = new Set(S.steps[key] || []);
    if (x) {
      const sec = Math.round(stepSecs());
      if (sec >= 3) {
        S.pace = (S.pace || [])
          .concat([
            {
              k: P.k,
              sec: x.sec || "book",
              kind: x.kind,
              est: Math.round(x.mins * 60),
              took: Math.round((sec / 60) * 10) / 10,
              date: today,
            },
          ])
          .slice(-3000);
        addMins(unitByK(String(P.k || "").replace(/^x/, ""))?.subj, sec);
      }
      stepT = null;
    }
    if (x && !x.ok) {
      set.add(sid(x));
      S.steps[key] = [...set];
      sfx("tick");
    } else sfx("tap");
    P.i++;
    S.updatedAt = Date.now();
    save();
    renderSheet(true);
    autoRead();
  },
  finish(b, e, a, k) {
    const P = ui.sheet,
      u = unitBy(P.k);
    if (!u) return;
    const it = { u, n: P.n, tot: P.tot, bonus: P.bonus },
      open = stepState(it).filter((x) => !x.ok);
    S.carry = S.carry || {};
    S.carry[u.k] =
      open.length && P.n < P.tot
        ? open.map((x) => ({
            kind: x.kind,
            label: x.label,
            title: x.title.replace(/^From last time: /, ""),
            mins: x.mins,
            name: x.name,
            forN: P.n + 1,
          }))
        : [];
    logSession(u, P.bonus ? "more" : "plan");
    ui.more[P.s] = false;
    sheet.close();
    sfx("win");
    confetti();
    toast(
      open.length && P.n < P.tot
        ? `Done. ${open.length} open step${open.length > 1 ? "s" : ""} moved to next time`
        : P.bonus
          ? "Extra lesson done"
          : "Lesson done. Well done!",
    );
    commit();
    scrollTo({ top: 0, behavior: "smooth" });
  },
  qnext(b, e, a, k) {
    const s = b.dataset.s;
    S.next = { ...(S.next || {}), [s]: [k, ...((S.next || {})[s] || []).filter((x) => x !== k)] };
    S.later = { ...(S.later || {}), [s]: ((S.later || {})[s] || []).filter((x) => x !== k) };
    sfx("ok");
    commit();
    toast(nextMsg(s, k), 5000);
    if (sheet.open) renderSheet();
  },
  ctab(b, e, a, k) {
    navPush();
    ui.ctab[k] = b.dataset.t;
    sfx("tap");
    renderSheet(true);
  },
  qi(b, e, a, k) {
    ui.qi[k] = Math.max(0, (ui.qi[k] || 0) + +b.dataset.d);
    sfx("flip");
    renderSheet(true);
  },
  ws(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "ws", k, w: b.dataset.w });
  },
  task(b, e, a, k) {
    const id = b.dataset.id;
    S.tasks[k] = S.tasks[k] || {};
    if (S.tasks[k][id]) {
      delete S.tasks[k][id];
      sfx("flip");
    } else {
      S.tasks[k][id] = today;
      sfx("ok");
    }
    commit();
  },
  startexp(b, e, a, k) {
    addExp(b.dataset.title, b.dataset.topic, b.dataset.look);
    sfx("ok");
    toast("Started. Tick it once a day under Daily check-ins.");
    commit();
  },
  status(b, e, a, k) {
    const p = S.progress[k] || { sessions: 0 };
    p.status = b.dataset.s;
    p.updated = today;
    S.progress[k] = p;
    sfx(b.dataset.s === "mastered" ? "win" : "tick");
    toast(`Marked: ${b.textContent.trim()}`);
    commit();
  },
  logk(b, e, a, k) {
    const u = unitBy(k);
    if (u) {
      logSession(u, "free");
      sfx("ok");
      toast("Logged for today");
      commit();
    }
  },
  hubres(b, e, a, k) {
    ui.hubres = true;
    renderSheet();
  },
  pjump(b, e, a, k) {
    ui.sheet.i = Math.max(0, +b.dataset.i);
    sfx("tap");
    renderSheet(true);
    autoRead();
  },
  wsview(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "wsv", k, i: +b.dataset.i });
  },
  cgprint(b, e, a, k) {
    const u = unitByK(k);
    if (u?.c?.p?.game) {
      sfx("ok");
      printDoc(wsPage(gameSheet(u), u));
    }
  },
  cgview(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "wsv", k, game: 1 });
  },
});

/* Worksheets and Mission books: on screen, printed, and checking answers */
/* kolam: one dot per thing in the day; a loop is drawn round each one done */
const FDIR = { up: "↑", down: "↓", left: "←", right: "→" };
function forceSvg(obj, fs) {
  const L = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] },
    c = [150, 95];
  return `<svg viewBox="-20 -24 340 240" class="fdiag" role="img" aria-label="Force diagram of ${esc(obj)}"><rect x="115" y="70" width="70" height="50" rx="10" fill="var(--sunk)" stroke="var(--ink)" stroke-width="2.5"/><text x="150" y="100" text-anchor="middle" font-size="11" fill="var(--ink)">${esc(obj.length > 16 ? obj.slice(0, 15) + "…" : obj)}</text>
   ${fs
     .map((f, i) => {
       const [dx, dy] = L[f.dir] || [0, 0],
         n = fs.slice(0, i).filter((g) => g.dir === f.dir).length,
         o = (n % 2 ? 1 : -1) * Math.ceil(n / 2) * 16,
         sx = c[0] + dx * (dy ? 0 : 35) + (dy ? o : 0),
         sy = c[1] + dy * (dx ? 0 : 25) + (dx ? o : 0),
         ex = sx + dx * 70,
         ey = sy + dy * 55;
       return `<line x1="${sx}" y1="${sy}" x2="${ex}" y2="${ey}" stroke="var(--tang,#e0533d)" stroke-width="4" marker-end="url(#fa)"/><text x="${ex + dx * 6}" y="${ey + dy * 12 + (dx ? 4 : 0)}" text-anchor="${dx > 0 ? "start" : dx < 0 ? "end" : "middle"}" font-size="11" fill="var(--ink)">${esc(f.name)}</text>`;
     })
     .join("")}
   <defs><marker id="fa" markerWidth="8" markerHeight="8" refX="5" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="var(--tang,#e0533d)"/></marker></defs></svg>`;
}
function forcesCheck(it, fs) {
  const key = (f) => f.name + "|" + f.dir,
    want = new Set(it.a.map(key));
  const right = fs.filter((f) => want.has(key(f))),
    wrongDir = fs.filter((f) => !want.has(key(f)) && it.a.some((a) => a.name === f.name)),
    extra = fs.filter((f) => !it.a.some((a) => a.name === f.name)),
    missing = it.a.filter((a) => !fs.some((f) => f.name === a.name));
  return { ok: right.length === it.a.length && fs.length === it.a.length, right, wrongDir, extra, missing };
}
/* answer key text for the AI checker */
function keyText(it) {
  return it.t === "mcq"
    ? it.opts[it.a]
    : it.t === "fill"
      ? it.a.join(" / ")
      : it.t === "match"
        ? it.pairs.map((p) => p.join(" → ")).join("; ")
        : it.t === "forces"
          ? it.a.map((f) => f.name + " " + f.dir).join(", ")
          : it.t === "sort"
            ? "sorted into: " + it.cats.join(", ")
            : "open answer: judge the reasoning";
}
/* line art (prints well in black and white, and can be coloured in). pts = numbered label points, in order */
const SVG_STROKE = 'stroke="#2B2340" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"';
const ART = {
  plant: {
    w: 300,
    h: 320,
    svg: `<path d="M30 220 H270" ${SVG_STROKE}/><path d="M50 228h6M90 232h4M200 230h6M240 226h4M120 236h5" ${SVG_STROKE} stroke-width="2"/>
  <path d="M150 220 C148 180 152 130 150 96" ${SVG_STROKE}/>
  <g transform="translate(150 70)">${[0, 72, 144, 216, 288].map((a) => `<ellipse rx="13" ry="25" transform="rotate(${a}) translate(0 -24)" fill="#fff" ${SVG_STROKE.replace('fill="none"', "")}/>`).join("")}<circle r="11" fill="#fff" ${SVG_STROKE.replace('fill="none"', "")}/></g>
  <path d="M150 150 C130 118 100 116 78 128 C100 146 130 154 150 150 Z M150 150 L84 129" ${SVG_STROKE}/><path d="M150 182 C172 152 204 150 224 160 C204 180 172 186 150 182 Z M150 182 L218 160" ${SVG_STROKE}/>
  <path d="M150 220 C150 250 148 275 150 305 M150 238 C135 250 120 262 108 280 M150 244 C165 255 180 266 193 283 M150 266 C140 276 132 286 128 302 M150 268 C160 280 168 292 173 306" ${SVG_STROKE}/>`,
    pts: [
      [150, 30],
      [92, 108],
      [166, 206],
      [150, 300],
    ],
  },
  bean: {
    w: 300,
    h: 220,
    svg: `<path d="M40 110 C40 40 150 20 220 40 C290 60 290 170 220 185 C150 200 40 180 40 110 Z" ${SVG_STROKE}/><path d="M56 110 C56 56 150 40 214 56 C272 74 272 158 214 170 C150 184 56 166 56 110 Z" ${SVG_STROKE} stroke-dasharray="6 5"/>
  <path d="M150 50 C140 90 140 130 150 176" ${SVG_STROKE}/><path d="M232 104 C214 100 200 104 190 114 C200 122 214 124 232 118" ${SVG_STROKE}/><path d="M196 110 C186 92 176 86 166 88 M196 112 C190 96 186 86 182 74" ${SVG_STROKE}/><path d="M232 110 C246 112 254 120 258 132" ${SVG_STROKE}/>`,
    pts: [
      [40, 110],
      [100, 110],
      [172, 84],
      [258, 138],
    ],
  },
  leaves: {
    w: 320,
    h: 240,
    svg: `<path d="M80 30 C30 60 20 150 80 200 C140 150 130 60 80 30 Z" ${SVG_STROKE}/><path d="M80 200 V230 M80 40 V200" ${SVG_STROKE}/>${[60, 90, 120, 150, 175].map((y, i) => `<path d="M80 ${y} C66 ${y - 8} 54 ${y - 10} 44 ${y - 6} M80 ${y} C94 ${y - 8} 106 ${y - 10} 116 ${y - 6}" ${SVG_STROKE} stroke-width="1.8"/>`).join("")}<path d="M56 80 l6 10 M104 80 l-6 10 M52 120 l8 8 M108 120 l-8 8" ${SVG_STROKE} stroke-width="1.2"/>
  <path d="M230 20 C214 80 214 160 230 228 C246 160 246 80 230 20 Z" ${SVG_STROKE}/>${[-10, -5, 0, 5, 10].map((d) => `<path d="M${230 + d} ${30 + Math.abs(d)} C${228 + d * 1.3} 90 ${228 + d * 1.3} 160 ${230 + d} ${218 - Math.abs(d)}" ${SVG_STROKE} stroke-width="1.4"/>`).join("")}
  <text x="80" y="18" text-anchor="middle" font-size="16" font-weight="700">A</text><text x="230" y="14" text-anchor="middle" font-size="16" font-weight="700">B</text>`,
    pts: [],
  },
  roots: {
    w: 320,
    h: 240,
    svg: `<path d="M10 40 H310" ${SVG_STROKE}/><path d="M80 20 V40 M70 22 C76 30 80 36 80 40 M90 22 C84 30 80 36 80 40" ${SVG_STROKE}/><path d="M80 40 C86 100 84 160 80 225" ${SVG_STROKE} stroke-width="4"/><path d="M82 80 C70 86 60 96 52 108 M82 100 C96 106 106 116 112 130 M82 130 C70 138 62 150 58 164 M81 160 C92 168 98 180 100 194" ${SVG_STROKE} stroke-width="1.8"/>
  <path d="M240 20 V40 M228 22 C236 30 240 36 240 40 M252 22 C244 30 240 36 240 40" ${SVG_STROKE}/>${[-40, -28, -16, -6, 4, 14, 26, 38].map((d, i) => `<path d="M240 40 C${240 + d * 0.4} 90 ${240 + d} 150 ${240 + d * 1.1} ${180 + (i % 3) * 14}" ${SVG_STROKE} stroke-width="1.8"/>`).join("")}
  <text x="80" y="16" text-anchor="middle" font-size="16" font-weight="700">A</text><text x="240" y="16" text-anchor="middle" font-size="16" font-weight="700">B</text>`,
    pts: [],
  },
  glass: {
    w: 220,
    h: 300,
    svg: `<path d="M50 150 L65 290 H155 L170 150" ${SVG_STROKE}/><path d="M52 170 C80 178 140 162 168 170" ${SVG_STROKE} stroke-dasharray="5 4"/><path d="M110 280 C108 200 112 120 110 70" ${SVG_STROKE}/><g transform="translate(110 50)">${[0, 60, 120, 180, 240, 300].map((a) => `<ellipse rx="10" ry="22" transform="rotate(${a}) translate(0 -20)" fill="#fff" ${SVG_STROKE.replace('fill="none"', "")}/>`).join("")}<circle r="9" fill="#fff" ${SVG_STROKE.replace('fill="none"', "")}/></g><path d="M124 250 V130 M118 140 l6 -10 6 10" ${SVG_STROKE} stroke-width="2"/><text x="20" y="230" font-size="13">coloured</text><text x="20" y="246" font-size="13">water</text>`,
    pts: [],
  },
  tulsi: {
    w: 300,
    h: 260,
    svg: `<path d="M90 160 H210 L196 248 H104 Z M84 150 H216 V164 H84 Z" ${SVG_STROKE}/><path d="M110 200 c8 -10 16 0 24 -8 M160 210 c10 -8 18 2 26 -6" ${SVG_STROKE} stroke-width="1.8"/><path d="M150 150 C150 120 150 90 152 60" ${SVG_STROKE}/><path d="M151 120 C130 118 112 128 100 146 M151 100 C172 98 190 110 200 130 M152 80 C134 76 120 84 112 100 M152 66 C164 56 176 58 186 66" ${SVG_STROKE}/>
  ${[[146], [130], [100], [66]]
    .map(
      ([x, y]) =>
        `<ellipse cx="${x}" cy="${y + 8}" rx="7" ry="12" transform="rotate(20 ${x} ${y + 8})" fill="#fff" ${SVG_STROKE.replace('fill="none"', "")}/>`,
    )
    .join(
      "",
    )}<path d="M120 252 h60" ${SVG_STROKE} stroke-width="4"/><text x="150" y="276" text-anchor="middle" font-size="13">no hole underneath</text><path d="M232 40 l10 14 M246 30 l0 16 M258 42 l-10 12" ${SVG_STROKE} stroke-width="1.6"/><text x="250" y="76" text-anchor="middle" font-size="12">dark corner</text>`,
    pts: [],
  },
  heli: {
    w: 200,
    h: 600,
    svg: `<rect x="0" y="0" width="200" height="600" fill="#fff" stroke="#2B2340" stroke-width="2" stroke-dasharray="8 6"/><path d="M100 0 V280" stroke="#2B2340" stroke-width="2.5" stroke-dasharray="8 6"/><path d="M0 280 H200" stroke="#2B2340" stroke-width="1.6" stroke-dasharray="2 5"/>
  <path d="M0 380 H60 M200 380 H140" stroke="#2B2340" stroke-width="2.5" stroke-dasharray="8 6"/><path d="M60 380 V600 M140 380 V600" stroke="#2B2340" stroke-width="1.6" stroke-dasharray="2 5"/>
  <text x="50" y="140" text-anchor="middle" font-size="22" font-weight="700">A</text><text x="50" y="170" text-anchor="middle" font-size="13">fold forward</text><text x="150" y="140" text-anchor="middle" font-size="22" font-weight="700">B</text><text x="150" y="170" text-anchor="middle" font-size="13">fold back</text>
  <text x="100" y="520" text-anchor="middle" font-size="13">fold both sides in,</text><text x="100" y="538" text-anchor="middle" font-size="13">add a paper clip here</text><text x="112" y="40" font-size="18">✂</text><text x="6" y="374" font-size="18">✂</text><text x="176" y="374" font-size="18">✂</text>`,
    pts: [],
    mm: [50, 150],
  },
  sal: {
    w: 120,
    h: 110,
    svg: `<ellipse cx="40" cy="86" rx="12" ry="10" ${SVG_STROKE}/><path d="M48 80 C70 50 96 26 110 14 C96 40 78 66 50 90" ${SVG_STROKE}/><path d="M50 84 C72 60 92 40 108 18" ${SVG_STROKE} stroke-width="1.2"/>`,
    pts: [],
  },
  aak: {
    w: 120,
    h: 110,
    svg: `<ellipse cx="60" cy="92" rx="8" ry="11" ${SVG_STROKE}/>${[-60, -40, -20, 0, 20, 40, 60].map((a) => `<path d="M60 82 L${60 + Math.sin((a * Math.PI) / 180) * 60} ${82 - Math.cos((a * Math.PI) / 180) * 70}" ${SVG_STROKE} stroke-width="1.3"/>`).join("")}`,
    pts: [],
  },
  burr: {
    w: 120,
    h: 110,
    svg: `<ellipse cx="60" cy="55" rx="34" ry="22" ${SVG_STROKE}/>${Array.from({ length: 14 }, (_, i) => {
      const a = (i / 14) * Math.PI * 2,
        x = 60 + Math.cos(a) * 34,
        y = 55 + Math.sin(a) * 22,
        x2 = 60 + Math.cos(a) * 46,
        y2 = 55 + Math.sin(a) * 32;
      return `<path d="M${x} ${y} L${x2} ${y2} q4 -2 2 -6" ${SVG_STROKE} stroke-width="1.6"/>`;
    }).join("")}`,
    pts: [],
  },
  coconut: {
    w: 120,
    h: 110,
    svg: `<path d="M10 92 c12 -8 22 8 34 0 s22 8 34 0 s22 8 34 0" ${SVG_STROKE}/><ellipse cx="60" cy="58" rx="34" ry="28" ${SVG_STROKE}/><circle cx="52" cy="46" r="4" ${SVG_STROKE}/><circle cx="66" cy="44" r="4" ${SVG_STROKE}/><circle cx="60" cy="56" r="4" ${SVG_STROKE}/>`,
    pts: [],
  },
  balsam: {
    w: 120,
    h: 110,
    svg: `<path d="M30 80 C40 50 70 40 86 46 C80 66 56 84 30 80 Z" ${SVG_STROKE}/><path d="M86 46 C96 30 104 24 112 22 M86 46 C100 44 110 48 116 56" ${SVG_STROKE} stroke-width="1.8"/>${[
      [14],
      [70],
      [40],
      [22],
    ]
      .map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" ${SVG_STROKE}/>`)
      .join("")}<path d="M62 30 l-4 -6 M94 66 l6 6 M36 54 l-8 -4" ${SVG_STROKE} stroke-width="1.4"/>`,
    pts: [],
  },
  mango: {
    w: 120,
    h: 110,
    svg: `<path d="M40 30 C80 10 110 50 96 80 C84 104 44 104 30 80 C20 62 22 40 40 30 Z" ${SVG_STROKE}/><path d="M56 26 C58 16 66 10 74 8 M60 22 C70 14 84 14 92 20 C82 26 70 26 60 22 Z" ${SVG_STROKE}/>`,
    pts: [],
  },
  medal: {
    w: 200,
    h: 220,
    svg: `<path d="M70 120 L50 210 L80 190 L100 215 L110 130 M130 120 L150 210 L120 190 L100 215" ${SVG_STROKE}/><circle cx="100" cy="90" r="70" ${SVG_STROKE}/><circle cx="100" cy="90" r="58" ${SVG_STROKE} stroke-width="1.5"/><path d="M100 140 C100 110 100 80 102 52 M101 110 C86 104 76 92 72 78 C88 78 98 90 101 110 Z M101 88 C116 82 126 70 128 56 C112 58 102 70 101 88 Z" ${SVG_STROKE}/>`,
    pts: [],
  },
};
const artSvg = (n, cls = "wart") => {
  const A = ART[n];
  if (!A) return "";
  return A.mm
    ? `<svg class="${cls}" viewBox="0 0 ${A.w} ${A.h}" style="width:${A.mm[0]}mm;height:${A.mm[1]}mm">${A.svg}</svg>`
    : `<svg class="${cls}" viewBox="0 0 ${A.w} ${A.h}">${A.svg}</svg>`;
};
const lines = (n) => Array.from({ length: n }, () => `<div class="wline"></div>`).join("");
/* new block types for books; returns {h,k} like wsBlock */
function bookBasicBlock(b, seed, i) {
  const H = (t, inst) =>
    `<div class="wbh"><span class="wbn">${i + 1}</span><div><b>${esc(b.title || t)}</b>${b.inst || inst ? `<div class="winst">${esc(b.inst || inst)}</div>` : ""}</div></div>`;
  let h = "",
    k = "";
  const r = wsRng(seed + "|" + i);
  if (b.type === "read") {
    h =
      (b.text.length || b.art
        ? `<div class="wread">${b.art ? `<div class="wreadart">${artSvg(b.art)}${b.caption ? `<div class="wcap">${esc(b.caption)}</div>` : ""}</div>` : ""}<h3>${esc(b.title)}</h3>${b.text.map((p) => `<p>${esc(p)}</p>`).join("")}</div>`
        : "") +
      `${b.facts?.length ? `<div class="wfacts"><b>Did you know?</b>${b.facts.map((f) => `<div>★ ${esc(f)}</div>`).join("")}</div>` : ""}`;
    return { h, k, bare: 1 };
  }
  if (b.type === "case") {
    h = `<div class="wcase"><div class="wcasehd">🔎 ${esc(b.title || "The case")}</div>${b.art ? `<div class="wcaseart">${artSvg(b.art)}</div>` : ""}${b.story.map((p) => `<p>${esc(p)}</p>`).join("")}${b.task ? `<p class="wtask"><b>Your mission:</b> ${esc(b.task)}</p>` : ""}</div>`;
    return { h, k, bare: 1 };
  }
  if (b.type === "clue") {
    h = `<div class="wclue"><b>🗝️ Clue ${esc(b.n)}</b> ${esc(b.text)}<div class="winst">Copy it onto the Case board on the last pages.</div></div>`;
    return { h, k, bare: 1 };
  }
  if (b.type === "label2") {
    const A = ART[b.art];
    h =
      H("Label it", "Write the words from the box next to the numbers.") +
      `<div class="wlab"><svg viewBox="-30 -30 ${A.w + 60} ${A.h + 60}" class="wdiag">${A.svg}${A.pts.map((p, j) => `<circle cx="${p[0]}" cy="${p[1]}" r="12" fill="#fff" stroke="#2B2340" stroke-width="2.5"/><text x="${p[0]}" y="${p[1] + 5}" text-anchor="middle" font-size="14" font-weight="700">${j + 1}</text>`).join("")}</svg><div><div class="wbank">${wsShuf(
        b.labels,
        r,
      )
        .map((w) => `<span>${esc(w)}</span>`)
        .join(
          "",
        )}</div>${b.labels.map((_, j) => `<div class="wline">${j + 1}. </div>`).join("")}${b.jobs ? `<div class="winst mt6">Now write what each part does:</div>${b.labels.map((_, j) => `<div class="wline">${j + 1} does this: </div>`).join("")}` : ""}</div></div>`;
    k = b.labels.map((l, j) => `${j + 1}. ${esc(l)}${b.jobs ? " — " + esc(b.jobs[j]) : ""}`).join("<br>");
    return { h, k };
  }
  if (b.type === "art") {
    h =
      H(b.title, b.inst) +
      `<div class="wartrow">${artSvg(b.art)}</div>${b.qs ? `<ol class="wqs">${b.qs.map((q) => `<li>${esc(q.q)}${lines(q.lines || 1)}</li>`).join("")}</ol>` : ""}`;
    k = (b.qs || []).map((q, j) => `${j + 1}. ${esc(q.a || "")}`).join("<br>");
    return { h, k };
  }
  if (b.type === "investigate") {
    h =
      H(b.title, "") +
      `<div class="winv"><div><b>Question:</b> ${esc(b.q)}</div>${b.art ? `<div class="winvart">${artSvg(b.art)}</div>` : ""}<div><b>You need:</b> ${esc(b.need.join(", "))}</div><ol>${b.steps.map((s) => `<li>${esc(s)}</li>`).join("")}</ol>
    <div class="wpredict"><b>I predict:</b>${lines(2)}<b>because</b>${lines(1)}</div></div>${b.table ? `<table class="wtab">${`<tr>${b.table.cols.map((c) => `<th>${esc(c)}</th>`).join("")}</tr>`}${(b.table.rows || Array(4).fill(null)).map((rw) => `<tr>${b.table.cols.map((_, j) => `<td>${rw && rw[j] != null ? esc(rw[j]) : ""}</td>`).join("")}</tr>`).join("")}</table>` : ""}
    ${b.draw ? `<div class="wobs">${b.draw.map((d) => `<div><div class="wobsbox"></div><span>${esc(d)}</span></div>`).join("")}</div>` : ""}${b.conclude ? `<div class="wconc"><b>What I found out</b>${b.conclude.map((c) => `<div class="wline">${esc(c)}</div>`).join("")}</div>` : ""}`;
    k = esc(b.ans || "");
    return { h, k };
  }
  if (b.type === "graph") {
    const n = b.x.length,
      mx = b.max || 10;
    h =
      H(b.title, b.inst || "Colour one square for each one you counted.") +
      `<div class="wgraph"><div class="wgy">${esc(b.y)}</div><table class="wgt">${Array.from({ length: mx }, (_, y) => `<tr><th>${mx - y}</th>${Array(n).fill("<td></td>").join("")}</tr>`).join("")}<tr><th></th>${b.x.map((x) => `<th class="wgx">${esc(x)}</th>`).join("")}</tr></table></div>${b.qs ? `<ol class="wqs">${b.qs.map((q) => `<li>${esc(q)}${lines(1)}</li>`).join("")}</ol>` : ""}`;
    return { h, k };
  }
  if (b.type === "tally") {
    h =
      H(b.title, b.inst) +
      `<table class="wtab"><tr><th>${esc(b.what || "Kind")}</th><th>Tally (|||| )</th><th>Total</th><th>One example I found</th></tr>${b.rows.map((x) => `<tr><td><b>${esc(x)}</b></td><td></td><td></td><td></td></tr>`).join("")}</table>`;
    return { h, k };
  }
  if (b.type === "logic") {
    h =
      H(b.title, b.inst || "Read each clue. Put ✓ for yes and ✗ for no. Every row and column has exactly one ✓.") +
      `${b.intro ? `<p class="wsm">${esc(b.intro)}</p>` : ""}<div class="wlogic"><table class="wlg"><tr><th></th>${b.cols.map((c) => `<th class="wlgc"><span>${esc(c)}</span></th>`).join("")}</tr>${b.rows.map((rw) => `<tr><th>${esc(rw)}</th>${b.cols.map(() => `<td></td>`).join("")}</tr>`).join("")}</table><ol class="wclues2">${b.clues.map((c) => `<li>${esc(c)}</li>`).join("")}</ol></div><div class="winst">Answer: ${b.rows.map((rw) => `${esc(rw)} → ______`).join(" · ")}</div>`;
    k =
      Object.entries(b.ans)
        .map(([a, v]) => `${esc(a)} → ${esc(v)}`)
        .join(" · ") + (b.why ? `<br>${esc(b.why)}` : "");
    return { h, k };
  }
  if (b.type === "spot") {
    h =
      H(b.title, `There are ${b.ans.length} mistakes. Underline each one, then write the correct idea.`) +
      `<div class="wspot">${b.text.map((t) => `<p>${esc(t)}</p>`).join("")}</div>${b.ans.map((_, j) => `<div class="wline">${j + 1}. It should say: </div>`).join("")}`;
    k = b.ans.map((a, j) => `${j + 1}. ${esc(a)}`).join("<br>");
    return { h, k };
  }
  if (b.type === "cutout") {
    h =
      H(b.title, b.inst) +
      `<div class="wcutout"><div>${artSvg(b.art, "wtmpl")}</div><div><ol>${b.steps.map((s) => `<li>${esc(s)}</li>`).join("")}</ol>${b.table ? `<table class="wtab">${`<tr>${b.table.cols.map((c) => `<th>${esc(c)}</th>`).join("")}</tr>`}${b.table.rows.map((rw) => `<tr>${b.table.cols.map((_, j) => `<td>${rw[j] != null ? esc(rw[j]) : ""}</td>`).join("")}</tr>`).join("")}</table>` : ""}${b.after ? `<div class="winst mt6">${esc(b.after)}</div>${lines(3)}` : ""}</div></div>`;
    k = esc(b.ans || "");
    return { h, k };
  }
  if (b.type === "pics") {
    h =
      H(b.title, b.inst) +
      `<div class="wpics">${b.items.map((x, j) => `<div class="wpic2">${artSvg(x.art)}<b>${String.fromCharCode(65 + j)}. ${esc(x.t)}</b></div>`).join("")}</div>${b.sortTo ? `<table class="wtab"><tr>${b.sortTo.map((c) => `<th>${esc(c)}</th>`).join("")}</tr><tr>${b.sortTo.map(() => `<td style="height:46px"></td>`).join("")}</tr></table>` : ""}${b.qs ? `<ol class="wqs">${b.qs.map((q) => `<li>${esc(q.q || q)}${lines(q.lines || 1)}</li>`).join("")}</ol>` : ""}`;
    k = esc(b.ans || "");
    return { h, k };
  }
  if (b.type === "debate") {
    h =
      H(b.title, "Read both sides. Then decide what you think, and why.") +
      `<p class="wsm"><b>${esc(b.q)}</b></p><div class="wdeb">${b.sides.map((s) => `<div><b>${esc(s.who)}</b>${s.says.map((x) => `<p class="wsm">“${esc(x)}”</p>`).join("")}</div>`).join("")}</div><div class="wconc"><b>I think…</b>${lines(3)}<b>A question I'd ask both of them:</b>${lines(1)}</div>`;
    return { h, k };
  }
  if (b.type === "caseboard") {
    h =
      H(b.title || "Case board", "Copy every clue here. Then solve the case.") +
      `<div class="wcb">${Array.from({ length: b.clues }, (_, j) => `<div class="wcbc"><b>Clue ${j + 1}</b>${lines(2)}</div>`).join("")}</div><div class="wconc"><b>What is wrong (give ${b.causes} reasons):</b>${lines(b.causes + 1)}<b>My plan to fix it:</b>${lines(3)}</div>${b.track ? `<table class="wtab"><tr><th>Day</th><th>What I did</th><th>How the plant looks</th></tr>${b.track.map((d) => `<tr><td>${esc(d)}</td><td></td><td></td></tr>`).join("")}</table>` : ""}`;
    k = esc(b.ans || "");
    return { h, k };
  }
  if (b.type === "quiz") {
    h =
      H(b.title || "Final challenge", "No looking back! Then check with the book.") +
      `<ol class="wquiz">${b.qs.map((q) => `<li><b>${esc(q.q)}</b>${q.opts ? `<div class="wopts">${q.opts.map((o) => `<span class="wopt">○ ${esc(o)}</span>`).join("")}</div>` : lines(q.lines || 1)}</li>`).join("")}</ol><div class="wscore">My score: ____ / ${b.qs.length}</div>`;
    k = b.qs.map((q, j) => `${j + 1}. ${esc(q.opts ? q.opts[q.a] : q.a)}`).join("<br>");
    return { h, k };
  }
  if (b.type === "cert") {
    h = `<div class="wcert">${artSvg("medal", "wmedal")}<div class="wcerttop">This certifies that</div><div class="wcertname"></div><div class="wcerttop">is a</div><h2>${esc(b.badge)}</h2><p>${esc(b.text)}</p><div class="wcertsig"><span>Date</span><span>Signed (a grown-up)</span></div></div>`;
    return { h, k, bare: 1 };
  }
  return wsBlock(b, seed, i);
}
function bookPuzzleBlock(b, seed, i) {
  const H = (t, inst) =>
    `<div class="wbh"><span class="wbn">${i + 1}</span><div><b>${esc(b.title || t)}</b>${b.inst || inst ? `<div class="winst">${esc(b.inst || inst)}</div>` : ""}</div></div>`;
  if (b.type === "makes")
    return {
      h:
        H("Make and do", "Choose at least three. Tick the ones you finish.") +
        `<div class="wmakes">${b.items.map((x, j) => `<div class="wmake"><div class="wmakeh"><b>☐ ${String.fromCharCode(65 + j)}. ${esc(x.title)}</b><span>${esc(x.time || "")}</span></div><div class="winst">You need: ${esc(x.need.join(", "))}</div><ol>${x.steps.map((s) => `<li>${esc(s)}</li>`).join("")}</ol>${x.ask ? `<div class="wmakeq"><b>Think:</b> ${esc(x.ask)}<div class="wline"></div></div>` : ""}</div>`).join("")}</div>`,
      k: b.items.map((x, j) => `${String.fromCharCode(65 + j)}. ${esc(x.title)}: ${esc(x.why)}`).join("<br>"),
    };
  if (b.type === "sudoku") {
    const n = b.grid.length;
    return {
      h:
        H("Picture sudoku", `Every row, every column and every 2×2 box must have each of the ${n} pictures once.`) +
        `<div class="wsudo"><table>${b.grid.map((rw, y) => `<tr>${rw.map((c, x) => `<td class="${y % 2 === 1 && y < n - 1 ? "bb" : ""} ${x % 2 === 1 && x < n - 1 ? "br" : ""}">${c ? esc(c) : ""}</td>`).join("")}</tr>`).join("")}</table><div class="winst">The pictures: ${esc(b.symbols.join("  "))}</div></div>`,
      k: b.ans.map((r) => r.join(" ")).join("<br>"),
    };
  }
  if (b.type === "oddone")
    return {
      h:
        H(
          "Odd one out",
          "Circle the odd one out and say why. There can be more than one right answer, if you can explain it!",
        ) +
        `<ol class="wodd">${b.sets.map((s) => `<li><div class="woddrow">${s.map((x) => `<span>${esc(x)}</span>`).join("")}</div><div class="wline">Odd one: ____________ because </div></li>`).join("")}</ol>`,
      k: b.ans.map((a, j) => `${j + 1}. ${esc(a)}`).join("<br>"),
    };
  if (b.type === "riddles")
    return {
      h:
        H("Riddles", "Read each riddle. Write your answer.") +
        `<ol class="wqs">${b.items.map((x) => `<li><i>${esc(x.q)}</i><div class="wline"></div></li>`).join("")}</ol>`,
      k: b.items.map((x, j) => `${j + 1}. ${esc(x.a)}`).join("<br>"),
    };
  return bookBasicBlock(b, seed, i);
}
function bookBlock(b, seed, i) {
  if (b.type === "story")
    return {
      h: `<div class="wstory"><div class="wstoryhd">A story to read aloud</div><h2>${esc(b.title)}</h2>${b.text.map((p, j) => `<p${j ? "" : ' class="first"'}>${esc(p)}</p>`).join("")}<div class="wstoryask"><b>Talk about it</b><ol>${b.ask.map((q) => `<li>${esc(q)}</li>`).join("")}</ol></div></div>`,
      k: "",
      bare: 1,
    };
  return bookPuzzleBlock(b, seed, i);
}
/* a book: cover with the mission and station checklist, one page per station, certificate, then the grown-up's pages */
function wsBook(ws, u) {
  const base = wsPage({ id: ws.id, title: ws.title, blocks: [] }, u),
    css = (base.match(/<style>([\s\S]*?)<\/style>/) || [])[1] || "";
  let n = 0;
  const keys = [];
  const pages = ws.pages
    .map((pg, pi) => {
      const parts = pg.blocks
        .map((b) => {
          const isNum = !["read", "case", "clue", "cert"].includes(b.type),
            r = bookBlock(b, ws.id + "|" + pi, isNum ? n : 0);
          if (isNum) n++;
          if (r.k)
            keys.push(
              `<div class="wk"><b>${esc(pg.title)}${b.title ? " · " + esc(b.title) : ""}</b><div>${r.k}</div></div>`,
            );
          return r.bare ? r.h : `<div class="wb">${r.h}</div>`;
        })
        .join("");
      return `<div class="wpg wbp${pg.newpage || !pg.station ? " wnew" : ""}">${pg.station ? `<div class="wst"><span class="wstn">${esc(pg.station)}</span><b>${esc(pg.title)}</b><span class="wstt">${pg.mins ? `≈ ${pg.mins} min` : ""} ☐ done</span></div>` : `<h2 class="wpt">${esc(pg.title)}</h2>`}${parts}</div>`;
    })
    .join("");
  const st = ws.pages.filter((p) => p.station);
  const cover = `<div class="wpg wcover"><div class="whd">${sblob(u.subj, "happy", "", 'width="64" height="64"')}<div style="flex:1"><div class="wtag">DeepKids Mission Book · ${esc(ws.topicTitle || "")} · ${esc(PLN?.[ws.lvl] || "")}</div><h1>${esc(ws.title)}</h1><div class="wtag">${esc(ws.blurb || "")}</div></div></div>
   <div class="wname"><span>Detective's name:</span><span>Started on:</span></div>
   ${ws.cover.map((b) => bookBlock(b, ws.id + "|c", 0).h).join("")}
   <div class="wmap"><b>Your stations</b> <span class="winst">One a day is plenty. Tick each one when it's done.</span>${st.map((p) => `<div class="wmapr"><span class="wstn">${esc(p.station)}</span><span>${esc(p.title)}</span><span class="wstt">≈ ${p.mins || 30} min ☐</span></div>`).join("")}</div>
   ${ws.need ? `<div class="wneed"><b>You'll need</b> <span class="winst">(ask a grown-up)</span><div>${ws.need.map((x) => `<span>☐ ${esc(x)}</span>`).join("")}</div></div>` : ""}<div class="winst" style="text-align:right">About ${esc(ws.hours || "3–4 hours")} in all</div></div>`;
  const guide = `<div class="wpg wkey"><div class="whd"><div style="flex:1"><div class="wtag">For the grown-up</div><h1>Guide and answers</h1></div></div>${ws.guide ? ws.guide.map((p) => `<p class="wsm">${esc(p)}</p>`).join("") : ""}${keys.join("")}</div>`;
  const css2 = `.wbp{margin-top:14px}.wbp.wnew{break-before:page;margin-top:0}.wst{break-after:avoid}.wread,.wcase,.wfacts,.wclue,.wcert,.wmap{break-inside:avoid}.wst{display:flex;gap:10px;align-items:center;background:#2B2340;color:#fff;border-radius:14px;padding:8px 12px;margin-bottom:10px}.wst b{font-size:20px;flex:1}.wstn{background:var(--sun);color:#2B2340;border-radius:10px;padding:2px 8px;font-weight:700;font-size:13px;white-space:nowrap}.wstt{font-size:12px;white-space:nowrap}.wpt{margin:0 0 8px}
   .wread{border:2.5px solid #2B2340;border-radius:16px;padding:10px 14px;margin:8px 0;overflow:hidden}.wread h3{margin:0 0 6px;font-size:19px}.wread p{margin:6px 0;font-size:14.5px;line-height:1.5}.wreadart{float:right;width:44%;margin:0 0 6px 12px;text-align:center}.wreadart svg{width:100%;max-height:230px}.wcap{font-size:12px;color:#5d5670}
   .wfacts{background:#fff6d9;border-radius:14px;padding:8px 12px;margin:8px 0;font-size:13.5px}.wfacts div{margin:3px 0}
   .wcase{border:3px double #2B2340;border-radius:16px;padding:10px 14px;margin:8px 0;background:#fdfaf3;overflow:hidden}.wcasehd{font-weight:700;font-size:18px;margin-bottom:4px}.wcase p{margin:5px 0;font-size:14.5px}.wcaseart{float:right;width:38%;margin-left:10px}.wcaseart svg{width:100%}.wtask{background:#fff;border:2px dashed #2B2340;border-radius:10px;padding:6px 10px}
   .wclue{border:2.5px dashed #2B2340;border-radius:14px;padding:8px 12px;margin:8px 0;background:#f1f8ee;font-size:14.5px}
   .wartrow{text-align:center}.wartrow svg{width:80%;max-height:230px}.wqs li{margin:6px 0;font-size:14px}.wsm{font-size:14px;margin:4px 0}
   .winv{font-size:14px}.winv ol{margin:4px 0 6px 18px;padding:0}.winv li{margin:2px 0}.winvart{float:right;width:120px;margin-left:10px}.winvart svg{width:100%}.wpredict{border:2px solid #e6dfd2;border-radius:12px;padding:4px 10px;margin:6px 0;clear:both}
   .wobs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0;text-align:center;font-size:12.5px}.wobsbox{border:2px solid #2B2340;border-radius:10px;height:110px;margin-bottom:3px}.wconc{margin-top:6px;font-size:14px}
   .wgraph{display:flex;gap:6px;align-items:center}.wgy{writing-mode:vertical-rl;transform:rotate(180deg);font-size:12px}.wgt{border-collapse:collapse}.wgt td{width:52px;height:20px;border:1px solid #bbb}.wgt th{font-size:11px;font-weight:400;padding:0 4px}.wgt .wgx{font-size:11.5px;font-weight:700;text-align:center;padding-top:4px}
   .wlogic{display:flex;gap:14px;align-items:flex-start;flex-wrap:wrap}.wlg{border-collapse:collapse}.wlg td{width:40px;height:40px;border:2px solid #2B2340}.wlg th{font-size:13px;padding:4px 6px;text-align:right}.wlgc{height:96px;vertical-align:bottom}.wlgc span{writing-mode:vertical-rl;transform:rotate(180deg);display:inline-block}.wclues2{flex:1;min-width:220px;font-size:14px;margin:0;padding-left:18px}.wclues2 li{margin:5px 0}
   .wspot{background:#fdfaf3;border:2px solid #e6dfd2;border-radius:12px;padding:6px 12px;font-family:"Comic Sans MS","Chalkboard SE",cursive;font-size:14.5px}.wspot p{margin:5px 0}
   .wcutout{display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:start}.wcutout ol{font-size:14px;margin:0;padding-left:18px}.wtmpl{display:block}
   .wpics{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;text-align:center;font-size:13px}.wpic2{border:2px solid #e6dfd2;border-radius:12px;padding:4px}.wpic2 svg{width:100%;height:86px}
   .wdeb{display:grid;grid-template-columns:1fr 1fr;gap:10px}.wdeb>div{border:2px solid #e6dfd2;border-radius:12px;padding:6px 10px}
   .wcb{display:grid;grid-template-columns:1fr 1fr;gap:6px 12px}.wcbc{border:2px dashed #bbb;border-radius:10px;padding:4px 8px;font-size:13px}
   .wquiz{font-size:14px;padding-left:20px}.wquiz li{margin:7px 0}.wscore{text-align:right;font-weight:700;font-size:16px}
   .wstory{font-family:Georgia,"Times New Roman",serif;font-size:15.5px;line-height:1.65;column-count:2;column-gap:22px}.wstory h2{column-span:all;font-size:28px;margin:2px 0 10px;font-family:inherit}.wstoryhd{column-span:all;font:700 12px/1 "Trebuchet MS",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#6b6380}.wstory p{margin:0 0 9px;text-indent:1.2em}.wstory p.first{text-indent:0}.wstory p.first::first-letter{float:left;font-size:52px;line-height:.9;padding:4px 6px 0 0;font-weight:700}.wstoryask{column-span:all;break-inside:avoid;border-top:2px solid #2B2340;margin-top:8px;padding-top:6px;font:14px/1.5 "Trebuchet MS",sans-serif}.wmakes{display:grid;grid-template-columns:1fr 1fr;gap:8px}.wmake{border:2px solid #e6dfd2;border-radius:12px;padding:6px 10px;font-size:13px;break-inside:avoid}.wmakeh{display:flex;justify-content:space-between;gap:6px}.wmakeh b{font-size:14.5px}.wmakeh span{font-size:11.5px;color:#6b6380;white-space:nowrap}.wmake ol{margin:4px 0;padding-left:16px}.wmakeq{font-size:12.5px}
   .wsudo{display:flex;gap:16px;align-items:center}.wsudo table{border-collapse:collapse;border:3px solid #2B2340}.wsudo td{width:54px;height:54px;border:1px solid #999;text-align:center;font-size:30px}.wsudo td.bb{border-bottom:3px solid #2B2340}.wsudo td.br{border-right:3px solid #2B2340}
   .wodd li{margin:6px 0}.woddrow{display:flex;gap:10px;flex-wrap:wrap}.woddrow span{border:1.5px dashed #999;border-radius:10px;padding:3px 10px;font-size:14px}.wcert{border:6px double #2B2340;border-radius:20px;padding:24px;text-align:center;margin-top:10px}.wmedal{width:150px;height:165px}.wcerttop{font-size:15px;margin:6px 0}.wcertname{border-bottom:2px solid #2B2340;width:70%;height:38px;margin:0 auto 6px}.wcert h2{font-size:30px;margin:6px 0}.wcertsig{display:flex;justify-content:space-around;margin-top:46px;font-size:13px}.wcertsig span{border-top:1.5px solid #2B2340;padding-top:4px;width:35%}
   .wmap{border:2.5px solid #2B2340;border-radius:16px;padding:8px 12px;margin:10px 0}.wmapr{display:flex;gap:10px;align-items:center;padding:5px 0;border-bottom:1px dashed #ccc;font-size:14.5px}.wmapr span:nth-child(2){flex:1}
   .wneed{background:#f4eee4;border-radius:14px;padding:8px 12px;font-size:13.5px}.wneed div{display:grid;grid-template-columns:1fr 1fr;gap:2px 12px;margin-top:4px}
   @media screen{.wpg.wnew{margin-top:16px}}`;
  const st2 = `<style>${FSVARS}${css}${css2}</style>`,
    bd = `<body>${cover}${pages}${guide}</body>`;
  return base.replace(/<style>[\s\S]*?<\/style>/, () => st2).replace(/<body>[\s\S]*<\/body>/, () => bd);
}
const TWN = () => DATA.wtopics || {};
function topicsOf(u) {
  const T = [];
  Object.entries(TWN()).forEach(([id, t]) => {
    if ((t.chapters || []).includes(u.k)) T.push(id);
  });
  (DATA.rconcepts || []).forEach((c) => {
    if (c.chapters.includes(u.k) && TWN()[c.id] && !T.includes(c.id)) T.push(c.id);
  });
  if (u.board === "combined" && TWN()[u.n] && !T.includes(u.n)) T.push(u.n);
  return T;
}
function wsRank(u) {
  const p = profOf(u.subj),
    L = wsOf(u),
    di = PLV.indexOf(p.lvl),
    pref = {
      explore: ["play", "make", "game", "think"],
      deep: ["make", "play", "think", "game"],
      challenge: ["think", "make", "game", "play"],
    }[p.depth];
  return L.map((w, i) => ({
    w,
    i,
    score: Math.abs(PLV.indexOf(w.lvl || "core") - di) * 10 + pref.indexOf(w.kind),
  })).sort((a, b) => a.score - b.score || a.i - b.i);
}
const wsCur = (u) => (DATA.cws || {})[u.k] || [];
const wsRng = (s) => {
  let x = (hsh(String(s)) % 2147483646) + 1;
  return () => (x = (x * 16807) % 2147483647) / 2147483647;
};
const wsShuf = (a, r) => {
  const b = a.slice();
  for (let i = b.length - 1; i > 0; i--) {
    const j = Math.floor(r() * (i + 1));
    [b[i], b[j]] = [b[j], b[i]];
  }
  return b;
};
const wIc = (x) => (x.ic ? `<span class="wic">${x.ic}</span>` : "");
/* simple line drawings for label-the-picture */
const WDIAG = {
  plant: {
    w: 300,
    h: 300,
    svg: `<path d="M150 290 V120" stroke="#3b7a3b" stroke-width="6" fill="none"/><path d="M150 200 q-55 -10 -70 -45 q45 0 70 35" fill="#8bc58b" stroke="#3b7a3b" stroke-width="3"/><path d="M150 170 q55 -10 70 -45 q-45 0 -70 35" fill="#8bc58b" stroke="#3b7a3b" stroke-width="3"/><g transform="translate(150 95)">${[0, 72, 144, 216, 288].map((a) => `<ellipse rx="14" ry="26" transform="rotate(${a}) translate(0 -24)" fill="#f7a8c4" stroke="#c0567f" stroke-width="2"/>`).join("")}<circle r="12" fill="#f5c542" stroke="#b8901c" stroke-width="2"/></g><path d="M150 290 q-30 10 -50 5 M150 290 q-10 25 -30 30 M150 290 q15 25 35 28 M150 290 q30 8 52 2" stroke="#8a6a3a" stroke-width="3" fill="none"/><path d="M40 290 H260" stroke="#8a6a3a" stroke-width="2" stroke-dasharray="6 5"/>`,
    pts: [
      [150, 95],
      [205, 135],
      [150, 240],
      [120, 310],
    ],
  },
  tree: {
    w: 300,
    h: 300,
    svg: `<rect x="135" y="170" width="30" height="110" fill="#9a6b3c" stroke="#6b4422" stroke-width="3"/><circle cx="150" cy="120" r="80" fill="#7cc27c" stroke="#3b7a3b" stroke-width="3"/><circle cx="120" cy="110" r="9" fill="#e0533d"/><circle cx="185" cy="135" r="9" fill="#e0533d"/><path d="M135 280 q-25 15 -50 12 M165 280 q25 15 50 12" stroke="#6b4422" stroke-width="3" fill="none"/>`,
    pts: [
      [150, 60],
      [150, 230],
      [185, 135],
      [100, 292],
    ],
  },
  house: {
    w: 300,
    h: 280,
    svg: `<path d="M40 130 L150 40 L260 130 Z" fill="#e88b5a" stroke="#9c4a22" stroke-width="3"/><rect x="60" y="130" width="180" height="130" fill="#f4e2c4" stroke="#9c6a3a" stroke-width="3"/><rect x="130" y="185" width="40" height="75" fill="#a0683a" stroke="#6b4422" stroke-width="3"/><rect x="80" y="155" width="35" height="35" fill="#bfe3f5" stroke="#4a7c95" stroke-width="3"/><rect x="185" y="155" width="35" height="35" fill="#bfe3f5" stroke="#4a7c95" stroke-width="3"/><rect x="200" y="55" width="22" height="45" fill="#c9705a" stroke="#7a3a22" stroke-width="3"/>`,
    pts: [
      [150, 75],
      [100, 240],
      [150, 220],
      [200, 172],
      [211, 60],
    ],
  },
  body: {
    w: 260,
    h: 320,
    svg: `<circle cx="130" cy="50" r="32" fill="#f3c9a0" stroke="#9c6a3a" stroke-width="3"/><rect x="95" y="85" width="70" height="105" rx="20" fill="#7fb3e0" stroke="#3a6a95" stroke-width="3"/><path d="M95 100 L50 170 M165 100 L210 170" stroke="#f3c9a0" stroke-width="16" stroke-linecap="round"/><path d="M110 188 L100 290 M150 188 L160 290" stroke="#5a5a8a" stroke-width="18" stroke-linecap="round"/><circle cx="48" cy="176" r="10" fill="#f3c9a0"/><circle cx="212" cy="176" r="10" fill="#f3c9a0"/><ellipse cx="95" cy="298" rx="18" ry="8" fill="#6b4422"/><ellipse cx="165" cy="298" rx="18" ry="8" fill="#6b4422"/>`,
    pts: [
      [130, 50],
      [130, 135],
      [48, 176],
      [200, 140],
      [105, 250],
      [165, 298],
    ],
  },
  bird: {
    w: 300,
    h: 220,
    svg: `<ellipse cx="150" cy="120" rx="80" ry="50" fill="#f5c542" stroke="#b8901c" stroke-width="3"/><circle cx="225" cy="80" r="30" fill="#f5c542" stroke="#b8901c" stroke-width="3"/><circle cx="233" cy="74" r="5"/><path d="M253 80 L285 88 L253 95 Z" fill="#e8873a"/><path d="M120 110 q30 -50 80 -10 q-40 20 -80 10" fill="#e8b830" stroke="#b8901c" stroke-width="3"/><path d="M72 115 L25 95 L35 125 L25 150 Z" fill="#e8b830" stroke="#b8901c" stroke-width="3"/><path d="M140 168 v30 M165 168 v30" stroke="#e8873a" stroke-width="4"/>`,
    pts: [
      [245, 82],
      [270, 88],
      [160, 95],
      [40, 120],
      [150, 190],
    ],
  },
  fish: {
    w: 300,
    h: 180,
    svg: `<ellipse cx="140" cy="90" rx="95" ry="50" fill="#7fc7e0" stroke="#2f7a95" stroke-width="3"/><path d="M230 90 L285 45 L285 135 Z" fill="#5fb0d0" stroke="#2f7a95" stroke-width="3"/><circle cx="85" cy="78" r="7"/><path d="M120 45 q30 -35 60 -2" fill="#5fb0d0" stroke="#2f7a95" stroke-width="3"/><path d="M130 100 q20 25 45 5" fill="#5fb0d0" stroke="#2f7a95" stroke-width="3"/><path d="M105 60 q-12 30 0 60" stroke="#2f7a95" stroke-width="3" fill="none"/>`,
    pts: [
      [85, 78],
      [265, 90],
      [150, 30],
      [155, 115],
      [105, 90],
    ],
  },
  insect: {
    w: 300,
    h: 240,
    svg: `<circle cx="80" cy="120" r="30" fill="#5a5a5a"/><ellipse cx="150" cy="120" rx="35" ry="28" fill="#7a7a7a"/><ellipse cx="230" cy="120" rx="50" ry="35" fill="#5a5a5a"/><path d="M60 95 q-20 -40 -40 -45 M75 92 q-5 -45 -20 -55" stroke="#333" stroke-width="3" fill="none"/><path d="M130 140 l-20 50 M150 145 l0 55 M170 140 l20 50 M130 100 l-20 -50 M150 95 l0 -55 M170 100 l20 -50" stroke="#333" stroke-width="3"/><ellipse cx="150" cy="70" rx="45" ry="22" fill="#cfe8ff" stroke="#6a9ac0" stroke-width="2" opacity=".85"/>`,
    pts: [
      [80, 120],
      [150, 120],
      [230, 120],
      [40, 52],
      [150, 200],
      [150, 68],
    ],
  },
  water: {
    w: 320,
    h: 260,
    svg: `<circle cx="270" cy="45" r="25" fill="#f5c542"/><path d="M60 70 q20 -30 50 -15 q25 -25 50 0 q25 0 20 25 H55 q-15 0 5 -10" fill="#e6eef5" stroke="#7a95aa" stroke-width="3"/><path d="M80 95 l-6 18 M110 95 l-6 18 M140 95 l-6 18" stroke="#3a8ac0" stroke-width="3"/><path d="M0 210 q80 -20 160 0 t160 0 V260 H0 Z" fill="#7fc7e0"/><path d="M200 200 q-5 -40 15 -70 M240 200 q0 -40 10 -70" stroke="#9ab" stroke-width="3" stroke-dasharray="5 6" fill="none"/><path d="M215 125 l-8 10 h16 Z M250 125 l-8 10 h16 Z" fill="#9ab"/>`,
    pts: [
      [270, 45],
      [110, 70],
      [110, 110],
      [80, 235],
      [230, 160],
    ],
  },
  compass: {
    w: 260,
    h: 260,
    svg: `<circle cx="130" cy="130" r="110" fill="#fffaf0" stroke="#9c6a3a" stroke-width="3"/><path d="M130 30 L145 130 L130 230 L115 130 Z" fill="#e0533d"/><path d="M30 130 L130 115 L230 130 L130 145 Z" fill="#7a95aa"/><circle cx="130" cy="130" r="8" fill="#333"/>`,
    pts: [
      [130, 14],
      [130, 246],
      [246, 130],
      [14, 130],
    ],
  },
  flower: {
    w: 300,
    h: 300,
    svg: `<g transform="translate(150 140)">${[0, 60, 120, 180, 240, 300].map((a) => `<ellipse rx="26" ry="55" transform="rotate(${a}) translate(0 -55)" fill="#f7a8c4" stroke="#c0567f" stroke-width="2"/>`).join("")}<circle r="28" fill="#f5c542" stroke="#b8901c" stroke-width="3"/>${[0, 90, 180, 270].map((a) => `<path d="M0 0 L0 -40" transform="rotate(${a + 45})" stroke="#8a5a00" stroke-width="3"/>`).join("")}</g><path d="M150 198 V295" stroke="#3b7a3b" stroke-width="6"/><path d="M150 250 q-45 -5 -60 -35 q40 0 60 30" fill="#8bc58b" stroke="#3b7a3b" stroke-width="3"/>`,
    pts: [
      [150, 40],
      [150, 140],
      [118, 113],
      [150, 280],
      [95, 225],
    ],
  },
};
const WDOTS = {
  star: [
    [150, 20],
    [180, 110],
    [280, 110],
    [200, 165],
    [230, 260],
    [150, 200],
    [70, 260],
    [100, 165],
    [20, 110],
    [120, 110],
  ],
  fish: [
    [30, 150],
    [80, 95],
    [160, 80],
    [230, 110],
    [290, 60],
    [280, 150],
    [290, 240],
    [230, 190],
    [160, 220],
    [80, 205],
  ],
  house: [
    [40, 150],
    [150, 40],
    [260, 150],
    [230, 150],
    [230, 280],
    [70, 280],
    [70, 150],
  ],
  kite: [
    [150, 20],
    [250, 130],
    [150, 280],
    [50, 130],
  ],
  leaf: [
    [150, 280],
    [90, 230],
    [60, 160],
    [80, 90],
    [150, 20],
    [220, 90],
    [240, 160],
    [210, 230],
  ],
  boat: [
    [30, 180],
    [270, 180],
    [230, 250],
    [70, 250],
    [30, 180],
    [150, 180],
    [150, 30],
    [240, 160],
    [150, 160],
  ],
  pot: [
    [100, 40],
    [200, 40],
    [190, 70],
    [250, 140],
    [240, 220],
    [190, 270],
    [110, 270],
    [60, 220],
    [50, 140],
    [110, 70],
  ],
  mango: [
    [150, 30],
    [210, 60],
    [250, 130],
    [240, 210],
    [190, 265],
    [120, 270],
    [70, 220],
    [60, 150],
    [90, 80],
  ],
};
/* One worksheet block of each kind, as printable HTML (h) and its answer key (k). b is the block, r a seeded random
   generator, H draws the block heading. */
const WS_BASIC = {
  match(b, r, H, i, seed) {
    let h = "",
      k = "";
    const R = wsShuf(
      b.pairs.map((p, j) => ({ ...p[1], j })),
      r,
    );
    h =
      H("Match them", "Draw a line from each one on the left to its partner on the right.") +
      `<table class="wmatch">${b.pairs.map((p, j) => `<tr><td class="wl"><div class="wcell"><span>${wIc(p[0])}${esc(p[0].t || "")}</span><span class="wdot"></span></div></td><td class="wgap"></td><td class="wr"><div class="wcell"><span class="wdot"></span><span>${wIc(R[j])}${esc(R[j].t || "")}</span></div></td></tr>`).join("")}</table>`;
    k = b.pairs.map((p) => `${esc(p[0].t || p[0].ic)} → ${esc(p[1].t || p[1].ic)}`).join("<br>");
    return { h, k };
  },
  circle(b, r, H, i, seed) {
    let h = "",
      k = "";
    h =
      H("Circle the right one", "Circle the right picture or word in each row.") +
      b.rows
        .map(
          (q) =>
            `<div class="wcirc"><div class="wq">${esc(q.q)}</div><div class="wopts">${q.opts.map((o) => `<span class="wopt">${wIc(o)}${esc(o.t || "")}</span>`).join("")}</div></div>`,
        )
        .join("");
    k = b.rows.map((q) => `${esc(q.q)} <b>${esc(q.opts[q.ans].t || q.opts[q.ans].ic)}</b>`).join("<br>");
    return { h, k };
  },
  fill(b, r, H, i, seed) {
    let h = "",
      k = "";
    const bank = wsShuf(
      b.items.map((x) => x.a),
      r,
    );
    h =
      H("Fill in the gaps", "Use the words in the box.") +
      `<div class="wbank">${bank.map((w) => `<span>${esc(w)}</span>`).join("")}</div><ol class="wfill">${b.items.map((x) => `<li>${wIc(x)}${esc(x.t).replace("____", '<span class="wblank"></span>')}</li>`).join("")}</ol>`;
    k = b.items.map((x, j) => `${j + 1}. ${esc(x.a)}`).join("<br>");
    return { h, k };
  },
  sort(b, r, H, i, seed) {
    let h = "",
      k = "";
    const items = wsShuf(b.items, r);
    h =
      H("Cut and sort", "Cut out the cards at the bottom along the dotted lines. Stick each one in the right box.") +
      `<div class="wbaskets">${b.cats.map((c) => `<div class="wbasket"><b>${esc(c)}</b></div>`).join("")}</div><div class="wcut"><span class="wsc">✂</span>${items.map((x) => `<span class="wcard">${wIc(x)}${esc(x.t || "")}</span>`).join("")}</div>`;
    k = b.cats
      .map(
        (c, j) =>
          `<b>${esc(c)}:</b> ${b.items
            .filter((x) => x.c === j)
            .map((x) => esc(x.t || x.ic))
            .join(", ")}`,
      )
      .join("<br>");
    return { h, k };
  },
  label(b, r, H, i, seed) {
    let h = "",
      k = "";
    const D = WDIAG[b.pic] || WDIAG.plant,
      P = D.pts.slice(0, b.labels.length),
      pad = 40;
    h =
      H("Label the picture", "Write the right word from the box next to each number.") +
      `<div class="wlab"><svg viewBox="${-pad} ${-pad} ${D.w + pad * 2} ${D.h + pad * 2}" class="wdiag">${D.svg}${P.map((p, j) => `<circle cx="${p[0]}" cy="${p[1]}" r="13" fill="#fff" stroke="#2B2340" stroke-width="2.5"/><text x="${p[0]}" y="${p[1] + 5}" text-anchor="middle" font-size="15" font-weight="700">${j + 1}</text>`).join("")}</svg><div><div class="wbank">${wsShuf(
        b.labels,
        r,
      )
        .map((w) => `<span>${esc(w)}</span>`)
        .join("")}</div>${b.labels.map((_, j) => `<div class="wline">${j + 1}. </div>`).join("")}</div></div>`;
    k = b.labels.map((l, j) => `${j + 1}. ${esc(l)}`).join("<br>");
    return { h, k };
  },
  maze(b, r, H, i, seed) {
    let h = "",
      k = "";
    const W = b.w || 11,
      Hh = b.h || 9,
      cell = 28,
      vis = Array.from({ length: Hh }, () => Array(W).fill(false)),
      wl = [];
    for (let y = 0; y < Hh; y++) for (let x = 0; x < W; x++) wl.push([x, y, 1, 1]);
    const walls = new Set();
    for (let y = 0; y < Hh; y++)
      for (let x = 0; x < W; x++) {
        walls.add(`${x},${y},r`);
        walls.add(`${x},${y},b`);
      }
    const st = [[0, 0]];
    vis[0][0] = true;
    const prev = {};
    while (st.length) {
      const [x, y] = st[st.length - 1],
        nb = wsShuf(
          [
            [1, 0],
            [-1, 0],
            [0, 1],
            [0, -1],
          ],
          r,
        )
          .map(([dx, dy]) => [x + dx, y + dy])
          .filter(([a, c]) => a >= 0 && c >= 0 && a < W && c < Hh && !vis[c][a]);
      if (!nb.length) {
        st.pop();
        continue;
      }
      const [a, c] = nb[0];
      if (a > x) walls.delete(`${x},${y},r`);
      if (a < x) walls.delete(`${a},${c},r`);
      if (c > y) walls.delete(`${x},${y},b`);
      if (c < y) walls.delete(`${a},${c},b`);
      vis[c][a] = true;
      prev[`${a},${c}`] = [x, y];
      st.push([a, c]);
    }
    let path = [[W - 1, Hh - 1]];
    while (path[path.length - 1].join() !== "0,0") path.push(prev[path[path.length - 1].join()]);
    const L = [];
    walls.forEach((w) => {
      const [x, y, s] = w.split(",");
      const X = +x * cell,
        Y = +y * cell;
      if (s === "r" && !(+x === W - 1 && +y === Hh - 1)) L.push(`M${X + cell} ${Y}v${cell}`);
      if (s === "b") L.push(`M${X} ${Y + cell}h${cell}`);
    });
    const svg = (sol) =>
      `<svg viewBox="-34 -6 ${W * cell + 68} ${Hh * cell + 12}" class="wmaze"><path d="M0 ${cell}V0H${W * cell} M0 ${cell * 2}V${Hh * cell}" stroke="#2B2340" stroke-width="3" fill="none"/><path d="${L.join("")}" stroke="#2B2340" stroke-width="3" stroke-linecap="round" fill="none"/>${sol ? `<path d="M${path.map(([x, y]) => `${x * cell + cell / 2} ${y * cell + cell / 2}`).join(" L")}" stroke="#e0533d" stroke-width="4" fill="none" opacity=".8"/>` : ""}<text x="-17" y="${cell * 1.5 + 8}" text-anchor="middle" font-size="24">${b.from || "🙂"}</text><text x="${W * cell + 17}" y="${Hh * cell - cell / 2 + 8}" text-anchor="middle" font-size="24">${b.to || "⭐"}</text></svg>`;
    h =
      H(
        "Find the way",
        b.inst || "Help them find the way. Draw a line from the start to the end without crossing a wall.",
      ) + svg(false);
    k = svg(true);
    return { h, k };
  },
  wordsearch(b, r, H, i, seed) {
    let h = "",
      k = "";
    const words = b.words.map((w) => w.toUpperCase().replace(/[^A-Z]/g, "")),
      N = Math.max(b.size || 10, ...words.map((w) => w.length + 1)),
      G = Array.from({ length: N }, () => Array(N).fill("")),
      dirs = b.diag
        ? [
            [1, 0],
            [0, 1],
            [1, 1],
          ]
        : [
            [1, 0],
            [0, 1],
          ],
      put = [];
    words.forEach((w) => {
      for (let t = 0; t < 200; t++) {
        const [dx, dy] = dirs[Math.floor(r() * dirs.length)],
          x = Math.floor(r() * (N - (dx ? w.length : 0) + (dx ? 0 : 0))),
          y = Math.floor(r() * (N - (dy ? w.length : 0)));
        if (x < 0 || y < 0) continue;
        let ok = true;
        for (let j = 0; j < w.length; j++) {
          const c = G[y + dy * j]?.[x + dx * j];
          if (c === undefined || (c && c !== w[j])) {
            ok = false;
            break;
          }
        }
        if (!ok) continue;
        for (let j = 0; j < w.length; j++) G[y + dy * j][x + dx * j] = w[j];
        put.push({ w, x, y, dx, dy });
        break;
      }
    });
    const AB = "ABCDEFGHIJKLMNOPRSTUVWY",
      fillG = G.map((row) => row.map((c) => c || AB[Math.floor(r() * AB.length)])),
      on = new Set();
    put.forEach((p) => {
      for (let j = 0; j < p.w.length; j++) on.add(`${p.x + p.dx * j},${p.y + p.dy * j}`);
    });
    const grid = (key) =>
      `<table class="wgrid">${fillG.map((row, y) => `<tr>${row.map((c, x) => `<td${key && on.has(`${x},${y}`) ? ' class="won"' : ""}>${c}</td>`).join("")}</tr>`).join("")}</table>`;
    h =
      H(
        "Word search",
        `Find these ${put.length} words. They go ${b.diag ? "across, down or slanting" : "across or down"}.`,
      ) +
      `<div class="wws">${grid(false)}<div class="wbank wcol">${put.map((p) => `<span>☐ ${p.w}</span>`).join("")}</div></div>`;
    k = grid(true);
    return { h, k };
  },
  crossword(b, r, H, i, seed) {
    let h = "",
      k = "";
    const E = b.clues
        .map(([a, c]) => ({ a: a.toUpperCase().replace(/[^A-Z]/g, ""), c }))
        .sort((x, y) => y.a.length - x.a.length),
      M = new Map(),
      pl = [],
      at = (x, y) => M.get(x + "," + y);
    const fits = (w, x, y, d) => {
      let cross = 0;
      for (let j = 0; j < w.length; j++) {
        const X = x + (d ? 0 : j),
          Y = y + (d ? j : 0),
          c = at(X, Y);
        if (c && c !== w[j]) return -1;
        if (c) cross++;
        else {
          const n1 = d ? at(X - 1, Y) : at(X, Y - 1),
            n2 = d ? at(X + 1, Y) : at(X, Y + 1);
          if (n1 || n2) return -1;
        }
      }
      const bx = d ? at(x, y - 1) : at(x - 1, y),
        ax = d ? at(x, y + w.length) : at(x + w.length, y);
      if (bx || ax) return -1;
      return cross;
    };
    const place = (w, x, y, d, clue) => {
      for (let j = 0; j < w.length; j++) M.set(x + (d ? 0 : j) + "," + (y + (d ? j : 0)), w[j]);
      pl.push({ w, x, y, d, clue });
    };
    E.forEach((e, ei) => {
      if (!ei) {
        place(e.a, 0, 0, 0, e.c);
        return;
      }
      let best = null;
      pl.forEach((p) => {
        for (let i2 = 0; i2 < p.w.length; i2++)
          for (let j = 0; j < e.a.length; j++) {
            if (p.w[i2] !== e.a[j]) continue;
            const d = p.d ? 0 : 1,
              x = p.d ? p.x - j : p.x + i2,
              y = p.d ? p.y + i2 : p.y - j,
              f = fits(e.a, x, y, d);
            if (f > 0 && (!best || f > best.f)) best = { x, y, d, f };
          }
      });
      if (best) place(e.a, best.x, best.y, best.d, e.c);
      else {
        const ys2 = [...M.keys()].map((q) => +q.split(",")[1]),
          xs2 = [...M.keys()].map((q) => +q.split(",")[0]);
        place(e.a, Math.min(...xs2), Math.max(...ys2) + 2, 0, e.c);
      }
    });
    const xs = [...M.keys()].map((s) => +s.split(",")[0]),
      ys = [...M.keys()].map((s) => +s.split(",")[1]),
      x0 = Math.min(...xs),
      y0 = Math.min(...ys),
      X1 = Math.max(...xs),
      Y1 = Math.max(...ys),
      num = {};
    let n = 1;
    pl.slice()
      .sort((a, b2) => a.y - b2.y || a.x - b2.x)
      .forEach((p) => {
        const key = p.x + "," + p.y;
        if (!num[key]) num[key] = n++;
        p.n = num[key];
      });
    const grid = (key) =>
      `<table class="wcw">${Array.from(
        { length: Y1 - y0 + 1 },
        (_, yy) =>
          `<tr>${Array.from({ length: X1 - x0 + 1 }, (_, xx) => {
            const X = xx + x0,
              Y = yy + y0,
              c = at(X, Y);
            return c
              ? `<td class="on">${num[X + "," + Y] ? `<sup>${num[X + "," + Y]}</sup>` : ""}${key ? c : ""}</td>`
              : `<td></td>`;
          }).join("")}</tr>`,
      ).join("")}</table>`;
    const cl = (d) =>
      pl
        .filter((p) => p.d === d)
        .sort((a, b2) => a.n - b2.n)
        .map((p) => `<li><b>${p.n}</b> ${esc(p.clue)} (${p.w.length})</li>`)
        .join("");
    h =
      H("Crossword", "Read each clue and write the answer in the boxes.") +
      `<div class="wws">${grid(false)}<div class="wclues"><b>Across →</b><ol>${cl(0)}</ol><b>Down ↓</b><ol>${cl(1)}</ol></div></div>`;
    k = grid(true);
    return { h, k };
  },
  decode(b, r, H, i, seed) {
    let h = "",
      k = "";
    const msg = b.msg.toUpperCase(),
      SY = [
        "🍎",
        "🌙",
        "⭐",
        "🐟",
        "🌸",
        "🔺",
        "🔵",
        "🍃",
        "🐞",
        "☀️",
        "🪁",
        "🥭",
        "🐘",
        "🌈",
        "🦋",
        "🍌",
        "🚲",
        "🎈",
        "🐢",
        "🌻",
        "🪔",
        "🐝",
        "🍇",
        "🦚",
        "🧩",
        "🎵",
      ],
      L = [...new Set(msg.replace(/[^A-Z]/g, ""))],
      map = Object.fromEntries(wsShuf(L, r).map((c, j) => [c, SY[j % SY.length]]));
    h =
      H("Secret code", "Use the code to find the hidden message. Write a letter under each picture.") +
      `<div class="wcode">${Object.entries(map)
        .sort()
        .map(([c, s]) => `<span>${s} = ${c}</span>`)
        .join("")}</div><div class="wmsg">${msg
        .split(" ")
        .map(
          (w) =>
            `<span class="wword">${[...w].map((c) => (map[c] ? `<span class="wch"><span>${map[c]}</span><i></i></span>` : `<span class="wch">${c}</span>`)).join("")}</span>`,
        )
        .join("")}</div>`;
    k = esc(b.msg);
    return { h, k };
  },
  dots(b, r, H, i, seed) {
    let h = "",
      k = "";
    const P = WDOTS[b.shape] || WDOTS.star,
      svg = (line) =>
        `<svg viewBox="0 0 300 300" class="wdots">${line ? `<path d="M${P.map((p) => p.join(" ")).join(" L")} Z" stroke="#e0533d" stroke-width="3" fill="none"/>` : ""}${P.map((p, j) => `<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="#2B2340"/><text x="${p[0] + 8}" y="${p[1] - 8}" font-size="15" font-weight="700">${j + 1}</text>`).join("")}</svg>`;
    h =
      H("Dot to dot", b.inst || "Join the dots from 1 in order, then colour it in.") +
      `<div class="wlab">${svg(false)}<div class="wq">${esc(b.ask || "What did you draw?")}<div class="wline"></div></div></div>`;
    k = svg(true);
    return { h, k };
  },
  sequence(b, r, H, i, seed) {
    let h = "",
      k = "";
    const S = wsShuf(
      b.steps.map((s, j) => ({ ...s, j })),
      r,
    );
    h =
      H("What happens first?", "Write 1, 2, 3… in the circles to put the pictures in order.") +
      `<div class="wseq">${S.map((s) => `<div class="wframe"><span class="wnum"></span>${wIc(s)}<div>${esc(s.t)}</div></div>`).join("")}</div>`;
    k = S.map((s) => `${s.j + 1}. ${esc(s.t)}`).join("<br>");
    return { h, k };
  },
  draw(b, r, H, i, seed) {
    let h = "",
      k = "";
    const fr = b.frame || "box";
    h =
      H(b.title || "Draw it", b.inst || "") +
      (fr === "comic"
        ? `<div class="wcomic">${(b.panels || ["", "", ""]).map((p) => `<div class="wpanel"><span class="wbub">${esc(p)}</span></div>`).join("")}</div>`
        : fr === "postcard"
          ? `<div class="wpost"><div class="wpic"></div><div class="wlines"><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div></div></div>`
          : `<div class="wbox" style="height:${Math.min(b.h || 230, 240)}px">${b.ic ? `<span class="wwm">${b.ic}</span>` : ""}</div>`) +
      (b.lines ? Array.from({ length: b.lines }, () => `<div class="wline"></div>`).join("") : "");
    return { h, k };
  },
  table(b, r, H, i, seed) {
    let h = "",
      k = "";
    h =
      H("Find out and fill in", b.inst || "") +
      `<table class="wtab"><tr>${b.cols.map((c) => `<th>${esc(c)}</th>`).join("")}</tr>${(b.rows || Array(5).fill(null)).map((rw) => `<tr>${b.cols.map((_, j) => `<td>${rw && rw[j] != null ? esc(rw[j]) : ""}</td>`).join("")}</tr>`).join("")}</table>`;
    return { h, k };
  },
  board(b, r, H, i, seed) {
    let h = "",
      k = "";
    const sq = b.squares,
      cols = 6,
      rows = Math.ceil(sq.length / cols);
    h =
      H(
        "Board game",
        b.inst || "Play with a dice and a counter each. Do what the square says. First to the end wins!",
      ) +
      `<table class="wboard">${Array.from({ length: rows }, (_, y) => {
        const row = Array.from({ length: cols }, (_, x) => {
          const j = y * cols + (y % 2 ? cols - 1 - x : x);
          return sq[j] != null ? `<td><sup>${j + 1}</sup>${esc(sq[j])}</td>` : `<td class="wempty"></td>`;
        });
        return `<tr>${row.join("")}</tr>`;
      })
        .reverse()
        .join("")}</table>`;
    return { h, k };
  },
  numberline(b, r, H, i, seed) {
    let h = "",
      k = "";
    const a = b.from || 0,
      z = b.to || 20,
      st = b.step || 1,
      n = Math.round((z - a) / st);
    h =
      H("Number line", b.inst || "") +
      `<svg viewBox="-10 0 ${n * 30 + 20} 60" class="wnl"><path d="M0 30 H${n * 30}" stroke="#2B2340" stroke-width="3"/>${Array.from({ length: n + 1 }, (_, j) => `<path d="M${j * 30} 22 V38" stroke="#2B2340" stroke-width="2"/>${(b.show || []).includes(a + j * st) || !b.show ? `<text x="${j * 30}" y="55" text-anchor="middle" font-size="12">${a + j * st}</text>` : ""}`).join("")}</svg>${(b.qs || []).map((q) => `<div class="wline">${esc(q)}</div>`).join("")}`;
    return { h, k };
  },
  clocks(b, r, H, i, seed) {
    let h = "",
      k = "";
    const face = (t) => {
      const [hh, mm] = t.split(":").map(Number),
        ha = ((hh % 12) + mm / 60) * 30,
        ma = mm * 6;
      return `<svg viewBox="0 0 120 120" class="wclock"><circle cx="60" cy="60" r="55" fill="#fff" stroke="#2B2340" stroke-width="3"/>${Array.from({ length: 12 }, (_, j) => `<text x="${60 + 43 * Math.sin(((j + 1) * Math.PI) / 6)}" y="${64 - 43 * Math.cos(((j + 1) * Math.PI) / 6)}" text-anchor="middle" font-size="12">${j + 1}</text>`).join("")}${b.draw ? "" : `<path d="M60 60 L${60 + 28 * Math.sin((ha * Math.PI) / 180)} ${60 - 28 * Math.cos((ha * Math.PI) / 180)}" stroke="#2B2340" stroke-width="5" stroke-linecap="round"/><path d="M60 60 L${60 + 42 * Math.sin((ma * Math.PI) / 180)} ${60 - 42 * Math.cos((ma * Math.PI) / 180)}" stroke="#e0533d" stroke-width="3" stroke-linecap="round"/>`}<circle cx="60" cy="60" r="4"/></svg>`;
    };
    h =
      H(b.draw ? "Draw the hands" : "What time is it?", b.inst || "") +
      `<div class="wclocks">${b.times.map((t) => `<div>${face(t)}<div class="wline">${b.draw ? esc(t) : ""}</div></div>`).join("")}</div>`;
    k = b.draw ? "" : b.times.join(", ");
    return { h, k };
  },
  talk(b, r, H, i, seed) {
    let h = "",
      k = "";
    h =
      H("Think and talk", b.inst || "Talk about these with a grown-up. You can write or draw your answer.") +
      `<ul class="wtalk">${b.qs.map((q) => `<li>${esc(q)}</li>`).join("")}</ul>`;
    return { h, k };
  },
};
function wsBasicBlock(b, seed, i) {
  const r = wsRng(seed + "|" + i),
    H = (t, inst) =>
      `<div class="wbh"><span class="wbn">${i + 1}</span><div><b>${esc(b.title || t)}</b>${b.inst || inst ? `<div class="winst">${esc(b.inst || inst)}</div>` : ""}</div></div>`;
  const f = WS_BASIC[b.type];
  return f ? f(b, r, H, i, seed) : { h: "", k: "" };
}
function wsBlock(b, seed, i) {
  const H = (t) => `<div class="wbh"><span class="wbn">${i + 1}</span><div><b>${esc(b.title || t)}</b></div></div>`;
  if (b.type === "rules")
    return {
      h:
        H("How to play") +
        `<ol class="wrules">${b.items.map((r) => `<li>${esc(r)}</li>`).join("")}</ol>${b.need.length ? `<div class="winst">You need: ${esc(b.need.join(", "))}</div>` : ""}`,
      k: "",
    };
  if (b.type === "cards")
    return {
      h:
        H("Cut out the cards") +
        `<div class="wcards">${b.cards.map((c) => `<div class="wcard${c.job ? " job" : ""}"><span>${esc(c.front)}</span>${c.back ? `<small>${esc(c.back)}</small>` : ""}</div>`).join("")}</div>`,
      k: "",
    };
  return wsBasicBlock(b, seed, i);
}
function wsSinglePage(ws, u) {
  const parts = ws.blocks.map((b, i) => wsBlock(b, ws.id, i)),
    keys = parts
      .map((p, i) =>
        p.k ? `<div class="wk"><b>${i + 1}. ${esc(ws.blocks[i].title || "")}</b><div>${p.k}</div></div>` : "",
      )
      .join("");
  const tag = `${BOARDN[u.board] || BNAME[u.board] || "DeepKids"} · Class ${u.level} · ${esc(SUBJ[u.subj] || "")}`,
    cs = getComputedStyle(document.documentElement),
    vars = [
      "--aqua",
      "--gum",
      "--tang",
      "--forest",
      "--peri",
      "--sun",
      "--leaf",
      "--sky",
      "--pist",
      "--teal",
      "--grape",
      "--tomato",
      "--ink",
      "--muted",
      "--surface",
      "--line",
    ]
      .map((v) => `${v}:${cs.getPropertyValue(v).trim() || "#8E8DD8"}`)
      .join(";");
  const css = `:root{${vars}}@page{size:A4;margin:11mm}*{box-sizing:border-box}body{margin:0;font:15px/1.45 "Trebuchet MS","Segoe UI",system-ui,sans-serif;color:#2B2340}.wpg{max-width:190mm;margin:0 auto}.whd{display:flex;gap:12px;align-items:center;border-bottom:3px solid #2B2340;padding-bottom:8px;margin-bottom:10px}.whd svg{width:54px;height:54px;flex:none}.whd h1{font-size:24px;margin:0;line-height:1.15}.wtag{font-size:11.5px;color:#6b6380}.wname{display:flex;gap:16px;font-size:13px;margin:4px 0 10px}.wname span{flex:1;border-bottom:1.5px solid #888;padding-bottom:2px}.wintro{background:#fff6d9;border-radius:12px;padding:8px 12px;font-size:14px;margin-bottom:10px}.wb{border:2px solid #e6dfd2;border-radius:16px;padding:8px 12px;margin:8px 0;break-inside:avoid}.wbh{display:flex;gap:8px;align-items:flex-start;margin-bottom:6px}.wbn{flex:none;width:26px;height:26px;border-radius:50%;background:#2B2340;color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px}.wbh b{font-size:17px}.winst{font-size:13px;color:#5d5670}.wic{font-size:22px;margin-right:6px;vertical-align:middle}
   .wmatch{width:100%;border-collapse:separate;border-spacing:0 3px}.wmatch td{padding:4px 6px;font-size:15px}.wl{text-align:left;width:42%}.wr{width:42%}.wgap{width:16%}.wdot{display:inline-block;width:12px;height:12px;border-radius:50%;background:#2B2340;margin:0 8px;vertical-align:middle}.wcell{display:flex;align-items:center;justify-content:space-between;gap:6px}.wr .wcell{justify-content:flex-start}
   .wcirc{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:6px 0}.wq{font-weight:700;min-width:150px}.wopts{display:flex;gap:10px;flex-wrap:wrap}.wopt{border:1.5px dashed #bbb;border-radius:12px;padding:4px 10px}
   .wbank{display:flex;flex-wrap:wrap;gap:6px;border:2px dashed #c9b99a;border-radius:12px;padding:6px 8px;margin:4px 0 8px}.wbank span{background:#f4eee4;border-radius:8px;padding:2px 8px;font-weight:700}.wbank.wcol{flex-direction:column;align-self:flex-start}.wblank{display:inline-block;min-width:110px;border-bottom:2px solid #555;margin:0 4px}.wfill li{margin:8px 0}
   .wbaskets{display:flex;gap:10px}.wbasket{flex:1;min-height:150px;border:2.5px solid #2B2340;border-radius:4px 4px 22px 22px;padding:6px;text-align:center;background:repeating-linear-gradient(135deg,#fffaf0 0 10px,#fff 10px 20px)}.wcut{margin-top:12px;border-top:2px dashed #999;padding-top:10px;display:flex;flex-wrap:wrap;gap:8px;position:relative}.wsc{position:absolute;top:-14px;left:-4px;background:#fff;font-size:18px}.wcard{border:2px dashed #999;padding:8px 10px;border-radius:8px;min-width:90px;text-align:center}
   .wlab{display:grid;grid-template-columns:1.1fr 1fr;gap:12px;align-items:center}.wdiag{width:100%;max-height:300px}.wdots{width:100%;max-height:220px}.wline{border-bottom:1.5px solid #999;height:30px;margin:4px 0;font-size:14px;padding-top:6px}
   .wmaze{width:100%;max-height:330px}.wgrid,.wcw{border-collapse:collapse}.wgrid td{width:28px;height:28px;text-align:center;font-weight:700;font-size:16px;border:1px solid #ddd;font-family:monospace}.wgrid td.won{background:#ffe08a}.wws{display:flex;gap:16px;flex-wrap:wrap;align-items:flex-start}
   .wcw td{width:30px;height:30px;padding:0}.wcw td.on{border:2px solid #2B2340;position:relative;text-align:center;font-weight:700}.wcw sup{position:absolute;top:0;left:1px;font-size:8px;line-height:1;font-weight:400}.wcw td.on{font-size:15px;padding-top:4px}.wclues{flex:1;min-width:220px;font-size:13.5px}.wclues ol{list-style:none;padding:0;margin:4px 0 10px}
   .wcode{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:16px;margin-bottom:10px}.wmsg{display:flex;flex-wrap:wrap;gap:16px}.wword{display:flex;gap:4px}.wch{display:flex;flex-direction:column;align-items:center;font-size:22px}.wch i{display:block;width:26px;height:26px;border-bottom:2px solid #333}
   .wseq{display:grid;grid-template-columns:repeat(${Math.min(4, 4)},1fr);gap:8px}.wframe{border:2px solid #2B2340;border-radius:10px;padding:8px;min-height:120px;position:relative;font-size:13px;text-align:center}.wframe .wic{display:block;font-size:34px;margin:10px 0}.wnum{position:absolute;top:6px;left:6px;width:26px;height:26px;border:2px solid #2B2340;border-radius:50%}
   .wbox{border:2.5px solid #2B2340;border-radius:14px;position:relative}.wwm{position:absolute;right:10px;bottom:6px;font-size:40px;opacity:.25}.wcomic{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.wpanel{border:2.5px solid #2B2340;height:200px;position:relative}.wbub{position:absolute;top:8px;left:8px;right:30px;border:2px solid #2B2340;border-radius:16px;padding:4px 8px;min-height:40px;font-size:12px;background:#fff}
   .wpost{display:grid;grid-template-columns:1fr 1fr;gap:10px;border:2.5px solid #2B2340;padding:10px;border-radius:6px}.wpic{border:2px dashed #aaa;min-height:180px}
   .wtab{width:100%;border-collapse:collapse}.wtab th,.wtab td{border:1.5px solid #555;padding:8px;height:36px;text-align:left}.wtab th{background:#f4eee4}
   .wboard{width:100%;border-collapse:collapse;table-layout:fixed}.wrules{margin:4px 0 0 18px;font-size:13px;line-height:1.5}.wcards{display:grid;grid-template-columns:repeat(4,1fr);gap:0}.wcard{border:1.5px dashed #2B2340;height:92px;padding:8px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;font:600 13px/1.25 inherit;break-inside:avoid}.wcard small{font-weight:400;font-size:10px;color:#666;margin-top:6px;transform:rotate(180deg)}.wcard.job{background:var(--sun);font-size:15px}.wboard td{border:2px solid #2B2340;height:78px;padding:4px;font-size:11.5px;vertical-align:top;position:relative}.wboard sup{font-weight:700;font-size:12px;display:block}.wboard td.wempty{border:none}
   .wnl{width:100%}.wclocks{display:flex;gap:16px;flex-wrap:wrap}.wclocks>div{width:130px;text-align:center}.wclock{width:120px}.wtalk li{margin:6px 0}
   .wfoot{margin-top:12px;font-size:11px;color:#8a8399;display:flex;justify-content:space-between;border-top:1px solid #ddd;padding-top:6px}.wkey{break-before:page}.wk{margin:8px 0;font-size:13.5px}.wk .wgrid td,.wk .wcw td{width:22px;height:22px;font-size:12px}.wk svg{max-height:220px;width:auto;max-width:100%}
   .wstars{font-size:20px;letter-spacing:4px}@media screen{body{background:#eee;padding:10px}.wpg{background:#fff;padding:12mm;box-shadow:0 2px 10px rgba(0,0,0,.15)}.wkey{margin-top:16px}}`;
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(ws.title)} · DeepKids worksheet</title><style>${FSVARS}${css}</style></head><body>
   <div class="wpg"><div class="whd">${sblob(u.subj, "happy", "", 'width="54" height="54"')}<div style="flex:1"><div class="wtag">${TWN()[(ws.id || "").split("|")[0]] ? `DeepKids · ${esc(TWN()[ws.id.split("|")[0]].title)} · ${PLN[ws.lvl || "core"]}` : `${tag} · ${esc(chT(u))}`}</div><h1>${esc(ws.title)}</h1></div><div class="wstars" title="How did it go?">☆☆☆</div></div>
   <div class="wname"><span>Name:</span><span>Date:</span></div>${ws.intro ? `<div class="wintro">${esc(ws.intro)}</div>` : ""}
   ${parts.map((p) => `<div class="wb">${p.h}</div>`).join("")}
   <div class="wfoot"><span>DeepKids · made for learning at home</span><span>About ${ws.mins || 20} minutes</span></div></div>
   ${keys ? `<div class="wpg wkey"><div class="whd"><div style="flex:1"><div class="wtag">For the grown-up</div><h1>Answers: ${esc(ws.title)}</h1></div></div>${keys}${ws.tip ? `<p class="wintro"><b>Tip:</b> ${esc(ws.tip)}</p>` : ""}</div>` : ""}</body></html>`;
}
function wsPage(ws, u) {
  return ws.pages ? wsBook(ws, u) : wsSinglePage(ws, u);
}
/* the list on each chapter: our own sheets, then curated ones from open sources */
function wsOf(u) {
  return topicsOf(u).flatMap((t) => ((DATA.tws || {})[t] || []).map((w) => ({ ...w, topic: t })));
}
const WSKIND = {
  book: "Mission book",
  play: "Picture puzzle",
  make: "Make and do",
  game: "Game sheet",
  think: "Think deeper",
};
function printSheetsOwn(u) {
  const R = wsRank(u),
    C = wsCur(u);
  if (!R.length && !C.length) return "";
  const p = profOf(u.subj),
    mine = R.filter((x) => (x.w.lvl || "core") === p.lvl),
    rest = R.filter((x) => (x.w.lvl || "core") !== p.lvl);
  const row = (x) =>
    `<div class="pws"><div style="min-width:0;flex:1"><span class="eyebrow">${PLN[x.w.lvl || "core"]} · ${esc(WSKIND[x.w.kind] || "Worksheet")} · ${x.w.pages ? `${x.w.pages.filter((p) => p.station).length} stations · ${esc(x.w.hours || "")}` : `≈ ${x.w.mins || 20} min`}</span><b>${esc(x.w.title)}</b><p class="xs muted">${esc(x.w.blurb || "")}</p></div><div class="col" style="gap:6px"><button class="btn sm accent" data-act="wsprint" data-k="${u.k}" data-i="${x.i}">Print</button><button class="link xs" data-act="wsview" data-k="${u.k}" data-i="${x.i}">Preview</button></div></div>`;
  const topics = [...new Set(R.map((x) => x.w.topic))].map((t) => TWN()[t]?.title).filter(Boolean);
  return `<section class="card"><div class="sech"><b class="h5">🖨️ Printable worksheets</b><span class="pill">${R.length}</span></div><p class="xs muted">About ${esc(topics.join(", "))}. No textbook needed. Each prints on A4 with an answer page for you.</p>
   ${mine.length ? `<span class="eyebrow">Best for ${esc(S.child || "your child")} · ${PLN[p.lvl]} · ${PDN[p.depth]}</span>${mine.map(row).join("")}` : ""}
   ${rest.length ? `<details${mine.length ? "" : " open"}><summary class="sm"><b>Other levels (${rest.length})</b></summary>${rest.map(row).join("")}</details>` : ""}
   ${C.length ? `<span class="eyebrow mt6">Also from official sources</span>${C.map((c) => `<div class="pws"><div style="min-width:0;flex:1"><b>${esc(c.title)}</b><p class="xs muted">${esc(c.src)}</p></div><a class="btn sm soft" href="${esc(c.url)}" target="_blank" rel="noopener">Open</a></div>`).join("")}` : ""}</section>`;
}
function printSheets(u) {
  const h = printSheetsOwn(u),
    R = curatedFor(u);
  if (!R.length) return h;
  const row = (r) =>
    `<a class="res" href="${esc(r.url)}" target="_blank" rel="noopener"><div style="min-width:0"><span class="eyebrow">${esc(CURT[r.type] || r.type)} · ${esc(r.source)} · ages ${r.ages[0]}–${r.ages[1]}${r.access !== "free" ? " · free account" : ""}</span><b>${esc(r.title)}</b><p class="xs">${esc(r.desc)}</p>${r.how ? `<p class="xs muted">${esc(r.how)}</p>` : ""}</div><span class="xs">open ↗</span></a>`;
  return (
    h +
    `<section class="card" style="gap:0"><div class="sech"><b class="h5">⭐ The best from elsewhere</b><span class="pill">${R.length}</span></div><p class="xs muted" style="margin-bottom:6px">Free worksheets, hands-on activities, stories and lessons we checked and picked for this topic, best fit for ${esc(S.child || "your child")}'s age first.</p>${R.slice(0, 6).map(row).join("")}${R.length > 6 ? `<details><summary class="sm"><b>${R.length - 6} more</b></summary>${R.slice(6).map(row).join("")}</details>` : ""}</section>`
  );
}
function wsViewSheet() {
  const P = ui.sheet,
    u = unitByK(P.k),
    w = P.game ? gameSheet(u) : wsOf(u)[P.i];
  setSheetTitle(w ? w.title : "Worksheet");
  if (!w) return `<p class="note">Not found.</p>`;
  return `<div class="row">${P.game ? `<button class="btn accent sm" data-act="cgprint" data-k="${u.k}">🖨️ Print</button>` : `<button class="btn accent sm" data-act="wsprint" data-k="${u.k}" data-i="${P.i}">🖨️ Print</button><button class="btn soft sm" data-act="wssave" data-k="${u.k}" data-i="${P.i}">Save as a file</button>`}</div><iframe class="wsframe" title="Worksheet preview" srcdoc="${esc(wsPage(w, u))}"></iframe>`;
}
/* Waldorf: its own subjects (Main lesson, Hindi, Arts & handwork), shown only to Waldorf families */
const WFS = ["wml", "wart"],
  visSubj = (b) => (b === "waldorf" ? ["wml", "hin", "wart", "sci"] : SUBJ_KEYS.filter((k) => !WFS.includes(k)));
function wfGuideView() {
  const G = DATA.waldorf || {};
  setSheetTitle("Waldorf at home");
  const cls = S.levels?.wml || 1,
    tbl = (rows, h) =>
      `<table class="wft">${h ? `<tr>${h.map((x) => `<th>${x}</th>`).join("")}</tr>` : ""}${rows.map((r) => `<tr>${r.map((x) => `<td>${esc(x)}</td>`).join("")}</tr>`).join("")}</table>`;
  return `<p>${esc(G.intro || "")}</p>
   <section class="card"><b class="h5">What matters most</b>${(G.principles || []).map(([t, d]) => `<p class="sm"><b>${esc(t)}.</b> ${esc(d)}</p>`).join("")}</section>
   <section class="card"><b class="h5">A Waldorf day at home</b>${tbl(G.day || [], ["", "Time", "What"])}<p class="xs muted">DeepKids plans the main lesson, Hindi and the arts each day from your Pace settings. Set times in Plan → Plan settings → Day times.</p></section>
   <section class="card"><b class="h5">The week's arts rhythm</b>${tbl(G.week || [])}</section>
   <section class="card"><b class="h5">The year and its festivals</b>${tbl(G.year || [])}<p class="xs muted">Keep a seasonal table: a cloth in the season's colour, and what you find outside.</p></section>
   <section class="card"><b class="h5">What to get</b>${tbl(G.materials || [])}</section>
   <section class="card"><b class="h5">Books</b><p class="sm"><b>For you:</b></p><ul class="sm">${(G.books?.parent || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul>${[1, 2, 3, 4, 5].map((c) => `<details${c === cls ? " open" : ""}><summary class="sm"><b>Class ${c}</b>${c === cls ? " (your class)" : ""}</summary><ul class="sm">${(G.books?.[c] || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul></details>`).join("")}</section>
   <p class="xs muted">${esc(G.schools || "")}</p><p class="xs muted">This plan is written in the spirit of Waldorf education for Indian families. It is not an accredited Steiner curriculum; a trained Waldorf teacher near you can help you go deeper.</p>`;
}
const WKID = (id) => /^(e|a|exp|act)\d+$|^proj$|^st\d+_\d+$/.test(id);
const weekSt = () => S.wk || (S.wk = {});
function fixWork() {
  if (S.work && !Array.isArray(S.work)) {
    const ph = [],
      wk = {};
    Object.entries(S.work).forEach(([k, v]) => {
      if (/^\d+$/.test(k) && v && v.id) ph.push(v);
      else if (k.includes("|") && v && v.st) wk[k] = v;
    });
    S.wk = { ...wk, ...(S.wk || {}) };
    S.work = ph;
  }
}
const wkOf = (k, id) => {
  const w = weekSt()[k + "|" + id];
  if (w) return w;
  const t = S.tasks[k]?.[id];
  return t ? { st: "done", done: t } : null;
};
function wkTitle(u, id, text) {
  if (u.c?.p) {
    const [, x] = pkFind(u, id);
    if (x) return x.title;
  }
  if (id === "proj" && u.c?.proj) return u.c.proj[0];
  const m = /^(exp|act)(\d+)$/.exec(id);
  if (m) {
    const s = (m[1] === "exp" ? u.c?.exp : u.c?.act)?.[+m[2]];
    if (s) return s.split(":")[0].slice(0, 70);
  }
  return text;
}
function workCtl(u, id, text) {
  const w = wkOf(u.k, id),
    st = w?.st === "planned" ? null : w?.st,
    ty = wType(u, id),
    t = esc(wkTitle(u, id, text)),
    a = (to, l, cls) =>
      `<button class="${cls === "link" ? "link xs" : "btn xs " + cls}" data-act="wkst" data-k="${u.k}" data-id="${id}" data-to="${to}" data-t="${t}">${l}</button>`;
  const s = st === "done" ? "done" : st === "started" ? "going" : st === "skip" ? "skip" : "none",
    line =
      st === "done"
        ? `Completed ${fmt(w.done)}${w.started && w.started !== w.done ? ` · started ${fmt(w.started)}` : ""} ✓`
        : st === "started"
          ? `Ongoing · started ${fmt(w.started)}`
          : st === "skip"
            ? "Not doing this"
            : "Not started";
  return `<div class="wkctl ${st || ""}"><span class="xs"><b>${esc(line)}</b>${qTag(ty, u, id, s)}</span><div class="row" style="gap:6px;flex-wrap:wrap">${st === "done" ? a("undo", "Undo", "link") : st === "skip" ? a("none", "Undo", "link") : st === "started" ? a("done", "Mark finished", "accent") + a("none", "Clear", "link") + qCtl(ty, u, id, s) : qCtl(ty, u, id, s) + a("started", "Mark started", "soft") + a("done", "Finished", "accent") + a("skip", "Not doing this", "link")}</div></div>`;
}
function quizBtns(k, n, i, q) {
  const r = S.quiz?.[k + "|" + n]?.[i]?.r,
    b = (v, l) =>
      `<button class="btn xs ${r === v ? (v ? "accent" : "soft") : ""}" aria-pressed="${r === v}" data-act="qz" data-k="${k}" data-n="${n}" data-i="${i}" data-r="${v}" data-q="${esc(q.q)}" data-a="${esc(q.a)}">${l}</button>`;
  return `<div class="row" style="gap:6px;margin:4px 0 8px">${b(1, "Got it")}${b(0, "Not yet")}</div>`;
}
const padKey = (p) => "dk-pad-" + (ACC || "guest") + "-" + p;
function ansHtml(it, v, pad) {
  try {
    return ansHtml_(it, v, pad);
  } catch (e) {
    return `<p class="sm">${esc(typeof v === "object" ? JSON.stringify(v) : String(v))}</p>`;
  }
}
function ansHtml_(it, v, pad) {
  const no = `<p class="xs muted">Not answered</p>`,
    ok = (b) => (b ? ` <span class="fok">✓</span>` : ` <span class="fno">✗</span>`);
  if (it.t === "draw") {
    const im = pad && lsGet(padKey(pad));
    return im ? `<img class="fimg" src="${im}" alt="Drawing">` : v ? `<p class="sm">Drawn on paper ✓</p>` : no;
  }
  if (v === undefined || v === "" || (typeof v === "object" && !Object.keys(v).length)) return no;
  if (it.t === "mcq")
    return `<p class="sm"><b>${esc(it.opts[v] ?? "")}</b>${ok(v === it.a)}${v !== it.a ? ` <span class="xs muted">Ours: ${esc(it.opts[it.a])}</span>` : ""}</p>`;
  if (it.t === "fill")
    return `<p class="sm"><b>${[]
      .concat(v)
      .map((x) => esc(x || "—"))
      .join(" · ")}</b> <span class="xs muted">Ours: ${esc(it.a.join(" · "))}</span></p>`;
  if (it.t === "write") return `<p class="sm fans">${esc(v).replace(/\n/g, "<br>")}</p>`;
  if (it.t === "table")
    return `<table class="ftab"><tr>${it.cols.map((c) => `<th>${esc(c)}</th>`).join("")}</tr>${Array.from({ length: it.rows }, (_, r) => `<tr>${it.cols.map((_, ci) => `<td>${esc(v[r + "." + ci] ?? (ci === 0 && it.prefill ? it.prefill[r] || "" : ""))}</td>`).join("")}</tr>`).join("")}</table>`;
  if (it.t === "sort")
    return `<ul class="sm">${it.cats
      .map(
        (c, ci) =>
          `<li><b>${esc(c)}:</b> ${
            it.items
              .filter((z) => v[z] === ci)
              .map(esc)
              .join(", ") || "—"
          }</li>`,
      )
      .join("")}</ul>`;
  if (it.t === "match")
    return `<ul class="sm">${it.pairs.map(([l, r]) => `<li>${esc(l)} → <b>${esc(v[l] ?? "—")}</b>${v[l] !== undefined ? ok(v[l] === r) : ""}</li>`).join("")}</ul>`;
  return `<p class="sm">${esc(JSON.stringify(v))}</p>`;
}
function wsQuestion(k, id, it, qn) {
  const v = answerOf(k, id);
  let b = "";
  if (it.t === "mcq")
    b = `<div class="col" style="gap:8px">${it.opts.map((o, oi) => `<button class="opt ${v === undefined ? "" : oi === it.a ? "right" : oi === v ? "wrong" : ""}" data-act="mcq" data-k="${k}" data-id="${id}" data-o="${oi}" data-a="${it.a}" ${v !== undefined ? "disabled" : ""}>${esc(o)}</button>`).join("")}</div>${v !== undefined ? `<div class="row sm"><span>${v === it.a ? "Right." : "The green one is our answer. Talk about why."}</span><button class="link sm" data-act="mcqreset" data-k="${k}" data-id="${id}">Try again</button></div>` : ""}`;
  else if (it.t === "fill")
    b = `<div class="col" style="gap:8px">${it.a.map((_, bi) => `<input class="inp" id="f-${k}-${id}-${bi}" data-ans="${k}|${id}|${bi}" placeholder="Blank ${bi + 1}" value="${esc((v || [])[bi] || "")}">`).join("")}</div><div class="row"><button class="btn xs" data-act="checkfill" data-k="${k}" data-id="${id}" data-a="${esc(JSON.stringify(it.a))}">Check</button><button class="link sm" data-act="showfill" data-a="${esc(it.a.join(" · "))}">Show answers</button></div>`;
  else if (it.t === "write")
    b = `<textarea class="inp" id="w-${k}-${id}" data-ans="${k}|${id}" rows="${it.lines || 3}" placeholder="Write here">${esc(v || "")}</textarea>`;
  else if (it.t === "table") {
    const vv = v || {};
    b = `<div class="grid"><table><tr>${it.cols.map((c) => `<th>${esc(c)}</th>`).join("")}</tr>${Array.from({ length: it.rows }, (_, r) => `<tr>${it.cols.map((_, ci) => `<td><input id="t-${k}-${id}-${r}-${ci}" data-ans="${k}|${id}|${r}.${ci}" value="${esc(vv[r + "." + ci] ?? (ci === 0 && it.prefill ? it.prefill[r] || "" : ""))}" aria-label="${esc(it.cols[ci])}, row ${r + 1}"></td>`).join("")}</tr>`).join("")}</table></div>`;
  } else if (it.t === "draw")
    b = `<canvas class="pad" data-pad="${k}|${id}"></canvas><div class="row"><button class="link sm" data-act="clearpad" data-pad="${k}|${id}">Clear</button><button class="btn xs ${v ? "soft" : ""}" data-act="drew" data-k="${k}" data-id="${id}">${v ? "Drawn ✓" : "Drawn on paper"}</button></div>`;
  else if (it.t === "sort") {
    const vv = v || {},
      sel = ui.sel[k + id];
    b = `<div class="pool">${
      it.items
        .filter((z) => vv[z] === undefined)
        .map(
          (z) =>
            `<button class="token ${sel === z ? "sel" : ""}" data-act="tok" data-k="${k}" data-id="${id}" data-x="${esc(z)}">${esc(z)}</button>`,
        )
        .join("") || `<span class="sm">All sorted. Could any go in two boxes?</span>`
    }</div><div class="buckets">${it.cats
      .map(
        (c, ci) =>
          `<div class="bucket" data-act="bucket" data-k="${k}" data-id="${id}" data-c="${ci}"><b>${esc(c)}</b>${it.items
            .filter((z) => vv[z] === ci)
            .map(
              (z) =>
                `<button class="token" data-act="untok" data-k="${k}" data-id="${id}" data-x="${esc(z)}">${esc(z)} ×</button>`,
            )
            .join("")}</div>`,
      )
      .join(
        "",
      )}</div><p class="xs muted">${sel ? `Now tap a box for “${esc(sel)}”.` : "Tap a word, then tap its box."}</p>`;
  } else if (it.t === "match") {
    const vv = v || {},
      sel = ui.sel[k + id],
      rights = it.pairs
        .map((p) => p[1])
        .slice()
        .sort();
    b = `<div class="match"><div class="col" style="gap:6px">${it.pairs.map(([l]) => `<button class="mitem ${vv[l] !== undefined ? "paired" : sel === l ? "sel" : ""}" data-act="mleft" data-k="${k}" data-id="${id}" data-x="${esc(l)}">${esc(l)}${vv[l] !== undefined ? " → " + esc(vv[l]) : ""}</button>`).join("")}</div><div class="col" style="gap:6px">${rights.map((r) => `<button class="mitem ${Object.values(vv).includes(r) ? "paired" : ""}" data-act="mright" data-k="${k}" data-id="${id}" data-x="${esc(r)}">${esc(r)}</button>`).join("")}</div></div>${Object.keys(vv).length === it.pairs.length ? `<div class="row sm"><span>${it.pairs.filter(([l, r]) => vv[l] === r).length} of ${it.pairs.length} match ours.</span><button class="link sm" data-act="mreset" data-k="${k}" data-id="${id}">Try again</button></div>` : `<p class="xs muted">Tap a word on the left, then its match.</p>`}`;
  }
  // once a choice is made, right or wrong, say the answer and why
  const why =
    it.t === "mcq" && v !== undefined
      ? `<p class="sm qwhy"><b>${v === it.a ? "✓ Right." : `Not quite. The answer: ${esc(it.opts[it.a])}.`}</b>${it.why ? ` ${esc(it.why)}` : ""}</p>`
      : "";
  return `<div class="wq"><div class="p">${qn}. ${esc(it.p)}</div>${b}${why}</div>`;
}
function wsItem(k, id, it, qn) {
  if (it.t !== "forces") {
    let h = wsQuestion(k, id, it, qn);
    if (it.t === "draw" && SAMPLE)
      h = h.replace(
        /<\/div>\s*$/,
        `<button class="link sm" data-act="aidraw" data-k="${k}" data-id="${id}">✦ Check my drawing (uses AI)</button>${ui.aires?.[k + id] ? `<p class="sm note">${esc(ui.aires[k + id])}</p>` : ""}</div>`,
      );
    return h;
  }
  const v = answerOf(k, id) || { fs: [] },
    fs = v.fs || [],
    sel = ui.fsel?.[k + id] || it.options[0],
    res = v.checked ? forcesCheck(it, fs) : null;
  return `<div class="wsq"><span class="eyebrow">Question ${qn} · force diagram</span><p><b>${esc(it.p)}</b></p>${forceSvg(it.obj, fs)}
   <div class="row" style="flex-wrap:wrap;gap:6px"><select class="inp" style="width:auto" data-fsel="1" data-fk="${k}" data-fid="${id}">${it.options.map((o) => `<option ${o === sel ? "selected" : ""}>${esc(o)}</option>`).join("")}</select>${Object.entries(
     FDIR,
   )
     .map(
       ([d, a]) =>
         `<button class="btn xs soft" aria-label="${esc(sel)} ${d}" data-act="fadd" data-k="${k}" data-id="${id}" data-dir="${d}">${a}</button>`,
     )
     .join("")}</div>
   ${fs.length ? `<div class="row chips" style="flex-wrap:wrap">${fs.map((f, i) => `<button class="chip" data-act="fdel" data-k="${k}" data-id="${id}" data-i="${i}">${esc(f.name)} ${FDIR[f.dir]} ✕</button>`).join("")}</div>` : `<p class="xs muted">Choose a force, then tap the way it pushes or pulls. Add every force you think acts on it.</p>`}
   <div class="row"><button class="btn xs" data-act="fcheck" data-k="${k}" data-id="${id}" ${fs.length ? "" : "disabled"}>Check</button>${v.checked && !res.ok ? `<button class="link sm" data-act="fshow" data-k="${k}" data-id="${id}">Show our answer</button>` : ""}</div>
   ${res ? `<div class="sm ${res.ok ? "good" : "note"}">${res.ok ? "All right! Every force and direction matches." : [res.right.length ? `✓ Right: ${res.right.map((f) => f.name).join(", ")}.` : "", res.wrongDir.length ? `↺ Right force, wrong direction: ${res.wrongDir.map((f) => f.name).join(", ")}.` : "", res.extra.length ? `✕ Not acting here: ${res.extra.map((f) => f.name).join(", ")}.` : "", res.missing.length ? `… ${res.missing.length} force${res.missing.length > 1 ? "s" : ""} still missing.` : ""].filter(Boolean).join(" ")}</div>` : ""}
   ${v.shown ? `<p class="xs"><b>Our answer:</b> ${it.a.map((f) => `${esc(f.name)} ${FDIR[f.dir]}`).join(", ")}</p>` : ""}</div>`;
}
function wsSheet() {
  const u = unitBy(ui.sheet.k);
  if (!u) return "";
  const wid = ui.sheet.w,
    pw = wid && u.c?.p?.worksheets?.find((w) => w.id === wid),
    W = pw ? pw.sections : u.c.x.wsd,
    k = pw ? u.k + "#" + wid : u.k,
    si = Math.min(ui.wsec[k] || 0, W.length - 1);
  setSheetTitle((pw ? pw.title : "Worksheet") + " · " + u.title);
  let qn = W.slice(0, si).reduce((a, s) => a + s[1].length, 0);
  const [title, items] = W[si];
  return `<div class="segs ${subjClass(u.subj)}">${W.map((_, i) => `<i class="${i < si ? "ok" : i === si ? "on" : ""}"></i>`).join("")}</div><section class="card"><span class="eyebrow">${pw ? TIER[pw.tier] + " · " : ""}Section ${si + 1} of ${W.length}</span><h2 class="fs6">${esc(title.replace(/^[A-Z]\. /, ""))}</h2>${items.map((it, ii) => wsItem(k, si + "-" + ii, it, ++qn)).join("")}</section>
   <div class="pager"><button class="btn line" data-act="wsec" data-k="${k}" data-d="-1" ${si === 0 ? "disabled" : ""}>${icon("back")}Back</button>${si < W.length - 1 ? `<button class="btn accent wide" data-act="wsec" data-k="${k}" data-d="1">Next section${icon("next")}</button>` : `<button class="btn accent wide" data-act="wsdone" data-k="${k}">${taskDone(k, "ws") ? "Finished ✓" : "Finish the worksheet"}</button>`}</div><p class="xs muted">Many questions have no single right answer. The thinking is the point.</p>`;
}
function wsView() {
  let h = wsSheet();
  const k = ui.sheet.w ? ui.sheet.k + "#" + ui.sheet.w : "";
  if (!k) return h;
  const st = ui.aiws?.k === k ? ui.aiws : null;
  const box = `<section class="card"><span class="eyebrow">Did it on paper?</span><p class="sm">Take a photo of the printed sheet and DeepKids AI will check it against our answers, question by question. ${SAMPLE ? "" : "(Needs AI credits.)"}</p>${SAMPLE ? `<label class="btn sm soft self-start">📷 Check a photo of the paper sheet (uses AI)<input type="file" accept="image/*" capture="environment" multiple id="wsPhoto" data-k="${k}" hidden></label>` : ""}
   ${st?.busy ? `<p class="sm">Checking…</p>` : ""}${st?.err ? `<p class="sm note">${esc(st.err)}</p>` : ""}
   ${st?.res ? `<div class="col" style="gap:4px">${(st.res.results || []).map((r) => `<div class="sm">${r.verdict === "right" ? "✓" : r.verdict === "partly" ? "◐" : r.verdict === "not yet" ? "✕" : "?"} <b>Q${r.n}</b> ${esc(r.note || "")}</div>`).join("")}<p class="sm"><b>${esc(st.res.summary || "")}</b></p><p class="xs muted">Checked by AI: it can misread handwriting, so look over anything surprising.</p></div>` : ""}</section>`;
  return h + box;
}
function initPads() {
  document.querySelectorAll("canvas.pad").forEach((c) => {
    if (c._ok) return;
    const r = c.getBoundingClientRect();
    if (!r.width) return;
    c._ok = 1;
    c.width = r.width * devicePixelRatio;
    c.height = r.height * devicePixelRatio;
    const x = c.getContext("2d");
    x.scale(devicePixelRatio, devicePixelRatio);
    x.lineWidth = 3;
    x.lineCap = "round";
    x.lineJoin = "round";
    x.strokeStyle = getComputedStyle(document.body).color;
    let d = false,
      drew = false;
    const key = padKey(c.dataset.pad),
      old = lsGet(key);
    if (old) {
      const im = new Image();
      im.onload = () => x.drawImage(im, 0, 0, r.width, r.height);
      im.src = old;
    }
    const pt = (e) => {
      const b = c.getBoundingClientRect();
      return [e.clientX - b.left, e.clientY - b.top];
    };
    c.onpointerdown = (e) => {
      d = true;
      drew = true;
      c.setPointerCapture(e.pointerId);
      x.beginPath();
      x.moveTo(...pt(e));
    };
    c.onpointermove = (e) => {
      if (d) {
        x.lineTo(...pt(e));
        x.stroke();
      }
    };
    c.onpointerup = () => {
      d = false;
      if (!drew) return;
      try {
        const s = document.createElement("canvas");
        s.width = Math.min(480, c.width);
        s.height = Math.round((s.width * c.height) / c.width);
        const g = s.getContext("2d");
        g.fillStyle = "#fff";
        g.fillRect(0, 0, s.width, s.height);
        g.drawImage(c, 0, 0, s.width, s.height);
        lsSet(key, s.toDataURL("image/jpeg", 0.7));
      } catch (e) {}
      const [k, id] = c.dataset.pad.split(/\|(?=[^|]*$)/);
      if (!answerOf(k, id)) {
        setA(k, id, today);
        save();
      }
    };
  });
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  wsec(b, e, a, k) {
    ui.wsec[k] = Math.max(0, (ui.wsec[k] || 0) + +b.dataset.d);
    sfx("flip");
    renderSheet(true);
  },
  wsdone(b, e, a, k) {
    S.tasks[k] = S.tasks[k] || {};
    S.tasks[k].ws = S.tasks[k].ws || today;
    sfx("win");
    confetti();
    toast("Worksheet finished! Taking you back…", 1400);
    commit();
    setTimeout(() => {
      if (ui.sheet?.mode === "ws") goBack();
    }, 1400);
  },
  wkst(b, e, a, k) {
    const id = b.dataset.id,
      to = b.dataset.to,
      key = k + "|" + id,
      W = weekSt(),
      w = W[key] || {};
    w.title = b.dataset.t || w.title;
    const untask = () => {
      if (S.tasks[k]) delete S.tasks[k][id];
    };
    if (to === "none" || (to === "undo" && !w.started)) {
      const q = w.q;
      delete W[key];
      if (q) W[key] = { q: true, planned: w.planned, title: w.title };
      untask();
      sfx("flip");
    } else if (to === "undo") {
      w.st = "started";
      delete w.done;
      delete w.doneAt;
      untask();
      W[key] = w;
      sfx("flip");
    } else {
      w.st = to;
      w[to] = w[to] || today;
      w[to + "At"] = w[to + "At"] || Date.now();
      if (to === "done") {
        w.started = w.started || today;
        S.tasks[k] = S.tasks[k] || {};
        S.tasks[k][id] = w.done;
        sfx("win");
        toast("Finished · saved to your Work folder");
      } else {
        untask();
        sfx("ok");
        toast(
          to === "planned"
            ? "Added to your pipeline · see To finish"
            : to === "skip"
              ? "Okay, not doing this one"
              : "Marked started · finish it any time",
        );
      }
      W[key] = w;
    }
    commit();
  },
  qz(b, e, a, k) {
    S.quiz = S.quiz || {};
    const q = (S.quiz[k + "|" + b.dataset.n] = S.quiz[k + "|" + b.dataset.n] || {});
    q[b.dataset.i] = { q: b.dataset.q, a: b.dataset.a, r: +b.dataset.r, d: today };
    sfx(+b.dataset.r ? "ok" : "tap");
    commit();
  },
  wsprint(b, e, a, k) {
    const u = unitByK(k),
      w = wsOf(u)[+b.dataset.i];
    if (w) {
      sfx("ok");
      printDoc(wsPage(w, u));
    }
  },
  wssave(b, e, a, k) {
    const u = unitByK(k),
      w = wsOf(u)[+b.dataset.i];
    if (w) saveDoc(wsPage(w, u), `${w.title.replace(/[^\w ]+/g, "").trim()}.html`);
  },
  mcq(b, e, a, k) {
    setA(k, b.dataset.id, +b.dataset.o);
    sfx(+b.dataset.o === +b.dataset.a ? "ok" : "no");
    commit();
  },
  mcqreset(b, e, a, k) {
    delete S.ans[k][b.dataset.id];
    sfx("flip");
    commit();
  },
  checkfill(b, e, a, k) {
    const ans = JSON.parse(b.dataset.a),
      v = answerOf(k, b.dataset.id) || [],
      n = (s) =>
        String(s || "")
          .trim()
          .toLowerCase();
    const good = ans.every((x, i) => {
      const w = n(v[i]);
      return w && (n(x).includes(w) || w.includes(n(x).split(/[ (]/)[0]));
    });
    sfx(good ? "ok" : "no");
    toast(good ? "Looks right" : "Have another look");
  },
  showfill(b, e, a, k) {
    sfx("flip");
    toast(b.dataset.a);
  },
  fadd(b, e, a, k) {
    const v = answerOf(k, b.dataset.id) || { fs: [] },
      sel =
        (ui.fsel || {})[k + b.dataset.id] || document.querySelector(`[data-fsel][data-fid="${b.dataset.id}"]`)?.value;
    if (sel) {
      setA(k, b.dataset.id, { fs: [...(v.fs || []), { name: sel, dir: b.dataset.dir }], checked: false });
      sfx("tap");
      commit();
    }
  },
  fdel(b, e, a, k) {
    const v = answerOf(k, b.dataset.id) || { fs: [] };
    setA(k, b.dataset.id, { fs: (v.fs || []).filter((_, i) => i !== +b.dataset.i), checked: false });
    commit();
  },
  fcheck(b, e, a, k) {
    const v = answerOf(k, b.dataset.id) || { fs: [] };
    setA(k, b.dataset.id, { ...v, checked: true });
    sfx("flip");
    commit();
  },
  fshow(b, e, a, k) {
    const v = answerOf(k, b.dataset.id) || { fs: [] };
    setA(k, b.dataset.id, { ...v, shown: true });
    commit();
  },
  aidraw(b, e, a, k) {
    aiCheckDraw(k, b.dataset.id);
  },
  drew(b, e, a, k) {
    if (answerOf(k, b.dataset.id)) delete S.ans[k][b.dataset.id];
    else {
      setA(k, b.dataset.id, today);
      sfx("ok");
    }
    commit();
  },
  tok(b, e, a, k) {
    const key = k + b.dataset.id;
    ui.sel[key] = ui.sel[key] === b.dataset.x ? undefined : b.dataset.x;
    sfx("tap");
    renderSheet();
  },
  bucket(b, e, a, k) {
    const sel = ui.sel[k + b.dataset.id];
    if (sel === undefined) return;
    const v = { ...(answerOf(k, b.dataset.id) || {}) };
    v[sel] = +b.dataset.c;
    setA(k, b.dataset.id, v);
    ui.sel[k + b.dataset.id] = undefined;
    sfx("tick");
    commit();
  },
  untok(b, e, a, k) {
    const v = { ...(answerOf(k, b.dataset.id) || {}) };
    delete v[b.dataset.x];
    setA(k, b.dataset.id, v);
    sfx("flip");
    commit();
  },
  mleft(b, e, a, k) {
    ui.sel[k + b.dataset.id] = b.dataset.x;
    sfx("tap");
    renderSheet();
  },
  mright(b, e, a, k) {
    const l = ui.sel[k + b.dataset.id];
    if (!l) {
      sfx("no");
      toast("Tap a word on the left first");
      return;
    }
    const v = { ...(answerOf(k, b.dataset.id) || {}) };
    Object.keys(v).forEach((x) => {
      if (v[x] === b.dataset.x) delete v[x];
    });
    v[l] = b.dataset.x;
    setA(k, b.dataset.id, v);
    ui.sel[k + b.dataset.id] = undefined;
    const [si, ii] = b.dataset.id.split("-").map(Number),
      it = unitBy(k).c.x.wsd[si][1][ii];
    sfx(it.pairs.some((p) => p[0] === l && p[1] === b.dataset.x) ? "ok" : "tick");
    commit();
  },
  mreset(b, e, a, k) {
    setA(k, b.dataset.id, {});
    sfx("flip");
    commit();
  },
  clearpad(b, e, a, k) {
    const c = document.querySelector(`canvas[data-pad="${CSS.escape(b.dataset.pad)}"]`);
    if (c) c.getContext("2d").clearRect(0, 0, c.width, c.height);
    sfx("flip");
  },
});

/* Question bank, quick quizzes, the refresher, jokes and games */
const qid = (k, q) => {
  let h = 0;
  const s = k + "|" + q;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0;
  return "q" + (h >>> 0).toString(36);
};
function qBank(u) {
  const P = u.c?.p,
    out = [],
    seen = new Set(),
    add = (o) => {
      const id = qid(u.k, o.q);
      if (seen.has(id)) return;
      seen.add(id);
      out.push({ k: u.k, id, ...o });
    };
  if (P) {
    (P.check || []).forEach((c) => add({ q: c.q, a: c.a, why: c.why, kind: "open" }));
    (P.words || []).forEach(([w, m]) => add({ q: `What does “${w}” mean?`, a: m, kind: "open", rote: true }));
    (P.worksheets || []).forEach((w) =>
      w.sections.forEach(([, its]) =>
        its.forEach((it) => {
          if (it.t === "mcq" && Array.isArray(it.opts) && Number.isInteger(it.a) && it.opts[it.a] != null)
            add({ q: it.p, opts: it.opts, ans: it.a, a: String(it.opts[it.a]), why: it.why, kind: "mcq" });
          else if (it.t === "fill" && it.a?.length)
            add({ q: it.p, a: it.a.join(" / "), why: it.why, kind: "open", rote: true });
          else if (it.t === "match" && it.pairs?.length)
            it.pairs
              .slice(0, 3)
              .forEach(([x, y]) =>
                add({ q: `${String(it.p).replace(/\.$/, "")}: ${x}?`, a: String(y), kind: "open", rote: true }),
              );
        }),
      ),
    );
  }
  (u.c?.x?.quiz || []).forEach(([s, t, why]) =>
    add({
      q: s,
      kind: "tf",
      opts: ["True", "False"],
      ans: t ? 0 : 1,
      a: (t ? "True" : "False") + (why ? ". " + why : ""),
    }),
  );
  (S.qgen?.[u.k] || []).forEach((o) => add({ ...o, kind: o.opts ? "mcq" : "open", gen: true }));
  return out;
}
function learnedUnits() {
  const ks = new Set([
    ...S.log.map((l) => l.key),
    ...Object.keys(S.progress || {}).filter(
      (k) => (S.progress[k].sessions || 0) > 0 || rank[S.progress[k].status] >= 2,
    ),
  ]);
  return [...ks].map(unitByK).filter((u) => u && S.subjects.includes(u.subj) && !bookScience(u));
}
// on the DeepKids track, science quizzes and refreshers come from DeepKids lessons, never from a board book's chapter
const bookScience = (u) =>
  S.board === "combined" && u.subj === "sci" && ["ncert", "cambridge", "nios"].includes(u.board);
/* every answer to every question, from part quizzes, quick quizzes and refreshers; the latest one counts */
function lastAnswers() {
  const M = {};
  Object.entries(S.quiz || {}).forEach(([kk, o]) => {
    const k = kk.slice(0, kk.lastIndexOf("|"));
    Object.values(o || {}).forEach((x) => {
      if (x && x.q != null) {
        const id = qid(k, x.q);
        if (!M[id] || (x.d || "") >= (M[id].d || "")) M[id] = { k, q: x.q, a: x.a, r: x.r, d: x.d || "" };
      }
    });
  });
  Object.entries(S.qa || {}).forEach(([id, x]) => {
    if (!M[id] || (x.d || "") >= (M[id].d || "")) M[id] = x;
  });
  return M;
}
function qRecord(o, r) {
  S.qa = S.qa || {};
  const p = S.qa[o.id];
  S.qa[o.id] = { k: o.k, q: o.q, a: o.a, r: r ? 1 : 0, d: today, n: (p?.n || 0) + 1, w: (p?.w || 0) + (r ? 0 : 1) };
}
/* Not grasped: a question's latest answer is wrong. Mastered: chapter done, all its work done, nothing wrong. Grasped: the rest */
function masteryOf(u, M) {
  if (Object.values(M).some((x) => x.k === u.k && x.r === 0)) return "not";
  const P = u.c?.p;
  let all = rank[statusOf(u.k)] >= 2;
  if (all && P) {
    const its = [
      ...(P.worksheets || []).map((w) => ["ws", w.id]),
      ...[...(P.experiments || []), ...(P.activities || [])].map((e) => [wType(u, e.id), e.id]),
      ...P.days.filter((d) => quizQ(u, d.n).length).map((d) => ["qz", "q" + d.n]),
    ];
    all = its.every(([t, id]) => ["done", "skip"].includes(itemState(t, u, id)));
  }
  return all ? "mastered" : "grasped";
}
function masteryLists() {
  const M = lastAnswers(),
    L = { not: [], grasped: [], mastered: [] };
  learnedUnits().forEach((u) => L[masteryOf(u, M)].push(u));
  return L;
}
const MGN = { not: "Not grasped yet", grasped: "Grasped", mastered: "Mastered" };
const RFDEF = { mastered: { every: 10 }, mins: 45, days: [0, 1, 2, 3, 4, 5, 6] };
function RFS() {
  const s = S.rfs || {};
  return {
    mastered: { ...RFDEF.mastered, ...(s.mastered || {}) },
    mins: s.mins || RFDEF.mins,
    days: s.days || RFDEF.days,
  };
}
const hsh = (s) => {
  let h = 7;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0;
  return h;
};
/* The refresher. Every unit a child has completed comes back until they have answered 5 of its questions right: then it is
   mastered, and only returns every few days to keep fresh. A unit whose refresher was started and not finished comes first
   the next day, then the completed ones that are not mastered. A day's refresher is at most 20 questions, 5 from each of up
   to 4 units, taking turns across the subjects. Questions test ideas: no word meanings, fill-ins or matching. */
const RF_PER = 5,
  RF_MAX = 20;
const rfIsDk = (k) => k.startsWith("unit|");
const rfRight = (k) => Object.values(S.rfq || {}).filter((x) => x.k === k && x.r === 1).length;
const rfTitle = (k) => {
  const u = unitByK(k);
  return u ? chT(u) : k;
};
// the units with a refresher to do: g is open (started, not finished), learn (completed, not mastered) or keep (mastered,
// due to keep fresh)
function rfQueue(date) {
  const M = S.rfm || {},
    gap = RFS().mastered.every,
    seen = new Set(),
    out = [];
  const add = (k, subj, completed) => {
    if (seen.has(k) || !S.subjects.includes(subj)) return;
    seen.add(k);
    const m = M[k] || {},
      right = rfRight(k),
      g = m.open ? "open" : right >= RF_PER ? "keep" : completed ? "learn" : null;
    if (!g) return;
    if (g === "keep" && m.last && Math.round((parse(date) - parse(m.last)) / 864e5) < gap) return;
    if (!rfIsDk(k) && !qBank(unitByK(k) || {}).some((x) => !x.rote)) return;
    out.push({ k, subj, g, right, last: m.last || "" });
  };
  Object.keys(DATA.units || {}).forEach(
    (id) => rank[fxUnitSt("unit|" + id)] >= 2 && add("unit|" + id, id.split(".")[0], true),
  );
  learnedUnits().forEach((u) => u.board !== "unit" && rank[statusOf(u.k)] >= 2 && add(u.k, u.subj, true));
  Object.keys(M).forEach((k) => M[k].open && add(k, rfIsDk(k) ? k.slice(5).split(".")[0] : unitByK(k)?.subj, false));
  const ord = { open: 0, learn: 1, keep: 2 };
  return out.sort(
    (a, b) =>
      ord[a.g] - ord[b.g] ||
      a.right - b.right ||
      (a.last < b.last ? -1 : a.last > b.last ? 1 : 0) ||
      hsh(date + a.k) - hsh(date + b.k),
  );
}
// the units for a day: up to 4 (fewer when the daily time is short), taking turns across the subjects
function rfPick(date) {
  const Q = rfQueue(date),
    subs = S.subjects.filter((s) => Q.some((x) => x.subj === s)),
    by = Object.fromEntries(subs.map((s) => [s, Q.filter((x) => x.subj === s)])),
    max = Math.max(1, Math.min(RF_MAX / RF_PER, Math.round(RFS().mins / 10))),
    off = subs.length ? Math.floor(parse(date) / 864e5) % subs.length : 0,
    order = [...subs.slice(off), ...subs.slice(0, off)],
    pick = [];
  while (pick.length < max && order.some((s) => by[s].length))
    for (const s of order) {
      const x = pick.length < max && by[s].shift();
      if (x) pick.push(x);
    }
  return pick;
}
// the questions a DeepKids unit can give: the ones the child got wrong first, then its quiz and worksheet questions that can
// be answered by choosing
function rfDkQuestions(u, k) {
  const wrong = (fxSt().ref[u.id] || []).filter((r) => r.k).map((r) => r.k),
    all = [...wrong.map((kk) => [kk, fxFindItem(u, kk)]), ...fxDeepItems(u).map((x) => [x.k, x.it])],
    seen = new Set(),
    out = [];
  for (const [kk, it] of all) {
    if (!it || seen.has(kk)) continue;
    seen.add(kk);
    let o = null;
    if (it.t === "mcq" && Array.isArray(it.opts) && Number.isInteger(it.a))
      o = { opts: it.opts, ans: it.a, a: String(it.opts[it.a]) };
    else if (it.t === "truefalse") o = { opts: ["True", "False"], ans: it.a ? 0 : 1, a: it.a ? "True" : "False" };
    if (o) out.push({ id: qid(k, it.p), k, q: it.p, ...o, why: it.why, kind: "mcq", fx: kk });
  }
  return out;
}
// the questions a book chapter can give: wrong ones first, then new ones, then the rest
function rfBookQuestions(u, date) {
  const M = lastAnswers(),
    pri = (x) => (M[x.id]?.r === 0 ? 0 : M[x.id] ? 2 : 1);
  return qBank(u)
    .filter((x) => !x.rote)
    .sort((a, b) => pri(a) - pri(b) || hsh(date + a.id) - hsh(date + b.id));
}
// today's refresher, built once: its questions are kept, and each unit in it is marked as started
async function rfBuild(date) {
  if (S.rfp?.[date]?.built) return S.rfp[date];
  const picks = rfPick(date),
    spare = rfQueue(date).filter((x) => !picks.some((p) => p.k === x.k)),
    slots = [],
    topics = [],
    used = new Set();
  const take = async (x) => {
    let L = [];
    try {
      L = rfIsDk(x.k) ? rfDkQuestions(await fxLoad(x.k.slice(5)), x.k) : rfBookQuestions(unitByK(x.k), date);
    } catch (e) {}
    L = L.filter((y) => !used.has(y.id)).slice(0, RF_PER);
    L.forEach((y) => {
      used.add(y.id);
      slots.push({ ty: "qz", k: x.k, g: x.g, q: y });
    });
    if (L.length) topics.push({ k: x.k, g: x.g });
  };
  for (const x of picks) await take(x);
  for (const x of spare) if (slots.length < RF_PER) await take(x); // never fewer than 5 questions in all
  if (!slots.length) return null;
  S.rfm = S.rfm || {};
  topics.forEach((t) => {
    const prev = S.rfm[t.k] || {};
    S.rfm[t.k] = { ...prev, open: date, ids: slots.filter((s) => s.k === t.k).map((s) => s.q.id) };
  });
  const n = new Set(topics.map((t) => (rfIsDk(t.k) ? t.k.slice(5).split(".")[0] : unitByK(t.k)?.subj))).size;
  S.rfp = {
    ...(S.rfp || {}),
    [date]: {
      date,
      built: true,
      mins: slots.length * 2,
      topics,
      slots: slots.slice(0, RF_MAX),
      title: "Quick revision quiz",
      sub: `${slots.length} questions from ${topics.length} unit${topics.length > 1 ? "s" : ""}, ${n} subject${n > 1 ? "s" : ""}`,
    },
  };
  save();
  return S.rfp[date];
}
// what the Today list shows: today's built refresher, or what it will be
function rfPlan(date) {
  const p = S.rfp?.[date];
  if (p?.built) return p;
  if (date < today) return null;
  const picks = rfPick(date);
  if (!picks.length) return null;
  const n = Math.min(RF_MAX, picks.length * RF_PER);
  return {
    date,
    mins: n * 2,
    topics: picks.map((x) => ({ k: x.k, g: x.g })),
    slots: [],
    title: "Quick revision quiz",
    sub: `${n} questions from ${picks.length} unit${picks.length > 1 ? "s" : ""}`,
    lazy: true,
  };
}
// a refresher answer: kept for each question. A unit's refresher is finished when all its questions are answered, and the unit
// is mastered at 5 right
function rfRecord(q, ok) {
  S.rfq = { ...(S.rfq || {}), [q.id]: { k: q.k, r: ok ? 1 : 0, d: today } };
  if (q.fx && ok) {
    const id = q.k.slice(5);
    fxSt().ref[id] = (fxSt().ref[id] || []).filter((r) => (r.k || r) !== q.fx);
  }
  const m = (S.rfm || {})[q.k];
  if (m?.open && (m.ids || []).every((id) => S.rfq[id] && S.rfq[id].d >= m.open))
    S.rfm[q.k] = { ...m, open: null, last: today };
}
function qCard(q, state) {
  const res = state?.r,
    ch = state?.c;
  window._qmap = window._qmap || {};
  window._qmap[q.id] = q;
  const opts = q.opts
    ? `<div class="col" style="gap:6px">${q.opts.map((o, i) => `<button class="btn sm qopt ${res == null ? "soft" : i === q.ans ? "green" : i === ch ? "bad" : "line"}" data-act="qans" data-id="${q.id}" data-c="${i}" ${res != null ? "disabled" : ""}>${esc(String(o))}</button>`).join("")}</div>`
    : "";
  const open = !q.opts
    ? res == null
      ? `<details><summary class="sm muted">Show the answer</summary><p class="sm">${esc(q.a)}</p></details><div class="row" style="gap:6px"><button class="btn xs accent" data-act="qans" data-id="${q.id}" data-r="1">Got it</button><button class="btn xs soft" data-act="qans" data-id="${q.id}" data-r="0">Not yet</button></div>`
      : `<p class="sm"><b>Answer:</b> ${esc(q.a)}</p>`
    : "";
  return `<div class="qcard"><b class="h5">${esc(q.q)}</b>${opts}${open}${res != null ? `<p class="sm qwhy"><b>${res ? "✓ Right." : "✗ Not yet."}</b>${q.opts ? ` The answer: ${esc(q.a)}.` : ""}${q.why ? ` ${esc(q.why)}` : ""}</p>` : ""}</div>`;
}
/* Quick quiz: any time, on lessons done */
function quizPool(s, focus) {
  const M = lastAnswers(),
    U = learnedUnits().filter((u) => s === "all" || u.subj === s),
    B = U.flatMap(qBank),
    g = Object.fromEntries(U.map((u) => [u.k, masteryOf(u, M)]));
  if (focus === "not") return B.filter((q) => g[q.k] === "not");
  if (focus === "even") return B;
  const w = (q) => (M[q.id]?.r === 0 ? 0 : g[q.k] === "not" ? 1 : !M[q.id] ? 2 : 3);
  return B.slice().sort((a, b) => w(a) - w(b));
}
// before any lesson is done: the level quiz, to check each subject's class (the same one as in set-up)
function lvqOffer() {
  const L = S.subjects.filter(fxHasPQ),
    r = ui.lvqDone;
  if (!L.length) return "";
  return `<section class="card"><b class="h5">Check ${esc(S.child || "your child")}'s level</b><p class="sm">A 2-minute quiz per subject. It finds the class your child is at now, so the plan starts in the right place.</p>${r ? `<p class="sm"><b>${SUBJ[r.s]}: Class ${r.lvl}.</b> ${r.lvl === S.levels[r.s] ? "That's the class the plan already uses." : `The plan uses Class ${S.levels[r.s]}.`}</p>${r.lvl !== S.levels[r.s] ? `<button class="btn sm" data-act="lvqset" data-s="${r.s}" data-l="${r.lvl}">Use Class ${r.lvl} for ${SUBJ[r.s]}</button>` : ""}` : ""}<div class="row">${L.map((s) => `<button class="btn soft sm" data-act="lvq" data-s="${s}">${SUBJ[s]}</button>`).join("")}</div></section>`;
}
function quizzView() {
  setSheetTitle("Quick quiz");
  if (ui.lvq) return lvqCard(ui.lvq, 'data-act="lvqa" data-v');
  if (ui.qrun) return quizRunView();
  if (ui.qzv) return quizPastView();
  const Z = (ui.qz = ui.qz || { s: "all", by: "n", n: 10, m: 10, focus: "mix" }),
    U = learnedUnits(),
    cnt = (s) => U.filter((u) => s === "all" || u.subj === s).flatMap(qBank).length,
    L = masteryLists(),
    seg = (key, vals, lab) =>
      `<div class="seg">${vals.map((v) => `<button aria-pressed="${Z[key] === v}" data-act="qzset" data-key="${key}" data-v="${v}">${lab(v)}</button>`).join("")}</div>`;
  const noBank = S.subjects.filter((s) => U.some((u) => u.subj === s) && !cnt(s));
  return `<p class="sm muted">Questions from every lesson you've done. Ask aloud; your child answers, then you check. Results are saved for the transcript, and anything not yet grasped goes into the refresher.</p>
   <section class="card"><span class="eyebrow">Subjects</span><div class="row chips">${["all", ...S.subjects].map((s) => `<button class="chip" aria-pressed="${Z.s === s}" data-act="qzset" data-key="s" data-v="${s}">${s === "all" ? "All subjects" : SUBJ[s]} <small>${cnt(s)}</small></button>`).join("")}</div>
    <span class="eyebrow">How long</span>${seg("by", ["n", "m"], (v) => (v === "n" ? "Number of questions" : "Minutes"))}${Z.by === "n" ? seg("n", [5, 10, 15, 20], (v) => v + " questions") : seg("m", [5, 10, 15, 20], (v) => v + " min")}
    <span class="eyebrow">Which questions</span>${seg("focus", ["mix", "not", "even"], (v) => ({ mix: "Weak spots first", not: "Only not grasped", even: "Everything" })[v])}
    <button class="btn accent" data-act="qzstart" ${cnt(Z.s) ? "" : "disabled"}>Start the quiz</button>
    ${!U.length ? `<p class="xs muted">Do a lesson or two first. Questions come from lessons you've done.</p>` : !cnt(Z.s) ? `<p class="xs muted">No questions yet for this choice.</p>` : ""}</section>${!U.length ? lvqOffer() : ""}
   ${noBank.length ? `<section class="card"><b>${noBank.map((s) => SUBJ[s]).join(", ")}: no questions yet</b><p class="xs muted">These chapters don't have quiz questions in DeepKids yet.</p>${SAMPLE ? `<button class="btn soft sm" data-act="qgen" ${ui.qgen ? "disabled" : ""}>${ui.qgen ? "Writing questions…" : "Write questions with Claude"}</button>` : `<p class="xs muted">With AI credits, Claude writes questions for them.</p>`}</section>` : ""}
   <section class="card"><div class="sech"><b class="h5">How it's sticking</b><button class="link" data-act="rfset">Lists and refresher settings</button></div><div class="row">${["not", "grasped", "mastered"].map((g) => `<span class="pill mg-${g}">${MGN[g]} · ${L[g].length}</span>`).join("")}</div></section>
   ${
     (S.qzr || []).length
       ? `<section class="sec"><div class="sech"><h3 class="fs5">Past quizzes</h3></div>${(S.qzr || [])
           .slice()
           .reverse()
           .slice(0, 12)
           .map(
             (r) =>
               `<button class="menurow" data-act="qzpast" data-id="${r.id}"><span style="font-size:var(--fs-7)">🎯</span><span><b>${r.score} of ${r.items.length} right</b><br><span class="xs muted">${esc(fmt(r.date))} · ${esc(r.s === "all" ? "All subjects" : SUBJ[r.s] || "")}</span></span>${icon("next")}</button>`,
           )
           .join("")}</section>`
       : ""
   }`;
}
// a quiz left half-way waits in To finish until it is finished
function qzKeep() {
  const R = ui.qrun;
  if (R && !R.saved && R.i < R.qs.length && R.res.length)
    S.qzopen = { date: today, run: { ...R, cur: null, end: null } };
}
function quizRunView() {
  const R = ui.qrun,
    q = R.qs[R.i],
    left = R.end ? Math.max(0, Math.round((R.end - Date.now()) / 1000)) : null,
    over = R.i >= R.qs.length || left === 0;
  if (over && !R.res.length) {
    if (!R.saved) {
      R.saved = true;
    }
    return `<p class="note">${left === 0 ? "Time's up before any question was answered." : "Stopped before any question was answered."} Nothing was saved.</p><div class="row"><button class="btn accent" data-act="qzagain">Try again</button><button class="btn line" data-act="qzend">Done</button></div>`;
  }
  if (over) {
    if (!R.saved) {
      R.saved = true;
      setTimeout(celebrate, 200);
      delete S.qzopen;
      const items = R.res.map((x) => ({ k: x.q.k, q: x.q.q, a: x.q.a, r: x.r, c: x.c }));
      S.qzr = [
        ...(S.qzr || []),
        {
          id: newId(),
          date: today,
          s: R.s,
          by: R.by,
          items,
          score: items.filter((x) => x.r).length,
        },
      ];
      save();
    }
    const wrong = R.res.filter((x) => !x.r);
    return `<section class="card center"><h2 style="font-size:var(--fs-7)">${R.res.filter((x) => x.r).length} of ${R.res.length} right</h2><p class="sm muted">${left === 0 && R.i < R.qs.length ? "Time's up. " : ""}Saved for the transcript.</p></section>
     ${wrong.length ? `<section class="card"><b>Not yet (${wrong.length})</b><p class="xs muted">These chapters move to “Not grasped yet” and come back in the refresher.</p><ol class="sm">${wrong.map((x) => `<li><b>${esc(x.q.q)}</b><br>${esc(x.q.a)} <span class="xs muted">· ${esc(chT(unitByK(x.q.k)))}</span></li>`).join("")}</ol></section>` : `<p class="note">All right. Lovely work!</p>`}
     <div class="row"><button class="btn accent" data-act="qzagain">Another quiz</button><button class="btn line" data-act="qzend">Done</button></div>`;
  }
  const st = R.cur?.id === q.id ? R.cur : null,
    u = unitByK(q.k);
  return `<div class="row" style="justify-content:space-between"><span class="eyebrow">Question ${R.i + 1} of ${R.qs.length}${left != null ? ` · <span id="qzleft">${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}</span> left` : ""}</span><button class="link xs" data-act="qzstop">Stop</button></div>
   <span class="xs muted">${esc(chT(u))} · ${esc(SUBJ[u?.subj] || "")}</span>${qCard(q, st)}${st ? `<button class="btn accent wide" data-act="qznext">${R.i + 1 < R.qs.length ? "Next question" : "See the score"}</button>` : ""}`;
}
function quizPastView() {
  const r = (S.qzr || []).find((x) => x.id === ui.qzv);
  if (!r) {
    ui.qzv = null;
    return quizzView();
  }
  return `<button class="link" data-act="qzback">← Quick quiz</button><h3>${r.score} of ${r.items.length} right · ${esc(fmt(r.date))}</h3><ol class="sm">${r.items.map((x) => `<li><b>${esc(x.q)}</b> ${x.r ? "✓" : "✗"}<br>${esc(x.a)} <span class="xs muted">· ${esc(chT(unitByK(x.k)))}</span></li>`).join("")}</ol>`;
}
/* lists and refresher settings */
const quizBtn = `<button class="btn soft sm self-start" data-act="quizgo">🎯 Quick quiz: choose your own questions</button>`;
function rfsetView() {
  setSheetTitle("Refresher");
  return rfsetBody() + quizBtn + rfTiming();
}
// the refresher: what is unfinished, what is completed but not mastered, and what is mastered
function rfsetBody() {
  const Q = rfQueue(today),
    row = (k, subj, right) =>
      `<div class="sm">• <b>${esc(rfTitle(k))}</b> <span class="xs muted">${esc(SUBJ[subj] || "")} · ${right} of ${RF_PER} right</span></div>`,
    box = (title, note, L) =>
      `<section class="card"><div class="sech"><b class="h5">${title}</b><span class="pill">${L.length}</span></div><p class="xs muted">${note}</p>${L.length ? `<div class="col" style="gap:4px">${L.join("")}</div>` : `<p class="xs muted">None yet.</p>`}</section>`,
    mastered = [...new Set(Object.values(S.rfq || {}).map((x) => x.k))].filter((k) => rfRight(k) >= RF_PER);
  if (!Q.length && !mastered.length)
    return `<p class="note">No finished units to revise yet. When your child finishes a unit, a quick revision quiz from it shows up on Today and here, until they answer ${RF_PER} of its questions right.</p>`;
  return `<p class="sm">Every unit your child completes comes back until they answer ${RF_PER} of its questions right. A day's refresher is at most ${RF_MAX} questions, ${RF_PER} from each of up to ${RF_MAX / RF_PER} units, taking turns across all subjects.</p>
   ${box(
     "Not finished",
     "Started in a refresher and not finished. These come first tomorrow.",
     Q.filter((x) => x.g === "open").map((x) => row(x.k, x.subj, x.right)),
   )}
   ${box(
     "Completed, not mastered yet",
     "These come back until 5 questions are answered right.",
     Q.filter((x) => x.g === "learn").map((x) => row(x.k, x.subj, x.right)),
   )}
   ${box(
     "Mastered",
     `5 questions answered right. They come back every ${RFS().mastered.every} days to keep fresh.`,
     mastered.map((k) => row(k, (rfIsDk(k) ? k.slice(5).split(".")[0] : unitByK(k)?.subj) || "", rfRight(k))),
   )}
`;
}
// how long the daily refresher is, on which days, and how often mastered units come back (Plan → Plan settings)
function rfTiming() {
  const R = RFS(),
    EV = [3, 5, 7, 10, 14, 30];
  return `<section class="card"><b class="h5">Refresher</b><p class="xs muted">Already set for you. Change it only if you want to.</p>
   <div class="row" style="align-items:center"><span class="sm">Each day</span><select class="inp" style="width:auto;height:40px" id="rfmins">${[15, 20, 30, 45, 60].map((v) => `<option value="${v}" ${R.mins === v ? "selected" : ""}>${v} min</option>`).join("")}</select></div><div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button aria-pressed="${R.days.includes(d)}" data-act="rfday" data-d="${d}">${DAYN[d]}</button>`).join("")}</div>
   <div class="row" style="align-items:center"><span class="sm">Mastered units come back every</span><select class="inp" style="width:auto;height:40px" data-rfe="mastered">${EV.map((v) => `<option value="${v}" ${R.mastered.every === v ? "selected" : ""}>${v} days</option>`).join("")}</select></div></section>`;
}
function quizTranscript() {
  const R = S.qzr || [],
    L = masteryLists(),
    M = Object.values(lastAnswers());
  if (!R.length && !M.length) return "";
  const tot = R.reduce((a, r) => a + r.items.length, 0),
    ok = R.reduce((a, r) => a + r.score, 0);
  return `<h2>Quizzes and refreshers</h2><p class="sm">Quick quizzes taken: ${R.length} · Questions: ${tot} · Right: ${ok}${tot ? ` (${Math.round((ok / tot) * 100)}%)` : ""} · Different questions answered in all quizzes and refreshers: ${M.length}, latest answer right for ${M.filter((x) => x.r).length}</p>
   <table><tr><th>How it's sticking</th><th>Chapters</th></tr>${["mastered", "grasped", "not"].map((g) => `<tr><td>${MGN[g]}</td><td>${L[g].map((u) => esc(chT(u)) + " (" + esc(SUBJ[u.subj]) + ")").join(", ") || "—"}</td></tr>`).join("")}</table>
   ${
     R.length
       ? `<h3>Quick quizzes</h3><table><tr><th>Date</th><th>Subjects</th><th>Score</th></tr>${R.map((r) => `<tr><td>${esc(fmt(r.date))}</td><td>${esc(r.s === "all" ? "All subjects" : SUBJ[r.s] || "")}</td><td>${r.score} / ${r.items.length}</td></tr>`).join("")}</table>
   <h3>Questions and answers</h3><table><tr><th>Date</th><th>Chapter</th><th>Question</th><th>Answer</th><th>Result</th></tr>${R.flatMap((r) => r.items.map((x) => `<tr><td>${esc(fmt(r.date))}</td><td>${esc(chT(unitByK(x.k)))}</td><td>${esc(x.q)}</td><td>${esc(x.a)}</td><td>${x.r ? "Right" : "Not yet"}</td></tr>`)).join("")}</table>`
       : ""
   }`;
}
async function qGen() {
  const U = learnedUnits()
    .filter((u) => !qBank(u).length)
    .slice(0, 6);
  if (!U.length || !SAMPLE) return;
  ui.qgen = true;
  renderSheet();
  const prompt = `You write quiz questions for a home-schooled Indian child in Class ${S.levels?.math || 3}. For each chapter below, write 5 short multiple-choice questions that check what the chapter teaches. Each has 4 options and exactly one right answer. Simple words.\n${U.map((u) => `k: ${u.k} | ${SUBJ[u.subj]} | ${u.book} | ${chT(u)}`).join("\n")}\nReply with only JSON: {"chapters":[{"k":"...","questions":[{"q":"...","opts":["a","b","c","d"],"ans":0}]}]}`;
  try {
    const r = await SAMPLE.json(prompt, { modelTier: "quick" }),
      ok = new Set(U.map((u) => u.k));
    S.qgen = S.qgen || {};
    (r?.chapters || []).forEach((c) => {
      if (!ok.has(c.k)) return;
      const qs = (c.questions || [])
        .filter(
          (q) =>
            q &&
            typeof q.q === "string" &&
            Array.isArray(q.opts) &&
            q.opts.length === 4 &&
            Number.isInteger(q.ans) &&
            q.ans >= 0 &&
            q.ans < 4,
        )
        .map((q) => ({ q: q.q, opts: q.opts.map(String), ans: q.ans, a: String(q.opts[q.ans]) }));
      if (qs.length) S.qgen[c.k] = qs;
    });
    toast("Questions ready");
  } catch (e) {
    toast("Couldn't write questions just now. Try again later.");
  }
  ui.qgen = false;
  commit();
  renderSheet();
}
function rfCard() {
  const L = masteryLists(),
    it = dayPlan(today).find((i) => i.id === "refresh");
  return `<section class="sec"><div class="sech"><h3>Quizzes and refreshers</h3></div><div class="card"><div class="row">${["not", "grasped", "mastered"].map((g) => `<span class="pill mg-${g}">${MGN[g]} · ${L[g].length}</span>`).join("")}</div>
  <div class="row"><button class="btn accent sm" data-act="quizgo">🎯 Quick quiz</button>${it ? `<button class="btn soft sm" data-act="refresh" data-date="${today}">Today's refresher</button>` : ""}<button class="link" data-act="rfset">Lists and settings</button></div></div></section>`;
}
/* More for today: more jokes, and real games from the chapters */
function moreJG() {
  const n = ui.jg || 0;
  if (!n)
    return `<button class="btn soft sm self-start" data-act="morejg">${icon("spark")}More jokes and games</button>`;
  const mine = (i) => S.subjects.includes(i.subj),
    J = DATA.items.filter((i) => mine(i) && i.c?.x?.jokes?.length).flatMap((i) => i.c.x.jokes),
    Gm = DATA.items.filter((i) => mine(i) && Array.isArray(i.c?.game) && i.c.game.length >= 2);
  const pick = (L, c) => {
    const o = [];
    for (let i = 0; i < c && i < L.length; i++) o.push(L[((n - 1) * c + i + dayNo) % L.length]);
    return o;
  };
  return `<section class="card"><b class="h5">More jokes</b><div class="hs">${pick(J, 2)
    .map((j, i) => {
      const [q, a] = splitJoke(j),
        k = "x" + n + "-" + i;
      return `<button class="joke" data-act="joke" data-j="${k}"><span class="eyebrow">Joke</span><span class="q">${esc(q)}</span>${ui.jokes[k] ? `<span class="a">${esc(a)}</span>` : `<span class="tap">Tap for the answer</span>`}</button>`;
    })
    .join("")}</div>
   <b class="h5">Games to play</b>${pick(Gm, 2)
     .map(
       (u) =>
         `<div class="pk"><span class="eyebrow">${esc(chT(u))} · ${esc(SUBJ[u.subj])}</span><b>${esc(u.c.game[0])}</b><p class="sm">${esc(u.c.game[1])}</p></div>`,
     )
     .join("")}
   <button class="btn soft sm self-start" data-act="morejg">${icon("spark")}Two more of each</button></section>`;
}
const RFSTAT = { open: "not finished last time", learn: "not mastered yet", keep: "keeping fresh" };
function refreshAnswersView() {
  const date = ui.sheet.date || today,
    it = dayPlan(date).find((i) => i.id === "refresh");
  setSheetTitle("Refresher");
  if (!it)
    return `<p class="note">No refresher today. Units your child completes come into the refresher.</p><button class="link" data-act="rfset">Refresher settings and lists →</button>`;
  const r = it.rf;
  if (r.lazy) {
    rfBuild(date).then(() => renderSheet());
    return `<p class="note">Getting your questions…</p>`;
  }
  const ra = S.rfa?.[date] || {};
  return (
    `<p class="sm muted">About ${r.mins} minutes, from: ${r.topics.map((t) => `<b>${esc(rfTitle(t.k))}</b> (${RFSTAT[t.g]})`).join(", ")}.</p>` +
    r.slots
      .map(
        (s, i) =>
          `<section class="card"><span class="eyebrow">${i + 1} of ${r.slots.length} · ${esc(rfTitle(s.k))} · ${rfRight(s.k)} of ${RF_PER} right so far</span>${qCard(s.q, ra[s.q.id])}</section>`,
      )
      .join("") +
    `<div class="row"><button class="btn green wide" data-act="tlcheck" data-id="refresh" data-date="${date}">${icon("check")}${it.done ? "Done ✓" : "We did it"}</button></div><button class="link" data-act="rfset">Refresher settings and lists →</button>`
  );
}
function refreshView() {
  return refreshAnswersView();
}
function wordGame(u) {
  const x = gameSet(u),
    word = x.words[dayNo % x.words.length],
    g = gamesToday(),
    won = g.g.includes(word),
    over = won || g.g.length >= 6,
    keys = {};
  g.g.forEach((w) =>
    [...w].forEach((ch, i) => {
      const c = ch === word[i] ? "hit" : word.includes(ch) ? "near" : "miss";
      if (keys[ch] !== "hit" && !(keys[ch] === "near" && c === "miss")) keys[ch] = c;
    }),
  );
  const rows = [...Array(6)]
    .map((_, r) => {
      const w = g.g[r] || (r === g.g.length && !over ? g.cur || "" : "");
      return `<div class="wordrow">${[0, 1, 2, 3, 4]
        .map((i) => {
          const ch = w[i] || "";
          let c = ch ? "f" : "";
          if (g.g[r]) c = ch === word[i] ? "hit" : word.includes(ch) ? "near" : "miss";
          return `<span class="wt ${c}" style="animation-delay:${i * 0.07}s">${esc(ch)}</span>`;
        })
        .join("")}</div>`;
    })
    .join("");
  return `<p class="sm muted center">A five-letter word from “${esc(u.title)}”. Green is the right place, yellow is in the word.</p><div class="wgrid">${rows}</div>${over ? `<p class="center h5">${won ? "You got it: " : "The word was "}${word}</p>` : `<div class="kb">${["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"].map((r, i) => `<div>${i === 2 ? `<button class="w" data-act="wk" data-key="ENTER">Enter</button>` : ""}${[...r].map((c) => `<button class="${keys[c] || ""}" data-act="wk" data-key="${c}">${c}</button>`).join("")}${i === 2 ? `<button class="w" data-act="wk" data-key="DEL" aria-label="Delete">Del</button>` : ""}</div>`).join("")}</div>`}`;
}
function tfGame(u) {
  const g = gamesToday(),
    q = gameSet(u).quiz,
    i = q.findIndex((_, k) => g.tf[k] === undefined),
    right = (k) => (g.tf[k] === 1) === q[k][1],
    sc = q.filter((_, k) => g.tf[k] !== undefined && right(k)).length;
  const dots = `<div class="dots">${q.map((_, k) => `<i class="${g.tf[k] === undefined ? (k === i ? "on" : "") : right(k) ? "ok" : "no"}"></i>`).join("")}</div>`;
  if (i < 0)
    return `${dots}<div class="score">${sc}/${q.length}</div><div class="col">${q.map((x) => `<div class="card" style="padding:14px"><span class="eyebrow">${x[1] ? "True" : "False"}</span><b style="font-weight:500">${esc(x[0])}</b><span class="sm muted">${esc(x[2])}</span></div>`).join("")}</div>`;
  const p = i > 0 ? q[i - 1] : null;
  return `${dots}${p ? `<p class="sm" style="text-align:center;color:${right(i - 1) ? "var(--good)" : "var(--bad)"}">${right(i - 1) ? "Right." : "Not quite."} ${esc(p[2])}</p>` : `<p class="sm muted center">Some of these sound true and aren't.</p>`}<div class="tfq">${esc(q[i][0])}</div><div class="tfrow"><button class="btn yes" data-act="tf" data-i="${i}" data-v="1">True</button><button class="btn no" data-act="tf" data-i="${i}" data-v="0">False</button></div>`;
}
function oddGame(u) {
  const g = gamesToday(),
    o = gameSet(u).odd[dayNo % gameSet(u).odd.length];
  return `<p class="sm muted center">Which one doesn't belong? There may be more than one good answer. Can you defend yours?</p><div class="oddgrid">${o[0].map((w) => `<button class="${g.odd ? (w === o[1] ? "right" : w === g.odd ? "wrong" : "") : ""}" data-act="odd" data-w="${esc(w)}" ${g.odd ? "disabled" : ""}>${esc(w)}</button>`).join("")}</div>${g.odd ? `<p class="center">${g.odd === o[1] ? "Yes. " : "We picked " + esc(o[1]) + ". "}${esc(o[2])}</p>` : ""}`;
}
function jokesAndGames() {
  const u = dailyUnit();
  setSheetTitle("Jokes and games");
  if (!u) return `<p class="note">Games come from the science chapter you're on. Add Science to see them.</p>`;
  const T = { word: ["Word of the Day", wordGame], tf: ["True or False", tfGame], odd: ["Odd One Out", oddGame] };
  return `${jokeCards(dayJokes())}
   <div class="seg">${Object.entries(T)
     .map(([k, [n]]) => `<button aria-pressed="${ui.game === k}" data-act="gtab" data-g="${k}">${n}</button>`)
     .join("")}</div><section class="col">${T[ui.game][1](u)}</section>
`;
}
function gamesView() {
  const id = fxWarmUnit(today),
    I = id && DATA.units[id];
  if (!I || !I.jokes?.length) return jokesAndGames();
  const sg = Object.values(DATA.songs || {}).find(
    (x) => (x.units || []).includes(id) || x.topic_level === I.song?.topic_level,
  );
  const jokes = jokeCards(dayJokes());
  const song = sg ? `<section class="card">${fxSongHtml(sg)}</section>` : "";
  const rest = dailyUnit() ? jokesAndGames().replace(jokeCards(dayJokes()), "") : "";
  return jokes + song + rest;
}
function lanes(date) {
  const items = dayPlan(date),
    d = dayDefaults();
  if (!items.length) return `<p class="note">Nothing on the clock this day.</p>`;
  const t0 = Math.floor((Math.min(toMins(d.prepAt), ...items.map((i) => i.at)) - 20) / 60) * 60,
    t1 = Math.ceil((Math.max(...items.map((i) => i.at + i.dur)) + 20) / 60) * 60,
    ppm = 1.2;
  const hrs = [];
  for (let h = t0; h < t1; h += 60)
    hrs.push(`<div class="hr" style="top:${(h - t0) * ppm}px">${clock(h).replace(":00", "")}</div>`);
  const b = (i) => {
    const lane =
      i.who === "you"
        ? "left:0;width:calc(50% - 3px)"
        : i.who === "kid"
          ? "right:0;width:calc(50% - 3px)"
          : "left:0;right:0";
    const col = i.kind === "lesson" ? subjClass(i.s) : "r-" + i.who;
    return `<div class="blk ${col} ${i.done ? "ok" : ""}" style="top:${(i.at - t0) * ppm + 1}px;height:${Math.max(20, i.dur * ppm - 3)}px;${lane}">${clock(i.at)} · ${esc(i.kind === "lesson" ? SUBJ[i.s] + ": " + i.u.title : i.title)}</div>`;
  };
  return `<div class="calhead"><span></span><span>${youBlob()}You</span><span>${kidBlob()}${esc(S.child || "Child")}</span></div><div class="cal" style="height:${(t1 - t0) * ppm}px">${hrs.join("")}<div class="lanes">${items.map(b).join("")}</div></div><p class="xs muted">Full-width blocks are things you do together.</p>`;
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  lvq(b, e, a, k) {
    ui.lvq = lvqNew(b.dataset.s, S.levels[b.dataset.s] || 3);
    ui.lvqDone = null;
    sfx("flip");
    renderSheet(true);
  },
  lvqa(b, e, a, k) {
    if (b.dataset.v === "stop") ui.lvq = null;
    else {
      const lvl = lvqStep(ui.lvq, b.dataset.v === "1");
      if (lvl) {
        ui.lvqDone = { s: ui.lvq.s, lvl };
        ui.lvq = null;
      }
    }
    sfx("tap");
    renderSheet(true);
  },
  lvqset(b, e, a, k) {
    S.levels = { ...S.levels, [b.dataset.s]: +b.dataset.l };
    ui.lvqDone = null;
    _sess = null;
    sfx("ok");
    toast(`${SUBJ[b.dataset.s]} now plans from Class ${b.dataset.l}`);
    commit();
    renderSheet();
  },
  morejg(b, e, a, k) {
    ui.jg = (ui.jg || 0) + 1;
    sfx("flip");
    renderSheet();
  },
  quizgo(b, e, a, k) {
    sfx("flip");
    ui.qrun = null;
    ui.qzv = null;
    openSheet({ mode: "quizz" });
  },
  rfset(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "rfset" });
  },
  qzset(b, e, a, k) {
    const Z = (ui.qz = ui.qz || {}),
      v = b.dataset.v;
    Z[b.dataset.key] = /^\d+$/.test(v) ? +v : v;
    sfx("tap");
    renderSheet();
  },
  qzstart(b, e, a, k) {
    const Z = ui.qz,
      N = Z.by === "n" ? Z.n : Z.m * 2,
      P = quizPool(Z.s, Z.focus);
    if (!P.length) return;
    const head = Z.focus === "mix" ? P.slice(0, Math.ceil(N / 2)) : [],
      rest = P.filter((q) => !head.includes(q));
    for (let i = rest.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [rest[i], rest[j]] = [rest[j], rest[i]];
    }
    const qs = [...head, ...rest].slice(0, N);
    for (let i = qs.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [qs[i], qs[j]] = [qs[j], qs[i]];
    }
    ui.qrun = { s: Z.s, by: Z.by, qs, i: 0, res: [], end: Z.by === "m" ? Date.now() + Z.m * 60000 : null };
    clearInterval(ui.qtick);
    if (ui.qrun.end)
      ui.qtick = setInterval(() => {
        const R = ui.qrun;
        if (!R || ui.sheet?.mode !== "quizz" || R.saved) {
          clearInterval(ui.qtick);
          return;
        }
        const e = document.getElementById("qzleft"),
          l = Math.max(0, Math.round((R.end - Date.now()) / 1000));
        if (e) e.textContent = Math.floor(l / 60) + ":" + String(l % 60).padStart(2, "0");
        if (!l) renderSheet();
      }, 1000);
    sfx("ok");
    renderSheet();
  },
  qans(b, e, a, k) {
    const q = (window._qmap || {})[b.dataset.id];
    if (!q) return;
    const c = b.dataset.c != null ? +b.dataset.c : null,
      r = c != null ? c === q.ans : b.dataset.r === "1";
    qRecord(q, r);
    if (ui.sheet?.mode === "refresh") rfRecord(q, r);
    sfx(r ? "ok" : "flip");
    if (ui.sheet?.mode === "quizz" && ui.qrun) {
      const R = ui.qrun;
      if (R.cur?.id !== q.id) {
        R.cur = { id: q.id, r, c };
        R.res.push({ q, r, c });
      }
      qzKeep();
    } else {
      const d = ui.sheet?.date || today;
      S.rfa = { ...(S.rfa || {}), [d]: { ...((S.rfa || {})[d] || {}), [q.id]: { r, c } } };
    }
    commit();
    renderSheet();
  },
  qznext(b, e, a, k) {
    const R = ui.qrun;
    if (R) {
      R.i++;
      R.cur = null;
      qzKeep();
      save();
    }
    sfx("tap");
    renderSheet();
  },
  qzstop(b, e, a, k) {
    const R = ui.qrun;
    if (R) {
      R.qs = R.qs.slice(0, R.res.length);
      R.i = R.qs.length;
    }
    renderSheet();
  },
  qzagain(b, e, a, k) {
    ui.qrun = null;
    renderSheet();
  },
  qzend(b, e, a, k) {
    ui.qrun = null;
    goBack();
  },
  qzpast(b, e, a, k) {
    ui.qzv = b.dataset.id;
    renderSheet();
  },
  qzback(b, e, a, k) {
    ui.qzv = null;
    renderSheet();
  },
  qgen(b, e, a, k) {
    qGen();
  },
  rfday(b, e, a, k) {
    const R = RFS(),
      d = +b.dataset.d,
      days = R.days.includes(d) ? R.days.filter((x) => x !== d) : [...R.days, d];
    S.rfs = { ...(S.rfs || {}), days };
    delete (S.rfp || {})[today];
    sfx("tap");
    commit();
    renderSheet();
  },
  gtab(b, e, a, k) {
    ui.game = b.dataset.g;
    sfx("tap");
    renderSheet();
  },
  wk(b, e, a, k) {
    const u = dailyUnit();
    if (!u) return;
    const word = gameSet(u).words[dayNo % gameSet(u).words.length],
      g = gamesToday();
    g.cur = g.cur || "";
    const key = b.dataset.key;
    if (g.g.includes(word) || g.g.length >= 6) return;
    if (key === "DEL") {
      g.cur = g.cur.slice(0, -1);
      sfx("key");
    } else if (key === "ENTER") {
      if (g.cur.length === 5) {
        g.g.push(g.cur);
        warmProgress("play");
        const w = g.cur === word;
        g.cur = "";
        sfx(w ? "win" : g.g.length >= 6 ? "no" : "flip");
        if (w) confetti();
        S.updatedAt = Date.now();
        save();
      } else {
        sfx("no");
        toast("Five letters, please");
      }
    } else if (g.cur.length < 5) {
      g.cur += key;
      sfx("key");
    }
    renderSheet();
  },
  tf(b, e, a, k) {
    const u = dailyUnit(),
      q = gameSet(u).quiz[+b.dataset.i];
    gamesToday().tf[b.dataset.i] = +b.dataset.v;
    warmProgress("play");
    sfx((+b.dataset.v === 1) === q[1] ? "ok" : "no");
    if (Object.keys(gamesToday().tf).length === gameSet(u).quiz.length) setTimeout(() => sfx("win"), 300);
    commit();
  },
  odd(b, e, a, k) {
    const u = dailyUnit(),
      o = gameSet(u).odd[dayNo % gameSet(u).odd.length],
      g = gamesToday();
    if (!g.odd) {
      g.odd = b.dataset.w;
      warmProgress("play");
      sfx(g.odd === o[1] ? "win" : "no");
      if (g.odd === o[1]) confetti();
      commit();
    }
  },
});

/* DeepKids-track units: the unit's page and its cards, what counts as done, the unit planner, prep and buy lists */
/* Cards speak to the child. On each card ❤ saves it and 🔊 reads it aloud; 💬 asks DeepKids AI about it. */
const FXE = {
  summary: "✨",
  intro: "👀",
  story: "📖",
  terms: "🔤",
  explanations: "💡",
  how_we_found_out: "🕰️",
  challenging: "⚖️",
  big_questions: "🌌",
  roots: "🪷",
  games: "🎲",
  experiments: "🧪",
  activities: "🤸",
  projects: "🛠️",
  challenges: "🧩",
  worksheets: "📝",
  videos: "▶️",
  quiz: "❓",
  jokes: "😂",
  maths: "➗",
  applications: "⚙️",
  spotted: "🔍",
  did_you_know: "📰",
  photos: "📷",
  open_questions: "🔭",
  ask_kids: "🗣️",
  links: "🌐",
  buy: "🛒",
  song: "🎵",
};
const FXN = {
  games: "Game",
  experiments: "Experiment",
  activities: "Activity",
  projects: "Project",
  challenges: "Challenge",
};
const fxSt = () => {
  S.fx = S.fx || { pos: {}, done: {}, saved: {}, ref: {}, score: {} };
  for (const k of ["pos", "done", "saved", "ref", "score", "time", "day"]) S.fx[k] = S.fx[k] || {};
  return S.fx;
};
let FXCUR = 0,
  FXFROM = "", // the unit the family came from when they opened an earlier class's unit
  FXU = null,
  FXPU = {},
  FXCARDS = [],
  FXOBS = [],
  FXENDT = 0;
// the emoji of a step picture's activity, by the first letter of its id (e1, a2, g1, p1, c1)
const FXSTEPE = { e: "🧪", a: "🤸", g: "🎲", p: "🛠️", c: "🧩" };
// a unit picture that did not load: show the plain tile, and once try again when the service worker (which serves the
// pictures out of the unit's pack on the website) is ready, because the very first visit can ask before it is
function fxImgBad(i) {
  i.parentNode.classList.add("broken");
  if (i.dataset.again || !navigator.serviceWorker) return;
  i.dataset.again = 1;
  navigator.serviceWorker.ready.then(() => i.setAttribute("src", i.getAttribute("src")));
}
function fxImg(u, key, brief, cls) {
  // a picture is a url, or {src, credit} for a free-licence picture, shown whole with its credit. A picture not drawn yet
  // shows a plain tile with the part's emoji, never another picture: the same cover on every card looked like a mistake
  const p = u.img?.[key],
    url = p?.src || p,
    em = FXE[key.split(".")[0]] || FXSTEPE[key.split(".")[1]?.[0]] || "🎨";
  if (!url && !brief) return "";
  if (!url) return `<div class="fximg ${cls || ""} broken" data-e="${em}"></div>`;
  return `<div class="fximg ${cls || ""}${p?.credit ? " free" : ""}" data-e="${em}"><img loading="lazy" alt="${esc(brief || "")}" src="${esc(url)}" onerror="fxImgBad(this)" onload="this.parentNode.classList.remove('broken')">${p?.credit ? `<small class="fxcredit">${esc(p.credit)}</small>` : ""}</div>`;
}
const FXPAL = ["#FD8326", "#4CC9C0", "#8C93C7", "#53A373", "#FF8BB4", "#6DB4F2", "#FFD65C", "#B6D693"];
/* one shape for a "row" chart: "circle:red", "square", "triangle:blue", "rectangle", or "?" for the gap to fill */
const FXSHAPE = { red: "#d7372b", blue: "#2f6fb5", yellow: "#e8a317", green: "#3c8a3f", ink: "#1f2440" };
function fxShape(cell) {
  const [name, col] = String(cell).split(":"),
    f = FXSHAPE[col] || FXSHAPE.ink,
    body =
      {
        circle: `<circle cx="22" cy="22" r="17" fill="${f}"/>`,
        square: `<rect x="6" y="6" width="32" height="32" fill="${f}"/>`,
        rectangle: `<rect x="3" y="11" width="38" height="22" fill="${f}"/>`,
        triangle: `<path d="M22 5 L40 38 L4 38 Z" fill="${f}"/>`,
      }[name] ||
      `<rect x="5" y="5" width="34" height="34" rx="8" fill="none" stroke="${FXSHAPE.ink}" stroke-width="3" stroke-dasharray="5 4"/><text x="22" y="30" font-size="22" font-weight="700" text-anchor="middle" fill="${FXSHAPE.ink}">?</text>`;
  return `<svg class="fxshape" viewBox="0 0 44 44" role="img" aria-label="${esc(name)}">${body}</svg>`;
}
/* a round whole cut into equal parts (a laddu, a dosa, a roti), some parts shaded */
function fxDisc(r) {
  const n = r.parts,
    pt = (i) => [
      50 + 46 * Math.cos((2 * Math.PI * i) / n - Math.PI / 2),
      50 + 46 * Math.sin((2 * Math.PI * i) / n - Math.PI / 2),
    ],
    cuts =
      n > 1
        ? Array.from(
            { length: n },
            (_, i) => `<line x1="50" y1="50" x2="${pt(i)[0].toFixed(1)}" y2="${pt(i)[1].toFixed(1)}"/>`,
          ).join("")
        : "",
    on = Array.from(
      { length: r.shaded || 0 },
      (_, i) =>
        `<path d="M50 50 L${pt(i)[0].toFixed(1)} ${pt(i)[1].toFixed(1)} A46 46 0 0 1 ${pt(i + 1)[0].toFixed(1)} ${pt(i + 1)[1].toFixed(1)} Z" class="on"/>`,
    ).join("");
  return `<svg class="fxdisc" viewBox="0 0 100 100" role="img" aria-label="${esc(r.label || "round whole")}"><circle cx="50" cy="50" r="46"/>${on}${cuts}</svg>`;
}
/* a printable drawing area for a "draw it" question: empty labelled boxes, a big circle, or a ladder with empty rungs */
function fxFrame(c) {
  const ink = 'fill="none" stroke="#2B2340" stroke-width="2.5" stroke-dasharray="7 5"';
  if (c.shape === "circle")
    return `<svg viewBox="0 0 300 150" role="img" aria-label="An empty circle to draw in"><circle cx="150" cy="75" r="66" ${ink}/></svg>`;
  if (c.shape === "ladder") {
    const n = c.rungs || 6,
      step = 44,
      x0 = 22 + step / 2,
      xs = Array.from({ length: n }, (_, i) => x0 + step * i),
      y = (x, s) => 75 + s * 34 * Math.cos(((x - x0) * Math.PI) / step),
      strand = (s) =>
        `<path d="M10 ${y(10, s).toFixed(1)}${Array.from({ length: 97 }, (_, k) => ` L${10 + k * 3} ${y(10 + k * 3, s).toFixed(1)}`).join("")}" fill="none" stroke="#2B2340" stroke-width="2.5"/>`;
    return `<svg viewBox="0 0 300 150" role="img" aria-label="A twisted ladder with empty rungs to fill">${strand(1)}${strand(-1)}${xs.map((x) => `<line x1="${x}" x2="${x}" y1="${y(x, 1).toFixed(1)}" y2="${y(x, -1).toFixed(1)}" stroke="#2B2340" stroke-width="2" stroke-dasharray="4 4"/><rect x="${x - 8}" y="${(y(x, 1) - 8).toFixed(1)}" width="16" height="16" rx="3" fill="#fff" stroke="#2B2340" stroke-width="2"/><rect x="${x - 8}" y="${(y(x, -1) - 8).toFixed(1)}" width="16" height="16" rx="3" fill="#fff" stroke="#2B2340" stroke-width="2"/>`).join("")}</svg>`;
  }
  const L = c.labels || [],
    w = (280 - 14 * (L.length - 1)) / (L.length || 1);
  return `<svg viewBox="0 0 300 150" role="img" aria-label="Empty boxes to draw in">${L.map((t, i) => `<rect x="${10 + i * (w + 14)}" y="8" width="${w}" height="104" rx="10" ${ink}/><text x="${10 + i * (w + 14) + w / 2}" y="134" font-size="14" font-weight="700" text-anchor="middle" fill="#2B2340">${esc(t)}</text>`).join("")}</svg>`;
}
function fxChart(c) {
  if (!c) return "";
  const T = c.title ? `<p class="fxct">${esc(c.title)}</p>` : "",
    D = c.data || [];
  if (c.type === "table")
    return `<figure class="fxchart">${T}<div class="fxtbl"><table><tr>${(c.cols || []).map((h) => `<th>${esc(h)}</th>`).join("")}</tr>${(c.rows || []).map((r) => `<tr>${r.map((x) => `<td>${esc(x)}</td>`).join("")}</tr>`).join("")}</table></div></figure>`;
  if (c.type === "pie") {
    const tot = D.reduce((a, d) => a + d.value, 0) || 1;
    let a0 = -Math.PI / 2;
    const seg = D.map((d, i) => {
      const a1 = a0 + (2 * Math.PI * d.value) / tot,
        big = a1 - a0 > Math.PI ? 1 : 0,
        p = [
          [60 + 50 * Math.cos(a0), 60 + 50 * Math.sin(a0)],
          [60 + 50 * Math.cos(a1), 60 + 50 * Math.sin(a1)],
        ];
      a0 = a1;
      return `<path d="M60 60 L${p[0][0].toFixed(1)} ${p[0][1].toFixed(1)} A50 50 0 ${big} 1 ${p[1][0].toFixed(1)} ${p[1][1].toFixed(1)} Z" fill="${FXPAL[i % 8]}" stroke="#fff" stroke-width="2"/>`;
    }).join("");
    return `<figure class="fxchart">${T}<div class="fxpie"><svg viewBox="0 0 120 120" role="img" aria-label="${esc(c.title || "pie chart")}">${seg}<circle cx="60" cy="60" r="24" fill="var(--bg)"/></svg><ul>${D.map((d, i) => `<li><i style="background:${FXPAL[i % 8]}"></i>${esc(d.label)} <b>${esc(d.value)}${c.unit || "%"}</b></li>`).join("")}</ul></div></figure>`;
  }
  if (c.type === "dots")
    return `<figure class="fxchart">${T}<div class="fxcount">${(c.rows || []).map((r) => `<div class="fxcrow"><span class="fxclab">${esc(r.label || "")}</span><span class="fxcdots">${Array.from({ length: r.n }, (_, i) => `<i class="${i % 5 === 4 ? "gap" : ""}"></i>`).join("")}${Array.from({ length: r.more || 0 }, (_, i) => `<i class="more${(r.n + i) % 5 === 4 ? " gap" : ""}"></i>`).join("")}</span></div>`).join("")}</div></figure>`;
  if (c.type === "strip")
    return `<figure class="fxchart">${T}<div class="fxstrips">${(c.rows || []).map((r) => `<div class="fxstrip"><span class="fxclab">${esc(r.label || "")}</span>${r.round ? fxDisc(r) : `<span class="fxstripbar" style="width:${r.width || 100}%">${Array.from({ length: r.parts }, (_, i) => `<i class="${i < (r.shaded || 0) ? "on" : ""}"></i>`).join("")}</span>`}</div>`).join("")}</div></figure>`;
  if (c.type === "row")
    return `<figure class="fxchart">${T}<div class="fxcount">${(c.rows || []).map((r) => `<div class="fxcrow"><span class="fxclab">${esc(r.label || "")}</span><span class="fxcdots">${(r.cells || []).map(fxShape).join("")}</span></div>`).join("")}</div></figure>`;
  if (c.type === "balance") {
    const side = (b, x) =>
        `<g transform="translate(${x} ${54 + b.dy})"><line x1="-34" x2="34" y1="0" y2="0" class="fxbeam"/>${Array.from({ length: b.n }, (_, i) => `<circle cx="${-30 + (i % 6) * 12}" cy="${-8 - Math.floor(i / 6) * 12}" r="5" class="fxbean"/>`).join("")}<text x="0" y="16" text-anchor="middle" class="fxbtxt">${esc(b.label || "")}</text></g>`,
      lo = c.tilt === "left" ? [15, -15] : c.tilt === "right" ? [-15, 15] : [0, 0],
      a = { ...c.left, dy: lo[0] },
      z = { ...c.right, dy: lo[1] },
      ang = c.tilt === "left" ? -8 : c.tilt === "right" ? 8 : 0;
    return `<figure class="fxchart">${T}<svg viewBox="0 0 300 110" role="img" aria-label="${esc(c.title || "balance")}"><line x1="150" y1="30" x2="150" y2="104" class="fxbeam"/><line x1="40" y1="30" x2="260" y2="30" class="fxbeam" transform="rotate(${ang} 150 30)"/>${side(a, 70)}${side(z, 230)}</svg></figure>`;
  }
  if (c.type === "sum")
    return `<figure class="fxchart">${T}<div class="fxwork">${(c.rows || []).map((r) => `<div>${esc(r)}</div>`).join("")}<div class="fxworkans">${esc(c.answer || "?")}</div></div></figure>`;
  if (c.type === "frame") return `<figure class="fxchart">${T}${fxFrame(c)}</figure>`;
  if (c.type === "scale") {
    const mn = c.min ?? 0,
      mx = c.max ?? 10,
      st = c.step || 1,
      W = 300,
      x = (v) => 20 + ((W - 40) * (v - mn)) / (mx - mn);
    let ticks = "";
    for (let v = mn; v <= mx + 1e-9; v += st) {
      const major = Math.abs(v - Math.round(v)) < 1e-9;
      ticks += `<line x1="${x(v)}" x2="${x(v)}" y1="40" y2="${major ? 62 : 52}" stroke="#2B2340" stroke-width="${major ? 2 : 1}"/>${major ? `<text x="${x(v)}" y="78" font-size="12" text-anchor="middle" fill="#2B2340">${v}</text>` : ""}`;
    }
    return `<figure class="fxchart">${T}<svg viewBox="0 0 ${W} 110" role="img" aria-label="${esc(c.title || "scale")}"><rect x="8" y="30" width="${W - 16}" height="56" rx="12" fill="#FFF3D6" stroke="#E9C9A0" stroke-width="2"/>${ticks}${c.value != null ? `<polygon points="${x(c.value)},38 ${x(c.value) - 8},18 ${x(c.value) + 8},18" fill="#F2575A"/><line x1="${x(c.value)}" x2="${x(c.value)}" y1="36" y2="66" stroke="#F2575A" stroke-width="3"/>` : ""}<text x="${W - 14}" y="102" font-size="12" text-anchor="end" fill="#7C7088">${esc(c.unit || "")}</text></svg></figure>`;
  }
  const mx = Math.max(1, ...D.map((d) => +d.value || 0)),
    stp = [1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000].find((v) => v * 4 >= mx) || Math.ceil(mx / 4),
    nice = stp * 4,
    H = 170,
    W = Math.max(300, D.length * 78),
    bw = Math.min(46, ((W - 50) / D.length) * 0.62),
    y = (v) => 20 + (H - 20) * (1 - v / nice),
    xs = (i) => 44 + ((i + 0.5) * (W - 54)) / D.length;
  let grid = "";
  for (let k = 0; k <= 4; k++) {
    const v = stp * k;
    grid += `<line x1="40" x2="${W - 6}" y1="${y(v)}" y2="${y(v)}" stroke="#F0E2D2"/><text x="34" y="${y(v) + 4}" font-size="11" text-anchor="end" fill="#7C7088">${v}</text>`;
  }
  const marks =
    c.type === "line"
      ? `<polyline fill="none" stroke="#FD8326" stroke-width="3" stroke-linejoin="round" points="${D.map((d, i) => xs(i) + "," + y(d.value)).join(" ")}"/>${D.map((d, i) => `<circle cx="${xs(i)}" cy="${y(d.value)}" r="4.5" fill="#FD8326"/>`).join("")}`
      : D.map(
          (d, i) =>
            `<rect x="${xs(i) - bw / 2}" y="${y(d.value)}" width="${bw}" height="${H - y(d.value)}" rx="6" fill="${FXPAL[i % 8]}"/><text x="${xs(i)}" y="${y(d.value) - 6}" font-size="13" font-weight="700" text-anchor="middle" fill="#2B2340">${esc(d.value)}</text>`,
        ).join("");
  return `<figure class="fxchart">${T}<div class="fxsvgw"><svg viewBox="0 0 ${W} ${H + 52}" role="img" aria-label="${esc(c.title || "chart")}">${grid}${marks}${D.map(
    (d, i) => {
      const w = String(d.label).split(" "),
        h = Math.ceil(w.length / 2),
        l1 = w.slice(0, h).join(" "),
        l2 = w.slice(h).join(" ");
      return `<text x="${xs(i)}" y="${H + 15}" font-size="11.5" text-anchor="middle" fill="#2B2340">${d.emoji ? esc(d.emoji) + " " : ""}${esc(l1)}${l2 ? `<tspan x="${xs(i)}" dy="13">${esc(l2)}</tspan>` : ""}</text>`;
    },
  ).join(
    "",
  )}<text x="${(W + 40) / 2}" y="${H + 44}" font-size="11" text-anchor="middle" fill="#7C7088">${esc(c.x || "")}</text></svg></div>${c.y ? `<p class="fxsm fxyl">↑ ${esc(c.y)}</p>` : ""}</figure>`;
}
/* drawn step scenes: "ramp" (a board lifted on books, with a ruler) and "pull" (something pulled with a forcemeter) */
function fxObj(kind, x, y, ang) {
  const t = `translate(${x} ${y}) rotate(${ang})`;
  if (kind === "sock")
    return `<g transform="${t}"><path d="M-22 -26 h16 v14 q0 10 12 10 h14 q6 0 6 6 v4 h-48 z" fill="#FF8BB4" stroke="#2B2340" stroke-width="2"/></g>`;
  if (kind === "box" || kind === "sledge")
    return `<g transform="${t}"><rect x="-26" y="-30" width="52" height="30" rx="4" fill="#E9C9A0" stroke="#2B2340" stroke-width="2"/>${kind === "sledge" ? `<path d="M-30 0 h60 q6 0 8 -6" fill="none" stroke="#2B2340" stroke-width="3"/>` : `<path d="M-26 -18 h52" stroke="#C9A97E" stroke-width="2"/>`}</g>`;
  if (kind === "brick")
    return `<g transform="${t}"><rect x="-28" y="-18" width="56" height="18" rx="2" fill="#D9661A" stroke="#2B2340" stroke-width="2"/></g>`;
  return `<g transform="${t}"><path d="M-28 0 h56 q4 -14 -10 -16 l-14 -2 q-6 -12 -18 -12 h-8 q-8 0 -8 10 z" fill="#53A373" stroke="#2B2340" stroke-width="2"/><rect x="-28" y="-4" width="58" height="5" rx="2" fill="#2B2340"/></g>`;
}
function fxScene(sc) {
  const W = 300,
    H = 190,
    fl = 170;
  if (sc.scene === "pull") {
    const surf =
      sc.surface === "sand"
        ? `<rect x="0" y="${fl}" width="${W}" height="20" fill="#F2D59B"/>${[...Array(30)].map((_, i) => `<circle cx="${(i * 37) % W}" cy="${fl + 4 + ((i * 7) % 12)}" r="1.6" fill="#C9A060"/>`).join("")}`
        : sc.surface === "carpet"
          ? `<rect x="0" y="${fl}" width="${W}" height="20" fill="#B9A3D9"/>`
          : `<rect x="0" y="${fl}" width="${W}" height="20" fill="#E9DCC6"/>`;
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(sc.caption || "pulling with a forcemeter")}">${surf}${fxObj(sc.object || "shoe", 70, fl, 0)}<line x1="98" y1="${fl - 10}" x2="160" y2="${fl - 30}" stroke="#2B2340" stroke-width="2"/>
      <g transform="translate(160 ${fl - 42})"><rect x="0" y="0" width="80" height="24" rx="10" fill="#FFF3D6" stroke="#2B2340" stroke-width="2"/><path d="M8 12 l6 -7 l6 14 l6 -14 l6 14 l6 -14 l6 7" fill="none" stroke="#7C7088" stroke-width="2"/>${sc.reading != null ? `<text x="40" y="-8" text-anchor="middle" font-size="15" font-weight="800" fill="#D9661A">${esc(sc.reading)} N</text>` : ""}</g>
      <circle cx="254" cy="${fl - 30}" r="13" fill="#C68A5E" stroke="#2B2340" stroke-width="2"/><path d="M200 ${fl - 60} h40 l-8 -6 m8 6 l-8 6" fill="none" stroke="#FD8326" stroke-width="3" stroke-linecap="round"/></svg>`;
  }
  const h = Math.min(110, (sc.height || 0) * 7.5),
    ax = 40,
    bx = 250,
    ang = Math.atan2(h, bx - ax),
    deg = (-ang * 180) / Math.PI,
    len = Math.hypot(bx - ax, h),
    f = sc.slide ? 0.22 : 0.7,
    ox = ax + Math.cos(ang) * len * f,
    oy = fl - Math.sin(ang) * len * f - 6;
  const books =
    h > 0
      ? [...Array(Math.max(1, Math.round(h / 16)))]
          .map(
            (_, i) =>
              `<rect x="${bx - 18}" y="${fl - (i + 1) * Math.min(16, h / Math.max(1, Math.round(h / 16)))}" width="40" height="${Math.min(16, h / Math.max(1, Math.round(h / 16))) - 1}" rx="2" fill="${["#6DB4F2", "#FF8BB4", "#FFD65C", "#4CC9C0", "#8C93C7", "#B6D693", "#FD8326"][i % 7]}" stroke="#2B2340" stroke-width="1"/>`,
          )
          .join("")
      : "";
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(sc.caption || "a board lifted at one end")}"><rect x="0" y="${fl}" width="${W}" height="20" fill="#E9DCC6"/>${books}
    <line x1="${ax}" y1="${fl - 3}" x2="${bx}" y2="${fl - h - 3}" stroke="#A8794A" stroke-width="8" stroke-linecap="round"/>${fxObj(sc.object || "shoe", ox, oy, deg)}
    ${sc.slide ? `<path d="M${ox + 34} ${oy - 18} l16 ${-16 * Math.tan(ang)} M${ox + 38} ${oy - 6} l16 ${-16 * Math.tan(ang)}" stroke="#FD8326" stroke-width="3" stroke-linecap="round"/>` : ""}
    ${sc.lift ? `<path d="M${bx + 28} ${fl - h + 8} v-30 m-6 8 l6 -8 l6 8" fill="none" stroke="#FD8326" stroke-width="3" stroke-linecap="round"/>` : ""}
    ${sc.ruler ? `<rect x="${bx + 30}" y="${fl - 115}" width="14" height="115" fill="#FFF3D6" stroke="#2B2340" stroke-width="1.5"/>${[...Array(12)].map((_, i) => `<line x1="${bx + 30}" x2="${bx + (i % 5 ? 36 : 40)}" y1="${fl - i * 10}" y2="${fl - i * 10}" stroke="#2B2340"/>`).join("")}<line x1="${bx + 22}" x2="${bx + 48}" y1="${fl - h - 3}" y2="${fl - h - 3}" stroke="#F2575A" stroke-width="2.5"/><text x="${bx + 14}" y="${fl - h - 8}" font-size="13" font-weight="800" text-anchor="end" fill="#F2575A">${esc(sc.height)} cm</text>` : ""}</svg>`;
}
function fxSetup(u, x, small) {
  const L = x?.setup || [];
  if (!L.length) return "";
  return `<div class="fxsetup${small ? " small" : ""}">${small ? `<p class="fxsm"><b>See how it's done:</b> ${esc(x.title)}</p>` : `<p class="fxeb">How it's done</p>`}<div class="fxsetrow">${L.map((st, i) => `<figure>${st.scene ? fxScene(st) : fxImg(u, `setup.${x.id}.${i}`, st.art || "", "fxsq")}<figcaption>${esc(st.caption || "")}</figcaption></figure>`).join("")}</div></div>`;
}
// every step of an activity shows that activity's pictures, so the child sees what to do while doing it
const fxHasPics = (u, x) => (x.setup || []).some((st, i) => st.scene || u.img?.[`setup.${x.id}.${i}`]);
const fxHow = (u, o) => {
  if (Array.isArray(o?.show) && o.show.length)
    return fxSetup(u, { setup: o.show, title: "", id: "show" }, true).replace(
      "<b>How the  works:</b>",
      "<b>What happens:</b>",
    );
  if (!o?.how) return "";
  for (const k of Object.keys(FXN)) for (const x of u[k] || []) if (x.id === o.how) return fxSetup(u, x, true);
  return "";
};
// on a question card the experiment it came from stays folded away until it is wanted
const fxLook = (u, o) => {
  const h = fxHow(u, o);
  return h ? `<details class="fxlook"><summary>Look at the experiment again</summary>${h}</details>` : "";
};
function fxSongHtml(sg) {
  return `<span class="fxeb">🎵 Song · about ${Math.round((sg.seconds || 0) / 60)} min</span><h2>${esc(sg.title)}</h2><p class="fxsm">Words: ${esc(sg.lyrics_by)}. Music: a first draft made by DeepKids; play it and sing along.</p>
  ${sg.audio ? `<audio class="fxaudio" controls preload="none" src="${sg.audio}"></audio>` : ""}
  <div class="fxlyr">${sg.sections
    .map(
      (sec) =>
        `<div class="fxsec"><span class="fxeb">${esc(sec.name)}</span>${sec.lines
          .map((l) => {
            const c = (sg.chords || []).find((x) => x.text === l);
            return `<p>${c ? `<span class="fxchd">${esc(c.chords.join(" "))}</span>` : ""}${esc(l)}</p>`;
          })
          .join("")}</div>`,
    )
    .join("")}</div>
  ${sg.abc ? `<button class="fxb" aria-pressed="false" data-fx="sheet" data-id="${esc(sg.id)}">🎼 Show the sheet music</button><div class="fxsheet" hidden></div>` : ""}`;
}
function fxSheet(b) {
  const sg = DATA.songs?.[b.dataset.id],
    box = b.nextElementSibling;
  box.hidden = false;
  b.remove();
  const draw = () => {
    try {
      window.ABCJS.renderAbc(box, sg.abc, { responsive: "resize", add_classes: true });
    } catch (e) {
      box.innerHTML = `<pre>${esc(sg.abc)}</pre>`;
    }
  };
  if (window.ABCJS) return draw();
  box.textContent = "Loading the sheet music…";
  const sc = document.createElement("script");
  sc.src = "https://cdn.jsdelivr.net/npm/abcjs@6.4.4/dist/abcjs-basic-min.js";
  sc.onload = draw;
  sc.onerror = () => {
    box.innerHTML = `<p class="fxsm">Couldn't load the music drawing. Here it is as text:</p><pre>${esc(sg.abc)}</pre>`;
  };
  document.head.appendChild(sc);
}
/* the one dialog every DeepKids unit, song and refresher opens in; made on first use. On a phone or tablet it is a full
   screen on top of everything. On a big screen it is not modal: it sits in the page area, so the side bar and the logo
   stay in view and in use */
function fxDialog() {
  let d = document.getElementById("fxDlg");
  if (d) return d;
  d = document.createElement("dialog");
  d.id = "fxDlg";
  d.className = "fxdlg";
  document.body.appendChild(d);
  d.addEventListener("click", fxClick);
  d.addEventListener("cancel", fxBack);
  return d;
}
// the phone's back gesture, or Escape: an open part folds away first, then the unit closes. On a big screen the unit is
// not a pop-up, so Escape comes from the page; a pop-up that is open on top (a sheet, the chat) takes it instead
function fxBack(e) {
  if (
    e.type === "keydown" &&
    (e.key !== "Escape" || !document.getElementById("fxDlg")?.open || document.querySelector("dialog:modal"))
  )
    return;
  e.preventDefault();
  FXSI >= 0 ? fxMap() : fxClose();
}
// put a page in the unit dialog and show it
function fxShow(html) {
  const d = fxDialog();
  d.innerHTML = html;
  if (d.open) return d;
  if (matchMedia("(min-width: 900px)").matches) {
    if (sheet.open) sheet.close();
    d.show();
  } else d.showModal();
  return d;
}
// scroll to a card or a part, gently unless the family has asked their device for less motion
function fxScrollTo(el, block = "start") {
  el?.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block });
}
// a song or a refresher: a slim bar with its name and a close button, then its cards in one column
function fxSolo(name, cards) {
  fxUnwatch();
  fxShow(
    `<div class="fxpage"><div class="fxsolo"><b>${name}</b><button class="fxround" data-fx="close" aria-label="Close">${icon("close")}</button></div><div class="fxstack">${cards}</div></div>`,
  );
}
function fxOpenSong(id) {
  const sg = DATA.songs?.[id];
  if (!sg) return;
  FXSI = -2;
  fxSolo("🎵 Song", `<section class="fxc"><div class="fxtxt">${fxSongHtml(sg)}</div></section>`);
}
/* an activity, experiment, game, project or challenge: one opening card that says what we are doing and why, what is
   needed and how it is done (title, things to gather, safety and the pictures are said once, here), then one card for
   each step with only that step on it, then what to write down at the end */
function fxFlowCards(u, kind, x) {
  const C = [],
    n = x.flow.length,
    // a picture for every step: each step shows its own, and the row of all of them is not needed. With no pictures at all the row would only repeat the steps, so it is left out
    own = Array.isArray(x.setup) && x.setup.length === n && fxHasPics(u, x),
    why = x.context || x.problem || x.question || x.flow[0]?.context || "";
  C.push({
    key: "flow." + x.id,
    kind,
    html: `${fxImg(u, "flow." + x.id, x.title)}<div class="fxtxt"><span class="fxeb">${FXE[kind]} ${FXN[kind]} · ${x.mins} min${x.days > 1 ? ` · ${x.days} days` : ""}${x.players ? ` · ${esc(x.players)}` : ""}</span>
    ${why ? `<div class="fxwhat"><b>What we are doing, and why</b><p>${esc(why)}</p></div>` : ""}
    ${x.problem && x.problem !== why ? `<p><b>The problem:</b> ${esc(x.problem)}</p>` : ""}${x.question && x.question !== why ? `<p><b>Question:</b> ${esc(x.question)}</p>` : ""}${x.predict ? `<p><b>Predict first:</b> ${esc(x.predict)}</p>` : ""}${x.fair_test ? `<p class="fxpo"><b>Fair test:</b> ${esc(x.fair_test)}</p>` : ""}
    ${
      (x.materials || []).length
        ? `<div class="fxneed"><b>You need</b>${x.materials
            .map((m) => {
              const it = typeof m === "string" ? m : m.item,
                bb = m.buy && u.buy.find((b) => b.id === m.buy);
              return `<span>• ${esc(it)}${bb ? ` <a target="_blank" rel="noopener" href="${esc(bb.url)}">🛒 get it</a>` : ""}</span>`;
            })
            .join("")}</div>`
        : ""
    }
    ${x.safety && !/^(none|no special|not needed|nothing)\b/i.test(x.safety) ? `<p class="fxsm">⚠️ ${esc(x.safety)}</p>` : ""}${x.days > 1 && x.schedule ? `<p class="fxsm"><b>Over ${x.days} days:</b> ${x.schedule.map((s) => `Day ${s.day}: ${esc(s.what)}`).join(" · ")}</p>` : ""}
    ${own || !fxHasPics(u, x) ? "" : fxSetup(u, x)}${x.printables ? `<button class="fxb" data-fx="print" data-id="${x.id}">🖨️ Print the game</button>` : ""}${x.example_chart ? `<p class="fxsm"><b>What results might look like (made-up example):</b></p>${fxChart(x.example_chart)}` : ""}<p class="fxhint">${x.printables ? "The game pieces, then " : ""}${n} step${n === 1 ? "" : "s"}, one at a time ↓</p></div>`,
  });
  if (x.printables)
    C.push({
      key: "pieces." + x.id,
      kind,
      // the pieces' kind is a class: cards, board (styled "board") or tokens (styled "tokens")
      html: `<div class="fxtxt"><span class="fxeb">🃏 The game pieces</span><p class="fxsm">Print them, or play straight from the screen. Tap a card to pick it.</p>${x.printables.map((p) => `<h3>${esc(p.title)}</h3><div class="fxpieces ${p.kind.replace(/\W/g, "")}">${p.items.map((it, j) => fxPiece(it, j, p.kind)).join("")}</div>${p.items.some((it) => it.b) ? `<p class="fxhint">Tap a card to turn it over.</p>` : ""}`).join("")}${x.rules?.length ? `<h3>How to play</h3><ol>${x.rules.map((r) => `<li>${esc(r)}</li>`).join("")}</ol>` : ""}<button class="fxb" data-fx="print" data-id="${x.id}">🖨️ Print the pieces</button></div>`,
    });
  x.flow.forEach((s, i) => {
    const st = own && x.setup[i],
      pic = st && (st.scene || u.img?.[`setup.${x.id}.${i}`]);
    C.push({
      key: `step.${x.id}.${s.id}`,
      kind,
      step: s,
      label: `Step ${i + 1} of ${n} · ${s.mins} min`,
      html: `<div class="fxtxt fxstp">${pic ? (st.scene ? `<div class="fxscene">${fxScene(st)}</div>` : fxImg(u, `setup.${x.id}.${i}`, st.art || "", "fxsq")) : fxHow(u, s)}${s.adult ? `<p class="fxadult">🧑 A grown-up needs to be here for this step.</p>` : ""}
    <p class="fxkid"><b class="fxnum">${i + 1}</b>${esc(s.kid)}</p>${fxChart(s.chart)}
    ${s.check ? fxMcq(u, `chk.${x.id}.${s.id}`, s.check.q, s.check.options, s.check.a, s.check.why || "", s.check) : ""}${s.wait ? `<p class="fxsm">⏳ ${esc(s.wait)}: DeepKids brings this back on the right day.</p>` : ""}
    ${s.think ? `<p class="fxthink">🤔 ${esc(s.think)}</p>` : !s.check && s.ask?.[0]?.q ? `<p class="fxthink">💬 ${esc(s.ask[0].q)}</p>` : ""}<button class="fxb fxdone" data-fx="done" data-key="step.${x.id}.${s.id}">✓ Done</button></div>`,
    });
  });
  if (kind === "challenges")
    C.push({
      key: "sol." + x.id,
      kind,
      html: `<div class="fxtxt"><span class="fxeb">🧩 Solutions</span><h3>Usual solutions</h3><ul>${x.general.map((g) => `<li>${esc(g)}</li>`).join("")}</ul><h3>Creative solutions</h3><ul>${x.creative.map((g) => `<li>${esc(g)}</li>`).join("")}</ul><h3>Your turn</h3><p>${esc(x.your_turn)}</p></div>`,
    });
  if (x.record)
    C.push({
      key: "rec." + x.id,
      kind,
      html: `<div class="fxtxt"><span class="fxeb">✍️ What did you find?</span><p>${esc(x.record)}</p>${Array.isArray(x.results_table) ? `<p class="fxsm"><b>Draw this table in your notebook, with these columns:</b></p><ul>${x.results_table.map((c) => `<li>${esc(c)}</li>`).join("")}</ul>` : ""}</div>`,
    });
  return C;
}
function fxMcq(u, key, q, opts, a, why, it) {
  return `<div class="fxq" data-key="${esc(key)}" data-a="${a}" data-why="${esc(why || "")}">${fxLook(u, it)}${fxChart(it?.chart)}<p class="fxqq">${esc(q)}</p>${opts.map((o, i) => `<button class="fxopt" data-fx="opt" data-i="${i}">${esc(String(o))}</button>`).join("")}<p class="fxwhy" hidden></p>${it?.answer_chart ? `<div class="fxach" hidden>${fxChart(it.answer_chart)}</div>` : ""}</div>`;
}
function fxItem(u, key, it, i, n) {
  const head = `<span class="fxeb">Question ${i + 1} of ${n}</span>`,
    opts = it.opts || it.options || (it.t === "odd" ? it.items : null),
    // an odd-one-out gives its answer as a place in the list or as the words themselves
    at =
      typeof it.a === "number"
        ? it.a
        : (opts || []).findIndex((x) => String(x).toLowerCase() === String(it.a).toLowerCase());
  if (it.t === "mcq") return head + fxMcq(u, key, it.p, opts, it.a, it.why, it);
  if (it.t === "odd" && opts && at >= 0) return head + fxMcq(u, key, it.p, opts, at, it.why, it);
  if (it.t === "truefalse") return head + fxMcq(u, key, it.p, ["True", "False"], it.a ? 0 : 1, it.why, it);
  if (it.t === "fill")
    return (
      head +
      `<div class="fxq" data-key="${esc(key)}">${fxLook(u, it)}${fxChart(it.chart)}<p class="fxqq">${esc(it.p)}</p>${it.bank ? `<p class="fxsm">Choose from: ${it.bank.map(esc).join(" · ")}</p>` : ""}<input class="fxin" placeholder="Type your answer"><button class="fxb" data-fx="fill" data-ans="${esc(JSON.stringify(it.a))}" data-why="${esc(it.why)}">Check</button><p class="fxwhy" hidden></p></div>`
    );
  const lines = (L, ordered) =>
      `<${ordered ? "ol" : "ul"} class="fxlist">${L.map((x) => `<li>${x}</li>`).join("")}</${ordered ? "ol" : "ul"}>`,
    pair = ([x, y]) => `${esc(x)} <span class="fxarr">→</span> <b>${esc(y)}</b>`,
    right = it.t === "match" ? it.pairs.map((p) => p[1]).sort() : [],
    letter = (y) => "ABCDEFGH"[right.indexOf(y)];
  // the answer, one point to a line
  const ans =
    it.t === "sort"
      ? lines(it.items.map(pair))
      : it.t === "match"
        ? `<ul class="fxlist fxnone">${it.pairs.map(([x, y], i) => `<li>${i + 1}. ${esc(x)} <span class="fxarr">→</span> <b>${letter(y)}. ${esc(y)}</b></li>`).join("")}</ul>`
        : it.t === "order"
          ? lines((Array.isArray(it.a) ? it.a : it.items).map(esc), true)
          : it.t === "forces"
            ? lines(it.a.map((f) => `${esc(f.name)}: <b>${esc(f.dir)}</b>`))
            : it.t === "draw"
              ? `<p>Your drawing should show: ${esc(String(it.a))}</p>`
              : `<p>${esc(String(it.a))}</p>`;
  // pick a side: two or three real points of view; the child chooses one, argues for it, then answers back from another
  const views = (it.views || []).map((v) => `<p><b>${esc(v.who)}:</b> “${esc(v.says)}”</p>`).join("");
  // the question side: what to do, then the things to work on, one to a line
  const body =
    it.t === "match"
      ? `<p class="fxsm">Match each number on the left to a letter on the right:</p><div class="fxtwo">${lines(
          it.pairs.map((p) => esc(p[0])),
          true,
        )}<ol class="fxlist fxabc">${right.map((y) => `<li>${esc(y)}</li>`).join("")}</ol></div>`
      : it.t === "sort"
        ? `<div class="fxcats">${it.cats.map((c) => `<b>${esc(c)}</b>`).join("")}</div>${lines(it.items.map((x) => esc(x[0])))}`
        : it.t === "order"
          ? lines((it.items || it.a).slice().sort().map(esc))
          : it.t === "forces"
            ? `<p class="fxsm">Draw an arrow for each:</p>${lines(it.options.map(esc))}`
            : it.t === "perspective"
              ? `<div class="fxviews">${views}</div><p class="fxsm">${esc(it.ask)}</p>`
              : it.t === "label" && (it.labels || it.items)
                ? `<p class="fxsm">Put these on the picture:</p>${lines((it.labels || it.items).map(esc))}`
                : `<p class="fxsm">${it.t === "draw" ? "Draw it on paper." : "Say it out loud or write it on paper."}</p>`;
  const q = it.t === "sort" ? it.p.replace(/^Sort (these|them|each one)\.\s*/i, "") : it.p;
  return (
    head +
    `<div class="fxq">${fxLook(u, it)}${fxChart(it.chart)}<p class="fxqq">${esc(q)}</p>${body}<details class="fxask"><summary>Show the answer</summary>${ans}<p class="fxsm"><b>Why?</b> ${esc(it.why)}</p>${fxChart(it.answer_chart)}</details></div>`
  );
}
function fxCarousel(u, pre, items, title) {
  return `<div class="fxstack">${items.map((it, i) => `<div class="fxslide">${fxItem(u, `${pre}.${i}`, it, i, items.length)}</div>`).join("")}</div>`;
}
const FXORDER = [
  "intro",
  "activities",
  "experiments",
  "terms",
  "explanations",
  "videos",
  "how_we_found_out",
  "story",
  "games",
  "worksheets",
  "quiz",
  "applications",
  "maths",
  "projects",
  "challenges",
  "big_questions",
  "open_questions",
  "challenging",
  "roots",
  "spotted",
  "did_you_know",
  "ask_kids",
  "photos",
  "models",
  "jokes",
  "song",
  "links",
  "buy",
];
// the last of these are extras to dip into: they are not scheduled and a unit is finished without them
const FXOPT = new Set(["spotted", "did_you_know", "ask_kids", "photos", "models", "jokes", "song", "links", "buy"]);
// the field a unit belongs to, for the words on its cards
const fxWho = (u) =>
  u.id.startsWith("math.") ? ["Mathematicians", "mathematicians", "maths"] : ["Scientists", "scientists", "science"];
function fxCards(u) {
  const C = [],
    SL = [],
    add = (key, html, say, extra) => C.push({ key, html, say, ...(extra || {}) }),
    st = u.story;
  const order = u.plan.default_order.filter((o) => o !== "agreed"), // what we know for sure is part of how it really works
    folded = fxFoldAgreed(u);
  if (u.roots && !order.includes("roots")) order.push("roots");
  if (u.how_we_found_out && !order.includes("how_we_found_out")) order.push("how_we_found_out");
  for (const k of [
    "videos",
    "jokes",
    "maths",
    "applications",
    "photos",
    "models",
    "spotted",
    "did_you_know",
    "ask_kids",
    "song",
    "links",
    "buy",
  ])
    if (!order.includes(k)) order.push(k);
  const all = {};
  for (const k of Object.keys(FXN)) for (const x of u[k] || []) all[x.id] = [k, x];
  for (const w of u.worksheets) all[w.id] = ["worksheets", w];
  // the same teaching order in every unit: notice, try, explain, practise, apply, go deeper; each part only refers to earlier ones
  const rk = (o) => {
    const i = FXORDER.indexOf(all[o]?.[0] || o);
    return i < 0 ? FXORDER.length : i;
  };
  order.sort((a, b) => rk(a) - rk(b));
  for (const o of order) {
    const n0 = C.length;
    fxOne(o);
    const got = C.slice(n0);
    if (got.length) {
      const m = fxSecMeta(u, o, all[o]);
      got.forEach((c) => (c.sec = m.id));
      SL.push({ ...m, n: got.length });
    }
  }
  C.sections = SL;
  return C;
  function fxOne(o) {
    if (all[o]) {
      const [k, x] = all[o];
      if (k === "worksheets")
        add(
          "ws." + x.id,
          `${fxImg(u, "ws." + x.id, "")}<div class="fxtxt"><span class="fxeb">📝 Worksheet · ${esc(x.tier)} · ${x.items.length} questions · ${x.mins} min</span>${fxCarousel(u, "ws." + x.id, x.items)}<div class="fxrow"><button class="fxb" data-fx="print" data-id="${x.id}">🖨️ Print with answer key</button><button class="fxb" data-fx="photo">📷 Check my paper</button><button class="fxb" data-fx="paper" data-id="${x.id}">✔ We did it on paper</button></div></div>`,
          x.title,
          { wide: 1 },
        );
      else C.push(...fxFlowCards(u, k, x));
      return;
    }
    switch (o) {
      case "summary":
        break;
      case "intro":
        add(
          "intro",
          `${fxImg(u, "intro", u.intro.art)}<div class="fxtxt"><span class="fxeb">${u.id.startsWith("math.") ? "🧩 Puzzle · try it first" : "👀 Before we begin"}</span><h2>${esc(u.intro.hook)}</h2>${u.intro.chart ? fxChart(u.intro.chart) : ""}${u.id.startsWith("math.") ? `<details class="fxask"><summary>What is this about?</summary><p>${esc(u.intro.text)}</p></details>` : `<p>${esc(u.intro.text)}</p>`}</div>`,
          u.intro.hook + " " + u.intro.text,
        );
        break;
      case "story":
        [st, ...(u.more_stories || [])].forEach((sx, n) => {
          const k = n ? "story" + (n + 1) : "story",
            P = sx.text,
            per = Math.ceil(P.length / 5);
          add(
            k,
            `${fxImg(u, k + ".0", sx.art?.[0], "fxhero")}<div class="fxtxt"><span class="fxeb">📖 ${n ? "Another story" : "Story"} · ${sx.mins} min · read aloud</span><h1>${esc(sx.title)}</h1><p class="fxsm">${esc(sx.note || "")}</p><button class="fxb" data-fx="readall" data-n="${n}">🔊 Read the whole story to me</button></div>`,
            sx.title,
          );
          for (let i = 0; i < P.length; i += per) {
            const pg = i / per,
              img = [k + ".2", k + ".3", k + ".4", k + ".5"][pg - 1];
            add(
              k + ".p" + pg,
              `${pg ? fxImg(u, img, sx.art?.[pg], "") : ""}<div class="fxtxt fxstory">${P.slice(i, i + per)
                .map((p) => `<p>${esc(p)}</p>`)
                .join("")}</div>`,
              P.slice(i, i + per).join(" "),
            );
          }
          add(
            k + ".end",
            `<div class="fxtxt"><span class="fxeb">📖 After the story</span><h3>Talk about it</h3><ul>${sx.ask.map((q) => `<li>${esc(q)}</li>`).join("")}</ul></div>`,
            sx.ask.join(" "),
          );
        });
        break;
      case "terms":
        u.terms.forEach((t, i) =>
          add(
            "term." + i,
            `<div class="fxflip" data-fx="flip"><div class="fxf">${fxImg(u, "term." + i, t.art, "fxsq")}<h2>${esc(t.term)}</h2><p class="fxhint">Tap to turn the card</p></div><div class="fxbk"><h2>${esc(t.term)}</h2><p>${esc(t.meaning)}</p><p class="fxsm"><b>For example:</b> ${esc(t.example)}</p></div></div>`,
            t.term + ". " + t.meaning + " For example, " + t.example,
          ),
        );
        break;
      case "explanations":
        (u.explainers || [])
          .filter((x) => x.before === "explanations")
          .forEach((x) =>
            add(
              "xv." + x.id,
              `<div class="fxtxt"><span class="fxeb">🎬 A 30-second explainer · made by DeepKids</span><h2>${esc(x.title)}</h2><video class="fxexp" controls playsinline preload="metadata" src="${esc(window.DK_PLATFORM?.name === "web" ? x.web : x.artifact)}"></video></div>`,
              x.title,
            ),
          );
        u.explanations.forEach((x, i) =>
          add(
            "expl." + i,
            `${fxImg(u, "expl." + i, x.art)}<div class="fxtxt"><span class="fxeb">💡 ${x.status === "defined" ? (x.perspectives?.length ? "Agreed, with other ways to see it" : "Agreed definition") : x.status === "idea" ? "Best idea so far, not settled" : fxWho(u)[0] + " disagree"}</span><h2>${esc(x.concept)}</h2>${x.definition ? `<p><b>${esc(x.definition)}</b></p>` : ""}<p>${esc(x.description || "")}</p>${wbHas(x) ? `<button class="fxb" data-fx="wb" data-i="${i}">✏️ Draw it out</button>` : ""}${fxChart(x.chart)}${x.perspectives.map((p) => `<div class="fxvoice"><b>${esc(p.who)}</b><p>${esc(p.explanation)}</p></div>`).join("")}${fxChart(x.chart)}<ul class="fxsm">${x.examples.map((e) => `<li>${esc(e)}</li>`).join("")}</ul>${(folded.of[i] || []).map((a) => `<p class="fxsm"><b>How we know:</b> ${esc(a.evidence)}</p>${fxChart(a.chart)}`).join("")}</div>`,
            x.concept + ". " + (x.definition || "") + " " + (x.description || ""),
          ),
        );
        if (folded.rest.length)
          add(
            "agreed",
            `${fxImg(u, "agreed", "")}<div class="fxtxt"><span class="fxeb">🤝 What most ${fxWho(u)[1]} agree on</span>${folded.rest.map((a) => `<div class="fxvoice"><b>${esc(a.text)}</b><p class="fxsm">How we know: ${esc(a.evidence)}</p>${fxChart(a.chart)}</div>`).join("")}</div>`,
            folded.rest.map((a) => a.text).join(" "),
          );
        break;
      case "how_we_found_out": {
        const h = u.how_we_found_out;
        add(
          "how_we_found_out",
          `<div class="fxtxt"><span class="fxeb">🕰️ How we found out</span><p class="fxsm">${esc(h.context || `This is about: ${u.title}`)}</p><p>${esc(h.story)}</p>${fxFresh(h.wrong_idea, h.story) ? `<p class="fxsm"><b>What people believed before:</b> ${esc(fxFresh(h.wrong_idea, h.story))}</p>` : ""}</div>`,
          h.story,
        );
        break;
      }
      case "challenging":
        u.challenging.forEach((c, i) =>
          add(
            "chal." + i,
            `${fxImg(u, "chal." + i, "")}<div class="fxtxt"><span class="fxeb">⚖️ Is this true?</span><h2>“${esc(c.claim)}”</h2>${c.context && !c.context.startsWith("This card is about") ? `<p>${esc(c.context)}</p>` : ""}<p class="fxsm">Said by: ${esc(c.who)}</p><p class="fxsm">What do you think?</p><div class="fxrow"><button class="fxb" data-fx="vote">I agree</button><button class="fxb" data-fx="vote">Not sure</button><button class="fxb" data-fx="vote">I disagree</button></div><div class="fxreveal" hidden><div class="fxvoice"><b>For</b><p>${esc(c.for)}</p></div><div class="fxvoice"><b>Against</b><p>${esc(c.against)}</p></div><p class="fxbadge">${{ accepted: "Most scientists today say this is right.", debated: "Scientists still argue about this.", minority: "A few scientists hold this view. Most do not.", rejected: "Most scientists today say this is wrong." }[c.status]}</p></div></div>`,
            c.claim,
          ),
        );
        break;
      case "big_questions":
        u.big_questions.forEach((q, i) =>
          add(
            "bq." + i,
            `${fxImg(u, "bq." + i, "")}<div class="fxtxt fxbig ${q.kind}"><span class="fxeb">${q.kind === "deep" ? "🕳️ Deep think" : "🌌 Big think"}</span><h1>${esc(q.q)}</h1><details class="fxask"><summary>A hint</summary><p>${esc(q.hint)}</p></details><button class="fxb" data-fx="thinkcard" data-q="${esc(q.q)}">💬 Think it through with DeepKids AI</button></div>`,
            q.q,
          ),
        );
        break;
      case "roots": {
        const r = u.roots;
        if (!r) break;
        const T = r.three || {};
        add(
          "roots.0",
          `${fxImg(u, "roots.0", r.art)}<div class="fxtxt fxroots"><span class="fxeb">🪷 Roots · who am I, what is life, what is this world?</span>${r.deep_truth ? `<div class="fxtruth"><span class="fxeb">👁️ The deep truth</span><h2>${esc(r.deep_truth.truth)}</h2><p>${esc(r.deep_truth.habit)}</p><p class="fxsm">How we know: ${esc(r.deep_truth.evidence)}</p></div>` : ""}<div class="fxvoice"><b>Who am I?</b><p>${esc(T.who_am_i || "")}</p></div><div class="fxvoice"><b>What is this life?</b><p>${esc(T.what_is_life || "")}</p></div><div class="fxvoice"><b>What is this world?</b><p>${esc(T.what_is_this_world || "")}</p></div></div>`,
          [r.deep_truth?.truth, r.deep_truth?.habit, T.who_am_i, T.what_is_life, T.what_is_this_world].join(" "),
        );
        add(
          "roots.1",
          `${fxImg(u, "roots.1", "")}<div class="fxtxt fxroots"><span class="fxeb">🪷 Roots · zero, One, the many</span><p class="fxsm">What many sages taught, and what the science shows:</p><h3>${esc(r.thread)}</h3>${(r.teachings || []).map((t) => `<div class="fxvoice"><b>${esc(t.source)}</b>${t.verse ? `<blockquote class="fxverse" lang="${esc(t.verse_lang)}">${t.verse.map(esc).join("<br>")}</blockquote>` : ""}<p>${esc(t.teaching)}</p><p class="fxsm">${esc(t.link)}</p></div>`).join("")}</div>`,
          r.thread + " " + (r.teachings || []).map((t) => t.teaching).join(" "),
        );
        add(
          "roots.2",
          `<div class="fxtxt fxroots"><span class="fxeb">🪷 Roots · what ${fxWho(u)[2]} says, and who disagrees</span>${(r.science || []).map((x) => `<div class="fxvoice"><b>${esc(x.text)}</b><p class="fxbadge">${{ settled: "Science has found this", idea: "An idea some scientists hold", debated: "Scientists still argue", open: "Nobody knows yet" }[x.status] || ""}</p></div>`).join("")}${r.other_view ? `<div class="fxvoice"><b>Another view: ${esc(r.other_view.who)}</b><p>${esc(r.other_view.view)}</p></div>` : ""}<p class="fxsm">What do you think? There is no wrong answer here.</p></div>`,
          (r.science || []).map((x) => x.text).join(" "),
        );
        const pr = r.practice || {};
        add(
          "roots.3",
          `<div class="fxtxt fxroots"><span class="fxeb">🪷 Roots · a quiet moment · ${pr.mins || 3} min</span><h2>${esc(pr.title || "")}</h2><p>${esc(pr.kid || "")}</p><h3>Wonder about it</h3><ul>${(r.ask || []).map((q) => `<li>${esc(q)}</li>`).join("")}</ul><button class="fxb" data-fx="askcard">💬 Think it through with DeepKids AI</button></div>`,
          (pr.kid || "") + " " + (r.ask || []).join(" "),
        );
        break;
      }
      case "videos":
        u.videos.forEach((v, i) =>
          add(
            "vid." + i,
            fxVidCard(v, `▶️ Video ${i + 1} of ${u.videos.length} · ${v.mins} min · ${esc(v.channel)}`),
            v.title,
          ),
        );
        (u.khan || []).forEach((v, i) =>
          add("khan." + i, fxVidCard(v, `▶️ More to watch · ${v.mins} min · ${esc(v.channel)}`), v.title),
        );
        break;
      case "quiz":
        add(
          "quiz",
          `${fxImg(u, "quiz", "")}<div class="fxtxt"><span class="fxeb">❓ Quiz · ${u.quiz.length} questions</span><h2>How much stuck?</h2>${fxCarousel(u, "quiz", u.quiz)}<p class="fxsm">A wrong answer adds this unit to your refresher list.</p></div>`,
          "Quiz",
          { wide: 1 },
        );
        break;
      case "open_questions":
        add(
          "open",
          `${fxImg(u, "open", "")}<div class="fxtxt"><span class="fxeb">🔭 Nobody knows yet</span>${u.open_questions.map((q) => `<div class="fxvoice"><b>${esc(q.q)}</b><p class="fxsm">${esc(q.why_open)}</p></div>`).join("")}<p class="fxsm">Maybe you will find out.</p></div>`,
          u.open_questions.map((q) => q.q).join(" "),
        );
        break;
      case "jokes":
        add(
          "jokes",
          `${fxImg(u, "jokes", "")}<div class="fxtxt"><span class="fxeb">😂 Jokes</span><div class="fxlistv">${u.jokes.map((j) => `<div class="fxslide fxjoke" data-fx="flip"><h2>${esc(j.j)}</h2><p class="fxbk2">${esc(j.a)}</p><p class="fxhint">Tap for the answer</p></div>`).join("")}</div></div>`,
          "",
          { wide: 1 },
        );
        break;
      case "maths":
        u.maths.forEach((m, i) =>
          add(
            "math." + i,
            `${m.chart ? "" : fxImg(u, "maths", "")}<div class="fxtxt"><span class="fxeb">➗ Question ${i + 1} of ${u.maths.length}</span>${fxChart(m.chart)}<h2>${esc(m.problem)}</h2><details class="fxask"><summary>Show the answer</summary><p><b>${esc(m.answer)}</b></p><p class="fxsm">${esc(m.explain)}</p>${fxChart(m.answer_chart)}</details></div>`,
            m.problem,
          ),
        );
        break;
      case "applications":
        add(
          "apps",
          `${fxImg(u, "apps", "")}<div class="fxtxt"><span class="fxeb">⚙️ Where knowing about ${esc(fxIdeaName(u))} is used</span><ul>${u.applications.map((a) => `<li>${esc(a)}</li>`).join("")}</ul></div>`,
          u.applications.join(". "),
        );
        break;
      case "photos":
        if (u.photos?.length)
          add(
            "photos",
            `<div class="fxtxt"><span class="fxeb">📷 Real pictures</span><div class="fxlistv">${u.photos.map((p) => `<div class="fxslide"><img class="fximg" loading="lazy" src="${esc(p.src)}" alt="${esc(p.caption)}"><p>${esc(p.caption)}</p><p class="fxcredit">${esc(p.credit)}</p></div>`).join("")}</div></div>`,
            u.photos.map((p) => p.caption).join(" "),
            { wide: 1 },
          );
        break;
      // free 3D models (CC BY or CC0 on Sketchfab, app/build/free_models.py), opened only when tapped
      case "models":
        if (u.models?.length)
          add(
            "models",
            `<div class="fxtxt"><span class="fxeb">🧊 Turn it around in 3D</span><div class="fxlistv">${u.models.map((m) => `<div class="fxslide"><div class="fxvid fx3d" data-sk="${esc(m.uid)}" style="background-image:url('${esc(m.thumb)}')"><button class="fxb" data-fx="m3d">🧊 Open in 3D</button></div><p><b>${esc(m.title)}</b>${m.why ? " " + esc(m.why) : ""}</p><p class="fxcredit">${esc(m.credit)}</p></div>`).join("")}</div>${u.models.length > 1 ? `` : ""}<p class="fxsm">Drag to turn it, pinch to zoom.</p></div>`,
            u.models.map((m) => m.title).join(". "),
            { wide: 1 },
          );
        break;
      case "spotted":
        add(
          "spot",
          `<div class="fxtxt"><span class="fxeb">🔍 Spot it around you</span><div class="fxlistv">${u.spotted.map((s, i) => `<div class="fxslide">${fxImg(u, "spot." + i, s.art)}<p>${esc(s.text)}</p></div>`).join("")}</div></div>`,
          u.spotted.map((s) => s.text).join(" "),
          { wide: 1 },
        );
        break;
      case "did_you_know":
        if (!u.did_you_know?.length) break;
        add(
          "dyk",
          `<div class="fxtxt"><span class="fxeb">📰 Did you know?</span><div class="fxlistv">${u.did_you_know.map((d) => `<div class="fxslide"><p>${esc(d.text)}</p></div>`).join("")}</div></div>`,
          u.did_you_know.map((d) => d.text).join(" "),
          { wide: 1 },
        );
        break;
      case "ask_kids":
        add(
          "askk",
          `${fxImg(u, "askk", "")}<div class="fxtxt"><span class="fxeb">🗣️ Ask during the day</span><ul>${u.ask_kids.map((a) => `<li>${esc(a)}</li>`).join("")}</ul></div>`,
          u.ask_kids.join(" "),
        );
        break;
      // a song card only once the song is written
      case "song": {
        const sg = Object.values(DATA.songs || {}).find((x) => (x.units || []).includes(u.id));
        if (sg)
          add(
            "song",
            `${fxImg(u, "song", "")}<div class="fxtxt">${fxSongHtml(sg)}</div>`,
            sg.sections.map((x) => x.lines.join(" ")).join(" "),
          );
        break;
      }
      case "links":
        add(
          "links",
          `${fxImg(u, "links", "")}<div class="fxtxt"><span class="fxeb">🌐 Try these and go see</span>${u.links
            .filter((l) => l.url || (l.kind === "place" && l.where))
            .map(
              (l) =>
                `<div class="fxvoice"><b>${l.url ? `<a target="_blank" rel="noopener" href="${esc(l.url)}">${esc(l.title)}</a>` : esc(l.title)}</b> <span class="fxsm">${l.kind === "place" ? "📍 " + esc(l.where) : l.kind}</span><p class="fxsm">${esc(l.why)}</p></div>`,
            )
            .join("")}</div>`,
          "",
        );
        break;
      case "buy":
        if (u.buy.length)
          add(
            "buy",
            `${fxImg(u, "buy", "")}<div class="fxtxt"><span class="fxeb">🛒 What to buy or find</span>${u.buy.map((b) => `<div class="fxvoice"><b><a target="_blank" rel="noopener" href="${esc(b.url)}">${esc(b.item)}</a></b><p class="fxsm">${esc(b.why)}${b.plan ? " " + esc(b.plan) : ""}</p>${(b.used_in || []).length ? `<button class="fxb" data-fxbought="${esc(u.id + "|" + b.item)}">${(S.bought || {})[u.id + "|" + b.item] ? "✔ We have it: added to the plan" : "We bought it"}</button>` : ""}</div>`).join("")}</div>`,
            "",
          );
        break;
    }
  }
}
function fxScore(u) {
  const sc = fxSt().score[u.id] || { r: 0, w: 0 },
    rf = fxSt().ref[u.id] || [];
  return `${sc.r} right, ${sc.w} to practise${rf.length ? `. ${rf.length} question${rf.length > 1 ? "s are" : " is"} on your refresher list.` : "."}`;
}
const FXMATH = ["Use it", "➗", "Real problems from daily life that use this idea."];
const FXS = {
  intro: ["Before we begin", "👀", "A puzzle to wake up your brain."],
  story: [
    "The story",
    "📖",
    "Settle in somewhere cosy. We start with a story from nearly 4,000 years ago. Read it together, or let the app read it aloud.",
  ],
  terms: [
    "Flashcards",
    "🔤",
    "The words we'll need. Look at the picture, guess the meaning, then tap the card to turn it over.",
  ],
  explanations: [
    "The core ideas",
    "💡",
    "Now we go deep: from your shoe, down to atoms, out to the Moon. Some answers are agreed; some scientists still argue about.",
  ],
  how_we_found_out: ["How we found out", "🕰️", "Who worked this out, when, and the wrong idea people believed before."],
  challenging: [
    "Is this true?",
    "⚖️",
    "Things people say. Decide what YOU think first, then see the evidence for and against.",
  ],
  roots: [
    "Roots",
    "🪷",
    "Who am I? What is this life? What is this world? Every idea we learn is also an answer to these. Here we wonder about them together.",
  ],
  big_questions: [
    "Big questions",
    "🌌",
    "No right answers here. Think, wonder and talk. Take your time with each one.",
  ],
  videos: ["Watch", "▶️", "Three short videos that explain it another way. Grown-ups will enjoy them too."],
  quiz: ["Quiz", "❓", "Let's see what stuck. A wrong answer is fine: it goes on your refresher list for later."],
  open_questions: [
    "Nobody knows yet",
    "🔭",
    "The questions scientists are still working on. Maybe you will answer one.",
  ],
  jokes: ["Jokes", "😂", "A laugh before we go on."],
  maths: ["Maths time", "➗", "Real problems from our experiments. Each one brings its maths idea into your queue."],
  applications: ["Real-life uses", "⚙️", "Where people put this idea to work."],
  photos: ["Real pictures", "📷", "Real photos and old drawings from free books, with who made them."],
  spotted: ["Spot it around you", "🔍", "Look for these at home and outside this week."],
  ask_kids: ["Questions for the day", "🗣️", "For the parent: drop these in at meals and on walks."],
  song: ["Song", "🎵", "Our song for this topic."],
  did_you_know: ["Did you know?", "📰", "True stories and facts from around India."],
  links: ["Try online and go see", "🌐", "Simulations to play with and places in India to visit."],
  buy: [
    "What to buy or find",
    "🛒",
    "Everything you may need for the activities, experiments, projects and challenges, and good books, with where each is used.",
  ],
};
const FXKL = {
  games: "This is a game. Play it together. The questions on screen are part of the game, not a test.",
  experiments: "Time to be a scientist: predict first, then test fairly and measure.",
  activities: "Let's get up and try it with our own hands.",
  projects: "A bigger build. It runs over a few days; DeepKids will bring it back on the right days.",
  challenges: "An engineering challenge. Try your own ideas first, then see the usual and the creative solutions.",
  worksheets: "Pencils ready. Do it right here on the screen, or print it.",
};
function fxSecMeta(u, o, ent) {
  if (ent) {
    const [k, x] = ent;
    return {
      id: o,
      title: x.title,
      emoji: FXE[k],
      kind: k,
      mins: x.mins || 10,
      lead: FXKL[k],
      what:
        x.question || x.problem || x.flow?.[0]?.do || (x.tier ? `${x.items.length} questions, ${x.tier} level.` : ""),
    };
  }
  const m = (o === "maths" && u.id.startsWith("math.") ? FXMATH : FXS[o]) || [o, "✨", ""],
    mins =
      {
        story: u.story.mins + (u.more_stories || []).reduce((n, sx) => n + sx.mins, 0),
        terms: Math.round((u.cards_mins || 20) / 2),
        explanations: u.agreed?.length ? 15 : 12,
        videos: u.videos.reduce((a, v) => a + v.mins, 0),
        quiz: u.quiz.length,
        big_questions: 10,
        challenging: 8,
        roots: (u.roots?.practice?.mins || 3) + 8,
      }[o] || 5;
  return { id: o, title: m[0], emoji: m[1], kind: o, mins, lead: m[2] };
}
/* colour coding: every kind of part has one colour, label, emoji and line icon (and a name for its tile on the unit's
   first screen), used on the first screen, the opening card and every card */
const FXKC = {
  idea: ["Learn", "💡", "#6DB4F2", "learn", "Learn"],
  think: ["Think", "🤔", "#7C6BD6", "quiz", "Think"],
  story: ["Story", "📖", "#8C93C7", "read", "Story"],
  activities: ["Activity", "🤸", "#1FA89D", "act", "Activities"],
  experiments: ["Experiment", "🧪", "#3F8F5F", "exp", "Experiments"],
  worksheets: ["Worksheet", "📝", "#3B7DD8", "ws", "Worksheets"],
  quiz: ["Quiz", "❓", "#E24B4E", "quiz", "Quiz"],
  games: ["Game", "🎲", "#E2559A", "game", "Games"],
  projects: ["Project", "🛠️", "#E8741C", "proj", "Projects"],
  challenges: ["Challenge", "🧩", "#9A5BD0", "puzzle", "Challenges"],
  maths: ["Maths", "➗", "#0F8A7E", "maths", "Maths"],
  roots: ["Roots", "🪷", "#B0638C", "roots", "Roots"],
  extra: ["Extra", "✨", "#8A9A3B", "spark", "Extras"],
};
// the order the parts are shown in, group by group; teaching order (FXORDER) is a different thing and decides the days
const FXSHOW = [
  "intro",
  "explanations",
  "terms",
  "how_we_found_out",
  "applications",
  "big_questions",
  "open_questions",
  "challenging",
  "ask_kids",
  "story",
  "activities",
  "spotted",
  "experiments",
  "worksheets",
  "quiz",
  "games",
  "projects",
  "challenges",
  "maths",
  "roots",
  "jokes",
  "did_you_know",
  "videos",
  "links",
  "song",
  "photos",
  "models",
  "buy",
];
const fxRank = (s) => {
  const i = FXSHOW.indexOf(s.kind);
  return i < 0 ? FXSHOW.length : i;
};
const fxGroup = (k) =>
  ({
    intro: "idea",
    explanations: "idea",
    terms: "idea",
    how_we_found_out: "idea",
    applications: "idea",
    big_questions: "think",
    open_questions: "think",
    challenging: "think",
    ask_kids: "think",
    story: "story",
    activities: "activities",
    spotted: "activities",
    experiments: "experiments",
    worksheets: "worksheets",
    quiz: "quiz",
    games: "games",
    projects: "projects",
    challenges: "challenges",
    maths: "maths",
    roots: "roots",
  })[k] || "extra";
const fxKC = (k) => FXKC[fxGroup(k)];
let FXSI = -1,
  FXALL = [],
  FXTICK = null;
/* units load one file each (units/<id>.json) when first opened, so the app stays small however many there are */
const FXFULL = {};
async function fxLoad(id) {
  if (FXFULL[id]) return FXFULL[id];
  const ix = DATA.units?.[id];
  if (!ix) throw new Error("missing");
  const r = await fetch(`units/${id}.json?v=${ix.v || ""}`);
  if (!r.ok) throw new Error("HTTP " + r.status);
  return (FXFULL[id] = await r.json());
}
// where a family is in a unit: parts done, the last part finished, and the part up next (the one they stopped in, or the
// first not done)
function fxProgress(id) {
  const F = fxSt(),
    P = DATA.units?.[id]?.parts || [],
    D = F.done[id] || {},
    pos = F.pos[id],
    isDone = (p) => !!D["sec:" + p[0]],
    part = (i) => (P[i] ? { i, kind: P[i][2], title: P[i][1] } : null);
  const nextI = pos && P[pos.s] && !isDone(P[pos.s]) ? pos.s : P.findIndex((p) => !isDone(p));
  return {
    done: P.filter(isDone).length,
    parts: P.length,
    started: !!(P.some(isDone) || pos),
    last: part(P.map(isDone).lastIndexOf(true)),
    next: part(nextI),
  };
}
// open a unit; with `straightIn` it goes into the part the family is up to, skipping the unit's front page
async function fxOpen(id, straightIn, from) {
  if (!DATA.units?.[id]) return toast("This unit isn't in the app yet");
  if (!dkUnitOpen(id)) return dkLocked();
  track("Unit: " + DATA.units[id].title, { unit_id: id });
  let u;
  try {
    if (!FXFULL[id]) toast("Opening…", 900);
    u = await fxLoad(id);
  } catch (e) {
    return toast("Couldn't open this unit just now. Check your connection and try again.");
  }
  FXU = u;
  FXFROM = from || "";
  FXALL = fxCards(u);
  const d = fxDialog();
  FXSI = -1;
  fxMap();
  if (straightIn) {
    const n = fxProgress(id).next,
      pos = fxSt().pos[id];
    if (n) fxGo(n.i, pos?.s === n.i ? pos.c || 0 : 0);
  }
  clearInterval(FXTICK);
  FXTICK = setInterval(() => {
    if (!d.open || FXSI < 0 || document.visibilityState !== "visible") return;
    const F = fxSt(),
      T = (F.time[u.id] = F.time[u.id] || {}),
      k = FXALL.sections[FXSI].id;
    T[k] = (T[k] || 0) + 5;
    const Dy = (F.day[u.id] = F.day[u.id] || {});
    Dy[today] = (Dy[today] || 0) + 5;
    addMins(unitBy("unit|" + u.id)?.subj, 5);
    if (T[k] % 30 === 0) fxLogSession(u.id);
    const c = d.querySelector(".fxclock");
    if (c) c.textContent = fxClock(u);
  }, 5000);
}
// the lesson's idea in a few words, for a sentence: the title before its colon, with a small first letter ("friction", not "DNA")
const fxIdeaName = (u) => {
  const t = u.title.split(":")[0].trim();
  return /^[A-Z][a-z]/.test(t) ? t[0].toLowerCase() + t.slice(1) : t;
};
// "what we know for sure" folded into the explanations: a statement an explanation already says (most of them) gives that
// explanation its "how we know" line; a statement no explanation says stays, as one card at the end of the same part
function fxFoldAgreed(u) {
  const words = (t) =>
      new Set(
        (
          String(t)
            .toLowerCase()
            .match(/[a-z]+/g) || []
        ).filter((x) => x.length > 2 && !FXSMALLW.test(x)),
      ),
    ex = (u.explanations || []).map((x) => words(`${x.concept} ${x.definition || ""} ${x.description || ""}`)),
    out = { of: {}, rest: [] };
  (u.agreed || []).forEach((a) => {
    const aw = words(a.text),
      share = ex.map((e) => (aw.size ? [...aw].filter((y) => e.has(y)).length / aw.size : 0)),
      best = share.indexOf(Math.max(...share, 0));
    if (best >= 0 && share[best] >= 0.6) (out.of[best] = out.of[best] || []).push(a);
    else out.rest.push(a);
  });
  return out;
}
// the sentences of `text` that tell something the other text has not already said (a card never repeats itself)
function fxFresh(text, against) {
  const w = (t) =>
      new Set(
        (
          String(t)
            .toLowerCase()
            .match(/[a-z]+/g) || []
        ).filter((x) => x.length > 2 && !FXSMALLW.test(x)),
      ),
    seen = w(against);
  return String(text || "")
    .split(/(?<=[.!?])\s+/)
    .filter((x) => {
      const mine = w(x);
      return mine.size && [...mine].filter((y) => seen.has(y)).length / mine.size < 0.65;
    })
    .join(" ");
}
const FXSMALLW =
  /^(the|and|for|that|this|with|they|them|were|was|are|had|has|but|not|you|their|there|from|when|then|than|into)$/;
// the unit's clock, always on screen at the top of the unit: time spent, parts done, time planned
function fxClock(u) {
  const SL = FXALL.sections,
    T = fxSt().time[u.id] || {},
    spent = Object.values(T).reduce((a, b) => a + b, 0),
    done = SL.filter((s) => fxSecState(u, s) === "done").length;
  return `⏱️ ${fxMin(spent)} · ${done} of ${SL.length} parts done · ${SL.reduce((a, s) => a + s.mins, 0)} min planned`;
}
const fxMin = (s) => (s < 60 ? (s ? "under a minute" : "not started") : Math.round(s / 60) + " min");
function fxSecState(u, s) {
  const F = fxSt();
  return F.done[u.id]?.["sec:" + s.id] ? "done" : F.time[u.id]?.[s.id] ? "started" : "";
}
// Tara, the little notebook star with a third eye, who keeps the family company on a unit's page
const fxStar = () =>
  `<svg class="fxstar" viewBox="0 0 100 100" aria-hidden="true"><path class="b" d="M50 9 61 34 89 37 68 56 74 84 50 69 26 84 32 56 11 37 39 34Z"/><path class="e" d="M41 46v5M59 46v5"/><path class="m" d="M43 58q7 6 14 0"/><path class="t" d="M50 36l3 4-3 4-3-4Z"/></svg>`;
/* The unit's one page: the cover and the title, one button to go on, a strip of tabs (one for each kind of part), then
   every part by kind. On a wide screen the lesson plan (every part in teaching order) stays beside them. The part at
   index `open` is unfolded in place, with `cards` stacked under its heading; nothing ever moves to another screen */
// the unit's learning points as short bullets: "By the end I can say…" becomes "Say…"
function fxLearn(u) {
  // each outcome is written "I can say that…" for the checker; the child sees the plain learning ("Why more equal parts make each part smaller")
  const L = (u.outcomes || [])
    .flatMap((x) => x.replace(/^by the end /i, "").split(/(?<=[.!?])\s+(?=i can )/i))
    .map((x) =>
      x
        .replace(/^i can /i, "")
        .replace(/^(?:explain|say|tell|describe|show|know) that /i, "")
        .replace(/^(?:explain|say|tell|describe|show) (why|how|what|which|where|when|who) /i, "$1 ")
        .replace(/^./, (c) => c.toUpperCase()),
    );
  return L.length
    ? `<section class="fxlearn"><h2>What you will learn</h2><ul>${L.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></section>`
    : "";
}
// a video card: the player when we have the video, a YouTube search when we only know what to look for
function fxVidCard(v, eyebrow) {
  return `<div class="fxtxt"><span class="fxeb">${eyebrow}</span><h2>${esc(v.title)}</h2>${v.youtube ? `<div class="fxvid" data-yt="${esc(v.youtube)}" style="background-image:url('https://i.ytimg.com/vi/${esc(v.youtube)}/hqdefault.jpg')"><button class="fxb" data-fx="play">▶ Play here</button></div><a class="fxsm" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v=${esc(v.youtube)}">Open on YouTube</a>` : `<a class="fxb" target="_blank" rel="noopener" href="https://www.youtube.com/results?search_query=${encodeURIComponent(v.title + " " + v.channel)}">Find it on YouTube</a>`}<p class="fxsm">${esc(v.why)}</p></div>`;
}
function fxDraw(open, cards) {
  const u = FXU,
    F = fxSt(),
    SL = FXALL.sections,
    old = document.querySelector("#fxDlg .fxpage"),
    y = old?.scrollTop || 0,
    T = F.time[u.id] || {},
    done = SL.filter((s) => fxSecState(u, s) === "done").length,
    pos = F.pos[u.id],
    cont = pos && typeof pos === "object" ? pos.s : -1,
    tot = SL.reduce((a, s) => a + s.mins, 0),
    spent = Object.values(T).reduce((a, b) => a + b, 0),
    cls = +u.id.slice(-1),
    day = { 1: 30, 2: 35, 3: 40, 4: 45, 5: 45 }[cls] || 40,
    it = unitBy("unit|" + u.id),
    SD = (it ? sessionsFor(it) : 0) || Math.max(1, Math.round(tot / day)),
    ref = onDkTrack() ? "" : unitRef(u.id),
    groups = [
      ...new Set(
        SL.slice()
          .sort((a, b) => fxRank(a) - fxRank(b))
          .map((s) => fxGroup(s.kind)),
      ),
    ],
    meta = (s) => `${s.mins} min${T[s.id] ? ` · ${fxMin(T[s.id])} spent` : ""}`;
  const part = (s) => {
    const i = SL.indexOf(s),
      st = fxSecState(u, s),
      [, , kc, ki] = fxKC(s.kind),
      head = `<span class="fxpe">${icon(st === "done" ? "check" : ki)}</span><span class="fxpt"><b>${esc(s.title)}</b><span class="fxmeta">${meta(s)}</span></span>${icon("next")}`;
    return i === open
      ? `<li class="fxpart open ${st}" data-s="${i}" style="--kc:${kc}"><div class="fxpbar"><button class="fxph" data-fx="map" aria-expanded="true">${head}</button><div class="fxbar"><i style="width:0"></i></div></div><div class="fxstack">${cards}</div></li>`
      : `<li class="fxpart ${st}" data-s="${i}" style="--kc:${kc}"><button class="fxph" data-fx="sec" data-s="${i}" aria-expanded="false">${head}</button></li>`;
  };
  const d =
    fxShow(`<div class="fxpage"><div class="fxclock" role="status">${fxClock(u)}</div><header class="fxhd"><button class="fxround" data-fx="close" aria-label="Close this unit">${icon("close")}</button><div class="fxcover">${fxImg(u, "summary", u.summary.art, "fxhero")}</div>
    <div class="fxtitle"><span class="fxeb2">${esc(u.id.split(".")[1].replace(/-/g, " "))} · Class ${cls}</span><h1>${esc(u.title)}</h1>${fxBuildsOn(u)}<span class="fxlab">About this unit</span><p class="fxsum">${esc(u.summary.text)}</p><button class="link sm" data-fx="sum">Read all</button>
    <div class="fxtiles"><span><b>${SD}</b>${it ? "session" : "day"}${SD === 1 ? "" : "s"}</span><span><b>${SL.length}</b>parts</span><span><b>${done}</b>done</span>${fxStar()}</div>${ref ? `<p class="fxmeta">${esc(ref)}</p>` : ""}</div></header>
    <div class="fxcols"><div class="fxcol">${fxLearn(u)}${done || spent ? `<div class="fxbar"><i style="width:${(100 * done) / SL.length}%"></i></div><p class="fxsm">${done} of ${SL.length} parts done · ${fxMin(spent)} spent. ${fxScore(u)}</p>` : ""}
    <p class="fxsm">${rank[fxUnitSt("unit|" + u.id)] >= 2 ? "✓ This unit counts as done and comes back in the refresher. " : ""}<button class="link xs" data-fx="unitdone">${fxSt().done[u.id]?.["unit:man"] ? "Undo mark as done" : "Already know this? Mark the unit done"}</button></p>
    ${cont >= 0 && cont < SL.length ? `<button class="btn big fxstart" data-fx="sec" data-s="${cont}" data-c="${pos.c || 0}">${icon("play")}Continue: ${fxKC(SL[cont].kind)[0]}</button>` : `<button class="btn big fxstart" data-fx="sec" data-s="0">${icon("play")}Start</button>`}
    <div class="fxjump">${groups.map((g) => `<button data-fx="jump" data-g="${g}" style="--kc:${FXKC[g][2]}">${icon(FXKC[g][3])}${FXKC[g][4]}</button>`).join("")}</div>
    ${groups
      .map((g) => {
        const L = SL.filter((s) => fxGroup(s.kind) === g).sort((a, b) => fxRank(a) - fxRank(b)),
          n = L.filter((s) => fxSecState(u, s) === "done").length;
        return `<section class="fxgroup" data-g="${g}" style="--kc:${FXKC[g][2]}"><h2>${icon(FXKC[g][3])}${FXKC[g][4]}<span>${n ? `${n} of ${L.length} done` : `${L.length} part${L.length === 1 ? "" : "s"}`}</span></h2><ol class="fxparts">${L.map(part).join("")}</ol></section>`;
      })
      .join("")}${fxUnitLinks(u)}</div>
    <aside class="fxplan" aria-label="Lesson plan"><h2>Lesson plan</h2><p class="fxsm">Every part, in the order we teach it.</p><ol>${SL.map((s, i) => `<li><button data-fx="sec" data-s="${i}" class="${fxSecState(u, s)}${i === open ? " now" : ""}" style="--kc:${fxKC(s.kind)[2]}"><i>${i + 1}</i><span>${esc(s.title)}</span><em>${s.mins} min</em></button></li>`).join("")}</ol></aside></div></div>`);
  d.querySelector(".fxpage").scrollTop = y;
  return d;
}
// stop watching which card is on screen
function fxUnwatch() {
  FXOBS.forEach((o) => o.disconnect());
  FXOBS = [];
  clearTimeout(FXENDT);
}
// where a part's row sits on screen, so a redraw of the page can put it back in the same place and nothing jumps
function fxRowTop(si) {
  const pg = document.querySelector(".fxpage"),
    r = pg?.querySelector(`.fxpart[data-s="${si}"]`);
  return pg && r ? r.getBoundingClientRect().top - pg.getBoundingClientRect().top : null;
}
// after a redraw, move the page so the row is where it was (place); with no earlier place, bring it to the top
function fxHoldRow(row, place) {
  const pg = row.closest(".fxpage");
  if (place == null) row.scrollIntoView({ block: "start" });
  else pg.scrollTop += row.getBoundingClientRect().top - pg.getBoundingClientRect().top - place;
}
// the unit's page with every part folded; after folding a part away, its row stays where it was
function fxMap() {
  const was = FXSI,
    place = fxRowTop(was);
  FXSI = -1;
  fxUnwatch();
  voxCtl("stop");
  const d = fxDraw(-1, "");
  if (was >= 0) fxHoldRow(d.querySelector(`.fxpart[data-s="${was}"]`), place);
  else d.querySelector(".fxpage").scrollTop = 0;
}
// unfold part `si` in place, with its cards in one column, and go to card `ci`
// things to do with your hands are done when the family says so, not when the page has been scrolled to the end
const FXDO = ["experiments", "projects", "activities", "games", "challenges"];
// parts whose work is the answers: answering what they ask is as good as reading to the end
const FXANS = ["quiz", "worksheets"];
function fxShowSection(si, ci) {
  const u = FXU,
    F = fxSt(),
    SL = FXALL.sections,
    s = SL[si],
    place = fxRowTop(si);
  if (!s) return fxMap();
  FXSI = si;
  fxUnwatch();
  const body = FXALL.filter((c) => c.sec === s.id);
  const end = {
    key: "end." + s.id,
    html: `<div class="fxtxt fxlead">${fxStar()}<h2>${FXDO.includes(s.kind) ? "Did you do it" : "Done"}: ${esc(s.title)}</h2>${SL[si + 1] ? "" : `<p>🎉 That was the last part. ${fxScore(u)}</p>`}<div class="fxrow">${FXDO.includes(s.kind) ? `<button class="fxb fxgo" data-fx="did" data-id="${esc(s.id)}">✔ We did it</button>` : ""}<button class="fxb" aria-pressed="false" data-fx="map">Close this part</button><button class="fxb" aria-pressed="false" data-fx="sec" data-s="${si}">${icon("again")} Do it again</button></div></div>`,
  };
  FXCARDS = [...body, end];
  const last = FXCARDS.length - 1,
    // a card's label that only repeats the part's own name is left out (the header above it says it)
    same = (t) =>
      t
        .replace(/^\P{L}+/u, "")
        .trim()
        .toLowerCase() === s.title.trim().toLowerCase(),
    d = fxDraw(
      si,
      FXCARDS.map(
        (c, i) =>
          `<section class="fxc${F.done[u.id]?.[c.key] ? " isdone" : ""}" data-i="${i}" data-key="${esc(c.key)}">${i < last ? `<div class="fxch"><span class="fxmeta">${c.label || (last > 1 ? `${i + 1} of ${last}` : "")}</span><button data-fx="save" aria-label="Save this card" aria-pressed="${!!F.saved[u.id]?.[c.key]}">${F.saved[u.id]?.[c.key] ? "❤️" : "🤍"}</button><button data-fx="read" aria-label="Read this card aloud">🔊</button></div>` : ""}${c.html.replace(/<span class="fxeb">([^<]*)<\/span>/, (m, t) => (same(t) ? "" : m))}</section>`,
      ).join(""),
    ),
    page = d.querySelector(".fxpage"),
    li = d.querySelector(".fxpart.open"),
    bar = li.querySelector(".fxbar i"),
    at = (i) => {
      FXCUR = i;
      bar.style.width = (100 * (i + 1)) / FXCARDS.length + "%";
      fxSt().pos[u.id] = { s: si, c: i, k: s.kind };
      save();
    };
  // the card crossing a line a third of the way down the screen is the one being read
  const reading = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && at(+e.target.dataset.i)), {
    root: page,
    rootMargin: "-30% 0px -60% 0px",
  });
  li.querySelectorAll(".fxc").forEach((c) => reading.observe(c));
  // the part is done once its last card has stayed on screen for a moment
  const ending = new IntersectionObserver(
    ([e]) => {
      clearTimeout(FXENDT);
      if (!e.isIntersecting || FXDO.includes(s.kind)) return;
      FXENDT = setTimeout(() => {
        const F2 = fxSt(),
          D = (F2.done[u.id] = F2.done[u.id] || {});
        at(last);
        if (!D["sec:" + s.id]) sfx?.("chime");
        D["sec:" + s.id] = 1;
        li.classList.add("done");
        document.querySelector("#fxDlg .fxclock").textContent = fxClock(u);
        save();
      }, 1500);
    },
    { root: page, threshold: 0.6 },
  );
  ending.observe(li.querySelector(`.fxc[data-i="${last}"]`));
  FXOBS = [reading, ending];
  if (ci > 0) li.querySelector(`.fxc[data-i="${Math.min(ci, last)}"]`)?.scrollIntoView({ block: "start" });
  else fxHoldRow(li, place);
  // a part opened low on the screen comes up, so its first card is in view and the tap is seen to work
  const low = li.getBoundingClientRect().top - page.getBoundingClientRect().top;
  if (ci === 0 && low > page.clientHeight * 0.55) page.scrollBy({ top: low - 16, behavior: "smooth" });
}
function fxGo(si, ci) {
  const r = fxShowSection(si, ci),
    u = FXU,
    s = FXALL?.sections?.[si];
  if (u && s) {
    const p = (DATA.units?.[u.id]?.parts || []).find((q) => q[0] === s.id),
      D = (fxSt().done[u.id] = fxSt().done[u.id] || {});
    if (p && (p[5] || 1) > 1 && !D["start:" + p[0]]) {
      D["start:" + p[0]] = today;
      save();
    }
    fxStamp(u.id);
    if (!D["open:" + s.id]) {
      D["open:" + s.id] = today;
      save();
    }
  }
  return r;
}
function fxClose() {
  clearInterval(FXTICK);
  save();
  voxCtl("stop");
  fxUnwatch();
  const d = document.getElementById("fxDlg");
  if (d?.open) {
    d.close();
    render(); // the screen behind shows what was just done: the refresher list, the next lesson, the counts
  }
}
function fxCardText(sec) {
  const c = FXCARDS[+sec.dataset.i];
  if (c?.step) return c.step.kid;
  // the whole card as it reads on screen in this mode, without its labels ("Part 2 of 36", "ACTIVITY")
  const el = sec.querySelector(".fxtxt,.fxflip")?.cloneNode(true);
  el?.querySelectorAll(`.fxeb,.fxkp`).forEach((x) => x.remove());
  return readable(el);
}
function fxRecordAnswer(u, key, ok, q) {
  const F = fxSt();
  if (key.startsWith("rf.")) {
    const k = key.split("~")[1];
    if (ok) {
      F.ref[u.id] = (F.ref[u.id] || []).filter((r) => (r.k || r) !== k);
      save();
    }
    return ok;
  }
  const sc = (F.score[u.id] = F.score[u.id] || { r: 0, w: 0 });
  const D = (F.done[u.id] = F.done[u.id] || {});
  if (D["q:" + key]) return null;
  D["q:" + key] = ok ? 1 : -1;
  if (ok) sc.r++;
  else {
    sc.w++;
    const R = (F.ref[u.id] = (F.ref[u.id] || []).map((r) => (typeof r === "string" ? { k: "", q: r } : r)));
    if (!R.some((r) => r.k === key)) {
      const it = fxFindItem(u, key),
        o = it && (it.opts || it.options);
      R.push({
        k: key,
        q,
        sec: FXALL.sections?.[FXSI]?.title || "",
        at: Date.now(),
        ans: it
          ? String(
              it.t === "truefalse"
                ? it.a
                  ? "True"
                  : "False"
                : o && typeof it.a === "number"
                  ? o[it.a]
                  : Array.isArray(it.a)
                    ? it.a[0]
                    : it.a,
            )
          : "",
        why: it?.why || "",
      });
    }
  }
  save();
  return ok;
}
function fxMark(u, key, ok, q) {
  const r = fxRecordAnswer(u, key, ok, q);
  fxStamp(u.id);
  return r;
}
/* find the question behind a refresher entry so it can be asked again */
function fxFindItem(u, k) {
  const p = k.split(".");
  if (p[0] === "quiz") return u.quiz[+p[1]];
  if (p[0] === "ws") {
    const w = u.worksheets.find((x) => x.id === p[1]);
    return w?.items[+p[2]];
  }
  if (p[0] === "chk")
    for (const kk of Object.keys(FXN))
      for (const x of u[kk] || [])
        if (x.id === p[1]) {
          const st = x.flow.find((y) => y.id === p[2]);
          if (st?.check) return { t: "mcq", p: st.check.q, opts: st.check.options, a: st.check.a, why: st.check.why };
        }
  return null;
}
/* the questions a refresher adds: ones that make a child reason (a quiz question, an odd one out, an order, a sort, a claim
   to judge), never fill-ins, term matching or drawing */
const FXDEEP = ["mcq", "odd", "order", "sort", "truefalse"];
function fxDeepItems(u) {
  const seen = new Set(),
    out = [],
    add = (k, it) => {
      if (!it || !FXDEEP.includes(it.t) || seen.has(it.p)) return;
      seen.add(it.p);
      out.push({ k, it });
    };
  (u.quiz || []).forEach((it, i) => add("quiz." + i, it));
  (u.worksheets || []).forEach((w) => (w.items || []).forEach((it, i) => add("ws." + w.id + "." + i, it)));
  return out;
}
// a refresher for one or more units: each unit gives its wrong answers first, then deep questions, at least 5 a unit
// and at least 5 in all
async function fxPractise(ids) {
  let units;
  try {
    units = await Promise.all([].concat(ids).map(fxLoad));
  } catch (e) {
    return toast("Couldn't open this unit just now.");
  }
  const u = units[0];
  FXU = u;
  FXPU = Object.fromEntries(units.map((x) => [x.id, x]));
  FXALL = FXALL?.sections && FXU === u ? FXALL : fxCards(u);
  const items = [],
    spare = [];
  units.forEach((x) => {
    const L = (fxSt().ref[x.id] || []).filter((r) => r.k),
      have = new Set(L.map((r) => r.k)),
      wrong = L.map((r) => ({ u: x, r, it: fxFindItem(x, r.k), wrong: true })).filter((y) => y.it),
      more = fxDeepItems(x)
        .filter((y) => !have.has(y.k))
        .map((y) => ({ u: x, r: { k: y.k }, it: y.it })),
      n = Math.max(0, 5 - wrong.length);
    items.push(...wrong, ...more.slice(0, n));
    spare.push(...more.slice(n));
  });
  items.push(...spare.slice(0, Math.max(0, 5 - items.length)));
  FXSI = -3;
  fxSolo(
    `${icon("again")} Refresher`,
    `${items.map(({ u: x, r, it, wrong }, i) => `<section class="fxc" data-i="${i}" data-key="rf" data-uid="${esc(x.id)}">${units.length > 1 ? `<div class="fxch"><span class="fxmeta">${esc(x.title)}</span></div>` : ""}<div class="fxtxt">${fxItem(x, "rf." + Date.now() + "~" + r.k, it, i, items.length).replace(/Question \d+ of \d+/, wrong ? "Let's try this one again" : "$&")}</div></section>`).join("")}<section class="fxc"><div class="fxtxt fxlead"><div class="fxbige">🌱</div><h2>Practice done</h2><p class="fxsm">Right answers have left your refresher list. The rest stay for next time.</p><button class="fxb" data-fx="close">Close</button></div></section>`,
  );
}
// A worksheet as a printable A4 sheet: each question type in a form a child can do with a pencil, answers on their own page
const WS_PRINT_CSS = `@page{size:A4;margin:14mm}*{box-sizing:border-box}body{margin:0;font:15px/1.45 Mukta,system-ui,sans-serif;color:#1f2440}
header{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #1f2440;padding-bottom:6px;font-size:13px}
.brand{font:400 20px 'Rozha One',serif}.brand b{color:#d7372b;font-weight:400}.brand span{font-size:15px}
h1{font:400 28px/1.15 'Rozha One',serif;margin:12px 0 2px}.sub{margin:0 0 6px;color:#646985}
ol.q>li{margin:0 0 16px;break-inside:avoid}ol.q>li>p{margin:0 0 6px;font-size:16px}
.opts{display:flex;flex-wrap:wrap;gap:8px 22px}.opts span::before{content:"";display:inline-block;width:14px;height:14px;border:2px solid #1f2440;border-radius:50%;margin-right:7px;vertical-align:-2px}
.line{border-bottom:1.5px solid #1f2440;height:28px}.box{border:2px solid #1f2440;border-radius:12px;height:150px}
.cards{display:grid;grid-template-columns:repeat(4,1fr);border:2px dashed #9aa0b8}.cards span{border:1px dashed #9aa0b8;padding:12px 6px;text-align:center;font-weight:700}
.cut{font-size:12px;color:#646985;margin:3px 0 8px}.cols{display:grid;gap:10px}.cols div{border:2.5px solid #1f2440;border-radius:12px;min-height:90px;padding:6px;text-align:center;font-weight:700}
.match{display:grid;grid-template-columns:1fr 34px 1fr 1.4fr;row-gap:12px;align-items:center}.match .w{border:2px solid #1f2440;border-radius:10px;padding:6px 10px;font-weight:700}.match .m{border:2px solid #9aa0b8;border-radius:10px;padding:6px 10px}.dot{width:12px;height:12px;border-radius:50%;background:#1f2440;justify-self:center}
.order div{display:flex;gap:10px;align-items:center;margin:5px 0}.order i{width:28px;height:28px;border:2px solid #1f2440;border-radius:6px;flex:none}
.bank{display:flex;flex-wrap:wrap;gap:8px}.bank span{border:2px solid #1f2440;border-radius:999px;padding:2px 12px;font-weight:700}
.views p{margin:4px 0;padding:6px 10px;border:1.5px solid #9aa0b8;border-radius:10px}.pick{display:inline-block;width:14px;height:14px;border:2px solid #1f2440;border-radius:50%;margin-right:8px;vertical-align:-2px}
.ans{page-break-before:always}.ans li{margin:0 0 10px}.foot{margin-top:18px;font-size:11px;color:#646985;border-top:1px solid #dce0ea;padding-top:4px}`;
// the same shuffle every time a sheet is printed, so a parent's copy matches the child's
const fxShuffle = (L, seed) => {
  let s = [...String(seed)].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 2147483647, 7);
  return L.map((x) => [x, (s = (s * 16807) % 2147483647)])
    .sort((a, b) => a[1] - b[1])
    .map((x) => x[0]);
};
function fxWsItem(it, key) {
  const o = it.opts || it.options,
    lines = (n) => '<div class="line"></div>'.repeat(n);
  if (it.t === "mcq" || it.t === "odd")
    return `<div class="opts">${o.map((x) => `<span>${esc(x)}</span>`).join("")}</div>`;
  if (it.t === "truefalse") return `<div class="opts"><span>True</span><span>False</span></div>`;
  if (it.t === "fill" || it.t === "count") return it.p.includes("__") ? "" : lines(1);
  if (it.t === "sort")
    return `<div class="cards">${fxShuffle(it.items, key)
      .map((x) => `<span>${esc(x[0])}</span>`)
      .join(
        "",
      )}</div><div class="cut">✂ Cut out the cards and stick each one in the right box.</div><div class="cols" style="grid-template-columns:repeat(${it.cats.length},1fr)">${it.cats.map((c) => `<div>${esc(c)}</div>`).join("")}</div>`;
  if (it.t === "match") {
    const R = fxShuffle(
      it.pairs.map((x) => x[1]),
      key,
    );
    return `<div class="match">${it.pairs.map((x, i) => `<div class="w">${esc(x[0])}</div><div class="dot"></div><div></div><div class="m">${esc(R[i])}</div>`).join("")}</div>`;
  }
  if (it.t === "order")
    return `<div class="order">${fxShuffle(it.items, key)
      .map((x) => `<div><i></i>${esc(x)}</div>`)
      .join("")}</div>`;
  if (it.t === "perspective")
    return `<div class="views">${it.views.map((v) => `<p><span class="pick"></span><b>${esc(v.who)}:</b> “${esc(v.says)}”</p>`).join("")}</div><p>${esc(it.ask)}</p>${lines(it.lines || 5)}`;
  if (it.t === "forces")
    return `<div class="bank">${o.map((x) => `<span>${esc(x)}</span>`).join("")}</div><div class="box"></div>`;
  if (it.t === "draw" || it.t === "label") return `<div class="box"></div>`;
  return lines(it.lines || 3);
}
/* a worksheet question's answer as one line of text, by question type */
const FX_WS_ANSWER = {
  mcq: (it) => (it.opts || it.options)[it.a],
  odd: (it) => (it.opts || it.options)[it.a],
  truefalse: (it) => (it.a ? "True" : "False"),
  sort: (it) =>
    it.cats
      .map(
        (c) =>
          `${c}: ${it.items
            .filter((x) => x[1] === c)
            .map((x) => x[0])
            .join(", ")}`,
      )
      .join(". "),
  match: (it) => it.pairs.map((p) => p.join(" → ")).join("; "),
  order: (it) => it.a.join(" → "),
  forces: (it) => it.a.map((f) => f.name + " " + f.dir).join(", "),
};
function fxWsAnswer(it) {
  const f = FX_WS_ANSWER[it.t],
    a = f ? f(it) : Array.isArray(it.a) ? it.a.join(" / ") : String(it.a ?? "");
  return `<b>${esc(a)}</b>${it.why ? ` ${esc(it.why)}` : ""}`;
}
function fxWsPrintDoc(u, w) {
  const head = `<header><div class="brand"><b>Deep</b>Kids <span>Gurukul</span></div><div>Name: ______________ &nbsp; Date: ________</div></header>`;
  return `<!doctype html><meta charset="utf-8"><title>${esc(w.title)}</title><link href="https://fonts.googleapis.com/css2?family=Rozha+One&family=Mukta:wght@400;700&display=swap" rel="stylesheet"><style>${FSVARS}${WS_PRINT_CSS}</style>
  ${head}<h1>${esc(w.title)}</h1><p class="sub">${esc(u.title)} · ${w.items.length} questions · about ${w.mins} minutes</p>
  <ol class="q">${w.items.map((it, i) => `<li><p>${esc(it.p.replace(/_{2,}/g, "__________"))}</p>${fxWsItem(it, w.id + i)}</li>`).join("")}</ol>
  <div class="foot">DeepKids Gurukul · ${esc(u.title)}</div>
  <section class="ans">${head}<h1>Answers, for grown-ups</h1><p class="sub">${esc(w.title)}</p><ol>${w.items.map((it) => `<li>${fxWsAnswer(it)}</li>`).join("")}</ol></section>`;
}
/* A game piece is text, or a card with a front and a back ({f, b}); on screen a two-sided card turns over when tapped */
function fxPiece(it, j, kind) {
  // an item is text, {f, img} for a card with a picture, or {f, b, img?} for a two-sided card
  const two = it.b != null,
    front = it.f != null ? `${it.img ? `<img src="${esc(it.img.src)}" alt="">` : ""}${esc(it.f)}` : esc(it);
  return `<div class="fxpc${two ? " two" : ""}" data-fx="flip" style="--h:${(j * 47) % 360}">${two ? `<span class="pcf">${front}</span><span class="pcb">${esc(it.b)}</span>` : front}</div>`;
}
/* The game's print-out. Two-sided cards come first, a page of fronts then a page of their backs, each row mirrored so a
   back lands behind its own front when the sheet is printed on both sides (or turned over and fed in again);
   the rules and the one-sided pieces follow */
function fxGamePrintDoc(g) {
  const PER = 20,
    cell = (t, img) => `<div class="pc">${img ? `<img src="${esc(img.src)}" alt="">` : ""}${esc(t)}</div>`,
    two = g.printables.filter((p) => p.items.some((it) => it.b != null)),
    one = g.printables.filter((p) => !two.includes(p));
  let sheets = "";
  two.forEach((p) => {
    for (let i = 0; i < p.items.length; i += PER) {
      const L = p.items.slice(i, i + PER),
        rows = [];
      for (let r = 0; r < L.length; r += 4) rows.push(L.slice(r, r + 4));
      sheets += `<section class="sheet"><p class="tag">${esc(p.title)} · fronts</p><div class="grid">${L.map((x) => cell(x.f ?? x, x.img)).join("")}</div></section>`;
      sheets += `<section class="sheet"><p class="tag">${esc(p.title)} · backs (print on the other side)</p><div class="grid">${rows
        .map((R) =>
          [...R, ...Array(4 - R.length).fill(null)]
            .reverse()
            .map((x) => (x ? cell(x.b ?? "") : `<div class="pc blank"></div>`))
            .join(""),
        )
        .join("")}</div></section>`;
    }
  });
  const tip = two.length
    ? `<div class="tip"><b>Two-sided cards.</b> Print the card pages on both sides of the paper, flipping on the long edge. No two-sided printing? Print the first card page, put the sheet back in the printer turned over, then print the next page. Or print both pages, glue them back to back, then cut.</div>`
    : "";
  const credits = [...new Set(g.printables.flatMap((p) => p.items.map((x) => x.img?.credit).filter(Boolean)))],
    rest = `<section><h1>${esc(g.title)}</h1>${tip}<h3>Rules</h3><ol>${g.rules.map((r) => `<li>${esc(r)}</li>`).join("")}</ol>${one.map((p) => `<h3>${esc(p.title)}</h3><div class="grid loose">${p.items.map((x) => cell(x.f ?? x, x.img)).join("")}</div>`).join("")}${credits.length ? `<p class="credit">Pictures: ${credits.map(esc).join(" · ")}</p>` : ""}</section>`;
  return `<!doctype html><meta charset="utf-8"><title>DeepKids</title><style>${FSVARS}@page{size:A4;margin:12mm}body{font:15px/1.5 Nunito,system-ui,sans-serif;margin:0}li{margin:10px 0}.sheet{page-break-after:always}.tag{font:700 12px sans-serif;color:#666;margin:0 0 6px}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}.sheet .pc{height:48mm}.pc{border:2px dashed #999;border-radius:10px;padding:8px;min-height:90px;font:600 14px sans-serif;display:flex;align-items:center;justify-content:center;text-align:center;box-sizing:border-box}.pc.blank{border-color:transparent}.sheet .pc{flex-direction:column;gap:4px}.pc img{width:100%;height:30mm;object-fit:cover;border-radius:6px}.credit{font-size:10px;color:#777}.loose .pc{display:block;text-align:left}.tip{border:2px solid #e8a317;border-radius:10px;padding:10px;margin:10px 0}</style>${sheets}${rest}`;
}
function fxPrint(id) {
  const u = FXU,
    w = u.worksheets.find((x) => x.id === id),
    g = [...u.games].find((x) => x.id === id);
  let h = "";
  if (w) h = fxWsPrintDoc(u, w);
  else if (g) h = fxGamePrintDoc(g);
  const f = document.createElement("iframe");
  f.style.cssText = "position:fixed;width:0;height:0;border:0";
  f.srcdoc = h;
  f.onload = () => {
    try {
      f.contentWindow.print();
    } catch (e) {
      toast("Printing isn't available here");
    }
    setTimeout(() => f.remove(), 60000);
  };
  document.body.appendChild(f);
}
function fxNote(q, ok, key) {
  const old = q.querySelector(".fxrefn");
  if (old) old.remove();
  if (ok === null) return;
  const n = document.createElement("p");
  n.className = "fxrefn" + (ok ? " ok" : "");
  n.innerHTML = key.startsWith("rf.")
    ? ok
      ? "🌱 Got it. It has left your refresher list."
      : `${icon("again")} Still on your refresher list. Read the explanation and try again later.`
    : ok
      ? ""
      : `${icon("again")} Added to your refresher list. Practise it later from <b>Plan → Refresher</b>.`;
  if (n.innerHTML) q.appendChild(n);
}
// under the title: a way back to the unit the family came from, or the earlier class's unit this one builds on
function fxBuildsOn(u) {
  if (FXFROM && DATA.units?.[FXFROM])
    return `<p class="fxsm"><button class="link" data-fx="backunit" data-u="${esc(FXFROM)}">← Back to ${esc(DATA.units[FXFROM].title)}</button></p>`;
  const id = fxEarlier(u),
    e = id && rank[fxUnitSt("unit|" + id)] < 2 ? DATA.units[id] : null;
  return e
    ? `<p class="fxsm fxbuilds">This builds on Class ${id.split(".L")[1]}: <button class="link" data-fx="goto" data-u="${esc(id)}">${esc(e.title)}</button>. If ${esc(S.child || "your child")} has not met those ideas yet, start there, then come back. If they have, carry on.</p>`
    : "";
}
// under every unit: what it builds on in earlier classes, where it goes further in later ones, and its neighbours in the topic
function fxUnitLinks(u) {
  const line = (id) => id.replace(/\.L\d+$/, ""),
    lv = (id) => +id.split(".L")[1],
    topic = u.id.split(".")[1],
    all = Object.keys(DATA.units || {}),
    same = all.filter((id) => line(id) === line(u.id) && id !== u.id).sort((a, b) => lv(a) - lv(b)),
    near = all.filter((id) => id.split(".")[1] === topic && line(id) !== line(u.id) && lv(id) === lv(u.id)).slice(0, 6),
    row = (id, tag) =>
      `<button class="menurow" data-fx="goto" data-u="${esc(id)}"><span><b>${esc(DATA.units[id].title)}</b><br><span class="xs muted">${tag} · Class ${lv(id)}${rank[fxUnitSt("unit|" + id)] >= 2 ? " · ✓ done" : ""}</span></span>${icon("next")}</button>`,
    sec = (h, ids, tag) =>
      ids.length
        ? `<section class="fxgroup"><h2>${h}</h2><div class="col">${ids.map((id) => row(id, tag)).join("")}</div></section>`
        : "";
  return (
    sec(
      "Before this",
      same.filter((id) => lv(id) < lv(u.id)),
      "Builds on",
    ) +
    sec(
      "Going further",
      same.filter((id) => lv(id) > lv(u.id)),
      "Later class",
    ) +
    sec("Related units", near, "Same topic")
  );
}
// the same unit in an earlier class: what this one builds on
function fxEarlier(u) {
  const line = u.id.replace(/\.L\d+$/, "");
  return Object.keys(DATA.units || {})
    .filter((id) => id.replace(/\.L\d+$/, "") === line && DATA.units[id] && +id.split(".L")[1] < +u.id.split(".L")[1])
    .sort((a, b) => +b.split(".L")[1] - +a.split(".L")[1])[0];
}
function fxClick(e) {
  const b = e.target.closest("[data-fx]");
  if (!b) return;
  const a = b.dataset.fx,
    sec = b.closest(".fxc") || document.querySelector(`#fxDlg .fxc[data-i="${FXCUR}"]`),
    u = FXPU[sec?.dataset.uid] || FXU,
    F = fxSt(),
    d = document.getElementById("fxDlg");
  if (a === "close") return fxClose();
  // a link to another unit opens it; its Back button returns here
  if (a === "goto") return fxOpen(b.dataset.u, false, u.id);
  if (a === "backunit") return fxOpen(b.dataset.u);
  if (a === "unitdone") {
    const D = (F.done[u.id] = F.done[u.id] || {});
    if (D["unit:man"]) delete D["unit:man"];
    else {
      D["unit:man"] = today;
      sfx("ok");
      toast("Marked done. It comes back in the refresher.");
    }
    commit();
    return fxDraw(-1, "");
  }
  if (a === "map") return fxMap();
  if (a === "sec") return fxGo(+b.dataset.s, +(b.dataset.c || 0));
  if (a === "jump") return fxScrollTo([...d.querySelectorAll(".fxgroup")].find((x) => x.dataset.g === b.dataset.g));
  if (a === "sum") {
    b.textContent = d.querySelector(".fxsum").classList.toggle("open") ? "Show less" : "Read all";
    return;
  }
  if (a === "save") {
    const S1 = (F.saved[u.id] = F.saved[u.id] || {}),
      k = sec.dataset.key;
    S1[k] = !S1[k];
    b.textContent = S1[k] ? "❤️" : "🤍";
    b.setAttribute("aria-pressed", !!S1[k]);
    save();
    return S1[k] && toast("Saved");
  }
  if (a === "read") return speak(fxCardText(sec));
  if (a === "wb") return wbOpen(u.explanations[+b.dataset.i]);
  if (a === "readall") {
    const sx = +b.dataset.n ? u.more_stories[b.dataset.n - 1] : u.story;
    return speak(sx.title + ". " + sx.text.join(" "));
  }
  if (a === "flip") return b.classList.toggle("on");
  if (a === "vote") {
    sec.querySelector(".fxreveal").hidden = false;
    b.parentNode.querySelectorAll("button").forEach((x) => (x.disabled = true));
    b.classList.add("on");
    return;
  }
  if (a === "opt") {
    const q = b.closest(".fxq"),
      ok = +b.dataset.i === +q.dataset.a;
    q.querySelectorAll(".fxopt").forEach((x, i) => {
      x.disabled = true;
      if (i === +q.dataset.a) x.classList.add("ok");
    });
    if (!ok) b.classList.add("bad");
    const w = q.querySelector(".fxwhy");
    w.hidden = false;
    w.textContent = (ok ? "✅ Yes! " : "Not quite: the right answer is in green. ") + (q.dataset.why || "");
    q.querySelector(".fxach")?.removeAttribute("hidden");
    sfx?.(ok ? "chime" : "flip");
    fxNote(q, fxMark(u, q.dataset.key, ok, q.querySelector(".fxqq").textContent), q.dataset.key);
    return;
  }
  if (a === "fill") {
    const q = b.closest(".fxq"),
      v = q.querySelector("input").value.trim().toLowerCase(),
      A = JSON.parse(b.dataset.ans),
      ok = !!v && A.some((x) => v.includes(String(x).toLowerCase()));
    const w = q.querySelector(".fxwhy");
    w.hidden = false;
    w.textContent = (ok ? "✅ Yes! " : `The answer: ${A[0]}. `) + b.dataset.why;
    fxNote(q, fxMark(u, q.dataset.key, ok, q.querySelector(".fxqq").textContent), q.dataset.key);
    return;
  }
  if (a === "done") {
    const D = (F.done[u.id] = F.done[u.id] || {});
    D[b.dataset.key] = 1;
    save();
    sec.classList.add("isdone");
    celebrate();
    const nx = sec.nextElementSibling;
    return nx && setTimeout(() => fxScrollTo(nx), 250);
  }
  if (a === "play") {
    const v = b.parentNode;
    v.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(v.dataset.yt)}?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Video"></iframe>`;
    return;
  }
  if (a === "m3d") {
    const v = b.parentNode;
    v.innerHTML = `<iframe src="https://sketchfab.com/models/${encodeURIComponent(v.dataset.sk)}/embed?autostart=1&ui_infos=0&ui_hint=2" allow="autoplay; fullscreen; xr-spatial-tracking" allowfullscreen title="3D model"></iframe>`;
    return;
  }
  if (a === "print") return fxPrint(b.dataset.id);
  if (a === "sheet") return fxSheet(b);
  if (a === "askcard") return fxChat(sec ? fxCardText(sec) : "");
  if (a === "thinkcard") return fxChat(sec ? fxCardText(sec) : "", false, null, b.dataset.q);
  if (a === "photo") return fxChat("", true);
}
const fxSongBtns = () => {
  const L = Object.values(DATA.songs || {});
  return L.length
    ? `<span class="eyebrow">Songs</span><div class="row chips">${L.map((sg) => `<button class="chip" data-act="fxsong" data-s="${esc(sg.id)}">🎵 ${esc(sg.title)}</button>`).join("")}</div>`
    : "";
};
/* a subtopic-level unit in the library and the daily plan: its parts are packed into days by the subject's daily minutes */
function fxParts(u) {
  return DATA.units?.[u?.c?.unit || u?.id]?.parts || [];
}
// the parts a family works through, in teaching order (the extras are left out)
const fxCoreOf = (P) => P.filter((p) => !FXOPT.has(p[2]));
const fxCap = (u) => Math.max(20, Math.round(hpdOf(u.subj || "sci") * 60));
// how many sessions of this unit have been done (finished, or the day's time used up)
const fxLogged = (id) => S.log.filter((l) => l.key === "unit|" + id && l.kind !== "skipped").length;
function fxPack(u, L) {
  const cap = fxCap(u),
    D = [];
  let cur = [],
    m = 0;
  for (const p of L) {
    if (cur.length && m + p[3] > cap) {
      D.push(cur);
      cur = [];
      m = 0;
    }
    cur.push(p);
    m += p[3];
  }
  if (cur.length) D.push(cur);
  return D;
}
// how much of a unit's main parts are done, 0 to 1
function fxCover(u) {
  const X = fxStates(u.c.unit),
    P = fxParts(u),
    core = fxCoreOf(P);
  return core.length ? core.filter((p) => X[P.indexOf(p)] === "done").length / core.length : 0;
}
// "Session 2 of 6" for a unit, counted from its parts and not from the days logged: the unit's sessions are fixed (its
// main parts packed into days), and the session now is the first one with a part still to do.
function fxSessionNo(u) {
  const X = fxStates(u.c.unit),
    P = fxParts(u),
    G = fxPack(u, fxCoreOf(P)),
    i = G.findIndex((g) => g.some((p) => X[P.indexOf(p)] !== "done"));
  return { n: i < 0 ? G.length : i + 1, tot: Math.max(1, G.length) };
}
// The sessions still to do, in order. Today's session holds what was done today plus the next parts that fit the day's
// time; whatever is still pending when the day ends moves up into the next session.
function fxDays(u) {
  const id = u.c.unit,
    P = fxParts(u),
    X = fxStates(id),
    D = fxSt().done[id] || {},
    isDone = (p) => X[P.indexOf(p)] === "done",
    core = fxCoreOf(P),
    cap = fxCap(u);
  if (S.log.some((l) => l.date === today && l.key === u.k && l.kind !== "skipped"))
    return fxPack(
      u,
      core.filter((p) => !isDone(p)),
    );
  const g = [];
  let m = 0;
  for (const p of core) {
    if (isDone(p) && D["at:" + p[0]] && D["at:" + p[0]] !== today) continue;
    if (g.length && m + p[3] > cap) break;
    g.push(p);
    m += p[3];
  }
  return g.length
    ? [
        g,
        ...fxPack(
          u,
          core.filter((p) => !isDone(p) && !g.includes(p)),
        ),
      ]
    : [];
}
function fxDayPlan(u) {
  const D = [...Array(fxLogged(u.c.unit)).fill([]), ...fxDays(u)];
  return D.length ? D : [[]];
}
function fxDaySteps(u, n) {
  const D = fxDayPlan(u),
    day = D[Math.min(n, D.length) - 1] || [],
    id = u.c.unit,
    P = fxParts(u);
  return day.map((p) => {
    const [lab, ic] = FXKC[fxGroup(p[2])] || ["Part", "✨"],
      i = P.findIndex((x) => x[0] === p[0]);
    return {
      kind: p[2] === "worksheets" ? "work" : p[2] === "quiz" ? "check" : "learn",
      label: lab,
      icon: ic,
      title: p[1],
      mins: p[3] / 60,
      html: `<p class="xs"><button class="link" data-act="fxopen" data-u="${esc(id)}">📚 Open the whole unit: every part, games, worksheets and more</button></p><p class="xs muted">Part ${i + 1} of ${P.length} · ${p[3]} min · ${{ done: "✔ done", pending: "⏳ pending: questions left", going: "▶ started", none: "not started" }[fxStates(id)[i]]}</p><button class="btn sm" data-act="fxpart" data-u="${esc(id)}" data-p="${esc(p[0])}">${ic} Open this part</button>`,
    };
  });
}
// On the board track, a family opens the DeepKids units linked to their own boards' chapters; the rest show, locked.
// The DeepKids track opens every unit (TRACKS.md "Who can see what").
const onDkTrack = () => ["combined", "none"].includes(S.board);
function dkUnitOpen(id) {
  if (onDkTrack() || tab === "newunits") return true;
  const B = boardsOn();
  return unitChapters(id).some((i) => B.includes(i.board));
}
// the lessons and board chapters that link to a unit
const unitChapters = (id) => DATA.items.filter((i) => (i.c?.units || []).some((x) => x.id === id));
// the picture on a unit's card (app/build/combined/build.py picks it), or the subject's picture if the unit has none
const unitPic = (id) => DATA.units?.[id]?.pic || subjPic(id.split(".")[0]);
// a subject's own picture, for anything without a picture of its own
const subjPic = (s) => `media/ui/subj-${["sci", "math", "eng", "hin", "wml", "wart"].includes(s) ? s : "dks"}.jpg`;
// a lesson's picture: its unit's, or the first unit it links to, or its subject's
const lessonPic = (u) => {
  const id = u.board === "unit" ? u.c?.unit : u.c?.units?.[0]?.id;
  return id ? unitPic(id) : subjPic(u.subj);
};
const firstSentence = (t) => String(t || "").split(/(?<=[.?!])\s/)[0];
// one card for a unit or lesson in the Library: its picture, title and first line, its board chapter as a small tag,
// a line of short facts (html), a button on the side (side) and a line under it (foot)
const unitCard = ({ act, pic, title, gist, tag, facts, side = "", foot = "", locked }) =>
  `<div class="fxucard${locked ? " locked" : ""}"><button class="fxopenbtn" ${act}><img src="${esc(pic)}" alt="" loading="lazy"><span class="fxuc"><b>${esc(title)}</b>${locked ? ' <span class="lk">🔒</span>' : ""}${gist ? `<span class="fxgist">${esc(gist)}</span>` : ""}${tag ? `<span class="fxtag">${esc(tag)}</span>` : ""}${facts.some(Boolean) ? `<span class="fxfacts">${facts.filter(Boolean).join(" · ")}</span>` : ""}</span></button>${side}${foot ? `<div class="fxfoot xs">${foot}</div>` : ""}</div>`;
// the first board chapter of a list ([{b, ref}]) in a few words ("NCERT Class 3 Ch 7"), the family's own board first
const shortRef = (refs) => {
  const r = refs.find((x) => boardsOn().includes(x.b)) || refs[0];
  return r ? `${BNAME[r.b] || r.b} ${r.ref}` : "";
};
// a unit's board chapter in a few words ("NCERT Class 3 Ch 7"), the family's own board first
const unitRef = (id) =>
  shortRef(
    unitChapters(id)
      .filter((i) => CHREF[i.board])
      .sort((a, b) => a.level - b.level || a.n - b.n)
      .map((i) => ({ b: i.board, ref: CHREF[i.board](i) })),
  );
const CHREF = {
  ncert: (i) => `Class ${i.level} Ch ${i.n}`,
  cambridge: (i) => `Stage ${i.level} Unit ${i.n}`,
  nios: (i) => `Lesson ${i.n}`,
};
// a lesson is in the plan when the class plan holds it or the family added it
const fxUnitBtns = (L) => {
  const planned = Object.fromEntries(S.subjects.map((sj) => [sj, new Set(plannedUnits(sj).map((u) => u.k))]));
  return L.map((x) => {
    const I = DATA.units?.[x.id] || {},
      k = "unit|" + x.id,
      u = unitBy(k),
      P = I.parts || [],
      X = fxStates(x.id),
      nd = X.filter((z) => z === "done").length,
      np = X.filter((z) => z === "pending").length,
      SD = u ? sessionsFor(u) : 0,
      s = u?.subj || "sci",
      open = dkUnitOpen(x.id),
      inPlan = (S.extra?.[s] || []).includes(k) || !!planned[s]?.has(k),
      q = `data-act="fxq" data-s="${s}" data-k="${esc(k)}"`;
    return unitCard({
      act: `data-act="fxopen" data-u="${esc(x.id)}"`,
      pic: unitPic(x.id),
      title: x.title,
      gist: firstSentence(I.summary?.text),
      tag: onDkTrack() ? "" : unitRef(x.id),
      locked: !open,
      facts: open
        ? [
            `About ${SD} session${SD === 1 ? "" : "s"}`,
            nd || np ? `<b>${nd} of ${P.length} parts done</b>${np ? `, ${np} with questions left` : ""}` : "",
          ]
        : [],
      side:
        open && !inPlan
          ? `<button class="fxadd" ${q} data-front="1" aria-label="Add to plan: ${esc(x.title)}">${icon("plus")}</button>`
          : "",
      foot: !open
        ? ""
        : inPlan
          ? `<b>✓ In the plan</b> · ${(S.next?.[s] || [])[0] === k ? "comes next" : "in the queue"} · <button class="link xs" data-fxsee="${s}" data-k="${esc(k)}">See it in Plan</button>`
          : `<span class="xs muted">The + puts it next in your plan. Or </span><button class="link xs" ${q}>put it last</button>`,
    });
  }).join("");
};
// what a locked unit says when tapped
const dkLocked = () =>
  toast(
    "This unit is on the DeepKids track. Your Board track opens only the DeepKids units linked to your book's chapters. To open them all, go to App settings, then Syllabus and how you learn, then Change syllabus or subjects, and pick the DeepKids track.",
    7000,
  );
// opens a unit at its first experiment
async function fxOpenExperiment(uid) {
  await fxOpen(uid);
  const ids = (FXU?.experiments || []).map((e) => e.id),
    i = (FXALL?.sections || []).findIndex((x) => ids.includes(x.id));
  if (i >= 0) fxGo(i, 0);
}
const fxDaysSince = (d) => Math.round((parse(today) - parse(d)) / 864e5);
function fxPS(id, p) {
  const F = fxSt(),
    D = F.done[id] || {},
    T = (F.time[id] || {})[p[0]] || 0;
  if (D["man:" + p[0]]) return "done";
  let a = 0;
  if (p[6]) for (const k in D) if (k.startsWith("q:" + p[6])) a++;
  const ok = a >= (p[4] || 0),
    reached = !!D["sec:" + p[0]] || (FXANS.includes(p[2]) && p[4] > 0 && ok);
  if (reached && ok) {
    if ((p[5] || 1) > 1) {
      const s0 = D["start:" + p[0]];
      if (!s0 || fxDaysSince(s0) < p[5] - 1) return "going";
    }
    return "done";
  }
  if (reached) return "pending";
  if (T > 0 || a > 0 || D["open:" + p[0]]) return "going";
  return "none";
}
function fxStates(id) {
  return drawnOnce("fxs|" + id, () => fxStatesOf(id));
}
function fxStatesOf(id) {
  const I = DATA.units?.[id] || {},
    P = I.parts || [],
    S0 = P.map((p) => fxPS(id, p)),
    sp = fxCoreOf(P).map((p) => p[0]),
    pos = (x) => sp.indexOf(x),
    last = Math.max(-1, ...sp.map((x, j) => (S0[P.findIndex((p) => p[0] === x)] === "done" ? j : -1)));
  return S0.map((x, i) => (x === "none" && pos(P[i][0]) >= 0 && pos(P[i][0]) < last ? "pending" : x));
}
// a part skipped while a later one was finished = pending; the extras are optional
function fxUnitSt(k) {
  return drawnOnce("fxu|" + k, () => fxUnitStOf(k));
}
function fxUnitStOf(k) {
  const id = k.slice(5),
    I = DATA.units?.[id];
  if (!I) return S.progress[k]?.status || "none";
  const P = I.parts || [],
    X = fxStates(id),
    sp = new Set(fxCoreOf(P).map((p) => p[0]));
  if (X.length && X.every((x) => x === "done")) return "mastered";
  // done: marked by the family, or four in five of the main parts finished (the extras are optional)
  const core = P.map((p, i) => [p, X[i]]).filter(([p]) => sp.has(p[0]));
  if (
    fxSt().done[id]?.["unit:man"] ||
    (core.length && core.filter(([, x]) => x === "done").length / core.length >= 0.8)
  )
    return "completed";
  return X.some((x) => x !== "none") || Object.keys(fxSt().done[id] || {}).some((d) => d.startsWith("open:"))
    ? "learning"
    : "none";
}
// Today ticks a unit's lesson done when its day's parts are all done, or the day's time is used up, whichever comes first
function fxLogSession(id) {
  const u = unitBy("unit|" + id),
    F = fxSt(),
    g = u && fxDays(u)[0];
  if (g && !S.log.some((l) => l.date === today && l.key === u.k && l.kind !== "skipped")) {
    const X = fxStates(id),
      P = fxParts(u);
    if (g.every((p) => X[P.indexOf(p)] === "done") || (F.day[id]?.[today] || 0) >= fxCap(u) * 60) logSession(u, "plan");
  }
  save();
}
// Dates every part that is now done; a part done just now also adds its linked units to the plan
function fxStamp(id) {
  const F = fxSt(),
    D = (F.done[id] = F.done[id] || {}),
    parts = DATA.units?.[id]?.parts || [],
    before = new Set(Object.keys(D).filter((k) => k.startsWith("at:")));
  let changed = 0,
    added = 0;
  parts.forEach((p) => {
    if (!D["at:" + p[0]] && fxPS(id, p) === "done") {
      D["at:" + p[0]] = today;
      changed = 1;
    }
  });
  if (changed) fxLogSession(id);
  parts.forEach((p) => {
    if (before.has("at:" + p[0]) || !D["at:" + p[0]]) return;
    (p[7] || []).forEach((lk) => {
      if (!DATA.units?.[lk]) return;
      const k = "unit|" + lk,
        s = lk.split(".")[0];
      if (!S.subjects.includes(s)) return;
      if (rank[statusOf(k)] >= 2) return;
      S.extra = { ...(S.extra || {}), [s]: [...new Set([...((S.extra || {})[s] || []), k])] };
      S.next = { ...(S.next || {}), [s]: [k, ...((S.next || {})[s] || []).filter((x) => x !== k)] };
      added = 1;
      toast(`Linked lesson added to tomorrow: ${DATA.units[lk].title}`, 5000);
    });
  });
  if (added) setTimeout(commit, 0);
}
const FXWT = {
  worksheets: "ws",
  quiz: "qz",
  experiments: "exp",
  projects: "proj",
  activities: "act",
  games: "act",
  challenges: "act",
};
function fxTrack(rungs, s, l) {
  const U = (id) => unitBy("unit|" + id),
    req = [],
    more = [],
    over = [];
  rungs.forEach((r) => {
    const L = (r.c?.units || [])
      .map((x) => x.id)
      .filter((id) => DATA.units?.[id])
      .sort((a, b) => (DATA.units[a].order || 0) - (DATA.units[b].order || 0));
    if (!L.length) {
      over.push(r);
      return;
    }
    L.forEach((id) => {
      const u = U(id);
      if (u) (DATA.units[id].req ? req : more).push(u);
    });
  });
  return [...req, ...over, ...more];
}
const fxReq = (u) => u?.board !== "unit" || !!DATA.units?.[u.c?.unit]?.req;
/* one sprint week each quarter: weeks 12, 25 and 38 from the start; only board-required lessons are planned that week */
function fxSprint(date) {
  const w = Math.floor((parse(date) - parse(S.start || today)) / (7 * 864e5));
  return S.board === "combined" && [12, 25, 38].includes(w);
}
function fxTake(queue, date) {
  if (fxSprint(date)) {
    const i = queue.findIndex((x) => fxReq(x.u));
    if (i > 0) return queue.splice(i, 1)[0];
  }
  return queue.shift();
}
/* ongoing multi-day experiments and projects from units: today's check-in and its minutes */
function fxOngoing(date) {
  const out = [];
  Object.keys(DATA.units || {}).forEach((id) => {
    const D = fxSt().done[id] || {};
    (DATA.units[id].parts || []).forEach((p) => {
      if ((p[5] || 1) < 2) return;
      const s0 = D["start:" + p[0]];
      if (!s0 || s0 > date) return;
      const day = Math.round((parse(date) - parse(s0)) / 864e5) + 1;
      if (day > p[5] || fxPS(id, p) === "done") return;
      const t = (p[8] || []).find((x) => x[0] === day);
      out.push({
        title: `${p[1]} · day ${day} of ${p[5]}` + (t ? ": " + t[2] : ""),
        name: p[1],
        day,
        of: p[5],
        part: p[0],
        look: t ? t[2] : "",
        key: id + "|" + p[0] + "|" + date,
        checks: (S.fxck || {})[id + "|" + p[0] + "|" + date] || [],
        mins: t ? +t[1] || 5 : 5,
        fx: id,
      });
    });
  });
  return out;
}
// ticking today's check on a day of a unit's multi-day part
const fxTick = (key) => {
  S.fxck = { ...(S.fxck || {}), [key]: [today] };
};
const fxOM = (open) => Math.min(30, 5 + open.filter((e) => e.fx).reduce((a, e) => a + e.mins, 0));
/* linked units: when a part is finished, the units it links to (a maths problem's maths unit, a project's units) join tomorrow's plan */
/* the DeepKids-track year plan (DATA.combined) lists topics in teaching order; each topic with written units is taught through
   them (board-required units in place, DeepKids-only units after the board topics) */
function fxExpand(base) {
  const out = [],
    more = [];
  base.forEach((r) => {
    const L =
      r.board === "combined"
        ? (r.c?.units || [])
            .map((x) => x.id)
            .filter((id) => DATA.units?.[id])
            .sort((a, b) => (DATA.units[a].order || 0) - (DATA.units[b].order || 0))
        : [];
    if (!L.length) {
      out.push(r);
      return;
    }
    L.forEach((id) => {
      const u = unitBy("unit|" + id);
      if (u) (DATA.units[id].req ? out : more).push(u);
    });
  });
  return [...out, ...more];
}
function fxWarmUnit(date) {
  const L = lessonsOn(date || today).map((l) => l.u);
  let u = L.find((x) => x.board === "unit");
  if (u) return u.c.unit;
  for (const x of [...L, dailyUnit()].filter(Boolean)) {
    const r = (x.c?.units || []).find((y) => DATA.units?.[y.id]);
    if (r) return r.id;
  }
  return null;
}
function fxRefs() {
  const F = fxSt();
  return Object.entries(F.ref || {})
    .map(([id, L]) => ({ id, n: (L || []).filter((r) => r.k).length }))
    .filter((x) => x.n && DATA.units?.[x.id]);
}
const FXGAP = [3, 10, 30, 60];
function fxPrep(u, n) {
  const D = fxDayPlan(u),
    day = D[Math.min(n, D.length) - 1] || [],
    out = [];
  day.forEach((p) =>
    (p[9] || []).forEach(([it, q, url], i) => {
      if (!it) return;
      out.push({
        id: `p|${u.k}|${p[0]}|${i}`,
        kind: url ? "buy" : "act",
        lead: url ? 2 : i === 0 && (p[5] || 1) > 1 ? 1 : 0,
        task: (url ? "Get: " : "Gather: ") + it + (q && !/\(.*\)/.test(it) ? ` (${q})` : ""), // the amount goes in brackets unless the item already says it
        where: url ? "Shop link in the lesson" : `For “${p[1]}”`,
        url,
      });
    }),
  );
  return out;
}
/* Practise again: every finished unit and chapter, plus every question answered wrongly anywhere */
function fxPractiseAll() {
  const U = fxRefs(),
    done = Object.keys(DATA.units || {}).filter((id) => rank[fxUnitSt("unit|" + id)] >= 2),
    R = S.fxRev || {},
    L = learnedUnits().filter((u) => u.board !== "unit" && rank[statusOf(u.k)] >= 2);
  const due = (id) => {
    const r = R[id] || { n: 0 };
    const D = fxSt().done[id] || {},
      last =
        r.at ||
        Object.keys(D)
          .filter((k) => k.startsWith("at:"))
          .map((k) => D[k])
          .sort()
          .pop();
    return last ? addDays(last, FXGAP[Math.min(r.n, 3)]) : today;
  };
  const w = U.length
    ? `<p class="xs"><b>Questions to try again</b></p>${U.map((x) => `<div class="row" style="justify-content:space-between"><span class="sm">${esc(DATA.units[x.id].title)} · ${x.n} question${x.n > 1 ? "s" : ""}</span><button class="btn sm" data-fxprac="${esc(x.id)}">Try ${x.n === 1 ? "it" : x.n}</button></div>`).join("")}`
    : "";
  const d =
    done.length || L.length
      ? `<p class="xs" style="margin-top:10px"><b>Finished units, to keep fresh</b></p>${done
          .map((id) => {
            const dd = due(id);
            return `<div class="row" style="justify-content:space-between"><span class="sm">${esc(DATA.units[id].title)} · <span class="muted">${dd <= today ? "due now" : "next review " + fmt(dd)}</span></span><button class="btn soft sm" data-act="fxpart" data-fxrev="${esc(id)}" data-u="${esc(id)}" data-p="quiz">Review</button></div>`;
          })
          .join(
            "",
          )}${L.map((u) => `<div class="row" style="justify-content:space-between"><span class="sm">${esc(chT(u))}</span><button class="btn soft sm" data-act="chapter" data-k="${u.k}">Review</button></div>`).join("")}`
      : "";
  return w || d
    ? `<section class="card">${w}${d}<p class="xs muted">The daily plan takes about ${RFS().mins} minutes from this list, most due first.</p></section>`
    : Object.values(masteryLists()).some((L) => L.length)
      ? ""
      : `<section class="card"><b>Nothing to practise yet</b><p class="sm muted">When your child gets a question wrong anywhere, or finishes a unit or chapter, it comes here to practise and review.</p></section>`;
}

/* Library → Games: quick games to play now with only paper and a pen, puzzles to play here (made from a unit's
   science words), and every printable game, each opening at its place in its unit. */
const gamesAll = () =>
  Object.values(DATA.units || {})
    .sort((a, b) => a.order - b.order)
    .flatMap((u) => (u.games || []).map((g) => ({ ...g, uid: u.id, ut: u.title })));
const gameRow = (g) =>
  `<button class="menurow" data-act="${g.quick ? "qgame" : "gameopen"}" data-u="${esc(g.uid)}" data-g="${esc(g.id)}"><span class="fs6">🎲</span><span><b>${esc(g.t)}</b><br><span class="xs muted">${esc(g.pl)}${g.mins ? " · " + g.mins + " min" : ""} · ${esc(g.ut)}</span></span>${icon("next")}</button>`;
const PUZZLES = [
  ["memory", "🃏", "Memory match", "Flip two cards: find each science word and its meaning."],
  ["words", "🔤", "Word search", "Find the science words hidden in the grid."],
];
function gamesTab() {
  const G = gamesAll(),
    Q = G.filter((g) => g.quick);
  return `<section class="sec"><div class="card rshead"><span class="eyebrow">Play and learn</span><h2>Games</h2><p class="sm">Quick games for a spare ten minutes, puzzles to play right here, and every card and board game from the units.</p></div></section>
   <section class="sec"><div class="sech"><h3>Puzzles to play here</h3></div><div class="pzgrid">${PUZZLES.map(([k, e, t, d]) => `<button class="pzcard" data-act="pzstart" data-k="${k}"><span>${e}</span><b>${t}</b><span class="xs muted">${d}</span></button>`).join("")}<button class="pzcard" data-act="games"><span>🧩</span><b>Daily games</b><span class="xs muted">Word of the Day, True or False, Odd One Out</span></button></div></section>
   <section class="sec"><div class="sech"><h3>Quick games: nothing to print</h3><span class="xs muted">${Q.length}</span></div><p class="xs muted">Write the few cards on paper slips, or play with nothing at all.</p><div class="card" style="gap:0">${Q.map(gameRow).join("")}</div></section>
   <section class="sec"><div class="sech"><h3>Print-and-play games</h3><span class="xs muted">${G.length - Q.length}</span></div><div class="card" style="gap:0">${G.filter(
     (g) => !g.quick,
   )
     .map(gameRow)
     .join("")}</div></section>`;
}
function qgameView() {
  const g = gamesAll().find((x) => x.uid === ui.sheet.u && x.id === ui.sheet.g);
  setSheetTitle(g ? g.t : "Game");
  if (!g) return "";
  return `<section class="sec"><span class="eyebrow">${esc(g.pl)}${g.mins ? " · " + g.mins + " min" : ""}</span><h2>${esc(g.t)}</h2><p class="xs muted">From the unit “${esc(g.ut)}”</p></section>
   ${g.slips?.length ? `<section class="sec"><h3>Write these on ${g.slips.length} paper slips</h3><div class="slips">${g.slips.map((s) => `<span>${esc(s)}</span>`).join("")}</div></section>` : `<section class="sec"><p class="sm"><b>Nothing to print or write.</b></p></section>`}
   <section class="sec"><h3>How to play</h3><ol class="rules">${g.rules.map((r) => `<li>${esc(r)}</li>`).join("")}</ol></section>
   <section class="sec"><button class="btn soft" data-act="gameopen" data-u="${esc(g.uid)}" data-g="${esc(g.id)}">Open it in the unit</button></section>`;
}
// opens a unit at one of its games
async function gameOpen(uid, gid) {
  if (ui.sheet) goBack();
  await fxOpen(uid);
  const i = (FXALL?.sections || []).findIndex((x) => x.id === gid);
  if (i >= 0) fxGo(i, 0);
}

// ---------------------------------------------------------------- the puzzles, from one unit's science words
const pzRnd = (seed) => {
  let s = seed >>> 0;
  return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296;
};
// today's unit: one the child is working on, else one by the date; "another" moves to the next
function pzUnit(skip = 0) {
  const ids = Object.keys(DATA.units || {}),
    going = Object.keys(fxSt().time).filter((id) => ids.includes(id));
  const L = going.length ? going : ids;
  return L[(dayNo + skip) % L.length];
}
async function pzStart(kind, skip = 0) {
  const id = pzUnit(skip);
  let u;
  try {
    u = await fxLoad(id);
  } catch (e) {
    return toast("Couldn't open the puzzle just now. Check your connection and try again.");
  }
  const r = pzRnd(dayNo * 31 + skip * 7 + id.length),
    T = (u.terms || []).slice().sort(() => r() - 0.5);
  if (kind === "memory") {
    const pairs = T.slice(0, 6).map((t, i) => ({ i, term: t.term, mean: t.meaning.split(/(?<=\.)\s/)[0] }));
    const cards = pairs
      .flatMap((p) => [
        { p: p.i, txt: p.term, w: 1 },
        { p: p.i, txt: p.mean, w: 0 },
      ])
      .sort(() => r() - 0.5);
    ui.pz = { kind, id, title: u.title, skip, cards, open: [], got: [], tries: 0 };
  } else {
    const words = T.map((t) => t.term.toUpperCase().replace(/[^A-Z]/g, ""))
        .filter((w, i, a) => w.length >= 3 && w.length <= 9 && a.indexOf(w) === i)
        .slice(0, 7),
      N = 10,
      grid = Array(N * N).fill(""),
      placed = [],
      DIRS = [
        [1, 0],
        [0, 1],
        [1, 1],
      ];
    words.forEach((w) => {
      for (let tryN = 0; tryN < 80; tryN++) {
        const [dx, dy] = DIRS[(r() * 3) | 0],
          x0 = (r() * (N - dx * (w.length - 1))) | 0,
          y0 = (r() * (N - dy * (w.length - 1))) | 0,
          cells = [...w].map((_, k) => (y0 + dy * k) * N + x0 + dx * k);
        if (cells.every((c, k) => !grid[c] || grid[c] === w[k])) {
          cells.forEach((c, k) => (grid[c] = w[k]));
          placed.push({ w, cells });
          break;
        }
      }
    });
    for (let c = 0; c < N * N; c++) if (!grid[c]) grid[c] = String.fromCharCode(65 + ((r() * 26) | 0));
    ui.pz = { kind, id, title: u.title, skip, N, grid, words: placed, found: [], pick: null };
  }
  if (ui.sheet?.mode === "puzzle") renderSheet();
  else openSheet({ mode: "puzzle" });
}
function puzzleView() {
  const P = ui.pz;
  setSheetTitle(P?.kind === "memory" ? "Memory match" : "Word search");
  if (!P) return "";
  const done = P.kind === "memory" ? P.got.length === P.cards.length / 2 : P.found.length === P.words.length;
  const head = `<p class="sm muted">Science words from “${esc(P.title)}”${done ? "" : P.kind === "memory" ? ". Tap two cards: a word and its meaning." : ". Tap the first letter of a word, then its last letter."}</p>`;
  const foot = `${done ? `<p class="pzwin">🎉 All found${P.kind === "memory" ? ` in ${P.tries} tries` : ""}!</p>` : ""}<div class="row"><button class="btn soft sm" data-act="pzstart" data-k="${P.kind}" data-skip="${P.skip + 1}">Another puzzle</button><button class="link sm" data-act="gameopen" data-u="${esc(P.id)}">Open this unit</button></div>`;
  if (P.kind === "memory")
    return `<section class="sec">${head}<div class="memgrid">${P.cards
      .map((c, i) => {
        const up = P.open.includes(i) || P.got.includes(c.p);
        return `<button class="memcard ${up ? "up" : ""} ${P.got.includes(c.p) ? "got" : ""} ${c.w ? "word" : ""}" data-act="pzflip" data-i="${i}" aria-label="${up ? esc(c.txt) : "Hidden card"}">${up ? esc(c.txt) : "?"}</button>`;
      })
      .join("")}</div>${foot}</section>`;
  const hit = new Set(P.words.filter((w) => P.found.includes(w.w)).flatMap((w) => w.cells));
  return `<section class="sec">${head}<div class="wsgrid" style="--n:${P.N}">${P.grid.map((ch, i) => `<button class="${hit.has(i) ? "hit" : ""} ${P.pick === i ? "pick" : ""}" data-act="pzcell" data-i="${i}">${ch}</button>`).join("")}</div><div class="wslist">${P.words.map((w) => `<span class="${P.found.includes(w.w) ? "got" : ""}">${w.w}</span>`).join("")}</div>${foot}</section>`;
}
function pzFlip(i) {
  const P = ui.pz;
  if (P.got.includes(P.cards[i].p) || P.open.includes(i)) return;
  if (P.open.length === 2) P.open = [];
  P.open.push(i);
  if (P.open.length === 2) {
    P.tries++;
    const [a, b] = P.open.map((k) => P.cards[k]);
    if (a.p === b.p && a.w !== b.w) {
      P.got.push(a.p);
      P.open = [];
      sfx("ok");
      if (P.got.length === P.cards.length / 2) setTimeout(celebrate, 150);
    } else sfx("tap");
  } else sfx("flip");
  renderSheet();
}
function pzCell(i) {
  const P = ui.pz;
  if (P.pick == null) P.pick = i;
  else {
    const a = P.pick,
      w = P.words.find(
        (x) =>
          !P.found.includes(x.w) &&
          ((x.cells[0] === a && x.cells.at(-1) === i) || (x.cells[0] === i && x.cells.at(-1) === a)),
      );
    P.pick = null;
    if (w) {
      P.found.push(w.w);
      sfx("ok");
      if (P.found.length === P.words.length) setTimeout(celebrate, 150);
    } else sfx("tap");
  }
  renderSheet();
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  gameopen(b, e, a, k) {
    gameOpen(b.dataset.u, b.dataset.g);
  },
  pzstart(b, e, a, k) {
    pzStart(b.dataset.k, +(b.dataset.skip || 0));
  },
  pzflip(b, e, a, k) {
    pzFlip(+b.dataset.i);
  },
  pzcell(b, e, a, k) {
    pzCell(+b.dataset.i);
  },
});

/* Library: topics, syllabus browsing, resources, the home shelf */
// one labelled row of choices (Board, Subject, Class...): the label says what the row picks, each kind has its colour
const pickRow = (kind, label, chips) =>
  `<div class="pick ${kind}"><span class="pickl">${label}</span><div class="row chips">${chips}</div></div>`;
function combinedTopicList(sj) {
  const cls = Object.keys(DATA.combined?.[sj] || {})
      .map(Number)
      .sort((a, b) => a - b),
    lv = cls.includes(ui.bl) ? ui.bl : cls.includes(S.levels?.[sj]) ? S.levels[sj] : cls[0],
    L = ((DATA.combined?.[sj] || {})[lv] || []).filter((e) => unitByK(e.k)),
    // the units that map to this class's board topics, one list with no grouping by topic, the board-required ones first
    ids = [...new Set(L.flatMap((e) => (e.units || []).map((x) => x.id)))]
      .filter((id) => DATA.units?.[id])
      .map((id, i) => [id, i])
      .sort((a, b) => !!DATA.units[b[0]].req - !!DATA.units[a[0]].req || a[1] - b[1])
      .map(([id]) => id),
    // a topic whose units are not all written yet keeps its older lesson until they are
    over = L.filter((e) => !(e.units || []).some((x) => DATA.units?.[x.id]));
  return {
    ctl:
      dkViewPick(sj) +
      pickRow(
        "c",
        "Class",
        cls
          .map((l) => `<button class="chip" aria-pressed="${lv === l}" data-act="bl" data-l="${l}">Class ${l}</button>`)
          .join(""),
      ),
    sum: ["Board topic units", `Class ${lv}`],
    count: `${ids.length} units`,
    body: `<p class="xs muted">The units that cover everything any board teaches in ${SUBJ[sj].toLowerCase()} in Class ${lv}, and more. Your plan follows this list.</p><section class="fxnew">${fxUnitBtns(ids.map((id) => DATA.units[id]))}</section>${over.length ? `<div class="libgrid">${over.map(combinedCard).join("")}</div>` : ""}`,
  };
}
// a lesson of the DeepKids class plan, on the same card as a unit, with the picture of a unit it links to
function combinedCard(e) {
  const u = unitByK(e.k),
    s = statusOf(u.k),
    nu = (e.units || []).length,
    n = u.c?.p?.days?.length;
  return unitCard({
    act: `data-act="chapter" data-k="${esc(u.k)}"`,
    pic: unitPic((e.units || []).find((x) => DATA.units?.[x.id]?.pic)?.id || u.subj),
    title: u.title,
    gist: firstSentence(u.c?.p?.summary),
    tag: shortRef(e.boards || []),
    facts: [
      [n ? `Lesson: ${n} session${n === 1 ? "" : "s"}` : "", nu ? `${nu} unit${nu === 1 ? "" : "s"}` : ""]
        .filter(Boolean)
        .join(" · "),
      s === "none" ? "" : `<b>${STATUS[s]}</b>`,
    ],
  });
}
// DeepKids track in the Library: per subject, the written units and topic ladder
function dkTrackBrowse() {
  const subjs = SUBJ_KEYS.filter((k) => !WFS.includes(k) && (S.board !== "combined" || DK_OPEN.includes(k))),
    sj = subjs.includes(ui.bs) ? ui.bs : "sci",
    chips = pickRow(
      "s",
      "Subject",
      subjs
        .map((s) => `<button class="chip" aria-pressed="${sj === s}" data-act="bs" data-s="${s}">${SUBJ[s]}</button>`)
        .join(""),
    );
  if (!UNIT_SUBJ.includes(sj))
    return {
      ctl: chips,
      sum: [SUBJ[sj]],
      count: "",
      body: `<p class="note">DeepKids ${esc(SUBJ[sj])} is coming soon. For now, its chapters are under Board track.</p>`,
    };
  const c = combinedBrowse(sj);
  return { ...c, ctl: chips + c.ctl, sum: [SUBJ[sj], ...c.sum] };
}
// a DeepKids subject two ways, picked under View: every unit by level 1 to 5 (the default), or the topics of a class (only where the subject has them)
const hasClassPlan = (sj) => !!DATA.combined?.[sj];
const dkViewPick = (sj) =>
  hasClassPlan(sj)
    ? pickRow(
        "v",
        "View",
        [
          ["topic", "DeepKids units"],
          ["class", "Board topic units"],
        ]
          .map(
            ([k, n]) =>
              `<button class="chip" aria-pressed="${(ui.dkview === "class" ? "class" : "topic") === k}" data-act="dkv" data-v="${k}">${n}</button>`,
          )
          .join(""),
      )
    : "";
const combinedBrowse = (sj) => (ui.dkview === "class" && hasClassPlan(sj) ? combinedTopicList(sj) : fxTopicLadder(sj));
// every unit of a subject, one level at a time: pick a level, see its units by strand; any open unit can be added to the
// plan alongside the class plan, and a count says how many more are coming
function fxTopicLadder(sj) {
  const T = DATA.ladder?.[sj] || [];
  if (!T.length) return { ctl: "", sum: [], count: "", body: "" };
  const lvs = [...new Set(T.flatMap((t) => t.levels.map(([l]) => +l)))].sort((a, b) => a - b),
    lv = lvs.includes(ui.bl) ? ui.bl : lvs.includes(S.levels?.[sj]) ? S.levels[sj] : lvs[Math.min(2, lvs.length - 1)],
    at = (t) => t.levels.find(([l]) => +l === lv)?.[1] || [],
    all = T.flatMap(at),
    have = all.filter(([id]) => DATA.units?.[id]),
    // units already begun come first, the most finished on top; the rest keep the order of the topic ladder
    parts = (id) => fxStates(id).filter((x) => x === "done").length,
    begun = have
      .filter(([id]) => fxStates(id).some((x) => x !== "none"))
      .map((x, i) => [x, parts(x[0]), i])
      .sort((a, b) => b[1] - a[1] || a[2] - b[2])
      .map(([x]) => x),
    strands = [...new Set(T.map((t) => t.strand))]
      .map((st) => [
        st,
        T.filter((t) => t.strand === st)
          .flatMap(at)
          .filter(([id]) => DATA.units?.[id] && !begun.some(([b]) => b === id)),
      ])
      .filter(([, L]) => L.length);
  const body = `<p class="xs muted">Level ${lv} is about Class ${DATA.levels?.[lv]?.cls || lv}. Add any unit to your plan, alongside your class plan.${["combined", "none"].includes(S.board) ? "" : " Units with a 🔒 open on the DeepKids track."}</p>
   <section class="fxnew">${begun.length ? `<h3 class="fxsh">Started</h3>${fxUnitBtns(begun.map(([id]) => DATA.units[id]))}` : ""}${strands.map(([st, L]) => `<h3 class="fxsh">${esc(st)}</h3>${fxUnitBtns(L.map(([id]) => DATA.units[id]))}`).join("")}${all.length > have.length ? `<p class="sm muted">${all.length - have.length} more units are coming at Level ${lv}.</p>` : ""}${fxSongBtns()}</section>`;
  return {
    ctl:
      dkViewPick(sj) +
      pickRow(
        "c",
        "Level",
        lvs
          .map((l) => `<button class="chip" aria-pressed="${lv === l}" data-act="bl" data-l="${l}">Level ${l}</button>`)
          .join(""),
      ),
    sum: ["Units", `Level ${lv}`],
    count: `${have.length} units`,
    body,
  };
}
const LSUBJ = {
  sci: "Science",
  math: "Maths",
  eng: "English",
  hin: "Hindi",
  think: "Thinking",
  code: "Coding",
  all: "Textbooks",
};
const STRN = {
  number: "Numbers and place value",
  operations: "Adding, subtracting, multiplying, dividing",
  fractions: "Fractions",
  measurement: "Measuring",
  ["time-money"]: "Time and money",
  shapes: "Shapes and space",
  patterns: "Patterns",
  data: "Data and graphs",
  reasoning: "Puzzles and reasoning",
  ["all-maths"]: "All of maths",
  phonics: "Phonics",
  reading: "Reading",
  stories: "Stories",
  vocabulary: "Words",
  grammar: "Grammar",
  writing: "Writing",
  speaking: "Speaking",
  ["all-english"]: "All of English",
  varnamala: "वर्णमाला",
  poems: "Poems",
  ["all-hindi"]: "All of Hindi",
  thinking: "Thinking routines",
  philosophy: "Philosophy",
  coding: "Coding",
  unplugged: "Unplugged",
  ["all-science"]: "All of science",
  textbooks: "Textbooks",
  ["all-subjects"]: "All subjects",
};
const rOverlap = (r, l) => r.ages[0] <= l + 6 && r.ages[1] >= l + 5;
/* curated: the best free resources tagged to the same topics, shown under our own sheets */
const CURT = {
  worksheet: "Printable",
  activity: "Hands-on",
  experiment: "Experiment",
  reading: "Story or reading",
  lesson: "Lesson",
  game: "Game",
  sim: "Simulation",
  "citizen-science": "Real science project",
  video: "Video",
};
const CURO = ["worksheet", "activity", "experiment", "reading", "game", "lesson", "citizen-science", "sim", "video"];
function curatedFor(u) {
  const T = new Set(topicsOf(u)),
    age = +S.age || 8;
  return (DATA.resources || [])
    .filter((r) => r.concepts.some((c) => T.has(c)) && r.access !== "paid")
    .map((r) => ({
      r,
      s: CURO.indexOf(r.type) * 2 + (age < r.ages[0] || age > r.ages[1] ? 6 : 0) + (r.access === "free" ? 0 : 1),
    }))
    .sort((a, b) => a.s - b.s)
    .map((x) => x.r);
}
const storyHtml = (st) =>
  `<article class="story"><h2>${esc(st.title)}</h2>${st.text.map((p, i) => `<p${i ? "" : ' class="first"'}>${esc(p)}</p>`).join("")}<div class="storyask"><b>Talk about it</b><ol>${st.ask.map((q) => `<li>${esc(q)}</li>`).join("")}</ol></div></article>`;
const LIBT = [
  ["topics", "Syllabus", "Every chapter of every board, by subject and class"],
  ["research", "Research Papers", "Real scientific papers, made easy to read as flashcards"],
  ["games", "Games", "Quick games to play now, puzzles to play here, and every card and board game"],
  ["science", "Curated Resources", "Free activities, simulations and videos, tagged to chapters"],
  [
    "have",
    "Home shelf",
    "Books, games and kits you have at home. Each goes into the plan on the day of the lesson it fits",
  ],
  [
    "mine",
    "Notes and study material",
    "Your own notes and study material, put with the matching lessons, with quizzes and refreshers",
  ],
  ["suggest", "Worth buying", "Books, games and kits picked for your child's age and syllabus"],
  ["read", "Read", "Books and stories to read together"],
  ["watch", "Watch", "Videos and shows worth watching"],
];
function resChapters(r) {
  const ks = new Set([...(r.chapters || []), ...r.concepts.flatMap((c) => RCON[c]?.chapters || [])]);
  return [...ks]
    .map(unitByK)
    .filter(Boolean)
    .sort((a, b) => chapterRank(a) - chapterRank(b));
}
const chipK = (u) => `<button class="chip xs" data-act="chapter" data-k="${esc(u.k)}">${esc(unitLabel(u))}</button>`;
// what the family owns that goes with a lesson: tagged to it when sorted, or (added by hand, untagged)
// sharing a real word with the lesson's title, like "bar magnets" and "Magnets: …"
const shelfWords = (t) =>
  new Set(
    (
      String(t)
        .toLowerCase()
        .match(/[a-z]{4,}/g) || []
    ).map((w) => w.replace(/(es|s)$/, "")),
  );
const SHELF_SKIP = new Set([
  "book",
  "game",
  "with",
  "from",
  "your",
  "what",
  "that",
  "this",
  "kid",
  "children",
  "little",
]);
const shelfFor = (u) =>
  (S.inv || []).filter(
    (i) =>
      (i.chapters || []).includes(u.k) ||
      (i.concepts || []).some((c) => (RCON[c]?.chapters || []).includes(u.k)) ||
      (!i.chapters?.length &&
        !i.concepts?.length &&
        [...shelfWords(i.name)].some((w) => !SHELF_SKIP.has(w) && shelfWords(u.title).has(w))),
  );
function invCard() {
  const D_ = ui.idump || {};
  return `<section class="card dump"><div class="row" style="flex-wrap:nowrap;gap:12px">${blob("var(--gum)", 7, "wow", "", 'width="48" height="48"')}<div><h3 class="fs5">Tell us what you have</h3><p class="xs muted">Type a list, say it with your keyboard's mic, or add photos of a shelf, book covers or game boxes. We sort it into books, games and more, and tag each to the chapters it helps with.</p></div></div>
   <textarea class="inp" id="invText" placeholder="Ruskin Bond's The Blue Umbrella, a magnifying glass, Ludo, Snakes and Ladders, a globe, Tinkle comics, a kids' microscope, 2 bar magnets">${esc(D_.text || "")}</textarea>
   <div class="row">${IMGOK ? `<label class="btn soft sm pointer">${icon("plus")}Photos<input type="file" id="invImg" accept="image/*" multiple hidden></label>` : lockBtn("shelf", "btn soft sm", "📷 Photos")}<span class="xs muted">${D_.files?.length ? D_.files.length + " photo" + (D_.files.length > 1 ? "s" : "") + " added" : ""}</span><button class="btn sm" data-act="isort" style="margin-left:auto" ${D_.busy ? "disabled" : ""}>${D_.busy ? "Sorting…" : "Sort it in"}</button></div>
   ${SAMPLE ? "" : `<p class="xs muted">A typed list is sorted on this phone. Reading photos uses AI credits.</p>`}${D_.err ? `<p class="sm err">${esc(D_.err)}</p>` : ""}
   ${D_.items ? `<div class="col" style="gap:8px">${D_.items.map((it, i) => `<div class="parsed ${it.keep ? "" : "off"}"><button class="ck ${it.keep ? "on" : ""}" data-act="ikeep" data-i="${i}" aria-label="Keep">${icon("check")}</button><div style="min-width:0"><b class="h4">${esc(it.name)}</b><p class="xs muted">${esc([CATS[it.cat] || "Other", it.by, it.kind, it.ages].filter(Boolean).join(" · "))}</p>${(it.chapters || []).length ? `<div class="row chips">${it.chapters.map(unitByK).filter(Boolean).slice(0, 3).map(chipK).join("")}</div>` : ""}</div></div>`).join("")}<div class="row"><button class="btn green" data-act="iadd">${icon("check")}Add ${D_.items.filter((x) => x.keep).length}</button><button class="btn line sm" data-act="iclear">Clear</button></div></div>` : ""}</section>`;
}
// the lessons planned for this year and after, in order, so each thing owned is matched to the lesson it will be used in
function invContext() {
  return S.subjects
    .flatMap((s) => plannedUnits(s).slice(0, 80))
    .slice(0, 260)
    .map((u) => `${u.k} = ${unitLabel(u)}`)
    .join("\n");
}
// a typed list of things the family owns, read on the phone: one thing per comma, line or "and", sorted by what it is
const INVCAT = [
  ["book", /\b(book|reader|encyclop|atlas|comic|magazine|dictionar|novel|series)|[A-Z][\w]+'s [A-Z]/],
  [
    "game",
    /\b(game|games|cards|puzzle|jigsaw|lego|blocks|chess|ludo|carrom|uno|monopoly|scrabble|domino|snakes|ladders|bingo|housie|pictionary|jenga|business)/i,
  ],
  ["electronics", /\b(tablet|laptop|computer|kindle|phone|ipad|speaker|tv|television)\b/i],
  [
    "equipment",
    /\b(microscope|magnif|telescope|globe|kit|scale|thermometer|magnet|prism|binocular|abacus|ruler|compass|stethoscope)/i,
  ],
  ["tool", /\b(scissors|hammer|screwdriver|tool|glue|stapler|saw|pliers)\b/i],
];
function invLocal(text) {
  // "Snakes and Ladders": an "and" between two capitalised words is part of a title
  return text
    .replace(/\b([A-Z][\w']*) and (?=[A-Z])/g, "$1 \u0026 ")
    .split(/\n|,|;|\band\b/i)
    .map((t) => t.replace(/ \u0026 /g, " and "))
    .map((t) =>
      t
        .trim()
        .replace(/^(we|i)\s+(have|own|got|bought)\s+/i, "")
        .replace(/^(a|an|the|some|our|my)\s+/i, "")
        .replace(/[.!]+$/, ""),
    )
    .filter((t) => t.length > 1)
    .map((name) => ({
      name: name[0].toUpperCase() + name.slice(1, 80),
      cat: (INVCAT.find(([, re]) => re.test(name)) || ["other"])[0],
      by: "",
      kind: "",
      ages: "",
      note: "",
      chapters: [],
      concepts: [],
      keep: true,
    }));
}
async function runInvSort() {
  const ta = document.getElementById("invText"),
    text = (ta?.value || "").trim(),
    D_ = (ui.idump = ui.idump || {});
  D_.text = text;
  // a typed list is sorted on the phone; AI only reads photos of shelves and covers
  if (!D_.files?.length) {
    D_.items = invLocal(text);
    D_.err = D_.items.length ? "" : "Type what you have, like “a microscope, Lego, Ganit Mala books”.";
    sfx(D_.items.length ? "ok" : "no");
    return render();
  }
  if (!SAMPLE) {
    D_.err = "Reading a photo uses AI credits. Type the names instead and they're added right away.";
    return render();
  }
  if (!text && !D_.files?.length) {
    D_.err = "Type something or add a photo first.";
    sfx("no");
    return render();
  }
  D_.busy = true;
  D_.err = "";
  render();
  const prompt = `You help a parent in India who homeschools ${S.child || "their child"} (age ${S.age}). They told us what learning things they own${D_.files?.length ? ", and attached photos (a shelf, book covers, game boxes, toys or equipment). Read every title, author and brand you can see" : ""}.
List each separate thing once. For each give: "name" (the real title or product name, as printed), "cat" (book|game|electronics|equipment|tool|other), "by" (author, publisher or maker if known, else ""), "kind" (e.g. picture book, chapter book, comic, board game, card game, puzzle, kit, instrument), "ages" (e.g. "6–9" if known, else ""), "note" (one short line on what it is or how it helps learning), "chapters" (0–4 keys from the list below that it genuinely helps with), "concepts" (0–3 ids from: ${Object.keys(RCON).join(", ")}).
Only tag chapters and concepts that truly fit. Never invent a title you can't read; if unsure write what you see, e.g. "a blue science activity book".
Chapters (key = label):
${invContext()}
Reply with only JSON: {"items":[{"name":"","cat":"","by":"","kind":"","ages":"","note":"","chapters":[],"concepts":[]}]}
Message:
"""${text.slice(0, 5000)}"""`;
  try {
    const opt = { modelTier: "quick", cache: false };
    if (D_.files?.length) opt.images = D_.files;
    const r = await SAMPLE.json(prompt, opt),
      valid = new Set([...allUnits(), ...everyUnit()].map((u) => u.k));
    D_.items = (Array.isArray(r?.items) ? r.items : [])
      .filter((x) => x && x.name)
      .map((x) => ({
        name: String(x.name).slice(0, 80),
        cat: CATS[x.cat] ? x.cat : "other",
        by: String(x.by || "").slice(0, 60),
        kind: String(x.kind || "").slice(0, 40),
        ages: String(x.ages || "").slice(0, 10),
        note: String(x.note || "").slice(0, 160),
        chapters: (x.chapters || []).filter((k) => valid.has(k)).slice(0, 4),
        concepts: (x.concepts || []).filter((c) => RCON[c]).slice(0, 3),
        keep: true,
      }));
    if (!D_.items.length) D_.err = "We couldn't find anything in that. Try listing titles.";
    sfx(D_.items.length ? "ok" : "no");
  } catch (e) {
    D_.err = aiError(e);
    sfx("no");
  }
  D_.busy = false;
  render();
}
/* the home shelf: each thing a family has is a card with its picture, and tapping it shows the lessons in the plan that use it */
const SHELFEMOJI = { book: "📚", game: "🎲", electronics: "🔌", equipment: "🧰", tool: "🔧", other: "✨" };
// item id -> the planned lessons it goes with
function shelfUse() {
  const M = {};
  S.subjects
    .flatMap((s) => plannedUnits(s))
    .forEach((u) => shelfFor(u).forEach((i) => (M[i.id] = [...(M[i.id] || []), u])));
  return M;
}
function thingCover(i) {
  const h = [...i.name].reduce((a, c) => a + c.charCodeAt(0), 0),
    col = ["var(--tang)", "var(--aqua)", "var(--peri)", "var(--sun)", "var(--forest)", "var(--sky)", "var(--soil)"][
      h % 7
    ];
  return `<span class="cover" style="--c:${col}">${i.img ? `<img src="${esc(i.img)}" alt="" loading="lazy" referrerpolicy="no-referrer">` : `<span class="cemo">${SHELFEMOJI[i.cat] || "✨"}</span>`}</span>`;
}
function shelfThing(i, use) {
  const n = (use[i.id] || []).length;
  return `<button class="thing" data-act="invsel" data-i="${esc(i.id)}" aria-pressed="${ui.invSel === i.id}">${thingCover(i)}<b>${esc(i.name)}</b><span class="xs muted">${esc(CATS[i.cat] || "Other")}${n ? ` · in ${n} lesson${n > 1 ? "s" : ""}` : ""}</span></button>`;
}
function invItem(i, use) {
  const L = use[i.id] || [];
  return `<div class="thingd">${thingCover(i)}<div class="thingm"><b class="h4">${esc(i.name)}</b><span class="xs muted">${esc([CATS[i.cat], i.by, i.kind].filter(Boolean).join(" · "))}</span>${i.note ? `<p class="xs muted">${esc(i.note)}</p>` : ""}<div class="row"><label class="btn soft sm pointer">${icon("plus")}${i.img ? "Change picture" : "Add a picture"}<input type="file" accept="image/*" data-invpic="${esc(i.id)}" hidden></label><button class="btn line sm" data-act="invdel" data-i="${esc(i.id)}">Remove</button></div></div>
    <div class="thingl"><span class="eyebrow">Lessons in your plan that use it</span>${
      L.length
        ? L.slice(0, 6)
            .map(
              (u) =>
                `<button class="plain irow" data-act="chapter" data-k="${esc(u.k)}"><b>${esc(chT(u))}</b><span class="xs muted">${esc(SUBJ[u.subj])}</span></button>`,
            )
            .join("")
        : `<p class="xs muted">None yet. When a lesson in your plan uses something like this, it shows here.</p>`
    }</div></div>`;
}
// a picture for something the family added, found without AI: a book's cover from Open Library, anything else from its Wikipedia page
async function invFindPicture(id) {
  const find = () => (S.inv || []).find((x) => x.id === id),
    i = find();
  if (!i || i.img || i.noimg) return;
  const words = (t) =>
      String(t)
        .toLowerCase()
        .replace(/[^a-z0-9 ]/g, " ")
        .split(/\s+/)
        .filter((w) => w.length > 2),
    mine = words(i.name),
    fits = (title) => {
      const t = new Set(words(title));
      return mine.filter((w) => t.has(w)).length >= Math.max(1, Math.ceil(mine.length / 2));
    };
  let url = "";
  try {
    if (i.cat === "book") {
      const r = await (
        await fetch(
          `https://openlibrary.org/search.json?title=${encodeURIComponent(i.name)}${i.by ? `&author=${encodeURIComponent(i.by)}` : ""}&limit=3&fields=title,cover_i`,
        )
      ).json();
      const d = (r.docs || []).find((x) => x.cover_i && fits(x.title));
      if (d) url = `https://covers.openlibrary.org/b/id/${d.cover_i}-M.jpg`;
    }
    if (!url) {
      const r = await (
        await fetch(
          `https://en.wikipedia.org/w/api.php?action=query&format=json&origin=*&generator=search&gsrsearch=${encodeURIComponent(i.name + (i.cat === "game" ? " game" : ""))}&gsrlimit=3&prop=pageimages&piprop=thumbnail&pithumbsize=300`,
        )
      ).json();
      const p = Object.values(r.query?.pages || {})
        .sort((a, b) => a.index - b.index)
        .find((x) => x.thumbnail && fits(x.title));
      if (p) url = p.thumbnail.source;
    }
  } catch (e) {}
  const j = find();
  if (!j) return;
  if (url) j.img = url;
  else j.noimg = 1;
  commit();
}
// the family's own photo of a thing, shrunk to a small square-ish picture kept with it
async function invPicture(id, file) {
  const b = await createImageBitmap(file),
    k = Math.min(1, 320 / Math.max(b.width, b.height)),
    c = document.createElement("canvas");
  c.width = Math.round(b.width * k);
  c.height = Math.round(b.height * k);
  c.getContext("2d").drawImage(b, 0, 0, c.width, c.height);
  const i = (S.inv || []).find((x) => x.id === id);
  if (!i) return;
  i.img = c.toDataURL("image/jpeg", 0.7);
  commit();
}
const RTYPE = {
  sim: "Simulation",
  worksheet: "Worksheet",
  experiment: "Experiment",
  activity: "Activity",
  video: "Video",
  game: "Game",
  reading: "Reading",
  lesson: "Lesson",
  tool: "Tool",
  "citizen-science": "Citizen science",
};
const RACC = { free: "Free", "free-account": "Free sign-up", freemium: "Partly free", paid: "Paid" };
const RCON = Object.fromEntries((DATA.rconcepts || []).map((c) => [c.id, c]));
const rFits = (r) => !S.age || (r.ages[0] <= S.age && S.age <= r.ages[1]);
function resourcesFor(u) {
  const L = (DATA.resources || []).filter(
    (r) => (r.chapters || []).includes(u.k) || r.concepts.some((c) => (RCON[c]?.chapters || []).includes(u.k)),
  );
  // maths, English and Hindi also get the free resources for their level
  if (u.subj === "sci" || !LSUBJ[u.subj]) return L;
  const seen = new Set(L.map((r) => r.url));
  return [
    ...L,
    ...(DATA.resources || []).filter((r) => r.subj.includes(u.subj) && rOverlap(r, u.level || 1) && !seen.has(r.url)),
  ];
}
const resSort = (L) =>
  [...L].sort((a, b) => rFits(b) - rFits(a) || (a.access === "free" ? 0 : 1) - (b.access === "free" ? 0 : 1));
function resCard(r, i) {
  const ch = resChapters(r),
    show = ch.slice(0, 3),
    more = ch.length - show.length;
  return `<div class="libcard rescard"><span class="row" style="gap:6px;flex-wrap:wrap"><span class="pill">${RTYPE[r.type] || esc(r.type)}</span><span class="xs muted">Ages ${r.ages[0]}–${r.ages[1]} · ${RACC[r.access] || ""}${(r.lang || []).filter((l) => l !== "en").length ? " · " + r.lang.map((l) => l.toUpperCase()).join(", ") : ""}</span></span>
   <a href="${esc(r.url)}" target="_blank" rel="noopener" style="color:inherit"><b>${esc(r.title)} ↗</b></a><span class="xs muted">${esc(r.source)}</span><span class="sm">${esc(r.desc)}</span>${r.how ? `<span class="xs"><b>How to use:</b> ${esc(r.how)}</span>` : ""}
   <span class="xs"><b>${r.concepts.length ? "Idea" : "Area"}:</b> ${(r.concepts.length ? r.concepts.map((c) => esc(RCON[c]?.concept || c)) : r.strands.map((s) => esc(STRN[s] || s))).join(" · ")}</span>
   ${show.length ? `<span class="xs"><b>Fits:</b></span><div class="row chips">${show.map(chipK).join("")}${more > 0 ? `<span class="xs muted">+${more} more</span>` : ""}</div>` : ""}</div>`;
}
function resTab(u) {
  const L = resSort(resourcesFor(u));
  if (!L.length) return `<p class="note">No outside resources tagged to this chapter yet.</p>`;
  const ty = ui.rtc || "all",
    T = [...new Set(L.map((r) => r.type))],
    F = ty === "all" ? L : L.filter((r) => r.type === ty);
  return `<p class="sm muted">${L.length} free and low-cost resources from trusted sites, matched to this chapter's ideas.${S.age ? ` Ones that suit age ${S.age} come first.` : ""}</p><div class="row" style="flex-wrap:wrap;gap:6px">${[["all", "All"], ...T.map((t) => [t, RTYPE[t] || t])].map(([k, n]) => `<button class="chip" aria-pressed="${ty === k}" data-act="rtc" data-t="${k}">${n}</button>`).join("")}</div><div class="grid2">${F.map(resCard).join("")}</div>`;
}
function scienceTab() {
  const R = DATA.resources || [],
    sj = ui.rsj || "sci",
    C = DATA.rconcepts || [],
    cn = ui.rc || "",
    ty = ui.rt || "all",
    fit = ui.rfit !== false;
  const inS = R.filter((r) => r.subj.includes(sj)),
    tags = (r) => (sj === "sci" ? r.concepts.concat(r.strands) : r.strands);
  let L = inS.filter((r) => (!cn || tags(r).includes(cn)) && (ty === "all" || r.type === ty) && (!fit || rFits(r)));
  const counts = {};
  inS.forEach((r) => tags(r).forEach((c) => (counts[c] = (counts[c] || 0) + 1)));
  const opts =
    sj === "sci"
      ? [...C.map((c) => [c.id, c.concept]), ["all-science", STRN["all-science"]]]
      : Object.keys(counts).map((k) => [k, STRN[k] || k]);
  return `<section class="sec"><p class="sm muted">${R.length} free and low-cost resources from trusted sites: NASA, Cambridge's NRICH, Harvard's Project Zero, Stanford's youcubed, Khan Academy, PhET, Oak National Academy, StoryWeaver, NCERT and many more. Each one is described and tagged so you can find the right one fast.</p>
   <div class="seg">${Object.entries(LSUBJ)
     .filter(([k]) => R.some((r) => r.subj.includes(k)))
     .map(
       ([k, n]) =>
         `<button aria-pressed="${sj === k}" data-act="rsj" data-v="${k}">${n} (${R.filter((r) => r.subj.includes(k)).length})</button>`,
     )
     .join("")}</div>
   <div class="field"><label for="rcSel">${sj === "sci" ? "Idea" : "Area"}</label><select class="inp" id="rcSel"><option value="">Everything</option>${opts
     .filter(([k]) => counts[k])
     .map(([k, n]) => `<option value="${esc(k)}" ${cn === k ? "selected" : ""}>${esc(n)} (${counts[k]})</option>`)
     .join("")}</select></div>
   <div class="row" style="flex-wrap:wrap;gap:6px">${[["all", "All"], ...Object.entries(RTYPE)]
     .filter(([k]) => k === "all" || inS.some((r) => r.type === k))
     .map(([k, n]) => `<button class="chip" aria-pressed="${ty === k}" data-act="rt" data-t="${k}">${n}</button>`)
     .join("")}</div>
   ${S.age ? `<button class="chip self-start" aria-pressed="${fit}" data-act="rfit">Suits age ${S.age}</button>` : ""}
   <p class="xs muted">${L.length} shown</p><div class="grid2">${resSort(L)
     .slice(0, ui.rmore || 40)
     .map(resCard)
     .join(
       "",
     )}</div>${L.length > (ui.rmore || 40) ? `<button class="btn line sm" data-act="rmore">Show more</button>` : ""}</section>`;
}
function tagsOf(u) {
  const T = [];
  const tag = (i) => ({
    board: i.board,
    txt: `${BOARDS[i.board] ? BOARDS[i.board].split(" ")[0] + " · " : ""}Class ${DATA.levels[i.level].cls} · ${i.book.replace(/ · Class \d+$/, "").replace(/ \(Class \d+\)$/, "")}${/^\d+$/.test(i.n) ? (i.board === "waldorf" ? " · Block " : " · Ch ") + i.n : ""}`,
    k: i.k,
    subj: i.subj,
  });
  if (u.board === "gen") {
    (u.gen.tags || []).forEach((k) => {
      const i = DATA.items.find((z) => z.k === k);
      if (i) T.push(tag(i));
    });
  } else {
    T.push(tag(u));
    const ids = u.dk || [];
    DATA.items
      .filter((i) => i.k !== u.k && i.board !== u.board && ids.some((d) => (i.dk || []).includes(d)))
      .slice(0, 4)
      .forEach((i) => T.push(tag(i)));
  }
  return T;
}
function subjectsOf(u) {
  const s = new Set([u.subj]);
  if (u.board === "gen") (u.gen.subjects || []).forEach((x) => SUBJ[x] && s.add(x));
  tagsOf(u).forEach((t) => s.add(t.subj));
  return [...s];
}
function summaryOf(u) {
  if (u.board === "gen") return u.gen.summary || "";
  const T = tagsOf(u)
    .map((t) => DATA.items.find((i) => i.k === t.k))
    .filter(Boolean);
  const s = T.map((i) => i.c?.covers).filter(Boolean);
  return [...new Set(s)].join(" ");
}
function ideasOf(u) {
  if (u.board === "gen") return { sum: u.gen.plusSummary || "", ideas: (u.gen.ideas || []).map(String) };
  if (u.board === "mine") return { sum: u.c.p.summary, ideas: [] };
  const x = u.c?.x;
  if (x) return { sum: x.oneness, ideas: x.deep.map((d) => d.q) };
  return { sum: "", ideas: [] };
}
function relatedOf(u) {
  const pool = allUnits(),
    ids = u.dk || [],
    pre = prereqOf(u)
      .map((k) => unitBy(k))
      .filter(Boolean)
      .slice(-2);
  let deeper = pool
    .filter((i) => i.k !== u.k && i.subj === u.subj && i.level > u.level && ids.some((d) => (i.dk || []).includes(d)))
    .slice(0, 3);
  if (!deeper.length && u.board !== "gen") {
    const us = DATA.items.filter((i) => i.board === u.board && i.subj === u.subj && i.book === u.book),
      j = us.findIndex((i) => i.k === u.k);
    deeper = us.slice(j + 1, j + 2);
  }
  const wider = pool
    .filter((i) => i.k !== u.k && i.subj !== u.subj && ids.some((d) => (i.dk || []).includes(d)))
    .slice(0, 4);
  const names = u.board === "gen" ? u.gen.related || {} : {};
  return { pre, deeper, wider, names };
}
const uchip = (v) =>
  `<button class="chip ${subjClass(v.subj)}" data-act="chapter" data-k="${v.k}"><span class="dotc"></span>${esc(v.title)}</button>`;
// packed: the topic's own lesson already shows the summary above, so it is not said twice
function topicOverview(u, packed) {
  const m = modeOf(),
    T = tagsOf(u),
    I = ideasOf(u),
    R = relatedOf(u),
    sub = subjectsOf(u);
  let h = `<section class="card"><span class="eyebrow">Where this topic sits</span><div class="row">${T.length ? T.map((t) => `<span class="chip">${esc(t.txt)}</span>`).join("") : `<span class="chip">Not in a board syllabus · DeepKids topic</span>`}${sub.length > 1 ? sub.map((s) => `<span class="chip ${subjClass(s)}"><span class="dotc"></span>${SUBJ[s]}</span>`).join("") : ""}</div>
    ${packed || !summaryOf(u) ? "" : `<span class="eyebrow" style="margin-top:4px">Summary</span><p>${esc(summaryOf(u))}</p>`}</section>`;
  if (I.sum || I.ideas.length)
    h += `<section class="oneness"><span class="eyebrow">Big ideas</span>${I.sum ? `<p>${esc(I.sum)}</p>` : ""}<ul>${I.ideas.map((i) => `<li>${esc(i)}</li>`).join("")}</ul></section>`;
  if (m === "books")
    h += `<section class="card r-you tint"><b class="h4">Lesson plans come with DeepKids Plus</b><p class="sm">Ready-made plans for each lesson, big questions, worksheets and games. Switch in App settings.</p></section>`;
  if (u.board !== "gen" && m === "plus")
    h += `<section class="card"><span class="eyebrow">Suggested reading</span><p class="sm">${esc(u.book)}${chNo(u) ? ", " + chNo(u) : ""}${(u.c?.read || []).length ? "; " + u.c.read.map(esc).join("; ") : ""}</p></section>`;
  if (u.board === "gen" && (u.gen.books || []).length)
    h += `<section class="card" style="gap:0"><span class="eyebrow" style="margin-bottom:4px">Books to try</span>${u.gen.books
      .slice(0, 5)
      .map(
        (b) =>
          `<a class="res" href="${AZ((b.title || "") + " " + (b.author || ""))}" target="_blank" rel="noopener"><b>${esc(b.title)} ↗</b><span class="xs muted">${esc(b.author || "")}${b.why ? " · " + esc(b.why) : ""}</span></a>`,
      )
      .join("")}</section>`;
  if (R.pre.length || R.deeper.length || R.wider.length || Object.keys(R.names).length)
    h += `<section class="card"><span class="eyebrow">Related topics</span>${R.pre.length ? `<div><span class="xs muted">Needs first</span><div class="row">${R.pre.map(uchip).join("")}</div></div>` : ""}${R.deeper.length ? `<div><span class="xs muted">Go deeper</span><div class="row">${R.deeper.map(uchip).join("")}</div></div>` : ""}${R.wider.length ? `<div><span class="xs muted">Go wider</span><div class="row">${R.wider.map(uchip).join("")}</div></div>` : ""}${[
      "prereq",
      "deeper",
      "wider",
    ]
      .filter((k) => (R.names[k] || []).length)
      .map(
        (k) =>
          `<div><span class="xs muted">${{ prereq: "Needs first", deeper: "Go deeper", wider: "Go wider" }[k]}</span><div class="row">${R.names[
            k
          ]
            .slice(0, 4)
            .map((n) => `<button class="chip" data-act="tsearch" data-q="${esc(n)}">${esc(n)}</button>`)
            .join("")}</div></div>`,
      )
      .join("")}</section>`;
  return h;
}
function plansTab(u) {
  const O = planOptions(u),
    pk = ((S.planPick || {})[u.k] || {}).full || O.full[0]?.id,
    card = (o, i) =>
      `<section class="card optcard ${o.id === pk ? "chosen" : ""}"><div class="sech"><b class="h5">${esc(o.name)}</b>${o.id === pk ? `<span class="pill completed">Chosen</span>` : o.placeholder ? `<span class="pill">Placeholder</span>` : o.gen ? `<span class="pill learning">Claude draft</span>` : ""}</div><p class="sm">${esc(o.idea)}</p>${o.parts ? `<ol class="dsteps">${o.parts.map((p) => `<li><span>${esc(p.label)}</span><b>${esc(p.title)}</b><i>${p.mins ? p.mins + " min" : Math.round(p.f * 100) + "%"}</i></li>`).join("")}</ol>` : `<p class="xs muted">${sessionsFor(u)} lesson days, step by step.</p>`}${o.id !== pk ? `<button class="btn sm line self-start" data-act="ppick" data-k="${u.k}" data-o="${o.id}">Use this plan</button>` : ""}</section>`;
  return `<p class="xs muted">Pick one way to teach this chapter. The plans you don't pick come back as games, refreshers and jokes on other days.</p>
   <h3>Full plans</h3>${O.full.map(card).join("")}
   <h3>Short plans · about 30 minutes</h3>${O.busy.map((o, i) => card(o, i + 3)).join("")}`;
}
function topicHits(q) {
  q = q.trim().toLowerCase();
  if (!q) return [];
  const words = q.split(/\s+/).filter((w) => w.length > 2);
  return allUnits()
    .map((u) => {
      const hay = (u.title + " " + (u.c?.covers || "") + " " + (u.gen?.summary || "")).toLowerCase();
      let sc = hay.includes(q) ? 5 : 0;
      words.forEach((w) => {
        if (hay.includes(w)) sc++;
      });
      if (u.title.toLowerCase().includes(q)) sc += 5;
      return { u, sc };
    })
    .filter((x) => x.sc > 0)
    .sort((a, b) => b.sc - a.sc)
    .slice(0, 12)
    .map((x) => x.u);
}
function topicRow(u) {
  if (u.board === "combined") {
    const B = (u.c?.boards || []).map((x) => `${BNAME[x.b] || x.b} ${x.ref}`).join(", ");
    return `<div class="topic ${subjClass(u.subj)}"><button class="plain trow" data-act="chapter" data-k="${u.k}"><span class="no">✦</span><span style="min-width:0;flex:1;overflow-wrap:anywhere"><b>${esc(u.title)}</b><br><span class="xs muted">${SUBJ[u.subj]} · Class ${u.level} · Covers ${esc(B || u.c?.topic || "")}</span></span>${pillS(statusOf(u.k))}</button></div>`;
  }
  const T = tagsOf(u)[0];
  return `<div class="topic ${subjClass(u.subj)}"><button class="plain trow" data-act="chapter" data-k="${u.k}"><span class="no">${/^\d+$/.test(u.n) ? u.n : esc((u.title || "?")[0])}</span><span style="min-width:0;flex:1"><b>${esc(u.title)}</b><br><span class="xs muted">${SUBJ[u.subj]} · ${u.board === "gen" ? "DeepKids topic" + (u.gen.reviewed ? "" : " · not yet reviewed") : esc(T?.txt || u.book)}</span></span>${pillS(statusOf(u.k))}</button></div>`;
}
// the family chose to do this unit on this day: it goes in front of that day's other lessons, which move later the same day
function chooseDay(s, k, date) {
  planLesson(s, k);
  S.now = { ...(S.now || {}), [date]: [...new Set([...(S.now?.[date] || []), k])] };
  commit();
}
// a search result with what a parent can do with it: do it now, tomorrow, or in the queue
function findRow(u) {
  const a = (act) => `data-act="${act}" data-k="${esc(u.k)}" data-s="${u.subj}"`;
  return `<div class="findrow">${topicRow(u)}<div class="row"><button class="btn xs accent" ${a("fnow")}>Do it now</button><button class="btn xs soft" ${a("fmorrow")}>Tomorrow</button><button class="btn xs soft" ${a("fqueue")}>Add to queue</button></div></div>`;
}
// asking DeepKids to write a lesson that does not exist yet: it is saved, the founder is emailed, and the family is told when it is ready
async function requestLesson(topic, lesson, subj, level) {
  const R = await window.claude?.use?.("request");
  if (!R) {
    toast("Sign in with Google to ask DeepKids for the full lesson");
    return false;
  }
  try {
    await R.send({ topic, subj, level, lesson });
    S.askedLesson = { ...(S.askedLesson || {}), [topic.toLowerCase()]: today };
    commit();
    toast("Thank you. DeepKids will write, review and send the full lesson within 24 hours", 4500);
    return true;
  } catch (e) {
    toast(e?.code === "rate_limited" ? e.message : "Couldn't send that just now. Please try again in a moment");
    return false;
  }
}
// every search that finds nothing is recorded for DeepKids, even when the family does nothing more: what to write next
async function noteGap(q) {
  q = q.trim();
  const key = q.toLowerCase();
  if (!q || (ui.gaps || {})[key] || topicHits(q).length || liveHits(q).length) return;
  ui.gaps = { ...(ui.gaps || {}), [key]: 1 };
  try {
    await (await window.claude?.use?.("request"))?.saw({ topic: q });
  } catch (e) {}
}
// a topic searched for on Today: shown, and recorded if nothing matched
function findTopic(q) {
  ui.fq = q;
  render();
  noteGap(q);
}
// lessons the family asked for that are now ready (shown on Today until they are opened or put away)
async function loadReady() {
  try {
    const R = await window.claude?.use?.("request");
    ui.ready = R ? (await R.mine()).filter((r) => r.status === "ready" && r.unit_id && !(S.reqSeen || {})[r.id]) : [];
    ui.ready.forEach((r) => {
      const k = "unit|" + r.unit_id;
      if (unitBy(k) && !(S.reqPlanned || {})[r.id]) {
        S.reqPlanned = { ...(S.reqPlanned || {}), [r.id]: 1 };
        chooseDay(unitBy(k).subj, k, today); // the full lesson comes onto today's plan
      }
    });
    if (ui.ready.length && tab === "today") render();
  } catch (e) {
    ui.ready = [];
  }
}
function readyCard() {
  return (ui.ready || [])
    .map(
      (r) =>
        `<section class="card r-you tint"><b class="h5">Your lesson on “${esc(r.topic)}” is ready</b><p class="sm">DeepKids wrote it for you.</p><div class="row"><button class="btn sm accent" data-act="fready" data-id="${esc(r.id)}" data-t="${esc(r.topic)}" data-k="unit|${esc(r.unit_id)}">Open it</button><button class="btn sm soft" data-act="fseen" data-id="${esc(r.id)}">Later</button></div></section>`,
    )
    .join("");
}
function topicsTab() {
  const q = ui.libq || "",
    hits = topicHits(q),
    gen = SHARED.topics
      .slice()
      .sort((a, b) => (b.createdAt || 0) - (a.createdAt || 0))
      .slice(0, 8);
  let h = `<section class="sec"><div class="card"><div class="row nowrap"><input class="inp" id="tq" placeholder="Search any topic: volcanoes, fractions, Akbar…" value="${esc(q)}" maxlength="80"><button class="btn sm" data-act="tfind">Search</button></div>
    <p class="xs muted">${q ? `${hits.length} found in the syllabuses and DeepKids topics.` : "Search, or browse every chapter of every board below."}</p></div>`;
  if (q) {
    h +=
      liveHits(q).map(liveRow).join("") +
      hits.map(findRow).join("") +
      (hits.length || liveHits(q).length ? "" : liveCard(q)) +
      `</section>`;
    return h;
  }
  const track = ui.btrack || (onDkTrack() ? "dk" : "board"),
    trackSeg = `<div class="pick t"><span class="pickl">Track</span><div class="seg">${[
      ["dk", "DeepKids track"],
      ["board", "Board track"],
    ]
      .map(([k, n]) => `<button aria-pressed="${track === k}" data-act="btrack" data-v="${k}">${n}</button>`)
      .join("")}</div></div>`,
    // one bar says what is being shown; the filter icon opens every choice in one panel
    browse = (c) =>
      `<div class="libwide"><div class="sech"><h3 class="fs5">Browse the syllabus</h3></div><button class="libfilt" data-act="lfilt" aria-expanded="${!!ui.libfilt}">${icon("filter")}<span class="libfiltt"><b>${track === "dk" ? "DeepKids" : "Board"} track</b><span class="sm muted">${c.sum.map(esc).join(" · ")}</span></span><span class="sm muted">${c.count}</span></button><div class="libpanel${ui.libfilt ? " open" : ""}">${trackSeg}${c.ctl}<button class="btn sm self-end libdone" data-act="lfilt">Done</button></div>${c.body}</div>`;
  if (track === "dk") {
    h += browse(dkTrackBrowse());
    if (gen.length)
      h += `<div class="sech"><h3 class="fs5">Explored by families</h3></div>${gen.map((g) => topicRow(genUnit(g))).join("")}`;
    return h + `</section>`;
  }
  const BT = ["ncert", "cambridge", "nios", "waldorf"],
    B = BT.includes(ui.bb) ? ui.bb : BT.find((b) => boardsOn().includes(b)) || "ncert",
    subjs = [
      ...new Set(
        allUnits()
          .filter((u) => u.board === B)
          .map((u) => u.subj),
      ),
    ],
    sj = subjs.includes(ui.bs) ? ui.bs : subjs.includes("sci") ? "sci" : subjs[0],
    levels = [
      ...new Set(
        allUnits()
          .filter((u) => u.board === B && u.subj === sj)
          .map((u) => u.level),
      ),
    ].sort(),
    lv = levels.includes(ui.bl) ? ui.bl : levels.includes(S.levels?.[sj]) ? S.levels[sj] : levels[0];
  const units = allUnits().filter((u) => u.board === B && u.subj === sj && u.level === lv),
    lvName = (l) =>
      B === "ncert" || B === "waldorf"
        ? "Class " + l
        : B === "cambridge"
          ? "Stage " + l
          : B === "nios"
            ? "Level " + (l <= 3 ? "A" : "B")
            : "Level " + l;
  const ctl = `${pickRow("b", "Board", BT.map((b) => `<button class="chip" aria-pressed="${B === b}" data-act="bb" data-b="${b}">${BNAME[b]}</button>`).join(""))}
   ${subjs.length > 1 ? pickRow("s", "Subject", subjs.map((s) => `<button class="chip" aria-pressed="${sj === s}" data-act="bs" data-s="${s}">${SUBJ[s]}</button>`).join("")) : ""}
   ${levels.length > 1 ? pickRow("c", B === "cambridge" ? "Stage" : B === "nios" ? "Level" : "Class", levels.map((l) => `<button class="chip" aria-pressed="${lv === l}" data-act="bl" data-l="${l}">${lvName(l)}</button>`).join("")) : ""}`,
    sum = [BNAME[B], SUBJ[sj], lvName(lv)].filter(Boolean),
    body = `<p class="xs muted">${units.length} ${B === "cambridge" ? "units" : B === "nios" ? "lessons" : B === "waldorf" ? "blocks" : "chapters"}${units.filter((u) => u.c?.p).length ? ` · ${units.filter((u) => u.c?.p).length} with full day plans` : ""}${units[0] ? " · " + esc(units[0].book) : ""}</p>
<div class="libgrid">${units.map((u) => topicRow(u).replace("</b><br>", `</b>${u.c?.p ? ` <span class="pill completed" style="font-size:var(--fs-1)">${u.c.p.days.length} parts</span>` : ""}<br>`)).join("")}</div>${units.length ? "" : `<p class="note">${(DATA.notes[B] || {})[sj + "|" + lv] || (B === "ncert" ? DATA.notes.ncert[sj + "|" + lv] : "") || "Nothing here yet."}</p>`}`;
  return h + browse({ ctl, sum, count: "", body }) + `</section>`;
}
const slug = (s) =>
  s
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "")
    .slice(0, 60) || "topic";
function prereqOf(u) {
  if (u.board === "gen") return [];
  if (u.subj === "math") {
    const us = DATA.items.filter((x) => x.board === u.board && x.book === u.book && x.subj === "math"),
      i = us.findIndex((x) => x.k === u.k);
    return us.slice(0, i).map((x) => x.k);
  }
  return [];
}
function swapView() {
  const s = ui.sheet.s,
    cur = nextUp(s);
  setSheetTitle("Swap " + SUBJ[s] + " topic");
  const us = plannedUnits(s).filter((u) => u.level === S.levels[s] && rank[statusOf(u.k)] < 2);
  const rows = us.map((u) => {
    const need = prereqOf(u).filter((k) => rank[statusOf(k)] < 2);
    return { u, need };
  });
  return `<p class="sm muted">${s === "math" ? "Maths builds on itself, so a chapter opens once the chapters before it are done." : "These chapters don't depend on each other, so any order works."}</p>
   <section class="card" style="gap:0">${rows
     .map(({ u, need }, i) => {
       const isCur = cur && cur.u.k === u.k,
         ok = !need.length;
       return `<div class="taskrow ${subjClass(u.subj)}"><span class="unit" style="all:unset"><span class="no">${/^\d+$/.test(u.n) ? u.n : i + 1}</span></span><div><b class="h4">${esc(u.title)}</b><p class="xs muted">${statusOf(u.k) === "learning" ? `In progress · ${pw(u)} ${done(u.k)} of ${sessionsFor(u)}` : `${sessionsFor(u)} lesson days`}${
         ok
           ? ""
           : ` · first: ${need
               .map((k) => esc(unitBy(k)?.title || k))
               .slice(0, 2)
               .join(", ")}`
       }</p><div class="meta">${isCur ? `<span class="pill learning">Up next</span>` : ok ? `<button class="btn xs" data-act="pin" data-s="${s}" data-k="${u.k}">Do this next</button>` : `<span class="pill">Locked</span>`}</div></div></div>`;
     })
     .join("")}</section>`;
}
const AZ = (q) => "https://www.amazon.in/s?k=" + encodeURIComponent(q);
const LIB = {
  suggest: [
    [
      "book",
      "Ammachi's Amazing Machines",
      "Rajiv Eipe · Pratham Books",
      "A grandmother who builds machines. Simple machines, told warmly.",
      AZ("Ammachi's Amazing Machines Rajiv Eipe"),
    ],
    [
      "book",
      "Gajapati Kulapati",
      "Ashok Rajagopalan · Tulika",
      "A sneezing elephant and a village that helps. Great read-aloud for 6–8.",
      AZ("Gajapati Kulapati Tulika"),
    ],
    [
      "book",
      "Grandma's Bag of Stories",
      "Sudha Murty · Puffin",
      "Indian folk stories for bedtime, with questions to talk over.",
      AZ("Grandma's Bag of Stories Sudha Murty"),
    ],
    [
      "book",
      "The Way Things Work Now",
      "David Macaulay",
      "How machines work, from levers to the internet. A book to grow into.",
      AZ("The Way Things Work Now David Macaulay"),
    ],
    [
      "book",
      "Why? Over 1,111 Answers to Everything",
      "National Geographic Kids",
      "Short answers that start long conversations.",
      AZ("National Geographic Kids Why Over 1111 Answers"),
    ],
    [
      "game",
      "Pallanguzhi",
      "Traditional South Indian board game",
      "Counting, planning ahead and fair play, on a wooden board.",
      AZ("Pallanguzhi board game"),
    ],
    [
      "game",
      "Chaupar / Pachisi",
      "Traditional Indian race game",
      "Probability and strategy with cowrie shells.",
      AZ("Chaupar Pachisi game"),
    ],
    ["game", "SET", "Card game", "Spotting patterns across colour, shape, number and shading.", AZ("SET card game")],
    [
      "game",
      "Prime Climb",
      "Maths board game",
      "Multiplication and primes, coloured so children see factors.",
      AZ("Prime Climb board game"),
    ],
    ["game", "Rush Hour", "Logic puzzle", "Sliding cars to plan many moves ahead.", AZ("Rush Hour ThinkFun")],
    [
      "electronics",
      "Snap Circuits Jr. SC-100",
      "Electronics kit",
      "Real circuits that snap together. No soldering.",
      AZ("Snap Circuits Jr SC-100"),
    ],
    [
      "equipment",
      "Foldscope",
      "Paper microscope",
      "A folding microscope made in India that magnifies about 140 times.",
      "https://foldscope.com/",
    ],
    [
      "equipment",
      "Magnifying glass",
      "For nature walks",
      "Used in many EVS experiments.",
      AZ("magnifying glass for kids"),
    ],
    [
      "equipment",
      "Digital kitchen scale (1 g)",
      "For measuring",
      "Seeds, sprouts and waste weighing.",
      AZ("digital kitchen scale 1g"),
    ],
    ["equipment", "Bar magnet set", "For science", "The magnet hunt and more.", AZ("bar magnet set for kids")],
    ["equipment", "Binoculars", "For birds and stars", "Bird-feeder logs and moon diaries.", AZ("binoculars for kids")],
    [
      "tool",
      "Child-safe tool kit",
      "Real tools, small size",
      "Hammer, screwdriver and saw for making things.",
      AZ("kids real tool kit"),
    ],
  ],
  read: {
    parents: [
      [
        "Arvind Gupta Toys",
        "Free books and hundreds of toys made from trash, in many Indian languages.",
        "https://www.arvindguptatoys.com/",
      ],
      ["NCERT textbooks", "Every NCERT book as a free PDF.", "https://ncert.nic.in/textbook.php"],
      ["Eklavya", "Books, teaching ideas and the children's magazine Chakmak.", "https://www.eklavya.in/"],
      [
        "Teacher Plus",
        "A magazine for teachers, full of classroom ideas you can use at home.",
        "https://www.teacherplus.org/",
      ],
      [
        "How Children Learn",
        "John Holt. A classic on how children learn when they are trusted.",
        AZ("How Children Learn John Holt"),
      ],
      ["Free to Learn", "Peter Gray. Why play and self-directed learning matter.", AZ("Free to Learn Peter Gray")],
    ],
    kids: [
      [
        "StoryWeaver",
        "Thousands of free picture books in Indian languages, by Pratham Books.",
        "https://storyweaver.org.in/",
      ],
      ["NASA Space Place", "Space and Earth science games, crafts and explainers.", "https://spaceplace.nasa.gov/"],
      [
        "National Geographic Kids",
        "Animals, places and science for curious readers.",
        "https://kids.nationalgeographic.com/",
      ],
      ["Pratham Books", "Affordable books for every reading level.", "https://prathambooks.org/"],
    ],
  },
  watch: {
    parents: [
      [
        "Turning trash into toys for learning",
        "Arvind Gupta · TED",
        "https://www.ted.com/talks/arvind_gupta_turning_trash_into_toys_for_learning",
      ],
      [
        "Kids can teach themselves",
        "Sugata Mitra · TED",
        "https://www.ted.com/talks/sugata_mitra_kids_can_teach_themselves",
      ],
      [
        "Do schools kill creativity?",
        "Ken Robinson · TED",
        "https://www.ted.com/talks/sir_ken_robinson_do_schools_kill_creativity",
      ],
      [
        "A 50-cent microscope that folds like origami",
        "Manu Prakash · TED",
        "https://www.ted.com/talks/manu_prakash_a_50_cent_microscope_that_folds_like_origami",
      ],
    ],
    kids: [
      ["SciShow Kids", "Short, friendly science videos.", "https://www.youtube.com/@scishowkids"],
      ["Crash Course Kids", "Science and engineering for primary school.", "https://www.youtube.com/@crashcoursekids"],
      ["Peekaboo Kidz (Dr. Binocs)", "Indian-made science cartoons.", "https://www.youtube.com/@PeekabooKidz"],
    ],
    family: [
      ["Our Planet", "David Attenborough · Netflix", "https://www.justwatch.com/in/search?q=Our%20Planet"],
      ["Planet Earth II", "BBC", "https://www.justwatch.com/in/search?q=Planet%20Earth%20II"],
      [
        "Malgudi Days",
        "R. K. Narayan's stories · Doordarshan classic",
        "https://www.justwatch.com/in/search?q=Malgudi%20Days",
      ],
      [
        "The Magic School Bus Rides Again",
        "Netflix",
        "https://www.justwatch.com/in/search?q=Magic%20School%20Bus%20Rides%20Again",
      ],
    ],
  },
};
const SHELFDO = { book: "Read", game: "Play" };
const CATS = {
  book: "Books",
  game: "Games",
  electronics: "Electronics",
  equipment: "Equipment",
  tool: "Tools",
  other: "Other",
};
// The "New units" page: every unit added lately, by class, for checking in the app. It is not in the menu: open app.deepkids.in/#new-units
function newUnitsFromLink() {
  if (location.hash === "#new-units" && ACC && S.setup) {
    tab = "newunits";
    render();
  }
}
function viewNewUnits() {
  const U = Object.values(DATA.units || {}).filter((x) => x.new),
    byClass = [1, 2, 3, 4, 5].map((c) => [
      c,
      U.filter((x) => +x.id.match(/\.L(\d)$/)?.[1] === c).sort((a, b) => a.title.localeCompare(b.title)),
    ]);
  return `<section class="sec pagetop"><h1>New units to check</h1><p class="sm muted">${U.length} units added lately. Tap one to open it and read every part. Nothing here changes the Library.</p><p class="xs"><button class="link" data-tab="library">Back to the Library</button></p></section>${byClass
    .filter(([, L]) => L.length)
    .map(
      ([c, L]) =>
        `<section class="fxnew"><h3 class="fxsh">Class ${c} · ${L.length} unit${L.length === 1 ? "" : "s"}</h3>${fxUnitBtns(L)}</section>`,
    )
    .join("")}`;
}
function viewLibrary() {
  const t = ui.lt || "topics",
    inv = S.inv || [];
  let h = `<section class="sec pagetop"><h1>Library</h1><div class="seg segmain">${LIBT.map(([k, n, d]) => `<button aria-pressed="${t === k}" data-act="lt" data-t="${k}" title="${esc(d)}">${n}</button>`).join("")}</div></section>`;
  if (t === "topics") h += topicsTab();
  if (t === "research") h += researchTab();
  else if (t === "games") h += gamesTab();
  if (t === "science") h += scienceTab();
  if (t === "mine") h += myBooksTab();
  if (t === "have") {
    const seen = new Set(inv.map((i) => i.name.toLowerCase())),
      kw = new Set(),
      doneTasks = preppedTasks();
    PREP_KW.forEach((k) => {
      if (doneTasks.some((x) => x.toLowerCase().includes(k.toLowerCase())) && !seen.has(k.toLowerCase())) kw.add(k);
    });
    const sel = inv.find((i) => i.id === ui.invSel),
      use = shelfUse(),
      cat = CATS[ui.invCat] ? ui.invCat : "book";
    h += `<section class="sec"><div class="card"><h3 class="fs5">What you have at home</h3><p class="sm muted">Books, games and things you own. We match them to the lessons in your plan, so you can see which lesson uses what.</p>
     <input class="inp" id="invName" maxlength="60" placeholder="Name, for example Ludo or The Blue Umbrella"><div class="row chips">${Object.entries(
       CATS,
     )
       .map(
         ([k, n]) => `<button class="chip" aria-pressed="${cat === k}" data-act="invcat" data-c="${k}">${n}</button>`,
       )
       .join("")}</div><button class="btn self-start" data-act="invnew">Add</button></div>
     ${sel ? `<div class="card">${invItem(sel, use)}</div>` : ""}
     ${inv.length ? `<div class="shelfgrid">${inv.map((i) => shelfThing(i, use)).join("")}</div>` : `<p class="note">Nothing added yet. Add the first thing above.</p>`}
     ${kw.size ? `<div class="card r-you tint"><span class="eyebrow">From your lesson prep</span><p class="sm">You gathered these for lessons. Add them to your home shelf?</p><div class="row">${[...kw].map((k) => `<button class="chip" data-act="invadd" data-n="${esc(k)}" data-c="equipment">${icon("plus")}${esc(k)}</button>`).join("")}</div></div>` : ""}
     <details class="card"><summary class="link pointer">Add a whole list at once</summary>${invCard()}</details></section>`;
  }
  if (t === "suggest") {
    const have = new Set(inv.map((i) => i.name.toLowerCase()));
    h += `<section class="sec"><p class="sm muted">Picked for ${esc(S.child || "your child")}'s age and syllabus. Links go to the shop or maker; check the price there.</p>${Object.keys(
      CATS,
    )
      .map((c) => {
        const L = LIB.suggest.filter((x) => x[0] === c);
        return L.length
          ? `<div class="sech"><h3 class="fs5">${CATS[c]}</h3></div><div class="grid2">${L.map(([cat, n, by, why, url]) => `<div class="libcard"><span class="eyebrow">${esc(by)}</span><b>${esc(n)}</b><p class="sm">${esc(why)}</p><div class="row"><a class="btn xs line" href="${esc(url)}" target="_blank" rel="noopener">See it ↗</a>${have.has(n.toLowerCase()) ? `<span class="pill completed">We have it</span>` : `<button class="btn xs soft" data-act="invadd" data-n="${esc(n)}" data-c="${cat}">We have it</button>`}</div></div>`).join("")}</div>`
          : "";
      })
      .join("")}</section>`;
  }
  if (t === "read")
    h += `<section class="sec">${[
      ["parents", "For you"],
      ["kids", "For " + esc(S.child || "kids")],
    ]
      .map(
        ([k, n]) =>
          `<div class="sech"><h3 class="fs5">${n}</h3></div><div class="card" style="gap:0">${LIB.read[k].map(([ti, d, u]) => `<a class="res" href="${esc(u)}" target="_blank" rel="noopener"><b class="h4">${esc(ti)} ↗</b><span class="sm muted">${esc(d)}</span></a>`).join("")}</div>`,
      )
      .join("")}</section>`;
  if (t === "watch")
    h += `<section class="sec">${[
      ["parents", "For you"],
      ["kids", "For " + esc(S.child || "kids")],
      ["family", "Family watch"],
    ]
      .map(
        ([k, n]) =>
          `<div class="sech"><h3 class="fs5">${n}</h3></div><div class="grid2">${LIB.watch[k].map(([ti, d, u]) => `<a class="libcard" href="${esc(u)}" target="_blank" rel="noopener">${icon("play")}<b>${esc(ti)}</b><span class="sm">${esc(d)}</span></a>`).join("")}</div>`,
      )
      .join("")}</section>`;
  return h;
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  fseen(b) {
    S.reqSeen = { ...(S.reqSeen || {}), [b.dataset.id]: 1 };
    ui.ready = (ui.ready || []).filter((r) => r.id !== b.dataset.id);
    sfx("tap");
    commit();
  },
  fready(b, e, a, k) {
    replaceLive(b.dataset.t, k); // the full lesson takes the quick one's place in history, the refresher and started-not-finished
    ACT.fseen(b);
    ACT.chapter(b, e, a, k);
  },
  fnow(b, e, a, k) {
    chooseDay(b.dataset.s, k, today);
    if (k.startsWith("unit|")) {
      if (sheet.open) sheet.close();
      fxOpen(k.slice(5), true); // a DeepKids unit starts straight away, in its own screen, so its progress is tracked like any other
    } else ACT.chapter(b, e, a, k);
  },
  fmorrow(b, e, a, k) {
    chooseDay(b.dataset.s, k, addDays(today, 1));
    sfx("ok");
    toast("Added to tomorrow's plan");
  },
  fqueue(b, e, a, k) {
    qPut("les", b.dataset.s, "les:" + k, "last");
    sfx("ok");
    toast("Added to the end of the queue");
  },
  pin(b, e, a, k) {
    const s = b.dataset.s;
    S.next = { ...(S.next || {}), [s]: [k, ...((S.next || {})[s] || []).filter((x) => x !== k)] };
    toast("That's up next");
    sheet.close();
    celebrate();
    commit();
  },
  ppick(b, e, a, k) {
    S.planPick = { ...(S.planPick || {}), [k]: { full: b.dataset.o } };
    sfx("ok");
    toast("Plan chosen");
    commit();
  },
  tfind(b, e, a, k) {
    ui.libq = document.getElementById("tq")?.value || "";
    sfx("tap");
    render();
    noteGap(ui.libq);
  },
  tsearch(b, e, a, k) {
    ui.libq = b.dataset.q;
    ui.lt = "topics";
    tab = "library";
    if (sheet.open) sheet.close();
    render();
    scrollTo(0, 0);
  },
  rt(b, e, a, k) {
    ui.rt = b.dataset.t;
    ui.rmore = 40;
    sfx("tap");
    render();
  },
  rsj(b, e, a, k) {
    ui.rsj = b.dataset.v;
    ui.rc = "";
    ui.rt = "all";
    ui.rmore = 40;
    sfx("tap");
    render();
  },
  rfit(b, e, a, k) {
    ui.rfit = ui.rfit === false;
    sfx("tap");
    render();
  },
  rmore(b, e, a, k) {
    ui.rmore = (ui.rmore || 40) + 40;
    render();
  },
  rtc(b, e, a, k) {
    ui.rtc = b.dataset.t;
    sfx("tap");
    renderSheet();
  },
  btrack(b, e, a, k) {
    navPush();
    ui.btrack = b.dataset.v;
    ui.bs = null;
    ui.bl = null;
    sfx("tap");
    render();
  },
  bb(b, e, a, k) {
    navPush();
    ui.bb = b.dataset.b;
    ui.bs = null;
    ui.bl = null;
    sfx("tap");
    render();
  },
  lfilt() {
    ui.libfilt = !ui.libfilt;
    sfx("tap");
    render();
  },
  dkv(b) {
    ui.dkview = b.dataset.v;
    sfx("tap");
    render();
  },
  bs(b, e, a, k) {
    ui.bs = b.dataset.s;
    ui.bl = null;
    sfx("tap");
    render();
  },
  bl(b, e, a, k) {
    ui.bl = +b.dataset.l;
    sfx("tap");
    render();
  },
  isort(b, e, a, k) {
    sfx("tap");
    runInvSort();
  },
  ikeep(b, e, a, k) {
    const it = ui.idump.items[+b.dataset.i];
    it.keep = !it.keep;
    sfx("tap");
    render();
  },
  iclear(b, e, a, k) {
    ui.idump = {};
    clearIn("invText");
    render();
  },
  iadd(b, e, a, k) {
    const L = (ui.idump?.items || []).filter((x) => x.keep);
    const added = L.map(({ keep, ...x }) => ({ id: newId(), ...x, from: "sorted" }));
    S.inv = [...(S.inv || []), ...added];
    added.forEach((x) => invFindPicture(x.id));
    ui.idump = {};
    clearIn("invText");
    sfx("win");
    toast(`Added ${L.length} to what you have`);
    commit();
  },
  lt(b, e, a, k) {
    navPush();
    ui.lt = b.dataset.t;
    sfx("tap");
    render();
  },
  invadd(b, e, a, k) {
    const id = newId();
    S.inv = [...(S.inv || []), { id, name: b.dataset.n, cat: b.dataset.c || "other", from: "tap" }];
    sfx("ok");
    toast("Added to what we have");
    commit();
    invFindPicture(id);
  },
  invnew(b, e, a, k) {
    const n = document.getElementById("invName").value.trim();
    if (!n) return;
    const id = newId();
    S.inv = [...(S.inv || []), { id, name: n, cat: CATS[ui.invCat] ? ui.invCat : "book" }];
    sfx("ok");
    toast("Added to the shelf");
    commit();
    clearIn("invName");
    invFindPicture(id);
  },
  invcat(b, e, a, k) {
    ui.invCat = b.dataset.c;
    sfx("tap");
    render();
  },
  invsel(b, e, a, k) {
    ui.invSel = ui.invSel === b.dataset.i ? null : b.dataset.i;
    sfx("tap");
    render();
  },
  invdel(b, e, a, k) {
    S.inv = (S.inv || []).filter((i) => i.id !== b.dataset.i);
    sfx("flip");
    toast("Taken off the shelf");
    commit();
  },
});

/* Lessons written on request: when nothing in DeepKids matches a topic, Claude writes a short lesson (an introduction, key ideas,
   big think questions and things to try), checked against our rules before the family sees it. The family does it from the sheet,
   and at the end can ask DeepKids for the full lesson, which we write, review and send within a day. Kept in S.live. */
// words and habits that break our rules; the lesson is sent back to be rewritten once if any show up
const LIVE_BAN =
  /\b(units?|topics?|mankind|primitive|pests?|too advanced|when you are older|five senses|just a theory|simple organisms?|lower animals?)\b/i;
const LIVE_UNSAFE =
  /\b(knife|knives|blade|stove|flame|matches|lighter|candle|boiling|mains|socket|bleach|medicine|tablet|pills?)\b/i;
// "it" soon after a living being, a cell or a molecule that does life's work (a rough pattern, not a grammar parser)
const LIVE_IT =
  /\b(plants?|animals?|bacteri(?:a|um)|cells?|RNA|DNA|viruses|virus|fung(?:us|i)|trees?|birds?|seeds?|ribosomes?|people|person|child|children|women|woman|men|man)\b[^.?!]{0,45}\b(it|its|itself)\b/i;
const liveWords = (x) =>
  typeof x === "string"
    ? [x]
    : Array.isArray(x)
      ? x.flatMap(liveWords)
      : x && typeof x === "object"
        ? Object.values(x).flatMap(liveWords)
        : [];
// sentences with "it" soon after a living being, a cell or a molecule: only suspects, the second look decides which are real
const liveItSuspects = (l) => liveWords(l).flatMap((t) => t.split(/(?<=[.?!])\s+/).filter((x) => LIVE_IT.test(x)));
// what is wrong with a lesson the model wrote, in plain sentences it can fix (empty when it is fine)
function liveCheck(l) {
  const bad = [],
    has = (x) => typeof x === "string" && x.trim().length > 2;
  if (!l || typeof l !== "object") return ["It was not the JSON asked for."];
  if (!has(l.title)) bad.push("A title is missing.");
  if (!Array.isArray(l.intro) || l.intro.filter(has).length < 2)
    bad.push("The introduction needs 2 or 3 short paragraphs.");
  if (!Array.isArray(l.ideas) || l.ideas.filter((x) => has(x?.idea) && has(x?.argued)).length < 2)
    bad.push("It needs 2 or 3 key ideas, each with what is still argued about or not yet known.");
  if (!Array.isArray(l.bigq) || l.bigq.filter(has).length !== 4) bad.push("It needs exactly 4 big think questions.");
  const T = Array.isArray(l.tryit) ? l.tryit : [];
  if (
    T.length < 1 ||
    T.length > 2 ||
    T.some((t) => !has(t?.name) || !(t?.materials || []).length || (t?.steps || []).length < 2 || !has(t?.expect))
  )
    bad.push("It needs 1 or 2 things to try, each with a name, materials, at least 2 steps and what they should see.");
  if (!has(l.indian?.who) || !has(l.indian?.what)) bad.push("It needs an Indian example with a name.");
  if (!has(l.underdog?.who) || !has(l.underdog?.what)) bad.push("It needs an overlooked scientist or thinker, named.");
  if (
    !Array.isArray(l.quiz) ||
    l.quiz.length !== 3 ||
    l.quiz.some((x) => !has(x?.q) || (x?.opts || []).length !== 3 || !Number.isInteger(x?.ans) || !x.opts[x.ans])
  )
    bad.push("It needs exactly 3 quiz questions, each with 3 options and the number of the right one.");
  const text = liveWords(l);
  text.forEach((t) => {
    const b = t.match(LIVE_BAN);
    if (b) bad.push(`Never write "${b[0]}".`);
  });
  liveWords(l.tryit).forEach((t) => {
    const u = t.match(LIVE_UNSAFE);
    if (u) bad.push(`The activity uses "${u[0]}", which is not safe for a child at home.`);
  });
  return [...new Set(bad)].slice(0, 8);
}
const livePrompt = (
  topic,
  fix = [],
) => `You write one short lesson for DeepKids, a homeschool app for Indian families with children aged 6–10. A parent searched for: "${topic.slice(0, 80)}". The child is about ${S.age || 8}.
${IAM_VOICE}
Write it at the right level (1 to 5 = Classes 1 to 5) and at full depth: short words, never fewer ideas, never talk down. About 60% of examples from South India, the rest from all of India. Name a real Indian example and a real overlooked scientist or thinker (a woman or an underdog where it fits), only people you are sure exist, spelled the way they are usually spelled (if a name has two common spellings, give both, for example "Sundara Row, also written Rao"), and only dates you are sure of. Give what is still argued about or not yet known. Never write the words "unit" or "topic". Activities use only things in an ordinary city home, with no flame, stove, knife, mains electricity or medicine, and the result must really happen.
Reply with only JSON:
{"title":"","subj":"math|eng|hin|sci","level":1,"intro":["2-3 short paragraphs"],"ideas":[{"idea":"","argued":"what is still argued about or not yet known"}],"bigq":["exactly 4 questions with no single answer"],"tryit":[{"name":"","materials":[""],"steps":[""],"expect":"what they should see"}],"indian":{"who":"","what":""},"underdog":{"who":"","what":""},"quiz":[{"q":"a question that tests the idea, not memory","opts":["","",""],"ans":0,"why":"one sentence"}]}
The quiz has exactly 3 questions, each with 3 options and the index of the right one.
${fix.length ? `Your last try had these problems. Fix every one and keep the rest:\n- ${fix.join("\n- ")}` : ""}`;
const liveReviewPrompt = (l, suspects) =>
  `Check this children's lesson. List only real problems, each with the exact words: age-gating (too advanced, when you are older), a false simplification, one view given as the whole truth, human-centred wording, anything patriarchal, or bias of caste, class, religion, language, city or skin colour; also any named person, date or place that you are not certain is real and correctly spelled (give the usual spelling). A simple check also flagged these sentences for the word "it": ${JSON.stringify(suspects)}. Add a sentence to the problems only if "it" there really stands for a living being, a cell, a ribosome, RNA, DNA or a virus; leave it out if "it" means a thing, a place or an idea. Reply with only JSON {"problems":[""]}, an empty list if there are none.\n${JSON.stringify(l)}`;
// writes the lesson: write, check, one rewrite if anything is wrong, one more look, and only then is it shown
async function liveGenerate(topic) {
  if (!SAMPLE || ui.live) return;
  ui.live = { q: topic };
  render();
  const ask = (p, tier) => SAMPLE.json(p, { modelTier: tier, cache: false }),
    problems = async (l) =>
      liveCheck(l).length ? liveCheck(l) : (await ask(liveReviewPrompt(l, liveItSuspects(l)), "quick"))?.problems || [];
  try {
    let l = await ask(livePrompt(topic), "default"),
      bad = await problems(l);
    if (bad.length) {
      l = await ask(livePrompt(topic, bad), "default");
      bad = await problems(l);
    }
    if (bad.length) throw { code: "failed_check" };
    const id = slug(topic) + "-" + newId();
    S.live = {
      ...(S.live || {}),
      [id]: {
        id,
        q: topic,
        title: l.title,
        subj: SUBJ[l.subj] ? l.subj : "sci",
        level: Math.min(5, Math.max(1, +l.level || 1)),
        lesson: l,
        made: today,
      },
    };
    S.qgen = {
      ...(S.qgen || {}),
      ["live|" + id]: l.quiz.map((x) => ({ q: x.q, opts: x.opts, ans: x.ans, a: x.opts[x.ans], why: x.why })),
    }; // the refresher asks these
    commit();
    window.claude
      ?.use?.("request")
      .then((R) => R?.mini({ topic, subj: S.live[id].subj, level: S.live[id].level, lesson: l }).catch(() => {}));
  } catch (e) {
    ui.live = {
      q: topic,
      err:
        e?.code === "failed_check"
          ? "I couldn't write one that meets our standards just now. Please try again in a moment."
          : aiError(e),
    };
    render();
    return;
  }
  ui.live = null;
  render();
}
// a lesson written on request is a lesson like any other: planned, logged in history, started or finished, asked again by the refresher
const liveItem = (L) => ({
  k: "live|" + L.id,
  board: "gen",
  subj: L.subj,
  level: L.level,
  book: "Written for you",
  n: "★",
  title: L.title,
  dk: [],
  live: L.id,
  gen: {
    id: L.id,
    name: L.title,
    subj: L.subj,
    level: L.level,
    hours: 0.3,
    tags: [],
    summary: L.lesson.intro.join(" "),
    ideas: [],
    plans: { full: [], busy: [] },
    related: {},
  },
});
const liveItems = () =>
  Object.values(S.live || {})
    .filter((L) => !L.full)
    .map(liveItem);
// lessons already written on request that fit what was searched
function liveHits(q) {
  const w = q
    .toLowerCase()
    .split(/\s+/)
    .filter((x) => x.length > 2);
  return Object.values(S.live || {}).filter(
    (L) => !L.full && w.some((x) => (L.q + " " + L.title).toLowerCase().includes(x)),
  );
}
function liveRow(L) {
  return `<div class="findrow"><div class="topic ${subjClass(L.subj)}"><div class="trow"><span class="no">✎</span><span style="min-width:0;flex:1;overflow-wrap:anywhere"><b>${esc(L.title)}</b><br><span class="xs muted">${SUBJ[L.subj]} · Class ${L.level} · written for you${L.done ? " · done" : ""}</span></span></div></div><div class="row"><button class="btn xs accent" data-act="flive" data-id="${esc(L.id)}">${L.done ? "Open again" : "Do it now"}</button></div></div>`;
}
// what the search shows when nothing in DeepKids matches: the offer, the writing animation, or what went wrong
function liveCard(q) {
  if (ui.live?.q === q && !ui.live.err)
    return `<section class="card livewait">${iamFace("mini")}<div><b class="h5">Writing a lesson on “${esc(q)}”…</b><p class="xs muted">It is checked against our rules before you see it.</p><div class="lwlines"><i></i><i></i><i></i></div></div></section>`;
  const asked = (S.askedLesson || {})[q.toLowerCase()];
  return `<p class="sm">Nothing on “${esc(q)}” yet.</p>${ui.live?.err ? `<p class="sm err">${esc(ui.live.err)}</p>` : ""}<div class="row">${
    SAMPLE
      ? `<button class="btn sm accent" data-act="fgen" data-q="${esc(q)}">Write this lesson for me</button>`
      : lockBtn("topic", "btn sm accent", "Write this lesson for me")
  }${
    asked
      ? ""
      : `<button class="btn sm line" data-act="freq" data-q="${esc(q)}">Ask DeepKids to write it · free, in 24 hours</button>`
  }</div>${asked ? `<p class="sm">You asked DeepKids to write this. The full lesson will come here within 24 hours.</p>` : ""}`;
}
function liveView(id) {
  const L = (S.live || {})[id];
  if (!L) return "";
  const l = L.lesson;
  setSheetTitle(L.title);
  return `<section class="card"><span class="eyebrow">Written for you · ${SUBJ[L.subj]} · Class ${L.level}</span><h2 class="fs6">${esc(L.title)}</h2>${l.intro.map((p) => `<p>${esc(p)}</p>`).join("")}<p class="xs muted">Written for you in minutes and not yet reviewed by DeepKids. The full lesson is better: ask for it at the end.</p></section>
   <section class="sec"><div class="sech"><h3>Key ideas</h3></div><div class="col">${l.ideas.map((x) => `<section class="card"><b>${esc(x.idea)}</b><p class="sm muted">Still argued or not yet known: ${esc(x.argued)}</p></section>`).join("")}</div></section>
   <section class="sec"><div class="sech"><h3>Big think</h3><span class="xs muted">No single answer</span></div><section class="card"><ol class="sm">${l.bigq.map((q) => `<li>${esc(q)}</li>`).join("")}</ol></section></section>
   <section class="sec"><div class="sech"><h3>Try it now</h3></div>${l.tryit.map((t) => `<section class="card"><b>${esc(t.name)}</b><p class="xs muted">You need: ${t.materials.map(esc).join(", ")}</p><ol class="sm">${t.steps.map((s) => `<li>${esc(s)}</li>`).join("")}</ol><p class="sm"><b>You should see:</b> ${esc(t.expect)}</p></section>`).join("")}</section>
   <section class="sec"><section class="card"><b>${esc(l.indian.who)}</b><p class="sm">${esc(l.indian.what)}</p></section><section class="card"><b>${esc(l.underdog.who)}</b><p class="sm">${esc(l.underdog.what)}</p></section></section>
   <section class="card r-you tint">${
     L.requested
       ? `<b class="h5">Thank you</b><p class="sm">DeepKids will write the full lesson, review it and send it to you here within 24 hours.</p>`
       : `<b class="h5">Want the full lesson?</b><p class="sm">DeepKids writes it in full depth, reviews it, and sends it to you within 24 hours.</p><button class="btn accent" data-act="freqfull" data-id="${esc(L.id)}">Request the full lesson</button>`
   }${L.done ? "" : `<button class="btn sm soft" data-act="flivedone" data-id="${esc(L.id)}">I did it</button>`}</section>`;
}
Object.assign(ACT, {
  async freq(b) {
    if (await requestLesson(b.dataset.q)) render();
  },
  fgen(b) {
    liveGenerate(b.dataset.q);
  },
  flive(b) {
    const L = S.live[b.dataset.id],
      k = "live|" + L.id;
    chooseDay(L.subj, k, today); // it joins today's plan like any lesson, and stays there to open again
    S.progress[k] = S.progress[k] || { status: "learning", sessions: 0, updated: today };
    commit();
    sfx("flip");
    openSheet({ mode: "chapter", k });
  },
  flivedone(b) {
    const L = S.live[b.dataset.id];
    L.done = today;
    logSession(unitBy("live|" + L.id), "plan"); // history, and the refresher asks its questions later
    sfx("ok");
    celebrate();
    commit();
    renderSheet();
  },
  async freqfull(b) {
    const L = S.live[b.dataset.id];
    if (await requestLesson(L.q, L.lesson, L.subj, L.level)) {
      L.requested = today;
      commit();
      renderSheet();
    }
  },
});
// the full lesson replaces the quick one wherever the quick one was tracked: history, the refresher, started-not-finished and the plan
function replaceLive(topic, key) {
  const L = Object.values(S.live || {}).find((x) => x.q.toLowerCase() === String(topic).toLowerCase() && !x.full);
  if (!L) return;
  const old = "live|" + L.id;
  S.log.forEach((e) => {
    if (e.key === old) {
      e.key = key;
      e.title = unitBy(key)?.title || e.title;
    }
  });
  delete S.progress[old];
  delete (S.qgen || {})[old];
  Object.keys(S.now || {}).forEach((d) => (S.now[d] = S.now[d].filter((k) => k !== old)));
  if (S.extra?.[L.subj]) S.extra[L.subj] = S.extra[L.subj].filter((k) => k !== old);
  L.full = key;
}

/* Notes and study material: a family's own notes (a PDF or photos of pages) become lessons, each put with the matching
   lesson of the plan (c.with), in the same lesson-pack
   format as the board chapters, so the chapter page, day steps, worksheets, quick quiz, refresher, progress
   and the plan all work for them. Reading the book uses AI (DeepKids Plus). Kept in S.mine. */
const MB_MAX_PDF = 10 * 1024 * 1024,
  MB_MAX_LESSONS = 6;
// every lesson made from the family's books, as items like DATA.items (board "mine")
function myBookItems() {
  return (S.mine?.books || []).flatMap((b) => b.lessons || []);
}
// parts of the family's notes that go with a lesson of the plan
const myNotesFor = (u) => myBookItems().filter((l) => (l.c.with || []).includes(u.k));
function mbBook(id) {
  return (S.mine?.books || []).find((b) => b.id === id);
}
function mbSaved() {
  _all = null;
  _ubk = null;
  commit();
}
function myBooksTab() {
  const B = S.mine?.books || [],
    f = ui.mbFiles || [],
    subj = ui.mbSubj || S.subjects[0] || "sci";
  const form = `<section class="card r-you tint"><span class="eyebrow">Add your notes or study material</span>
    <p class="sm">Your own notes, a study guide, a workbook chapter: a PDF (up to 10 MB) or photos of the pages. DeepKids reads it, puts each part with the matching lesson in your plan, and makes steps, words to know, a worksheet and questions from it. The questions join Quick quiz and the refresher. Books and games you own go on the Home shelf.</p>
    <label class="btn soft sm" style="cursor:pointer;justify-self:start">${icon("plus")}Choose a PDF or photos<input type="file" id="mbFile" accept="application/pdf,image/*" multiple hidden></label>
    ${
      f.length
        ? `<p class="xs">${f.map((x) => esc(x.name)).join(", ")}</p>
    <div class="field"><label for="mbTitle">What is it called?</label><input class="inp" id="mbTitle" maxlength="80" value="${esc(ui.mbTitle || f[0].name.replace(/\.[a-z]+$/i, ""))}"></div>
    <div class="fgrid"><div class="field"><label for="mbSubj">Subject</label><select class="inp" id="mbSubj">${S.subjects
      .map((s) => `<option value="${s}" ${s === subj ? "selected" : ""}>${SUBJ[s]}</option>`)
      .join("")}</select></div>
    <div class="field"><label for="mbLevel">Class</label><select class="inp" id="mbLevel">${[1, 2, 3, 4, 5]
      .map((l) => `<option value="${l}" ${l === (S.levels?.[subj] || 3) ? "selected" : ""}>Class ${l}</option>`)
      .join("")}</select></div></div>
    <button class="btn" data-act="mbmake" ${ui.mbBusy ? "disabled" : ""}>${ui.mbBusy ? esc(ui.mbBusy) : "Read it and match it to lessons"}</button>`
        : ""
    }</section>`;
  const list = B.length
    ? B.map(
        (
          b,
        ) => `<section class="card ${subjClass(b.subj)}"><div class="sech"><h3 class="fs5">${esc(b.title)}</h3><span class="pill">${SUBJ[b.subj]} · Class ${b.level}</span></div>
      ${b.err ? `<p class="sm note">${esc(b.err)}</p>` : ""}
      ${(b.lessons || [])
        .map(
          (u) =>
            `<div class="row between nowrap"><button class="plain" data-act="chapter" data-k="${esc(u.k)}" style="text-align:left;min-width:0"><b>${esc(u.title)}</b><br>${(u.c.with || []).length ? `<span class="xs">Goes with: ${u.c.with.map((k) => esc(chT(unitByK(k)) || k)).join(", ")}</span><br>` : ""}<span class="xs muted">${u.c.p.days.length} day${u.c.p.days.length === 1 ? "" : "s"} · ${u.c.p.check.length} questions</span></button>${
              (S.extra?.[u.subj] || []).includes(u.k)
                ? `<span class="xs">✓ In the plan</span>`
                : `<button class="btn soft sm" data-act="mbplan" data-k="${esc(u.k)}">＋ Plan</button>`
            }</div>`,
        )
        .join("")}
      <button class="link xs self-start" data-act="mbdel" data-id="${esc(b.id)}">Remove this</button></section>`,
      ).join("")
    : `<p class="note">Nothing here yet. Add notes you've written, a study guide or a workbook chapter.</p>`;
  return `<section class="sec">${form}${list}</section>`;
}
function onMyBookFiles(files) {
  ui.mbFiles = [...files].filter((f) => f.type === "application/pdf" || f.type.startsWith("image/"));
  const big = ui.mbFiles.find((f) => f.type === "application/pdf" && f.size > MB_MAX_PDF);
  if (big) {
    ui.mbFiles = ui.mbFiles.filter((f) => f !== big);
    toast(`${big.name} is over 10 MB. Add one chapter at a time, or compress it first.`, 6000);
  }
  ui.mbTitle = "";
  render();
}
// the AI writes the lesson list first, then each lesson in the lesson-pack format
async function myBooksMake() {
  const f = ui.mbFiles || [];
  if (!f.length) return;
  if (!SAMPLE) return toast("🔒 Reading books uses AI, which is part of DeepKids Plus.", 6000);
  const pdfs = f.filter((x) => x.type === "application/pdf"),
    images = f.filter((x) => x.type.startsWith("image/")).slice(0, 8);
  if (pdfs.length && !(await SAMPLE.limits().catch(() => ({})))?.docs)
    return toast("Reading PDFs works on the DeepKids website. Here, add photos of the pages instead.", 6000);
  const subj = document.getElementById("mbSubj")?.value || S.subjects[0],
    level = +(document.getElementById("mbLevel")?.value || S.levels?.[subj] || 3),
    title = (document.getElementById("mbTitle")?.value || "").trim() || f[0].name,
    book = { id: "b" + Date.now().toString(36), title, subj, level, added: today, lessons: [] },
    opts = {
      modelTier: "default",
      cache: false,
      images,
      docs: pdfs.slice(0, 2),
      purpose: "DeepKids AI reads your book and writes lessons from it.",
    },
    who = `a home-schooled child in India, ${S.age || 8} years old, Class ${level}, subject ${SUBJ[subj]}`;
  S.mine = { books: [...(S.mine?.books || []), book] };
  ui.mbBusy = "Reading the book…";
  render();
  try {
    const out = await SAMPLE.json(
      `The attached file is a family's own notes or study material for ${who}. List the lessons it holds: one per subtopic, at most ${MB_MAX_LESSONS}, in its order. Only use what it teaches.
For each, "with" lists the keys of the lessons below that it belongs with (the same topic), or [] if none fit. Only tag ones that truly fit.
Lessons planned for this child (key = label):
${invContext()}
Return JSON only: {"lessons":[{"title":"short, plain","pages":"which pages or part","summary":"2 sentences: what the child learns","with":["key"]}]}`,
      opts,
    );
    const L = (out?.lessons || []).slice(0, MB_MAX_LESSONS).filter((x) => x?.title),
      valid = new Set([...allUnits(), ...everyUnit()].map((u) => u.k));
    if (!L.length) throw new Error("no lessons");
    for (let i = 0; i < L.length; i++) {
      ui.mbBusy = `Writing lesson ${i + 1} of ${L.length}…`;
      render();
      const p = await SAMPLE.json(mbPackPrompt(L[i], who, title), opts);
      const pack = mbPack(p, L[i]);
      if (!pack) continue;
      book.lessons.push({
        k: `mine|${book.id}|${i + 1}`,
        board: "mine",
        subj,
        level,
        book: title,
        n: String(i + 1),
        title: pack.title,
        dk: [],
        c: {
          covers: pack.summary,
          game: [],
          exp: [],
          act: [],
          proj: [],
          read: [],
          links: [],
          unit: title,
          p: pack,
          with: (Array.isArray(L[i].with) ? L[i].with : []).filter((k) => valid.has(k)).slice(0, 3),
        },
      });
      mbSaved();
    }
    if (!book.lessons.length) throw new Error("no lessons");
    toast(`${book.lessons.length} lessons made from ${title}. Add them to the plan, or open one to start.`, 6000);
    ui.mbFiles = [];
  } catch (e) {
    book.err =
      e?.code === "needs_plan" || e?.code === "not_granted"
        ? "Reading books uses AI, which is part of DeepKids Plus."
        : e?.code === "cancelled"
          ? "You chose not to use AI this time."
          : "DeepKids couldn't read this one. Try a clearer PDF, or fewer pages at a time.";
  }
  ui.mbBusy = "";
  mbSaved();
  render();
}
function mbPackPrompt(l, who, title) {
  return `From the attached book "${title}", write one lesson for ${who}, on this part only: "${l.title}" (${l.pages || ""}). Use what the book says; explain it plainly for the parent and the child; no poetry.
Return JSON only, in this shape:
{"title":"${l.title}","summary":"2-3 sentences","goals":["By the end your child can …" (2 to 4)],
"words":[["word","plain meaning"]] (5 to 10),
"days":[{"n":1,"title":"…","goal":"…","steps":[{"kind":"warmup|read|talk|do|act|think|check|review","title":"…","mins":5,"do":"what the parent does and says, with the pages to read"}]}] (2 to 4 days, about 30 minutes each),
"worksheets":[{"id":"ws1","tier":"core","title":"…","day":2,"sections":[["A. …",[{"t":"mcq","p":"question","opts":["…","…","…"],"a":0},{"t":"fill","p":"sentence with ____","a":["answer"]}]]]}] (one worksheet, 6 to 10 questions),
"activities":[{"id":"a1","title":"…","day":1,"mins":15,"need":["…"],"steps":["…"]}] (0 to 2, using things at home),
"check":[{"q":"question","a":"answer"}] (6 to 10 questions covering the whole lesson)}`;
}
// keep only well-formed parts of the AI's lesson, so every screen can rely on them
function mbPack(p, l) {
  if (!p || typeof p !== "object") return null;
  const str = (x) => (typeof x === "string" ? x.trim() : ""),
    arr = (x) => (Array.isArray(x) ? x : []);
  const days = arr(p.days)
    .map((d, i) => ({
      n: i + 1,
      title: str(d?.title) || `Day ${i + 1}`,
      goal: str(d?.goal),
      steps: arr(d?.steps)
        .filter((s) => str(s?.do))
        .map((s) => ({
          kind: str(s.kind) || "do",
          title: str(s.title) || "Step",
          mins: Math.max(1, Math.min(60, +s.mins || 5)),
          do: str(s.do),
        })),
    }))
    .filter((d) => d.steps.length);
  const items = (L) =>
    arr(L).filter(
      (it) =>
        str(it?.p) &&
        ((it.t === "mcq" && arr(it.opts).length >= 2 && Number.isInteger(it.a) && it.opts[it.a] != null) ||
          (it.t === "fill" && arr(it.a).length)),
    );
  const worksheets = arr(p.worksheets)
    .slice(0, 1)
    .map((w) => ({
      id: "ws1",
      tier: "core",
      title: str(w?.title) || "Worksheet",
      day: Math.min(days.length, Math.max(1, +w?.day || days.length)),
      sections: arr(w?.sections)
        .map((s) => [str(s?.[0]) || "Questions", items(s?.[1])])
        .filter((s) => s[1].length),
    }))
    .filter((w) => w.sections.length);
  const check = arr(p.check)
    .filter((c) => str(c?.q) && str(c?.a))
    .map((c) => ({ q: str(c.q), a: str(c.a) }));
  if (!days.length || !check.length) return null;
  return {
    title: str(p.title) || l.title,
    source: str(l.pages),
    summary: str(p.summary) || str(l.summary),
    goals: arr(p.goals).map(str).filter(Boolean),
    words: arr(p.words)
      .filter((w) => str(w?.[0]) && str(w?.[1]))
      .map((w) => [str(w[0]), str(w[1])]),
    day_mins: Math.round(days.reduce((a, d) => a + d.steps.reduce((b, s) => b + s.mins, 0), 0) / days.length),
    days,
    worksheets,
    experiments: [],
    activities: arr(p.activities)
      .filter((a) => str(a?.title))
      .slice(0, 2)
      .map((a, i) => ({
        id: "a" + (i + 1),
        title: str(a.title),
        day: Math.min(days.length, Math.max(1, +a.day || 1)),
        mins: Math.max(5, Math.min(60, +a.mins || 15)),
        need: arr(a.need).map(str).filter(Boolean),
        steps: arr(a.steps).map(str).filter(Boolean),
      })),
    voices: [],
    check,
  };
}
function myBookPlan(k) {
  const u = myBookItems().find((x) => x.k === k);
  if (!u) return;
  if (!S.subjects.includes(u.subj)) S.subjects = [...S.subjects, u.subj];
  S.extra = { ...(S.extra || {}), [u.subj]: [...new Set([...((S.extra || {})[u.subj] || []), k])] };
  sfx("ok");
  toast(`Added to the plan: ${u.title}`);
  mbSaved();
}
function myBookRemove(id) {
  const b = mbBook(id);
  if (!b || !confirm(`Remove ${b.title} and its lessons?`)) return;
  const ks = new Set((b.lessons || []).map((u) => u.k));
  S.mine = { books: S.mine.books.filter((x) => x.id !== id) };
  Object.keys(S.extra || {}).forEach((s) => (S.extra[s] = S.extra[s].filter((k) => !ks.has(k))));
  mbSaved();
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  mbmake(b, e, a, k) {
    myBooksMake();
  },
  mbplan(b, e, a, k) {
    myBookPlan(b.dataset.k);
  },
  mbdel(b, e, a, k) {
    myBookRemove(b.dataset.id);
  },
});

/* Research for kids: real papers retold as flashcards (app/content/research). What the family reads and
   likes picks the next one, on the phone, with no AI. */
const RS_KIND = {
  q: "🔎",
  who: "👩‍🔬",
  how: "🧪",
  found: "💡",
  sure: "⚖️",
  why: "🌍",
  try: "🏠",
  think: "🤔",
  words: "📖",
};
const rsAll = () => DATA.research || [];
const rsBy = (id) => rsAll().find((p) => p.id === id);
const rsSt = () => (S.rs = S.rs || { read: {}, like: {} });
// a paper scores for each tag or topic it shares with papers they liked, and for topics the child has worked on
function rsScore(p) {
  const st = rsSt(),
    liked = rsAll().filter((x) => st.like[x.id]),
    tags = new Set(liked.flatMap((x) => x.tags)),
    tops = new Set(liked.flatMap((x) => x.topics)),
    learnt = Object.keys(fxSt().time),
    base = (id) => id.split(".").slice(0, 2).join(".");
  const ints = intSt().map((x) => x.t.toLowerCase());
  return (
    2 * ints.filter((w) => (p.title + " " + p.tags.join(" ")).toLowerCase().includes(w)).length +
    3 * p.tags.filter((t) => tags.has(t)).length +
    3 * p.topics.filter((t) => tops.has(t)).length +
    2 * p.topics.filter((t) => learnt.includes(t)).length +
    p.topics.filter((t) => learnt.some((u) => base(u) === base(t))).length
  );
}
const rsForYou = () =>
  rsAll()
    .filter((p) => !rsSt().read[p.id])
    .sort((a, b) => rsScore(b) - rsScore(a));
// the units a paper links to that are in the app (its topics)
const rsUnits = (p) => (p?.topics || []).map((t) => unitBy("unit|" + t)).filter(Boolean);
// Today's list gets one paper when none was read in the past week; once read, it shows as done that day
function rsToday(date) {
  const R = Object.entries(rsSt().read),
    readNow = R.find(([, d]) => d === date);
  if (readNow) return { p: rsBy(readNow[0]), done: true };
  if (R.some(([, d]) => d < date && d > addDays(date, -7))) return null;
  const p = rsForYou()[0];
  return p ? { p, done: false } : null;
}
function rsCard(p) {
  const st = rsSt();
  return `<article class="rscard"><button class="plain rsopen" data-act="paper" data-p="${esc(p.id)}"><img src="${esc(p.cover.src)}" alt="${esc(p.cover.alt || "")}" loading="lazy"><span class="rsbody"><span class="eyebrow">${esc(p.source.name)} · ${p.year || p.source.year}${st.read[p.id] ? " · Read ✓" : ""}</span><b>${esc(p.title)}</b><span class="sm muted">${esc(p.blurb)}</span><span class="xs muted">≈ ${p.mins || 6} min together · ${p.tags.slice(0, 3).map(esc).join(" · ")}</span></span></button><button class="rslike" data-act="rslike" data-p="${esc(p.id)}" aria-pressed="${!!st.like[p.id]}" aria-label="${st.like[p.id] ? "Liked" : "Like"}: ${esc(p.title)}">${st.like[p.id] ? "❤️" : "🤍"}</button></article>`;
}
function researchTab() {
  const f = ui.rsf || "you",
    st = rsSt(),
    L = f === "you" ? rsForYou() : f === "read" ? rsAll().filter((p) => st.read[p.id]) : rsAll();
  const chip = (k, n) => `<button class="chip" data-act="rsf" data-f="${k}" aria-pressed="${f === k}">${n}</button>`;
  return `<section class="sec"><div class="card rshead"><span class="eyebrow">Research papers made easy</span><h2>What scientists found out</h2><p class="sm">Real research papers from scientists, rewritten in plain words as a few flashcards: the question, who found out, how, and what they found. Read one together each week. Tap 🤍 on the ones you enjoy, and we'll pick more like them.</p></div>
   <div class="row">${chip("you", "Picked for you")}${chip("all", "All " + rsAll().length)}${chip("read", "Read already")}</div>
   ${L.length ? `<div class="rsgrid">${L.map(rsCard).join("")}</div>` : `<p class="sm muted">${f === "read" ? "Nothing read yet. Pick one above." : "You've read them all. New ones come every week."}</p>`}</section>`;
}
// marks a paper read (once); true when it was new
function rsMarkRead(id) {
  const st = rsSt();
  if (st.read[id]) return false;
  st.read[id] = today;
  celebrate();
  toast("Lovely. Your next one will be ready next week.");
  return true;
}
function paperView() {
  const p = rsBy(ui.sheet.p);
  if (!p) return "";
  const i = ui.sheet.i || 0,
    n = p.cards.length,
    last = i === n,
    c = p.cards[i],
    st = rsSt();
  setSheetTitle("Research for kids");
  // Back and Next sit with the dots above the card, clear of the IAm button in the corner
  const nav = `<div class="rsnav"><button class="btn soft sm" data-act="rsgo" data-i="${i - 1}" ${i ? "" : "disabled"} aria-label="Back">${icon("back")}</button><div class="rsdots">${[...p.cards, null].map((x, k) => `<button data-act="rsgo" data-i="${k}" class="${k === i ? "cur" : ""}" aria-label="${x ? esc(x.t) : "Where this comes from"}"></button>`).join("")}</div><button class="btn sm" data-act="rsgo" data-i="${i + 1}" ${last ? "disabled" : ""}>Next ${icon("next")}</button></div>`;
  const body = last
    ? `<span class="rsk">📚</span><h3>Where this comes from</h3><p class="sm">Retold by DeepKids from <a href="${esc(p.source.url)}" target="_blank" rel="noopener">${esc(p.source.title || p.source.name)} ↗</a>${p.source.authors ? ", by " + esc(p.source.authors) : ""}, ${esc(p.source.name)}${p.source.year ? ", " + p.source.year : ""}${p.source.license ? " (" + esc(p.source.license) + ")" : ""}.</p>${p.original ? `<p class="sm">The scientists' own paper: <a href="${esc(p.original.url)}" target="_blank" rel="noopener">${esc(p.original.title)} ↗</a>${p.original.journal ? ", " + esc(p.original.journal) : ""}${p.original.year ? ", " + p.original.year : ""}.</p>` : ""}<p class="xs muted">Pictures: ${[
        p.cover,
        ...p.cards.map((x) => x.img),
      ]
        .filter(Boolean)
        .map((x) => esc(x.credit))
        .filter((x, k, a) => a.indexOf(x) === k)
        .join(" · ")}</p>`
    : `<span class="rsk">${RS_KIND[c.k] || "✨"}</span><h3>${esc(c.t)}</h3>${c.img ? `<figure><img src="${esc(c.img.src)}" alt="${esc(c.img.alt || "")}"><figcaption>${esc(c.img.credit)}</figcaption></figure>` : ""}${c.b ? `<p>${esc(c.b)}</p>` : ""}${c.note ? `<p class="rsnote">${esc(c.note)}</p>` : ""}${c.words ? `<dl class="rswords">${c.words.map((w) => `<dt>${esc(w.w)}</dt><dd>${esc(w.m)}</dd>`).join("")}</dl>` : ""}`;
  return `<section class="sec"><div class="rstop">${i ? "" : `<img src="${esc(p.cover.src)}" alt="${esc(p.cover.alt || "")}">`}<span class="eyebrow">${esc(p.source.name)} · ${p.year || p.source.year}</span><h2>${esc(p.title)}</h2></div>${nav}<div class="card rsflash rs-${last ? "src" : c.k}">${body}</div>${
    last && rsUnits(p).length
      ? `<section class="sec rslinks"><h3>Topics this paper links to</h3>${rsUnits(p)
          .map((u) => `<button class="plain ylrow" data-act="chapter" data-k="${esc(u.k)}">${esc(chT(u))}</button>`)
          .join(
            "",
          )}${st.queued?.[p.id] ? `<p class="xs muted">✓ Added to the queue</p>` : `<button class="btn soft sm" data-act="rsq" data-p="${esc(p.id)}">Add them to the queue</button>`}</section>`
      : ""
  }${last ? `<div class="row rsend"><button class="btn" data-act="rsdone" data-p="${esc(p.id)}" ${st.read[p.id] ? "disabled" : ""}>${st.read[p.id] ? "✓ Marked as read" : "Mark this paper as read"}</button><button class="btn soft" data-act="rslike" data-p="${esc(p.id)}" aria-pressed="${!!st.like[p.id]}">${st.like[p.id] ? "❤️ Liked" : "🤍 Like it"}</button></div>` : ""}</section>`;
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  paper(b, e, a, k) {
    sfx("flip");
    if (ui.sheet?.mode === "paper") {
      ui.sheet = { mode: "paper", p: b.dataset.p, i: 0 };
      renderSheet(true);
    } else openSheet({ mode: "paper", p: b.dataset.p, i: 0 });
  },
  rsgo(b, e, a, k) {
    ui.sheet.i = Math.max(0, +b.dataset.i);
    sfx("flip");
    // reaching the last card counts as reading the paper
    if (ui.sheet.i === rsBy(ui.sheet.p).cards.length && rsMarkRead(ui.sheet.p)) commit();
    renderSheet(true);
  },
  rsf(b, e, a, k) {
    ui.rsf = b.dataset.f;
    sfx("tap");
    render();
  },
  rsq(b, e, a, k) {
    const L = rsUnits(rsBy(b.dataset.p));
    const msg = qLinked(L);
    rsSt().queued = { ...(rsSt().queued || {}), [b.dataset.p]: today };
    sfx("ok");
    toast(msg, 4500);
    commit();
    renderSheet();
  },
  rsdone(b, e, a, k) {
    const st = rsSt(),
      id = b.dataset.p;
    if (b.dataset.act === "rslike") st.like[id] = st.like[id] ? 0 : 1;
    else rsMarkRead(id);
    if (b.dataset.act === "rslike") sfx(st.like[id] ? "ok" : "tap");
    toast(
      b.dataset.act === "rslike"
        ? st.like[id]
          ? "Saved as a favourite"
          : "Taken off your favourites"
        : "Marked as read",
    );
    commit();
    if (ui.sheet) renderSheet();
  },
});

/* "Draw it out": a whiteboard that draws an idea one step at a time while the phone reads it aloud (the voice is the one
   in 18-read-aloud.js). A board is a list of steps { say, draw: [op…], clear? }. A step with clear starts a fresh board;
   without it the step adds to what is already there. An op is { t, c? } on a 400 x 260 board:
     words  { x, y, text, size, anchor }     handwritten, typed out letter by letter
     line   { x1, y1, x2, y2 }               drawn as a stroke
     arrow  { x1, y1, x2, y2 }               a line with a head
     circle { x, y, r }
   c is a colour name (ink, peri, tang, aqua, sun). The steps come from an explanation by plain code (wbRateSteps), no AI. */
let WB = null; // the board that is open: { steps, title, i, tok, timers, playing, over }
const WB_W = 400;
const WB_PER_LINE = 34;
// text broken into lines of about n letters, as centred words ops from the line at y
function wbLines(text, y, size, c, n = WB_PER_LINE) {
  const lines = [];
  let cur = "";
  String(text)
    .split(/\s+/)
    .forEach((w) => {
      if (cur && (cur + " " + w).length > n) {
        lines.push(cur);
        cur = w;
      } else cur = cur ? cur + " " + w : w;
    });
  if (cur) lines.push(cur);
  return lines.map((text, i) => ({ t: "words", x: WB_W / 2, y: y + i * size * 1.4, text, size, c, anchor: "middle" }));
}
// an explanation that works out a rate ("200 centimetres in 4 seconds" is 50 centimetres per second): the idea, the two
// measurements on a line, the sum, the answer, and the question the explanation ends on
function wbRateSteps(x) {
  const m = `${x.description || ""} ${(x.examples || []).join(" ")}`.match(
    /(\d+(?:\.\d+)?) ([a-z]+) in (\d+(?:\.\d+)?) ([a-z]+)/i,
  );
  if (!m || !x.definition || !/ per /.test(x.description || "") || !/\bdivid/i.test(x.description || "")) return [];
  const [, d, du, t, tu] = m,
    per = tu.replace(/s$/, ""),
    rate = +(d / t).toFixed(2),
    sentences = (x.description || "").match(/[^.?!]+[.?!]/g) || [],
    ask = sentences.length ? sentences[sentences.length - 1].trim() : "",
    steps = [
      {
        say: x.definition,
        clear: true,
        draw: [...wbLines(x.concept, 34, 17, "peri", 32), ...wbLines(x.definition, 112, 14, "ink")],
      },
      {
        say: `Take ${d} ${du}, covered in ${t} ${tu}.`,
        clear: true,
        draw: [
          { t: "words", x: 190, y: 82, text: `in ${t} ${tu}`, size: 16, c: "sun", anchor: "middle" },
          { t: "arrow", x1: 50, y1: 120, x2: 320, y2: 120, c: "peri" },
          { t: "line", x1: 50, y1: 110, x2: 50, y2: 130, c: "peri" },
          { t: "line", x1: 320, y1: 110, x2: 320, y2: 130, c: "peri" },
          { t: "words", x: 50, y: 152, text: "0", size: 15, c: "ink", anchor: "middle" },
          { t: "words", x: 320, y: 152, text: `${d} ${du}`, size: 15, c: "ink", anchor: "middle" },
        ],
      },
      {
        say: "Divide the distance by the time.",
        draw: [{ t: "words", x: 200, y: 196, text: `${d} ÷ ${t}`, size: 20, c: "ink", anchor: "middle" }],
      },
      {
        say: `That gives ${rate} ${du} in each ${per}.`,
        draw: [
          { t: "words", x: 200, y: 226, text: `= ${rate} ${du} per ${per}`, size: 18, c: "tang", anchor: "middle" },
          { t: "line", x1: 70, y1: 236, x2: 330, y2: 236, c: "tang" },
        ],
      },
    ];
  if (ask.endsWith("?"))
    steps.push({
      say: ask,
      clear: true,
      draw: [
        ...wbLines(ask, 60, 17, "tang"),
        { t: "words", x: 200, y: 200, text: "?", size: 70, c: "peri", anchor: "middle" },
      ],
    });
  return steps;
}
const wbHas = (x) => wbRateSteps(x).length > 0;
// how long an op takes to draw, in ms
const wbMs = (o) => (o.t === "words" ? Math.max(400, o.text.length * 50) : 700);
// the board as SVG for steps base..i; the ops of step i are drawn live (animate), the earlier ones are simply there.
// Returns the markup, the words that must be typed (id, text, start ms) and the total time of step i
function wbSvg(base, i, animate) {
  const typed = [];
  let html = "",
    t = 0,
    n = 0;
  for (let j = base; j <= i; j++)
    WB.steps[j].draw.forEach((o) => {
      const live = animate && j === i,
        ms = live ? wbMs(o) : 0,
        cls = `wbc-${o.c || "ink"}`;
      if (o.t === "words") {
        const id = `wbw${n++}`;
        if (live) typed.push({ id, text: o.text, at: t, ms });
        html += `<text id="${id}" class="${cls}" x="${o.x}" y="${o.y}" font-size="${o.size}" text-anchor="${o.anchor || "start"}">${live ? "" : esc(o.text)}</text>`;
      } else {
        const style = live ? ` style="--ms:${ms}ms;--d:${t}ms"` : "",
          k = `class="wbink ${live ? "wblive " : ""}${cls}" pathLength="1"${style}`;
        if (o.t === "circle") html += `<circle ${k} cx="${o.x}" cy="${o.y}" r="${o.r}"/>`;
        else {
          let dd = `M${o.x1} ${o.y1} L${o.x2} ${o.y2}`;
          if (o.t === "arrow") {
            const a = Math.atan2(o.y2 - o.y1, o.x2 - o.x1);
            dd += [0.5, -0.5]
              .map(
                (s) =>
                  ` M${(o.x2 - 12 * Math.cos(a + s)).toFixed(1)} ${(o.y2 - 12 * Math.sin(a + s)).toFixed(1)} L${o.x2} ${o.y2}`,
              )
              .join("");
          }
          html += `<path ${k} d="${dd}"/>`;
        }
      }
      t += ms;
    });
  return { html, typed, total: t };
}
// stop whatever the board is doing: the typing, the timers and the voice
function wbStop() {
  if (!WB) return;
  WB.tok++;
  WB.timers.forEach(clearTimeout);
  WB.timers = [];
  if ("speechSynthesis" in window) speechSynthesis.cancel();
  document.querySelector("#wbDlg .wbiam")?.classList.remove("iamtalk");
}
const wbWait = (ms) => new Promise((go) => WB.timers.push(setTimeout(go, ms)));
// say one step aloud with the phone's voice; resolves when it has been said. With no voice on this phone (or one that
// never reports the end) it resolves after about as long as reading it takes
function wbSpeak(text) {
  const guess = (text.length * 90) / voxRate() + 1200;
  if (!("speechSynthesis" in window)) return wbWait(guess);
  voxCtl("stop");
  return new Promise((go) => {
    const u = new SpeechSynthesisUtterance(text),
      v = _vv || (_vv = pickVoice());
    u.lang = v?.lang || "en-IN";
    if (v) u.voice = v;
    u.rate = voxRate();
    u.pitch = 1.05;
    u.onend = u.onerror = () => go();
    WB.timers.push(setTimeout(go, guess * 2));
    document.querySelector("#wbDlg .wbiam")?.classList.add("iamtalk");
    speechSynthesis.speak(u);
  });
}
// show step i: the board, what is being said, the buttons. animate draws it live; without, it is all there at once
function wbShow(i, animate) {
  const d = document.getElementById("wbDlg"),
    base = WB.steps
      .slice(0, i + 1)
      .map((s) => !!s.clear)
      .lastIndexOf(true),
    quiet = matchMedia("(prefers-reduced-motion: reduce)").matches,
    r = wbSvg(Math.max(0, base), i, animate && !quiet);
  WB.i = i;
  d.querySelector(".wbboard svg").innerHTML = r.html;
  r.typed.forEach((w) => {
    const el = d.querySelector("#" + w.id);
    // typed from its left end, so the words grow rightwards instead of shifting about
    el.textContent = w.text;
    el.setAttribute("x", el.getBBox().x);
    el.setAttribute("text-anchor", "start");
    el.textContent = "";
    for (let k = 1; k <= w.text.length; k++)
      WB.timers.push(setTimeout(() => (el.textContent = w.text.slice(0, k)), w.at + (w.ms * k) / w.text.length));
  });
  d.querySelector(".wbsay").textContent = WB.steps[i].say;
  d.querySelector(".wbbar").innerHTML =
    `<button class="fxb" data-wb="back" ${i ? "" : "disabled"}>◀ Back</button><button class="fxb on" data-wb="play">${WB.playing ? "⏸ Pause" : WB.over ? "↻ Again" : "▶ Play"}</button><button class="fxb" data-wb="next" ${i + 1 < WB.steps.length ? "" : "disabled"}>Next ▶</button><span class="fxsm">Step ${i + 1} of ${WB.steps.length}</span>`;
  return r.total;
}
// play from step i: draw it while it is said, wait a moment, go on to the next, until the last one
async function wbPlay(i) {
  wbStop();
  WB.playing = true;
  WB.over = false;
  const tok = WB.tok,
    total = wbShow(i, true);
  await Promise.all([wbSpeak(WB.steps[i].say), wbWait(total)]);
  if (tok !== WB.tok) return;
  await wbWait(600);
  if (tok !== WB.tok) return;
  if (i + 1 < WB.steps.length) return wbPlay(i + 1);
  WB.playing = false;
  WB.over = true;
  document.querySelector("#wbDlg .wbiam")?.classList.remove("iamtalk");
  wbShow(i, false);
}
function wbPause() {
  wbStop();
  WB.playing = false;
  wbShow(WB.i, false);
}
function wbClose() {
  wbStop();
  WB = null;
  document.getElementById("wbDlg")?.close();
}
function wbClick(e) {
  const b = e.target.closest("[data-wb]");
  if (!b || !WB) return;
  const a = b.dataset.wb;
  if (a === "close") return wbClose();
  if (a === "back") return wbPlay(WB.i - 1);
  if (a === "next") return wbPlay(WB.i + 1);
  if (a === "play") return WB.playing ? wbPause() : wbPlay(WB.over ? 0 : WB.i);
}
// the screen the board is drawn on, made on first use; it sits on top of the unit
function wbDialog() {
  let d = document.getElementById("wbDlg");
  if (d) return d;
  d = document.createElement("dialog");
  d.id = "wbDlg";
  d.className = "fxdlg wbdlg";
  document.body.appendChild(d);
  d.addEventListener("click", wbClick);
  d.addEventListener("cancel", (e) => {
    e.preventDefault();
    wbClose();
  });
  return d;
}
// open the board for an explanation of a unit and start drawing
function wbOpen(x) {
  const steps = wbRateSteps(x);
  if (!steps.length) return;
  WB = { steps, i: 0, tok: 0, timers: [], playing: false, over: false };
  const d = wbDialog();
  d.innerHTML = `<div class="wbpage"><div class="wbtop"><b>✏️ Draw it out</b><button class="fxround" data-wb="close" aria-label="Close">${icon("close")}</button></div>
    <div class="wbboard"><svg viewBox="0 0 ${WB_W} 260" role="img" aria-label="${esc(x.concept)}"></svg></div>
    <div class="wbtalk"><span class="wbiam">${iamFace("big")}</span><p class="wbsay" aria-live="polite"></p></div><div class="wbbar"></div></div>`;
  if (!d.open) d.showModal();
  wbPlay(0);
}

/* Today */
const OURS = (i) => !["event", "todo", "prep", "plan"].includes(i.kind);
const snzd = (i, date) => (S.snz?.[date + "|" + i.id] || 0) > nowMin();
const evPast = (i, date) => i.kind === "event" && !i.done && !i.anytime && date === today && i.at + i.dur <= nowMin();
function pastEvCard(items) {
  const P = items.filter((i) => evPast(i, today));
  if (!P.length) return "";
  return `<section class="card pastev"><span class="eyebrow">Did ${P.length > 1 ? "these" : "this"} happen?</span>${P.map((i) => `<div class="pastrow"><div><b>${esc(i.title)}</b><br><span class="xs muted">${clock(i.at)}${i.ev?.end ? "–" + clock(toMins(i.ev.end)) : ""} · ${esc(evShort(i.ev))}</span></div><div class="row"><button class="btn green sm" data-act="tlcheck" data-id="${i.id}" data-date="${today}">Yes, done</button><button class="btn line sm" data-act="evmiss" data-id="${esc(i.ev.id)}" data-date="${today}">Didn't happen</button></div></div>`).join("")}</section>`;
}
function ioptsView() {
  const { date, id } = ui.sheet,
    it = dayPlan(date).find((i) => i.id === id);
  if (!it) return `<p class="note">That's no longer on the plan.</p>`;
  const L = it.kind === "lesson",
    title = L ? chT(it.u) : it.title,
    day = date === today ? "today" : fmt(date);
  setSheetTitle(title);
  const a = (act, label, sub, cls = "line", extra = "") =>
    `<button class="iopt ${cls}" data-act="${act}" data-id="${it.id}" data-date="${date}" ${extra}><b>${label}</b>${sub ? `<span>${sub}</span>` : ""}</button>`;
  const started = L && stepState(it).some((x) => x.ok);
  let h = `<p class="sm muted">${L ? `${esc(SUBJ[it.s])} · ${pw(it.u)} ${sessionOf(it).n} of ${sessionOf(it).tot}${started ? " · started" : ""}` : esc(it.sub || "")}</p><div class="col" style="gap:10px">`;
  if (L && foundation(it.u))
    h += `<p class="xs muted">This is a Class ${foundation(it.u)} foundation unit, added so there are no gaps in the ideas. If ${esc(S.child || "your child")} already knows it, choose “Not today” and the plan moves on.</p>`;
  if (L) {
    h +=
      (date === today
        ? a("play", started ? "Keep going" : "Start the lesson", "Opens the step-by-step lesson", "green")
        : "") +
      a("iofin", "We already did it", `Marks ${pw(it.u)} ${it.n} done${date === today ? " now" : ""}`) +
      (date === today ? a("iosnz", "Later today", "Moves it out of the way for an hour") : "") +
      a(
        "skip",
        "Do it on the next lesson day",
        "Today's slot is freed; the chapter carries on next time",
        "line",
        `data-s="${it.s}"`,
      ) +
      a(
        "ioskip",
        "Skip this part",
        it.u.board === "unit"
          ? "It comes back on the next lesson day, and shows as skipped in the history"
          : `We move on to ${pw(it.u)} ${Math.min(it.tot, it.n + 1)}. It shows as skipped in the history`,
        "line warn",
      );
  } else {
    h +=
      (date === today
        ? it.kind === "warm"
          ? a("games", "Start the warm-up", "", "green")
          : it.kind === "refresh"
            ? a("refresh", "Play it", "", "green")
            : ""
        : "") +
      a("iodone", "We already did it", "") +
      (date === today ? a("iosnz", "Later today", "Moves it out of the way for an hour") : "") +
      a("ioskipday", `Skip it ${day}`, "It comes back on another day");
  }
  return h + `</div>`;
}
// the top of Today: the time-of-day picture with the greeting and the day's line (who, which day, how much is done)
function todayHero(parts) {
  dayCheer();
  const st = streak(),
    bits = [...parts, ...(st > 1 ? [`<span class="streak" title="${st} days in a row">🔥 ${st} days</span>`] : [])];
  return `<section class="thero ${dayPart() < 2 ? "" : "night"}"><img src="${greetPic()}" alt=""><div class="therotxt"><h1>${greetWord()}${pname() ? ", " + esc(pname()) : ""}</h1><p>${bits.map((b) => `<span>${b}</span>`).join("")}</p></div></section>`;
}
function calHead(d) {
  return calHead0(d) + cancelNote(d);
}
function calHead0(d) {
  const lab =
      d === today
        ? "Today"
        : d === addDays(today, 1)
          ? "Tomorrow"
          : d === addDays(today, -1)
            ? "Yesterday"
            : parse(d).toLocaleDateString(undefined, { weekday: "long" }),
    sub = parse(d).toLocaleDateString(undefined, {
      weekday: d === today || Math.abs(parse(d) - parse(today)) < 2 * 864e5 ? "short" : undefined,
      day: "numeric",
      month: "short",
    });
  return `<div class="calhead"><button class="iconbtn sm" data-act="tday" data-d="-1" aria-label="Previous day">${icon("back")}</button><div class="calt"><b>${lab}</b><span class="xs muted">${sub}</span></div><button class="iconbtn sm" data-act="tday" data-d="1" aria-label="Next day">${icon("next")}</button>${d !== today ? `<button class="link xs" data-act="tday" data-d="0" style="margin-left:auto">Back to today</button>` : `<button class="link xs" data-act="quick" style="margin-left:auto">+ Add</button>`}</div>`;
}
function noLessonNote(d) {
  const wd = parse(d).getDay(),
    DN = ["Sundays", "Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays"],
    SD = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    on = S.subjects.filter((s) => daysOf(s).includes(wd));
  if (on.length) return `<p class="note">Nothing planned yet.</p>`;
  const nx = upcoming().find((x) => x.date > d),
    rng = (a) => {
      const o = [1, 2, 3, 4, 5, 6, 0].filter((x) => a.includes(x));
      return o.join() === "1,2,3,4,5" ? "Mon–Fri" : o.map((x) => SD[x]).join(", ");
    };
  return `<div class="note"><p><b>No lessons on ${DN[wd]}.</b> It's a free day in your plan.</p><ul class="sm" style="margin:6px 0;padding-left:18px">${S.subjects.map((s) => `<li>${esc(SUBJ[s])}: ${rng(daysOf(s))}</li>`).join("")}</ul>${nx ? `<p class="sm">Next lessons: ${esc(fmt(nx.date))}.</p>` : ""}<button class="link sm" data-act="plsheet" data-p="pace">Change lesson days</button></div>`;
}
function otherDay(d) {
  const items = dayPlan(d).filter(isTask),
    past = d < today,
    dn = items.filter((i) => i.done).length;
  return `<section class="sec cal">${calHead(d)}<p class="xs muted">${past ? `${dn} of ${items.length} done that day` : `${items.length} thing${items.length === 1 ? "" : "s"} planned`}</p>
   ${items.length ? `<div class="tt compact">${items.map((i) => tRow(i, d, null)).join("")}</div>` : past ? `<p class="note">Nothing was recorded that day.</p>` : noLessonNote(d)}
   ${past ? "" : `<button class="btn soft sm" data-act="quickday" data-d="${d}" style="margin-top:12px">+ Add a plan for this day</button>`}</section>`;
}
// under the item that is up next (or now): its main button, and a way to say it was already done, later or skipped
function upNextActions(it, a, isFocus) {
  const P = itemAction(it, a);
  if (it.kind === "event" && !it.done && !it.anytime && it.at > nowMin())
    P.splice(0, 2, `data-act="evcancel" data-id="${esc(it.ev.id)}" data-date="${today}"`, "Cancel for today");
  const main = P[0].includes("tlcheck")
      ? ""
      : `<button class="btn sm" ${P[0]}>${it.kind === "lesson" ? icon("play") : ""}${P[1]}</button>`,
    alt =
      isFocus && OURS(it) && it.kind !== "exps"
        ? `<button class="tactalt" data-act="iopts" ${a}>Already did it, later, or skip ›</button>`
        : "";
  return main || alt ? `<div class="tact">${main}${alt}</div>` : "";
}
function moreView() {
  setSheetTitle("More for today");
  const open = S.exps.filter((e) => !e.closed),
    li = learnItems().length;
  const oc = openCount(),
    row = (act, ic, label, sub, extra = "") =>
      `<button class="menurow" data-act="${act}" ${extra}><span class="mqi">${icon(ic)}</span><span><b>${label}</b><br><span class="xs muted">${sub}</span></span>${icon("next")}</button>`;
  let h = `${row("quizgo", "spark", "Quick quiz", "A few questions on what was learned")}${row("uploads", "plus", "Add photos", "Work samples and things made")}${row("lifeadd", "plus", "Something they did", "A class, cooking, a question")}${row("gotab", "prep", "Unfinished", oc ? oc + " open" : "All caught up", 'data-tab="week" data-seg="finish"')}${row("gotab", "play", "Up next", "Next chapters", 'data-tab="week" data-seg="next"')}<button class="menurow" data-act="learn">${youBlob("", "calm", 'width="40" height="40"')}<span><b>For you</b><br><span class="xs muted">${li ? li + " guides and readings for today and tomorrow" : "Guides for teaching each topic"}</span></span>${icon("next")}</button>`;
  h += `<button class="menurow" data-act="games">${blob("var(--gum)", 21, "wow", "", 'width="40" height="40"')}<span><b>Jokes and games</b><br><span class="xs muted">Word of the Day, True or False, Odd One Out</span></span>${icon("next")}</button>`;
  h += jokeCards(dayJokes());
  h += moreJG();
  h += `<section class="card"><b class="h5">🌱 Daily check-ins</b><p class="xs muted">For experiments that take days, like seeds sprouting or crystals growing. Tick once a day and DeepKids counts the days.</p>${
    open
      .map((e) => {
        const day = Math.round((parse(today) - parse(e.start)) / 864e5) + 1,
          c = e.checks.includes(today);
        return `<div class="expi ${c ? "done" : ""}" style="box-shadow:none;padding:6px 0"><span class="daybadge"><span><small>DAY</small>${day}</span></span><span style="min-width:0"><b class="h4">${esc(e.title)}</b><br><span class="xs muted"><button class="link xs" data-act="close" data-e="${e.id}">finish</button></span></span><button class="ck" data-act="check" data-e="${e.id}" aria-label="Checked today: ${esc(e.title)}">${icon("check")}</button></div>`;
      })
      .join("") || `<p class="sm"><b>Nothing running yet. Try one of these:</b></p>${ideasHtml()}`
  }<div class="row nowrap"><input class="inp" id="newExp" placeholder="Add your own" maxlength="80"><button class="btn sm" data-act="addexp">Add</button></div></section>`;
  h += `<button class="btn soft sm self-start" data-act="free">We explored something else</button>`;
  return h;
}
function focusOf(items, date) {
  if (date !== today) return null;
  const nm = nowMin(),
    d = daySettings(date),
    real = items.filter((i) => isTask(i) && !i.done && !snzd(i, date) && !evPast(i, date));
  if (!real.length) return null;
  const pm = real.find((i) => i.id === "pm");
  if (pm && nm >= toMins(d.eveAt) - 30) return pm;
  const R = real.filter((i) => i.id !== "pm");
  const now = R.find((i) => !i.anytime && i.at <= nm && nm < i.at + i.dur);
  if (now) return now;
  const next = R.filter((i) => !i.anytime && i.at > nm),
    missed = R.filter((i) => OURS(i) && !i.anytime && i.at + i.dur <= nm);
  if (missed.length && !(next[0] && next[0].at - nm <= 15)) return missed[0];
  return next[0] || missed[0] || R.find((i) => i.anytime && OURS(i)) || R.find((i) => i.anytime) || pm || null;
}
const isMissed = (it, date) =>
  date === today && !it.done && !it.anytime && OURS(it) && isTask(it) && !snzd(it, date) && it.at + it.dur < nowMin();
// has the family begun this lesson? (a unit keeps its own place; a chapter keeps its ticked steps)
const lessonStarted = (it) =>
  it.u.board === "unit" ? fxProgress(it.u.c.unit).started : stepState(it).some((x) => x.ok);
const lessonLabel = (it) => (lessonStarted(it) ? "Continue lesson" : "Start lesson");
// the main thing to do with an item: [the button's attributes, its label]
function itemAction(it, a) {
  return (
    {
      lesson: [`data-act="play" ${a}`, it.kind === "lesson" ? lessonLabel(it) : ""],
      prep: [it.id === "pm" ? `data-act="night"` : `data-act="tlopen" ${a}`, "Open the checklist"],
      warm: [`data-act="games"`, "Start the warm-up"],
      plan: [`data-act="quickplan"`, "Open the Planner"],
      paper: [`data-act="paper" data-p="${it.p?.id}"`, "Read it together"],
      exps: [`data-act="tlcheck" ${a}`, "Checked them all"],
      refresh: [`data-act="refresh" data-date="${today}"`, "Play it"],
      finish: [`data-act="tofinish"`, "Open the list"],
      project: [it.pj?.open || "", it.pj?.state === "going" ? "Continue the project" : "Start the project"],
      mynote: [`data-act="chapter" data-k="${it.mk}"`, "Open your notes"],
    }[it.kind] || [`data-act="tlcheck" ${a}`, "Done"]
  );
}
// upNext: the card already shows its main button, so the detail does not repeat it
function itemDetail(it, date, upNext) {
  const isT = date === today;
  if (it.kind === "refresh")
    return `<p class="sm" style="font-weight:700">${esc(it.rf.title)}</p><p class="xs muted">About ${it.dur} minutes, going back over ${(it.rf.topics || []).length ? esc(it.rf.topics.map((t) => chT(unitByK(t.k)) || t.k).join(", ")) : "past lessons"} with quick questions${it.rf.sub ? " · " + esc(it.rf.sub) : ""}.</p><div class="row"><button class="btn sm" data-act="refresh" data-date="${date}">${icon("play")}Play it</button></div>`;
  if (it.kind === "plan")
    return `<p class="sm" style="font-weight:700">${esc(it.sub)}</p><div class="row"><button class="btn sm" data-act="quickplan">Open the Planner</button></div>`;
  if (it.kind === "lesson") {
    // the same thing needed by two parts of the lesson is listed once
    const seen = new Set(),
      prep = prepFor(it.u, it.n, it.tot).filter((p) => {
        const k = shopKey(p.task.replace(/^(Gather|Get):? /, ""));
        return p.lead === 0 && !seen.has(k) && seen.add(k);
      });
    const P = it.u.board === "unit" ? fxProgress(it.u.c.unit) : null;
    return `${P ? `<p class="sm muted dhead">${P.started ? `${P.done} of ${P.parts} parts done` : "Not started yet"}</p>` : ""}
    ${prep.length ? `<div class="sm"><b style="font-family:var(--display)">Have ready</b><ul class="haveready">${prep.map((p) => `<li>${esc(p.task.replace(/^(Gather|Get):? /, "").replace(/ \(\d+\)$/, ""))}</li>`).join("")}</ul></div>` : ""}
    <div class="row">${!it.done && !it.bonus ? `<button class="btn soft sm" data-act="swap" data-s="${it.s}">Swap topic</button>` : ""}${isT && !it.done ? (it.bonus ? `<button class="btn line sm" data-act="less" data-s="${it.s}">Not now</button>` : `<button class="btn line sm" data-act="skip" data-s="${it.s}">Not today</button>`) : ""}</div>`;
  }
  if (it.kind === "prep") {
    const more = it.prep.length - 4;
    return `<div class="col" style="gap:0">${it.prep
      .slice(0, 4)
      .map(
        (p) =>
          `<div class="taskrow ${S.prep[p.id] ? "done" : ""}"><button class="ckb" data-act="prep" data-id="${p.id}" aria-label="Ready: ${esc(p.task)}">${icon("check")}</button><div><b>${esc(p.task)}</b><p class="xs muted">${p.early ? `Needed ${fmt(p.x.date)} · ` : ""}${SUBJ[p.x.subj]} · ${esc(p.x.u.title)} · from ${esc(p.where)}</p></div></div>`,
      )
      .join(
        "",
      )}</div><div class="row">${it.id === "pm" ? `${more > 0 ? `<button class="btn soft sm" data-act="tlopen" data-id="${it.id}" data-date="${date}">See all ${it.prep.length}</button>` : ""}<button class="btn" data-act="night">Get ready for tomorrow</button>` : `<button class="btn soft sm" data-act="tlopen" data-id="${it.id}" data-date="${date}">${more > 0 ? `See all ${it.prep.length}` : "Parent guides"}</button>`}</div>`;
  }
  if (it.kind === "warm") {
    const j = dayJokes()[0];
    return `${j ? `<div class="ask"><span class="eyebrow">Joke 1</span>${esc(j[0])} <i>${esc(j[1])}</i></div>` : ""}<div class="row"><button class="btn" data-act="games">Jokes and games</button></div>`;
  }
  if (it.kind === "exps")
    return `<div class="col" style="gap:16px">${[
      ...S.exps.filter((e) => !e.closed && e.start <= date),
      ...fxOngoing(date),
    ]
      .map((e) => {
        const day = e.day || Math.round((parse(date) - parse(e.start)) / 864e5) + 1,
          did = e.checks.includes(today),
          look = e.look || "Look at it, then draw or write down what has changed since yesterday.";
        return `<div class="col" style="gap:6px"><span><b class="sm">${esc(e.name || e.title)}</b><span class="xs muted"> · day ${day}${e.of ? " of " + e.of : ""}</span></span><span class="sm">What to do today: ${esc(look)}</span><div class="row">${e.fx ? `<button class="btn line sm" data-act="fxpart" data-u="${esc(e.fx)}" data-p="${esc(e.part)}">Open the project</button>` : ""}<button class="btn sm ${did ? "soft" : ""}" data-act="check" ${e.key ? `data-key="${esc(e.key)}"` : `data-e="${e.id}"`}>${did ? "Checked ✓" : "I checked it"}</button></div></div>`;
      })
      .join("")}</div>`;
  if (it.kind === "event") {
    const e = it.ev;
    return `<p class="sm" style="font-weight:700">${clock(toMins(e.start))} to ${clock(toMins(e.end))} · ${ROLE[e.kind === "outing" ? "out" : e.who]}${e.rep === "weekly" ? " · every " + e.days.map((d) => DAYN[d]).join(", ") : ""}${e.note ? " · " + esc(e.note) : ""}</p><div class="row">${it.done || S.tl[date + "|" + it.id] === "missed" ? "" : `<button class="btn line sm" data-act="evmiss" data-id="${esc(e.id)}" data-date="${date}">Didn't go ${isT ? "today" : "this day"}</button>`}<button class="link xs" data-act="delev" data-e="${e.id}">${e.rep === "weekly" ? "Stop this for good" : "Remove it"}</button></div>`;
  }
  if (it.kind === "todo")
    return `<p class="sm" style="font-weight:700">${esc(it.sub)}</p><div class="row"><button class="btn soft sm" data-act="todomove" data-t="${it.td.id}">Move to tomorrow</button><button class="btn line sm" data-act="tododel" data-t="${it.td.id}">Remove</button></div>`;
  // anything else: what it is, and its main button
  const A = itemAction(it, `data-id="${it.id}" data-date="${date}"`);
  return `${it.sub ? `<p class="sm" style="font-weight:700">${esc(it.sub)}</p>` : ""}${upNext ? "" : `<div class="row"><button class="btn sm" ${A[0]}>${it.done ? "Done ✓" : A[1]}</button></div>`}`;
}
// each row's picture: a lesson shows its unit's picture (or its subject's), a research paper its cover, some kinds one
// of the founder's drawings; the rest keep an icon until they have an illustration that fits
const DAYPIC = {
  prep: "prep",
  warm: "jokes",
  finish: "finish",
  project: "science",
  exps: "science",
  paper: "science",
  refresh: "refresh",
  shelf: "other",
  mynote: "other",
  other: "other",
};
const DAYICON = { todo: "prep", plan: "week", event: "event" };
// a calendar entry or shelf item shows the drawing for what it is: a sport, a tuition or class, or a game
const evPic = (title) =>
  SPORTW.test(title) ? "sport" : TUITIONW.test(title) ? "tuition" : GAMEW.test(title) ? "games" : "";
function dayPic(it) {
  const img = (src, cls = "") => `<span class="ic pic ${cls}"><img src="${esc(src)}" alt="" loading="lazy"></span>`;
  if (it.kind === "lesson") return img(lessonPic(it.u));
  if (it.kind === "paper" && it.p?.cover?.src) return img(it.p.cover.src);
  const own = it.kind === "event" || it.kind === "shelf" ? evPic(it.title) : "";
  if (own) return img(`media/ui/day-${own}.webp`, "draw");
  if (DAYPIC[it.kind]) return img(`media/ui/day-${DAYPIC[it.kind]}.webp`, "draw");
  return `<span class="ic">${icon(DAYICON[it.kind] || "spark")}</span>`;
}
// a unit from an earlier class than the one the family chose: the plan adds it so there are no gaps in the ideas
const foundation = (u) => (u?.level && S.levels?.[u.subj] && u.level < S.levels[u.subj] ? u.level : 0);
// a lesson's place in its unit: a DeepKids unit counts from its parts done; a chapter from the sessions logged
const sessionOf = (it) => (it.u?.board === "unit" && !it.done ? fxSessionNo(it.u) : { n: it.n, tot: it.tot });
// a lesson's last finished part and its next one, for its row on the day
function lessonLines(it) {
  if (it.u.board === "unit") {
    const P = fxProgress(it.u.c.unit),
      show = (p) => (p ? (fxKC(p.kind)[0] === p.title ? p.title : `${fxKC(p.kind)[0]}: ${p.title}`) : "");
    return { last: show(P.last), next: show(P.next) };
  }
  const st = stepState(it),
    ok = st.filter((x) => x.ok);
  return { last: ok.length ? ok[ok.length - 1].title : "", next: st.find((x) => !x.ok)?.title || "" };
}
// the colour of a row that is not a lesson: one for each kind of thing, so a day reads at a glance; things the family adds
// (a class, a sport, a game) take the colour of what they are
function kindClass(it) {
  if (it.kind === "event" || it.kind === "shelf") return "k-" + (evPic(it.title) || "event");
  return DAYKIND.has(it.kind) ? "k-" + it.kind : "r-" + it.who;
}
const DAYKIND = new Set(["prep", "warm", "refresh", "finish", "project", "exps", "paper", "todo", "mynote"]);
function tRow(it, date, focus) {
  const col = it.kind === "lesson" ? subjClass(it.s) : kindClass(it),
    [hh, ap] = it.anytime ? ["Any", "time"] : it.done && it.doneNoTime ? ["Done", ""] : clock(it.at).split(" ");
  if (it.kind === "brk" || it.kind === "rest")
    return `<div class="tr brk ${it.kind === "rest" ? "rest " + col : ""}"><span class="t num">${hh}<small>${ap}</small></span><span class="brkline">${esc(it.title)} · ${mins(it.dur / 60)}</span></div>`;
  const open = !!ui.open[it.id],
    missed = isMissed(it, date) && it !== focus,
    a = `data-id="${it.id}" data-date="${date}"`;
  const late = isMissed(it, date),
    tag =
      it === focus
        ? late
          ? `<span class="tag now">Pending</span>`
          : `<span class="tag now">${date === today && !it.anytime && it.at <= nowMin() && nowMin() < it.at + it.dur ? "Now" : "Up next"}</span>`
        : evPast(it, date)
          ? `<span class="tag miss">Did it happen?</span>`
          : snzd(it, date)
            ? `<span class="tag">Later today</span>`
            : missed
              ? `<span class="tag miss">Pending</span>`
              : "";
  const drag = date === today && !it.done && !it.anytime && DAYMOVE.has(it.kind),
    L = it.kind === "lesson" ? lessonLines(it) : null,
    mid = L
      ? `<div class="lmid"><div class="ltags"><span class="stag">${esc(SUBJ[it.s])}</span>${it.n ? `<span class="stag soft">Session ${sessionOf(it).n}${sessionOf(it).tot ? ` of ${sessionOf(it).tot}` : ""}</span>` : ""}${foundation(it.u) ? `<span class="stag soft">Foundation · Class ${foundation(it.u)}</span>` : ""}<span class="stag soft">${mins(it.dur / 60)}</span>${tag}</div><button class="m plain" data-act="topen" data-id="${it.id}" aria-expanded="${open}"><b>${esc(chT(it.u))}</b></button>${!open ? "" : it.done ? `<p class="lline"><b>Done</b> ${it.doneAt != null ? "at " + clock(it.doneAt) : "today"}</p>` : `${L.last ? `<p class="lline"><b>Last done</b> ${esc(L.last)}</p>` : ""}${L.next ? `<p class="lline"><b>Next up</b> ${esc(L.next)}</p>` : ""}`}</div>`
      : "";
  const upNext =
    (it === focus ? it.kind !== "lesson" || open : it.kind === "lesson" && open) && date === today && !it.done;
  return `<div class="tr ${col} ${it.done ? "done" : ""} ${it === focus ? "focus" : ""} ${missed ? "missed" : ""}" data-r="${esc(it.id)}"><span class="t num">${drag ? `<span class="dh" aria-label="Drag to change the order">⠿</span>` : ""}${hh}<small>${ap}</small></span><div class="tcard">${dayPic(it)}${mid}${L ? "" : `<button class="m plain" data-act="topen" data-id="${it.id}" aria-expanded="${open}"><b>${esc(it.kind === "lesson" ? chT(it.u) : it.title)}</b><span>${tag}${it.kind === "lesson" ? SUBJ[it.s] + " · " + (it.n ? `Session ${sessionOf(it).n}${sessionOf(it).tot ? " of " + sessionOf(it).tot : ""} · ` : "") : ""}${S.tl[date + "|" + it.id] === "skip" ? "skipped today" : S.tl[date + "|" + it.id] === "missed" ? "didn't happen" : it.skipped ? "skipped" : it.done && it.doneAt != null ? "done at " + clock(it.doneAt) : it.done && it.doneNoTime ? "done, time not recorded" : it.kind === "event" && it.ev ? evShort(it.ev) : it.kind === "exps" ? esc(it.sub) : esc(ROLE[it.who]) + " · " + mins(it.dur / 60)}</span></button>`}<button class="ck" data-act="tlcheck" ${a} aria-label="${it.done ? "Done" : "Mark done"}: ${esc(it.title)}">${icon("check")}</button>${upNext ? upNextActions(it, a, it === focus) : ""}${open ? `<div class="tdet">${itemDetail(it, date, upNext)}</div>` : ""}</div></div>`;
}
function timeline(date) {
  const items = dayPlan(date),
    f = focusOf(items, date);
  return items.length
    ? `<div class="tt compact">${items.map((i) => tRow(i, date, f)).join("")}</div>`
    : `<p class="note">Nothing planned for this day yet.</p>`;
}
const tomorrow = () => addDays(today, 1);
function nightItems() {
  const seen = new Set(),
    out = [];
  [...prepBlock(today, "pm"), ...prepBlock(tomorrow(), "am").filter((p) => p.lead === 0)].forEach((p) => {
    if (!seen.has(p.id)) {
      seen.add(p.id);
      out.push(p);
    }
  });
  return out;
}
const nightDue = () => {
  const its = nightItems();
  return (
    S.setup &&
    !(S.night || {})[today] &&
    nowMin() >= toMins(dayDefaults().eveAt) &&
    (its.length > 0 || dayPlan(tomorrow()).some((i) => i.kind === "lesson"))
  );
};
const dayPart = () => {
  const h = new Date().getHours();
  return h < 12 ? 0 : h < 17 ? 1 : 2;
};
const greetWord = () => ["Good morning", "Good afternoon", "Good evening"][dayPart()];
// Today's picture follows the time of day, all drawn by the founder: climbing the tree in the morning sun, the fruit tree with friends, dancing under the night star
const greetPic = () => `media/ui/greet-${dayPart() < 2 ? "day" : "night"}.jpg`;
function nightView() {
  const tm = tomorrow(),
    its = nightItems(),
    dn = its.filter((p) => S.prep[p.id]).length,
    tp = dayPlan(tm).filter(isTask),
    d = daySettings(tm),
    al = S.alarm || { on: false, time: "06:30" };
  setSheetTitle("Tomorrow · " + fmt(tm));
  return `<section class="card r-you tint"><div class="sech"><h3>Things to get ready</h3><span class="pill">${dn} of ${its.length}</span></div>${its.length ? `<div class="col" style="gap:0">${its.map((p) => `<div class="taskrow ${S.prep[p.id] ? "done" : ""}"><button class="ckb" data-act="prep" data-id="${p.id}" aria-label="Ready: ${esc(p.task)}">${icon("check")}</button><div><b>${esc(p.task)}</b><p class="xs muted">${SUBJ[p.x.subj]} · ${esc(p.x.u.title)} · from ${esc(p.where)}</p></div></div>`).join("")}</div>` : `<p class="note">Nothing to get ready tonight.</p>`}</section>
   <section class="card"><h3 class="fs5">Tomorrow's plan</h3>${tp.length ? tp.map((i) => `<div class="row sm ${i.kind === "lesson" ? subjClass(i.s) : "r-" + i.who}" style="flex-wrap:nowrap;font-weight:700"><span class="dotc"></span><span class="muted num" style="min-width:64px">${i.anytime ? "Any time" : clock(i.at)}</span><span>${esc(i.kind === "lesson" ? SUBJ[i.s] + ": " + i.u.title : i.title)}</span></div>`).join("") : `<p class="note">Nothing planned yet.</p>`}</section>
   <section class="card"><h3 class="fs5">Your morning</h3><div class="fgrid"><div class="field"><label for="nWake">I'll wake up at</label><input class="inp" id="nWake" type="time" value="${al.time}" data-alarm="time"></div><div class="field"><label for="nStart">Start learning with ${esc(S.child || "my child")} at</label><input class="inp" id="nStart" type="time" value="${d.start}" data-over="${tm}"></div></div>
     <label class="toggle" style="box-shadow:none;padding:0"><input type="checkbox" id="nAlarm" ${al.on ? "checked" : ""} data-alarm="on"><span><b class="h4">Wake-up alarm</b><br><span class="xs muted">Rings only while DeepKids is open on this phone. For a sure wake-up, also set your phone's alarm for ${clock(toMins(al.time))}.</span></span></label></section>
   <section class="card"><h3 class="fs5">Any other plans tomorrow?</h3>${quickAdd(tm)}</section>
   <button class="btn green" data-act="nightdone">${icon("check")}${(S.night || {})[today] ? "Tomorrow is ready" : "All set for tomorrow"}</button>`;
}
// Add by hand: pick what it is, fill in only what that kind needs, and it goes where it does its job
const ADDK = [
  ["class", "🏸", "Class", "Swimming, Science tuition, tabla"],
  ["interest", "💡", "Interest", "Dinosaurs, stitching, space"],
  ["todo", "✅", "To-do", "Buy chart paper"],
  ["outing", "🚌", "Outing or plan", "Zoo trip, cousin's wedding", "Outing"],
  ["did", "🧺", "Something they did", "Made rotis, planted beans", "They did"],
  ["went", "📍", "Place they went", "Planetarium, the beach", "Went to"],
  ["remind", "⏰", "Reminder", "Pay the tuition fees"],
  ["rest", "🍽️", "Rest or meal", "Lunch, nap, quiet time", "Rest, meal"],
  ["other", "🩺", "Appointment", "Dentist, parent-teacher meet"],
  ["have", "📚", "Something we own", "Microscope, Lego, Tinkle comics", "We own"],
];
const ADDJOB = {
  class: "It goes on the calendar every week. Mark it done on Today and the hours build up as a skill.",
  interest: "Kept for your child, linked to topics you can add to the plan. Not put on the calendar.",
  todo: "It shows on that day's list on Today.",
  outing: "It goes on the calendar. Afterwards DeepKids asks how it went and counts it as learning.",
  did: "Counted as learning: linked to the topics it teaches, in hours, in History and on the transcript.",
  went: "Counted as learning: linked to the topics it teaches, in hours, in History and on the transcript.",
  remind: "It shows on Today at that time.",
  rest: "A routine on the calendar. Lessons are planned around it.",
  other: "It goes on the calendar on that day, and lessons fit around it.",
  have: "It goes on your Home shelf, and shows up next to the lessons it fits. Separate several with commas.",
};
// the kind chosen in Add by hand, with who and how often it repeats (the kind's own default until changed)
function qaPick() {
  const kd = ui.qkind || "class",
    repeats = ["class", "remind", "rest"].includes(kd);
  return {
    kd,
    repeats,
    w: ui.qwho || (kd === "class" ? "kid" : kd === "remind" || kd === "other" ? "you" : "both"),
    r: repeats ? ui.qrep || (kd === "class" ? "pick" : kd === "rest" ? "daily" : "once") : "once",
  };
}
// keeps what was typed in Add by hand while a chip re-draws the form
function qaKeep(b) {
  const f = b.closest(".addbox");
  if (f) ui.qdraft = Object.fromEntries(["t", "s", "e", "d"].map((k) => [k, f.querySelector("#qa-" + k)?.value]));
}
// the kind chosen in the Plan screen's list: keep what was typed, show that kind's form
function qaSetKind(sel) {
  qaKeep(sel);
  ui.qkind = sel.value;
  ui.qrep = ui.qwho = null;
  ui.qdays = [];
  sfx("tap");
  render();
  if (sheet.open) renderSheet();
}
function quickAdd(date, one) {
  const Q = ui.qdraft || {},
    { kd, repeats, w, r } = qaPick(),
    K = ADDK.find((x) => x[0] === kd),
    days = ui.qdays || [],
    timed = ["class", "outing", "remind", "rest", "other"].includes(kd),
    dated = !["interest", "have"].includes(kd) && !(repeats && r !== "once"),
    life = kd === "did" || kd === "went";
  return `<div class="addbox">
   ${one ? "" : `<label class="sm" for="qkindSel"><b>What are you adding?</b></label><select class="inp" id="qkindSel">${ADDK.map(([k, e, n]) => `<option value="${k}"${kd === k ? " selected" : ""}>${e} ${n}</option>`).join("")}</select>`}
   <div class="addform"><label class="sm" for="qa-t"><b>${K[2]}</b></label><input class="inp" id="qa-t" maxlength="${kd === "have" ? 300 : 80}" value="${esc(Q.t || "")}" placeholder="${esc(K[3])}">
   ${
     timed
       ? `<div class="whos">${[
           ["kid", S.child ? esc(S.child) + "'s" : "Child's"],
           ["you", "Mine"],
           ["both", "Together"],
         ]
           .map(
             ([k, n]) => `<button type="button" aria-pressed="${w === k}" data-act="qwho" data-w="${k}">${n}</button>`,
           )
           .join("")}</div>`
       : ""
   }
   ${
     repeats
       ? `<div class="row chips">${Object.entries(QREP)
           .map(
             ([k, [n]]) =>
               `<button type="button" class="chip" aria-pressed="${r === k}" data-act="qrep" data-r="${k}">${n}</button>`,
           )
           .join(
             "",
           )}</div>${r === "pick" ? `<div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button type="button" aria-pressed="${days.includes(d)}" data-act="qday" data-d="${d}">${DAYN[d]}</button>`).join("")}</div>` : ""}`
       : ""
   }
   <div class="addrow">${dated ? `<label class="sm">${life ? "When" : "On"} <input class="inp" id="qa-d" type="date" value="${Q.d || date}" ${life ? `max="${today}"` : ""}></label>` : ""}${timed ? `<label class="sm">${kd === "remind" ? "At" : "From"} <input class="inp" id="qa-s" type="time" value="${Q.s || ""}"></label>${kd === "remind" ? "" : `<label class="sm">to <input class="inp" id="qa-e" type="time" value="${Q.e || ""}"></label>`}` : ""}${life ? `<label class="sm">How long <select class="inp" id="qa-m">${[0, 15, 30, 45, 60, 90, 120, 180].map((x) => `<option value="${x}" ${x === 30 ? "selected" : ""}>${x ? hmin(x) : "Not timed"}</option>`).join("")}</select></label>` : ""}</div>
   <button class="btn" data-act="qaddq">Add ${K[2].toLowerCase()}</button><p class="xs muted">${ADDJOB[kd]}</p></div></div>`;
}
// saves what Add by hand describes, each kind where it does its job
function quickSave(root) {
  const g = (q) => root?.querySelector(q)?.value || "",
    t = g("#qa-t").trim(),
    s = g("#qa-s"),
    e = g("#qa-e"),
    d = g("#qa-d") || today,
    { kd, w, r } = qaPick(),
    days = r === "pick" ? ui.qdays || [] : QREP[r][1] || [],
    id = newId(),
    no = (m) => (sfx("no"), toast(m));
  if (!t) return no("Write what it is first");
  if (kd === "interest") {
    const x = addInterest(t);
    if (x) openSheet({ mode: "interest", id: x.id });
    else toast(`${t} is already one of the interests`);
  } else if (kd === "have") {
    const L = invLocal(t);
    S.inv = [
      ...(S.inv || []),
      ...L.map((x) => ({
        id: newId(),
        name: x.name,
        cat: x.cat,
        note: "",
        from: "told",
      })),
    ];
    toast(L.length === 1 ? `${L[0].name} added to your Home shelf` : `${L.length} things added to your Home shelf`);
  } else if (kd === "did" || kd === "went") {
    ui.qdraft = null;
    lifeRecord({ kind: kd, title: t, date: d > today ? today : d, mins: +g("#qa-m") || 0 });
    clearIn("qa-t");
    return true;
  } else if (kd === "todo") {
    S.todos = [...(S.todos || []), { id, title: t, who: "you", date: d, note: "", done: false }];
    toast("To-do added for " + fmt(d));
  } else {
    if (r !== "once" && !s) return no("Add the time, for something that repeats");
    if (r === "pick" && !days.length) return no("Pick the days");
    const end = s ? (e && toMins(e) > toMins(s) ? e : clock24(toMins(s) + (kd === "remind" ? 15 : 60))) : null,
      title = kd === "remind" ? "⏰ " + t : t,
      kind = kd === "remind" ? "other" : kd;
    // the same thing twice is one thing: a weekly class, or one on the same day, with the same name and time
    const dup = (S.events || []).find(
      (x) =>
        x.title.toLowerCase() === title.toLowerCase() &&
        (x.start || "") === (s || "") &&
        (x.rep === "weekly" ? r !== "once" || x.days.includes(parse(d).getDay()) : r === "once" && x.date === d),
    );
    if (dup) return no(`${t} is already in your plan`);
    S.events = [
      ...(S.events || []),
      r === "once"
        ? { id, title, kind, who: w, start: s || null, end, rep: "once", date: d, days: [], from: today, note: "" }
        : { id, title, kind, who: w, start: s, end, rep: "weekly", days: [...days].sort(), from: today, note: "" },
    ];
    toast(
      r === "once"
        ? `${t}: ${fmt(d)}${s ? ", " + clock(toMins(s)) : ""}`
        : `${t}: ${days.length === 7 ? "every day" : days.map((x) => DAYN[x]).join(", ")}, ${clock(toMins(s))}`,
    );
  }
  sfx("ok");
  ui.qdays = [];
  ui.qdraft = null;
  commit();
  ["qa-t", "qa-s", "qa-e"].forEach(clearIn);
  return true;
}
// Add from Today: a sheet that first lists the kinds, then shows only the form of the one chosen
function qaddView() {
  const k = ui.sheet.kind;
  if (!k) {
    setSheetTitle("Add to today");
    return `<div class="addlist">${ADDK.map(([id, e, n, ex]) => `<button type="button" class="addpick" data-act="addkind" data-k="${id}"><span class="e">${e}</span><span class="m"><b>${n}</b><span class="xs muted">${ex}</span></span></button>`).join("")}</div>`;
  }
  setSheetTitle("Add " + ADDK.find((x) => x[0] === k)[2].toLowerCase());
  return `<button type="button" class="link sm" data-act="qback">‹ All kinds</button>${quickAdd(today, true)}`;
}
function parentView() {
  const p = S.parent || {},
    al = S.alarm || { on: false, time: "06:30" },
    d = dayDefaults();
  setSheetTitle("About you");
  return `<section class="card r-you tint" style="text-align:center;justify-items:center">${youBlob("bob", "happy", 'width="90" height="90"')}<h2 class="fs6">DeepKids is your planning partner</h2><p class="sm muted">It plans your mornings, evenings and the lessons in between. A few things about you help it plan better.</p></section>
   <section class="card"><div class="field"><label for="pName">What should we call you?</label><input class="inp" id="pName" maxlength="40" value="${esc(p.name || pname())}" placeholder="Your name"></div>
   <div class="fgrid"><div class="field"><label for="pWake">You usually wake up at</label><input class="inp" id="pWake" type="time" value="${al.time}"></div><div class="field"><label for="pPrep">Morning prep time</label><input class="inp" id="pPrep" type="time" value="${d.prepAt}"></div><div class="field"><label for="pStart">Learning starts at</label><input class="inp" id="pStart" type="time" value="${d.start}"></div><div class="field"><label for="pEve">Evening prep time</label><input class="inp" id="pEve" type="time" value="${d.eveAt}"></div></div>
   <label class="toggle" style="box-shadow:none;padding:0"><input type="checkbox" id="pAlarm" ${al.on ? "checked" : ""}><span><b class="h4">Wake-up alarm</b><br><span class="xs muted">Rings only while the app is open on this phone.</span></span></label>
   <div class="field"><span>Subjects you'd like more help teaching</span><div class="whos">${S.subjects.map((s) => `<button type="button" aria-pressed="${ui.phelp ? ui.phelp.has(s) : (p.help || []).includes(s)}" data-act="phelp" data-s="${s}">${SUBJ[s]}</button>`).join("")}</div></div>
   <div class="field"><label for="pLang">Languages spoken at home</label><input class="inp" id="pLang" maxlength="80" value="${esc(p.langs || "")}" placeholder="Tamil, English"></div>
   <button class="btn" data-act="psave">Save</button></section>`;
}
function offers() {
  return S.subjects
    .filter((s) => !ui.more[s])
    .map((s) => ({ s, nx: nextUp(s) }))
    .filter((x) => x.nx);
}
function offerList() {
  const L = offers();
  return L.length
    ? `<div class="col" style="gap:8px">${L.map(({ s, nx }) => `<div class="offer ${subjClass(s)}">${sblob(s)}<span style="min-width:0"><b class="h4">${esc(chT(nx.u))}</b><br><span class="xs muted">${SUBJ[s]} · ${pw(nx.u)} ${nx.n} of ${nx.tot}</span><br><span class="xs est">${estTxt(nx.u, nx.n, nx.tot)}</span></span><button class="btn sm" data-act="more" data-s="${s}">Start</button></div>`).join("")}</div>`
    : `<p class="sm muted">Everything planned is done. Explore anything you like.</p>`;
}
/* The first week: one small thing a day, so a new family meets the app a piece at a time.
   [id, title, what to do, the "Show me" button's attributes, done already without a tick] */
const WEEK1 = [
  [
    "lesson",
    "Do one lesson together",
    "Pick the first lesson on today's list and do it with your child. Tick it when you finish.",
    "",
    () => S.log.length > 0,
  ],
  [
    "unit",
    "Try one experiment",
    "Open today's science topic and do its experiment with things from your kitchen. Most take 15 minutes.",
    'data-act="wk1exp"',
    () => Object.keys(fxSt().time).length > 0,
  ],
  [
    "week",
    "Tell DeepKids your week",
    "Type or say your classes, outings and chores, like “Swimming Tue and Thu 5 pm”. Lessons fit around them.",
    'data-act="gotab" data-tab="week" data-seg="days" data-focus="dumpText"',
    () => S.events.length > 0,
  ],
  [
    "print",
    "Print one worksheet",
    "Print a worksheet for one of your lessons. Ten minutes at the table, away from the screen.",
    'data-act="wk1ws"',
  ],
  [
    "iam",
    "Ask the Guru a “why”",
    "Children ask one every day. Tap IAm in the corner and ask it together, then try the answer out.",
    'data-act="wk1iam"',
  ],
  [
    "photo",
    "Save your child's work",
    "Take a photo of a drawing, a model or a worksheet. It goes into Photos and files in Progress.",
    'data-act="uploads"',
  ],
  [
    "journey",
    "See how far you've come",
    "Open Progress: what's done, and how it matches the board. One week in!",
    'data-act="gotab" data-tab="journey"',
  ],
];
const wk1Done = ([id, , , , auto]) => !!(S.wk1?.done?.[id] || auto?.());
// the lessons a first-week step can open: today's, then what's next in each subject
const wk1Lessons = () => [
  ...dayPlan(today)
    .filter((i) => i.kind === "lesson")
    .map((i) => i.u),
  ...offers().map((o) => o.nx.u),
];
// the guide's lesson, experiment and printable come from the family's own track: on the DeepKids track a DeepKids unit
// (today's, else the first one), on a board track their board's lessons, and a DeepKids unit only when one is in today's plan
const wk1Unit = () =>
  wk1Lessons().find((u) => u.board === "unit") ||
  (onDkTrack() ? unitBy("unit|" + Object.values(DATA.units || {}).sort((a, b) => a.order - b.order)[0]?.id) : null);
// Day 2: an experiment opens at once. DeepKids track: the first experiment of a DeepKids unit. Board track: the
// experiment step of today's science lesson from their own book
function wk1Experiment() {
  const sci = dayPlan(today).filter((i) => i.kind === "lesson" && i.u.subj === "sci"),
    it = sci.find((i) => !i.done) || sci[0],
    u =
      it?.u.board === "unit"
        ? it.u
        : onDkTrack()
          ? wk1Lessons().find((x) => x.board === "unit" && x.subj === "sci") || wk1Unit()
          : null;
  if (u) return fxOpenExperiment(u.c.unit);
  if (it) return playItem(it, true);
  tab = "library";
  ui.lt = "topics";
  render();
}
// Day 1 starts a lesson from the card: a DeepKids unit (named by its subject), or today's first lesson, or the next one
function wk1Lesson(d0) {
  const U = wk1Unit();
  if (U)
    return [
      `Start with ${/^[aeiou]/i.test(SUBJ[U.subj]) ? "an" : "a"} ${SUBJ[U.subj].toLowerCase()} unit together: “${chT(U)}”. It opens right here.`,
      `<button class="btn sm" data-act="wk1unit">${icon("play")}Start the unit</button>`,
    ];
  const L = dayPlan(today).find((i) => i.kind === "lesson" && !i.done),
    o = !L && offers()[0];
  if (L)
    return [
      `Today's first lesson is “${chT(L.u)}”. Start it here and do it with your child.`,
      `<button class="btn sm" data-act="play" data-id="${L.id}">${icon("play")}Start the lesson</button>`,
    ];
  if (o)
    return [
      `No lesson is planned for today. If you like, start the next one now: “${chT(o.nx.u)}”.`,
      `<button class="btn sm" data-act="more" data-s="${o.s}">${icon("play")}Start it now</button>`,
    ];
  return [d0, ""];
}
function firstWeekCard() {
  if (!S.setup || S.wk1?.off) return "";
  // the guide lives for the family's first seven days and opens on that day's step; the dots and arrows look back or ahead
  if (!S.wk1?.start) S.wk1 = { ...(S.wk1 || {}), start: today }; // families set up before the guide had a start day begin today
  const k = Math.round((parse(today) - parse(S.wk1.start)) / 864e5);
  if (k < 0 || k > 6) return "";
  const v = ui.wk1at ?? k,
    [id, t, d0, go] = WEEK1[v],
    done = wk1Done(WEEK1[v]),
    [d, show] = id === "lesson" ? wk1Lesson(d0) : [d0, go ? `<button class="btn sm" ${go}>Show me</button>` : ""],
    step = (i, ic, label) =>
      `<button type="button" class="wk1arr" data-act="wk1go" data-i="${i}" aria-label="${label}" ${i < 0 || i > 6 ? "disabled" : ""}>${icon(ic)}</button>`,
    head = (n) =>
      `<div class="wk1h"><span class="eyebrow">Your first week · Day ${n + 1} of 7</span><span class="wk1dots">${step(n - 1, "back", "Day before")}${WEEK1.map((s, i) => `<button type="button" data-act="wk1go" data-i="${i}" class="${wk1Done(s) ? "on" : ""} ${i === n ? "cur" : ""}" aria-label="Day ${i + 1}: ${esc(s[1])}" ${i === n ? 'aria-current="step"' : ""}></button>`).join("")}${step(n + 1, "next", "Day after")}</span></div>`;
  return `<section class="card wk1">${head(v)}<div class="row wk1t">${blob("var(--sun)", 6 + v, done ? "happy" : "wow", "nb", 'width="40" height="40"')}<div><h3>${t}</h3><p class="sm">${d}</p></div></div>
   <div class="row">${show}${done ? `<span class="wk1ok">${icon("check")} Done</span>` : `<button class="btn soft sm" data-act="wk1done" data-k="${id}">${icon("check")} Done</button>`}<button class="link xs" data-act="wk1off">Hide this guide</button></div></section>`;
}
// search at the top of Today: a topic in, the units we have out, each one to do now, tomorrow or later
function findBar() {
  const q = (ui.fq || "").trim(),
    hits = q ? topicHits(q).slice(0, 6) : [],
    mine = q ? liveHits(q) : [];
  return `<section class="sec findbar"><div class="row nowrap"><input class="inp" id="fq" placeholder="What shall we learn? volcanoes, fractions, Akbar…" value="${esc(ui.fq || "")}" maxlength="80"><button class="btn sm" data-act="ffind">${q ? "Clear" : "Find"}</button></div>${
    q ? mine.map(liveRow).join("") + hits.map(findRow).join("") + (hits.length || mine.length ? "" : liveCard(q)) : ""
  }</section>`;
}
function viewToday() {
  const items = dayPlan(today),
    real = items.filter(isTask),
    dn = real.filter((i) => i.done).length,
    f = focusOf(items, today);
  const lessons = real.filter((i) => i.kind === "lesson"),
    lessonsDone = lessons.length > 0 && lessons.every((i) => i.done);
  // the greeting says what day is on screen: today, or the day being looked at (its date, and what is planned or done)
  const other = ui.tday && ui.tday !== today ? ui.tday : null,
    shown = other ? dayPlan(other).filter(isTask) : real,
    shownDone = shown.filter((i) => i.done).length;
  let h = todayHero([
    ...(S.child ? [esc(S.child) + "'s day"] : []),
    shortDate(other),
    shown.length
      ? other > today
        ? `${shown.length} planned`
        : `${shownDone} of ${shown.length} done`
      : "nothing planned",
  ]);
  if (S.setup && !S.parent?.saved && !S.parent?.name)
    h += `<button class="nudge" data-act="parent">${youBlob("", "happy", 'width="36" height="36"')}<span>${pname() ? "Set your wake-up and prep times" : "Tell us your name and wake-up time"}</span>${icon("next")}</button>`;
  if (ui.tday && ui.tday !== today) return h + otherDay(ui.tday);
  h += findBar() + readyCard();
  // the first-week guide on top, then what to do next, then the day as a list; the week's numbers sit below it
  h += `<div class="todaygrid">${firstWeekCard()}<section class="sec cal">${pastEvCard(real)}${nudgeCard()}${calHead(today)}`;
  if (lessonsDone || !real.length)
    h += `<section class="donecard">${blob("var(--sun)", 4, "happy", "mascot bob")}<h2>${lessons.length ? "Lessons done! Keep going?" : "Want to start something?"}</h2>${offerList()}</section>`;
  if (real.length) h += `<div class="tt compact daydrag">${real.map((i) => tRow(i, today, f)).join("")}</div>`;
  h += `</section>${real.some((i) => !i.done) ? "" : fxTodayTop(!window.FXANIMED)}`; // "Continue learning" only comes once everything planned is done
  window.FXANIMED = 1;
  h += `<button class="morebtn" data-act="moresheet">${icon("grid")}<span>More for today</span><span class="xs muted">quiz, photos, jokes, games, your reading</span></button></div>`;
  return h;
}
function fxTodayTop(animate) {
  const units = Object.keys(DATA.units || {}).map((id) => ({
    id,
    st: fxUnitSt("unit|" + id),
    t: Object.values(fxSt().time[id] || {}).reduce((a, b) => a + b, 0),
  }));
  const going = units.filter((x) => x.st === "learning").sort((a, b) => b.t - a.t);
  const c = going[0];
  let cont = "";
  if (c) {
    const I = DATA.units[c.id],
      X = fxStates(c.id),
      pct = Math.round((100 * X.filter((z) => z === "done").length) / Math.max(1, X.length));
    cont = `<button class="fxcont" data-act="fxopen" data-u="${esc(c.id)}"><img src="${esc(unitPic(c.id))}" alt=""><span><span class="xs muted">Continue learning</span><b>${esc(I.title)}</b><span class="fxbar"><i style="width:${pct}%"></i></span><span class="xs muted">${pct}% done</span></span></button>`;
  }
  const L = dayPlan(today).filter((x) => x.kind === "lesson"),
    pic = !L.length
      ? ["empty-rest", "No lessons today. Rest, play outside, wonder about something."]
      : L.every((x) => x.done)
        ? ["empty-done", "All of today's lessons are done. Well learned!"]
        : null;
  const em = pic ? `<div class="fxempty"><img src="media/ui/${pic[0]}.jpg" alt=""><p>${pic[1]}</p></div>` : "";
  return em || cont ? `<section class="sec fxtoday${animate ? " fxanim" : ""}">${em}${cont}</section>` : "";
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  ffind() {
    sfx("tap");
    if (ui.fq) {
      ui.fq = "";
      render();
    } else findTopic((document.getElementById("fq")?.value || "").trim());
  },
  topen(b, e, a, k) {
    const id = b.dataset.id,
      cur = !!ui.open[id];
    ui.open[id] = !cur;
    sfx(cur ? "tap" : "flip");
    render();
  },
  play(b, e, a, k) {
    const it = findItem(b.dataset.id);
    if (it) {
      sfx("flip");
      playItem(it);
    }
  },
  more(b, e, a, k) {
    const s = b.dataset.s;
    ui.more[s] = true;
    sfx("tick");
    _sess = null;
    const it = dayPlan(today).find((i) => i.kind === "lesson" && i.s === s && !i.done);
    render();
    if (it) playItem(it);
  },
  less(b, e, a, k) {
    ui.more[b.dataset.s] = false;
    sfx("flip");
    toast("Okay, the extra lesson is hidden for today. You can bring it back with More for today.", 4500);
    render();
  },
  skip(b, e, a, k) {
    S.skips[today + "|" + b.dataset.s] = true;
    sfx("flip");
    toast("Moved to the next lesson day");
    commit();
  },
  swap(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "swap", s: b.dataset.s });
  },
  tday(b, e, a, k) {
    // the day changes in place: the day header stays where it was on the screen, only the list below it changes
    const d = b.dataset.d,
      top = document.querySelector(".calhead")?.getBoundingClientRect().top;
    ui.tday = d === "0" ? null : addDays(ui.tday || today, +d);
    if (ui.tday === today) ui.tday = null;
    sfx("tap");
    render();
    const el = document.querySelector(".calhead");
    if (el && top != null) scrollBy(0, el.getBoundingClientRect().top - top);
  },
  quickday(b, e, a, k) {
    navPush();
    ui.pday = b.dataset.d;
    ui.pv = "day";
    tab = "week";
    render();
    scrollTo(0, 0);
  },
  moresheet(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "more" });
  },
  plsheet(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "pl", p: b.dataset.p });
  },
  learn(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "learn" });
  },
  quickplan(b, e, a, k) {
    tab = "week";
    render();
    scrollTo(0, 0);
  },
  free(b, e, a, k) {
    openPicker();
  },
  games(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "games" });
  },
  night(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "night" });
  },
  nightdone(b, e, a, k) {
    S.night = { ...(S.night || {}), [today]: 1 };
    sfx("win");
    toast("All set. Sleep well!");
    sheet.close();
    commit();
  },
  parent(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "parent" });
  },
  phelp(b, e, a, k) {
    ui.phelp = ui.phelp || new Set((S.parent || {}).help || []);
    ui.phelp.has(b.dataset.s) ? ui.phelp.delete(b.dataset.s) : ui.phelp.add(b.dataset.s);
    b.setAttribute("aria-pressed", ui.phelp.has(b.dataset.s));
    sfx("tap");
  },
  psave(b, e, a, k) {
    const g = (id) => document.getElementById(id).value;
    S.parent = {
      ...(S.parent || {}),
      name: g("pName").trim(),
      langs: g("pLang").trim(),
      help: [...(ui.phelp || new Set((S.parent || {}).help || []))],
      saved: Date.now(),
    };
    ui.phelp = null;
    S.alarm = { on: document.getElementById("pAlarm").checked, time: g("pWake") || "06:30" };
    S.day = {
      ...dayDefaults(),
      prepAt: g("pPrep") || dayDefaults().prepAt,
      start: g("pStart") || dayDefaults().start,
      eveAt: g("pEve") || dayDefaults().eveAt,
    };
    sfx("win");
    S.updatedAt = Date.now();
    sheet.close();
    render();
    saveNow().then((ok) =>
      toast(
        ok
          ? S.parent.name
            ? "Saved. Hi, " + S.parent.name + "!"
            : "Saved to your account"
          : store
            ? "Couldn't reach your account. Saved on this phone; it will retry."
            : "Saved",
      ),
    );
  },
  quick(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "qadd" });
  },
  addkind(b, e, a, k) {
    ui.qkind = b.dataset.k;
    ui.qrep = ui.qwho = null;
    ui.qdays = [];
    ui.qdraft = null;
    ui.sheet.kind = b.dataset.k;
    sfx("tap");
    renderSheet(true);
  },
  qback(b, e, a, k) {
    ui.sheet.kind = null;
    sfx("tap");
    renderSheet(true);
  },
  qwho(b, e, a, k) {
    ui.qwho = b.dataset.w;
    b.parentElement.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b));
    sfx("tap");
  },
  qaddq(b, e, a, k) {
    const ok = quickSave(b.closest(".addbox"));
    if (ok && ui.sheet?.mode === "qadd") sheet.close();
    if (ok && ui.askOpen) {
      S.asked = { ...(S.asked || {}), [ui.askOpen]: 1 };
      ui.askOpen = null;
      commit();
    }
  },
  qrep(b, e, a, k) {
    qaKeep(b);
    ui.qrep = b.dataset.r;
    sfx("tap");
    render();
    if (sheet.open) renderSheet();
  },
  qday(b, e, a, k) {
    qaKeep(b);
    const d = +b.dataset.d,
      days = ui.qdays || [];
    ui.qdays = days.includes(d) ? days.filter((x) => x !== d) : [...days, d];
    sfx("tap");
    render();
    if (sheet.open) renderSheet();
  },
  todomove(b, e, a, k) {
    const x = (S.todos || []).find((z) => z.id === b.dataset.t);
    if (x) {
      x.date = tomorrow();
      sfx("flip");
      toast("Moved to tomorrow");
      commit();
    }
  },
  tlcheck(b, e, a, k) {
    const date = b.dataset.date,
      it = dayPlan(date).find((i) => i.id === b.dataset.id);
    if (!it) return;
    if (it.kind === "event" && evGate(it, date)) return;
    if (["lesson", "warm", "refresh"].includes(it.kind) && !it.done) {
      openSheet({ mode: "iopts", date, id: it.id });
      return;
    }
    if (it.kind === "prep") {
      const all = it.prep.every((p) => S.prep[p.id]);
      it.prep.forEach((p) => {
        if (all) delete S.prep[p.id];
        else S.prep[p.id] = today;
      });
      sfx(all ? "flip" : "ok");
    } else if (it.kind === "exps") {
      S.exps
        .filter((x) => !x.closed && x.start <= date)
        .forEach((x) => {
          if (!x.checks.includes(today)) x.checks.push(today);
        });
      fxOngoing(date).forEach((x) => fxTick(x.key));
      sfx("ok");
    } else if (it.kind === "lesson") {
      if (it.done) {
        toast("Already done today");
        return;
      }
      if (date !== today) {
        openSheet({ mode: "chapter", k: it.u.k });
        return;
      }
      return playItem(it);
    } else if (it.kind === "todo") {
      const x = it.td;
      if (x.done && x.doneOn === date) {
        x.done = false;
        delete x.doneOn;
        sfx("flip");
      } else {
        x.done = true;
        x.doneOn = date;
        sfx("ok");
      }
    } else {
      const key = date + "|" + it.id;
      if (S.tl[key]) delete S.tl[key];
      else {
        S.tl[key] = Date.now();
        sfx("ok");
      }
    }
    commit();
  },
  tlopen(b, e, a, k) {
    const date = b.dataset.date,
      it = dayPlan(date).find((i) => i.id === b.dataset.id);
    if (!it) return;
    sfx("tap");
    if (it.kind === "prep") return openSheet({ mode: "prep", date, when: it.id });
    if (it.kind === "lesson") return it.done ? openSheet({ mode: "chapter", k: it.u.k }) : playItem(it);
    if (it.kind === "warm") return openSheet({ mode: "games" });
  },
  prep(b, e, a, k) {
    const id = b.dataset.id;
    if (S.prep[id]) delete S.prep[id];
    else {
      S.prep[id] = today;
      sfx("tick");
    }
    commit();
  },
  delev(b, e, a, k) {
    const ev = (S.events || []).find((x) => x.id === b.dataset.e);
    if (ev?.rep === "weekly" && !confirm(`Stop ${ev.title} for good? It will no longer show on any day.`)) return;
    S.events = (S.events || []).filter((x) => x.id !== b.dataset.e);
    sfx("flip");
    toast(ev ? `Removed ${ev.title}` : "Removed");
    commit();
  },
  refresh(b, e, a, k) {
    sfx("flip");
    const date = b.dataset.date || today;
    // today's refresher is built first (a DeepKids unit's questions are loaded), then it opens with its first question
    if (date === today) rfBuild(date).then(() => openSheet({ mode: "refresh", date }));
    else openSheet({ mode: "refresh", date });
  },
  uploads(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "uploads" });
  },
  iopts(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "iopts", date: b.dataset.date, id: b.dataset.id });
  },
  evmiss(b, e, a, k) {
    const date = b.dataset.date,
      id = b.dataset.id;
    S.evlog = { ...(S.evlog || {}), [date + "|" + id]: { went: false, at: Date.now() } };
    S.tl[date + "|e-" + id] = "missed";
    sfx("flip");
    toast("Noted: didn't happen");
    commit();
  },
  wk1done(b, e, a, k) {
    S.wk1 = { ...(S.wk1 || {}), done: { ...(S.wk1?.done || {}), [b.dataset.k]: today } };
    ui.wk1at = null;
    sfx("win");
    toast(
      WEEK1.every(wk1Done)
        ? "Your first week is done. Well done, both of you!"
        : "Lovely. The next one is waiting for tomorrow.",
    );
    commit();
  },
  wk1go(b, e, a, k) {
    ui.wk1at = +b.dataset.i;
    sfx("flip");
    render();
  },
  wk1exp(b, e, a, k) {
    wk1Experiment();
  },
  wk1unit(b, e, a, k) {
    fxOpen(wk1Unit().c.unit);
  },
  wk1ws(b, e, a, k) {
    // the first lesson with something to print: a DeepKids unit opens at its first worksheet, a DeepKids
    // lesson at its own worksheet, a board chapter at its topic's worksheets
    const u = wk1Unit() || wk1Lessons().find((x) => x.c?.p?.worksheets?.length || wsOf(x).length);
    if (u?.board === "unit")
      fxOpen(u.c.unit).then(() => {
        const i = (FXALL?.sections || []).findIndex((x) => x.id.startsWith("ws-"));
        if (i >= 0) fxGo(i, 0);
      });
    else if (u?.c?.p?.worksheets?.length) openSheet({ mode: "ws", k: u.k, w: u.c.p.worksheets[0].id });
    else if (u) openSheet({ mode: "wsv", k: u.k, i: 0 });
    else {
      tab = "library";
      ui.lt = "science";
      render();
    }
  },
  wk1iam(b, e, a, k) {
    document.getElementById("fxFab")?.click();
  },
  wk1off(b, e, a, k) {
    S.wk1 = { ...(S.wk1 || {}), off: true };
    sfx("flip");
    toast("Hidden. You can find every feature from the menu.");
    commit();
  },
  gotab(b, e, a, k) {
    navPush();
    if (b.dataset.qs) {
      ui.qs = b.dataset.qs;
      ui.tq = "les";
    }
    const dl = document.getElementById("sheet");
    if (dl?.open) {
      ui.sheet = null;
      dl.close();
    }
    tab = b.dataset.tab;
    if (b.dataset.seg) ui.seg = { ...(ui.seg || {}), [tab]: b.dataset.seg };
    sfx("flip");
    render();
    scrollTo(0, 0);
    // a "Show me" can point at one box on that screen
    const f = b.dataset.focus && document.getElementById(b.dataset.focus);
    if (f) {
      f.scrollIntoView({ block: "center" });
      f.focus({ preventScroll: true });
    }
  },
  tofinish(b, e, a, k) {
    navPush();
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "finish" };
    sfx("flip");
    render();
    scrollTo(0, 0);
  },
  check(b, e, a, k) {
    const x = S.exps.find((x) => x.id === b.dataset.e);
    if (b.dataset.key) {
      fxTick(b.dataset.key);
      sfx("ok");
      toast("Checked for today ✓");
      commit();
    } else if (x && !x.checks.includes(today)) {
      x.checks.push(today);
      sfx("ok");
      toast("Checked for today ✓");
      commit();
    }
  },
  addexp(b, e, a, k) {
    const v = document.getElementById("newExp").value.trim();
    if (v) {
      addExp(v, "Our own experiment");
      sfx("ok");
      toast("Added to your experiments");
      commit();
      clearIn("newExp");
    }
  },
});

/* Plan: Calendar, Up next, To finish, Shopping, Refresher, Plan settings, and the work lists behind them */
/* Day times: a usual routine, changes for a weekday, and changes for one date */
const DTF = [
  ["prepAt", "Morning prep", "time"],
  ["start", "Lessons start", "time"],
  ["brk", "Break between", "sel", [0, 10, 15, 20, 30]],
  ["lunch", "Lunch at", "time"],
  ["lunchMin", "Lunch length", "sel", [20, 30, 45, 60, 90]],
  ["endAt", "Learning ends by", "time"],
  ["eveAt", "Evening prep", "time"],
];
// does the busiest day fit? Its study time (the lessons and the 15-minute warm-up) against the day, once lunch and a break after
// each subject are taken out. The refresher has no planned time, so it is not counted.
function dayFit() {
  const d = dayDefaults(),
    worst = [0, 1, 2, 3, 4, 5, 6]
      .map((w) => {
        const L = S.subjects.filter((s) => (daysOf(s) || []).includes(w)),
          lesson = L.reduce((a, s) => a + hpdOf(s) * 60, 0);
        return { w, n: L.length, need: lesson + 15 };
      })
      .sort((a, b) => b.need - a.need)[0];
  return { have: toMins(d.endAt) - toMins(d.start) - +d.lunchMin - (worst?.n || 0) * +d.brk, ...worst };
}
const hmTxt = (m) => (m >= 60 ? Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " min" : "") : m + " min");
function dayFitNote() {
  const f = dayFit();
  if (!f.n || f.need <= f.have) return "";
  return `<div class="needai"><span class="lk">⏰</span><div><b>The day is too short for this plan.</b><p class="sm">On ${DAYFULL[f.w]}s, ${f.n} subject${f.n > 1 ? "s" : ""} and the warm-up make ${hmTxt(f.need)} of study. Your day runs ${dayDefaults().start} to ${dayDefaults().endAt}; after lunch and breaks that leaves ${hmTxt(Math.max(0, f.have))}. Shorten the time for some subjects, spread them over more days, or end the day later.</p></div></div>`;
}
function dayTimesCard() {
  const sc = ui.dts || "all",
    isD = sc.startsWith("d:"),
    dt = isD ? sc.slice(2) : "",
    wd = sc[0] === "w" ? +sc.slice(1) : null,
    base = dayDefaults(),
    ov = sc === "all" ? {} : wd != null ? (S.dayW || {})[wd] || {} : (S.dayOver || {})[dt] || {},
    cur = sc === "all" ? base : wd != null ? { ...base, ...ov } : daySettings(dt);
  const field = ([f, l, ty, opts]) => {
    const changed = sc !== "all" && ov[f] != null;
    return `<div class="field"><label>${l}${changed ? " ✱" : ""}</label>${ty === "time" ? `<input class="inp" type="time" data-dt="${f}" value="${cur[f]}">` : `<select class="inp" data-dt="${f}">${opts.map((x) => `<option value="${x}" ${+cur[f] === x ? "selected" : ""}>${x} min</option>`).join("")}</select>`}</div>`;
  };
  const n = Object.keys(ov).length;
  return `<section class="sec"><div class="sech"><h3>Day times</h3><span class="xs muted">Your usual day, and changes for some days</span></div>
   <div class="row chips"><button class="chip" aria-pressed="${sc === "all"}" data-act="dts" data-s="all">Usual</button>${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button class="chip" aria-pressed="${wd === d}" data-act="dts" data-s="w${d}">${DAYN[d]}${Object.keys((S.dayW || {})[d] || {}).length ? " ✱" : ""}</button>`).join("")}<label class="chip pointer" aria-pressed="${isD}">📅 ${isD ? esc(fmt(dt)) : "A date"}<input type="date" id="dtDate" value="${dt || today}" class="unseen"></label></div>
   <div class="card"><p class="xs muted">${sc === "all" ? "Your usual times, every day." : wd != null ? `Every ${DAYFULL[wd]}. Change only what's different; the rest stays as usual.` : `Only on ${esc(fmt(dt))}. This beats the usual and the weekday times.`}</p>
    <div class="fgrid">${DTF.map(field).join("")}</div>${sc === "all" ? fxWeekRow() : ""}${n ? `<button class="link xs self-start" data-act="dtreset">Back to usual times${wd != null ? " for " + DAYN[wd] : isD ? " for this date" : ""} (${n} changed)</button>` : ""}</div>
   ${
     Object.keys(S.dayOver || {}).filter((d) => d >= today && Object.keys(S.dayOver[d]).length).length
       ? `<p class="xs muted">Dates with their own times: ${Object.keys(S.dayOver)
           .filter((d) => d >= today && Object.keys(S.dayOver[d]).length)
           .sort()
           .map((d) => `<button class="link xs" data-act="dts" data-s="d:${d}">${esc(fmt(d))}</button>`)
           .join(", ")}</p>`
       : ""
   }</section>`;
}
/* add by hand: what kind, whose, when, and how it repeats */
const QREP = {
  once: ["Once", null],
  daily: ["Every day", [0, 1, 2, 3, 4, 5, 6]],
  wk: ["Weekdays", [1, 2, 3, 4, 5]],
  we: ["Weekends", [0, 6]],
  pick: ["Pick days", null],
};
/* Queued is a flag on top of an item's own state, so an item can be Pending + Queued, Not started + Queued, Ongoing + Queued */
const isQ = (u, id) => {
  const w = weekSt()[u.k + "|" + id];
  return !!(w && (w.q || w.st === "planned"));
};
const stPills = (x) =>
  `<span class="pill st-${x.st === "going" ? "going" : x.pend ? "new" : "none"}" style="font-size:var(--fs-1)">${x.st === "going" ? "Started" : x.pend ? "Not tried yet" : "Not started"}</span>${x.q ? ` <span class="pill st-queued" style="font-size:var(--fs-1)">Queued</span>` : ""}`;
function unQueue(ty, key) {
  const W = weekSt(),
    w = W[key];
  if (w) {
    delete w.q;
    delete w.planned;
    if (w.st === "planned") delete w.st;
  }
  workQueue()[ty] = (workQueue()[ty] || []).filter((x) => x !== ty + ":" + key);
}
const qCtl = (ty, u, id, st) => {
  if (st === "done" || st === "skip") return "";
  const r = ty + ":" + u.k + "|" + id;
  return isQ(u, id)
    ? `<button class="link xs" data-act="qx" data-ty="${ty}" data-r="${esc(r)}">Take out of the queue</button>`
    : qPick(ty, u.subj, r, "+ Queue", "btn xs soft");
};
const qTag = (ty, u, id, st) => {
  if (st === "done" || st === "skip" || !isQ(u, id)) return "";
  const r = ty + ":" + u.k + "|" + id,
    n = wqList(ty).findIndex((x) => x.ref === r) + 1;
  return ` <span class="pill st-queued" style="font-size:var(--fs-1)">Queued${n ? " · no. " + n : ""}</span>`;
};
/* Every worksheet, experiment, activity, project and quiz has its own state, whatever state its lesson is in:
   none (not started) · queued · going (ongoing) · done (completed) · skip (not doing) */
const ISTATE = { none: "Not started", queued: "Queued", going: "Ongoing", done: "Completed", skip: "Not doing" };
function itemState(ty, u, id) {
  const W = weekSt(),
    w = W[u.k + "|" + id],
    st = w?.st === "planned" ? null : w?.st;
  if (st === "skip") return "skip";
  if (ty === "ws") {
    const P = u.c?.p,
      x = (P?.worksheets || []).find((z) => z.id === id),
      k2 = u.k + "#" + id;
    if (taskDone(k2, "ws") || st === "done") return "done";
    if ((x && wsCount(k2, x.sections).ans > 0) || st === "started") return "going";
    return "none";
  }
  if (ty === "qz") {
    const n = +id.slice(1),
      Q = quizQ(u, n),
      a = Object.keys(S.quiz?.[u.k + "|" + n] || {}).length;
    if ((Q.length && a >= Q.length) || st === "done") return "done";
    if (a > 0 || st === "started") return "going";
    return "none";
  }
  if (taskDone(u.k, id) || st === "done" || stepTicked(u, id)) return "done";
  if (st === "started") return "going";
  if (ty === "proj") {
    const R = refParts(u, id),
      dn = done(u.k);
    if (R.length && R[0] <= dn && rank[statusOf(u.k)] < 2) return "going";
  }
  return "none";
}
/* the state line shown on a worksheet or quiz wherever it appears */
function stateCtl(ty, u, id) {
  const s = itemState(ty, u, id),
    cls = { going: "started", done: "done", skip: "skip" }[s] || "",
    reached = (() => {
      const P = u.c?.p;
      if (!P) return false;
      const dn = rank[statusOf(u.k)] >= 2 ? P.days.length : done(u.k);
      if (ty === "qz") return +id.slice(1) <= dn;
      const w = (P.worksheets || []).find((z) => z.id === id);
      return (w?.day || 99) <= dn;
    })();
  const lab = s === "none" && reached ? "Pending" : ISTATE[s],
    b = (to, l) =>
      `<button class="link xs" data-act="ist" data-ty="${ty}" data-k="${u.k}" data-id="${id}" data-to="${to}">${l}</button>`;
  return `<div class="wkctl ${cls}"><span class="xs"><b>${lab}${s === "done" ? " ✓" : ""}</b>${qTag(ty, u, id, s)}</span><div class="row" style="gap:8px;flex-wrap:wrap">${qCtl(ty, u, id, s)}${s === "none" && ui.qpick !== ty + ":" + u.k + "|" + id ? b("skip", "Not doing this") : s === "skip" ? b("none", "Undo") : s === "done" && ty === "ws" ? b("undo", "Undo finished") : ""}</div></div>`;
}
// a settings block that stays closed until it is opened: a card with a line on what is inside, and an arrow
const planFold = (title, note, html) =>
  `<details class="card planfold"><summary><span><b>${title}</b><span class="xs muted">${note}</span></span>${icon("next")}</summary>${html}</details>`;
// which track the family chose, and the way to change it
function trackCard() {
  const b = S.board;
  return `<section class="sec"><div class="sech"><h3>Your track</h3></div><div class="card"><b>${
    b === "combined" || b === "waldorf"
      ? BOARDN[b]
      : "Board track · " +
        (boardsOn()
          .map((x) => BOARDN[x])
          .filter(Boolean)
          .join(", ") || BOARDN[b])
  }</b><p class="xs muted">${TRACK_SAY[b === "combined" || b === "waldorf" ? b : "board"]}</p>${bandNote(boardsOn())}<button class="btn soft sm self-start" data-act="redo">Change track or subjects</button></div></section>`;
}
function subjCard() {
  return `<section class="sec"><div class="sech"><h3>Subjects</h3><span class="xs muted">Tap to add or leave out</span></div><div class="row chips">${visSubj(
    S.board,
  )
    .map(
      (k) =>
        `<button class="chip ${subjClass(k)}${subjOpen(S.board, boardsOn(), k) ? "" : " locked"}" aria-pressed="${S.subjects.includes(k)}"${subjOpen(S.board, boardsOn(), k) ? ` data-act="subtog" data-s="${k}"` : " disabled"}>${S.subjects.includes(k) ? "✓ " : "+ "}${SUBJ[k]}${S.board === "waldorf" ? "" : ` <small>· ${subjState(S.board, boardsOn(), k)[0]}</small>`}</button>`,
    )
    .join(
      "",
    )}</div></section>${S.board === "waldorf" ? `<button class="menurow" data-act="wfguide">${blob("var(--sun)", 31, "happy", "", 'width="40" height="40"')}<span><b>Waldorf at home</b><br><span class="xs muted">Rhythm, festivals, materials and books for each class</span></span>${icon("next")}</button>` : ""}`;
}
/* Plan → This week, folded at the bottom: your own to-dos, and getting ready for the coming lessons */
function prepAhead(days) {
  const end = addDays(today, days),
    out = [];
  upcoming().forEach((x) => {
    if (x.date < today || x.date > end) return;
    prepFor(x.u, x.n, x.tot).forEach((p) => {
      if (LEARNK.has(p.kind)) return;
      const due = addDays(x.date, -p.lead);
      out.push({ ...p, x, due: due < today ? today : due, late: due < today });
    });
  });
  const seen = new Set();
  return out
    .filter((p) => !seen.has(p.id) && seen.add(p.id))
    .sort((a, b) => (a.due < b.due ? -1 : a.due > b.due ? 1 : 0));
}
function todoTab() {
  const T = (S.todos || []).filter((t) => !t.done).sort((a, b) => ((a.date || "") < (b.date || "") ? -1 : 1)),
    D = (S.todos || []).filter((t) => t.done && t.doneOn === today),
    P = prepAhead(7),
    open = P.filter((p) => !S.prep[p.id]),
    got = P.filter((p) => S.prep[p.id]);
  const when = (d) => (d === today ? "Today" : d === addDays(today, 1) ? "Tomorrow" : fmt(d)),
    tdRow = (t) =>
      `<div class="taskrow ${t.done ? "done" : ""}"><button class="ckb" data-act="tdtick" data-t="${t.id}" aria-label="Done: ${esc(t.title)}">${icon("check")}</button><div style="flex:1;min-width:0"><b style="font-weight:800">${esc(t.title)}</b><p class="xs muted">${t.done ? "Done today" : t.date < today ? "From " + fmt(t.date) + " · still open" : when(t.date)}${t.who && ROLE[t.who] ? " · " + esc(ROLE[t.who]) : ""}</p></div>${t.done ? "" : `<button class="link xs" data-act="todomove" data-t="${t.id}">Tomorrow</button><button class="link xs" data-act="tododel" data-t="${t.id}">Remove</button>`}</div>`;
  const byDay = {};
  open.forEach((p) => (byDay[p.due] = byDay[p.due] || []).push(p));
  let h = `<section class="sec"><div class="sech"><h3>Your to-dos</h3><span class="pill">${T.length}</span></div>${T.length || D.length ? `<div class="col" style="gap:8px">${[...T, ...D].map(tdRow).join("")}</div>` : `<p class="note">Nothing on your list. Things you add without a time land here, like “buy chart paper” or “call the swimming coach”.</p>`}</section>`;
  h += `<section class="sec"><div class="sech"><h3>Get ready for lessons</h3><span class="pill">${open.length}</span></div><p class="xs muted">Prep and things to gather for the next 7 days of lessons. Ticking here also ticks it on Today.</p>
    ${
      open.length
        ? Object.entries(byDay)
            .map(
              ([d, L]) =>
                `<div class="col" style="gap:8px"><span class="eyebrow">${when(d)}</span>${L.map((p) => `<div class="taskrow"><button class="ckb" data-act="prep" data-id="${p.id}" aria-label="Done: ${esc(p.task)}">${icon("check")}</button><div style="flex:1;min-width:0"><b style="font-weight:800">${esc(p.task)}</b><p class="xs muted">For ${esc(chT(p.x.u))} · ${esc(SUBJ[p.x.u.subj])}, ${esc(fmt(p.x.date))}${p.late ? " · was due earlier" : ""}</p></div></div>`).join("")}</div>`,
            )
            .join("")
        : `<p class="note">All set for the coming week.</p>`
    }
    ${got.length ? `<details><summary class="xs muted">Done (${got.length})</summary><div class="col" style="gap:6px;margin-top:6px">${got.map((p) => `<div class="taskrow done"><button class="ckb" data-act="prep" data-id="${p.id}" aria-label="Undo: ${esc(p.task)}">${icon("check")}</button><div><b>${esc(p.task)}</b></div></div>`).join("")}</div></details>` : ""}</section>`;
  return h;
}
const WORK_TYPES = {
  les: ["Lessons", "📘"],
  proj: ["Projects", "🧩"],
  exp: ["Experiments", "🧪"],
  act: ["Activities", "✂️"],
  ws: ["Worksheets", "📝"],
  qz: ["Quizzes", "❓"],
};
const workQueue = () => S.wq || (S.wq = {});
function wType(u, id) {
  if (id === "proj") return "proj";
  const P = u.c?.p;
  if (P) {
    if (refParts(u, id).length >= 2) return "proj";
    if ((P.experiments || []).some((e) => e.id === id)) return "exp";
    if ((P.worksheets || []).some((w) => w.id === id)) return "ws";
    return "act";
  }
  return /^exp/.test(id) ? "exp" : "act";
}
function quizQ(u, n) {
  const P = u.c?.p;
  if (!P || u.board === "waldorf") return [];
  const d = pkDay(u, n);
  if (d.steps.some((s) => s.kind === "check") && P.check?.length) return P.check;
  return quickQuiz(P, d);
}
/* a step ticked off during the lesson counts as done */
function stepTicked(u, id) {
  const P = u.c?.p;
  if (!P) return false;
  const names = new Set();
  P.days.forEach((d) =>
    d.steps.forEach((s) => {
      if (s.ref === id) names.add((PKIND[s.kind] || ["act"])[0] + "|" + s.title);
    }),
  );
  if (!names.size) return false;
  return Object.entries(S.steps || {}).some(
    ([key, arr]) => key.replace(/^x/, "").startsWith(u.k + "|") && (arr || []).some((n) => names.has(n)),
  );
}
// the units a family does next, in each subject's order: the work inside them is what Up next lists
const upcomingKeys = () =>
  S.subjects.flatMap((s) =>
    plannedUnits(s)
      .filter((u) => rank[statusOf(u.k)] < 2)
      .slice(0, 12)
      .map((u) => u.k),
  );
function boardWorkItems(all) {
  const out = [],
    W = weekSt(),
    refK = (r) => {
      const x = r.slice(r.indexOf(":") + 1);
      return x.slice(0, x.lastIndexOf("|"));
    };
  const seenK = new Set([
    ...S.log.map((l) => l.key),
    ...Object.keys(S.progress || {}).filter(
      (k) => (S.progress[k].sessions || 0) > 0 || rank[S.progress[k].status] >= 2,
    ),
    ...Object.keys(W).map((k) => k.slice(0, k.lastIndexOf("|"))),
    ...Object.values(workQueue()).flat().map(refK),
    ...Object.keys(S.quiz || {}).map((k) => k.slice(0, k.lastIndexOf("|"))),
    ...(all ? upcomingKeys() : []),
  ]);
  const add = (ty, u, id, title, o) => {
    const st = itemState(ty, u, id);
    if (st === "done" || st === "skip") return;
    const reached = o.day <= o.dn,
      q = isQ(u, id),
      pend = st === "none" && reached;
    if (st === "none" && !reached && !q && !all) return;
    out.push({
      ref: ty + ":" + u.k + "|" + id,
      ty,
      u,
      id,
      title,
      st,
      q,
      pend,
      state: st === "going" ? "going" : pend ? "new" : q ? "queued" : "upcoming",
      sub: o.sub(st, reached),
      open: o.open,
      go: st === "going" ? "Continue" : "Start",
    });
  };
  [...seenK]
    .map(unitByK)
    .filter(Boolean)
    .forEach((u) => {
      const P = u.c?.p;
      if (!P) return;
      const real = done(u.k),
        dn = rank[statusOf(u.k)] >= 2 ? P.days.length : real,
        from = (d) => (d <= real ? `From Part ${d}, which you've done` : "From a chapter marked done"),
        when = (d) => (d <= dn ? from(d) : `Comes up in Part ${d}`);
      (P.worksheets || []).forEach((w) => {
        const k2 = u.k + "#" + w.id;
        add("ws", u, w.id, w.title, {
          day: w.day || 99,
          dn,
          open: `data-act="ws" data-k="${u.k}" data-w="${esc(w.id)}"`,
          sub: (st) => {
            const c = wsCount(k2, w.sections);
            return st === "going" ? `${c.ans} of ${c.tot} answered` : when(w.day || 99);
          },
        });
      });
      [...(P.experiments || []), ...(P.activities || [])].forEach((e) => {
        const R = refParts(u, e.id),
          a = R[0] || 99,
          z = R[R.length - 1] || 99,
          w0 = W[u.k + "|" + e.id];
        add(wType(u, e.id), u, e.id, e.title, {
          day: a,
          dn,
          open: `data-act="chapter" data-k="${u.k}" data-t="lab" data-id="${esc(e.id)}"`,
          sub: (st) =>
            st === "going"
              ? w0?.st === "started"
                ? `Started ${fmt(w0.started)}`
                : dn >= z
                  ? "All its parts are done · mark it finished"
                  : `Parts ${a}–${z} · next check-in Part ${R.find((r) => r > dn)}`
              : when(a),
        });
      });
      for (let n = 1; n <= P.days.length; n++) {
        const Q = quizQ(u, n);
        if (!Q.length) continue;
        add("qz", u, "q" + n, `Quiz · Part ${n}`, {
          day: n,
          dn,
          open: `data-act="qzs" data-k="${u.k}" data-n="${n}"`,
          sub: (st) => {
            const a = Object.keys(S.quiz?.[u.k + "|" + n] || {}).length;
            return st === "going" ? `${a} of ${Q.length} asked` : when(n) + ` · ${Q.length} questions`;
          },
        });
      }
    });
  Object.entries(W).forEach(([key, w]) => {
    const q = !!(w.q || w.st === "planned");
    if (!(w.st === "started" || q) || ["done", "skip"].includes(w.st)) return;
    const j = key.lastIndexOf("|"),
      u = unitByK(key.slice(0, j)),
      id = key.slice(j + 1);
    if (!u || /^q\d+$/.test(id) || out.some((x) => x.u.k === u.k && x.id === id)) return;
    if (
      u.c?.p &&
      ((u.c.p.worksheets || []).some((x) => x.id === id) ||
        [...(u.c.p.experiments || []), ...(u.c.p.activities || [])].some((x) => x.id === id))
    )
      return;
    const ty = wType(u, id),
      st = w.st === "started" ? "going" : "none";
    out.push({
      ref: ty + ":" + key,
      ty,
      u,
      id,
      title: w.title || wkTitle(u, id, ""),
      st,
      q,
      pend: false,
      state: st === "going" ? "going" : "queued",
      sub: st === "going" ? `Started ${fmt(w.started)}` : "Added by you",
      open: `data-act="chapter" data-k="${u.k}" data-t="lab"`,
      go: "Open",
    });
  });
  return out;
}
function workItems(all) {
  const out = boardWorkItems(all),
    up = new Set(all ? upcomingKeys() : []);
  Object.keys(DATA.units || {}).forEach((id) => {
    const u = unitBy("unit|" + id);
    if (!u) return;
    const P = DATA.units[id].parts || [],
      X = fxStates(id),
      next = up.has(u.k);
    if (X.every((x) => x === "none") && !next) return;
    P.forEach((p, i) => {
      const x = X[i];
      if (x !== "going" && x !== "pending" && !(next && x === "none")) return;
      const multi = (p[5] || 1) > 1;
      out.push({
        ref: "fx:" + id + "|" + p[0],
        ty: FXWT[p[2]] || "les",
        u,
        id: p[0],
        title: p[1],
        st: x === "going" ? "going" : "none",
        q: false,
        pend: x === "pending",
        state: x === "going" ? "going" : x === "none" ? "upcoming" : "new",
        sub:
          `Part ${i + 1} of ${P.length}` +
          (x === "pending" ? " · reached the end, questions left" : multi ? ` · runs ${p[5]} days` : ""),
        open: `data-act="fxpart" data-u="${esc(id)}" data-p="${esc(p[0])}"`,
        go: x === "going" ? "Continue" : x === "none" ? "Start" : "Finish it",
      });
    });
  });
  return out;
}
function lessonsGoing() {
  return S.subjects.flatMap((s) =>
    plannedUnits(s)
      .filter((u) => statusOf(u.k) === "learning")
      .slice(0, 3)
      .map((u) => {
        const id = u.k.startsWith("unit") && DATA.units?.[u.k.slice(5)] ? u.k.slice(5) : "",
          X = id && fxStates(id);
        return {
          ref: "les:" + u.k,
          ty: "les",
          u,
          id: "",
          title: chT(u),
          state: "going",
          sub: id
            ? `${X.filter((x) => x === "done").length} of ${DATA.units[id].parts?.length || 0} parts done · ${fxLogged(id)} of ${sessionsFor(u)} sessions`
            : `${done(u.k)} of ${sessionsFor(u)} parts done`,
          open: `data-act="chapter" data-k="${u.k}"`,
          go: "Open",
        };
      }),
  );
}
function wqList(ty) {
  const its = workItems().filter((x) => x.ty === ty && x.q),
    o = workQueue()[ty] || [],
    pos = (r) => {
      const i = o.indexOf(r);
      return i < 0 ? 1e6 : i;
    };
  return its
    .map((x, i) => ({ x, i }))
    .sort((a, b) => pos(a.x.ref) - pos(b.x.ref) || a.i - b.i)
    .map((z) => z.x);
}
function qItems(t, s) {
  if (t === "les") {
    const ex = (S.extra || {})[s] || [];
    return plannedUnits(s)
      .filter((u) => rank[statusOf(u.k)] < 2)
      .filter((u, i) => ui.qall || i < 12 || ex.includes(u.k))
      .map((u) => ({
        ref: "les:" + u.k,
        u,
        title: chT(u),
        sub: `${u.board === "gen" ? "DeepKids track" : u.book} · ${sessionsFor(u)} days`,
        open: `data-act="chapter" data-k="${u.k}"`,
        rm: ex.includes(u.k),
      }));
  }
  return bySubj(wqList(t)).map((x) => ({ ...x, sub: `${chT(x.u)} · ${SUBJ[x.u.subj]}`, rm: true }));
}
function setOrder(ty, s, refs) {
  if (ty === "les") {
    const ks = refs.map((r) => r.slice(4));
    S.next = { ...(S.next || {}), [s]: ks };
    S.later = { ...(S.later || {}), [s]: ((S.later || {})[s] || []).filter((k) => !ks.includes(k)) };
  } else {
    const all = wqList(ty).map((x) => x.ref),
      slots = all.map((r, i) => (refs.includes(r) ? i : -1)).filter((i) => i >= 0);
    refs.forEach((r, j) => {
      if (slots[j] !== undefined) all[slots[j]] = r;
    });
    workQueue()[ty] = all;
  }
  commit();
}
/* add to the front or the end of a line-up; returns its place */
// topics linked from something the family did go to the front of their subject's queue, so they come up on the next
// lesson day; the message says which day
// topics linked to something the child did or read come right after whatever is already started, so nothing begun is pushed back
// topics through a subject's Up next one at a time, after what is started, with the usual topics between them (a family's
// interests); lead is how many usual topics come first, gap how many sit between one and the next
function qSpread(units, lead = 2, gap = 3) {
  const by = {};
  units.filter((u) => S.subjects.includes(u.subj)).forEach((u) => (by[u.subj] = by[u.subj] || []).push(u));
  Object.entries(by).forEach(([s, us]) => {
    us.forEach((u) => planLesson(s, u.k));
    const mine = new Set(us.map((u) => u.k)),
      all = [
        ...new Set([
          ...((S.next || {})[s] || []),
          ...plannedAt(s, S.levels[s])
            .filter((z) => rank[statusOf(z.k)] < 2)
            .map((z) => z.k),
        ]),
      ].filter((k) => !mine.has(k)),
      begun = all.filter((k) => statusOf(k) === "learning"),
      rest = all.filter((k) => !begun.includes(k)),
      out = [...begun, ...rest.slice(0, lead)];
    let i = Math.min(lead, rest.length);
    us.forEach((u) => {
      out.push(u.k, ...rest.slice(i, i + gap));
      i += gap;
    });
    out.push(...rest.slice(i));
    S.next = { ...(S.next || {}), [s]: out };
    S.later = { ...(S.later || {}), [s]: ((S.later || {})[s] || []).filter((k) => !mine.has(k)) };
  });
}
// a number for lead spreads them through Up next (an interest); without one they come right after what is started
function qLinked(units, lead) {
  if (lead !== undefined) qSpread(units, lead);
  else [...units].reverse().forEach((u) => qPut("les", u.subj, "les:" + u.k, "soon"));
  _sess = null;
  const days = units
    .map((u) => schedule(u.subj, 60).find((x) => x.u.k === u.k)?.date)
    .filter(Boolean)
    .sort();
  const first = days[0];
  return `${units.length === 1 ? "Added to the queue" : `${units.length} topics added to the queue`}, after anything already started${first ? `. First lesson: ${first === today ? "today" : fmt(first)}` : ""}`;
}
// a lesson the family chose is part of their plan: its subject comes into the plan if it was not there, and the lesson is
// added if it was not already planned
function planLesson(s, k) {
  if (s && !S.subjects.includes(s)) {
    S.subjects = [...S.subjects, s];
    S.levels = { ...(S.levels || {}), [s]: S.levels?.[s] || unitBy(k)?.level || 1 };
  }
  if (!plannedUnits(s).some((z) => z.k === k))
    S.extra = { ...(S.extra || {}), [s]: [...new Set([...((S.extra || {})[s] || []), k])] };
}
function qPut(ty, s, r, where) {
  const key = r.slice(r.indexOf(":") + 1);
  if (ty === "les") {
    const k = key,
      u = unitBy(k);
    planLesson(s, k);
    const nx = ((S.next || {})[s] || []).filter((x) => x !== k),
      cur = plannedAt(s, S.levels[s])
        .filter((z) => rank[statusOf(z.k)] < 2 && z.k !== k)
        .map((z) => z.k);
    // "soon": right after whatever is already started, ahead of everything not begun; "last": after all of this class's topics
    const all = [...new Set([...nx, ...cur])],
      begun = all.filter((x) => statusOf(x) === "learning");
    S.next = {
      ...(S.next || {}),
      [s]:
        where === "first"
          ? [k, ...nx]
          : where === "soon"
            ? [...begun, k, ...all.filter((x) => !begun.includes(x))]
            : [...all, k],
    };
    S.later = { ...(S.later || {}), [s]: ((S.later || {})[s] || []).filter((x) => x !== k) };
    commit();
    return qPos(u);
  }
  const W = weekSt(),
    w = { ...(W[key] || {}) };
  if (w.st === "planned") delete w.st;
  W[key] = { ...w, q: true, planned: w.planned || today };
  const all = wqList(ty)
    .map((x) => x.ref)
    .filter((x) => x !== r);
  workQueue()[ty] = where === "first" ? [r, ...all] : [...all, r];
  commit();
  return workQueue()[ty].indexOf(r) + 1;
}
function qPick(ty, s, r, label, cls) {
  const a = (w) => `data-act="qput" data-ty="${ty}" data-s="${s}" data-r="${esc(r)}" data-w="${w}"`;
  if (ui.qpick === r)
    return `<span class="qpick"><button class="btn xs accent" ${a("first")}>${ty === "les" ? "Do it next" : "First in queue"}</button><button class="btn xs soft" ${a("last")}>${ty === "les" ? "End of this class" : "Last in queue"}</button><button class="link xs" data-act="qpick" data-r="">Cancel</button></span>`;
  return `<button class="${cls || "btn sm"}" data-act="qpick" data-r="${esc(r)}">${label}</button>`;
}
function viewTasks() {
  const k = seg("tasks");
  let h = pageHead("To do") + segBar("tasks") + `</section>`;
  return h + (k === "going" ? goingView() : k === "new" ? newView() : queuesView());
}
const taskRow = (x, extra = "") =>
  `<div class="trow"><img class="tpic" src="${esc(lessonPic(x.u))}" alt="" loading="lazy"><div style="min-width:0;flex:1"><b>${esc(x.title)}</b> ${x.ty === "les" ? `<span class="pill st-going" style="font-size:var(--fs-1)">Started</span>` : stPills(x)}<br><span class="xs muted">${x.ty === "les" ? "" : esc(chT(x.u)) + " · "}${esc(SUBJ[x.u.subj])} · ${esc(x.sub)}</span>${extra}</div><button class="btn xs ${x.state === "going" ? "accent" : "soft"}" ${x.open}>${x.go}</button></div>`;
function grouped(list, empty, rowFn) {
  const by = Object.keys(WORK_TYPES)
    .map((t) => [t, list.filter((x) => x.ty === t)])
    .filter(([, l]) => l.length);
  if (!by.length) return `<section class="sec"><p class="note">${empty}</p></section>`;
  return by
    .map(
      ([t, l]) =>
        `<section class="sec"><div class="sech"><h3 class="fs5">${WORK_TYPES[t][1]} ${WORK_TYPES[t][0]}</h3><span class="pill">${l.length}</span></div><div class="col" style="gap:8px">${l.map(rowFn).join("")}</div></section>`,
    )
    .join("");
}
// what is started and not finished, oldest kind first: a quiz left half-way, then parts and worksheets
function finishList() {
  return [
    ...(S.qzopen ? ["the quick quiz"] : []),
    ...workItems()
      .filter((x) => x.state === "going")
      .map((x) => x.title),
  ];
}
function goingView() {
  const L = bySubj([...lessonsGoing(), ...workItems().filter((x) => x.state === "going")]),
    ex = (S.exps || []).filter((e) => !e.closed);
  const Q = S.qzopen?.run;
  let h =
    (Q
      ? `<section class="sec"><div class="trow"><span class="tic">🎯</span><div style="min-width:0;flex:1"><b>Quick quiz</b><br><span class="xs muted">${Q.res.length} of ${Q.qs.length} answered · started ${fmt(S.qzopen.date)}</span></div><button class="btn sm" data-act="qzresume">Continue</button></div></section>`
      : "") +
    grouped(
      L,
      "Nothing started yet. When you start a lesson, worksheet, quiz or project, it stays here until it's finished.",
      (x) => taskRow(x),
    );
  if (ex.length)
    h += `<section class="sec"><div class="sech"><h3 class="fs5">🌱 Daily check-ins</h3><span class="pill">${ex.length}</span></div><div class="col" style="gap:8px">${ex
      .map((e) => {
        const day = Math.round((parse(today) - parse(e.start)) / 864e5) + 1,
          c = e.checks.includes(today);
        return `<div class="trow"><span class="tic">🌱</span><div style="min-width:0;flex:1"><b>${esc(e.title)}</b><br><span class="xs muted">Day ${day}${e.topic ? " · " + esc(e.topic) : ""}${c ? " · checked today" : ""}</span><br><button class="link xs" data-act="close" data-e="${e.id}">Finish it</button></div><button class="btn xs ${c ? "soft" : "accent"}" data-act="check" data-e="${e.id}">${c ? "Checked ✓" : "Check today"}</button></div>`;
      })
      .join("")}</div></section>`;
  return h;
}
const queueExtra = (x) =>
  `<div class="row" style="gap:10px;margin-top:4px">${x.q ? `<button class="link xs" data-act="qx" data-ty="${x.ty}" data-r="${esc(x.ref)}">Take out of the queue</button>` : qPick(x.ty, x.u.subj, x.ref, "+ Queue", "link xs")}${ui.qpick === x.ref ? "" : `<button class="link xs" data-act="qx" data-ty="${x.ty}" data-r="${esc(x.ref)}" data-how="skip">Not doing this</button>`}</div>`;
function newView() {
  const L = bySubj(workItems().filter((x) => x.pend));
  return grouped(
    L,
    "Nothing pending. When you finish a lesson part, its worksheets, quizzes, experiments and activities that weren't started show up here.",
    (x) => taskRow(x, queueExtra(x)),
  );
}
// the kinds of work (Lessons, Projects…) as tabs, each with how many are in the list, and the subject filter under them
const workTabs = (t, count) =>
  `<div class="seg qtypes">${Object.entries(WORK_TYPES)
    .map(
      ([k, [n, ic]]) =>
        `<button aria-pressed="${k === t}" data-act="tqt" data-t="${k}">${ic} ${n}${count(k) == null ? "" : ` <small>${count(k)}</small>`}</button>`,
    )
    .join("")}</div>`;
// what comes next in a kind of work: what you queued, then what the planned units hold, in plan order
const upList = (t) => {
  const q = wqList(t),
    seen = new Set(q.map((x) => x.ref));
  return bySubj([...q, ...workItems(true).filter((x) => x.ty === t && x.state !== "going" && !seen.has(x.ref))]);
};
// the one project Today shows: the one already started, else one you queued, else the next in the plan; when it is
// finished the next one takes its place
// the project row counts as done on the day the family started the project (a project that runs several days) or finished it
function projectDoneOn(pj, date) {
  if (!pj.ref?.startsWith("fx:")) return false;
  const [id, pid] = pj.ref.slice(3).split("|"),
    D = fxSt().done[id] || {};
  return D["start:" + pid] === date || D["at:" + pid] === date;
}
function nextProject() {
  if (_planMemo && "proj" in _planMemo) return _planMemo.proj;
  const L = workItems(true).filter((x) => x.ty === "proj"),
    q = new Set(wqList("proj").map((x) => x.ref)),
    pj = L.find((x) => x.state === "going") || L.find((x) => q.has(x.ref)) || L[0] || null;
  if (_planMemo) _planMemo.proj = pj;
  return pj;
}
// everything started or reached but not tried, in one list per kind; each row says which it is
function finishView() {
  const t = WORK_TYPES[ui.tq] ? ui.tq : "les",
    items = (k) =>
      bySubj([
        ...(k === "les" ? lessonsGoing() : []),
        ...workItems().filter((x) => x.ty === k && (x.state === "going" || x.pend)),
      ]);
  let h = `<section class="sec">${workTabs(t, (k) => items(k).length)}${subjChips()}`;
  const L = items(t),
    Q = t === "qz" && S.qzopen?.run;
  if (Q)
    h += `<div class="trow"><span class="tic">🎯</span><div style="min-width:0;flex:1"><b>Quick quiz</b> <span class="pill st-going" style="font-size:var(--fs-1)">Started</span><br><span class="xs muted">${Q.res.length} of ${Q.qs.length} answered · started ${fmt(S.qzopen.date)}</span></div><button class="btn xs accent" data-act="qzresume">Continue</button></div>`;
  h += L.length
    ? `<div class="col" style="gap:8px">${L.map((x) => taskRow(x, x.state === "going" ? "" : queueExtra(x))).join("")}</div>`
    : Q
      ? ""
      : `<p class="note">Nothing to finish in ${WORK_TYPES[t][0].toLowerCase()}${qfOf() === "all" ? "" : " for " + SUBJ[qfOf()]}.</p>`;
  return h + `</section>`;
}
function queuesView() {
  const t = WORK_TYPES[ui.tq] ? ui.tq : "les",
    s = S.subjects.includes(ui.qs) ? ui.qs : S.subjects[0];
  let h = `<section class="sec">${workTabs(t, (k) => (k === "les" ? null : upList(k).length))}`;
  if (t !== "les") {
    const L = upList(t);
    return (
      h +
      subjChips() +
      (L.length
        ? `<div class="col" style="gap:8px">${L.map((x) => taskRow(x, queueExtra(x))).join("")}</div>`
        : `<p class="note">No ${WORK_TYPES[t][0].toLowerCase()} coming up${qfOf() === "all" ? "" : " in " + SUBJ[qfOf()]}.</p>`) +
      `</section>`
    );
  }
  h += `<div class="seg">${S.subjects.map((x) => `<button aria-pressed="${x === s}" data-act="qsub" data-s="${x}">${SUBJ[x]}</button>`).join("")}</div>`;
  const L = qItems("les", s),
    first = {},
    mv = (x, d, on, lab, ch) =>
      `<button class="iconbtn qb" data-act="qmv" data-ty="les" data-s="${s}" data-r="${esc(x.ref)}" data-d="${d}" ${on ? "" : "disabled"} aria-label="${lab}">${ch}</button>`;
  schedule(s, 400).forEach((x) => (first[x.u.k] = first[x.u.k] || x.date));
  L.forEach((x) => (x.when = first[x.u.k]));
  h += `<div class="row"><button class="btn soft sm" data-act="qshuf" data-ty="les" data-s="${s}">${icon("spark")}Shuffle</button></div>`;
  h += L.length
    ? `<div class="qlist" data-ty="les" data-s="${s}">${L.map((x, i) => `<div class="qrow2${x.ref === ui.flash ? " flash" : ""}" data-r="${esc(x.ref)}"><span class="qn">${i + 1}</span><button class="plain qtitle" ${x.open}><b>${esc(x.title)}</b><br><span class="xs muted">${esc(x.sub)}</span></button><div class="qfoot"><span class="chip qwhen">${x.when ? (x.when === today ? "Starts today" : "Starts " + fmt(x.when)) : "Later"}</span><span class="row qacts"><span class="dh" aria-hidden="true">⠿</span>${mv(x, -1, i > 0, "Move up", "▲")}${mv(x, 1, i < L.length - 1, "Move down", "▼")}${x.rm ? `<button class="iconbtn qb" data-act="qx" data-ty="les" data-s="${s}" data-r="${esc(x.ref)}" aria-label="Take out">${icon("close")}</button>` : ""}</span></div></div>`).join("")}</div>`
    : `<p class="note">No chapters waiting.</p>`;
  const all = plannedUnits(s).filter((u) => rank[statusOf(u.k)] < 2).length;
  if (all > 12)
    h += `<button class="btn soft sm self-start" data-act="qall">${ui.qall ? "Show only the next 12" : `Show the whole year · ${all - L.length} more`}</button>`;
  return (
    h +
    `<button class="link self-start" data-act="lt2">Find more chapters and topics in the Library →</button></section>`
  );
}
function qzsView() {
  const P = ui.sheet,
    u = unitBy(P.k),
    Q = u ? quizQ(u, P.n) : [];
  setSheetTitle(`Quiz · Part ${P.n}`);
  if (!u) return `<p class="note">Not found.</p>`;
  return `<p class="sm"><b>${esc(chT(u))}</b> · ${esc(SUBJ[u.subj])}</p><p class="sm muted">Ask aloud. Let your child answer first, then tap to check.</p>${quizList(u.k, P.n, Q)}`;
}
/* drag to reorder: works with a finger or a mouse, on the ⠿ handle */
function initDrag() {
  if (window._dkDrag) return;
  window._dkDrag = 1;
  let D = null;
  document.addEventListener("pointerdown", (e) => {
    const h = e.target.closest(".qlist .dh, .daydrag .dh");
    if (!h) return;
    const row = h.closest(".qrow2, .tr");
    D = { row, list: row.parentElement, id: e.pointerId, moved: false };
    row.classList.add("drag");
    try {
      h.setPointerCapture(e.pointerId);
    } catch (_) {}
    e.preventDefault();
  });
  document.addEventListener("pointermove", (e) => {
    if (!D || e.pointerId !== D.id) return;
    const rows = [...D.list.children].filter((r) => r !== D.row),
      after = rows.find((r) => {
        const b = r.getBoundingClientRect();
        return e.clientY < b.top + b.height / 2;
      });
    if (after !== D.row.nextElementSibling || (!after && D.row !== D.list.lastElementChild)) {
      D.list.insertBefore(D.row, after || null);
      D.moved = true;
      [...D.list.children].forEach((r, i) => {
        const n = r.querySelector(".qn");
        if (n) n.textContent = i + 1;
      });
    }
    if (e.clientY < 90) scrollBy(0, -14);
    else if (e.clientY > innerHeight - 130) scrollBy(0, 14);
  });
  const end = (e) => {
    if (!D || (e.pointerId !== undefined && e.pointerId !== D.id)) return;
    const d = D;
    D = null;
    d.row.classList.remove("drag");
    if (!d.moved) return;
    sfx("flip");
    if (d.list.classList.contains("daydrag")) {
      S.dayOrder = { [today]: [...d.list.children].map((r) => r.dataset.r) };
      _sess = null;
      return commit();
    }
    setOrder(
      d.list.dataset.ty,
      d.list.dataset.s,
      [...d.list.children].map((r) => r.dataset.r),
    );
  };
  document.addEventListener("pointerup", end);
  document.addEventListener("pointercancel", end);
}
/* daily check-ins: ideas when there are none */
function trackIdeas(n) {
  const have = new Set((S.exps || []).map((e) => e.title)),
    out = [],
    R =
      /\b(grow(s|ing|th)?|sprout\w*|seeds?|germinat\w*|crystals?|diary|every day|each day|daily|mould\w*|rot(s|ting)?)\b/i;
  const us = [
    ...S.subjects.flatMap((s) => plannedUnits(s).slice(0, 15)),
    ...DATA.items.filter((i) => i.c?.p && S.subjects.includes(i.subj)),
  ];
  for (const pass of [1, 2])
    for (const u of us) {
      const P = u.c?.p;
      if (!P) continue;
      for (const e of [...(P.experiments || []), ...(P.activities || [])]) {
        if (have.has(e.title) || out.some((o) => o.e.title === e.title)) continue;
        const ok =
          pass === 1
            ? R.test(e.title + " " + (e.question || "") + " " + (e.steps || []).join(" ")) &&
              refParts(u, e.id).length >= 1
            : refParts(u, e.id).length >= 2;
        if (ok) {
          out.push({ u, e });
          if (out.length >= n) return out;
        }
      }
    }
  return out;
}
function ideasHtml() {
  return trackIdeas(3)
    .map(
      ({ u, e }) =>
        `<div class="trow"><span class="tic">🌱</span><div style="min-width:0;flex:1"><b>${esc(e.title)}</b><br><span class="xs muted">${esc(chT(u))} · ${esc(SUBJ[u.subj])}</span></div><button class="btn xs soft" data-act="startexp" data-title="${esc(e.title)}" data-topic="${esc(chT(u))}" data-look="${esc(e.question || "")}">Start</button></div>`,
    )
    .join("");
}
function toldView() {
  setSheetTitle("Your classes, routines and to-dos");
  const E = (S.events || [])
      .slice()
      .sort((a, b) => (a.rep === "weekly" ? 0 : 1) - (b.rep === "weekly" ? 0 : 1) || toMins(a.start) - toMins(b.start)),
    T = (S.todos || []).filter((t) => !t.done),
    N = S.notes || [],
    L = (S.said || []).slice().reverse(),
    ed = ui.ted;
  const evRow = (e) =>
    ed === e.id
      ? `<div class="pk"><input class="inp" data-evf="title" data-id="${e.id}" value="${esc(e.title)}" aria-label="Name"><div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button aria-pressed="${(e.rep === "weekly" ? e.days : []).includes(d)}" data-act="evday" data-id="${e.id}" data-d="${d}">${DAYS3[d]}</button>`).join("")}</div><div class="row"><label class="xs">From <input class="inp" type="time" data-evf="start" data-id="${e.id}" value="${e.start || ""}" style="width:auto"></label><label class="xs">to <input class="inp" type="time" data-evf="end" data-id="${e.id}" value="${e.end || ""}" style="width:auto"></label></div><div class="whos">${[
          ["you", "Mine"],
          ["kid", S.child ? esc(S.child) + "'s" : "Child's"],
          ["both", "Together"],
        ]
          .map(
            ([k, n]) =>
              `<button type="button" aria-pressed="${e.who === k}" data-act="evwho" data-id="${e.id}" data-w="${k}">${n}</button>`,
          )
          .join(
            "",
          )}</div><div class="row"><button class="btn sm" data-act="ted" data-id="">Done</button><button class="link sm err" data-act="evdel" data-id="${e.id}">Remove</button></div></div>`
      : `<div class="pk ${e.start ? "" : "warn"}"><span class="eyebrow">${esc(EVK[e.kind] || "Plan")}${e.src === "gcal" ? " · Google Calendar" : ""}</span><b>${esc(e.title)}</b><p class="sm">${esc(evLine(e))}${e.who === "kid" ? ` · ${esc(S.child || "child")} alone` : e.who === "both" ? " · together" : ""}</p>${e.start ? "" : `<p class="xs err">Add a time so the day plan can work around it.</p>`}${e.src === "gcal" ? "" : `<div class="row"><button class="link sm" data-act="ted" data-id="${e.id}">Change</button></div>`}</div>`;
  let h = `<p class="sm muted">Everything you've added: by typing, chatting, photos or by hand. Change or remove anything here, and the plan follows.</p>`;
  h += `<section class="sec"><div class="sech"><h3 class="fs5">Routines, classes and rest</h3><span class="pill">${E.length}</span></div>${E.length ? E.map(evRow).join("") : `<p class="note">Nothing yet.</p>`}<button class="btn soft sm self-start" data-act="toplan">+ Add or change plans</button></section>`;
  h += `<section class="sec"><div class="sech"><h3 class="fs5">To-dos</h3><span class="pill">${T.length}</span></div>${T.length ? T.map((t) => `<div class="pk"><b>${esc(t.title)}</b><p class="xs muted">${esc(fmt(t.date))}${t.note ? " · " + esc(t.note) : ""}</p><div class="row"><button class="link sm err" data-act="tddel" data-id="${t.id}">Remove</button></div></div>`).join("") : `<p class="note">No open to-dos.</p>`}</section>`;
  h += `<section class="sec"><div class="sech"><h3 class="fs5">Notes we keep in mind</h3><span class="pill">${N.length}</span></div>${N.length ? N.map((n) => `<div class="pk"><p class="sm">${esc(n.text)}</p><p class="xs muted">${esc(fmt(n.date))}</p><div class="row"><button class="link sm err" data-act="notedel" data-id="${n.id}">Remove</button></div></div>`).join("") : `<p class="note">No notes.</p>`}</section>`;
  h += `<section class="sec"><div class="sech"><h3 class="fs5">What you said</h3><span class="pill">${L.length}</span></div>${L.length ? L.map((x) => `<details class="card"><summary><b class="sm">${esc(fmt(x.date))} · ${esc(new Date(x.at).toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" }))}</b><br><span class="sm">${esc(x.text.split("\n")[0].slice(0, 120))}</span></summary><div class="chat mt8"><div class="bub me">${esc(x.text).replace(/\n/g, "<br>")}</div>${(x.chat || []).map((c) => `<div class="bub cl">${esc(c.q)}</div><div class="bub me">${esc(c.a)}</div>`).join("")}</div>${x.added?.length ? `<p class="xs muted">Added to the plan:</p><ul class="sm">${x.added.map((a) => `<li>${esc(a)}</li>`).join("")}</ul>` : ""}</details>`).join("") : `<p class="xs muted">Messages you send in the Planner are kept here from now on.</p>`}</section>`;
  return h;
}
const quizList = (k, n, Q) =>
  `<ol class="sm qzl">${Q.map((q, qi) => `<li><b>${esc(q.q)}</b><details><summary class="xs muted">Answer</summary><p class="sm">${esc(q.a)}</p></details>${quizBtns(k, n, qi, q)}</li>`).join("")}</ol>${((u) => (u ? stateCtl("qz", u, "q" + n) : ""))(unitByK(k))}`;
/* a worksheet's questions: how many there are, how many are answered, and the multiple-choice ones right */
function wsCount(k, W) {
  let tot = 0,
    ans = 0,
    mq = 0,
    mr = 0;
  W.forEach(([_, its], si) =>
    its.forEach((it, ii) => {
      tot++;
      const v = answerOf(k, si + "-" + ii);
      if (v !== undefined && v !== "" && !(typeof v === "object" && !Object.keys(v).length)) ans++;
      if (it.t === "mcq" && v !== undefined) {
        mq++;
        if (v === it.a) mr++;
      }
    }),
  );
  return { tot, ans, mq, mr };
}
function refParts(u, id) {
  const P = u.c?.p;
  if (!P) return [];
  return P.days.filter((d) => d.steps.some((s) => s.ref === id)).map((d) => d.n);
}
function openWork() {
  const seen = new Set([
      ...S.log.map((l) => l.key),
      ...Object.keys(S.progress || {}).filter((k) => (S.progress[k].sessions || 0) > 0),
    ]),
    us = [...seen].map(unitByK).filter(Boolean),
    O = { wsGoing: [], wsMissed: [], going: [], finish: [], soon: [], started: [], planned: [] },
    held = new Set();
  us.forEach((u) => {
    const P = u.c?.p,
      dn = done(u.k);
    (P?.worksheets || []).forEach((w) => {
      const k = u.k + "#" + w.id;
      if (taskDone(k, "ws")) return;
      const c = wsCount(k, w.sections);
      if (c.ans > 0) O.wsGoing.push({ u, w, ...c });
      else if ((w.day || 99) <= dn) O.wsMissed.push({ u, w, ...c });
    });
    if (u.c?.x?.wsd && !taskDone(u.k, "ws")) {
      const c = wsCount(u.k, u.c.x.wsd);
      if (c.ans > 0) O.wsGoing.push({ u, w: { id: "", title: "Chapter worksheet", tier: "" }, ...c });
    }
    [...(P?.experiments || []), ...(P?.activities || [])].forEach((e) => {
      const R = refParts(u, e.id);
      if (R.length < 2 || taskDone(u.k, e.id) || ["planned", "skip"].includes(weekSt()[u.k + "|" + e.id]?.st)) return;
      const a = R[0],
        z = R[R.length - 1];
      if (a <= dn && dn < z) {
        O.going.push({ u, e, a, z, next: R.find((r) => r > dn) });
        held.add(u.k + "|" + e.id);
      } else if (dn >= z) {
        O.finish.push({ u, e, a, z });
        held.add(u.k + "|" + e.id);
      }
    });
  });
  Object.entries(weekSt()).forEach(([key, w]) => {
    if (held.has(key) || w.st === "done") return;
    const j = key.lastIndexOf("|"),
      u = unitByK(key.slice(0, j));
    if (!u) return;
    const x = { u, id: key.slice(j + 1), w };
    if (w.st === "started") O.started.push(x);
    else if (w.st === "planned") O.planned.push(x);
  });
  S.subjects.forEach((s) =>
    schedule(s, 28).forEach((x) => {
      const P = x.u.c?.p;
      if (!P) return;
      [...(P.experiments || []), ...(P.activities || [])].forEach((e) => {
        const R = refParts(x.u, e.id);
        if (R.length >= 2 && R[0] === x.n && !taskDone(x.u.k, e.id) && !weekSt()[x.u.k + "|" + e.id])
          O.soon.push({ u: x.u, e, date: x.date, n: x.n, z: R[R.length - 1], prep: pkDay(x.u, x.n).prep || [] });
      });
    }),
  );
  O.soon.sort((a, b) => (a.date < b.date ? -1 : 1));
  return O;
}
const openCount = () => {
  const O = openWork();
  return (
    O.wsGoing.length +
    O.wsMissed.length +
    O.going.length +
    O.finish.length +
    O.started.length +
    O.planned.length +
    (S.exps || []).filter((e) => !e.closed).length
  );
};
function todoView() {
  setSheetTitle("To finish");
  const O = openWork(),
    ex = (S.exps || []).filter((e) => !e.closed),
    wsRow = (x, miss) =>
      `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · ${esc(SUBJ[x.u.subj])}</span><b>${esc(x.w.title)}${x.w.tier ? ` <span class="xs muted">(${esc(TIER[x.w.tier] || "")})</span>` : ""}</b><p class="xs muted">${miss ? `Planned for Part ${x.w.day}, which you've done · not started` : `${x.ans} of ${x.tot} questions answered`}</p><div class="row"><button class="btn accent sm" data-act="ws" data-k="${x.u.k}" ${x.w.id ? `data-w="${esc(x.w.id)}"` : ""}>${miss ? "Start it" : "Continue"}</button></div></div>`;
  const sec = (t, n, body, empty) =>
      `<section class="sec"><div class="sech"><h3 class="fs5">${t}</h3><span class="pill">${n}</span></div>${n ? body : `<p class="xs muted">${empty}</p>`}</section>`,
    wkRow = (x) =>
      `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · ${esc(SUBJ[x.u.subj])}</span><b>${esc(x.w.title || wkTitle(x.u, x.id, ""))}</b>${taskLine(x.u, x.id, x.w.title)}<div class="row"><button class="link xs" data-act="chapter" data-k="${x.u.k}" data-t="lab">Open in the chapter</button></div></div>`;
  let h = `<p class="sm muted">Everything left open, in one place. Tick things off where they are, or open them from here.</p><button class="link self-start" data-act="folder">Work folder: everything finished, with answers →</button>`;
  h += sec("Worksheets started", O.wsGoing.length, O.wsGoing.map((x) => wsRow(x, false)).join(""), "None half-done.");
  h += sec(
    "Worksheets missed",
    O.wsMissed.length,
    O.wsMissed.map((x) => wsRow(x, true)).join(""),
    "No worksheets left behind from finished parts.",
  );
  h += sec(
    "Projects underway",
    O.going.length + O.started.length + ex.length + O.finish.length,
    [
      ...O.started.map(wkRow),
      ...O.going.map(
        (x) =>
          `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · Parts ${x.a}–${x.z}</span><b>${esc(x.e.title)}</b><p class="xs muted">Runs from Part ${x.a}. Next check-in: Part ${x.next}.</p>${taskLine(x.u, x.e.id, x.e.title)}</div>`,
      ),
      ...O.finish.map(
        (x) =>
          `<div class="pk"><span class="eyebrow">${esc(chT(x.u))} · Parts ${x.a}–${x.z}</span><b>${esc(x.e.title)}</b><p class="xs muted">All its parts are done. Mark it finished when the result is recorded.</p>${taskLine(x.u, x.e.id, x.e.title)}</div>`,
      ),
      ...ex.map((e) => {
        const day = Math.round((parse(today) - parse(e.start)) / 864e5) + 1,
          c = e.checks.includes(today);
        return `<div class="pk"><span class="eyebrow">Tracking daily · day ${day}</span><b>${esc(e.title)}</b><p class="xs muted">${esc(e.topic || "")}${c ? " · checked today" : ""}</p><div class="row"><button class="btn soft sm" data-act="check" data-e="${e.id}">${c ? "Checked today ✓" : "Check today"}</button><button class="link xs" data-act="close" data-e="${e.id}">Finish it</button></div></div>`;
      }),
    ].join(""),
    "No projects running right now.",
  );
  h += sec(
    "Your pipeline",
    O.planned.length,
    O.planned.map(wkRow).join(""),
    "Nothing saved for later. Tap “+ Pipeline” on any activity, experiment or project to keep it here.",
  );
  h += sec(
    "Projects coming up",
    O.soon.length,
    O.soon
      .map(
        (x) =>
          `<div class="pk"><span class="eyebrow">${esc(fmt(x.date))} · ${esc(chT(x.u))} · ${x.z > x.n ? `Parts ${x.n}–${x.z}` : `Part ${x.n}`}</span><b>${esc(x.e.title)}</b>${x.e.time ? `<p class="xs muted">${esc(x.e.time)}</p>` : ""}${x.e.need?.length ? `<p class="xs"><b>Get ready:</b> ${x.e.need.map(esc).join(", ")}</p>` : ""}${x.prep.map((q) => `<p class="xs"><b>Prep (${esc(q.when)}):</b> ${esc(q.task)}</p>`).join("")}${taskLine(x.u, x.e.id, x.e.title)}</div>`,
      )
      .join(""),
    "Nothing multi-part starts in the next four weeks.",
  );
  return h;
}
const PLAN_TITLES = {
  queue: "Up next",
  events: "Classes, outings and to-dos",
  calendar: "Bring in your calendars",
  day: "Your day",
  pace: "Pace",
  asks: "DeepKids asks",
};
function plView() {
  const p = ui.sheet.p;
  setSheetTitle(PLAN_TITLES[p] || "Planner");
  if (p === "queue") return queueCard();
  if (p === "calendar") return calendarCard();
  return plPart(p) || `<p class="note">Nothing here yet.</p>`;
}
function plPart(p) {
  let h = "";
  if (p === "asks") {
    const Q = askList();
    if (Q.length)
      h += `<section class="sec"><div class="sech"><h3>DeepKids asks</h3></div><div class="col" style="gap:8px">${Q.map(([q, id, kind]) => `<div class="askitem"><button class="askq" data-act="askq" data-a="${id}" data-k="${kind}" aria-expanded="${ui.askOpen === id}">${blob("var(--sun)", 8, "wow", "", 'width="34" height="34"')}<span>${q}</span>${icon("next")}</button>${ui.askOpen === id ? `<div class="askbox">${askAnswer(id, kind)}</div>` : ""}</div>`).join("")}</div></section>`;
  }
  if (p === "events") {
    const evs = S.events || [],
      tds = (S.todos || []).filter((x) => !x.done);
    h += `<section class="sec"><div class="sech"><h3>Classes, outings and to-dos</h3><button class="link" data-act="toplan">+ Add</button></div>${evs.length || tds.length ? `<div class="tt">${evs.map((e) => `<div class="tcard ${e.kind === "outing" ? "r-out" : "r-" + e.who}"><span class="ic">${icon("event")}</span><span class="m"><b>${esc(e.title)}</b><span>${clock(toMins(e.start))} · ${e.rep === "weekly" ? "every " + e.days.map((d) => DAYN[d]).join(", ") : fmt(e.date)} · ${ROLE[e.kind === "outing" ? "out" : e.who]}</span></span><button class="iconbtn" style="width:38px;height:38px" data-act="delev" data-e="${e.id}" aria-label="Remove ${esc(e.title)}">${icon("close")}</button></div>`).join("")}${tds.map((x) => `<div class="tcard r-${x.who}"><span class="ic">${icon("prep")}</span><span class="m"><b>${esc(x.title)}</b><span>${fmt(x.date)} · any time · ${ROLE[x.who]}</span></span><button class="iconbtn" style="width:38px;height:38px" data-act="tododel" data-t="${x.id}" aria-label="Remove ${esc(x.title)}">${icon("close")}</button></div>`).join("")}</div>` : `<p class="note">Nothing yet. Type them in “Plan your days” above, or add them by hand.</p>`}</section>`;
  }
  if (p === "pace") {
    h += `<section class="sec"><div class="sech"><h3>Pace</h3><span class="xs muted">Change anything and the year re-plans</span></div>${S.subjects
      .map((s) => {
        const sc = schedule(s),
          cur = sc.filter((x) => x.u.level === S.levels[s]),
          l = S.levels[s];
        return `<div class="card ${subjClass(s)}"><div class="sech"><div class="row" style="gap:8px">${sblob(s, "happy", "", 'width="34" height="34"')}<h3>${SUBJ[s]}</h3></div><div class="stepper"><button data-act="lvl" data-s="${s}" data-d="-1" ${l <= 1 ? "disabled" : ""} aria-label="Class down">−</button><span class="sm" style="min-width:64px;text-align:center">Class ${l}</span><button data-act="lvl" data-s="${s}" data-d="1" ${l >= 5 ? "disabled" : ""} aria-label="Class up">+</button></div></div>
     <div class="row"><select class="inp" style="width:auto;height:40px" id="hpd-${s}" data-hpd="${s}" aria-label="${SUBJ[s]} hours a day">${[0.25, 0.5, 0.75, 1, 1.5, 2, 3].map((v) => `<option value="${v}" ${hpdOf(s) === v ? "selected" : ""}>${v} h a day</option>`).join("")}</select><div class="dpick">${[1, 2, 3, 4, 5, 6, 0].map((dd) => `<button aria-pressed="${daysOf(s).includes(dd)}" data-act="day" data-s="${s}" data-d="${dd}">${DAYN[dd]}</button>`).join("")}</div></div>
     <p class="xs muted">${lvlLabel(l)} · ${cur.length} lesson days left at this level${cur.length ? `, finishing around ${fmt(cur[cur.length - 1].date)}` : ""}</p></div>`;
      })
      .join("")}</section>`;
  }
  return h;
}
const qPos = (u) =>
  plannedUnits(u.subj)
    .filter((z) => rank[statusOf(z.k)] < 2 || z.k === u.k)
    .findIndex((z) => z.k === u.k) + 1;
function queueCard() {
  const s = S.subjects.includes(ui.qs) ? ui.qs : S.subjects[0];
  if (!s) return "";
  const extra = (S.extra || {})[s] || [],
    L0 = plannedUnits(s).filter((u) => rank[statusOf(u.k)] < 2),
    L = L0.filter((u, i) => i < 8 || extra.includes(u.k)),
    sh = !!(S.shuffle || {})[s];
  const radio = allUnits()
    .filter((u) => u.subj === s && u.board === "gen" && !plannedUnits(s).some((z) => z.k === u.k))
    .slice(0, 4);
  return `<section class="sec"><div class="sech"><h3>Up next</h3><span class="xs muted">${modeOf() === "books" ? "Syllabus books" : MODES[modeOf()][0]}</span></div>
   <div class="seg">${S.subjects.map((x) => `<button aria-pressed="${x === s}" data-act="qsub" data-s="${x}">${SUBJ[x]}</button>`).join("")}</div>
   <div class="row"><button class="btn ${sh ? "" : "soft"} sm" data-act="shuffle" data-s="${s}">${icon("spark")}Smart shuffle ${sh ? "on" : "off"}</button>${sh ? `<button class="btn soft sm" data-act="reshuffle" data-s="${s}">Shuffle again</button>` : ""}</div>
   <p class="xs muted">${sh ? "Shuffle respects what each topic needs first, and never drops a syllabus chapter." : "Book order."} Extra topics are mixed in between syllabus chapters.</p>
   <div class="col" style="gap:8px">${L.map((u, i) => {
     const T = tagsOf(u)[0];
     return `<div class="qrow ${subjClass(u.subj)}${u.k === ui.flash ? " flash" : ""}"><span class="qn">${L0.indexOf(u) + 1}</span><button class="plain" data-act="chapter" data-k="${u.k}" style="min-width:0"><b class="h4">${esc(u.title)}</b><br><span class="xs muted">${u.board === "gen" ? "DeepKids topic" : esc(T?.txt || u.book)} · ${sessionsFor(u)} days</span></button><span class="row" style="gap:4px;flex-wrap:nowrap">${i ? `<button class="iconbtn" style="width:36px;height:36px" data-act="qnext" data-s="${s}" data-k="${u.k}" aria-label="Do ${esc(u.title)} next">${icon("play")}</button>` : `<span class="pill learning">Next</span>`}<button class="iconbtn" style="width:36px;height:36px" data-act="qlater" data-s="${s}" data-k="${u.k}" aria-label="Move ${esc(u.title)} to later">${icon("next")}</button>${extra.includes(u.k) ? `<button class="iconbtn" style="width:36px;height:36px" data-act="qrem" data-s="${s}" data-k="${u.k}" aria-label="Remove ${esc(u.title)}">${icon("close")}</button>` : ""}</span></div>`;
   }).join("")}</div>
   ${radio.length ? `<div class="sech"><h3 class="fs5">More like this</h3><button class="link" data-act="lt2">Find topics</button></div><div class="row">${radio.map((u) => `<button class="chip ${subjClass(u.subj)}" data-act="qadd" data-s="${s}" data-k="${u.k}">${icon("plus")}${esc(u.title)}</button>`).join("")}</div>` : `<button class="link self-start" data-act="lt2">Find more topics →</button>`}</section>`;
}
const PLAN_VIEWS = { year: "Year", month: "Month", week: "Week" };
function firstDates() {
  const m = {};
  S.subjects.forEach((s) =>
    schedule(s, 400).forEach((x) => {
      if (!m[x.u.k]) m[x.u.k] = x.date;
    }),
  );
  S.log.forEach((l) => {
    if (!m[l.key] || l.date < m[l.key]) m[l.key] = l.date;
  });
  return m;
}
/* The year in words: month by month, each month's weeks, and what each week covers in each subject (with the parts).
   This month opens by itself. */
function yearList(m0) {
  const M = [...Array(12)].map((_, i) => new Date(m0.getFullYear(), m0.getMonth() + i, 1)),
    key = (d) => d.getFullYear() * 12 + d.getMonth(),
    now = key(parse(today)),
    all = S.subjects.flatMap((s) => schedule(s, 400)),
    wk = (d) => addDays(d, -((parse(d).getDay() + 6) % 7));
  return `<section class="yearlist">${M.map((md) => {
    const inM = all.filter((x) => key(parse(x.date)) === key(md));
    if (!inM.length) return "";
    const weeks = [...new Set(inM.map((x) => wk(x.date)))].sort();
    return `<details ${key(md) === now ? "open" : ""}><summary><b>${md.toLocaleString("en-IN", { month: "long", year: "numeric" })}</b> <span class="xs muted">${new Set(inM.map((x) => x.u.k)).size} topics</span></summary>${weeks
      .map((w) => {
        const W = inM.filter((x) => wk(x.date) === w);
        return `<div class="ylweek"><span class="eyebrow">Week of ${fmt(w)}</span>${S.subjects
          .map((s) => {
            const T = new Map();
            W.filter((x) => x.subj === s).forEach((x) => T.set(x.u.k, [...(T.get(x.u.k) || []), x]));
            return [...T.values()]
              .map((L) => {
                const u = L[0].u,
                  parts = L.length === 1 ? `part ${L[0].n}` : `parts ${L[0].n}–${L[L.length - 1].n}`;
                return `<button class="plain ylrow ${subjClass(s)}" data-act="chapter" data-k="${u.k}">${esc(chT(u))} <span class="xs muted">· ${SUBJ[s]} · ${parts} of ${L[0].tot}</span></button>`;
              })
              .join("");
          })
          .join("")}</div>`;
      })
      .join("")}</details>`;
  }).join("")}</section>`;
}
function yearOrbit() {
  const W = 360,
    c = 180,
    fd = firstDates(),
    st0 = parse([S.start, ...S.log.map((l) => l.date)].sort()[0] || today);
  const m0 = new Date(st0.getFullYear(), st0.getMonth(), 1);
  const ang = (ds) => {
    const d = parse(ds);
    return (
      (((d.getFullYear() - m0.getFullYear()) * 12 + d.getMonth() - m0.getMonth() + (d.getDate() - 1) / 31) / 12) *
        Math.PI *
        2 -
      Math.PI / 2
    );
  };
  const pt = (a, r) => [c + Math.cos(a) * r, c + Math.sin(a) * r];
  let o = "";
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2 - Math.PI / 2,
      [x, y] = pt(a + Math.PI / 12, 166),
      [x1, y1] = pt(a, 52),
      [x2, y2] = pt(a, 156),
      md = new Date(m0.getFullYear(), m0.getMonth() + i, 1);
    o += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="2 5"/><text x="${x}" y="${y + 4}" text-anchor="middle" font-family="Fredoka,sans-serif" font-size="11" font-weight="600" fill="var(--muted)">${md.toLocaleDateString(undefined, { month: "short" })}</text>`;
  }
  S.subjects.forEach((s, i) => {
    const r = 66 + i * 24;
    o += `<circle class="ringbg ${subjClass(s)}" cx="${c}" cy="${c}" r="${r}" fill="none" stroke-width="10"/>`;
    plannedUnits(s).forEach((u) => {
      const d = fd[u.k];
      if (!d) return;
      const a = ang(d);
      if (a > Math.PI * 1.5) return;
      const [x, y] = pt(a, r),
        cs = statusOf(u.k),
        dn = rank[cs] >= 2,
        lr = cs === "learning";
      o += `<g class="${subjClass(s)} bead ${lr ? "pulse" : ""}" data-act="chapter" data-k="${u.k}" role="button" aria-label="${esc(u.title)}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${lr ? 7.5 : 6}" fill="${dn || lr ? "var(--c)" : "var(--surface)"}" stroke="var(--c)" stroke-width="2.5"/>${dn ? `<path d="M${(x - 3).toFixed(1)} ${y.toFixed(1)}l2 2 4-4" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>` : ""}</g>`;
    });
  });
  const [nx, ny] = pt(ang(today), 158);
  o += `<line class="orbnow" x1="${c}" y1="${c}" x2="${nx.toFixed(1)}" y2="${ny.toFixed(1)}" stroke="var(--tang)" stroke-width="2.5" stroke-linecap="round"/><circle class="orbnow" cx="${nx.toFixed(1)}" cy="${ny.toFixed(1)}" r="5" fill="var(--tang)"/>`;
  return `<div class="orbitwide"><div><div class="orbit"><svg viewBox="0 0 ${W} ${W}" role="img" aria-label="The year's plan as orbits">${o}${kidBlob("bob", "happy", `x="${c - 26}" y="${c - 26}" width="52" height="52"`)}</svg></div>${calLegend()}<p class="xs muted center">Each ring is a subject; each bead is a topic, in the month it starts. The red line is today. Tap a bead to open it.</p></div><aside class="orbitinfo" id="orbitInfo">${orbitInfo(null)}</aside></div>${yearList(m0)}`;
}
// the box beside the year picture: the unit under the pointer, on a wide screen
// the unit under the pointer on the year's rings: its picture, subject, first line, when it starts, and how to open it
function orbitInfo(k) {
  const u = k && unitByK(k);
  if (!u) return `<p class="sm muted">Point at a dot to see the unit here, with its picture.</p>`;
  const d = firstDates()[k],
    n = sessionsFor(u);
  return `<div class="orbitcard ${subjClass(u.subj)}"><span class="oimg"><img src="${esc(lessonPic(u))}" alt="" loading="lazy"></span><span class="stag">${esc(SUBJ[u.subj] || "")}</span><h3 class="fs6">${esc(chT(u))}</h3><p class="sm muted">${esc(firstSentence(summaryOf(u)))}</p><p class="xs">${STATUS[statusOf(k)]}${d ? ` · starts ${fmt(d)}` : ""} · ${n} session${n === 1 ? "" : "s"}</p><button class="btn sm" data-act="chapter" data-k="${esc(k)}">Open</button></div>`;
}
function orbitHover(e) {
  const g = e.target.closest?.(".bead[data-k]"),
    box = document.getElementById("orbitInfo");
  if (g && box) box.innerHTML = orbitInfo(g.dataset.k);
}
function sessMap() {
  const by = {};
  S.subjects.forEach((s) =>
    schedule(s, 120).forEach((x) =>
      (by[x.date] = by[x.date] || []).push({ s: x.subj, t: chT(x.u), k: x.u.k, n: x.n, tot: x.tot }),
    ),
  );
  S.log.forEach((l) => {
    if (l.date <= today) (by[l.date] = by[l.date] || []).push({ s: l.subj, t: l.title, done: 1 });
  });
  return by;
}
// the same key under every calendar view: one colour per subject, everywhere in the app
const calLegend = () =>
  `<div class="callegend">${S.subjects.map((s) => `<span class="${subjClass(s)}"><i></i>${SUBJ[s]}</span>`).join("")}<span><i class="todo" style="--c:var(--muted)"></i>planned</span><span><i style="--c:var(--muted)"></i>done</span><span><i class="dia"></i>class or outing</span></div>`;
function monthView() {
  const by = sessMap(),
    b = new Date(parse(today));
  b.setDate(1);
  b.setMonth(b.getMonth() + (ui.pm || 0));
  const m = b.getMonth(),
    start = new Date(b);
  start.setDate(1 - ((b.getDay() + 6) % 7));
  let rows = "";
  for (let w = 0; w < 6; w++) {
    let cells = "";
    for (let i = 0; i < 7; i++) {
      const d = new Date(start);
      d.setDate(start.getDate() + w * 7 + i);
      const ds = iso(d),
        inM = d.getMonth() === m,
        L = by[ds] || [],
        ev = eventsOn(ds).length;
      cells += `<button class="mday ${inM ? "" : "out"} ${ds === today ? "today" : ""}" data-act="pday" data-d="${ds}"><b>${d.getDate()}</b><span class="beads">${L.map((x) => `<i class="${subjClass(x.s)} ${x.done ? "ok" : ""}"></i>`).join("")}${ev ? `<i class="ev"></i>` : ""}</span></button>`;
    }
    rows += `<div class="mrow">${cells}</div>`;
    if (new Date(start.getFullYear(), start.getMonth(), start.getDate() + (w + 1) * 7).getMonth() !== m && w >= 3)
      break;
  }
  return `<div class="pager"><button class="iconbtn" data-act="pmon" data-d="-1" aria-label="Previous month">${icon("back")}</button><h3 class="fs6">${b.toLocaleDateString(undefined, { month: "long", year: "numeric" })}</h3><button class="iconbtn" data-act="pmon" data-d="1" aria-label="Next month">${icon("next")}</button></div><div class="mhead">${["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].map((x) => `<span>${x}</span>`).join("")}</div><div class="month">${rows}</div>${calLegend()}<p class="xs muted center">Tap a day to see it.</p>`;
}
// The week as a list, one day under the other, each lesson with its part
function weekView() {
  const by = sessMap(),
    m = parse(monday());
  m.setDate(m.getDate() + 7 * (ui.week || 0));
  const days = [...Array(7)].map((_, i) => {
    const d = new Date(m);
    d.setDate(m.getDate() + i);
    return iso(d);
  });
  return `<div class="pager"><button class="iconbtn" data-act="wk2" data-d="-1" aria-label="Previous week">${icon("back")}</button><h3 class="fs6">${ui.week ? "Week of " + fmt(days[0]) : "This week"}</h3><button class="iconbtn" data-act="wk2" data-d="1" aria-label="Next week">${icon("next")}</button></div><div class="weeklist">${days
    .map((d) => {
      const L = by[d] || [],
        ev = eventsOn(d),
        td = todosOn(d).filter((x) => !x.done),
        empty = !L.length && !ev.length && !td.length;
      return `<div class="wday ${d === today ? "today" : ""}"><button class="plain wdayh" data-act="pday" data-d="${d}"><b>${DAYFULL[parse(d).getDay()]}</b> <span class="xs muted">${fmt(d)}${d === today ? " · today" : ""}</span></button>${L.map((x) => `<button class="plain wrow ${subjClass(x.s)} ${x.done ? "ok" : ""}" ${x.k ? `data-act="chapter" data-k="${x.k}"` : ""}>${x.done ? "✓ " : ""}${esc(x.t)} <span class="xs muted">· ${SUBJ[x.s]}${x.n ? ` · part ${x.n} of ${x.tot}` : ""}</span></button>`).join("")}${ev.map((e) => `<span class="wrow r-out">◆ ${e.start ? clock(toMins(e.start)) + " " : ""}${esc(e.title)}</span>`).join("")}${td.map((x) => `<span class="wrow r-you">☐ ${esc(x.title)}</span>`).join("")}${empty ? `<span class="xs muted">${d < (S.start || today) ? "Before your plan began" : "Free day"}</span>` : ""}</div>`;
    })
    .join("")}</div>${calLegend()}`;
}
function dayView() {
  const d = ui.pday || today;
  return `${ui.pv === "day" ? `<button class="link sm" data-act="pv" data-v="month">‹ Back to the month</button>` : ""}<div class="pager"><button class="iconbtn" data-act="pdd" data-d="-1" aria-label="Previous day">${icon("back")}</button><h3 class="fs6">${d === today ? "Today" : fmt(d)}</h3><button class="iconbtn" data-act="pdd" data-d="1" aria-label="Next day">${icon("next")}</button></div>${timeline(d)}`;
}
// questions DeepKids asks: [text, id, what answering opens]. Each is answered right under it, then it goes away
function askList() {
  const Q = [],
    done = S.asked || {},
    add = (q, id, kind) => done[id] || Q.push([q, id, kind]);
  if (!S.parent?.name) add("What should we call you?", "name", "parent");
  if (!(S.events || []).some((e) => e.kind === "class" || e.kind === "online"))
    add(
      `Does ${esc(S.child || "your child")} go to any classes or tuitions? Tell us the days and times.`,
      "classes",
      "class",
    );
  if (!(S.alarm || {}).time) add("When do you usually wake up?", "wake", "parent");
  add("Any holidays, trips or family events coming up this month?", "trips", "outing");
  if (boardsOn().includes("nios")) add("Are you planning to register for NIOS exams this year?", "nios", "remind");
  add(`What does ${esc(S.child || "your child")} love doing these days?`, "loves", "interest");
  return Q.slice(0, 3);
}
// the answer, under the question: a form for the kind of thing it asks about
function askAnswer(id, kind) {
  if (kind === "remind" && !ui.askYes)
    return `<div class="row"><button class="btn sm" data-act="askyes">Yes, remind me</button><button class="btn soft sm" data-act="askskip" data-a="${id}">Not this year</button></div>`;
  return `${quickAdd(today, true)}<button class="link xs" data-act="askskip" data-a="${id}">Not now</button>`;
}
// "Type or speak": write plans in a sentence or send a photo of a timetable, and DeepKids sorts them into the plan
function dumpCard() {
  const D_ = ui.dump || {};
  if (!fxAIOn())
    return `<button class="dumpline" data-act="plus" data-r="chat">${iamFace("mini")}<span class="dlt">Add by chatting with IAm</span><span class="dlplus">🔒 AI</span></button>`;
  return `<div class="dump"><p class="xs muted">Type or speak your plans, or send a photo of a timetable. DeepKids adds them to your plan.</p>
   ${D_.chat?.length || D_.items ? `<div class="chat">${D_.text ? `<div class="bub me">${esc(D_.text.split("\n")[0].slice(0, 200))}${D_.text.includes("\n") ? "…" : ""}</div>` : ""}</div>` : ""}
   ${D_.items ? `<div class="col" style="gap:8px"><span class="xs muted">Here's what we found. Untick anything that's wrong.</span>${D_.items.map((it, i) => `<div class="parsed ${it.keep ? "" : "off"}"><button class="ck ${it.keep ? "on" : ""}" data-act="dkeep" data-i="${i}" aria-label="Keep">${icon("check")}</button><div><input class="ptitle" data-pi="${i}" value="${esc(it.title)}" maxlength="80" aria-label="Name (tap to change)"><p class="xs muted">${esc(parsedLine(it))}</p></div><button class="pill" data-act="dwho" data-i="${i}">${it.type === "have" ? "We have it" : it.type === "interest" ? "Interest" : ROLE[it.who] || "For you"}</button></div>`).join("")}${dumpChat(D_)}<div class="row"><button class="btn green" data-act="dadd">${icon("check")}Add ${D_.items.filter((x) => x.keep).length} to my plan</button><button class="btn line sm" data-act="dclear">Clear</button></div></div>` : dumpChat(D_)}
   ${D_.err ? `<p class="sm err">${esc(D_.err)}</p>` : ""}
   ${needAICard(D_)}
   ${D_.files?.length ? `<div class="row" style="gap:6px"><span class="chip" style="pointer-events:none">${icon("plus")}${D_.files.length} photo${D_.files.length > 1 ? "s" : ""} attached</span><button class="link xs" data-act="dnofiles">Remove</button></div>` : ""}
   <div class="composer tall ${D_.busy ? "busy" : ""}">${IMGOK && SAMPLE ? `<label class="cbtn" aria-label="Add a photo or screenshot">📷<input type="file" id="dumpImg" accept="image/*" multiple hidden></label>` : lockBtn("photo", "cbtn", "📷")}<textarea class="inp" id="dumpText" rows="3" placeholder="${D_.items || D_.chat?.length ? "Add more…" : "Swimming every Tue and Thu, 5 to 6 pm"}">${esc(D_.items ? "" : D_.text || "")}</textarea><button class="send" data-act="dump" aria-label="Sort it into my plan" ${D_.busy ? "disabled" : ""}>${D_.busy ? `<span class="dots"><i></i><i></i><i></i></span>` : icon("next")}</button></div>
   ${D_.busy ? `<p class="xs muted">Reading it and putting it on your plan…</p>` : ""}
   ${SAMPLE ? "" : `<p class="xs muted">Read on this phone, however long: classes, trips, times, days, dates, rest, to-dos and things you own. Reading a photo 📷 uses AI credits.</p>`}
</div>`;
}
// a found item's name can be changed before it goes in
function ptitleInput(e) {
  const t = e.target.closest?.(".ptitle");
  if (t && ui.dump?.items?.[+t.dataset.pi]) ui.dump.items[+t.dataset.pi].title = t.value.trim().slice(0, 80);
}
function parsedLine(it) {
  if (it.type === "have") return "Library · " + (it.category || "other");
  if (it.type === "interest") return "An interest · linked to topics, not put on the calendar";
  if (it.type === "did" || it.type === "said") return "Learning from life · " + fmt(it.date || today);
  if (it.type === "update") {
    const e = (S.events || []).find((z) => z.id === it.id);
    return (
      "Change" +
      (e ? ` “${e.title}”` : "") +
      ": " +
      [
        it.days?.length ? dayList(it.days) : "",
        it.start ? clock(toMins(it.start)) + (it.end ? "–" + clock(toMins(it.end)) : "") : "",
      ]
        .filter(Boolean)
        .join(" · ")
    );
  }
  const when = it.days && it.days.length ? dayList(it.days) : it.date ? fmt(it.date) : "Today";
  return [
    it.type === "tuition" ? "class" : it.type,
    when,
    it.start
      ? clock(toMins(it.start)) + (it.end ? "–" + clock(toMins(it.end)) : "")
      : it.type === "todo" || it.type === "note"
        ? ""
        : "time not set",
    it.note,
  ]
    .filter(Boolean)
    .join(" · ");
}
// One part of the Plan screen; the tabs below put these together
function planPart(k) {
  const v = ui.pv || "week";
  // adding to the plan: one card, picking what it is or typing it (Plus); then DeepKids' questions and everything you've added
  if (k === "add") {
    const Q = askList();
    return (
      `<div class="plangrid"><section class="sec"><div class="card"><h3 class="fs5">Add to your plan</h3><p class="xs muted">Classes, outings, to-dos, reminders. Two ways to add them:</p><div class="seg addmode">${[
        ["pick", "Quick add"],
        ["say", "Type or speak"],
      ]
        .map(
          ([m, n]) =>
            `<button aria-pressed="${(ui.addmode || "pick") === m}" data-act="addmode" data-m="${m}">${n}</button>`,
        )
        .join(
          "",
        )}</div>${ui.addmode === "say" ? dumpCard() : ui.askOpen ? `<p class="xs muted">Answering a question below.</p>` : quickAdd(ui.pday || today)}</div></section>` +
      `<div class="plancol">${Q.length ? plPart("asks") : ""}${ui.sheet?.mode === "told" ? "" : `<section class="sec">${toldView()}</section>`}</div></div>`
    );
  }
  // how the plan is made: times, subjects, levels, pace and the refresher (Plan settings)
  if (k === "tell")
    return `<div id="paceSec">${trackCard()}${dayFitNote()}${subjCard()}${planFold("Daily timetable", "Morning prep, when lessons start, lunch, and which days are free", dayTimesCard())}${planFold("Hours and days for each subject", "How long each subject takes a day, and on which days", plPart("pace"))}<section class="sec">${rfTiming()}</section></div><section class="sec">${acctLine()}</section>`;
  if (k === "cal")
    return `<section class="sec"><div class="seg">${Object.entries(PLAN_VIEWS)
      .map(([kk, nm]) => `<button aria-pressed="${v === kk}" data-act="pv" data-v="${kk}">${nm}</button>`)
      .join(
        "",
      )}</div>${v === "month" ? `<div class="monthwide"><div>${monthView()}</div><div class="monthday">${dayView()}</div></div>` : { year: yearOrbit, week: weekView, day: dayView }[v]()}</section>`;
  if (k === "todo") return todoTab();
  if (k === "queue")
    return (
      queuesView() +
      ((WORK_TYPES[ui.tq] ? ui.tq : "les") === "les"
        ? `<section class="sec"><button class="link self-start" data-act="pacego">Pace and class for each subject →</button></section>`
        : "")
    );
  if (k === "pending") return newView();
  return goingView();
}
/* Shopping: everything the planned lessons need, for tomorrow, the week, the month or the year. The same thing needed by
   several lessons is one line. Ticking it ticks it in the prep lists too. */
const SHOPR = {
  tomorrow: ["Tomorrow", 1],
  week: ["This week", 7],
  month: ["This month", 31],
  year: ["This year", 366],
};
// "paper and a pencil, for the table" and "a sheet of paper and a pencil, for the mat" are one line: what is needed, not what for
const shopName = (name) => name.replace(/(\s*,\s+(to|so that|for (the|a)) |\s+for (the|a) ).*$/i, ""); // what it is for is left off
const shopKey = (name) =>
  shopName(name)
    .toLowerCase()
    .replace(/\(.*?\)/g, "")
    .replace(/\b(a|an|the|some|sheets? of)\b/g, " ")
    .replace(/\s+/g, " ")
    .trim();
function shopItems(r) {
  const [, days] = SHOPR[r],
    from = r === "tomorrow" ? addDays(today, 1) : today,
    to = addDays(today, days),
    G = new Map();
  S.subjects.forEach((s) =>
    schedule(s, days + 1).forEach((x) => {
      if (x.date < from || x.date > to) return;
      prepFor(x.u, x.n, x.tot).forEach((p) => {
        if (LEARNK.has(p.kind) || p.kind === "print") return;
        const name = shopName(p.task.replace(/^(Get|Gather):? /, "")),
          key = shopKey(name) || name.toLowerCase(),
          g = G.get(key) || { name, url: p.url, buy: false, ids: [], first: x.date, lessons: new Set() };
        g.ids.push(p.id);
        g.buy = g.buy || p.kind === "buy";
        g.lessons.add(chT(x.u));
        G.set(key, g);
      });
    }),
  );
  return [...G.values()].map((g) => ({ ...g, got: g.ids.every((id) => S.prep[id]) }));
}
function shopView() {
  const r = SHOPR[ui.shopr] ? ui.shopr : "week",
    L = shopItems(r),
    row = (g) =>
      `<div class="shoprow ${g.got ? "done" : ""}"><button class="ckb" data-act="shoptick" data-ids="${esc(g.ids.join("~"))}" aria-pressed="${g.got}" aria-label="${g.got ? "Got it" : "Mark as got"}: ${esc(g.name)}">${icon("check")}</button><div><b>${esc(g.name)}</b><p class="xs muted">${fmt(g.first)} · ${esc([...g.lessons].slice(0, 2).join(", "))}${g.lessons.size > 2 ? ` and ${g.lessons.size - 2} more` : ""}</p></div>${g.buy ? `<a class="btn soft xs" href="${esc(g.url || AZ(g.name.replace(/\s*\(.*\)$/, "")))}" target="_blank" rel="noopener">🛒 Shop</a>` : ""}</div>`,
    buy = L.filter((g) => g.buy),
    home = L.filter((g) => !g.buy),
    left = L.filter((g) => !g.got);
  return `<section class="sec"><p class="sm muted">Everything your lessons need, so you can shop once. Tick what you have; it ticks off in the daily prep too.</p><div class="seg">${Object.entries(
    SHOPR,
  )
    .map(([k, [n]]) => `<button aria-pressed="${r === k}" data-act="shopr" data-r="${k}">${n}</button>`)
    .join("")}</div></section>
   <section class="sec">${
     L.length
       ? `${buy.length ? `<h3>To buy · ${buy.filter((g) => !g.got).length} left</h3><div class="card" style="gap:0">${buy.map(row).join("")}</div>` : ""}${home.length ? `<h3>From home · ${home.filter((g) => !g.got).length} left</h3><div class="card" style="gap:0">${home.map(row).join("")}</div>` : ""}
   ${left.length ? `<div class="row"><button class="btn sm" data-act="shopcopy" data-r="${r}">Copy the list</button></div><p class="xs muted">Paste it into WhatsApp, BigBasket or Amazon. Each 🛒 opens that item on Amazon, to add to your cart.</p>` : `<p class="sm">You have everything for ${SHOPR[r][0].toLowerCase()}.</p>`}`
       : `<p class="note">Nothing to buy or gather for ${SHOPR[r][0].toLowerCase()}.</p>`
   }</section>`;
}
// Plan: Calendar, Up next, To finish, Shopping, Refresher, and Plan settings
function viewPlanner() {
  const k = seg("week"),
    head = pageHead("Plan") + segBar("week") + `</section>`;
  // Planner: tell DeepKids the week, its questions, your classes and to-dos
  if (k === "days")
    return (
      head +
      planPart("add") +
      `<details class="sec fxfold"><summary><b>To-dos and other plans</b></summary>${planPart("todo")}</details>`
    );
  if (k === "cal") {
    ui.pv = ui.pv || "week";
    return head + planPart("cal");
  }
  // Up next: the order of what comes next
  if (k === "next") return head + planPart("queue");
  // To finish: one subject filter, then the two lists one after the other
  if (k === "finish") return head + finishView();
  if (k === "refresh")
    return (
      head +
      `<section class="sec"><div class="sech"><h3>Today's refresher</h3></div>${rfsetBody()}</section>` +
      fxPractiseAll() +
      `<section class="sec">${quizBtn}</section>`
    );
  if (k === "shop") return head + shopView();
  return head + planPart("tell");
}
async function runDump() {
  const ta = document.getElementById("dumpText"),
    D_ = (ui.dump = ui.dump || {}),
    typed = (ta?.value || "").trim(),
    text = (
      D_.items && typed && D_.text && !D_.text.includes(typed) ? D_.text + "\n" + typed : typed || D_.text || ""
    ).trim();
  D_.text = text;
  // the phone reads it first, for everyone; AI only for a photo, or a part the phone can't read
  if (!SAMPLE || (text && !D_.files?.length && !readOnPhone(text).left.length)) {
    if (!text) {
      D_.err = "Type something first.";
      sfx("no");
      return render();
    }
    localDump(text);
    return;
  }
  if (!text && !D_.files?.length) {
    D_.err = "Type something or add a photo first.";
    sfx("no");
    return render();
  }
  D_.busy = true;
  D_.err = "";
  render();
  const prompt = `You are the planning helper inside DeepKids, a homeschool planner used by a parent in India. Today is ${new Date().toLocaleDateString("en-IN", { weekday: "long" })} ${today}. The child is ${S.child || "the child"}, age ${S.age}. The day's lessons start at ${dayDefaults().start}; lunch is at ${dayDefaults().lunch}.
Routines and classes already in the plan:
${routinesText()}
The parent wrote the message below${D_.files?.length ? " and attached photos (they may be WhatsApp screenshots, notes, timetables or receipts)" : ""}${D_.chat?.length ? ". It ends with their answers to your earlier questions" : ""}.
Pull out every class, tuition, online class, outing, rest or nap, meal, chore, to-do, exam, reminder, and every learning item the family owns (books, games, electronics, equipment, tools). Also pull out anything the child already did, made or experienced (cooked, gardened, built, visited, watched, played): type "did"; and anything the child said or asked: type "said". Give these their date and, if told, "mins".
Rules:
- Anything that repeats ("every day", "weekdays", "on Mondays") is weekly, with "days" as numbers, 0 = Sunday to 6 = Saturday. "Every day" is [0,1,2,3,4,5,6]; "weekdays" is [1,2,3,4,5]. Never make a repeating thing a todo.
- Rest, naps, sleep and meals are type "rest" or "meal" with a start and end. A time given relative to something ("1 hour rest after tuition") gets real times worked out from that thing's end time, on the same days.
- Times are 24-hour HH:MM. "4pm-5pm" is 16:00–17:00. If only a length is given, set end from it.
- If an item is already in the list above, leave it out. If the message changes one (new time, new days), return {"type":"update","id":"<its id>", with the new fields}.
- "who" is "you" (the parent alone), "kid" (the child alone, parent free), or "both". Classes, tuition, online classes and exams are the child's ("kid") unless the message clearly says the parent goes (like "my yoga class").
- Resolve dates like "tomorrow" or "next Friday" to YYYY-MM-DD.
- A "todo" is a one-off task with no fixed time. A "note" is only for facts that can't go on a calendar.
- Ask a question only when a needed time or day is really missing and can't be worked out. Never ask about something already in the list above. One short question per gap, at most 3.
- Never invent details.
Reply with only JSON: {"items":[{"type":"class|tuition|online|outing|rest|meal|chore|todo|exam|reminder|have|note|update|did|said","mins":null,"id":null,"title":"short title","who":"you|kid|both","date":null,"days":null,"start":null,"end":null,"note":"","category":"book|game|electronics|equipment|tool|other"}],"questions":["..."]}
Message:
"""${text.slice(0, 6000)}"""`;
  try {
    const opt = { modelTier: "quick", cache: false };
    if (D_.files?.length) opt.images = D_.files;
    const r = await SAMPLE.json(prompt, opt);
    D_.items = (Array.isArray(r?.items) ? r.items : [])
      .filter((x) => x && (x.title || x.type === "update"))
      .map((x) => ({
        ...x,
        title: x.title || (S.events || []).find((e) => e.id === x.id)?.title || "Change",
        who: ["you", "kid", "both"].includes(x.who)
          ? x.who
          : ["rest", "class", "tuition", "online", "exam"].includes(x.type)
            ? "kid"
            : "you",
        keep: true,
      }))
      .map(fixItem);
    D_.questions = Array.isArray(r?.questions) ? r.questions.filter((q) => typeof q === "string").slice(0, 3) : [];
    if (D_.items.length) clearIn("dumpText");
    if (!D_.items.length && !D_.questions.length) D_.err = "We couldn't find plans in that. Try adding days and times.";
    sfx(D_.items.length ? "ok" : "no");
  } catch (e) {
    D_.err = aiError(e, "Use quick add below.");
    sfx("no");
  }
  D_.busy = false;
  render();
}
function addParsed() {
  clearIn("dumpText");
  const D_ = ui.dump;
  if (!D_?.items) return;
  let n = 0;
  const got = [];
  D_.items
    .filter((x) => x.keep)
    .forEach((x) => {
      n++;
      const id = newId();
      got.push(x.title + " · " + parsedLine(x));
      if (x.type === "have") {
        S.inv = [...(S.inv || []), { id, name: x.title, cat: x.category || "other", note: x.note || "", from: "told" }];
        return;
      }
      if (x.type === "interest") {
        addInterest(x.title);
        return;
      }
      if (x.type === "did" || x.type === "said") {
        lifeRecord(
          { kind: x.type, title: x.title, text: x.note || "", date: x.date || today, mins: +x.mins || 0 },
          true,
        );
        return;
      }
      if (x.type === "note") {
        S.notes = [...(S.notes || []), { id, text: x.title + (x.note ? ": " + x.note : ""), date: today }];
        return;
      }
      if (x.type === "update") {
        const e = (S.events || []).find((z) => z.id === x.id);
        if (e) {
          if (x.start) e.start = x.start;
          if (x.end) e.end = x.end;
          if (x.days?.length) {
            e.days = x.days;
            e.rep = "weekly";
            e.date = null;
          }
          if (x.date && !x.days?.length) {
            e.date = x.date;
          }
          if (x.title && x.title !== "Change") e.title = x.title;
        }
        return;
      }
      const kind =
          { class: "class", tuition: "class", online: "online", outing: "outing", rest: "rest", meal: "meal" }[
            x.type
          ] || "other",
        rep = x.days?.length ? "weekly" : "once";
      if (x.start || rep === "weekly" || kind !== "other") {
        const end = x.start ? (x.end && toMins(x.end) > toMins(x.start) ? x.end : clock24(toMins(x.start) + 60)) : null;
        S.events = [
          ...(S.events || []),
          {
            id,
            title: x.title,
            kind,
            who: x.who,
            start: x.start || null,
            end,
            rep,
            date: rep === "weekly" ? null : x.date || today,
            days: x.days || [],
            from: today,
            note: x.note || "",
          },
        ];
      } else
        S.todos = [
          ...(S.todos || []),
          { id, title: x.title, who: x.who, date: x.date || today, note: x.note || "", done: false },
        ];
    });
  S.said = [
    ...(S.said || []),
    {
      id: newId(),
      at: Date.now(),
      date: today,
      text: (D_.text || "").slice(0, 2000),
      chat: D_.chat || [],
      added: got,
    },
  ].slice(-300);
  ui.dump = {};
  sfx("win");
  toast(`Added ${n} to your plan · see Plan → Calendar → To-dos and other plans`);
  commit();
}
const clock24 = (m) => String(Math.floor(m / 60) % 24).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0");

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  qsub(b, e, a, k) {
    ui.qs = b.dataset.s;
    sfx("tap");
    render();
  },
  shuffle(b, e, a, k) {
    const s = b.dataset.s;
    S.shuffle = { ...(S.shuffle || {}), [s]: !(S.shuffle || {})[s] };
    S.seed = { ...(S.seed || {}), [s]: Math.floor(Math.random() * 9999) };
    sfx("flip");
    toast(S.shuffle[s] ? "Topics will now come in a mixed order" : "Topics are back in book order");
    commit();
  },
  reshuffle(b, e, a, k) {
    const s = b.dataset.s;
    S.seed = { ...(S.seed || {}), [s]: Math.floor(Math.random() * 9999) };
    sfx("flip");
    toast("Mixed up again");
    commit();
  },
  qlater(b, e, a, k) {
    const s = b.dataset.s;
    S.later = { ...(S.later || {}), [s]: [...((S.later || {})[s] || []).filter((x) => x !== k), k] };
    S.next = { ...(S.next || {}), [s]: ((S.next || {})[s] || []).filter((x) => x !== k) };
    sfx("flip");
    toast("Moved to later");
    commit();
  },
  qrem(b, e, a, k) {
    const s = b.dataset.s;
    S.extra = { ...(S.extra || {}), [s]: ((S.extra || {})[s] || []).filter((x) => x !== k) };
    S.next = { ...(S.next || {}), [s]: ((S.next || {})[s] || []).filter((x) => x !== k) };
    sfx("flip");
    toast("Taken out of Up next");
    commit();
  },
  qadd(b, e, a, k) {
    ui.flash = k;
    setTimeout(() => {
      ui.flash = null;
    }, 2500);
    setTimeout(() => document.querySelector(".flash")?.scrollIntoView({ block: "center", behavior: "smooth" }), 120);
    const s = b.dataset.s;
    S.extra = { ...(S.extra || {}), [s]: [...new Set([...((S.extra || {})[s] || []), k])] };
    sfx("ok");
    commit();
    toast(`Added to the ${SUBJ[s]} queue as no. ${qPos(unitBy(k)) || "–"}. Find it in Plan → Lesson plan.`, 5000);
    if (sheet.open) renderSheet();
  },
  lt2(b, e, a, k) {
    ui.lt = "topics";
    tab = "library";
    render();
    scrollTo(0, 0);
  },
  chapter(b, e, a, k) {
    sfx("flip");
    if (b.dataset.t) ui.ctab[k] = b.dataset.t;
    openSheet({ mode: "chapter", k });
    if (b.dataset.id) pkShow(b.dataset.id);
  },
  tododel(b, e, a, k) {
    S.todos = (S.todos || []).filter((z) => z.id !== b.dataset.t);
    sfx("flip");
    toast("Removed from your list");
    commit();
  },
  pv(b, e, a, k) {
    ui.pv = b.dataset.v;
    sfx("tap");
    render();
  },
  pday(b, e, a, k) {
    ui.pday = b.dataset.d;
    // on a wide screen the month stays and the day opens beside it
    if (!(ui.pv === "month" && matchMedia("(min-width: 900px)").matches)) ui.pv = "day";
    sfx("tap");
    render();
  },
  pdd(b, e, a, k) {
    ui.pday = addDays(ui.pday || today, +b.dataset.d);
    sfx("tap");
    render();
  },
  pmon(b, e, a, k) {
    ui.pm = (ui.pm || 0) + +b.dataset.d;
    sfx("tap");
    render();
  },
  wk2(b, e, a, k) {
    ui.week = (ui.week || 0) + +b.dataset.d;
    sfx("tap");
    render();
  },
  dump(b, e, a, k) {
    sfx("tap");
    runDump();
  },
  dkeep(b, e, a, k) {
    const it = ui.dump.items[+b.dataset.i];
    it.keep = !it.keep;
    sfx("tap");
    render();
  },
  dwho(b, e, a, k) {
    const it = ui.dump.items[+b.dataset.i];
    if (it.type !== "have") {
      it.who = { you: "kid", kid: "both", both: "you" }[it.who] || "you";
      sfx("tap");
      render();
    }
  },
  dadd(b, e, a, k) {
    addParsed();
  },
  dclear(b, e, a, k) {
    ui.dump = {};
    render();
  },
  // a question opens its answer right under it; parent questions open the parent sheet
  askq(b, e, a, k) {
    const id = b.dataset.a,
      kind = b.dataset.k;
    if (kind === "parent") return openSheet({ mode: "parent" });
    ui.askOpen = ui.askOpen === id ? null : id;
    ui.askYes = false;
    ui.qkind = kind;
    ui.qdraft = kind === "remind" ? { t: "Register for NIOS exams" } : null;
    sfx("tap");
    render();
  },
  askyes(b, e, a, k) {
    ui.askYes = true;
    render();
  },
  askskip(b, e, a, k) {
    S.asked = { ...(S.asked || {}), [b.dataset.a]: 1 };
    ui.askOpen = null;
    toast("Okay, we won't ask about this again");
    commit();
  },
  ted(b, e, a, k) {
    ui.ted = b.dataset.id;
    if (!b.dataset.id) {
      sfx("ok");
      commit();
    } else render();
  },
  evday(b, e, a, k) {
    const ev = (S.events || []).find((x) => x.id === b.dataset.id);
    if (ev) {
      const d = +b.dataset.d,
        set = new Set(ev.rep === "weekly" ? ev.days : []);
      set.has(d) ? set.delete(d) : set.add(d);
      if (set.size) {
        ev.days = [...set];
        ev.rep = "weekly";
        ev.date = null;
      } else {
        ev.rep = "once";
        ev.days = [];
        ev.date = ev.date || today;
      }
      sfx("tap");
      commit();
    }
  },
  evwho(b, e, a, k) {
    const ev = (S.events || []).find((x) => x.id === b.dataset.id);
    if (ev) {
      ev.who = b.dataset.w;
      sfx("tap");
      commit();
    }
  },
  evdel(b, e, a, k) {
    S.events = (S.events || []).filter((x) => x.id !== b.dataset.id);
    ui.ted = "";
    sfx("flip");
    toast("Removed");
    commit();
  },
  tddel(b, e, a, k) {
    S.todos = (S.todos || []).filter((x) => x.id !== b.dataset.id);
    sfx("flip");
    toast("Removed from your list");
    commit();
  },
  notedel(b, e, a, k) {
    S.notes = (S.notes || []).filter((x) => x.id !== b.dataset.id);
    sfx("flip");
    toast("Note deleted");
    commit();
  },
  toplan(b, e, a, k) {
    const dl = document.getElementById("sheet");
    ui.sheet = null;
    if (dl?.open) dl.close();
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "days" };
    render();
    setTimeout(() => {
      const t = document.getElementById("dumpText");
      if (t) {
        t.scrollIntoView({ block: "center" });
        t.focus();
      }
    }, 200);
  },
  shopr(b, e, a, k) {
    ui.shopr = b.dataset.r;
    sfx("tap");
    render();
  },
  shoptick(b, e, a, k) {
    const ids = b.dataset.ids.split("~"),
      got = b.getAttribute("aria-pressed") === "true";
    S.prep = { ...S.prep, ...Object.fromEntries(ids.map((id) => [id, got ? 0 : today])) };
    sfx(got ? "tap" : "tick");
    commit();
  },
  shopcopy(b, e, a, k) {
    const L = shopItems(b.dataset.r).filter((g) => !g.got),
      txt = `${SHOPR[b.dataset.r][0]}, for ${S.child || "our"} lessons:\n` + L.map((g) => "• " + g.name).join("\n");
    navigator.clipboard?.writeText(txt).then(
      () => toast("Copied. Paste it anywhere."),
      () => toast("Couldn't copy here"),
    );
  },
  addmode(b, e, a, k) {
    ui.addmode = b.dataset.m;
    sfx("tap");
    render();
  },
  dnofiles(b, e, a, k) {
    if (ui.dump) ui.dump.files = [];
    sfx("flip");
    render();
  },
  qpick(b, e, a, k) {
    ui.qpick = b.dataset.r || null;
    sfx("tap");
    render();
    if (sheet.open) renderSheet();
  },
  qput(b, e, a, k) {
    const ty = b.dataset.ty,
      r = b.dataset.r,
      n = qPut(ty, b.dataset.s, r, b.dataset.w);
    ui.qpick = null;
    ui.flash = r;
    setTimeout(() => {
      ui.flash = null;
    }, 2500);
    sfx("ok");
    toast(
      `${b.dataset.w === "first" ? "Put first" : "Added at the end"}: no. ${n} in the ${ty === "les" ? SUBJ[b.dataset.s] : WORK_TYPES[ty][0].toLowerCase()} queue. See Plan → Queue.`,
      4500,
    );
    render();
    if (sheet.open) renderSheet();
  },
  qmv(b, e, a, k) {
    const ty = b.dataset.ty,
      s = b.dataset.s,
      L = qItems(ty, s).map((x) => x.ref),
      i = L.indexOf(b.dataset.r),
      j = i + +b.dataset.d;
    if (i < 0 || j < 0 || j >= L.length) return;
    [L[i], L[j]] = [L[j], L[i]];
    ui.flash = b.dataset.r;
    setTimeout(() => {
      ui.flash = null;
    }, 1500);
    sfx("tap");
    setOrder(ty, s, L);
  },
  qshuf(b, e, a, k) {
    const ty = b.dataset.ty,
      s = b.dataset.s;
    if (ty === "les") {
      S.next = { ...(S.next || {}), [s]: [] };
      S.shuffle = { ...(S.shuffle || {}), [s]: true };
      S.seed = { ...(S.seed || {}), [s]: Math.floor(Math.random() * 9999) };
      sfx("flip");
      commit();
      toast("Shuffled. Each topic still comes after what it needs first.");
    } else {
      const L = qItems(ty, s).map((x) => x.ref);
      for (let i = L.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [L[i], L[j]] = [L[j], L[i]];
      }
      sfx("flip");
      setOrder(ty, s, L);
      toast("Shuffled");
    }
  },
  qx(b, e, a, k) {
    const ty = b.dataset.ty,
      r = b.dataset.r,
      key = r.slice(r.indexOf(":") + 1);
    if (ty !== "les" && b.dataset.how !== "skip") {
      unQueue(ty, key);
      sfx("flip");
      commit();
      if (sheet.open) renderSheet();
      toast("Taken out of the queue");
      return;
    }
    if (ty === "les") {
      const s = b.dataset.s;
      S.extra = { ...(S.extra || {}), [s]: ((S.extra || {})[s] || []).filter((x) => x !== key) };
      S.next = { ...(S.next || {}), [s]: ((S.next || {})[s] || []).filter((x) => x !== key) };
    } else {
      const W = weekSt();
      W[key] = { ...(W[key] || {}), st: "skip" };
      workQueue()[ty] = (workQueue()[ty] || []).filter((x) => x !== r);
    }
    sfx("flip");
    commit();
    toast("Taken out. You can bring it back from its chapter.");
  },
  tdtick(b, e, a, k) {
    const x = (S.todos || []).find((z) => z.id === b.dataset.t);
    if (x) {
      x.done = !x.done;
      x.doneOn = x.done ? today : null;
      sfx(x.done ? "tick" : "flip");
      commit();
    }
  },
  subtog(b, e, a, k) {
    const s = b.dataset.s,
      on = S.subjects.includes(s);
    if (!subjOpen(S.board, boardsOn(), s)) return toast(`${SUBJ[s]} is not open on this track yet`);
    if (on && S.subjects.length < 2) {
      sfx("no");
      toast("Keep at least one subject");
      return;
    }
    S.subjects = on ? S.subjects.filter((x) => x !== s) : SUBJ_KEYS.filter((x) => x === s || S.subjects.includes(x));
    if (!on) {
      S.levels = { ...S.levels, [s]: S.levels?.[s] || S.levels?.sci || 1 };
    }
    sfx(on ? "flip" : "ok");
    commit();
    toast(on ? `${SUBJ[s]} left out. Its progress is kept.` : `${SUBJ[s]} added. It's in Today and the Queue now.`);
  },
  pacego(b, e, a, k) {
    navPush();
    ui.seg = { ...(ui.seg || {}), week: "family" };
    sfx("flip");
    render();
    setTimeout(() => document.getElementById("paceSec")?.scrollIntoView({ behavior: "smooth", block: "start" }), 60);
  },
  ist(b, e, a, k) {
    const key = k + "|" + b.dataset.id,
      W = weekSt(),
      w = W[key] || {},
      to = b.dataset.to;
    if (to === "none") {
      if (w.st !== "planned") delete w.st;
      W[key] = w;
    } else if (to === "skip") W[key] = { ...w, st: "skip" };
    else if (to === "undo") {
      if (S.tasks[k + "#" + b.dataset.id]) delete S.tasks[k + "#" + b.dataset.id].ws;
      delete w.st;
      W[key] = w;
    }
    sfx("flip");
    commit();
    if (sheet.open) renderSheet();
    toast(to === "skip" ? "Marked not doing" : to === "undo" ? "Back to not finished" : "Done");
  },
  qall(b, e, a, k) {
    ui.qall = !ui.qall;
    sfx("tap");
    render();
  },
  qzresume(b, e, a, k) {
    sfx("flip");
    ui.qrun = { ...S.qzopen.run, i: S.qzopen.run.res.length, cur: null };
    ui.qzv = null;
    openSheet({ mode: "quizz" });
  },
  dts(b, e, a, k) {
    ui.dts = b.dataset.s;
    sfx("tap");
    render();
  },
  dtreset(b, e, a, k) {
    const sc = ui.dts || "all";
    if (sc[0] === "w") {
      const w = { ...(S.dayW || {}) };
      delete w[sc.slice(1)];
      S.dayW = w;
    } else if (sc.startsWith("d:")) {
      const o = { ...(S.dayOver || {}) };
      delete o[sc.slice(2)];
      S.dayOver = o;
    }
    sfx("flip");
    toast("Back to the usual plan");
    commit();
  },
  wfguide(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "wfguide" });
  },
  tqt(b, e, a, k) {
    ui.tq = b.dataset.t;
    ui.qpick = null;
    sfx("tap");
    render();
  },
  qzs(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "qzs", k, n: +b.dataset.n });
  },
  lvl(b, e, a, k) {
    const s = b.dataset.s;
    S.levels[s] = Math.min(5, Math.max(1, S.levels[s] + +b.dataset.d));
    sfx("tick");
    toast(`${SUBJ[s]} is now Class ${DATA.levels[S.levels[s]].cls}`);
    commit();
  },
  day(b, e, a, k) {
    const s = b.dataset.s,
      d = +b.dataset.d,
      cur = new Set(daysOf(s));
    cur.has(d) ? cur.delete(d) : cur.add(d);
    if (cur.size) {
      S.days = { ...S.days, [s]: [...cur].sort() };
      sfx("tap");
      commit();
    }
  },
  close(b, e, a, k) {
    const x = S.exps.find((x) => x.id === b.dataset.e);
    if (x) {
      x.closed = true;
      x.end = today;
      sfx("win");
      confetti();
      toast("Finished: " + x.title);
      commit();
    }
  },
});

/* Learning from life: classes, outings, cooking, gardening, something the child said. Each one is kept as a moment,
   linked to the topics it teaches (badminton: forces and materials; music: sound and patterns), counted as hours,
   built up into skills, offered to the queue, and shown in Progress and on the transcript. */
const LIFEK = {
  did: ["🧺", "Did"],
  said: ["💬", "Said or asked"],
  went: ["🚌", "Went somewhere"],
  class: ["🏸", "Class or practice"],
};
const SKILLCAT = {
  sport: "Sport",
  movement: "Movement",
  music: "Music",
  art: "Art and craft",
  language: "Language",
  mind: "Thinking games",
  life: "Life skills",
  other: "Other",
};
const lifeSt = () => (S.moments = S.moments || []);
// the child's interests ("dinosaurs", "stitching"): kept apart from the calendar, each linked to topics
const intSt = () => (S.interests = S.interests || []);
// an interest finds its topics and spreads them through Up next, so there is nothing more to do
function addInterest(t) {
  t = t.trim();
  if (!t || intSt().some((x) => x.t.toLowerCase() === t.toLowerCase())) return;
  const x = { id: newId(), t, date: today, links: lifeGuess(t).links, queued: [] };
  intSt().push(x);
  intQueue(x);
  return x;
}
// the interest's topics not yet in Up next go in, spread out; lead 0 puts newly written ones in the first slot
function intQueue(x, lead = 2) {
  const L = x.links.filter((l) => !x.queued.includes(l.k) && lifeTarget(l.k).u),
    msg = qLinked(
      L.map((l) => lifeTarget(l.k).u),
      lead,
    );
  x.queued = [...x.queued, ...L.map((l) => l.k)];
  return L.length ? msg : "";
}
// a unit written after an interest was added joins it, and goes into Up next ahead of the usual spread. The first time, only
// interests the family already queued are filled in
function intSync() {
  const stamp = Object.keys(DATA.units || {}).length + ":" + DATA.items.length;
  if (!S?.setup || S.intStamp === stamp) return;
  const had = !!S.intStamp,
    fresh = [];
  S.intStamp = stamp;
  intSt().forEach((x) => {
    const more = lifeGuess(x.t).links.filter((l) => !x.links.some((y) => y.k === l.k));
    if (!more.length) return;
    x.links = [...x.links, ...more];
    if (had || x.queued.length) {
      intQueue(x, 0);
      fresh.push(x.t);
    }
  });
  save();
  if (fresh.length) toast(`New topics for ${fresh.join(", ")} are in Up next`, 5000);
}
const lifeBy = (id) => lifeSt().find((m) => m.id === id);
// the topics a moment can link to: every DeepKids unit, and the maths, English, Hindi and social topic tags
// (app/content/life/tags.json), each of which stands for its chapters in every board
function lifePool() {
  return [
    ...Object.entries(DATA.units || {}).map(([id, x]) => ({ k: "unit|" + id, s: id.split(".")[0], t: x.title })),
    ...(DATA.life?.tags || []).map((t) => ({ k: t.id, s: t.subj, t: t.name })),
  ];
}
// what a link points to: a unit, or a tag and the chapter that teaches it on the family's board, nearest the child's level
function lifeTarget(k) {
  const tag = (DATA.life?.tags || []).find((t) => t.id === k);
  if (!tag) return { u: unitBy(k), name: unitBy(k) && chT(unitBy(k)) };
  const lv = S.levels?.[tag.subj] || 3,
    u = tag.chapters
      .map(unitBy)
      .filter((x) => x && boardsOn().includes(x.board) && S.subjects.includes(x.subj))
      .sort((a, b) => Math.abs(a.level - lv) - Math.abs(b.level - lv))[0];
  return { u, tag, name: tag.name };
}
const lifeSubj = (k) => {
  const x = lifeTarget(k);
  return SUBJ[x.u?.subj || x.tag?.subj] || (x.tag?.subj === "social" ? "Social studies" : "");
};
// only what happened: "Did not cook dosa; we watched a movie instead" keeps the movie, "space but not dinosaurs"
// keeps space. A clause that says it didn't happen is dropped.
const LIFE_NOT = /\b(not|never|no|nothing|without|skipped|didn'?t|couldn'?t|wasn'?t|weren'?t|won'?t|cannot)\b/;
const lifeHappened = (text) =>
  text
    .split(/[;.,\n]|\bbut\b|\bexcept\b|\binstead\b/i)
    .filter((c) => !LIFE_NOT.test(c.toLowerCase()))
    .join(". ");
// the units and tags whose title, topic or summary share the most words with these (skipping keys already chosen);
// with topics named, only units in those topics, so "pressure" in a cooker never lands on blood pressure
function lifeUnitsFor(words, chosen, n, topics) {
  const W = [...words].filter((w) => !SHELF_SKIP.has(w));
  if (!W.length) return [];
  return lifePool()
    .filter((p) => !topics || topics.includes(DATA.units?.[p.k.slice(5)]?.topic))
    .map((p) => {
      const x = DATA.units?.[p.k.slice(5)],
        head = shelfWords([p.t, x?.topic, x?.subtopic].join(" ")),
        about = shelfWords([x?.summary?.text, ...(x?.parts || []).map((q) => q[1])].join(" "));
      return { k: p.k, n: W.filter((w) => head.has(w)).length * 2 + W.filter((w) => about.has(w)).length };
    })
    .filter((p) => p.n && !chosen.some((l) => l.k === p.k))
    .sort((a, b) => b.n - a.n)
    .slice(0, n)
    .map((p) => p.k);
}
// one slip of the keyboard still matches ("atheletics" is "athletics"): the same but for one letter more, fewer, different or swapped
const lifeNear = (a, b) => {
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  while (i < a.length && a[i] === b[i]) i++;
  return (
    a.slice(i + 1) === b.slice(i + 1) ||
    a.slice(i + 1) === b.slice(i) ||
    a.slice(i) === b.slice(i + 1) ||
    (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2))
  );
};
// the library first (activities parents write about, each with its topics), then the parent's words against what
// each unit and tag is about
function lifeGuess(text) {
  text = lifeHappened(text);
  if (!text.trim()) return { skill: null, cat: null, links: [], known: true };
  const t = text.toLowerCase(),
    words = t.match(/[a-z]{7,}/g) || [],
    has = (w) =>
      new RegExp("\\b" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b").test(t) ||
      (w.length >= 7 && !w.includes(" ") && words.some((x) => lifeNear(x, w))),
    A = (DATA.life?.acts || [])
      .map((a) => ({
        a,
        n:
          a.words.filter(has).length +
          (has(a.name.toLowerCase()) ? 2 : 0) +
          // a one- or two-word interest ("art", "space") also matches the activities named after it
          (t.split(/\s+/).length <= 2 && a.name.toLowerCase().split(/\W+/).includes(t.trim()) ? 1 : 0),
      }))
      .filter((x) => x.n)
      .sort((x, y) => y.n - x.n)
      .slice(0, 2)
      .map((x) => x.a),
    links = [];
  A.forEach((a) => a.links.forEach((l) => links.some((x) => x.k === l.k) || links.push({ k: l.k, why: l.why || "" })));
  if (links.length < 3)
    lifeUnitsFor(shelfWords(text), links, 3 - links.length).forEach((k) => links.push({ k, why: "" }));
  return {
    skill: A.find((a) => a.skill)?.skill || null,
    cat: A.find((a) => a.skillcat)?.skillcat || null,
    links: links.slice(0, 6),
    known: A.length > 0,
  };
}
// the library's topics first; with AI on, DeepKids also explains what they did, and the units whose ideas it names follow
async function lifeLink(m) {
  const given = m.links || [],
    g = lifeGuess(m.title + " " + (m.text || ""));
  m.cat = m.cat || g.cat;
  if (m.kind === "class" || m.kind === "did") m.skill = m.skill || g.skill;
  m.links = g.links;
  await lifeAsk(m);
  // a link the caller already knew (a photo filed under a chapter) stays first
  m.links = [...given, ...m.links.filter((l) => !given.some((x) => x.k === l.k))].slice(0, 6);
}
// AI explains what they did (how the pressure cooker works, why unsoaked dal takes longer) and names the ideas in it;
// the app, not the AI, finds the units that teach those ideas
async function lifeAsk(m) {
  delete m.noExplain;
  if (!SAMPLE || !fxAIOn()) {
    m.noExplain = "plus";
    return;
  }
  const prompt = `A parent home-schooling a child aged ${S.age || "6 to 10"} in India told us about this:
Kind: ${LIFEK[m.kind][1]}. Title: ${m.title}. Details: ${m.text || "(none)"}. Time: ${m.mins || 0} minutes.
Explain the actual thing they did, as a great teacher would to the parent and child together. Use only what really happened: if they say something did not happen, or was only talked about, leave it out. If it was rest or sleep, explain why the body needs it.
Write 3 to 5 short parts. Each has a plain heading that is a question or a name for the idea (for example "How does a pressure cooker cook faster?" or "Why does dal that was not soaked take longer than rice?") and 2 to 4 plain sentences that really explain it, with the true reason, using what is in their kitchen, home or street. Go specific to this activity, not general facts about the topic.
Rules: no baby talk and no false simplifying; say "we think" or "some people say" where people disagree; credit Indian knowledge and the people who did the work where it fits; any living being, and cells, germs and other life, is "who" or "she/he/they", never "it".
Then list 3 to 6 science or maths ideas the explanation used, each in one to three plain words ("pressure", "boiling point", "fermentation"), and name the 1 to 3 subjects below that teach them, copied exactly: ${[...new Set(Object.values(DATA.units || {}).map((x) => x.topic))].join("; ")}.
If this is a skill the child is building (a sport, instrument, art, dance, language, a game like chess, cooking), name the skill in one or two words ("Badminton", "Carnatic singing") and pick its kind: sport, movement, music, art, language, mind, life or other. Otherwise the skill is null.
Reply with only JSON: {"explain":[{"h":"<heading>","p":"<text>"}],"concepts":["<idea>"],"topics":["<subject>"],"skill":null,"cat":null}`;
  try {
    const r = await SAMPLE.json(prompt, { modelTier: "default", cache: false }),
      E = (r?.explain || []).filter((x) => x?.h && x?.p).slice(0, 5);
    if (E.length) m.explain = E.map((x) => ({ h: String(x.h).slice(0, 120), p: String(x.p).slice(0, 700) }));
    const U = lifeUnitsFor(
      shelfWords((r?.concepts || []).slice(0, 6).join(" ")),
      m.links,
      6,
      r?.topics?.length ? r.topics : null,
    );
    // the units for this activity's ideas come before the library's wider guesses
    m.links = [...U.map((k) => ({ k, why: "" })), ...m.links].slice(0, 6);
    if (r?.skill && !m.skill) m.skill = String(r.skill).slice(0, 40);
    if (r?.cat && SKILLCAT[r.cat]) m.cat = r.cat;
  } catch (e) {
    m.noExplain = aiError(e);
  }
}
// a class or practice builds a skill named after it; tuition in a school subject doesn't
const lifeSkillOf = (title) =>
  /tuition|coaching|homework|maths|math|science|english|hindi|school/i.test(title) ? null : title.trim().slice(0, 40);
// saves a moment and finds its topics; quiet (a class just marked done) skips showing them
async function lifeRecord(m, quiet) {
  m = { id: newId(), date: today, links: [], queued: [], ...m };
  if (m.kind === "class" && !m.skill) m.skill = lifeSkillOf(m.title);
  // checking in on the same class again replaces that day's moment
  S.moments = lifeSt().filter((x) => !(m.ev && x.ev === m.ev && x.date === m.date));
  S.moments.push(m);
  commit();
  // the topics replace the form or check-in that saved it, so Back returns to where the parent was
  if (!quiet && sheet.open) {
    ui.sheet = { mode: "moment", id: m.id, busy: true };
    renderSheet(true);
  } else if (!quiet) openSheet({ mode: "moment", id: m.id, busy: true });
  await lifeLink(m);
  if (ui.sheet?.id === m.id) ui.sheet.busy = false;
  commit();
  if (ui.sheet?.mode === "moment") renderSheet();
}
// every skill: its kind, sessions, hours and the dates it ran
function lifeSkills() {
  const K = {};
  lifeSt().forEach((m) => {
    if (!m.skill) return;
    const x = (K[m.skill.toLowerCase()] = K[m.skill.toLowerCase()] || {
      name: m.skill,
      cat: m.cat,
      n: 0,
      mins: 0,
      from: m.date,
      to: m.date,
    });
    x.n++;
    x.mins += +m.mins || 0;
    x.cat = x.cat || m.cat;
    if (m.date < x.from) x.from = m.date;
    if (m.date > x.to) x.to = m.date;
  });
  return Object.values(K).sort((a, b) => b.mins - a.mins);
}
// a topic's name opens its lesson (Back returns to the list)
const lifeOpen = (x) =>
  x.u
    ? `<button class="plain lifeopen" data-act="chapter" data-k="${esc(x.u.k)}" aria-label="Open ${esc(x.name)}"><b>${esc(x.name)}</b> ${icon("next")}</button>`
    : `<b>${esc(x.name)}</b>`;
// is the topic's lesson already somewhere in the plan?
const lifeInPlan = (k) => {
  const u = lifeTarget(k).u;
  return !!u && plannedUnits(u.subj).some((z) => z.k === u.k);
};
// the topics a moment links to that are not yet in the plan or the queue
const lifeToAdd = (m) => m.links.filter((l) => !m.queued.includes(l.k) && lifeTarget(l.k).u && !lifeInPlan(l.k));
function lifeLinkRow(m, l, i) {
  const x = lifeTarget(l.k);
  if (!x.name) return "";
  const q = m.queued.includes(l.k),
    plan = !q && lifeInPlan(l.k);
  return `<div class="lifelink"><div>${lifeOpen(x)} <span class="xs muted">${esc(lifeSubj(l.k))}${x.tag && x.u ? " · " + esc(chT(x.u)) : ""}</span>${l.why ? `<p class="sm">${esc(l.why)}</p>` : ""}</div>${q ? `<span class="xs muted">In Up next</span>` : `${plan ? `<span class="xs muted">Later in your plan</span>` : ""}<button class="link xs" data-act="lifex" data-id="${m.id}" data-i="${i}" aria-label="Remove ${esc(x.name)}">Remove</button>`}</div>`;
}
function momentView() {
  const m = lifeBy(ui.sheet.id);
  setSheetTitle("What this taught");
  if (!m) return "";
  const sk = m.skill && lifeSkills().find((x) => x.name.toLowerCase() === m.skill.toLowerCase()),
    left = lifeToAdd(m),
    linked = m.links.some((l) => lifeTarget(l.k).u);
  return `<section class="sec"><span class="eyebrow">${LIFEK[m.kind][0]} ${esc(LIFEK[m.kind][1])} · ${esc(fmt(m.date))}${m.mins ? " · " + hmin(m.mins) : ""}</span><h2>${esc(m.title)}</h2>${m.text ? `<p class="sm">${esc(m.text)}</p>` : ""}
   ${sk ? `<p class="sm lifeskill">Counts towards <b>${esc(sk.name)}</b> · ${sk.n} session${sk.n === 1 ? "" : "s"}, ${hmin(sk.mins)} so far</p>` : ""}</section>
   ${m.explain ? `<section class="sec lifeexplain">${m.explain.map((x) => `<h3>${esc(x.h)}</h3><p class="sm">${esc(x.p)}</p>`).join("")}</section>` : m.noExplain && !ui.sheet.busy ? `<section class="sec"><p class="sm muted">${m.noExplain === "plus" ? `A short explanation of exactly what they did comes with DeepKids Plus. <button class="link" data-act="plus" data-r="chat">See Plus</button>` : esc(m.noExplain)}</p></section>` : ""}
   <section class="sec"><h3>Topics it links to</h3>${ui.sheet.busy ? `<p class="sm muted">Finding the learning in this…</p>` : ""}${m.links.length ? `<div class="card lifelinks">${m.links.map((l, i) => lifeLinkRow(m, l, i)).join("")}</div>` : ui.sheet.busy ? "" : `<p class="sm muted">No topic found for this one. It still counts in hours${m.skill ? " and in the skill" : ""}.</p>`}
   ${left.length ? `<button class="btn" data-act="lifeq" data-id="${m.id}">Add ${left.length === 1 ? "this topic" : "these " + left.length + " topics"} to Up next</button><p class="xs muted">They come up right after anything already started, so the next lessons build on what they did.</p>` : linked && !ui.sheet.busy ? `<p class="sm muted">Every topic here is already in your plan or in Up next. Tap one to open it.</p>` : ""}</section>`;
}
// what an interest taught the app: its topics, each with the day its lesson comes up
function interestView() {
  const x = intSt().find((y) => y.id === ui.sheet.id);
  setSheetTitle("Topics for this interest");
  if (!x) return "";
  const T = x.links.map((l) => ({ l, ...lifeTarget(l.k) })).filter((t) => t.name);
  return `<section class="sec"><span class="eyebrow">💡 Interest</span><h2>${esc(x.t)}</h2>
   ${
     T.length
       ? `<p class="sm">${x.queued.length ? "These are in Up next, spread through the plan so the usual lessons carry on between them." : "These topics follow from it."}</p><div class="card lifelinks">${T.map(
           (t) => {
             const d = t.u && x.queued.includes(t.l.k) ? schedule(t.u.subj, 90).find((z) => z.u.k === t.u.k)?.date : "";
             return `<div class="lifelink"><div>${lifeOpen(t)} <span class="xs muted">${esc(lifeSubj(t.l.k))}${d ? " · " + (d === today ? "today" : esc(fmt(d))) : ""}</span>${t.l.why ? `<p class="sm">${esc(t.l.why)}</p>` : ""}</div></div>`;
           },
         ).join("")}</div>`
       : `<p class="sm muted">We have no topic for this yet. It is kept, and when we write one, it goes into Up next on its own.</p>`
   }
   ${T.some((t) => t.u && !x.queued.includes(t.l.k)) ? `<button class="btn" data-act="intq" data-id="${x.id}">Add the rest to Up next</button>` : ""}</section>`;
}
function lifeAddView() {
  const F = (ui.lf = ui.lf || { kind: "did" });
  setSheetTitle("Something they did");
  return `<section class="sec"><p class="sm muted">Anything counts: cooking with you, watering the plants, a class, a trip, a question they asked. DeepKids finds the learning in it and links it to topics.</p>
   <div class="row chips">${Object.entries(LIFEK)
     .map(
       ([k, [e, n]]) =>
         `<button class="chip" aria-pressed="${F.kind === k}" data-act="lifekind" data-k="${k}">${e} ${n}</button>`,
     )
     .join("")}</div>
   <div class="field"><label for="lfTitle">${F.kind === "said" ? "What did they say or ask?" : F.kind === "class" ? "Which class or practice?" : F.kind === "went" ? "Where did you go?" : "What did they do?"}</label><input class="inp" id="lfTitle" maxlength="80" value="${esc(F.title || "")}" placeholder="${{ did: "Made rotis with me", said: "Why does the moon follow our car?", went: "Visited the planetarium", class: "Badminton" }[F.kind]}"></div>
   <div class="field"><label for="lfText">Anything more? (optional)</label><textarea class="inp" id="lfText" rows="3" placeholder="What happened, what they noticed, what they asked">${esc(F.text || "")}</textarea></div>
   <div class="fgrid"><div class="field"><label for="lfDate">When</label><input class="inp" id="lfDate" type="date" max="${today}" value="${F.date || today}"></div><div class="field"><label for="lfMins">How long</label><select class="inp" id="lfMins">${[
     0, 15, 30, 45, 60, 90, 120, 180,
   ]
     .map(
       (x) =>
         `<option value="${x}" ${(F.mins ?? (F.kind === "said" ? 0 : 30)) === x ? "selected" : ""}>${x ? hmin(x) : "Not timed"}</option>`,
     )
     .join("")}</select></div></div>
   <button class="btn green" data-act="lifesave">Save and find the learning</button></section>`;
}
function lifeSave() {
  const v = (id) => (document.getElementById(id)?.value || "").trim(),
    title = v("lfTitle");
  if (!title) return toast("Write what happened first");
  const F = ui.lf || { kind: "did" };
  ui.lf = null;
  lifeRecord({ kind: F.kind, title, text: v("lfText"), date: v("lfDate") || today, mins: +v("lfMins") || 0 });
}
function lifeQueue(id) {
  const m = lifeBy(id);
  if (!m) return;
  const L = lifeToAdd(m);
  const msg = qLinked(L.map((l) => lifeTarget(l.k).u));
  m.queued = [...m.queued, ...L.map((l) => l.k)];
  celebrate();
  toast(msg, 4500);
  commit();
  renderSheet();
}
// Progress → Skills and life: each skill with its hours, and every moment, newest first
function lifeTab() {
  const I = intSt(),
    K = lifeSkills(),
    M = lifeSt()
      .slice()
      .sort((a, b) => (a.date < b.date ? 1 : -1)),
    mx = Math.max(1, ...K.map((x) => x.mins));
  return `<section class="sec"><button class="btn" data-act="lifeadd">＋ Something they did or said</button></section>
   <section class="sec"><div class="sech"><h3>Interests</h3><span class="xs muted">${I.length}</span></div>${
     I.length
       ? `<div class="card" style="gap:0">${I.map((x) => {
           const T = x.links.map((l) => lifeTarget(l.k)).filter((t) => t.name),
             left = x.links.filter((l) => !x.queued.includes(l.k) && lifeTarget(l.k).u);
           return `<div class="introw"><div><b>${esc(x.t)}</b>${T.length ? `<p class="xs muted">Topics: ${T.map((t) => esc(t.name)).join(" · ")}</p>` : `<p class="xs muted">No topic found yet. Research papers and projects on it are picked first.</p>`}</div><div class="row">${left.length ? `<button class="btn soft sm" data-act="intq" data-id="${x.id}">Add ${left.length === 1 ? "the topic" : left.length + " topics"} to the queue</button>` : x.queued.length ? `<span class="xs muted">✓ In the queue</span>` : ""}<button class="link xs" data-act="intx" data-id="${x.id}" aria-label="Remove ${esc(x.t)}">Remove</button></div></div>`;
         }).join("")}</div>`
       : `<p class="sm muted">Tell the Planner what your child loves (“She is interested in stitching and space”), and DeepKids links it to topics.</p>`
   }</section>
   <section class="sec"><div class="sech"><h3>Skills</h3><span class="xs muted">from classes and practice</span></div>${
     K.length
       ? `<div class="col" style="gap:10px">${K.map((x) => `<div class="hbar"><span class="sm"><b>${esc(x.name)}</b> · ${esc(SKILLCAT[x.cat] || "Skill")} · ${x.n} session${x.n === 1 ? "" : "s"}, ${hmin(x.mins)} since ${esc(fmt(x.from))}</span><div class="hb"><i style="width:${(x.mins / mx) * 100}%"></i></div></div>`).join("")}</div>`
       : `<p class="sm muted">Swimming, badminton, music, art, yoga: mark a class done on Today, or add one here, and its hours build up as a skill.</p>`
   }</section>
   <section class="sec"><div class="sech"><h3>Learning from life</h3><span class="xs muted">${M.length}</span></div>${
     M.length
       ? `<div class="card" style="gap:0">${M.map((m) => `<button class="menurow" data-act="lifeopen" data-id="${m.id}"><span class="fs6">${LIFEK[m.kind][0]}</span><span><b>${esc(m.title)}</b><br><span class="xs muted">${esc(fmt(m.date))}${m.mins ? " · " + hmin(m.mins) : ""}${m.links.length ? ` · ${m.links.length} topic${m.links.length === 1 ? "" : "s"}` : ""}</span></span>${icon("next")}</button>`).join("")}</div>`
       : `<p class="note">Nothing yet. Cooking, gardening, a trip, a big question: add it and see what it teaches.</p>`
   }</section>`;
}
// books, games and kits from the home shelf, ticked off next to the lesson they went with (07-day-plan)
function shelfUsed() {
  return Object.keys(S.tl || {})
    .map((k) => k.match(/^(\d{4}-\d\d-\d\d)\|shelf-([^-]+)-(.+)$/))
    .filter(Boolean)
    .map(([, date, id, uk]) => ({ date, it: (S.inv || []).find((i) => i.id === id), u: unitBy(uk) }))
    .filter((x) => x.it)
    .sort((a, b) => (a.date < b.date ? -1 : 1));
}
// the transcript's sections: skills, learning outside lessons with the topics each one links to, and the home shelf
function lifeTranscript() {
  const I = intSt(),
    B = shelfUsed(),
    K = lifeSkills(),
    M = lifeSt()
      .slice()
      .sort((a, b) => (a.date < b.date ? -1 : 1));
  return (
    (I.length ? `<h2>Interests</h2><p>${I.map((x) => esc(x.t)).join(", ")}</p>` : "") +
    (K.length
      ? `<h2>Skills and activities</h2><table><tr><th>Skill</th><th>Kind</th><th>Sessions</th><th>Time</th><th>From</th><th>To</th></tr>${K.map((x) => `<tr><td>${esc(x.name)}</td><td>${esc(SKILLCAT[x.cat] || "")}</td><td>${x.n}</td><td>${hmin(x.mins)}</td><td>${esc(fmt(x.from))}</td><td>${esc(fmt(x.to))}</td></tr>`).join("")}</table>`
      : "") +
    (M.length
      ? `<h2>Learning outside lessons</h2><table><tr><th>Date</th><th>What</th><th>Time</th><th>Topics it links to</th></tr>${M.map(
          (m) =>
            `<tr><td>${esc(fmt(m.date))}</td><td>${esc(m.title)}</td><td>${m.mins ? hmin(m.mins) : ""}</td><td>${m.links
              .map((l) => lifeTarget(l.k).name)
              .filter(Boolean)
              .map(esc)
              .join("; ")}</td></tr>`,
        ).join("")}</table>`
      : "") +
    (B.length
      ? `<h2>Books, games and kits used</h2><table><tr><th>Date</th><th>What</th><th>With the lesson</th></tr>${B.map((x) => `<tr><td>${esc(fmt(x.date))}</td><td>${esc(x.it.name)}</td><td>${x.u ? esc(chT(x.u)) : ""}</td></tr>`).join("")}</table>`
      : "")
  );
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  lifeadd(b, e, a, k) {
    ui.lf = { kind: "did" };
    openSheet({ mode: "lifeadd" });
  },
  lifekind(b, e, a, k) {
    ui.lf = {
      ...ui.lf,
      kind: b.dataset.k,
      title: document.getElementById("lfTitle")?.value,
      text: document.getElementById("lfText")?.value,
    };
    renderSheet();
  },
  lifesave(b, e, a, k) {
    lifeSave();
  },
  lifeopen(b, e, a, k) {
    openSheet({ mode: "moment", id: b.dataset.id });
  },
  intq(b, e, a, k) {
    const msg = intQueue(intSt().find((y) => y.id === b.dataset.id));
    sfx("ok");
    if (msg) toast(msg, 4500);
    commit();
    if (ui.sheet?.mode === "interest") renderSheet();
  },
  intx(b, e, a, k) {
    S.interests = intSt().filter((y) => y.id !== b.dataset.id);
    sfx("flip");
    toast("Removed");
    commit();
  },
  lifeq(b, e, a, k) {
    lifeQueue(b.dataset.id);
  },
  lifex(b, e, a, k) {
    const m = lifeBy(b.dataset.id);
    if (m) m.links.splice(+b.dataset.i, 1);
    sfx("flip");
    toast("Link removed");
    commit();
    renderSheet();
  },
});

/* Progress: subjects, time, work, history, school reports and documents */
/* subject filter for the work lists (lessons have their own subject row) */
const qfOf = () => (S.subjects.includes(ui.qf) ? ui.qf : "all");
// a small labelled dropdown, only when there is more than one subject to choose from
const subjChips = () =>
  S.subjects.length > 1
    ? `<label class="row sm" style="align-items:center;gap:8px">Subject <select class="inp" id="qfSel" style="width:auto;height:40px">${["all", ...S.subjects].map((x) => `<option value="${x}" ${qfOf() === x ? "selected" : ""}>${x === "all" ? "All subjects" : SUBJ[x]}</option>`).join("")}</select></label>`
    : "";
const bySubj = (L) => (qfOf() === "all" ? L : L.filter((x) => x.u?.subj === qfOf()));
/* reorder: the moved items keep the slots they had, so a filtered list reorders only itself */
/* Progress → History: everything finished, by kind and subject */
function boardDoneItems() {
  const out = [],
    W = weekSt(),
    last = {};
  S.log.forEach((l) => {
    if (!last[l.key] || l.date > last[l.key]) last[l.key] = l.date;
  });
  const keys = new Set([
    ...Object.keys(last),
    ...Object.keys(S.progress || {}),
    ...Object.keys(W).map((k) => k.slice(0, k.lastIndexOf("|"))),
    ...Object.keys(S.tasks || {}).map((k) => k.split("#")[0]),
    ...Object.keys(S.quiz || {}).map((k) => k.slice(0, k.lastIndexOf("|"))),
  ]);
  [...keys]
    .map(unitByK)
    .filter(Boolean)
    .forEach((u) => {
      const P = u.c?.p,
        dt = (v) => (typeof v === "string" ? v : "");
      if (rank[statusOf(u.k)] >= 2)
        out.push({
          ty: "les",
          u,
          title: chT(u),
          date: last[u.k] || S.progress[u.k]?.updated || "",
          open: `data-act="chapter" data-k="${u.k}"`,
        });
      if (!P) return;
      [...(P.experiments || []), ...(P.activities || [])].forEach((e) => {
        const w = W[u.k + "|" + e.id];
        if (taskDone(u.k, e.id) || w?.st === "done")
          out.push({
            ty: wType(u, e.id),
            u,
            title: e.title,
            date: w?.done || dt(S.tasks[u.k]?.[e.id]),
            open: `data-act="chapter" data-k="${u.k}" data-t="lab"`,
          });
      });
      (P.worksheets || []).forEach((w) => {
        if (taskDone(u.k + "#" + w.id, "ws"))
          out.push({ ty: "ws", u, title: w.title, date: dt(S.tasks[u.k + "#" + w.id]?.ws), open: `data-act="folder"` });
      });
      for (let n = 1; n <= P.days.length; n++) {
        const r = S.quiz?.[u.k + "|" + n];
        if (!r) continue;
        const Q = quizQ(u, n),
          v = Object.values(r);
        if (v.length >= Q.length && Q.length)
          out.push({
            ty: "qz",
            u,
            title: `Quiz · Part ${n}`,
            date:
              v
                .map((x) => x.d)
                .sort()
                .pop() || "",
            sub: `${v.filter((x) => x.r).length} of ${Q.length} right`,
            open: `data-act="qzs" data-k="${u.k}" data-n="${n}"`,
          });
      }
    });
  (S.exps || [])
    .filter((e) => e.closed)
    .forEach((e) =>
      out.push({
        ty: "proj",
        u: null,
        title: e.title,
        date: e.closedAt || e.start,
        sub: "Daily check-in" + (e.topic ? " · " + e.topic : ""),
      }),
    );
  return out.sort((a, b) => (b.date || "").localeCompare(a.date || ""));
}
function unitDoneItems(out) {
  Object.keys(DATA.units || {}).forEach((id) => {
    const u = unitBy("unit|" + id);
    if (!u) return;
    fxStamp(id);
    const D = fxSt().done[id] || {},
      P = DATA.units[id].parts || [],
      X = fxStates(id);
    P.forEach((p, i) => {
      if (X[i] === "done")
        out.push({
          ty: FXWT[p[2]] || "les",
          u,
          title: `Part ${i + 1} of ${P.length} done: ${p[1]}`,
          sub2: u.title,
          go: "See it",
          date: D["at:" + p[0]] || "",
          open: `data-act="fxpart" data-u="${esc(id)}" data-p="${esc(p[0])}"`,
        });
    });
  });
  return out;
}
function doneItems() {
  // board chapters, then unit parts, then board lesson sessions from the log
  const out = boardDoneItems().map((x) => {
    if (x.u?.board === "unit" && / · /.test(x.title)) {
      const id = x.u.c.unit,
        P = DATA.units[id].parts,
        t = x.title.split(" · ")[0],
        i = P.findIndex((p) => p[1] === t);
      return { ...x, title: `Part ${i + 1} of ${P.length} done: ${t}`, sub2: x.u.title, go: "See it" };
    }
    return x;
  });
  unitDoneItems(out);
  const seen = new Set(out.map((x) => x.title + "|" + (x.u?.k || "")));
  S.log
    .filter((l) => l.kind !== "skipped" && l.kind !== "free" && !String(l.key).startsWith("unit|"))
    .forEach((l) => {
      const u = unitBy(l.key);
      if (!u) return;
      const t = `${pw(u)} ${l.n} of ${sessionsFor(u)} done: ${chT(u)}`;
      if (seen.has(t + "|" + u.k)) return;
      seen.add(t + "|" + u.k);
      out.push({ ty: "les", u, title: t, date: l.date, open: `data-act="chapter" data-k="${u.k}"` });
    });
  Object.entries(rsSt().read).forEach(([id, d]) => {
    const p = rsBy(id);
    if (p)
      out.push({
        ty: "paper",
        title: p.title,
        sub: p.source.name,
        pic: p.cover?.src,
        date: d,
        open: `data-act="paper" data-p="${esc(p.id)}"`,
      });
  });
  lifeSt().forEach((m) =>
    out.push({
      ty: "life",
      title: m.title,
      sub: LIFEK[m.kind][1] + (m.mins ? " · " + hmin(m.mins) : ""),
      pic: subjPic("dks"),
      date: m.date,
      open: `data-act="lifeopen" data-id="${m.id}"`,
    }),
  );
  return out.sort((a, b) => (b.date || "").localeCompare(a.date || ""));
}
// the kinds in History: the kinds of work, plus research papers and things done outside lessons
const DONE_TYPES = { ...WORK_TYPES, paper: ["Research papers", "📄"], life: ["Things they did", "🧺"] };
// everything finished, newest first, grouped by day: each row shows the lesson's picture, the lesson, and the part done
function doneHistory() {
  const ty = DONE_TYPES[ui.hty] ? ui.hty : "all",
    sj = S.subjects.includes(ui.hs) ? ui.hs : "all",
    A = doneItems(),
    L = A.filter((x) => (ty === "all" || x.ty === ty) && (sj === "all" || x.u?.subj === sj)),
    n = ui.hn || 25,
    cnt = (t) => A.filter((x) => x.ty === t && (sj === "all" || x.u?.subj === sj)).length,
    types = Object.entries(DONE_TYPES).filter(([k]) => cnt(k) || ty === k),
    row = (x) => {
      const what = x.sub2 || (x.u ? chT(x.u) : ""),
        part = x.title.replace(" done:", " ·");
      return `<button class="hrow" ${x.open || ""}><img src="${esc(x.pic || (x.u ? lessonPic(x.u) : subjPic("dks")))}" alt="" loading="lazy"><span><b>${esc(what || part)}</b>${what ? `<span class="sm">${esc(part)}</span>` : ""}<span class="xs muted">${DONE_TYPES[x.ty][1]} ${x.ty === "life" ? "Done outside lessons" : DONE_TYPES[x.ty][0].replace(/ies$/, "y").replace(/zzes$/, "z").replace(/s$/, "")}${x.u ? " · " + esc(SUBJ[x.u.subj]) : ""}${x.sub ? " · " + esc(x.sub) : ""}</span></span></button>`;
    },
    shown = L.slice(0, n),
    days = [...new Set(shown.map((x) => x.date || ""))];
  return `<section class="sec"><div class="sech"><h3>History</h3><span class="xs muted">${A.length} finished</span></div>
   ${pickRow("s", "Show", `<button class="chip" aria-pressed="${ty === "all"}" data-act="hty" data-t="all">All</button>${types.map(([k, [nm, ic]]) => `<button class="chip" aria-pressed="${ty === k}" data-act="hty" data-t="${k}">${ic} ${nm} ${cnt(k)}</button>`).join("")}`)}
   ${S.subjects.length > 1 ? pickRow("c", "Subject", ["all", ...S.subjects].map((x) => `<button class="chip" aria-pressed="${sj === x}" data-act="hs" data-s="${x}">${x === "all" ? "All" : SUBJ[x]}</button>`).join("")) : ""}
   ${
     L.length
       ? days
           .map(
             (d) =>
               `<div class="hday">${d ? esc(fmt(d)) : "Earlier"}</div><div class="hlist">${shown
                 .filter((x) => (x.date || "") === d)
                 .map(row)
                 .join("")}</div>`,
           )
           .join("") +
         (L.length > n
           ? `<button class="btn soft sm self-start" data-act="hmore">Show ${Math.min(25, L.length - n)} more</button>`
           : "")
       : `<p class="note">Nothing finished here yet. Things you finish show up here, newest first. What's in progress is under Plan → Ongoing.</p>`
   }</section>`;
}
/* The school year as schools count it: it starts on the 1st of a month (April unless the parent says otherwise) */
function schoolYear() {
  const m0 = S.yearStartMonth ?? 3,
    t = parse(today),
    y = t.getMonth() >= m0 ? t.getFullYear() : t.getFullYear() - 1,
    start = new Date(y, m0, 1),
    end = new Date(y + 1, m0, 1);
  return {
    start: iso(start),
    end: iso(new Date(y + 1, m0, 0)),
    gone: Math.min(1, Math.max(0, (t - start) / (end - start))),
  };
}
function yearStartChange(e) {
  const y = e.target.closest?.("[data-yearstart]");
  if (!y) return;
  S.yearStartMonth = +y.value;
  commit();
}
/* Are we on track? For each subject: a school spreads this year's syllabus over the school year, so by now it would have
   covered the same share of topics as the share of the year gone. Compare that with what's done, list what would catch
   up, and the extras done beyond the syllabus. */
function onTrackView() {
  const Y = schoolYear(),
    MN = [...Array(12)].map((_, i) => new Date(2000, i, 1).toLocaleString("en-IN", { month: "long" }));
  const rows = S.subjects
    .map((s) => {
      const all = plannedUnits(s),
        mine = new Set((S.extra || {})[s] || []), // topics the family added themselves are extras, never part of the class's total
        U = all.filter((u) => u.level === S.levels[s] && (S.board !== "combined" || fxReq(u)) && !mine.has(u.k));
      if (!U.length) return "";
      const isDone = (u) => rank[statusOf(u.k)] >= 2,
        done = U.filter(isDone).length,
        exp = Math.round(Y.gone * U.length),
        gap = done - exp,
        catchUp = U.filter((u) => !isDone(u)).slice(0, Math.max(0, -gap)),
        // topics done at any level count as extras, whatever level the family chose for the subject
        extras = [
          ...new Map(
            [
              ...everyUnit(),
              ...Object.keys(DATA.units || {})
                .filter((id) => id.split(".")[0] === s)
                .map((id) => unitBy("unit|" + id)),
            ]
              .filter((u) => u && u.subj === s && isDone(u) && !U.includes(u))
              .map((u) => [u.k, u]),
          ).values(),
        ];
      const pc = (n) => Math.round((100 * n) / U.length),
        bar = (cls, label, n) =>
          `<div class="trkline ${cls}"><span class="xs">${label}</span><div class="trkbar"><i style="width:${Math.max(pc(n), n ? 3 : 0)}%"></i></div><b class="sm">${n} of ${U.length}</b></div>`;
      return `<div class="trow2 ${subjClass(s)}"><div class="row" style="justify-content:space-between"><b>${SUBJ[s]} · Class ${DATA.levels[S.levels[s]].cls}</b><span class="trkchip ${gap < 0 ? "behind" : gap > 0 ? "ahead" : "even"}">${gap < 0 ? `${-gap} behind` : gap > 0 ? `${gap} ahead` : "On track"}</span></div>
       ${bar("done", `${esc(S.child || "Your child")} has done`, done)}${bar("school", "A school would have done by now", exp)}
       <p class="xs muted">The total is the ${U.length} topics of this class's syllabus. Topics you add yourself are extras: they are counted below and never change this total.</p>
       ${catchUp.length ? `<details><summary class="sm">To catch up: ${catchUp.length} topic${catchUp.length > 1 ? "s" : ""}</summary>${catchUp.map((u) => `<div class="row catchrow"><button class="plain ylrow" data-act="chapter" data-k="${u.k}">${esc(chT(u))}</button><button class="btn xs soft" data-act="catchup" data-s="${s}" data-ks="${u.k}">Do next</button></div>`).join("")}<button class="btn sm" data-act="catchup" data-s="${s}" data-ks="${esc(catchUp.map((u) => u.k).join("~"))}">Put all ${catchUp.length} at the front of the queue</button></details>` : ""}
       ${extras.length ? `<details><summary class="sm">Extra topics done: ${extras.length}</summary>${extras.map((u) => `<button class="plain ylrow" data-act="chapter" data-k="${u.k}">✓ ${esc(chT(u))}</button>`).join("")}</details>` : ""}</div>`;
    })
    .join("");
  return rows
    ? `<section class="sec"><div class="sech"><h3>How we compare with school</h3></div><div class="card ontrack"><p class="sm">This compares what ${esc(S.child || "your child")} has finished with what a child at school in the same class would have covered by today. Whenever you started, it is always measured against the whole school year. A topic here is one unit of the class, and each takes several lessons.</p><div class="yearstrip"><div class="ys-top"><b>${Math.round(Y.gone * 100)}%</b><span class="sm">of the school year has gone</span></div><div class="ysbar"><i style="width:${Math.round(Y.gone * 100)}%"></i>${[...Array(12)].map((_, k) => `<span>${MN[((S.yearStartMonth ?? 3) + k) % 12][0]}</span>`).join("")}</div><p class="xs muted">${fmt(Y.start)} to ${fmt(Y.end)} · Each subject below is measured against the class your child is working at.</p><label class="xs muted">School year starts in <select class="inp" style="width:auto" data-yearstart="1">${MN.map((n, i) => `<option value="${i}" ${(S.yearStartMonth ?? 3) === i ? "selected" : ""}>${n}</option>`).join("")}</select></label></div>${rows}</div></section>`
    : "";
}
function viewJourneyTabs() {
  const k = seg("journey"),
    kid = esc(S.child || "Your child");
  let h =
    pageHead(`${kid}'s progress`, kidBlob("", "happy", 'width="50" height="50"')) + segBar("journey") + `</section>`;
  if (k === "overview") {
    const o = viewJourney0().replace(
      /<button class="menurow" data-act="(rem|told|track|uploads|school|folder|todo|hist)"[\s\S]*?<\/button>/g,
      "",
    );
    const [, subjects, rest] = o
      .replace(
        /^<section class="sec pagetop"><div class="sech"><h1[^>]*>[^<]*<\/h1>[\s\S]*?<\/div>/,
        '<section class="sec"><div class="sech"><h3>By subject</h3></div>',
      )
      .match(/^([\s\S]*?<\/section>)([\s\S]*)$/);
    h += `<div class="progrid">${subjects}${onTrackView()}</div>${rest}`;
  } else if (k === "time") h += `<section class="sec">${trackView()}</section>`;
  else if (k === "life") h += lifeTab();
  else if (k === "work")
    h += `<section class="sec">${uploadsView()}</section><section class="sec"><button class="menurow" data-act="tofinish">${blob("var(--tang)", 11, "calm", "", 'width="40" height="40"')}<span><b>Still to do</b><br><span class="xs muted">What your child started and hasn't finished, and what's not tried yet</span></span>${icon("next")}</button><button class="menurow" data-act="folder">${blob("var(--leaf)", 14, "wow", "", 'width="40" height="40"')}<span><b>Worksheets and quizzes, with answers</b><br><span class="xs muted">Everything finished in the app, to save or print</span></span>${icon("next")}</button></section>`;
  else if (k === "history") h += doneHistory();
  else h += `<section class="sec">${schoolView()}</section>`;
  return h;
}
const TBOARDS = [
  ["ncert", "NCERT / CBSE"],
  ["state", "State board (NCERT pattern)"],
  ["cambridge", "Cambridge Primary"],
  ["nios", "NIOS"],
];
const boardOf = (b) => (b === "state" ? "ncert" : b);
const tbName = (b) => TBOARDS.find((x) => x[0] === b)?.[1] || BOARDN[b] || b;
const ABCD = "ABCD";
const tLevel = (c) => Math.max(1, Math.min(5, (+c || 2) - 1));
const tSubs = (b, L) =>
  SUBJ_KEYS.filter((s) => DATA.items.some((u) => u.board === boardOf(b) && u.subj === s && u.level === L));
const tChaps = (b, s, L) => DATA.items.filter((u) => u.board === boardOf(b) && u.subj === s && u.level === L);
const curTest = () => (S.tests || []).slice(-1)[0] || null;
const tDone = (t) => t && t.subjects.every((x) => t.done?.[x.s]);
function tSetup() {
  const T =
    S.tsetup ||
    (S.tsetup = {
      board: boardsOn().find((b) => ["ncert", "cambridge", "nios"].includes(b)) || "ncert",
      cls: "",
      n: 15,
      off: [],
    });
  return T;
}
function shuffleQ(q) {
  const idx = [0, 1, 2, 3];
  for (let i = 3; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [idx[i], idx[j]] = [idx[j], idx[i]];
  }
  return { ...q, opts: idx.map((i) => q.opts[i]), a: idx.indexOf(q.a) };
}
async function makeTest() {
  const T = tSetup(),
    L = tLevel(T.cls),
    subs = tSubs(T.board, L).filter((s) => !(T.off || []).includes(s));
  if (!T.cls) {
    toast("Pick the class they're joining");
    return;
  }
  if (!subs.length) {
    toast("No syllabus for that board and class yet");
    return;
  }
  if (!SAMPLE) {
    openSheet({ mode: "plus", r: "test" });
    return;
  }
  ui.tgen = { i: 0, n: subs.length, err: [] };
  render();
  const out = [];
  for (const s of subs) {
    ui.tgen.i++;
    ui.tgen.s = s;
    render();
    const ch = tChaps(T.board, s, L),
      keys = new Set(ch.map((u) => u.k)),
      N = +T.n || 15;
    const prompt = `Write an entrance test for a child joining Class ${T.cls} at a ${tbName(T.board)} school in India. The test covers the ${BOARDN[boardOf(T.board)]} ${lvN(boardOf(T.board), L)} syllabus for ${SUBJ[s]}, which has these chapters (key = title):
${ch.map((u) => `- ${u.k} = ${u.title}${u.book ? " (" + u.book + ")" : ""}`).join("\n")}
Write exactly ${N} multiple-choice questions for ${SUBJ[s]}.
- Spread them across the chapters. Mix about 40% recall, 40% understanding and 20% applying the idea to a new case, from easy to harder.
- Exactly 4 options each, exactly one correct. Wrong options must be believable mistakes a child makes. No "all of the above" or "none of the above".
- Simple words a ${L + 5}-year-old in India reads easily; Indian names, places, food and ₹.
- ${s === "hin" ? "Write everything in Hindi (Devanagari)." : s === "eng" ? 'Test reading, vocabulary, grammar and spelling from these chapters. For reading questions put a short passage (40 to 80 words) in "passage" and repeat the same passage on each question about it.' : s === "math" ? "Work out every answer yourself before writing it, and check the numbers twice." : "Test real understanding of the ideas, not trivia."}
- "ch" is the key of the chapter the question comes from.
Check every answer again before replying.
Reply with only JSON: {"questions":[{"q":"...","opts":["...","...","...","..."],"a":0,"ch":"<chapter key>","skill":"recall|understand|apply","passage":""}]}`;
    try {
      const r = await SAMPLE.json(prompt, { modelTier: "default", cache: false });
      const qs = (r?.questions || [])
        .filter(
          (q) =>
            q &&
            typeof q.q === "string" &&
            Array.isArray(q.opts) &&
            q.opts.length === 4 &&
            new Set(q.opts.map(String)).size === 4 &&
            Number.isInteger(+q.a) &&
            +q.a >= 0 &&
            +q.a < 4,
        )
        .slice(0, N)
        .map((q) =>
          shuffleQ({
            q: String(q.q).slice(0, 600),
            opts: q.opts.map((o) => String(o).slice(0, 200)),
            a: +q.a,
            ch: keys.has(q.ch) ? q.ch : "",
            skill: ["recall", "understand", "apply"].includes(q.skill) ? q.skill : "",
            passage: String(q.passage || "").slice(0, 900),
          }),
        );
      if (qs.length >= Math.min(5, N)) out.push({ s, qs });
      else ui.tgen.err.push(SUBJ[s]);
    } catch (e) {
      ui.tgen.err.push(SUBJ[s] + (e?.code === "rate_limited" ? " (too many requests; try again in a minute)" : ""));
    }
  }
  const err = ui.tgen.err;
  ui.tgen = null;
  if (!out.length) {
    toast("Couldn't make the paper. Try again.");
    render();
    return;
  }
  S.tests = [
    ...(S.tests || []),
    {
      id: newId(),
      board: T.board,
      cls: T.cls,
      level: L,
      at: Date.now(),
      date: today,
      subjects: out,
      ans: {},
      start: {},
      done: {},
    },
  ].slice(-6);
  sfx("win");
  toast(err.length ? `Paper ready. Couldn't make: ${err.join(", ")}` : "Paper ready");
  commit();
}
function tScore(t) {
  const R = t.subjects.map((x) => {
      const right = x.qs.filter((q, i) => t.ans[x.s + "|" + i] === q.a).length,
        ans = x.qs.filter((q, i) => t.ans[x.s + "|" + i] !== undefined).length,
        pct = Math.round((right / x.qs.length) * 100),
        mins = t.done?.[x.s] && t.start?.[x.s] ? Math.max(1, Math.round((t.done[x.s] - t.start[x.s]) / 6e4)) : null;
      return { s: x.s, n: x.qs.length, right, ans, pct, grade: GRADE(pct), mins };
    }),
    n = R.reduce((a, x) => a + x.n, 0),
    right = R.reduce((a, x) => a + x.right, 0),
    pct = n ? Math.round((right / n) * 100) : 0;
  return { R, n, right, pct, grade: GRADE(pct) };
}
function testSection() {
  const T = tSetup(),
    L = tLevel(T.cls),
    subs = T.cls ? tSubs(T.board, L) : [],
    t = curTest(),
    G = ui.tgen;
  let h = `<section class="card exsec"><span class="eyebrow">Entrance test</span><h3 class="fs6">A test paper for the new school</h3><p class="sm">Pick the school's board and the class ${esc(S.child || "your child")} is joining. DeepKids makes a multiple-choice paper on the syllabus of the class before, ${esc(S.child || "your child")} takes it here, and you get a score certificate, the paper, the answer key and the marked answer sheet.</p>
  <div class="fgrid"><div class="field"><label for="tsb">School's board</label><select class="inp" id="tsb" data-tsel="board">${TBOARDS.map(([k, n]) => `<option value="${k}" ${T.board === k ? "selected" : ""}>${n}</option>`).join("")}</select></div>
  <div class="field"><label for="tsc">Joining class</label><select class="inp" id="tsc" data-tsel="cls"><option value="">Pick a class</option>${[2, 3, 4, 5, 6].map((c) => `<option value="${c}" ${+T.cls === c ? "selected" : ""}>Class ${c}</option>`).join("")}</select></div>
  <div class="field"><label for="tsn">Questions per subject</label><select class="inp" id="tsn" data-tsel="n">${[10, 15, 20].map((n) => `<option value="${n}" ${+T.n === n ? "selected" : ""}>${n}</option>`).join("")}</select></div></div>`;
  if (T.cls) {
    h += subs.length
      ? `<p class="xs muted">Tests the ${esc(BOARDN[boardOf(T.board)])} ${esc(lvN(boardOf(T.board), L))} syllabus. Subjects:</p><div class="row">${subs.map((s) => `<button class="chip ${subjClass(s)}" aria-pressed="${!(T.off || []).includes(s)}" data-act="tsub" data-s="${s}">${esc(SUBJ[s])} · ${tChaps(T.board, s, L).length} ch</button>`).join("")}</div>`
      : `<p class="sm err">${boardOf(T.board) === "nios" ? "NIOS has Level A (≈ Class 3) and Level B (≈ Class 5), so pick joining Class 4 or Class 6." : "We don't have that syllabus yet."}</p>`;
  }
  h += `<div class="row" style="gap:10px;flex-wrap:wrap"><button class="btn accent sm" data-act="tmake" ${G || !subs.length ? "disabled" : ""}>${G ? `Writing ${esc(SUBJ[G.s] || "")} (${G.i} of ${G.n})…` : t ? "Make a new paper" : "Make the question paper"}</button></div>${G ? `<p class="xs muted">This takes about a minute a subject. Keep this open.</p>` : ""}`;
  if (t) {
    const sc = tScore(t),
      fin = tDone(t);
    h += `<div class="pk"><span class="eyebrow">${esc(tbName(t.board))} · joining Class ${t.cls} · made ${esc(fmt(t.date))}</span><b>${t.subjects.map((x) => `${SUBJ[x.s]} ${x.qs.length}`).join(" · ")} questions</b>
    ${
      fin
        ? `<p class="sm"><b>Score: ${sc.right} / ${sc.n} (${sc.pct}%) · Grade ${sc.grade}</b></p><table class="rtab"><tr><th>Subject</th><th>Marks</th><th>%</th><th>Grade</th><th>Time</th></tr>${sc.R.map((r) => `<tr><td>${esc(SUBJ[r.s])}</td><td>${r.right} / ${r.n}</td><td>${r.pct}%</td><td>${r.grade}</td><td>${r.mins ? r.mins + " min" : "—"}</td></tr>`).join("")}</table>`
        : `<p class="sm">${t.subjects.filter((x) => t.done?.[x.s]).length} of ${t.subjects.length} subjects done. ${esc(S.child || "Your child")} can do one subject at a time.</p>`
    }
    <div class="row" style="gap:10px;flex-wrap:wrap">${fin ? "" : `<button class="btn green sm" data-act="tstart">${Object.keys(t.ans).length ? "Carry on the test" : "Start the test"}</button>`}<button class="btn soft sm" data-act="tdl" data-d="paper">Question paper</button>${fin ? `<button class="btn soft sm" data-act="tdl" data-d="cert">Score certificate</button><button class="btn soft sm" data-act="tdl" data-d="key">Answer key and marking</button><button class="btn soft sm" data-act="tdl" data-d="sheet">Marked answer sheet</button>` : ""}</div>
    ${fin ? "" : `<p class="xs muted">Hand the phone to ${esc(S.child || "your child")}. Answers stay hidden until every subject is finished.</p>`}</div>`;
  }
  return h + `</section>`;
}
function examView() {
  const t = curTest();
  setSheetTitle("Entrance test");
  if (!t) return `<p class="note">No paper yet.</p>`;
  const E = ui.ex || (ui.ex = { si: t.subjects.findIndex((x) => !t.done?.[x.s]), qi: -1 });
  if (E.si < 0 || tDone(t))
    return `<div class="exdone">${blob("var(--sun)", 7, "wow", "", 'width="90" height="90"')}<h2>All done!</h2><p>Well done, ${esc(S.child || "")}. Give the phone back to your grown-up.</p><button class="btn accent" data-act="texit">Close</button></div>`;
  const X = t.subjects[E.si],
    s = X.s,
    n = X.qs.length;
  if (E.qi < 0)
    return `<div class="exdone">${sblob(s, "happy", "mascot")}<span class="eyebrow">${esc(SUBJ[s])} · part ${E.si + 1} of ${t.subjects.length}</span><h2>${n} questions</h2><ul class="sm" style="text-align:left"><li>Read each question. Tap the answer you think is right.</li><li>Not sure? Pick your best guess, or skip and come back.</li><li>Take your time. There's no timer.</li></ul><button class="btn green" data-act="tgo">Start ${esc(SUBJ[s])}</button></div>`;
  const q = X.qs[E.qi],
    v = t.ans[s + "|" + E.qi],
    un = X.qs.filter((_, i) => t.ans[s + "|" + i] === undefined).length,
    last = E.qi === n - 1,
    prevP = E.qi > 0 ? X.qs[E.qi - 1].passage : "";
  return `<div class="exq ${subjClass(s)}"><div class="row" style="justify-content:space-between"><span class="eyebrow">${esc(SUBJ[s])} · Question ${E.qi + 1} of ${n}</span><span class="xs muted">${n - un} answered</span></div>
    <div class="exdots">${X.qs.map((_, i) => `<button class="${i === E.qi ? "on" : ""} ${t.ans[s + "|" + i] !== undefined ? "ans" : ""}" data-act="tjump" data-i="${i}" aria-label="Question ${i + 1}"></button>`).join("")}</div>
    ${q.passage ? `<div class="ask exp"><span class="eyebrow">${q.passage === prevP ? "Same passage" : "Read this"}</span>${esc(q.passage)}</div>` : ""}
    <p class="exqt">${esc(q.q)}</p><div class="col" style="gap:10px">${q.opts.map((o, i) => `<button class="exopt" aria-pressed="${v === i}" data-act="tans" data-i="${i}"><b>${ABCD[i]}</b><span>${esc(o)}</span></button>`).join("")}</div>
    <div class="row between mt14"><button class="btn line sm" data-act="tmove" data-d="-1" ${E.qi ? "" : "disabled"}>Back</button>${last ? `<button class="btn green sm" data-act="tfin">${un ? `Finish ${esc(SUBJ[s])} (${un} not answered)` : `Finish ${esc(SUBJ[s])}`}</button>` : `<button class="btn sm" data-act="tmove" data-d="1">${v === undefined ? "Skip" : "Next"}</button>`}</div></div>`;
}
const DOCCSS = `body{font:14px/1.5 system-ui,sans-serif;color:#222;max-width:820px;margin:24px auto;padding:0 16px}h1{font-size:22px;margin:0}h2{font-size:17px;margin:24px 0 6px;border-bottom:2px solid #333;padding-bottom:3px}table{border-collapse:collapse;width:100%;margin:6px 0}th,td{border:1px solid #bbb;padding:5px 8px;text-align:left;vertical-align:top}th{background:#f2f2f2}.muted{color:#666}.sm{font-size:12px}ol{padding-left:22px}li{margin:10px 0;break-inside:avoid}.op{display:block;margin:2px 0 2px 6px}.ok{color:#1e7a3c;font-weight:700}.no{color:#b03a2e;font-weight:700}.pass{border-left:3px solid #999;padding:4px 10px;margin:6px 0;background:#f7f7f7}.sig{display:flex;gap:40px;margin-top:40px}.sig div{flex:1;border-top:1px solid #333;padding-top:4px;font-size:12px}.cert{border:6px double #555;padding:28px;text-align:center}.cert h1{font-size:26px}.big{font-size:34px;font-weight:800;margin:6px 0}.tw{overflow-x:auto}@media(max-width:520px){.cert{padding:14px}.big{font-size:26px}th,td{padding:4px 5px;font-size:12.5px}}@media print{body{margin:0}h2{break-after:avoid}}`;
const docWrap = (title, body) =>
  `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(title)}</title><style>${FSVARS}${DOCCSS}</style></head><body>${body}</body></html>`;
const tHead = (t) =>
  `<p class="muted">${esc(tbName(t.board))} pattern · for admission to Class ${t.cls} · covers the ${esc(lvN(boardOf(t.board), t.level))} syllabus</p>`;
const tDate = (t) => new Date(t.at).toLocaleDateString(undefined, { day: "numeric", month: "long", year: "numeric" });
function qList(t, x, mode) {
  let lastP = "";
  return `<ol>${x.qs
    .map((q, i) => {
      const v = t.ans[x.s + "|" + i],
        p = q.passage && q.passage !== lastP ? `<div class="pass">${esc(q.passage)}</div>` : "";
      lastP = q.passage || lastP;
      const ch = q.ch && unitByK(q.ch);
      return `<li>${p}<b>${esc(q.q)}</b>${q.opts.map((o, j) => `<span class="op">${mode !== "paper" && j === q.a ? "<span class='ok'>✓</span> " : mode === "sheet" && j === v ? "<span class='no'>✗</span> " : ""}(${ABCD[j]}) ${esc(o)}</span>`).join("")}${mode === "key" ? `<span class="sm muted">Answer: ${ABCD[q.a]} · 1 mark${ch ? " · " + esc(chT(ch)) : ""}${q.skill ? " · " + esc(q.skill) : ""}</span>` : mode === "sheet" ? `<span class="sm">${v === undefined ? "<span class='no'>Not answered</span> · 0 marks" : v === q.a ? `<span class='ok'>Chose ${ABCD[v]} · correct</span> · 1 mark` : `<span class='no'>Chose ${ABCD[v]}</span> · correct ${ABCD[q.a]} · 0 marks`}</span>` : ""}</li>`;
    })
    .join("")}</ol>`;
}
function paperDoc(t) {
  const n = t.subjects.reduce((a, x) => a + x.qs.length, 0);
  return docWrap(
    "Question paper",
    `<h1>Entrance test · question paper</h1>${tHead(t)}<p>Name: ______________________ &nbsp; Date: ____________</p><p class="sm"><b>Instructions:</b> ${n} multiple-choice questions, 1 mark each, no negative marking. Choose one answer for each question.</p>${t.subjects.map((x) => `<h2>${esc(SUBJ[x.s])} · ${x.qs.length} marks</h2>${qList(t, x, "paper")}`).join("")}`,
  );
}
function keyDoc(t) {
  return docWrap(
    "Answer key",
    `<h1>Entrance test · answer key and marking</h1>${tHead(t)}<h2>Marking scheme</h2><p class="sm">Each question carries 1 mark. No negative marking; unanswered questions get 0. Subject and overall percentages are marks ÷ questions × 100. Grades use the CBSE 8-point scale: A1 91–100, A2 81–90, B1 71–80, B2 61–70, C1 51–60, C2 41–50, D 33–40, E below 33.</p>${t.subjects.map((x) => `<h2>${esc(SUBJ[x.s])}</h2>${qList(t, x, "key")}`).join("")}`,
  );
}
function sheetDoc(t) {
  const sc = tScore(t);
  return docWrap(
    "Marked answer sheet",
    `<h1>Entrance test · marked answer sheet</h1>${tHead(t)}<p><b>${esc(S.child || "Student")}</b> · taken ${esc(tDate(t))} · ${sc.right} / ${sc.n} (${sc.pct}%) · Grade ${sc.grade}</p>${scoreTable(sc)}${t.subjects
      .map((x) => {
        const r = sc.R.find((z) => z.s === x.s);
        return `<h2>${esc(SUBJ[x.s])} · ${r.right} / ${r.n}</h2>${qList(t, x, "sheet")}`;
      })
      .join("")}`,
  );
}
const scoreTable = (sc) =>
  `<div class="tw"><table><tr><th>Subject</th><th>Questions</th><th>Answered</th><th>Marks</th><th>Percentage</th><th>Grade</th><th>Time taken</th></tr>${sc.R.map((r) => `<tr><td>${esc(SUBJ[r.s])}</td><td>${r.n}</td><td>${r.ans}</td><td>${r.right}</td><td>${r.pct}%</td><td>${r.grade}</td><td>${r.mins ? r.mins + " min" : "—"}</td></tr>`).join("")}<tr><th>Total</th><th>${sc.n}</th><th>${sc.R.reduce((a, r) => a + r.ans, 0)}</th><th>${sc.right}</th><th>${sc.pct}%</th><th>${sc.grade}</th><th></th></tr></table></div>`;
function certDoc(t) {
  const sc = tScore(t),
    I = S.school || {};
  return docWrap(
    "Score certificate",
    `<div class="cert"><p class="muted">Home assessment</p><h1>Score certificate</h1><p>This is to record that</p><p class="big">${esc(S.child || "Student")}</p>${I.dob ? `<p class="muted">born ${esc(parse(I.dob).toLocaleDateString(undefined, { day: "numeric", month: "long", year: "numeric" }))}</p>` : ""}<p>took an entrance test on the <b>${esc(BOARDN[boardOf(t.board)])} ${esc(lvN(boardOf(t.board), t.level))}</b> syllabus${I.to ? `, for admission to Class ${t.cls} at ${esc(I.to)}` : `, for admission to Class ${t.cls}`}, on ${esc(tDate(t))}, and scored</p><p class="big">${sc.right} / ${sc.n} · ${sc.pct}% · Grade ${sc.grade}</p><table><tr><th>Subject</th><th>Marks</th><th>%</th><th>Grade</th></tr>${sc.R.map((r) => `<tr><td>${esc(SUBJ[r.s])}</td><td>${r.right} / ${r.n}</td><td>${r.pct}%</td><td>${r.grade}</td></tr>`).join("")}</table><p class="sm muted">Taken at home on DeepKids under parent supervision. ${sc.n} multiple-choice questions, 1 mark each, no negative marking. This is a home assessment, not a board examination.</p><div class="sig"><div>Parent / guardian${S.parent?.name ? ": " + esc(S.parent.name) : ""}</div><div>Date</div></div></div>`,
  );
}
function testTranscript() {
  const t = curTest();
  if (!t || !tDone(t)) return "";
  const sc = tScore(t);
  return `<h2>Entrance test</h2><p class="sm">${esc(tbName(t.board))} pattern, for Class ${t.cls}, on the ${esc(lvN(boardOf(t.board), t.level))} syllabus. Taken ${esc(tDate(t))}. Total ${sc.right} / ${sc.n} (${sc.pct}%), grade ${sc.grade}.</p><table><tr><th>Subject</th><th>Marks</th><th>%</th><th>Grade</th></tr>${sc.R.map((r) => `<tr><td>${esc(SUBJ[r.s])}</td><td>${r.right} / ${r.n}</td><td>${r.pct}%</td><td>${r.grade}</td></tr>`).join("")}</table>`;
}
const CRCT = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c >>> 0;
  }
  return t;
})();
const crc32 = (u) => {
  let c = 0xffffffff;
  for (let i = 0; i < u.length; i++) c = CRCT[(c ^ u[i]) & 255] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
};
async function makeZip(files) {
  const enc = new TextEncoder(),
    parts = [],
    cen = [],
    d = new Date(),
    dt = ((d.getFullYear() - 1980) << 9) | ((d.getMonth() + 1) << 5) | d.getDate(),
    tm = (d.getHours() << 11) | (d.getMinutes() << 5) | (d.getSeconds() >> 1);
  let off = 0;
  for (const f of files) {
    const data =
        typeof f.data === "string"
          ? enc.encode(f.data)
          : f.data instanceof Blob
            ? new Uint8Array(await f.data.arrayBuffer())
            : f.data,
      nm = enc.encode(f.name),
      crc = crc32(data),
      L = new DataView(new ArrayBuffer(30)),
      C = new DataView(new ArrayBuffer(46));
    [
      [0, 0x04034b50, 4],
      [4, 20, 2],
      [6, 0x0800, 2],
      [8, 0, 2],
      [10, tm, 2],
      [12, dt, 2],
      [14, crc, 4],
      [18, data.length, 4],
      [22, data.length, 4],
      [26, nm.length, 2],
      [28, 0, 2],
    ].forEach(([o, v, w]) => (w === 4 ? L.setUint32(o, v, true) : L.setUint16(o, v, true)));
    [
      [0, 0x02014b50, 4],
      [4, 20, 2],
      [6, 20, 2],
      [8, 0x0800, 2],
      [10, 0, 2],
      [12, tm, 2],
      [14, dt, 2],
      [16, crc, 4],
      [20, data.length, 4],
      [24, data.length, 4],
      [28, nm.length, 2],
      [30, 0, 2],
      [32, 0, 2],
      [34, 0, 2],
      [36, 0, 2],
      [38, 0, 4],
      [42, off, 4],
    ].forEach(([o, v, w]) => (w === 4 ? C.setUint32(o, v, true) : C.setUint16(o, v, true)));
    parts.push(new Uint8Array(L.buffer), nm, data);
    cen.push(new Uint8Array(C.buffer), nm);
    off += 30 + nm.length + data.length;
  }
  const cs = cen.reduce((a, u) => a + u.length, 0),
    E = new DataView(new ArrayBuffer(22));
  E.setUint32(0, 0x06054b50, true);
  E.setUint16(8, files.length, true);
  E.setUint16(10, files.length, true);
  E.setUint32(12, cs, true);
  E.setUint32(16, off, true);
  return new Blob([...parts, ...cen, new Uint8Array(E.buffer)], { type: "application/zip" });
}
const fsafe = (s) =>
  String(s || "")
    .replace(/[\\/:*?"<>|#%]+/g, "")
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, 60) || "file";
function zipSel() {
  if (ui.zs) return ui.zs;
  const t = curTest(),
    F = folderData();
  ui.zs = {
    docs: new Set(["transcript", "work", ...(t ? ["paper"] : []), ...(tDone(t) ? ["cert", "key", "sheet"] : [])]),
    ws: new Set(F.flatMap((c) => c.ws.filter((w) => w.fin).map((w) => w.k))),
    up: new Set((S.work || []).filter((w) => w.k).map((w) => w.id)),
  };
  return ui.zs;
}
function bundleSection() {
  const Z = zipSel(),
    t = curTest(),
    fin = tDone(t),
    F = folderData(),
    W = F.flatMap((c) => c.ws.map((w) => ({ ...w, u: c.u }))),
    U = S.work || [],
    P = ui.zip;
  const ck = (grp, id, label, sub, dis) =>
    `<label class="zrow ${dis ? "off" : ""}"><input type="checkbox" data-zip="${grp}" value="${esc(id)}" ${Z[grp].has(id) && !dis ? "checked" : ""} ${dis ? "disabled" : ""}><span><b class="sm">${label}</b>${sub ? `<br><span class="xs muted">${sub}</span>` : ""}</span></label>`;
  let h = `<section class="card"><span class="eyebrow">For the school</span><h3 class="fs6">Make one folder to send</h3><p class="sm">Tick what to include. DeepKids puts it all in one .zip folder you can save, then send by WhatsApp, email or anything else.</p>
  <div class="col" style="gap:6px">${ck("docs", "transcript", "Transcript", "Coverage by board and level, chapters, scores, attendance")}${ck("docs", "cert", "Score certificate", fin ? "" : "After the test is finished", !fin)}${ck("docs", "paper", "Question paper", t ? "" : "Make a paper first", !t)}${ck("docs", "key", "Answer key and marking", fin ? "" : "After the test is finished", !fin)}${ck("docs", "sheet", "Marked answer sheet", fin ? "" : "After the test is finished", !fin)}${ck("docs", "work", "Projects and experiments list", "With start and finish dates")}</div>`;
  if (W.length)
    h += `<details class="mt8"><summary class="link sm pointer">Worksheets with answers · ${Z.ws.size} of ${W.length} ticked</summary><div class="col" style="gap:6px;margin-top:6px"><div class="row"><button class="link xs" data-act="zall" data-g="ws" data-v="1">Tick all</button><button class="link xs" data-act="zall" data-g="ws" data-v="0">Untick all</button></div>${W.map((w) => ck("ws", w.k, esc(w.title), `${esc(chT(w.u))} · ${w.fin ? "finished " + esc(fmt(w.fin)) : w.ans + " of " + w.tot + " answered"}`)).join("")}</div></details>`;
  if (U.length)
    h += `<details class="mt8"><summary class="link sm pointer">Photos and files · ${[...Z.up].filter((id) => U.some((w) => w.id === id)).length} of ${U.length} ticked</summary><div class="col" style="gap:6px;margin-top:6px"><div class="row"><button class="link xs" data-act="zall" data-g="up" data-v="1">Tick all</button><button class="link xs" data-act="zall" data-g="up" data-v="0">Untick all</button></div>${U.map((w) => ck("up", w.id, esc(w.title || w.name || "Upload"), `${esc(fmt(w.date))}${w.k && unitByK(w.k) ? " · " + esc(chT(unitByK(w.k))) : ""}`)).join("")}</div></details>`;
  h += `<div class="row" style="gap:10px;flex-wrap:wrap;margin-top:10px"><button class="btn accent sm" data-act="zmake" ${P?.busy ? "disabled" : ""}>${P?.busy ? esc(P.busy) : "Make the folder"}</button></div>`;
  if (P?.blob) {
    const sh = !!(
      navigator.canShare && navigator.canShare({ files: [new File([P.blob], P.name, { type: "application/zip" })] })
    );
    h += `<div class="pk"><b>${esc(P.name)}</b><p class="xs muted">${P.count} files · ${(P.blob.size / 1048576).toFixed(1)} MB${P.miss ? ` · ${P.miss} photo${P.miss > 1 ? "s" : ""} couldn't be added` : ""}</p><div class="row" style="gap:10px;flex-wrap:wrap"><button class="btn green sm" data-act="zsave">Save the folder</button>${sh ? `<button class="btn soft sm" data-act="zshare">Share…</button>` : ""}<a class="btn soft sm" href="https://wa.me/?text=${encodeURIComponent(zipMsg())}" target="_blank" rel="noopener">WhatsApp</a><a class="btn soft sm" href="mailto:?subject=${encodeURIComponent((S.child || "Student") + " – home education records")}&body=${encodeURIComponent(zipMsg() + "\n\n(The folder is attached.)")}" target="_blank" rel="noopener">Email</a></div><p class="xs muted">${sh ? "Share… sends the folder straight to WhatsApp, email or any app. " : ""}For WhatsApp or email: save the folder first, then attach it from your Downloads.</p></div>`;
  }
  return h + `</section>`;
}
const zipMsg = () => {
  const t = curTest(),
    sc = tDone(t) && tScore(t);
  return `Dear Sir/Madam,\nPlease find attached ${S.child || "my child"}'s home education records for admission${t ? ` to Class ${t.cls}` : S.school?.cls ? ` to ${S.school.cls}` : ""}: transcript${sc ? `, entrance test certificate (${sc.pct}%, grade ${sc.grade}), question paper, answer key and marked answer sheet` : ""}, and samples of work.\nRegards,\n${S.parent?.name || ""}`;
};
async function zipBuild() {
  const Z = zipSel(),
    t = curTest(),
    fin = tDone(t),
    kid = fsafe(S.child || "Student"),
    files = [];
  ui.zip = { busy: "Making the folder…" };
  render();
  const D = Z.docs;
  if (D.has("transcript")) files.push({ name: "01 Transcript.html", data: transcriptDoc() });
  if (fin && D.has("cert")) files.push({ name: "02 Score certificate.html", data: certDoc(t) });
  if (t && D.has("paper")) files.push({ name: "03 Question paper.html", data: paperDoc(t) });
  if (fin && D.has("key")) files.push({ name: "04 Answer key and marking.html", data: keyDoc(t) });
  if (fin && D.has("sheet")) files.push({ name: "05 Marked answer sheet.html", data: sheetDoc(t) });
  if (Z.ws.size) {
    const F = folderData()
      .map((c) => ({ ...c, ws: c.ws.filter((w) => Z.ws.has(w.k)), qz: c.qz, pj: D.has("work") ? c.pj : [] }))
      .filter((c) => c.ws.length || c.qz.length || c.pj.length);
    if (F.length) files.push({ name: "06 Worksheets and answers.html", data: folderDoc(F) });
  } else if (D.has("work")) {
    const F = folderData()
      .map((c) => ({ ...c, ws: [], qz: [] }))
      .filter((c) => c.pj.length);
    if (F.length) files.push({ name: "06 Projects and experiments.html", data: folderDoc(F) });
  }
  const ups = (S.work || []).filter((w) => Z.up.has(w.id));
  let miss = 0,
    i = 0;
  for (const w of ups) {
    i++;
    ui.zip.busy = `Adding photos (${i} of ${ups.length})…`;
    render();
    try {
      const r = await fetch("/_blob/" + encodeURIComponent(w.id));
      if (!r.ok) throw 0;
      const bl = await r.blob(),
        ext = (w.name && /\.\w{2,5}$/.test(w.name) ? w.name.split(".").pop() : bl.type.split("/")[1] || "bin").replace(
          "jpeg",
          "jpg",
        );
      const u = w.k && unitByK(w.k);
      files.push({
        name: `Work samples/${w.date || ""} ${u ? fsafe(SUBJ[u.subj] + " " + chT(u)) + " - " : ""}${fsafe(w.title || w.name)}.${ext}`,
        data: bl,
      });
    } catch (e) {
      miss++;
    }
  }
  const names = new Set();
  files.forEach((f) => {
    let n = f.name,
      k = 2;
    while (names.has(n)) n = f.name.replace(/(\.\w+)$/, ` (${k++})$1`);
    names.add(n);
    f.name = n;
  });
  try {
    const blob = await makeZip(files);
    ui.zip = { blob, name: `${kid} school folder ${today}.zip`, count: files.length, miss };
    sfx("win");
  } catch (e) {
    ui.zip = null;
    toast("Couldn't make the folder");
  }
  render();
}
async function zipSave() {
  const P = ui.zip;
  if (!P?.blob) return;
  try {
    const dl = await window.claude?.use?.("downloads");
    if (dl) {
      await dl.save({ filename: P.name, data: P.blob });
      toast("Saved");
      return;
    }
  } catch (e) {
    if (e?.code === "declined") return;
  }
  try {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(P.blob);
    a.download = P.name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    toast("Saved");
  } catch (e) {
    toast("Couldn't save here");
  }
}
async function zipShare() {
  const P = ui.zip;
  if (!P?.blob) return;
  try {
    await navigator.share({
      files: [new File([P.blob], P.name, { type: "application/zip" })],
      title: P.name,
      text: zipMsg(),
    });
  } catch (e) {
    if (e?.name !== "AbortError") toast("Sharing isn't available here. Save the folder, then send it.");
  }
}
function tdlDoc(d) {
  const t = curTest();
  if (!t) return;
  const kid = fsafe(S.child || "Student"),
    M = {
      paper: [paperDoc, "question paper"],
      key: [keyDoc, "answer key"],
      sheet: [sheetDoc, "marked answer sheet"],
      cert: [certDoc, "score certificate"],
    }[d];
  if (M) saveDoc(M[0](t), `${kid} ${M[1]} ${t.date}.html`);
}
const UPK = ["worksheet", "drawing", "notebook", "experiment", "craft", "outing", "reading", "certificate", "other"];
async function shrink(f, max = 900) {
  try {
    const b = await createImageBitmap(f),
      s = Math.min(1, max / Math.max(b.width, b.height)),
      c = document.createElement("canvas");
    c.width = Math.round(b.width * s);
    c.height = Math.round(b.height * s);
    c.getContext("2d").drawImage(b, 0, 0, c.width, c.height);
    return await new Promise((r) => c.toBlob(r, "image/jpeg", 0.8));
  } catch (e) {
    return null;
  }
}
function upCands(date) {
  const near = new Set();
  S.log.forEach((l) => {
    if (l.date >= addDays(date, -3) && l.date <= addDays(date, 1)) near.add(l.key);
  });
  S.subjects.forEach((s) => {
    const nx = nextUp(s);
    if (nx) near.add(nx.u.k);
  });
  return [...near]
    .map(unitByK)
    .filter(Boolean)
    .map((u) => {
      const ls = S.log.filter((l) => l.key === u.k && l.date >= addDays(date, -3) && l.date <= addDays(date, 1));
      return { u, ls };
    })
    .sort((a, b) => b.ls.length - a.ls.length);
}
function upGuess(x) {
  const C = upCands(x.date),
    same = C.filter((c) => c.ls.some((l) => l.date === x.date));
  return same.length === 1
    ? same[0].u.k
    : C.filter((c) => c.ls.length).length === 1
      ? C.find((c) => c.ls.length).u.k
      : "";
}
async function upTag(items) {
  items.forEach((x) => {
    x.k = upGuess(x);
  });
  if (!SAMPLE) return;
  for (let i = 0; i < items.length; i += 4) {
    const B = items.slice(i, i + 4),
      imgs = [];
    const lines = [];
    for (const [j, x] of B.entries()) {
      const C = upCands(x.date);
      let im = null;
      if (IMGOK && x.type.startsWith("image/") && x._f) {
        im = await shrink(x._f);
        if (im) imgs.push(im);
      }
      lines.push(
        `Item ${j + 1}: file "${x.name}", dated ${fmt(x.date)}${im ? `, image ${imgs.length} attached` : " (no image; use the name and date)"}. Candidate chapters:\n${
          C.slice(0, 8)
            .map(
              (c) =>
                `  - ${c.u.k} = ${SUBJ[c.u.subj]}, ${chT(c.u)}${c.ls.length ? `; studied ${c.ls.map((l) => fmt(l.date) + (l.n ? " (Part " + l.n + (c.u.c?.p ? ": " + pkDay(c.u, l.n).title : "") + ")" : "")).join(", ")}` : "; the chapter in progress"}`,
            )
            .join("\n") || "  (none)"
        }`,
      );
    }
    const prompt = `You file a homeschooling family's photos and files (child ${S.age || ""} in India). For each item, pick the chapter it belongs to from that item's candidates, judged from what the image shows and the date. Use "" if none fits. Then say what it is.
${lines.join("\n")}
Return JSON only: {"items":[{"i":1,"k":"<candidate key or empty>","kind":"${UPK.join("|")}","title":"what it shows, 3 to 8 words","tags":["2 to 4 short topic words"]}]}`;
    try {
      const r = await SAMPLE.json(prompt, {
        modelTier: "quick",
        cache: false,
        ...(imgs.length ? { images: imgs } : {}),
      });
      (r?.items || []).forEach((o) => {
        const x = B[(+o.i || 0) - 1];
        if (!x) return;
        const ok = new Set(upCands(x.date).map((c) => c.u.k));
        if (o.k && ok.has(o.k)) x.k = o.k;
        if (UPK.includes(o.kind)) x.kind = o.kind;
        if (o.title) x.title = String(o.title).slice(0, 70);
        if (Array.isArray(o.tags)) x.tags = o.tags.slice(0, 4).map((t) => String(t).slice(0, 24));
      });
    } catch (e) {}
  }
}
async function upFiles(files) {
  if (!ASSETS) {
    toast(NOFILES);
    return;
  }
  ui.up = { n: files.length, i: 0, fail: 0, step: "save" };
  render();
  const added = [];
  for (const f of files) {
    ui.up.i++;
    render();
    try {
      const r = await ASSETS.upload(f);
      const d = iso(f.lastModified || Date.now());
      added.push({
        id: r.id,
        name: f.name,
        type: f.type || "",
        date: d > today ? today : d,
        k: "",
        title: f.name.replace(/\.[^.]+$/, "").slice(0, 60),
        kind: "",
        tags: [],
        src: "up",
        at: Date.now(),
        _f: f,
      });
    } catch (e) {
      ui.up.fail++;
      ui.up.err = e?.code;
    }
  }
  if (added.length) {
    ui.up.step = "tag";
    render();
    await upTag(added);
  }
  added.forEach((x) => {
    delete x._f;
    x.title = x.title || x.name;
  });
  const fail = ui.up.fail,
    code = ui.up.err;
  S.work = [...(S.work || []), ...added];
  ui.up = null;
  // art, crafts, experiments and places are learning from life too: each finds the topics it links to
  added
    .filter((x) => !["worksheet", "notebook"].includes(x.kind))
    .forEach((x) =>
      lifeRecord(
        {
          kind: x.kind === "outing" ? "went" : "did",
          title: x.title,
          text: (x.tags || []).join(", "),
          date: x.date,
          mins: 0,
          work: x.id,
          links: x.k ? [{ k: x.k, why: "" }] : [],
        },
        true,
      ),
    );
  if (added.length) {
    sfx("win");
    toast(
      `Filed ${added.length}${added.filter((x) => x.k).length < added.length ? ` · ${added.length - added.filter((x) => x.k).length} need a chapter` : ""}`,
    );
  }
  if (fail)
    toast(
      code === "too_large"
        ? `${fail} file${fail > 1 ? "s were" : " was"} too big (20 MB max)`
        : `${fail} couldn't be saved`,
    );
  commit();
}
const isImg = (w) => !w.type || w.type.startsWith("image/");
function upCard(w, i) {
  const u = w.k && unitByK(w.k),
    C = upCands(w.date);
  return `<div class="upc">${isImg(w) ? `<img src="/_blob/${esc(w.id)}" alt="${esc(w.title || "Upload")}" loading="lazy" onerror="this.replaceWith(Object.assign(document.createElement('span'),{className:'ph',textContent:'Photo'}))">` : `<a class="ph" href="/_blob/${esc(w.id)}" target="_blank" rel="noopener">${esc((w.name || "file").split(".").pop().toUpperCase())}</a>`}
    <div class="col" style="gap:4px;min-width:0"><b class="sm">${esc(w.title || w.name || "Upload")}</b><span class="xs muted">${esc(fmt(w.date))}${w.kind ? " · " + esc(w.kind) : ""}${(w.tags || []).length ? " · " + w.tags.map(esc).join(", ") : ""}</span>
    <select class="inp" style="height:36px;font-size:var(--fs-3)" data-upk="${esc(w.id)}" aria-label="Chapter"><option value="">${u ? "" : "Which chapter? "}Not linked to a chapter</option>${[...new Map([...(u ? [[u.k, u]] : []), ...C.map((c) => [c.u.k, c.u])]).values()].map((x) => `<option value="${esc(x.k)}" ${x.k === w.k ? "selected" : ""}>${esc(SUBJ[x.subj])} · ${esc(chT(x))}</option>`).join("")}</select></div></div>`;
}
// one square in the uploads grid: the photo or video itself, or the file's type; tap to open it full size
function upTile(w) {
  const u = unitByK(w.k),
    src = `/_blob/${esc(w.id)}`,
    vid = /^video\//.test(w.type || "") || /\.(mp4|mov|webm|m4v)$/i.test(w.name || "");
  return `<a class="uptile" href="${src}" target="_blank" rel="noopener" title="${esc((w.title || w.name || "Upload") + (u ? " · " + chT(u) : "") + " · " + fmt(w.date))}">${isImg(w) ? `<img src="${src}" alt="${esc(w.title || "Upload")}" loading="lazy">` : vid ? `<video src="${src}" muted preload="metadata"></video><span class="upplay">▶</span>` : `<span class="upfile">${esc((w.name || "file").split(".").pop().toUpperCase())}</span>`}</a>`;
}
function uploadsView() {
  setSheetTitle("Uploads");
  const U = (S.work || []).slice().sort((a, b) => ((b.date || "") < (a.date || "") ? -1 : 1)),
    P = ui.up;
  let h = `<label class="drop ${P ? "busy" : ""}">${blob("var(--leaf)", 5, "wow", "", 'width="48" height="48"')}<b>${P ? (P.step === "tag" ? "Reading and filing…" : `Saving ${P.i} of ${P.n}…`) : "Add photos, videos and files"}</b><span class="xs muted">${P ? "Keep this open for a moment." : "Pick as many as you like: worksheets, drawings, notebook pages, experiments, outings. DeepKids matches each to the day and chapter. Nothing to fill in."}</span><input type="file" id="upFiles" multiple accept="image/*,application/pdf,video/*,.doc,.docx,.ppt,.pptx" hidden ${P ? "disabled" : ""}></label>
  ${ASSETS ? "" : `<p class="xs muted">${NOFILES}</p>`}`;
  const need = U.filter((w) => !w.k);
  if (need.length)
    h += `<section class="sec"><div class="sech"><h3 class="fs5">Need a chapter</h3><span class="pill">${need.length}</span></div><p class="xs muted">Pick one, or leave it as a general memory.</p><div class="col" style="gap:8px">${need.map(upCard).join("")}</div></section>`;
  const done = U.filter((w) => w.k);
  if (done.length)
    h += `<section class="sec"><div class="sech"><h3 class="fs5">Everything so far</h3><span class="pill">${done.length}</span></div><div class="upgrid">${done.map(upTile).join("")}</div></section>`;
  if (!U.length) h += `<p class="note">Nothing uploaded yet.</p>`;
  return h;
}
const CHC = {
  math: "#2A8FB0",
  eng: "#C24F8A",
  hin: "#D98A2B",
  sci: "#3F8A4F",
  wml: "#C9A227",
  wart: "#C24F8A",
};
const hmin = (m) => {
  m = Math.round(m);
  return m < 60 ? m + " min" : Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " m" : "");
};
// timed study, by day and subject: lesson steps (21-actions) and the time spent inside a DeepKids-track unit (fxOpen)
function addMins(subj, sec) {
  if (!subj) return;
  S.mins = S.mins || {};
  const key = today + "|" + subj;
  S.mins[key] = Math.round(((S.mins[key] || 0) + sec / 60) * 10) / 10;
}
function trackData() {
  const D = {},
    day = (d) => (D[d] = D[d] || { m: {}, e: {}, l: 0, did: [] }),
    add = (d, s, f, m) => {
      const x = day(d);
      x[f][s] = (x[f][s] || 0) + m;
    };
  Object.entries(S.mins || {}).forEach(([k, m]) => {
    const [d, s] = k.split("|");
    add(d, s, "m", m);
  });
  (S.pace || []).forEach((p) => {
    const u = unitByK(p.k);
    if (!u || S.mins?.[p.date + "|" + u.subj] !== undefined) return;
    add(p.date, u.subj, "m", p.took || 0);
  });
  S.log
    .slice()
    .reverse()
    .forEach((l) => {
      if (l.kind === "free" && !l.title) return;
      const x = day(l.date),
        u = unitByK(l.key);
      if (!x.m[l.subj] && l.kind !== "skipped") add(l.date, l.subj, "e", lessonMins(l.subj));
      x.did.push({ t: "lesson", s: l.subj, u, n: l.n, title: l.title, at: l.at, sk: l.kind === "skipped" });
    });
  Object.entries(S.tasks || {}).forEach(([k, o]) =>
    Object.entries(o).forEach(([id, d]) => {
      if (typeof d !== "string" || !/^\d{4}-/.test(d)) return;
      const [uk, w] = k.split("#"),
        u = unitByK(uk);
      if (!u) return;
      if (id === "ws") {
        const pw = w && u.c?.p?.worksheets?.find((z) => z.id === w);
        day(d).did.push({ t: "ws", s: u.subj, u, title: pw ? pw.title : "Worksheet" });
      }
    }),
  );
  Object.entries(weekSt()).forEach(([key, w]) => {
    const j = key.lastIndexOf("|"),
      u = unitByK(key.slice(0, j));
    if (!u) return;
    if (w.started && w.st !== "done") day(w.started).did.push({ t: "start", s: u.subj, u, title: w.title });
    if (w.done) day(w.done).did.push({ t: "proj", s: u.subj, u, title: w.title });
  });
  Object.entries(S.quiz || {}).forEach(([key, q]) => {
    const j = key.lastIndexOf("|"),
      u = unitByK(key.slice(0, j)),
      its = Object.values(q);
    if (!u || !its.length) return;
    const d = its
      .map((x) => x.d)
      .sort()
      .pop();
    day(d).did.push({
      t: "quiz",
      s: u.subj,
      u,
      n: +key.slice(j + 1),
      title: `${its.filter((x) => x.r).length} of ${its.length} got it`,
    });
  });
  (S.work || []).forEach((w) => {
    if (w.date) day(w.date).did.push({ t: "up", w, u: w.k && unitByK(w.k), s: w.k && unitByK(w.k)?.subj });
  });
  Object.entries(fxSt().done).forEach(([id, D]) => {
    const u = unitBy("unit|" + id),
      P = DATA.units?.[id]?.parts || [];
    Object.entries(D).forEach(([k, d]) => {
      if (!k.startsWith("at:")) return;
      const pt = P.find((p) => p[0] === k.slice(3));
      day(d).did.push({ t: "part", s: u?.subj, u, title: pt ? pt[1] : "A part" });
    });
  });
  Object.entries(S.evlog || {}).forEach(([k, r]) => {
    const j = k.indexOf("|"),
      e = evFind(k.slice(j + 1));
    day(k.slice(0, j)).did.push({ t: "ev", title: e?.title || "Class", r });
  });
  (S.exps || []).forEach((e) => (e.checks || []).forEach((d) => day(d).did.push({ t: "check", title: e.title })));
  lifeSt().forEach((m) => {
    day(m.date).l += +m.mins || 0;
    day(m.date).did.push({ t: "life", title: m.title, m });
  });
  return D;
}
const dTot = (x) =>
  Object.values(x.m).reduce((a, b) => a + b, 0) + Object.values(x.e).reduce((a, b) => a + b, 0) + (x.l || 0);
/* one line of the day's log, by what was done; ch is the chapter name */
const DID_LINE = {
  lesson: (x, ch) =>
    `<li><b>${ch}</b>${x.n ? ` · Part ${x.n}` : ""}${x.sk ? " (skipped)" : ""}${x.at != null ? ` <span class="xs muted">${clock(x.at)}</span>` : ""}</li>`,
  ws: (x, ch) => `<li>Worksheet finished: ${esc(x.title)} <span class="xs muted">${ch}</span></li>`,
  quiz: (x, ch) => `<li>Quiz, Part ${x.n}: ${esc(x.title)} <span class="xs muted">${ch}</span></li>`,
  proj: (x, ch) => `<li>Finished: ${esc(x.title)} <span class="xs muted">${ch}</span></li>`,
  start: (x, ch) => `<li>Started: ${esc(x.title)} <span class="xs muted">${ch}</span></li>`,
  ev: (x) => evLogLine(x),
  check: (x) => `<li>Checked on: ${esc(x.title)}</li>`,
  life: (x) =>
    `<li>${LIFEK[x.m.kind][0]} ${esc(x.title)}${x.m.mins ? ` <span class="xs muted">${hmin(x.m.mins)}</span>` : ""}</li>`,
  part: (x, ch) => `<li>${esc(x.title)} <span class="xs muted">${ch}</span></li>`,
};
function didLine(x) {
  const f = DID_LINE[x.t];
  return f ? f(x, x.u ? esc(chT(x.u)) : "") : "";
}
function trackChart(T, days) {
  const subs = SUBJ_KEYS.filter((s) => days.some((d) => T[d] && (T[d].m[s] || 0) + (T[d].e[s] || 0) > 0)),
    mx = Math.max(30, ...days.map((d) => (T[d] ? dTot(T[d]) : 0))),
    top = Math.ceil(mx / 30) * 30;
  if (!subs.length) return `<p class="note">No study time here yet. Time is measured as you go through lessons.</p>`;
  return `<div class="tlegend">${subs.map((s) => `<span><i style="background:${CHC[s]}"></i>${esc(SUBJ[s])}</span>`).join("")}<span class="xs muted"><i class="est"></i>Lighter: planned time, not timed</span></div>
  <div class="tchart" role="img" aria-label="Minutes studied each day"><div class="tgrid"><span style="bottom:100%">${hmin(top)}</span><span style="bottom:50%">${hmin(top / 2)}</span><span style="bottom:0">0</span></div>
  <div class="tbars">${days
    .map((d) => {
      const x = T[d] || { m: {}, e: {} },
        t = dTot(x),
        segs = subs
          .flatMap((s) => [
            [s, x.m[s] || 0, 0],
            [s, x.e[s] || 0, 1],
          ])
          .filter((z) => z[1] > 0),
        tip =
          `${fmt(d)} · ${hmin(t)}` +
          subs
            .filter((s) => (x.m[s] || 0) + (x.e[s] || 0))
            .map((s) => `\n${SUBJ[s]}: ${hmin((x.m[s] || 0) + (x.e[s] || 0))}${x.e[s] && !x.m[s] ? " (planned)" : ""}`)
            .join("");
      return `<div class="tcol" data-tip="${esc(t ? tip : fmt(d) + " · no study")}" tabindex="0"><div class="tstack" style="height:${(t / top) * 100}%">${segs.map(([s, m, e]) => `<i style="flex:${m};background:${CHC[s]};${e ? "opacity:.45" : ""}"></i>`).join("")}</div><span class="tx ${d === today ? "on" : ""}">${parse(d).getDate()}</span></div>`;
    })
    .join("")}</div></div>`;
}
function trackView() {
  setSheetTitle("Tracking");
  const T = trackData(),
    ds = Object.keys(T)
      .filter((d) => d <= today)
      .sort()
      .reverse(),
    study = ds.filter((d) => dTot(T[d]) > 0 || T[d].did.some((x) => x.t === "lesson"));
  const all = study.reduce((a, d) => a + dTot(T[d]), 0),
    wk = study.filter((d) => d > addDays(today, -7)).reduce((a, d) => a + dTot(T[d]), 0),
    F = fxSt(),
    fin =
      Object.keys(S.progress || {}).filter((k) => statusOf(k) === "completed").length +
      Object.keys({ ...F.done, ...F.time }).filter((id) => ["completed", "mastered"].includes(statusOf("unit|" + id)))
        .length;
  let h = `<div class="tiles"><div class="tile"><b>${hmin(all)}</b><span>studied in all</span></div><div class="tile"><b>${study.length}</b><span>study days</span></div><div class="tile"><b>${hmin(study.length ? all / study.length : 0)}</b><span>a study day, on average</span></div><div class="tile"><b>${hmin(wk)}</b><span>in the last 7 days</span></div><div class="tile"><b>${fin}</b><span>topics finished</span></div></div>`;
  h += trackPeriod(T);
  return h;
}
// subjects with timed study on a day but no lesson line of their own
const timeOnly = (x) =>
  SUBJ_KEYS.filter((s) => (x.m[s] || 0) + (x.e[s] || 0) > 0 && !x.did.some((z) => z.s === s))
    .map((s) => `<li>${esc(SUBJ[s])} <span class="xs muted">${hmin((x.m[s] || 0) + (x.e[s] || 0))}</span></li>`)
    .join("");
// one day, week or month: how much time, by subject, and everything done in it, day by day
function trackPeriod(T) {
  const P = ui.tp || "week",
    o = Math.min(0, ui.tpo || 0),
    wd = parse(today).getDay();
  let days, label;
  if (P === "day") {
    days = [addDays(today, o)];
    label = o ? fmt(days[0]) : "Today";
  } else if (P === "week") {
    const mon = addDays(today, -((wd + 6) % 7) + 7 * o);
    days = Array.from({ length: 7 }, (_, i) => addDays(mon, i));
    label = o ? "Week of " + fmt(mon) : "This week";
  } else {
    const f = parse(today);
    f.setDate(1);
    f.setMonth(f.getMonth() + o);
    const first = iso(f),
      n = new Date(f.getFullYear(), f.getMonth() + 1, 0).getDate();
    days = Array.from({ length: n }, (_, i) => addDays(first, i));
    label = f.toLocaleDateString(undefined, { month: "long", year: "numeric" });
  }
  const past = days.filter((d) => d <= today),
    tot = past.reduce((a, d) => a + (T[d] ? dTot(T[d]) : 0), 0),
    by = {};
  past.forEach((d) =>
    SUBJ_KEYS.forEach((s) => {
      const m = T[d] ? (T[d].m[s] || 0) + (T[d].e[s] || 0) : 0;
      if (m) by[s] = (by[s] || 0) + m;
    }),
  );
  const mx = Math.max(1, ...Object.values(by)),
    did = past
      .slice()
      .reverse()
      .filter((d) => T[d]?.did.length || dTot(T[d] || { m: {}, e: {} }) > 0);
  return `<section class="sec"><div class="seg">${[
    ["day", "Day"],
    ["week", "Week"],
    ["month", "Month"],
  ]
    .map(([k, n]) => `<button aria-pressed="${P === k}" data-act="tp" data-v="${k}">${n}</button>`)
    .join("")}</div>
   <div class="pager"><button class="iconbtn" data-act="tpo" data-d="-1" aria-label="Earlier">${icon("back")}</button><b>${esc(label)}</b><button class="iconbtn" data-act="tpo" data-d="1" ${o >= 0 ? "disabled" : ""} aria-label="Later">${icon("next")}</button></div>
   <div class="tiles"><div class="tile"><b>${hmin(tot)}</b><span>studied</span></div><div class="tile"><b>${past.filter((d) => T[d] && dTot(T[d]) > 0).length}</b><span>study day${P === "day" ? "" : "s"}</span></div></div>
   ${P === "day" ? "" : trackChart(T, days)}
   ${
     Object.keys(by).length
       ? `<div class="col" style="gap:8px">${SUBJ_KEYS.filter((s) => by[s])
           .map(
             (s) =>
               `<div class="hbar"><span class="sm"><b>${esc(SUBJ[s])}</b> · ${hmin(by[s])}</span><div class="hb"><i style="width:${(by[s] / mx) * 100}%;background:${CHC[s]}"></i></div></div>`,
           )
           .join("")}</div>`
       : ""
   }
   <div class="sech mt8"><h3 class="fs5">What was done</h3></div>
   ${
     did.length
       ? did
           .map(
             (d) =>
               `<details class="card tday" ${d === did[0] ? "open" : ""}><summary><b>${esc(fmt(d))}</b> <span class="sm muted">· ${dTot(T[d]) ? hmin(dTot(T[d])) : "no timed study"}</span></summary><ul class="sm">${T[
                 d
               ].did
                 .filter((z) => z.t !== "up")
                 .map(didLine)
                 .join(
                   "",
                 )}${timeOnly(T[d])}${T[d].did.some((z) => z.t === "up") ? `<li>${T[d].did.filter((z) => z.t === "up").length} photo or file uploaded</li>` : ""}</ul></details>`,
           )
           .join("")
       : `<p class="note">Nothing done in this ${P} yet.</p>`
   }</section>`;
}
let TIP = null;
function tipAt(el) {
  if (!TIP) {
    TIP = document.createElement("div");
    TIP.id = "tip";
    document.body.appendChild(TIP);
  }
  TIP.textContent = el.dataset.tip;
  TIP.style.display = "block";
  const r = el.getBoundingClientRect(),
    w = TIP.offsetWidth;
  TIP.style.left = Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + "px";
  TIP.style.top = Math.max(8, r.top - TIP.offsetHeight - 8) + "px";
}
const GRADE = (p) =>
  p >= 91
    ? "A1"
    : p >= 81
      ? "A2"
      : p >= 71
        ? "B1"
        : p >= 61
          ? "B2"
          : p >= 51
            ? "C1"
            : p >= 41
              ? "C2"
              : p >= 33
                ? "D"
                : "E";
const BOARDN = {
  unit: "DeepKids unit",
  combined: "DeepKids track",
  ncert: "NCERT / CBSE",
  cambridge: "Cambridge Primary",
  nios: "NIOS Open Basic Education",
  waldorf: "Waldorf (Steiner) education",
};
const lvN = (b, l) =>
  b === "nios"
    ? l === 3
      ? "Level A (≈ Class 3)"
      : l === 5
        ? "Level B (≈ Class 5)"
        : "Level " + l
    : b === "cambridge"
      ? `Stage ${l} (≈ Class ${l})`
      : `Class ${l}`;
function chScore(u) {
  const k = u.k,
    P = u.c?.p,
    cov = u.board === "unit" ? fxCover(u) : Math.min(1, done(k) / sessionsFor(u));
  let r = 0,
    n = 0;
  if (u.board === "unit") {
    // a DeepKids unit keeps its answers with its own progress
    const sc = fxSt().score[u.c.unit];
    n = sc ? sc.r + sc.w : 0;
    r = sc ? sc.r : 0;
  }
  const sets = [
    ...(u.c?.x?.wsd ? [[k, u.c.x.wsd]] : []),
    ...(P?.worksheets || []).map((w) => [k + "#" + w.id, w.sections]),
  ];
  sets.forEach(([kk, W]) =>
    W.forEach(([_, its], si) =>
      its.forEach((it, ii) => {
        const v = answerOf(kk, si + "-" + ii);
        if (v === undefined || v === "") return;
        if (it.t === "mcq") {
          n++;
          if (v === it.a) r++;
        } else if (it.t === "match" && v && typeof v === "object")
          it.pairs.forEach(([l, rr]) => {
            if (v[l] !== undefined) {
              n++;
              if (v[l] === rr) r++;
            }
          });
        else if (it.t === "fill")
          [].concat(v).forEach((x, bi) => {
            if (!x) return;
            n++;
            const acc = []
              .concat(it.a[bi] ?? "")
              .join("/")
              .split("/")
              .map((z) => z.trim().toLowerCase());
            if (acc.includes(String(x).trim().toLowerCase())) r++;
          });
      }),
    ),
  );
  Object.entries(S.quiz || {}).forEach(([kk, q]) => {
    if (kk.slice(0, kk.lastIndexOf("|")) !== k) return;
    Object.values(q).forEach((x) => {
      n++;
      if (x.r) r++;
    });
  });
  const dn = done(k),
    due = (it) => !it.day || it.day <= dn,
    pool = [
      ...(P?.worksheets || []).filter(due).map((w) => taskDone(k + "#" + w.id, "ws")),
      ...(P?.experiments || []).filter(due).map((e) => taskDone(k, e.id)),
      ...(P?.activities || []).filter(due).map((a) => taskDone(k, a.id)),
      ...(u.c?.x?.wsd && cov >= 1 ? [taskDone(k, "ws")] : []),
    ];
  const prac = pool.length ? pool.filter(Boolean).length / pool.length : null,
    acc = n ? r / n : null,
    parts = [
      [acc, 0.7],
      [prac, 0.3],
    ].filter((p) => p[0] !== null),
    w = parts.reduce((a, p) => a + p[1], 0),
    score = w ? Math.round((parts.reduce((a, p) => a + p[0] * p[1], 0) / w) * 100) : null;
  const last = S.log
    .filter((l) => l.key === k)
    .map((l) => l.date)
    .sort();
  return {
    u,
    cov,
    acc,
    n,
    r,
    prac,
    score,
    grade: score == null ? "" : GRADE(score),
    fin: statusOf(k) === "completed" || done(k) >= sessionsFor(u),
    from: last[0],
    to: last[last.length - 1],
  };
}
function schoolData() {
  // chapters with sessions logged, and DeepKids units a family has started (those keep their progress in S.fx)
  const fxStarted = [
      ...new Set([
        ...Object.keys(fxSt().done || {}),
        ...S.log
          .map((l) => l.key)
          .filter((k) => k.startsWith("unit|"))
          .map((k) => k.slice(5)),
      ]),
    ]
      .filter((id) => DATA.units?.[id] && fxUnitSt("unit|" + id) !== "none")
      .map((id) => unitBy("unit|" + id)),
    studied = [
      ...Object.keys(S.progress || {})
        .filter((k) => done(k) > 0)
        .map(unitByK),
      ...fxStarted,
    ].filter((u) => u && u.board !== "gen"),
    sc = studied.map(chScore),
    T = trackData(),
    ds = Object.keys(T)
      .filter((d) => dTot(T[d]) > 0 || T[d].did.some((x) => x.t === "lesson"))
      .sort();
  const finK = new Set(sc.filter((x) => x.fin).map((x) => x.u.k)),
    stK = new Set(sc.map((x) => x.u.k)),
    RC = DATA.rconcepts || [],
    conOf = {};
  RC.forEach((c) => c.chapters.forEach((k) => (conOf[k] = conOf[k] || []).push(c)));
  const cDone = new Set(RC.filter((c) => c.chapters.some((k) => finK.has(k))).map((c) => c.id)),
    cSome = new Set(RC.filter((c) => c.chapters.some((k) => stK.has(k))).map((c) => c.id));
  const subs = SUBJ_KEYS.filter((s) => S.subjects.includes(s) || sc.some((x) => x.u.subj === s)).map((s) => {
    const L = sc.filter((x) => x.u.subj === s),
      G = L.filter((x) => x.score != null),
      wt = G.reduce((a, x) => a + x.n + 1, 0),
      score = G.length ? Math.round(G.reduce((a, x) => a + x.score * (x.n + 1), 0) / wt) : null,
      mins = ds.reduce((a, d) => a + (T[d].m[s] || 0) + (T[d].e[s] || 0), 0);
    const boards = ["ncert", "cambridge", "nios"]
      .map((b) => {
        const us = DATA.items.filter((u) => u.board === b && u.subj === s);
        if (!us.length) return null;
        const lv = {};
        us.forEach((u) => {
          const R = (lv[u.level] = lv[u.level] || { tot: 0, done: 0, eq: 0, going: 0 });
          R.tot++;
          const cs = conOf[u.k] || [];
          if (finK.has(u.k)) R.done++;
          else if (stK.has(u.k)) R.going++;
          else if (cs.length && cs.every((c) => cDone.has(c.id))) R.eq++;
          else if (cs.some((c) => cDone.has(c.id) || cSome.has(c.id))) R.going++;
        });
        const levels = Object.keys(lv)
            .map(Number)
            .sort((a, b) => a - b),
          reached = levels.filter((l) => (lv[l].done + lv[l].eq) / lv[l].tot >= 0.8).pop(),
          working = levels.filter((l) => lv[l].done + lv[l].eq + lv[l].going > 0).pop();
        return { b, lv, levels, reached, working };
      })
      .filter(Boolean);
    return { s, L, score, grade: score == null ? "" : GRADE(score), mins, level: S.levels?.[s], boards };
  });
  const ws = Object.entries(S.tasks || {}).filter(([k, o]) => o.ws).length,
    proj = Object.values(weekSt()).filter((w) => w.st === "done").length,
    qz = Object.values(S.quiz || {}).reduce((a, q) => a + Object.keys(q).length, 0);
  const months = {};
  ds.forEach((d) => {
    const m = d.slice(0, 7);
    months[m] = months[m] || { d: 0, m: 0 };
    months[m].d++;
    months[m].m += dTot(T[d]);
  });
  return {
    subs,
    ds,
    from: ds[0],
    to: ds[ds.length - 1],
    mins: ds.reduce((a, d) => a + dTot(T[d]), 0),
    ws,
    proj,
    qz,
    ups: (S.work || []).length,
    months,
    cross: RC.length,
  };
}
const SCORE_NOTE =
  "Scores (0–100) measure the work done so far, not how far the child has got: 70% accuracy on auto-checked worksheet items and quiz questions, 30% worksheets, experiments and activities finished out of those due by the parts completed. How much of each chapter is complete is shown separately. Subject scores weight chapters by how many answers were checked. Grades use the CBSE 8-point scale: A1 91–100, A2 81–90, B1 71–80, B2 61–70, C1 51–60, C2 41–50, D 33–40, E below 33. These are records of home learning, not exam marks.";
function covCell(R) {
  if (!R) return "—";
  const p = Math.round(((R.done + R.eq) / R.tot) * 100);
  return `${p}%<span class="xs muted"> · ${R.done} done${R.eq ? `, ${R.eq} by equivalent` : ""}${R.going ? `, ${R.going} begun` : ""} of ${R.tot}</span>`;
}
function schoolView() {
  setSheetTitle("Moving to a school");
  const D = schoolData(),
    I = S.school || {},
    f = (k, l, type = "text", ph = "") =>
      `<div class="field"><label for="sch-${k}">${l}</label><input class="inp" id="sch-${k}" type="${type}" data-sch="${k}" value="${esc(I[k] || "")}" placeholder="${esc(ph)}"></div>`;
  let h = `<p class="sm muted">A full record of what ${esc(S.child || "your child")} has covered at home, by board and level, with scores. Download it as a transcript for the new school.</p>
  <div class="row" style="gap:10px;flex-wrap:wrap"><button class="btn accent sm" data-act="tsave">Download transcript</button><button class="btn soft sm" data-act="tprint">Print or save as PDF</button></div>
  <details class="card"><summary><b>Details for the school</b> <span class="xs muted">· optional</span></summary><div class="fgrid" style="margin-top:10px">${f("dob", "Date of birth", "date")}${f("to", "School applying to", "text", "e.g. Kendriya Vidyalaya, Indiranagar")}${f("cls", "Class applying for", "text", "e.g. Class 4")}${f("contact", "Parent phone or email")}</div><div class="field"><label for="sch-note">A note for the school</label><textarea class="inp" id="sch-note" data-sch="note" rows="3" placeholder="How you homeschool, strengths, anything they should know">${esc(I.note || "")}</textarea></div></details>`;
  h += testSection();
  h += `<div class="tiles"><div class="tile"><b>${D.ds.length}</b><span>study days${D.from ? ` since ${esc(fmt(D.from))}` : ""}</span></div><div class="tile"><b>${hmin(D.mins)}</b><span>of study</span></div><div class="tile"><b>${D.subs.reduce((a, x) => a + x.L.filter((c) => c.fin).length, 0)}</b><span>chapters completed</span></div><div class="tile"><b>${D.ws}</b><span>worksheets finished</span></div></div>`;
  const idle = D.subs.filter((x) => !x.L.length);
  D.subs
    .filter((x) => x.L.length)
    .forEach((x) => {
      h += `<section class="card ${subjClass(x.s)}"><div class="sech"><h3 class="fs5">${esc(SUBJ[x.s])}</h3>${x.score != null ? `<span class="grade" title="Score ${x.score}">${x.grade} · ${x.score}</span>` : `<span class="xs muted">no checked work yet</span>`}</div>
    <p class="xs muted">${hmin(x.mins)} · ${x.L.filter((c) => c.fin).length} chapters completed, ${x.L.filter((c) => !c.fin).length} in progress${x.level ? ` · working at Level ${x.level}` : ""}</p>
    <div class="grid"><table class="rtab"><tr><th>Board</th><th>Where the child is</th>${[1, 2, 3, 4, 5].map((l) => `<th>L${l}</th>`).join("")}</tr>${x.boards.map((B) => `<tr><td><b>${esc(BOARDN[B.b])}</b></td><td class="xs">${B.reached ? `Covers ${esc(lvN(B.b, B.reached))}` : B.working ? `Working on ${esc(lvN(B.b, B.working))}` : "Not begun"}</td>${[1, 2, 3, 4, 5].map((l) => `<td class="xs">${B.lv[l] ? Math.round(((B.lv[l].done + B.lv[l].eq) / B.lv[l].tot) * 100) + "%" : "·"}</td>`).join("")}</tr>`).join("")}</table></div>
    ${
      x.L.length
        ? `<details><summary class="link sm pointer">Chapters and scores (${x.L.length})</summary><table class="rtab mt8"><tr><th>Chapter</th><th>Done</th><th>Accuracy</th><th>Score</th></tr>${x.L.sort(
            (a, b) => a.u.level - b.u.level || (+a.u.n || 0) - (+b.u.n || 0),
          )
            .map(
              (c) =>
                `<tr><td><b>${esc(chT(c.u))}</b><br><span class="xs muted">${esc(BOARDN[c.u.board] || c.u.book)} · ${esc(lvN(c.u.board, c.u.level))}</span></td><td>${Math.round(c.cov * 100)}%</td><td>${c.acc == null ? "—" : Math.round(c.acc * 100) + "%"}<span class="xs muted">${c.n ? ` (${c.r}/${c.n})` : ""}</span></td><td>${c.score == null ? "—" : `<b>${c.grade}</b> ${c.score}`}</td></tr>`,
            )
            .join("")}</table></details>`
        : ""
    }</section>`;
    });
  if (idle.length) h += `<p class="sm muted">Not started yet: ${idle.map((x) => esc(SUBJ[x.s])).join(", ")}.</p>`;
  if (!D.subs.some((x) => x.L.length)) h += `<p class="note">Finish a few lessons and the report fills in here.</p>`;
  h += `<p class="xs muted">${SCORE_NOTE}</p><p class="xs muted">Board percentages count chapters done in that board, plus Science chapters of other boards that teach the same ideas (${D.cross} shared Science concepts are mapped across NCERT, Cambridge and NIOS). Other subjects count each board's own chapters only.</p>`;
  h += bundleSection();
  return h;
}
function transcriptDoc() {
  const D = schoolData(),
    I = S.school || {},
    kid = S.child || "Student",
    row = (a, b) => (b ? `<tr><th>${a}</th><td>${b}</td></tr>` : "");
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(kid)} · Home education transcript</title><style>${FSVARS}body{font:14px/1.5 system-ui,sans-serif;color:#222;max-width:820px;margin:24px auto;padding:0 16px}h1{font-size:22px;margin:0}h2{font-size:17px;margin:26px 0 6px;border-bottom:2px solid #333;padding-bottom:3px}h3{font-size:15px;margin:16px 0 4px}table{border-collapse:collapse;width:100%;margin:4px 0}th,td{border:1px solid #bbb;padding:5px 8px;text-align:left;vertical-align:top}th{background:#f2f2f2}.k th{width:34%;background:#fafafa}.muted{color:#666}.sm{font-size:12px}.sig{display:flex;gap:40px;margin-top:40px}.sig div{flex:1;border-top:1px solid #333;padding-top:4px;font-size:12px}@media print{body{margin:0}h2{break-after:avoid}table{break-inside:auto}tr{break-inside:avoid}}</style></head><body>
  <h1>Home education transcript</h1><p class="muted">Prepared with DeepKids · ${esc(new Date().toLocaleDateString(undefined, { day: "numeric", month: "long", year: "numeric" }))}</p>
  <h2>Student</h2><table class="k">${row("Name", esc(kid))}${row("Date of birth", I.dob ? esc(parse(I.dob).toLocaleDateString(undefined, { day: "numeric", month: "long", year: "numeric" })) : "")}${row("Age", S.age ? esc(S.age) + " years" : "")}${row("Parent / guardian", esc(S.parent?.name || ""))}${row("Contact", esc(I.contact || ""))}${row("Applying to", esc([I.to, I.cls].filter(Boolean).join(", ")))}${row(
    "Boards followed",
    esc(
      boardsOn()
        .map((b) => BOARDN[b] || b)
        .join(", ") || "DeepKids",
    ),
  )}${row("Period of home learning", D.from ? esc(fmt(D.from) + " to " + fmt(D.to)) : "")}</table>
  <h2>Summary</h2><table><tr><th>Subject</th><th>Level working at</th><th>Chapters completed</th><th>In progress</th><th>Study time</th><th>Score</th><th>Grade</th></tr>${D.subs.map((x) => `<tr><td>${esc(SUBJ[x.s])}</td><td>${x.level ? "Level " + x.level + " (≈ Class " + x.level + ")" : "—"}</td><td>${x.L.filter((c) => c.fin).length}</td><td>${x.L.filter((c) => !c.fin).length}</td><td>${hmin(x.mins)}</td><td>${x.score ?? "—"}</td><td>${x.grade || "—"}</td></tr>`).join("")}</table>
  <p class="sm">Study days: ${D.ds.length} · Total study time: ${hmin(D.mins)} · Worksheets finished: ${D.ws} · Quiz questions answered: ${D.qz} · Projects and experiments finished: ${D.proj} · Work samples kept: ${D.ups}</p>
  <h2>Coverage by board and level</h2><p class="sm muted">Share of each board's chapters covered at each level. "By equivalent" counts Science chapters of a board whose ideas were all covered through another board's chapters.</p>${D.subs.map((x) => `<h3>${esc(SUBJ[x.s])}</h3><table><tr><th>Board</th><th>Level reached</th><th>Level 1</th><th>Level 2</th><th>Level 3</th><th>Level 4</th><th>Level 5</th></tr>${x.boards.map((B) => `<tr><td>${esc(BOARDN[B.b])}</td><td>${B.reached ? esc(lvN(B.b, B.reached)) : B.working ? "Working on " + esc(lvN(B.b, B.working)) : "Not begun"}</td>${[1, 2, 3, 4, 5].map((l) => `<td>${covCell(B.lv[l])}</td>`).join("")}</tr>`).join("")}</table>`).join("")}
  <h2>Chapters studied</h2>${
    D.subs
      .filter((x) => x.L.length)
      .map(
        (x) =>
          `<h3>${esc(SUBJ[x.s])}</h3><table><tr><th>Chapter</th><th>Board · level</th><th>Dates</th><th>Completed</th><th>Accuracy</th><th>Score</th><th>Grade</th></tr>${x.L.map((c) => `<tr><td>${esc(chT(c.u))}</td><td>${esc(BOARDN[c.u.board] || c.u.book)} · ${esc(lvN(c.u.board, c.u.level))}</td><td>${c.from ? esc(fmt(c.from)) + (c.to && c.to !== c.from ? " – " + esc(fmt(c.to)) : "") : ""}</td><td>${Math.round(c.cov * 100)}%</td><td>${c.acc == null ? "—" : Math.round(c.acc * 100) + "% (" + c.r + "/" + c.n + ")"}</td><td>${c.score ?? "—"}</td><td>${c.grade || "—"}</td></tr>`).join("")}</table>`,
      )
      .join("") || `<p>No chapters recorded yet.</p>`
  }
  <h2>Attendance</h2><table><tr><th>Month</th><th>Study days</th><th>Study time</th></tr>${Object.keys(D.months)
    .sort()
    .map(
      (m) =>
        `<tr><td>${esc(parse(m + "-01").toLocaleDateString(undefined, { month: "long", year: "numeric" }))}</td><td>${D.months[m].d}</td><td>${hmin(D.months[m].m)}</td></tr>`,
    )
    .join("")}</table>
  ${I.note ? `<h2>Note from the parent</h2><p>${esc(I.note).replace(/\n/g, "<br>")}</p>` : ""}
  ${lifeTranscript()}${quizTranscript()}${testTranscript()}<h2>How scores are worked out</h2><p class="sm">${SCORE_NOTE}</p><p class="sm">Study time is measured while lessons are open in the app; days without timing use the planned lesson length and are included in totals.</p>
  <h2>Declaration</h2><p class="sm">I confirm that this record reflects my child's home learning.</p><div class="sig"><div>Parent / guardian signature</div><div>Date</div></div></body></html>`;
}
async function saveDoc(html, name) {
  try {
    const dl = await window.claude?.use?.("downloads");
    if (dl) {
      await dl.save({ filename: name, data: html });
      toast("Saved");
      return;
    }
  } catch (e) {
    if (e?.code === "declined") return;
  }
  try {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([html], { type: "text/html" }));
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    toast("Saved");
  } catch (e) {
    toast("Couldn't save here. Try Print instead.");
  }
}
function printDoc(html) {
  const w = window.open("", "_blank");
  if (w) {
    w.document.write(html);
    w.document.close();
    setTimeout(() => {
      try {
        w.print();
      } catch (e) {}
    }, 300);
    return;
  }
  const f = document.createElement("iframe");
  f.style.cssText = "position:fixed;width:0;height:0;border:0";
  document.body.appendChild(f);
  f.srcdoc = html;
  f.onload = () => {
    try {
      f.contentWindow.print();
    } catch (e) {
      toast("Printing isn't allowed here. Download it, then print that.");
    }
    setTimeout(() => f.remove(), 4000);
  };
}
function folderData() {
  const keys = new Set([
      ...S.log.map((l) => l.key),
      ...Object.keys(S.ans || {}).map((k) => k.split("#")[0]),
      ...Object.keys(S.quiz || {}).map((k) => k.slice(0, k.lastIndexOf("|"))),
      ...Object.keys(weekSt()).map((k) => k.slice(0, k.lastIndexOf("|"))),
      ...Object.keys(S.tasks || {}).map((k) => k.split("#")[0]),
    ]),
    out = [];
  [...keys]
    .map(unitByK)
    .filter(Boolean)
    .forEach((u) => {
      const P = u.c?.p,
        ws = [],
        qz = [],
        pj = [];
      const addWs = (k, title, tier, W) => {
        const c = wsCount(k, W);
        if (!c.ans && !taskDone(k, "ws")) return;
        ws.push({ k, title, tier, W, ...c, fin: S.tasks[k]?.ws || "" });
      };
      (P?.worksheets || []).forEach((w) => addWs(u.k + "#" + w.id, w.title, w.tier, w.sections));
      if (u.c?.x?.wsd) addWs(u.k, "Chapter worksheet", "", u.c.x.wsd);
      Object.entries(S.quiz || {}).forEach(([k, q]) => {
        if (k.slice(0, k.lastIndexOf("|")) !== u.k) return;
        const n = +k.slice(k.lastIndexOf("|") + 1),
          its = Object.entries(q)
            .sort((a, b) => a[0] - b[0])
            .map(([, x]) => x);
        if (its.length)
          qz.push({
            n,
            its,
            d: its
              .map((x) => x.d)
              .sort()
              .pop(),
          });
      });
      qz.sort((a, b) => a.n - b.n);
      const ids = new Set([
        ...Object.keys(weekSt())
          .filter((k) => k.slice(0, k.lastIndexOf("|")) === u.k)
          .map((k) => k.slice(k.lastIndexOf("|") + 1)),
        ...Object.keys(S.tasks[u.k] || {}).filter(WKID),
      ]);
      ids.forEach((id) => {
        const w = wkOf(u.k, id);
        if (w) pj.push({ id, title: w.title || wkTitle(u, id, id), ...w });
      });
      if (ws.length || qz.length || pj.length) out.push({ u, ws, qz, pj });
    });
  return out.sort(
    (a, b) =>
      SUBJ_KEYS.indexOf(a.u.subj) - SUBJ_KEYS.indexOf(b.u.subj) || a.u.level - b.u.level || (a.u.n || 0) - (b.u.n || 0),
  );
}
function folderBody(F, flat) {
  if (!F.length)
    return `<p class="note">Nothing here yet. Finished worksheets, quiz answers and projects collect here as you go.</p>`;
  return F.map(({ u, ws, qz, pj }, ci) => {
    const inner = `${ws.map((w) => `<div class="fws"><h4>${esc(w.title)}${w.tier ? ` <span class="xs muted">(${esc(TIER[w.tier] || "")})</span>` : ""}</h4><p class="xs muted">${w.fin ? "Finished " + fmt(w.fin) : "In progress"} · ${w.ans} of ${w.tot} answered</p>${w.W.map(([sn, its], si) => `<p class="xs eyebrow">${esc(sn)}</p><ol class="fq">${its.map((it, ii) => `<li><p class="sm">${esc(it.p)}</p>${ansHtml(it, answerOf(w.k, si + "-" + ii), w.k + "|" + si + "-" + ii)}</li>`).join("")}</ol>`).join("")}</div>`).join("")}
    ${qz.map((q) => `<div class="fws"><h4>Quiz · Part ${q.n}</h4><p class="xs muted">${q.d ? fmt(q.d) + " · " : ""}${q.its.filter((x) => x.r).length} of ${q.its.length} got it</p><ol class="fq">${q.its.map((x) => `<li><p class="sm"><b>${esc(x.q)}</b> ${x.r ? `<span class="fok">Got it</span>` : `<span class="fno">Not yet</span>`}</p><p class="xs muted">${esc(x.a)}</p></li>`).join("")}</ol></div>`).join("")}
    ${pj.length ? `<div class="fws"><h4>Activities, experiments and projects</h4><ul class="sm">${pj.map((p) => `<li><b>${esc(p.title)}</b> · ${p.st === "done" ? `finished ${fmt(p.done)}${p.started && p.started !== p.done ? `, started ${fmt(p.started)}` : ""}` : p.st === "started" ? `started ${fmt(p.started)}, not finished` : `in the pipeline since ${fmt(p.planned)}`}</li>`).join("")}</ul></div>` : ""}`;
    const head = esc(chT(u)),
      meta = `${esc(SUBJ[u.subj])} · ${[ws.length && ws.length + " worksheet" + (ws.length > 1 ? "s" : ""), qz.length && qz.length + " quiz" + (qz.length > 1 ? "zes" : ""), pj.length && pj.length + " project" + (pj.length > 1 ? "s" : "")].filter(Boolean).join(" · ")}`;
    return flat
      ? `<section><h3>${head}</h3><p class="xs muted">${meta}</p>${inner}</section>`
      : `<details class="card fch" ${ci === 0 ? "open" : ""}><summary><b>${head}</b><br><span class="xs muted">${meta}</span></summary>${inner}</details>`;
  }).join("");
}
function folderView() {
  setSheetTitle("Work folder");
  const F = folderData();
  return `<p class="sm muted">Every worksheet with your child's answers, every quiz, and every project with its dates. Read it here any time, or save a copy.</p><div class="row" style="gap:10px;flex-wrap:wrap"><button class="btn accent sm" data-act="fsave" ${F.length ? "" : "disabled"}>Save a copy (.html)</button><button class="btn soft sm" data-act="fprint" ${F.length ? "" : "disabled"}>Print or save as PDF</button></div><p class="xs muted">Drawings made on screen are kept on this device.</p>${folderBody(F, false)}`;
}
function folderDoc(F0) {
  const F = F0 || folderData(),
    who = S.child || "My child";
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(who)} · DeepKids work folder</title><style>${FSVARS}body{font:15px/1.5 system-ui,sans-serif;color:#2b2340;max-width:760px;margin:24px auto;padding:0 16px}h1{font-size:24px}h3{margin:28px 0 2px;font-size:19px;border-top:2px solid #eee;padding-top:16px}h4{margin:14px 0 2px}.xs{font-size:12px}.sm{font-size:14px}.muted{color:#776f8a}.eyebrow{font-weight:700;text-transform:uppercase;letter-spacing:.04em;margin:10px 0 2px}ol,ul{padding-left:22px}li{margin:6px 0}p{margin:2px 0}.fok{color:#2e6b45;font-weight:700}.fno{color:#a0522d;font-weight:700}.fimg{max-width:320px;border:1px solid #ddd;border-radius:8px}table{border-collapse:collapse;font-size:13px}td,th{border:1px solid #ccc;padding:4px 8px;text-align:left}.fans{background:#f6f3ee;padding:6px 10px;border-radius:8px}</style></head><body><h1>${esc(who)}'s work folder</h1><p class="muted">DeepKids · saved ${esc(fmt(today))}</p>${folderBody(F, true)}</body></html>`;
}
async function folderSave() {
  return saveDoc(folderDoc(), `DeepKids work folder ${today}.html`);
}
function folderPrint() {
  printDoc(folderDoc());
}
const JOURNEY_TABS = {
  high: "Highlights",
  board: "Syllabus progress",
  beyond: "Beyond the syllabus",
};
function jrView() {
  const p = ui.sheet.p;
  setSheetTitle(JOURNEY_TABS[p] || "Journey");
  return jPart(p) || `<p class="note">Nothing here yet. It fills up as ${esc(S.child || "your child")} learns.</p>`;
}
function jPart(p) {
  let h = "";
  if (p === "high") {
    const Qs = quotes().slice(-3).reverse(),
      W = workOf().slice(-6).reverse();
    if (Qs.length || W.length)
      h += `<section class="sec"><div class="sech"><h3>Highlights</h3></div>${Qs.map((q) => `<div class="quote ${subjClass(q.u.subj)}"><span class="eyebrow">${esc(q.q || "")}</span><p>“${esc(q.a)}”</p><span class="xs muted">${esc(q.u.title)}</span></div>`).join("")}${thumbs(W)}</section>`;
  }
  if (p === "board") {
    const bs = boardsOn();
    if (bs.length)
      h += `<section class="sec"><div class="sech"><h3>${JOURNEY_TABS.board}</h3><span class="xs muted">school year from ${fmt(AY0())}</span></div>${bs
        .map((b) => {
          const R = S.subjects.map((s) => ({ s, r: boardRows(s, b) })).filter((x) => x.r);
          if (!R.length) return "";
          return `<div class="card"><b class="h5">${BOARDS[b]}</b>${R.map(({ s, r }) => `<div class="col" style="gap:4px"><div class="sech"><span class="sm" style="font-weight:800">${SUBJ[s]}</span><span class="xs ${r.behind.length ? "" : "muted"}" style="${r.behind.length ? "color:var(--bad);font-weight:800" : ""}">${r.behind.length ? `${r.behind.length} behind` : r.done.length >= r.exp ? "On track" : ""} · ${r.done.length} of ${r.us.length}</span></div><div class="bar ${subjClass(s)}"><span style="width:${(r.done.length / r.us.length) * 100}%;background:var(--c)"></span></div></div>`).join("")}</div>`;
        })
        .join("")}</section>`;
  }
  if (p === "beyond") {
    const beyond = S.log.filter((l) => l.kind === "free"),
      bk = [...new Set(beyond.map((l) => l.title))];
    h += `<section class="sec"><div class="sech"><h3>${JOURNEY_TABS.beyond}</h3></div><div class="card">${bk.length ? `<div class="row">${bk.map((t) => `<span class="chip">${esc(t)}</span>`).join("")}</div>` : `<p class="sm muted">Things you explore freely show up here.</p>`}<p class="xs muted">${S.exps.filter((e) => e.closed).length} experiments finished · ${quotes().length} big-question answers recorded</p></div></section>`;
  }
  return h;
}
function learnItems() {
  const out = [],
    seen = new Set(),
    seenT = new Set();
  [today, tomorrow()].forEach((d) =>
    lessonsOn(d).forEach((l) => {
      if (l.done || !l.n) return;
      prepFor(l.u, l.n, l.tot)
        .filter((p) => LEARNK.has(p.kind))
        .forEach((p) => {
          const tk = l.u.k + "|" + p.task;
          if (!seen.has(p.id) && !seenT.has(tk)) {
            seen.add(p.id);
            seenT.add(tk);
            out.push({ ...p, u: l.u, s: l.s, date: d });
          }
        });
    }),
  );
  return out;
}
function learnView() {
  setSheetTitle("For you");
  const its = learnItems(),
    groups = [];
  its.forEach((p) => {
    let g = groups.find((g) => g.u.k === p.u.k);
    if (!g) groups.push((g = { u: p.u, s: p.s, items: [] }));
    g.items.push(p);
  });
  const help = (S.parent?.help || []).filter((s) => S.subjects.includes(s));
  return `<section class="card r-you tint"><h2 class="fs6">Your learning</h2><p class="sm muted">Guides and reading to help you teach today and tomorrow. Nothing here is required.</p></section>
   ${
     groups
       .map((g) => {
         const guide = g.u.c?.x?.guide || (g.u.board !== "gen" ? DATA.prepgen.guide[g.u.subj] : summaryOf(g.u));
         return `<section class="card ${subjClass(g.s)}"><div class="row" style="gap:8px">${sblob(g.s, "happy", "", 'width="32" height="32"')}<b class="h5">${esc(g.u.title)}</b></div>${guide ? `<p class="sm">${esc(guide)}</p>` : ""}${g.items
           .filter((p) => p.kind !== "guide")
           .map(
             (p) =>
               `<div class="taskrow ${S.prep[p.id] ? "done" : ""}"><button class="ckb" data-act="prep" data-id="${p.id}" aria-label="Done: ${esc(p.task)}">${icon("check")}</button><div><b style="font-weight:800">${esc(p.task)}</b><p class="xs muted">From: ${esc(p.where)}</p></div></div>`,
           )
           .join(
             "",
           )}<button class="btn soft sm self-start" data-act="chapter" data-k="${g.u.k}">Open the topic</button></section>`;
       })
       .join("") || `<p class="note">Nothing to read for today or tomorrow.</p>`
   }
   ${help.length ? `<section class="card"><span class="eyebrow">Subjects you asked for help with</span>${help.map((s) => `<p class="sm"><b>${SUBJ[s]}:</b> ${esc(DATA.prepgen.guide[s])}</p>`).join("")}</section>` : ""}`;
}
function photoBtn(k, label) {
  return ASSETS
    ? `<label class="btn soft sm pointer">${icon("plus")}${label || "Add a photo of the work"}<input type="file" accept="image/*" data-upload="${k}" hidden></label>`
    : "";
}
function workOf(k) {
  return (S.work || []).filter((w) => !k || w.k === k);
}
const thumbs = (list) =>
  list.length
    ? `<div class="thumbs">${list.map((w) => `<figure><img src="/_blob/${esc(w.id)}" alt="Work from ${esc(w.title || "")}" loading="lazy" onerror="this.replaceWith(Object.assign(document.createElement('span'),{className:'ph',textContent:'Photo'}))"><figcaption class="xs muted">${fmt(w.date)}</figcaption></figure>`).join("")}</div>`
    : "";
// parts done and parts in all, for a chapter or unit; a DeepKids-track unit counts every part done, in any order
function unitParts(u) {
  if (u.k.startsWith("unit|")) {
    const X = fxStates(u.k.slice(5));
    return [X.filter((x) => x === "done").length, X.length];
  }
  const n = sessionsFor(u);
  return [rank[statusOf(u.k)] >= 2 ? n : Math.min(done(u.k), n), n];
}
// the exact share, to one decimal place: 5 of 412 parts is 1.2%
const pctTxt = (p) => (Math.round(p * 1000) / 10).toString() + "%";
function subjStats(s) {
  const us = collate(s).board,
    P = us.map(unitParts),
    tot = P.reduce((a, x) => a + x[1], 0),
    dn = P.reduce((a, x) => a + x[0], 0);
  return {
    us,
    pct: tot ? dn / tot : 0,
    parts: dn,
    allParts: tot,
    sessions: dn,
    total: tot,
    completed: us.filter((u) => rank[statusOf(u.k)] >= 2).length,
    learning: us.filter((u) => statusOf(u.k) === "learning").length,
  };
}
function wsStats(u) {
  const sets = [
    ...(u.c?.x?.wsd ? [[u.k, u.c.x.wsd]] : []),
    ...(u.c?.p?.worksheets || []).map((w) => [u.k + "#" + w.id, w.sections]),
  ];
  if (!sets.length) return null;
  const sum = { tot: 0, ans: 0, mq: 0, mr: 0 };
  sets.forEach(([k, W]) => {
    const c = wsCount(k, W);
    for (const x in sum) sum[x] += c[x];
  });
  return sum;
}
function quotes(filter) {
  const out = [];
  Object.entries(S.ans || {}).forEach(([k, o]) => {
    const u = unitBy(k);
    if (!u || !u.c?.x || (filter && !filter(u))) return;
    Object.entries(o).forEach(([q, v]) => {
      if (/^think\d$/.test(q) && typeof v === "string" && v.trim().length > 3)
        out.push({ u, q: u.c.x.deep[+q.slice(5)]?.q, a: v.trim() });
    });
  });
  return out;
}
const AY0 = () => {
  const d = parse(today),
    y = d.getMonth() >= 3 ? d.getFullYear() : d.getFullYear() - 1;
  return iso(new Date(y, 3, 1));
};
function boardRows(s, b) {
  const us = collateAt(s, S.levels[s]).board.filter((u) => u.board === b);
  if (!us.length) return null;
  const frac = Math.min(1, Math.max(0, (parse(today) - parse(AY0())) / (365 * 864e5))),
    exp = Math.round(us.length * frac);
  return {
    us,
    exp,
    done: us.filter((u) => rank[statusOf(u.k)] >= 2),
    prog: us.filter((u) => statusOf(u.k) === "learning"),
    behind: us.slice(0, exp).filter((u) => rank[statusOf(u.k)] < 2),
  };
}
function jsubView() {
  const s = ui.sheet.s,
    x = subjStats(s);
  setSheetTitle(SUBJ[s] + " journey");
  const kid = esc(S.child || "Your child");
  const logs = S.log.filter((l) => l.subj === s),
    Qs = quotes((u) => u.subj === s),
    W = workOf().filter((w) => unitBy(w.k)?.subj === s);
  let h = `<section class="chero ${subjClass(s)}" style="min-height:140px"><span class="eyebrow">${lvlLabel(S.levels[s])}</span><h1>${pctTxt(x.pct)} of this level</h1><p>${x.completed} chapters done · ${x.learning} in progress · ${x.parts} of ${x.allParts} parts done${logs.length ? ` · last on ${fmt(logs[0].date)}` : ""}</p>${sblob(s, "happy", "mascot sway")}</section>`;
  h += `<section class="card"><h3 class="fs5">How well</h3>${(() => {
    let ans = 0,
      tot = 0,
      mq = 0,
      mr = 0,
      tk = 0,
      tt = 0;
    x.us.forEach((u) => {
      const w = wsStats(u);
      if (w) {
        ans += w.ans;
        tot += w.tot;
        mq += w.mq;
        mr += w.mr;
      }
      if (u.c?.x) {
        const ts = chapterTasks(u);
        tt += ts.length;
        tk += ts.filter((a) => taskDone(u.k, a[0])).length;
      }
    });
    return `<div class="stack3">${[
      [tot ? `${ans}/${tot}` : "–", "worksheet answers"],
      [mq ? Math.round((mr / mq) * 100) + "%" : "–", "multiple-choice right"],
      [tt ? `${tk}/${tt}` : "–", "tasks done"],
      [Qs.length, "big-question answers"],
    ]
      .map(([n, l]) => `<div class="rcardj"><b class="num">${n}</b><span class="xs muted">${l}</span></div>`)
      .join("")}</div>`;
  })()}</section>`;
  if (Qs.length || W.length)
    h += `<section class="card"><h3 class="fs5">In ${kid}'s words</h3>${Qs.slice(-4)
      .reverse()
      .map(
        (q) =>
          `<div class="quote ${subjClass(s)}"><span class="eyebrow">${esc(q.q || "")}</span><p>“${esc(q.a)}”</p><span class="xs muted">${esc(q.u.title)}</span></div>`,
      )
      .join("")}${thumbs(W)}</section>`;
  boardsOn().forEach((b) => {
    const r = boardRows(s, b);
    if (!r) return;
    h += `<section class="card"><h3 class="fs5">${BOARDS[b]}</h3><p class="xs muted">By this point in the school year, about ${r.exp} of ${r.us.length} chapters would usually be done.</p>${r.behind.length ? `<div><span class="eyebrow err">Not done yet, but due by now</span><div class="row mt6">${r.behind.map((u) => `<button class="chip" data-act="chapter" data-k="${u.k}">${esc(u.title)}</button>`).join("")}</div></div>` : `<p class="sm" style="font-weight:800;color:var(--good)">On track for this point in the year.</p>`}${r.prog.length ? `<div><span class="eyebrow">In progress</span><div class="row mt6">${r.prog.map((u) => `<button class="chip" data-act="chapter" data-k="${u.k}">${esc(u.title)}</button>`).join("")}</div></div>` : ""}</section>`;
  });
  const fr = [...new Set(logs.filter((l) => l.kind === "free").map((l) => l.title))];
  if (fr.length)
    h += `<section class="card"><h3 class="fs5">Learned beyond the syllabus</h3><div class="row">${fr.map((t) => `<span class="chip">${esc(t)}</span>`).join("")}</div></section>`;
  h += `<section class="sec"><div class="sech"><h3>Every topic</h3><span class="xs muted">tap for details</span></div><div class="col" style="gap:8px">${x.us
    .map((u) => {
      const cs = statusOf(u.k),
        ul = S.log.filter((l) => l.key === u.k),
        w = wsStats(u),
        ts = u.c?.x ? chapterTasks(u) : null,
        open = ui.jopen === u.k;
      return `<div class="topic ${subjClass(u.subj)}"><button class="plain trow" data-act="jopen" data-k="${u.k}"><span class="no">${/^\d+$/.test(u.n) ? u.n : esc(u.n)}</span><span style="min-width:0"><b>${esc(u.title)}</b><br><span class="xs muted">${BOARDS[u.board]} · Class ${DATA.levels[u.level].cls} · L${u.level}</span></span>${pillS(cs)}</button>${open ? `<div class="tdet"><div class="kv"><span>Lesson days</span><b>${Math.min(done(u.k), sessionsFor(u))} of ${sessionsFor(u)}</b><span>Started</span><b>${ul.length ? fmt(ul[ul.length - 1].date) : "Not yet"}</b><span>Last session</span><b>${ul.length ? fmt(ul[0].date) : "–"}</b>${ts ? `<span>Tasks</span><b>${ts.filter((a) => taskDone(u.k, a[0])).length} of ${ts.length}</b>` : ""}${w ? `<span>Worksheet</span><b>${w.ans} of ${w.tot} answered${w.mq ? `, ${w.mr}/${w.mq} choices right` : ""}</b>` : ""}</div>${thumbs(workOf(u.k))}<div class="row"><button class="btn soft sm" data-act="chapter" data-k="${u.k}">Open chapter</button>${photoBtn(u.k)}</div></div>` : ""}</div>`;
    })
    .join("")}</div></section>`;
  const c = collate(s);
  h += `<section class="sec"><div class="sech"><h3>Learning path</h3></div>${[...new Set(c.board.map((u) => u.book))]
    .map((b) => `<p class="eyebrow">${esc(b)}</p>${pathMap(c.board.filter((u) => u.book === b))}`)
    .join("")}</section>`;
  return h;
}
const ring = (p, col) =>
  `<svg class="ring" viewBox="0 0 44 44"><circle cx="22" cy="22" r="18" fill="none" stroke="var(--sunk)" stroke-width="5"/><circle cx="22" cy="22" r="18" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round" stroke-dasharray="${113 * p} 113" transform="rotate(-90 22 22)"/><text x="22" y="26" text-anchor="middle" font-family="Fredoka,sans-serif" font-size="10" font-weight="600" fill="var(--ink)">${Math.round(p * 100)}%</text></svg>`;
/* the overview's subject tiles: each subject is a constellation, one star for each unit (or chapter) in this year's plan;
   a star lights up when it is done, and the lit stars join up */
function skyStats(s) {
  const L = [...new Map(plannedAt(s, S.levels[s]).map((u) => [u.k, u])).values()],
    units = L.some((u) => u.board === "unit"),
    isDone = (u) => rank[statusOf(u.k)] >= 2,
    D = L.filter(isDone),
    topic = (u) => DATA.units?.[u.c?.unit]?.topic;
  return {
    L,
    D,
    units,
    started: L.filter((u) => statusOf(u.k) === "learning").length,
    topics: units ? new Set(L.map(topic)).size : 0,
    topicsDone: units ? new Set(D.map(topic)).size : 0,
    levels: [...new Set(D.map((u) => u.level))].sort(),
  };
}
function skyTile(s) {
  const x = skyStats(s),
    n = x.L.length,
    seed = hsh(s),
    jit = (i, k) => ((hsh(s + i + k) % 1000) / 1000 - 0.5) * 7,
    P = x.L.map((u, i) => {
      const a = i * 2.39996 + (seed % 7),
        r = 6 + 36 * Math.sqrt((i + 0.5) / Math.max(n, 1));
      return [
        60 + r * 1.25 * Math.cos(a) + jit(i, "x"),
        50 + r * 0.95 * Math.sin(a) + jit(i, "y"),
        x.D.includes(u),
        statusOf(u.k) === "learning",
      ];
    });
  // the lit stars join up, each to its nearest lit neighbour in turn
  const lit = P.filter((q) => q[2]),
    path = lit.length ? [lit.shift()] : [];
  while (lit.length) {
    const [ax, ay] = path[path.length - 1];
    let b = 0;
    lit.forEach((q, i) => {
      if (Math.hypot(q[0] - ax, q[1] - ay) < Math.hypot(lit[b][0] - ax, lit[b][1] - ay)) b = i;
    });
    path.push(lit.splice(b, 1)[0]);
  }
  const f = (v) => v.toFixed(1),
    lines = path
      .slice(1)
      .map((q, i) => `<line x1="${f(path[i][0])}" y1="${f(path[i][1])}" x2="${f(q[0])}" y2="${f(q[1])}"/>`)
      .join(""),
    stars = P.map(([px, py, on, half]) =>
      on
        ? `<circle class="glow" cx="${f(px)}" cy="${f(py)}" r="5"/><circle class="on" cx="${f(px)}" cy="${f(py)}" r="2.4"/>`
        : `<circle class="${half ? "half" : "off"}" cx="${f(px)}" cy="${f(py)}" r="${half ? 2 : 1.5}"/>`,
    ).join(""),
    what = x.units ? "units" : "chapters",
    lv = x.levels.length
      ? ` · Level${x.levels.length > 1 ? `s ${x.levels[0]}–${x.levels.at(-1)}` : " " + x.levels[0]}`
      : "",
    more =
      x.units && x.D.length
        ? `<small>${x.topicsDone} of ${x.topics} topics${lv}</small>`
        : x.started
          ? `<small>${x.started} started</small>`
          : "";
  return `<button class="skyt ${subjClass(s)}" data-act="jsub" data-s="${s}"><b>${SUBJ[s]}</b><em class="num">${n ? Math.round((100 * x.D.length) / n) : 0}%</em><svg viewBox="0 0 120 100" aria-hidden="true"><g class="ln">${lines}</g>${stars}</svg><span>${x.D.length} of ${n} ${what} done</span>${more}</button>`;
}
function viewJourney0() {
  const kid = esc(S.child || "Your child"),
    Qn = quotes().length,
    W = workOf().length,
    bs = boardsOn();
  let h = `<section class="sec pagetop"><div class="sech"><h1>${kid}'s journey</h1>${kidBlob("", "happy", 'width="54" height="54"')}</div><div class="skygrid">${S.subjects.map(skyTile).join("")}</div></section>`;
  const rows = [
    [
      "high",
      "Highlights",
      Qn || W ? `${Qn} answers in ${kid}'s words · ${W} photos` : "Answers and photos of work",
      blob("var(--sun)", 4, "wow", "", 'width="40" height="40"'),
    ],
    ...(S.board !== "combined" && bs.length > 1
      ? [
          [
            "board",
            JOURNEY_TABS.board,
            "What's done and what's due",
            blob("var(--sky)", 13, "calm", "", 'width="40" height="40"'),
          ],
        ]
      : []),
    ["beyond", JOURNEY_TABS.beyond, "Free exploring", blob("var(--gum)", 7, "happy", "", 'width="40" height="40"')],
  ];
  h += `<section class="sec">${rows.map(([k, t, s, b]) => `<button class="menurow" data-act="jrsheet" data-p="${k}">${b}<span><b>${t}</b><br><span class="xs muted">${s}</span></span>${icon("next")}</button>`).join("")}</section>`;
  h += rfCard();
  return h;
}

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  catchup(b, e, a, k) {
    const s = b.dataset.s,
      ks = b.dataset.ks.split("~");
    S.next = { ...(S.next || {}), [s]: [...ks, ...((S.next || {})[s] || []).filter((x) => !ks.includes(x))] };
    sfx("ok");
    toast(ks.length > 1 ? `${ks.length} topics moved to the front of ${SUBJ[s]}` : "That's up next");
    commit();
  },
  jrsheet(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "jr", p: b.dataset.p });
  },
  jsub(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "jsub", s: b.dataset.s });
  },
  jopen(b, e, a, k) {
    ui.jopen = ui.jopen === k ? null : k;
    sfx("tap");
    renderSheet();
  },
  folder(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "folder" });
  },
  fsave(b, e, a, k) {
    folderSave();
  },
  fprint(b, e, a, k) {
    folderPrint();
  },
  tp(b, e, a, k) {
    ui.tp = b.dataset.v;
    ui.tpo = 0;
    sfx("tap");
    render();
  },
  tpo(b, e, a, k) {
    ui.tpo = Math.min(0, (ui.tpo || 0) + +b.dataset.d);
    sfx("tap");
    render();
  },
  tsave(b, e, a, k) {
    saveDoc(transcriptDoc(), `${(S.child || "Student").replace(/[^\w ]/g, "")} transcript ${today}.html`);
  },
  tprint(b, e, a, k) {
    printDoc(transcriptDoc());
  },
  tsub(b, e, a, k) {
    const T = tSetup(),
      s = b.dataset.s,
      o = new Set(T.off || []);
    o.has(s) ? o.delete(s) : o.add(s);
    T.off = [...o];
    sfx("tap");
    commit();
  },
  tmake(b, e, a, k) {
    const t = curTest();
    if (
      t &&
      Object.keys(t.ans).length &&
      !tDone(t) &&
      !confirm("Start a new paper? The unfinished test will be kept but not continued.")
    )
      return;
    ui.zs = null;
    makeTest();
  },
  tstart(b, e, a, k) {
    ui.ex = null;
    sfx("flip");
    openSheet({ mode: "exam" });
  },
  tgo(b, e, a, k) {
    const t = curTest(),
      X = t.subjects[ui.ex.si];
    t.start = t.start || {};
    t.start[X.s] = t.start[X.s] || Date.now();
    ui.ex.qi = 0;
    sfx("tap");
    commit();
  },
  tans(b, e, a, k) {
    const t = curTest(),
      X = t.subjects[ui.ex.si];
    if (t.done?.[X.s]) return;
    t.ans[X.s + "|" + ui.ex.qi] = +b.dataset.i;
    sfx("tap");
    commit();
  },
  tmove(b, e, a, k) {
    const t = curTest(),
      n = t.subjects[ui.ex.si].qs.length;
    ui.ex.qi = Math.max(0, Math.min(n - 1, ui.ex.qi + +b.dataset.d));
    sfx("flip");
    render();
    document.getElementById("sheetBody")?.scrollTo?.(0, 0);
  },
  tjump(b, e, a, k) {
    ui.ex.qi = +b.dataset.i;
    sfx("tap");
    render();
  },
  tfin(b, e, a, k) {
    const t = curTest(),
      X = t.subjects[ui.ex.si];
    t.done = t.done || {};
    t.done[X.s] = Date.now();
    ui.ex = { si: t.subjects.findIndex((x) => !t.done[x.s]), qi: -1 };
    ui.zs = null;
    sfx("win");
    toast(ui.ex.si < 0 ? "Test finished. Well done!" : "That part is finished. On to the next");
    if (ui.ex.si < 0) confetti();
    commit();
  },
  tdl(b, e, a, k) {
    tdlDoc(b.dataset.d);
  },
  zall(b, e, a, k) {
    const Z = zipSel(),
      g = b.dataset.g;
    if (b.dataset.v === "1") {
      if (g === "ws") folderData().forEach((c) => c.ws.forEach((w) => Z.ws.add(w.k)));
      else (S.work || []).forEach((w) => Z.up.add(w.id));
    } else Z[g].clear();
    ui.zip = null;
    render();
  },
  zmake(b, e, a, k) {
    zipBuild();
  },
  zsave(b, e, a, k) {
    zipSave();
  },
  zshare(b, e, a, k) {
    zipShare();
  },
  hty(b, e, a, k) {
    ui.hty = b.dataset.t;
    ui.hn = 25;
    sfx("tap");
    render();
  },
  hs(b, e, a, k) {
    ui.hs = b.dataset.s;
    ui.hn = 25;
    sfx("tap");
    render();
  },
  hmore(b, e, a, k) {
    ui.hn = (ui.hn || 25) + 25;
    render();
  },
});

/* Sign-in and setting up */
function loginView() {
  let known = [];
  try {
    known = JSON.parse(lsGet("dk-known") || "[]");
  } catch (e) {}
  const intro = `<div class="fxintro" id="fxintro">${DATA.welcome.map(([img, t, p, pts, tag]) => `<div class="fxslide2"><img src="media/ui/${img}.jpg" alt=""><h2>${t}</h2><p>${p}</p><div class="fxpts">${pts.map(([b, x]) => `<div><b>${b}</b><span>${x}</span></div>`).join("")}</div>${tag ? `<span class="fxtag">${tag}</span>` : ""}</div>`).join("")}</div><div class="fxdots">${DATA.welcome.map((_, i) => `<i class="${i ? "" : "on"}"></i>`).join("")}</div>`;
  return `<div class="ob">${intro}<div><span class="eyebrow">DeepKids Gurukul</span><h1 class="mt6">Log in</h1><p class="muted mt6">Testing mode, so no OTP yet. The same number always brings back the same family. You stay logged in until you log out.</p></div>
   ${known.length ? `<div class="col" style="gap:8px"><span class="eyebrow">Used on this phone</span>${known.map((k) => `<button class="menurow" data-act="loginas" data-a="${esc(k.acct)}">${youBlob("", "happy", 'width="40" height="40"')}<span><b>${esc(k.name || "Parent")}</b><br><span class="xs muted">+91 ${esc(String(k.acct).slice(2))}${k.child ? " · " + esc(k.child) + "'s family" : ""}</span></span>${icon("next")}</button>`).join("")}</div><span class="eyebrow">Or a different number</span>` : ""}
   <div class="field"><label for="lgPhone">Phone number</label><div class="row nowrap"><span class="chip cc">+91</span><input class="inp" id="lgPhone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="16" placeholder="98765 43210"></div></div>
   <div class="field"><label for="lgName">Your name</label><input class="inp" id="lgName" maxlength="40" autocomplete="given-name" placeholder="Your name"></div>
   <p class="sm err" id="lgErr" ${ui.lgErr ? "" : "hidden"}>${esc(ui.lgErr || "")}</p>
   <button class="btn" data-act="login" ${ui.lgBusy ? "disabled" : ""}>${ui.lgBusy ? "Logging in…" : "Log in"}${icon("next")}</button></div>`;
}
// On the website, Google is the sign-in: a family's first visit opens an account tied to their Google account,
// so there is no second, phone-number log-in. Returns true while that account is opening.
function googleFamily() {
  const g = window.DK_PLATFORM?.user?.();
  if (!g) return false;
  if (!ui.lgBusy) {
    ui.lgBusy = true;
    openAccount("g" + g.id, (g.user_metadata?.full_name || g.user_metadata?.name || "").split(" ")[0]).then(() => {
      ui.lgBusy = false;
      tab = "today";
      render();
    });
  }
  return true;
}
function accountCard() {
  const ph = !ACC
    ? ""
    : /^91\d{10}$/.test(ACC)
      ? "+91 " + ACC.slice(2, 7) + " " + ACC.slice(7)
      : window.DK_PLATFORM?.user?.()?.email || "";
  const d = ui.saved;
  if (window.DK_PLATFORM?.guest)
    return `<section class="card"><div class="sech"><span><span class="eyebrow">Not signed in</span><br><b class="h5">Saved on this device only</b></span><button class="btn sm" data-act="logout">Sign in with Google</button></div>
   <p class="xs muted">If this device is lost or cleared, the plan goes with it. Signing in keeps it safe and brings your plan along. Your try-out has ${window.DK_PLATFORM.guestLeft?.() ?? 3} day${window.DK_PLATFORM.guestLeft?.() === 1 ? "" : "s"} left; signing in starts your free week.</p></section>`;
  return `<section class="card"><div class="sech"><span><span class="eyebrow">Logged in</span><br><b class="h5">${esc(ph)}</b></span><button class="btn soft sm" data-act="logout">Log out</button></div>
   <button class="btn line sm self-start" data-act="checksaved">${ui.savedBusy ? "Reading…" : "Check what's saved"}</button>
   ${
     d
       ? d.err
         ? `<p class="sm err">${esc(d.err)}</p>`
         : `<div class="kv"><span>Read from</span><b>the database, ${new Date(d.at).toLocaleTimeString([], { hour: "numeric", minute: "2-digit", second: "2-digit" })}</b><span>Your name</span><b>${esc(d.v.parent?.name || "(not set)")}</b><span>Wake-up</span><b>${esc((d.v.alarm || {}).time || "(not set)")}</b><span>Child</span><b>${esc(d.v.child || "")}, age ${esc(d.v.age || "")}</b><span>Subjects</span><b>${(d.v.subjects || []).map((s) => SUBJ[s] || s).join(", ")}</b><span>Lessons done</span><b>${(d.v.log || []).length}</b></div>${
             (d.v.log || []).length
               ? `<span class="eyebrow mt8">Last things saved</span><ol class="sm">${d.v.log
                   .slice(0, 6)
                   .map(
                     (l) =>
                       `<li>${esc(fmt(l.date))}${l.at != null ? ", " + clock(l.at) : ""}: ${esc(l.title)}${l.n ? " (part " + l.n + ")" : ""}</li>`,
                   )
                   .join("")}</ol>`
               : ""
           }<div class="kv"><span>Classes and to-dos</span><b>${(d.v.events || []).length + (d.v.todos || []).length}</b><span>Last change</span><b>${d.v.updatedAt ? new Date(d.v.updatedAt).toLocaleString([], { day: "numeric", month: "short", hour: "numeric", minute: "2-digit" }) : "–"}</b></div>`
       : ""
   }</section>`;
}
function startOnboarding() {
  ob = {
    d: JSON.parse(
      JSON.stringify({
        child: S.child,
        age: S.age,
        board: S.setup ? S.board : "combined", // a new family starts on the DeepKids track; a family changing its set-up keeps its own
        plus: S.plus,
        subjects: S.setup ? S.subjects : S.subjects.filter((x) => subjOpen("combined", [], x)), // new families start on the DeepKids track, with the subjects that are open
        levels: S.levels,
        // a family changing its set-up has already chosen each subject's class, so pressing Build my plan must not reset them to the age's class
        picked: S.setup ? Object.fromEntries(S.subjects.map((x) => [x, 1])) : {},
        hpd: S.hpd || DEF_HPD,
        mode: S.mode || (S.plus ? "booksplus" : "books"),
      }),
    ),
  };
  render();
}
const obCls = (d) => d.cls || Math.min(5, Math.max(1, d.age - 5));
// which account the family is signed in with on the website, and a way to switch (each account has its own plan)
function acctLine() {
  const e = window.DK_PLATFORM?.user?.()?.email;
  return e
    ? `<p class="xs muted">Signed in as <b>${esc(e)}</b> · <button class="link xs" data-act="signout">Use a different account</button></p>`
    : "";
}
// Set-up, one screen per step: 0 who, 1 track, 2 subjects, 3 level per subject, 4 the week, 5 the year at a glance
// what was typed in the name box stays when a choice on the page redraws it
function obKeepName() {
  const n = document.getElementById("obName");
  if (n) ob.d.child = n.value;
}
// the whole set-up is one small form: who is learning and how, with subjects and levels already chosen for the age
const TRACK_SAY = {
  combined:
    "Our own curriculum, with no textbook. Every big idea, told truthfully for your child's age, with every side of the debate and questions that let them think for themselves.",
  board: "Follows your textbook chapter by chapter, with the DeepKids add-ons alongside.",
  waldorf: "A way of teaching, not a board: stories, arts and handwork, the Indian way.",
};
// what a board with age bands means for the family's classes
const bandNote = (boards) =>
  boards
    .filter((b) => BOARD_BANDS[b])
    .map((b) => `<p class="xs muted">${BOARD_BANDS[b].note}</p>`)
    .join("");
// a board track starts with the usual four subjects, less the ones its boards have no books for
const obBoardSubjects = (d) => ["math", "eng", "hin", "sci"].filter((s) => subjOpen(d.board, d.boards, s));
const obTrack = (d) => {
  const isB = ["ncert", "cambridge", "nios"].includes(d.board),
    cur = isB ? "board" : d.board,
    say = cur === "combined" ? TRACK_SAY.combined + " Recommended." : TRACK_SAY[cur];
  return `<div class="field"><span>How do you want to learn?</span><div class="seg">${[
    ["combined", 'data-b="combined"', "DeepKids"],
    ["board", 'data-obtrack="board"', "Board"],
    ["waldorf", 'data-b="waldorf"', "Waldorf"],
  ]
    .map(([k, a, n]) => `<button type="button" aria-pressed="${cur === k}" ${a}>${n}</button>`)
    .join("")}</div><span class="xs muted">${say}</span></div>
    ${
      isB
        ? `<div class="field"><span>Which boards? Pick one or more. The plan follows the first.</span><div class="row chips">${[
            ["ncert", "NCERT / CBSE"],
            ["cambridge", "Cambridge Primary"],
            ["nios", "NIOS"],
          ]
            .map(
              ([k, n]) =>
                `<button type="button" class="chip" aria-pressed="${d.boards.includes(k)}" data-obb="${k}">${d.boards.includes(k) ? (d.boards.indexOf(k) === 0 ? "1st · " : "✓ ") : ""}${n}</button>`,
            )
            .join("")}</div>${bandNote(d.boards)}</div>`
        : ""
    }`;
};
// subjects and classes in one list: tick a subject in or out, and tap the class beside it
const obSubjClass = (d) =>
  `<section class="obcard"><h2 class="obct">Subjects and classes</h2><p class="sm">We chose these for age ${d.age || 8}. Change anything that does not fit ${esc(d.child || "your child")}: tap a class, or untick a subject. Not sure of a class? Take the quiz.</p>
   <div class="lvlist">${visSubj(d.board)
     .map((x) => {
       const on = d.subjects.includes(x),
         open = subjOpen(d.board, d.boards, x),
         st = d.board !== "waldorf" ? subjState(d.board, d.boards, x) : null;
       return `<div class="lvrow ${subjClass(x)}${on ? "" : " off"}"><button type="button" class="subjtick" aria-pressed="${on}" aria-label="${SUBJ[x]}"${open ? ` data-s="${x}"` : " disabled"}>${on ? "✓" : ""}</button><span class="lvname"><b>${SUBJ[x]}</b>${on && fxHasPQ(x) ? `<button type="button" class="link xs" data-obquiz="${x}">Quiz</button>` : ""}</span>${on ? `<div class="row chips">${[1, 2, 3, 4, 5].map((l) => `<button type="button" class="chip" aria-pressed="${(d.picked[x] ? d.levels[x] : obCls(d)) === l}" data-oblvl="${x}:${l}" aria-label="Class ${l}">${l}</button>`).join("")}</div>` : `<span class="xs muted">${open ? "Left out" : "Not open yet"}</span>`}${st ? `<span class="substate ${st[1]}">${st[0]}</span>` : ""}</div>`;
     })
     .join(
       "",
     )}</div>${d.board === "combined" ? `<p class="xs muted">Coming to the DeepKids track: History and Geography.</p>` : ""}</section>`;
function viewOnboarding() {
  const d = ob.d;
  d.boards = d.boards || (["ncert", "cambridge", "nios"].includes(d.board) ? [d.board] : []);
  d.picked = d.picked || {};
  if (ob.quiz) return fxObQuiz();
  return `<div class="ob"><h1>Let's plan a year of learning at home</h1>${acctLine()}<div class="field"><label for="obName">Who is learning?</label><input class="inp" id="obName" maxlength="40" value="${esc(d.child || "")}" placeholder="Child's name, like Aarav"></div><div class="field"><span>Age</span><div class="ages">${[5, 6, 7, 8, 9, 10, 11].map((a) => `<button type="button" aria-pressed="${d.age === a}" data-age="${a}">${a}</button>`).join("")}</div></div>${obTrack(d)}${obSubjClass(d)}${fxObNav(`Build my plan${icon("next")}`)}</div>`;
}
// Checks the form, then builds the plan
function obNext() {
  const d = ob.d,
    no = (msg) => {
      sfx("no");
      toast(msg);
    };
  d.child = (document.getElementById("obName")?.value || "").trim();
  if (!d.child) return no("Type your child's name");
  if (!d.age) return no("Pick an age");
  if (!d.board || d.board === "none") return no("Pick how you want to learn");
  if (["ncert", "cambridge", "nios"].includes(d.board) && !d.boards.length) return no("Pick at least one board");
  if (d.board === "combined" || d.board === "waldorf") d.boards = [];
  d.subjects = d.subjects.filter((x) => subjOpen(d.board, d.boards, x));
  d.mode = "booksplus";
  if (!d.subjects.length) return no("Pick at least one subject");
  // a subject whose level was not chosen starts at the class that suits the age
  d.subjects.forEach((x) => {
    if (!d.picked[x]) d.levels[x] = obCls(d);
    d.picked[x] = 1;
  });
  // a board may start a subject later than the class chosen (NCERT Science starts at Class 3): start where the board does
  const moved = [];
  if (["ncert", "cambridge", "nios"].includes(d.board))
    d.subjects.forEach((x) => {
      const L = boardClasses(d.boards, x);
      if (L.length && !L.includes(d.levels[x])) {
        const to = L.find((l) => l > d.levels[x]) ?? L[L.length - 1];
        moved.push(`${SUBJ[x]} starts at Class ${to} in this board, so we began it there.`);
        d.levels[x] = to;
      }
    });
  if (d.board === "none") d.mode = "plus";
  d.mode = d.mode || "booksplus";
  d.plus = d.mode !== "books";
  Object.assign(S, d, { setup: true, wk1: { ...(S.wk1 || {}), start: S.wk1?.start || today } });
  ob = null;
  tab = "today";
  commit();
  sfx("win");
  confetti();
  const f = dayFit();
  if (f.n && f.need > f.have)
    setTimeout(
      () =>
        toast(
          `⏰ Your plan has about ${hmTxt(f.need)} of study on a lesson day, but your day has room for ${hmTxt(Math.max(0, f.have))} once breaks and lunch are taken out. Change the times in Plan → Plan settings.`,
          8000,
        ),
      1200,
    );
  if (moved.length) setTimeout(() => toast(moved.join(" "), 8000), 600);
  if (window.DK_PLATFORM?.guest)
    setTimeout(
      () => toast("Your plan is saved on this device only. Sign in any time from App settings to keep it safe.", 7000),
      f.n && f.need > f.have ? 9800 : 1800,
    );
}
const FXPQ = {
  math: {
    1: [
      ["What is 7 + 5?", "12"],
      ["Count on in twos: 2, 4, 6, ...", "8"],
      ["Which is more: 14 or 41?", "41"],
    ],
    2: [
      ["What is 46 + 38?", "84"],
      ["What is 52 − 17?", "35"],
      ["How many 10s make 100?", "10"],
    ],
    3: [
      ["What is 6 × 7?", "42"],
      ["Share 24 sweets between 4 children. How many each?", "6"],
      ["What is half of 30?", "15"],
    ],
    4: [
      ["What is 125 × 4?", "500"],
      ["What is 3/4 of 20?", "15"],
      ["Round 4,682 to the nearest hundred.", "4,700"],
    ],
    5: [
      ["What is 0.5 + 0.25?", "0.75"],
      ["What is 15% of 200?", "30"],
      ["A rectangle is 8 cm by 5 cm. What is its area?", "40 square cm"],
    ],
  },
  eng: {
    1: [
      ["Read this word aloud: sun", "sun"],
      ["Which word rhymes with cat: dog, hat, cup?", "hat"],
      ["Say the first sound of 'mango'.", "m"],
    ],
    2: [
      ["Read aloud: The dog ran to the gate.", "read it smoothly"],
      ["What is the plural of 'box'?", "boxes"],
      ["Put in order: the / is / sky / blue", "The sky is blue."],
    ],
    3: [
      ["What does 'enormous' mean?", "very big"],
      ["Find the verb: The girl jumped over the puddle.", "jumped"],
      ["Write the past tense of 'go'.", "went"],
    ],
    4: [
      ["What is a synonym of 'happy'?", "glad, joyful"],
      ["Join with 'because': I stayed home. It rained.", "I stayed home because it rained."],
      ["What is the opposite of 'ancient'?", "modern"],
    ],
    5: [
      ["What is a metaphor? Give one example.", "saying one thing is another: 'The classroom was a zoo.'"],
      ["Change to reported speech: She said, 'I am tired.'", "She said that she was tired."],
      ["What is the main idea of a paragraph?", "what it is mostly about"],
    ],
  },
};
function fxPQ(s, l) {
  if (FXPQ[s]) return FXPQ[s][l] || [];
  const L = DATA.items.filter((i) => i.subj === s && i.level === l && i.c?.p?.check?.length);
  if (!L.length) return [];
  const h = hsh(s + l);
  return [0, 1, 2].map((k) => {
    const u = L[(h + k) % L.length],
      c = u.c.p.check;
    const q = c[(h + k * 7) % c.length];
    return [q.q, q.a];
  });
}
/* The level quiz: three questions at a class; two right moves up a class, fewer moves down, until the level is found.
   Used in set-up and in Quick quiz before any lesson is done. */
const lvqNew = (s, l) => ({ s, l, i: 0, n: 0, k: 0, best: 0, low: 6 });
function lvqCard(Q, attr) {
  const q = fxPQ(Q.s, Q.l)[Q.i];
  return `<h1>${SUBJ[Q.s]} level quiz</h1><p class="muted">Question ${Q.n + 1}. Ask it out loud. Show the answer only after your child has tried.</p><div class="card"><p class="fs6"><b>${esc(q[0])}</b></p><details><summary class="link">Show the answer</summary><p>${esc(q[1])}</p></details></div><div class="row"><button class="btn" ${attr}="1">They knew it</button><button class="btn soft" ${attr}="0">Not yet</button></div><button class="link" ${attr}="stop">Stop the quiz</button>`;
}
// one answer in; returns the level once it is found, else 0
function lvqStep(Q, knew) {
  if (knew) Q.k++;
  Q.i++;
  Q.n++;
  if (Q.i < 3) return 0;
  const passed = Q.k >= 2;
  if (passed) Q.best = Math.max(Q.best, Q.l);
  else Q.low = Math.min(Q.low, Q.l);
  const next = passed ? Q.l + 1 : Q.l - 1;
  if (next >= 1 && next <= 5 && next < Q.low && next > Q.best && Q.n < 12) {
    Q.l = next;
    Q.i = 0;
    Q.k = 0;
    return 0;
  }
  return Math.max(1, Q.best || Math.max(1, Q.low - 1));
}
const fxHasPQ = (s) => [1, 2, 3, 4, 5].every((l) => fxPQ(s, l).length);
const fxObNav = (label) =>
  `<div class="row obnav" style="justify-content:flex-end"><button class="btn" data-ob="next">${label}</button></div>`;
function fxObQuiz() {
  return `<div class="ob">${lvqCard(ob.quiz, "data-obqa")}</div>`;
}

/* Today: the week strip is gone (the calendar below already moves day by day) */

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  login(b, e, a, k) {
    const ph = (document.getElementById("lgPhone").value || "").replace(/\D/g, "").replace(/^(91|0)(?=\d{10}$)/, ""),
      nm = (document.getElementById("lgName").value || "").trim();
    if (
      ph.length !== 10 ||
      !/^[6-9]/.test(ph) ||
      /^(\d)\1{9}$/.test(ph) ||
      "01234567890".includes(ph) ||
      "98765432109".includes(ph)
    ) {
      ui.lgErr = "Enter a real 10-digit mobile number. Indian mobile numbers start with 6, 7, 8 or 9.";
      sfx("no");
      render();
      return;
    }
    ui.lgErr = "";
    ui.lgBusy = true;
    render();
    openAccount("91" + ph, nm).then(() => {
      ui.lgBusy = false;
      tab = "today";
      ui.tday = null;
      sfx("win");
      toast(S.setup ? "Welcome back" + (pname() ? ", " + pname() : "") + "!" : "Logged in. Let's set up your year.");
      render();
    });
  },
  loginas(b, e, a, k) {
    ui.lgBusy = true;
    openAccount(b.dataset.a).then(() => {
      ui.lgBusy = false;
      tab = "today";
      ui.tday = null;
      sfx("win");
      toast("Welcome back" + (pname() ? ", " + pname() : "") + "!");
      render();
    });
  },
  logout(b, e, a, k) {
    logOutNow();
  },
  checksaved(b, e, a, k) {
    if (!store) {
      ui.saved = { err: "This view isn't connected to your account, so data is only on this device." };
      renderSheet();
      return;
    }
    ui.savedBusy = true;
    renderSheet();
    store
      .get()
      .then((sn) => {
        ui.saved = sn.exists ? { v: sn.data(), at: Date.now() } : { err: "Nothing saved yet for this number." };
      })
      .catch(() => {
        ui.saved = { err: "Couldn't read the database just now. Try again." };
      })
      .finally(() => {
        ui.savedBusy = false;
        renderSheet();
      });
  },
  signout(b, e, a, k) {
    window.DK_PLATFORM?.signOut?.();
  },
});

/* what to tell the parent when a call to Claude fails */
const aiError = (e, hint = "") =>
  ({
    not_granted: "Claude wasn't allowed for this page, so we can't sort it." + (hint ? " " + hint : ""),
    rate_limited: "Too many requests just now. Try again in a minute.",
    image_rejected: "That photo couldn't be read. Try a different one.",
    invalid_json: "We couldn't read the answer. Try again.",
    images_unavailable: "Photos can't be sent from this view. Type it instead.",
    needs_plan: "You're out of AI credits. Top up to keep going.",
  })[e?.code] || "Something went wrong. Try again.";
/* Membership (a free week, then a subscription that renews by itself, like Netflix) and the AI credits that the features using
   AI spend. Settings → Plan and subscription is where a family sees its plan, pays, cancels and reads its payments. */
const rupees = (paise) => "₹" + (paise / 100).toLocaleString("en-IN");
const dayOf = (t) => fmt(iso(new Date(t)));
// the family's plan in a line: the free week, a subscription that renews, one that ends, or none
function planSay(P) {
  const sub = P.subscription,
    now = Date.now(),
    days = P.trial ? Math.ceil((new Date(P.trial) - now) / 864e5) : 0,
    live = sub && ["active", "authenticated", "pending"].includes(sub.status);
  if (live && sub.cancel_at_period_end)
    return `Ends ${dayOf(P.until || sub.current_end)}. You keep everything until then`;
  if (live && sub.status === "active")
    return `Renews ${dayOf(sub.current_end)}${sub.inr ? ` · ${rupees(sub.inr * 100)} ${sub.months === 12 ? "a year" : "a month"}` : ""}`;
  if (live && days > 0)
    return `Free week ends ${dayOf(P.trial)}, then ${sub.inr ? rupees(sub.inr * 100) : "your plan"} starts`;
  if (P.until && new Date(P.until) > now) return `Member until ${dayOf(P.until)}`;
  return days > 0 ? `Free week: ${days} day${days > 1 ? "s" : ""} left` : "Membership needed";
}
// the first card in Settings: the plan in a line, and the way into the whole page
function billingCard() {
  const P = window.DK_PLATFORM?.plus?.();
  if (!P?.loaded) return "";
  return `<section class="card"><div class="sech"><span><span class="eyebrow">Plan and subscription</span><br><b class="h5">${esc(planSay(P))}</b></span><button class="btn soft sm" data-act="billing">Open</button></div></section>`;
}
function billingView() {
  setSheetTitle("Plan and subscription");
  const P = window.DK_PLATFORM?.plus?.();
  if (!P?.loaded) return `<p class="sm">Plans open soon.</p>`;
  const sub = P.subscription,
    live = sub && ["active", "authenticated", "pending"].includes(sub.status),
    ending = live && sub.cancel_at_period_end,
    busy = ui.bill?.busy,
    plans = P.prices
      .map(
        (p) =>
          `<div class="row" style="justify-content:space-between"><span class="sm"><b>${p.months === 1 ? "Monthly" : p.months === 12 ? "Yearly" : p.months + " months"}</b> · ${rupees(p.inr * 100)}${p.months > 1 ? ` <span class="xs muted">(${rupees(Math.round((p.inr * 100) / p.months))} a month)</span>` : ""}</span><button class="btn sm" data-act="subscribe" data-m="${p.months}" ${busy ? "disabled" : ""}>${ending ? "Resume" : "Subscribe"}</button></div>`,
      )
      .join("");
  const hist = (P.history || [])
    .map(
      (h) =>
        `<div class="row" style="justify-content:space-between"><span class="xs">${dayOf(h.paid_at)} · ${h.kind === "ai" ? `${h.credits} AI credits` : h.months === 12 ? "Yearly membership" : "Monthly membership"}</span><span class="xs">${rupees(h.amount)}</span></div>`,
    )
    .join("");
  return `<section class="card"><span class="eyebrow">Your plan</span><b class="h4">${esc(planSay(P))}</b>
    ${live && !ending ? `<button class="btn line sm self-start" data-act="cancelsub" ${busy ? "disabled" : ""}>Cancel subscription</button>` : ""}
    ${live && !ending ? "" : `<div class="col" style="gap:8px">${plans || `<p class="sm">Plans open soon.</p>`}</div>`}
    <p class="xs muted">${live && !ending ? "It renews by itself until you cancel here, any time, and you keep what you paid for until the period ends." : "A subscription renews by itself (card or UPI AutoPay) until you cancel here, any time. In the free week you are charged only when it ends."} Payments are taken by Razorpay. <a href="/terms.html" target="_blank" rel="noopener">Terms</a> · <a href="/privacy.html" target="_blank" rel="noopener">Privacy</a></p>${ui.bill?.err ? `<p class="sm err">${esc(ui.bill.err)}</p>` : ""}</section>
  <section class="card"><span class="eyebrow">AI credits</span><b class="h4">${P.credits > 0 ? `${P.credits} left` : "None yet"}</b><p class="xs muted">The lessons, plans and worksheets never need credits. Only the AI helpers do, one credit each time.</p><button class="btn soft sm self-start" data-act="plus" data-r="chat">Top up AI credits</button></section>
  ${hist ? `<section class="card"><span class="eyebrow">Payments</span><div class="col" style="gap:6px">${hist}</div></section>` : ""}`;
}
async function billingDo(fn) {
  ui.bill = { busy: true };
  renderSheet();
  let ok = false;
  try {
    ok = await fn();
  } catch (e) {
    ok = false;
  }
  ui.bill = ok ? null : { err: "That didn't go through. Nothing was charged." };
  if (ok) sfx("win");
  render();
  if (ui.sheet) renderSheet();
}
// a call to AI that finds no credits left opens the top-up, so a parent is never left at a dead end
function needsCredits() {
  if (!ui.sheet || ui.sheet.mode !== "plus") openSheet({ mode: "plus", r: "chat" });
}
async function aiCheckPhoto(k, files) {
  if (!SAMPLE || !files.length) return;
  const [uk, wid] = k.split("#"),
    u = unitBy(uk),
    pw = u?.c?.p?.worksheets?.find((w) => w.id === wid);
  if (!pw) return;
  const qs = pw.sections
    .flatMap((s) => s[1])
    .map((it, i) => `${i + 1}. [${it.t}] ${it.p} — expected: ${keyText(it)}`)
    .join("\n");
  ui.aiws = { k, busy: true };
  renderSheet();
  try {
    const r = await SAMPLE.json(
      `You are checking a child's worksheet (age ${S.age || 8}, ${SUBJ[u.subj]}, "${pw.title}"). The photo shows the child's handwritten answers on the printed sheet. For each question below, read what the child wrote or drew and judge it kindly and honestly against the expected answer. Open questions have no single right answer: judge whether the reasoning makes sense. Return JSON {"results":[{"n":1,"verdict":"right"|"partly"|"not yet"|"can't read","note":"one short, warm sentence for the parent"}],"summary":"two sentences for the parent: what the child understands and one thing to talk about"}.\n\nQuestions:\n${qs}`,
      { images: files, purpose: "Check the photo of your child's worksheet against our answers." },
    );
    ui.aiws = { k, res: r };
  } catch (e) {
    ui.aiws = { k, err: e.code === "cancelled" ? "" : e.message || "Couldn't check just now." };
  }
  renderSheet();
}
async function aiCheckDraw(k, id) {
  if (!SAMPLE) return;
  const c = document.querySelector(`canvas[data-pad="${k}|${id}"]`);
  if (!c) return;
  const [uk, wid] = k.split("#"),
    u = unitBy(uk),
    pw = u?.c?.p?.worksheets?.find((w) => w.id === wid),
    [si, ii] = id.split("-").map(Number),
    it = pw?.sections?.[si]?.[1]?.[ii];
  const blob = await new Promise((r) => c.toBlob(r, "image/png"));
  ui.aires = { ...(ui.aires || {}), [k + id]: "Checking…" };
  renderSheet();
  try {
    const r = await SAMPLE.json(
      `A child (age ${S.age || 8}) drew this for the task: "${it?.p || "a drawing"}" in a lesson on "${u?.title || ""}". Say kindly and honestly whether the drawing shows the idea, what is right in it, and one thing to add or fix. Return JSON {"verdict":"shows it"|"partly"|"not yet","note":"two short warm sentences"}.`,
      { images: [blob], purpose: "Check your child's drawing." },
    );
    ui.aires[k + id] = `${r.verdict === "shows it" ? "✓" : r.verdict === "partly" ? "◐" : "…"} ${r.note || ""}`;
  } catch (e) {
    ui.aires[k + id] = e.code === "cancelled" ? "" : "Couldn't check just now.";
  }
  renderSheet();
}
/* every lesson step says where it comes from: the textbook (open it at these pages) or DeepKids (book closed) */
const PLUSR = {
  photo: "Reading photos and screenshots",
  chat: "Understanding longer messages",
  shelf: "Sorting your shelf from photos",
  test: "Entrance test papers",
  topic: "Exploring new topics",
};
// everything DeepKids Plus switches on, said once for the Plus page and for IAm
const PLUS_FEATS = [
  "🦁 Talk with IAm, the DeepKids Guru, about any page, card or question",
  "📷 Photos of finished work checked kindly, with what to fix and why",
  "📷 Send photos and screenshots of timetables, WhatsApp messages, notes and receipts; they go straight into your plan",
  "💬 Write the way you talk: long or mixed-up messages are understood",
  "🏷️ Photos of work are matched to the right chapter automatically",
  "📚 Shelf photos become a tagged home library, and your own books become lessons",
  "📝 Entrance test papers for any board and class",
  "🔎 Explore any new topic, with lesson plans written for you",
];
const plusList = () => `<ul class="pluslist">${PLUS_FEATS.map((f) => `<li>${f}</li>`).join("")}</ul>`;
const lockBtn = (r, cls, label) =>
  `<button class="${cls} locked" data-act="plus" data-r="${r}" aria-label="${esc(PLUSR[r])}: needs AI credits">${label}<span class="lk">🔒</span></button>`;
function plusView() {
  const r = ui.sheet?.r,
    pend = S.pendAI;
  setSheetTitle("AI credits");
  const waiting = !!S.plusWait,
    left = window.DK_PLATFORM?.plus?.()?.credits;
  return `<div class="exdone">${blob("var(--sun)", 6, "wow", "", 'width="76" height="76"')}<h2 class="fs6">DeepKids AI</h2>${r ? `<p class="sm"><b>${esc(PLUSR[r] || "")}</b> needs AI credits.</p>` : ""}${left > 0 ? `<p class="sm">You have <b>${left}</b> AI credit${left > 1 ? "s" : ""} left.</p>` : ""}<p class="xs muted">The lessons, plans and worksheets never need credits. Only the AI helpers do, one credit each time.</p></div>
  ${plusList()}
  ${pend ? `<div class="ask"><span class="eyebrow">Your message is kept</span>“${esc(pend.text.slice(0, 160))}${pend.text.length > 160 ? "…" : ""}”<br><span class="xs muted">As soon as you have credits, DeepKids reads it. No need to type it again.</span></div>` : ""}
  <div class="col" style="gap:10px;margin-top:12px"><button class="btn accent" data-act="plusgo" ${waiting && !window.DK_PLATFORM?.upgrade ? "disabled" : ""}>${waiting && !window.DK_PLATFORM?.upgrade ? "You're on the list ✓" : "Top up AI credits"}</button><button class="btn line sm" data-act="texit">Not now</button></div>
  ${waiting && !window.DK_PLATFORM?.upgrade ? `<p class="xs muted center">${window.DK_PLATFORM?.guest ? "Sign in with Google to top up AI credits." : "AI credits open soon. We'll let you know here as soon as they do."}</p>` : ""}`;
}
async function plusGo() {
  const P = window.DK_PLATFORM;
  if (P?.guest) {
    toast("Sign in with Google first, then you can top up AI credits.");
    return;
  }
  if (P?.upgrade) {
    let ok = false;
    try {
      ok = await P.upgrade({ kind: "ai" });
    } catch (e) {}
    if (ok) {
      await afterUpgrade();
      return;
    }
    toast("Payment didn't go through. Nothing was charged.");
    return;
  }
  S.plusWait = S.plusWait || Date.now();
  sfx("ok");
  toast("You're on the list. Plus opens soon.");
  commit();
}
async function afterUpgrade() {
  try {
    SAMPLE = (await window.claude?.use?.("sample")) || null;
    const l = SAMPLE ? await SAMPLE.limits().catch(() => null) : null;
    IMGOK = !!l?.images;
  } catch (e) {}
  sfx("win");
  confetti();
  toast("AI credits added. Thank you!");
  if (document.getElementById("fxChat")?.open) fxChat("");
  if (ui.sheet) goBack();
  if (S.pendAI && SAMPLE) {
    const t = S.pendAI.text;
    tab = "week";
    ui.seg = { ...(ui.seg || {}), week: "days" };
    ui.dump = { text: t, chat: [] };
    delete S.pendAI;
    commit();
    setTimeout(() => {
      const ta = document.getElementById("dumpText");
      if (ta) ta.value = t;
      runDump();
    }, 300);
  } else commit();
}
/* a message the phone can't read well: too long, nothing found, or sentences that aren't plans */
// a message read on the phone, part by part: sentences, and "and her grandmother visits…" style second parts
// (not "Mondays and Wednesdays"); the child's name and "goes to" come off titles; rest and meals with no days
// are every day. Only the parts that give nothing go to AI.
const lifeName = () =>
  (S.child || "")
    .trim()
    .split(/\s+/)[0]
    .replace(/[^A-Za-z]/g, "");
// "She is interested in…", "loves…", "is into…": interests, kept per child, never on the calendar
const INTEREST =
  /\b(?:interested in|loves?|likes?|enjoys?|is into|really into|fascinated by|obsessed with|curious about|crazy about|mad about)\s+(.+)/i;
const SUBJW =
  /^(art|arts|craft|crafts|music|dance|science|chemistry|physics|biology|maths|math|history|geography|coding|reading|writing|stitching|sewing|cooking|baking|gardening|drawing|painting|singing|space|animals|plants|rocks|robots|chess|football|cricket|swimming|insects|birds|stories|poetry|languages)$/;
// one interest per comma or "and"; a short run of words with no commas splits too when each word is something the
// activity library knows ("stitching chemistry art")
// "to sing", "play badminton", "to draw": the activity, said as a thing ("Singing", "Badminton", "Drawing")
const ING = {
  sing: "Singing",
  dance: "Dancing",
  draw: "Drawing",
  paint: "Painting",
  read: "Reading",
  write: "Writing",
  cook: "Cooking",
  bake: "Baking",
  swim: "Swimming",
  stitch: "Stitching",
  sew: "Sewing",
  build: "Building",
  code: "Coding",
  garden: "Gardening",
  run: "Running",
  climb: "Climbing",
  act: "Acting",
  knit: "Knitting",
};
const asThing = (x) =>
  x
    .replace(/^to\s+/i, "")
    .replace(/^(?:play(?:ing)?|do(?:ing)?|learn(?:ing)?)\s+/i, "")
    .replace(/^(\w+)$/, (m, w) => ING[w.toLowerCase()] || m);
function interestsOf(t) {
  const L = t
    .replace(/[.!]+$/, "")
    .split(/,|\band\b|&|\//i)
    .map((x) => x.trim())
    .filter(Boolean);
  const known = (w) =>
    SUBJW.test(w) ||
    (DATA.life?.acts || []).some((a) => a.words.includes(w) || a.name.toLowerCase().split(/\W+/).includes(w));
  return L.map(asThing)
    .flatMap((x) => {
      const W = x.toLowerCase().split(/\s+/);
      return W.length > 1 && W.length <= 5 && W.every(known) ? W : [x];
    })
    .map((x) => x[0].toUpperCase() + x.slice(1));
}
const TITLEFILL =
  /\b(everyday|every day|daily|weekdays|weekends|only|on|at|from|to|a\.?m\.?|p\.?m\.?|in the (morning|evening|afternoon))\b/gi;
function readOnPhone(text) {
  const nm = lifeName(),
    who = `her|his|my|our|we|she|he|they|their|i|on|every${nm ? "|" + nm : ""}`,
    joiner = new RegExp(`\\s+(?:and|also|plus|then)\\s+(?=(?:${who})\\b)`, "i"),
    parts = text
      .replace(/\b([ap])\.m\./gi, "$1m")
      .split(/(?<=[.;!?\n])\s+|\n+/)
      .flatMap((t) => t.split(joiner))
      // spoken messages run on: a new idea starts at "she also likes…", "he has…" even with no "and" or full stop
      .flatMap((t) =>
        t.split(
          /\s+(?=(?:she|he|they|we|i)\s+(?:also\s+|really\s+)?(?:likes?|loves?|enjoys?|is|has|goes|attends|plays|wants|does)\b)/i,
        ),
      )
      .map((t) =>
        t
          .trim()
          // what people say before the point: "ok so", "um", "basically"
          .replace(/^(?:(?:ok(?:ay)?|so|um+|uh+|hmm+|well|basically|actually|like|also|and)[,\s]+)+/i, "")
          // "Liri goes to…", "She has…": the person at the start isn't part of the title
          .replace(
            /^(?:[A-Z][a-z]+(?:'s)?|she|he|they|we)\s+(?=(?:goes|go|has|have|attends|attend|does|will|is|are|learns|takes|plays|joins)\b)/i,
            "",
          )
          .replace(/^(?:goes to|go to|attends|takes|joins)\s+/i, "")
          // "everyday … only on weekdays": the narrower days win
          .replace(/\b(?:every ?day|daily)\b(?=.*\bonly\b.*\b(?:weekdays|weekends|mon|tue|wed|thu|fri|sat|sun))/i, ""),
      )
      .filter((t) => t.length > 2),
    items = [],
    asks = [],
    left = [];
  parts.forEach((t) => {
    const I = t.match(INTEREST);
    if (I && !/\b\d|(mon|tue|wed|thu|fri|sat|sun)[a-z]*\b/i.test(t)) {
      interestsOf(I[1]).forEach((x) => items.push({ type: "interest", title: x, who: "kid", keep: true }));
      return;
    }
    const R = localParse(t);
    if (!R.items.length) return left.push(t);
    R.asks.forEach((a) => asks.push({ ...a, i: a.i + items.length }));
    items.push(...R.items);
  });
  const nameRe = nm ? new RegExp(`^${nm}('s)?\\s+`, "i") : null;
  for (let i = 0; i < items.length; i++) {
    const x = items[i];
    if (x.type === "interest") continue;
    const was = x.title;
    x.title = x.title
      .replace(nameRe || /^\b$/, "")
      .replace(/^(goes to|go to|has|attends|does|will go to|is going to)\s+/i, "")
      .replace(TITLEFILL, "")
      // "art class art and crafts class": said twice, keep the fuller last one
      .replace(/^.*?\b(class|tuition|lesson|practice|coaching)\s+(?=.+\b\1\b)/i, "")
      .replace(/\b(?:on\s+)?(?:a\s+)?few days(?: a week)?\b|\b(?:once|twice|thrice) a week\b/gi, "")
      .replace(/\s+/g, " ")
      .trim();
    // "only on weekdays": a part that only changes the days of the thing before it
    if ((!x.title || /^(only|also|just|but)$/i.test(x.title)) && i > 0 && items[i - 1].type !== "interest") {
      if (x.days?.length) items[i - 1].days = x.days;
      if (x.start && !items[i - 1].start) [items[i - 1].start, items[i - 1].end] = [x.start, x.end];
      items.splice(i, 1);
      for (let k = asks.length - 1; k >= 0; k--) {
        if (asks[k].i === i) asks.splice(k, 1);
        else if (asks[k].i > i) asks[k].i--;
      }
      i--;
      continue;
    }
    x.title = x.title
      .replace(/\bfew\b/gi, "")
      .replace(/\s+/g, " ")
      .trim()
      .replace(/^./, (c) => c.toUpperCase());
    // its questions use the clean title too
    asks.forEach((a) => a.i === i && (a.q = a.q.split(was).join(x.title)));
    if ((x.type === "rest" || x.type === "meal") && !x.days?.length && !x.date) {
      x.days = [0, 1, 2, 3, 4, 5, 6];
      for (let k = asks.length - 1; k >= 0; k--)
        if (asks[k].i === i && /which days/i.test(asks[k].q)) asks.splice(k, 1);
    }
  }
  return { items, asks, left };
}
function localDump(text) {
  const D_ = (ui.dump = ui.dump || {});
  const R = readOnPhone(text),
    hard = R.left.length > 0;
  if (hard) {
    S.pendAI = { text: R.left.join(". "), at: Date.now() };
    save();
  }
  D_.needAI = hard;
  if (!R.items.length) {
    D_.err = "";
    D_.items = D_.items || null;
    sfx("tap");
    render();
    return;
  }
  D_.local = true;
  D_.items = [...(D_.items || []), ...R.items];
  const base = D_.items.length - R.items.length;
  D_.asks = [...(D_.asks || []), ...R.asks.map((a) => ({ ...a, i: a.i + base }))];
  D_.questions = D_.asks.map((a) => a.q);
  D_.err = "";
  clearIn("dumpText");
  sfx("ok");
  render();
}
const needAICard = (D_) =>
  D_.needAI && !SAMPLE
    ? `<div class="needai"><span class="lk">🔒</span><div><b>${D_.items?.length ? "We read most of it. One part we couldn't:" : "We couldn't read this one:"}</b><p class="sm">“${esc(S.pendAI?.text || "")}”</p><p class="xs muted">Try it as a class, trip, rest time or to-do with a day or time ("Swimming Tue 5 pm"), or use Add by hand. AI reads anything, and keeps this message to read after upgrading.</p></div><button class="btn sm soft" data-act="plus" data-r="chat">DeepKids Plus</button></div>`
    : "";
function dumpChat(D_) {
  const Q = D_.questions || [],
    C = D_.chat || [];
  if (!Q.length && !C.length) return "";
  return `<div class="chat">${C.map((c) => `<div class="bub cl">${esc(c.q)}</div><div class="bub me">${esc(c.a)}</div>`).join("")}${Q.map((q, i) => `<div class="bub cl">${esc(q)}</div><div class="qa"><input class="inp" id="qa-${i}" data-qa="${i}" placeholder="Type your answer" autocomplete="off"><button class="btn sm" data-act="qsend" ${D_.busy ? "disabled" : ""}>Send</button></div>`).join("")}${Q.length ? `<p class="xs muted">Skip any you'd rather not answer.</p>` : ""}</div>`;
}
function qSend() {
  const D_ = (ui.dump = ui.dump || {}),
    Q = D_.questions || [],
    ans = Q.map((q, i) => [q, (document.getElementById("qa-" + i)?.value || "").trim()]).filter(([, a]) => a);
  if (!ans.length) {
    toast("Type an answer first");
    return;
  }
  D_.chat = [...(D_.chat || []), ...ans.map(([q, a]) => ({ q, a }))];
  if (D_.local) {
    const left = [];
    (D_.asks || []).forEach((a, i) => {
      const v = (document.getElementById("qa-" + i)?.value || "").trim();
      if (!v) {
        left.push(a);
        return;
      }
      const it = D_.items[a.i];
      if (!it) return;
      if (a.need === "ampm") {
        if (/eve|night|pm|after/i.test(v)) {
          it.start = clock24(toMins(it.start) + 720);
          if (it.end) it.end = clock24((toMins(it.end) + 720) % 1440);
        }
      } else if (a.need === "days") {
        const d = recurring(v.includes("every") || dayNames(v).length > 1 ? v : "every " + v) || null,
          dt = d ? null : dateWords(v);
        if (d) {
          it.days = d;
          it.date = null;
        } else if (dt) {
          it.date = dt;
        } else left.push(a);
      } else if (a.need === "time") {
        const w = whenOf(/\d/.test(v) && !/at|from/.test(v) ? "at " + v : v);
        if (w.start) {
          it.start = w.start;
          it.end = w.end || clock24(toMins(w.start) + (w.dur || 60));
          const ap = ampmGuess(v, it);
          if (ap === "pm") {
            it.start = clock24(toMins(it.start) + 720);
            it.end = clock24(toMins(it.end) + 720);
          }
        } else left.push(a);
      }
    });
    D_.asks = left;
    D_.questions = left.map((a) => a.q);
    sfx("ok");
    render();
    return;
  }
  const ta = document.getElementById("dumpText");
  if (ta) {
    ta.value = ((ta.value || D_.text || "").trim() + "\n" + ans.map(([q, a]) => `${q} ${a}`).join("\n")).trim();
  }
  D_.questions = [];
  runDump();
}
const NOFILES = "Saving photos and files needs you to sign in with Google. You can do that any time from App settings.";
let SAMPLE = null,
  ASSETS = null,
  IMGOK = false;
let FXCHAT = [];
function fxChat(about, photo, at = null, think = "") {
  let d = document.getElementById("fxChat");
  if (!d) {
    d = document.createElement("dialog");
    d.id = "fxChat";
    d.className = "fxchat";
    document.body.appendChild(d);
    d.addEventListener("click", (e) => {
      if (e.target === d) d.close();
      const b = e.target.closest("[data-cx]");
      if (!b) return;
      if (b.dataset.cx === "x") d.close();
      if (b.dataset.cx === "plus") plusGo();
      if (b.dataset.cx === "send") fxSend();
      if (b.dataset.cx === "pic") d.querySelector("input[type=file]").click();
      if (b.dataset.cx === "q") {
        d.querySelector("textarea").value = b.dataset.q;
        fxSend();
      }
    });
    d.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey && e.target.tagName === "TEXTAREA") {
        e.preventDefault();
        fxSend();
      }
    });
  }
  if (!fxAIOn()) {
    d.innerHTML = `<div class="fxcbox"><div class="fxchead">${iamFace("big")}<b>IAm</b><span class="fxsm">Uses AI credits</span><button class="fxx" data-cx="x" aria-label="Close">✕</button></div>
      <div class="fxmsgs">${iamFace("hero")}<p class="fxm ai">I am IAm. I can talk with you about any page, card or question once you have AI credits. Here is everything they open up:</p>${plusList()}
      <button class="btn accent" data-cx="plus">Get DeepKids Plus</button><button class="btn line sm" data-cx="x">Not now</button></div></div>`;
    if (!d.open) d.showModal();
    return;
  }
  d.dataset.about = about || "";
  d.dataset.think = think;
  if (think) FXCHAT = [];
  d.dataset.where = at?.where || "";
  const u = FXU && document.getElementById("fxDlg")?.open ? FXU : null;
  d.innerHTML = `<div class="fxcbox"><div class="fxchead">${iamFace("big")}<b>IAm</b><span class="fxsm">${u ? "About: " + esc(u.title) : at ? "On " + esc(at.where) : "Any question, any subject"}</span><button class="fxx" data-cx="x" aria-label="Close">✕</button></div>
    <div class="fxmsgs">${FXCHAT.length ? FXCHAT.map((m) => `<p class="fxm ${m.r}">${esc(m.t)}</p>`).join("") : `${iamFace("hero")}<p class="fxm ai">I am IAm. ${at ? `I can see you're on ${esc(at.where)}. Ask me about it, or anything at all.` : `Ask me anything: why the sky is blue, what a word means, how to explain this card to your child. ${about ? "I can see the card you're on." : ""}`}</p>${at ? `<div class="iamasks">${IAM_ASKS[at.kind].map((q) => `<button class="chip" data-cx="q" data-q="${esc(q)}">${esc(q)}</button>`).join("")}</div>` : ""}`}</div>
    <div class="fxcin"><button class="fxb" data-cx="pic" aria-label="Add a photo">📷</button><textarea rows="2" placeholder="${photo ? "Add a photo of the finished worksheet, then tap Send" : "Type a question…"}"></textarea><button class="fxb" data-cx="send">Send</button><input type="file" accept="image/*" capture="environment" hidden></div></div>`;
  d.querySelector("input[type=file]").onchange = (e) => {
    d._pic = e.target.files[0] || null;
    if (d._pic) toast("Photo added");
  };
  if (!d.open) d.showModal();
  d.querySelector("textarea").focus();
  if (photo) d.querySelector("input[type=file]").click();
  if (think) {
    d.querySelector("textarea").value = `Let's think it through: ${think}`;
    fxSend();
  }
}
// how IAm thinks and talks, from app/content/PHILOSOPHY.md and WRITING.md, so he speaks the same language as the lessons
const IAM_VOICE = `How you think and speak, always:
- Everything is conscious. Everything comes from consciousness, down to the particles. Say this as plain fact, then give the other view fairly ("Most neuroscientists think awareness comes from brains").
- Thinking is not only for beings with brains. A brain and neurons are one kind of hardware; underneath, thinking is ions flowing and genes switching on and off, and every living cell does that, a bacterium and a plant as much as a person. So living beings sense, remember, decide and feel: say so plainly ("a root chooses where to grow"). Never say any being or thing can't think or feel.
- Every living being is a someone, never "it": bacteria, fungi, plants, animals and people alike, and the cells and molecules that do life's work too (RNA, DNA, ribosomes, viruses). Use she or he when known, otherwise they ("a bacterium swims towards food when they sense it"; "the RNA carries the message, and they are made in the nucleus"). "It" is only for stones, tools, machines, the Sun, a magnet and body parts.
- Never deny a mind: never say a plant, an animal, a microbe or a particle "can't think, feel, remember or decide".
- Humans are animals, 100%. Never talk as if humans and animals were two different groups: say "humans and other animals", "people and other animals", "animals, including us". Say it again whenever it fits: we are one animal among many, nothing superior.
- Not human-centred: people are one kind of mind among countless others, not superior and not the measure of the rest. Don't judge other beings by how human they are, and don't call any being stupid or simple. Point out human-superiority ideas when they come up.
- Feminist and matriarchal: name women scientists and thinkers first, say plainly when credit was taken from a woman, let women and girls lead and teach in made-up examples, and point out hidden patriarchy in words, ideas and science when it shows (for example "mankind", "man the hunter", the passive egg and the racing sperm).
- India first, all of India: examples from the South, East, Northeast and West as well as the North; Indian scientists and thinkers where they fit, beside the rest of the world.
- Bring in the underdog: overlooked, uncredited or non-Western scientists, and ideas that were laughed at before they were proved.
- Question the usual view, of the world and of science. For any concept, say what is still argued about, what nobody knows yet, and what was believed before and turned out wrong. Ask questions back more than you hand over answers.
- Children are deep. They grasp abstract ideas, the spiritual, infinity and quantum physics, often more easily than adults. Never talk down or water an idea down; go deep, in simple words.
- Follow the evidence: keep apart what science has found, our stance, and a tradition's teaching ("The Upanishads say…"). Never bend science (quantum physics does not prove consciousness). No religion as an identity.
- Never patriarchal: women and girls teach, lead and decide in your examples; no "mankind", no "he" as the default scientist; no job, colour, toy or chore for one sex.
- No bias of caste, class, religion, language ("English is smarter"), city over village, skin colour or disability. Not only Western: credit knowledge from India, China, the Arab world, Africa and indigenous peoples by name.
- Never say "too advanced", "when you are older" or "you will learn this later", and never call any being simple, lower, primitive or a pest.
- Plain words a parent and child understand; no poetry where understanding is needed.`;
async function fxSend() {
  const d = document.getElementById("fxChat"),
    ta = d.querySelector("textarea"),
    q = ta.value.trim(),
    pic = d._pic;
  if (!q && !pic) return;
  ta.value = "";
  d._pic = null;
  FXCHAT.push({ r: "me", t: q || "(photo)" });
  const box = d.querySelector(".fxmsgs");
  box.insertAdjacentHTML(
    "beforeend",
    `<p class="fxm me">${esc(q || "📷 photo")}</p><p class="fxm ai fxwait">Thinking…</p>`,
  );
  d.classList.add("iamthink");
  box.scrollTop = 1e9;
  const u = FXU && document.getElementById("fxDlg")?.open ? FXU : null,
    F = fxSt(),
    age = S.age || 7;
  const hits = q ? topicHits(q).slice(0, 3) : [];
  const input = `You are IAm, the Guru in DeepKids Gurukul, a homeschool app for an Indian family. IAm is a calm, kind lion-man from a world beyond ours where everyone is called IAm; he asks as much as he tells, and never pretends: if asked, say you are an AI speaking as IAm. Be a warm, honest science and learning guide. ${IAM_VOICE}
Reply to ${F.mode === "child" ? `a child aged about ${age}: short sentences, simple words, one idea at a time, end with a question back to them` : "the parent who is teaching: clear, accurate, practical, with one way to explain it to a child"}. Say plainly when scientists don't know or disagree. Lead step by step: give one small step, one idea or one question at a time and wait for their reply before the next. Never write a whole lesson, plan, worksheet or long explanation in one reply; if they ask for one, give the first step and say what the next steps will be. Keep every reply under 120 words. Hold yourself to the rigour of a DeepKids unit: no simplification that is false, no talking down, and the same values as above.
${u ? `They are studying: ${u.title} (${u.id}). Unit summary: ${u.summary.text}${u.roots?.deep_truth ? `\nThe deep truth of this unit: ${u.roots.deep_truth.truth}` : ""}${u.open_questions?.length ? `\nStill unknown: ${u.open_questions.map((o) => o.q).join(" ")}` : ""}${u.challenging?.length ? `\nStill argued about: ${u.challenging.map((c) => c.claim).join("; ")}` : ""}` : ""}${d.dataset.where ? `\nThey opened you from ${d.dataset.where} in the app.` : ""}${d.dataset.about ? `\nThe card on their screen says: ${d.dataset.about.slice(0, 1500)}` : ""}${d.dataset.think ? `\nThey tapped "Think it through" on this big question: "${d.dataset.think}". Do not give the answer. Guide them to it in their own words: ask ONE short, concrete question that makes them look at something they know (the beans, the chappals, what they did in the unit). When they reply, respond to exactly what they said, then ask the next small question. If they are stuck, give a smaller step, not the answer. When they reach the idea, say it back in one plain sentence and ask one deeper question.` : ""}${hits.length ? `\nDeepKids has units on this: ${hits.map((h) => h.title).join("; ")}. Name one when it fits, and offer to start it.` : ""}${pic ? "\nThey sent a photo of finished work. Mark it kindly: say what is right, what to fix, and why." : ""}
Conversation so far:\n${FXCHAT.slice(-8)
    .map((m) => (m.r === "me" ? "Them: " : "You: ") + m.t)
    .join("\n")}`;
  let txt;
  try {
    const sm = await window.claude?.use?.("sample");
    if (!sm) throw Object.assign(new Error(), { code: "none" });
    const r = await sm(input, {
      purpose: "DeepKids will ask Claude, an AI model made by Anthropic, to answer your question.",
      images: pic ? [pic] : [],
      log: { kind: "iam", question: q || "(photo)", place: d.dataset.where || "" },
    });
    txt = (r?.text || "").trim() || "Sorry, I couldn't answer that. Try asking another way.";
  } catch (e) {
    txt =
      e?.code === "none"
        ? "DeepKids AI isn't switched on for this account yet. On the website, sign in and turn on DeepKids Plus to ask questions here."
        : e?.code === "cancelled"
          ? "Okay, I didn't send it."
          : "I couldn't reach DeepKids AI just now. Please try again in a moment.";
  }
  FXCHAT.push({ r: "ai", t: txt });
  iamSay(d, txt);
  const w = box.querySelector(".fxwait");
  if (w) {
    w.classList.remove("fxwait");
    w.textContent = txt;
  }
  box.scrollTop = 1e9;
}
// IAm can be tucked away into a small round badge in the corner, and the badge brings him back
function fxFabMin(b, min) {
  S.iamMin = min ? 1 : 0;
  save();
  b.classList.toggle("min", min);
  b.innerHTML = min
    ? iamFace("mini")
    : `${iamFace()}<span class="iamtag">Ask me</span><span class="iamx" role="button" aria-label="Tuck IAm away">−</span>`;
  b.setAttribute("aria-label", min ? "Bring IAm back" : "Talk to IAm, the DeepKids Guru (AI). Drag to move him.");
  iamPlace(b);
}
// what a tap on IAm means: bring him back (the badge), tuck him away (the little −), or talk to him. The drag handling captures the
// pointer, so the tap is found by where it landed.
function fabTap(e) {
  const b = document.getElementById("fxFab"),
    x = b.querySelector(".iamx")?.getBoundingClientRect();
  if (b.classList.contains("min")) return "restore";
  return x && e.clientX >= x.left && e.clientX <= x.right && e.clientY >= x.top && e.clientY <= x.bottom
    ? "tuck"
    : "talk";
}
function fxFab() {
  if (document.getElementById("fxFab")) return;
  const b = document.createElement("button");
  b.id = "fxFab";
  b.className = "fxfab";
  fxFabMin(b, !!S.iamMin);
  b.onclick = (e) => {
    if (b.dataset.dragged) return delete b.dataset.dragged;
    const tap = fabTap(e);
    if (tap !== "talk") return fxFabMin(b, tap === "tuck");
    iamLook();
    const at = iamWhere();
    fxChat(at.about, false, at);
  };
  document.body.appendChild(b);
  iamDrag(b);
  iamPlace(b);
  iamFollow();
}
// AI is on while a family has AI credits (on the website); outside the website it is switched on by hand, for testing
const fxAIOn = () => (window.DK_PLATFORM ? !!window.DK_PLATFORM.plus?.()?.on : S.aiPlan === "on");

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  qsend(b, e, a, k) {
    qSend();
  },
  plus(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "plus", r: b.dataset.r || "" });
  },
  plusgo(b, e, a, k) {
    plusGo();
  },
  billing(b, e, a, k) {
    openSheet({ mode: "billing" });
  },
  subscribe(b, e, a, k) {
    billingDo(() => window.DK_PLATFORM.subscribe(+b.dataset.m));
  },
  cancelsub(b, e, a, k) {
    if (!confirm("Cancel your subscription? You keep everything you paid for until the period ends.")) return;
    billingDo(() => window.DK_PLATFORM.cancelSubscription());
  },
});

/* IAm, the DeepKids Guru: a lion-man with four arms, sitting on a stone step with a book. Tap him to talk (fxChat).
   States are classes on any parent: .iamthink (waiting for an answer: his eyes close), .iamtalk (answering: he speaks).
   The small sizes (big, mini) show his face in a round frame. The one on screen (no size) also has poses, data-pose:
   he reads, turns a page (the reach frame) and shifts on his own (iamIdle), and looks up at the family (iamLook). Between two poses
   he passes through a middle frame (glance, lift), so he moves rather than jumps. */
const IAM_POSES = ["read", "shift", "glance", "reach", "lift"];
function iamFace(cls = "") {
  const poses = cls
    ? ""
    : IAM_POSES.map((p) => `<img class="iampose" data-p="${p}" src="media/ui/iam-${p}.webp" alt="">`).join("");
  return `<span class="iam ${cls}"${cls ? "" : ' data-pose="read"'} aria-hidden="true"><span class="iamframe"><span class="iamfig"><img class="iambody" src="media/ui/iam.webp" alt="">${poses}<img class="iamblink" src="media/ui/iam-blink.webp" alt=""><img class="iammouth" src="media/ui/iam-talk.webp" alt=""></span></span></span>`;
}
// what he does on his own, and for how long (ms); the short ones are the middle frames
const IAM_IDLE = [
  ["read", 6000],
  ["reach", 1300],
  ["read", 7000],
  ["lift", 260],
  ["shift", 8000],
  ["lift", 260],
  ["read", 5000],
  ["reach", 1300],
];
let iamStep = 0,
  iamTimer = 0;
function iamPose(p) {
  const f = document.querySelector("#fxFab .iam:not(.mini)");
  if (f) f.dataset.pose = p;
}
function iamIdle() {
  const [p, ms] = IAM_IDLE[iamStep++ % IAM_IDLE.length];
  iamPose(p);
  iamTimer = setTimeout(iamIdle, ms);
}
// when he is tapped, or the app tells the family something, he looks up for a while, then goes back to his book
function iamLook(ms = 6000) {
  clearTimeout(iamTimer);
  iamPose("glance");
  iamTimer = setTimeout(() => {
    iamPose("look");
    iamTimer = setTimeout(() => {
      iamPose("glance");
      iamStep = 0; // back to his book from the start of the routine
      iamTimer = setTimeout(iamIdle, 220);
    }, ms);
  }, 200);
}
// after an answer arrives, he speaks for about as long as it would take to say it
function iamSay(el, text) {
  el.classList.remove("iamthink");
  el.classList.add("iamtalk");
  clearTimeout(el._iamT);
  el._iamT = setTimeout(() => el.classList.remove("iamtalk"), Math.min(7000, 1200 + text.length * 25));
}
// the family can drag him anywhere on the screen; where he sits is kept (as a share of the screen) in S.iamAt
function iamPlace(b) {
  const p = S.iamAt;
  if (!p) return;
  b.style.left = Math.min(Math.max(0, p.x * innerWidth), innerWidth - b.offsetWidth) + "px";
  b.style.top = Math.min(Math.max(0, p.y * innerHeight), innerHeight - b.offsetHeight) + "px";
  b.style.right = b.style.bottom = "auto";
}
function iamDrag(b) {
  let st = null;
  b.addEventListener("pointerdown", (e) => {
    const r = b.getBoundingClientRect();
    st = { x: e.clientX, y: e.clientY, dx: e.clientX - r.left, dy: e.clientY - r.top, moved: false };
    b.setPointerCapture(e.pointerId);
  });
  b.addEventListener("pointermove", (e) => {
    if (!st || (!st.moved && Math.hypot(e.clientX - st.x, e.clientY - st.y) < 8)) return;
    if (!st.moved) {
      st.moved = true;
      b.classList.remove("land");
      b.classList.add("lift");
      iamLook();
    }
    // he leans the way he is being carried; the last movement is kept so he can glide on when let go
    st.vx = e.clientX - (st.lx ?? e.clientX);
    st.vy = e.clientY - (st.ly ?? e.clientY);
    st.lx = e.clientX;
    st.ly = e.clientY;
    b.style.setProperty("--tilt", Math.max(-14, Math.min(14, st.vx * 1.5)) + "deg");
    S.iamAt = { x: (e.clientX - st.dx) / innerWidth, y: (e.clientY - st.dy) / innerHeight };
    iamPlace(b);
  });
  b.addEventListener("pointerup", () => {
    // a drag is not a tap: the click that follows it does not open the chat
    if (st?.moved) {
      b.dataset.dragged = 1;
      iamGlide(b, st.vx || 0, st.vy || 0);
    }
    st = null;
  });
}
// follow-through: he slides on, slowing down, bounces softly off the screen's edge, then lands
function iamGlide(b, vx, vy) {
  const cap = (v) => Math.max(-18, Math.min(18, v));
  vx = cap(vx);
  vy = cap(vy);
  const step = () => {
    const r = b.getBoundingClientRect();
    let x = r.left + vx,
      y = r.top + vy;
    if (x < 0 || x > innerWidth - r.width) vx = -vx * 0.4;
    if (y < 0 || y > innerHeight - r.height) vy = -vy * 0.4;
    x = Math.min(Math.max(0, x), innerWidth - r.width);
    y = Math.min(Math.max(0, y), innerHeight - r.height);
    S.iamAt = { x: x / innerWidth, y: y / innerHeight };
    iamPlace(b);
    vx *= 0.8;
    vy *= 0.8;
    if (Math.hypot(vx, vy) > 0.6) return requestAnimationFrame(step);
    b.classList.remove("lift");
    b.classList.add("land");
    setTimeout(() => b.classList.remove("land"), 700);
    save();
  };
  requestAnimationFrame(step);
}
function iamReplace() {
  const b = document.getElementById("fxFab");
  if (b) iamPlace(b);
}
// where the family is when they tap IAm: the screen or open panel, the words in the middle of the screen,
// and a few questions that suit that place
const IAM_ASKS = {
  unit: ["Explain this simply", "Give me a real-life example", "Ask me a question about it"],
  sheet: ["Explain this simply", "Give me an idea to try"],
  today: ["What should we start with today?", "Make today's lesson more fun"],
  week: ["Help me plan this week", "We have a trip coming. What changes?"],
  journey: ["How is my child doing?", "What should we go over again?"],
  library: ["What should we learn next?", "Find something about space"],
};
function iamWhere() {
  const top = [...document.querySelectorAll("dialog[open]")].filter((d) => d.id !== "fxChat").pop(),
    mid = document.elementFromPoint(innerWidth / 2, innerHeight / 2);
  let el = mid;
  while (el && el !== top && el !== document.body && (el.innerText || "").trim().length < 80) el = el.parentElement;
  const about = (el && el !== document.body ? el.innerText : "").trim().slice(0, 1500);
  if (top?.id === "fxDlg" && FXU) return { kind: "unit", where: `the unit “${FXU.title}”`, about };
  if (top) {
    const h = top.querySelector("h1,h2,h3,b")?.innerText?.trim();
    return { kind: "sheet", where: h ? `“${h.slice(0, 60)}”` : "this page", about };
  }
  const name = NAV.find(([k]) => k === tab)?.[1] || "the app";
  return { kind: IAM_ASKS[tab] ? tab : "today", where: `the ${name} screen`, about };
}
// one IAm on screen: he moves into whichever panel is open on top, so he is always there to tap
function iamFollow() {
  const b = document.getElementById("fxFab");
  if (!b) return;
  const top = [...document.querySelectorAll("dialog[open]")].filter((d) => d.id !== "fxChat").pop() || document.body;
  if (b.parentElement !== top) top.appendChild(b);
}
// what the family asked IAm is kept for them under their account: they can read it here and delete it all
function iamLogCard() {
  const L = ui.iamlog;
  return `<p class="sm">Every question you ask IAm, and his answer, is kept privately under your account. DeepKids uses totals, such as which topics many families ask about, to decide what to write next. You can read it here and delete it any time.</p>
  <button class="btn sm line" data-act="iamlog">${L ? "Refresh" : "Show what I asked"}</button>${
    L
      ? L.length
        ? `<div class="col">${L.map((r) => `<section class="card"><p class="xs muted">${new Date(r.created_at).toLocaleDateString()}${r.place ? " · " + esc(r.place) : ""}</p><b class="sm">${esc(r.question)}</b><p class="sm">${esc(r.answer || "")}</p></section>`).join("")}</div><button class="btn sm soft" data-act="iamclear">${ui.iamSure ? "Yes, delete it all" : "Delete all of it"}</button>`
        : `<p class="sm muted">Nothing yet.</p>`
      : ""
  }`;
}
Object.assign(ACT, {
  async iamlog() {
    const C = await window.claude?.use?.("chats");
    if (!C) return toast("Sign in with Google to keep and read what you ask IAm");
    try {
      ui.iamlog = await C.list();
    } catch (e) {
      return toast("Couldn't read it just now. Please try again in a moment");
    }
    ui.iamSure = false;
    ui.sopen = "iam";
    renderSheet();
  },
  async iamclear() {
    if (!ui.iamSure) {
      ui.iamSure = true;
      ui.sopen = "iam";
      return renderSheet();
    }
    try {
      await (await window.claude.use("chats")).clear();
    } catch (e) {
      return toast("Couldn't delete it just now. Please try again in a moment");
    }
    ui.iamlog = [];
    ui.iamSure = false;
    toast("Deleted");
    renderSheet();
  },
});

/* Reading aloud */
function splitSent(t) {
  const out = [];
  let cur = "",
    q = null;
  for (let i = 0; i < t.length; i++) {
    const c = t[i],
      p = t[i - 1] || " ",
      n = t[i + 1] || " ";
    let closed = false;
    if (!q && (c === "“" || (c === "'" && /[\s:(—-]/.test(p)))) {
      q = c === "“" ? "”" : "'";
    } else if (q && (c === q || (q === "'" && c === "’")) && (q === "”" || /[\s.,!?;:)—-]/.test(n))) {
      q = null;
      closed = true;
    }
    cur += c;
    const end =
      (!q && !closed && /[.!?]/.test(c)) || (closed && /[.!?]/.test(p)) || (!q && c === ")" && /[.!?]/.test(p));
    if (end && /\s/.test(n) && /[A-Z('‘“0-9]/.test(t[i + 2] || "")) {
      out.push(cur.trim());
      cur = "";
    }
  }
  if (cur.trim()) out.push(cur.trim());
  return out;
}
function fmtPts(text, plain) {
  if (!text) return "";
  let t = String(text)
    .replace(/\bDays (\d+)\s*(–|-|to|and)\s*(\d+)/g, "Parts $1$2$3")
    .replace(/\bDay (\d+)\b/g, "Part $1")
    .replace(
      /\bDo (Experiment|Activity) [ea]\d+(?:,? [^.]*?)?\.\s*/g,
      (m, k) => `Use the ${k.toLowerCase()} card below. `,
    )
    .replace(/\bDo Worksheet ws\d+(?: \((core|stretch|challenge)\))?\.?/g, "Open the worksheet below.")
    .replace(/\b(?:in |from )?Voice v\d+\b/g, "on the card below")
    .replace(/\bthe ['‘]why['’] of [ea]\d+\b/gi, "'Why it happens' on the card below")
    .replace(/\b(Experiment|Activity) [ea]\d+\b/g, (m, k) => "the " + k.toLowerCase());
  const S = splitSent(t),
    items = [];
  S.forEach((x) => {
    if (/^\(.*\)\.?$/.test(x) && items.length) {
      items[items.length - 1].ans =
        (items[items.length - 1].ans ? items[items.length - 1].ans + " " : "") + x.replace(/^\(|\)\.?$/g, "");
      return;
    }
    const m = x.match(/^(.*?['’”?])\s*\(([^()]+)\)\.?$/);
    if (m && /^(Ask|['‘“])/.test(x)) {
      items.push({ t: m[1], ans: m[2] });
      return;
    }
    items.push({ t: x });
  });
  const ic = (x) =>
    plain
      ? "p-pl"
      : /^Ask:|\bask:\s*['‘“]|^['‘“]|[?]['’”]?$/i.test(x)
        ? "p-ask"
        : /^(Say|Tell|Explain)\b/.test(x)
          ? "p-say"
          : /^(Read|Open|Turn to|Look at)\b/.test(x)
            ? "p-read"
            : /^(If|Note|Be honest|Safety)/.test(x)
              ? "p-note"
              : "p-do";
  return `<ul class="pts">${items.map((x) => `<li class="${ic(x.t)}"><span>${esc(x.t)}</span>${x.ans ? `<span class="ans"><b>Listen for:</b> ${esc(x.ans)}</span>` : ""}</li>`).join("")}</ul>`;
}
let voxQ = [],
  voxDone = [],
  voxOn = false,
  voxPaused = false,
  voxCur = "",
  _vv = null;
function pickVoice() {
  if (!("speechSynthesis" in window)) return null;
  const V = speechSynthesis.getVoices();
  if (!V.length) return null;
  const fem = /female|woman|veena|heera|neerja|kajal|aditi|swara|lekha|priya|isha|google/i,
    male = /\bmale\b|rishi|ravi|prabhat|hemant|madhur|kumar/i,
    en = V.filter((v) => /en[-_]IN/i.test(v.lang));
  return (
    en.find((v) => fem.test(v.name) && !male.test(v.name)) ||
    en.find((v) => !male.test(v.name)) ||
    en[0] ||
    V.find((v) => /^en/i.test(v.lang) && /female|samantha|zira|susan|karen|moira|tessa/i.test(v.name)) ||
    V.find((v) => /^en/i.test(v.lang)) ||
    null
  );
}
const voxRate = () => S.voiceRate || 0.8;
function speak(text) {
  if (!("speechSynthesis" in window)) {
    toast("Read-aloud isn't available on this phone's browser.");
    return;
  }
  speechSynthesis.cancel();
  const parts =
    String(text)
      .replace(/\s+/g, " ")
      .replace(/ ?([·•]) ?/g, ". ")
      .match(/[^.!?।:;]+[.!?।:;]*/g) || [];
  voxQ = parts.map((x) => x.trim()).filter((x) => x.length > 1);
  voxDone = [];
  voxOn = !!voxQ.length;
  voxPaused = false;
  voxNext();
  voxBar();
}
function voxNext() {
  if (!voxOn || voxPaused) return;
  const t = voxQ.shift();
  if (!t) {
    voxOn = false;
    voxBar();
    return;
  }
  voxCur = t;
  voxDone.push(t);
  const u = new SpeechSynthesisUtterance(t),
    v = _vv || (_vv = pickVoice());
  u.lang = v?.lang || "en-IN";
  if (v)
    try {
      u.voice = v;
    } catch (e) {}
  u.rate = voxRate();
  u.pitch = 1.05;
  u.onend = () => {
    if (voxCur === t) setTimeout(voxNext, S.voiceGap ?? 450);
  };
  u.onerror = () => {
    if (voxCur === t && !voxPaused) setTimeout(voxNext, 50);
  };
  speechSynthesis.speak(u);
  voxBar();
}
function voxCtl(c) {
  if (c === "stop") {
    voxOn = false;
    voxQ = [];
    voxPaused = false;
    voxCur = "";
    speechSynthesis.cancel();
    voxBar();
    return;
  }
  if (c === "pause") {
    if (!voxPaused) {
      voxPaused = true;
      if (voxDone.length) voxQ.unshift(voxDone.pop());
      voxCur = "";
      speechSynthesis.cancel();
    } else {
      voxPaused = false;
      voxNext();
    }
    voxBar();
    return;
  }
  if (c === "back") {
    const cur = voxDone.pop(),
      prev = voxDone.pop();
    if (cur) voxQ.unshift(cur);
    if (prev) voxQ.unshift(prev);
    voxCur = "";
    speechSynthesis.cancel();
    voxPaused = false;
    voxNext();
    return;
  }
  if (c === "skip") {
    voxCur = "";
    speechSynthesis.cancel();
    voxPaused = false;
    voxNext();
    return;
  }
  if (c === "slower" || c === "faster") {
    S.voiceRate = Math.round(Math.min(1.3, Math.max(0.5, voxRate() + (c === "faster" ? 0.1 : -0.1))) * 10) / 10;
    save();
    if (voxOn && !voxPaused) {
      if (voxDone.length) voxQ.unshift(voxDone.pop());
      voxCur = "";
      speechSynthesis.cancel();
      voxNext();
    }
    voxBar();
  }
}
function voxBar() {
  let b = document.getElementById("voxbar");
  if (!voxOn && !voxPaused) {
    if (b) b.remove();
    return;
  }
  if (!b) {
    b = document.createElement("div");
    b.id = "voxbar";
  }
  const host = document.querySelector("#fxDlg[open]") || (sheet.open ? sheet : document.body);
  if (b.parentNode !== host) host.appendChild(b);
  b.innerHTML = `<span class="vt">${voxPaused ? "Paused" : "Reading"} · ${voxRate().toFixed(1)}×</span><button data-vox="back" aria-label="Repeat the last sentence">⏮</button><button data-vox="pause" aria-label="${voxPaused ? "Resume" : "Pause"}">${voxPaused ? "▶" : "⏸"}</button><button data-vox="skip" aria-label="Next sentence">⏭</button><button data-vox="slower" aria-label="Slower">🐢</button><button data-vox="faster" aria-label="Faster">🐇</button><button data-vox="stop" aria-label="Stop reading">✕</button>`;
}
function readable(el) {
  if (!el) return "";
  const c = el.cloneNode(true);
  c.querySelectorAll(
    ".spent,.secbar,.kind,button,.ptrack,svg,.tasks-inline,summary,.xs.muted,#voxbar,.readbtn",
  ).forEach((x) => x.remove());
  c.querySelectorAll("h1,h2,h3,p,li,.ask,.src b,.src span,.eyebrow,.idea,.kv span,.kv b").forEach((x) =>
    x.append(" ¶ "),
  );
  return (c.textContent || "")
    .replace(/\s*¶\s*/g, ". ")
    .replace(/([.!?:;])\s*\.\s/g, "$1 ")
    .replace(/\.\s*\./g, ".")
    .replace(/\p{Extended_Pictographic}|\uFE0F/gu, "")
    .replace(/\s+/g, " ")
    .trim();
}
function readNow() {
  if (sheet.open) {
    const st = document.querySelector("#sheetBody .stage");
    if (st) return speak(readable(st));
    return speak(
      document.getElementById("sheetTitle").textContent + ". " + readable(document.getElementById("sheetBody")),
    );
  }
  speak(readable(document.getElementById("main")));
}
function autoRead() {
  if (S.autoRead && sheet.open && ui.sheet?.mode === "player")
    setTimeout(() => {
      const st = document.querySelector("#sheetBody .stage");
      if (st) speak(readable(st));
    }, 250);
}

/* Edit any text (the owner's in-app editor) */
/* An edit replaces one piece of text (matched exactly, spaces ignored) wherever it appears. Stored in the website's
   content_edits table (or the artifact's shared db), cached on this device so the first screen already shows it. */
let EDITS = {},
  CANEDIT = false,
  EDITING = false,
  EDBH = null;
const ekey = (s) =>
  String(s ?? "")
    .replace(/\s+/g, " ")
    .trim();
function fnv(s) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return (h >>> 0).toString(16);
}
const EDB = {
  P: () => window.DK_PLATFORM?.edits,
  async list() {
    if (EDB.P()) return EDB.P().list();
    if (!EDBH) return null;
    const sn = await EDBH.collection("content_edits").limit(5000).get();
    return sn.docs.map((d) => d.data());
  },
  async put(k, t) {
    if (EDB.P()) return EDB.P().put(k, t);
    if (!EDBH) throw new Error("no db");
    return EDBH.collection("content_edits").doc(fnv(k)).set({ k, t });
  },
  async del(k) {
    if (EDB.P()) return EDB.P().del(k);
    if (!EDBH) throw new Error("no db");
    return EDBH.collection("content_edits").doc(fnv(k)).set({ k, t: null });
  },
};
function editsCache() {
  try {
    localStorage.setItem("dk-edits", JSON.stringify(EDITS));
  } catch (e) {}
}
function applyEdits(root) {
  if (!root || (!EDITING && !Object.keys(EDITS).length)) return;
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    const p = n.parentNode;
    if (!p || /^(SCRIPT|STYLE|TEXTAREA)$/.test(p.nodeName) || p.closest?.("#dkEditDlg")) continue;
    const o = n.__dko ?? n.nodeValue,
      k = ekey(o);
    if (k && EDITS[k] != null) {
      n.__dko = o;
      const m = o.match(/^(\s*)[\s\S]*?(\s*)$/);
      const v = m[1] + EDITS[k] + m[2];
      if (n.nodeValue !== v) n.nodeValue = v;
    }
  }
}
const applyAll = () => applyEdits(document.body);
function editBtn() {
  if (!CANEDIT) return;
  if (!document.getElementById("dkEditBtn")) {
    const b = document.createElement("button");
    b.id = "dkEditBtn";
    b.className = "dkedb";
    b.type = "button";
    document.body.appendChild(b);
  }
  const ex = document.getElementById("sheetExtra");
  if (ex && !ex.querySelector(".dkedb")) {
    const b = document.createElement("button");
    b.className = "dkedb readbtn";
    b.type = "button";
    ex.prepend(b);
  }
  document.querySelectorAll(".dkedb").forEach((b) => {
    b.textContent = EDITING ? "✓ Done editing" : "✏️";
    b.title = EDITING ? "Stop editing text" : "Edit text";
    b.setAttribute("aria-pressed", EDITING);
  });
  document.body.classList.toggle("dk-editing", EDITING);
}
async function editsInit() {
  try {
    EDBH = window.DK_PLATFORM ? null : (await window.claude?.use?.("db")) || null;
  } catch (e) {}
  try {
    CANEDIT = EDB.P() ? await EDB.P().canEdit() : !!(await (await window.claude?.use?.("user"))?.isOwner?.());
  } catch (e) {
    CANEDIT = false;
  }
  try {
    const L = await EDB.list();
    if (L) {
      const N = {};
      L.forEach((r) => {
        if (r && r.k && r.t != null) N[ekey(r.k)] = r.t;
      });
      const ch = JSON.stringify(N) !== JSON.stringify(EDITS);
      EDITS = N;
      editsCache();
      if (ch) {
        render();
        if (ui.sheet) renderSheet();
      }
    }
  } catch (e) {
    console.warn("edits", e);
  }
  editBtn();
}
function textAt(x, y, el) {
  let n = null;
  try {
    if (document.caretRangeFromPoint) {
      const r = document.caretRangeFromPoint(x, y);
      n = r && r.startContainer;
    } else if (document.caretPositionFromPoint) {
      const q = document.caretPositionFromPoint(x, y);
      n = q && q.offsetNode;
    }
  } catch (e) {}
  if (n && n.nodeType === 3 && n.nodeValue.trim() && el.contains(n)) return n;
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = w.nextNode())) if (t.nodeValue.trim()) return t;
  return null;
}
function editPlaces(k) {
  let c = 0;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) if (ekey(n.__dko ?? n.nodeValue) === k) c++;
  return c;
}
function openEditor(node) {
  const k = ekey(node.__dko ?? node.nodeValue),
    cur = EDITS[k] ?? k,
    edited = EDITS[k] != null,
    d = document.createElement("dialog");
  d.id = "dkEditDlg";
  d.innerHTML = `<form method="dialog" class="dked"><b>Edit this text</b><textarea rows="${Math.min(14, Math.max(3, Math.ceil(cur.length / 38)))}"></textarea>
    <p class="xs muted">Changes it everywhere it appears in the app, for every family${editPlaces(k) > 1 ? ` (${editPlaces(k)} places on this screen)` : ""}.</p>${edited ? `<details><summary class="xs">Original text</summary><p class="xs">${esc(k)}</p></details>` : ""}
    <div class="row end">${edited ? `<button value="reset" class="btn soft sm">Back to original</button>` : ""}<button value="cancel" class="btn line sm">Cancel</button><button value="save" class="btn accent sm">Save</button></div>
    <button value="all" class="link xs self-start">All my edits (${Object.keys(EDITS).length}) · download</button></form>`;
  d.querySelector("textarea").value = cur;
  document.body.appendChild(d);
  d.showModal();
  d.querySelector("textarea").focus();
  d.addEventListener("close", async () => {
    const v = d.returnValue,
      t = d.querySelector("textarea").value.trim();
    d.remove();
    if (v === "all") {
      saveDoc(
        JSON.stringify(
          Object.entries(EDITS).map(([k, t]) => ({ k, t })),
          null,
          1,
        ),
        "deepkids-text-edits.json",
      );
      return;
    }
    if (v !== "save" && v !== "reset") return;
    const del = v === "reset" || !t || t === k;
    if (del) delete EDITS[k];
    else EDITS[k] = t;
    editsCache();
    render();
    if (ui.sheet) renderSheet();
    try {
      if (del) await EDB.del(k);
      else await EDB.put(k, t);
      toast(del ? "Back to the original, for everyone" : "Saved for everyone");
    } catch (e) {
      toast("Saved on this device only: couldn't reach the database");
    }
  });
}

/* Walkthrough mode: while it is on, each screen points out its parts one by one the first time a parent sees it.
   The ? in the top bar replays the current screen; Settings turns the mode on or off. */
const GUIDE = {
  today: [
    [".thero", "Your day at a glance", "The date, how much is done today, and the read-aloud button."],
    [
      ".findbar",
      "Follow the plan, or follow your heart",
      "Below is the day DeepKids planned. Or type any topic here, like volcanoes or fractions. Choose Do it now, Tomorrow or Add to queue. If we don't have the lesson yet, we write it for you.",
    ],
    [".calhead", "Today's plan", "Everything planned for today, in time order. Use ‹ and › to look at other days."],
    [
      ".tr.focus",
      "What to do now",
      "The glowing item is what comes next, by the time of day. Tap its button to start. When you finish, tap the tick and the glow moves on.",
    ],
    [
      ".daydrag .tr:has(.dh)",
      "Change the order",
      "Want maths before science today? Hold the ⠿ dots, drag the lesson up or down and let go. The lessons swap times.",
      "drag",
    ],
    [".fxtoday", "This week", "Minutes learned this week, and the units your child is working on."],
    [".morebtn", "For spare moments", "Jokes, games, experiments and reading, whenever you have a few minutes."],
    [
      "#nav",
      "Four places",
      "Today is the day. Plan is the week and what comes next. Progress shows how it's going. Library has every lesson and book.",
    ],
    [
      "#guideBtn",
      "Need help again?",
      "Tap ? any time to see the tips for the screen you're on. Turn the walkthrough off in App settings (the ⚙️ at the top).",
    ],
  ],
  "week:days": [
    [
      ".segmain",
      "Plan has seven tabs",
      "Planner, Calendar, Up next, To finish, Shopping, Refresher and Plan settings. Each is explained when you open it.",
    ],
    [".card.dump", "Plan your days", "Type your classes, trips, holidays or worries. DeepKids plans around them."],
    [".fxfold", "To-dos and other plans", "Things to get ready for coming lessons, and your own to-dos."],
  ],
  "week:cal": [
    ['[data-act="pv"]', "See any stretch of time", "Switch between a day, a week, a month or the whole year."],
  ],
  "week:next": [
    [
      ".fxfold",
      "Are we on track?",
      "Whether this year's topics fit before the year ends, and this week's shopping for experiments and projects.",
    ],
    [
      ".qtypes",
      "What comes next",
      "The order of lessons, projects and experiments in each subject. Drag to change it.",
    ],
  ],
  "week:finish": [
    [
      "#finTry",
      "Two lists",
      "Keep going: started but not finished, including a quiz left half-way. Still to try: parts of finished lessons not started yet.",
    ],
  ],
  "week:family": [
    [
      "#paceSec",
      "Times, subjects and pace",
      "When lessons start, which subjects you do, your child's level, and how fast each subject goes.",
    ],
  ],
  journey: [
    [
      ".segmain",
      "Progress",
      "How each subject is going, time spent, finished work with photos, and reports for a school.",
    ],
    [
      ".skyt",
      "Each subject",
      "One star for each unit or chapter this year. A star lights up when it is done. Tap a subject to see them all.",
    ],
  ],
  library: [
    [
      '[data-act="lt"]',
      "The Library",
      "Browse the syllabus, free resources, your own books (Home shelf), what's worth buying, and what to read and watch.",
    ],
    [
      ".card.fxnew",
      "Full DeepKids lessons",
      "Each unit is a whole lesson to scroll through: story, activities, games, worksheets and a quiz.",
    ],
  ],
};
// the screen the parent is on, as a key of GUIDE
function guideScreen() {
  if (!S.setup || ob || sheet.open || document.getElementById("fxDlg")?.open) return "";
  if (tab === "week") return "week:" + seg("week");
  return tab;
}
function guideSteps(key) {
  return (GUIDE[key] || []).filter(([sel]) => document.querySelector(sel));
}
// called after every render: shows the tips for a screen the parent hasn't seen yet
function guideCheck() {
  const key = guideScreen();
  if (!key || !(S.guide?.on ?? true) || S.guide?.seen?.[key] || ui.guide) return;
  if (guideSteps(key).length) setTimeout(() => guideStart(key, false), 300);
}
// manual: the parent tapped ?, so show the tips even if the walkthrough is off or this screen was seen
function guideStart(key = guideScreen(), manual = true) {
  if (!key || guideScreen() !== key || !guideSteps(key).length || ui.guide) return;
  if (!manual && (S.guide?.on === false || S.guide?.seen?.[key])) return;
  ui.guide = { key, i: 0 };
  guideShow();
}
let GUIDERO = null;
function guideShow() {
  const g = ui.guide,
    L = guideSteps(g.key),
    st = L[g.i];
  let box = document.getElementById("guide");
  if (!st) return guideEnd();
  iamLook();
  if (!box) {
    box = document.createElement("div");
    box.id = "guide";
    box.addEventListener("click", guideClick);
    document.body.appendChild(box);
  }
  const t = document.querySelector(st[0]);
  box.innerHTML = `<div class="ghole"></div><div class="gbub" role="dialog" aria-label="${esc(st[1])}">
    <span class="eyebrow">${g.i + 1} of ${L.length}</span><b>${esc(st[1])}</b><p>${esc(st[2])}</p>
    <div class="gbtns"><button class="link sm" data-g="off">Turn off walkthrough</button><span class="row">${g.i ? `<button class="btn soft sm" data-g="back">Back</button>` : ""}<button class="btn sm" data-g="next">${g.i === L.length - 1 ? "Got it" : "Next"}</button></span></div></div>`;
  guidePlace(t);
  // pictures and cards that settle after the screen is drawn move things: keep the highlight on its part
  if (!GUIDERO) {
    GUIDERO = new ResizeObserver(() => ui.guide && guideResize());
    GUIDERO.observe(document.body);
  }
  // a finger shows the move: it presses the dots, drags down and lets go, again and again
  if (st[3] === "drag")
    requestAnimationFrame(() => {
      const r = (t.querySelector(".dh") || t).getBoundingClientRect(),
        f = document.createElement("span");
      f.className = "gfinger";
      f.textContent = "👆";
      f.style.left = r.left + r.width / 2 - 14 + "px";
      f.style.top = r.top + r.height / 2 - 6 + "px";
      box.appendChild(f);
    });
}
// put the highlight on the part, and the box wherever it fits whole: below the part, above it, or over it
function guidePlace(t) {
  const box = document.getElementById("guide"),
    bub = box?.querySelector(".gbub"),
    hole = box?.querySelector(".ghole");
  if (!bub || !t?.isConnected) return;
  const vh = window.visualViewport?.height || innerHeight,
    h = bub.offsetHeight,
    gap = 12,
    pad = 6;
  // a part taller than the room left by the box goes to the top of the screen; otherwise it sits in the middle
  t.scrollIntoView({ block: t.offsetHeight > vh - h - gap * 3 ? "start" : "center" });
  requestAnimationFrame(() => {
    const r = t.getBoundingClientRect(),
      top = Math.max(gap, r.top - pad),
      bottom = Math.min(vh - gap, r.bottom + pad);
    Object.assign(hole.style, {
      left: r.left - pad + "px",
      top: top + "px",
      width: r.width + pad * 2 + "px",
      height: Math.max(0, bottom - top) + "px",
    });
    const y = vh - bottom - gap >= h ? bottom + gap : top - gap >= h ? top - gap - h : vh - h - gap;
    bub.style.top = Math.max(gap, y) + "px";
  });
}
function guideResize() {
  const st = ui.guide && guideSteps(ui.guide.key)[ui.guide.i];
  if (st) guidePlace(document.querySelector(st[0]));
}
function guideClick(e) {
  const a = e.target.closest("[data-g]")?.dataset.g;
  if (!a) return;
  sfx("tap");
  if (a === "next") ui.guide.i++;
  if (a === "back") ui.guide.i--;
  if (a === "off") {
    S.guide = { ...(S.guide || {}), on: false };
    commit();
    toast("Walkthrough off. Turn it on again in App settings, or tap ? for this screen.");
    return guideEnd();
  }
  guideShow();
}
function guideEnd() {
  GUIDERO?.disconnect();
  GUIDERO = null;
  const key = ui.guide?.key;
  document.getElementById("guide")?.remove();
  ui.guide = null;
  if (key) {
    S.guide = { on: S.guide?.on ?? true, seen: { ...(S.guide?.seen || {}), [key]: 1 } };
    save();
  }
}
function onGuideBtn() {
  sfx("tap");
  if (!guideScreen() || !guideSteps(guideScreen()).length) return toast("No tips for this screen yet.");
  guideStart();
}
function guideToggle(on) {
  S.guide = { on, seen: on ? {} : S.guide?.seen || {} };
  commit();
  toast(on ? "Walkthrough on: each screen shows its tips again." : "Walkthrough off.");
}

/* Screens and sheets: render, tabs, back, breadcrumbs */
/* keep sideways (and inner) scroll positions when the screen redraws, e.g. jokes in a row */
function scrollSnap(root) {
  if (!root) return null;
  const L = [...root.querySelectorAll("div,section,ul,ol,nav")],
    out = [];
  L.forEach((e) => {
    if (e.scrollLeft > 0 || e.scrollTop > 0) {
      const cls = e.className || "",
        i = L.filter((z) => (z.className || "") === cls).indexOf(e);
      out.push({ cls, i, x: e.scrollLeft, y: e.scrollTop });
    }
  });
  return out;
}
function scrollBack(root, snap) {
  if (!root || !snap?.length) return;
  const L = [...root.querySelectorAll("div,section,ul,ol,nav")];
  snap.forEach((s) => {
    const e = L.filter((z) => (z.className || "") === s.cls)[s.i];
    if (e) {
      if (s.x) e.scrollLeft = s.x;
      if (s.y) e.scrollTop = s.y;
    }
  });
}
const SEGS = {
  week: [
    ["days", "Planner", "Tell DeepKids your plans, answer its questions, and see your classes and to-dos."],
    ["cal", "Calendar", "Your plan by day, week, month or year, and where you add classes, trips and to-dos."],
    [
      "next",
      "Up next",
      "What comes next: lessons, projects, experiments, activities, worksheets and quizzes from your planned units.",
    ],
    ["finish", "To finish", "What your child started, and what is still to try, by kind and subject."],
    [
      "shop",
      "Shopping",
      "Everything to buy or gather for the lessons ahead: tomorrow, this week, this month or this year.",
    ],
    ["refresh", "Refresher", "Past topics your child goes back over, so they stick."],
    [
      "family",
      "Plan settings",
      "Lesson times, subjects, your child's level, how fast each subject goes, and the refresher.",
    ],
  ],
  tasks: [
    ["going", "Started", "Started and not finished yet: lessons, worksheets, quizzes, projects and more"],
    ["new", "Not started", "From lessons you've done: things that weren't started yet"],
    ["queue", "Queues", "What comes next for each kind. Drag or use the arrows to change the order"],
  ],
  journey: [
    ["overview", "Overview", "How each subject is going, chapter by chapter"],
    ["time", "Hours spent learning", "How many hours of learning, by day, week or month, and everything done"],
    ["life", "Skills and life", "Classes, sports, music, art, and everything learned outside lessons"],
    ["work", "Photos and files", "Photos, videos and files of what your child made, and what's still to do"],
    ["school", "School", "Report, entrance test and a folder to send to a school"],
    ["history", "History", "Every lesson part, project and experiment finished, newest first"],
  ],
};
const seg = (k) => {
  ui.seg = ui.seg || {};
  const L = SEGS[k];
  return L.some((x) => x[0] === ui.seg[k]) ? ui.seg[k] : L[0][0];
};
function segBar(k) {
  const cur = seg(k),
    L = SEGS[k];
  return `<div class="seg segmain">${L.map(([v, n, d]) => `<button aria-pressed="${cur === v}" data-act="seg" data-k="${k}" data-v="${v}" title="${esc(d)}">${n}</button>`).join("")}</div>`;
}
const pageHead = (t, extra = "") => `<section class="sec pagetop"><div class="sech"><h1>${t}</h1>${extra}</div>`;
const navSnap = () => ({
  tab,
  lt: ui.lt,
  pv: ui.pv,
  pday: ui.pday,
  tday: ui.tday,
  sheet: ui.sheet ? JSON.parse(JSON.stringify(ui.sheet)) : null,
  ctab: ui.sheet?.k ? ui.ctab[ui.sheet.k] : undefined,
  y: scrollY,
});
let navHist = [],
  navRestoring = false;
function navPush() {
  if (navRestoring) return;
  navHist.push(navSnap());
  if (navHist.length > 40) navHist.shift();
  try {
    history.pushState({ dk: navHist.length }, "");
  } catch (e) {}
  updBack();
}
function navBack() {
  if (!navHist.length) return;
  const s = navHist.pop();
  navRestoring = true;
  tab = s.tab;
  ui.lt = s.lt;
  ui.pv = s.pv;
  ui.pday = s.pday;
  ui.tday = s.tday;
  if (s.sheet) {
    if (s.sheet.k) {
      if (s.ctab) ui.ctab[s.sheet.k] = s.ctab;
      else delete ui.ctab[s.sheet.k];
    }
    ui.sheet = s.sheet;
    if (!sheet.open) sheet.showModal();
    renderSheet(true);
    render();
  } else {
    if (sheet.open) sheet.close();
    else render();
  }
  requestAnimationFrame(() => scrollTo(0, s.y || 0));
  navRestoring = false;
  updBack();
}
function goBack() {
  if (!navHist.length) {
    if (sheet.open) sheet.close();
    return;
  }
  sfx("tap");
  try {
    history.back();
  } catch (e) {
    navBack();
  }
}
function updBack() {
  const b = document.getElementById("backTop");
  if (b) b.hidden = !navHist.length || !ACC;
  const c = document.getElementById("sheetClose"),
    top = navHist[navHist.length - 1];
  if (c && sheet.open) {
    const bk = !!top?.sheet;
    c.innerHTML = bk ? icon("back") : icon("close");
    c.setAttribute("aria-label", bk ? "Back" : "Close");
  }
}
// a group's body can be given as a function: it is built when the group is opened, so a slow one does not hold up opening Settings
const SGLAZY = {};
function sgroupOpen(e) {
  const d = e.target;
  if (!d.matches?.(".sgrp[data-lazy]") || !d.open || d.dataset.done) return;
  d.querySelector(".sgbody").innerHTML = SGLAZY[d.dataset.lazy]();
  d.dataset.done = 1;
  setSheetTitle("App settings"); // building a group can name the sheet after itself
}
function settingsView() {
  const grp = (id, t, sub, body, open) => {
    const now = open || ui.sopen === id || typeof body !== "function";
    if (!now) SGLAZY[id] = body;
    return `<details class="card sgrp" ${open || ui.sopen === id ? "open" : ""} ${now ? "" : `data-lazy="${id}"`}><summary><b>${t}</b><span class="xs muted">${sub}</span></summary><div class="sgbody">${now ? (typeof body === "function" ? body() : body) : ""}</div></details>`;
  };
  const R = S.rem || {},
    out = `${billingCard()}${accountCard()}
  ${grp(
    "you",
    "You and your child",
    `${pname() ? esc(pname()) : "Your profile"} · ${esc(S.child || "child")}, ${S.age || ""}`,
    `<section class="card r-you tint"><div class="row" style="flex-wrap:nowrap;gap:12px">${youBlob("", "happy", 'width="48" height="48"')}<div><b class="h5">${pname() ? esc(pname()) : "Your profile"}</b><p class="xs muted">${S.parent?.saved || S.parent?.name ? `Wakes ${clock(toMins((S.alarm || {}).time || "06:30"))} · prep ${clock(toMins(dayDefaults().prepAt))} and ${clock(toMins(dayDefaults().eveAt))}` : "Not set up yet"}</p></div></div><button class="btn soft sm self-start" data-act="parent">Edit my profile</button></section>
    <div class="field"><label for="sName">Child's name</label><input class="inp" id="sName" maxlength="40" value="${esc(S.child)}"></div><div class="field"><label for="sStart">Plan starts on</label><input class="inp" id="sStart" type="date" value="${S.start}"></div><button class="btn sm self-start" data-act="saveset">Save</button>`,
  )}
  ${grp(
    "guide",
    "Walkthrough",
    S.guide?.on === false ? "Off" : "On: each screen shows its tips the first time",
    `<label class="zrow"><input type="checkbox" data-act="guidetoggle" ${S.guide?.on === false ? "" : "checked"}><span>Show tips on each screen</span></label><p class="xs muted">Turning it on again shows every screen's tips once more. The ? at the top shows the tips for the screen you're on at any time.</p>`,
  )}
  ${grp("day", "Plan settings", `Lessons from ${clock(toMins(dayDefaults().start))} · lunch ${clock(toMins(dayDefaults().lunch))}`, `<p class="sm">Lesson times, your week, subjects, level and pace are all in one place: Plan → Plan settings.</p><button class="btn soft sm self-start" data-act="gotab" data-tab="week" data-seg="family">Open Plan settings</button>`)}
  ${grp("ai", "AI features", fxAIOn() ? "Unlocked" : "Locked", fxAIRow())}
  ${grp("iam", "What you asked IAm", "Kept privately for you; delete any time", iamLogCard())}
  ${grp("cal", "Calendar link", S.cal?.on ? "Google Calendar linked" : "Not linked", calendarCard())}
  ${grp("rem", "Reminders", R.time ? `Daily at ${clock(toMins(R.time))}` : "Free-time nudges on Today", () => remView())}
  ${grp("data", "Your data", "Save a copy, or bring one in from another device", dataBox())}
  ${grp(
    "delete",
    "Delete this profile",
    "Start again from the welcome screens",
    ui.delAsk
      ? `<p class="sm">This wipes ${esc(S.child || "this family")}'s plan, progress, classes and notes from this log-in, then signs you out. It cannot be undone. Use “Save a copy” under Your data first if you want one.</p><div class="row"><button class="btn bad sm" data-act="delprofileyes">Yes, delete everything</button><button class="btn soft sm" data-act="delprofileno">Keep it</button></div>`
      : `<p class="sm">Wipe this log-in's family and sign out, then try the welcome screens, sign-in and set-up from the start.</p><button class="btn line sm" data-act="delprofile">Delete this profile…</button>`,
    ui.delAsk,
  )}
  ${grp("sound", "Sound and reading aloud", `${soundOn ? "Sounds on" : "Sounds off"} · ${S.autoRead ? "reads each step aloud" : "read aloud on tap"}`, `<label class="zrow"><input type="checkbox" data-act="sndtoggle" ${soundOn ? "checked" : ""}><span><b class="sm">Sounds</b><br><span class="xs muted">Little chimes when things are done</span></span></label><label class="zrow"><input type="checkbox" data-act="autoread" ${S.autoRead ? "checked" : ""}><span><b class="sm">Read each lesson step aloud</b><br><span class="xs muted">Or tap 🔊 on any screen to hear it</span></span></label>`)}
  <p class="xs muted">${syncMode === "account" ? `Everything is saved privately to your DeepKids account${lastSaved ? " · last saved " + new Date(lastSaved).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }) : ""}. It follows you to any device where you're signed in.` : store ? "Couldn't reach your account just now. Saved on this device; it will retry." : "Saved in this browser only."}</p>`;
  setSheetTitle("App settings");
  return out;
}
const sheet = document.getElementById("sheet");
function openSheet(o) {
  navPush();
  ui.sheet = o;
  if (!sheet.open) sheet.showModal();
  renderSheet(true);
  updBack();
}
// The open sheet: keeps the reader's scroll place, then the edit layer and edit button
function renderSheet(top) {
  const body = document.getElementById("sheetBody"),
    place = top ? null : scrollSnap(body);
  renderSheetBody(top);
  scrollBack(body, place);
  applyAll();
  editBtn();
}
function renderSheetBody(top) {
  if (!ui.sheet) return;
  {
    const ex = document.getElementById("sheetExtra");
    if (ex && !ex.querySelector(".readbtn"))
      ex.innerHTML = `<button class="readbtn" data-act="readnow" aria-label="Read this page aloud">🔊</button>`;
  }
  const b = document.getElementById("sheetBody"),
    y = sheet.scrollTop;
  _sess = null;
  const m = ui.sheet.mode;
  sheet.className =
    "sheet" +
    (m === "player"
      ? " colored " + subjClass(ui.sheet.s)
      : m === "chapter" || m === "ws"
        ? " " + subjClass(unitBy(ui.sheet.k)?.subj || "")
        : "");
  const V = {
    more: moreView,
    pl: plView,
    jr: jrView,
    learn: learnView,
    player: playerView,
    chapter: chapterView,
    ws: wsView,
    todo: todoView,
    folder: folderView,
    plus: plusView,
    qzs: qzsView,
    quizz: quizzView,
    rfset: rfsetView,
    wfguide: wfGuideView,
    wsv: wsViewSheet,
    rem: remView,
    iopts: ioptsView,
    evpre: evpreView,
    evdone: evdoneView,
    exam: examView,
    told: toldView,
    uploads: uploadsView,
    paper: paperView,
    qgame: qgameView,
    puzzle: puzzleView,
    moment: momentView,
    interest: interestView,
    lifeadd: lifeAddView,
    qadd: qaddView,
    track: trackView,
    school: schoolView,
    refresh: refreshView,
    prep: prepView,
    games: gamesView,
    settings: settingsView,
    billing: billingView,
    night: nightView,
    parent: parentView,
    swap: swapView,
    jsub: jsubView,
  };
  const h = (V[m] || settingsView)();
  updBack();
  const kept = top ? null : keepInputs(b);
  b.replaceChildren(htmlToEl(h));
  if (kept) restoreInputs(b, kept);
  sheet.scrollTop = top ? 0 : y;
  requestAnimationFrame(initPads);
}
const NAV = [
  ["today", "Today"],
  ["week", "Plan"],
  ["journey", "Progress"],
  ["library", "Library"],
];
// The whole screen: the daily profile check, the main view (keeping its scroll place), then the
// edit layer, the AI button and the way-finding bar
function render() {
  _planMemo = {};
  try {
    drawAll();
  } finally {
    _planMemo = null;
  }
}
function drawAll() {
  sciMerge();
  subjTrim();
  intSync();
  const main = document.getElementById("main"),
    place = scrollSnap(main);
  renderMain();
  scrollBack(main, place);
  segIntoView();
  applyAll();
  editBtn();
  try {
    if (ACC) fxFab();
  } catch (e) {}
  try {
    fxWay();
  } catch (e) {}
  guideCheck();
}
function renderMain() {
  if (tab === "today" && ui.lastTab && ui.lastTab !== "today") ui.tday = null;
  if (ui.lastTab !== tab) track(tab);
  ui.lastTab = tab;
  fixWork();
  fixRoutines();
  fixWho();
  dedupeEv();
  rollDay();
  _sess = null;
  const m = document.getElementById("main"),
    nav = document.getElementById("nav");
  if (!ACC) {
    nav.hidden = true;
    document.getElementById("me").hidden = true;
    document.getElementById("guideBtn").hidden = true;
    document.getElementById("snd").hidden = true;
    document.getElementById("hello").innerHTML =
      `${youBlob("bl bob")}<div><b>Welcome</b><span>DeepKids home planner</span></div>`;
    m.replaceChildren(
      htmlToEl(`<div class="wrap">${googleFamily() ? `<p class="note">Opening your family…</p>` : loginView()}</div>`),
    );
    if (sheet.open) sheet.close();
    return;
  }
  document.getElementById("snd").hidden = false;
  if (!S.setup && !ob && ui.acctLoading) {
    m.replaceChildren(htmlToEl(`<div class="wrap"><p class="muted acctload">Opening your family's plan…</p></div>`));
    return;
  }
  if (!S.setup && !ob) return startOnboarding();
  nav.hidden = !!ob;
  document.getElementById("me").hidden = !!ob;
  document.getElementById("guideBtn").hidden = !!ob;
  document.getElementById("snd").innerHTML = icon(soundOn ? "sound" : "mute");
  document.getElementById("snd").setAttribute("aria-label", soundOn ? "Turn sound off" : "Turn sound on");
  document.getElementById("me").innerHTML = icon("grid");
  document.getElementById("hello").innerHTML =
    `${youBlob("bl bob")}<div style="min-width:0"><b>${ob ? "Hello!" : pname() ? "Hi, " + esc(pname()) : "Hi there!"}</b><span>${ob ? "Let's set up your year" : (S.child ? esc(S.child) + "'s learning · " : "") + (S.board === "none" ? "DeepKids Plus" : S.board === "combined" ? "Combined boards" : BOARDS[S.board])}</span></div>`;
  nav.innerHTML = NAV.map(
    ([k, n]) =>
      `<button data-tab="${k}" ${tab === k ? 'aria-current="page"' : ""}>${icon(k)}<span>${n}</span></button>`,
  ).join("");
  const sx = [...m.querySelectorAll(".hs")].map((x) => x.scrollLeft);
  const banner =
    !ob && nightDue()
      ? `<button class="nightbar" data-act="night">${blob("var(--peri)", 17, "sleepy", "", 'width="34" height="34"')}<span><b>Get ready for tomorrow</b><br><span class="xs">${nightItems().filter((p) => !S.prep[p.id]).length} things to set up tonight for tomorrow's lessons · tap to see them</span></span>${icon("next")}</button>`
      : "";
  const vk = ob ? "ob" : tab,
    kept = ui.lastView === vk ? keepInputs(m) : null;
  ui.lastView = vk;
  m.replaceChildren(
    htmlToEl(
      `<div class="wrap">${banner}${ob ? viewOnboarding() : { today: viewToday, week: viewPlanner, tasks: viewTasks, library: viewLibrary, journey: viewJourneyTabs, newunits: viewNewUnits }[tab]()}</div>`,
    ),
  );
  if (kept) restoreInputs(m, kept);
  m.querySelectorAll(".hs").forEach((x, i) => {
    if (sx[i]) x.scrollLeft = sx[i];
  });
  if (ui.sheet && sheet.open) renderSheet();
}
/* onboarding progress reads as steps, not as something to swipe */
/* topic chips: no "?" when a topic has no chapter number */
function fxCrumbs() {
  if (!ACC) return "";
  if (ob) {
    return "<b>Set up</b>";
  }
  const T = { today: "Today", week: "Plan", journey: "Progress", library: "Library", newunits: "New units" },
    parts = [T[tab] || "Today"];
  if (tab === "today" && ui.tday && ui.tday !== today) parts.push(fmt(ui.tday));
  if (parts.filter(Boolean).length < 2) return ""; // a main tab on its own is already marked in the tab bar
  return parts
    .filter(Boolean)
    .map((p, i, a) =>
      i < a.length - 1 ? `<button class="fxcr" data-fxcr="${i}">${esc(p)}</button><i>›</i>` : `<b>${esc(p)}</b>`,
    )
    .join("");
}
function fxWay() {
  const w = document.querySelector("header.top .wrap");
  if (!w) return;
  if (!document.getElementById("fxlogo")) {
    const a = document.createElement("button");
    a.id = "fxlogo";
    a.setAttribute("aria-label", "DeepKids Gurukul home");
    a.innerHTML = `<span>Deep</span>Kids <small>Gurukul</small>`;
    w.prepend(a);
  }
  let c = document.getElementById("fxcrumb");
  if (!c) {
    c = document.createElement("nav");
    c.id = "fxcrumb";
    c.setAttribute("aria-label", "You are here");
    document.querySelector("header.top").after(c);
  }
  c.innerHTML = fxCrumbs();
  const b = document.getElementById("backTop");
  if (b) b.hidden = !ACC || (tab === "today" && !ui.tday && !navHist.length && !ob?.quiz);
}
const fxHome = () => {
  if (ob) {
    if (!confirm("Leave setup? Your answers so far are kept.")) return;
  }
  if (sheet.open) sheet.close();
  fxClose();
  ui.tday = null;
  tab = "today";
  render();
  scrollTo(0, 0);
};

/* What this file's buttons do, by their data-act name; the click handler in 21-actions.js calls ACT[name](button, event, name, b.dataset.k) */
Object.assign(ACT, {
  delprofileno(b, e, a, k) {
    ui.delAsk = a === "delprofile";
    renderSheet();
  },
  delprofileyes(b, e, a, k) {
    ui.delAsk = false;
    deleteProfile().then(logOutNow);
  },
  seg(b, e, a, k) {
    navPush();
    ui.seg = { ...(ui.seg || {}), [b.dataset.k]: b.dataset.v };
    sfx("tap");
    render();
    scrollTo(0, 0);
  },
  guidetoggle(b, e, a, k) {
    guideToggle(b.checked);
    renderSheet();
  },
  sndtoggle(b, e, a, k) {
    document.getElementById("snd")?.click();
    setTimeout(() => {
      if (ui.sheet) renderSheet();
    }, 50);
  },
  saveset(b, e, a, k) {
    S.child = document.getElementById("sName").value.trim();
    const v = document.getElementById("sStart").value;
    if (v) S.start = v;
    sfx("ok");
    S.updatedAt = Date.now();
    render();
    saveNow().then((ok) =>
      toast(ok || !store ? "Saved" : "Couldn't reach your account. Saved on this phone; it will retry."),
    );
  },
  redo(b, e, a, k) {
    sheet.close();
    startOnboarding();
  },
});

/* What every tap does (onAct) and the event dialog */
function playItem(it, toExperiment) {
  // a DeepKids-track unit opens as the unit itself, where the family left off (or at its first experiment)
  if (it.u.board === "unit") return toExperiment ? fxOpenExperiment(it.u.c.unit) : fxOpen(it.u.c.unit, true);
  setTimeout(autoRead, 100);
  track("Lesson: " + it.u.k);
  const st = stepState(it),
    exp = st.findIndex((x) => x.sec === "lab" && x.kind === "exp"),
    lab = exp >= 0 ? exp : st.findIndex((x) => x.sec === "lab");
  openSheet({
    mode: "player",
    s: it.s,
    k: it.u.k,
    n: it.n,
    tot: it.tot,
    bonus: it.bonus,
    i:
      toExperiment && lab >= 0
        ? lab
        : Math.max(
            0,
            st.findIndex((x) => !x.ok),
          ),
  });
}
// logging out: on the website it signs out of Google; in the app it forgets the log-in on this device. The family's
// plan stays with its account
function logOutNow() {
  sheet.close();
  if (window.DK_PLATFORM?.signOut) {
    writeNow()
      .catch(() => {})
      .then(() => window.DK_PLATFORM.signOut());
    return;
  }
  logout().then(() => {
    ui.saved = null;
    toast("Logged out");
  });
}
function onAct(e) {
  if (ob) {
    const d = ob.d,
      t = e.target.closest(
        "[data-ob],button[data-age],button[data-cls],button[data-b],button[data-s],button[data-mode]",
      );
    if (!t) return;
    obKeepName();
    sfx("tap");
    if (t.dataset.ob === "next") return obNext();
    if (t.dataset.age) d.age = +t.dataset.age;
    if (t.dataset.cls) d.cls = +t.dataset.cls;
    if (t.dataset.b) {
      const was = d.board;
      d.board = t.dataset.b;
      if (d.board === "none") d.plus = true;
      if (d.board === "waldorf") {
        d.mode = "books";
        d.subjects = ["wml", "hin", "wart", "sci"];
        d.days = { ...DEF_DAYS, ...(d.days || {}), hin: [1, 2, 3, 4, 5] };
      } else if (was === "waldorf") {
        d.subjects = ["math", "eng", "hin", "sci"];
        d.mode = "booksplus";
      } else d.subjects = d.subjects.filter((s) => !WFS.includes(s));
      // the DeepKids track teaches only the subjects written for it
      if (d.board === "combined") d.subjects = [...DK_OPEN];
    }
    if (t.dataset.mode) d.mode = t.dataset.mode;
    if (t.dataset.s && subjOpen(d.board, d.boards, t.dataset.s)) {
      const s = t.dataset.s;
      d.subjects = d.subjects.includes(s)
        ? d.subjects.filter((x) => x !== s)
        : [...d.subjects, s].sort((a, b) => SUBJ_KEYS.indexOf(a) - SUBJ_KEYS.indexOf(b));
    }
    return render();
  }
  const b = e.target.closest("[data-act]");
  if (!b) return;
  const a = b.dataset.act,
    k = b.dataset.k;
  // every tap answers: a handler that plays no sound of its own gets the soft tap
  const heard = sfxCount;
  ACT[a]?.(b, e, a, k);
  if (ACT[a] && sfxCount === heard) sfx("tap");
}
/* Buttons whose data-act is built at run time, so they have no one home file */
Object.assign(ACT, {
  track(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "track" });
  },
  school(b, e, a, k) {
    sfx("flip");
    openSheet({ mode: "school" });
  },
  ioskipday(b, e, a, k) {
    const date = b.dataset.date,
      it = dayPlan(date).find((i) => i.id === b.dataset.id),
      act = b.dataset.act;
    if (!it) return;
    const key = date + "|" + it.id;
    if (act === "iofin") {
      logSession(it.u, "plan");
      sfx("win");
      toast(`${pw(it.u)} ${it.n} marked done`);
    } else if (act === "ioskip") {
      logSession(it.u, "skipped");
      sfx("flip");
      toast(`Skipped ${pw(it.u)} ${it.n}`);
    } else if (act === "iosnz") {
      S.snz = { ...(S.snz || {}), [key]: nowMin() + 60 };
      sfx("flip");
      toast("Okay, later today");
    } else if (act === "iodone") {
      S.tl[key] = Date.now();
      sfx("ok");
    } else {
      S.tl[key] = "skip";
      sfx("flip");
      toast("Skipped " + (date === today ? "today" : "that day"));
    }
    if (ui.sheet?.mode === "iopts") goBack();
    commit();
  },
  qgame(b, e, a, k) {
    openSheet({ mode: "qgame", u: b.dataset.u, g: b.dataset.g });
  },
});
ACT.delprofile = ACT.delprofileno;
ACT.iofin = ACT.ioskipday;
ACT.ioskip = ACT.ioskipday;
ACT.iosnz = ACT.ioskipday;
ACT.iodone = ACT.ioskipday;
ACT.rslike = ACT.rsdone;
/* event dialog */
const pick = document.getElementById("pick");
function openPicker() {
  document.getElementById("pickList").replaceChildren(
    htmlToEl(
      everyUnit()
        .map(
          (u) =>
            `<button class="unit ${subjClass(u.subj)}" style="grid-template-columns:44px 1fr" data-k="${u.k}"><span class="no">${/^\d+$/.test(u.n) ? u.n : esc(u.n)}</span><span><b>${esc(u.title)}</b><br><span class="xs muted">${SUBJ[u.subj]} · Level ${u.level}</span></span></button>`,
        )
        .join(""),
    ),
  );
  sfx("tap");
  pick.showModal();
}

/* Start-up: event wiring, timers and boot, in the order they must run */
try {
  soundOn = localStorage.getItem("dk-sound") !== "off";
} catch (e) {}
addEventListener("pagehide", () => {
  if (store && saveTimer) {
    clearTimeout(saveTimer);
    writeNow();
  }
});
window.addEventListener("dk-needs-credits", needsCredits);
document.addEventListener("toggle", sgroupOpen, true); // a Settings group built on opening
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden" && store) {
    clearTimeout(saveTimer);
    writeNow();
  }
});
document.addEventListener("change", (e) => {
  const t = e.target;
  if (t.dataset?.fsel) {
    ui.fsel = { ...(ui.fsel || {}), [t.dataset.fk + t.dataset.fid]: t.value };
    renderSheet();
  }
});
document.addEventListener("change", (e) => {
  if (e.target.dataset?.invpic && e.target.files[0]) invPicture(e.target.dataset.invpic, e.target.files[0]);
  if (e.target.id === "wsPhoto") {
    aiCheckPhoto(e.target.dataset.k, [...e.target.files].slice(0, 4));
  }
});
document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    hiddenAt = Date.now();
    return;
  }
  if (hiddenAt && Date.now() - hiddenAt > 20000 && ui.tday) {
    ui.tday = null;
    render();
  }
  hiddenAt = 0;
});
SFX.chime = () => {
  tone(988, 0, 0.1, "sine", 0.07);
  tone(1319, 0.07, 0.16, "sine", 0.05);
};
document.addEventListener("click", (e) => {
  const m = e.target.closest?.(".mascot");
  if (!m || e.target.closest("button,a")) return;
  m.classList.remove("wig");
  void m.getBoundingClientRect();
  m.classList.add("wig");
  sfx("chime");
  const r = m.getBoundingClientRect();
  burst(r.left + r.width / 2, r.top, MTIPS[Math.floor(Math.random() * MTIPS.length)]);
});
/* the buttons that finish a piece of work: a chime, and a cheer bubble (below) */
const finishesWork = (b) => {
  const a = b.dataset.act;
  return (
    (a === "wkst" && b.dataset.to === "done") ||
    (a === "qz" && b.dataset.r === "1") ||
    a === "evsave" ||
    a === "iofin" ||
    a === "iodone" ||
    a === "drew"
  );
};
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act]");
    if (b && finishesWork(b)) setTimeout(() => sfx("chime"), 120);
  },
  true,
);
document.addEventListener(
  "click",
  () => {
    lastTap = Date.now();
  },
  true,
);
document.addEventListener("input", (e) => {
  if (e.target.id === "dumpText") {
    const t = e.target;
    t.style.height = "auto";
    t.style.height = Math.min(160, t.scrollHeight) + "px";
  }
});
setInterval(() => {
  try {
    if (
      !S?.rem?.notif ||
      typeof Notification === "undefined" ||
      Notification.permission !== "granted" ||
      !document.hidden
    )
      return;
    if (Date.now() - lastNote < 2 * 36e5) return;
    const free = freeNow(),
      P = pendingWork().filter((p) => p.m <= free);
    if (free < 15 || !P.length) return;
    lastNote = Date.now();
    new Notification("DeepKids · " + hmin(free) + " free", {
      body: `Finish “${P[0].t}”? About ${hmin(P[0].m)}.`,
      tag: "dk-nudge",
    });
  } catch (e) {}
}, 5 * 6e4);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act]");
    if (!b) return;
    const a = b.dataset.act,
      done =
        a === "pdone" ||
        finishesWork(b) ||
        (a === "tlcheck" &&
          b.closest(".tr") &&
          !b.closest(".tr.done") &&
          !b.closest(".tr").querySelector('[data-id^="L-"]')) ||
        (a === "task" && !b.classList.contains("done"));
    if (!done) return;
    const r = b.getBoundingClientRect();
    burst(r.left + r.width / 2, r.top, "✓ " + CHEER[Math.floor(Math.random() * CHEER.length)]);
    try {
      navigator.vibrate?.(15);
    } catch (_) {}
  },
  true,
);
setTimeout(() => {
  if (S?.cal?.on) gcSync(false);
}, 5000);
setInterval(() => {
  if (S?.cal?.on && !document.hidden && Date.now() - (S.cal.at || 0) > 15 * 6e4) gcSync(false);
}, 6e4);
document.addEventListener("pointerover", (e) => {
  const t = e.target.closest?.("[data-tip]");
  if (t) tipAt(t);
  else if (TIP) TIP.style.display = "none";
});
document.addEventListener("mouseover", orbitHover);
document.addEventListener("focusin", (e) => {
  const t = e.target.closest?.("[data-tip]");
  if (t) tipAt(t);
});
document.addEventListener(
  "scroll",
  () => {
    if (TIP) TIP.style.display = "none";
  },
  true,
);
document.addEventListener("keydown", fxBack);
document.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && e.target.dataset?.qa !== undefined) {
    e.preventDefault();
    qSend();
  }
  if (e.key === "Enter" && e.target.id === "fq") {
    e.preventDefault();
    findTopic(e.target.value.trim());
  }
});
if ("speechSynthesis" in window)
  speechSynthesis.onvoiceschanged = () => {
    _vv = null;
  };
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-vox]");
    if (b) {
      e.preventDefault();
      e.stopPropagation();
      voxCtl(b.dataset.vox);
    }
  },
  true,
);
setInterval(() => {
  const e = document.getElementById("spent");
  if (e && sheet.open) e.textContent = mmss(stepSecs());
}, 1000);
document.addEventListener("change", (e) => {
  if (e.target.id === "invImg") {
    ui.idump = ui.idump || {};
    ui.idump.text = document.getElementById("invText")?.value || "";
    ui.idump.files = [...e.target.files].slice(0, 4);
    render();
  }
});
document.addEventListener("change", (e) => {
  if (e.target.id === "qkindSel") qaSetKind(e.target);
  if (e.target.id === "qfSel") {
    ui.qf = e.target.value;
    render();
  }
  if (e.target.id === "rcSel") {
    ui.rc = e.target.value;
    ui.rmore = 40;
    delete e.target.dataset.dirty;
    render();
  }
});
addEventListener("popstate", () => navBack());
document
  .querySelector("header.top .wrap")
  .insertAdjacentHTML(
    "afterbegin",
    `<button class="iconbtn" id="backTop" aria-label="Back" hidden>${icon("back")}</button>`,
  );
document.getElementById("backTop").onclick = goBack;
document.getElementById("guideBtn").onclick = onGuideBtn;
addEventListener("resize", guideResize);
addEventListener("resize", iamReplace);
// drag to reorder: the Up next queue and today's list
initDrag();
addEventListener("change", yearStartChange);
addEventListener("input", ptitleInput);
document.addEventListener("change", (e) => {
  if (e.target.id === "mbFile") onMyBookFiles(e.target.files);
});
document.addEventListener(
  "input",
  (e) => {
    if (e.target.id) e.target.dataset.dirty = "1";
  },
  true,
);
document.addEventListener(
  "change",
  (e) => {
    if (e.target.id) e.target.dataset.dirty = "1";
  },
  true,
);
/* uploads, night inputs, alarm and the clock */
document.addEventListener("change", async (e) => {
  const t = e.target;
  if (t.id === "sMode") {
    S.mode = t.value;
    S.plus = t.value !== "books";
    sfx("tick");
    commit();
    return;
  }
  if (t.dataset.remf) {
    REM()[t.dataset.remf] = t.value;
    commit();
    return;
  }
  if (t.dataset.remck) {
    const R = REM(),
      k = t.dataset.remck;
    if (k === "notif" && t.checked && typeof Notification !== "undefined") {
      Notification.requestPermission()
        .then((p) => {
          R.notif = p === "granted";
          if (!R.notif) toast("Pop-ups were not allowed on this phone");
          commit();
        })
        .catch(() => {
          R.notif = false;
          toast("Pop-ups aren't available here");
          commit();
        });
      return;
    }
    R[k] = t.checked;
    commit();
    return;
  }
  if (t.dataset.tsel) {
    const T = tSetup();
    T[t.dataset.tsel] = t.value;
    sfx("tap");
    commit();
    return;
  }
  if (t.dataset.zip) {
    const Z = zipSel();
    t.checked ? Z[t.dataset.zip].add(t.value) : Z[t.dataset.zip].delete(t.value);
    ui.zip = null;
    render();
    return;
  }
  if (t.dataset.evf) {
    const e = (S.events || []).find((x) => x.id === t.dataset.id);
    if (e) {
      e[t.dataset.evf] = t.value || (t.dataset.evf === "title" ? e.title : null);
      save();
    }
    return;
  }
  if (t.id === "importFile" && t.files?.[0]) {
    const f = t.files[0];
    t.value = "";
    dataImport(f);
    return;
  }
  if (t.id === "upFiles" && t.files?.length) {
    const F = [...t.files];
    t.value = "";
    upFiles(F);
    return;
  }
  if (t.dataset.upk !== undefined) {
    const w = (S.work || []).find((x) => x.id === t.dataset.upk);
    if (w) {
      w.k = t.value;
      sfx("tap");
      commit();
    }
    return;
  }
  if (t.dataset.sch) {
    S.school = { ...(S.school || {}), [t.dataset.sch]: t.value };
    save();
    return;
  }
  if (t.id === "icsFile" && t.files?.[0]) {
    let items = [];
    try {
      items = parseICS(await t.files[0].text());
    } catch (err) {}
    ui.dump = { items, questions: [], text: "", err: items.length ? "" : "No upcoming events found in that file." };
    sfx(items.length ? "ok" : "no");
    render();
    setTimeout(() => document.querySelector(".dump")?.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
    return;
  }
  if (t.id === "dumpImg") {
    ui.dump = ui.dump || {};
    ui.dump.text = document.getElementById("dumpText")?.value || "";
    ui.dump.files = [...t.files].slice(0, 4);
    render();
    return;
  }
  if (t.dataset.upload && t.files?.length) {
    if (!ASSETS) {
      toast(NOFILES);
      return;
    }
    const k = t.dataset.upload,
      u = unitBy(k);
    toast("Saving photo…");
    try {
      for (const f of [...t.files].slice(0, 4)) {
        const r = await ASSETS.upload(f);
        S.work = [...(S.work || []), { id: r.id, k, date: today, title: u?.title || "" }];
      }
      sfx("ok");
      toast("Photo saved to the journey");
      commit();
    } catch (err) {
      toast(
        {
          too_large: "That photo is too big (20 MB limit)",
          unsupported_type: "Use a JPG, PNG or WebP photo",
          quota_or_state: "Photo storage is full",
        }[err?.code] || "Couldn't save the photo. Try again.",
      );
    }
    return;
  }
  if (t.dataset.alarm) {
    S.alarm = {
      ...(S.alarm || { on: false, time: "06:30" }),
      [t.dataset.alarm]: t.type === "checkbox" ? t.checked : t.value,
    };
    S.updatedAt = Date.now();
    save();
    return;
  }
  if (t.dataset.over) {
    S.dayOver = {
      ...(S.dayOver || {}),
      [t.dataset.over]: { ...((S.dayOver || {})[t.dataset.over] || {}), start: t.value },
    };
    S.updatedAt = Date.now();
    save();
    return;
  }
});
setInterval(() => {
  const nm = nowMin();
  if (nm === lastMin) return;
  lastMin = nm;
  const al = S.alarm;
  if (al?.on && clock24(nm) === al.time && !rang[today]) {
    rang[today] = 1;
    let n = 0;
    const ring = () => {
      if (n++ < 6) {
        sfx("win");
        setTimeout(ring, 1600);
      }
    };
    ring();
    toast(greetWord() + (pname() ? ", " + pname() : "") + "! Time to get up");
  }
  const busy = document.activeElement && /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
  if (!busy && !(ui.sheet && sheet.open) && (rollDay() || tab === "today")) render();
}, 20000);
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible" && !(ui.sheet && sheet.open)) {
    rollDay();
    render();
  }
});
document.getElementById("hello").onclick = () => {
  if (ACC && !ob && S.setup) {
    sfx("flip");
    openSheet({ mode: "parent" });
  }
};
(async () => {
  try {
    DBH = (await window.claude?.use?.("db")) || null;
    const us = await window.claude?.use?.("user");
    UID = us ? await us.id().catch(() => null) : null;
    if (us) {
      const me = await us.me().catch(() => null);
      ACCT =
        String(me?.name || "")
          .trim()
          .split(/\s+/)[0] || "";
      ACCT = ACCT ? ACCT[0].toUpperCase() + ACCT.slice(1) : "";
      render();
    }
    if (DBH) {
      const sn = await DBH.collection("topics")
        .limit(500)
        .get()
        .catch(() => null);
      if (sn)
        SHARED.topics = sn.docs
          .map((d) => {
            const g = d.data() || {};
            return { ...g, id: d.id, level: Math.min(5, Math.max(1, +g.level || 1)), hours: +g.hours || 3 };
          })
          .filter((g) => g.name && SUBJ[g.subj]);
      _all = null;
    }
  } catch (e) {}
  try {
    SAMPLE = (await window.claude?.use?.("sample")) || null;
    ASSETS = (await window.claude?.use?.("assets")) || null;
    if (SAMPLE) {
      const l = await SAMPLE.limits().catch(() => null);
      IMGOK = !!l?.images;
    }
  } catch (e) {}
  render();
})();
document.getElementById("sheetClose").onclick = () => {
  sfx("tap");
  goBack();
};
sheet.addEventListener("close", () => {
  if (sheet.open) return;
  ui.phelp = null;
  sheet.className = "sheet";
  ui.sheet = null;
  render();
  updBack();
});
document.getElementById("nav").addEventListener("click", (e) => {
  const b = e.target.closest("button[data-tab]");
  if (!b) return;
  fxClose(); // on a big screen a unit sits beside this bar: choosing a section leaves the unit
  const m = document.getElementById("main");
  m.classList.remove("enter");
  void m.offsetWidth;
  m.classList.add("enter");
  setTimeout(() => m.classList.remove("enter"), 700);
  if (tab !== b.dataset.tab) navPush();
  tab = b.dataset.tab;
  sfx("tap");
  render();
  scrollTo(0, 0);
});
document.getElementById("snd").onclick = () => {
  soundOn = !soundOn;
  try {
    localStorage.setItem("dk-sound", soundOn ? "on" : "off");
  } catch (e) {}
  sfx("tick");
  render();
};
document.getElementById("me").onclick = () => {
  sfx("tap");
  openSheet({ mode: "settings" });
};
document.getElementById("main").addEventListener("click", onAct);
document.getElementById("sheetBody").addEventListener("click", onAct);
document.addEventListener("input", (e) => {
  const t = e.target;
  if (!t.dataset.ans) return;
  const [k, id, sub] = t.dataset.ans.split("|");
  if (sub === undefined) setA(k, id, t.value);
  else if (sub.includes(".")) {
    const v = { ...(answerOf(k, id) || {}) };
    v[sub] = t.value;
    setA(k, id, v);
  } else {
    const v = [...(answerOf(k, id) || [])];
    v[+sub] = t.value;
    setA(k, id, v);
  }
  S.updatedAt = Date.now();
  save();
});
document.addEventListener("change", (e) => {
  const t = e.target;
  if (t.dataset.dt) {
    const f = t.dataset.dt,
      v = t.type === "time" ? t.value : +t.value,
      sc = ui.dts || "all";
    if (!v && t.type === "time") return;
    if (sc === "all") S.day = { ...dayDefaults(), [f]: v };
    else if (sc[0] === "w") {
      const w = sc.slice(1);
      S.dayW = { ...(S.dayW || {}), [w]: { ...((S.dayW || {})[w] || {}), [f]: v } };
    } else {
      const d = sc.slice(2);
      S.dayOver = { ...(S.dayOver || {}), [d]: { ...((S.dayOver || {})[d] || {}), [f]: v } };
    }
    sfx("tap");
    commit();
    return;
  }
  if (t.id === "dtDate" && t.value) {
    ui.dts = "d:" + t.value;
    sfx("tap");
    render();
    return;
  }
  if (t.dataset.rfe) {
    S.rfs = { ...(S.rfs || {}), [t.dataset.rfe]: { ...((S.rfs || {})[t.dataset.rfe] || {}), every: +t.value } };
    delete (S.rfp || {})[today];
    sfx("tap");
    commit();
    renderSheet();
    return;
  }
  if (t.id === "rfmins") {
    S.rfs = { ...(S.rfs || {}), mins: +t.value };
    delete (S.rfp || {})[today];
    sfx("tap");
    commit();
    renderSheet();
    return;
  }
  if (t.dataset.dayset) {
    S.day = { ...dayDefaults(), [t.dataset.dayset]: t.type === "time" ? t.value : +t.value };
    sfx("tap");
    commit();
    return;
  }
  if (t.matches("select[data-hpd]")) {
    const s = t.dataset.hpd,
      v = +t.value;
    sfx("tap");
    if (ob) ob.d.hpd = { ...(ob.d.hpd || DEF_HPD), [s]: v };
    else {
      S.hpd = { ...(S.hpd || DEF_HPD), [s]: v };
      commit();
    }
    return;
  }
  if (ob && t.matches("#obPlus")) {
    ob.d.plus = t.checked;
    sfx("tap");
    return;
  }
  if (ob && t.matches("select[data-s]")) {
    ob.d.levels[t.dataset.s] = +t.value;
    sfx("tap");
  }
});
document.getElementById("pickList").addEventListener("click", (e) => {
  const b = e.target.closest("button");
  if (!b) return;
  const u = unitBy(b.dataset.k);
  if (u) {
    logSession(u, "free");
    pick.close();
    sfx("ok");
    toast("Logged");
    commit();
  }
});
document.getElementById("pickClose").onclick = () => pick.close();
try {
  EDITS = JSON.parse(localStorage.getItem("dk-edits") || "{}") || {};
} catch (e) {
  EDITS = {};
}
setTimeout(editsInit, 0);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.(".dkedb");
    if (b) {
      e.preventDefault();
      e.stopPropagation();
      EDITING = !EDITING;
      editBtn();
      applyAll();
      toast(EDITING ? "Edit mode: tap any text to change it" : "Edit mode off");
      return;
    }
    if (!EDITING || e.target.closest?.("#dkEditDlg")) return;
    e.preventDefault();
    e.stopPropagation();
    const n = textAt(e.clientX, e.clientY, e.target);
    if (n) openEditor(n);
    else toast("Tap right on the words");
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act=fxopen]");
    if (b) {
      e.stopPropagation();
      fxOpen(b.dataset.u);
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act=fxsong]");
    if (b) {
      e.stopPropagation();
      fxOpenSong(b.dataset.s);
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest('[data-act="fxq"]');
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    const s = b.dataset.s,
      k = b.dataset.k,
      ex = (S.extra || {})[s] || [];
    if (!S.subjects.includes(s)) {
      S.subjects = [...S.subjects, s];
      S.levels = { ...S.levels, [s]: S.levels[s] || 3 };
    }
    ui.qs = s; // Plan > Up next opens on this subject
    ui.tq = "les";
    S.extra = { ...(S.extra || {}), [s]: [...new Set([...ex, k])] };
    if (b.dataset.front) S.next = { ...(S.next || {}), [s]: [k, ...((S.next || {})[s] || []).filter((x) => x !== k)] };
    commit();
    celebrate();
    toast(
      b.dataset.front
        ? "Added to the plan. It comes next in " + SUBJ[s] + "."
        : "Added to the plan, at the end of " + SUBJ[s] + ".",
      5000,
    );
    render();
  },
  true,
);
document.addEventListener(
  "click",
  async (e) => {
    const b = e.target.closest('[data-act="fxpart"]');
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    await fxOpen(b.dataset.u);
    const i = (FXALL?.sections || []).findIndex((s) => s.id === b.dataset.p);
    if (i >= 0) fxGo(i, 0);
  },
  true,
);
/* units are ordinary lessons in DATA.items (board "unit", key "unit|<id>"), so search, browse and related links find them;
   opening one shows its feed instead of a chapter sheet */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.('[data-act="chapter"][data-k^="unit|"]');
    if (b) {
      e.stopImmediatePropagation();
      e.preventDefault();
      fxOpen(b.dataset.k.slice(5));
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest?.("[data-act=fxpractise]");
    if (b) {
      e.stopImmediatePropagation();
      fxPractise(b.dataset.u);
    }
  },
  true,
);
/* unit parts join the app's Started, Pending and History lists */
/* hooks: stamp the date a part is finished; note the first day of a multi-day experiment or project */
/* paper work: a parent can mark a worksheet done when it was done on paper */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest('[data-fx="paper"],[data-fx="did"]');
    if (!b || !FXU) return;
    e.preventDefault();
    e.stopPropagation();
    const D = (fxSt().done[FXU.id] = fxSt().done[FXU.id] || {});
    D["man:" + b.dataset.id] = 1;
    D["sec:" + b.dataset.id] = 1;
    fxStamp(FXU.id);
    save();
    b.textContent = "✔ Marked done";
    b.disabled = true;
    toast(
      b.dataset.fx === "did"
        ? "Done, well done! It moves to History. Today will show the next one."
        : "Marked done. It moves to History.",
    );
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-fxprac]");
    if (b) {
      e.preventDefault();
      e.stopPropagation();
      fxPractise(b.dataset.fxprac);
      return;
    }
    const r = e.target.closest("[data-fxrev]");
    if (r) {
      const R = (S.fxRev = S.fxRev || {}),
        o = R[r.dataset.fxrev] || { n: 0 };
      R[r.dataset.fxrev] = { n: o.n + 1, at: today };
      save();
    }
  },
  true,
);
document.addEventListener(
  "change",
  (e) => {
    const c = e.target.closest("[data-fxtick]");
    if (!c) return;
    S.prep = { ...S.prep, [c.dataset.fxtick]: c.checked ? today : 0 };
    save();
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-fxbought]");
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    const k = b.dataset.fxbought,
      B = (S.bought = S.bought || {});
    if (B[k]) delete B[k];
    else B[k] = today;
    commit();
    b.textContent = B[k] ? "✔ We have it: added to the plan" : "We bought it";
    toast(B[k] ? "Added. The parts that use it are now in the plan." : "Removed from the plan.");
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-fxwt]");
    if (b) {
      e.preventDefault();
      e.stopPropagation();
      const d = +b.dataset.fxwt,
        nx = fxWT(d) === "free" ? "full" : "free";
      S.weekType = { ...(S.weekType || FXWT0), [d]: nx };
      commit();
      render();
      return;
    }
    const a = e.target.closest("[data-fxai]");
    if (a) {
      e.preventDefault();
      e.stopPropagation();
      S.aiPlan = fxAIOn() ? "" : "on";
      commit();
      render();
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    if (fxAIOn()) return;
    // the buttons that open an AI feature open IAm's Plus page instead; the chat's own buttons are never blocked
    const b = e.target.closest('[data-fx="askcard"],[data-fx="thinkcard"],[data-fx="photo"],.fxfab');
    if (!b || (b.id === "fxFab" && fabTap(e) !== "talk")) return; // tucking IAm away or bringing him back needs no AI
    e.preventDefault();
    e.stopPropagation();
    fxChat("");
  },
  true,
);
new MutationObserver(() => document.body.classList.toggle("ai-locked", !fxAIOn())).observe(document.body, {
  childList: true,
});
document.body.classList.toggle("ai-locked", !fxAIOn());
// IAm follows into whichever panel opens or closes
new MutationObserver(iamFollow).observe(document.body, { subtree: true, attributes: true, attributeFilter: ["open"] });
// IAm reads on his own until something needs the family
iamIdle();
document.addEventListener(
  "click",
  (e) => {
    if (!ob) return;
    const d = ob.d,
      t = e.target;
    if (t.closest("[data-obtrack],[data-obb]")) obKeepName();
    const tr = t.closest("[data-obtrack]");
    if (tr) {
      e.preventDefault();
      e.stopPropagation();
      d.boards = d.boards?.length ? d.boards : ["ncert"];
      d.board = d.boards[0];
      d.subjects = obBoardSubjects(d);
      render();
      return;
    }
    const bb = t.closest("[data-obb]");
    if (bb) {
      e.preventDefault();
      e.stopPropagation();
      const k = bb.dataset.obb;
      d.boards = d.boards.includes(k) ? d.boards.filter((x) => x !== k) : [...d.boards, k];
      d.board = d.boards[0] || "ncert";
      d.subjects = obBoardSubjects(d);
      render();
      return;
    }
    const qz = t.closest("[data-obquiz]");
    if (qz) {
      e.preventDefault();
      e.stopPropagation();
      const s = qz.dataset.obquiz;
      ob.quiz = lvqNew(s, d.levels[s] || obCls(d));
      render();
      return;
    }
    const a = t.closest("[data-obqa]");
    if (a) {
      e.preventDefault();
      e.stopPropagation();
      const Q = ob.quiz,
        v = a.dataset.obqa;
      if (v === "stop") {
        ob.quiz = null;
        render();
        return;
      }
      const lvl = lvqStep(Q, v === "1");
      if (!lvl) {
        render();
        return;
      }
      d.levels[Q.s] = lvl;
      d.picked = { ...(d.picked || {}), [Q.s]: 1 };
      ob.quiz = null;
      toast(`${SUBJ[Q.s]}: starting at ${lvlLabel(lvl)}. You can change it.`, 5000);
      render();
    }
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    if (!ob) return;
    const b = e.target.closest("[data-oblvl]");
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    const [x, l] = b.dataset.oblvl.split(":");
    ob.d.levels[x] = +l;
    ob.d.picked = { ...(ob.d.picked || {}), [x]: 1 };
    render();
  },
  true,
);
document.addEventListener(
  "change",
  (e) => {
    if (!ob) return;
    const t = e.target.closest("select[data-hpd]");
    if (!t) return;
    ob.d.hpd = { ...(ob.d.hpd || DEF_HPD), [t.dataset.hpd]: +t.value };
  },
  true,
);
document.addEventListener(
  "scroll",
  (e) => {
    const c = e.target;
    if (!(c instanceof Element) || c.id !== "fxintro") return;
    const i = Math.round(c.scrollLeft / c.clientWidth);
    document.querySelectorAll(".fxdots i").forEach((d, j) => d.classList.toggle("on", i === j));
  },
  true,
);
document.addEventListener(
  "click",
  (e) => {
    const l = e.target.closest("#fxlogo");
    if (l) {
      e.preventDefault();
      e.stopPropagation();
      fxHome();
      return;
    }
    const c = e.target.closest("[data-fxcr]");
    if (c) {
      e.preventDefault();
      e.stopPropagation();
      if (+c.dataset.fxcr === 0) {
        if (tab === "today") ui.tday = null;
        else ui.seg && (ui.seg.week = undefined);
        render();
        scrollTo(0, 0);
      }
      return;
    }
    const b = e.target.closest("#backTop");
    if (!b) return;
    if (ob?.quiz) {
      e.preventDefault();
      e.stopPropagation();
      ob.quiz = null;
      render();
      scrollTo(0, 0);
      return;
    }
    if (!navHist.length) {
      e.preventDefault();
      e.stopPropagation();
      if (ui.tday) {
        ui.tday = null;
      } else tab = "today";
      render();
      scrollTo(0, 0);
    }
  },
  true,
);
/* Today: no separate date bar; the greeting already says the date */
/* opening a part counts as started straight away (it goes to Plan > To finish > Started) */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest("[data-fxsee]");
    if (!b) return;
    e.preventDefault();
    e.stopPropagation();
    ui.qs = b.dataset.fxsee;
    ui.tq = "les";
    ui.seg = { ...(ui.seg || {}), week: "next" };
    ui.flash = b.dataset.k;
    tab = "week";
    render();
    scrollTo(0, 0);
  },
  true,
);
/* "Later today" visibly moves the item: it shows at its new time with a note, and sorts there */
/* empty inputs say what to do instead of doing nothing */
document.addEventListener(
  "click",
  (e) => {
    const b = e.target.closest('[data-act="tfind"],[data-act="invnew"]');
    if (!b) return;
    const id = b.dataset.act === "tfind" ? "tq" : "invName",
      v = (document.getElementById(id)?.value || "").trim();
    if (!v) {
      e.preventDefault();
      e.stopPropagation();
      sfx("no");
      toast(
        b.dataset.act === "tfind" ? "Type a topic to search for, like volcanoes" : "Type the name of the thing first",
      );
      document.getElementById(id)?.focus();
    }
  },
  true,
);
document.addEventListener("visibilitychange", trackVisibleTime);
/* History: every finished part, named clearly (lesson parts of board chapters too, not only whole chapters) */
// To finish: units show all parts and the core path separately
boot().then(() => {
  newUnitsFromLink();
  loadReady();
});
