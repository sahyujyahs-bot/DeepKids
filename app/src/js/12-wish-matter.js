/* Moving pictures for the journeys on light, art, photography, quantum physics, materials and chemistry (what each
   one is: app/content/wishdocs/matter.md). Sliders go in MOSIM, buttons in MOBTN, both from 12-motion.js. Each is a
   simple picture of something more complicated, and its sentence says so where that matters. Nothing here moves for a
   child who asks for less motion. */
const mxTxt = (x, y, t, a = "middle") =>
  `<text class="cdlab" data-fit="1" x="${x}" y="${y}" text-anchor="${a}">${esc(t)}</text>`;
const mxCirc = (x, y, r, cls, css = "") =>
  `<circle class="${cls}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}"${css ? ` style="${css}"` : ""}/>`;
const mxLine = (pts, cls, css = "") =>
  `<path class="${cls}" d="M${pts.map((q) => q.map((n) => n.toFixed(1)).join(" ")).join("L")}"${css ? ` style="${css}"` : ""}/>`;
const mxNum = (n) => Math.round(n).toLocaleString("en-US");
const mxRound = (n, d = 1) => +n.toFixed(d);
const mxPick = (show, x) => ((show || []).find((s) => x >= s.at[0] && x <= s.at[1]) || {}).say || "";
const mxRgb = (r, g, b) => `rgb(${Math.round(r * 255)},${Math.round(g * 255)},${Math.round(b * 255)})`;
// a thin dotted line, a grey wash, and the way a picture shakes: small paths for animateMotion
const mxDots = "stroke-dasharray:1 1.4";
const mxShake = (R, a, dur) => {
  const q = () => `${((R() - 0.5) * 2 * a).toFixed(1)} ${((R() - 0.5) * 2 * a).toFixed(1)}`;
  return `<animateMotion path="M0 0L${q()}L${q()}L${q()}L0 0" dur="${dur.toFixed(2)}s" repeatCount="indefinite"/>`;
};
// something that comes and goes after a delay (the newest photon, a line in a spectrum)
const mxAppear = (t) => `<set attributeName="opacity" to="1" begin="${t}s" fill="freeze"/>`;

// names a colour from the strengths of red, green and blue in it (each 0 to 1)
function mxColourName(r, g, b) {
  const hi = Math.max(r, g, b),
    lo = Math.min(r, g, b),
    d = hi - lo;
  if (hi < 0.12) return "black";
  if (d < 0.12) return hi > 0.85 ? "white" : hi > 0.45 ? "grey" : "dark grey";
  const h = (((hi === r ? (g - b) / d : hi === g ? 2 + (b - r) / d : 4 + (r - g) / d) * 60) % 360) + 360,
    name = [
      [15, "red"],
      [45, "orange"],
      [75, "yellow"],
      [165, "green"],
      [205, "cyan"],
      [255, "blue"],
      [285, "purple"],
      [335, "magenta"],
    ].find(([to]) => h % 360 < to);
  return `${hi < 0.5 ? "dark " : lo / hi > 0.5 ? "pale " : ""}${name ? name[1] : "red"}`;
}

// a ray of sunlight through a raindrop of radius 1, entering b of the way up from the middle: in, one bounce, out
function mxRay(b, n) {
  const dot = (u, v) => u[0] * v[0] + u[1] * v[1],
    bend = (d, N, eta) => {
      const c = -dot(d, N),
        m = eta * c - Math.sqrt(1 - eta * eta * (1 - c * c));
      return [eta * d[0] + m * N[0], eta * d[1] + m * N[1]];
    },
    E = [-Math.sqrt(1 - b * b), -b],
    t = bend([1, 0], E, 1 / n),
    s = -2 * dot(E, t),
    B = [E[0] + s * t[0], E[1] + s * t[1]],
    k = 2 * dot(t, B),
    r = [t[0] - k * B[0], t[1] - k * B[1]],
    s2 = -2 * dot(B, r),
    X = [B[0] + s2 * r[0], B[1] + s2 * r[1]],
    e = bend(r, [-X[0], -X[1]], n);
  return { E, B, X, e, deg: (Math.atan2(e[1], -e[0]) * 180) / Math.PI };
}
// water bends each colour a little differently (about these numbers); red turns back least, violet most
const MXDROP = [
  ["red", 1.331, "#e53935"],
  ["yellow", 1.333, "#f9a825"],
  ["green", 1.3345, "#2e9e44"],
  ["blue", 1.338, "#1e63e0"],
  ["violet", 1.344, "#7b2cbf"],
];
// the most a colour can turn back, over every place the ray can enter
const mxMostTurned = (n) => Math.max(...Array.from({ length: 200 }, (_, i) => mxRay(i / 200, n).deg));

// the real colours of hydrogen's visible lines, and the numbers from the energy steps (Rydberg's number for hydrogen)
const MXLINE = { 3: "#e53935", 4: "#10b6c6", 5: "#5a4cf0", 6: "#8f3df0" };
const MXRYD = 1.0967758e7,
  MXRUNG = [0, 62, 36, 25, 18, 13, 8.5];
const mxNm = (hi, lo) => 1e9 / (MXRYD * (1 / lo ** 2 - 1 / hi ** 2));

// the scene a camera sensor looks at: sky, sun, hill and a small house, as red, green, blue (0 to 1) at a place (0 to 1)
function mxScene(u, v) {
  const d = Math.hypot(u - 0.72, v - 0.22);
  if (v > 0.52 && v < 0.74 && u > 0.2 && u < 0.26 && v > 0.62) return [0.3, 0.18, 0.1];
  if (v > 0.52 && v < 0.74 && u > 0.12 && u < 0.34) return [0.78, 0.32, 0.22];
  if (v > 0.42 && v <= 0.52 && Math.abs(u - 0.23) < (v - 0.42) * 2.2 + 0.01) return [0.35, 0.2, 0.18];
  if (v > 0.62 + 0.05 * Math.sin(7 * u + 1)) return [0.2 + 0.1 * u, 0.55, 0.25];
  if (d < 0.11) return [1, 0.78, 0.18];
  const glow = Math.max(0, 1 - d / 0.3) * 0.5;
  return [0.3 + 0.48 * v + glow * 0.7, 0.55 + 0.35 * v + glow * 0.4, 0.92 + 0.08 * v];
}
// a picture of n by n squares as a data address the drawing can show (squares stay square: no smoothing)
function mxPhoto(n) {
  const c = document.createElement("canvas"),
    x = c.getContext("2d"),
    im = x.createImageData(n, n);
  c.width = c.height = n;
  for (let i = 0; i < n * n; i++) {
    const s = mxScene(((i % n) + 0.5) / n, (((i / n) | 0) + 0.5) / n);
    im.data.set([s[0] * 255, s[1] * 255, s[2] * 255, 255], i * 4);
  }
  x.putImageData(im, 0, 0);
  return c.toDataURL();
}

