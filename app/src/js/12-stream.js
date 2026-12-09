/* Stream: things to make with your hands, apart from the lessons. Origami is the first stream.
   A build (DATA.stream.origami, written in app/content/stream/origami.json) is a list of steps. A fold is a line
   (a to b) and the corner that moves (p); the paper is folded here, layer by layer, so every picture is drawn from
   the folds themselves and always matches the words. Where the paper is opened or pushed into a new shape, the
   step gives the new layers (set). The paper is a list of layers, bottom first: {p: corners, u: 1 when the
   coloured side faces up, c: crease lines}. */
const oriAll = () => DATA.stream?.origami || [];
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
  return `<svg class="orisvg oc-${B.col}" viewBox="${((x0 - pad) * 100).toFixed(1)} ${((y0 - pad) * 100).toFixed(1)} ${((x1 - x0 + 2 * pad) * 100).toFixed(1)} ${((y1 - y0 + 2 * pad) * 100).toFixed(1)}" role="img" aria-label="${esc(st ? st.t : "The finished " + B.name.toLowerCase())}">${shapes}${over.join("")}${marks}</svg>`;
}
const oriDone = (B) => oriSvg(B, oriStates(B).pop());
// the level whose builds are showing: the one tapped, or else the child's own
const oriLevel = () => ui.oriLvl || Math.min(5, Math.max(1, S.levels?.sci || 1));
function oriBuildPage(B) {
  const st = oriStates(B),
    n = B.steps.length;
  return `<section class="sec pagetop"><button class="link" data-act="oriback">${icon("back")}All origami</button><h1>${esc(B.name)}</h1><p class="sm muted">Origami · Level ${B.level} · ${n} steps · ${esc(B.need)}</p></section>
   <section class="sec"><div class="card"><span class="eyebrow">This is what you will make</span>${oriSvg(B, st[n])}<p>${esc(B.about)}</p></div>
   <div class="card"><span class="eyebrow">How to read the pictures</span><p class="sm"><svg class="orikeyl" viewBox="0 0 40 6"><polyline class="orifl" points="0,3 40,3"/></svg> Fold along this line, towards you.</p><p class="sm"><svg class="orikeyl" viewBox="0 0 40 6"><polyline class="orifl orimt" points="0,3 40,3"/></svg> Fold along this line, away from you (behind).</p><p class="sm"><svg class="orikeyl" viewBox="0 0 40 6"><polyline class="oricr" points="0,3 40,3"/></svg> A crease made earlier. The arrow shows where the paper goes.</p></div>
   ${B.steps.map((s, i) => `<div class="card"><span class="eyebrow">Step ${i + 1} of ${n}</span>${oriSvg(B, st[i], s)}<p>${esc(s.t)}</p></div>`).join("")}
   <div class="card r-you tint"><span class="eyebrow">Finished</span>${oriSvg(B, st[n])}<p>${esc(B.after)}</p></div>
   <button class="btn soft self-start" data-act="oriback">Back to all origami</button></section>`;
}
function viewStream() {
  const B = oriAll().find((b) => b.id === ui.ori);
  if (B) return oriBuildPage(B);
  const lv = oriLevel();
  return `<section class="sec pagetop"><h1>Stream</h1><p class="sm muted">Things to make with your hands, a little harder at each level. Origami is the first stream. More are coming.</p></section>
   <section class="sec"><div class="sech"><h2 class="fs6">Origami</h2></div><p class="sm muted">Paper folding. No scissors, no glue. Any thin paper works: a page from an old notebook or magazine, or newspaper.</p>
   <div class="orilv"><b>Level</b><div class="seg">${[1, 2, 3, 4, 5].map((l) => `<button aria-pressed="${l === lv}" aria-label="Level ${l}" data-act="orilvl" data-l="${l}">${l}</button>`).join("")}</div></div>
   <div class="grid2">${oriAll()
     .filter((b) => b.level === lv)
     .map(
       (b) =>
         `<button class="oricard" data-act="oriopen" data-id="${esc(b.id)}">${oriDone(b)}<b>${esc(b.name)}</b><span class="sm muted">${b.steps.length} steps · ${esc(b.need)}</span></button>`,
     )
     .join("")}</div></section>`;
}

/* What this file's buttons do, by their data-act name */
Object.assign(ACT, {
  orilvl(b) {
    ui.oriLvl = +b.dataset.l;
    sfx("tap");
    render();
  },
  oriopen(b) {
    navPush();
    ui.ori = b.dataset.id;
    sfx("tap");
    render();
    scrollTo(0, 0);
  },
  oriback() {
    goBack();
  },
});
