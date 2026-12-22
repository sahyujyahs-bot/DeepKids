/* Moving pictures for journeys and streams (format: app/content/JOURNEYS.md). `anim` is a drawing whose parts move on
   their own (codeAnim, drawn through codePic). The rest are small experiments the child changes with sliders: a thrown
   thing, a pendulum, a wave, a lever, any one number, and things to count. motionSim draws one; moving a slider
   draws it again (motionInput) without drawing the screen again. Nothing moves for a child who asks for less motion. */
const motionCalm = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
// an animated drawing: the items as in `draw`, then moves along paths, spins and pulses on top
function codeAnim(p) {
  const d = codeDraw({ ...p, items: [], fit: true }),
    calm = motionCalm(),
    each = (L, i) => (L || []).find((x) => x.item === i);
  d.s =
    p.items
      .map(([ink, path], i) => {
        const mv = each(p.moves, i),
          sp = each(p.spins, i),
          pu = each(p.pulses, i),
          cls = `${calm || !(sp || pu) ? "" : sp ? "mospin" : "mopulse"}`,
          st = sp ? `--deg:${sp.deg || 360}deg;--dur:${sp.dur || 4}s` : pu ? `--dur:${pu.dur || 1.5}s` : "",
          part = `<path class="${CODE_INK[ink]} ${cls}" style="${st}" d="${path}"/>`;
        if (!mv || calm) return part;
        const [sx, sy] = (mv.path.match(/-?\d+\.?\d*/g) || [0, 0]).map(Number);
        return `<g transform="translate(${-sx} ${-sy})"><g>${part}<animateMotion path="${mv.path}" dur="${mv.dur || 3}s" repeatCount="${mv.loop === false ? 1 : "indefinite"}" fill="freeze"/></g></g>`;
      })
      .join("") + d.s;
  return d;
}
// a thrown thing: where it goes for an angle and a speed, with or without air pushing back (steps of 0.02 s)
function motionFlight(angle, speed, drag) {
  const a = (angle * Math.PI) / 180,
    pts = [[0, 0]];
  let x = 0,
    y = 0,
    vx = speed * Math.cos(a),
    vy = speed * Math.sin(a),
    t = 0,
    top = 0;
  while ((y >= 0 || t < 0.05) && t < 30) {
    const v = Math.hypot(vx, vy);
    vx -= drag * v * vx * 0.02;
    vy -= (9.8 + drag * v * vy) * 0.02;
    x += vx * 0.02;
    y += vy * 0.02;
    t += 0.02;
    top = Math.max(top, y);
    if (y >= 0) pts.push([x, y]);
  }
  return { pts, far: x, top, t };
}
const MOSIM = {
  // sliders as [min, max, start]; drag is the strength of the air (0 for none)
  throw: {
    sliders: (p) => [
      ["angle", "Angle", p.angle, "°"],
      ["speed", "Speed", p.speed, " m/s"],
      ...(p.drag ? [["drag", "Air pushing back", [0, 10, 0], ""]] : []),
    ],
    draw(p, v, el) {
      const far = Math.max(p.speed[1] ** 2 / 9.8, 1),
        k = 105 / far,
        at = (q) => `${(8 + q[0] * k).toFixed(1)} ${(66 - q[1] * k).toFixed(1)}`,
        one = motionFlight(v.angle, v.speed, (v.drag || 0) / 100),
        kept = (MOKEPT.get(el) || []).map((q) => `<path class="cdthread" d="M${q.map(at).join("L")}"/>`).join(""),
        path = `M${one.pts.map(at).join("L")}`;
      MOLAST.set(el, one.pts);
      return {
        svg: `<path class="cdc cdoff" d="M0 66H120V70H0Z"/>${kept}<path class="cdpath" d="${path}"/><circle class="cdgoal" r="2.5" cx="0" cy="0">${motionCalm() ? "" : `<animateMotion path="${path}" dur="${Math.max(1, Math.min(4, one.t)).toFixed(1)}s" repeatCount="indefinite"/>`}</circle>`,
        say: `It flew ${one.far.toFixed(1)} m and reached ${one.top.toFixed(1)} m high, in ${one.t.toFixed(1)} s.`,
      };
    },
    keep: true,
  },
  swing: {
    sliders: (p) => [["length", "String length", p.length, " m"]],
    draw(p, v) {
      const T = 2 * Math.PI * Math.sqrt(v.length / 9.8),
        len = 12 + v.length * 28;
      return {
        svg: `<path class="cdc cdoff" d="M40 4H80V8H40Z"/><g><line class="cdthread" x1="60" y1="8" x2="60" y2="${8 + len}"/><circle class="cdf" cx="60" cy="${8 + len}" r="5"/>${motionCalm() ? "" : `<animateTransform attributeName="transform" type="rotate" values="-22 60 8;22 60 8;-22 60 8" keyTimes="0;.5;1" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" dur="${T.toFixed(2)}s" repeatCount="indefinite"/>`}</g>`,
        say: `One full swing there and back takes ${T.toFixed(2)} s.`,
      };
    },
  },
  wave: {
    sliders: (p) => [
      ["freq", "Waves across", p.freq, ""],
      ["amp", "Height", p.amp, ""],
    ],
    draw(p, v) {
      const wl = 120 / v.freq,
        h = v.amp * 3.4,
        d = `M${Array.from({ length: 121 + Math.ceil(wl) }, (_, x) => `${x} ${(40 - h * Math.sin((2 * Math.PI * x) / wl)).toFixed(1)}`).join("L")}`;
      return {
        svg: `<path class="cdthread" d="M0 40H120"/><svg x="0" y="0" width="120" height="80" viewBox="0 0 120 80" overflow="hidden"><path class="cdpath" d="${d}">${motionCalm() ? "" : `<animateTransform attributeName="transform" type="translate" from="0 0" to="${-wl.toFixed(1)} 0" dur="${(2 / v.freq).toFixed(2)}s" repeatCount="indefinite"/>`}</path></svg>`,
        say: `${v.freq} waves fit across, each ${wl.toFixed(1)} units long.`,
      };
    },
  },
  lever: {
    sliders: (p) => [
      ["load", "Weight on the left", p.load, " kg"],
      ["pivot", "Where it turns", p.pivot, ""],
    ],
    draw(p, v) {
      const x = 10 + v.pivot * 100,
        push = (v.load * v.pivot) / (1 - v.pivot);
      return {
        svg: `<path class="cdx" d="M${x - 6} 62L${x + 6} 62L${x} 50Z"/><path class="cdc" d="M10 46H110V50H10Z"/><rect class="cdf" x="12" y="${46 - 6 - v.load}" width="${6 + v.load}" height="${6 + v.load}"/><path class="cdarrow" d="M104 18V42M98 36L104 44L110 36"/>`,
        say: `To hold ${v.load} kg up you push with about ${push.toFixed(1)} kg. The nearer the turning point is to the weight, the less you push.`,
      };
    },
  },
  // one drawing that changes shape as the slider moves: each item is [ink, path at the start, path at the end]
  morph: {
    sliders: (p) => [["x", p.label, [p.min, p.max, p.start], p.unit ? " " + p.unit : ""]],
    draw(p, v) {
      const t = (v.x - p.min) / (p.max - p.min),
        says = (p.show || []).find((x) => v.x >= x.at[0] && v.x <= x.at[1]);
      return {
        svg:
          p.items.map(([ink, from, to]) => `<path class="${CODE_INK[ink]}" d="${motionLerp(from, to, t)}"/>`).join("") +
          (p.text || [])
            .map(
              ([x, y, w]) => `<text class="cdlab" data-fit="1" x="${x}" y="${y}" text-anchor="middle">${esc(w)}</text>`,
            )
            .join(""),
        say: `${v.x}${p.unit ? " " + p.unit : ""}${says ? ": " + says.say : ""}`,
      };
    },
  },
  // rhythm wheels: a ring of beats (and a second ring) with a hand going round each; they meet again on beat one
  wheel: {
    sliders: (p) => [
      ["a", p.b ? "Beats in the outer ring" : "Beats in the cycle", p.a, ""],
      ...(p.b ? [["b", "Beats in the inner ring", p.b, ""]] : []),
    ],
    draw(p, v) {
      const ring = (n, r, dur) => {
          const dots = Array.from({ length: n }, (_, i) => {
              const a = (i / n) * 2 * Math.PI - Math.PI / 2;
              return `<circle class="${i ? "cdc cdoff" : "cdgoal"}" cx="${(60 + r * Math.cos(a)).toFixed(1)}" cy="${(40 + r * Math.sin(a)).toFixed(1)}" r="${i ? 2.4 : 3.4}"/>`;
            }).join(""),
            hand = motionCalm()
              ? ""
              : `<line class="cdthread" x1="60" y1="40" x2="60" y2="${40 - r}"><animateTransform attributeName="transform" type="rotate" from="0 60 40" to="360 60 40" dur="${dur}s" repeatCount="indefinite"/></line>`;
          return dots + hand;
        },
        beat = p.beat || 0.4,
        gcd = (x, y) => (y ? gcd(y, x % y) : x),
        meet = p.b ? (v.a * v.b) / gcd(v.a, v.b) : v.a;
      return {
        svg: ring(v.a, 34, v.a * beat) + (p.b ? ring(v.b, 20, v.b * beat) : ""),
        say: p.b
          ? `${v.a} and ${v.b} beats are on beat one together again after ${meet} beats (${(meet * beat).toFixed(0)} s).`
          : `One round is ${v.a} beats, about ${(v.a * beat).toFixed(1)} s.`,
      };
    },
  },
  // a dancer or skater seen from above: arms in, the turn speeds up
  spin: {
    sliders: (p) => [["reach", "How far the arms reach", p.reach, ""]],
    draw(p, v) {
      const f = v.reach / p.reach[1],
        r = 4 + f * 30,
        dur = 0.5 + 2.5 * (0.25 + 0.75 * f * f);
      return {
        svg: `<g><circle class="cdf" cx="60" cy="40" r="6"/><line class="cdthread" x1="${60 - r}" y1="40" x2="${60 + r}" y2="40"/><circle class="cdgoal" cx="${60 - r}" cy="40" r="2.5"/><circle class="cdgoal" cx="${60 + r}" cy="40" r="2.5"/>${motionCalm() ? "" : `<animateTransform attributeName="transform" type="rotate" from="0 60 40" to="360 60 40" dur="${dur.toFixed(2)}s" repeatCount="indefinite"/>`}</g>`,
        say: `One turn takes ${dur.toFixed(1)} s. Arms in, and the same push gives a quicker turn.`,
      };
    },
  },
  // standing on one foot: the weight's plumb line must fall inside the foot
  balance: {
    sliders: (p) => [["lean", "Lean", p.lean || [-30, 30, 0], "°"]],
    draw(p, v) {
      const a = (v.lean * Math.PI) / 180,
        at = (h) => [60 + h * Math.sin(a), 70 - h * Math.cos(a)],
        [hx, hy] = at(36),
        [cx, cy] = at(18),
        holds = Math.abs(cx - 60) <= 6;
      return {
        svg: `<path class="cdc" d="M52 70H68V73H52Z"/><line class="cdthread" x1="60" y1="70" x2="${hx.toFixed(1)}" y2="${hy.toFixed(1)}"/><circle class="cdf" cx="${hx.toFixed(1)}" cy="${(hy - 4).toFixed(1)}" r="5"/><line class="${holds ? "cdthread" : "cdbad"}" x1="${cx.toFixed(1)}" y1="${cy.toFixed(1)}" x2="${cx.toFixed(1)}" y2="70"/><circle class="cdgoal" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="3"/>`,
        say: holds
          ? "The line from the middle of your weight lands on the foot: you hold."
          : "The line lands beside the foot: you start to fall.",
      };
    },
  },
  // a joint opening and closing: the angle is shown as a wedge and in degrees
  joint: {
    sliders: (p) => [["deg", p.label || "How far it bends", p.deg || [0, 180, 90], "°"]],
    draw(p, v) {
      const a = (v.deg * Math.PI) / 180,
        [dx, dy] = [-Math.cos(a), Math.sin(a)];
      return {
        svg: `<path class="cdc cdoff" d="M60 40L48 40A12 12 0 0 0 ${(60 + 12 * dx).toFixed(1)} ${(40 + 12 * dy).toFixed(1)}Z"/><line class="cdthread" x1="20" y1="40" x2="60" y2="40"/><line class="cdthread" x1="60" y1="40" x2="${(60 + 40 * dx).toFixed(1)}" y2="${(40 + 40 * dy).toFixed(1)}"/><circle class="cdgoal" cx="60" cy="40" r="3"/>`,
        say: `The joint is open ${v.deg}°${v.deg >= 180 ? ": straight." : v.deg === 90 ? ": a square corner." : "."}`,
      };
    },
  },
  // a breathing guide: a ring that grows while you breathe in and shrinks while you breathe out, never a hold
  pacer: {
    sliders: (p) => [
      ["inn", "Breathe in (seconds)", p.inn, ""],
      ["out", "Breathe out (seconds)", p.out, ""],
    ],
    draw(p, v) {
      const T = v.inn + v.out;
      return {
        svg: `<circle class="cdc cdoff" cx="60" cy="40" r="30"/><circle class="cdf" cx="60" cy="40" r="10">${motionCalm() ? "" : `<animate attributeName="r" values="10;28;10" keyTimes="0;${(v.inn / T).toFixed(3)};1" dur="${T}s" repeatCount="indefinite"/>`}</circle>`,
        say: `In for ${v.inn} s, out for ${v.out} s: about ${(60 / T).toFixed(1)} breaths a minute. Stop if you feel dizzy.`,
      };
    },
  },
  // three side lengths: does it make a square corner, and what is its biggest angle?
  triangle: {
    sliders: (p) => [1, 2, 3].map((i, n) => ["s" + i, "Side " + i, p.sides[n], p.unit ? " " + p.unit : ""]),
    draw(p, v) {
      const [a, b, c] = [v.s1, v.s2, v.s3].sort((x, y) => x - y);
      if (a + b <= c)
        return {
          svg: `<path class="cdbad" d="M10 70H110"/>`,
          say: "These three sides cannot meet: the two short ones are not longer than the long one.",
        };
      const k = 100 / c,
        x = (b * b + c * c - a * a) / (2 * c),
        R = [10 + x * k, 70 - Math.sqrt(Math.max(b * b - x * x, 0)) * k],
        biggest = (Math.acos((a * a + b * b - c * c) / (2 * a * b)) * 180) / Math.PI,
        sq = Math.abs(a * a + b * b - c * c) < 0.001,
        u = (T) => {
          const d = Math.hypot(T[0] - R[0], T[1] - R[1]);
          return [((T[0] - R[0]) / d) * 6, ((T[1] - R[1]) / d) * 6];
        },
        [m, n] = [u([10, 70]), u([110, 70])];
      return {
        svg: `<path class="cdc" d="M10 70L110 70L${R[0].toFixed(1)} ${R[1].toFixed(1)}Z"/>${sq ? `<path class="cdthread" d="M${R[0] + m[0]} ${R[1] + m[1]}L${R[0] + m[0] + n[0]} ${R[1] + m[1] + n[1]}L${R[0] + n[0]} ${R[1] + n[1]}"/>` : ""}`,
        say: sq
          ? "A perfect square corner: the two short sides, squared and added, make the long side squared."
          : `No square corner: the biggest angle is ${biggest.toFixed(0)}°.`,
      };
    },
  },
  // a row of choices, each with a few ways to go: how many different endings there are
  tree: {
    sliders: (p) => [["depth", p.what || "Choices in a row", p.depth || [1, 6, 3], ""]],
    draw(p, v) {
      const b = p.branch || 2,
        lines = [],
        dots = [];
      const walk = (x, y, w, d) => {
        if (d === v.depth)
          return dots.push(
            `<circle class="cdgoal" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${Math.max(1, 3.2 - v.depth * 0.35).toFixed(1)}"/>`,
          );
        for (let i = 0; i < b; i++) {
          const nx = x - w / 2 + (w / b) * (i + 0.5),
            ny = y + 66 / v.depth;
          lines.push(`M${x.toFixed(1)} ${y.toFixed(1)}L${nx.toFixed(1)} ${ny.toFixed(1)}`);
          walk(nx, ny, w / b, d + 1);
        }
      };
      walk(60, 6, 116, 0);
      return {
        svg: `<path class="cdthread" d="${lines.join("")}"/><circle class="cdf" cx="60" cy="6" r="3"/>${dots.join("")}`,
        say: `${v.depth} choices in a row, ${b} ways each: ${(b ** v.depth).toLocaleString("en-IN")} different endings.`,
      };
    },
  },
  // the same step again and again: doubling (factor 2), halving (0.5), or any other factor
  grow: {
    sliders: (p) => [["n", p.what || "Steps", p.steps || [0, 20, 0], ""]],
    draw(p, v) {
      const f = p.factor || 2,
        val = (i) => (p.start ?? 1) * f ** i,
        top = Math.max(val(0), val(v.n)),
        w = 110 / (v.n + 1);
      return {
        svg: Array.from({ length: v.n + 1 }, (_, i) => {
          const h = Math.max(1, (val(i) / top) * 68);
          return `<rect class="${i === v.n ? "cdgoal" : "cdf"}" x="${(5 + i * w).toFixed(1)}" y="${(74 - h).toFixed(1)}" width="${Math.max(1, w - 1).toFixed(1)}" height="${h.toFixed(1)}"/>`;
        }).join(""),
        say: `After ${v.n} ${p.step || "steps"}: ${(+val(v.n).toPrecision(6)).toLocaleString("en-IN")}${p.unit ? " " + p.unit : ""}.`,
      };
    },
  },
  // a lamp, a puppet and a screen: the nearer the lamp, the bigger the shadow
  shadow: {
    sliders: (p) => [["d", "Lamp to puppet", p.dist || [10, 100, 40], " cm"]],
    draw(p, v) {
      const h = p.tall || 10,
        s = p.screen || 50,
        big = (h * (v.d + s)) / v.d,
        k = 50 / Math.max(big, h),
        lx = 8,
        px = 8 + (v.d / (v.d + s)) * 100,
        top = 70 - h * k,
        sTop = 70 - big * k;
      return {
        svg: `<path class="cdc cdoff" d="M108 70V4"/><path class="cdthread" d="M${lx} 67L108 ${sTop.toFixed(1)}"/><path class="cdc" d="M${px.toFixed(1)} 70V${top.toFixed(1)}"/><circle class="cdgoal" cx="${lx}" cy="67" r="3"/><path class="cdf" d="M108 70V${Math.max(sTop, 4).toFixed(1)}" style="stroke-width:3"/>`,
        say: `The puppet is ${h} cm tall. Its shadow is ${big.toFixed(1)} cm tall, ${(big / h).toFixed(1)} times bigger.`,
      };
    },
  },
  // a lens: where the picture forms for each distance of the thing in front
  lens: {
    sliders: (p) => [["u", "Thing to lens", p.dist || [6, 40, 20], " cm"]],
    draw(p, v) {
      const f = p.f || 5,
        u = v.u,
        real = u > f,
        d = real ? 1 / (1 / f - 1 / u) : 0,
        k = 46 / Math.max(u, d, 1),
        ox = 60 - u * k,
        ix = 60 + d * k,
        oh = 16;
      return {
        svg: `<path class="cdthread" d="M0 40H120"/><path class="cdc" d="M60 12V68"/><path class="cdpath" d="M${ox.toFixed(1)} 40V${40 - oh}"/>${real ? `<path class="cdgoal" d="M${ix.toFixed(1)} 40V${(40 + (d / u) * oh).toFixed(1)}" style="stroke-width:2"/><path class="cdthread" d="M${ox.toFixed(1)} ${40 - oh}L${ix.toFixed(1)} ${(40 + (d / u) * oh).toFixed(1)}"/>` : ""}`,
        say: real
          ? `The picture forms ${d.toFixed(1)} cm behind the lens, upside down, ${(d / u).toFixed(2)} times the size.`
          : `Closer than ${f} cm there is no picture on a screen: the lens only makes things look bigger.`,
      };
    },
  },
  // a thing in water: it floats if it is lighter than the water, and salt makes water heavier
  float: {
    sliders: (p) => [
      ["d", p.what || "How heavy it is for its size", p.dens || [0.2, 2, 0.9], " g/cm³"],
      ...(p.salt ? [["salt", "Salt in the water", p.salt, " g/litre"]] : []),
    ],
    draw(p, v) {
      const w = 1 + (v.salt || 0) * 0.0007,
        sink = v.d >= w,
        under = Math.min(1, v.d / w),
        y = sink ? 57 : 36 - (1 - under) * 18;
      return {
        svg: `<path class="cdc" d="M20 10V76H100V10"/><rect class="cdc cdoff" x="21" y="36" width="78" height="39"/><rect class="cdf" x="50" y="${y.toFixed(1)}" width="20" height="18"/><path class="cdthread" d="M21 36H99"/>`,
        say: sink
          ? `It is ${v.d} g/cm³ and the water is ${w.toFixed(3)}: heavier than the water, so it sinks.`
          : `It is ${v.d} g/cm³ and the water is ${w.toFixed(3)}: it floats with ${Math.round(under * 100)}% of it under the water.`,
      };
    },
  },
  // a standing wave in a string or an air tube: shorter and more humps mean a higher note
  standing: {
    sliders: (p) => [
      ["len", p.what || "Length", p.length || [20, 100, 50], " cm"],
      ["n", "Humps", p.humps || [1, 5, 1], ""],
    ],
    draw(p, v) {
      const f = (v.n * (p.v || 340)) / (2 * (v.len / 100)),
        x1 = 10 + (v.len / (p.length || [20, 100])[1]) * 100,
        wave = (a) =>
          `M${Array.from({ length: 61 }, (_, i) => `${(10 + ((x1 - 10) * i) / 60).toFixed(1)} ${(40 - a * Math.sin((v.n * Math.PI * i) / 60)).toFixed(1)}`).join("L")}`;
      return {
        svg: `<path class="cdc" d="M10 12V68M${x1.toFixed(1)} 12V68"/><path class="cdpath" d="${wave(18)}">${motionCalm() ? "" : `<animate attributeName="d" values="${wave(18)};${wave(-18)};${wave(18)}" dur="1.2s" repeatCount="indefinite"/>`}</path>`,
        say: `${v.n} hump${v.n > 1 ? "s" : ""} on ${v.len} cm: about ${Math.round(f).toLocaleString("en-IN")} wiggles a second (Hz). Shorter or more humps, a higher note.`,
      };
    },
  },
  // a pulse or a beat: a ring of lights that go on in turn at a tempo, or one light as a heart
  beat: {
    sliders: (p) => [["bpm", p.what || "Beats a minute", p.bpm || [40, 200, 80], ""]],
    draw(p, v) {
      const n = p.lights || 1,
        one = 60 / v.bpm;
      return {
        svg: Array.from({ length: n }, (_, i) => {
          const a = (i / n) * 2 * Math.PI - Math.PI / 2,
            x = n > 1 ? 60 + 28 * Math.cos(a) : 60,
            y = n > 1 ? 40 + 28 * Math.sin(a) : 40;
          return `<circle class="cdgoal" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${n > 1 ? 4 : 12}">${motionCalm() ? "" : `<animate attributeName="r" values="${n > 1 ? "7;3.5;3.5" : "17;12;12"}" keyTimes="0;0.2;1" dur="${(one * n).toFixed(2)}s" begin="${(one * i).toFixed(2)}s" repeatCount="indefinite"/>`}</circle>`;
        }).join(""),
        say: `${v.bpm} beats a minute: one every ${one.toFixed(2)} s, about ${Math.round(v.bpm / 6)} in ten seconds.`,
      };
    },
  },
  // a ball kicked or bowled with spin, seen from above: spin bends it, speed straightens it (a simple picture)
  curve: {
    sliders: (p) => [
      ["speed", "Speed", p.speed || [10, 40, 25], " m/s"],
      ["spin", "Spin", p.spin || [0, 10, 0], ""],
    ],
    draw(p, v) {
      const bend = (v.spin * 8) / v.speed,
        side = Math.min(40, bend * 12);
      return {
        svg: `<path class="cdc cdoff" d="M60 72V8"/><path class="cdpath" d="M60 72Q${(60 + side * 2).toFixed(1)} 40 ${(60 + side).toFixed(1)} 8"/><circle class="cdf" cx="${(60 + side).toFixed(1)}" cy="8" r="3"/><circle class="cdgoal" cx="60" cy="72" r="3"/>`,
        say: v.spin
          ? `Spin ${v.spin} at ${v.speed} m/s bends it about ${bend.toFixed(1)} m across 20 m. Slower and it bends more.`
          : "No spin: it goes straight.",
      };
    },
  },
  slider: {
    sliders: (p) => [["x", p.label, [p.min, p.max, p.start], p.unit ? " " + p.unit : ""]],
    draw(p, v) {
      const w = ((v.x - p.min) / (p.max - p.min)) * 110,
        says = (p.show || []).find((s) => v.x >= s.at[0] && v.x <= s.at[1]);
      return {
        svg: `<rect class="cdc cdoff" x="5" y="30" width="110" height="14" rx="7"/><rect class="cdf" x="5" y="30" width="${w.toFixed(1)}" height="14" rx="7"/>`,
        say: `${v.x}${p.unit ? " " + p.unit : ""}${says ? ": " + says.say : ""}`,
      };
    },
  },
};
// two paths with the same shape of numbers, a fraction t of the way from a to b (or the nearer one when their shapes differ)
const MONUM = /-?\d*\.?\d+/g;
function motionLerp(a, b, t) {
  const nb = b.match(MONUM) || [];
  if (nb.length !== (a.match(MONUM) || []).length) return t < 0.5 ? a : b;
  let i = 0;
  return a.replace(MONUM, (x) => (+x + (+nb[i++] - +x) * t).toFixed(1));
}
// pictures with buttons: each keeps a small state (el.dataset.s) that a button changes (ACT.mogo) and paints again
const bits = (st) => st.reduce((a, b) => a * 2 + b, 0);
function hanoiMoves(n, a = 0, c = 2, b = 1) {
  return n ? [...hanoiMoves(n - 1, a, b, c), [a, c], ...hanoiMoves(n - 1, b, c, a)] : [];
}
const MOBTN = {
  // lamps that stand for 8, 4, 2, 1 ...: a number made by switching them on
  bits: {
    start: (p) => Array(p.n || 4).fill(0),
    keys: (p) => [...Array(p.n || 4).keys()].map((i) => ["t" + i, String(2 ** ((p.n || 4) - 1 - i))]),
    act: (p, st, d) => (d === "reset" ? st.map(() => 0) : st.map((x, i) => (d === "t" + i ? 1 - x : x))),
    draw(p, st) {
      const n = st.length,
        w = 110 / n,
        on = st.map((x, i) => (x ? 2 ** (n - 1 - i) : 0)).filter(Boolean);
      return {
        svg: st
          .map(
            (x, i) =>
              `<circle class="${x ? "cdgoal" : "cdc cdoff"}" cx="${(5 + w * (i + 0.5)).toFixed(1)}" cy="34" r="${Math.min(12, w / 2 - 2).toFixed(1)}"/><text class="cdlab" data-fit="1" x="${(5 + w * (i + 0.5)).toFixed(1)}" y="62" text-anchor="middle">${2 ** (n - 1 - i)}</text>`,
          )
          .join(""),
        say: on.length
          ? `${on.join(" + ")} = ${bits(st)}. In ones and zeros: ${st.join("")}.`
          : "All the lamps are off: that is 0.",
      };
    },
  },
  // a little robot on a grid: tell it each step, and see the route you gave
  robot: {
    start: (p) => ({ x: (p.from || [0, 0])[0], y: (p.from || [0, 0])[1], way: "" }),
    keys: () => [
      ["up", "↑"],
      ["left", "←"],
      ["right", "→"],
      ["down", "↓"],
    ],
    act(p, st, d) {
      const n = p.size || 5,
        dx = { left: -1, right: 1 }[d] || 0,
        dy = { up: -1, down: 1 }[d] || 0,
        x = st.x + dx,
        y = st.y + dy;
      if (d === "reset") return MOBTN.robot.start(p);
      if (x < 0 || y < 0 || x >= n || y >= n || (p.walls || []).some((w) => w[0] === x && w[1] === y)) return st;
      return { x, y, way: st.way + { left: "←", right: "→", up: "↑", down: "↓" }[d] };
    },
    draw(p, st) {
      const n = p.size || 5,
        c = Math.min(11, 68 / n),
        at = (i) => (60 - (n * c) / 2 + (i + 0.5) * c).toFixed(1),
        oy = (i) => (6 + (i + 0.5) * c).toFixed(1),
        goal = p.goal || [n - 1, n - 1];
      return {
        svg:
          Array.from({ length: n * n }, (_, i) => {
            const x = i % n,
              y = (i / n) | 0,
              wall = (p.walls || []).some((w) => w[0] === x && w[1] === y);
            return `<rect class="${wall ? "cdx" : "cdc cdoff"}" x="${(60 - (n * c) / 2 + x * c + 0.5).toFixed(1)}" y="${(6 + y * c + 0.5).toFixed(1)}" width="${(c - 1).toFixed(1)}" height="${(c - 1).toFixed(1)}"/>`;
          }).join("") +
          `<circle class="cdgoal" cx="${at(goal[0])}" cy="${oy(goal[1])}" r="${(c / 3).toFixed(1)}"/><circle class="cdf" cx="${at(st.x)}" cy="${oy(st.y)}" r="${(c / 2.6).toFixed(1)}"/>`,
        say: `${st.way || "No moves yet."} ${st.way ? `(${[...st.way].length} moves)` : ""}${st.x === goal[0] && st.y === goal[1] ? " You reached the star!" : ""}`,
      };
    },
  },
  // discs on three pegs: the shortest way takes 2 to the power of the discs, less one
  hanoi: {
    start: (p) => ({ n: p.n || 3, k: 0 }),
    keys: () => [
      ["next", "Next move"],
      ["back", "Back"],
      ["more", "More discs"],
      ["fewer", "Fewer discs"],
    ],
    act(p, st, d) {
      const n = Math.max(1, Math.min(8, st.n + (d === "more") - (d === "fewer"))),
        total = 2 ** n - 1;
      return d === "more" || d === "fewer"
        ? { n, k: 0 }
        : { n: st.n, k: Math.max(0, Math.min(total, st.k + (d === "next") - (d === "back"))) };
    },
    draw(p, st) {
      const pegs = [[...Array(st.n).keys()].map((i) => st.n - i), [], []];
      hanoiMoves(st.n)
        .slice(0, st.k)
        .forEach(([a, c]) => pegs[c].push(pegs[a].pop()));
      return {
        svg: pegs
          .map(
            (P, i) =>
              `<path class="cdc" d="M${20 + i * 40} 72V14"/>` +
              P.map((dsc, j) => {
                const w = 5 + dsc * (28 / st.n);
                return `<rect class="cdf" x="${(20 + i * 40 - w / 2).toFixed(1)}" y="${(66 - j * (50 / st.n)).toFixed(1)}" width="${w.toFixed(1)}" height="${Math.min(6, 48 / st.n).toFixed(1)}" rx="1.5"/>`;
              }).join(""),
          )
          .join(""),
        say: `${st.n} discs need at least ${2 ** st.n - 1} moves. You are at move ${st.k}${st.k === 2 ** st.n - 1 ? ": the whole stack has moved." : "."}`,
      };
    },
  },
  // a chess piece on an empty board: every square it could go to (the arrows walk it about)
  board: {
    start: () => ({ pc: "knight", x: 3, y: 4 }),
    keys: () => [
      ["knight", "Knight"],
      ["rook", "Rook"],
      ["bishop", "Bishop"],
      ["queen", "Queen"],
      ["king", "King"],
      ["up", "↑"],
      ["left", "←"],
      ["right", "→"],
      ["down", "↓"],
    ],
    act(p, st, d) {
      if (["knight", "rook", "bishop", "queen", "king"].includes(d)) return { ...st, pc: d };
      const x = st.x + ({ left: -1, right: 1 }[d] || 0),
        y = st.y + ({ up: -1, down: 1 }[d] || 0);
      return x < 0 || y < 0 || x > 7 || y > 7 ? st : { ...st, x, y };
    },
    draw(p, st) {
      const steps = {
          knight: [
            [1, 2],
            [2, 1],
            [-1, 2],
            [-2, 1],
            [1, -2],
            [2, -1],
            [-1, -2],
            [-2, -1],
          ],
          king: [
            [1, 0],
            [-1, 0],
            [0, 1],
            [0, -1],
            [1, 1],
            [1, -1],
            [-1, 1],
            [-1, -1],
          ],
        },
        rays = {
          rook: [
            [1, 0],
            [-1, 0],
            [0, 1],
            [0, -1],
          ],
          bishop: [
            [1, 1],
            [1, -1],
            [-1, 1],
            [-1, -1],
          ],
        },
        hit = [];
      rays.queen = [...rays.rook, ...rays.bishop];
      const dirs = steps[st.pc];
      if (dirs)
        dirs.forEach(
          ([a, b]) => st.x + a >= 0 && st.x + a < 8 && st.y + b >= 0 && st.y + b < 8 && hit.push([st.x + a, st.y + b]),
        );
      else
        rays[st.pc].forEach(([a, b]) => {
          for (let k = 1; st.x + a * k >= 0 && st.x + a * k < 8 && st.y + b * k >= 0 && st.y + b * k < 8; k++)
            hit.push([st.x + a * k, st.y + b * k]);
        });
      const c = 8.5,
        at = (i) => (8 + i * c).toFixed(1);
      return {
        svg:
          Array.from(
            { length: 64 },
            (_, i) =>
              `<rect class="${(i + ((i / 8) | 0)) % 2 ? "cdc cdoff" : "cdc"}" x="${at(i % 8)}" y="${(6 + ((i / 8) | 0) * c).toFixed(1)}" width="${c}" height="${c}"/>`,
          ).join("") +
          hit
            .map(
              ([x, y]) =>
                `<circle class="cdgoal" cx="${(+at(x) + c / 2).toFixed(1)}" cy="${(6 + y * c + c / 2).toFixed(1)}" r="2.2"/>`,
            )
            .join("") +
          `<circle class="cdf" cx="${(+at(st.x) + c / 2).toFixed(1)}" cy="${(6 + st.y * c + c / 2).toFixed(1)}" r="3.6"/>`,
        say: `A ${st.pc} here, on an empty board, can go to ${hit.length} squares (the dots).`,
      };
    },
  },
  // a grid the child paints square by square with a few brushes (and optionally a mirror), with a tally and an undo
  paint: {
    start: () => ({ b: 0, cells: {}, h: [] }),
    keys: (p) => [...p.brushes.map(([lab], i) => ["b" + i, lab]), ["undo", "Undo"]],
    act(p, st, d) {
      if (d === "undo") return st.h.length ? { b: st.b, cells: st.h.at(-1), h: st.h.slice(0, -1) } : st;
      if (d[0] === "b") return { ...st, b: +d.slice(1) };
      const [x, y] = d.slice(1).split(",").map(Number),
        cells = { ...st.cells },
        put = (cx) => (cells[cx + "," + y] === st.b ? delete cells[cx + "," + y] : (cells[cx + "," + y] = st.b));
      put(x);
      if (p.mirror && p.size[0] - 1 - x !== x) put(p.size[0] - 1 - x);
      return { b: st.b, cells, h: [...st.h, st.cells].slice(-40) };
    },
    draw(p, st) {
      const [cols, rows] = p.size,
        c = Math.min(110 / cols, 68 / rows),
        x0 = 60 - (cols * c) / 2,
        n = p.brushes.map((_, i) => Object.values(st.cells).filter((b) => b === i).length);
      return {
        svg:
          Array.from({ length: cols * rows }, (_, i) => {
            const x = i % cols,
              y = (i / cols) | 0,
              b = st.cells[x + "," + y];
            return `<rect class="${b === undefined ? "cdc cdoff" : p.brushes[b][1]}" data-act="mogo" data-do="c${x},${y}" x="${(x0 + x * c).toFixed(1)}" y="${(6 + y * c).toFixed(1)}" width="${c.toFixed(1)}" height="${c.toFixed(1)}"/>`;
          }).join("") + (p.mirror ? `<path class="cdthread" d="M60 4V${(8 + rows * c).toFixed(1)}"/>` : ""),
        say: `${p.brushes.map(([lab], i) => `${lab}: ${n[i]} square${n[i] === 1 ? "" : "s"}${p.cell ? ` = ${(n[i] * p.cell).toLocaleString("en-IN")} ${p.unit || ""}` : ""}`).join(" · ")}. Brush now: ${p.brushes[st.b][0]}.`,
      };
    },
  },
  // a bowl of dots with some coloured: a small scoop can miss the true share, a big one gets close
  scoop: {
    start: () => [],
    keys: (p) => [...(p.sizes || [5, 20, 50]).map((n) => ["s" + n, "Scoop " + n]), ["reset", "Clear"]],
    act(p, st, d) {
      const share = Math.round((p.share ?? 0.3) * 100),
        n = +d.slice(1),
        pool = Array.from({ length: 100 }, (_, i) => i < share);
      if (d === "reset") return [];
      for (let i = 99; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [pool[i], pool[j]] = [pool[j], pool[i]];
      }
      return [...st, [n, Math.round((pool.slice(0, n).filter(Boolean).length / n) * 100)]].slice(-24);
    },
    draw(p, st) {
      const share = Math.round((p.share ?? 0.3) * 100),
        sizes = p.sizes || [5, 20, 50];
      return {
        svg:
          Array.from(
            { length: 100 },
            (_, i) =>
              `<circle class="${i < share ? "cdgoal" : "cdc cdoff"}" cx="${(36 + (i % 10) * 3.4).toFixed(1)}" cy="${(6 + ((i / 10) | 0) * 3.4).toFixed(1)}" r="1.3"/>`,
          ).join("") +
          `<path class="cdthread" d="M5 62H115"/><path class="cdc" d="M${5 + share * 1.1} 54V70"/>` +
          st
            .map(
              ([n, pc], i) =>
                `<circle class="cdf" cx="${(5 + pc * 1.1).toFixed(1)}" cy="${(n === sizes[0] ? 58 : n === sizes[1] ? 62 : 66) + (i % 2 ? 0.8 : -0.8)}" r="${(1.4 + n / 30).toFixed(1)}"/>`,
            )
            .join(""),
        say: st.length
          ? `Last scoop of ${st.at(-1)[0]}: ${st.at(-1)[1]}% coloured. The true share is ${share}% (the line). Small scoops scatter more.`
          : `${share}% of the bowl is coloured, but you cannot see that yet. Take a scoop.`,
      };
    },
  },
};
const MOKEPT = new WeakMap(),
  MOLAST = new WeakMap();
