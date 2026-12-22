/* More moving pictures for journeys (forces, machines, space, earth, football, cricket): a runner and its speed graph,
   two trolleys that collide, Newton's cannon and orbits, meshing gears, a real crank, India's drift north, the monsoon
   through the year, a football to turn and count, the swing of a cricket ball, a wagon wheel and a coin machine.
   They plug into MOSIM / MOBTN (12-motion.js); a button under a MOSIM picture is listed in `btns` and handled by `press`.
   Every drawing is a simple picture of something more complicated, and says so where it matters. */
const SIMST = new WeakMap(),
  SIMDEG = Math.PI / 180,
  SIMMU = 398600, // Earth: gravity's pull as km³ per s²
  SIMEARTH = 6371; // km
const simFix = (n, d = 1) => (+n.toFixed(d)).toLocaleString("en-IN");
const simStep = (x) => Math.min(1, Math.max(0, x));
const simSmooth = (x) => {
  const t = simStep(x);
  return t * t * (3 - 2 * t);
};
// time as words: seconds, minutes, or hours and minutes
function simTime(s) {
  if (s < 90) return `${Math.round(s)} s`;
  if (s < 5400) return `${Math.round(s / 60)} min`;
  return `${Math.floor(s / 3600)} h ${Math.round((s % 3600) / 60)} min`;
}
// a path through points [x, y] in the picture
const simLine = (pts) => `M${pts.map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join("L")}`;
// points of a path for animateMotion, one every equal bit of time
const simValues = (pts) => pts.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(";");
const simClip = (inner, w, h) =>
  `<svg x="-2" y="-2" width="${w + 4}" height="${h + 4}" overflow="hidden"><g transform="translate(2 2)">${inner}</g></svg>`;
// the keys of a picture with a "Keep this path" button: the paths kept so far, drawn dotted
const simKept = (el) =>
  (MOKEPT.get(el) || []).map((q) => `<path class="cdthread" stroke-dasharray="1 2" d="${simLine(q)}"/>`).join("");

