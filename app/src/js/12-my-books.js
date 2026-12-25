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
// while a book is being turned into lessons: what is being written, and what comes after it
function mbProgress(b) {
  const P = ui.mbPlan;
  if (P?.id !== b.id) return "";
  return `<p class="sm note">Writing now: <b>${esc(P.titles[P.at])}</b>. Each lesson takes about a minute. The ones that are ready open above. You can leave this page: it keeps going.</p>${
    P.titles.length > P.at + 1
      ? `<p class="xs muted">Next: ${P.titles
          .slice(P.at + 1)
          .map(esc)
          .join(" · ")}</p>`
      : ""
  }`;
}
// the family's material added to a DeepKids unit as one more part, for this family only
const mbForUnit = (unitId) => (S.mine?.books || []).filter((b) => b.text && (b.units || []).includes(unitId));
// its cards: the summary and key points when there are some, the words themselves, then the quiz when there is one
function mbCards(b) {
  const o = b.out || {},
    eb = `<span class="fxeb">📎 From your material · ${esc(b.title)}</span>`,
    card = (h, body, say) => [`<div class="fxtxt">${eb}<h2>${esc(h)}</h2>${body}</div>`, say];
  const C = [];
  if (o.summary)
    C.push(
      card(
        "In short",
        `<p>${esc(o.summary)}</p>${(o.points || []).length ? `<ul>${o.points.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>` : ""}`,
        o.summary,
      ),
    );
  const paras = b.text.split(/\n{2,}/).filter((p) => p.trim()),
    chunks = [];
  paras.forEach((p) =>
    chunks.length && chunks[chunks.length - 1].length + p.length < 700
      ? (chunks[chunks.length - 1] += "\n\n" + p)
      : chunks.push(p),
  );
  chunks.slice(0, 6).forEach((c, i) =>
    C.push(
      card(
        i ? "Your material, continued" : "Your material",
        c
          .split(/\n+/)
          .map((p) => `<p>${esc(p)}</p>`)
          .join(""),
        c,
      ),
    ),
  );
  if ((o.quiz || []).length)
    C.push(
      card(
        "Check yourself",
        `<ol>${o.quiz.map((x) => `<li>${esc(x.q)}</li>`).join("")}</ol>`,
        o.quiz.map((x) => x.q).join(" "),
      ),
    );
  return C;
}
// the DeepKids units that match a piece of material, to add it to
const mbUnitHits = (b) =>
  topicHits([b.title, ...(b.topics || [])].join(" "), 1, 12)
    .filter((u) => u.k.startsWith("unit|"))
    .slice(0, 5);
function mbAttachHtml(b) {
  if (!b.text) return "";
  const U = mbUnitHits(b);
  return U.length
    ? fold(
        "mb-" + b.id + "-attach",
        "Add it to a unit",
        U.length,
        `<p class="xs muted">It becomes one more part at the end of that unit, for your family only. You can take it out again.</p>${U.map(
          (u) => {
            const id = u.k.slice(5),
              on = (b.units || []).includes(id);
            return `<div class="lrow"><button class="plain" data-act="mbunit" data-k="${esc(u.k)}"><b>${esc(chT(u))}</b></button><button class="btn xs ${on ? "" : "soft"}" data-act="mbattach" data-id="${esc(b.id)}" data-u="${esc(id)}">${on ? "✓ Added · take out" : "Add as a part"}</button></div>`;
          },
        ).join("")}`,
      )
    : "";
}
function myBooksAttach(id, unitId) {
  const b = mbBook(id);
  if (!b) return;
  const on = (b.units || []).includes(unitId);
  b.units = on ? b.units.filter((x) => x !== unitId) : [...(b.units || []), unitId];
  FXALL = []; // a unit open behind this draws its parts again
  sfx("ok");
  toast(on ? "Taken out of the unit" : "Added to the unit as a part. Open the unit to see it.");
  mbSaved();
}
// one thing the family added: what can be done with it, what was made, the lessons made from it, and what DeepKids has that matches it
function mbCard(b) {
  const o = b.out || {},
    id = "mb-" + b.id,
    busy = ui.mbBusyId === b.id && ui.mbBusy,
    done = (k) => (k === "lessons" ? b.lessons?.length : o[k]);
  return `<section class="card mbcard ${subjClass(b.subj)}"><div class="mbhead"><h3>${esc(b.title)}</h3><span class="pill">${SUBJ[b.subj]} · ${lvlWord()} ${b.level}</span></div>
      ${b.err ? `<p class="sm note">${esc(b.err)}</p>` : ""}
      ${busy ? `<div class="mbusy" role="status"><span><i></i><i></i><i></i></span>${esc(ui.mbBusy)}<small>This can take a minute. You can leave this page; it keeps going.</small></div>` : ""}
      ${
        b.text
          ? `<div class="row chips">${["summary", "quiz", "fix", "lessons"]
              .map(
                (k) =>
                  `<button class="chip" data-act="mbdo" data-id="${esc(b.id)}" data-do="${k}" ${ui.mbBusy ? "disabled" : ""}>${done(k) ? "✓ " : ""}${MB_DO[k]}</button>`,
              )
              .join("")}</div>`
          : ""
      }
      ${
        o.summary
          ? fold(
              id + "-summary",
              "Summary",
              null,
              `<p class="sm">${esc(o.summary)}</p>${(o.points || []).length ? `<ul class="sm">${o.points.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>` : ""}`,
            )
          : ""
      }
      ${(o.quiz || []).length ? fold(id + "-quiz", "Quiz", o.quiz.length, o.quiz.map((x, i) => `<p class="sm"><b>${i + 1}. ${esc(x.q)}</b><br><span class="muted">${esc(x.a)}</span></p>`).join("")) : ""}
      ${
        Array.isArray(o.fix)
          ? fold(
              id + "-fix",
              "Mistakes",
              o.fix.length || "none",
              o.fix.length
                ? o.fix
                    .map(
                      (x) =>
                        `<p class="sm">✗ ${esc(x.said)}<br>✓ <b>${esc(x.right)}</b><br><span class="muted">${esc(x.why)}</span></p>`,
                    )
                    .join("")
                : `<p class="sm">Nothing wrong found.</p>`,
            )
          : ""
      }
      ${
        (b.lessons || []).length
          ? fold(
              id + "-lessons",
              "Lessons made",
              b.lessons.length,
              b.lessons
                .map(
                  (u) =>
                    `<div class="lrow"><button class="plain" data-act="chapter" data-k="${esc(u.k)}"><b>${esc(u.title)}</b><br>${(u.c.with || []).length ? `<span class="xs">Goes with: ${u.c.with.map((k) => esc(chT(unitByK(k)) || k)).join(", ")}</span><br>` : ""}<span class="xs muted">${u.c.p.days.length} day${u.c.p.days.length === 1 ? "" : "s"} · ${u.c.p.check.length} questions</span></button>${
                      (S.extra?.[u.subj] || []).includes(u.k)
                        ? `<span class="xs">✓ In the plan</span>`
                        : `<button class="btn soft sm" data-act="mbplan" data-k="${esc(u.k)}">＋ Plan</button>`
                    }</div>`,
                )
                .join(""),
              true, // the lessons are what was asked for: open until the family closes them
            )
          : ""
      }
      ${
        b.files?.length
          ? `<div class="row chips">${b.files.map((f) => `<a class="chip" href="/_blob/${esc(f.id)}" target="_blank" rel="noopener">📄 ${esc(f.name)}</a>`).join("")}</div>`
          : ""
      }
      ${!b.text && b.files?.length && !busy ? (SAMPLE ? `<button class="btn soft sm self-start" data-act="mbread" data-id="${esc(b.id)}">Read it with AI</button>` : `<p class="xs muted">Kept here to open any time. With AI credits, DeepKids can also read it and make a summary, a quiz or lessons.</p>`) : ""}
      ${mbProgress(b)}
      ${mbAttachHtml(b)}
      ${thingMatches(id + "-match", [b.title, ...(b.topics || [])].join(" "))}
      <button class="link xs self-start" data-act="mbdel" data-id="${esc(b.id)}">Remove this</button></section>`;
}
function myBooksTab() {
  const B = S.mine?.books || [],
    f = ui.mbFiles || [],
    subj = ui.mbSubj || S.subjects[0] || "sci";
  const form = `<section class="card r-you tint"><span class="eyebrow">Add your notes or study material</span>
    <p class="sm">Your own notes, a study guide, a workbook chapter: a PDF (up to 10 MB) or photos of the pages. It is kept here to open any time. With AI credits, DeepKids also reads it, puts each part with the matching lesson in your plan, and makes steps, words to know, a worksheet and questions from it. The questions join Quick quiz and the refresher. Books and games you own go under HomeShelf.</p>
    <label class="btn soft sm" style="cursor:pointer;justify-self:start">${icon("plus")}Choose a PDF or photos<input type="file" id="mbFile" accept=".pdf,application/pdf,image/*" multiple hidden></label>
    ${
      f.length
        ? `<p class="xs">${f.map((x) => esc(x.name)).join(", ")}</p>
    <div class="field"><label for="mbTitle">What is it called?</label><input class="inp" id="mbTitle" maxlength="80" value="${esc(ui.mbTitle || f[0].name.replace(/\.[a-z]+$/i, ""))}"></div>
    <div class="fgrid"><div class="field"><label for="mbSubj">Subject</label><select class="inp" id="mbSubj">${S.subjects
      .map((s) => `<option value="${s}" ${s === subj ? "selected" : ""}>${SUBJ[s]}</option>`)
      .join("")}</select></div>
    <div class="field"><label for="mbLevel">Class</label><select class="inp" id="mbLevel">${[1, 2, 3, 4, 5]
      .map((l) => `<option value="${l}" ${l === (S.levels?.[subj] || 3) ? "selected" : ""}>${lvlWord()} ${l}</option>`)
      .join("")}</select></div></div>
    <div class="field"><label>What would you like to do with it?</label><div class="row chips">${Object.entries(MB_DO)
      .map(
        ([k, n]) =>
          `<button class="chip" aria-pressed="${(ui.mbDo || "keep") === k}" data-act="mbpick" data-do="${k}">${n}</button>`,
      )
      .join(
        "",
      )}</div><p class="xs muted">Choose nothing and it is only kept. You can do any of these later, from its card. Either way we find the units, streams and more that match it.</p></div>
    <button class="btn" data-act="mbmake" ${ui.mbBusy ? "disabled" : ""}>${ui.mbBusy ? esc(ui.mbBusy) : "Add it"}</button>`
        : ""
    }</section>`;
  const list = B.length
    ? B.map(mbCard).join("")
    : `<p class="note">Nothing here yet. Add notes you've written, a study guide or a workbook chapter.</p>`;
  return `<section class="sec">${form}${list}</section>`;
}
// a phone's file picker often gives a PDF with no type, so the name counts too
const isPdf = (f) => f.type === "application/pdf";
// some phones' file pickers (Drive, Files) give no type: read it from the file's ending, and say it on the file
const MB_TYPES = {
  pdf: "application/pdf",
  jpg: "image/jpeg",
  jpeg: "image/jpeg",
  png: "image/png",
  webp: "image/webp",
  heic: "image/heic",
  gif: "image/gif",
};
const mbTyped = (f) =>
  f.type ? f : new File([f], f.name, { type: MB_TYPES[f.name.split(".").pop().toLowerCase()] || "" });
// the phone may close the page while its file picker is open: say so, since the chosen file is then gone
function pickerLost() {
  const at = +sessionStorage.getItem("dk-picking");
  sessionStorage.removeItem("dk-picking");
  if (at && Date.now() - at < 300000)
    toast("The phone closed DeepKids while you were choosing the file. Close other apps and try once more.", 9000);
}
function onMyBookFiles(input) {
  if (!input.files.length) return;
  sessionStorage.removeItem("dk-picking");
  const files = [...input.files].map(mbTyped);
  input.value = ""; // choosing the same file again must still count as a change
  ui.mbFiles = files.filter((f) => isPdf(f) || f.type.startsWith("image/"));
  if (files.length && !ui.mbFiles.length) toast("DeepKids reads PDFs and photos of pages. Choose one of those.", 6000);
  const big = ui.mbFiles.find((f) => isPdf(f) && f.size > MB_MAX_PDF);
  if (big) {
    ui.mbFiles = ui.mbFiles.filter((f) => f !== big);
    toast(`${big.name} is over 10 MB. Add one chapter at a time, or compress it first.`, 6000);
  }
  ui.mbTitle = "";
  if (ui.mbFiles.length) toast(`Added ${ui.mbFiles.map((f) => f.name).join(", ")}`);
  render();
  // the form is below the button that was tapped: bring it, and the button that starts the reading, into view
  document.querySelector('[data-act="mbmake"]')?.scrollIntoView({ block: "center" });
}
// the AI's answer is sometimes not readable (code invalid_json): ask once more before giving up. Any other refusal
// (plan, consent, credits) is final.
const mbSoft = (e) => !e?.code || e.code === "invalid_json" || e.code === "unavailable" || e.code === "refused";
const mbAsk = (prompt, opts) =>
  SAMPLE.json(prompt, opts).catch((e) => (mbSoft(e) ? SAMPLE.json(prompt, opts) : Promise.reject(e)));
// What a family can do with what it uploads. Choosing nothing only keeps it: it is always matched to units, streams, lens and
// more (thingMatches), and any of these can be done later, from its card.
const MB_DO = { keep: "Just keep it", summary: "Summary", quiz: "Quiz", fix: "Find mistakes", lessons: "Make lessons" };
const mbWho = (b) =>
  `a home-schooled child in India, ${S.age || 8} years old, Class ${b.level}, subject ${SUBJ[b.subj]}`;
const mbSource = (b) => `\n\nThe family's own material, "${b.title}":\n${b.text}`;
// the AI's reason for stopping, in words for the family
const mbWhy = (e) =>
  e?.code === "needs_plan" || e?.code === "not_granted"
    ? "Reading books uses AI, which is part of DeepKids Plus."
    : e?.code === "cancelled"
      ? "You chose not to use AI this time."
      : `DeepKids couldn't do that just now. Try again. (${e?.code || e?.message || "no answer"})`;
// add what was chosen: it is saved at once, then read once (the text is kept, so every later job is small and the file is not needed again)
async function myBooksAdd() {
  const f = ui.mbFiles || [];
  if (!f.length) return;
  const pdfs = f.filter(isPdf),
    images = f.filter((x) => x.type.startsWith("image/")).slice(0, 8);
  if (SAMPLE && pdfs.length && !(await SAMPLE.limits().catch(() => ({})))?.docs)
    return toast("Reading PDFs works on the DeepKids website. Here, add photos of the pages instead.", 6000);
  const subj = document.getElementById("mbSubj")?.value || S.subjects[0],
    level = +(document.getElementById("mbLevel")?.value || S.levels?.[subj] || 3),
    title = (document.getElementById("mbTitle")?.value || "").trim() || f[0].name.replace(/\.[a-z]+$/i, ""),
    book = { id: "b" + Date.now().toString(36), title, subj, level, added: today, lessons: [], text: "", topics: [] },
    todo = ui.mbDo || "keep",
    named = title !== f[0].name.replace(/\.[a-z]+$/i, "");
  S.mine = { books: [...(S.mine?.books || []), book] };
  ui.mbFiles = [];
  ui.mbDo = "keep";
  ui.mbBusy = "Saving it…";
  ui.mbBusyId = book.id;
  render();
  book.files = await mbKeep([...pdfs, ...images]);
  if (!SAMPLE) {
    ui.mbBusy = "";
    if (!book.files.length) {
      S.mine = { books: S.mine.books.filter((x) => x.id !== book.id) };
      toast(ASSETS ? "Couldn't save it. Try again." : NOFILES, 6000);
    }
    return mbSaved();
  }
  await mbRead(book, images, pdfs, named);
  if (book.text && todo !== "keep") await myBooksDo(book.id, todo);
}
// the files themselves are kept, so they open here with or without AI
async function mbKeep(files) {
  const out = [];
  for (const f of ASSETS ? files : [])
    try {
      out.push({ id: (await ASSETS.upload(f)).id, name: f.name, type: f.type });
    } catch (e) {} // one that couldn't be saved is left out: the card lists the ones that were
  return out;
}
// reading later, from the files kept
async function mbReadKept(id) {
  const b = mbBook(id);
  if (!b || ui.mbBusy) return;
  const F = [];
  for (const f of b.files) {
    const r = await fetch("/_blob/" + encodeURIComponent(f.id)).catch(() => null);
    if (r?.ok) F.push(new File([await r.blob()], f.name, { type: f.type }));
  }
  if (!F.length) return toast("Couldn't open the files just now. Try again.");
  await mbRead(
    b,
    F.filter((f) => !isPdf(f)),
    F.filter(isPdf),
    true,
  );
}
async function mbRead(book, images, pdfs, named) {
  ui.mbBusy = "Reading it…";
  ui.mbBusyId = book.id;
  book.err = "";
  render();
  try {
    const r = await mbAsk(
      `Read the attached notes or study material. Return JSON only: {"title":"short plain title","topics":["3 to 8 topics it is about, as short words or phrases"],"text":"all of it as plain text in reading order, up to about 3000 words; for photos of pages write what is printed or handwritten; do not add, fix or leave out anything"}`,
      { modelTier: "quick", cache: false, images, docs: pdfs.slice(0, 2), purpose: "DeepKids AI reads your notes." },
    );
    book.text = String(r?.text || "").slice(0, 24000);
    book.topics = (Array.isArray(r?.topics) ? r.topics : []).map(String).slice(0, 8);
    if (!book.text.trim()) throw new Error("nothing read");
    if (!named && r?.title) book.title = String(r.title).slice(0, 80);
  } catch (e) {
    book.err = mbWhy(e);
  }
  ui.mbBusy = "";
  mbSaved();
}
// summary, quiz, mistakes or lessons from the text kept for a book
async function myBooksDo(id, kind) {
  const b = mbBook(id);
  if (!b?.text || ui.mbBusy) return;
  if (!SAMPLE) return toast("🔒 This uses AI, which is part of DeepKids Plus.", 6000);
  const who = mbWho(b),
    ask = {
      summary: [
        `Summarise this for ${who}. Plain words they can follow; keep what matters; add nothing the material does not say. Return JSON only: {"summary":"5 to 8 sentences","points":["the 4 to 6 key points, one short line each"]}`,
        "quick",
      ],
      quiz: [
        `Write 8 questions with short answers on this material, for ${who}, from easy to harder. Only ask what the material teaches. Return JSON only: {"quiz":[{"q":"question","a":"answer"}]}`,
        "quick",
      ],
      fix: [
        `Check this material, written by a family, for mistakes: wrong facts, wrong spellings, wrong sums, muddled explanations. Do not nitpick style. Return JSON only: {"fix":[{"said":"what it says","right":"the correct version","why":"one plain sentence"}]} (an empty list if nothing is wrong)`,
        "default",
      ],
    }[kind];
  ui.mbBusyId = id;
  ui.mbBusy = {
    summary: "Writing the summary…",
    quiz: "Writing the quiz…",
    fix: "Checking for mistakes…",
    lessons: "Reading…",
  }[kind];
  render();
  try {
    if (kind === "lessons") await myBooksLessons(b);
    else {
      const r = await mbAsk(ask[0] + mbSource(b), {
        modelTier: ask[1],
        cache: false,
        purpose: "DeepKids AI works on your notes.",
      });
      b.out = { ...b.out, ...(r && typeof r === "object" ? r : {}) };
      b.err = "";
    }
  } catch (e) {
    b.err = mbWhy(e);
  }
  ui.mbBusy = "";
  ui.mbPlan = null;
  mbSaved();
}
// the AI writes the lesson list first, then each lesson in the lesson-pack format
async function myBooksLessons(book) {
  const { title, subj, level } = book,
    who = mbWho(book),
    opts = { modelTier: "default", cache: false, purpose: "DeepKids AI writes lessons from your notes." };
  const out = await mbAsk(
    `The material below is a family's own notes or study material for ${who}. List the lessons it holds: one per subtopic, at most ${MB_MAX_LESSONS}, in its order. Every part of the material must fall in exactly one lesson, so nothing is left out. Only use what it teaches.
For each, "with" lists the keys of the lessons below that it belongs with (the same topic), or [] if none fit. Only tag ones that truly fit.
Lessons planned for this child (key = label):
${invContext()}
Return JSON only: {"lessons":[{"title":"short, plain","pages":"which part","summary":"2 sentences: what the child learns","with":["key"]}]}${mbSource(book)}`,
    opts,
  );
  // the list may come back as a bare list, or under another name, or with "name" for "title"; if it has nothing usable the
  // whole material is one lesson
  const listed = Array.isArray(out) ? out : out?.lessons || out?.parts || out?.items || [],
    named = listed.map((x) => ({ ...x, title: x?.title || x?.name || x?.topic })).filter((x) => x.title),
    L = (named.length ? named : [{ title, pages: "all of it", summary: "" }]).slice(0, MB_MAX_LESSONS),
    valid = new Set([...allUnits(), ...everyUnit()].map((u) => u.k));
  book.lessons = [];
  const skipped = [];
  try {
    for (let i = 0; i < L.length; i++) {
      ui.mbBusy = `Writing lesson ${i + 1} of ${L.length}…`;
      ui.mbPlan = { id: book.id, titles: L.map((x) => x.title), at: i };
      render();
      let pack;
      try {
        pack = mbPack(await mbAsk(mbPackPrompt(L[i], who, title) + mbSource(book), opts), L[i]);
      } catch (e) {
        if (!mbSoft(e)) throw e; // a plan or consent problem stops everything
        skipped.push(e.code || e.message); // an unreadable lesson is skipped, and the reason kept
        continue;
      }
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
          unit: title,
          p: pack,
          with: (Array.isArray(L[i].with) ? L[i].with : []).filter((k) => valid.has(k)).slice(0, 3),
        },
      });
      mbSaved();
    }
  } catch (e) {
    if (!book.lessons.length) throw e;
    toast(`Made ${book.lessons.length} lessons from ${title}. The rest could not be made.`, 6000);
    return;
  }
  if (!book.lessons.length) throw new Error(`no lesson could be written: ${[...new Set(skipped)].join(", ")}`);
  book.err = "";
  toast(`${book.lessons.length} lessons made from ${title}. Add them to the plan, or open one to start.`, 6000);
}
function mbPackPrompt(l, who, title) {
  return `From the material below, "${title}", write one lesson for ${who}, on this part only: "${l.title}" (${l.pages || ""}). Use what the material says; explain it plainly for the parent and the child; no poetry.
KEEP ALL OF IT: every fact, term, name, number, example, formula and step the material gives on this part must appear in the lesson (in the days, words and questions), so a child who learns from this lesson misses nothing their class taught and can answer any exam question on it. List each separate point in "kept", in short plain words.
If the material says something wrong, do not teach the wrong version: teach the right one, kindly, and list it in "fixed". You may add what the child needs to understand it (what the material left out): list those in "added". Never drop a point of theirs to make room.
Return JSON only, in this shape:
{"title":"${l.title}","summary":"2-3 sentences","goals":["By the end your child can …" (2 to 4)],
"words":[["word","plain meaning"]] (5 to 10),
"days":[{"n":1,"title":"…","goal":"…","steps":[{"kind":"warmup|read|talk|do|act|think|check|review","title":"…","mins":5,"do":"what the parent does and says, with the pages to read"}]}] (2 to 4 days, about 30 minutes each),
"worksheets":[{"id":"ws1","tier":"core","title":"…","day":2,"sections":[["A. …",[{"t":"mcq","p":"question","opts":["…","…","…"],"a":0},{"t":"fill","p":"sentence with ____","a":["answer"]}]]]}] (one worksheet, 6 to 10 questions),
"activities":[{"id":"a1","title":"…","day":1,"mins":15,"need":["…"],"steps":["…"]}] (0 to 2, using things at home),
"kept":["each point of the material on this part, short"],
"fixed":[{"said":"what the material says","right":"what is right","why":"one plain sentence"}] (only real mistakes, else []),
"added":["a point you added that the material lacked"] (0 to 8),
"voices":[{"who":"a real person or group","status":"accepted|debated|minority|rejected","idea":"their view","then":"how it was received back then","now":"where it stands today","ask":"a question for the child"}] (2 or 3),
"check":[{"q":"question","a":"answer"}] (6 to 10 questions covering the whole lesson)}
Other voices: choose people or groups whose work or way of knowing the mainstream, often western and male-led, ignored, dismissed or credited late (women, Indian knowledge traditions such as the Vedic, Ayurvedic, Jain and Buddhist, other non-western traditions, tribal and village knowledge, farmers, healers, people without money or schooling); for a tradition say what it held, and plainly where modern evidence agrees, differs or has not yet tested it, neither dismissing nor over-claiming, and honest dissent that is still argued. Say plainly where each stands today. Use only real people and views you are sure of; if unsure of a name, describe the group ("midwives in many villages") instead.`;
}
// keep only well-formed parts of the AI's lesson, so every screen can rely on them
function mbPack(p, l) {
  if (!p || typeof p !== "object") throw new Error("not a lesson");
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
  const words = arr(p.words)
      .filter((w) => str(w?.[0]) && str(w?.[1]))
      .map((w) => [str(w[0]), str(w[1])]),
    asked = arr(p.check)
      .filter((c) => str(c?.q) && str(c?.a))
      .map((c) => ({ q: str(c.q), a: str(c.a) })),
    // no questions of its own: ask what the words mean
    check = asked.length ? asked : words.slice(0, 6).map(([w, m]) => ({ q: `What does "${w}" mean?`, a: m }));
  if (!days.length) throw new Error("no days");
  if (!check.length) throw new Error("no questions");
  return {
    title: str(p.title) || l.title,
    source: str(l.pages),
    summary: str(p.summary) || str(l.summary),
    goals: arr(p.goals).map(str).filter(Boolean),
    words,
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
    kept: arr(p.kept).map(str).filter(Boolean).slice(0, 60),
    fixed: arr(p.fixed)
      .filter((x) => str(x?.said) && str(x?.right))
      .slice(0, 12)
      .map((x) => ({ said: str(x.said), right: str(x.right), why: str(x.why) })),
    added: arr(p.added).map(str).filter(Boolean).slice(0, 8),
    voices: arr(p.voices)
      .filter((v) => str(v?.who) && str(v?.idea))
      .slice(0, 3)
      .map((v) => ({
        who: str(v.who),
        status: ["accepted", "debated", "minority", "rejected"].includes(v.status) ? v.status : "debated",
        idea: str(v.idea),
        then: str(v.then),
        now: str(v.now),
        ask: str(v.ask),
      })),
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
// what a lesson keeps of the family's notes, what it corrected, and what it added
function mbLessonNotes(u) {
  const P = u.c.p,
    list = (L) => `<ul>${L.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`,
    id = (n) => `ml-${u.k}-${n}`;
  return (
    (P.kept?.length
      ? fold(
          id("kept"),
          "Everything from your notes",
          P.kept.length,
          `<p class="xs muted">Every point of yours is in this lesson.</p>${list(P.kept)}`,
        )
      : "") +
    (P.fixed?.length
      ? fold(
          id("fixed"),
          "Corrected",
          P.fixed.length,
          P.fixed
            .map(
              (x) =>
                `<p><s>${esc(x.said)}</s><br><b>${esc(x.right)}</b>${x.why ? `<br><span class="xs muted">${esc(x.why)}</span>` : ""}</p>`,
            )
            .join(""),
          true,
        )
      : "") +
    (P.added?.length ? fold(id("added"), "Added by DeepKids", P.added.length, list(P.added)) : "")
  );
}
// the DeepKids units that match a lesson's topic, under the lesson
function mbLessonUnits(u) {
  const b = mbBook(u.k.split("|")[1]),
    L = topicHits([u.title, ...(b?.topics || [])].join(" "), 1, 20).filter((x) => x.k.startsWith("unit|")),
    G = levelGroups(L).map(([k, t, U]) => [k, t, U.map((x) => fxUnitBtns([{ id: x.k.slice(5) }]))]);
  return L.length
    ? `<section class="card fxnew"><span class="eyebrow">Units on this topic</span>${hitFolds("mbu", G)}</section>`
    : "";
}
// IAm teaches a lesson the way he teaches a unit: each part of the lesson is a part of his Main flow, in order, so the
// child's own notes, the corrections and the questions are all taught
function mbTeach(u) {
  const P = u.c.p,
    sec = [],
    cards = [],
    part = (id, title, say) => {
      const L = say.filter(Boolean);
      if (!L.length) return;
      sec.push({ id, title, emoji: "📎", kind: "mine", mins: Math.max(3, L.length * 2), n: L.length });
      L.forEach((s, i) => cards.push({ key: `${id}.${i}`, sec: id, html: `<p>${esc(s)}</p>`, say: s }));
    },
    chunks = (L, n) => Array.from({ length: Math.ceil(L.length / n) }, (_, i) => L.slice(i * n, i * n + n));
  part("o", "What this lesson is about", [P.summary, ...(P.goals || [])]);
  P.days.forEach((d, i) =>
    part("d" + i, `Part ${i + 1}: ${d.title}`, [d.goal, ...d.steps.map((s) => `${s.title}. ${s.do}`)]),
  );
  part("w", "Key words", [(P.words || []).map(([w, m]) => `${w}: ${m}`).join(". ")]);
  part(
    "k",
    "Everything from your notes",
    chunks(P.kept || [], 6).map((c) => c.join(". ")),
  );
  part(
    "f",
    "Where the notes were wrong",
    (P.fixed || []).map((x) => `The notes say: ${x.said}. The right answer: ${x.right}. ${x.why}`),
  );
  part(
    "v",
    "Other voices",
    (P.voices || []).map(
      (v) => `${v.who} (${VST[v.status] || v.status}): ${v.idea} Back then: ${v.then} Today: ${v.now} Ask: ${v.ask}`,
    ),
  );
  part(
    "q",
    "Check what you know",
    P.check.map((c) => `Question: ${c.q} Answer: ${c.a}`),
  );
  cards.sections = sec;
  const unit = {
    id: "mine:" + u.k,
    title: u.title,
    summary: {
      text: `${P.summary} This lesson was made from the family's own class notes. Every point under "Everything from your notes" is something the class taught, so teach all of them: the child must not miss one in an exam. Where the notes were wrong, say kindly what is right. Added points are extra help.`,
    },
  };
  fxTutor(unit, null, cards);
}
Object.assign(ACT, {
  mbteach(b) {
    mbTeach(unitBy(b.dataset.k));
  },
  mbmake(b, e, a, k) {
    myBooksAdd();
  },
  mbpick(b) {
    ui.mbDo = b.dataset.do;
    render();
  },
  mbattach(b) {
    myBooksAttach(b.dataset.id, b.dataset.u);
  },
  mbunit(b, e, a, k) {
    fxOpen(k.slice(5), true);
  },
  mbdo(b) {
    myBooksDo(b.dataset.id, b.dataset.do);
  },
  mbread(b) {
    mbReadKept(b.dataset.id);
  },
  mbplan(b, e, a, k) {
    myBookPlan(b.dataset.k);
  },
  mbdel(b, e, a, k) {
    myBookRemove(b.dataset.id);
  },
});
