/* Moving pictures for the cultures, languages, civilizations and whys journeys (format: app/content/wishdocs/people.md).
   They are drawn on the pieces of 12-motion.js: MOSIM for sliders, MOBTN for buttons. Maps are rough drawn coasts, never
   borders. The newest part of a picture slides in, turns or changes shape (classes at the end of styles.css); a child who
   asks for less motion gets the same picture without the movement. */
const SWPREV = new WeakMap();
// the value this picture had the last time it was drawn (to move from there), and keep the new one
const swPrev = (el, v) => {
  const old = SWPREV.get(el);
  SWPREV.set(el, v);
  return old;
};
const swCls = (cls) => (motionCalm() ? "" : " " + cls);
const swNum = (n) => +n.toFixed(2);
const swInk = (items) => items.map(([ink, d]) => `<path class="${CODE_INK[ink]}" d="${d}"/>`).join("");
const swText = (x, y, t, anchor = "middle") =>
  `<text class="cdlab" data-fit="1" x="${x}" y="${y}" text-anchor="${anchor}">${esc(t)}</text>`;
// a turn or a slide from where a part was (from) to where it is now (to): both are CSS transforms
const swMove = (to, from, inner) =>
  `<g class="swpose${from === undefined ? "" : swCls("swfrom")}" style="transform:${to}${from === undefined ? "" : `;--from:${from}`}">${inner}</g>`;
const SWMONTHS = "January February March April May June July August September October November December".split(" ");
// rough coasts as longitude, latitude pairs: the Asian coast from Iran round India to Vietnam (its north edge is off the page), the Arabian peninsula, East Africa and some islands
const SWLAND = {
  asia: [
    48, 32, 48.5, 30, 50, 28.2, 52, 27.4, 54, 26.7, 56, 27, 57.5, 25.8, 59, 25.3, 61.5, 25.2, 63.5, 25.4, 66.5, 25.4,
    67.5, 24.1, 68.6, 23.3, 69.7, 22.6, 69.2, 22.2, 70.4, 20.8, 72.2, 21.2, 72.8, 20.5, 72.7, 19, 73.2, 17.5, 73.8,
    15.8, 74.6, 14, 75.3, 12.5, 76.2, 10.4, 77, 8.6, 77.5, 8.1, 78.2, 8.5, 79.1, 9.2, 79.8, 10.6, 80.2, 12.8, 80.2,
    13.9, 80, 15.4, 81.3, 16.4, 82.3, 17, 83.4, 17.8, 84.8, 19.2, 86.4, 20.3, 87, 21.3, 88, 21.7, 89, 21.8, 90.5, 22.3,
    91.8, 22.2, 92.3, 21, 92.6, 20, 93.6, 19, 93.9, 18.9, 94.4, 17.4, 94.4, 16.1, 94.8, 15.9, 95.5, 15.8, 96.3, 16.4,
    97.3, 16.5, 97.7, 15.2, 98.2, 13.5, 98.6, 12, 98.5, 10.5, 98.4, 9.2, 98.5, 8, 99.2, 6.8, 100.3, 5.5, 100.6, 4,
    101.4, 2.8, 103.4, 1.3, 104.2, 1.4, 103.5, 2.8, 103.4, 4.5, 102.3, 6.2, 101, 6.9, 100.4, 7.2, 100, 8.5, 99.3, 9.2,
    99.2, 10.5, 99.8, 12.2, 100, 13.5, 100.5, 13.5, 101.2, 12.8, 102.3, 12.2, 102.9, 11.4, 103.4, 10.6, 104.8, 10.2,
    105, 9.2, 105.8, 8.7, 106.5, 9.5, 106.9, 10.4, 107.8, 10.7, 108.8, 11.5, 109.3, 12.5, 109.2, 14, 108.7, 15.2, 107.5,
    16.4, 106.6, 17.8, 105.8, 19.2, 106.6, 20.2, 107.4, 21.2, 108.1, 21.6, 108.1, 22.5, 108, 45, 48, 45,
  ],
  lanka: [79.9, 9.7, 80.6, 9.5, 81.8, 7.8, 81.7, 6.4, 80.7, 5.9, 80, 6.5, 79.8, 7.8],
  sumatra: [
    95.3, 5.6, 97.2, 5.3, 98.5, 3.8, 100.3, 2, 102.2, 0.3, 103.7, -1, 105, -2.3, 106, -3.3, 105.9, -5.7, 104.6, -5.8,
    103, -4.2, 101.5, -2.8, 100.3, -1, 99, 0.8, 97.5, 2.5, 96, 4,
  ],
  java: [
    105.4, -6.6, 107, -5.9, 108.7, -6.5, 110.5, -6.5, 112.8, -6.9, 114.4, -7.7, 114.4, -8.5, 112, -8.3, 109, -7.8,
    106.5, -7.4, 105.4, -6.9,
  ],
  borneo: [
    109, 1.5, 110.5, 1.7, 111.8, 2.5, 113.5, 3.5, 115.2, 5.2, 116.7, 6.8, 117.7, 6, 119.2, 5.2, 118.2, 4.2, 117.8, 2.5,
    117.5, 0.5, 117.3, -0.8, 116.4, -2.4, 116, -3.8, 114.4, -3.6, 113, -3.2, 111.6, -3, 110.1, -1.7, 109.2, -0.2,
  ],
  luzon: [
    120.4, 18.4, 122.3, 18.5, 122.3, 16.4, 121.6, 15.4, 121.7, 14.2, 123, 13.8, 124.2, 12.8, 123, 12.5, 121.6, 13.7,
    120.6, 14.4, 119.9, 15.8,
  ],
  mindanao: [122.1, 8, 123.4, 8.7, 125, 9.7, 126.2, 8.2, 126.4, 6.5, 125.4, 5.6, 124.2, 6.2, 123.5, 7.6],
  arabia: [
    35, 30, 34.8, 28, 35.5, 26.5, 37, 24.5, 39, 21.5, 40.5, 18.5, 42.5, 16, 43.2, 13.5, 44, 12.8, 46, 13, 48.5, 14.3,
    51, 15.2, 53.5, 16.6, 55.5, 17.8, 57.3, 19, 58.7, 20.5, 59.8, 22.4, 58.4, 23.7, 56.5, 24.8, 56.3, 26.2, 55.5, 25.5,
    54.3, 24.4, 52.5, 24.2, 51.5, 24.9, 51.4, 26, 50.5, 26.9, 49.5, 28, 48.3, 29.6, 47.5, 30.1, 47, 32, 35, 32,
  ],
  africa: [
    30, 32, 32.5, 29.8, 33.5, 27.5, 35, 24, 36.5, 21, 37.4, 18.5, 38.8, 16, 40.5, 14.5, 42.5, 12.8, 43.2, 11.6, 45,
    10.6, 47.5, 11.1, 51.2, 11.8, 51, 10.6, 50.8, 9, 49.5, 6.5, 48, 4.5, 46.2, 2.3, 44, 0.4, 42.2, -1.5, 41, -2.4, 39.7,
    -4.5, 39.3, -6.7, 39.3, -9, 40.4, -10.6, 40.6, -14, 30, -14,
  ],
};
// longitude, latitude to a place in the picture, for a map of the box [west, east, north, south] that fits w by h
function swMapper(box, w = 120, h = 80) {
  const [lo0, lo1, la0, la1] = box,
    k = Math.min((w - 4) / (lo1 - lo0), (h - 4) / (la0 - la1)),
    x0 = (w - (lo1 - lo0) * k) / 2,
    y0 = (h - (la0 - la1) * k) / 2;
  return (lon, lat) => [x0 + (lon - lo0) * k, y0 + (la0 - lat) * k, k];
}
const swPt = (at, lon, lat) =>
  at(lon, lat)
    .slice(0, 2)
    .map((n) => n.toFixed(1))
    .join(" ");