// Newton's cannon and orbits: a ball fired sideways from p.height km up (400 km unless the child moves it), drawn from
// gravity's pull alone (no air, no spin of the Earth). Steps are small and grow with the speed (Runge-Kutta).
function simOrbit(speed, height) {
  const r0 = SIMEARTH + height,
    E = (speed * speed) / 2 - SIMMU / r0,
    T = E < 0 ? 2 * Math.PI * Math.sqrt((-SIMMU / (2 * E)) ** 3 / SIMMU) : 0,
    pull = ([x, y]) => {
      const r = Math.hypot(x, y);
      return [(-SIMMU * x) / r ** 3, (-SIMMU * y) / r ** 3];
    },
    rec = [[0, 0, r0]];
  let s = [0, r0, speed, 0],
    t = 0,
    landed = false;
  const f = ([x, y, vx, vy]) => {
    const [ax, ay] = pull([x, y]);
    return [vx, vy, ax, ay];
  };
  const add = (a, b, k) => a.map((q, i) => q + b[i] * k);
  for (let n = 0; n < 4000; n++) {
    const dt = (0.03 * Math.hypot(s[0], s[1])) / Math.max(0.5, Math.hypot(s[2], s[3])),
      k1 = f(s),
      k2 = f(add(s, k1, dt / 2)),
      k3 = f(add(s, k2, dt / 2)),
      k4 = f(add(s, k3, dt));
    s = s.map((q, i) => q + (dt / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
    t += dt;
    const r = Math.hypot(s[0], s[1]);
    rec.push([t, s[0], s[1]]);
    if (r <= SIMEARTH) {
      landed = true;
      break;
    }
    if ((E < 0 && t >= T) || r > 3 * r0) break;
  }
  if (landed) {
    // the last step went into the ground: slide the point back to the surface
    const [t0, x0, y0] = rec.at(-2),
      [t1, x1, y1] = rec.at(-1);
    let lo = 0,
      hi = 1;
    for (let i = 0; i < 24; i++) {
      const u = (lo + hi) / 2;
      Math.hypot(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u) > SIMEARTH ? (lo = u) : (hi = u);
    }
    rec[rec.length - 1] = [t0 + (t1 - t0) * lo, x0 + (x1 - x0) * lo, y0 + (y1 - y0) * lo];
  }
  const end = rec.at(-1)[0],
    pts = Array.from({ length: 160 }, (_, i) => {
      const at = (end * i) / 159,
        j = Math.max(
          1,
          rec.findIndex((q) => q[0] >= at),
        ),
        [t0, x0, y0] = rec[j - 1],
        [t1, x1, y1] = rec[j],
        u = t1 > t0 ? Math.min(1, (at - t0) / (t1 - t0)) : 0;
      return [x0 + (x1 - x0) * u, y0 + (y1 - y0) * u];
    }),
    [lx, ly] = rec.at(-1).slice(1),
    turn = Math.atan2(lx, ly),
    far = SIMEARTH * (turn < 0 ? turn + 2 * Math.PI : turn);
  return {
    r0,
    pts,
    end,
    landed,
    far,
    T,
    bound: E < 0,
    circle: Math.sqrt(SIMMU / r0),
    escape: Math.sqrt((2 * SIMMU) / r0),
  };
}
// a gear drawn from its teeth: n teeth of module 3 on a circle, tooth number 0 pointing at angle `phase`
function simGear(n, cx, cy, phase) {
  const r = n * 1.5,
    p = (2 * Math.PI) / n,
    at = (rad, a) => `${(cx + rad * Math.cos(a)).toFixed(1)} ${(cy + rad * Math.sin(a)).toFixed(1)}`;
  return `M${Array.from({ length: n }, (_, k) => {
    const a = phase + k * p;
    return [
      at(r - 1.7, a - 0.27 * p),
      at(r + 1.3, a - 0.15 * p),
      at(r + 1.3, a + 0.15 * p),
      at(r - 1.7, a + 0.27 * p),
    ].join("L");
  }).join("L")}Z`;
}
// the truncated icosahedron, the classic football: 60 corners, 90 edges, 12 pentagons and 20 hexagons
function simBall() {
  const g = (1 + Math.sqrt(5)) / 2,
    dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]),
    V = [];
  [
    [0, 1, 3 * g],
    [1, 2 + g, 2 * g],
    [g, 2, 2 * g + 1],
  ].forEach(([a, b, c]) =>
    [1, -1].forEach((sa) =>
      [1, -1].forEach((sb) =>
        [1, -1].forEach((sc) => {
          const q = [a * sa, b * sb, c * sc];
          [q, [q[1], q[2], q[0]], [q[2], q[0], q[1]]].forEach((u) => V.some((w) => dist(u, w) < 1e-6) || V.push(u));
        }),
      ),
    ),
  );
  const E = [];
  V.forEach((a, i) => V.forEach((b, j) => i < j && Math.abs(dist(a, b) - 2) < 1e-6 && E.push([i, j])));
  const cyc = ([a, b, c]) => [
      [a, b, c],
      [b, c, a],
      [c, a, b],
    ],
    centres = [
      ...[1, -1].flatMap((s) => [1, -1].flatMap((t) => cyc([0, s, t * g]))),
      ...[1, -1].flatMap((s) => [1, -1].flatMap((t) => cyc([0, s * g, t / g]))),
      ...[1, -1].flatMap((s) => [1, -1].flatMap((t) => [1, -1].map((u) => [s, t, u]))),
    ],
    F = centres
      .filter((c) => c[0] !== 0 || c[1] !== 0 || c[2] !== 0)
      .map((c) => {
        const L = Math.hypot(...c),
          n = c.map((x) => x / L),
          top = Math.max(...V.map((v) => v[0] * n[0] + v[1] * n[1] + v[2] * n[2])),
          ids = V.map((v, i) => i).filter((i) => V[i][0] * n[0] + V[i][1] * n[1] + V[i][2] * n[2] > top - 1e-6),
          // two directions across the face, to put its corners in order round it
          u = Math.abs(n[0]) < 0.9 ? [1, 0, 0] : [0, 1, 0],
          w1 = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]],
          w2 = [n[1] * w1[2] - n[2] * w1[1], n[2] * w1[0] - n[0] * w1[2], n[0] * w1[1] - n[1] * w1[0]],
          ang = (i) =>
            Math.atan2(
              V[i][0] * w2[0] + V[i][1] * w2[1] + V[i][2] * w2[2],
              V[i][0] * w1[0] + V[i][1] * w1[1] + V[i][2] * w1[2],
            );
        return { n, ids: ids.sort((a, b) => ang(a) - ang(b)) };
      });
  // which panels touch each edge and each corner: a bit of the ball shows when one of them faces us
  const EF = E.map(() => []),
    VF = V.map(() => []);
  F.forEach((f, fi) =>
    f.ids.forEach((a, k) => {
      const b = f.ids[(k + 1) % f.ids.length];
      EF[E.findIndex(([i, j]) => (i === a && j === b) || (i === b && j === a))].push(fi);
      VF[a].push(fi);
    }),
  );
  return { V, E, F, EF, VF };
}
let SIMBALL;
// the turning ball as the picture sees it: yaw about the up line, then pitch (tip), looking from the front
const simTurn = ([x, y, z], yaw, pitch) => {
  const x1 = x * Math.cos(yaw) + z * Math.sin(yaw),
    z1 = -x * Math.sin(yaw) + z * Math.cos(yaw);
  return [x1, y * Math.cos(pitch) - z1 * Math.sin(pitch), y * Math.sin(pitch) + z1 * Math.cos(pitch)];
};
const SIMFIELD = ["Straight", "Cover", "Point", "Gully", "Behind", "Fine leg", "Square leg", "Mid-wicket"],
  SIMFIELDSAY = [
    "straight, past the bowler (mid-off and mid-on)",
    "through the covers",
    "point, square on the off side",
    "gully and third man",
    "straight behind (wicketkeeper and slips)",
    "fine leg",
    "square leg",
    "mid-wicket",
  ],
  SIMMONTH = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
  ],
  // the monsoon wind (below 0: from the north-east, above 0: from the south-west) and the rain belt's latitude, by month
  SIMWIND = [-0.8, -0.6, -0.2, 0.1, 0.3, 0.8, 1, 1, 0.8, 0.1, -0.5, -0.8],
  SIMRAIN = [-5, -3, 0, 5, 10, 18, 22, 22, 17, 10, 3, -3];

