/* Library > Bookshelf: the DeepKids list of good books (DATA.books, the same list as the website's bookshelf).
   S.shelf holds the books a family has marked: id -> "want" or "read". */
const shelfSt = () => (S.shelf = S.shelf || {});
const BOOK_KINDS = [
  "Picture books",
  "Poems and rhymes",
  "Chapter books",
  "Stories from India",
  "Science",
  "Maths",
  "History",
];
function shelfCard(b) {
  const st = shelfSt()[b.id],
    mark = (s, label) =>
      `<button class="btn ${st === s ? "" : "soft"} sm" data-act="shelfmark" data-id="${esc(b.id)}" data-s="${s}" aria-pressed="${st === s}">${label}</button>`;
  return `<div class="card bkcard"><b>${esc(b.title)}</b><span class="xs muted">${esc(b.author)}</span><span class="xs bkmeta">Ages ${b.ages[0]} to ${b.ages[1]} · ${esc(b.kind)}${b.india ? " · From India" : ""}</span><p class="sm">${esc(b.why)}</p><div class="row bkacts">${mark("want", "Want to read")}${mark("read", "Read it")}<a class="link" href="${esc(AZ(b.title + " " + b.author.split(/,| and /)[0]))}" target="_blank" rel="noopener">Find it</a></div></div>`;
}
function shelfTab() {
  const f = ui.shelf || (ui.shelf = { age: "mine", st: "all", kind: "" }),
    mark = shelfSt(),
    books = (DATA.books || []).filter(
      (b) =>
        (f.age !== "mine" || (b.ages[0] <= S.age && b.ages[1] >= S.age)) &&
        (!f.kind || b.kind === f.kind) &&
        (f.st === "all" || mark[b.id] === f.st),
    ),
    chip = (k, v, label) =>
      `<button class="chip" aria-pressed="${f[k] === v}" data-act="shelffilter" data-k="${k}" data-v="${esc(v)}">${esc(label)}</button>`,
    n = (s) => Object.values(mark).filter((x) => x === s).length;
  return `<section class="sec"><div class="row chips">${chip("age", "mine", `For ${S.child || "your child"} (age ${S.age})`)}${chip("age", "all", "All ages")}</div><div class="row chips">${chip("st", "all", "All")}${chip("st", "want", `Want to read (${n("want")})`)}${chip("st", "read", `Read (${n("read")})`)}</div><div class="row chips">${BOOK_KINDS.map((k) => chip("kind", k, k)).join("")}</div></section><section class="sec">${
    books.length
      ? `<div class="bkgrid">${books.map(shelfCard).join("")}</div>`
      : `<div class="card"><p class="sm">No books here yet. Try All ages, or a different kind.</p></div>`
  }<p class="xs muted">The same list is on the website: <a href="https://app.deepkids.in/best-books-for-kids-in-india/" target="_blank" rel="noopener">Best books for kids in India</a>. Links search Amazon.in.</p></section>`;
}
Object.assign(ACT, {
  shelfmark(b) {
    const m = shelfSt(),
      id = b.dataset.id,
      s = b.dataset.s;
    if (m[id] === s) delete m[id];
    else m[id] = s;
    sfx(m[id] ? "ok" : "tap");
    commit();
  },
  shelffilter(b) {
    const f = ui.shelf;
    f[b.dataset.k] = b.dataset.k === "kind" && f.kind === b.dataset.v ? "" : b.dataset.v;
    sfx("tap");
    render();
  },
});
