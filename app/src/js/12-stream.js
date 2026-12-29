/* Stream: things to make with your hands, apart from the lessons. Each stream (STREAMS, below) has two things to
   make at each of the five levels. Origami is the first stream, coding without a computer the second.
   An origami build (DATA.stream.origami, written in app/content/stream/origami.json) is a list of steps. A fold is a line
   (a to b) and the corner that moves (p); the paper is folded here, layer by layer, so every picture is drawn from
   the folds themselves and always matches the words. Where the paper is opened or pushed into a new shape, the
   step gives the new layers (set). The paper is a list of layers, bottom first: {p: corners, u: 1 when the
   coloured side faces up, c: crease lines}. */
const ORI_PAPER = {
  square: [
    [0, 0],
    [1, 0],
    [1, 1],
    [0, 1],
  ],
  diamond: [
    [0.5, 0],
    [1, 0.5],
    [0.5, 1],
    [0, 0.5],
  ],
  a4: [
    [0, 0],
    [1, 0],
    [1, 1.414],
    [0, 1.414],
  ],
  half: [
    [0, 0],
    [1, 0],
    [1, 2],
    [0, 2],
  ],
};
// the fills a finished picture may use: the paper's colour, its white side, a face in shadow, a face in the light
const ORI_ART = { u: "oriu", d: "orid", sh: "orish", lt: "orilt" };
// which side of the line a-b the point q is on: above 0 on one side, below 0 on the other
const oriSide = (a, b, q) => (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]);
// q as seen in a mirror standing on the line a-b: where a point lands when the paper is folded on that line
function oriMirror(a, b, q) {
  const dx = b[0] - a[0],
    dy = b[1] - a[1],
    t = ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / (dx * dx + dy * dy);
  return [2 * (a[0] + t * dx) - q[0], 2 * (a[1] + t * dy) - q[1]];
}
// where the line a-b crosses the line through q and r
function oriCross(a, b, q, r) {
  const s = oriSide(a, b, q),
    t = oriSide(a, b, r),
    k = s / (s - t);
  return [q[0] + (r[0] - q[0]) * k, q[1] + (r[1] - q[1]) * k];
}
// the part of a layer's shape on one side of the line a-b (sign 1 or -1)
function oriCut(P, a, b, sign) {
  const out = [];
  P.forEach((q, i) => {
    const r = P[(i + 1) % P.length],
      s = oriSide(a, b, q) * sign,
      t = oriSide(a, b, r) * sign;
    if (s >= 0) out.push(q);
    if ((s > 1e-9 && t < -1e-9) || (s < -1e-9 && t > 1e-9)) out.push(oriCross(a, b, q, r));
  });
  return out;
}
// the part of a crease line on one side of the line a-b, or null when none of it is there
function oriCutLine([q, r], a, b, sign) {
  const s = oriSide(a, b, q) * sign,
    t = oriSide(a, b, r) * sign;
  if (s < 0 && t < 0) return null;
  if (s >= 0 && t >= 0) return [q, r];
  const x = oriCross(a, b, q, r);
  return s >= 0 ? [q, x] : [x, r];
}
const oriArea = (P) =>
  Math.abs(P.reduce((n, q, i) => n + q[0] * P[(i + 1) % P.length][1] - P[(i + 1) % P.length][0] * q[1], 0)) / 2;
function oriHas(P, q) {
  let inside = false;
  P.forEach((s, i) => {
    const r = P[(i + 1) % P.length];
    if (s[1] > q[1] !== r[1] > q[1] && q[0] < s[0] + ((q[1] - s[1]) / (r[1] - s[1])) * (r[0] - s[0])) inside = !inside;
  });
  return inside;
}
// the layers a fold moves: all of them; or the top f.top layers of the pile; or (with f.at) the top n layers lying
// on each point of f.at, counted from the bottom of the pile instead when f.back is set
function oriPicked(L, f) {
  if (f.top) return L.map((x, i) => i).slice(-f.top);
  if (!f.at) return L.map((x, i) => i);
  const at = typeof f.at[0] === "number" ? [f.at] : f.at,
    order = L.map((x, i) => i),
    got = new Set();
  if (!f.back) order.reverse();
  at.forEach((q) =>
    order
      .filter((i) => oriHas(L[i].p, q))
      .slice(0, f.n || 1)
      .forEach((i) => got.add(i)),
  );
  return [...got].sort((x, y) => x - y);
}
/* One fold. The part of each picked layer on p's side of the line turns over onto the other side. A valley fold
   lays it on top of the pile and a mountain fold (m) under it; z keeps it next to the layers it came from, for a
   flap that slips in under others, and mid puts it in the middle of the pile, for a point pushed in between the
   two sides. un folds and opens again, which leaves only a crease line. A layer marked two is coloured on both
   faces (a flap that is really two sheets), so it keeps its colour when it turns over. */
function oriFold(L, f) {
  const sign = oriSide(f.a, f.b, f.p) > 0 ? 1 : -1,
    pick = oriPicked(L, f),
    moved = [],
    kept = L.map((x, i) => {
      if (!pick.includes(i)) return x;
      if (f.un) {
        const c = oriReach([x.p], f.a, f.b);
        return c ? { ...x, c: [...(x.c || []), c] } : x;
      }
      const go = oriCut(x.p, f.a, f.b, sign);
      if (oriArea(go) < 1e-6) return x;
      moved.push({
        p: go.map((q) => oriMirror(f.a, f.b, q)).reverse(),
        u: x.two || !x.u ? 1 : 0,
        two: x.two,
        c: (x.c || [])
          .map((c) => oriCutLine(c, f.a, f.b, sign))
          .filter(Boolean)
          .map((c) => c.map((q) => oriMirror(f.a, f.b, q))),
      });
      const stay = oriCut(x.p, f.a, f.b, -sign);
      return oriArea(stay) < 1e-6
        ? null
        : { ...x, p: stay, c: (x.c || []).map((c) => oriCutLine(c, f.a, f.b, -sign)).filter(Boolean) };
    });
  if (f.un || !moved.length) return kept;
  moved.reverse();
  const at = f.mid ? kept.length >> 1 : f.z ? (f.m ? pick[0] : pick[pick.length - 1] + 1) : f.m ? 0 : kept.length;
  return [...kept.slice(0, at), ...moved, ...kept.slice(at)].filter(Boolean);
}
// the stretch of the line a-b that lies across the shapes, as two end points, or null when it misses them all
function oriReach(shapes, a, b) {
  const dx = b[0] - a[0],
    dy = b[1] - a[1],
    ts = [];
  shapes.forEach((P) =>
    P.forEach((q, i) => {
      const r = P[(i + 1) % P.length],
        s = oriSide(a, b, q),
        t = oriSide(a, b, r);
      if (s > 0 !== t > 0) {
        const x = oriCross(a, b, q, r);
        ts.push(((x[0] - a[0]) * dx + (x[1] - a[1]) * dy) / (dx * dx + dy * dy));
      }
    }),
  );
  if (ts.length < 2) return null;
  const lo = Math.min(...ts),
    hi = Math.max(...ts);
  return [
    [a[0] + dx * lo, a[1] + dy * lo],
    [a[0] + dx * hi, a[1] + dy * hi],
  ];
}
const oriBox = (pts) => {
  const xs = pts.map((q) => q[0]),
    ys = pts.map((q) => q[1]);
  return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
};
// the paper turned over, left to right
function oriTurn(L) {
  const [x0, , x1] = oriBox(L.flatMap((x) => x.p)),
    flip = (q) => [x0 + x1 - q[0], q[1]];
  return L.map((x) => ({
    ...x,
    p: x.p.map(flip).reverse(),
    u: x.two || !x.u ? 1 : 0,
    c: (x.c || []).map((c) => c.map(flip)),
  })).reverse();
}
// the paper turned on the table by so many degrees, about its middle
function oriSpin(L, deg) {
  const [x0, y0, x1, y1] = oriBox(L.flatMap((x) => x.p)),
    cx = (x0 + x1) / 2,
    cy = (y0 + y1) / 2,
    co = Math.cos((deg * Math.PI) / 180),
    si = Math.sin((deg * Math.PI) / 180),
    spin = (q) => [cx + (q[0] - cx) * co - (q[1] - cy) * si, cy + (q[0] - cx) * si + (q[1] - cy) * co];
  return L.map((x) => ({ ...x, p: x.p.map(spin), c: (x.c || []).map((c) => c.map(spin)) }));
}
// the paper after a step has been done
function oriAfter(L, st) {
  if (st.set) return st.set;
  (st.f || []).forEach((f) => {
    L = oriFold(L, f);
  });
  if (st.turn) L = oriTurn(L);
  if (st.rot) L = oriSpin(L, st.rot);
  return L;
}
// the paper as it lies before each step, and last of all the finished build
function oriStates(B) {
  const out = [[{ p: ORI_PAPER[B.paper], u: B.up ? 1 : 0, c: [] }]];
  B.steps.forEach((st) => out.push(oriAfter(out[out.length - 1], st)));
  return out;
}
const oriPts = (P) => P.map((q) => (q[0] * 100).toFixed(1) + "," + (q[1] * 100).toFixed(1)).join(" ");
// an arrow from q to r, bending a little: with both, a head at each end (fold and open again)
function oriArrow(q, r, both) {
  const mx = (q[0] + r[0]) / 2,
    my = (q[1] + r[1]) / 2,
    len = Math.hypot(r[0] - q[0], r[1] - q[1]) || 1,
    c = [mx - ((r[1] - q[1]) / len) * len * 0.22, my + ((r[0] - q[0]) / len) * len * 0.22],
    head = (tip, from) => {
      const a = Math.atan2(tip[1] - from[1], tip[0] - from[0]),
        w = 0.035;
      return `<polygon class="oriah" points="${oriPts([tip, [tip[0] - w * Math.cos(a - 0.45), tip[1] - w * Math.sin(a - 0.45)], [tip[0] - w * Math.cos(a + 0.45), tip[1] - w * Math.sin(a + 0.45)]])}"/>`;
    };
  return `<path class="oriar" d="M${oriPts([q])} Q${oriPts([c])} ${oriPts([r])}"/>${head(r, c)}${both ? head(q, c) : ""}`;
}
/* The picture for one moment: the paper's layers, then what the step asks for on top (fold lines dashed, a
   mountain fold dash-dot, and an arrow from the moving corner to where it lands), or the finished build with its
   drawn-on marks. A build that ends as a solid shape gives its finished picture as shapes (B.art). */
