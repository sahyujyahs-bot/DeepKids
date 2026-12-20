/* 3D scenes about air, sound, migration and light (group air2; list: app/content/3d_sims/MASTER.md). Engine and the way a
   scene is written: 12-sim-engine.js. Uses the particle box (12-sims-matter.js), the wave engine (12-sims-waves.js) and
   the Earth's skin (12-sims-seasons.js). */

// ---- Air around us: air can be squashed, water hardly at all --------------------------------------------------------
SIMS["air-squash-water"] = {
  title: "Squash air, squash water",
  run(S) {
    const { camera } = S,
      box = (n, water, x) => {
        const b = particleBox(S, {
          size: [3.6, 2.4, 2.4],
          d: 0.4,
          types: [{ n, color: water ? 0x4aa3ff : 0xdfe8f5 }],
          temp: water ? 0.5 : 1,
          core: water ? 1 : 0.5,
          piston: "x",
          lid: 1,
          rate: 5,
          hot: 1.5,
          relax: 2,
        });
        b.group.position.set(x, 0, -1.2);
        return b;
      },
      air = box(40, false, -4.2),
      water = box(220, true, 0.7),
      readout = mechText(S, [0, 0, 0], 0.0105, 1, true);
    S.label("Air", [-2.4, 3, 0], 0.9);
    S.label("Water", [2.5, 3, 0], 0.9);
    camera.position.set(0, 2.2, 12.8);
    S.orbit.target.set(0, 1.1, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    let push = 0,
      warm = 1,
      numbers = false;
    const tell = () => {
      const times = warm / (1 - push / 100);
      readout.set(numbers ? [`Air push on the walls: ×${times.toFixed(1)}`] : []);
      S.say(
        `${push === 0 ? "Push the plungers in." : "The air squashes into less room. The water plunger soon stops: its particles already touch."} Air has lots of empty space between its particles, so they can be pushed closer. ${warm > 1 ? "Warm air: the particles fly faster and push harder on the walls." : warm < 1 ? "Cool air: the particles fly slower and push more gently." : ""}${numbers ? " The rule for the same air: push on the walls goes up as the room goes down, and up with warmth." : ""} Not to scale: particles are drawn far too big, too few and too slow. Real water squashes a tiny, tiny bit, too small to see here.`,
      );
    };
    S.slider("Push in", [0, 70, 0, 1], "%", (v) => {
      push = v;
      air.lid(1 - v / 100);
      water.lid(1 - Math.min(v, 12) / 100);
      tell();
    });
    S.slider("Warm the air", [0.3, 1.4, 1, 0.1], "", (v) => {
      warm = v;
      air.heat(v);
      tell();
    });
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      tell();
    });
    if (S.calm) S.buttons([["Next moment", () => (air.moment(), water.moment())]]);
  },
};

