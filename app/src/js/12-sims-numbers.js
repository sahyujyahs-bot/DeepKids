/* Moving pictures for the journeys on numbers, algebra, geometry, debates, society and methods (kinds in
   app/content/wishdocs/numbers.md). Same shapes as 12-motion.js: MOSIM pictures answer to sliders, MOBTN pictures to
   buttons and to taps inside the drawing. Things that move in (cards, coins, lines being drawn) use the moin, mohop and
   morock classes at the end of styles.css, and stay still for a child who asks for less movement. */
const simGcd = (a, b) => (b ? simGcd(b, a % b) : a);
const simPlural = (n, one, many = one + "s") => `${n} ${n === 1 ? one : many}`;
const simNum = (n) => (+n.toFixed(1)).toLocaleString("en-IN");
// a point i of n round a circle (point 0 at the top, going clockwise)
const simRound = (n, i, r, cx = 60, cy = 40) => {
  const a = (i / n) * 2 * Math.PI - Math.PI / 2;
  return [cx + r * Math.cos(a), cy + r * Math.sin(a)];
};
// the attributes of a thing that slides in from (dx, dy) away, a little after the one before it (i)
const simIn = (cls, dx, dy, i) =>
  motionCalm()
    ? `class="${cls}"`
    : `class="${cls} moin" style="--dx:${dx.toFixed(1)}px;--dy:${dy.toFixed(1)}px;--dl:${(i * 0.06).toFixed(2)}s"`;
// the attributes of a line of length len that draws itself, after the line before it (delay, in seconds)
const simHop = (len, delay, per, extra = "") =>
  motionCalm()
    ? `class="cdpath" style="${extra}"`
    : `class="cdpath mohop" style="--len:${(len + 0.6).toFixed(1)};--dl:${delay.toFixed(2)}s;--per:${per.toFixed(2)}s;${extra}"`;
// the attributes of a group that turns about (ox, oy) from angle a0 to a1
const simRock = (a0, a1, ox, oy) =>
  motionCalm()
    ? `style="transform:rotate(${a1}deg);transform-origin:${ox}px ${oy}px"`
    : `class="morock" style="--a0:${a0}deg;--a1:${a1}deg;--ox:${ox}px;--oy:${oy}px"`;
const simLab = (x, y, t, anchor = "middle") =>
  `<text class="cdlab" data-fit="1" x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="${anchor}">${esc(t)}</text>`;