function oriSvg(B, L, st) {
  const art = !st && B.art,
    shapes = art
      ? art.map((x) => `<polygon class="orip ${ORI_ART[x.k]}" points="${oriPts(x.p)}"/>`).join("")
      : L.map(
          (x) =>
            `<polygon class="orip ${x.u ? "oriu" : "orid"}" points="${oriPts(x.p)}"/>${(x.c || []).map((c) => `<polyline class="oricr" points="${oriPts(c)}"/>`).join("")}`,
        ).join(""),
    pts = art ? art.flatMap((x) => x.p) : L.flatMap((x) => x.p),
    over = [];
  (st?.f || []).forEach((f) => {
    if (f.hide) return;
    const line = f.show ||
        oriReach(
          oriPicked(L, f).map((i) => L[i].p),
          f.a,
          f.b,
        ) || [f.a, f.b],
      to = oriMirror(f.a, f.b, f.p);
    over.push(`<polyline class="orifl${f.m ? " orimt" : ""}" points="${oriPts(line)}"/>`);
    over.push(oriArrow(f.p, to, f.un));
    pts.push(to);
  });
  (st?.lines || []).forEach((l) => over.push(`<polyline class="orifl" points="${oriPts(l.p)}"/>`));
  (st?.arrows || []).forEach(([q, r]) => {
    over.push(oriArrow(q, r));
    pts.push(q, r);
  });
  const marks = st
      ? ""
      : (B.face || [])
          .map(([x, y, r]) => `<circle class="orieye" cx="${x * 100}" cy="${y * 100}" r="${r * 100}"/>`)
          .join(""),
    [x0, y0, x1, y1] = oriBox(pts),
    pad = 0.06;
  return `<svg class="orisvg oc-${B.col}" viewBox="${((x0 - pad) * 100).toFixed(1)} ${((y0 - pad) * 100).toFixed(1)} ${((x1 - x0 + 2 * pad) * 100).toFixed(1)} ${((y1 - y0 + 2 * pad) * 100).toFixed(1)}" role="img" aria-label="${esc(st ? st.t : "The finished " + B.name.toLowerCase().replace(/^fold an? /, ""))}">${shapes}${over.join("")}${marks}</svg>`;
}
const oriDone = (B) => oriSvg(B, oriStates(B).pop());
function oriPage(B) {
  const st = oriStates(B),
    n = B.steps.length;
  return strmPage(B, {
    first: `<span class="eyebrow">This is what you will make</span>${oriSvg(B, st[n])}<p>${esc(B.about)}</p>`,
    key: `<div class="card"><span class="eyebrow">How to read the pictures</span><p class="sm"><svg class="orikeyl" viewBox="0 0 40 6"><polyline class="orifl" points="0,3 40,3"/></svg> Fold along this line, towards you.</p><p class="sm"><svg class="orikeyl" viewBox="0 0 40 6"><polyline class="orifl orimt" points="0,3 40,3"/></svg> Fold along this line, away from you (behind).</p><p class="sm"><svg class="orikeyl" viewBox="0 0 40 6"><polyline class="oricr" points="0,3 40,3"/></svg> A crease made earlier. The arrow shows where the paper goes.</p></div>`,
    steps: B.steps.map((s, i) => oriSvg(B, st[i], s)),
    last: `<span class="eyebrow">Finished</span>${oriSvg(B, st[n])}`,
  });
}

/* Coding without a computer (DATA.stream.coding, written in app/content/stream/coding.json): games and puzzles
   with paper, cards and beads that teach how a computer works. Each picture is given as what it shows (a grid and
   the path walked on it, a row of cards, a string of beads…) and drawn here, so words and pictures cannot drift. */
// arrows are drawn, not typed: phones do not all have the turn arrows in their fonts
const CODE_ARROW = {
  "↑": "M0 7V-7M-5 -2L0 -7L5 -2",
  "↓": "M0 -7V7M-5 2L0 7L5 2",
  "←": "M7 0H-7M-2 -5L-7 0L-2 5",
  "→": "M-7 0H7M2 -5L7 0L2 5",
  "↰": "M5 7V-2H-6M-2 -6L-6 -2L-2 2",
  "↱": "M-5 7V-2H6M2 -6L6 -2L2 2",
};
// one move on a grid: how far across and down, and which way the arrowhead turns
const CODE_MOVE = { U: [0, -1, 180], D: [0, 1, 0], L: [-1, 0, 90], R: [1, 0, 270] };
// a row of squares as numbers: how many white, how many coloured, how many white… (white at the end is left out)
function codeRuns(row) {
  const runs = [];
  let dark = false,
    n = 0;
  [...row].forEach((ch) => {
    if ((ch === "#") === dark) n++;
    else {
      runs.push(n);
      dark = !dark;
      n = 1;
    }
  });
  if (dark) runs.push(n);
  return runs;
}
/* A grid of squares: "." empty, "x" a rock, "#" coloured, "S" the start, "G" the goal. path is the moves made from
   the start (U D L R); bad is the number of the move that goes wrong, where the walk stops. nums writes each
   row's numbers beside it; blank leaves the coloured squares for the child to colour; band lights up one column
   and one row. */