// ---- Fresh air in the house: warm air rises, cool air comes in below ------------------------------------------------
// A simple model, not real fluid physics: 360 bits of air carry a warmth (0 cool, 1 warm). Warm bits rise and cool ones
// sink; a heater warms those near it; a bit can cross the wall only through an open gap.
const ROOM = { x0: -3, x1: 3, h: 3.4, deep: 1.3, topGap: [2.75, 3.2], lowGap: [0.1, 0.6], heaterX: -1.2, outer: 6.2 };
const roomNew = (n) => {
  const p = [];
  for (let i = 0; i < n; i++) {
    const out = i % 4 === 3, // a quarter of the bits start outside, in the street
      r = (k) => ((i * k) % 1) + 0.0001;
    p.push({
      x: out ? ROOM.x1 + 0.3 + r(0.7548) * 2.8 : ROOM.x0 + 0.2 + r(0.7548) * 5.6,
      y: 0.2 + r(0.5698) * (ROOM.h - 0.4),
      z: (r(0.618) * 2 - 1) * ROOM.deep * 0.9,
      vx: 0,
      vy: 0,
      vz: 0,
      w: 0,
    });
  }
  return p;
};
// how the bits of air move at a place: up over the heater, along the ceiling, down the far wall and back along the floor.
// With both gaps open the ceiling air leaves at the top gap and the floor air arrives from the bottom gap instead.
const roomFlow = (p, open, heat) => {
  const through = open.top && open.low,
    plume = Math.exp(-(((p.x - ROOM.heaterX) / 0.8) ** 2)),
    h = heat * 1.4;
  if (p.x >= ROOM.x1) {
    // outside: warm air that has come out rises; cool street air near the ground heads for the bottom gap
    if (p.w > 0.15) return [0.25, 0.5 + p.w];
    return [through && p.y < 1 ? -1.1 * Math.min(1, heat * 2) : 0, -0.25];
  }
  let ux = 0,
    uy = -0.3 * h * (1 - plume);
  if (p.y < 2.9) uy += 1.7 * h * plume;
  if (p.y > 2.5)
    (ux += h * (p.x < ROOM.x1 - 0.5 ? 1 : 0.2)), through && (uy += (3 - p.y) * 1.5 * h * (p.x > 1.5 ? 1 : 0));
  else if (!through && p.x > ROOM.x1 - 0.7) uy -= 1.3 * h;
  if (p.y < 0.9) ux += (p.x > ROOM.heaterX ? -1 : 0.7) * h;
  return [ux, uy];
};
// one small step of time for all the bits of air; `open` says which gaps are open and `heat` is 0 to 1
const roomStep = (bits, dt, open, heat, rnd) => {
  const gap = (y, [a, b]) => y > a && y < b;
  for (const p of bits) {
    const inside = p.x < ROOM.x1;
    if (inside && heat > 0 && Math.abs(p.x - ROOM.heaterX) < 1 && p.y < 1.1) p.w = Math.min(1, p.w + dt * 4 * heat);
    p.w = Math.max(0, p.w - dt * (p.x > ROOM.x1 - 0.8 || p.y > ROOM.h - 0.3 || !inside ? 0.3 : 0.05));
    const [ux, uy] = roomFlow(p, open, heat);
    p.vx += (ux + (rnd() - 0.5) * 0.9 - p.vx) * dt * 2.5;
    p.vy += (uy + (rnd() - 0.5) * 0.9 - p.vy) * dt * 2.5;
    p.vz += ((rnd() - 0.5) * 0.9 - p.vz) * dt * 2.5;
    const nx = p.x + p.vx * dt;
    if (inside !== nx < ROOM.x1) {
      // crossing the wall: only through a gap that is open
      if ((open.top && gap(p.y, ROOM.topGap)) || (open.low && gap(p.y, ROOM.lowGap))) p.x = nx;
      else p.vx = -p.vx;
    } else p.x = nx;
    p.y += p.vy * dt;
    p.z = Math.max(-ROOM.deep * 0.95, Math.min(ROOM.deep * 0.95, p.z + p.vz * dt));
    if (p.x < ROOM.x0 + 0.1) (p.x = ROOM.x0 + 0.1), (p.vx = Math.abs(p.vx));
    if (p.y < 0.12) (p.y = 0.12), (p.vy = Math.abs(p.vy));
    if (inside && p.y > ROOM.h - 0.1) (p.y = ROOM.h - 0.1), (p.vy = -Math.abs(p.vy));
    if (!inside && p.x > ROOM.outer) (p.x = ROOM.outer), (p.vx = -Math.abs(p.vx));
    // warm air that rose out of sight outside is replaced by cool street air near the ground
    if (!inside && p.y > ROOM.h + 1.2)
      Object.assign(p, { x: ROOM.x1 + 0.8 + rnd() * 2.4, y: 0.15 + rnd() * 0.5, w: 0, vy: 0 });
  }
};
SIMS["which-way-air-goes"] = {
  title: "Which way does the air go?",
  run(S) {
    const { T, scene, camera } = S,
      bits = roomNew(360),
      open = { top: true, low: true },
      glass = new T.MeshStandardMaterial({ color: 0x9bb6d8, transparent: true, opacity: 0.18, side: T.DoubleSide }),
      solid = new T.MeshStandardMaterial({ color: 0xc9b79a, roughness: 0.9 }),
      block = (w, h, d, x, y, z, mat) => {
        const m = new T.Mesh(new T.BoxGeometry(w, h, d), mat);
        m.position.set(x, y, z);
        scene.add(m);
        return m;
      },
      [W, D, H] = [ROOM.x1 - ROOM.x0, ROOM.deep * 2, ROOM.h],
      geo = new T.BufferGeometry(),
      pos = new Float32Array(bits.length * 3),
      col = new Float32Array(bits.length * 3),
      cool = new T.Color(0x4fa4ff),
      warm = new T.Color(0xff7a1f),
      tint = new T.Color();
    S.gl.setClearColor(0, 0);
    // floor and ceiling, the back wall and left wall in glass so the inside shows; the right wall has two gaps
    block(W + 8, 0.1, D + 0.6, 0.8, -0.05, 0, new T.MeshStandardMaterial({ color: 0x6f9a52, roughness: 1 }));
    block(W, 0.12, D, 0, H + 0.06, 0, solid);
    block(W, H, 0.06, 0, H / 2, -D / 2, glass);
    block(0.08, H, D, ROOM.x0, H / 2, 0, glass);
    const wall = (y0, y1) => block(0.14, y1 - y0, D, ROOM.x1, (y0 + y1) / 2, 0, solid),
      shut = (g) =>
        block(0.1, g[1] - g[0], D, ROOM.x1, (g[0] + g[1]) / 2, 0, new T.MeshStandardMaterial({ color: 0x8a6a4a }));
    wall(0, ROOM.lowGap[0]);
    wall(ROOM.lowGap[1], ROOM.topGap[0]);
    wall(ROOM.topGap[1], H);
    const shutters = { top: shut(ROOM.topGap), low: shut(ROOM.lowGap) },
      heater = block(1, 0.3, 0.8, ROOM.heaterX, 0.15, 0, new T.MeshStandardMaterial({ color: 0x555a66 }));
    geo.setAttribute("position", new T.BufferAttribute(pos, 3));
    geo.setAttribute("color", new T.BufferAttribute(col, 3));
    const dots = new T.Points(geo, new T.PointsMaterial({ size: 0.3, vertexColors: true, sizeAttenuation: true }));
    dots.frustumCulled = false;
    scene.add(dots);
    S.label("Heater", [ROOM.heaterX, -0.45, 0.9], 0.6);
    S.label("top gap", [ROOM.x1 + 1.1, ROOM.h + 0.45, 0], 0.55);
    S.label("bottom gap", [ROOM.x1 + 1.4, -0.45, 0], 0.55);
    S.label("🟧 warm air  🟦 cool air", [0.5, -1.2, 0], 0.7);
    camera.position.set(1.2, 2.4, 10);
    S.orbit.target.set(1.2, 1.6, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    let heat = 0.7,
      seed = 7;
    const rnd = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646,
      draw = () => {
        bits.forEach((p, i) => {
          pos.set([p.x, p.y, p.z], i * 3);
          col.set(
            tint
              .copy(cool)
              .lerp(warm, Math.min(1, p.w * 2.2))
              .toArray(),
            i * 3,
          );
        });
        geo.attributes.position.needsUpdate = geo.attributes.color.needsUpdate = true;
        heater.material.emissive.set(0xff5a10).multiplyScalar(heat * 0.8);
      },
      tell = () => {
        const how = !heat
          ? "The heater is off, so nothing makes the air move much. The bits only drift about."
          : open.top && open.low
            ? "The heater warms the air near it. Warm air is lighter, so cooler air around it pushes it up. It spreads along the ceiling and goes out of the top gap. Cooler air comes in at the bottom gap to take its place."
            : open.top || open.low
              ? "Only one gap is open. Air has to go out and come in through the same gap, so it hardly changes. The warm air stays in the room."
              : "Both gaps are shut. The warm air rises, spreads along the ceiling, and goes round and down the cooler wall. It stays in the room.";
        S.say(
          `${how} That is why a ventilator sits high up. A simple model, not real air: only 360 dots, and real air moves in a far more tangled way. Heating does not make the air fresh by itself. It is the way in and the way out that do.`,
        );
      },
      run = (secs) => {
        for (let t = 0; t < secs; t += 0.05) roomStep(bits, 0.05, open, heat, rnd);
        draw();
      };
    run(10);
    S.slider("Heater", [0, 1, 0.7, 0.1], "", (v) => {
      heat = v;
      tell();
      draw();
    });
    for (const [label, key] of [
      ["Top gap open", "top"],
      ["Bottom gap open", "low"],
    ])
      S.toggle(label, true, (on) => {
        open[key] = on;
        shutters[key].visible = !on;
        tell();
      });
    if (S.calm) S.buttons([["Next moment", () => run(1.5)]]);
    S.frame((dt) => {
      if (S.calm) return;
      run(Math.min(dt, 0.1));
    });
  },
};

// ---- Migration: four long journeys on a globe ------------------------------------------------------------------------
// Each route is a few [latitude, longitude] points from the home in the north to the winter place in the south. The four
// months are when they leave the north, arrive in the south, leave the south and arrive in the north (rough, from
// field studies; they change from year to year).
const MIGRANTS = [
  {
    name: "Arctic tern",
    short: "Tern",
    color: 0xff6b9a,
    route: [
      [66, -22],
      [48, -20],
      [20, -26],
      [-20, -30],
      [-62, -30],
    ],
    months: [8.5, 12, 3.5, 5.5],
    north: "Greenland and Iceland",
    south: "the seas round Antarctica",
    fact: "Some terns fly about 70,000 km in a year. They see more daylight than any other animal, because they are in the far north in its summer and then in the far south in its summer.",
  },
  {
    name: "Bar-headed goose",
    short: "Goose",
    color: 0xffd23f,
    route: [
      [47, 100],
      [36, 93],
      [29, 87],
      [24, 82],
      [20, 85.5],
    ],
    months: [10, 11, 3, 4.5],
    north: "lakes in Mongolia and Tibet",
    south: "wetlands in India",
    fact: "They cross the Himalaya, among the highest-flying birds in the world, where the air is thin and cold.",
  },
  {
    name: "Amur falcon",
    short: "Falcon",
    color: 0x6be3ff,
    route: [
      [50, 127],
      [38, 112],
      [26, 94],
      [14, 76],
      [4, 55],
      [-4, 38],
      [-26, 28],
    ],
    months: [9.5, 11.5, 4, 5.5],
    north: "Siberia and north-east China",
    south: "southern Africa",
    fact: "They stop in Nagaland, at Doyang Lake, in October and November, to eat insects and fatten up. Then they cross the Arabian Sea in one flight. In all, they fly about 22,000 km there and back. Many families in Nagaland now protect them.",
  },
  {
    name: "Demoiselle crane",
    short: "Crane",
    color: 0xb48cff,
    route: [
      [47, 102],
      [41, 92],
      [35, 83],
      [30, 77],
      [27, 72.5],
    ],
    months: [9.5, 10.5, 3.5, 4.5],
    north: "Mongolia",
    south: "Rajasthan and Gujarat",
    fact: "They fly over the high Himalaya to reach villages like Khichan in Rajasthan, where people feed them grain every winter.",
  },
];
// how far along its route (0 at home in the north, 1 at the winter place) an animal is in a month (1 to 12), and whether it is
// going south
const migrantAlong = ([goes, there, leaves, back], m) => {
  const t = m < goes ? m + 12 : m;
  if (t < there) return [(t - goes) / (there - goes), true];
  if (t < leaves + 12) return [1, false];
  if (t < back + 12) return [1 - (t - leaves - 12) / (back - leaves), false];
  return [0, false];
};
// a point a share of the way along a route's line of points, drawn on a ball of radius r
const migrantPoint = (T, route, share, r) => {
  const k = Math.min(route.length - 1.0001, share * (route.length - 1)),
    i = Math.floor(k),
    [a, b] = [route[i], route[i + 1]],
    pa = onEarth(T, a[0], a[1], 1),
    pb = onEarth(T, b[0], b[1], 1),
    f = k - i;
  return pa.lerp(pb, f).normalize().multiplyScalar(r);
};
SIMS["globe-travellers"] = {
  title: "Four long journeys",
  run(S) {
    const { T, scene, camera } = S,
      R = 3,
      globe = new T.Mesh(
        new T.SphereGeometry(R, 64, 48),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 }),
      ),
      marker = new T.Mesh(new T.SphereGeometry(0.1, 16, 12), new T.MeshBasicMaterial({ color: 0xffffff })),
      panel = mechText(S, [0, 0, 0], 0.0105, 2, true),
      routes = MIGRANTS.map((a) => {
        const pts = Array.from({ length: 60 }, (_, i) => migrantPoint(T, a.route, i / 59, R + 0.03)),
          line = new T.Mesh(
            new T.TubeGeometry(new T.CatmullRomCurve3(pts), 120, 0.035, 6),
            new T.MeshBasicMaterial({ color: a.color }),
          );
        scene.add(line);
        return line;
      }),
      here = (lat, lon, r = R + 0.02) => onEarth(T, lat, lon, r),
      india = new T.Mesh(new T.SphereGeometry(0.09, 12, 8), new T.MeshBasicMaterial({ color: 0xff9933 })),
      names = [];
    S.ambient.intensity = 0.9;
    S.sun.position.set(5, 6, 9);
    india.position.copy(here(22, 79));
    scene.add(globe, marker, india);
    const tag = (text, lat, lon, size = 0.5) => {
      const sp = S.label(text, here(lat, lon, R + 0.25).toArray(), size);
      names.push(sp);
      return sp;
    };
    tag("India", 12.5, 77, 0.42);
    let pick = 1,
      month = 12,
      wholeRoute = true;
    const ends = MIGRANTS.map((a) => [tag("", ...a.route[0], 0.42), tag("", ...a.route.at(-1), 0.42)]),
      look = () => {
        const a = MIGRANTS[pick],
          mid = a.route[Math.floor(a.route.length / 2)];
        camera.position.copy(here(mid[0] * 0.8, mid[1], 9.6));
        S.orbit.target.set(0, 0, 0);
      },
      tell = () => {
        const a = MIGRANTS[pick],
          [share, southward] = migrantAlong(a.months, month),
          phase =
            share <= 0
              ? `at home in ${a.north}`
              : share >= 1
                ? `in ${a.south}`
                : southward
                  ? "flying south"
                  : "flying north";
        panel.set([
          a.name,
          `${MONTH_NAMES[Math.round(month) - 1]}: ${share <= 0 ? "at summer home" : share >= 1 ? "at winter home" : phase}`,
        ]);
        marker.material.color.set(a.color);
        marker.position.copy(migrantPoint(T, a.route, share, R + 0.1));
        routes.forEach((r, i) => (r.visible = wholeRoute ? true : i === pick));
        ends.forEach((e, i) => {
          const on = i === pick;
          e[0].userData.set(on ? "summer home" : "");
          e[1].userData.set(on ? "winter home" : "");
        });
        S.say(
          `${a.name}: in ${MONTH_NAMES[Math.round(month) - 1]} they are ${phase}. ${a.fact} The dot is one traveller; the line is the route, simplified. Real routes are wider and change from year to year, and many animals stop on the way. The orange dot is India. Turn the globe with a finger.`,
        );
      };
    S.buttons(MIGRANTS.map((a, i) => [a.short, () => ((pick = i), look(), tell())]));
    S.slider("Month", [1, 12, 12, 1], "", (v) => {
      month = v;
      tell();
    });
    S.toggle("All four routes", true, (on) => {
      wholeRoute = on;
      tell();
    });
    look();
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    // names on the far side of the Earth are hidden
    S.frame(() => {
      const to = camera.position.clone().normalize();
      for (const sp of [...names, ...ends.flat()])
        sp.visible = sp.position.clone().normalize().dot(to) > 0.25 && !!sp.userData.text;
    });
  },
};