const motionVals = (el) =>
  Object.fromEntries([...el.querySelectorAll("input[type=range]")].map((r) => [r.name, +(+r.value).toFixed(2)]));
// the picture and the sentence under it, for the sliders as they stand now
function motionPaint(el) {
  const p = JSON.parse(el.dataset.p),
    d = MOSIM[p.k].draw(p, motionVals(el), el);
  el.querySelector("svg").innerHTML = d.svg;
  el.querySelector("svg").setCurrentTime(0);
  el.querySelector(".mosay").textContent = d.say;
  codeFitText(el);
  el.querySelector("svg").setCurrentTime(0); // animations that run once start from the beginning each time
}
const motionKind = (k) => MOSIM[k] || MOBTN[k] || k === "count" || k === "toss";
function motionSim(p, says) {
  if (p.k === "count") return motionCount(p);
  if (p.k === "toss") return motionToss(p);
  if (MOBTN[p.k]) return motionButtons(p, says);
  const M = MOSIM[p.k],
    sl = M.sliders(p),
    rows = sl
      .map(
        ([n, lab, [lo, hi, st, step], u]) =>
          `<label class="morow"><span>${esc(lab)}</span><input type="range" name="${n}" min="${lo}" max="${hi}" step="${step || (Number.isInteger(lo) && Number.isInteger(hi) ? 1 : (hi - lo) / 40)}" value="${st}"><b>${st}${u}</b></label>`,
      )
      .join("");
  return `<div class="mosim" data-p="${esc(JSON.stringify(p))}"><svg class="cdsvg" viewBox="-2 -2 ${(p.w || 120) + 4} ${(p.h || 80) + 4}" role="img" aria-label="${esc(says || "")}"></svg>${rows}<p class="mosay" aria-live="polite"></p>${
    M.btns
      ? `<div class="row">${M.btns(p)
          .map(([d, lab]) => `<button class="btn soft sm" data-act="mopress" data-do="${d}">${esc(lab)}</button>`)
          .join("")}</div>`
      : ""
  }${M.keep ? `<button class="btn soft sm" data-act="mokeep">Keep this path to compare</button>` : ""}</div>`;
}
function motionButtons(p, says) {
  const M = MOBTN[p.k];
  return `<div class="mosim mobtn" data-p="${esc(JSON.stringify(p))}" data-s="${esc(JSON.stringify(M.start(p)))}"><svg class="cdsvg" viewBox="-2 -2 ${(p.w || 120) + 4} ${(p.h || 80) + 4}" role="img" aria-label="${esc(says || "")}"></svg><div class="row">${[
    ...M.keys(p),
    ["reset", "Start again"],
  ]
    .filter(([d], i, L) => L.findIndex((x) => x[0] === d) === i)
    .map(([d, lab]) => `<button class="btn soft sm" data-act="mogo" data-do="${d}">${esc(lab)}</button>`)
    .join("")}</div><p class="mosay" aria-live="polite"></p></div>`;
}
function motionButtonsPaint(el) {
  const p = JSON.parse(el.dataset.p),
    d = MOBTN[p.k].draw(p, JSON.parse(el.dataset.s));
  el.querySelector("svg").innerHTML = d.svg;
  el.querySelector("svg").setCurrentTime(0);
  el.querySelector(".mosay").textContent = d.say;
  codeFitText(el);
  el.querySelector("svg").setCurrentTime(0);
}
// a chance machine: toss once or many times and watch the share settle. p.sides names the two outcomes, p.odds is their weights
function motionToss(p) {
  return `<div class="mosim mototss" data-p="${esc(JSON.stringify(p))}" data-r=""><p class="sm">${esc(p.pick || "")}</p><div class="row chips mores"></div><div class="row"><button class="btn soft sm" data-act="motoss" data-n="1">Toss once</button><button class="btn soft sm" data-act="motoss" data-n="100">Toss 100</button><button class="btn soft sm" data-act="motoss" data-n="0">Start again</button></div><p class="mosay" aria-live="polite">Nothing tossed yet.</p></div>`;
}
function motionTossShow(el) {
  const p = JSON.parse(el.dataset.p),
    r = [...el.dataset.r],
    n = r.length,
    a = r.filter((x) => x === "0").length;
  let run = 0,
    best = 0;
  r.forEach((x, i) => {
    run = i && x === r[i - 1] ? run + 1 : 1;
    best = Math.max(best, run);
  });
  el.querySelector(".mores").innerHTML = r
    .slice(-60)
    .map((x) => `<span class="chip">${esc(p.sides[+x][0])}</span>`)
    .join("");
  el.querySelector(".mosay").textContent = n
    ? `${n} tosses: ${p.sides[0]} ${a} (${Math.round((a / n) * 100)}%), ${p.sides[1]} ${n - a} (${Math.round(((n - a) / n) * 100)}%). Longest run in a row: ${best}.`
    : "Nothing tossed yet.";
}
// things to count: tap one to cross it off
function motionCount(p) {
  return `<div class="mosim mocount"><p class="sm">${esc(p.pick || "")}</p><div class="row chips">${Array.from({ length: p.total }, () => `<button class="chip" data-act="mocross" aria-pressed="false">${esc(p.items)}</button>`).join("")}</div><p class="mosay" aria-live="polite">Crossed off: 0 of ${p.total}</p></div>`;
}
// after a screen is drawn: paint every slider picture once
function motionStart(root) {
  root.querySelectorAll(".mosim[data-p]:not(.mototss, .mobtn)").forEach(motionPaint);
  root.querySelectorAll(".mobtn").forEach(motionButtonsPaint);
}
function motionInput(e) {
  const el = e.target.closest?.(".mosim[data-p]");
  if (!el || e.target.type !== "range") return;
  const p = JSON.parse(el.dataset.p),
    u = MOSIM[p.k].sliders(p).find((s) => s[0] === e.target.name)[3];
  e.target.nextElementSibling.textContent = +(+e.target.value).toFixed(2) + u;
  motionPaint(el);
}
Object.assign(ACT, {
  mogo(b) {
    const el = b.closest(".mobtn"),
      p = JSON.parse(el.dataset.p),
      M = MOBTN[p.k];
    el.dataset.s = JSON.stringify(
      b.dataset.do === "reset" && !M.keys(p).some(([d]) => d === "reset")
        ? M.start(p)
        : M.act(p, JSON.parse(el.dataset.s), b.dataset.do),
    );
    sfx("tap");
    motionButtonsPaint(el);
  },
  motoss(b) {
    const el = b.closest(".mototss"),
      p = JSON.parse(el.dataset.p),
      n = +b.dataset.n,
      w = (p.odds || [1, 1])[0] / (p.odds || [1, 1]).reduce((x, y) => x + y, 0);
    el.dataset.r = n
      ? (el.dataset.r + Array.from({ length: n }, () => (Math.random() < w ? "0" : "1")).join("")).slice(-400)
      : "";
    sfx("tap");
    motionTossShow(el);
  },
  mokeep(b) {
    const el = b.closest(".mosim"),
      kept = MOKEPT.get(el) || [];
    MOKEPT.set(el, [...kept, MOLAST.get(el)].slice(-4));
    sfx("flip");
    motionPaint(el);
  },
  mocross(b) {
    const el = b.closest(".mocount"),
      on = b.getAttribute("aria-pressed") !== "true";
    b.setAttribute("aria-pressed", on);
    sfx("tap");
    el.querySelector(".mosay").textContent =
      `Crossed off: ${el.querySelectorAll('[aria-pressed="true"]').length} of ${el.querySelectorAll(".chip").length}`;
  },
});