function codeGrid(p) {
  const C = 20,
    w = p.rows[0].length,
    h = p.rows.length,
    mid = (x, y) => [x * C + C / 2, y * C + C / 2];
  let s = "",
    at;
  p.rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      s += `<rect class="cdc${ch === "x" ? " cdx" : ch === "#" && !p.blank ? " cdf" : ""}" x="${x * C}" y="${y * C}" width="${C}" height="${C}"/>`;
      const [cx, cy] = mid(x, y);
      if (ch === "S") at = [x, y];
      if (ch === "G")
        s += `<polygon class="cdgoal" points="${[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => `${(cx + (i % 2 ? 3 : 7) * Math.sin((i * Math.PI) / 5)).toFixed(1)},${(cy - (i % 2 ? 3 : 7) * Math.cos((i * Math.PI) / 5)).toFixed(1)}`).join(" ")}"/>`;
    }),
  );
  if (p.band) {
    const [bx, by] = p.band;
    if (bx !== null) s += `<rect class="cdband" x="${bx * C}" y="0" width="${C}" height="${h * C}"/>`;
    if (by !== null) s += `<rect class="cdband" x="0" y="${by * C}" width="${w * C}" height="${C}"/>`;
  }
  if (p.nums)
    p.rows.forEach((row, y) => {
      s += `<text class="cdlab" x="${w * C + 6}" y="${y * C + 14}">${codeRuns(row).join(" ")}</text>`;
    });
  if (at) {
    const pts = [mid(...at)];
    let turn = null;
    [...(p.path || "")].forEach((m, i) => {
      if (p.bad !== undefined && i > p.bad) return;
      const [dx, dy, deg] = CODE_MOVE[m];
      at = [at[0] + dx, at[1] + dy];
      const q = mid(...at);
      if (i === p.bad) {
        const [fx, fy] = pts[pts.length - 1];
        s += `<path class="cdbad" d="M${fx} ${fy}L${q[0]} ${q[1]}M${q[0] - 5} ${q[1] - 5}l10 10m0 -10l-10 10"/>`;
      } else {
        pts.push(q);
        turn = deg;
      }
    });
    const [ex, ey] = pts[pts.length - 1];
    s += `<polyline class="cdpath" points="${pts.map((q) => q.join(",")).join(" ")}"/><circle class="cdstart" cx="${pts[0][0]}" cy="${pts[0][1]}" r="5"/>`;
    if (turn !== null && p.bad === undefined)
      s += `<polygon class="cdhead" points="-5,-2 5,-2 0,6" transform="translate(${ex} ${ey}) rotate(${turn})"/>`;
  }
  return { w: w * C + (p.nums ? 62 : 0), h: h * C, s, k: Math.min(2.4, 300 / (w * C + (p.nums ? 62 : 0))) };
}
/* A row of cards, eight to a line. A card is an arrow, a few letters, or {dots: how many, t: the label under the
   card, off: 1 for face down}. hi marks the cards being looked at; groups leaves a gap after every so many.
   wide draws each card as one written line of a program instead (two spaces at the start step the line in). */
function codeCards(p) {
  if (p.wide)
    return {
      w: 190,
      h: p.c.length * 20 - 4,
      s: p.c
        .map((t, i) => {
          const dent = (t.length - t.trimStart().length) * 5;
          return `<rect class="cdcard" x="${dent}" y="${i * 20}" width="${190 - dent}" height="16" rx="3"/><text class="cdlab" x="${dent + 6}" y="${i * 20 + 12}">${esc(t.trim())}</text>`;
        })
        .join(""),
    };
  const W = 26,
    H = 34,
    per = 8,
    lab = p.c.some((c) => c.t !== undefined) ? 14 : 0,
    gap = (col) => (p.groups ? Math.floor(col / p.groups) * 8 : 0),
    cols = Math.min(per, p.c.length);
  const s = p.c
    .map((c, i) => {
      const col = i % per,
        x = col * (W + 5) + gap(col),
        y = Math.floor(i / per) * (H + 5 + lab),
        cx = x + W / 2,
        cy = y + H / 2,
        o = typeof c === "object" ? c : {};
      let inside = "";
      if (o.dots && !o.off) {
        const n = o.dots,
          dc = n > 8 ? 4 : n > 2 ? 2 : 1,
          dr = n / dc;
        for (let d = 0; d < n; d++)
          inside += `<circle class="cdstart" cx="${cx + ((d % dc) - (dc - 1) / 2) * 5.5}" cy="${cy + (Math.floor(d / dc) - (dr - 1) / 2) * 7}" r="2"/>`;
      } else if (CODE_ARROW[c])
        inside = `<path class="cdarrow" d="${CODE_ARROW[c]}" transform="translate(${cx} ${cy})"/>`;
      else if (typeof c === "string")
        inside = `<text class="cdt" x="${cx}" y="${cy + 6}" text-anchor="middle">${esc(c)}</text>`;
      return `<rect class="cdcard${o.off ? " cdoff" : ""}${(p.hi || []).includes(i) ? " cdhi" : ""}" x="${x}" y="${y}" width="${W}" height="${H}" rx="4"/>${inside}${o.t ? `<text class="cdlab" x="${cx}" y="${y + H + 11}" text-anchor="middle">${esc(o.t)}</text>` : ""}`;
    })
    .join("");
  return { w: cols * (W + 5) - 5 + gap(cols - 1), h: Math.ceil(p.c.length / per) * (H + 5 + lab) - 5, s };
}
// a thread of beads, dark for 1 and light for 0, with a small gap after every five (one letter)
function codeBeads(p) {
  const x = (i) => 6 + i * 11 + Math.floor(i / 5) * 6,
    n = p.s.length;
  return {
    w: x(n - 1) + 6,
    h: 14,
    s:
      `<path class="cdthread" d="M0 7H${x(n - 1) + 6}"/>` +
      [...p.s].map((b, i) => `<circle class="cdbead${b === "1" ? " cdf" : ""}" cx="${x(i)}" cy="7" r="5"/>`).join(""),
  };
}
// a kolam on its dots: one line (d) drawn n times, turned a little further around the middle each time (show
// draws only the first few of those); flip adds the line's mirror picture; fold marks the mirror line
function codeSpin(p) {
  let s = p.fold ? `<path class="cdthread" d="M50 12V88"/>` : "";
  for (let i = 0; i < (p.d ? p.show || p.n : 0); i++)
    s += `<path class="cdkolam" d="${p.d}" transform="rotate(${(360 / p.n) * i} 50 50)"/>`;
  if (p.flip) s += `<path class="cdkolam" d="${p.d}" transform="translate(100 0) scale(-1 1)"/>`;
  return {
    w: 80,
    h: 80,
    x: 10,
    y: 10,
    k: 2.6,
    s: s + p.dots.map(([x, y]) => `<circle class="cdstart" cx="${x}" cy="${y}" r="1.8"/>`).join(""),
  };
}
/* A looped kolam (sikku kolam), drawn from its dots alone: rows of "o" for a dot and "." for none. The line runs
   on a slant around every dot; between two neighbouring dots it crosses itself, and where a dot has no neighbour
   it curves around. Each dot has four short pieces of line (one per slanted side); following piece to piece
   gives each closed loop, and each loop gets its own colour. bare draws the dots only. */