// ---- Vibration: a plucked string in slow motion ----------------------------------------------------------------------
const STRING_SLOW = 100; // the picture runs this many times slower than life
const STRING_BASE = { hz: 220, cm: 60 }; // a string of this length, with tension 1 and thickness 1, sounds this note
// the note of a string: shorter, tighter or thinner is higher (frequency goes as 1 / length, as √tension, as 1 / thickness)
const stringHz = (cm, tension, thick) => (STRING_BASE.hz * STRING_BASE.cm * Math.sqrt(tension)) / (cm * thick);
SIMS["slow-string"] = {
  title: "A plucked string in slow motion",
  run(S) {
    const { T, scene, camera } = S,
      X0 = -4,
      string = waveCurve(T, 160, 0xffd166, 0.09),
      rest = waveCurve(T, 2, 0xffffff, 0.025, 0.55),
      graph = waveCurve(T, 240, 0x6cc4ff, 0.06),
      top = waveCurve(T, 120, 0xffffff, 0.02, 0.35),
      bottom = waveCurve(T, 120, 0xffffff, 0.02, 0.35),
      axis = waveCurve(T, 2, 0xffffff, 0.02, 0.5),
      cursor = new T.Mesh(new T.SphereGeometry(0.11, 16, 12), new T.MeshBasicMaterial({ color: 0xffffff })),
      post = () => new T.Mesh(new T.BoxGeometry(0.3, 1.2, 0.5), new T.MeshStandardMaterial({ color: 0x8a5a2b })),
      [left, right] = [post(), post()],
      panel = mechText(S, [0, 0, 0], 0.0105, 2, true),
      A = 0.9,
      WINDOW = 4; // seconds of slow motion drawn on the graph
    let cm = 60,
      tension = 1,
      thick = 1,
      fade = 0.35,
      note = "";
    string.position.y = 1.6;
    rest.position.y = 1.6;
    graph.position.y = -1.7;
    for (const g of [top, bottom, axis]) g.position.y = -1.7;
    left.position.set(X0 - 0.15, 1.6, 0);
    scene.add(string, rest, graph, top, bottom, axis, cursor, left, right);
    S.label("rest position", [0, 0.55, 0], 0.55);
    S.label("string", [-3.2, 2.7, 0], 0.55);
    const amp = new T.Mesh(new T.BoxGeometry(0.04, A, 0.04), new T.MeshBasicMaterial({ color: 0xff8fb8 }));
    amp.position.set(-1.6, 1.6 + A / 2, 0.2);
    scene.add(amp);
    S.label("amplitude", [-0.6, 2.2, 0], 0.55);
    S.label("time →", [3.2, -3.35, 0], 0.55);
    S.label("middle of the string", [-2.2, -0.35, 0], 0.5);
    const clock = waveClock(S, 0.05),
      hz = () => stringHz(cm, tension, thick),
      swing = (t) => A * Math.exp(-fade * t) * Math.cos(2 * Math.PI * (hz() / STRING_SLOW) * t),
      drawGraph = () => {
        const f = hz() / STRING_SLOW;
        graph.userData.put(
          X0,
          X0 + 8,
          (x) => A * Math.exp((-fade * (x - X0) * WINDOW) / 8) * Math.cos((2 * Math.PI * f * (x - X0) * WINDOW) / 8),
        );
        top.userData.put(X0, X0 + 8, (x) => A * Math.exp((-fade * (x - X0) * WINDOW) / 8));
        bottom.userData.put(X0, X0 + 8, (x) => -A * Math.exp((-fade * (x - X0) * WINDOW) / 8));
        axis.userData.put(X0, X0 + 8, () => 0);
      },
      draw = () => {
        const len = (8 * cm) / 100,
          t = Math.min(clock.t, WINDOW),
          a = swing(clock.t);
        string.userData.put(X0, X0 + len, (x) => a * Math.sin((Math.PI * (x - X0)) / len));
        rest.userData.put(X0, X0 + len, () => 0);
        right.position.set(X0 + len + 0.15, 1.6, 0);
        cursor.position.set(X0 + (8 * t) / WINDOW, -1.7 + swing(t), 0.1);
        panel.set([`Pitch: ${Math.round(hz())} hertz`, `Slowed ${STRING_SLOW} times`]);
        S.say(
          `The string swings to one side of its rest position, then the other. Pitch ${Math.round(hz())} hertz means ${Math.round(hz())} swings every second. The swing slowly gets smaller and then stops: the string pushes the air (that is the sound), warms a little, and shakes its ends. Its energy goes into the air, the string and the post. A shorter, tighter or thinner string swings faster.${note}`,
        );
      },
      changed = () => (drawGraph(), draw());
    drawGraph();
    S.slider("Length", [40, 100, 60, 5], " cm", (v) => ((cm = v), changed()));
    S.slider("Tension", [1, 4, 1, 0.5], "×", (v) => ((tension = v), changed()));
    S.slider("Thickness", [1, 3, 1, 0.5], "×", (v) => ((thick = v), changed()));
    S.slider("Fade away", [0.1, 1.2, 0.35, 0.05], "", (v) => ((fade = v), changed()));
    S.buttons([
      clock.button,
      [
        "Pluck 🔊",
        () => {
          clock.t = 0;
          note = waveBeep([{ freq: hz() }], 1.6) ? "" : WAVE_NO_SOUND;
          draw();
        },
      ],
    ]);
    camera.position.set(0, 0.4, 12.2);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    S.frame(() => {
      if (!S.calm && clock.t > WINDOW + 2) clock.t = 0; // pluck again by itself
      draw();
    });
  },
};