// a button picture: a tap on part of the drawing is a button press (data-do is the name of the tap)
const simTap = (d, x, y, w, h) =>
  `<rect fill="transparent" data-act="mogo" data-do="${d}" x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;

// the 543 seats of a half-circle (ten rows), each [angle, x, y], from the left round to the right
const SIMSEATS = (() => {
  const rows = Array.from({ length: 10 }, (_, i) => 22 + i * 3.6),
    sum = rows.reduce((a, b) => a + b),
    seats = [];
  let left = 543;
  rows.forEach((r, i) => {
    const n = i === 9 ? left : Math.round((543 * r) / sum);
    left -= n;
    for (let j = 0; j < n; j++) {
      const a = (Math.PI * (j + 0.5)) / n;
      seats.push([a, +(60 - r * Math.cos(a)).toFixed(1), +(70 - r * Math.sin(a)).toFixed(1)]);
    }
  });
  return seats.sort((p, q) => p[0] - q[0]);
})();
const SIMPAUSED = new WeakMap();
// the land as simple outlines, each a list of "longitude latitude" corners (rough, drawn by eye), with the way it moved:
// [east, north, turn] in degrees between the joined land of about 200 million years ago and today. `more` are pieces that
// travel with it.
const simCorners = (t) => t.split(",").map((q) => q.split(" ").map(Number));
const SIMLAND = [
  {
    pts: simCorners(
      "-168 66,-140 70,-110 72,-80 73,-62 60,-55 50,-67 45,-76 38,-81 31,-80 25,-90 29,-97 26,-97 20,-90 21,-87 16,-83 10,-78 8,-82 8,-92 14,-105 20,-110 24,-114 31,-117 32,-124 40,-124 48,-135 58,-150 60,-165 60",
    ),
    more: [simCorners("-73 78,-60 82,-30 83,-20 75,-22 70,-40 62,-48 62,-55 68,-72 76")],
    from: [48, -9, -44],
    ink: "cdf",
  },
  {
    pts: simCorners(
      "-77 8,-72 12,-62 10,-52 5,-50 0,-35 -5,-39 -14,-41 -22,-48 -26,-53 -34,-58 -38,-65 -41,-66 -47,-69 -52,-72 -54,-74 -50,-73 -40,-71 -30,-70 -18,-76 -14,-81 -5,-80 0",
    ),
    from: [31, 6, -6],
    ink: "cdkeep",
  },
  {
    pts: simCorners(
      "-17 21,-13 28,-6 35,10 37,11 33,20 31,32 31,34 28,38 18,43 12,51 12,45 0,40 -10,40 -16,35 -24,32 -29,26 -34,19 -34,14 -24,12 -14,9 -1,9 4,-5 5,-13 8,-17 14",
    ),
    more: [simCorners("44 -25,47 -25,50 -15,49 -12,45 -17")],
    from: [0, 0, 0],
    ink: "cdoff",
  },
  {
    pts: simCorners(
      "-10 36,-9 43,-2 44,-5 48,2 51,8 54,10 58,6 62,14 68,25 71,40 68,60 70,80 73,105 78,130 72,160 70,180 68,170 60,160 55,156 51,142 53,140 45,131 42,125 38,121 40,122 31,120 24,108 19,106 10,100 13,100 3,104 1,98 9,94 17,91 22,89 27,84 29,78 35,72 35,68 27,62 26,57 26,55 23,52 17,45 13,43 13,39 21,35 28,34 31,36 36,30 36,27 37,26 40,23 37,22 40,15 40,18 40,13 44,12 45,8 44,3 43,-2 37,-6 36",
    ),
    from: [0, -4, 0],
    ink: "cdkeep",
  },
  {
    pts: simCorners("68 24,72 21,73 17,77 8,80 15,80 20,87 22,89 24,89 27,84 29,78 35,72 35,68 27"),
    from: [-22, -50, -35],
    ink: "cdgoal",
  },
  {
    pts: simCorners(
      "113 -22,122 -18,130 -12,137 -12,142 -11,146 -19,153 -26,150 -37,142 -39,135 -35,129 -32,115 -34,114 -26",
    ),
    from: [-24, -24, -10],
    ink: "cdf",
  },
  {
    pts: simCorners(
      "-65 -64,-55 -72,-30 -78,0 -70,30 -69,60 -67,90 -66,120 -66,150 -68,165 -72,165 -80,100 -82,0 -85,-60 -82",
    ),
    from: [14, 17, 0],
    ink: "cdkeep",
  },
];

Object.assign(MOSIM, {
  // a times table drawn on a circle: hop by the table's number, again and again, until the line closes
  circle: {
    sliders: (p) => [
      ["t", "Times table", p.t || [1, 12, 3], ""],
      ["n", "Points", p.n || [10, 60, 12], ""],
    ],
    draw(p, v) {
      const { t, n } = v,
        s = t % n,
        k = s ? n / simGcd(n, s) : 1,
        seen = Array.from({ length: k }, (_, i) => (i * s) % n),
        at = seen.map((i) => simRound(n, i, 28.5, 60, 41.5)),
        per = Math.min(0.35, 4 / k),
        laps = (k * t) / n,
        others = [...Array(12).keys()].map((x) => x + 1).filter((x) => x !== t && [s, n - s].includes(x % n)),
        step = n <= 24 ? 1 : 5;
      return {
        svg:
          `<circle class="cdc" cx="60" cy="41.5" r="28.5"/>` +
          (k > 1
            ? at
                .map((a, i) => {
                  const b = at[(i + 1) % k];
                  return `<path ${simHop(Math.hypot(b[0] - a[0], b[1] - a[1]), i * per, per, "stroke-width:1.3")} d="M${a[0].toFixed(1)} ${a[1].toFixed(1)}L${b[0].toFixed(1)} ${b[1].toFixed(1)}"/>`;
                })
                .join("")
            : "") +
          Array.from({ length: n }, (_, i) => {
            const [x, y] = simRound(n, i, 28.5, 60, 41.5);
            return `<circle class="${i ? (seen.includes(i) ? "cdgoal" : "cdc cdoff") : "cdf"}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${i ? (seen.includes(i) ? 2.1 : 1.1) : 3}"/>`;
          }).join("") +
          Array.from({ length: n }, (_, i) => i)
            .filter((i) => i % step === 0)
            .map((i) => simLab(...simRound(n, i, 35.5, 60, 41.5).map((c, j) => c + (j ? 1.8 : 0)), i))
            .join(""),
        say:
          (s
            ? `Hop ${t} points each time${t > n ? ` (the circle has only ${n}, so the count starts again at 0)` : ""}. The line closes after ${k} hops and touches ${k} of the ${n} points. ${k} × ${t} = ${k * t} = ${laps} × ${n}: ${simPlural(laps, "trip")} round the circle. `
            : `${t} hops go exactly round the circle, so the line never leaves 0: it touches 1 point. `) +
          (!s
            ? ""
            : others.length
              ? `${others.length > 1 ? "The " + others.join(" and ") + " times tables draw" : "The " + others[0] + " times table draws"} the very same picture.`
              : n - s === s
                ? "The line goes straight across and back."
                : `Hopping ${n - s} would draw the very same picture, but that is past the 12 times table.`),
      };
    },
  },
  // a walk drawn as a graph: metres walked in every 10 seconds sets the slope; dots every 2 seconds, and the table under them
  plot: {
    sliders: (p) => [["m", p.label, [p.min, p.max, p.start], p.unit ? " " + p.unit : ""]],
    draw(p, v) {
      const m = v.m,
        X = (t) => 22 + t * 9,
        Y = (d) => 70 - d * 2.9,
        ts = [0, 2, 4, 6, 8, 10],
        says = (p.show || []).find((x) => m >= x.at[0] && m <= x.at[1]),
        len = Math.hypot(90, m * 2.9);
      return {
        svg:
          [0, 5, 10, 15, 20]
            .map(
              (d) =>
                `<path class="cdthread" style="opacity:.4" d="M22 ${Y(d)}H112"/>${simLab(19, Y(d) + 1.8, d, "end")}`,
            )
            .join("") +
          ts.map((t) => `<path class="cdthread" style="opacity:.4" d="M${X(t)} 12V70"/>`).join("") +
          `<path class="cdarrow" style="stroke-width:1.2" d="M22 10V70H112"/><path ${simHop(len, 0, 1, "stroke-width:1.6")} d="M${X(0)} ${Y(0)}L${X(10)} ${Y(m).toFixed(1)}"/>` +
          ts.map((t) => `<circle class="cdf" cx="${X(t)}" cy="${Y((m * t) / 10).toFixed(1)}" r="2"/>`).join("") +
          simLab(17, 82, "s", "end") +
          simLab(17, 92, "m", "end") +
          ts.map((t) => simLab(X(t), 82, t) + simLab(X(t), 92, +((m * t) / 10).toFixed(1))).join(""),
        say: `${m} m in every 10 seconds is ${+(m / 10).toFixed(1)} m every second.${says ? " " + says.say : ""}`,
      };
    },
  },
  // the continents sliding from one joined land to where they are now (a simple picture: one steady speed for each piece)
  drift: {
    sliders: (p) => [["t", p.label, [0, 200, 0], ""]],
    draw(p, v) {
      const ago = 200 - v.t,
        back = ago / 200,
        place = ([lon, lat]) => [60 + lon / 3, 36 - lat / 3];
      return {
        svg: SIMLAND.map(({ pts, more = [], from: [dx, dy, turn], ink }) => {
          const cx = pts.reduce((a, q) => a + q[0], 0) / pts.length,
            cy = pts.reduce((a, q) => a + q[1], 0) / pts.length,
            r = (turn * back * Math.PI) / 180,
            move = ([lon, lat]) => {
              const [ex, ny] = [lon - cx, lat - cy];
              return place([
                cx + dx * back + ex * Math.cos(r) + ny * Math.sin(r),
                cy + dy * back - ex * Math.sin(r) + ny * Math.cos(r),
              ]);
            };
          return [pts, ...more]
            .map(
              (ring) =>
                `<path class="cdc ${ink}" style="stroke-width:.5" d="M${ring
                  .map((q) =>
                    move(q)
                      .map((c) => c.toFixed(1))
                      .join(" "),
                  )
                  .join("L")}Z"/>`,
            )
            .join("");
        }).join(""),
        say:
          (ago >= 200
            ? "About 200 million years ago the land was one great piece, just beginning to break up. Alfred Wegener named it Pangaea. Slide to the right to let time run."
            : ago > 0
              ? `${ago} million years ago. The pieces are still drifting apart, and India (the orange piece) is on its way north.`
              : "Today. India, on its plate, still moves north and east about 5 cm a year: in 50 million years that adds up to about 2,500 km.") +
          " The real pieces moved faster and slower at different times; here each slides at one steady speed, and the outlines are rough.",
      };
    },
  },
  // the Lok Sabha as a half-circle of 543 seats: 'yes' seats fill from the left; the lines mark what a bill and a change
  // to the Constitution need when some members are away
  house: {
    sliders: (p) => [
      ["yes", p.label, [0, SIMSEATS.length, p.start || 250], ""],
      ["present", "Members present and voting", [55, SIMSEATS.length, SIMSEATS.length], ""],
    ],
    draw(p, v) {
      const total = SIMSEATS.length,
        m = v.present,
        yes = Math.min(v.yes, m),
        bill = Math.floor(m / 2) + 1,
        law = Math.max(Math.floor(total / 2) + 1, Math.ceil((2 * m) / 3)),
        line = (n, cls) => {
          const a = (SIMSEATS[n - 1][0] + SIMSEATS[n][0]) / 2,
            at = (r) => [60 - r * Math.cos(a), 70 - r * Math.sin(a)];
          return `<path class="${cls}" d="M${at(17).map((c) => c.toFixed(1))}L${at(57).map((c) => c.toFixed(1))}"/>`;
        };
      return {
        svg:
          SIMSEATS.map(([, x, y], i) =>
            i < yes
              ? `<circle class="cdf" cx="${x}" cy="${y}" r="1.1"/>`
              : i < m
                ? `<circle class="cdx" style="opacity:.4" cx="${x}" cy="${y}" r="1.1"/>`
                : `<circle class="cdthread" style="opacity:.35" cx="${x}" cy="${y}" r="0.8"/>`,
          ).join("") +
          line(bill, "cdthread") +
          line(law, "cdkolam") +
          simLab(60, 66, yes) +
          simLab(60, 74, "yes") +
          `<path class="cdthread" d="M3 77.5H11"/>${simLab(13, 79, `bill ${bill}`, "start")}<path class="cdkolam" d="M69 77.5H77"/>${simLab(79, 79, `Constitution ${law}`, "start")}`,
        say: `${yes} yes, ${m - yes} no, ${total - m} away. An ordinary bill needs more than half of the ${m} voting: ${bill} yes. It ${yes >= bill ? "passes" : "fails"}. A change to the Constitution needs two-thirds of those voting${law > Math.ceil((2 * m) / 3) ? ` (${Math.ceil((2 * m) / 3)}), and also more than half of all 543 members (272), so the bigger one counts` : ""}: ${law} yes. ${yes >= law ? "Enough in this House (it must still pass the other House as well)." : law > m ? "Not possible with so few members present." : "Not enough."}`,
      };
    },
  },
  // a story forwarded from person to person: tap a person to make them pause and check, and their whole branch goes grey
  spread: {
    sliders: (p) => [["k", "Each person forwards it to", p.fwd || [1, 5, 5], ""]],
    draw(p, v, el) {
      const k = v.k,
        rounds = p.rounds || 8,
        kept = SIMPAUSED.get(el),
        paused = kept && kept.k === k ? kept.ids : [],
        // the people who would get the story in the rounds after one at this depth, through that one
        below = (d) => Array.from({ length: rounds - d }, (_, j) => k ** (j + 1)).reduce((a, b) => a + b, 0),
        cut = paused.map((id) => id.split(".").map(Number)),
        under = ([cd, ci], d, i) => cd <= d && Math.floor(i / k ** (d - cd)) === ci,
        isCut = (d, i) => cut.some((c) => under(c, d, i)),
        spared = cut
          .filter((c) => !cut.some((o) => o !== c && o[0] < c[0] && under(o, c[0], c[1])))
          .reduce((sum, [d]) => sum + below(d), 0),
        whole = below(0) + 1,
        row = (d) => 8 + d * 27,
        at = (d, i) => (116 / k ** d) * (i + 0.5) + 2,
        edges = [],
        dots = [];
      for (let d = 0; d <= 2; d++)
        for (let i = 0; i < k ** d; i++) {
          const x = at(d, i),
            self = paused.includes(`${d}.${i}`);
          if (d)
            edges.push(
              `<path class="cdthread" style="${isCut(d - 1, Math.floor(i / k)) ? "opacity:.2" : ""}" d="M${at(d - 1, Math.floor(i / k)).toFixed(1)} ${row(d - 1)}L${x.toFixed(1)} ${row(d)}"/>`,
            );
          dots.push(
            `<circle class="${self ? "cdgoal" : isCut(d, i) ? "cdc cdoff" : "cdf"}" cx="${x.toFixed(1)}" cy="${row(d)}" r="${d === 2 && k > 3 ? 1.9 : 3}"/>${d ? `<rect fill="transparent" data-act="simpause" data-id="${d}.${i}" x="${(x - 58 / k ** d).toFixed(1)}" y="${row(d) - 12}" width="${(116 / k ** d).toFixed(1)}" height="24"/>` : ""}`,
          );
        }
      return {
        svg: edges.join("") + dots.join("") + simLab(60, 80, "and so on, round after round"),
        say: `Each person forwards it to ${k}. Round 1: ${simPlural(k, "person", "people")}. Round 2: ${simPlural(k * k, "person", "people")}. By round ${rounds} it would have reached ${simNum(whole)} people in all.${paused.length ? ` You paused ${simPlural(paused.length, "person", "people")}: that spares ${simNum(spared)} people by round ${rounds}, so ${simNum(whole - spared)} would see it.` : " Tap a person in the second or third row to make them pause and check."}`,
      };
    },
  },
  // two things that both rise with a third: ice-creams sold and swimmers follow the heat, day by day
  follow: {
    sliders: (p) => [["t", p.label, p.t, " °C"]],
    draw(p, v) {
      const days = p.days,
        hi = Math.max(
          days.findIndex((d) => d[0] >= v.t),
          0,
        ),
        lo = Math.max(hi - 1, 0),
        day = days.find((d) => d[0] === v.t),
        f = hi === lo ? 0 : (v.t - days[lo][0]) / (days[hi][0] - days[lo][0]),
        val = (c) => Math.round(days[lo][c] + (days[hi][c] - days[lo][c]) * f),
        peak = (c) => Math.max(...days.map((d) => d[c])),
        bar = (c, x, name) => {
          const h = (val(c) / peak(c)) * 48;
          return `<rect class="cdf" x="${x}" y="${(66 - h).toFixed(1)}" width="20" height="${h.toFixed(1)}"/><path class="cdc" d="M${x} 66H${x + 20}"/>${simLab(x + 10, 63 - h, val(c))}${simLab(x + 10, 78, name)}`;
        };
      return {
        svg: `<circle class="cdgoal" cx="20" cy="26" r="${(5 + ((v.t - p.t[0]) / (p.t[1] - p.t[0])) * 7).toFixed(1)}"/>${simLab(20, 50, v.t + " °C")}${bar(1, 52, "ice-creams")}${bar(2, 90, "swimmers")}`,
        say: `On a ${v.t} °C day: about ${val(1)} ice-creams sold and ${val(2)} swimmers.${day ? ` That is day ${day[3]} in the practice table.` : " No day in the table was exactly this hot: this joins the two days either side with a straight line."} Slide the heat and both bars move together. Neither is pushing the other: the heat is behind both. (The two bars have their own scales.)`,
      };
    },
  },
});