const CODE_SIDE = [
  [0, -1],
  [1, 0],
  [0, 1],
  [-1, 0],
];
// the colours of a kolam's first, second and third loop
const CODE_LOOP = ["", " cdloop1", " cdloop2"];
function codeSikku(p) {
  const C = 20,
    has = (x, y) => (p.rows[y] || "")[x] === "o",
    at = (x, y, dx, dy) => `${((x + 0.5 + dx) * C).toFixed(1)} ${((y + 0.5 + dy) * C).toFixed(1)}`,
    // the middle of a dot's slanted side e (0 is the side between up and right, then clockwise)
    mid = (x, y, e) =>
      at(x, y, (CODE_SIDE[e][0] + CODE_SIDE[(e + 1) % 4][0]) / 4, (CODE_SIDE[e][1] + CODE_SIDE[(e + 1) % 4][1]) / 4),
    seen = new Set();
  let s = "",
    loops = 0;
  p.rows.forEach((row, y) =>
    [...row].forEach((ch, x) => {
      if (ch !== "o") return;
      s += `<circle class="cdstart" cx="${(x + 0.5) * C}" cy="${(y + 0.5) * C}" r="1.6"/>`;
      for (let e0 = 0; e0 < 4 && !p.bare; e0++) {
        if (seen.has(`${x},${y},${e0}`)) continue;
        let cx = x,
          cy = y,
          e = e0,
          v = (e0 + 1) % 4, // the corner of the dot's diamond the line is heading for
          d = `M${mid(x, y, e0)}`;
        do {
          seen.add(`${cx},${cy},${e}`);
          const [dx, dy] = CODE_SIDE[v];
          if (has(cx + dx, cy + dy)) {
            // a neighbour: straight on through the crossing, onto the neighbour's far side
            cx += dx;
            cy += dy;
            e = (e + 2) % 4;
            v = (v + 2) % 4 === e ? (e + 1) % 4 : e;
            d += `L${mid(cx, cy, e)}`;
          } else {
            // no neighbour: curve around the dot onto its next side
            e = e === v ? (v + 3) % 4 : v;
            d += `Q${at(cx, cy, dx * 0.62, dy * 0.62)} ${mid(cx, cy, e)}`;
            v = v === e ? (e + 1) % 4 : e;
          }
        } while (cx !== x || cy !== y || e !== e0);
        s += `<path class="cdkolam${CODE_LOOP[loops++ % 3]}" d="${d}Z"/>`;
      }
    }),
  );
  const w = Math.max(...p.rows.map((r) => r.length)) * C;
  return { w, h: p.rows.length * C, k: Math.min(2.6, 300 / w), s };
}
// the numbers 1 to 100 as a bar: the part still possible (lo to hi) is coloured, and ask is the question's number
function codeBar(p) {
  const x = (n) => ((n - 1) / 99) * 200,
    a = x(p.lo),
    b = x(p.hi);
  let s = `<rect class="cdc" x="0" y="20" width="200" height="14" rx="3"/><rect class="cdkeep" x="${a}" y="20" width="${Math.max(3, b - a)}" height="14" rx="3"/><text class="cdlab" x="${a}" y="46" text-anchor="${b - a < 24 ? "end" : "middle"}">${p.lo}</text><text class="cdlab" x="${Math.max(b, a + 3)}" y="46" text-anchor="${b - a < 24 ? "start" : "middle"}">${p.hi}</text>`;
  if (p.ask) {
    const q = x(p.ask + 0.5);
    s += `<path class="cdbad" d="M${q} 16V38"/><text class="cdlab" x="${Math.min(170, Math.max(30, q))}" y="11" text-anchor="middle">bigger than ${p.ask}?</text>`;
  }
  return { w: 224, h: 50, x: -12, s };
}
// Morse code: each letter's signals, "." short and "-" long
const CODE_MORSE = {
  A: ".-",
  B: "-...",
  C: "-.-.",
  D: "-..",
  E: ".",
  F: "..-.",
  G: "--.",
  H: "....",
  I: "..",
  J: ".---",
  K: "-.-",
  L: ".-..",
  M: "--",
  N: "-.",
  O: "---",
  P: ".--.",
  Q: "--.-",
  R: ".-.",
  S: "...",
  T: "-",
  U: "..-",
  V: "...-",
  W: ".--",
  X: "-..-",
  Y: "-.--",
  Z: "--..",
};
const CODE_AZ = Object.keys(CODE_MORSE);
// letters as Morse cards, six to a line: the letter, and under it its dots and dashes (a dash is three dots long)
function codeMorse(p) {
  const W = 50,
    H = 34,
    per = Math.min(6, p.s.length);
  return {
    w: per * W,
    h: Math.ceil(p.s.length / 6) * H,
    k: 1.1,
    s: [...p.s]
      .map((ch, i) => {
        const x = (i % 6) * W,
          y = Math.floor(i / 6) * H,
          sig = [...CODE_MORSE[ch]],
          len = sig.reduce((n, c) => n + (c === "-" ? 9 : 3), 0) + (sig.length - 1) * 2.5;
        let at = x + (W - len) / 2,
          marks = "";
        sig.forEach((c) => {
          const w = c === "-" ? 9 : 3;
          marks += `<rect class="cdstart" x="${at}" y="${y + 23}" width="${w}" height="3" rx="1.5"/>`;
          at += w + 2.5;
        });
        return `<rect class="cdcard" x="${x + 1}" y="${y + 1}" width="${W - 2}" height="${H - 2}" rx="4"/><text class="cdt" x="${x + W / 2}" y="${y + 18}" text-anchor="middle">${ch}</text>${marks}`;
      })
      .join(""),
  };
}
// rows of letters in squares, one letter to a square; "." leaves a square out
function codeLetters(p) {
  const C = 20;
  return {
    w: Math.max(...p.rows.map((r) => r.length)) * C,
    h: p.rows.length * (C + 3) - 3,
    k: 1.3,
    s: p.rows
      .map((r, y) =>
        [...r]
          .map((ch, x) =>
            ch === "."
              ? ""
              : `<rect class="cdcard" x="${x * C + 1}" y="${y * (C + 3)}" width="${C - 2}" height="${C}" rx="3"/><text class="cdlab" x="${x * C + C / 2}" y="${y * (C + 3) + 14}" text-anchor="middle">${ch}</text>`,
          )
          .join(""),
      )
      .join(""),
  };
}
// a word as a mirror shows it
function codeMirror(p) {
  const w = p.s.length * 15 + 10;
  return {
    w,
    h: 24,
    k: 2,
    s: `<text class="cdt" x="${w / 2}" y="19" text-anchor="middle" transform="translate(${w} 0) scale(-1 1)">${esc(p.s)}</text>`,
  };
}
// the alphabet, and under it the alphabet moved along by n letters, in two halves so that it fits a phone
function codeShift(p) {
  const C = 15;
  return {
    w: 13 * C,
    h: 64,
    s: CODE_AZ.map((ch, i) => {
      const x = (i % 13) * C,
        y = i < 13 ? 0 : 36;
      return `<rect class="cdcard" x="${x}" y="${y}" width="${C}" height="14"/><text class="cdlab" x="${x + C / 2}" y="${y + 11}" text-anchor="middle">${ch}</text><rect class="cdcard cdoff" x="${x}" y="${y + 14}" width="${C}" height="14"/><text class="cdlab" x="${x + C / 2}" y="${y + 25}" text-anchor="middle">${CODE_AZ[(i + p.n) % 26]}</text>`;
    }).join(""),
  };
}
// a cipher wheel: the alphabet around a big wheel, and around a small wheel turned by n letters. part draws one
// wheel alone, for printing and cutting out
function codeWheel(p) {
  const ring = (r, n) =>
    CODE_AZ.map(
      (_, i) =>
        `<text class="cdlab" x="70" y="${70 - r + 4}" text-anchor="middle" transform="rotate(${((i * 360) / 26).toFixed(1)} 70 70)">${CODE_AZ[(i + n) % 26]}</text>`,
    ).join("");
  return {
    w: 140,
    h: 140,
    k: 2.2,
    s:
      (p.part === "inner" ? "" : `<circle class="cdc" cx="70" cy="70" r="68"/>${ring(59, 0)}`) +
      (p.part === "outer" ? "" : `<circle class="cdc cdoff" cx="70" cy="70" r="50"/>${ring(41, p.n)}`) +
      `<circle class="cdstart" cx="70" cy="70" r="2"/>`,
  };
}
/* Pigpen: each letter is the shape of the space it sits in. A to I sit in a noughts-and-crosses grid and J to R in
   a second one with dots; S to V sit in the four arms of a cross and W to Z in a second cross with dots.
   key draws the four drawings with their letters; otherwise s is written out in the shapes. */
