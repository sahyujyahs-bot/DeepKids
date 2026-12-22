/* Content and fixed tables: DATA (filled in by the build), subjects, boards, defaults */
const DATA = /*DATA*/ null;
// the build puts all content here (app/build/data.json)
// a track teaches only the subjects it has units for: the DeepKids track is written one subject at a time, and a board
// only the subjects it has books for (boards is the list the family picked; the plan follows the first)
const DK_OPEN = ["sci"];
const BOARD_CODES = ["ncert", "cambridge", "nios"];
const subjOpen = (board, boards, s) =>
  board === "combined"
    ? DK_OPEN.includes(s)
    : BOARD_CODES.includes(board)
      ? (boards?.length ? boards : [board]).some((b) => DATA.items.some((i) => i.board === b && i.subj === s && i.c?.p))
      : true;
// a subject the track does not teach still stays in the plan while the family has lessons of its own choosing in it
const subjStays = (board, boards, s) => subjOpen(board, boards, s) || !!S.extra?.[s]?.length;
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
// units planned for a subject that are not written yet
const unitsComing = (s) =>
  (DATA.ladder?.[s] || []).reduce(
    (n, t) => n + t.levels.reduce((m, [, us]) => m + us.filter(([id]) => !DATA.units?.[id]).length, 0),
    0,
  );
// the words beside a subject: how much there is to teach from, or that this track has none yet
const subjState = (board, boards, s) => {
  const bs = boards?.length ? boards : [board],
    units = Object.keys(DATA.units || {}).filter((id) => id.startsWith(s + ".")).length;
  if (subjOpen(board, boards, s))
    return [
      board === "combined"
        ? `${units} in-depth units across levels${unitsComing(s) ? ` · ${unitsComing(s)} more on the way` : ""}`
        : boardSay(DATA.items.filter((i) => i.subj === s && bs.includes(i.board))),
      "full",
    ];
  if (board !== "combined")
    return [
      DATA.items.some((i) => bs.includes(i.board) && i.subj === s)
        ? "Chapter list only · lesson plans coming soon"
        : `${bs.map((b) => CBN[b]).join(" and ")} has none yet`,
      "soon",
    ];
  return [
    units
      ? `${units} in-depth units${unitsComing(s) ? ` · ${unitsComing(s)} more on the way` : ""} · opening soon`
      : "Opening soon",
    "soon",
  ];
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
const STATUS = {
  none: "Not started",
  learning: "Started",
  completed: "Finished",
  refresh: "Needs refresher",
  mastered: "Mastered",
};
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