// the guests of Hilbert's hotel in rooms 1 to 7 after a list of moves ("n" a new guest, "b" an endless bus), each with
// the room it left in the last move. Rooms only ever go up, so a guest beyond room 7 never comes back into view.
const SIMROOMS = 7;
function simHotel(ops) {
  let guests = Array.from({ length: SIMROOMS }, (_, i) => ({ k: i + 1, room: i + 1, born: -1, from: i + 1 }));
  ops.forEach((op, j) => {
    guests = guests
      .map((g) => ({ ...g, from: g.room, room: op === "n" ? g.room + 1 : g.room * 2 }))
      .filter((g) => g.room <= SIMROOMS);
    const free = op === "n" ? [1] : [1, 3, 5, 7];
    free.forEach((room) => guests.push({ k: 0, room, born: j, from: room }));
  });
  return guests;
}
// who is in a room after the moves: [the guest's first room, or 0 and a few words for someone who arrived later]
function simOcc(room, ops) {
  let r = room;
  for (let j = ops.length - 1; j >= 0; j--) {
    if (ops[j] === "n") {
      if (r === 1) return [0, `the new guest of move ${j + 1}`];
      r -= 1;
    } else {
      if (r % 2) return [0, `bus passenger number ${(r + 1) / 2} of move ${j + 1}`];
      r /= 2;
    }
  }
  return [r, ""];
}