const CODE_PIG_ARM = ["M2 4L10 16L18 4", "M4 2L16 10L4 18", "M16 2L4 10L16 18", "M2 16L10 4L18 16"];
function codePigpen(p) {
  if (p.key) {
    let s = "";
    [0, 1].forEach((g) => {
      const x = g * 72;
      s += `<path class="cdarrow" d="M${x + 22} 2V62M${x + 42} 2V62M${x + 2} 22H${x + 62}M${x + 2} 42H${x + 62}"/>`;
      for (let i = 0; i < 9; i++) {
        const cx = x + 12 + (i % 3) * 20,
          cy = 12 + Math.floor(i / 3) * 20;
        s += `<text class="cdlab" x="${cx}" y="${cy + 3}" text-anchor="middle">${CODE_AZ[g * 9 + i]}</text>${g ? `<circle class="cdstart" cx="${cx}" cy="${cy + 7}" r="1.3"/>` : ""}`;
      }
    });
    [0, 1].forEach((g) => {
      const x = 150 + g * 66;
      s += `<path class="cdarrow" d="M${x + 4} 6L${x + 56} 58M${x + 56} 6L${x + 4} 58"/>`;
      [
        [30, 14],
        [12, 34],
        [48, 34],
        [30, 54],
      ].forEach(([dx, dy], i) => {
        s += `<text class="cdlab" x="${x + dx}" y="${dy + 2}" text-anchor="middle">${CODE_AZ[18 + g * 4 + i]}</text>${g ? `<circle class="cdstart" cx="${x + dx}" cy="${dy + 6}" r="1.3"/>` : ""}`;
      });
    });
    return { w: 276, h: 64, k: 1.15, s };
  }
  return {
    w: p.s.length * 28 - 8,
    h: 20,
    k: 2,
    s: [...p.s]
      .map((ch, n) => {
        const i = CODE_AZ.indexOf(ch),
          x = n * 28,
          g = i % 9,
          col = g % 3,
          row = Math.floor(g / 3),
          d =
            i < 18
              ? (row ? "M2 2H18" : "") +
                (row < 2 ? "M2 18H18" : "") +
                (col ? "M2 2V18" : "") +
                (col < 2 ? "M18 2V18" : "")
              : CODE_PIG_ARM[(i - 18) % 4],
          dotted = i < 18 ? i > 8 : i > 21;
        return `<g transform="translate(${x} 0)"><path class="cdarrow" d="${d}"/>${dotted ? `<circle class="cdstart" cx="10" cy="10" r="1.8"/>` : ""}</g>`;
      })
      .join(""),
  };
}
// how many times each letter of the alphabet appears in s, as bars
function codeCount(p) {
  const n = CODE_AZ.map((ch) => [...p.s].filter((c) => c === ch).length),
    top = Math.max(...n);
  return {
    w: 26 * 11,
    h: 62,
    k: 1.1,
    s: CODE_AZ.map(
      (ch, i) =>
        `<rect class="cdf" x="${i * 11 + 2}" y="${48 - (n[i] / top) * 46}" width="7" height="${(n[i] / top) * 46}"/><text class="cdlab" x="${i * 11 + 5.5}" y="60" text-anchor="middle">${ch}</text>`,
    ).join(""),
  };
}
/* A drawing given as its lines: each item is what a line is (paper, a cut, a fold…) and its path, plus small words
   placed on it. Cutting and folding plans are drawn this way: a solid line is a cut, a dashed line a fold. */
const CODE_INK = {
  paper: "cdc",
  soft: "cdc cdoff",
  fill: "cdf",
  dark: "cdx",
  cut: "cdarrow cdfine",
  fold: "orifl",
  red: "cdbad",
  thin: "cdthread",
};
function codeDraw(p) {
  const k = Math.min(2.6, 290 / p.w, 300 / p.h);
  return {
    w: p.w,
    h: p.h,
    k,
    s:
      p.items.map(([ink, d]) => `<path class="${CODE_INK[ink]}" d="${d}"/>`).join("") +
      (p.text || [])
        .map(
          ([x, y, t]) =>
            `<text class="cdlab" ${p.fit ? 'data-fit="1" ' : ""}x="${x}" y="${y}" text-anchor="middle">${esc(t)}</text>`,
        )
        .join(""),
  };
}
/* A system drawn as boxes and arrows: nodes are [across, down, words], links are [from, to] by their place in
   the list, with "+" (more of this gives more of that) or "-" (more gives less) where the drawing teaches signs.
   Each arrow bends a little to one side, so that two arrows running opposite ways between the same boxes show
   as a loop. */
function codeWeb(p) {
  const half = (n) => [Math.max(24, n[2].length * 5.4 + 10) / 2, 8],
    // how far from a box's middle its edge lies, going in the direction (ux, uy)
    edge = (n, ux, uy) => Math.min(half(n)[0] / Math.abs(ux || 1e-9), half(n)[1] / Math.abs(uy || 1e-9));
  return {
    w: p.w,
    h: p.h,
    k: Math.min(2, 300 / p.w),
    s:
      p.links
        .map(([a, b, sign]) => {
          const A = p.nodes[a],
            B = p.nodes[b],
            len = Math.hypot(B[0] - A[0], B[1] - A[1]),
            ux = (B[0] - A[0]) / len,
            uy = (B[1] - A[1]) / len,
            from = edge(A, ux, uy) + 1,
            to = len - edge(B, ux, uy) - 7,
            x1 = A[0] + ux * from,
            y1 = A[1] + uy * from,
            x2 = A[0] + ux * to,
            y2 = A[1] + uy * to,
            cx = (x1 + x2) / 2 - uy * 9,
            cy = (y1 + y2) / 2 + ux * 9,
            turn = (Math.atan2(y2 - cy, x2 - cx) * 180) / Math.PI - 90;
          return `<path class="cdarrow cdfine" d="M${x1.toFixed(1)} ${y1.toFixed(1)}Q${cx.toFixed(1)} ${cy.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}"/><polygon class="cdhead" points="-3.5,-1 3.5,-1 0,6" transform="translate(${x2.toFixed(1)} ${y2.toFixed(1)}) rotate(${turn.toFixed(0)})"/>${sign ? `<text class="cdt" x="${(cx - uy * 9).toFixed(1)}" y="${(cy + ux * 9 + 6).toFixed(1)}" text-anchor="middle">${sign === "-" ? "−" : "+"}</text>` : ""}`;
        })
        .join("") +
      p.nodes
        .map(
          (n) =>
            `<rect class="cdcard" x="${n[0] - half(n)[0]}" y="${n[1] - 8}" width="${half(n)[0] * 2}" height="16" rx="8"/><text class="cdlab" x="${n[0]}" y="${n[1] + 4}" text-anchor="middle">${esc(n[2])}</text>`,
        )
        .join(""),
  };
}
const CODE_PIC = {
  grid: codeGrid,
  cards: codeCards,
  beads: codeBeads,
  spin: codeSpin,
  bar: codeBar,
  morse: codeMorse,
  letters: codeLetters,
  mirror: codeMirror,
  shift: codeShift,
  wheel: codeWheel,
  pigpen: codePigpen,
  count: codeCount,
  sikku: codeSikku,
  draw: codeDraw,
  anim: codeAnim,
  web: codeWeb,
};
/* After a picture is on screen, its words are made to fit it: text marked data-fit is kept at 13 px on the screen
   whatever its size; a label wider than the picture wraps onto more lines (and the picture grows to hold them).
   Run again when the screen changes size. */