const swLand = (at, names) =>
  names
    .map((n) => {
      const a = SWLAND[n],
        pts = [];
      for (let i = 0; i < a.length; i += 2) pts.push(swPt(at, a[i], a[i + 1]));
      return `<path class="cdc cdoff" d="M${pts.join("L")}Z"/>`;
    })
    .join("");
// a pie slice between two radii, angles in degrees clockwise from straight up
function swSlice(cx, cy, r0, r1, a0, a1) {
  const pt = (r, a) =>
    `${(cx + r * Math.sin((a * Math.PI) / 180)).toFixed(1)} ${(cy - r * Math.cos((a * Math.PI) / 180)).toFixed(1)}`;
  return `M${pt(r1, a0)}A${r1} ${r1} 0 0 1 ${pt(r1, a1)}L${pt(r0, a1)}A${r0} ${r0} 0 0 0 ${pt(r0, a0)}Z`;
}

/* ---- Cultures ---- */
Object.assign(MOBTN, {
  // one rectangle of cloth, five garments: pick one, then Next wraps it round the figure a step at a time
  cloth: {
    start: () => ({ g: -1, k: 0 }),
    keys: (p) => [...p.sets.map((s, i) => ["g" + i, s.name]), ["next", "Next"], ["back", "Back"]],
    act(p, st, d) {
      if (d[0] === "g") return { g: +d.slice(1), k: 1 };
      if (st.g < 0) return st;
      return { g: st.g, k: Math.max(0, Math.min(p.sets[st.g].steps.length, st.k + (d === "next") - (d === "back"))) };
    },
    draw(p, st) {
      const set = p.sets[Math.max(st.g, 0)],
        done = st.g < 0 ? [] : set.steps.slice(0, st.k),
        used = swNum(done.reduce((s, x) => s + x.m, 0)),
        len = st.g < 0 ? 4 : set.len,
        high = (44 * (st.g < 0 ? 1 : set.wide)) / len,
        y = 38 - high / 2,
        cloth = `<path class="cdc cdoff" d="M5 ${y.toFixed(1)}h44v${high.toFixed(1)}h-44Z"/>${used ? `<path class="cdf" d="M5 ${y.toFixed(1)}h${((44 * used) / len).toFixed(1)}v${high.toFixed(1)}h-${((44 * used) / len).toFixed(1)}Z"/>` : ""}`,
        last = done.length - 1;
      return {
        svg:
          swText(27, 14, st.g < 0 ? "One rectangle" : set.name) +
          cloth +
          swText(27, 38 + high / 2 + 9, st.g < 0 ? "of cloth" : `${used} of ${set.len} m`) +
          swInk(p.base) +
          done.map((s, i) => `<g class="${i === last ? swCls("swish").trim() : ""}">${swInk(s.items)}</g>`).join(""),
        say:
          st.g < 0
            ? "A plain rectangle of cloth, with no stitches. Choose a garment, then press Next to wrap it."
            : `${set.name}, step ${st.k} of ${set.steps.length}. ${done.length ? done[last].say : "The cloth is still flat. Press Next."} Cloth used so far: ${used} of ${set.len} m.`,
      };
    },
  },
  // two rings turning like gears: the Sun year of 365 days and a Moon year of 12 months, which comes short by 11 days
  rings: {
    start: () => ({ y: 0, mix: 0, go: 0 }),
    keys: () => [
      ["next", "Next year"],
      ["back", "Back a year"],
      ["mix", "13th month"],
    ],
    act: (p, st, d) => ({
      y: Math.max(0, Math.min(p.years, st.y + (d === "next") - (d === "back"))),
      mix: d === "mix" ? 1 - st.mix : st.mix,
      go: d === "next" ? 1 : 0,
    }),
    draw(p, st) {
      const gap = p.sun - p.moon,
        [cx, cy] = [60, 40],
        // days a calendar is behind the Sun year after y years; the mixed one adds a month whenever it is a month behind
        behind = (y, mix) => {
          let d = 0,
            added = 0;
          for (let i = 0; i < y; i++) {
            d += gap;
            if (mix && d >= p.month) {
              d -= p.month;
              added++;
            }
          }
          return [d, added];
        },
        turn = (days) => (-days * 360) / p.sun,
        season = (days) => p.seasons[Math.round((((turn(days) % 360) + 360) % 360) / 90) % 4],
        [m0] = behind(st.y, 0),
        [mx, add] = behind(st.y, 1),
        leap = st.y > 0 && add > behind(st.y - 1, 1)[1],
        // how far each ring turned in the year just taken: the Sun ring a whole turn, the Moon ring 354 days of 365
        ring = (r, inner, to, year) =>
          swMove(
            `rotate(${to.toFixed(1)}deg)`,
            st.go ? `rotate(${(to - year).toFixed(1)}deg)` : undefined,
            `<circle class="cdc" cx="${cx}" cy="${cy}" r="${r}"/>${inner}`,
          ),
        dots = Array.from({ length: 12 }, (_, i) => {
          const a = (i / 12) * 2 * Math.PI;
          return `<circle class="cdc cdoff" cx="${(cx + 13 * Math.sin(a)).toFixed(1)}" cy="${(cy - 13 * Math.cos(a)).toFixed(1)}" r="1.1"/>`;
        }).join(""),
        mark = (r, ink) => `<circle class="${ink}" cx="${cx}" cy="${cy - r}" r="2.4"/>`,
        sun = [0, 1, 2, 3]
          .map(
            (q) =>
              `<path class="cdc" style="fill:${["var(--sun)", "var(--tang)", "var(--peri)", "var(--aqua)"][q]};fill-opacity:.28" d="${swSlice(cx, cy, 22, 30, q * 90 - 45, q * 90 + 45)}"/>`,
          )
          .join("");
      return {
        svg:
          ring(30, sun + mark(26, "cdgoal"), 0, 360) +
          ring(17, dots + mark(17, "cdf"), turn(m0), (360 * p.moon) / p.sun) +
          (st.mix ? ring(8, mark(8, "cdkeep"), turn(mx), (360 * (p.moon + (leap ? p.month : 0))) / p.sun) : "") +
          `<path class="cdx" d="M${cx - 2.5} 7L${cx + 2.5} 7L${cx} 11Z"/>` +
          swText(cx, 5, p.seasons[0]) +
          swText(cx + 33, cy + 2, p.seasons[1], "start") +
          swText(cx, 78, p.seasons[2]) +
          swText(cx - 33, cy + 2, p.seasons[3], "end"),
        say: st.y
          ? `After ${st.y} year${st.y > 1 ? "s" : ""}. The Sun ring (${p.sun} days) is back where it began. The Moon ring (12 months, ${p.moon} days) is ${m0} days behind, and its new year now falls in ${season(m0)}.${m0 >= 330 ? " That is nearly a whole Sun year: the Moon-only new year has been through every season and is almost back where it began." : ""}${st.mix ? ` With a 13th month added whenever it is ${p.month} days behind (${add} added so far), the mixed ring is only ${mx} days behind, in ${season(mx)}.` : ""}`
          : "Year 0: all the rings start together, at the top. Press Next year.",
      };
    },
  },
  // a lamp for each telling of one story, lit one by one on a rough map
  lamps: {
    start: () => ({ n: 1 }),
    keys: () => [
      ["next", "Next lamp"],
      ["back", "Back"],
    ],
    act: (p, st, d) => ({ n: Math.max(1, Math.min(p.lamps.length, st.n + (d === "next") - (d === "back"))) }),
    draw(p, st) {
      const at = swMapper(p.box),
        cur = p.lamps[st.n - 1],
        lamp = ([, , lon, lat], i) => {
          const [x, y] = at(lon, lat);
          if (i > st.n - 1) return `<circle class="cdc cdoff" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="1.5"/>`;
          const now = i === st.n - 1;
          return `${now ? `<circle class="cdband${swCls("swish")}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="5"/>` : ""}<circle class="cdgoal${now ? swCls("mopulse") : ""}" style="--dur:1.6s" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.4"/>`;
        };
      return {
        svg: swLand(at, p.land) + p.lamps.map(lamp).join("") + swText(30, 68, `${cur[0]} · ${cur[1]}`),
        say: `Lamp ${st.n} of ${p.lamps.length}: ${cur[0]}, in ${cur[1]}. ${cur[4]}`,
      };
    },
  },
});

/* ---- Languages ---- */
// a smooth path through points (the same number of points always gives the same shape of path, so one can change into another)
const swCurve = (P) =>
  P.map((q, i) => {
    if (!i) return `M${q[0]} ${q[1]}`;
    const [a, b, d] = [P[i - 2] || P[i - 1], P[i - 1], P[i + 1] || q],
      f = (n) => n.toFixed(1);
    return `C${f(b[0] + (q[0] - a[0]) / 6)} ${f(b[1] + (q[1] - a[1]) / 6)} ${f(q[0] - (d[0] - b[0]) / 6)} ${f(q[1] - (d[1] - b[1]) / 6)} ${q[0]} ${q[1]}`;
  }).join("");
// the tongue (from the root at the back to the tip) at lips, teeth, ridge, curled back and far back; where it touches
const SWTONGUE = [
  [
    [55, 62],
    [48, 58],
    [41, 54.5],
    [34, 52.5],
    [28, 51],
    [23, 50],
    [20, 49.5],
  ],
  [
    [55, 62],
    [48, 57],
    [41, 52],
    [34, 47.5],
    [28, 44.5],
    [23.5, 42.5],
    [21, 41.5],
  ],
  [
    [55, 62],
    [48, 56],
    [41, 50.5],
    [35, 44.5],
    [31, 40],
    [28.5, 37],
    [27, 35.2],
  ],
  [
    [55, 62],
    [48, 57],
    [41, 51.5],
    [34, 47],
    [30, 42],
    [31, 37],
    [35, 33.5],
  ],
  [
    [55, 62],
    [53.5, 53],
    [51, 44],
    [48.5, 37.5],
    [41, 42.5],
    [32, 47.5],
    [23, 50],
  ],
];
const SWTOUCH = [
  [13.5, 43],
  [19, 40],
  [27.5, 30.8],
  [35.5, 29.8],
  [49, 31],
];
Object.assign(MOBTN, {
  // the side of a head: the tongue at five places, with the buzz and the puff as two switches
  mouth: {
    start: () => ({ pl: 0, from: 0, v: 0, a: 0, sc: 1 }),
    keys: (p) => [
      ...p.places.map(([name], i) => ["p" + i, name]),
      ["buzz", "Throat buzz"],
      ["puff", "Puff of air"],
      ["script", "Next script"],
    ],
    act(p, st, d) {
      const pl = /^p\d/.test(d) ? +d.slice(1) : st.pl;
      return {
        pl,
        from: st.pl,
        v: d === "buzz" ? 1 - st.v : st.v,
        a: d === "puff" ? 1 - st.a : st.a,
        sc: d === "script" ? (st.sc + 1) % p.scripts.length : st.sc,
      };
    },
    draw(p, st) {
      const [name, romans, off, tamil] = p.places[st.pl],
        [script, base] = p.scripts[st.sc],
        letter = (i) => (base === 0 ? "" : base < 0 ? tamil : String.fromCodePoint(base + off + i)),
        now = st.a + 2 * st.v,
        to = swCurve(SWTONGUE[st.pl]),
        from = swCurve(SWTONGUE[st.from]),
        move = st.from !== st.pl,
        [tx, ty] = SWTOUCH[st.pl],
        row = (i) => `${romans[i]}${letter(i) ? " " + letter(i) : ""}`;
      return {
        svg:
          `<path class="cdc" d="M24 8L21 16L18 22L10 30L14 33L13 36L15 39L13 44L16 47.5L14 53L18 58L34 62L44 64L46 78L76 78L76 62L80 40L78 16Q70 4 50 4Q32 4 24 8Z"/>` +
          `<path class="cdthread" d="M19 37Q23 30 33 30Q42 29.5 50 31L55.5 38.5M57 40Q61 50 59 63"/>` +
          `<path class="cdc" d="M15.5 38.5H19V42.5H15.5ZM15.5 44H19V47.5H15.5Z"/>` +
          `<path class="cdkolam${move ? swCls("swmorph") : ""}" style="stroke-width:6;d:path('${to}');--from:path('${from}')" d="${to}"/>` +
          `<ellipse class="cdc" cx="62" cy="70" rx="5" ry="4"/>` +
          (st.v
            ? `<path class="cdpath${swCls("swish")}" style="stroke-width:1" d="M68 66q2-2 4 0t4 0M68 70q2-2 4 0t4 0M68 74q2-2 4 0t4 0"/>`
            : `<path class="cdthread" d="M59 70H65"/>`) +
          (st.a
            ? `<g class="${swCls("swish").trim()}"><circle class="cdgoal" cx="7" cy="41" r="1.3"/><circle class="cdgoal" cx="4" cy="38.5" r="1.1"/><circle class="cdgoal" cx="4" cy="44" r="1.1"/></g>`
            : "") +
          `<circle class="cdgoal${swCls("swish")}" cx="${tx}" cy="${ty}" r="1.9"/>` +
          swText(100, 10, name) +
          [0, 1, 2, 3]
            .map(
              (i) =>
                `${i === now ? `<rect class="cdband" x="82" y="${15.5 + i * 12}" width="38" height="9" rx="2"/>` : ""}${swText(84, 22 + i * 12, row(i), "start")}`,
            )
            .join("") +
          swText(100, 70, script),
        say: `${name}: ${romans[now]}${letter(now) ? ` (${letter(now)})` : ""}, ${st.v ? "with the throat buzzing" : "no buzz"} and ${st.a ? "a puff of air" : "no puff"}. Four sounds from one place: ${[0, 1, 2, 3].map((i) => romans[i]).join(", ")}; through the nose the same place makes ${romans[4]}.${base < 0 ? " Tamil writes one letter for all four, because in its old words the buzz and the puff do not change the meaning." : ""} The picture is a simple side view, not a scan.`,
      };
    },
  },
  // the families of India: tap one to open it; Older and Newer fade in its branches and then its languages
  family: {
    start: () => ({ f: -1, lv: 3 }),
    keys: () => [
      ["older", "Older"],
      ["newer", "Newer"],
      ["all", "All families"],
    ],
    act: (p, st, d) =>
      d[0] === "f"
        ? { f: +d.slice(1), lv: 3 }
        : { f: d === "all" ? -1 : st.f, lv: Math.max(1, Math.min(3, st.lv + (d === "newer") - (d === "older"))) },
    draw(p, st) {
      const rowY = (i) => 3 + i * 12.5,
        fam = p.fams[st.f];
      if (!fam)
        return {
          svg:
            p.fams
              .map((f, i) => {
                const y = rowY(i);
                return `<g data-act="mogo" data-do="f${i}"><rect class="cdc" x="2" y="${y}" width="108" height="10" rx="2"/><path class="cdkolam" style="stroke-width:1.6" d="M7 ${y + 9}V${y + 4}${st.lv > 1 ? `M7 ${y + 5}L4 ${y + 2}M7 ${y + 5}L10 ${y + 2}` : ""}"/>${st.lv > 2 ? `<circle class="cdgoal" cx="4" cy="${y + 1.8}" r="1"/><circle class="cdgoal" cx="10" cy="${y + 1.8}" r="1"/>` : ""}<text class="cdlab" data-fit="1" style="pointer-events:none" x="16" y="${y + 7.2}">${esc(f.name)}</text></g>`;
              })
              .join("") +
            (st.lv > 2
              ? `<path class="cdthread${swCls("swish")}" style="stroke-dasharray:1 2" d="M110 8Q119 14 110 20.5M110 8Q123 20 110 33"/>`
              : ""),
          say:
            "Tap a family to open it. " +
            [
              "Far back: one language for each family, before its speakers spread out.",
              "Newer: each family has divided into branches.",
              "Now: the languages spoken today. The dotted lines show neighbours borrowing words and sounds across families.",
            ][st.lv - 1],
        };
      const lines = [];
      if (st.lv > 1)
        fam.groups.forEach((g) => {
          lines.push([0, g.name]);
          if (st.lv > 2) g.langs.forEach((l) => lines.push([1, ...l]));
        });
      const y = (i) => 28 + i * 7.6;
      return {
        svg:
          swText(4, 8, fam.name, "start") +
          (st.lv > 2 ? swText(64, 18, "two", "start") + swText(94, 18, "three", "start") : "") +
          (lines.length
            ? `<path class="cdthread" d="M2 11V${y(lines.length - 1) - 3}"/>`
            : swText(4, 24, fam.old, "start")) +
          lines
            .map(
              ([kind, a, b, c], i) =>
                `<g class="${i === lines.length - 1 ? swCls("swish").trim() : ""}"><path class="cdthread" d="M2 ${y(i) - 2}H${kind ? 8 : 5}"/>${swText(kind ? 10 : 6, y(i), a, "start")}${kind ? swText(64, y(i), b ?? "", "start") + swText(94, y(i), c ?? "", "start") : ""}</g>`,
            )
            .join(""),
        say: [fam.old, `${fam.name}: ${fam.groups.map((g) => g.name).join("; ")}.`, fam.note][st.lv - 1],
      };
    },
  },
});

/* ---- Civilizations ---- */
// the wind over the Arabian Sea in each month: which way it blows (degrees clockwise from east) and how strongly
const SWWIND = [
  null,
  [150, 1],
  [150, 1],
  [190, 0.45],
  [250, 0.3],
  [305, 0.45],
  [338, 1],
  [338, 1],
  [338, 1],
  [338, 0.9],
  [260, 0.35],
  [170, 0.8],
  [150, 1],
];
// how far along its way (0 in the west, 1 in Kerala) the ship is in each month, and what it is doing
const SWSHIP = [null, 0.25, 0, 0, 0, 0, 0.25, 0.5, 0.75, 1, 1, 0.75, 0.5];
const SWDOING = [
  null,
  "The ship is sailing west, home, with the wind behind it.",
  "The ship reaches its home port in the west.",
  "The ship waits in port, to be repaired and loaded.",
  "The ship waits in port, to be repaired and loaded.",
  "The ship waits in port, to be repaired and loaded.",
  "The ship sails east towards Kerala with the wind behind it.",
  "The ship sails east towards Kerala with the wind behind it.",
  "The ship sails east towards Kerala with the wind behind it.",
  "The ship reaches Kerala.",
  "The ship waits in Kerala while the traders sell and buy.",
  "The ship sails west, home, with the wind behind it.",
  "The ship sails west, home, with the wind behind it.",
];
const swYear = (y) => (y < 0 ? `${-y} BCE` : `${y} CE`);
Object.assign(MOSIM, {
  // the Arabian Sea through the year: the wind turns round, and a ship sails with it or waits in port
  trade: {
    sliders: (p) => [["m", "Month of the year", p.month, ""]],
    draw(p, v, el) {
      const at = swMapper(p.box),
        was = swPrev(el, v.m),
        pos = (m) => {
          const t = SWSHIP[m],
            [a, b, c] = [p.route[0], p.route[1], p.route[2]],
            q = (i) => (1 - t) ** 2 * a[i] + 2 * (1 - t) * t * b[i] + t ** 2 * c[i];
          return at(q(0), q(1));
        },
        [sx, sy] = pos(v.m),
        [ox, oy] = pos(was ?? v.m),
        east = v.m >= 3 && v.m <= 9,
        [angle, force] = SWWIND[v.m],
        [oldAngle] = SWWIND[was ?? v.m],
        arrows = p.grid
          .map(([lon, lat]) => {
            const [x, y] = at(lon, lat);
            return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${force + 0.25})">${swMove(`rotate(${angle}deg)`, was === undefined || was === v.m ? undefined : `rotate(${oldAngle}deg)`, `<path class="cdarrow cdfine" d="M-4 0H4M1.2-2L4 0L1.2 2"/>`)}</g>`;
          })
          .join(""),
        ship = swMove(
          `translate(${sx.toFixed(1)}px,${sy.toFixed(1)}px)`,
          was === undefined || was === v.m ? undefined : `translate(${ox.toFixed(1)}px,${oy.toFixed(1)}px)`,
          `<g transform="scale(${east ? 1 : -1} 1)"><path class="cdf" d="M-3.5 0H3.5L2.3 2.2H-2.3Z"/><path class="cdthread" d="M0 0V-5"/><path class="cdgoal" d="M0.6-5L3.6-0.8H0.6Z"/></g>`,
        ),
        port = (t) => {
          const [x, y] = at(...p.route[t]);
          return `<circle class="cdc" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.2"/>`;
        },
        stage = (p.show.find((s) => v.m >= s.at[0] && v.m <= s.at[1]) || {}).say || "";
      return {
        svg:
          swLand(at, ["africa", "arabia", "asia", "lanka"]) +
          `<path class="cdthread" style="stroke-dasharray:1 2" d="M${swPt(at, ...p.route[0])}Q${swPt(at, ...p.route[1])} ${swPt(at, ...p.route[2])}"/>` +
          port(0) +
          port(2) +
          arrows +
          ship +
          p.labels
            .map(([lon, lat, w]) =>
              swText(
                ...at(lon, lat)
                  .slice(0, 2)
                  .map((n) => n.toFixed(1)),
                w,
              ),
            )
            .join(""),
        say: `${SWMONTHS[v.m - 1]}. ${stage} ${SWDOING[v.m]}${SWSHIP[v.m] > 0 && SWSHIP[v.m] < 1 ? " (In the picture the voyage is stretched over the months so you can watch it. A real crossing took weeks, a month or more.)" : ""}`,
      };
    },
  },
  // soft patches on an outline map: every kingdom named for the years around the slider
  realms: {
    sliders: (p) => [["y", p.label, [p.min, p.max, p.start], ""]],
    draw(p, v, el) {
      const at = swMapper(p.box, p.w, p.h),
        was = swPrev(el, v.y),
        on = (r, y) => y !== undefined && y >= r[5] && y <= r[6],
        lit = p.realms.map((r, i) => [r, i]).filter(([r]) => on(r, v.y)),
        stage = (p.show.find((s) => v.y >= s.at[0] && v.y <= s.at[1]) || {}).say || "",
        note = (p.notes.find((s) => v.y >= s.at[0] && v.y <= s.at[1]) || {}).say || "";
      return {
        svg:
          swLand(at, p.land) +
          lit
            .map(([r, i], n) => {
              const [x, y, k] = at(r[1], r[2]);
              return `<ellipse class="cdband${on(r, was) ? "" : swCls("swish")}" style="fill:${["var(--sun)", "var(--peri)", "var(--aqua)"][i % 3]};fill-opacity:.4" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${(r[3] * k).toFixed(1)}" ry="${(r[4] * k).toFixed(1)}"/>${swText(x.toFixed(1), (y + 2.2).toFixed(1), n + 1)}`;
            })
            .join(""),
        say: `${swYear(v.y)}: ${lit.length ? `${lit.length} named. ${lit.map(([r], n) => `${n + 1} ${r[0]}`).join(", ")}.` : "none of the places in the words yet."} ${stage} ${note} (The patches are soft because nobody can draw exact borders for them, and the years are those of the periods in the words.)`,
      };
    },
  },
  // a river seen from above, with five towns on its banks, drying as the years go by
  river: {
    sliders: (p) => [["y", p.label, [p.min, p.max, p.start], " " + p.unit]],
    draw(p, v, el) {
      const t = (p.max - v.y) / (p.max - p.min),
        was = swPrev(el, t),
        bend = (y) => 36 + 6 * Math.sin(y / 11 + t * 1.6) - 7 * t,
        front = 80 - 74 * Math.max(0, t - 0.1) * 1.11,
        trace = (a, b) =>
          `M${Array.from({ length: 13 }, (_, i) => a + ((b - a) * i) / 12)
            .map((y) => `${bend(y).toFixed(1)} ${y.toFixed(1)}`)
            .join("L")}`,
        towns = [10, 24, 38, 52, 66],
        water = towns.filter((y) => y < front).length,
        homes = towns.map((_, i) => 0.18 + i * 0.16).filter((s) => t > s).length,
        house = (x, y, op) =>
          `<g opacity="${op}"><path class="cdc" d="M${x - 2.6} ${y + 2}V${y - 1}L${x} ${y - 3.4}L${x + 2.6} ${y - 1}V${y + 2}Z"/></g>`;
      return {
        svg:
          `<path class="cdpath" style="stroke-width:${(5.5 * (1 - 0.85 * t)).toFixed(1)}" d="${trace(2, Math.min(front, 78))}"/>` +
          (front < 78
            ? `<path class="cdthread" style="stroke-dasharray:1 2.5" d="${trace(Math.max(front, 2), 78)}"/>`
            : "") +
          towns
            .map((y, i) =>
              house(
                bend(y) + (i % 2 ? 8 : -8),
                y,
                (1 - 0.8 * Math.max(0, Math.min(1, (y - front) / 10 + 0.5))).toFixed(2),
              ),
            )
            .join("") +
          towns
            .map((y, i) =>
              t > 0.18 + i * 0.16
                ? `<g class="${was !== undefined && was > 0.18 + i * 0.16 ? "" : swCls("swish").trim()}"><circle class="cdgoal" cx="${92 + (i % 2) * 12}" cy="${y + 4}" r="1.6"/><circle class="cdgoal" cx="${96 + (i % 2) * 12}" cy="${y + 7}" r="1.2"/></g>`
                : "",
            )
            .join("") +
          swText(24, 6, "river towns") +
          swText(100, 6, "east"),
        say: `${v.y} ${p.unit}. ${(p.show.find((s) => v.y >= s.at[0] && v.y <= s.at[1]) || {}).say || ""} Towns still beside the water: ${water} of 5. New villages in the east: ${homes}.`,
      };
    },
  },
});

