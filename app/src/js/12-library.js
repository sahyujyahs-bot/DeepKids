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
          .map((l) => `<button class="chip" aria-pressed="${lv === l}" data-act="bl" data-l="${l}">Level ${l}</button>`)
          .join(""),
      ),
    sum: ["Board topic units", `Level ${lv}`],
    count: `${ids.length} units`,
    body: `<p class="xs muted">The units that cover everything any board teaches in ${SUBJ[sj].toLowerCase()} at Level ${lv} (about Class ${lv}), and more. Your plan follows this list.</p><section class="fxnew">${fxUnitBtns(ids.map((id) => DATA.units[id]))}</section>${over.length ? `<div class="libgrid">${over.map(combinedCard).join("")}</div>` : ""}`,
  };
}
// a lesson of the DeepKids class plan, on the same card as a unit, with the picture of a unit it links to
function combinedCard(e) {
  const u = unitByK(e.k),
    s = statusOf(u.k),
    nu = (e.units || []).length,
    n = u.c?.p?.days?.length;
  return unitCard({
    like: u.k,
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
// the areas of science a parent looks for, each with the topics under it; a topic not named here sits under its strand
const SCI_AREAS = [
  [
    "Biology",
    [
      "Animals",
      "Animal behaviour",
      "Plants",
      "Seeds, growth and life cycles of plants",
      "Sorting living things",
      "Microorganisms",
      "What is life?",
      "Evolution: the story of life",
      "Genes and DNA",
      "Frontiers of biology",
      "The chemistry of life",
    ],
  ],
  [
    "Human body and health",
    [
      "Our bodies",
      "Food and nutrition",
      "Health and well-being",
      "Senses and perception",
      "Mind, brain and memory",
      "Me and others",
    ],
  ],
  [
    "Chemistry",
    [
      "Chemistry: elements, bonds and reactions",
      "Chemistry detectives: finding out what things are made of",
      "Changing materials",
      "Materials and their properties",
      "Solids, liquids, gases and particles",
      "Making things",
    ],
  ],
  ["Physics", []],
  [
    "Environmental science",
    [
      "Habitats and adaptation",
      "Living in harmony: the web of life",
      "Caring for the environment",
      "Waste",
      "Water",
      "Air",
      "Weather and climate",
      "Our basic needs",
    ],
  ],
  ["Earth and space", ["Planet Earth", "Sun, Moon, stars and planets", "Day, night, seasons and rhythms of nature"]],
];
// the area a topic belongs to: for science one of the areas above, else the strand its subject's ladder gives it
const areaOf = (sj, topic) =>
  (sj === "sci" && SCI_AREAS.find(([, names]) => names.includes(topic))?.[0]) ||
  (DATA.ladder?.[sj] || []).find((t) => t.name === topic)?.strand;
const TOPICS_FIRST = 8;
// every unit of a subject, one level at a time: its topics as picture tiles, a few from every area first, then all of them
// under their areas; a tile opens to its units. Any open unit can be added to the plan alongside the class plan
function fxTopicLadder(sj) {
  const T = DATA.ladder?.[sj] || [];
  if (!T.length) return { ctl: "", sum: [], count: "", body: "" };
  const lvs = [...new Set(T.flatMap((t) => t.levels.map(([l]) => +l)))].sort((a, b) => a - b),
    lv = lvs.includes(ui.bl) ? ui.bl : lvs.includes(S.levels?.[sj]) ? S.levels[sj] : lvs[Math.min(2, lvs.length - 1)],
    all = T.flatMap((t) => t.levels.find(([l]) => +l === lv)?.[1] || []),
    topics = T.map((t) => ({
      name: t.name,
      area: areaOf(sj, t.name),
      units: (t.levels.find(([l]) => +l === lv)?.[1] || []).map(([id]) => DATA.units?.[id]).filter(Boolean),
    })).filter((t) => t.units.length),
    have = topics.flatMap((t) => t.units),
    // units already begun, the most finished on top
    parts = (x) => fxStates(x.id).filter((z) => z === "done").length,
    begun = have.filter((x) => fxStates(x.id).some((z) => z !== "none")).sort((a, b) => parts(b) - parts(a)),
    order = (a) => (SCI_AREAS.findIndex(([n]) => n === a) + 99) % 99,
    areas = [...new Set(topics.map((t) => t.area))].sort((a, b) => order(a) - order(b)),
    inArea = (a) => topics.filter((t) => t.area === a),
    // the first few: the first topic of every area, then the second of each, and so on
    few = [...topics].sort((a, b) => inArea(a.area).indexOf(a) - inArea(b.area).indexOf(b)).slice(0, TOPICS_FIRST),
    tile = (t) => {
      const x = t.units.find((y) => y.pic) || t.units[0];
      return `<button class="plain topict" data-act="btopic" data-t="${esc(t.name)}"><img src="${esc(unitPic(x.id))}" alt="" loading="lazy"><span><b>${esc(t.name)}</b><small>${t.units.length} unit${t.units.length > 1 ? "s" : ""}</small>${x.cr ? `<small>${esc(x.cr)}</small>` : ""}</span></button>`;
    },
    tiles = (L) => `<div class="topicgrid">${L.map(tile).join("")}</div>`,
    now = topics.find((t) => t.name === ui.btopic),
    body = now
      ? `<div class="row"><button class="btn soft sm" data-act="btopic" data-t="">${icon("back")}All topics</button></div><section class="fxnew"><h3 class="fxsh">${esc(now.name)}</h3>${fxUnitBtns(now.units)}</section>`
      : `${ui.btall ? areas.map((a) => `<h3 class="fxsh">${esc(a)}</h3>${tiles(inArea(a))}`).join("") : tiles(few)}${
          topics.length > TOPICS_FIRST
            ? `<button class="btn soft sm self-start" data-act="btall">${ui.btall ? "Show fewer" : `Show all ${topics.length} topics`}</button>`
            : ""
        }<p class="xs muted">Level ${lv} is about Class ${DATA.levels?.[lv]?.cls || lv}. Add any unit to your plan, alongside your class plan.${["combined", "none"].includes(S.board) ? "" : " Units with a 🔒 open on the DeepKids track."}${all.length > have.length ? ` ${all.length - have.length} more are coming at this level.` : ""}</p>
         <section class="fxnew">${begun.length ? `<h3 class="fxsh">Started</h3>${fxUnitBtns(begun)}` : ""}${fxSongBtns()}</section>`;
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
// the Library's sections, in the order of the chips under the search box
const LIBT = [
  ["topics", "Lessons"],
  ["games", "Games"],
  ["research", "Papers"],
  ["have", "HomeShelf"],
  ["mine", "Notes"],
  ["suggest", "Books to buy"],
  ["read", "Read online"],
  ["watch", "Watch"],
  ["science", "Curated"],
  ["lens", "Lens"],
  ["why", "Why questions"],
  ["liked", "Liked"],
  ["disliked", "Disliked"],
];
// the unit worked on last and not finished, on any track; else the lesson the plan has going
function carryOnLesson() {
  const D = fxSt().day,
    last = (id) => Object.keys(D[id]).sort().at(-1) || "",
    id = Object.keys(D)
      .filter((x) => DATA.units?.[x] && statusOf("unit|" + x) === "learning")
      .sort((a, b) => last(b).localeCompare(last(a)))[0];
  return id ? unitBy("unit|" + id) : lessonsGoing()[0]?.u;
}
// units for one thing the child likes, a different one each day
function becauseLikes() {
  const no = new Set(uxNo()),
    L = intSt()
      .map((x) => ({ t: x.t, ids: ixUnits(x.t).filter((id) => !no.has(id) && uwState(id) === "none") }))
      .filter((x) => x.ids.length > 1),
    x = L[dayNo % (L.length || 1)];
  return x
    ? `<section class="sec"><h2>Because ${esc(S.child || "your child")} likes ${esc(x.t)}</h2><div class="hs">${x.ids
        .slice(0, 8)
        .map((id) => unitBy("unit|" + id))
        .map(
          (u) =>
            `<button class="plain likecard" data-act="chapter" data-k="${esc(u.k)}">${coverPic(u)}<b>${esc(u.title)}</b>${highTag(u.c.unit)}</button>`,
        )
        .join("")}</div></section>`
    : "";
}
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
// a name as letters only, so "EscapeGravity", "Escape Gravity" and "escape-gravity" are one name
const shelfNorm = (t) =>
  String(t)
    .toLowerCase()
    .replace(/[^a-z0-9]/g, "");
const shelfWords = (t) =>
  new Set(
    (
      String(t)
        .replace(/([a-z])([A-Z])/g, "$1 $2")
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
      // a game of ours that is owned: the units that hold it, by its name
      (DATA.units?.[u.k.slice(5)]?.games || []).some((g) => shelfNorm(g.t.split(":")[0]) === shelfNorm(i.name)) ||
      (i.chapters || []).includes(u.k) ||
      (i.concepts || []).some((c) => (RCON[c]?.chapters || []).includes(u.k)) ||
      // a thing whose box was read keeps matching by its name as well as by what the box said
      ((i.photoRead || (!i.chapters?.length && !i.concepts?.length)) &&
        [...shelfWords(i.name)].some((w) => !SHELF_SKIP.has(w) && shelfWords(u.title).has(w))),
  );
function invCard() {
  const D_ = ui.idump || {};
  return `<section class="card dump"><div class="row" style="flex-wrap:nowrap;gap:12px">${blob("var(--gum)", 7, "wow", "", 'width="48" height="48"')}<div><h3 class="heading">Tell us what you have</h3><p class="xs muted">Type a list, say it with your keyboard's mic, or add photos of a shelf, book covers or game boxes. We sort it into books, games and more, and tag each to the chapters it helps with.</p></div></div>
   <textarea class="inp" id="invText" placeholder="Ruskin Bond's The Blue Umbrella, a magnifying glass, Ludo, Snakes and Ladders, a globe, Tinkle comics, a kids' microscope, 2 bar magnets">${esc(D_.text || "")}</textarea>
   <div class="row">${IMGOK ? `<label class="btn soft sm pointer">${icon("plus")}Photos<input type="file" id="invImg" accept="image/*" multiple hidden></label>` : lockBtn("shelf", "btn soft sm", "📷 Photos")}<span class="xs muted">${D_.files?.length ? D_.files.length + " photo" + (D_.files.length > 1 ? "s" : "") + " added" : ""}</span><button class="btn sm" data-act="isort" style="margin-left:auto" ${D_.busy ? "disabled" : ""}>${D_.busy ? "Sorting…" : "Sort it in"}</button></div>
   ${SAMPLE ? "" : `<p class="xs muted">A typed list is sorted on this phone. Reading photos uses AI credits.</p>`}${D_.err ? `<p class="sm err">${esc(D_.err)}</p>` : ""}
   ${D_.items ? `<div class="col" style="gap:8px">${D_.items.map((it, i) => `<div class="parsed ${it.keep ? "" : "off"}"><button class="ck ${it.keep ? "on" : ""}" data-act="ikeep" data-i="${i}" aria-label="Keep">${icon("check")}</button><div style="min-width:0"><b class="subtitle">${esc(it.name)}</b><p class="xs muted">${esc([CATS[it.cat] || "Other", it.by, it.kind, it.ages].filter(Boolean).join(" · "))}</p>${(it.chapters || []).length ? `<div class="row chips">${it.chapters.map(unitByK).filter(Boolean).slice(0, 3).map(chipK).join("")}</div>` : ""}</div></div>`).join("")}<div class="row"><button class="btn green" data-act="iadd">${icon("check")}Add ${D_.items.filter((x) => x.keep).length}</button><button class="btn line sm" data-act="iclear">Clear</button></div></div>` : ""}</section>`;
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
// what the AI said about a thing the family owns, cut down to what we keep: its details, and the lessons and ideas it goes with
function invClean(x) {
  const valid = new Set([...allUnits(), ...everyUnit()].map((u) => u.k));
  return {
    name: String(x.name || "").slice(0, 80),
    by: String(x.by || "").slice(0, 60),
    kind: String(x.kind || "").slice(0, 40),
    ages: String(x.ages || "").slice(0, 10),
    note: String(x.note || "").slice(0, 160),
    chapters: (x.chapters || []).filter((k) => valid.has(k)).slice(0, 4),
    concepts: (x.concepts || []).filter((c) => RCON[c]).slice(0, 3),
  };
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
    const r = await SAMPLE.json(prompt, opt);
    D_.items = (Array.isArray(r?.items) ? r.items : [])
      .filter((x) => x && x.name)
      .map((x) => ({ ...invClean(x), cat: CATS[x.cat] ? x.cat : "other", keep: true }));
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
// item id -> the lessons it goes with, whether or not they are in the plan yet
function shelfUse() {
  const M = {};
  [...new Map(everyUnit().map((u) => [u.k, u])).values()].forEach((u) =>
    shelfFor(u).forEach((i) => (M[i.id] = [...(M[i.id] || []), u])),
  );
  return M;
}
function thingCover(i) {
  const h = [...i.name].reduce((a, c) => a + c.charCodeAt(0), 0),
    col = ["var(--tang)", "var(--aqua)", "var(--peri)", "var(--sun)", "var(--forest)", "var(--sky)", "var(--soil)"][
      h % 7
    ];
  return `<span class="cover" style="--c:${col}">${i.img ? `<img src="${esc(i.img)}" alt="" loading="lazy" referrerpolicy="no-referrer">` : `<span class="cemo">${SHELFEMOJI[i.cat] || "✨"}</span>`}</span>`;
}
// everything DeepKids has on a name, found with no web search: the lessons that list it (listed) and the lessons, streams,
// lens, games and questions that match its words. Open each one or add it to the plan.
function thingMatches(id, name, listed = []) {
  const seen = new Set(),
    L = [...listed, ...topicHits(name, 1, 30)]
      .filter((u) => !seen.has(u.k) && seen.add(u.k))
      .sort((x, y) => chapterInPlan(y) - chapterInPlan(x)),
    row = (u) =>
      `<div class="lrow"><button class="plain" data-act="chapter" data-k="${esc(u.k)}"><b>${esc(chT(u))}</b><span class="xs muted">${esc(SUBJ[u.subj])} · ${lvlOf(u)}</span></button>${chapterInPlan(u) ? `<span class="pill completed">✓ In your plan</span>` : qPick("les", u.subj, "les:" + u.k, icon("plus") + "Add to plan", "btn xs soft")}</div>`,
    G = [...levelGroups(L.slice(0, 30)).map(([k, t, U]) => [k, t, U.map(row)]), ...contentGroups(contentMatches(name))],
    n = G.reduce((a, [, , R]) => a + R.length, 0);
  return fold(
    id,
    "What we have on it",
    n,
    hitFolds(id, G) || `<p class="xs muted">Nothing yet. When we have something on this, it shows here.</p>`,
  );
}
function shelfThing(i, use) {
  const name = i.name.replace(/([a-z])([A-Z])/g, "$1 $2"),
    pic = i.imgs?.length ? "Add more photos" : "Add photos",
    meta = [CATS[i.cat], i.by, i.kind].filter(Boolean).join(" · ");
  return `<div class="thing"><div class="thinghead"><div class="thingpic">${thingCover(i)}<label class="thingbtn pointer" title="${pic}" aria-label="${pic}: ${esc(i.name)}">${icon("plus")}<input type="file" accept="image/*" multiple data-invpic="${esc(i.id)}" hidden></label></div>
    <div class="thingm"><b class="subtitle">${esc(i.name)}</b><span class="xs muted">${esc(meta)}</span>${i.note ? `<p class="xs muted">${esc(i.note)}</p>` : ""}${ui.readingBox?.[i.id] ? `<p class="xs muted">Reading the box…</p>` : ""}${
      (i.imgs?.length || 0) > 1
        ? `<span class="thingpics">${i.imgs.map((m, n) => `<span class="thingph"><img src="${esc(m)}" alt=""><button class="plain" data-act="invpicdel" data-i="${esc(i.id)}" data-n="${n}" aria-label="Remove photo ${n + 1} of ${esc(i.name)}">${icon("close")}</button></span>`).join("")}</span>`
        : ""
    }</div>
    <button class="iconbtn sm" title="Remove" aria-label="Remove ${esc(i.name)}" data-act="invdel" data-i="${esc(i.id)}">${icon("close")}</button></div>
    ${thingMatches("tm-" + i.id, name, use[i.id] || [])}</div>`;
}
// a picture and a note for something the family added, found without AI: a book's cover from Open Library, the rest from the best web page the server finds
async function invFindPicture(id) {
  const find = () => (S.inv || []).find((x) => x.id === id),
    i = find();
  if (!i || i.looked) return;
  const spaced = i.name.replace(/([a-z])([A-Z])/g, "$1 $2"),
    words = (t) =>
      String(t)
        .toLowerCase()
        .replace(/[^a-z0-9 ]/g, " ")
        .split(/\s+/)
        .filter((w) => w.length > 2),
    mine = words(spaced),
    fits = (title) => {
      const t = new Set(words(title));
      return mine.filter((w) => t.has(w)).length >= Math.max(1, Math.ceil(mine.length / 2));
    };
  let url = "",
    about = "";
  try {
    if (i.cat === "book" && !i.img) {
      const r = await (
        await fetch(
          `https://openlibrary.org/search.json?title=${encodeURIComponent(i.name)}${i.by ? `&author=${encodeURIComponent(i.by)}` : ""}&limit=3&fields=title,cover_i`,
        )
      ).json();
      const d = (r.docs || []).find((x) => x.cover_i && fits(x.title));
      if (d) url = `https://covers.openlibrary.org/b/id/${d.cover_i}-M.jpg`;
    }
  } catch (e) {}
  // games and kits: the best page on the web, found by the server with no AI, and only if it names every word of the item
  if (!about && window.DK_PLATFORM?.lookup) {
    try {
      const w = await window.DK_PLATFORM.lookup(
        `${spaced} ${i.cat === "game" ? "game" : i.cat === "book" ? "book" : ""}`,
      );
      if (!w.none)
        about = `${w.snippet} (${w.site})`
          .replace(/&quot;/g, '"')
          .replace(/&#0?39;|&apos;/g, "'")
          .replace(/&amp;/g, "&");
    } catch (e) {}
  }
  const j = find();
  if (!j) return;
  j.looked = 1;
  if (url) j.img = url;
  if (about && !j.note) j.note = about;
  commit();
}
// a photo shrunk to fit inside max pixels, as a small JPEG kept with the family
async function shrinkPhoto(file, max) {
  const b = await createImageBitmap(file),
    k = Math.min(1, max / Math.max(b.width, b.height)),
    c = document.createElement("canvas");
  c.width = Math.round(b.width * k);
  c.height = Math.round(b.height * k);
  c.getContext("2d").drawImage(b, 0, 0, c.width, c.height);
  return c.toDataURL("image/jpeg", 0.7);
}
// the family's own photos of a thing (the box from several sides), kept small with it. When AI is on, the photos are read
// at once, for what the thing is, who it is for, what it teaches and which lessons it goes with
async function invPicture(id, files) {
  const F = [...files].slice(0, 6),
    thumbs = await Promise.all(F.map((f) => shrinkPhoto(f, 320))),
    i = (S.inv || []).find((x) => x.id === id);
  if (!i) return;
  i.imgs = [...(i.imgs || []), ...thumbs].slice(0, 6);
  i.img = i.imgs[0];
  commit();
  if (SAMPLE && IMGOK) invReadBox(id, F);
  else toast("Photos saved. Reading them to match more lessons uses AI credits");
}
async function invReadBox(id, files) {
  const find = () => (S.inv || []).find((x) => x.id === id);
  if (!find()) return;
  (ui.readingBox = ui.readingBox || {})[id] = 1;
  render();
  const prompt = `You help a parent in India who homeschools ${S.child || "their child"} (age ${S.age}). The photos show one thing they own, from different sides (a box, a book cover, a kit). Read everything printed on it.
Give: "name" (the real title or product name, as printed), "by" (maker, publisher or author, else ""), "kind" (e.g. board game, science kit, picture book), "ages" (the age on the box, like "8+", else ""), "note" (one plain sentence: what it is, how many play, what a child learns from it), "chapters" (keys of up to 4 lessons it truly helps with, from the list) and "concepts" (up to 3 ideas, only if they truly fit).
Never invent what you can't read; if unsure leave a field "".
Chapters (key = label):
${invContext()}
Reply with only JSON: {"name":"","by":"","kind":"","ages":"","note":"","chapters":[],"concepts":[]}`;
  try {
    const r = await SAMPLE.json(prompt, { modelTier: "quick", cache: false, images: files }),
      x = invClean(r || {}),
      i = find();
    if (i) {
      i.by = i.by || x.by;
      i.kind = i.kind || x.kind;
      i.ages = i.ages || x.ages;
      i.note = x.note || i.note;
      i.photoRead = 1;
      i.chapters = [...new Set([...(i.chapters || []), ...x.chapters])];
      i.concepts = [...new Set([...(i.concepts || []), ...x.concepts])];
      toast(
        x.chapters.length
          ? `Read the box: it goes with ${x.chapters.length} more lesson${x.chapters.length > 1 ? "s" : ""}`
          : "Read the box",
      );
    }
  } catch (e) {
    toast(aiError(e), 4500);
  }
  delete ui.readingBox[id];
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
    txt: `${i.board === "mine" ? "Your notes · " : BOARDS[i.board] ? BOARDS[i.board].split(" ")[0] + " · " : ""}${lvlOf(i)} · ${i.book.replace(/ · Class \d+$/, "").replace(/ \(Class \d+\)$/, "")}${/^\d+$/.test(i.n) ? ({ waldorf: " · Block ", mine: " · Lesson " }[i.board] || " · Ch ") + i.n : ""}`,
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
const bigIdeas = (u) => {
  const I = ideasOf(u);
  return I.sum || I.ideas.length
    ? `<section class="oneness"><span class="eyebrow">Big ideas</span>${I.sum ? `<p>${esc(I.sum)}</p>` : ""}<ul>${I.ideas.map((i) => `<li>${esc(i)}</li>`).join("")}</ul></section>`
    : "";
};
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
    R = relatedOf(u),
    sub = subjectsOf(u);
  let h = `<section class="card"><span class="eyebrow">Where this topic sits</span><div class="row">${T.length ? T.map((t) => `<span class="chip wrap">${esc(t.txt)}</span>`).join("") : `<span class="chip">Not in a board syllabus · DeepKids topic</span>`}${sub.length > 1 ? sub.map((s) => `<span class="chip ${subjClass(s)}"><span class="dotc"></span>${SUBJ[s]}</span>`).join("") : ""}</div>
    ${packed || !summaryOf(u) ? "" : `<span class="eyebrow" style="margin-top:4px">Summary</span><p>${esc(summaryOf(u))}</p>`}</section>`;
  h += bigIdeas(u);
  if (m === "books")
    h += `<section class="card r-you tint"><b class="subtitle">Lesson plans come with DeepKids Plus</b><p class="sm">Ready-made plans for each lesson, big questions, worksheets and games. Switch in App settings.</p></section>`;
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
      `<section class="card optcard ${o.id === pk ? "chosen" : ""}"><div class="sech"><b class="heading">${esc(o.name)}</b>${o.id === pk ? `<span class="pill completed">Chosen</span>` : o.placeholder ? `<span class="pill">Placeholder</span>` : o.gen ? `<span class="pill learning">Claude draft</span>` : ""}</div><p class="sm">${esc(o.idea)}</p>${o.parts ? `<ol class="dsteps">${o.parts.map((p) => `<li><span>${esc(p.label)}</span><b>${esc(p.title)}</b><i>${p.mins ? p.mins + " min" : Math.round(p.f * 100) + "%"}</i></li>`).join("")}</ol>` : `<p class="xs muted">${sessionsFor(u)} lesson days, step by step.</p>`}${o.id !== pk ? `<button class="btn sm line self-start" data-act="ppick" data-k="${u.k}" data-o="${o.id}">Use this plan</button>` : ""}</section>`;
  return `<p class="xs muted">Pick one way to teach this chapter. The plans you don't pick come back as games, refreshers and jokes on other days.</p>
   <h3>Full plans</h3>${O.full.map(card).join("")}
   <h3>Short plans · about 30 minutes</h3>${O.busy.map((o, i) => card(o, i + 3)).join("")}`;
}
// what a search is looking for: its words, without the little words of a question ("what do we use … for?"), which
// would otherwise match half of every lesson
const SEARCHSKIP = new Set(
  "what whats how why when where who which the and for are was were can could does did you your use used using with from this that these those into about have has not but its our out all any very".split(
    " ",
  ),
);
// "EscapeGravity" is two words; "dreams", "dreaming" and "dream" are one (the plural and -ing are dropped, and a word start finds the rest)
const stemWord = (w) => w.replace(/(ies|ing|es|s)$/, (m) => (w.length - m.length >= 4 ? "" : m));
const searchWords = (q) =>
  String(q)
    .replace(/([a-z])([A-Z])/g, "$1 $2")
    .toLowerCase()
    .split(/[^a-z0-9]+/)
    .filter((w) => w.length > 2 && !SEARCHSKIP.has(w))
    .map((w) => spellFix(stemWord(w)));
// the words our own content uses (stemmed), found once, so a slip of the keys still finds things
let _vocab = null;
function vocab() {
  const U = allUnits();
  if (_vocab?.U !== U) {
    const set = new Set();
    [...U.map(unitHay), ...strmItems().map((B) => `${B.name} ${B.idea || ""} ${B.need || ""}`.toLowerCase())].forEach(
      (t) => t.split(/[^a-z0-9]+/).forEach((w) => w.length > 3 && set.add(stemWord(w))),
    );
    _vocab = { U, set };
  }
  return _vocab.set;
}
// a slip of the keys: letters wrong, missing, extra or swapped (one slip, two in a word of 7 or more letters), same first letter
function nearWord(a, b, max) {
  if (a[0] !== b[0] || Math.abs(a.length - b.length) > max) return false;
  const D = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 1; j <= b.length; j++) D[0][j] = j;
  for (let i = 1; i <= a.length; i++)
    for (let j = 1; j <= b.length; j++) {
      D[i][j] = Math.min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1])
        D[i][j] = Math.min(D[i][j], D[i - 2][j - 2] + 1);
    }
  return D[a.length][b.length] <= max;
}
function spellFix(w) {
  if (w.length < 5 || vocab().has(w)) return w;
  for (const v of vocab()) if (nearWord(w, v, w.length >= 7 ? 2 : 1)) return v;
  return w;
}
// is the word in the text: 2 for the word itself or its plural, 1 when a longer word starts with it ("magnet" in "magnetic"; a
// short one is left out, or "kit" would find "kitchen"), 0 for not
const _wordRe = new Map();
function wordIn(hay, w) {
  if (!_wordRe.has(w)) {
    const e = w.replace(/[^\w\s]/g, "\\$&");
    _wordRe.set(w, [new RegExp(`\\b${e}(s|es|ed|ing)?\\b`), new RegExp("\\b" + e)]);
  }
  const [whole, start] = _wordRe.get(w);
  return whole.test(hay) ? 2 : w.length > 4 && start.test(hay) ? 1 : 0;
}
function unitHay(u) {
  const X = u.board === "unit" ? DATA.units?.[u.c?.unit] : null;
  return (
    u.title +
    " " +
    (u.c?.covers || "") +
    " " +
    (u.gen?.summary || "") +
    " " +
    [X?.topic, X?.subtopic, X?.summary?.text].join(" ")
  ).toLowerCase();
}
function topicHits(q, min = 1, max = 12) {
  q = q.trim().toLowerCase();
  if (!q) return [];
  const words = searchWords(q);
  const chapterBoards = ["ncert", "cambridge", "nios", "combined"];
  return allUnits()
    .filter((u) => !chapterBoards.includes(u.board) || (onBoardTrack() && boardsOn().includes(u.board)))
    .map((u) => {
      const hay = unitHay(u);
      let sc = hay.includes(q) ? 5 : 0;
      words.forEach((w) => {
        if (wordIn(hay, w)) sc++;
      });
      if (wordIn(u.title.toLowerCase(), q) === 2) sc += 5;
      // a word in the title says more than a word in the summary: "vinegar" finds the vinegar unit before one that only uses it
      const ti = u.title.toLowerCase();
      words.forEach((w) => {
        sc += [0, 4, 7][wordIn(ti, w)];
      });
      return { u, sc };
    })
    .filter((x) => x.sc >= min)
    .sort((a, b) => b.sc - a.sc)
    .filter((x, i, L) => x.sc >= L[0].sc / 3) // a word in passing is no match when others are about the thing itself
    .slice(0, max)
    .map((x) => x.u);
}
/* The rest of what DeepKids has on a word or a sentence: things to make (Streams), lens moments, games inside units and
   research papers. Searching a topic, or telling DeepKids "we played badminton", finds these next to the units. */
function contentMatches(text, n = 8) {
  const q = String(text || "")
      .trim()
      .toLowerCase(),
    words = q ? searchWords(q) : [];
  if (!words.length) return { streams: [], lens: [], games: [], papers: [], why: [], trivia: [], journeys: [], n: 0 };
  const score = (hay, strong = "") => {
    hay = hay.toLowerCase();
    let sc = hay.includes(q) ? 4 : 0;
    words.forEach((w) => {
      if (wordIn(hay, w)) sc++;
      if (strong && wordIn(strong.toLowerCase(), w)) sc += 4;
    });
    return sc;
  };
  const top = (L, f, g) =>
    L.map((x) => ({ x, s: score(f(x), g ? g(x) : "") }))
      .filter((r) => r.s > 0)
      .sort((a, b) => b.s - a.s)
      .slice(0, n)
      .map((r) => r.x);
  const lensRows = lensAll().flatMap((L) => L.moments.map((m, i) => ({ L, m, i })));
  const gameRows = Object.entries(DATA.units || {}).flatMap(([id, u]) => (u.games || []).map((g) => ({ id, u, g })));
  const out = {
    streams: top(
      strmItems().filter((B) => !triedOut("make:" + B.id)),
      (B) => [B.name, B.idea, B.about, (B.topics || []).join(" ")].join(" "),
      (B) => B.name,
    ),
    lens: top(
      lensRows.filter((r) => !triedOut(lensKey(r.L, r.m))),
      (r) => [r.L.name, (r.L.match || []).join(" "), (r.L.for || []).join(" "), r.m.t, r.m.see].join(" "),
      (r) => r.L.name + " " + (r.L.match || []).join(" "),
    ),
    games: top(
      gameRows,
      (r) => [r.g.t, r.u.title, r.u.topic].join(" "),
      (r) => r.g.t,
    ),
    papers: top(
      rsAll(),
      (p) => [p.title, p.blurb, (p.tags || []).join(" ")].join(" "),
      (p) => p.title + " " + (p.tags || []).join(" "),
    ),
    why: top(
      whyAll(),
      (x) => [x.q, x.c].join(" "),
      (x) => x.q,
    ),
    trivia: top(
      DATA.trivia || [],
      (P) => [P.name, P.about, (P.topics || []).join(" ")].join(" "),
      (P) => P.name,
    ),
    journeys: top(
      DATA.journeys || [],
      (J) => [J.name, J.about, (J.match || []).join(" ")].join(" "),
      (J) => J.name,
    ),
  };
  out.n = Object.values(out).reduce((a, L) => a + L.length, 0);
  return out;
}
// one result that is not a unit: its kind above, its name, and where it opens
const matchRow = (kind, title, act) =>
  `<div class="findrow"><button class="plain trow mrow" ${act}><span style="min-width:0;flex:1;overflow-wrap:anywhere"><span class="xs muted">${kind}</span><br><b>${esc(title)}</b></span>${icon("next")}</button></div>`;
// what else DeepKids has on a topic, as [key, group name, rows]
function contentGroups(M) {
  return [
    [
      "streams",
      "Streams",
      M.streams.map((B) =>
        matchRow(`${esc(strmOf(B).name)} · Level ${B.level}`, B.name, `data-act="strmopen" data-id="${esc(B.id)}"`),
      ),
    ],
    [
      "lens",
      "Lens",
      M.lens.map((r) =>
        matchRow(
          `Learn through ${esc(r.L.name.toLowerCase())}`,
          r.m.t,
          `data-act="lens" data-k="${r.L.k}" data-m="${r.i}"`,
        ),
      ),
    ],
    [
      "why",
      "Why questions",
      M.why.map((x) => matchRow(esc(DATA.units[x.u]?.title || ""), x.q, `data-act="why" data-n="${x.n}"`)),
    ],
    [
      "games",
      "Games",
      M.games.map((r) =>
        matchRow(
          `From ${esc(r.u.title)} · ${uwLvl(r.id)}`,
          r.g.t,
          `data-act="${r.g.quick ? "qgame" : "gameopen"}" data-u="${esc(r.id)}" data-g="${esc(r.g.id)}"`,
        ),
      ),
    ],
    [
      "trivia",
      "Trivia",
      M.trivia.map((P) =>
        matchRow(
          "A round of questions",
          P.name,
          `data-act="trivgo" data-k="${esc(P.k)}" data-l="${S.levels?.sci || 3}"`,
        ),
      ),
    ],
    [
      "journeys",
      "Journeys",
      M.journeys.map((J) =>
        matchRow(`${J.sessions.length} sessions, one after another`, J.name, `data-act="jnygo" data-k="${esc(J.id)}"`),
      ),
    ],
    [
      "papers",
      "Research papers",
      M.papers.map((p) => matchRow("Told for children", p.title, `data-act="paper" data-p="${esc(p.id)}"`)),
    ],
  ];
}
// lessons by how they sit with the child's own level in that subject, as [key, group name, lessons]; the nearest level first
const atOwn = (u) => u.level - (bandAt(u.board, levelOf(u.subj))?.item ?? levelOf(u.subj));
function levelGroups(U) {
  const by = (f) => U.filter((u) => f(atOwn(u))).sort((a, b) => Math.abs(atOwn(a)) - Math.abs(atOwn(b)));
  return [
    ["own", `${esc(S.child || "Your child")}'s level`, by((d) => !d)],
    ["high", "Higher level", by((d) => d > 0)],
    ["low", "Lower level", by((d) => d < 0)],
  ];
}
// the groups that have something in them, each folding; the first one starts open, and a long one shows its first six
const hitFolds = (id, G) => {
  const long = (k, L) =>
      L.length > 8 ? [...L.slice(0, 6), fold(`${id}-${k}-more`, "Show more", L.length - 6, L.slice(6).join(""))] : L,
    H = G.filter(([, , L]) => L.length)
      .map(([k, name, L], i) => fold(`${id}-${k}`, name, L.length, long(k, L).join(""), !i))
      .join("");
  return H && `<div class="hits">${H}</div>`;
};
/* The one answer to anything a family types or tells us (the search bars, an interest, something they did, an item for the
   HomeShelf): the units, then streams, lens, games and papers that match, and for what has no perfect match the web, IAm
   and the ways to get a lesson written. Every place that takes such text calls this. o.units false: no unit rows (the
   caller shows its own); o.ai false: no web or AI offer. */
// a question that wants an answer ("What is god", "why is the sky blue") rather than a topic to study
const isQuestion = (q) =>
  /\?\s*$/.test(q) ||
  (/^(what|why|how|who|whom|whose|when|where|which|is|are|am|was|were|can|could|does|do|did|should|will|would)\b/i.test(
    q.trim(),
  ) &&
    q.trim().split(/\s+/).length >= 3);
function matchPanel(q, o = {}) {
  q = String(q || "").trim();
  if (!q) return "";
  const hits = (U) =>
    (U.length && !U.some((u) => atOwn(u) === 0)
      ? `<p class="xs muted">Nothing on this at ${esc(S.child || "your child")}'s own level yet. The other levels have it.</p>`
      : "") +
    hitFolds("hits|" + q, [
      ["live", "Written for you", liveHits(q).map(liveRow)],
      ...levelGroups(U).map(([k, name, L]) => [k, name, L.map(findRow)]),
      ...contentGroups(contentMatches(q)),
    ]);
  // a question: the web and IAm answer it first, then the units that may help. A topic: our content first, then the fall-backs.
  if (o.ai !== false && isQuestion(q)) {
    const G = hits(topicHits(q, 5, 40));
    return liveCard(q, false, true) + (G ? `<b class="sm muted">Lessons and more that may help</b>${G}` : "");
  }
  const G = hits(o.units === false ? [] : topicHits(q, 1, 40));
  return G + (o.ai === false ? "" : liveCard(q, !!G));
}
// under a box where something was typed in: what DeepKids has on it (ui.mq says where it was typed)
const matchAfter = (kind) =>
  ui.mq?.k === kind ? `<section class="sec matchafter">${matchPanel(ui.mq.q)}</section>` : "";
// `tools`: buttons under it, in the same card
function topicRow(u, tools = "") {
  const st = statusOf(u.k),
    end = (tools && st === "none" ? "" : pillS(st)) + "</button>" + tools + "</div>";
  if (u.board === "combined") {
    const B = (u.c?.boards || []).map((x) => `${BNAME[x.b] || x.b} ${x.ref}`).join(", ");
    return `<div class="topic ${subjClass(u.subj)}"><button class="plain trow" data-act="chapter" data-k="${u.k}"><span class="no">✦</span><span style="min-width:0;flex:1;overflow-wrap:anywhere"><b>${esc(u.title)}</b><br><span class="xs muted">${SUBJ[u.subj]} · ${lvlOf(u)} · Covers ${esc(B || u.c?.topic || "")}</span></span>${end}`;
  }
  const T = tagsOf(u)[0];
  return `<div class="topic ${subjClass(u.subj)}"><button class="plain trow" data-act="chapter" data-k="${u.k}"><span class="no">${/^\d+$/.test(u.n) ? u.n : esc((u.title || "?")[0])}</span><span style="min-width:0;flex:1"><b>${esc(u.title)}</b><br><span class="xs muted">${SUBJ[u.subj]} · ${u.board === "gen" ? "DeepKids topic" + (u.gen.reviewed ? "" : " · not yet reviewed") : esc(T?.txt || u.book)}</span></span>${end}`;
}
// the family chose to do this unit on this day: it goes in front of that day's other lessons, which move later the same day
function chooseDay(s, k, date) {
  planLesson(s, k);
  unitsWith(k)
    .reverse()
    .forEach((x) => qPlace(s, x, "soon"));
  S.now = { ...(S.now || {}), [date]: [...new Set([...(S.now?.[date] || []), k])] };
  commit();
}
// a search result with what a parent can do with it: do it now, tomorrow, or later in the plan
function findRow(u) {
  const a = (act) => `data-act="${act}" data-k="${esc(u.k)}" data-s="${u.subj}"`;
  const tools = `<div class="row"><button class="btn xs accent" ${a("fnow")}>Do it now</button><button class="btn xs soft" ${a("fmorrow")}>Tomorrow</button><button class="btn xs soft" ${a("fqueue")}>Later</button></div>`;
  return `<div class="findrow">${topicRow(u, tools)}</div>`;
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
    toast("Thank you. DeepKids will write, review and send the full lesson within 48 hours", 4500);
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
// a search box shows Clear while its results are up and the box is empty or still holds what was searched for
const findIsClear = (q, id) => {
  const v = (document.getElementById(id)?.value ?? q ?? "").trim();
  return !!(q || "").trim() && (!v || v === q.trim());
};
// takes the results and the typed words away together
function clearFind(key, id) {
  ui[key] = "";
  render();
  const i = document.getElementById(id);
  if (i) i.value = "";
}
function findBoxTyped(i) {
  const b = i.parentElement.querySelector("button[data-act]"),
    q = i.id === "fq" ? ui.fq : ui.libq;
  if (b) b.textContent = findIsClear(q, i.id) ? "Clear" : i.id === "fq" ? "Find" : "Search";
}
// a topic searched for on Today: shown, and recorded if nothing matched
function findTopic(q) {
  ui.fq = q;
  render();
  noteGap(q);
  searchInterest(q);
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
        `<section class="card r-you tint"><b class="heading">Your lesson on “${esc(r.topic)}” is ready</b><p class="sm">DeepKids wrote it for you.</p><div class="row"><button class="btn sm accent" data-act="fready" data-id="${esc(r.id)}" data-t="${esc(r.topic)}" data-k="unit|${esc(r.unit_id)}">Open it</button><button class="btn sm soft" data-act="fseen" data-id="${esc(r.id)}">Later</button></div></section>`,
    )
    .join("");
}
function topicsTab() {
  const q = ui.libq || "",
    gen = SHARED.topics
      .slice()
      .sort((a, b) => (b.createdAt || 0) - (a.createdAt || 0))
      .slice(0, 8);
  if (q) return `<section class="sec">${matchPanel(q)}</section>`;
  const going = !ui.btopic && carryOnLesson(); // an opened topic has the screen to itself
  let h = `${going ? `<section class="sec"><h2>Carry on</h2>${bigCard(going, SUBJ[going.subj])}</section>` : ""}${ui.btopic ? "" : becauseLikes()}<section class="sec">`;
  const track = ui.btrack || (onDkTrack() ? "dk" : "board"),
    trackSeg = `<div class="pick t"><span class="pickl">Track</span><div class="seg">${[
      ["dk", "DeepKids track"],
      ["board", "Board track"],
    ]
      .map(([k, n]) => `<button aria-pressed="${track === k}" data-act="btrack" data-v="${k}">${n}</button>`)
      .join("")}</div></div>`,
    // one bar says what is being shown; the filter icon opens every choice in one panel
    browse = (c) =>
      `<div class="libwide"><h2>${track === "dk" ? "Browse by topic" : "Browse the books"}</h2><button class="libfilt" data-act="lfilt" aria-expanded="${!!ui.libfilt}">${icon("filter")}<span class="libfiltt"><b>${track === "dk" ? "DeepKids" : "Board"} track</b><span class="sm muted">${c.sum.map(esc).join(" · ")}</span></span><span class="sm muted">${c.count}</span></button><div class="libpanel${ui.libfilt ? " open" : ""}">${trackSeg}${c.ctl}<button class="btn sm self-end libdone" data-act="lfilt">Done</button></div><div class="libbody">${c.body}</div>${libPeek()}</div>`;
  if (track === "dk") {
    h += browse(dkTrackBrowse());
    if (gen.length)
      h += `<div class="sech"><h3 class="heading">Explored by families</h3></div>${gen.map((g) => topicRow(genUnit(g))).join("")}`;
    return h + `</section>`;
  }
  const BT = ["ncert", "cambridge", "nios", ...(S.board === "waldorf" ? ["waldorf"] : [])], // Waldorf only for a family on it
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
    lvName = (l) => (l ? lvlOf({ board: B, level: l }) : "");
  const ctl = `${pickRow("b", "Board", BT.map((b) => `<button class="chip" aria-pressed="${B === b}" data-act="bb" data-b="${b}">${BNAME[b]}</button>`).join(""))}
   ${subjs.length > 1 ? pickRow("s", "Subject", subjs.map((s) => `<button class="chip" aria-pressed="${sj === s}" data-act="bs" data-s="${s}">${SUBJ[s]}</button>`).join("")) : ""}
   ${levels.length > 1 ? pickRow("c", B === "cambridge" ? "Stage" : B === "nios" ? "Level" : "Class", levels.map((l) => `<button class="chip" aria-pressed="${lv === l}" data-act="bl" data-l="${l}">${lvName(l)}</button>`).join("")) : ""}`,
    sum = [BNAME[B], SUBJ[sj], lvName(lv)].filter(Boolean),
    body = `<p class="xs muted">${units.length} ${B === "cambridge" ? "units" : B === "nios" ? "lessons" : B === "waldorf" ? "blocks" : "chapters"}${units.filter((u) => u.c?.p).length ? ` · ${units.filter((u) => u.c?.p).length} with full day plans` : ""}${units[0] ? " · " + esc(units[0].book) : ""}</p>
<div class="libgrid">${units.map((u) => topicRow(u).replace("</b><br>", `</b>${u.c?.p ? ` <span class="pill completed" style="font-size:var(--fs-small)">${u.c.p.days.length} parts</span>` : ""}<br>`)).join("")}</div>${units.length ? "" : `<p class="note">${(DATA.notes[B] || {})[sj + "|" + lv] || (B === "ncert" ? DATA.notes.ncert[sj + "|" + lv] : "") || "Nothing here yet."}</p>`}`;
  return h + browse({ ctl, sum, count: "", body }) + `</section>`;
}
/* with room to spare, a tap on a lesson in the Library shows what is in it beside the list; Open goes in */
const PEEKMQ = matchMedia("(min-width: 1200px)");
function libPeek() {
  const I = PEEKMQ.matches && DATA.units?.[ui.peek];
  if (!I || !unitBy("unit|" + ui.peek)) return "";
  const k = "unit|" + I.id,
    u = unitBy(k),
    s = u.subj,
    n = sessionsFor(u),
    P = I.parts || [],
    main = fxTabOrder(
      I,
      P.map(([id, title, kind]) => ({ id, title, kind })),
      "main",
    ).map((i) => P[i]),
    need = [...new Set(main.flatMap((p) => (p[9] || []).map(([it]) => shopName(it || "").split(/[.;] /)[0])))].filter(
      Boolean,
    ),
    pre = (I.links?.pre || []).map((id) => DATA.units[id]).filter(Boolean),
    inPlan = plannedUnits(s).some((x) => x.k === k);
  return `<aside class="libpeek ${subjClass(s)}"><button class="iconbtn peekx" data-act="peek" aria-label="Close">${icon("close")}</button>${coverPic(u)}<h3>${esc(I.title)}</h3><div class="ltags"><span class="stag soft">${lvlOf(u)}</span><span class="stag soft">${n} session${n === 1 ? "" : "s"}</span><span class="stag soft">${main.length} parts</span></div><p class="sm">${esc(I.summary?.text || "")}</p><div class="row"><button class="btn sm" data-act="fxopen" data-u="${esc(I.id)}">Open</button>${inPlan ? `<span class="xs muted">✓ In the plan</span>` : `<button class="btn line sm" data-act="fxq" data-s="${s}" data-k="${esc(k)}" data-front="1">Add to plan</button>`}</div>
   <h4>The path</h4><ol>${main.map((p) => `<li style="--kc:${fxKC(p[2])[2]}"><span>${esc(p[1])}</span><em>${p[3]} min</em></li>`).join("")}</ol>
   ${need.length ? `<h4>You will need</h4><p class="sm">${need.slice(0, 10).map(esc).join(" · ")}${need.length > 10 ? ` and ${need.length - 10} more` : ""}</p>` : ""}
   ${pre.length ? `<h4>Comes after</h4>${pre.map((x) => `<button class="link sm" data-act="peek" data-u="${esc(x.id)}">${esc(x.title)}</button>`).join("")}` : ""}</aside>`;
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
       return `<div class="taskrow ${subjClass(u.subj)}"><span class="unit" style="all:unset"><span class="no">${/^\d+$/.test(u.n) ? u.n : i + 1}</span></span><div><b class="subtitle">${esc(u.title)}</b><p class="xs muted">${statusOf(u.k) === "learning" ? `Started · ${lessonPos(u, done(u.k), sessionsFor(u))}` : `${sessionsFor(u)} lesson days`}${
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
    notFable = U.filter((x) => x.nf).sort((a, b) => a.title.localeCompare(b.title)),
    byClass = [1, 2, 3, 4, 5].map((c) => [
      c,
      U.filter((x) => !x.nf && +x.id.match(/\.L(\d)$/)?.[1] === c).sort((a, b) => a.title.localeCompare(b.title)),
    ]);
  return `<section class="sec pagetop"><h1>New units to check</h1><p class="sm muted">${U.length} units added lately. Tap one to open it and read every part. Nothing here changes the Library.</p><p class="xs"><button class="link" data-tab="library">Back to the Library</button></p></section>${
    notFable.length
      ? `<section class="fxnew"><h3 class="fxsh">Not written by Fable · ${notFable.length} unit${notFable.length === 1 ? "" : "s"}</h3><p class="sm muted">Written by another writer (Sonnet or Duet), then reviewed and fact-checked. Read these first.</p>${fxUnitBtns(notFable)}</section>`
      : ""
  }${byClass
    .filter(([, L]) => L.length)
    .map(
      ([c, L]) =>
        `<section class="fxnew"><h3 class="fxsh">Level ${c} · ${L.length} unit${L.length === 1 ? "" : "s"}</h3>${fxUnitBtns(L)}</section>`,
    )
    .join("")}`;
}
function viewLibrary() {
  const t = ui.lt || "topics",
    inv = S.inv || [];
  let h = `<section class="sec pagetop"><h1>Library</h1><div class="row nowrap libfind"><input class="inp" id="tq" placeholder="Search any topic" value="${esc(ui.libq || "")}" maxlength="80"><button class="btn sm" data-act="tfind">${findIsClear(ui.libq || "", "tq") ? "Clear" : "Search"}</button></div>
   <div class="chipseg">${LIBT.map(([k, n]) => `<button class="chip" aria-pressed="${t === k}" data-act="lt" data-t="${k}">${n}</button>`).join("")}</div></section>`;
  if (t === "topics") h += topicsTab();
  if (t === "liked") h += likedTab();
  if (t === "disliked") h += dislikedTab();
  if (t === "lens") h += lensList();
  if (t === "why") h += whyList();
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
    const use = shelfUse(),
      cat = CATS[ui.invCat] ? ui.invCat : "book";
    h += `<section class="sec"><div class="card"><h3 class="heading">What you have at home</h3><p class="sm muted">Books, games and things you own. We match them to the lessons in your plan, so you can see which lesson uses what.</p>
     <input class="inp" id="invName" maxlength="60" placeholder="Name, for example Ludo or The Blue Umbrella"><div class="row chips">${Object.entries(
       CATS,
     )
       .map(
         ([k, n]) => `<button class="chip" aria-pressed="${cat === k}" data-act="invcat" data-c="${k}">${n}</button>`,
       )
       .join("")}</div><button class="btn self-start" data-act="invnew">Add</button></div>
     ${inv.length ? `<div class="shelfgrid">${inv.map((i) => shelfThing(i, use)).join("")}</div>` : `<p class="note">Nothing added yet. Add the first thing above.</p>`}
     ${kw.size ? `<div class="card r-you tint"><span class="eyebrow">From your lesson prep</span><p class="sm">You gathered these for lessons. Add them to your home shelf?</p><div class="row">${[...kw].map((k) => `<button class="chip" data-act="invadd" data-n="${esc(k)}" data-c="equipment">${icon("plus")}${esc(k)}</button>`).join("")}</div></div>` : ""}
     <details class="card"><summary class="link pointer">Add a whole list at once</summary>${invCard()}</details></section>`;
  }
  if (t === "suggest") {
    const have = new Set(inv.map((i) => i.name.toLowerCase()));
    h += `${shelfTab()}<section class="sec"><div class="sech"><h3>Games, kits and more books</h3></div><p class="sm muted">For ages 6 to 10, to go with the lessons. Links go to the shop or maker; check the price there.</p>${Object.keys(
      CATS,
    )
      .map((c) => {
        const L = LIB.suggest.filter((x) => x[0] === c);
        return L.length
          ? `<div class="sech"><h3 class="heading">${CATS[c]}</h3></div><div class="grid2">${L.map(([cat, n, by, why, url]) => `<div class="libcard"><span class="eyebrow">${esc(by)}</span><b>${esc(n)}</b><p class="sm">${esc(why)}</p><div class="row"><a class="btn xs line" href="${esc(url)}" target="_blank" rel="noopener">See it ↗</a>${have.has(n.toLowerCase()) ? `<span class="pill completed">We have it</span>` : `<button class="btn xs soft" data-act="invadd" data-n="${esc(n)}" data-c="${cat}">We have it</button>`}</div></div>`).join("")}</div>`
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
          `<div class="sech"><h3 class="heading">${n}</h3></div><div class="card" style="gap:0">${LIB.read[k].map(([ti, d, u]) => `<a class="res" href="${esc(u)}" target="_blank" rel="noopener"><b class="subtitle">${esc(ti)} ↗</b><span class="sm muted">${esc(d)}</span></a>`).join("")}</div>`,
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
          `<div class="sech"><h3 class="heading">${n}</h3></div><div class="grid2">${LIB.watch[k].map(([ti, d, u]) => `<a class="libcard" href="${esc(u)}" target="_blank" rel="noopener">${icon("play")}<b>${esc(ti)}</b><span class="sm">${esc(d)}</span></a>`).join("")}</div>`,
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
    toast("Added to tomorrow's plan." + unitsWithSay(k));
  },
  fqueue(b, e, a, k) {
    qPut("les", b.dataset.s, "les:" + k, "last");
    sfx("ok");
    toast("Added to the plan, after what is already in it." + unitsWithSay(k));
  },
  pin(b, e, a, k) {
    const s = b.dataset.s;
    S.next = { ...(S.next || {}), [s]: [k, ...((S.next || {})[s] || []).filter((x) => x !== k)] };
    toast("That's up next");
    sheet.close();
    smallWin();
    commit();
  },
  ppick(b, e, a, k) {
    S.planPick = { ...(S.planPick || {}), [k]: { full: b.dataset.o } };
    sfx("ok");
    toast("Plan chosen");
    commit();
  },
  tfind(b, e, a, k) {
    if (findIsClear(ui.libq, "tq")) return clearFind("libq", "tq");
    ui.libq = document.getElementById("tq")?.value || "";
    ui.lt = "topics";
    sfx("tap");
    render();
    noteGap(ui.libq);
    searchInterest(ui.libq);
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
  btall() {
    ui.btall = !ui.btall;
    sfx("tap");
    render();
  },
  peek(b) {
    ui.peek = b.dataset.u;
    sfx("tap");
    render();
  },
  btopic(b) {
    navPush();
    ui.peek = null;
    ui.btopic = b.dataset.t;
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
  invpicdel(b, e, a, k) {
    const i = (S.inv || []).find((x) => x.id === b.dataset.i);
    if (!i?.imgs) return;
    i.imgs = i.imgs.filter((m, n) => n !== +b.dataset.n);
    i.img = i.imgs[0] || "";
    sfx("flip");
    commit();
  },
  invdel(b, e, a, k) {
    S.inv = (S.inv || []).filter((i) => i.id !== b.dataset.i);
    sfx("flip");
    toast("Taken off the shelf");
    commit();
  },
});