function codeFitText(root = document) {
  const NS = "http://www.w3.org/2000/svg",
    // every picture is measured, then every label is set, then every label is measured: going back and forth for each one
    // would lay the whole page out again each time
    pics = [...root.querySelectorAll("svg.cdsvg")]
      .map((svg) => ({ svg, vb: svg.viewBox.baseVal, wide: svg.getBoundingClientRect().width }))
      .filter((p) => p.wide);
  for (const p of pics) {
    p.svg.dataset.vh ??= p.vb.height;
    if (p.vb.height !== +p.svg.dataset.vh) p.vb.height = +p.svg.dataset.vh;
    p.words = [...p.svg.querySelectorAll("text")].filter((t) => !t.closest("[transform]"));
    p.words.forEach((t) => {
      t.dataset.t ??= t.textContent;
      if (t.childElementCount) t.textContent = t.dataset.t;
      if (t.dataset.fit) t.style.fontSize = ((13 * p.vb.width) / p.wide).toFixed(2) + "px";
    });
  }
  const roomFor = (t, vb) => {
    const x = +t.getAttribute("x"),
      anchor = t.getAttribute("text-anchor") || "start";
    return (
      (anchor === "middle"
        ? 2 * Math.min(x - vb.x, vb.x + vb.width - x)
        : anchor === "end"
          ? x - vb.x
          : vb.x + vb.width - x) - 1
    );
  };
  for (const p of pics) p.long = p.words.filter((t) => t.getComputedTextLength() > roomFor(t, p.vb));
  for (const { vb, long } of pics) {
    let extra = 0;
    long.forEach((t) => {
      const x = +t.getAttribute("x"),
        y = +t.getAttribute("y"),
        room = roomFor(t, vb);
      const lines = [];
      let cur = "";
      t.dataset.t.split(" ").forEach((w) => {
        t.textContent = cur ? cur + " " + w : w;
        if (t.getComputedTextLength() > room && cur) {
          lines.push(cur);
          cur = w;
        } else cur = t.textContent;
      });
      lines.push(cur);
      const lh = parseFloat(getComputedStyle(t).fontSize) * 1.15;
      t.textContent = "";
      lines.forEach((l, i) => {
        const r = document.createElementNS(NS, "tspan");
        r.setAttribute("x", x);
        r.setAttribute("dy", i ? lh : 0);
        r.textContent = l;
        t.append(r);
      });
      const w = t.getComputedTextLength();
      if (w > room) t.style.fontSize = (parseFloat(getComputedStyle(t).fontSize) * (room / w)).toFixed(2) + "px";
      extra = Math.max(extra, y + (lines.length - 1) * lh + lh * 0.4 - (vb.y + vb.height));
    });
    if (extra > 0) vb.height += extra;
  }
}
function codePic(p, says) {
  if (!p) return "";
  const d = CODE_PIC[p.k](p),
    k = d.k || 1.6;
  return `<svg class="cdsvg" width="${Math.round((d.w + 4) * k)}" viewBox="${(d.x || 0) - 2} ${(d.y || 0) - 2} ${d.w + 4} ${d.h + 4}" role="img" aria-label="${esc(says)}">${d.s}</svg>`;
}
function codePage(B) {
  return strmPage(B, {
    first: `<span class="eyebrow">This is what you will do</span>${codePic(B.cover, B.name)}<p>${esc(B.about)}</p><p class="sm"><b>The idea:</b> ${esc(B.idea)}</p>`,
    key: "",
    steps: B.steps.map((s) => codePic(s.pic, s.t)),
    last: `<span class="eyebrow">Go further</span>`,
    more: B.print
      ? `<button class="btn soft" data-act="strmprint" data-id="${esc(B.id)}">Print the sheet</button>`
      : "",
  });
}
// the sheet to print and cut up: the cards and empty grids of one activity. It opens as its own document, so its
// few styles travel with it
function codePrintDoc(B) {
  return `<!doctype html><meta charset="utf-8"><title>${esc(B.name)} · DeepKids</title><style>${FSVARS}@page{size:A4;margin:12mm}body{font:15px/1.5 system-ui,sans-serif;margin:0}h1{font-size:22px}svg{display:block;width:100%;height:auto;max-height:200mm;margin:6mm 0 12mm}.cdc,.cdcard{fill:#fff;stroke:#222;stroke-width:.6}.cdx{fill:#444}.cdf{fill:#444}.cdstart{fill:#222}.cdoff{fill:#ddd}.cdkolam,.cdthread{fill:none;stroke:#222;stroke-width:1.2}.cdfine{stroke-width:1.4}.orifl,.cdbad{fill:none;stroke:#222;stroke-width:1;stroke-dasharray:4 2.5}.cdbad{stroke-dasharray:none;stroke-width:2.4}.cdarrow{fill:none;stroke:#222;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}.cdt{font:700 var(--fs-head) sans-serif}.cdlab{font:var(--fs-small) sans-serif}</style><h1>${esc(B.name)}</h1>${B.print.map((x) => `<p>${esc(x.t)}</p>${codePic(x.pic, x.t)}`).join("")}`;
}

/* The Stream screen: choose a stream and a level, see the two things to make, open one. A stream's things to make
   are DATA.stream[k]; origami draws its pictures from folds, every other stream through codePic. */
const STREAMS = [
  {
    k: "origami",
    name: "Origami",
    about:
      "Paper folding. No scissors, no glue. Any thin paper works: a page from an old notebook or magazine, or newspaper.",
  },
  {
    k: "coding",
    name: "Coding",
    about:
      "Coding without a computer. Games with paper, cards and beads that show how a computer works. No screen needed.",
  },
  {
    k: "codes",
    name: "Secret codes",
    about:
      "Hidden messages, Morse, ciphers and code breaking. Paper and a pencil are enough, and a friend to send messages to.",
  },
  {
    k: "kolam",
    name: "Kolam",
    about: "Patterns drawn around dots, as people draw at their doorsteps every morning. Chalk or a pencil is enough.",
  },
  {
    k: "paper",
    name: "Paper engineering",
    about: "Paper that spins, pops up, carries weight and surprises. Scissors, glue and old paper are all you need.",
  },
  {
    k: "systems",
    name: "Systems thinking",
    about:
      "Seeing how things are joined: chains, webs, loops and bottlenecks. Games and drawings about the world you live in.",
  },
  {
    k: "nature",
    name: "Nature journal",
    about:
      "Looking closely at the living world around your home, and keeping a record. A notebook and a pencil are enough.",
  },
  {
    k: "kitchen",
    name: "Kitchen science",
    about:
      "Experiments with what is already in the kitchen: water, milk, turmeric, sugar, yeast. Each one ends with a question to test next.",
  },
  {
    k: "solarpunk",
    name: "Solarpunk builds",
    about:
      "Things to build for a greener future: catch the rain, cook with the sun, turn peels into soil, and make room for other beings.",
  },
  {
    k: "hardware",
    name: "Hardware projects",
    about:
      "Circuits you build with your hands: lights, switches, magnets, motors and sunlight. Small batteries only, never a wall socket.",
  },
  {
    k: "arduino",
    name: "Arduino projects",
    about:
      "Meet the tiny computer inside a doorbell or a traffic light. Start on paper and on screen, then wire a real board: a blinking light, a buzzer, a night lamp. A computer and a USB cable power it, never a wall socket.",
  },
  {
    k: "maths",
    name: "Maths you can hold",
    about: "Shapes, numbers and patterns you cut, fold, knot and build. Paper, string and a few sticks are enough.",
  },
  {
    k: "shadow",
    name: "Shadow and light",
    about: "Play with light: shadows, mirrors, lenses and colours. A torch, a wall and a few boxes are enough.",
  },
  {
    k: "sound",
    name: "Sound and music makers",
    about:
      "Make instruments from straws, bowls, boxes and string, and find out what a sound is. Ends with an instrument of your own.",
  },
  {
    k: "stars",
    name: "Stars and sky",
    about:
      "Watch the Sun, the Moon and the stars with your own eyes and hands, and measure where you are on the Earth.",
  },
  {
    k: "research",
    name: "Research",
    about:
      "Ask a question, find out by counting, watching, asking and testing, and write a research paper of your own.",
  },
  {
    k: "words",
    name: "Dictionaries",
    about:
      "Collect words from your home, your family, your friends and many languages, and publish a dictionary of your own.",
  },
  {
    k: "books",
    name: "Comics and picture books",
    about:
      "Tell stories in pictures: a book from one sheet, comic strips, characters, a flip book, and your own comic and picture book.",
  },
  {
    k: "clay",
    name: "Clay",
    about:
      "Pots, lamps, tiles, toys and a whistle, shaped by hand from clay. What the clay is made of, how it dries, and the potters of India.",
  },
  {
    k: "cloth",
    name: "Cloth and colour",
    about:
      "Cords, braids, weaving, printing, dyes from the kitchen and thread you spin yourself: how cloth is made, and the people who make it.",
  },
  {
    k: "boardgames",
    name: "Make and play games",
    about:
      "Snakes and ladders, pallanguzhi, pachisi, dice and a chess you can fit on sixteen squares: make them, play them, and find out how chance and strategy work.",
  },
  {
    k: "maps",
    name: "Maps and place",
    about:
      "Maps of your room, your street and a river, a compass you make, and whose map it is: finding your way, and where things come from.",
  },
  {
    k: "kinetic",
    name: "Kinetic sculpture",
    about:
      "Art that moves: spinners, mobiles, rocking birds and a drawing machine, made from paper, string and things from home.",
  },
  {
    k: "dance",
    name: "Dance at home",
    about:
      "Hand shapes, beats, faces and floor patterns: dances to learn from your elders and to make up, with no equipment.",
  },
  {
    k: "magic",
    name: "Magic tricks",
    about: "Tricks you can do with paper, coins and cards, and the honest science or maths that makes each one work.",
  },
  {
    k: "quiz",
    name: "Make a quiz",
    about: "Quiz nights, riddle trails and guessing games you write yourself, with the answers checked.",
  },
  {
    k: "debate",
    name: "Talk and disagree",
    about: "Games and speeches for arguing kindly: both sides, good reasons, careful listening and a fair letter.",
  },
  {
    k: "fossils",
    name: "Fossils and deep time",
    about: "Casts, time ropes and natural-selection games: how living beings changed over a very long time.",
  },
  {
    k: "heredity",
    name: "Genes and families",
    about: "Bead DNA, coin-toss babies, seed saving and kind family-trait charts: how living beings inherit.",
  },
  {
    k: "quantum",
    name: "The very small",
    about:
      "Hidden shapes, halving paper to an atom, a CD rainbow-reader and light in packets: how we learn about what we cannot see.",
  },
  {
    k: "mindlab",
    name: "Mind lab",
    about: "Memory trays, illusion cards, reaction tests and animal watching: ways to look at how a mind works.",
  },
  {
    k: "past",
    name: "Dig into the past",
    about: "Seals, doubling weights, a kitchen-drawer dig and museum labels: how we find out what happened before us.",
  },
  {
    k: "civics",
    name: "Deciding together",
    about: "Fair draws, house rules, budget jars and a paper parliament: how people decide things together.",
  },
  {
    k: "scifi",
    name: "Science-fiction studio",
    about: "What-if cards, made-up planets, radio plays and alien alphabets, with the real science checked.",
  },
  {
    k: "chessplay",
    name: "Chess by hand",
    about: "A paper board, knight's tours, your own rules and your own piece: chess you build and play.",
  },
];
const strmAll = (k) => DATA.stream?.[k] || [];
// the stream a thing to make belongs to
const strmOf = (B) => STREAMS.find((s) => strmAll(s.k).includes(B));
// the level whose cards are showing: the one tapped, or else the child's own
/* What the child has made (a thing from a stream), tried (a lens moment), looked into (a why question), read (a book) or
   played (a unit's game), each with its day; the trivia rounds played; and what they said is not for them. The keys are
   "make:<id>", "lens:<lens>:<unit>", "why:<n>", "book:<id>", "game:<unit>|<id>" and "triv:<pack>". Nobody
   can see a child fold paper, so a thing counts as made when the family taps "We made this". Until then it can come back. */