// the angle of the beam (degrees; negative when the left is heavier) for the coins on each side; the bag holds right - coins
const simBeam = (p, st) => Math.max(-15, Math.min(15, -(p.right - p.coins + st.l - st.r) * 5));
// does the tile, where it is now, overlap one already placed?
const simClash = (p, st) =>
  st.c.some(([a, b]) => st.put.some((t) => t.some(([u, w]) => u === a + st.x && w === b + st.y)));

Object.assign(MOBTN, {
  // the numbers 1 to 100 in a grid; each button crosses out the multiples of one number, hop by hop, and the numbers
  // left standing are the primes
  sieve: {
    start: () => ({ done: [], last: 0, show: false }),
    keys: () => [
      ["p2", "2s"],
      ["p3", "3s"],
      ["p5", "5s"],
      ["p7", "7s"],
      ["primes", "Primes"],
    ],
    act: (p, st, d) =>
      d === "primes"
        ? { ...st, last: 0, show: st.done.length === 4 }
        : st.done.includes(+d.slice(1))
          ? st
          : { done: [...st.done, +d.slice(1)], last: +d.slice(1), show: false },
    draw(p, st) {
      const out = (n) => n === 1 || st.done.some((q) => n % q === 0 && n !== q),
        fresh = (n) => st.last && n % st.last === 0 && n !== st.last,
        all = Array.from({ length: 100 }, (_, i) => i + 1),
        primes = all.filter((n) => !out(n)),
        twins = primes.filter((n) => primes.includes(n + 2)),
        pos = (n) => [2.5 + ((n - 1) % 10) * 11.5, 2 + (((n - 1) / 10) | 0) * 9.2];
      let hop = 0;
      return {
        svg:
          all
            .map((n) => {
              const [x, y] = pos(n),
                at = `x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="11.5" height="9.2"`,
                cls =
                  st.show && !out(n) ? "cdc cdgoal" : st.done.includes(n) ? "cdc cdf" : out(n) ? "cdc cdoff" : "cdc";
              return `<rect class="cdc" ${at}/>${fresh(n) ? `<rect ${simIn("cdc cdoff", 0, 0, hop++ * 1.1)} ${at}/>` : cls === "cdc" ? "" : `<rect class="${cls}" ${at}/>`}`;
            })
            .join("") +
          all
            .map((n) => {
              const [x, y] = pos(n);
              return `<text class="cdlab" data-fit="1" x="${(x + 5.75).toFixed(1)}" y="${(y + 6.5).toFixed(1)}" text-anchor="middle"${out(n) && !st.show ? ' style="opacity:.45"' : ""}>${n}</text>`;
            })
            .join("") +
          (st.show
            ? twins
                .map((n) => {
                  const [x, y] = pos(n),
                    [x2, y2] = pos(n + 2),
                    ring = (a, b) =>
                      `<rect class="cdhi" fill="none" style="stroke-width:1.2" x="${(a + 0.6).toFixed(1)}" y="${(b + 0.6).toFixed(1)}" width="10.3" height="8"/>`;
                  return (
                    ring(x, y) +
                    ring(x2, y2) +
                    (y === y2
                      ? `<path class="cdkolam" style="stroke-width:1.6" d="M${(x + 5.75).toFixed(1)} ${(y + 0.6).toFixed(1)}Q${(x + 11.5).toFixed(1)} ${(y - 3.6).toFixed(1)} ${(x2 + 5.75).toFixed(1)} ${(y + 0.6).toFixed(1)}"/>`
                      : "")
                  );
                })
                .join("")
            : ""),
        say: st.show
          ? `${primes.length} numbers are left untouched, and they glow: these are all the primes up to 100. Every number up to 100 that is not prime has 2, 3, 5 or 7 as a divider, because 11 × 11 is already 121. ${twins.length} pairs of twin primes, two apart like 11 and 13, are ringed.`
          : !st.done.length
            ? "The numbers 1 to 100. 1 is crossed out from the start: it has only one divider, itself, and a prime has exactly two. Press 2s, then the others."
            : st.last
              ? `Every multiple of ${st.last} is crossed out, except ${st.last} itself: ${all.filter(fresh).length} new ones. ${primes.length} numbers are still standing.${st.done.length === 4 ? " All four are done: press Primes." : ""}`
              : st.done.length < 4
                ? "Cross out the multiples of 2, 3, 5 and 7 first (any order), then press Primes."
                : `${primes.length} numbers are still standing. Press Primes to see them glow.`,
      };
    },
  },
  // Hilbert's hotel: every room has a guest; a new guest, or an endless bus, comes. Tap a guest to follow her.
  hotel: {
    start: () => ({ ops: "", c: 3, mv: false }),
    keys: () => [
      ["new", "One new guest"],
      ["bus", "An endless bus"],
      ["r50", "Follow room 50"],
    ],
    act: (p, st, d) =>
      d === "new" || d === "bus"
        ? st.ops.length < 6
          ? { ...st, ops: st.ops + (d === "new" ? "n" : "b"), mv: true }
          : { ...st, mv: false }
        : { ...st, c: d === "r50" ? 50 : +d.slice(1), mv: false },
    draw(p, st) {
      const ops = [...st.ops],
        guests = simHotel(ops),
        roomX = (r) => 3 + (r - 1) * 15,
        move = st.mv ? simIn : (cls) => `class="${cls}"`,
        follow = guests.find((g) => g.k === st.c),
        final = ops.reduce((r, op) => (op === "n" ? r + 1 : r * 2), st.c),
        [who, how] = simOcc(st.c, ops);
      return {
        svg:
          Array.from(
            { length: SIMROOMS },
            (_, i) => `<rect class="cdc" x="${roomX(i + 1)}" y="22" width="14" height="16"/>`,
          ).join("") +
          Array.from({ length: SIMROOMS }, (_, i) => simLab(roomX(i + 1) + 7, 19, i + 1)).join("") +
          simLab(116, 33, "…") +
          guests
            .map((g, i) => {
              const dx = g.born === ops.length - 1 ? 0 : (g.from - g.room) * 15,
                dy = g.born === ops.length - 1 ? -16 : 0;
              return `<circle ${move(g.k ? "cdf" : "cdgoal", dx, dy, i)} cx="${roomX(g.room) + 7}" cy="30" r="4.6"/>${g.k ? simTap("g" + g.k, roomX(g.room), 22, 14, 16) : ""}`;
            })
            .join("") +
          (follow
            ? `<circle class="cdhi" fill="none" style="stroke-width:1.4" cx="${roomX(follow.room) + 7}" cy="30" r="7"/>`
            : "") +
          (ops.length
            ? simLab(62, 52, ops.at(-1) === "n" ? "everyone moves up one room" : "everyone doubles their room number")
            : ""),
        say: !ops.length
          ? `Every room has a guest. Tap a guest to follow that guest (now: the guest in room ${st.c}), or press a button.`
          : `The guest who was in room ${st.c} is now in room ${final.toLocaleString("en-IN")}. ${who ? `Room ${st.c} now holds the guest who started in room ${who}.` : `Room ${st.c} now holds ${how}.`}${ops.length === 6 ? " That is six moves, enough for this picture: press Start again." : ""}`,
      };
    },
  },
  // two-pan scales with a closed bag that holds some coins: take the same from both sides and the beam stays level
  scales: {
    start(p) {
      const st = { l: p.coins, r: p.right, open: false, mv: false };
      return { ...st, a0: simBeam(p, st) };
    },
    keys: () => [
      ["both-", "Both −1"],
      ["both+", "Both +1"],
      ["left-", "Left −1"],
      ["right-", "Right −1"],
      ["open", "Open the bag"],
    ],
    act(p, st, d) {
      const next = {
        "both-": st.l && st.r ? { l: st.l - 1, r: st.r - 1 } : {},
        "both+": st.l < 8 && st.r < 14 ? { l: st.l + 1, r: st.r + 1 } : {},
        "left-": st.l ? { l: st.l - 1 } : {},
        "right-": st.r ? { r: st.r - 1 } : {},
        open: { open: true },
      }[d];
      return { ...st, ...next, mv: true, a0: simBeam(p, st) };
    },
    draw(p, st) {
      const x = p.right - p.coins,
        a = simBeam(p, st),
        coin = (i, x0, cols, step, r = 2.1) =>
          `<circle class="cdgoal" cx="${(x0 + (i % cols) * step).toFixed(1)}" cy="${(26 - r - Math.floor(i / cols) * 4.4).toFixed(1)}" r="${r}"/>`,
        pan = (inner) =>
          `<path class="cdthread" d="M0 0L-17 26M0 0L17 26"/><path class="cdarrow" d="M-18 26H18"/>${inner}`,
        left = st.open
          ? `<rect class="cdc" x="-17" y="12" width="14" height="14"/>${Array.from({ length: x }, (_, i) => `<circle class="cdgoal" cx="${(-14 + (i % 3) * 3.8).toFixed(1)}" cy="${(22.5 - Math.floor(i / 3) * 3.8).toFixed(1)}" r="1.6"/>`).join("")}`
          : `<rect class="cdf" x="-17" y="15" width="12" height="11"/><path class="cdarrow cdfine" d="M-14 18L-8 23M-8 18L-14 23"/>`,
        d = x + st.l - st.r,
        coins = (n) => simPlural(n, "coin"),
        words = `Left: the bag${st.l ? ` and ${coins(st.l)}` : " alone"}. Right: ${coins(st.r)}.`;
      return {
        svg:
          `<path class="cdc" d="M60 20V68M46 70H74"/><g ${simRock(st.mv ? st.a0 : a, a, 60, 20)}><path class="cdarrow" d="M22 20H98"/>` +
          [
            [22, left + Array.from({ length: st.l }, (_, i) => coin(i, -1, 5, 4.2)).join("")],
            [98, Array.from({ length: st.r }, (_, i) => coin(i, -15, 7, 4.4)).join("")],
          ]
            .map(
              ([cx, inner]) =>
                `<g transform="translate(${cx} 20)"><g ${simRock(st.mv ? -st.a0 : -a, -a, 0, 0)}>${pan(inner)}</g></g>`,
            )
            .join("") +
          `</g><circle class="cdf" cx="60" cy="20" r="2.6"/>` +
          simLab(30, 79, st.open ? `${x} + ${st.l}` : `bag + ${st.l}`) +
          simLab(90, 79, st.r),
        say: `${words} ${
          d
            ? `${d > 0 ? "The left" : "The right"} side is heavier, so the beam tips down on that side.`
            : st.l
              ? "Level: the two sides are still equal."
              : `Level, with the bag standing alone: so the bag holds exactly ${coins(st.r)}.`
        }${st.open ? ` The bag is open: ${coins(x)} inside.` : ""}`,
      };
    },
  },
  // a tile made of squares that the child slides, turns by quarter turns and flips over, and stamps on a floor
  tiles: {
    start: (p) => ({ c: p.tile, x: 0, y: 0, put: [], q: 0, f: 0 }),
    keys: () => [
      ["turn", "Turn"],
      ["flip", "Flip"],
      ["place", "Place"],
      ["undo", "Take back"],
    ],
    act(p, st, d) {
      const [cols, rows] = p.floor,
        size = (c) => [Math.max(...c.map((q) => q[0])) + 1, Math.max(...c.map((q) => q[1])) + 1],
        fix = (c) => {
          const mx = Math.min(...c.map((q) => q[0])),
            my = Math.min(...c.map((q) => q[1]));
          return c.map(([a, b]) => [a - mx, b - my]);
        },
        put = (c) => c.map(([a, b]) => [a + st.x, b + st.y]),
        clash = simClash(p, st);
      if (d === "undo") return { ...st, put: st.put.slice(0, -1) };
      if (d === "place") return clash ? st : { ...st, put: [...st.put, put(st.c)] };
      if (d[0] === "m") {
        const [cx, cy] = d.slice(1).split(",").map(Number),
          [w, h] = size(st.c);
        return {
          ...st,
          x: Math.max(0, Math.min(cols - w, cx - (w >> 1))),
          y: Math.max(0, Math.min(rows - h, cy - (h >> 1))),
        };
      }
      const c = fix(st.c.map(([a, b]) => (d === "turn" ? [-b, a] : [-a, b]))),
        [w, h] = size(c);
      return {
        ...st,
        c,
        q: d === "turn" ? (st.q + 1) % 4 : st.q,
        f: d === "flip" ? 1 - st.f : st.f,
        x: Math.min(st.x, cols - w),
        y: Math.min(st.y, rows - h),
      };
    },
    draw(p, st) {
      const [cols, rows] = p.floor,
        k = Math.min(110 / cols, 68 / rows),
        x0 = 60 - (cols * k) / 2,
        cell = (a, b) =>
          `x="${(x0 + a * k).toFixed(1)}" y="${(6 + b * k).toFixed(1)}" width="${k.toFixed(1)}" height="${k.toFixed(1)}"`,
        covered = st.put.flat().length,
        clash = simClash(p, st),
        ink = ["cdf", "cdgoal"];
      return {
        svg:
          Array.from(
            { length: cols * rows },
            (_, i) =>
              `<rect class="cdc" data-act="mogo" data-do="m${i % cols},${(i / cols) | 0}" ${cell(i % cols, (i / cols) | 0)}/>`,
          ).join("") +
          st.put
            .map((t, n) =>
              t.map(([a, b]) => `<rect class="cdc ${ink[n % 2]}" style="pointer-events:none" ${cell(a, b)}/>`).join(""),
            )
            .join("") +
          st.c
            .map(
              ([a, b]) =>
                `<rect class="cdc ${clash ? "cdx" : "cdkeep"}" style="pointer-events:none;opacity:.75" ${cell(a + st.x, b + st.y)}/>`,
            )
            .join(""),
        say: `${simPlural(st.put.length, "tile")} placed: ${covered} of ${cols * rows} squares covered, ${cols * rows - covered} left empty.${covered === cols * rows ? " No gaps: the tiles fit edge to edge." : ""} The tile you hold has been turned ${simPlural(st.q, "quarter turn")}${st.f ? " and flipped over" : ""}.${clash ? " That spot is already covered: slide it elsewhere." : ""}`,
      };
    },
  },
  // ballots counted several ways: slips slide into piles (or coins into jars) a step at a time and the winner lights up
  vote: {
    start: () => ({ rule: "", step: 0, won: {}, mv: false }),
    keys: (p) => [...p.rules.map((r) => [r, SIMRULE[r][0]]), ["next", "Next step"]],
    act(p, st, d) {
      const rule = d === "next" ? st.rule : d,
        step = d === "next" ? Math.min(st.step + 1, SIMRULE[rule]?.[1] ?? 0) : 1,
        won = { ...st.won };
      if (!rule) return st;
      if (step === SIMRULE[rule][1]) won[rule] = p.options[simVoteView(p, rule, step).winner] ?? "no one";
      return { rule, step, won, mv: true };
    },
    draw(p, st) {
      const slips = p.ballots.flatMap(([n, order]) => Array(n).fill(order)),
        N = slips.length,
        view = st.rule ? simVoteView(p, st.rule, st.step) : { cols: 3, at: slips.map(() => -1), heads: [], win: [] },
        before = st.mv && st.step > 1 ? simVoteView(p, st.rule, st.step - 1) : { cols: 3, at: slips.map(() => -1) },
        where = (v) => {
          const used = {};
          return slips.map((s, i) =>
            v.at[i] < 0
              ? [60 - N * 5 + i * 10, 3]
              : ((used[v.at[i]] = (used[v.at[i]] ?? -1) + 1),
                [
                  simCols(v.cols)[v.at[i]] - 18.5 + (used[v.at[i]] % 4) * 9.5,
                  29 + Math.floor(used[v.at[i]] / 4) * 13.5,
                ]),
          );
        },
        now = where(view),
        was = st.mv ? where(before) : now,
        move = st.mv ? simIn : (cls) => `class="${cls}"`,
        cols = simCols(view.cols),
        done = Object.entries(st.won)
          .map(([r, w]) => `${SIMRULE[r][0]}: ${w}`)
          .join(" · ");
      return {
        svg:
          view.win
            .map((c) => `<rect class="cdband" x="${cols[c] - 21}" y="17" width="42" height="54" rx="3"/>`)
            .join("") +
          (view.out >= 0
            ? `<rect class="cdc cdoff" style="opacity:.5" x="${cols[view.out] - 21}" y="17" width="42" height="54" rx="3"/>`
            : "") +
          (view.coins
            ? view.coins
                .map(
                  (n, c) =>
                    `<path class="cdc" d="M${cols[c] - 18} 30V68H${cols[c] + 18}V30"/>` +
                    Array.from(
                      { length: n },
                      (_, i) =>
                        `<circle ${move("cdgoal", 0, -34, i * 0.8)} cx="${(cols[c] - 15 + (i % 6) * 6).toFixed(1)}" cy="${(65.5 - Math.floor(i / 6) * 4.6).toFixed(1)}" r="2.2"/>`,
                    ).join(""),
                )
                .join("")
            : "") +
          slips
            .map((s, i) => {
              const [x, y] = now[i];
              return `<g ${move("", was[i][0] - x, was[i][1] - y, i * 0.7)}><rect class="cdc" x="${x.toFixed(1)}" y="${y}" width="8.4" height="12" rx="1"/>${s.map((o, r) => `<rect class="${SIMVOTECOL[o]}" x="${(x + 1.5).toFixed(1)}" y="${(y + 1.2 + r * 3.6).toFixed(1)}" width="5.4" height="3"/>`).join("")}</g>`;
            })
            .join("") +
          view.heads.map((h, c) => simLab(cols[c], 25, h)).join("") +
          p.options
            .map(
              (nm, i) =>
                `<rect class="${SIMVOTECOL[i]}" x="${[17, 57, 97][i]}" y="75" width="6" height="4.5"/>${simLab([20, 60, 100][i], 90, nm)}`,
            )
            .join(""),
        say: st.rule
          ? `${view.say}${st.step === SIMRULE[st.rule][1] && done ? ` So far: ${done}.` : ""}`
          : `${N} slips. Each slip is one voter's list: the top square is their first choice, then second, then last. Press a way of counting.`,
      };
    },
  },
});
const SIMRULE = {
    first: ["Most first choices", 1],
    knock: ["Knock-out", 2],
    points: ["Points", 2],
    face: ["Face to face", 4],
  },
  SIMVOTECOL = ["cdf", "cdgoal", "cdkeep"],
  simCols = (n) => (n === 2 ? [32, 88] : [20, 60, 100]);