// ---- Music: one string, many notes -----------------------------------------------------------------------------------
// the notes at easy fractions of the string, with their Indian names (Sa is the home note; Ma and Pa are the 4th and 5th
// notes of the scale; the upper Sa is one octave up)
const STRING_NOTES = [
  { cut: 0, name: "Sa", of: "the whole string", ratio: "1" },
  { cut: 0.25, name: "Ma", of: "3/4 of the string", ratio: "4/3" },
  { cut: 1 / 3, name: "Pa", of: "2/3 of the string", ratio: "3/2" },
  { cut: 0.5, name: "upper Sa", of: "1/2 of the string", ratio: "2" },
];
SIMS["one-string-notes"] = {
  title: "One string, many notes",
  run(S) {
    const { T, scene, camera } = S,
      [X0, LEN, A] = [-4, 8, 0.8],
      live = waveCurve(T, 120, 0xffd166, 0.09),
      dead = waveCurve(T, 2, 0x8a8f9c, 0.07),
      bridge = new T.Mesh(new T.BoxGeometry(0.16, 0.8, 0.6), new T.MeshStandardMaterial({ color: 0xe8d9b0 })),
      board = new T.Mesh(new T.BoxGeometry(LEN + 0.8, 0.3, 1), new T.MeshStandardMaterial({ color: 0x7a4a24 })),
      panel = mechText(S, [0, 0, 0], 0.0105, 3, true),
      clock = waveClock(S, 0.05);
    let cut = 0,
      numbers = false,
      note = "";
    live.position.y = dead.position.y = 0.25;
    board.position.set(0, -0.2, 0);
    scene.add(live, dead, bridge, board);
    for (const n of STRING_NOTES.slice(1)) {
      const mark = new T.Mesh(new T.BoxGeometry(0.06, 0.34, 1.04), new T.MeshBasicMaterial({ color: 0xffffff }));
      mark.position.set(X0 + n.cut * LEN, -0.2, 0);
      scene.add(mark);
      S.label(n.name, [X0 + n.cut * LEN, -1.0, 0], 0.6);
    }
    const hz = () => 220 / (1 - cut),
      near = () => STRING_NOTES.find((n) => Math.abs(n.cut - cut) < 0.012),
      draw = () => {
        const a = X0 + cut * LEN,
          len = LEN * (1 - cut),
          swing = A * Math.cos(2 * Math.PI * (hz() / 100) * clock.t) * Math.exp(-0.25 * clock.t);
        live.userData.put(a, X0 + LEN, (x) => swing * Math.sin((Math.PI * (x - a)) / len));
        dead.userData.put(X0, a, () => 0);
        dead.visible = cut > 0.005;
        bridge.position.set(a, 0.25, 0);
        const n = near();
        panel.set([
          `Pitch: ${Math.round(hz())} hertz`,
          n ? `${n.name}: ${n.of}` : `${Math.round((1 - cut) * 100)}% of the string rings`,
          numbers ? `220 ÷ ${((1 - cut) * 100).toFixed(0)}% ≈ ${Math.round(hz())}` : "",
        ]);
        S.say(
          `${n ? `This is ${n.name}: the string that rings is ${n.of}, so the pitch is ${n.ratio} times the whole string's.` : "Slide the bridge and listen."} A shorter string swings faster, so the note is higher. Half the string gives double the pitch: the same note, one step up (an octave). 2/3 of the string gives Pa.${numbers ? " Pitch goes as 1 ÷ length." : ""} Many keyboards tune Pa a tiny bit off a pure 2/3, as a compromise so every key can play every tune.${note}`,
        );
      },
      pluck = () => {
        clock.t = 0;
        note = waveBeep([{ freq: hz() }], 1.8) ? "" : WAVE_NO_SOUND;
        draw();
      },
      bridgeSlider = S.slider("Stop the string", [0, 60, 0, 1], "%", (v) => {
        cut = v / 100;
        draw();
      });
    S.buttons([
      ...STRING_NOTES.map((n) => [
        n.name === "upper Sa" ? "Sa′" : n.name,
        () => (bridgeSlider.set(n.cut * 100), pluck()),
      ]),
    ]);
    S.buttons([clock.button, ["Pluck 🔊", pluck]]);
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      draw();
    });
    camera.position.set(0, 1.4, 9.8);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    S.frame(() => {
      if (!S.calm && clock.t > 6) clock.t = 0;
      draw();
    });
  },
};