// the two-gap pattern: where electrons are likely to land (a screen position from -34 to 34), for both gaps open, a
// detector at the gaps (two heaps), or one gap shut. Stripes come from the first; the others have none.
const mxSpread = (y) => (y ? (Math.sin((Math.PI * y) / 26) / ((Math.PI * y) / 26)) ** 2 : 1);
const MXGAP = 7;
function mxLanding(R, gap) {
  const at = gap === 2 ? 0 : gap === 0 ? -MXGAP : MXGAP,
    cum = [];
  let tot = 0;
  for (let i = 0; i <= 680; i++) {
    const y = i / 10 - 34;
    tot += gap === 2 ? Math.cos((Math.PI * y) / 7) ** 2 * mxSpread(y) : mxSpread(y - at);
    cum.push(tot);
  }
  const u = R() * tot;
  let lo = 0,
    hi = 680;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (cum[mid] < u) lo = mid + 1;
    else hi = mid;
  }
  return lo / 10 - 34;
}

// a rubber chain: a coil of 46 short pieces pointing every which way. Stretching turns each piece back towards the line of the pull.
function mxChain(i, stretch) {
  const R = rng(i + 3),
    f = 1 / (1 + 0.8 * (stretch / 100) ** 1.6);
  let x = 0,
    y = 0;
  const pts = [[0, 0]];
  for (let k = 0; k < 46; k++) {
    const h = (R() - 0.5) * 2 * Math.PI * f;
    x += 2.2 * Math.cos(h);
    y += 2.2 * Math.sin(h);
    pts.push([x, y]);
  }
  return pts;
}
// how hard a chain is to pull further, from how straight it already is (r from 0 to 1): the inverse Langevin curve
const mxPull = (r) => (r * (3 - r * r)) / (1 - r * r);

// what 100 g of water holds, from standard tables (grams, rounded where the text says), by degrees C
const MXSOL = {
  t: [0, 20, 40, 60, 80, 100],
  sugar: [179, 204, 238, 287, 362, 487],
  salt: [35.7, 35.9, 36.4, 37.1, 38, 39.2],
};
function mxHolds(list, t) {
  const i = Math.min(4, Math.floor(t / 20)),
    f = (t - MXSOL.t[i]) / 20;
  return list[i] + (list[i + 1] - list[i]) * f;
}