// what the slips and piles look like at a step of a way of counting: where each slip goes (a column, or -1 for the top
// row), the words above each column, which columns light up, the coins in each jar, and the sentence
function simVoteView(p, rule, step) {
  const slips = p.ballots.flatMap(([n, order]) => Array(n).fill(order)),
    N = slips.length,
    names = p.options,
    top = (L) => L.indexOf(Math.max(...L)),
    firsts = (L) => names.map((_, o) => L.filter((s) => s[0] === o).length),
    list = (counts) => names.map((nm, o) => `${nm} ${counts[o]}`).join(", "),
    first = firsts(slips),
    view = { cols: 3, at: slips.map(() => -1), heads: [], win: [], out: -1, coins: null, winner: -1, say: "" };
  if (rule === "first") {
    view.at = slips.map((s) => s[0]);
    view.winner = top(first);
    view.heads = names.map((nm, o) => `${nm} ${first[o]}`);
    view.win = [view.winner];
    view.say = `Most first choices: ${list(first)}. ${names[view.winner]} wins${first[view.winner] * 2 <= N ? `, but ${N - first[view.winner]} of the ${N} voters wanted something else first` : ""}.`;
  } else if (rule === "knock") {
    const least = first.indexOf(Math.min(...first)),
      moved = slips.map((s) => (s[0] === least ? s.find((o) => o !== least) : s[0])),
      after = names.map((_, o) => moved.filter((m) => m === o).length);
    view.out = least;
    if (step === 1) {
      view.at = slips.map((s) => s[0]);
      view.heads = names.map((nm, o) => `${nm} ${first[o]}`);
      view.say = `The slips sorted by first choice. ${names[least]} has the fewest (${first[least]}), so it goes out.`;
    } else {
      view.at = moved;
      view.heads = names.map((nm, o) => (o === least ? `${nm} out` : `${nm} ${after[o]}`));
      view.winner = top(after);
      view.win = [view.winner];
      view.say = `The ${first[least]} slips of ${names[least]} move to their next choice: ${names
        .filter((_, o) => o !== least)
        .map((nm) => `${nm} ${after[names.indexOf(nm)]}`)
        .join(", ")}. ${names[view.winner]} wins.`;
    }
  } else if (rule === "points") {
    const score = names.map((_, o) => slips.reduce((a, s) => a + names.length - 1 - s.indexOf(o), 0));
    view.coins = score;
    view.heads = names.map((nm, o) => `${nm} ${score[o]}`);
    view.say = `Every slip gives ${names.length - 1} points to its first choice, down to 0 for its last: ${list(score)}.`;
    if (step === 2) {
      view.winner = top(score);
      view.win = [view.winner];
      view.say = `${list(score)}. ${names[view.winner]} has the most points and wins.`;
    }
  } else {
    const pairs = [
        [0, 1],
        [1, 2],
        [2, 0],
      ],
      beats = (a, b) => slips.filter((s) => s.indexOf(a) < s.indexOf(b)).length,
      wins = names.map(
        (_, o) =>
          pairs.filter(([a, b]) => (o === a ? beats(a, b) > beats(b, a) : o === b && beats(b, a) > beats(a, b))).length,
      );
    if (step < 4) {
      const [a, b] = pairs[step - 1],
        [na, nb] = [beats(a, b), beats(b, a)];
      view.cols = 2;
      view.at = slips.map((s) => (s.indexOf(a) < s.indexOf(b) ? 0 : 1));
      view.heads = [`${names[a]} ${na}`, `${names[b]} ${nb}`];
      view.win = [na > nb ? 0 : 1];
      view.say = `${names[a]} against ${names[b]}: ${na} slips put ${names[a]} higher, ${nb} put ${names[b]} higher. ${names[na > nb ? a : b]} takes this pair.`;
    } else {
      view.winner = wins.indexOf(2);
      view.heads = names.map((nm, o) => `${nm} ${wins[o]} of 2`);
      view.win = view.winner < 0 ? [] : [view.winner];
      view.say =
        view.winner < 0
          ? "No option beats both of the others: they go round in a circle."
          : `${names[view.winner]} beat both of the others, so it wins face to face.`;
    }
  }
  return view;
}
Object.assign(ACT, {
  // a person in the forwarding picture pauses and checks (or goes back to forwarding)
  simpause(b) {
    const el = b.closest(".mosim"),
      k = +el.querySelector('input[name="k"]').value,
      kept = SIMPAUSED.get(el),
      ids = kept && kept.k === k ? kept.ids : [];
    SIMPAUSED.set(el, {
      k,
      ids: ids.includes(b.dataset.id) ? ids.filter((x) => x !== b.dataset.id) : [...ids, b.dataset.id],
    });
    sfx("tap");
    motionPaint(el);
  },
});