// ---- Noise and our ears: three ways to a quieter street --------------------------------------------------------------
// loudness in decibels, in open ground: the source's level at 1 m, less 20 × log10 of the distance in metres (6 dB for each
// doubling of distance); a wall in the way takes off about 10 dB; two equal sources are 3 dB louder than one
const NOISE_SOURCES = [
  { name: "Loudspeaker", at1m: 100 },
  { name: "Radio", at1m: 80 },
  { name: "Fan", at1m: 50 },
];
const noiseLevel = (at1m, metres, wall, two) => at1m - 20 * Math.log10(metres) - (wall ? 10 : 0) + (two ? 3 : 0);
const NOISE_SAFE = 85; // dB: heard for hours every day, sound above this can harm the ears
SIMS["quiet-street"] = {
  title: "Three ways to a quieter street",
  run(S) {
    const { T, scene, camera } = S,
      [LISTEN, BAR0, BAR_LEN, MAX_DB] = [5, -5.5, 11, 120],
      rings = waveFronts(T, 14, 0xffd166, 0.12),
      mat = (c) => new T.MeshStandardMaterial({ color: c, roughness: 0.85 }),
      add = (geo, c, x, y, z) => {
        const m = new T.Mesh(geo, mat(c));
        m.position.set(x, y, z);
        scene.add(m);
        return m;
      },
      speaker = add(new T.BoxGeometry(0.7, 0.9, 0.7), 0x333844, 0, 0.45, 0),
      speaker2 = add(new T.BoxGeometry(0.7, 0.9, 0.7), 0x333844, 0, 0.45, 0.9),
      wall = add(new T.BoxGeometry(0.3, 1.8, 3.6), 0xb0a090, LISTEN - 1.2, 0.9, 0),
      bar = new T.Mesh(new T.BoxGeometry(1, 0.25, 0.5), new T.MeshBasicMaterial({ color: 0x4fd18b })),
      panel = mechText(S, [0, 0, 0], 0.0105, 2, true),
      clock = waveClock(S, 0.4);
    add(new T.PlaneGeometry(26, 14).rotateX(-Math.PI / 2), 0x4c6b3f, 1, 0, 0);
    add(new T.BoxGeometry(2.4, 1.6, 2.4), 0xe2c9a0, LISTEN + 2.6, 0.8, -0.3); // the house
    add(new T.ConeGeometry(1.9, 0.9, 4).rotateY(Math.PI / 4), 0x9a4b32, LISTEN + 2.6, 2, -0.3);
    add(new T.CapsuleGeometry(0.2, 0.6, 4, 10), 0x3f7fd6, LISTEN, 0.55, 0); // the listener
    add(new T.SphereGeometry(0.22, 14, 10), 0xd9a066, LISTEN, 1.25, 0);
    const mark = new T.Mesh(new T.BoxGeometry(0.06, 0.4, 0.6), new T.MeshBasicMaterial({ color: 0xffffff }));
    mark.position.set(BAR0 + (BAR_LEN * NOISE_SAFE) / MAX_DB, 0.1, 4);
    bar.position.set(0, 0.12, 4);
    rings.position.y = 0.03;
    scene.add(rings, bar, mark);
    S.label("you, at the house", [LISTEN, 2, 0.4], 0.7);
    S.label("85: ears can be harmed", [BAR0 + (BAR_LEN * NOISE_SAFE) / MAX_DB, 0.85, 4], 0.7);
    S.label("loudness at the house →", [BAR0 + 1.6, 0.85, 4], 0.5);
    const nameOf = S.label("", [0, 1.7, 0], 0.55);
    let src = 0,
      metres = 12,
      wallOn = false,
      two = false;
    const level = () => noiseLevel(NOISE_SOURCES[src].at1m, metres, wallOn, two),
      x0 = () => LISTEN - (2.2 + (8 * (Math.log10(metres) - Math.log10(3))) / (Math.log10(50) - Math.log10(3))),
      draw = () => {
        const x = x0(),
          db = level(),
          list = [];
        speaker.position.x = speaker2.position.x = x;
        speaker2.visible = two;
        nameOf.position.x = x;
        nameOf.userData.set(NOISE_SOURCES[src].name);
        wall.visible = wallOn;
        for (let k = 0; k < 7; k++) {
          const r = (2.2 * clock.t + k * 1.5) % 10.5,
            fade =
              (1 - r / 10.5) *
              (wallOn && x + r > LISTEN - 1.2 ? 0.25 : 1) *
              Math.min(1, 0.25 + NOISE_SOURCES[src].at1m / 110);
          list.push([x, 0, r, fade * 0.85]);
          if (two) list.push([x, 0.9, r, fade * 0.85]);
        }
        rings.userData.put(list);
        const len = (BAR_LEN * Math.max(db, 1)) / MAX_DB;
        bar.scale.x = len;
        bar.position.x = BAR0 + len / 2;
        bar.material.color.set(db >= NOISE_SAFE ? 0xff5b4a : db >= 65 ? 0xffc83d : 0x4fd18b);
        panel.set([`At the house: ${Math.round(db)} dB`, db >= NOISE_SAFE ? "above the 85 line" : "below the 85 line"]);
        S.say(
          `The ${NOISE_SOURCES[src].name.toLowerCase()} is ${Math.round(metres)} m away${wallOn ? ", with a wall in the way" : ""}. Three ways to a quieter street: a quieter source, more distance, or a wall in between. Every time the distance doubles, the sound drops by about 6 dB. A wall takes off about 10 dB.${two ? " Two speakers together are only 3 dB louder than one: decibels do not add like ordinary numbers." : ""} Numbers are for open ground. In a real street, sound bounces off walls and is louder. The distance is squeezed to fit, and the dB are typical values.`,
        );
      };
    S.slider("Distance", [3, 50, 12, 1], " m", (v) => {
      metres = v;
      draw();
    });
    S.buttons(NOISE_SOURCES.map((n, i) => [n.name, () => ((src = i), draw())]));
    S.buttons([clock.button]);
    S.toggle("Wall", false, (on) => {
      wallOn = on;
      draw();
    });
    S.toggle("Two speakers", false, (on) => {
      two = on;
      draw();
    });
    camera.position.set(1, 13, 12.5);
    S.orbit.target.set(1, 0, 1.2);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 26;
    S.frame(draw);
  },
};