const triedSt = () => (S.tried = S.tried || { done: {}, no: {}, seen: {} });
const triedDone = (k) => !!triedSt().done[k];
const triedOut = (k) => !!(triedSt().done[k] || triedSt().no[k]);
// under a thing to make or a lens moment: the button that says it was done, and the way to say "not for me"
const triedRow = (k, name) =>
  `<div class="row triedrow">${doneBtn(triedDone(k), `data-act="tried" data-k="${esc(k)}"`)}${likeBtn(k, name, "inkheart")}${triedDone(k) ? "" : noBtn("triedno", `data-k="${esc(k)}"`, name)}</div>`;
// the child's own level for Streams and Trivia, and the one chosen on the page
const ownLevel = () => Math.min(5, Math.max(1, S.levels?.sci || 1));
const strmLevel = () => ui.strmLvl || ownLevel();
const strmGap = (B) => Math.abs(B.level - ownLevel());
const strmItems = () => STREAMS.flatMap((s) => strmAll(s.k));
// the topic a unit sits in, as a thing to make names it ("sci.light")
const strmTopic = (id) => id.split(".").slice(0, 2).join(".");
// a unit and a thing to make go together only when the unit is on its topics and the unit's title has one of its words
const strmFits = (B, id) =>
  B.topics.includes(strmTopic(id)) && ixHas(DATA.units[id].title + " " + (DATA.units[id].subtopic || ""), B.words);
// the two units behind a thing to make: the nearest level first
function strmUnits(B) {
  const gap = (id) => Math.abs(+id.split(".L")[1] - B.level);
  return Object.keys(DATA.units || {})
    .filter((id) => strmFits(B, id))
    .sort((x, y) => gap(x) - gap(y) || DATA.units[x].order - DATA.units[y].order)
    .slice(0, 2);
}
// the two things to make that go with a unit
function strmFor(id) {
  const lv = +id.split(".L")[1];
  return strmItems()
    .filter((B) => strmFits(B, id))
    .sort((x, y) => Math.abs(x.level - lv) - Math.abs(y.level - lv))
    .slice(0, 2);
}
// open one thing to make, from the Stream or from anywhere else
// started things (a stream activity, a lens moment) come back each day until they are done or turned down
/* A thing to make that takes days (stream/checkins.json) can be given a check-in each day: the family taps "Get a check-in each day"
   on it, and Today and the plan then say what to check that day, as for a seed sprouting. It stops when it is marked done or its days are over. */
const trackSt = () => (triedSt().track = triedSt().track || {});
function strmOngoing(date) {
  return (
    strmItems()
      .filter(
        (B) => B.days && trackSt()["make:" + B.id] && trackSt()["make:" + B.id] <= date && !triedOut("make:" + B.id),
      )
      .map((B) => {
        const day = Math.round((parse(date) - parse(trackSt()["make:" + B.id])) / 864e5) + 1,
          t = B.checks.filter((c) => c[0] <= day).pop(),
          key = "make:" + B.id + "|" + date;
        return { B, day, t, key };
      })
      // some are weekly (a tree visited once a week): a check-in only on the days it is due
      .filter((x) => x.day <= x.B.days && (x.day - 1) % x.B.every === 0)
      .map(({ B, day, t, key }) => ({
        title: `${B.name} · day ${day} of ${B.days}` + (t ? ": " + t[2] : ""),
        name: B.name,
        day,
        of: B.days,
        look: day === 1 ? "Set it up today. Open it and follow the steps." : t ? t[2] : "",
        key,
        checks: (S.fxck || {})[key] || [],
        mins: t ? +t[1] || 5 : 5,
        open: `data-act="strmopen" data-id="${esc(B.id)}"`,
      }))
  );
}
// a few things to make that take days, not started yet, a different few each day: the child's level first, then the nearest
function strmIdeas(n) {
  const L = strmItems().filter((B) => B.days && !trackSt()["make:" + B.id] && !triedOut("make:" + B.id));
  return [0, 1, 2, 3, 4]
    .flatMap((gap) => {
      const T = L.filter((B) => strmGap(B) === gap),
        at = uwSeed(dayNo) % Math.max(1, T.length);
      return [...T.slice(at), ...T.slice(0, at)];
    })
    .slice(0, n);
}
const strmTrackCard = (B) =>
  B.days
    ? `<div class="card"><span class="eyebrow">Takes ${B.days} days</span><p class="sm">Get a short check-in on Today each day, saying what to look at or write down.</p><button class="btn sm ${trackSt()["make:" + B.id] ? "soft" : "accent"}" data-act="strmtrack" data-id="${esc(B.id)}">${trackSt()["make:" + B.id] ? "Stop the check-ins" : "Get a check-in each day"}</button></div>`
    : "";
// opened within the last three days: that one comes first on Today until it is done; one opened and left longer ago goes back into the rotation
const justBegan = (k) => beganSt()[k] && Math.round((parse(today) - parse(beganSt()[k])) / 864e5) <= 3;
const beganSt = () => (triedSt().began = triedSt().began || {});
function strmGo(id) {
  beganSt()["make:" + id] ||= today;
  save();
  navPush();
  tab = "stream";
  ui.strmOpen = id;
  sfx("tap");
  render();
  scrollTo(0, 0);
}
// under a thing to make: the units that explain why it works
function strmIdea(B) {
  const U = strmUnits(B);
  return U.length
    ? `<div class="card"><span class="eyebrow">The idea behind this</span><div class="col">${U.map((id) => `<button class="menurow" data-act="fxopen" data-u="${esc(id)}"><span><b>${esc(DATA.units[id].title)}</b><br><span class="xs muted">A unit to learn from · ${uwLvl(id)}</span></span></button>`).join("")}</div></div>`
    : "";
}
// what a build needs as a prep item: the same one in the prep lists, the shopping list and on the build's own page
const strmPrep = (B) =>
  B.need ? [{ id: `p|make:${B.id}|1|0`, kind: "buy", lead: 1, task: "Get: " + B.need, where: `For “${B.name}”` }] : [];