Object.assign(MOSIM, {
  // a raindrop seen from the side: a ray in, one bounce, out, for five colours; where it leaves; how high the bow is
  raindrop: {
    sliders: () => [
      ["b", "How far up the ray enters", [0, 95, 80], " %"],
      ["h", "Height of the Sun", [0, 60, 10], " °"],
    ],
    draw(p, v) {
      const cx = 78,
        cy = 33,
        R = 26,
        at = (q) => [cx + R * q[0], cy + R * q[1]],
        b = v.b / 100,
        rays = MXDROP.map(([, n, col]) => ({ col, ...mxRay(b, n) })),
        red = rays[0],
        vio = rays[4],
        curve = (n, col) =>
          mxLine(
            Array.from({ length: 49 }, (_, i) => [8 + (i / 48) * 48, 107 - (mxRay((i / 48) * 0.99, n).deg / 45) * 24]),
            "cdthread",
            `stroke:${col};stroke-width:1.2`,
          ),
        dot = (r) => [8 + b * 48 * (1 / 0.99), 107 - (r.deg / 45) * 24],
        top = 42 - v.h,
        a = (deg) => (deg * Math.PI) / 180,
        eye = [72, 104],
        far = (deg) => [eye[0] + 40 * Math.cos(a(deg)), eye[1] - 40 * Math.sin(a(deg))];
      return {
        svg:
          `<svg x="0" y="0" width="120" height="74" viewBox="0 0 120 74" overflow="hidden">` +
          mxLine([[0, cy - R * b], at(red.E)], "cdthread", "stroke:var(--ink);stroke-width:1.4") +
          `<circle class="cdc" cx="${cx}" cy="${cy}" r="${R}"/>` +
          rays
            .map((r) => {
              const o = at(r.X);
              return (
                mxLine([at(r.E), at(r.B), o], "cdthread", `stroke:${r.col};stroke-width:1`) +
                mxLine([o, [o[0] + 70 * r.e[0], o[1] + 70 * r.e[1]]], "cdthread", `stroke:${r.col};stroke-width:1`)
              );
            })
            .join("") +
          mxLine([at(red.X), [at(red.X)[0] - 70, at(red.X)[1]]], "cdthread", mxDots) +
          `</svg>` +
          mxTxt(18, 5, "sunlight") +
          mxLine(
            [
              [8, 107],
              [56, 107],
            ],
            "cdthread",
          ) +
          mxLine(
            [
              [8, 107],
              [8, 82],
            ],
            "cdthread",
          ) +
          curve(1.331, "#e53935") +
          curve(1.344, "#7b2cbf") +
          mxCirc(dot(red)[0], dot(red)[1], 1.8, "cdf", "fill:#e53935") +
          mxCirc(dot(vio)[0], dot(vio)[1], 1.8, "cdf", "fill:#7b2cbf") +
          mxTxt(32, 115, "where it enters") +
          mxTxt(20, 80, "angle out") +
          `<svg x="64" y="76" width="56" height="36" viewBox="64 76 56 36" overflow="hidden">` +
          mxLine(
            [
              [64, 104],
              [118, 104],
            ],
            "cdc",
          ) +
          mxLine([eye, far(-v.h)], "cdthread", mxDots) +
          (top > 0 ? mxLine([eye, far(top)], "cdpath") : "") +
          `</svg>` +
          mxTxt(90, 80, top > 0 ? `bow top: ${top}°` : "bow below ground"),
        say: `The ray enters ${v.b}% of the way up. Red leaves ${mxRound(red.deg)}° from the line back to the Sun, violet ${mxRound(vio.deg)}°. The most red can turn back is about ${mxRound(mxMostTurned(1.331))}° and violet about ${mxRound(mxMostTurned(1.344))}°: many rays pile up there, which is why we see a bright bow. ${top > 0 ? `With the Sun ${v.h}° high, the top of the bow is about 42 − ${v.h} = ${top}° above the ground.` : `With the Sun ${v.h}° high, the top of the bow would be under the ground.`}`,
      };
    },
  },
  // three torches on a dark wall and, with the same sliders, three paints on white paper
  lightmix: {
    sliders: () => [
      ["r", "Red torch, cyan paint", [0, 10, 10], ""],
      ["g", "Green torch, magenta paint", [0, 10, 0], ""],
      ["b", "Blue torch, yellow paint", [0, 10, 0], ""],
    ],
    draw(p, v) {
      const [r, g, b] = [v.r / 10, v.g / 10, v.b / 10],
        disc = (x, y, col, mode) =>
          `<circle cx="${x}" cy="${y}" r="15" style="fill:${col};mix-blend-mode:${mode}"/><circle cx="${x}" cy="${y}" r="15" style="fill:none;stroke:#888;stroke-width:.3"/>`,
        words = (pairs, all, none) => {
          const on = pairs.filter((q) => q[1] > 0 && q[2] > 0).map((q) => `${q[0]} = ${mxColourName(...q[3])}`);
          if (r && g && b) on.push(`all three = ${mxColourName(...all)}`);
          return on.length ? on.join("; ") : none;
        };
      return {
        svg:
          `<g style="isolation:isolate"><rect x="1" y="2" width="57" height="58" style="fill:#101018"/>` +
          disc(20, 22, mxRgb(r, 0, 0), "screen") +
          disc(39, 22, mxRgb(0, g, 0), "screen") +
          disc(29.5, 38.5, mxRgb(0, 0, b), "screen") +
          `</g><g style="isolation:isolate"><rect x="62" y="2" width="57" height="58" style="fill:#fff;stroke:var(--ink);stroke-width:.5"/>` +
          disc(81, 22, mxRgb(1 - r, 1, 1), "multiply") +
          disc(100, 22, mxRgb(1, 1 - g, 1), "multiply") +
          disc(90.5, 38.5, mxRgb(1, 1, 1 - b), "multiply") +
          `</g>` +
          mxTxt(30, 67, "light adds") +
          mxTxt(90, 67, "paint takes away"),
        say: `Light: ${words(
          [
            ["red + green", r, g, [r, g, 0]],
            ["green + blue", g, b, [0, g, b]],
            ["red + blue", r, b, [r, 0, b]],
          ],
          [r, g, b],
          "only one torch is on",
        )}. Paint, with the same sliders: ${words(
          [
            ["cyan + magenta", r, g, [1 - r, 1 - g, 1]],
            ["cyan + yellow", r, b, [1 - r, 1, 1 - b]],
            ["magenta + yellow", g, b, [1, 1 - g, 1 - b]],
          ],
          [1 - r, 1 - g, 1 - b],
          "only one paint is on",
        )}. The paint here is a simple model: each paint takes away all of its colour at 10. Real paints do not quite reach black.`,
      };
    },
  },
  // a recipe of spoons: two paints, the mix as the colours they send back multiplied by how much of each is in it
  spoonmix: {
    sliders: (p) => [["n", p.label, [0, p.total, p.start], ""]],
    draw(p, v) {
      const w = v.n / p.total,
        mix = (n) => p.a[1].map((c, i) => c ** (n / p.total) * p.b[1][i] ** (1 - n / p.total)),
        spoon = (i) => (i < v.n ? p.a[1] : p.b[1]);
      return {
        svg:
          Array.from({ length: p.total }, (_, i) =>
            mxCirc(6 + i * 11, 9, 4.4, "cdc", `fill:${mxRgb(...spoon(i))}`),
          ).join("") +
          mxTxt(60, 22, `${v.n} ${p.a[0]} + ${p.total - v.n} ${p.b[0]}`) +
          mxCirc(60, 42, 14, "cdc", `fill:${mxRgb(...mix(v.n))}`) +
          Array.from(
            { length: p.total + 1 },
            (_, i) =>
              `<rect class="cdc" x="${(5 + i * 9.6).toFixed(1)}" y="62" width="8" height="8" style="fill:${mxRgb(...mix(i))}${i === v.n ? ";stroke-width:2" : ""}"/>`,
          ).join("") +
          mxTxt(60, 78, "all the recipes"),
        say: `${v.n} ${p.a[0]} and ${p.total - v.n} ${p.b[0]} (${mxRound(w * 100, 0)}% ${p.a[0]}). ${mxPick(p.show, v.n)} The colours here come from a simple model of mixing; your paints will differ a little, so try them.`,
      };
    },
  },
  // the Moon on its orbit seen from above, and the Moon's shadow on Earth as the Sun would see it (Earth and shadow to scale)
  eclipseline: {
    sliders: () => [
      ["m", "Moon's place round its orbit (0 = new Moon)", [-100, 100, 0], ""],
      ["t", "Tilt of the Moon's orbit", [0, 5, 0], " °"],
    ],
    draw(p, v) {
      const rad = (d) => (d * Math.PI) / 180,
        th = Math.sign(v.m) * 180 * (Math.abs(v.m) / 100) ** 3,
        a = rad(th),
        ex = 70,
        ey = 22,
        R = 17,
        mx = ex - R * Math.cos(a),
        my = ey - R * Math.sin(a),
        len = 125 - mx,
        half = (s) => 1.6 + (1.7 * s) / R,
        along = 384.4 * Math.sin(a),
        up = 384.4 * Math.sin(rad(v.t) * Math.cos(a)),
        k = 2.2,
        dist = Math.hypot(along, up),
        hours = Math.abs(th) / 0.508;
      let say;
      if (Math.abs(th) > 170) {
        say =
          "Full Moon: the Moon is on the far side of Earth. Earth's shadow can fall on it then (a lunar eclipse), and the same tilt decides whether it does.";
      } else if (Math.abs(th) > 20) {
        say = "The Moon is not between the Sun and Earth, so its shadow points away into space.";
      } else if (dist < 6.4) {
        say =
          "The dark middle of the shadow falls on Earth: people on that small patch see the Sun covered (or a ring left).";
      } else if (dist < 9.9) {
        say = "Only the half-dark part of the shadow falls on Earth: people there see the Sun partly covered.";
      } else {
        say = "The shadow misses Earth: it passes above, below or beside it. No solar eclipse.";
      }
      return {
        svg:
          [10, 22, 34]
            .map((y) => `<path class="cdthread" d="M1 ${y}H14M11 ${y - 1.5}L14 ${y}L11 ${y + 1.5}"/>`)
            .join("") +
          mxTxt(8, 6, "sunlight") +
          `<svg x="0" y="0" width="120" height="46" viewBox="0 0 120 46" overflow="hidden">` +
          `<circle class="cdthread" cx="${ex}" cy="${ey}" r="${R}" style="${mxDots}"/>` +
          `<path d="M${mx.toFixed(1)} ${(my - 1.6).toFixed(1)}L125 ${(my - half(len)).toFixed(1)}V${(my + half(len)).toFixed(1)}L${mx.toFixed(1)} ${(my + 1.6).toFixed(1)}Z" style="fill:var(--ink);opacity:.18"/>` +
          `<path d="M${mx.toFixed(1)} ${(my - 1.6).toFixed(1)}L${(mx + 0.974 * R).toFixed(1)} ${my.toFixed(1)}L${mx.toFixed(1)} ${(my + 1.6).toFixed(1)}Z" style="fill:var(--ink);opacity:.5"/>` +
          mxCirc(ex, ey, 4, "cdf") +
          mxCirc(mx, my, 1.7, "cdgoal") +
          `</svg>` +
          mxTxt(ex, ey + 10, "Earth") +
          mxTxt(mx, my > ey + 6 ? my + 7 : my - 3.5, "Moon") +
          mxTxt(28, 52, "from the Sun") +
          mxCirc(28, 74, 14, "cdf") +
          `<svg x="0" y="56" width="62" height="40" viewBox="0 56 62 40" overflow="hidden">` +
          (Math.cos(a) > 0
            ? mxCirc(28 - along * k, 74 - up * k, 3.53 * k, "cdc", "fill:var(--ink);opacity:.25;stroke:none") +
              mxCirc(28 - along * k, 74 - up * k, 1.2, "cdx")
            : "") +
          `</svg>` +
          mxTxt(62, 52, "light, 1 second", "start") +
          mxLine(
            [
              [62, 55],
              [62 + 43.7, 55],
            ],
            "cdarrow",
            "stroke-width:1.6",
          ) +
          mxTxt(62, 66, "Earth to Moon", "start") +
          mxLine(
            [
              [62, 69],
              [118, 69],
            ],
            "cdthread",
            "stroke:var(--ink);stroke-width:1.6",
          ),
        say: `${say} ${Math.abs(th) <= 20 ? `The Moon is ${mxRound(Math.abs(th), 1)}° (about ${mxRound(hours, 0)} hours) from new Moon, and the middle of its shadow passes ${mxRound(dist, 1)} thousand km from the middle of Earth. Earth is 6.4 thousand km from middle to edge, and the half-dark part reaches 3.5 thousand km beyond the dark middle, so a shadow within about 10 can touch Earth. ` : ""}In the real sky the shadow crosses Earth only within about 3 hours of new Moon, and only when the tilted orbit puts the Moon near the Sun–Earth line: about twice a year. The top picture is not to scale; the Earth picture is. The bars are true: light goes 300 thousand km in a second, and the Moon is 384 thousand km away.`,
      };
    },
  },
  // a sensor close-up and the picture made from every square's count; tap a square or the picture to look at another
  pixelsensor: {
    sliders: (p) => [["n", p.label, [p.min, p.max, p.start], ""]],
    draw(p, v, el) {
      const n = v.n,
        pu = +(el.dataset.u ?? 0.45),
        pv = +(el.dataset.v ?? 0.5),
        pick = [Math.min(n - 1, (pu * n) | 0), Math.min(n - 1, (pv * n) | 0)],
        win = Math.min(6, n),
        i0 = Math.max(0, Math.min(n - win, pick[0] - (win >> 1))),
        j0 = Math.max(0, Math.min(n - win, pick[1] - (win >> 1))),
        c = 45 / win,
        cell = (gi, gj) => {
          const ch = (gi % 2) + (gj % 2) === 1 ? 1 : gi % 2 ? 2 : 0,
            val = mxScene((gi + 0.5) / n, (gj + 0.5) / n)[ch];
          return { ch, count: Math.round(val * 1000), val };
        },
        me = cell(...pick),
        side = 58 / n;
      return {
        svg:
          mxTxt(27, 6, "close-up") +
          mxTxt(87, 6, "photograph") +
          Array.from({ length: win * win }, (_, k) => {
            const gi = i0 + (k % win),
              gj = j0 + ((k / win) | 0),
              q = cell(gi, gj),
              col = [0, 0, 0];
            col[q.ch] = q.val;
            return `<rect class="cdc${gi === pick[0] && gj === pick[1] ? " cdhi" : ""}" data-act="pxtap" data-u="${((gi + 0.5) / n).toFixed(4)}" data-v="${((gj + 0.5) / n).toFixed(4)}" x="${(4 + (k % win) * c).toFixed(1)}" y="${(9 + ((k / win) | 0) * c).toFixed(1)}" width="${c.toFixed(1)}" height="${c.toFixed(1)}" style="fill:${mxRgb(...col)}"/>`;
          }).join("") +
          `<image href="${mxPhoto(n)}" x="58" y="9" width="58" height="58" preserveAspectRatio="none" style="image-rendering:pixelated"/>` +
          `<rect class="cdc cdhi" x="${(58 + i0 * side).toFixed(1)}" y="${(9 + j0 * side).toFixed(1)}" width="${Math.max(win * side, 2).toFixed(1)}" height="${Math.max(win * side, 2).toFixed(1)}" style="fill:none"/>` +
          Array.from(
            { length: 100 },
            (_, k) =>
              `<rect data-act="pxtap" data-u="${(((k % 10) + 0.5) / 10).toFixed(2)}" data-v="${((((k / 10) | 0) + 0.5) / 10).toFixed(2)}" x="${58 + (k % 10) * 5.8}" y="${9 + ((k / 10) | 0) * 5.8}" width="5.8" height="5.8" fill="#0000"/>`,
          ).join("") +
          mxTxt(27, 63, `${["red", "green", "blue"][me.ch]} filter`) +
          mxTxt(27, 70, `counted ${me.count}`) +
          mxTxt(87, 75, `${n} × ${n}`),
        say: `${mxPick(p.show, n)} Each square counts the light particles that reach it through one filter (a simple picture of a sensor: here full light counts as 1,000; a real one counts far more). The camera works out the other two colours of each square from its neighbours, and the squares together make the photograph.`,
      };
    },
  },
  // the two-gap experiment, one electron at a time: where each lands, a count in each band, and what a detector or a shut gap does
  twogaps: {
    sliders: (p) => [
      ["d", p.label, [0, 100, 0], ""],
      ["det", "Detector at the gaps (0 off, 1 on)", [0, 1, 0], ""],
      ["one", "Shut one gap (0 no, 1 yes)", [0, 1, 0], ""],
    ],
    draw(p, v) {
      const n = Math.round(p.n[1] ** (v.d / 100)),
        det = v.det && !v.one,
        R = rng(7),
        X = rng(11),
        G = rng(5),
        heaps = [[], []],
        bins = Array(40).fill(0);
      let last;
      for (let i = 0; i < n; i++) {
        const g = det ? (G() < 0.5 ? 0 : 1) : v.one ? 1 : 2,
          y = mxLanding(R, g),
          x = 82 + X() * 6;
        heaps[g === 2 ? 0 : g].push(`M${x.toFixed(1)} ${(40 + y).toFixed(1)}h0`);
        bins[Math.min(39, Math.floor((y + 34) / 1.7))]++;
        last = [x, 40 + y, g];
      }
      const top = Math.max(10, ...bins),
        dots = (list, col) =>
          `<path class="cdthread" d="${list.join("")}" style="stroke:${col};stroke-width:.9;stroke-linecap:round"/>`,
        gaps = [32, 48],
        used = gaps[last[2]];
      return {
        svg:
          mxCirc(6, 40, 2.4, "cdgoal") +
          mxLine(
            [
              [40, 4],
              [40, gaps[0] - 1.5],
            ],
            "cdarrow",
          ) +
          mxLine(
            [
              [40, gaps[0] + 1.5],
              [40, gaps[1] - 1.5],
            ],
            "cdarrow",
          ) +
          mxLine(
            [
              [40, gaps[1] + 1.5],
              [40, 76],
            ],
            "cdarrow",
          ) +
          `<rect class="cdc" x="80" y="4" width="10" height="72"/>` +
          dots(heaps[0], det ? "#5a4cf0" : "var(--ink)") +
          dots(heaps[1], det ? "#e8861a" : "var(--ink)") +
          (det
            ? mxLine(
                [
                  [6, 40],
                  [40, used],
                  [last[0], last[1]],
                ],
                "cdthread",
                mxDots,
              )
            : "") +
          mxCirc(last[0], last[1], 2, "cdgoal", "stroke-width:.6") +
          (det
            ? `<path class="cdbad" d="M38.5 ${used - 1.5}L41.5 ${used + 1.5}M41.5 ${used - 1.5}L38.5 ${used + 1.5}"/>`
            : "") +
          (v.one
            ? mxLine(
                [
                  [40, gaps[0] - 1.5],
                  [40, gaps[0] + 1.5],
                ],
                "cdarrow",
              )
            : "") +
          bins
            .map(
              (c, i) =>
                `<rect class="cdf" x="96" y="${(6 + i * 1.7).toFixed(1)}" width="${((c / top) * 20).toFixed(1)}" height="1.5"/>`,
            )
            .join("") +
          mxTxt(10, 49, "source") +
          mxTxt(40, 79, "wall") +
          mxTxt(86, 79, "screen") +
          mxTxt(108, 79, "count"),
        say: `${mxNum(n)} electron${n === 1 ? " has" : "s have"} landed. ${v.one ? p.oneSay : det && n > 300 ? p.detSay : mxPick(p.show, n)}${det && n <= 300 ? " The little cross marks the gap this one went through." : ""}`,
      };
    },
  },
  // a block of iron atoms in two layers, carbon squeezed between them, and how easily the top layer slides
  steelatoms: {
    sliders: (p) => [
      ["c", p.label, [p.min, p.max, p.start], ""],
      ["heat", "Heat (0 cold, 10 very hot)", [0, 10, 0], ""],
    ],
    draw(p, v) {
      const wt = v.c / 100,
        x = wt / 12.011 / (wt / 12.011 + (100 - wt) / 55.845),
        per100 = (100 * x) / (1 - x),
        nC = Math.round((84 * x) / (1 - x)),
        lock = Math.min(1, v.c / 200),
        eff = Math.max(0, lock - v.heat * 0.04),
        slip = 7 * (1 - eff),
        sp = 7.6,
        R = rng(v.heat + 5),
        calm = motionCalm(),
        atom = (cx, cy, r, cls, css = "", amp = 0) =>
          `<g>${calm || !amp ? "" : mxShake(R, amp, 0.5 + R() * 0.5)}${mxCirc(cx, cy, r, cls, css)}</g>`,
        rows = (y0, shift) =>
          Array.from({ length: 3 * 14 }, (_, k) => {
            const r = (k / 14) | 0;
            return atom(
              8 + (k % 14) * sp + ((r + shift) % 2) * (sp / 2),
              y0 - r * 6.58,
              3.6,
              shift ? "cdkeep" : "cdf",
              "stroke:var(--ink);stroke-width:.5",
              v.heat * 0.13,
            );
          }).join(""),
        holes = Array.from({ length: 14 }, (_, k) => 8 + k * sp + sp / 2).filter((q, k) => k < 13),
        pick = holes
          .map((q, k) => [(k * 5) % 13, q])
          .sort((a, b) => a[0] - b[0])
          .slice(0, nC);
      return {
        svg:
          `<g>${calm ? "" : `<animateMotion path="M0 0L${slip.toFixed(1)} 0L0 0" dur="2.6s" repeatCount="indefinite"/>`}${rows(41, 1)}</g>` +
          rows(63, 0) +
          pick
            .map(([, q]) => atom(q, 45.4, 2.1, "cdx", "stroke:var(--surface);stroke-width:.6", v.heat * 0.06))
            .join("") +
          mxLine(
            [
              [10, 14],
              [34, 14],
            ],
            "cdarrow",
          ) +
          mxLine(
            [
              [34, 14],
              [30, 11],
              [30, 17],
            ],
            "cdarrow",
          ) +
          mxTxt(60, 8, "push the top layer") +
          mxTxt(
            60,
            78,
            pick.length ? `${pick.length} carbon atom${pick.length > 1 ? "s" : ""} drawn` : "no carbon atoms",
          ),
        say: `${mxRound(wt, 2)}% carbon: about ${mxRound(per100, 1)} carbon atoms for every 100 iron atoms. ${mxPick(p.show, v.c)} ${v.heat ? "Hot metal is softer: the shaking helps the layers past the carbon." : ""} A simple picture of a much more complicated story: real steel also depends on how it is heated and cooled.`,
      };
    },
  },
  // long chains inside a rubber band: curled and tangled, straightened by stretching, tied together by cross-links
  rubberchains: {
    sliders: (p) => [
      ["s", p.label, [p.min, p.max, p.start], " %"],
      ["x", "Cross-links (0 none, 10 many)", [0, 10, 4], ""],
    ],
    draw(p, v) {
      const lam = 1 + v.s / 100,
        chains = Array.from({ length: 6 }, (_, i) => {
          const c = mxChain(i, v.s),
            mid = (Math.min(...c.map((q) => q[0])) + Math.max(...c.map((q) => q[0]))) / 2,
            end = c[46];
          return {
            pts: c.map((q) => [60 + q[0] - mid, 10 + i * 8 + q[1] - end[1] / 2]),
            r: Math.hypot(...end) / (46 * 2.2),
          };
        }),
        links = [
          [0, 19],
          [3, 30],
          [4, 10],
          [1, 38],
          [2, 24],
          [0, 33],
          [3, 14],
          [1, 41],
          [4, 28],
          [2, 6],
        ].slice(0, v.x),
        xs = chains.flatMap((c) => c.pts.map((q) => q[0])),
        ys = chains.flatMap((c) => c.pts.map((q) => q[1])),
        meanR = chains.reduce((s, c) => s + c.r, 0) / 6,
        pull = v.x * mxPull(Math.min(0.97, meanR)) * 0.1;
      return {
        svg:
          `<svg x="0" y="0" width="120" height="70" viewBox="0 0 120 70" overflow="hidden">` +
          `<rect class="cdc cdoff" x="${Math.min(...xs) - 3}" y="${Math.min(...ys) - 3}" width="${Math.max(...xs) - Math.min(...xs) + 6}" height="${Math.max(...ys) - Math.min(...ys) + 6}" rx="4"/>` +
          chains.map((c) => mxLine(c.pts, "cdthread", "stroke:var(--aqua);stroke-width:1.1")).join("") +
          links
            .map(([a, k]) => mxLine([chains[a].pts[k], chains[a + 1].pts[k]], "cdarrow", "stroke-width:1.2"))
            .join("") +
          links
            .map(([a, k]) => mxCirc(...chains[a].pts[k], 1.2, "cdx") + mxCirc(...chains[a + 1].pts[k], 1.2, "cdx"))
            .join("") +
          `</svg>` +
          mxTxt(60, 76, `pull needed: ${mxRound(Math.min(pull, 99), 1)}`),
        say: `Stretched ${v.s}% longer: ${mxRound(lam, 1)} times as long. ${mxPick(p.show, v.s)} ${v.x ? `The pull needed (in made-up units) rises faster and faster as the chains straighten, and more cross-links give more pull.` : "With no cross-links the chains slide past each other, so there is no pull back and the band does not spring back."} A simple picture: a real band has far more chains, in three dimensions.`,
      };
    },
  },
  // two glasses of water with dots for water, sugar and salt: warmer water moves faster and holds more sugar
  sugarglass: {
    sliders: () => [["t", "Water temperature", [0, 100, 20], " °C"]],
    draw(p, v) {
      const sugar = mxHolds(MXSOL.sugar, v.t),
        salt = mxHolds(MXSOL.salt, v.t),
        calm = motionCalm(),
        glass = (x0, name, put, held, col) => {
          const R = rng(x0 + 3),
            dissolved = Math.round(Math.min(put, held) / 5),
            total = put / 5,
            heap = total - dissolved,
            move = (a) => (calm ? "" : mxShake(R, a, 3.6 - (v.t / 100) * 2.1));
          return (
            `<path class="cdc" d="M${x0} 8L${x0 + 2} 58L${x0 + 46} 58L${x0 + 48} 8"/>` +
            `<path class="cdc cdoff" d="M${x0 + 1} 14L${x0 + 2} 58L${x0 + 46} 58L${x0 + 47} 14Z" style="opacity:.55"/>` +
            Array.from(
              { length: 36 },
              () =>
                `<g>${move(2)}${mxCirc(x0 + 5 + R() * 38, 16 + R() * 34, 0.9, "cdc cdoff", "stroke:none;fill:var(--muted)")}</g>`,
            ).join("") +
            Array.from(
              { length: dissolved },
              () => `<g>${move(2.6)}${mxCirc(x0 + 5 + R() * 38, 18 + R() * 32, 1.5, col)}</g>`,
            ).join("") +
            Array.from({ length: heap }, (_, k) =>
              mxCirc(x0 + 5 + (k % 14) * 3 + (((k / 14) | 0) % 2) * 1.5, 56 - ((k / 14) | 0) * 2.6, 1.4, col),
            ).join("") +
            mxTxt(x0 + 24, 66, name)
          );
        };
      return {
        svg:
          glass(6, "sugar 300 g", 300, sugar, "cdgoal") +
          glass(66, "salt 50 g", 50, salt, "cdx") +
          mxTxt(60, 75, `${v.t} °C`),
        say: `At ${v.t} °C, 100 g of water holds up to about ${mxNum(sugar)} g of sugar and ${mxNum(salt)} g of salt: ${mxRound(sugar / salt, 1)} times as much sugar. Of the 300 g of sugar put in, ${mxNum(300 - Math.min(300, sugar))} g is left in a heap; of the 50 g of salt, ${mxNum(50 - Math.min(50, salt))} g.${v.t > 20 ? ` Since 20 °C the sugar number has grown by ${mxNum((sugar / mxHolds(MXSOL.sugar, 20) - 1) * 100)}% and the salt number by ${mxRound((salt / mxHolds(MXSOL.salt, 20) - 1) * 100, 1)}%.` : ""} ${mxPick(p.show, v.t)} The dots move faster as it warms (the picture shows more speed-up than there is: real water molecules speed up by about a sixth from 0 to 100 °C). Numbers are from standard tables.`,
      };
    },
  },
  // a drop of water as a swarm of bent molecules with hydrogen bonds: ice below 0, a liquid, steam from 100
  waterswarm: {
    sliders: () => [["t", "Temperature", [-10, 110, 20], " °C"]],
    draw(p, v) {
      const ice = v.t <= 0,
        steam = v.t >= 100,
        calm = motionCalm(),
        R = rng(4),
        b = 12.5,
        sites = ice
          ? Array.from({ length: 24 }, (_, k) => {
              const sub = k % 2,
                m = (k >> 1) % 4,
                n = (k / 8) | 0;
              return [19 + 1.732 * b * (m + n / 2) + sub * 0.866 * b, 12 + 1.5 * b * n + sub * 0.5 * b];
            })
          : Array.from({ length: 24 }, (_, k) =>
              steam
                ? [8 + R() * 104, 8 + R() * 56]
                : [14 + (k % 6) * 18 + (R() - 0.5) * 7, 14 + ((k / 6) | 0) * 15 + (R() - 0.5) * 6],
            ),
        near = (q) =>
          sites
            .filter((o) => o !== q)
            .sort((x, y) => Math.hypot(x[0] - q[0], x[1] - q[1]) - Math.hypot(y[0] - q[0], y[1] - q[1]))[0],
        mols = sites.map((q) => {
          const n = near(q),
            th = steam ? R() * 6.283 : Math.atan2(n[1] - q[1], n[0] - q[0]) - 0.912,
            at = (s) => [q[0] + 5 * Math.cos(th + s * 0.912), q[1] + 5 * Math.sin(th + s * 0.912)];
          return { q, H: [at(1), at(-1)] };
        }),
        bonds = [],
        out = Math.round(Math.max(0, (v.t - 50) / 50) * 5);
      if (!steam)
        mols.forEach((a) =>
          mols.forEach((o) => {
            if (a !== o)
              a.H.forEach(
                (h) =>
                  Math.hypot(h[0] - o.q[0], h[1] - o.q[1]) < 12 &&
                  !bonds.some((e) => e[0] === h) &&
                  bonds.push([h, o.q]),
              );
          }),
        );
      return {
        svg:
          bonds.map(([h, o]) => mxLine([h, o], "cdthread", `${mxDots};stroke:var(--ink)`)).join("") +
          mols
            .map((m, i) => {
              const goes = !ice && !steam && i < out,
                move = calm
                  ? ""
                  : goes
                    ? `<animateMotion path="M0 0L${(R() * 10 - 5).toFixed(1)} -30" dur="${(2 + R()).toFixed(1)}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;0" dur="2.5s" repeatCount="indefinite"/>`
                    : mxShake(R, steam ? 14 : ice ? 0.5 : 0.8 + Math.max(0, v.t) * 0.012, steam ? 1.4 + R() : 1 + R());
              return `<g>${move}${mxCirc(m.q[0], m.q[1], 3.6, "cdf", "stroke:var(--ink);stroke-width:.4")}${m.H.map((h) => mxCirc(h[0], h[1], 2, "cdc cdoff")).join("")}</g>`;
            })
            .join("") +
          mxTxt(60, 77, ice ? "ice" : steam ? "steam" : "liquid water"),
        say: `${ice ? "Ice: the molecules sit in a six-sided pattern, each held by its dotted lines." : steam ? "Steam: the molecules have broken free of each other and fly about; no dotted lines are left." : `Liquid water at ${v.t} °C: the molecules shake, slide past each other and keep their pulls; ${out ? "some at the top are escaping as steam" : "very few can escape yet"}.`} ${steam ? "" : `Dotted lines are hydrogen bonds (${bonds.length} drawn): a pull from a hydrogen of one molecule to the oxygen of the next, much weaker than the bond that holds each molecule together.`} Ice melts at 0 °C and water boils at 100 °C in ordinary air. A flat, simple picture: a real drop has billions of molecules in three dimensions, and the pulls break and form again all the time.`,
      };
    },
  },
});

