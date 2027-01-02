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
let fxStOk; // the one already filled in: this is asked for thousands of times while a screen is drawn
const fxSt = () => {
  if (S.fx && S.fx === fxStOk) return S.fx;
  S.fx = S.fx || { pos: {}, done: {}, saved: {}, ref: {}, score: {} };
  for (const k of ["pos", "done", "saved", "ref", "score", "time", "day", "sess", "note", "idea"])
    S.fx[k] = S.fx[k] || {};
  return (fxStOk = S.fx);
};
let FXCUR = 0,
  FXFROM = "", // the unit the family came from when they opened an earlier class's unit
  FXDIRECT = false, // opened straight into one part (a game from Today): Back leaves the unit, not to its front page
  FXSHEET = null, // the sheet a unit was opened from on a big screen, which closing the unit brings back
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
// ar is the shape of the part of a picture worth showing; crop [left, top, width, height] (fractions of the file) cuts
// plain margins off. This is the img attributes that show just that part, filling a box of that shape
const fxTrim = (p) => {
  if (!p?.crop) return "";
  const [l, t, w, h] = p.crop;
  return ` class="trim" style="left:${(-l / w) * 100}%;top:${(-t / h) * 100}%;width:${100 / w}%;height:${100 / h}%"`;
};
// a card's picture in a printed sheet: whole, at most 30 mm high, in a box of its own shape
const fxPrintPic = (p) =>
  `<div class="pic"${p.ar ? ` style="--ar:${p.ar}"` : ""}><img${fxTrim(p)} src="${esc(p.src)}" alt=""></div>`;