// one thing to make, opened: what it is, then every step with its picture, then what to try next
function strmPage(B, o) {
  const n = B.steps.length;
  return `<section class="sec pagetop">${shareHead("make:" + B.id, B.name)}<p class="strmtag"><b>Activity: you do and make this</b> · ${n} steps · Level ${B.level}</p></section>
   <section class="sec"><div class="card"><span class="eyebrow">What you need</span>${strmPrep(B)
     .map(
       (p) =>
         `<div class="taskrow ${prepGot(p) ? "done" : ""}"><button class="ckb" data-act="prep" data-id="${p.id}" aria-pressed="${prepGot(p)}" aria-label="Got it: ${esc(B.need)}">${icon("check")}</button><div style="flex:1"><b style="font-weight:700">${esc(B.need)}</b></div><a class="btn soft xs" href="${AZ(B.need)}" target="_blank" rel="noopener">🛒 Shop</a></div>`,
     )
     .join("")}</div>${strmTrackCard(B)}
   <div class="card">${o.first}</div>${o.key}
   ${B.steps.map((s, i) => `<div class="card"><span class="eyebrow">Step ${i + 1} of ${n}</span>${o.steps[i]}<p>${esc(s.t)}</p></div>`).join("")}
   ${strmBehind(B)}
   <div class="card r-you tint">${o.last}<p>${esc(B.after)}</p>${triedRow("make:" + B.id, B.name)}</div>
   ${strmIdea(B)}
   <div class="col">${o.more || ""}<button class="btn soft" data-act="strmback">Back to the list</button></div></section>`;
}
/* What is behind a thing to make (format: content/JOURNEYS.md): its day-by-day plan when the craft takes days, then the
   science, maths, history and people inside it. Drawn with the blocks of a journey. */
const STRM_BEHIND = { science: JNYB.know, maths: JNYB.math, history: JNYB.history, people: JNYB.people };
function strmBehind(B) {
  const days = B.plan || [];
  return `${days.length ? `<div class="card"><span class="eyebrow">Over ${days.length} days</span><ol class="jnysteps">${days.map((d) => `<li><b>${esc(d.t)}</b> ${esc(d.text)}${d.wait ? `<br><span class="sm muted">${esc(d.wait)}</span>` : ""}</li>`).join("")}</ol></div>` : ""}
   ${(B.behind || []).map((x) => `<div class="card jnyb">${STRM_BEHIND[x.kind]({ ...x, title: x.t })}</div>`).join("")}`;
}
// the five levels to choose from, in a stream and in Trivia
const strmLevelBar = (lv) =>
  `<div class="strmlv"><b>Level</b><div class="seg">${[1, 2, 3, 4, 5].map((l) => `<button aria-pressed="${l === lv}" aria-label="Level ${l}" data-act="strmlvl" data-l="${l}">${l}</button>`).join("")}</div></div>`;
// a step back up the trail in Streams: to the list of streams, a stream, or a stream's level
function strmCrumb(key, level) {
  ui.strmOpen = null;
  ui.strm = key || null;
  if (level) ui.strmLvl = +level;
  render();
  scrollTo(0, 0);
}
// where the child is in Streams, as a trail: Streams > a stream > its level > the activity (each but the last is a button)
function strmTrail() {
  const B = strmItems().find((b) => b.id === ui.strmOpen),
    now = B
      ? strmOf(B)
      : STREAMS.find((x) => x.k === ui.strm) ||
        (ui.strm === "trivia" ? TRIVIA : ui.strm === "lens" ? LENSCARD : ui.strm === "why" ? WHYCARD : null),
    top = { t: "Streams", s: "" };
  if (!now) return [top];
  const key = now.k || ui.strm;
  return B
    ? [top, { t: now.name, s: key }, { t: "Level " + B.level, s: key, l: B.level }, { t: B.name }]
    : [top, { t: now.name }];
}
// no stream chosen yet: what is half made, then every stream as a tile with how much of it is done
function strmHome() {
  const D = Object.keys(triedSt().done),
    tile = (k, name, pic, n, isMine) => {
      const d = D.filter(isMine).length;
      return `<button class="strmcard strmtile" data-act="strmpick" data-k="${k}"><span class="strmpic">${pic}</span><b>${name}</b><span class="xs muted">${d ? `<b>✓ ${d} done</b> · ` : ""}${Math.max(0, n - d)} to try</span></button>`;
    },
    pic = (B) => (B.paper ? oriDone(B) : codePic(B.cover, B.name)),
    began = (B) => beganSt()["make:" + B.id],
    going = strmItems()
      .filter((B) => began(B) && !triedOut("make:" + B.id))
      .sort((a, b) => began(b).localeCompare(began(a)))
      .slice(0, 2),
    since = (d) => (d === today ? "today" : d === addDays(today, -1) ? "yesterday" : fmt(d));
  return `<section class="sec pagetop"><h1>Streams</h1></section>${
    going.length
      ? `<section class="sec"><h2>Carry on</h2>${going.map((B) => `<div class="trow strmgo"><span class="strmpic">${pic(B)}</span><span class="grow"><b>${esc(B.name)}</b><br><span class="xs muted">${strmOf(B).name} · started ${since(began(B))}</span></span><button class="btn sm" data-act="strmopen" data-id="${esc(B.id)}">Open</button></div>`).join("")}</section>`
      : ""
  }<section class="sec"><h2>Choose one</h2><div class="strmtiles">${STREAMS.map((s) => {
    const L = strmAll(s.k),
      mine = new Set(L.map((B) => "make:" + B.id));
    return tile(s.k, s.name, pic(L[0]), L.length, (k) => mine.has(k));
  }).join("")}${[
    ["trivia", TRIVIA, (DATA.trivia || []).length, "triv:"],
    ["lens", LENSCARD, lensAll().reduce((n, L) => n + L.moments.length, 0), "lens:"],
    ["why", WHYCARD, whyAll().length, "why:"],
  ]
    .map(([k, c, n, at]) => tile(k, c.name, codePic(c.pic, c.name), n, (x) => x.startsWith(at)))
    .join("")}</div></section>`;
}
function viewStream() {
  const B = strmItems().find((b) => b.id === ui.strmOpen);
  if (B) return B.paper ? oriPage(B) : codePage(B);
  if (ui.strm === "trivia") return trivView();
  if (ui.strm === "lens") return lensList(true);
  if (ui.strm === "why") return whyList(true);
  const now = STREAMS.find((s) => s.k === ui.strm);
  if (!now) return strmHome();
  const lv = strmLevel();
  return `<section class="sec pagetop">${shareHead("stream:" + now.k, now.name)}<p class="sm muted">${now.about}</p></section>
   <section class="sec">
   ${strmLevelBar(lv)}
   <div class="grid2">${strmAll(now.k)
     .filter((b) => b.level === lv)
     .map(
       (b) =>
         `<button class="strmcard" data-act="strmopen" data-id="${esc(b.id)}">${b.paper ? oriDone(b) : codePic(b.cover, b.name)}<b>${triedDone("make:" + b.id) ? "✓ " : ""}${esc(b.name)}</b><span class="sm muted">${b.steps.length} steps · ${esc(b.need)}</span></button>`,
     )
     .join("")}</div></section>`;
}

/* What this file's buttons do, by their data-act name */
Object.assign(ACT, {
  strmpick(b) {
    navPush();
    tab = "stream";
    ui.strmOpen = null;
    ui.strm = b.dataset.k;
    sfx("tap");
    render();
    scrollTo(0, 0);
  },
  strmlvl(b) {
    ui.strmLvl = +b.dataset.l;
    sfx("tap");
    render();
  },
  strmopen(b) {
    strmGo(b.dataset.id);
  },
  tried(b) {
    const D = triedSt().done,
      k = b.dataset.k;
    if (D[k]) delete D[k];
    else D[k] = today;
    sfx(D[k] ? "win" : "flip");
    toast(D[k] ? "Marked as done" : "Marked as not done");
    commit();
  },
  triedno(b) {
    triedSt().no[b.dataset.k] = today;
    delete likeSt()[b.dataset.k.replace(/^(game|paper):/, "$1|")]; // turning a thing down takes its heart back
    sfx("flip");
    toast("Okay, we won't suggest that one again");
    commit();
  },
  strmtrack(b) {
    const k = "make:" + b.dataset.id;
    if (trackSt()[k]) {
      delete trackSt()[k];
      toast("The daily check-ins have stopped");
    } else {
      trackSt()[k] = today;
      beganSt()[k] ||= today;
      toast("You will get a check-in each day on Today");
    }
    sfx("ok");
    commit();
  },
  strmback() {
    goBack();
  },
  strmprint(b) {
    printDoc(codePrintDoc(strmItems().find((x) => x.id === b.dataset.id)));
  },
});