Object.assign(MOBTN, {
  // a lamp (tap where it goes, or lower / raise it), a ball and a pencil stub: the bright spot, the shadow of the ball
  ballshade: {
    start: () => ({ a: 45, side: 1, s: 2 }),
    keys: () => [
      ["lo", "Lower lamp"],
      ["hi", "Higher lamp"],
      ["big", "Bigger lamp"],
      ["small", "Smaller lamp"],
    ],
    act(p, st, d) {
      if (d === "lo" || d === "hi") return { ...st, a: Math.max(10, Math.min(90, st.a + (d === "hi" ? 10 : -10))) };
      if (d === "big" || d === "small") return { ...st, s: Math.max(1, Math.min(5, st.s + (d === "big" ? 1 : -1))) };
      const [x, y] = d.slice(1).split(",").map(Number),
        a = (Math.atan2(53 - y, Math.abs(x - 60)) * 180) / Math.PI;
      return {
        ...st,
        a: Math.round(Math.max(10, Math.min(90, a))),
        side: Math.abs(x - 60) < 3 ? st.side : x > 60 ? 1 : -1,
      };
    },
    draw(p, st) {
      const rad = (d) => (d * Math.PI) / 180,
        r = 9,
        C = [60, 53],
        delta = [0.3, 2.5, 5, 8, 12][st.s - 1],
        u = [st.side * Math.cos(rad(st.a)), -Math.sin(rad(st.a))],
        hi = [C[0] + 0.55 * r * u[0], C[1] + 0.55 * r * u[1]],
        lamp = [C[0] + 50 * u[0], C[1] + 50 * u[1]],
        low = Math.max(1, st.a - delta),
        high = Math.min(90, st.a + delta),
        edge = (a, k) => 60 - st.side * (k ? r / Math.tan(rad(a) / 2) : -r * Math.tan(rad(a) / 2)),
        outer = [edge(high, 0), edge(low, 1)],
        inner = [edge(low, 0), edge(high, 1)],
        gx = (x) => ((x - Math.min(...outer)) / (Math.max(...outer) - Math.min(...outer) || 1)).toFixed(3),
        len = (2 * 5) / Math.sin(rad(st.a)),
        tip = 60 - st.side * (r / Math.tan(rad(st.a) / 2)),
        grid = Array.from({ length: 240 }, (_, k) => {
          const x = 3 + (k % 20) * 6,
            y = 3 + ((k / 20) | 0) * 5;
          return y < 60
            ? `<rect data-act="mogo" data-do="t${x},${y}" x="${x - 3}" y="${y - 2.5}" width="6" height="5" fill="#0000"/>`
            : "";
        }).join("");
      return {
        svg:
          `<defs><radialGradient id="mxbg" gradientUnits="userSpaceOnUse" cx="${hi[0].toFixed(1)}" cy="${hi[1].toFixed(1)}" r="${2 * r}">` +
          `<stop offset="0" stop-color="#fff"/><stop offset=".07" stop-color="#f3f0e6"/><stop offset=".35" stop-color="#bdbdbd"/>` +
          `<stop offset=".6" stop-color="#7c7c7c"/><stop offset=".7" stop-color="#454545"/><stop offset=".78" stop-color="#8f8f8f"/></radialGradient>` +
          `<linearGradient id="mxsh" gradientUnits="objectBoundingBox" x1="0" y1="0" x2="1" y2="0">` +
          [
            [0, 0],
            [gx(Math.min(...inner)), 0.7],
            [gx(Math.max(...inner)), 0.7],
            [1, 0],
          ]
            .map(([o, a]) => `<stop offset="${o}" stop-color="#222" stop-opacity="${a}"/>`)
            .join("") +
          `</linearGradient></defs>` +
          `<path class="cdc cdoff" d="M0 62H120V80H0Z"/>` +
          `<svg x="0" y="0" width="120" height="80" viewBox="0 0 120 80" overflow="hidden">` +
          `<rect x="${Math.min(...outer).toFixed(1)}" y="62" width="${(Math.max(...outer) - Math.min(...outer)).toFixed(1)}" height="6" rx="3" fill="url(#mxsh)"/>` +
          [edge(st.a, 0), edge(st.a, 1)]
            .map((x) =>
              mxLine(
                [
                  [x, 62],
                  [x + 80 * u[0], 62 + 80 * u[1]],
                ],
                "cdthread",
              ),
            )
            .join("") +
          `</svg>` +
          mxCirc(C[0], C[1], r, "cdc", "fill:url(#mxbg)") +
          mxCirc(lamp[0], lamp[1], 3 + st.s * 0.9, "cdgoal") +
          grid,
        say: `The lamp is ${st.a}° above the table, ${["", "a sharp", "a small", "a middle-sized", "a big", "a very big"][st.s]} lamp. The ball is 10 cm across and its shadow on the table is ${mxRound(len, 1)} cm long (its far tip ${mxRound(5 / Math.tan(rad(st.a) / 2), 1)} cm from where the ball touches). A 10 cm pencil stub would throw a shadow ${mxRound(10 / Math.tan(rad(st.a)), 1)} cm long. A bigger lamp makes the edge of the shadow soft. Look for the bright spot, the dark band, the lighter rim and the shadow.${tip < -10 || tip > 130 ? " The tip is off the edge of the picture." : ""}`,
      };
    },
  },
  // the energy steps of hydrogen: lift the electron to a rung and watch it drop and send out a photon
  hladder: {
    start: () => ({ n: 0, at: 1, seen: [] }),
    keys: () => [2, 3, 4, 5, 6].map((n) => ["n" + n, "Rung " + n]),
    act(p, st, d) {
      const n = +d.slice(1);
      return {
        n,
        at: st.n === 0 || st.n === 2 ? 1 : 2,
        seen: n > 2 && !st.seen.includes(n) ? [...st.seen, n] : st.seen,
      };
    },
    draw(p, st) {
      const to = st.n === 2 ? 1 : 2,
        calm = motionCalm(),
        y = (k) => MXRUNG[k],
        col = st.n > 2 ? MXLINE[st.n] : "#777",
        wave = `M0 0${Array.from({ length: 29 }, (_, i) => `L${i} ${(1.7 * Math.sin(i * 1.1)).toFixed(1)}`).join("")}`,
        line = (k) => 12 + ((mxNm(k, 2) - 400) / 300) * 96,
        nm = st.n ? Math.round(mxNm(st.n, to)) : 0,
        rungs = [1, 2, 3, 4, 5, 6];
      return {
        svg:
          rungs
            .map(
              (k) =>
                `<path class="cdarrow" d="M14 ${y(k)}H62" style="stroke-width:1.2"/>` + mxTxt(8, y(k) + 1.5, String(k)),
            )
            .join("") +
          rungs
            .map((k) => {
              const top = k === 6 ? y(6) - 3 : (y(k) + y(k + 1)) / 2,
                bottom = k === 1 ? y(1) + 3 : (y(k) + y(k - 1)) / 2;
              return `<rect data-act="mogo" data-do="n${k}" x="4" y="${top.toFixed(1)}" width="60" height="${(bottom - top).toFixed(1)}" fill="#0000"/>`;
            })
            .join("") +
          (st.n
            ? `<circle class="cdgoal" cx="38" cy="${calm ? y(to) : y(st.at)}" r="1.9">${calm ? "" : `<animate attributeName="cy" from="${y(st.at)}" to="${y(st.n)}" begin="0s" dur="0.5s" fill="freeze"/><animate attributeName="cy" from="${y(st.n)}" to="${y(to)}" begin="0.8s" dur="0.5s" fill="freeze"/>`}</circle>`
            : mxCirc(38, y(1), 1.9, "cdgoal")) +
          (st.n
            ? `<g transform="translate(46 ${y(to)})"><g${calm ? "" : ' opacity="0"'}>${calm ? "" : `${mxAppear(1.3)}<animateMotion path="M0 0L38 0" begin="1.3s" dur="1.6s" fill="freeze"/>`}<path class="cdthread" d="${wave}" style="stroke:${col};stroke-width:1.5${st.n > 2 ? "" : ";stroke-dasharray:1.5 1.5"}"/></g></g>` +
                st.n >
              2
              ? mxTxt(90, y(to) - 7, `${nm} nm`)
              : mxTxt(90, y(to) - 13, "ultraviolet") + mxTxt(90, y(to) - 8, "invisible")
            : mxTxt(90, 40, "tap a rung")) +
          `<rect x="12" y="76" width="96" height="9" style="fill:#12121f"/>` +
          [3, 4, 5, 6]
            .map((k) => {
              const fresh = k === st.n && !calm;
              return st.seen.includes(k)
                ? `<rect x="${(line(k) - 0.5).toFixed(1)}" y="76" width="1.2" height="9"${fresh ? ' opacity="0"' : ""} style="fill:${MXLINE[k]}">${fresh ? mxAppear(1.3) : ""}</rect>`
                : "";
            })
            .join("") +
          mxTxt(60, 93, "colours seen so far"),
        say: st.n
          ? st.n > 2
            ? `The electron is lifted to rung ${st.n}, drops to rung 2 and sends out one photon of ${mxRound(13.606 * (1 / 4 - 1 / st.n ** 2), 2)} eV: about ${nm} nm, ${["", "", "", "red", "blue-green", "blue-violet", "violet"][st.n]}. Only certain drops are possible, so only these colours appear. The rungs are drawn closer together towards the top, as in hydrogen, but not to scale.`
            : `The electron is lifted to rung 2 and drops to rung 1: a photon of about ${nm} nm, ultraviolet. Our eyes cannot see it, so nothing lights up in the colour strip. The rungs are drawn closer together towards the top, as in hydrogen, but not to scale.`
          : "The electron sits on rung 1. Lift it to a rung and watch what it does. The rungs are drawn closer together towards the top, as in hydrogen, but not to scale.",
      };
    },
  },
  // a made-up wall: each layer lets through some of the wave; fire 1,000 particles and count who is found where
  barrier: {
    start: () => ({ L: 1, H: 5, shot: null }),
    keys: () => [
      ["thin", "Thinner"],
      ["thick", "Thicker"],
      ["low", "Lower"],
      ["tall", "Taller"],
      ["fire", "Fire 1,000"],
    ],
    act(p, st, d) {
      const T = (s) => 10 ** (-s.L * Math.sqrt(s.H / 5));
      if (d === "fire")
        return { ...st, shot: Array.from({ length: 1000 }, () => Math.random() < T(st)).filter(Boolean).length };
      const s = { ...st, shot: null };
      if (d === "thin") s.L = Math.max(0, st.L - 1);
      if (d === "thick") s.L = Math.min(8, st.L + 1);
      if (d === "low") s.H = Math.max(1, st.H - 1);
      if (d === "tall") s.H = Math.min(9, st.H + 1);
      return s;
    },
    draw(p, st) {
      const T = 10 ** (-st.L * Math.sqrt(st.H / 5)),
        per = 10 ** Math.sqrt(st.H / 5),
        x0 = 44,
        W = st.L * 5.5,
        hh = 12 + 4.5 * st.H,
        A = 9,
        wave = (xa, xb, amp, ph) =>
          mxLine(
            Array.from({ length: Math.max(2, Math.round(xb - xa) * 2 + 1) }, (_, i) => [
              xa + i / 2,
              34 - amp * Math.sin(((xa + i / 2 - ph) / 13) * 6.283),
            ]),
            "cdpath",
            "stroke-width:1.3",
          ),
        start = Math.max(0.7 * A, A * Math.sqrt(T)),
        env = (sign) =>
          Array.from({ length: 21 }, (_, i) => [
            x0 + (W * i) / 20,
            34 + sign * start * ((A * Math.sqrt(T)) / start) ** (i / 20),
          ]),
        near = st.shot === null ? null : 1000 - st.shot,
        exp = 1000 * T;
      return {
        svg:
          (st.L ? `<rect class="cdx" x="${x0}" y="${62 - hh}" width="${W}" height="${hh}"/>` : "") +
          Array.from({ length: st.L - 1 }, (_, i) =>
            mxLine(
              [
                [x0 + (i + 1) * 5.5, 62 - hh],
                [x0 + (i + 1) * 5.5, 62],
              ],
              "cdthread",
              "stroke:var(--surface)",
            ),
          ).join("") +
          (st.L
            ? `<path class="cdc cdoff" d="M${env(-1)
                .map((q) => q.map((n) => n.toFixed(1)).join(" "))
                .join("L")}L${env(1)
                .reverse()
                .map((q) => q.map((n) => n.toFixed(1)).join(" "))
                .join("L")}Z"/>`
            : "") +
          wave(4, x0, A, 4) +
          (st.L
            ? mxLine(
                Array.from({ length: Math.round((x0 - 4) * 2) + 1 }, (_, i) => [
                  4 + i / 2,
                  34 + A * Math.sqrt(1 - T) * Math.sin(((4 + i / 2 - 4) / 13) * 6.283),
                ]),
                "cdthread",
                "stroke:var(--muted);stroke-width:1",
              )
            : "") +
          wave(x0 + W, 116, A * Math.sqrt(T), 4) +
          mxLine(
            [
              [2, 62],
              [118, 62],
            ],
            "cdthread",
          ) +
          mxTxt(22, 8, "wave of chance") +
          (near === null
            ? mxTxt(60, 74, "fire some and count")
            : mxTxt(4, 74, `before: ${mxNum(near)}`, "start") + mxTxt(118, 74, `beyond: ${mxNum(st.shot)}`, "end")),
        say: `${st.L ? `A wall of ${st.L} layer${st.L > 1 ? "s" : ""}. In this made-up wall each layer lets through about 1 in ${mxNum(per)} of what reaches it (a taller wall lets through fewer).` : "No wall: every particle goes on."} Out of 1,000,000 fired, about ${mxNum(Number((1e6 * T).toPrecision(2)))} would be found beyond it. ${near === null ? "" : `You fired 1,000: ${mxNum(near)} found before the wall, ${mxNum(st.shot)} beyond (chance says about ${exp >= 1 ? mxNum(exp) : "none"}).`}${st.L ? " The wave of chance shrinks inside the wall but does not stop; what is left on the far side is the chance of finding the particle there." : ""}`,
      };
    },
  },
});

Object.assign(ACT, {
  // a tap on one square of the sensor, or on the photograph, picks the place to look at
  pxtap(b) {
    const el = b.closest(".mosim");
    el.dataset.u = b.dataset.u;
    el.dataset.v = b.dataset.v;
    sfx("tap");
    motionPaint(el);
  },
});