function fxImg(u, key, brief, cls) {
  // a picture is a url, or {src, credit} for a free-licence picture, shown whole with its credit. A picture not drawn yet
  // shows nothing at all, not an empty tile
  const p = u.img?.[key],
    url = p?.src || p,
    em = FXE[key.split(".")[0]] || FXSTEPE[key.split(".")[1]?.[0]] || "🎨";
  if (!url) return "";
  return `<div class="fximg ${cls || ""}${p?.credit ? " free" : ""}"${p?.ar ? ` style="--ar:${p.ar}"` : ""} data-e="${em}"><img${fxTrim(p)} loading="lazy" alt="${esc(brief || "")}" src="${esc(url)}" onerror="fxImgBad(this)" onload="this.parentNode.classList.remove('broken')">${p?.credit ? `<small class="fxcredit">${esc(p.credit)}</small>` : ""}</div>`;
}
// the pictures inside a card (`key`.0, `key`.1…), each right after the paragraph that talks about it: `at` counts
// paragraphs (0 is the first of `last` + 1); a picture without `at` comes after the last one
const fxPics = (u, key, pics, k, last) =>
  (pics || [])
    .map((pc, j) =>
      Math.min(pc.at ?? last, last) === k
        ? `${fxImg(u, `${key}.${j}`, pc.art)}<p class="fxsm">${esc(pc.caption)}</p>`
        : "",
    )
    .join("");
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
  if (Array.isArray(c)) return c.map(fxChart).join("");
  if (["atom", "transfer", "molecule", "lattice", "metal", "equation"].includes(c.type)) return fxChem(c);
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
      ticks += `<line x1="${x(v)}" x2="${x(v)}" y1="40" y2="${major ? 62 : 52}" stroke="#2B2340" stroke-width="${major ? 2 : 1}"/>${major ? `<text x="${x(v)}" y="78" font-size="12" text-anchor="middle" fill="#2B2340">${Math.round(v)}</text>` : ""}`;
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
  d.addEventListener("click", taughtTap);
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
  const talk = document.querySelector("#fxChat[open]"); // IAm's talk beside the lesson closes before the lesson does
  if (talk) return talk.close();
  FXSI >= 0 && !FXDIRECT ? fxMap() : fxClose(true);
}
// put a page in the unit dialog and show it
function fxShow(html) {
  const d = fxDialog();
  const fab = document.getElementById("fxFab");
  if (fab) document.body.appendChild(fab); // IAm rides inside the open dialog: park him while its page is replaced
  d.innerHTML = html;
  if (!d.open) {
    if (fxHasPlan()) {
      FXSHEET = sheet.open ? ui.sheet : null;
      if (sheet.open) sheet.close();
      d.show();
    } else d.showModal();
  }
  iamFollow();
  if (VISIT) visitCheck(); // the new page took the bar with it
  return d;
}
// scroll to a card or a part, gently unless the family has asked their device for less motion
function fxScrollTo(el, block = "start") {
  el?.scrollIntoView({ behavior: motionOff() ? "auto" : "smooth", block });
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
// folded under the child's short line of a step: what happened and why (`after`, for once the child has tried it), the full
// instructions (amounts, rules, what is written on the strip) when they say more, and the note for the parent (what a good
// answer is, how to keep it fair, what to do if it goes wrong)
const fxParas = (text) =>
  text
    .split("\n\n")
    .map((t) => `<p>${esc(t)}</p>`)
    .join("");
const fxFold = (name, text, cls = "") =>
  text ? `<details class="fxlook ${cls}"><summary>${name}</summary>${fxParas(text)}</details>` : "";
const fxFull = (s) =>
  fxFold("Tried it? See why", s.after, "fxafter") +
  fxFold("Full instructions", s.do?.length > s.kid.length * 1.25 && s.do) +
  fxFold("For the parent", s.parent);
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
    ${x.problem && x.problem !== why ? `<p><b>The problem:</b> ${esc(x.problem)}</p>` : ""}${x.question && x.question !== why ? `<p><b>Question:</b> ${esc(x.question)}</p>` : ""}${x.predict ? `<p><b>Guess first:</b> ${esc(x.predict.replace(/^Guess first[.:] */, ""))}</p>` : ""}${x.fair_test ? `<p class="fxpo"><b>Fair test:</b> ${esc(x.fair_test)}</p>` : ""}
    ${x.constraints?.length ? `<div class="fxneed"><b>The rules</b>${x.constraints.map((c) => `<span>• ${esc(c)}</span>`).join("")}</div>` : ""}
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
      html: `<div class="fxtxt"><span class="fxeb">🃏 The game pieces</span><p class="fxsm">Print them, or play straight from the screen. Tap a card to pick it.</p>${x.printables.map((p) => `<h3>${esc(p.title)}</h3><div class="fxpieces ${fxPieceKind(p)}">${p.items.map((it, j) => fxPiece(it, j, p.kind)).join("")}</div>${p.items.some((it) => it.b) ? `<p class="fxhint">Tap a card to turn it over.</p>` : ""}`).join("")}${fxPieceCredits(x) && `<p class="fxsm">${fxPieceCredits(x)}</p>`}${x.rules?.length ? `<h3>How to play</h3><ol>${x.rules.map((r) => `<li>${esc(r)}</li>`).join("")}</ol>` : ""}<button class="fxb" data-fx="print" data-id="${x.id}">🖨️ Print the pieces</button></div>`,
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
    ${
      s.know ? `<div class="fxwhat"><b>Know this first</b>${fxParas(s.know)}</div>` : ""
    }<p class="fxkid"><b class="fxnum">${i + 1}</b>${esc(s.kid)}</p>${fxFull(s)}${fxChart(s.chart)}
    ${s.check ? fxMcq(u, `chk.${x.id}.${s.id}`, s.check.q, s.check.options, s.check.a, s.check.why || "", s.check) : ""}${s.wait ? `<p class="fxsm">⏳ ${esc(s.wait.replace(/\.$/, ""))}. DeepKids brings this back on the right day.</p>` : ""}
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
// everything one explanation card says, and the same with its pictures between the paragraphs. `fold` is the paragraph where the
// extra detail starts: from there on it waits under "Read more"
const cardText = (x) => [x.description || "", ...(x.more || []).filter((m) => typeof m === "string")].join("\n\n");
function fxCardBody(u, i) {
  const x = u.explanations[i],
    more = x.more || [],
    pics = (k) => fxPics(u, "expl." + i, x.pics, k, more.length),
    rest = more.map((m, k) => (typeof m === "string" ? `<p>${esc(m)}</p>` : fxChart(m)) + pics(k + 1)),
    fold = x.fold ? rest.splice(x.fold - 1).join("") : "";
  return `<p>${esc(x.description || "")}</p>${pics(0)}${rest.join("")}${fold && `<details class="fxlook"><summary>Read more</summary>${fold}</details>`}`;
}
// a clue for a question answered wrong: the core idea of the unit that says most about it, never the answer itself
function fxClue(u, q) {
  const words = new Set(searchWords(q.querySelector(".fxqq").textContent + " " + q.dataset.why)),
    right = q.querySelector(`.fxopt[data-i="${q.dataset.a}"]`).textContent.toLowerCase(),
    best = u.explanations
      .map((x) => [searchWords(x.concept + " " + cardText(x)).filter((w) => words.has(w)).length, x.concept])
      .filter(([n, c]) => n > 2 && !c.toLowerCase().includes(right) && !right.includes(c.toLowerCase()))
      .sort((a, b) => b[0] - a[0])[0];
  return `Not that one. ${best ? `A clue: think back to “${best[1]}”.` : "Read the question once more, slowly."} Try again.`;
}
function fxMcq(u, key, q, opts, a, why, it) {
  return `<div class="fxq" data-key="${esc(key)}" data-a="${a}" data-why="${esc(why || "")}">${fxLook(u, it)}${fxImg(u, key, "")}${fxChart(it?.chart)}<p class="fxqq">${esc(q)}</p>${opts.map((o, i) => `<button class="fxopt" data-fx="opt" data-i="${i}">${esc(String(o))}</button>`).join("")}<p class="fxwhy" hidden></p>${it?.answer_chart ? `<div class="fxach" hidden>${fxChart(it.answer_chart)}</div>` : ""}</div>`;
}
// the right order of a "put in order" question: the answer gives the words themselves, or their places in the list (from 0 or 1)
const fxInOrder = (it) => {
  const a = Array.isArray(it.a) ? it.a : it.items;
  return a.every((x) => typeof x === "number") ? a.map((x) => it.items[x - Math.min(...a)]) : a;
};
function fxItem(u, key, it, i, n) {
  const head = `<span class="fxeb">Question ${i + 1} of ${n}${it.card ? ` · from <i class="fxtier" data-t="opt">More core ideas, card ${u.explanations.slice(0, it.card).filter((x) => x.tier === "opt").length}</i>` : ""}</span>`,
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
      `<div class="fxq" data-key="${esc(key)}">${fxLook(u, it)}${fxImg(u, key, "")}${fxChart(it.chart)}<p class="fxqq">${esc(it.p)}</p>${it.bank ? `<p class="fxsm">Choose from: ${it.bank.map(esc).join(" · ")}</p>` : ""}${fillBoxes(
        it,
      )
        .map((_, i, B) => `<input class="fxin" placeholder="${B.length > 1 ? `Gap ${i + 1}` : "Type your answer"}">`)
        .join(
          "",
        )}<button class="fxb" data-fx="fill" data-ans="${esc(JSON.stringify(fillBoxes(it)))}" data-say="${esc(fillShow(it))}" data-why="${esc(it.why)}">Check</button><p class="fxwhy" hidden></p></div>`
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
          ? lines(fxInOrder(it).map(esc), true)
          : it.t === "forces"
            ? lines(it.a.map((f) => `${esc(f.name)}: <b>${esc(f.dir)}</b>`))
            : it.t === "draw"
              ? `<p>Your drawing should show: ${esc([it.a].flat().join(" "))}</p>`
              : Array.isArray(it.a)
                ? lines(it.a.map(esc))
                : `<p>${esc(String(it.a))}</p>`;
  // pick a side: two or three real points of view; the child chooses one, argues for it, then answers back from another
  const views = (it.views || []).map((v) => `<p><b>${esc(v.who)}:</b> ${esc(v.says)}</p>`).join("");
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
                ? `<p class="fxsm">${u.img?.[key] || it.chart ? "Put these on the picture:" : "Put these on your drawing:"}</p>${lines((it.labels || it.items).map(esc))}`
                : `<p class="fxsm">${it.t === "draw" ? "Draw it on paper." : "Say it out loud or write it on paper."}</p>`;
  const q = it.t === "sort" ? it.p.replace(/^Sort (these|them|each one)\.\s*/i, "") : it.p;
  return (
    head +
    `<div class="fxq">${fxLook(u, it)}${fxImg(u, key, "")}${fxChart(it.chart)}<p class="fxqq">${esc(q)}</p>${body}<details class="fxask"><summary>Show the answer</summary>${ans}<p class="fxsm"><b>Why?</b> ${esc(it.why)}</p>${fxChart(it.answer_chart)}</details></div>`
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
  "sims",
  "videos",
  "how_we_found_out",
  "story",
  "games",
  "worksheets",
  "again",
  "teach",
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
// an activity or experiment marked `late` can't be done before the core ideas are read, so it comes right after them
const FXLATE = (order) => order.indexOf("explanations") + 0.5;
// the field a unit belongs to, for the words on its cards
const fxWho = (u) =>
  u.id.startsWith("math.") ? ["Mathematicians", "mathematicians", "maths"] : ["Scientists", "scientists", "science"];
// a unit whose core-idea cards are tagged keeps the Optional ones in a part of their own: "More core ideas"
const fxSplit = (u) =>
  u.explanations.some((x) => x.tier === "opt") && u.explanations.some((x) => x.tier && x.tier !== "opt");
// the cards of each part, by its name: (unit, add a card, the "we agree" notes folded into the ideas, part name)
const FXPARTS = {
  intro(u, add) {
    add(
      "intro",
      `${loopOn(u) ? fxImg(u, "hook", u.intro.hook_art) : fxImg(u, "intro", u.intro.art)}<div class="fxtxt"><span class="fxeb">${u.id.startsWith("math.") ? "🧩 Puzzle · try it first" : "👀 Before we begin"}</span><h2>${esc(u.intro.hook)}</h2>${u.intro.chart ? fxChart(u.intro.chart) : ""}${
        u.id.startsWith("math.")
          ? `<details class="fxask"><summary>What is this about?</summary><p>${esc(u.intro.text)}</p></details>`
          : loopOn(u)
            ? `${loopBox("first")}<div class="ideamore">${fxImg(u, "intro", u.intro.art)}${u.intro.text
                .split("\n\n")
                .map((t, k, L) => `<p>${esc(t)}</p>${fxPics(u, "intro", u.intro.pics, k, L.length - 1)}`)
                .join("")}</div>`
            : `<p>${esc(u.intro.text)}</p>`
      }</div>`,
      `${u.intro.hook} ${loopOn(u) ? `(The big question: ${u.intro.again}) ` : ""}${u.intro.text}`,
    );
  },
  again(u, add) {
    add(
      "again",
      `<div class="fxtxt"><span class="fxeb">🔁 The same question again</span><h2>${esc(u.intro.again)}</h2>${loopBox("last")}</div>`,
      u.intro.again,
    );
  },
  teach(u, add) {
    add(
      "teach",
      `<div class="fxtxt"><span class="fxeb">🎓 Your turn</span><h2>You're the teacher now</h2>${loopBox("teach")}</div>`,
      "The child teaches someone what they found out.",
    );
  },
  story(u, add) {
    [u.story, ...(u.more_stories || [])].forEach((sx, n) => {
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
  },
  terms(u, add) {
    u.terms.forEach((t, i) =>
      add(
        "term." + i,
        `<div class="fxflip" data-fx="flip"><div class="fxf">${fxImg(u, "term." + i, t.art, "fxsq")}<h2>${esc(t.term)}</h2><p class="fxhint">Tap to turn the card</p></div><div class="fxbk"><h2>${esc(t.term)}</h2><p>${esc(t.meaning)}</p><p class="fxsm"><b>For example:</b> ${esc(t.example)}</p></div></div>`,
        t.term + ". " + t.meaning + " For example, " + t.example,
      ),
    );
  },
  explanations(u, add, folded, o) {
    (u.explainers || [])
      .filter((x) => x.before === "explanations")
      .forEach((x) =>
        add(
          "xv." + x.id,
          `<div class="fxtxt"><span class="fxeb">🎬 A 30-second explainer · made by DeepKids</span><h2>${esc(x.title)}</h2><video class="fxexp" controls playsinline preload="metadata" src="${esc(window.DK_PLATFORM?.name === "web" ? x.web : x.artifact)}"></video></div>`,
          x.title,
        ),
      );
    u.explanations.forEach((x, i) => {
      if (fxSplit(u) && (x.tier === "opt") !== (o === "explanations_more")) return; // the cards are split between the two parts by their tag
      add(
        "expl." + i,
        `${fxImg(u, "expl." + i, x.art)}<div class="fxtxt"><span class="fxeb">💡 ${x.status === "defined" ? (x.perspectives?.length ? "Agreed, with other ways to see it" : "Agreed definition") : x.status === "idea" ? "Best idea so far, not settled" : fxWho(u)[0] + " disagree"}${x.tier ? ` · <i class="fxtier" data-t="${x.tier}">${FXTIER[x.tier]}</i>` : ""}${x.quiz?.length ? ` · <i class="fxtier" data-t="quiz">In the quiz</i>` : ""}</span><h2>${esc(x.concept)}</h2>${fxCardBody(u, i)}${fxChart(x.chart)}${x.perspectives.map((p) => `<div class="fxvoice"><b>${esc(p.who)}</b><p>${esc(p.explanation)}</p></div>`).join("")}<ul class="fxsm">${x.examples.map((e) => `<li>${esc(e)}</li>`).join("")}</ul>${(folded.of[i] || []).map((a) => `<p class="fxsm"><b>How we know:</b> ${esc(a.evidence)}</p>${fxChart(a.chart)}`).join("")}</div>`,
        x.concept + ". " + cardText(x),
      );
    });
    if (folded.rest.length && o === "explanations")
      add(
        "agreed",
        `${fxImg(u, "agreed", "")}<div class="fxtxt"><span class="fxeb">🤝 What most ${fxWho(u)[1]} agree on</span>${folded.rest.map((a) => `<div class="fxvoice"><b>${esc(a.text)}</b><p class="fxsm">How we know: ${esc(a.evidence)}</p>${fxChart(a.chart)}</div>`).join("")}</div>`,
        folded.rest.map((a) => a.text).join(" "),
      );
  },
  how_we_found_out(u, add) {
    const h = u.how_we_found_out;
    add(
      "how_we_found_out",
      `<div class="fxtxt"><span class="fxeb">🕰️ How we found out</span><p class="fxsm">${esc(h.context || `This is about: ${u.title}`)}</p>${h.story
        .split("\n\n")
        .map((t) => `<p>${esc(t)}</p>`)
        .join(
          "",
        )}${fxFresh(h.wrong_idea, h.story) ? `<p class="fxsm"><b>What people believed before:</b> ${esc(fxFresh(h.wrong_idea, h.story))}</p>` : ""}</div>`,
      h.story,
    );
  },
  challenging(u, add) {
    u.challenging.forEach((c, i) =>
      add(
        "chal." + i,
        `${fxImg(u, "chal." + i, "")}<div class="fxtxt"><span class="fxeb">⚖️ Is this true?</span><h2>“${esc(c.claim)}”</h2>${c.context && !c.context.startsWith("This card is about") ? `<p>${esc(c.context)}</p>` : ""}<p class="fxsm">Said by: ${esc(c.who)}</p><p class="fxsm">What do you think?</p><div class="fxrow"><button class="fxb" data-fx="vote">I agree</button><button class="fxb" data-fx="vote">Not sure</button><button class="fxb" data-fx="vote">I disagree</button></div><div class="fxreveal" hidden><div class="fxvoice"><b>For</b><p>${esc(c.for)}</p></div><div class="fxvoice"><b>Against</b><p>${esc(c.against)}</p></div><p class="fxbadge">${{ accepted: "Most scientists today say this is right.", debated: "Scientists still argue about this.", minority: "A few scientists hold this view. Most do not.", rejected: "Most scientists today say this is wrong." }[c.status]}</p></div></div>`,
        c.claim,
      ),
    );
  },
  big_questions(u, add) {
    u.big_questions.forEach((q, i) =>
      add(
        "bq." + i,
        `${fxImg(u, "bq." + i, "")}<div class="fxtxt fxbig ${q.kind}"><span class="fxeb">${q.kind === "deep" ? "🕳️ Deep think" : "🌌 Big think"}</span><h1>${esc(q.q)}</h1><details class="fxask"><summary>A hint</summary><p>${esc(q.hint)}</p></details><button class="fxb" data-fx="thinkcard" data-q="${esc(q.q)}">💬 Think it through with DeepKids AI</button></div>`,
        q.q,
      ),
    );
  },
  roots(u, add) {
    const r = u.roots;
    if (!r) return;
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
  },
  videos(u, add) {
    u.videos.forEach((v, i) =>
      add(
        "vid." + i,
        fxVidCard(
          v,
          `▶️ Video ${i + 1} of ${u.videos.length} · ${v.mins} min${v.channel ? " · " + esc(v.channel) : ""}`,
        ),
        v.title,
      ),
    );
    (u.khan || []).forEach((v, i) =>
      add(
        "khan." + i,
        fxVidCard(v, `▶️ More to watch · ${v.mins} min${v.channel ? " · " + esc(v.channel) : ""}`),
        v.title,
      ),
    );
  },
  quiz(u, add) {
    add(
      "quiz",
      `${fxImg(u, "quiz", "")}<div class="fxtxt"><span class="fxeb">❓ Quiz · ${u.quiz.length} questions</span><h2>How much stuck?</h2>${fxCarousel(u, "quiz", u.quiz)}<p class="fxsm">A wrong answer adds this unit to your refresher list.</p></div>`,
      "Quiz",
      { wide: 1 },
    );
  },
  open_questions(u, add) {
    add(
      "open",
      `${fxImg(u, "open", "")}<div class="fxtxt"><span class="fxeb">🔭 Nobody knows yet</span>${u.open_questions.map((q) => `<div class="fxvoice"><b>${esc(q.q)}</b><p class="fxsm">${esc(q.why_open)}</p></div>`).join("")}<p class="fxsm">Maybe you will find out.</p></div>`,
      u.open_questions.map((q) => q.q).join(" "),
    );
  },
  jokes(u, add) {
    add(
      "jokes",
      `${fxImg(u, "jokes", "")}<div class="fxtxt"><span class="fxeb">😂 Jokes</span><div class="fxlistv">${u.jokes.map((j) => `<div class="fxslide fxjoke" data-fx="flip"><h2>${esc(j.j)}</h2><p class="fxbk2">${esc(j.a)}</p><p class="fxhint">Tap for the answer</p></div>`).join("")}</div></div>`,
      "",
      { wide: 1 },
    );
  },
  maths(u, add) {
    u.maths.forEach((m, i) =>
      add(
        "math." + i,
        `${m.chart ? "" : fxImg(u, "maths", "")}<div class="fxtxt"><span class="fxeb">➗ Question ${i + 1} of ${u.maths.length}</span>${fxChart(m.chart)}<h2>${esc(m.problem)}</h2><details class="fxask"><summary>Show the answer</summary><p><b>${esc(m.answer)}</b></p><p class="fxsm">${esc(m.explain)}</p>${fxChart(m.answer_chart)}</details></div>`,
        m.problem,
      ),
    );
  },
  applications(u, add) {
    add(
      "apps",
      `${fxImg(u, "apps", "")}<div class="fxtxt"><span class="fxeb">⚙️ Where knowing about ${esc(fxIdeaName(u))} is used</span><ul>${u.applications.map((a) => `<li>${esc(a)}</li>`).join("")}</ul></div>`,
      u.applications.join(". "),
    );
  },
  photos(u, add) {
    if (u.photos?.length)
      add(
        "photos",
        `<div class="fxtxt"><span class="fxeb">📷 Real pictures</span><div class="fxlistv">${u.photos.map((p) => `<div class="fxslide"><img class="fximg" loading="lazy" src="${esc(p.src)}" alt="${esc(p.caption)}"><p>${esc(p.caption)}</p><p class="fxcredit">${esc(p.credit)}</p></div>`).join("")}</div></div>`,
        u.photos.map((p) => p.caption).join(" "),
        { wide: 1 },
      );
  },
  // our own 3D scenes the child changes (12-sim-engine.js), opened only when tapped
  sims(u, add) {
    if (u.sims?.length)
      add(
        "sims",
        `<div class="fxtxt"><span class="fxeb">🔬 Try it in 3D</span><div class="fxlistv">${simCards(u)}</div></div>`,
        u.sims.map((m) => m.title).join(". "),
        { wide: 1 },
      );
  },
  // free 3D models (CC BY or CC0 on Sketchfab, app/build/free_models.py), opened only when tapped
  models(u, add) {
    if (u.models?.length)
      add(
        "models",
        `<div class="fxtxt"><span class="fxeb">🧊 Turn it around in 3D</span><div class="fxlistv">${u.models.map((m) => `<div class="fxslide"><div class="fxvid fx3d" data-sk="${esc(m.uid)}" style="background-image:url('${esc(m.thumb)}')"><button class="fxb" data-fx="m3d">🧊 Open in 3D</button></div><p><b>${esc(m.title)}</b>${m.why ? " " + esc(m.why) : ""}</p><p class="fxcredit">${esc(m.credit)}</p></div>`).join("")}</div>${u.models.length > 1 ? `` : ""}<p class="fxsm">Drag to turn it, pinch to zoom.</p></div>`,
        u.models.map((m) => m.title).join(". "),
        { wide: 1 },
      );
  },
  spotted(u, add) {
    add(
      "spot",
      `<div class="fxtxt"><span class="fxeb">🔍 Spot it around you</span><div class="fxlistv">${u.spotted.map((s, i) => `<div class="fxslide">${fxImg(u, "spot." + i, s.art)}<p>${esc(s.text)}</p></div>`).join("")}</div></div>`,
      u.spotted.map((s) => s.text).join(" "),
      { wide: 1 },
    );
  },
  did_you_know(u, add) {
    if (!u.did_you_know?.length) return;
    add(
      "dyk",
      `<div class="fxtxt"><span class="fxeb">📰 Did you know?</span><div class="fxlistv">${u.did_you_know.map((d) => `<div class="fxslide"><p>${esc(d.text)}</p></div>`).join("")}</div></div>`,
      u.did_you_know.map((d) => d.text).join(" "),
      { wide: 1 },
    );
  },
  ask_kids(u, add) {
    add(
      "askk",
      `${fxImg(u, "askk", "")}<div class="fxtxt"><span class="fxeb">🗣️ Ask during the day</span><ul>${u.ask_kids.map((a) => `<li>${esc(a)}</li>`).join("")}</ul></div>`,
      u.ask_kids.join(" "),
    );
  },
  // a song card only once the song is written
  song(u, add) {
    const sg = Object.values(DATA.songs || {}).find((x) => (x.units || []).includes(u.id));
    if (sg)
      add(
        "song",
        `${fxImg(u, "song", "")}<div class="fxtxt">${fxSongHtml(sg)}</div>`,
        sg.sections.map((x) => x.lines.join(" ")).join(" "),
      );
  },
  links(u, add) {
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
  },
  buy(u, add) {
    if (u.buy.length)
      add(
        "buy",
        `${fxImg(u, "buy", "")}<div class="fxtxt"><span class="fxeb">🛒 What to buy or find</span>${u.buy.map((b) => `<label class="fxbuy"><input type="checkbox" data-fxbought="${esc(u.id + "|" + b.item)}" data-url="${esc(b.url)}"${fxBought(u, b) ? " checked" : ""}><span><b><a target="_blank" rel="noopener" href="${esc(b.url)}">${esc(b.item)}</a></b><span class="fxsm">${esc(b.why)}${b.plan ? " " + esc(b.plan) : ""}</span></span></label>`).join("")}</div>`,
        "",
      );
  },
};
FXPARTS.explanations_more = FXPARTS.explanations;
function fxCards(u) {
  const C = [],
    SL = [],
    add = (key, html, say, extra) => C.push({ key, html, say, ...(extra || {}) });
  const order = u.plan.default_order.filter((o) => o !== "agreed"), // what we know for sure is part of how it really works
    folded = fxFoldAgreed(u);
  if (fxSplit(u) && !order.includes("explanations_more") && order.includes("explanations"))
    order.splice(order.indexOf("explanations") + 1, 0, "explanations_more");
  if (u.roots && !order.includes("roots")) order.push("roots");
  if (u.how_we_found_out && !order.includes("how_we_found_out")) order.push("how_we_found_out");
  if (loopOn(u)) order.push("again", "teach");
  for (const k of [
    "videos",
    "jokes",
    "maths",
    "applications",
    "photos",
    "sims",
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
    if (all[o]?.[1].late) return FXLATE(FXORDER);
    const i = FXORDER.indexOf(all[o]?.[0] || o.replace("_more", ""));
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
  // the family's own material that they added to this unit: one more part at the end, only for them
  for (const b of mbForUnit(u.id)) {
    const n0 = C.length;
    mbCards(b).forEach(([html, say], i) => add("mine." + b.id + "." + i, html, say));
    const got = C.slice(n0),
      id = "mine-" + b.id;
    got.forEach((c) => (c.sec = id));
    SL.push({
      id,
      title: b.title,
      emoji: "📎",
      kind: "mine",
      mins: Math.max(3, got.length * 2),
      lead: "From your own material. Only your family sees this part.",
      n: got.length,
    });
  }
  C.sections = SL;
  return C;
  function fxOne(o) {
    if (all[o]) {
      const [k, x] = all[o];
      if (k === "worksheets")
        add(
          "ws." + x.id,
          `${fxImg(u, "ws." + x.id, "")}<div class="fxtxt"><span class="fxeb">📝 Worksheet · ${esc(x.tier)} · ${x.items.length} questions · ${x.mins} min</span>${fxCarousel(u, "ws." + x.id, x.items)}<div class="fxrow"><button class="fxb" data-fx="print" data-id="${x.id}">🖨️ Print with answer key</button><button class="fxb" data-fx="photo">📷 Check my paper</button><button class="fxb" data-fx="paper" data-id="${x.id}">Mark as done</button></div></div>`,
          x.title,
          { wide: 1 },
        );
      else C.push(...fxFlowCards(u, k, x));
      return;
    }
    FXPARTS[o]?.(u, add, folded, o);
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
  again: ["The same question again", "🔁", "The question from the start. See how your idea grew."],
  teach: ["You're the teacher", "🎓", "Teach someone what you found out."],
  jokes: ["Jokes", "😂", "A laugh before we go on."],
  maths: ["Maths time", "➗", "Real problems from our experiments. Each one brings its maths idea into your queue."],
  applications: ["Real-life uses", "⚙️", "Where people put this idea to work."],
  photos: ["Real pictures", "📷", "Real photos and old drawings from free books, with who made them."],
  sims: ["Try it in 3D", "🔬", "A scene to turn and change, to see the idea work."],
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
  const more = o === "explanations_more", // the cards a unit marks optional form a part of their own
    m = (o === "maths" && u.id.startsWith("math.") ? FXMATH : FXS[more ? "explanations" : o]) || [o, "✨", ""],
    mins =
      {
        story: u.story.mins + (u.more_stories || []).reduce((n, sx) => n + sx.mins, 0),
        terms: Math.round((u.cards_mins || 20) / 2),
        explanations: u.agreed?.length ? 15 : 12,
        explanations_more: 8,
        videos: u.videos.reduce((a, v) => a + v.mins, 0),
        quiz: u.quiz.length,
        big_questions: 10,
        again: 3,
        challenging: 8,
        roots: (u.roots?.practice?.mins || 3) + 8,
      }[o] || 5;
  return {
    id: o,
    title: more ? "More core ideas" : m[0],
    emoji: m[1],
    kind: more ? "explanations" : o,
    mins,
    lead: m[2],
  };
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
  "again",
  "teach",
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
  "sims",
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
    sims: "idea",
    applications: "idea",
    big_questions: "think",
    again: "think",
    teach: "think",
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
/* How much of a unit to do. Required: the way in, Learn, the check, one experiment and one activity (the unit's own
   pick, else the first), and any part a quiz question needs. Recommended: Roots, Think, terms, how we found out.
   Everything else is optional, to choose by interest and mood. */
const FXTIER = { req: "Required", rec: "Recommended", opt: "Optional" };
// each part's tier is set when the content is built (build.py unit_parts): the last item of a part in DATA.units
const fxTierOf = (id, partId) => (DATA.units?.[id]?.parts || []).find((p) => p[0] === partId)?.[10] || "opt";
function fxTiers(u, SL) {
  return Object.fromEntries(SL.map((s) => [s.id, fxTierOf(u.id, s.id)]));
}
let FXSI = -1,
  FXPLACE = null, // where the open part's row was on screen when it was opened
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
// a unit open is one step in the browser's history, so Back leaves the unit, not the app
let FXPUSHED = false;
function fxExit(back) {
  if (FXPUSHED && navHist.length) goBack();
  else fxClose(back);
}
// the part of the open unit the child is in (a project, a game, a lesson part), or null on the unit's own page
const fxHere = () => (FXSI >= 0 ? FXALL?.sections?.[FXSI] || null : null);
async function fxOpen(id, straightIn, from, part, sec) {
  if (!DATA.units?.[id]) return toast("This unit isn't in the app yet");
  if (!dkUnitOpen(id)) return dkLocked();
  if (ui.visitAt && ui.visitAt !== "unit|" + id) return visitLeave();
  track("Unit: " + DATA.units[id].title, { unit_id: id });
  const pic = document.getElementById("fxDlg")?.open ? null : growFrom();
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
  if (!d.open) {
    navPush();
    FXPUSHED = true;
  }
  FXSI = -1;
  fxMap();
  d.querySelector(".fxpage").scrollTop = 0; // another unit starts at its top, not where the last one was scrolled to
  const at = part ? FXALL.findIndex((c) => c.key === part) : -1;
  if (at >= 0) {
    // straight to one part (a game from Today), not the front of the unit
    const sec = FXALL[at].sec;
    fxGo(
      FXALL.sections.findIndex((x) => x.id === sec),
      FXALL.filter((c) => c.sec === sec).findIndex((c) => c.key === part),
    );
    FXDIRECT = true;
  } else if (sec && FXALL.sections.some((x) => x.id === sec)) {
    fxGo(
      FXALL.sections.findIndex((x) => x.id === sec),
      0,
    ); // straight to one part (a project, an experiment): IAm then offers that part
  } else if (straightIn) {
    const n = fxProgress(id).next,
      pos = fxSt().pos[id];
    if (n) fxGo(n.i, pos?.s === n.i ? pos.c || 0 : 0);
  }
  if (FXSI < 0) growInto(pic, d.querySelector(".fxcover"));
  tutOffer(u, fxHere()); // also when a button sends the child straight into a part: IAm then offers that part
  updBack(); // the Back button at the top shows while a unit is open
  clearInterval(FXTICK);
  FXTICK = setInterval(() => {
    // a unit left open with nobody there (no touch, key or scroll for 20 minutes) is not study time
    if (!d.open || FXSI < 0 || document.visibilityState !== "visible" || Date.now() - lastTouch > 12e5) return;
    const F = fxSt(),
      T = (F.time[u.id] = F.time[u.id] || {}),
      k = FXALL.sections[FXSI].id;
    T[k] = (T[k] || 0) + 5;
    const Dy = (F.day[u.id] = F.day[u.id] || {});
    Dy[today] = (Dy[today] || 0) + 5;
    addMins(unitBy("unit|" + u.id)?.subj, 5);
    if (T[k] >= FXSTAY)
      d.querySelectorAll(`.fxrow [data-fx="did"][data-id="${CSS.escape(k)}"]:disabled`).forEach((b) => {
        b.disabled = false;
        b.nextElementSibling.remove();
      });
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
    main = SL.filter((s) => fxTierOf(u.id, s.id) !== "opt"),
    done = main.filter((s) => fxSecState(u, s) === "done").length;
  // the unit is finished when its Required and Recommended parts are
  return `⏱️ ${fxMin(spent)} · ${done} of ${main.length} required and recommended parts done`;
}
const fxMin = (s) => (s < 60 ? (s ? "under a minute" : "not started") : Math.round(s / 60) + " min");
function fxSecState(u, s) {
  return tutDone(u.id, s) ? "done" : fxSt().time[u.id]?.[s.id] ? "started" : "";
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
    .map(canLine);
  return fxLearnList(L);
}
const canLine = (x) =>
  x
    .replace(/^i can /i, "")
    .replace(/^(?:explain|say|tell|describe|show|know) that /i, "")
    .replace(/^(?:explain|say|tell|describe|show) (why|how|what|which|where|when|who) /i, "$1 ")
    .replace(/^./, (c) => c.toUpperCase());
const fxLearnList = (L) =>
  L.length
    ? `<details class="fxlearn fxfold"><summary>What you will learn</summary><ul>${L.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></details>`
    : "";
// the card at the top of every unit: how much of it to do (folded until it is wanted)
// show every part, only the Required and Recommended ones (what finishes the unit), or only the Optional ones
const fxTierFilter = (f) =>
  `<div class="seg fxtf" role="group" aria-label="Which parts to show">${[
    ["main", "The path"],
    ["opt", "Optional"],
    ["all", "All parts"],
  ]
    .map(([v, n]) => `<button aria-pressed="${f === v}" data-fx="tierf" data-v="${v}">${n}</button>`)
    .join("")}</div>`;
// the Main flow runs in one order in every unit: do, think, learn, do, learn, think, play, think, test. Each kind of part belongs to a stage.
const FXMAIN = [
  "intro",
  "activities",
  "story",
  "explanations",
  "sims",
  "experiments",
  "how_we_found_out",
  "ask_kids",
  "games",
  "roots",
  "big_questions",
  "again",
  "teach",
  "quiz",
];
const FXSTAGE = {
  activities: "Do",
  experiments: "Do",
  worksheets: "Do",
  projects: "Do",
  challenges: "Do",
  ask_kids: "Think",
  story: "Think",
  roots: "Think",
  big_questions: "Think",
  again: "Think",
  teach: "Teach",
  explanations: "Learn",
  sims: "Learn",
  how_we_found_out: "Learn",
  games: "Play",
  quiz: "Test",
};
// the parts of a unit's Main flow (Required and Recommended, plus the story, the opening question asked again, teaching it, and
// an Optional experiment, activity and game when
// the unit has no other of that kind) or Optional tab (everything else), in the order they are taught there (indexes into the
// unit's parts)
const fxTabOrder = (u, SL, f) => {
  if (f === "all") return [];
  const late = DATA.units[u.id]?.late || [],
    at = ({ kind: k, id }) => {
      if (late.includes(id)) return FXLATE(FXMAIN);
      const i = FXMAIN.indexOf(k);
      return k === "mine" ? FXMAIN.length : i < 0 ? FXMAIN.indexOf("games") + 0.5 : i;
    },
    inMain = (s) => fxTierOf(u.id, s.id) !== "opt" || ["story", "again", "teach", "mine"].includes(s.kind),
    pick = SL.map((s, i) => i).filter((i) => inMain(SL[i])),
    main = ["activities", "experiments", "games"]
      .map((k) => SL.findIndex((s, i) => s.kind === k && !pick.some((j) => SL[j].kind === k)))
      .filter((i) => i >= 0)
      .concat(pick)
      .sort((a, b) => at(SL[a]) - at(SL[b]) || a - b);
  return f === "main"
    ? main
    : SL.map((s, i) => i)
        .filter((i) => !main.includes(i))
        .sort((a, b) => fxRank(SL[a]) - fxRank(SL[b]));
};
function fxHowTo() {
  return `<details class="fxway fxfold"><summary>How to use this unit</summary><ul><li><b>The path.</b> Start here. Do these parts in order and you have learned the unit.</li><li><b>Optional.</b> More to explore: activities, games, videos, stories and more. Pick what you enjoy or need.</li></ul></details>`;
}
// a video's thumbnail becomes the YouTube player (unit cards and chapter pages)
function ytPlay(b) {
  const v = b.parentNode;
  v.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(v.dataset.yt)}?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Video"></iframe>`;
}
// a video card: the player when we have the video, a YouTube search when we only know what to look for
function fxVidCard(v, eyebrow) {
  return `<div class="fxtxt"><span class="fxeb">${eyebrow}</span><h2>${esc(v.title)}</h2>${v.youtube ? `<div class="fxvid" data-yt="${esc(v.youtube)}" style="background-image:url('https://i.ytimg.com/vi/${esc(v.youtube)}/hqdefault.jpg')"><button class="fxb" data-fx="play">▶ Play here</button></div><a class="fxsm" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v=${esc(v.youtube)}">Open on YouTube</a>` : `<a class="fxb" target="_blank" rel="noopener" href="https://www.youtube.com/results?search_query=${encodeURIComponent(v.title + " " + v.channel)}">Find it on YouTube</a>`}<p class="fxsm">${esc(v.why)}</p></div>`;
}
/* How many minutes to go on with this unit today: what is left of the subject's daily time (Plan settings, fxCap) after
   everything done in the subject today, or what is left of the unit's Main flow, whichever is less. To the nearest 5 */
function fxTodayMins(u, main) {
  const F = fxSt(),
    sj = u.id.split(".")[0],
    spent = Object.keys(F.day)
      .filter((id) => id.startsWith(sj + "."))
      .reduce((n, id) => n + (F.day[id][today] || 0) / 60, 0),
    left = main.reduce(
      (n, s) => n + (fxSecState(u, s) === "done" ? 0 : Math.max(1, s.mins - (F.time[u.id]?.[s.id] || 0) / 60)),
      0,
    );
  return Math.max(0, Math.round(Math.min(fxCap({ subj: sj }) - spent, left) / 5) * 5);
}
/* On a tablet or laptop the lesson has columns: its parts on the left, the open part in the middle, and on a laptop IAm and
   the family's notes on the right. On a phone only the middle one shows, with the parts listed in it. */
const fxHasPlan = () => matchMedia("(min-width: 740px) and (min-height: 481px)").matches,
  fxHasSide = () => matchMedia("(min-width: 1200px) and (min-height: 481px)").matches;
function fxPlan(u, open) {
  const SL = FXALL.sections,
    f = ui.fxF || "main",
    L = f === "all" ? SL.filter((s) => s.id !== "explanations_more") : fxTabOrder(u, SL, f).map((i) => SL[i]),
    main = fxTabOrder(u, SL, "main").map((i) => SL[i]),
    now = f === "main" ? fxTodayParts(u, main) : [],
    later = now.length ? L.find((s) => fxSecState(u, s) !== "done" && !now.includes(s)) : null,
    done = main.filter((s) => fxSecState(u, s) === "done").length;
  return `<button class="link sm" data-fx="close">${icon("back")}Leave this lesson</button><h2>${esc(u.title.split(":")[0])}</h2><p class="fxsm">${done} of ${main.length} parts of the path done</p><div class="fxbar"><i style="width:${(100 * done) / main.length}%"></i></div>${fxTierFilter(f)}<button class="fxabout${open < 0 ? " now" : ""}" data-fx="map">About this lesson</button><ol>${L.map(
    (s, n) => {
      const i = SL.indexOf(s);
      return `${s === now[0] ? `<li class="fxwhen">Today</li>` : s === later ? `<li class="fxwhen">After today</li>` : ""}<li><button data-fx="sec" data-s="${i}" class="${fxSecState(u, s)}${i === open ? " now" : ""}" style="--kc:${fxKC(s.kind)[2]}"><i>${fxSecState(u, s) === "done" ? icon("check") : n + 1}</i><span>${esc(s.title)}</span><em>${s.mins} min</em></button></li>`;
    },
  ).join("")}</ol>`;
}
const fxSide = (u) =>
  `<h2>IAm is with you</h2><p class="fxsm">He knows this lesson. Ask him anything.</p><button class="btn line" data-fx="tutor">Have IAm teach me</button><div class="iamasks">${IAM_ASKS.unit.map((q) => `<button class="chip" data-fx="ask" data-q="${esc(q)}">${esc(q)}</button>`).join("")}</div><button class="fxaskbox" data-fx="ask">Type or speak…</button>`;
// what the family wants to remember about a lesson: kept with it, and shown wherever the lesson is open
const fxNoteBox = (u) =>
  `<label class="fxnote"><b>Our notes</b><textarea rows="4" data-fxnote="${esc(u.id)}" placeholder="What did they say? What will you try next?">${esc(fxSt().note[u.id]?.text || "")}</textarea></label>`;
function fxNoteSave(e) {
  const b = e.target.closest?.("[data-fxnote]");
  if (!b) return;
  fxSt().note[b.dataset.fxnote] = { text: b.value, ts: Date.now() };
  document.querySelectorAll("[data-fxnote]").forEach((x) => x !== b && (x.value = b.value));
  save();
}
// the parts of the path that fit in today's time, in order
function fxTodayParts(u, main) {
  const mins = fxTodayMins(u, main);
  return main
    .filter((s) => fxSecState(u, s) !== "done")
    .filter((s, i, L) => L.slice(0, i).reduce((n, x) => n + x.mins, 0) < mins);
}
function fxDraw(open, cards) {
  const u = FXU,
    F = fxSt(),
    SL = FXALL.sections,
    old = document.querySelector("#fxDlg .fxpage"),
    y = old?.scrollTop || 0,
    planY = old?.querySelector(".fxplan")?.scrollTop || 0,
    T = F.time[u.id] || {},
    done = SL.filter((s) => fxSecState(u, s) === "done").length,
    pos = F.pos[u.id],
    spent = Object.values(T).reduce((a, b) => a + b, 0),
    cls = +u.id.slice(-1),
    TR = fxTiers(u, SL),
    main = fxTabOrder(u, SL, "main"),
    mainL = main.map((i) => SL[i]),
    todayMin = fxTodayMins(u, mainL),
    todayL = fxTodayParts(u, mainL),
    F0 = ui.fxF || "main",
    side = F0 === "all" ? SL.filter((s) => s.id !== "explanations_more") : fxTabOrder(u, SL, F0).map((i) => SL[i]), // All parts shows every core idea in one part
    shown = (s) => side.includes(s),
    ref = onDkTrack() ? "" : unitRef(u.id),
    groups = [
      ...new Set(
        SL.slice()
          .sort((a, b) => fxRank(a) - fxRank(b))
          .map((s) => fxGroup(s.kind)),
      ),
    ],
    meta = (s) => `${s.mins} min${T[s.id] ? ` · ${fxMin(T[s.id])} spent` : ""}`;
  const asked = firstSentence(u.summary.text),
    ask = asked.endsWith("?") ? asked : "",
    mainDone = mainL.filter((s) => fxSecState(u, s) === "done").length,
    over = rank[fxUnitSt("unit|" + u.id)] >= 2,
    // the big button: back to the place they left, else the first part of the path not done
    at = pos && typeof pos === "object" && SL[pos.s] ? pos : { s: Math.max(0, SL.indexOf(todayL[0] || mainL[0])) },
    go = `<button class="btn big fxstart" data-fx="sec" data-s="${at.s}" data-c="${at.c || 0}">${over ? "Look at it again" : done || spent ? "Continue" : "Start"}${todayMin && !over ? ` · ${todayMin} min today` : ""}</button>`;
  // n is the part's place in the path; without it (Optional, All parts) the row shows its kind and how much it matters
  const part = (s, n) => {
    const i = SL.indexOf(s),
      st = fxSecState(u, s),
      [, , kc, ki] = fxKC(s.kind),
      head = `<span class="fxpe">${st === "done" ? icon("check") : n || icon(ki)}</span><span class="fxpt"><b>${esc(s.title)}</b><span class="fxmeta">${n ? (FXSTAGE[s.kind] ? FXSTAGE[s.kind] + " · " : "") : `<i class="fxtier" data-t="${TR[s.id]}">${FXTIER[TR[s.id]]}</i> `}${meta(s)}${n && todayL.includes(s) ? " · today" : ""}</span></span>${icon("next")}`;
    return i === open
      ? `<li class="fxpart open ${st}" data-s="${i}" style="--kc:${kc}"><div class="fxpbar"><button class="fxph" data-fx="map" aria-expanded="true">${head}</button>${likeBtn("unit|" + u.id, u.title, "fxpheart", 'data-fx="like"')}<div class="fxbar"><i style="width:0"></i></div></div><div class="fxstack">${cards}</div></li>`
      : `<li class="fxpart ${st}${n && s === todayL[0] ? " upnext" : ""}" data-s="${i}" style="--kc:${kc}"><button class="fxph" data-fx="sec" data-s="${i}" aria-expanded="false">${head}</button>${doneBtn(!!fxSt().done[u.id]?.["man:" + s.id], `data-fx="did" data-id="${esc(s.id)}"${st !== "done" && (T[s.id] || 0) < FXSTAY ? ' disabled title="Open it and stay a minute to mark it done"' : ""}`)}</li>`;
  };
  const d =
    fxShow(`<div class="fxpage"><div class="fxclock" role="status">${fxClock(u)}</div><header class="fxhd">${likeBtn("unit|" + u.id, u.title, "fxlike", 'data-fx="like"')}<button class="likebtn fxshare" data-fx="share" aria-label="Share: ${esc(u.title)}">${icon("share")}</button><button class="fxround" data-fx="close" aria-label="Close this unit">${icon("close")}</button><div class="fxcover">${fxCoverPic(u)}</div>
    <div class="fxtitle"><span class="fxeb2">${esc(u.id.split(".")[1].replace(/-/g, " "))} · Level ${cls}</span><h1>${esc(u.title)}</h1>
    <div class="fxgo">${go}<button class="btn big line" data-fx="tutor">Have IAm teach me</button></div></div></header>
    <div class="fxcols"><div class="fxcol"><div class="fxaskrow"><div>${ask ? `<h2>${esc(ask)}</h2>` : ""}<p class="fxsum">${esc(u.summary.text.slice(ask.length).trim())}</p><button class="link sm" data-fx="sum">Read all</button></div>${fxStar()}</div>${fxBuildsOn(u)}
    ${done || spent ? `<div class="fxbar"><i style="width:${(100 * mainDone) / mainL.length}%"></i></div><p class="fxsm">${mainDone} of ${mainL.length} parts of the path done${spent ? ` · ${fxMin(spent)} spent` : ""}. ${fxScore(u)}</p>` : ""}
    ${over ? `<p class="fxsm">✓ This unit counts as done and comes back in the refresher.</p>` : ""}
    <div class="fxjump">${(F0 === "main" ? [] : groups).map((g) => `<button data-fx="jump" data-g="${g}" style="--kc:${FXKC[g][2]}">${icon(FXKC[g][3])}${FXKC[g][4]}</button>`).join("")}</div>
    ${fxTierFilter(F0)}
    ${F0 === "main" ? `<section class="fxgroup"><h2>The path<span>${mainL.length} parts</span></h2><ol class="fxparts fxpath">${mainL.map((s, i) => part(s, i + 1)).join("")}</ol></section>` : ""}${(F0 ===
    "main"
      ? []
      : groups
    )
      .map((g) => {
        const L = SL.filter((s) => fxGroup(s.kind) === g && shown(s)).sort((a, b) => fxRank(a) - fxRank(b)),
          n = L.filter((s) => fxSecState(u, s) === "done").length;
        return !L.length
          ? ""
          : `<section class="fxgroup" data-g="${g}" style="--kc:${FXKC[g][2]}"><h2>${icon(FXKC[g][3])}${FXKC[g][4]}<span>${n ? `${n} of ${L.length} done` : `${L.length} part${L.length === 1 ? "" : "s"}`}</span></h2><ol class="fxparts">${L.map((s) => part(s)).join("")}</ol></section>`;
      })
      .join("")}
    ${fxNoteBox(u)}
    ${lensCard(u)}${fxLearn(u)}${fxHowTo()}${ref ? `<p class="fxmeta">${esc(ref)}</p>` : ""}
    <p class="fxsm"><button class="link xs" data-fx="unitdone">${fxSt().done[u.id]?.["unit:man"] ? "Undo mark as done" : "Already know this? Mark the unit done"}</button></p>${fxUnitLinks(u)}${fxAlso(u)}</div>
    <aside class="fxplan" aria-label="Lesson plan">${fxPlan(u, open)}</aside><aside class="fxside" aria-label="IAm and your notes">${fxSide(u)}${fxNoteBox(u)}</aside></div></div>`);
  d.querySelector(".fxpage").scrollTop = y;
  d.querySelector(".fxplan").scrollTop = planY;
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
  return r?.offsetParent ? r.getBoundingClientRect().top - pg.getBoundingClientRect().top : null; // null too when the row is in the left column instead
}
// after a redraw, move the page so the row is where it was (place); with no earlier place, bring it to the top
function fxHoldRow(row, place) {
  const pg = row.closest(".fxpage");
  if (fxHasPlan()) pg.scrollTop = 0;
  else if (place == null) row.scrollIntoView({ block: "start" });
  else pg.scrollTop += row.getBoundingClientRect().top - pg.getBoundingClientRect().top - place;
}
// the unit's page with every part folded; the part folded away is back where it was on screen when it was opened
function fxMap() {
  FXDIRECT = false;
  const was = FXSI;
  FXSI = -1;
  fxUnwatch();
  voxCtl("stop");
  const d = fxDraw(-1, "");
  if (was >= 0 && !fxHasPlan()) fxHoldRow(d.querySelector(`.fxpart[data-s="${was}"]`), FXPLACE);
  else d.querySelector(".fxpage").scrollTop = 0;
}
// unfold part `si` in place, with its cards in one column, and go to card `ci`
// things to do with your hands are done when the family says so, not when the page has been scrolled to the end
const FXDO = ["experiments", "projects", "activities", "games", "challenges"];
// parts whose work is the answers: answering what they ask is as good as reading to the end
const FXANS = ["quiz", "worksheets"];
// the one Done button, at the foot of a part's last card: tap it to mark the part done, tap again to take it back
function fxDoneRow(u, s) {
  const on = !!fxSt().done[u.id]?.["man:" + s.id],
    ready = on || (fxSt().time[u.id]?.[s.id] || 0) >= FXSTAY;
  return `<div class="fxrow">${doneBtn(on, `data-fx="did" data-id="${esc(s.id)}"${ready ? "" : " disabled"}`)}${ready ? "" : `<span class="fxsm">Opens after a minute in this part</span>`}</div>`;
}
// a folded part's row has its own Done button beside the arrow; it waits until the family has spent a minute inside that part
const FXSTAY = 60;
function fxShowSection(si, ci) {
  const u = FXU,
    F = fxSt(),
    SL = FXALL.sections,
    s = SL[si],
    place = fxRowTop(si);
  if (!s) return fxMap();
  // kept on the screen: a part opened from the Start or Next button can have its row above or below what is in view
  if (!document.querySelector(`.fxpart.open[data-s="${si}"]`))
    FXPLACE =
      place == null ? null : Math.min(Math.max(place, 60), document.querySelector(".fxpage").clientHeight * 0.55);
  // a part the shown tab does not list (a saved place, a link) opens in the tab that does
  if (!(ui.fxF === "all" ? s.id !== "explanations_more" : fxTabOrder(u, SL, ui.fxF || "main").includes(si)))
    ui.fxF = fxTabOrder(u, SL, "main").includes(si) ? "main" : "opt";
  FXSI = si;
  fxUnwatch();
  // on the All parts tab the optional core ideas return to their place, so the part holds every card
  const joined = ui.fxF === "all" && s.id === "explanations",
    pos = (c) => (c.key.startsWith("expl.") ? +c.key.split(".")[1] : c.key === "agreed" ? 1e3 : -1),
    body = FXALL.filter((c) => c.sec === s.id || (joined && c.sec === "explanations_more")).sort((x, y) =>
      joined ? pos(x) - pos(y) : 0,
    );
  FXCARDS = body;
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
          `<section class="fxc${F.done[u.id]?.[c.key] ? " isdone" : ""}" data-i="${i}" data-key="${esc(c.key)}">${`<div class="fxch"><span class="fxmeta">${c.label || (last > 0 ? `${i + 1} of ${last + 1}` : "")}</span><button data-fx="save" aria-label="Save this card" aria-pressed="${!!F.saved[u.id]?.[c.key]}">${F.saved[u.id]?.[c.key] ? "❤️" : "🤍"}</button><button data-fx="read" aria-label="Read this card aloud">🔊</button></div>`}${c.html.replace(/<span class="fxeb">([^<]*)<\/span>/, (m, t) => (same(t) ? "" : m))}${i === last ? fxDoneRow(u, s) : ""}</section>`,
      ).join(""),
    ),
    page = d.querySelector(".fxpage"),
    li = d.querySelector(".fxpart.open"),
    bar = li.querySelector(".fxbar i"),
    at = (i) => {
      FXCUR = i;
      bar.style.width = (100 * (i + 1)) / FXCARDS.length + "%";
      fxSt().pos[u.id] = { s: si, c: i, k: s.kind, t: Date.now() };
      save();
    };
  // the card crossing a line a third of the way down the screen is the one being read
  const reading = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && at(+e.target.dataset.i)), {
    root: page,
    rootMargin: "-30% 0px -60% 0px",
  });
  li.querySelectorAll(".fxc").forEach((c) => reading.observe(c));
  // each part ends with a button into the next one of its tab; the Main flow ends by leading, plainly marked, into the Optional one
  const f = ui.fxF || "main",
    order = fxTabOrder(u, SL, f),
    nx = order[order.indexOf(si) + 1];
  if (order.includes(si))
    li.querySelector(".fxstack").insertAdjacentHTML(
      "beforeend",
      nx >= 0
        ? `<div class="fxnext"><p class="fxsm">Next: ${esc(SL[nx].title)}</p><button class="btn big fxstart" data-fx="sec" data-s="${nx}">${icon("next")}Next part</button></div>`
        : f === "main" && fxTabOrder(u, SL, "opt").length
          ? `<div class="fxnext"><p class="fxsm">That is the end of the path. What comes next is optional: more core ideas and extra parts, for when there is time and interest.</p><button class="btn big fxstart" data-fx="deeper">${icon("next")}Optional: go deeper</button></div>`
          : `<button class="btn big fxstart" data-fx="map">${icon("check")}Back to the unit</button>`,
    );
  loopFill();
  FXOBS = [reading];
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
// back is true when the family closed the unit itself (the close button, Escape, back): the sheet it was opened from comes back
function fxClose(back) {
  FXPUSHED = false;
  FXDIRECT = false;
  clearInterval(FXTICK);
  teachStop();
  save();
  voxCtl("stop");
  fxUnwatch();
  const d = document.getElementById("fxDlg");
  if (d?.open) {
    document.querySelector("#fxChat.beside[open]")?.close();
    d.close();
    render(); // the screen behind shows what was just done: the refresher list, the next lesson, the counts
    if (back && FXSHEET) {
      ui.sheet = FXSHEET;
      sheet.showModal();
      renderSheet(true);
      updBack();
    }
  }
  FXSHEET = null;
  updBack();
}
function fxCardText(sec) {
  const c = FXCARDS[+sec.dataset.i];
  if (c?.step)
    return [c.step.know, c.step.kid, sec.querySelector(".fxafter[open]") && c.step.after].filter(Boolean).join(" ");
  // the whole card as it reads on screen in this mode, without its labels ("Part 2 of 36", "ACTIVITY")
  const el = sec.querySelector(".fxtxt,.fxflip")?.cloneNode(true);
  el?.querySelectorAll(`.fxeb,.fxkp,.fxloop,[hidden]`).forEach((x) => x.remove());
  return readable(el);
}
// a question's right answer, in words
function fxAnswerText(it) {
  const o = it.opts || it.options;
  if (it.t === "truefalse") return it.a ? "True" : "False";
  if (it.t === "fill") return fillShow(it);
  return String(o && typeof it.a === "number" ? o[it.a] : Array.isArray(it.a) ? it.a[0] : it.a);
}
function fxRecordAnswer(u, key, ok, q) {
  const F = fxSt(),
    again = key.startsWith("rf."),
    qk = again ? key.split("~")[1] : key,
    it = fxFindItem(u, qk),
    ans = it ? fxAnswerText(it) : "",
    k = "unit|" + u.id,
    text = it?.p || q;
  if (again) {
    qRecord({ id: qid(k, text), k, q: text, a: ans, fx: qk }, ok);
    save();
    return ok;
  }
  const sc = (F.score[u.id] = F.score[u.id] || { r: 0, w: 0 });
  const D = (F.done[u.id] = F.done[u.id] || {}),
    was = D["q:" + key];
  if (was === 1 && ok) return null; // right again: nothing new to say
  // the latest answer is the one that counts, so a second try can put a question right
  if (was) sc[was === 1 ? "r" : "w"]--;
  sc[ok ? "r" : "w"]++;
  D["q:" + key] = ok ? 1 : -1;
  const sec = FXALL.sections?.[FXSI]?.title;
  qRecord({ id: qid(k, text), k, q: text, a: ans, fx: key, sec, why: it?.why }, ok);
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
h1{font:400 28px/1.15 'Rozha One',serif;margin:12px 0 2px}.sub{margin:0 0 6px;color:#646985}.pic{width:90mm}.pic img{width:100%;height:100%}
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
  if ((it.t === "mcq" || it.t === "odd") && o)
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
    return `<div class="order">${fxShuffle(it.items || it.a, key)
      .map((x) => `<div><i></i>${esc(x)}</div>`)
      .join("")}</div>`;
  if (it.t === "perspective")
    return `<div class="views">${it.views.map((v) => `<p><span class="pick"></span><b>${esc(v.who)}:</b> ${esc(v.says)}</p>`).join("")}</div><p>${esc(it.ask)}</p>${lines(it.lines || 5)}`;
  if (it.t === "forces")
    return `<div class="bank">${o.map((x) => `<span>${esc(x)}</span>`).join("")}</div><div class="box"></div>`;
  if (it.t === "draw" || it.t === "label") return `<div class="box"></div>`;
  return lines(it.lines || 3);
}
/* the answer to a pick-one question: the option it points to, or (an odd-one-out with no options) the answer as written */
const fxWsPick = (it) => (typeof it.a === "number" ? (it.opts || it.options)[it.a] : it.a);
/* a worksheet question's answer as one line of text, by question type */
const FX_WS_ANSWER = {
  mcq: (it) => fxWsPick(it),
  odd: (it) => fxWsPick(it),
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
  order: (it) => fxInOrder(it).join(" → "),
  forces: (it) => it.a.map((f) => f.name + " " + f.dir).join(", "),
};
function fxWsAnswer(it) {
  const f = FX_WS_ANSWER[it.t],
    a = f ? f(it) : Array.isArray(it.a) ? it.a.join(" / ") : String(it.a ?? "");
  return `<b>${esc(a)}</b>${it.why ? ` ${esc(it.why)}` : ""}`;
}
function fxWsPrintDoc(u, w) {
  const head = `<header><div class="brand"><b>Deep</b>Kids <span>Gurukul</span></div><div>Name: ______________ &nbsp; Date: ________</div></header>`;
  return `<!doctype html><meta charset="utf-8"><title>${esc(w.title)}</title><link href="/media/fonts/fonts.css" rel="stylesheet"><style>${FSVARS}${WS_PRINT_CSS}</style>
  ${head}<h1>${esc(w.title)}</h1><p class="sub">${esc(u.title)} · ${w.items.length} questions · about ${w.mins} minutes</p>
  <ol class="q">${w.items.map((it, i) => `<li><p>${esc(it.p.replace(/_{2,}/g, "__________"))}</p>${u.img?.[`ws.${w.id}.${i}`] ? fxPrintPic(u.img[`ws.${w.id}.${i}`]) : ""}${fxWsItem(it, w.id + i)}</li>`).join("")}</ol>
  <div class="foot">DeepKids Gurukul · ${esc(u.title)}</div>
  <section class="ans">${head}<h1>Answers, for grown-ups</h1><p class="sub">${esc(w.title)}</p><ol>${w.items.map((it) => `<li>${fxWsAnswer(it)}</li>`).join("")}</ol></section>`;
}
// who made the pictures on a game's pieces, said once for the whole set: a piece is too small to carry its own
const fxPieceCredits = (g) => {
  const who = [...new Set(g.printables.flatMap((p) => p.items.map((x) => x.img?.credit).filter(Boolean)))];
  return who.length ? "Pictures: " + who.map(esc).join(" · ") : "";
};
/* A game piece is text, or a card with a front and a back ({f, b}); on screen a two-sided card turns over when tapped */
// the look of a set of pieces: a token is a small circle only when a number or a letter or two is all that is on it
const fxPieceKind = (p) =>
  p.kind === "tokens" && p.items.some((it) => String(it.f ?? it).length > 3) ? "" : p.kind.replace(/\W/g, "");
function fxPiece(it, j, kind) {
  // an item is text, {f, img} for a card with a picture, or {f, b, img?} for a two-sided card
  const two = it.b != null,
    front = it.f != null ? `${it.img ? fxImg({ img: { c: it.img } }, "c", "", "fxcard") : ""}${esc(it.f)}` : esc(it);
  return `<div class="fxpc${two ? " two" : ""}" data-fx="flip" style="--h:${(j * 47) % 360}">${two ? `<span class="pcf">${front}</span><span class="pcb">${esc(it.b)}</span>` : front}</div>`;
}
/* The game's print-out. Two-sided cards come first, a page of fronts then a page of their backs, each row mirrored so a
   back lands behind its own front when the sheet is printed on both sides (or turned over and fed in again);
   the rules and the one-sided pieces follow */
function fxGamePrintDoc(g) {
  const PER = 20,
    cell = (t, img) => `<div class="pc">${img ? fxPrintPic(img) : ""}${esc(t)}</div>`,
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
  const credits = fxPieceCredits(g),
    rest = `<section><h1>${esc(g.title)}</h1>${tip}<h3>Rules</h3><ol>${g.rules.map((r) => `<li>${esc(r)}</li>`).join("")}</ol>${one.map((p) => `<h3>${esc(p.title)}</h3><div class="grid loose">${p.items.map((x) => cell(x.f ?? x, x.img)).join("")}</div>`).join("")}${credits && `<p class="credit">${credits}</p>`}</section>`;
  return `<!doctype html><meta charset="utf-8"><title>DeepKids</title><style>${FSVARS}@page{size:A4;margin:12mm}body{font:15px/1.5 Nunito,system-ui,sans-serif;margin:0}li{margin:10px 0}.sheet{page-break-after:always}.tag{font:700 12px sans-serif;color:#666;margin:0 0 6px}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}.sheet .pc{height:48mm}.pc{border:2px dashed #999;border-radius:10px;padding:8px;min-height:90px;font:600 14px sans-serif;display:flex;align-items:center;justify-content:center;text-align:center;box-sizing:border-box}.pc.blank{border-color:transparent}.sheet .pc{flex-direction:column;gap:4px}.pic{position:relative;overflow:hidden;width:min(100%,calc(30mm*var(--ar,1.333)));aspect-ratio:var(--ar,1.333);border-radius:6px}.pic img{position:absolute;width:100%;height:100%}.pic img.trim{max-width:none}.credit{font-size:10px;color:#777}.loose .pc{display:block;text-align:left}.tip{border:2px solid #e8a317;border-radius:10px;padding:10px;margin:10px 0}</style>${sheets}${rest}`;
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
      : `${icon("again")} Added to your refresher list. Practise it later from <b>Plan → Lessons → Refresher</b>.`;
  if (n.innerHTML) q.appendChild(n);
}
// under the title: a way back to the unit the family came from, or the earlier class's unit this one builds on
function fxBuildsOn(u) {
  if (FXFROM && DATA.units?.[FXFROM])
    return `<p class="fxsm fxbuilds"><button class="link" data-fx="backunit" data-u="${esc(FXFROM)}">← Back to ${esc(DATA.units[FXFROM].title)}</button></p>`;
  const id = fxEarlier(u),
    e = id && rank[fxUnitSt("unit|" + id)] < 2 ? DATA.units[id] : null;
  return e
    ? `<p class="fxsm fxbuilds">This builds on ${uwLvl(id)}: <button class="link" data-fx="goto" data-u="${esc(id)}">${esc(e.title)}</button>. If ${esc(S.child || "your child")} has not met those ideas yet, start there, then come back. If they have, carry on.</p>`
    : "";
}
// under every unit: what it builds on, where it goes further, and what it connects to. The curriculum's own links come
// first (DATA.units[id].links), then the same subtopic in earlier and later classes and the neighbours in the topic; a
// unit shows once, in the first group that has it.
function fxUnitLinks(u) {
  const line = (id) => id.replace(/\.L\d+$/, ""),
    lv = (id) => +id.split(".L")[1],
    topic = u.id.split(".")[1],
    L = DATA.units[u.id]?.links || {},
    all = Object.keys(DATA.units || {}),
    same = all.filter((id) => line(id) === line(u.id) && id !== u.id).sort((a, b) => lv(a) - lv(b)),
    near = all.filter((id) => id.split(".")[1] === topic && line(id) !== line(u.id) && lv(id) === lv(u.id)).slice(0, 6),
    seen = new Set([u.id]),
    make = strmFor(u.id),
    row = (id, tag) =>
      `<button class="menurow" data-fx="goto" data-u="${esc(id)}"><span><b>${esc(DATA.units[id].title)}</b><br><span class="xs muted">${tag} · ${esc(SUBJ[id.split(".")[0]] || "")} · Level ${lv(id)}${rank[fxUnitSt("unit|" + id)] >= 2 ? " · ✓ done" : ""}</span></span></button>`,
    sec = (h, ids, tag) => {
      const D = [...new Set(ids)].filter((id) => !seen.has(id));
      D.forEach((id) => seen.add(id));
      return D.length ? `<h3>${h}</h3><div class="col">${D.map((id) => row(id, tag)).join("")}</div>` : "";
    };
  const inner =
    sec("Before this", [...(L.pre || []), ...same.filter((id) => lv(id) < lv(u.id))], "Builds on") +
    sec("Going further", [...(L.deep || []), ...same.filter((id) => lv(id) > lv(u.id))], "Goes deeper") +
    sec("Connects to", [...(L.wide || []), ...near], "Connected") +
    (make.length
      ? `<h3>In Streams</h3><div class="col">${make.map((B) => `<button class="menurow" data-fx="make" data-id="${esc(B.id)}"><span><b>${esc(B.name)}</b><br><span class="xs muted">${strmOf(B).name} in the Stream · Level ${B.level} · ${B.steps.length} steps</span></span></button>`).join("")}</div>`
      : "");
  return inner
    ? `<section class="fxlinked"><h2>More units linked to this one</h2><p>These are separate units, not parts of this one.</p>${inner}</section>`
    : "";
}
// the same unit in an earlier class: what this one builds on
function fxEarlier(u) {
  const line = u.id.replace(/\.L\d+$/, "");
  return Object.keys(DATA.units || {})
    .filter((id) => id.replace(/\.L\d+$/, "") === line && DATA.units[id] && +id.split(".L")[1] < +u.id.split(".L")[1])
    .sort((a, b) => +b.split(".L")[1] - +a.split(".L")[1])[0];
}
// what each button in a unit does, by its data-fx name: (the button, { the unit, its open part, the dialog, the unit's record })
const FXACT = {
  close(b) {
    fxExit(true);
  },
  tutor(b, { u }) {
    fxTutor(u);
  },
  tutoryes(b, { u, a }) {
    tutOfferAnswer(u, a === "tutoryes");
  },
  like(b, { u }) {
    likeToggle("unit|" + u.id);
    // both hearts (the unit's top and the open part's bar) change in place: the family stays where they are
    document.querySelectorAll('#fxDlg [data-fx="like"]').forEach((h) => {
      h.setAttribute("aria-pressed", likeOn("unit|" + u.id));
      h.setAttribute("aria-label", (likeOn("unit|" + u.id) ? "Liked: " : "Like: ") + u.title);
    });
  },
  // a link to another unit opens it; its Back button returns here
  goto(b, { u }) {
    fxOpen(b.dataset.u, false, u.id);
  },
  // a thing to make that goes with the unit: the unit closes and the Stream opens on it
  make(b) {
    fxClose();
    return strmGo(b.dataset.id);
  },
  backunit(b) {
    fxOpen(b.dataset.u);
  },
  unitdone(b, { u, F }) {
    const D = (F.done[u.id] = F.done[u.id] || {});
    if (D["unit:man"]) delete D["unit:man"];
    else {
      D["unit:man"] = today;
      smallWin();
      toast("Marked as done");
    }
    commit();
    return fxDraw(-1, "");
  },
  deeper(b) {
    ui.fxF = "opt";
    return fxGo(fxTabOrder(FXU, FXALL.sections, "opt")[0], 0);
  },
  // a question for IAm from his column: a ready one is sent, the box opens the talk to type in
  ask(b) {
    iamTalk(b.dataset.q);
  },
  tierf(b) {
    ui.fxF = b.dataset.v;
    // with the parts in their own column, the open part stays where it is
    if (fxHasPlan() && FXSI >= 0) return (b.closest(".fxplan").innerHTML = fxPlan(FXU, FXSI));
    return fxDraw(-1, "");
  },
  map(b) {
    fxMap();
  },
  sec(b) {
    fxGo(+b.dataset.s, +(b.dataset.c || 0));
  },
  jump(b, { d }) {
    fxScrollTo([...d.querySelectorAll(".fxgroup")].find((x) => x.dataset.g === b.dataset.g));
  },
  share(b, { u }) {
    shareKey("unit|" + u.id);
  },
  sum(b, { d }) {
    b.textContent = d.querySelector(".fxsum").classList.toggle("open") ? "Show less" : "Read all";
  },
  save(b, { u, F, sec }) {
    const S1 = (F.saved[u.id] = F.saved[u.id] || {}),
      k = sec.dataset.key;
    S1[k] = !S1[k];
    b.textContent = S1[k] ? "❤️" : "🤍";
    b.setAttribute("aria-pressed", !!S1[k]);
    save();
    return S1[k] && toast("Saved");
  },
  read(b, { sec }) {
    speak(fxCardText(sec), sec);
  },
  readall(b, { u }) {
    const sx = +b.dataset.n ? u.more_stories[b.dataset.n - 1] : u.story;
    return speak(sx.title + ". " + sx.text.join(" "), b.closest(".fxstack"));
  },
  flip(b) {
    b.classList.toggle("on");
  },
  vote(b, { sec }) {
    sec.querySelector(".fxreveal").hidden = false;
    b.parentNode.querySelectorAll("button").forEach((x) => (x.disabled = true));
    b.classList.add("on");
  },
  opt(b, { u }) {
    const q = b.closest(".fxq"),
      ok = +b.dataset.i === +q.dataset.a,
      left = [...q.querySelectorAll(".fxopt")].filter((x) => x !== b && !x.disabled);
    // the first answer is the one that is kept; a wrong one gives a clue and another try while there is still a choice to make
    if (!q.dataset.tried) fxNote(q, fxMark(u, q.dataset.key, ok, q.querySelector(".fxqq").textContent), q.dataset.key);
    if (!ok && !q.dataset.tried && left.length > 1) {
      q.dataset.tried = 1;
      b.disabled = true;
      b.classList.add("bad");
      const w = q.querySelector(".fxwhy");
      w.hidden = false;
      w.textContent = fxClue(u, q);
      return sfx("flip");
    }
    q.querySelectorAll(".fxopt").forEach((x, i) => {
      x.disabled = true;
      if (i === +q.dataset.a) x.classList.add("ok");
    });
    b.classList.add(ok ? "on" : "bad");
    const w = q.querySelector(".fxwhy");
    w.hidden = false;
    w.textContent =
      (ok
        ? q.dataset.tried
          ? "✅ Yes, you worked it out! "
          : "✅ Yes! "
        : "Not quite: the right answer is in green. ") + (q.dataset.why || "");
    q.querySelector(".fxach")?.removeAttribute("hidden");
    sfx(ok ? "chime" : "flip");
  },
  fill(b, { u }) {
    const q = b.closest(".fxq"),
      typed = [...q.querySelectorAll("input")],
      ok = JSON.parse(b.dataset.ans).every((A, i) => fillOk(typed[i].value, A));
    const w = q.querySelector(".fxwhy");
    w.hidden = false;
    w.textContent = (ok ? "✅ Yes! " : `The answer: ${b.dataset.say}. `) + b.dataset.why;
    fxNote(q, fxMark(u, q.dataset.key, ok, q.querySelector(".fxqq").textContent), q.dataset.key);
  },
  done(b, { u, F, sec }) {
    const D = (F.done[u.id] = F.done[u.id] || {});
    D[b.dataset.key] = 1;
    save();
    sec.classList.add("isdone");
    smallWin();
    const nx = sec.nextElementSibling;
    return nx && setTimeout(() => fxScrollTo(nx), 250);
  },
  play(b) {
    ytPlay(b);
  },
  sim(b) {
    simOpen(b);
  },
  simreset(b) {
    simReset(b);
  },
  simpick(b) {
    simPick(b);
  },
  m3d(b) {
    const v = b.parentNode;
    v.innerHTML = `<iframe src="https://sketchfab.com/models/${encodeURIComponent(v.dataset.sk)}/embed?autostart=1&ui_infos=0&ui_hint=2" allow="autoplay; fullscreen; xr-spatial-tracking" allowfullscreen title="3D model"></iframe>`;
  },
  print(b) {
    fxPrint(b.dataset.id);
  },
  sheet(b) {
    fxSheet(b);
  },
  askcard(b, { sec }) {
    fxChat(sec ? fxCardText(sec) : "");
  },
  thinkcard(b, { sec }) {
    fxChat(sec ? fxCardText(sec) : "", false, null, b.dataset.q);
  },
  photo(b) {
    fxChat("", true);
  },
};
FXACT.tutorno = FXACT.tutoryes;
function fxClick(e) {
  const b = e.target.closest("[data-fx]");
  if (!b) return;
  const sec = b.closest(".fxc") || document.querySelector(`#fxDlg .fxc[data-i="${FXCUR}"]`),
    u = FXPU[sec?.dataset.uid] || FXU;
  FXACT[b.dataset.fx]?.(b, { u, sec, F: fxSt(), d: document.getElementById("fxDlg"), a: b.dataset.fx });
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
const fxCoreOf = (P) => P.filter((p) => p[10] !== "opt");
const fxCap = (u) => Math.max(20, Math.round(hpdOf(u.subj || "sci") * 60));
// The days a unit was worked on: a day with a part done, a minute or more spent in it, or its session ticked off.
// Every such day is one session, however many parts it held.
function fxWorkedDays(id) {
  const F = fxSt(),
    W = new Set();
  Object.entries(F.day[id] || {}).forEach(([d, secs]) => secs >= 60 && W.add(d));
  Object.entries(F.done[id] || {}).forEach(([k, d]) => k.startsWith("at:") && W.add(d));
  S.log.forEach((l) => l.key === "unit|" + id && l.kind !== "skipped" && W.add(l.date));
  return W;
}
// how many sessions of this unit are over: every earlier day it was worked on, and today if its session is ticked off
const fxLogged = (id) => {
  const ticked = S.log.some((l) => l.date === today && l.key === "unit|" + id && l.kind !== "skipped");
  return [...fxWorkedDays(id)].filter((d) => d < today || (d === today && ticked)).length;
};
// how much of a unit's main parts are done, 0 to 1
function fxCover(u) {
  const X = fxStates(u.c.unit),
    P = fxParts(u),
    core = fxCoreOf(P);
  return core.length ? core.filter((p) => X[P.indexOf(p)] === "done").length / core.length : 0;
}
// A unit stays on Today until its Required and Recommended parts are done, however many days that takes: what is left of
// them is the lesson. (No part is tied to a day; the family goes through them at its own pace.)
function fxDays(u) {
  const id = u.c.unit,
    P = fxParts(u),
    X = fxStates(id),
    left = fxCoreOf(P).filter((p) => X[P.indexOf(p)] !== "done");
  return left.length ? [left] : [];
}
// about how many more days that is at the family's daily minutes: an estimate for the calendar, never a limit
const fxDaysLeft = (u) =>
  Math.max(
    1,
    Math.ceil(
      fxDays(u)
        .flat()
        .reduce((a, p) => a + p[3], 0) / fxCap(u),
    ),
  );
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
      html: `<p class="xs"><button class="link" data-act="fxopen" data-u="${esc(id)}">📚 Open the whole unit: every part, games, worksheets and more</button></p><p class="xs muted">Part ${i + 1} of ${P.length} · ${p[3]} min · ${{ done: "✔ done", pending: "⏳ not finished yet", going: "▶ started", none: "not started" }[fxStates(id)[i]]}</p><button class="btn sm" data-act="fxpart" data-u="${esc(id)}" data-p="${esc(p[0])}">${ic} Open this part</button>`,
    };
  });
}
// On the board track, a family opens the DeepKids units linked to their own boards' chapters; the rest show, locked.
// The DeepKids track opens every unit (TRACKS.md "Who can see what").
// a family on a board (not DeepKids, Unschooling or Waldorf): only they see board chapters in searches and interest matches
const onBoardTrack = () => ["ncert", "cambridge", "nios"].includes(S.board);
const onDkTrack = () => ["combined", "none"].includes(S.board);
function dkUnitOpen(id) {
  if (onDkTrack() || tab === "newunits" || S.linked?.[id]) return true;
  const B = boardsOn();
  return unitChapters(id).some((i) => B.includes(i.board));
}
// the lessons and board chapters that link to a unit
const unitChapters = (id) => DATA.items.filter((i) => (i.c?.units || []).some((x) => x.id === id));
// the picture on a unit's card (app/build/combined/build.py picks it), or the subject's picture if the unit has none
const unitPic = (id) => DATA.units?.[id]?.pic || subjPic(id.split(".")[0]);
// the picture at the top of a unit's page: its cover picture, or else the picture on its card
const fxCoverPic = (u) =>
  fxImg(u.img?.summary ? u : { ...u, img: { summary: unitPic(u.id) } }, "summary", u.summary.art, "fxhero");
// a subject's own picture, for anything without a picture of its own
// a unit picture that fails to load (a pack not ready yet) shows its subject's picture instead
function unitPicFallback(e) {
  const img = e.target,
    id = img.closest?.("[data-u]")?.dataset.u;
  if (img.tagName !== "IMG" || !id || img.dataset.fell) return;
  img.dataset.fell = 1;
  img.src = subjPic(id.split(".")[0]);
}
const subjPic = (s) => `media/ui/subj-${["sci", "math", "eng", "hin", "wml", "wart"].includes(s) ? s : "dks"}.jpg`;
// a lesson's picture: its unit's, or the first unit it links to, or its subject's
const lessonPic = (u) => {
  const id = u.board === "unit" ? u.c?.unit : u.c?.units?.[0]?.id;
  return id ? unitPic(id) : subjPic(u.subj);
};
// a lesson's picture filling its frame, with the credit it must carry in the corner
const coverPic = (u) => {
  const cr = DATA.units?.[u.board === "unit" ? u.c?.unit : u.c?.units?.[0]?.id]?.cr;
  return `<span class="coverpic"><img src="${esc(lessonPic(u))}" alt="" loading="lazy">${cr ? `<span class="fxcredit">${esc(cr)}</span>` : ""}</span>`;
};
// how far through a lesson: the day it is on, how many days it takes, and the share of it done
function lessonFar(u) {
  const n = sessionsFor(u),
    past = u.board === "unit" ? fxLogged(u.c.unit) : done(u.k);
  return { day: Math.min(past + 1, n), n, share: u.board === "unit" ? fxCover(u) : Math.min(1, past / n) };
}
// one lesson as a big picture card: what to do next, on Plan and in the Library
function bigCard(u, eye) {
  const f = lessonFar(u);
  return `<button class="plain bigcard" data-act="chapter" data-k="${esc(u.k)}">${coverPic(u)}<span class="bigin"><span class="bigeye">${esc(eye)}</span><b>${esc(chT(u))}</b><span class="fxbar"><i style="width:${Math.round(100 * f.share)}%"></i></span><span class="xs muted">${statusOf(u.k) === "learning" ? `Day ${f.day} of ${f.n}` : `${f.n} day${f.n > 1 ? "s" : ""}`}</span></span></button>`;
}
const firstSentence = (t) => String(t || "").split(/(?<=[.?!])\s/)[0];
// one card for a unit or lesson in the Library: its picture, title and first line, its board chapter as a small tag,
// a line of short facts (html), a button on the side (side) and a line under it (foot); `like` is the key its heart is for
const unitCard = ({ act, pic, title, gist, tag, facts, side = "", foot = "", locked, like = "" }) =>
  `<div class="fxucard${locked ? " locked" : ""}">${like ? likeBtn(like, title) : ""}<button class="fxopenbtn" ${act}><img src="${esc(pic)}" alt="" loading="lazy"><span class="fxuc"><b>${esc(title)}</b>${locked ? ' <span class="lk">🔒</span>' : ""}${gist ? `<span class="fxgist">${esc(gist)}</span>` : ""}${tag ? `<span class="fxtag">${esc(tag)}</span>` : ""}${facts.some(Boolean) ? `<span class="fxfacts">${facts.filter(Boolean).join(" · ")}</span>` : ""}</span></button>${side}${foot ? `<div class="fxfoot xs">${foot}</div>` : ""}</div>`;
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
      like: k,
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
  const u = await fxLoad(uid).catch(() => null),
    ids = (u?.experiments || []).map((e) => e.id);
  await fxOpen(uid, false, "", "", FXALL?.sections?.find?.((x) => ids.includes(x.id))?.id);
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
    // scrolling past is not reading: a part to read counts once its allocated time has been spent on it;
    // things to do with the hands only when the family says so; answers count for a quiz or worksheet
    stayed = !FXDO.includes(p[2]) && T >= (p[3] || 1) * 60,
    reached = stayed || (FXANS.includes(p[2]) && p[4] > 0 && ok);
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
  // finished: marked by the family, or every main part finished (the extras are optional). Answers never finish a unit: a wrong
  // one goes to the refresher
  const core = P.map((p, i) => [p, X[i]]).filter(([p]) => sp.has(p[0]));
  if (fxSt().done[id]?.["unit:man"] || (core.length && core.every(([, x]) => x === "done"))) return "completed";
  return X.some((x) => x !== "none") || Object.keys(fxSt().done[id] || {}).some((d) => d.startsWith("open:"))
    ? "learning"
    : "none";
}
// the day a unit was finished: when the family marked it, or the last day a part of it was done
function fxFinishedOn(id) {
  const D = fxSt().done[id] || {};
  return (
    D["unit:man"] ||
    Object.keys(D)
      .filter((k) => k.startsWith("at:"))
      .map((k) => D[k])
      .sort()
      .at(-1) ||
    ""
  );
}
// Today ticks a unit's lesson done when its day's parts are all done, or the day's time is used up, whichever comes first
function fxLogSession(id) {
  const u = unitBy("unit|" + id),
    F = fxSt(),
    g = u && fxDays(u)[0];
  if (
    g &&
    !S.tl[today + "|unticked|" + u.k] &&
    !S.log.some((l) => l.date === today && l.key === u.k && l.kind !== "skipped")
  ) {
    if ((F.day[id]?.[today] || 0) >= fxCap(u) * 60) logSession(u, "plan");
  }
  save();
}
// Dates every part that is now done; a part done just now also adds its linked units to the plan
function fxStamp(id) {
  const F = fxSt(),
    D = F.done[id] || {}, // kept only once there is something in it: History asks this of every unit
    parts = DATA.units?.[id]?.parts || [],
    before = new Set(Object.keys(D).filter((k) => k.startsWith("at:")));
  let changed = 0,
    added = 0;
  parts.forEach((p) => {
    if (!D["at:" + p[0]] && fxPS(id, p) === "done") {
      D["at:" + p[0]] = today;
      F.done[id] = D;
      changed = 1;
    }
  });
  if (changed) fxLogSession(id);
  // the last part it needed was finished just now: the whole unit is done
  if (
    changed &&
    document.getElementById("fxDlg")?.open &&
    !fxCoreOf(parts).every((p) => before.has("at:" + p[0])) &&
    rank[fxUnitStOf("unit|" + id)] >= 2
  ) {
    celebrate();
    noteEvent("Unit done: " + DATA.units[id].title);
  }
  parts.forEach((p) => {
    if (before.has("at:" + p[0]) || !D["at:" + p[0]]) return;
    (p[7] || []).forEach((lk) => {
      if (!DATA.units?.[lk]) return;
      const k = "unit|" + lk,
        s = lk.split(".")[0];
      if (!S.subjects.includes(s) || uxNo().includes(lk) || statusOf(k) !== "none" || S.next?.[s]?.includes(k)) return;
      added = 1;
      toast(`${DATA.units[lk].title} goes with this. ${qLinked([unitBy(k)])}`, 6000);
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
  games: "game",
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
// everything with a check-in today: a unit's multi-day part, and a thing to make that takes days
const ongoingNow = (date) => [...fxOngoing(date), ...strmOngoing(date)];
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
        look: t ? t[2] : "",
        key: id + "|" + p[0] + "|" + date,
        open: `data-act="fxpart" data-u="${esc(id)}" data-p="${esc(p[0])}"`,
        checks: (S.fxck || {})[id + "|" + p[0] + "|" + date] || [],
        mins: t ? +t[1] || 5 : 5,
      });
    });
  });
  return out;
}
// ticks a day's check-in, or takes it back: a unit's multi-day part or a thing to make (its key ends in the day), and an
// experiment of the family's own
const fxTick = (key, on) => {
  S.fxck = { ...(S.fxck || {}), [key]: on ? [key.slice(-10)] : [] };
};
const expTick = (x, date, on) => {
  x.checks = [...x.checks.filter((d) => d !== date), ...(on ? [date] : [])].sort();
};
const fxOM = (open) => Math.min(30, 5 + open.filter((e) => e.of).reduce((a, e) => a + e.mins, 0));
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
// what a part needs: things to gather, or to buy where the part gives a shop link
const fxPartPrep = (u, p) =>
  (p[9] || []).flatMap(([it, q, url], i) =>
    it
      ? [
          {
            id: `p|${u.k}|${p[0]}|${i}`,
            kind: url ? "buy" : "act",
            lead: url ? 2 : i === 0 && (p[5] || 1) > 1 ? 1 : 0,
            task: (url ? "Get: " : "Gather: ") + it + (q && !/\(.*\)/.test(it) ? ` (${q})` : ""), // the amount goes in brackets unless the item already says it
            where: url ? "Shop link in the lesson" : `For “${p[1]}”`,
            url,
          },
        ]
      : [],
  );
// "What to buy" in a unit and Shopping are one list: the parts' things bought with the same link
const fxBuyIds = (id, url) => {
  const x = unitBy("unit|" + id);
  return x ? DATA.units[id].parts.flatMap((p) => fxPartPrep(x, p).filter((q) => q.url === url)) : [];
};
const fxBought = (u, b) => {
  const L = fxBuyIds(u.id, b.url);
  return L.length ? L.every(prepGot) : !!S.bought?.[u.id + "|" + b.item] || onShelf(b.item);
};
function fxBuyTick(b) {
  const [id, item] = b.dataset.fxbought.split("|"),
    L = fxBuyIds(id, b.dataset.url);
  S.bought = { ...S.bought, [id + "|" + item]: b.checked ? today : 0 };
  S.prep = { ...S.prep, ...Object.fromEntries(L.map((p) => [p.id, b.checked ? today : 0])) };
  commit();
  toast(b.checked ? "Ticked here and in Shopping" : "Unticked here and in Shopping");
}
const fxPrep = (u, n) => {
  const D = fxDayPlan(u);
  return (D[Math.min(n, D.length) - 1] || []).flatMap((p) => fxPartPrep(u, p));
};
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
    : learnedUnits().length
      ? ""
      : `<section class="card"><b>Nothing to practise yet</b><p class="sm muted">When your child gets a question wrong anywhere, or finishes a unit or chapter, it comes here to practise and review.</p></section>`;
}