/* ---- Whys ---- */
const swHail = (n) => {
  const chain = [n];
  while (n > 1) chain.push((n = n % 2 ? 3 * n + 1 : n / 2));
  return chain;
};
Object.assign(MOSIM, {
  // shells of stars round the Earth: every shell has more stars, each fainter, and adds the same light
  shells: {
    sliders: (p) => [["n", p.label, [1, p.max, 1], " shells"]],
    draw(p, v, el) {
      const n = v.n,
        was = swPrev(el, n),
        [cx, cy] = [60, 34],
        r = (k) => 4 + k * 2.2,
        drawn = Math.min(n, 12),
        shell = (k) => {
          const dots = Array.from({ length: k * k }, (_, i) => {
            const a = i * 2.39996 + k * 0.7,
              d = r(k - 1) + (0.15 + 0.7 * ((i * 0.61803 + 0.3) % 1)) * 2.2;
            return `<circle class="cdx" cx="${(cx + d * Math.cos(a)).toFixed(1)}" cy="${(cy + d * Math.sin(a)).toFixed(1)}" r="${Math.max(0.45, 1.1 / Math.sqrt(k)).toFixed(2)}"/>`;
          }).join("");
          return `<g fill-opacity="${Math.max(0.16, 1 / (k * k)).toFixed(2)}" class="${k === n && (was === undefined || was < n) ? swCls("swish").trim() : ""}">${dots}</g>`;
        },
        stage = (p.show.find((s) => n >= s.at[0] && n <= s.at[1]) || {}).say || "";
      return {
        svg:
          `<circle class="cdgoal" style="fill-opacity:${((0.85 * n) / p.max).toFixed(2)};stroke:none" cx="${cx}" cy="${cy}" r="${r(12) + 1.2}"/>` +
          `<circle class="cdc" style="fill:none" cx="${cx}" cy="${cy}" r="${r(12) + 1.2}"/>` +
          Array.from({ length: drawn }, (_, i) => shell(i + 1)).join("") +
          `<circle class="cdkeep" cx="${cx}" cy="${cy}" r="2.4"/>` +
          swText(60, 69, `Light reaching Earth: ${n}`) +
          `<rect class="cdc cdoff" x="5" y="72" width="110" height="5" rx="2.5"/><rect class="cdf" x="5" y="72" width="${((110 * n) / p.max).toFixed(1)}" height="5" rx="2.5"/>`,
        say: `${n > 12 ? `${n} shells (only the first 12 are drawn: there are too many stars in the rest to draw). ` : ""}${
          drawn === 1
            ? "Shell 1 has 1 dot."
            : `Shell ${drawn} has ${drawn ** 2} dots (${drawn} × ${drawn}), each ${drawn ** 2} times fainter than a dot in shell 1, so the whole shell adds exactly the same light as shell 1.`
        } Total light: ${n}. ${stage}`,
      };
    },
  },
  // a bee dancing on the dark comb, and the flight she is telling about, seen from above on a map
  dance: {
    sliders: (p) => [
      ["a", "Angle between the Sun and the food", p.deg, "°"],
      ["d", "How far away", p.dist, " m"],
    ],
    draw(p, v) {
      const rad = (v.a * Math.PI) / 180,
        [dx, dy] = [Math.sin(rad), -Math.cos(rad)],
        [nx, ny] = [Math.cos(rad), Math.sin(rad)],
        far = (v.d - p.dist[0]) / (p.dist[1] - p.dist[0]),
        run = 6 + far * 18,
        [cx, cy] = [30, 44],
        f = (n) => n.toFixed(1),
        pt = (k, w) => `${f(cx + dx * k + nx * w)} ${f(cy + dy * k + ny * w)}`,
        loop = (s) => `C${pt(run / 2, 8 * s)} ${pt(-run / 2, 8 * s)} ${pt(-run / 2, 0)}`,
        way = `M${pt(-run / 2, 0)}L${pt(run / 2, 0)}${loop(1)}L${pt(run / 2, 0)}${loop(-1)}`,
        [hx, hy] = [90, 44],
        len = 5 + far * 14,
        [fx, fy] = [hx + dx * len, hy + dy * len],
        wedge = (x, y, r) =>
          `M${x} ${y}L${x} ${y - r}A${r} ${r} 0 0 ${v.a > 180 ? 0 : 1} ${f(x + r * dx)} ${f(y + r * dy)}Z`,
        rays = Array.from(
          { length: 8 },
          (_, i) =>
            `M${f(90 + 5 * Math.cos(i * 0.785))} ${f(17 + 5 * Math.sin(i * 0.785))}L${f(90 + 7.2 * Math.cos(i * 0.785))} ${f(17 + 7.2 * Math.sin(i * 0.785))}`,
        ).join("");
      return {
        svg:
          `<rect class="cdc" x="3" y="6" width="54" height="72" rx="6"/>` +
          Array.from(
            { length: 30 },
            (_, i) =>
              `<circle class="cdc cdoff" cx="${12 + (i % 5) * 9 + (((i / 5) | 0) % 2) * 4.5}" cy="${16 + ((i / 5) | 0) * 11}" r="3.6"/>`,
          ).join("") +
          `<path class="cdc cdoff" d="${wedge(cx, cy, 9)}"/><path class="cdthread" style="stroke-dasharray:1 2" d="M${cx} ${cy}V13"/>` +
          `<path class="cdpath" style="stroke-width:1.2" d="${way}"/>` +
          `<circle class="cdgoal" r="2.2" cx="0" cy="0">${motionCalm() ? "" : `<animateMotion path="${way}" dur="3.4s" repeatCount="indefinite"/>`}</circle>` +
          swText(30, 11, "up") +
          `<rect class="cdc" x="63" y="6" width="54" height="72" rx="6"/>` +
          `<circle class="cdgoal" cx="90" cy="17" r="3.4"/><path class="cdthread" d="${rays}"/>` +
          swText(102, 21, "Sun", "start") +
          `<path class="cdthread" style="stroke-dasharray:1 2" d="M${hx} ${hy}V25"/><path class="cdc cdoff" d="${wedge(hx, hy, 8)}"/>` +
          `<path class="cdpath" style="stroke-dasharray:1 2" d="M${hx} ${hy}L${f(fx)} ${f(fy)}"/>` +
          `<circle class="cdf" cx="${hx}" cy="${hy}" r="2.4"/><circle class="cdgoal" cx="${f(fx)}" cy="${f(fy)}" r="2.6"/>` +
          swText(hx, 76, "hive") +
          swText(+f(fx + (dx >= 0 ? 4 : -4)), +f(fy + 1.5), "food", dx >= 0 ? "start" : "end"),
        say: `${v.a === 0 ? "Straight towards the Sun." : v.a === 180 ? "Straight away from the Sun." : v.a === 90 ? "Square to the right of the Sun." : `${v.a}° to the right of the Sun.`} On the dark comb, straight up stands for the Sun, so the bee waggles along a line tilted ${v.a}° from straight up. On the map the flight leaves the hive ${v.a}° from the Sun. The longer the waggle run, the farther the food: here ${v.d} m. (Food on the other side of the Sun makes the dance lean to the left.)`,
      };
    },
  },
});
Object.assign(MOBTN, {
  // the hailstone rule: odd, three times it plus one; even, half it. Step it, or run it to the end
  hail: {
    start: (p) => ({ n: p.start, k: 0 }),
    keys: () => [
      ["step", "Step"],
      ["run", "Run"],
      ["dn", "Number −"],
      ["up", "Number +"],
      ["rand", "Pick one"],
    ],
    act(p, st, d) {
      const last = swHail(st.n).length - 1,
        n =
          d === "rand"
            ? 1 + Math.floor(Math.random() * p.max)
            : Math.max(1, Math.min(p.max, st.n + (d === "up") - (d === "dn")));
      if (d === "run") return { n: st.n, k: last };
      return n === st.n && d !== "rand" ? { n, k: Math.min(last, st.k + (d === "step")) } : { n, k: 0 };
    },
    draw(p, st) {
      const chain = swHail(st.n),
        shown = chain.slice(0, st.k + 1),
        top = Math.max(...shown),
        [x0, y0, hi] = [8, 64, 56],
        at = (i, v) => `${(x0 + (i * 106) / Math.max(st.k, 12)).toFixed(1)} ${(y0 - (v * hi) / top).toFixed(1)}`,
        odd = shown.slice(0, -1).filter((x) => x % 2).length,
        now = shown.at(-1),
        tail = shown.slice(-6).join(" → ");
      return {
        svg:
          `<path class="cdc cdoff" d="M${x0} ${y0}H114"/><path class="cdthread" d="M${x0} 6V${y0}"/>` +
          `<path class="cdthread" d="M${shown.map((v, i) => at(i, v)).join("L")}"/>` +
          (st.k < 60
            ? shown
                .slice(0, -1)
                .map(
                  (v, i) =>
                    `<circle class="cdf" cx="${at(i, v).split(" ")[0]}" cy="${at(i, v).split(" ")[1]}" r="1.1"/>`,
                )
                .join("")
            : "") +
          `<circle class="cdgoal${swCls("swish")}" cx="${at(st.k, now).split(" ")[0]}" cy="${at(st.k, now).split(" ")[1]}" r="2.2"/>` +
          swText(60, 76, `Start ${st.n} · step ${st.k} · now ${now}`),
        say: `Rule: if the number is odd, make it 3 × it + 1; if it is even, halve it. Start ${st.n}. ${st.k ? `${st.k > 5 ? "…" : ""} ${tail}.` : "Press Step."} Highest so far: ${top}. So far ${odd} odd step${odd === 1 ? "" : "s"} and ${st.k - odd} halving${st.k - odd === 1 ? "" : "s"}.${now === 1 ? ` It came down to 1 after ${st.k} steps.` : ""}`,
      };
    },
  },
});