// ---- How animals talk: a bat finds a moth with echoes -----------------------------------------------------------------
const BAT_PICTURE_SPEED = 4; // scene units a second: sound at 343 m a second, slowed about 85 times
const BAT_ROCK = 6.5; // metres from the bat to the rock
SIMS["bat-echo"] = {
  title: "A bat finds a moth with an echo",
  run(S) {
    const { T, scene, camera } = S,
      BAT_X = -4,
      rings = waveFronts(T, 6, 0xffd166, 0.2),
      echoes = waveFronts(T, 6, 0x6cf0c2, 0.2),
      mat = (c, extra) => new T.MeshStandardMaterial({ color: c, roughness: 0.9, ...extra }),
      bat = new T.Group(),
      moth = new T.Group(),
      rock = new T.Mesh(new T.SphereGeometry(0.9, 7, 5), mat(0x6b6560, { flatShading: true })),
      panel = mechText(S, [0, 0, 0], 0.0105, 3, true),
      said = S.label("", [BAT_X, 1.6, 0], 0.6);
    const wing = (group, c, w, sign) => {
      const m = new T.Mesh(new T.BoxGeometry(w, 0.04, 0.36), mat(c));
      m.position.set(0, 0, sign * (w / 2 + 0.12));
      m.rotation.set(0, 0, 0);
      const pivot = new T.Group();
      pivot.add(m);
      group.add(pivot);
      return pivot;
    };
    bat.add(new T.Mesh(new T.SphereGeometry(0.28, 14, 10), mat(0x9a8fb8)));
    moth.add(new T.Mesh(new T.CapsuleGeometry(0.11, 0.4, 4, 8).rotateX(Math.PI / 2), mat(0xc8a46a)));
    const wings = [
      wing(bat, 0x9a8fb8, 1.1, 1),
      wing(bat, 0x9a8fb8, 1.1, -1),
      wing(moth, 0xe3d3a8, 0.55, 1),
      wing(moth, 0xe3d3a8, 0.55, -1),
    ];
    bat.rotation.y = 0;
    bat.position.set(BAT_X, 0.8, 0);
    rock.position.set(BAT_X + BAT_ROCK, 0.5, 0.4);
    const floor = new T.Mesh(new T.CircleGeometry(9, 48).rotateX(-Math.PI / 2), mat(0x3b3748));
    floor.position.set(-0.5, 0, 0);
    rings.position.y = echoes.position.y = 0.03;
    scene.add(floor, rings, echoes, bat, moth, rock);
    S.label("bat", [BAT_X, 2.1, 0], 0.55);
    S.label("rock", [BAT_X + BAT_ROCK, 1.8, 0.4], 0.55);
    const mothName = S.label("moth", [0, 1.5, 0], 0.55);
    let d = 3,
      speed = 1,
      since = 0.7, // seconds since the call (in the slowed picture)
      flap = 0;
    const clock = { on: !S.calm },
      mothX = () => BAT_X + d,
      draw = () => {
        const v = BAT_PICTURE_SPEED,
          mx = mothX(),
          rx = BAT_X + BAT_ROCK,
          list = [],
          back = [],
          heard = [];
        if (since >= 0) list.push([BAT_X, 0, v * since, 0.85 * Math.max(0, 1 - (v * since) / 14)]);
        for (const [x, z, away, strength] of [
          [mx, 0, d, 0.5],
          [rx, 0.4, BAT_ROCK, 0.9],
        ]) {
          const r = v * (since - away / v);
          if (r > 0) back.push([x, z, r, strength * Math.max(0, 1 - r / (away + 3))]);
          if (r > away - 0.2 && r < away + 0.5) heard.push(away === d ? "moth" : "rock");
        }
        rings.userData.put(list);
        echoes.userData.put(back);
        moth.position.set(
          mx + (S.calm ? 0 : Math.sin(flap * 0.7) * 0.15),
          0.8 + (S.calm ? 0 : Math.sin(flap * 0.5) * 0.1),
          0,
        );
        mothName.position.set(mx, 1.5, 0);
        const beat = S.calm ? 0.5 : Math.sin(flap * 6),
          beatM = S.calm ? 0.5 : Math.sin(flap * 14);
        wings[0].rotation.x = wings[1].rotation.x = 0.7 * beat;
        wings[2].rotation.x = wings[3].rotation.x = 0.9 * beatM;
        wings[1].rotation.x *= -1;
        wings[3].rotation.x *= -1;
        said.userData.set(heard.length ? `echo from the ${heard[0]}!` : since >= 0 && since < 0.3 ? "click!" : "");
        panel.set([
          `Moth: ${d.toFixed(1)} m: echo after ${Math.round(((2 * d) / 343) * 1000)} ms`,
          `Rock: ${BAT_ROCK} m: echo after ${Math.round(((2 * BAT_ROCK) / 343) * 1000)} ms`,
          "ms = a thousandth of a second",
        ]);
      },
      call = () => (since = 0),
      say = () =>
        S.say(
          `The bat sends out a click, far too high for us to hear. The sound spreads out in rings (yellow). When it hits the moth or the rock, some bounces back as an echo (green). The bat hears the echo, and the time it took tells them how far away it is. A moth that is farther away gives a later echo. Here the sound is slowed about 85 times so that you can see it. In life the whole thing takes a few thousandths of a second. The cave is drawn flat. The moth's echo is weaker than the rock's because the moth is small.`,
        );
    S.slider("Moth distance", [1, 4, 3, 0.1], " m", (v) => {
      d = v;
      since = Math.max(since, 0.6);
      draw();
    });
    S.slider("Speed", [0.3, 1.5, 1, 0.1], "×", (v) => (speed = v));
    S.buttons([
      ["Click! 🦇", call],
      S.calm
        ? ["Step ▸", () => (since = since < 0 ? 0 : since + 0.4)]
        : ["⏸ Pause", (bt) => ((clock.on = !clock.on), (bt.textContent = clock.on ? "⏸ Pause" : "▶ Play"))],
    ]);
    say();
    camera.position.set(-0.5, 10, 11);
    S.orbit.target.set(-0.5, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    S.frame((dt) => {
      if (clock.on) {
        flap += dt;
        since += dt * speed;
        if (since > 4.5) since = -1.2; // a short quiet, then the bat clicks again
        if (since < 0 && since + dt * speed >= 0) since = 0;
      }
      draw();
    });
  },
};

// ---- Light fingerprints: a spectroscope bench ------------------------------------------------------------------------
// wavelengths in nanometres, from standard tables of spectral lines: [wavelength, how bright (0 to 1)]
const SPECTRA = [
  { name: "Bulb", glow: 0xffd9a0, kind: "smooth" },
  {
    name: "Sodium",
    glow: 0xffb21f,
    lines: [
      [589.0, 1],
      [589.6, 1],
    ],
  },
  {
    name: "Hydrogen",
    glow: 0xff7fa8,
    lines: [
      [656.3, 1],
      [486.1, 0.6],
      [434.0, 0.35],
      [410.2, 0.25],
    ],
  },
  {
    name: "Neon",
    glow: 0xff7a3a,
    lines: [
      [585.2, 0.8],
      [588.2, 0.5],
      [594.5, 0.4],
      [603.0, 0.5],
      [609.6, 0.5],
      [614.3, 0.8],
      [621.7, 0.5],
      [626.6, 0.7],
      [633.4, 0.6],
      [640.2, 1],
      [650.6, 0.8],
      [659.9, 0.4],
      [692.9, 0.6],
    ],
  },
  {
    name: "Sun",
    glow: 0xfff0b0,
    kind: "smooth",
    // dark lines: [wavelength, how dark]
    dark: [
      [393.4, 0.8],
      [396.8, 0.8],
      [430.8, 0.5],
      [434.0, 0.5],
      [486.1, 0.6],
      [518.4, 0.5],
      [527.0, 0.4],
      [589.0, 0.7],
      [656.3, 0.7],
    ],
  },
];
const SPEC_FROM = 380;
const SPEC_TO = 720;
// the strip of colours a spectroscope shows: the source's smooth band or bright lines, with dark lines taken out
const spectrumPaint = (cv, src, slit, sodium) => {
  const g = cv.getContext("2d"),
    [w, h] = [cv.width, cv.height],
    sigma = 0.7 + slit * 7, // how wide each line is drawn, in nm: a wide slit blurs the lines
    bell = (d) => Math.exp(-(d * d) / (2 * sigma * sigma)),
    dark = (src.dark || []).concat(sodium ? [[589.0, 0.95]] : []),
    img = g.createImageData(w, h);
  for (let x = 0; x < w; x++) {
    const nm = SPEC_FROM + (x / (w - 1)) * (SPEC_TO - SPEC_FROM),
      edge = Math.min(1, 0.25 + (nm - SPEC_FROM) / 40, 0.25 + (SPEC_TO - nm) / 25);
    let level = src.kind === "smooth" ? 0.85 : 0;
    for (const [at, b] of src.lines || [])
      level += b * bell(nm - at) * (sodium ? 0.15 : 1) * (src.lines.length > 4 ? 1 : 1.3);
    for (const [at, depth] of dark) level *= 1 - depth * bell(nm - at);
    const [r, gr, b] = waveColour(nm).map((c) => Math.round(255 * Math.min(1, c * level * edge * 1.1)));
    for (let y = 0; y < h; y++) img.data.set([r, gr, b, 255], (y * w + x) * 4);
  }
  g.putImageData(img, 0, 0);
};
SIMS["spectroscope-bench"] = {
  title: "A spectroscope: the fingerprint of light",
  run(S) {
    const { T, scene, camera } = S,
      cv = Object.assign(document.createElement("canvas"), { width: 512, height: 48 }),
      tex = new T.CanvasTexture(cv),
      strip = new T.Mesh(new T.PlaneGeometry(8, 1.2), new T.MeshBasicMaterial({ map: tex })),
      mat = (c, o = {}) => new T.MeshStandardMaterial({ color: c, roughness: 0.7, ...o }),
      lamp = new T.Mesh(
        new T.CylinderGeometry(0.55, 0.55, 1.1, 24).rotateZ(Math.PI / 2),
        mat(0x777777, { emissive: 0xffd9a0 }),
      ),
      plateA = new T.Mesh(new T.BoxGeometry(0.1, 1, 0.8), mat(0x3b3f4a)),
      plateB = new T.Mesh(new T.BoxGeometry(0.1, 1, 0.8), mat(0x3b3f4a)),
      disc = new T.Mesh(
        new T.CylinderGeometry(0.8, 0.8, 0.06, 40).rotateZ(Math.PI / 2),
        mat(0x9fd3ff, { transparent: true, opacity: 0.55 }),
      ),
      beam = new T.Mesh(new T.BoxGeometry(1, 0.05, 0.05), new T.MeshBasicMaterial({ color: 0xffffff })),
      fan = [380, 480, 580, 680].map((nm) => {
        const c = waveColour(nm),
          m = new T.Mesh(new T.BoxGeometry(1, 0.035, 0.035), new T.MeshBasicMaterial({ color: new T.Color(...c) }));
        scene.add(m);
        return m;
      }),
      cool = new T.Mesh(new T.BoxGeometry(0.6, 0.9, 0.9), mat(0xffd27a, { transparent: true, opacity: 0.35 })),
      panel = mechText(S, [0, 0, 0], 0.0105, 2, true);
    let pick = 0,
      slit = 0.15,
      sodium = false;
    strip.position.set(0, -1.6, 0);
    lamp.position.set(-4.3, 1.5, 0);
    beam.position.set(-2.9, 1.5, 0);
    beam.scale.x = 3.2;
    plateA.position.x = plateB.position.x = -1.5;
    disc.position.set(0, 1.5, 0);
    cool.position.set(-3.4, 1.5, 0);
    fan.forEach((m, i) => {
      // the coloured rays leave the disc and spread to their places on the strip below
      const from = new T.Vector3(0.2, 1.5, 0),
        to = new T.Vector3(-3.8 + (i + 0.5) * 2, -1, 0.05),
        v = to.clone().sub(from);
      m.position.copy(from).add(to).multiplyScalar(0.5);
      m.scale.x = v.length();
      m.rotation.z = Math.atan2(v.y, v.x);
    });
    scene.add(strip, lamp, plateA, plateB, disc, beam, cool);
    S.label("lamp", [-4.3, 2.4, 0], 0.55);
    S.label("slit", [-1.5, 2.55, 0], 0.5);
    S.label("disc (grating)", [0.4, 2.55, 0], 0.5);
    const coolName = S.label("cool gas", [-3.4, 0.55, 0], 0.5);
    S.label("violet", [-3.4, -2.55, 0], 0.5);
    S.label("red", [3.6, -2.55, 0], 0.5);
    for (const nm of [400, 500, 600, 700])
      S.label(`${nm}`, [-4 + ((nm - SPEC_FROM) / (SPEC_TO - SPEC_FROM)) * 8, -2.2, 0], 0.42);
    S.label("light colour in nm →", [0, -3, 0], 0.5);
    const draw = () => {
      const src = SPECTRA[pick];
      spectrumPaint(cv, src, slit, sodium);
      tex.needsUpdate = true;
      lamp.material.emissive.set(src.glow);
      plateA.position.y = 1.5 + 0.5 + slit * 0.6;
      plateB.position.y = 1.5 - 0.5 - slit * 0.6;
      cool.visible = coolName.visible = sodium;
      const kind =
        src.kind === "smooth" && !src.dark
          ? "smooth band"
          : src.kind === "smooth"
            ? "smooth, dark lines"
            : "bright lines";
      panel.set([`${src.name}: ${kind}`, `Slit: ${slit < 0.25 ? "narrow" : slit < 0.6 ? "middle" : "wide"}`]);
      S.say(
        [
          "A glowing bulb is hot and solid. It gives a smooth band of every colour, like a rainbow. It has no gaps.",
          "A sodium lamp (the orange street lamp) glows with just a pair of lines close together in yellow-orange. No other colours at all.",
          "Hydrogen, the lightest gas, gives a red line, a blue-green line and violet ones. Every element has its own pattern, like a fingerprint.",
          "Neon (red-orange signs) gives many lines, most of them in the orange and red.",
          "Sunlight is a smooth band with dark lines. Cooler gas in the Sun's outer layers takes away the same colours that the gas would give out when glowing. So the dark lines show what the Sun is made of. Cecilia Payne used this in 1925 to show that stars are mostly hydrogen. (The picture shows sunlight sent in by a mirror. Never look at the Sun.)",
        ][pick] +
          (sodium
            ? " Cool sodium gas in front takes away the yellow-orange: dark in the smooth band, dimmer in the lamp's lines."
            : "") +
          (slit > 0.4 ? " A wide slit smears the lines, and close ones run together." : "") +
          " The colours are only how a screen shows them: real light is not a picture.",
      );
    };
    S.buttons(SPECTRA.map((s, i) => [s.name, () => ((pick = i), draw())]));
    S.slider("Slit width", [0, 1, 0.15, 0.05], "", (v) => {
      slit = v;
      draw();
    });
    S.toggle("Cool sodium gas", false, (on) => {
      sodium = on;
      draw();
    });
    camera.position.set(0, 0, 12.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
  },
};

// ---- Invisible light: one wave, many names ---------------------------------------------------------------------------
// the bands of the family of light waves, by the size of one wave in metres (as log10 of metres): their edges are not sharp
const LIGHT_BANDS = [
  { name: "radio waves", top: 2, use: "radio, TV and mobile phone signals", color: 0x8ea6ff },
  { name: "microwaves", top: -1, use: "microwave ovens, Wi-Fi and radar", color: 0x6ee0a8 },
  { name: "infrared", top: -3, use: "the warmth you feel from a fire, and TV remotes", color: 0xff5a4a },
  { name: "visible light", top: -6.15, use: "what our eyes can see", color: 0xffe066 },
  { name: "ultraviolet", top: -6.42, use: "what burns skin in strong sunshine", color: 0xb48cff },
  { name: "X-rays", top: -8, use: "pictures of bones", color: 0xbfeaff },
];
// something about as long as one wave, for each size
const LIGHT_LIKE = [
  [2, "a cricket ground"],
  [0.5, "an auto-rickshaw"],
  [-1, "a mobile phone"],
  [-2, "a fingernail"],
  [-4, "the width of a hair"],
  [-5, "a speck of dust"],
  [-6, "a bacterium"],
  [-7, "a virus"],
  [-8.7, "a strand of DNA"],
  [-10, "an atom"],
];
const lightLength = (m) =>
  m >= 1
    ? `${+m.toPrecision(2)} m`
    : m >= 0.01
      ? `${+(m * 100).toPrecision(2)} cm`
      : m >= 0.001
        ? `${+(m * 1000).toPrecision(2)} mm`
        : m >= 1e-6
          ? `${+(m * 1e6).toPrecision(2)} µm`
          : `${+(m * 1e9).toPrecision(2)} nm`;
SIMS["one-wave-many-names"] = {
  title: "One wave, many names",
  run(S) {
    const { T, scene, camera } = S,
      [X0, X1, DECADES] = [-4, 4, 13],
      wave = waveCurve(T, 220, 0xffe066, 0.1),
      cv = Object.assign(document.createElement("canvas"), { width: 512, height: 24 }),
      tex = new T.CanvasTexture(cv),
      bar = new T.Mesh(new T.PlaneGeometry(X1 - X0, 0.36), new T.MeshBasicMaterial({ map: tex })),
      pointer = new T.Mesh(new T.ConeGeometry(0.17, 0.34, 3), new T.MeshBasicMaterial({ color: 0xffffff })),
      hand = new T.Mesh(new T.SphereGeometry(0.13, 12, 8), new T.MeshBasicMaterial({ color: 0xffffff })),
      panel = mechText(S, [0, 0, 0], 0.0105, 3, true),
      clock = waveClock(S, 0.08),
      g = cv.getContext("2d"),
      at = (log) => (2 - log) / DECADES; // share of the bar, from the radio end
    let s = 55,
      numbers = false;
    g.clearRect(0, 0, 512, 24);
    LIGHT_BANDS.forEach((b, i) => {
      const end = i + 1 < LIGHT_BANDS.length ? LIGHT_BANDS[i + 1].top : -11,
        [a, z] = [at(b.top) * 512, at(end) * 512],
        grad = g.createLinearGradient(a - 10, 0, z + 10, 0);
      grad.addColorStop(0, `rgba(255,255,255,0)`);
      grad.addColorStop(0.06, "#" + b.color.toString(16).padStart(6, "0"));
      grad.addColorStop(0.94, "#" + b.color.toString(16).padStart(6, "0"));
      grad.addColorStop(1, "rgba(255,255,255,0)");
      g.fillStyle = grad;
      g.fillRect(a - 10, 0, z - a + 20, 24);
    });
    bar.position.set(0, -2.2, 0);
    wave.position.y = 0.9;
    scene.add(wave, bar, pointer, hand);
    // the names sit under the bar, except the thin visible band, which has its name above
    for (const [i, b] of LIGHT_BANDS.entries()) {
      const end = i + 1 < LIGHT_BANDS.length ? LIGHT_BANDS[i + 1].top : -11,
        mid = X0 + ((at(b.top) + at(end)) / 2) * (X1 - X0);
      if (i < 3 || i === 5)
        S.label(b.name.replace(" waves", "").replace("visible light", "light"), [mid, -2.65, 0], 0.5);
    }
    S.label("light you can see", [X0 + at(-6.3) * (X1 - X0) + 0.2, -1.7, 0], 0.45);
    S.label("UV", [X0 + at(-7.2) * (X1 - X0) + 0.1, -2.65, 0], 0.5);
    S.label("each step along = 10 times shorter →", [0, -3.2, 0], 0.5);
    const loglen = () => 2 - (DECADES * s) / 100,
      draw = () => {
        const log = loglen(),
          m = 10 ** log,
          band = [...LIGHT_BANDS].reverse().find((b) => log <= b.top) || LIGHT_BANDS[0],
          like = LIGHT_LIKE.reduce((best, c) => (Math.abs(c[0] - log) < Math.abs(best[0] - log) ? c : best)),
          lam = 3.4 * 0.11 ** (s / 100), // drawn size of one wave: smaller as the waves get shorter (not to scale)
          speed = 2.4,
          nm = m * 1e9,
          packet = 1240 / nm; // energy of one packet of light in electron-volts
        wave.material.color.set(
          log < -6.15 && log > -6.42 ? new T.Color(...waveColour(Math.max(380, Math.min(700, nm)))) : band.color,
        );
        wave.userData.put(-4, 4, (x) => 0.55 * Math.sin((2 * Math.PI * (x - speed * clock.t)) / lam));
        hand.position.set(-4, 0.9 + 0.55 * Math.sin((2 * Math.PI * (-4 - speed * clock.t)) / lam), 0);
        pointer.position.set(X0 + at(log) * (X1 - X0), -1.9, 0.01);
        pointer.rotation.z = Math.PI;
        panel.set([
          `${band.name}`,
          `one wave: ${lightLength(m)}`,
          numbers
            ? `a packet: ${packet >= 1000 ? +(packet / 1000).toPrecision(2) + " keV" : packet >= 0.01 ? +packet.toPrecision(2) + " eV" : packet.toExponential(0) + " eV"}`
            : "",
        ]);
        S.say(
          `This is ${band.name}: ${band.use}. One wave is about ${lightLength(m)} long, about as long as ${like[1]}. Light of every kind is the same sort of wave. Only the length of one wave is different. A shorter wave needs a faster shake, so look at the white dot shake faster as the waves get shorter.${numbers ? " Shorter waves also come in bigger packets of energy: that is why X-rays can pass through you and harm cells, and radio cannot." : ""} The edges between the names are not sharp: one fades into the next. Drawn here: the waves are not to scale, only the order. The colours of the invisible bands are just labels.`,
        );
      };
    S.slider("Wave size", [0, 100, 55, 1], "", (v) => {
      s = v;
      draw();
    });
    S.buttons([clock.button]);
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      draw();
    });
    camera.position.set(0, -0.3, 10.8);
    S.orbit.target.set(0, -0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    S.frame(draw);
  },
};

// ---- Transparent, translucent, opaque: layers of sheets --------------------------------------------------------------
// how much of the light each layer lets through (example values for thin sheets)
const LAYER_SHEETS = [
  { name: "Tissue", pass: 0.6, color: 0xf6d6e4, opacity: 0.4 },
  { name: "Paper", pass: 0.5, color: 0xf2f0e6, opacity: 0.8 },
  { name: "Polythene", pass: 0.9, color: 0xd6ecff, opacity: 0.18 },
];
// a drawing on the card behind the sheets: a sun over a hill
const layerPicture = (T) => {
  const c = Object.assign(document.createElement("canvas"), { width: 128, height: 128 }),
    g = c.getContext("2d");
  g.fillStyle = "#9fd4ff";
  g.fillRect(0, 0, 128, 128);
  g.fillStyle = "#ffcf3a";
  g.beginPath();
  g.arc(88, 36, 20, 0, 7);
  g.fill();
  g.fillStyle = "#3f9a4d";
  g.beginPath();
  g.arc(48, 150, 80, 0, 7);
  g.fill();
  g.fillStyle = "#d9552b";
  g.fillRect(70, 78, 30, 26);
  return new T.CanvasTexture(c);
};
SIMS["layers-and-light"] = {
  title: "Layers and light",
  run(S) {
    const { T, scene, camera } = S,
      [TORCH, FIRST, GAP, SCREEN] = [-5, -2.6, 0.75, 4.6],
      mat = (c, o = {}) => new T.MeshStandardMaterial({ color: c, roughness: 0.8, ...o }),
      torch = new T.Mesh(
        new T.CylinderGeometry(0.35, 0.5, 1.2, 20).rotateZ(-Math.PI / 2),
        mat(0x888d99, { emissive: 0xffe9a8 }),
      ),
      screen = new T.Mesh(
        new T.PlaneGeometry(2.6, 2.6),
        new T.MeshBasicMaterial({ map: layerPicture(T), color: 0xffffff }),
      ),
      bar = new T.Mesh(new T.BoxGeometry(1, 0.3, 0.3), new T.MeshBasicMaterial({ color: 0xffe066 })),
      sheets = Array.from({ length: 6 }, (_, i) => {
        const m = new T.Mesh(new T.BoxGeometry(0.06, 2.2, 2.2), mat(0xffffff, { transparent: true }));
        m.position.set(FIRST + i * GAP, 0.2, 0);
        scene.add(m);
        return m;
      }),
      pieces = Array.from({ length: 7 }, () => {
        const m = new T.Mesh(
          new T.BoxGeometry(1, 0.1, 0.1),
          new T.MeshBasicMaterial({ color: 0xffe066, transparent: true }),
        );
        scene.add(m);
        return m;
      }),
      panel = mechText(S, [0, 0, 0], 0.0105, 2, true);
    let kind = 1,
      count = 2;
    torch.position.set(TORCH, 0.2, 0);
    screen.position.set(SCREEN, 0.2, -0.1);
    bar.position.y = -2.2;
    scene.add(torch, screen, bar);
    S.label("torch", [TORCH, 1.2, 0], 0.55);
    S.label("drawing on a card", [SCREEN, 1.9, 0], 0.55);
    S.label("sheets", [FIRST + 1.9, 1.85, 0], 0.55);
    S.label("light that gets through →", [0, -2.75, 0], 0.55);
    const draw = () => {
      const { pass, color, opacity, name } = LAYER_SHEETS[kind];
      let light = 1,
        x = TORCH + 0.6;
      pieces.forEach((p, i) => {
        const end = i < count ? sheets[i].position.x : SCREEN,
          stop = i <= count;
        p.visible = stop;
        if (stop) {
          p.scale.x = end - x;
          p.position.set((x + end) / 2, 0.2, 0);
          p.material.opacity = 0.15 + 0.85 * light;
          p.scale.y = p.scale.z = 0.4 + 2.6 * light;
        }
        x = end;
        if (i < count) light *= pass;
      });
      light = 1;
      sheets.forEach((sh, i) => {
        sh.visible = i < count;
        sh.material.color.set(color);
        sh.material.opacity = opacity;
        sh.material.emissive.set(0xffc060);
        sh.material.emissiveIntensity = i < count ? light * (1 - pass) * 0.9 : 0;
        if (i < count) light *= pass;
      });
      screen.material.color.setScalar(0.12 + 0.88 * light);
      bar.scale.x = Math.max(0.01, light * 8);
      bar.position.x = -4 + (light * 8) / 2;
      panel.set([
        `${count} ${count === 1 ? "layer" : "layers"} of ${name.toLowerCase()}`,
        `${Math.round(light * 100)} of every 100 get through`,
      ]);
      S.say(
        `Each layer of ${name.toLowerCase()} lets through the same share of the light, about ${Math.round(pass * 100)} in every 100. So more layers let less through, ${count > 1 ? `and with ${count} layers only about ${Math.round(light * 100)} in 100 are left` : "but never all of it at once"}. The light that is stopped is not used up: the sheet soaks some up and warms a little (the sheets glow where they take it), and scatters some in all directions inside it. Thin sheets let light through but blur the picture behind: that is translucent. The shares here are examples: real sheets differ.`,
      );
    };
    S.slider("Layers", [0, 6, 2, 1], "", (v) => {
      count = v;
      draw();
    });
    S.buttons(LAYER_SHEETS.map((m, i) => [m.name, () => ((kind = i), draw())]));
    camera.position.set(-5, 2.6, 12);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
  },
};