Object.assign(MOSIM, {
  // a runner on a track and the distance-time line that its speed draws
  runplot: {
    sliders: (p) => [["v", "Speed of the runner", p.speed || [1, 12, 4, 0.5], " m/s"]],
    keep: true,
    draw(p, v, el) {
      const s = v.v,
        calm = motionCalm(),
        full = Math.min(1, (25 * s) / 100), // how much of the track the 25 seconds on the graph cover
        tEnd = Math.min(1, 4 / s), // the share of the 25 seconds at which the runner reaches the end of the track
        gx = (t) => 22 + (t / 25) * 90,
        gy = (d) => 74 - (d / 100) * 38,
        line = [
          [gx(0), gy(0)],
          [gx(Math.min(25, 100 / s)), gy(Math.min(100, 25 * s))],
        ],
        dot = (cls, path, to, end) =>
          `<circle class="${cls}" cx="${calm ? end[0] : 0}" cy="${calm ? end[1] : 0}" r="3">${calm ? "" : `<animateMotion path="${path}" dur="6.25s" repeatCount="indefinite" calcMode="linear" keyPoints="0;${to};${to}" keyTimes="0;${tEnd};1"/>`}</circle>`;
      MOLAST.set(el, line);
      return {
        svg: `<path class="cdc" d="M8 6H112V18H8Z"/>${dot("cdgoal", "M8 12H112", full, [8 + full * 104, 12])}<text class="cdlab" data-fit="1" x="8" y="31" text-anchor="start">0 m</text><text class="cdlab" data-fit="1" x="112" y="31" text-anchor="end">100 m</text><path class="cdthread" d="M22 36V74H112"/><path class="cdc cdoff" d="M22 36H112"/>${simKept(el)}<path class="cdpath" d="${simLine(line)}"/>${dot("cdf", simLine(line), 1, line[1])}<text class="cdlab" data-fit="1" x="20" y="40" text-anchor="end">100 m</text><text class="cdlab" data-fit="1" x="112" y="82" text-anchor="end">25 s</text>`,
        say: `${s} m/s is ${simFix(s * 3.6)} km/h: ${simFix(s * 10)} m in 10 s, and 100 m in ${simFix(100 / s)} s. The steeper the line, the faster the runner. The picture plays 25 seconds in about 6.`,
      };
    },
  },
  // two hard trolleys on a track: press Go, then see their speeds afterwards and mass × speed before and after
  bump: {
    sliders: () => [
      ["ma", "Mass of A (yellow)", [1, 10, 3], " kg"],
      ["va", "Speed of A", [1, 10, 4], " m/s"],
      ["mb", "Mass of B (blue)", [1, 10, 1], " kg"],
      ["vb", "Speed of B", [0, 10, 0], " m/s"],
    ],
    btns: () => [["go", "Go"]],
    press: (el) => SIMST.set(el, { go: true }),
    draw(p, v, el) {
      const { ma, va, mb, vb } = v,
        hit = va > vb,
        go = SIMST.get(el)?.go && hit,
        k = 14, // picture units a second for each m/s
        wa = 6 + 1.4 * ma,
        wb = 6 + 1.4 * mb,
        xa = 6,
        xb = 70,
        ua = ((ma - mb) * va + 2 * mb * vb) / (ma + mb),
        ub = ((mb - ma) * vb + 2 * ma * va) / (ma + mb),
        t1 = hit ? (xb - xa - wa) / (k * (va - vb)) : 1,
        pa = xa + k * va * t1,
        pb = xb + k * vb * t1,
        t2 = Math.min(1.6, ua < 0 ? (pa - 2) / (k * -ua) : 9, ub > 0 ? (118 - wb - pb) / (k * ub) : 9),
        ea = Math.max(2, pa + k * ua * t2),
        eb = Math.min(118 - wb, pb + k * ub * t2),
        rect = (cls, w, from, mid, to) =>
          `<rect class="${cls}" x="${go && motionCalm() ? to : from}" y="21" width="${w}" height="12" rx="2">${go && !motionCalm() ? `<animate attributeName="x" values="${from};${mid};${to}" keyTimes="0;${(t1 / (t1 + t2)).toFixed(3)};1" dur="${(t1 + t2).toFixed(2)}s" fill="freeze"/>` : ""}</rect>`,
        before = `A: ${ma} × ${va} = ${ma * va}. B: ${mb} × ${vb} = ${mb * vb}. Total before: ${ma * va + mb * vb}.`;
      SIMST.delete(el);
      return {
        svg: `<path class="cdthread" d="M2 33H118"/>${rect("cdgoal", wa, xa, pa, ea)}${rect("cdf", wb, xb, pb, eb)}<path class="cdgoal" d="M6 45H12V51H6Z"/><text class="cdlab" data-fit="1" x="15" y="51" text-anchor="start">A ${ma} kg</text><path class="cdf" d="M64 45H70V51H64Z"/><text class="cdlab" data-fit="1" x="73" y="51" text-anchor="start">B ${mb} kg</text>`,
        say: !hit
          ? `${before} A is not faster than B, so A never catches up. Make A faster, or B slower.`
          : go
            ? `After the hit: A goes at ${simFix(ua, 2)} m/s, B at ${simFix(ub, 2)} m/s (a minus sign means backwards). A: ${ma} × ${simFix(ua, 2)} = ${simFix(ma * ua, 2)}. B: ${mb} × ${simFix(ub, 2)} = ${simFix(mb * ub, 2)}. Total after: ${simFix(ma * ua + mb * ub, 2)}. Before it was ${ma * va + mb * vb}.`
            : `${before} Press Go.`,
      };
    },
  },
  // Newton's cannon: the ball is fired sideways; faster and it lands farther, until it goes right round and passes the cannon
  fall: {
    sliders: (p) => [
      ["v", "Launch speed", p.speed || [0, 12, 5, 0.1], " km/s"],
      ...(p.height ? [["h", "Height of the launch", p.height, " km"]] : []),
    ],
    keep: true,
    draw(p, v, el) {
      const o = simOrbit(v.v, v.h || 400),
        k = 32 / o.r0,
        at = ([x, y]) => [60 + x * k, 46 - y * k],
        pts = o.pts.map(at),
        calm = motionCalm(),
        dur = Math.min(10, Math.max(3, o.end / 450)),
        near = Math.abs(v.v - o.circle) < 0.15;
      MOLAST.set(el, pts);
      const ball = `<circle class="cdgoal" cx="${calm ? pts.at(-1)[0] : 0}" cy="${calm ? pts.at(-1)[1] : 0}" r="2">${calm ? "" : `<animateMotion dur="${dur.toFixed(1)}s" repeatCount="indefinite" calcMode="linear" values="${simValues(pts)}"/>`}</circle>`,
        top = 46 - 32;
      return {
        svg: `<circle class="cdc cdoff" cx="60" cy="46" r="${(SIMEARTH * k).toFixed(1)}"/>${p.mountain ? `<path class="cdarrow" d="M60 ${(46 - SIMEARTH * k).toFixed(1)}V${top}M60 ${top}H66"/>` : `<circle class="cdx" cx="60" cy="${top}" r="1.6"/>`}${simClip(`${simKept(el)}<path class="cdpath" d="${simLine(pts)}"/>${ball}`, 120, 84)}<text class="cdlab" data-fit="1" x="84" y="${top - 2}" text-anchor="middle">${p.mountain ? "cannon" : "launch"}</text>`,
        say: o.landed
          ? `${v.v} km/s: ${o.far < 5 ? "it falls straight back down" : `it lands ${simFix(o.far, 0)} km round the Earth from the cannon`}, after ${simTime(o.end)}.`
          : o.bound
            ? `${v.v} km/s: it never reaches the ground. It goes right round the Earth and back past the cannon, an ${near ? "almost perfect circle" : "oval"}, in ${simTime(o.T)}.${o.T > 85000 && o.T < 88000 ? " That is about a day, so it stays over one place: India's INSAT and GSAT satellites sit about this high." : ""}`
            : `${v.v} km/s is fast enough to leave the Earth for good: it never comes back.`,
      };
    },
  },
  // meshing gears in a row: the teeth really fit, and a slider changes the teeth of the middle one
  gears: {
    sliders: (p) => [["n", "Teeth on the middle gear", p.middle || [6, 16, 8], ""]],
    draw(p, v) {
      const [na, nc] = p.ends || [12, 6],
        nb = v.n,
        ra = na * 1.5,
        rb = nb * 1.5,
        rc = nc * 1.5,
        x0 = 60 - (ra + rb + rc),
        ax = x0 + ra,
        bx = ax + ra + rb,
        cx = bx + rb + rc,
        // a gap of the next gear faces each tooth: half a tooth's turn
        pb = Math.PI + Math.PI / nb,
        pc = nb % 2 ? Math.PI + Math.PI / nc : Math.PI,
        spin = (d, n, dir) =>
          motionCalm()
            ? ""
            : `<animateTransform attributeName="transform" type="rotate" from="0 ${d} 35" to="${dir * 360} ${d} 35" dur="${((8 * n) / na).toFixed(2)}s" repeatCount="indefinite"/>`,
        gear = (n, x, ph, cls, dir) =>
          `<path class="${cls}" d="${simGear(n, x, 35, ph)}">${spin(x, n, dir)}</path><circle class="cdx" cx="${x.toFixed(1)}" cy="35" r="1.4"/>`;
      return {
        svg: `${gear(na, ax, 0, "cdgoal", 1)}${gear(nb, bx, pb, "cdf", -1)}${gear(nc, cx, pc, "cdgoal", 1)}`,
        say: `Teeth ${na}, ${nb}, ${nc}. While the biggest gear (${na}) goes round once, the middle one goes round ${simFix(na / nb, 2)} times and the last one ${simFix(na / nc, 2)} times. Each gear turns the opposite way to its neighbour. Fewer teeth, quicker turn.`,
      };
    },
  },
  // a real crank: the rod joins the piston to a pin on the wheel, so the piston and the wheel move together
  crank: {
    sliders: () => [
      ["spd", "Turns in 10 seconds (0 stops it)", [0, 20, 4], ""],
      ["ang", "Turn the wheel yourself", [0, 360, 0, 5], "°"],
    ],
    draw(p, v) {
      const r = 11,
        L = 36,
        cx = 20,
        cy = 38,
        at = (a) => {
          const px = cx + r * Math.cos(a),
            py = cy - r * Math.sin(a);
          return [px, py, px + Math.sqrt(L * L - (py - cy) ** 2)];
        },
        run = v.spd > 0 && !motionCalm(),
        [px, py, pistonX] = at(v.ang * SIMDEG),
        frames = Array.from({ length: 73 }, (_, i) => at((i / 72) * 2 * Math.PI)),
        an = (attr, i) =>
          run
            ? `<animate attributeName="${attr}" values="${frames.map((f) => f[i].toFixed(1)).join(";")}" dur="${(10 / v.spd).toFixed(2)}s" repeatCount="indefinite"/>`
            : "",
        near = at(Math.PI)[2],
        out = at(0)[2] - near;
      return {
        svg: `<circle class="cdc" cx="${cx}" cy="${cy}" r="16"/><path class="cdthread" d="M42 28H118M42 48H118M118 28V48"/><rect class="cdf" x="${pistonX.toFixed(1)}" y="30" width="10" height="16">${an("x", 2)}</rect><line class="cdarrow cdfine" x1="${cx}" y1="${cy}" x2="${px.toFixed(1)}" y2="${py.toFixed(1)}">${an("x2", 0)}${an("y2", 1)}</line><line class="cdarrow" x1="${px.toFixed(1)}" y1="${py.toFixed(1)}" x2="${pistonX.toFixed(1)}" y2="${cy}">${an("x1", 0)}${an("y1", 1)}${an("x2", 2)}</line><circle class="cdx" cx="${cx}" cy="${cy}" r="2"/><circle class="cdgoal" cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="2.8">${an("cx", 0)}${an("cy", 1)}</circle><circle class="cdgoal" cx="${pistonX.toFixed(1)}" cy="${cy}" r="2.2">${an("cx", 2)}</circle><text class="cdlab" data-fit="1" x="${cx}" y="66" text-anchor="middle">wheel</text><text class="cdlab" data-fit="1" x="80" y="66" text-anchor="middle">piston in its cylinder</text>`,
        say: run
          ? "For each turn of the wheel the piston goes out and back once, and the rod swings as it goes. Set the first slider to 0 to stop it."
          : `Wheel turned ${v.ang}°: the piston is ${Math.round(((pistonX - near) / out) * 100)}% of the way out. Turn the wheel a full 360° and watch the piston go out and back.`,
      };
    },
  },
  // India's journey north: the map at a time, a million years ago (a simple picture; the shapes and speeds are rough)
  plates: {
    sliders: () => [["ago", "Million years ago", [0, 100, 100, 5], ""]],
    draw(p, v) {
      const ago = v.ago,
        go = simStep((100 - ago) / 50), // 100 to 50 million years ago: the journey
        rise = simStep((50 - ago) / 50), // after the meeting: the Himalaya
        dy = -go * 21,
        india = "M30 46L50 44L56 50L44 70L36 60Z",
        himalaya = Array.from(
          { length: 4 },
          (_, i) => `M${36 + i * 6} 25L${39 + i * 6} ${(25 - rise * 9).toFixed(1)}L${42 + i * 6} 25Z`,
        ).join("");
      return {
        svg: `<path class="cdc" d="M0 0H120V25L100 26L80 24L60 25L30 23L0 25Z"/><path class="cdc cdoff" d="M0 62C6 56 18 54 26 60C24 70 14 74 4 72Z"/><path class="cdc cdoff" d="M0 80V74H120V80Z"/><path class="cdf" d="${india}" transform="translate(${(go * 8).toFixed(1)} ${dy.toFixed(1)})"/>${rise > 0 ? `<path class="cdx" d="${himalaya}"/>` : ""}<text class="cdlab" data-fit="1" x="60" y="12" text-anchor="middle">Asia</text><text class="cdlab" data-fit="1" x="16" y="68" text-anchor="middle">Madagascar</text><text class="cdlab" data-fit="1" x="90" y="79" text-anchor="middle">Antarctica</text><text class="cdlab" data-fit="1" x="74" y="${(58 + dy).toFixed(1)}" text-anchor="middle">India</text>`,
        say:
          ago >= 95
            ? `${ago} million years ago: India sits in the far south, beside Madagascar and Antarctica.`
            : ago > 50
              ? `${ago} million years ago: ${ago >= 88 ? "India is about to part from Madagascar (that happened about 88 million years ago)." : "India has parted from Madagascar and travels north across the ocean, far faster than a plate moves today (sources differ: very roughly 15 to 18 cm a year at its fastest)."}`
              : ago === 50
                ? "About 50 million years ago India meets Asia. (Studies put the first touch anywhere from about 55 to 40 million years ago.)"
                : ago > 0
                  ? `${ago} million years ago: India keeps pushing north and the land between crumples upward: the Himalaya rise.`
                  : "Today: India still moves north about 5 cm a year (50 km every million years), and the Himalaya are still rising, by a few millimetres a year.",
      };
    },
  },
  // the monsoon through the year: the winds turn round, and the rain belt travels north and back
  monsoon: {
    sliders: () => [["m", "Month of the year (1 is January)", [1, 12, 1], ""]],
    draw(p, v) {
      const m = v.m - 1,
        w = SIMWIND[m],
        X = (lon) => (lon - 50) * 2.2,
        Y = (lat) => 70 - (lat + 10) * 1.5,
        outline = [
          [74, 34],
          [78, 35],
          [80, 31],
          [84, 28.5],
          [88, 27.5],
          [92, 28],
          [96, 28.5],
          [95, 25],
          [92, 22.5],
          [89, 22],
          [87, 21.5],
          [85, 19.5],
          [82, 16.5],
          [80, 13.5],
          [80, 10],
          [78, 8.2],
          [76.5, 9.5],
          [75, 13],
          [73, 17],
          [72.8, 20],
          [72.5, 22],
          [70, 22.5],
          [69, 22.5],
          [70.5, 24.5],
          [70, 26.5],
          [71, 28],
          [74, 31],
        ].map(([a, b]) => [X(a), Y(b)]),
        arrows = [
          [16, 18],
          [104, 22],
          [60, 38],
          [14, 66],
          [44, 64],
          [84, 62],
          [108, 66],
        ],
        len = 4 + 10 * Math.abs(w),
        dir = w > 0 ? [0.7, -0.7] : [-0.7, 0.7],
        flow =
          Math.abs(w) < 0.15
            ? ""
            : arrows
                .map(([x, y]) => {
                  const a = [x - (dir[0] * len) / 2, y - (dir[1] * len) / 2],
                    b = [x + (dir[0] * len) / 2, y + (dir[1] * len) / 2],
                    head = (s) =>
                      `${(b[0] - dir[0] * 3 - s * dir[1] * 2).toFixed(1)} ${(b[1] - dir[1] * 3 + s * dir[0] * 2).toFixed(1)}`;
                  return `<path class="cdarrow cdfine" d="M${a[0].toFixed(1)} ${a[1].toFixed(1)}L${b[0].toFixed(1)} ${b[1].toFixed(1)}M${head(1)}L${b[0].toFixed(1)} ${b[1].toFixed(1)}L${head(-1)}"/>${motionCalm() ? "" : `<circle class="cdgoal" r="1.3"><animateMotion path="M${a[0].toFixed(1)} ${a[1].toFixed(1)}L${b[0].toFixed(1)} ${b[1].toFixed(1)}" dur="${(1.6 / Math.abs(w)).toFixed(1)}s" repeatCount="indefinite"/></circle>`}`;
                })
                .join("");
      return {
        svg: `<path class="cdthread" stroke-dasharray="1 2" d="M0 ${Y(0)}H120"/><text class="cdlab" data-fit="1" x="118" y="${Y(0) - 2}" text-anchor="end">equator</text><path class="cdc" d="${simLine(outline)}Z"/><rect class="cdkeep" opacity=".35" x="0" y="${(Y(SIMRAIN[m]) - 4).toFixed(1)}" width="120" height="8"/><text class="cdlab" data-fit="1" x="62" y="${Y(25)}" text-anchor="middle">India</text><text class="cdlab" data-fit="1" x="24" y="${Y(13)}" text-anchor="middle">Arabian Sea</text><text class="cdlab" data-fit="1" x="94" y="${Y(13)}" text-anchor="middle">Bay of Bengal</text>${flow}`,
        say: `${SIMMONTH[m]}: ${
          Math.abs(w) < 0.15
            ? "the winds are weak and changing."
            : w > 0
              ? "winds blow from the south-west, bringing wet air in from the sea."
              : "winds blow from the north-east, from the land towards the sea."
        } ${
          [
            "Winter: dry air, and the rain belt is far south, near the equator.",
            "Still dry over most of India.",
            "The land is heating up; the rain belt starts to creep north.",
            "Hot and dry on the land; the rain belt moves north.",
            "The hottest weeks. The rain belt is moving north.",
            "The south-west monsoon arrives, usually over Kerala about 1 June.",
            "The rain belt is at its farthest north. The rain reaches the whole country by about 8 July.",
            "Peak monsoon, with heavy rain.",
            "The rain belt starts to slide back south; the monsoon starts to leave the north-west about mid-September.",
            "The winds are turning round.",
            "Winds from the north-east pick up wet air over the Bay of Bengal: October to December is the rainy season of Tamil Nadu.",
            "Winter again: the winds are from the north-east.",
          ][m]
        } (The blue band is the rain belt.)`,
      };
    },
  },
  // a football (truncated icosahedron) to turn with two sliders: tap panels, edges or corners to colour and count them
  football: {
    sliders: () => [
      ["yaw", "Turn it round", [0, 360, 20, 5], "°"],
      ["pitch", "Tip it", [-90, 90, -25, 5], "°"],
    ],
    btns: () => [
      ["m:panels", "Panels"],
      ["m:edges", "Edges"],
      ["m:corners", "Corners"],
      ["clear", "Clear"],
    ],
    press(el, d) {
      const st = SIMST.get(el) || { mode: "panels", f: {}, e: {}, c: {} };
      if (d === "clear") Object.assign(st, { f: {}, e: {}, c: {} });
      else if (d.startsWith("m:")) st.mode = d.slice(2);
      else {
        const t = { f: st.f, e: st.e, c: st.c }[d[0]];
        t[d.slice(1)] ? delete t[d.slice(1)] : (t[d.slice(1)] = 1);
      }
      SIMST.set(el, st);
    },
    draw(p, v, el) {
      SIMBALL ??= simBall();
      const { V, E, F, EF, VF } = SIMBALL,
        st = SIMST.get(el) || { mode: "panels", f: {}, e: {}, c: {} },
        k = 34 / Math.hypot(...V[0]),
        T = V.map((q) => simTurn(q, v.yaw * SIMDEG, v.pitch * SIMDEG)),
        P = ([x, y]) => `${(60 + x * k).toFixed(1)} ${(42 - y * k).toFixed(1)}`,
        faces = F.map((f, i) => ({ f, i, z: simTurn(f.n, v.yaw * SIMDEG, v.pitch * SIMDEG)[2] })).filter(
          (q) => q.z > 0.02,
        ),
        front = new Set(faces.map((q) => q.i)),
        sides = (f) => f.ids.length,
        pent = F.filter((f) => sides(f) === 5).length,
        count = (o, pred) => Object.keys(o).filter(pred).length;
      let svg = faces
        .map(
          ({ f, i }) =>
            `<path class="${st.f[i] ? (sides(f) === 5 ? "cdgoal" : "cdf") : "cdc"}" ${st.mode === "panels" ? `data-act="mopress" data-do="f${i}"` : ""} d="M${f.ids.map((j) => P(T[j])).join("L")}Z"/>`,
        )
        .join("");
      E.forEach(([a, b], i) => {
        if (!EF[i].some((f) => front.has(f))) return;
        const d = `M${P(T[a])}L${P(T[b])}`;
        svg += `<path class="${st.e[i] ? "cdpath" : "cdarrow cdfine"}" d="${d}"/>${st.mode === "edges" ? `<path stroke="transparent" stroke-width="5" fill="none" data-act="mopress" data-do="e${i}" d="${d}"/>` : ""}`;
      });
      if (st.mode === "corners")
        V.forEach((q, i) => {
          if (!VF[i].some((f) => front.has(f))) return;
          svg += `<circle class="${st.c[i] ? "cdgoal" : "cdc cdoff"}" cx="${(60 + T[i][0] * k).toFixed(1)}" cy="${(42 - T[i][1] * k).toFixed(1)}" r="${st.c[i] ? 2.2 : 1.5}"/><circle fill="transparent" data-act="mopress" data-do="c${i}" cx="${(60 + T[i][0] * k).toFixed(1)}" cy="${(42 - T[i][1] * k).toFixed(1)}" r="3.6"/>`;
        });
      const pents = count(st.f, (i) => sides(F[i]) === 5),
        hexes = count(st.f, (i) => sides(F[i]) === 6),
        ne = Object.keys(st.e).length,
        nc = Object.keys(st.c).length;
      return {
        svg,
        say:
          st.mode === "panels"
            ? `Tap a panel to colour it. Pentagons (5 sides) ${pents} of ${pent}, hexagons (6 sides) ${hexes} of ${F.length - pent}.${pents + hexes === F.length ? ` ${pent} and ${F.length - pent} make ${F.length} panels.` : ""}`
            : st.mode === "edges"
              ? `Tap the edges, the lines where panels meet. Edges lit: ${ne} of ${E.length}.${ne === E.length ? ` ${pent} × 5 + ${F.length - pent} × 6 = ${pent * 5 + (F.length - pent) * 6} sides, and each edge is shared by 2 panels: ${E.length} edges.` : ""}`
              : `Tap the corners, where panels meet. Corners lit: ${nc} of ${V.length}.${nc === V.length ? ` Every corner has 1 pentagon and 2 hexagons, so ${pent} pentagons × 5 corners each = ${pent * 5} corners.` : ""}`,
      };
    },
  },
  // air streaming past a cricket ball seen from above: where it lets go on each side, the tilt of the wake and the swing
  bowlswing: {
    sliders: () => [
      ["v", "Speed of the ball", [40, 160, 100, 5], " km/h"],
      ["a", "Seam turned from straight", [0, 40, 20, 5], "°"],
      ["rough", "How rough the other half is", [0, 10, 0], ""],
    ],
    draw(p, v) {
      const e = simStep(v.a / 20), // how well the seam stirs up the air on its side
        vs = 140 - 80 * e, // the speed above which the seam side is stirred up
        vo = 135 - 7 * v.rough, // the speed above which the smooth side stirs itself up
        fs = simSmooth((v.v - vs) / 20 + 0.5),
        fo = simSmooth((v.v - vo) / 20 + 0.5),
        sepS = 82 + fs * (112 - 12 * e - 82), // angles round from the front where the air lets go
        sepO = 82 + fo * 30,
        d = sepS - sepO,
        force = simStep((v.v / 110) ** 2) * (d / 18),
        cx = 60 - force * 9,
        cy = 32,
        R = 12,
        tilt = d * 0.7,
        side = (s, sep) => {
          // the air stays close to the ball up to the angle `sep`, then lets go
          const a1 = sep * SIMDEG,
            end = [cx + s * (R * 0.9 * Math.sin(a1) + 1) + tilt * 0.8, 82];
          return [1.5, 4, 7]
            .map((g) => {
              const r = R + g,
                a0 = 14 * SIMDEG,
                p0 = [cx + s * r * Math.sin(a0), cy - r * Math.cos(a0)],
                p1 = [cx + s * r * Math.sin(a1), cy - r * Math.cos(a1)],
                p2 = [p1[0] + s * Math.cos(a1) * 8, p1[1] + Math.sin(a1) * 8];
              return `<path class="cdpath cdfine" stroke-dasharray="4 3" d="M${(p0[0] + s * 2).toFixed(1)} 2L${p0[0].toFixed(1)} ${p0[1].toFixed(1)}A${r} ${r} 0 0 ${s > 0 ? 1 : 0} ${p1[0].toFixed(1)} ${p1[1].toFixed(1)}L${p2[0].toFixed(1)} ${p2[1].toFixed(1)}Q${(p2[0] + s * 2).toFixed(1)} 66 ${(end[0] + s * g * 1.4).toFixed(1)} 82">${motionCalm() ? "" : `<animate attributeName="stroke-dashoffset" from="7" to="0" dur="${((0.7 * 60) / v.v).toFixed(2)}s" repeatCount="indefinite"/>`}</path>`;
            })
            .join("");
        },
        lx = cx - R * Math.sin(sepS * SIMDEG),
        rx = cx + R * Math.sin(sepO * SIMDEG),
        wake = `<path class="cdc cdoff" d="M${lx.toFixed(1)} ${(cy - R * Math.cos(sepS * SIMDEG)).toFixed(1)}L${rx.toFixed(1)} ${(cy - R * Math.cos(sepO * SIMDEG)).toFixed(1)}L${(rx + tilt * 0.8).toFixed(1)} 82L${(lx + tilt * 0.8).toFixed(1)} 82Z"/>`,
        sx = Math.min(5, (v.a / 40) * 4),
        tip = cx + (force > 0 ? -1 : 1) * (4 + Math.min(24, Math.abs(force) * 22)),
        h = force > 0 ? 3 : -3,
        push =
          Math.abs(force) > 0.1
            ? `<path class="cdarrow" d="M${cx.toFixed(1)} ${cy}H${tip.toFixed(1)}M${(tip + h).toFixed(1)} ${cy - 2.5}L${tip.toFixed(1)} ${cy}L${(tip + h).toFixed(1)} ${cy + 2.5}"/>`
            : "",
        dots = [];
      for (let i = 0, n = 0; i < 300 && n < Math.round(v.rough * 2); i++) {
        const x = cx + 1.5 + 9.5 * ((i * 0.618034) % 1),
          y = cy - 10 + 20 * ((i * 0.381966 + 0.13) % 1);
        if (Math.hypot(x - cx, y - cy) < R - 1.5) {
          dots.push(`<circle class="cdx" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="0.6"/>`);
          n++;
        }
      }
      return {
        svg: `${wake}${side(-1, sepS)}${side(1, sepO)}<circle class="cdc" cx="${cx.toFixed(1)}" cy="${cy}" r="${R}"/><path class="cdbad cdfine" d="M${(cx - 4 + sx).toFixed(1)} ${cy - 7.5}L${(cx - 4 - sx).toFixed(1)} ${cy + 7.5}"/>${dots.join("")}${push}<text class="cdlab" data-fit="1" x="18" y="8" text-anchor="middle">seam side</text><text class="cdlab" data-fit="1" x="102" y="8" text-anchor="middle">other side</text>`,
        say: `${v.v} km/h: ${
          v.a < 3
            ? "with the seam straight on, both sides are treated alike, so there is little swing."
            : Math.abs(force) < 0.12
              ? v.v < vs
                ? "the air slides smoothly round both sides and lets go at about the same place. Little or no swing."
                : "the air on both sides is stirred up in a like way, so the two sides are alike and the ball hardly swings."
              : force > 0
                ? "the seam stirs up the air on its side, so it clings on longer there. The smooth side lets go early. The wake leans to the smooth side, so the ball is pushed the other way: it swings toward the seam."
                : "now the smooth side is stirred up too, and the seam side lets go first. The wake leans to the seam side, so the ball swings away from the seam: reverse swing."
        } A simple picture.`,
      };
    },
  },
  // a field seen from above, a batter at the centre: tap to hit; each hit shows its angle and region, and a tally counts them
  field: {
    sliders: () => [],
    btns: () => [
      ["right", "Right-handed"],
      ["left", "Left-handed"],
      ["clear", "Clear"],
    ],
    press(el, d, p, e) {
      const st = SIMST.get(el) || { hits: [], left: false };
      if (d === "clear") st.hits = [];
      else if (d === "hit") {
        const svg = el.querySelector("svg"),
          pt = svg.createSVGPoint();
        pt.x = e.clientX;
        pt.y = e.clientY;
        const q = pt.matrixTransform(svg.getScreenCTM().inverse()),
          r = Math.hypot(q.x - 60, q.y - 40);
        if (r > 2)
          st.hits = [...st.hits, [(Math.atan2(q.x - 60, 40 - q.y) / SIMDEG + 360) % 360, Math.min(26, r)]].slice(-60);
      } else st.left = d === "left";
      SIMST.set(el, st);
    },
    draw(p, v, el) {
      const st = SIMST.get(el) || { hits: [], left: false },
        sector = (deg) => Math.floor(((deg + 22.5) % 360) / 45),
        name = (s) => (st.left ? (8 - s) % 8 : s),
        tally = Array(8).fill(0),
        pos = (deg, r) => [60 + r * Math.sin(deg * SIMDEG), 40 - r * Math.cos(deg * SIMDEG)];
      st.hits.forEach(([deg]) => tally[sector(deg)]++);
      const last = st.hits.at(-1),
        label = SIMFIELD.map((n, s) => {
          const [x, y] = pos(s * 45, 30),
            anchor = s % 4 === 0 ? "middle" : s < 4 ? "start" : "end";
          return `<text class="cdlab" data-fit="1" x="${x.toFixed(1)}" y="${(y + (s === 4 ? 6 : s === 0 ? -1 : 2)).toFixed(1)}" text-anchor="${anchor}">${SIMFIELD[name(s)]}${tally[s] ? " " + tally[s] : ""}</text>`;
        }).join("");
      return {
        svg: `<circle class="cdc" cx="60" cy="40" r="27"/>${Array.from(
          { length: 8 },
          (_, s) =>
            `<path class="cdthread" d="M60 40L${pos(22.5 + s * 45, 27)
              .map((q) => q.toFixed(1))
              .join(" ")}"/>`,
        ).join("")}<path class="cdc cdoff" d="M58.6 26H61.4V40H58.6Z"/>${st.hits
          .map(
            ([deg, r]) =>
              `<path class="cdpath cdfine" d="M60 40L${pos(deg, r)
                .map((q) => q.toFixed(1))
                .join(" ")}"/>`,
          )
          .join(
            "",
          )}${last ? `<circle class="cdgoal" cx="${pos(last[0], last[1])[0].toFixed(1)}" cy="${pos(last[0], last[1])[1].toFixed(1)}" r="2.2"/>` : ""}<circle class="cdx" cx="60" cy="40" r="2"/>${label}<rect fill="transparent" x="-2" y="-2" width="124" height="88" data-act="mopress" data-do="hit"/>`,
        say: last
          ? `${st.left ? "Left" : "Right"}-handed batter. Hit ${st.hits.length}: ${Math.round(last[0])}°, ${SIMFIELDSAY[name(sector(last[0]))]}, on the ${(last[0] > 0 && last[0] < 180) !== st.left ? "off" : "leg"} side. The number beside each name counts the hits in that region.`
          : `${st.left ? "Left" : "Right"}-handed batter at the centre; the bowler is at the top. Tap the field to hit the ball that way. The angle runs clockwise from straight at the bowler.`,
      };
    },
  },
});

Object.assign(MOBTN, {
  // a coin machine: toss once or a hundred times; the row of results builds up, the longest run is lit, and the share of heads settles
  coin: {
    start: () => "",
    keys: () => [
      ["one", "Toss once"],
      ["many", "Toss 100"],
    ],
    act: (p, st, d) =>
      d === "reset"
        ? ""
        : (st + Array.from({ length: d === "one" ? 1 : 100 }, () => (Math.random() < 0.5 ? "H" : "T")).join("")).slice(
            -2000,
          ),
    draw(p, st) {
      const shown = st.slice(-100),
        n = st.length,
        heads = [...st].filter((x) => x === "H").length,
        cell = 4.6;
      let run = 0,
        best = 0,
        bestAt = 0;
      [...shown].forEach((x, i) => {
        run = i && x === shown[i - 1] ? run + 1 : 1;
        if (run > best) [best, bestAt] = [run, i];
      });
      const at = (i) => [4 + (i % 25) * cell, 4 + Math.floor(i / 25) * (cell + 1.4)];
      return {
        svg:
          [...shown]
            .map((x, i) => {
              const [cx, cy] = at(i);
              return x === "H"
                ? `<circle class="cdgoal" cx="${(cx + cell / 2 - 0.3).toFixed(1)}" cy="${(cy + cell / 2).toFixed(1)}" r="${cell / 2 - 0.5}"/>`
                : `<rect class="cdf" x="${cx.toFixed(1)}" y="${cy.toFixed(1)}" width="${cell - 0.8}" height="${cell - 0.8}"/>`;
            })
            .join("") +
          (best > 1
            ? Array.from({ length: best }, (_, j) => {
                const [bx, by] = at(bestAt - j);
                return `<rect class="cdbad cdfine" x="${(bx - 0.4).toFixed(1)}" y="${(by - 0.4).toFixed(1)}" width="${cell}" height="${cell}"/>`;
              }).join("")
            : "") +
          `<path class="cdc cdoff" d="M4 46H116V52H4Z"/><path class="cdf" d="M4 46H${(4 + (n ? heads / n : 0) * 112).toFixed(1)}V52H4Z"/><path class="cdarrow" d="M60 43V55"/><text class="cdlab" data-fit="1" x="60" y="66" text-anchor="middle">share of heads: ${n ? Math.round((heads / n) * 100) : 0}%</text>`,
        say: n
          ? `${n} toss${n > 1 ? "es" : ""}: ${heads} heads, ${n - heads} tails. A circle is heads, a square is tails.${best > 1 ? ` The longest run you can see is ${best} in a row (boxed).` : ""} ${n < 30 ? "With few tosses the share wanders far from half." : "The more tosses, the nearer the share settles to half."}`
          : "Nothing tossed yet. A circle will be heads, a square tails.",
      };
    },
  },
});

Object.assign(ACT, {
  mopress(b, e) {
    const el = b.closest(".mosim"),
      p = JSON.parse(el.dataset.p);
    MOSIM[p.k].press(el, b.dataset.do, p, e);
    sfx("tap");
    motionPaint(el);
  },
});
