/* 3D scenes about the nucleus and about how a body moves: nuclei you build, a decay chain you walk, the hill of binding energy,
   touching and pushing pairs, a steady chain reaction, the threads inside a muscle and three kinds of skeleton (lists:
   app/content/3d_sims/batch10.md and batch02.md). Engine and the way a scene is written: 12-sim-engine.js. Name tags come from
   life4Name and life4Lift (12-sims-life4.js); simDrag and the small pieces are in 12-sims-00-shared.js. */

// a ball of one colour, put in place
const n8Ball = (T, r, color, at = [0, 0, 0], extra) => simShape(T, new T.SphereGeometry(r, 18, 12), color, at, extra);
// a round glow that always faces the child
const n8Glow = (T, rgb, size) => {
  const sp = new T.Sprite(
    new T.SpriteMaterial({
      map: simFade(T, [
        [0, `rgba(${rgb},.4)`],
        [1, `rgba(${rgb},0)`],
      ]),
      transparent: true,
      depthWrite: false,
    }),
  );
  sp.scale.setScalar(size);
  return sp;
};
// the frame's own movement of a number towards a goal (at once when the child asked for calm)
const n8Chase = (S, from, goal, dt, speed = 6) => (S.calm ? goal : from + (goal - from) * Math.min(1, dt * speed));

// the first twenty elements: names, and how many neutrons the stable kinds (isotopes) have
const N8_NAMES = [
  "Hydrogen",
  "Helium",
  "Lithium",
  "Beryllium",
  "Boron",
  "Carbon",
  "Nitrogen",
  "Oxygen",
  "Fluorine",
  "Neon",
  "Sodium",
  "Magnesium",
  "Aluminium",
  "Silicon",
  "Phosphorus",
  "Sulphur",
  "Chlorine",
  "Argon",
  "Potassium",
  "Calcium",
];
const N8_STABLE = [
  [0, 1],
  [1, 2],
  [3, 4],
  [5],
  [5, 6],
  [6, 7],
  [7, 8],
  [8, 9, 10],
  [10],
  [10, 11, 12],
  [12],
  [12, 13, 14],
  [14],
  [14, 15, 16],
  [16],
  [16, 17, 18, 20],
  [18, 20],
  [18, 20, 22],
  [20, 22],
  [20, 22, 23, 24, 26, 28],
];
// what is worth saying about a few unstable kinds, keyed "protons-neutrons"
const N8_KNOWN = {
  "1-2": "Hydrogen-3 is unstable. Half of it changes in about 12 years.",
  "6-8": "Carbon-14 is unstable. Half of it changes in 5,730 years: that is how old wood is dated.",
  "19-21": "Potassium-40 is unstable, but very slow. It is in bananas, and in you.",
};

SIMS["isotope-beads"] = {
  title: "Build a nucleus, bead by bead",
  run(S) {
    const { T, scene, camera } = S,
      matP = simMat(T, 0xe5484d, 0.45),
      matN = simMat(T, 0x9fb0c8, 0.45),
      beads = Array.from({ length: 50 }, () => n8Ball(T, 0.31, 0xffffff)),
      nucleus = new T.Group(),
      haloOk = n8Glow(T, "110,255,160", 6.5),
      haloNo = n8Glow(T, "255,170,70", 6.5),
      // places for the beads, packed like oranges in a pile, nearest the middle first
      slots = (() => {
        const out = [];
        for (let i = -4; i <= 4; i++)
          for (let j = -4; j <= 4; j++)
            for (let k = -4; k <= 4; k++)
              if ((i + j + k) % 2 === 0) out.push(new T.Vector3(i, j, k).multiplyScalar(0.62 / Math.SQRT2));
        return out.sort((a, b) => a.length() - b.length() || a.x - b.x || a.y - b.y).slice(0, 50);
      })(),
      dots = [],
      tag = life4Name(S, "Carbon-12", [0, 2.3, 0]),
      state = life4Name(S, "Stable", [0, -2.3, 0]),
      model = life4Name(S, "A model, not marbles", [0, -3.1, 0], 0.5),
      chart = new T.Group(),
      cx = 3.1,
      cy = 0,
      at = (z, n) => [cx + (z - 10.5) * 0.2, cy + (n - 15) * 0.16, 0],
      marker = new T.Mesh(new T.TorusGeometry(0.15, 0.04, 8, 20), new T.MeshBasicMaterial({ color: 0xffd23c }));
    let protons = 6,
      neutrons = 6,
      showChart = false;
    nucleus.add(...beads, haloOk, haloNo);
    scene.add(nucleus, chart);
    // the chart of stable kinds: a green dot at each place where a nucleus lasts
    N8_STABLE.forEach((list, z) => list.forEach((n) => dots.push(n8Ball(T, 0.075, 0x6ee7a0, at(z + 1, n)))));
    chart.add(
      ...dots,
      marker,
      life4Name(S, "Protons →", [cx, cy - 2.75, 0], 0.5),
      life4Name(S, "↑ Neutrons", [cx - 1.3, cy + 2.45, 0], 0.5),
      life4Name(S, "Green dots: stable", [cx - 0.55, cy + 1.7, 0], 0.5),
    );
    // a key to the two colours
    scene.add(n8Ball(T, 0.2, 0xe5484d, [-2.3, 3.4, 0]), n8Ball(T, 0.2, 0x9fb0c8, [0.2, 3.4, 0]));
    life4Name(S, "Proton", [-1.35, 3.4, 0], 0.5);
    life4Name(S, "Neutron", [1.3, 3.4, 0], 0.5);
    camera.position.set(0, 0.2, 13);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const draw = () => {
      const total = protons + neutrons,
        pair = 2 * Math.min(protons, neutrons),
        cut = slots.slice(0, total),
        mid = cut.reduce((m, v) => m.add(v), new T.Vector3()).divideScalar(total || 1);
      beads.forEach((b, i) => {
        b.visible = i < total;
        if (!b.visible) return;
        b.position.copy(cut[i]).sub(mid);
        // beads take turns, proton then neutron, until one kind runs out
        b.material = (i < pair ? i % 2 === 0 : protons > neutrons) ? matP : matN;
      });
      const name = N8_NAMES[protons - 1],
        stable = N8_STABLE[protons - 1].includes(neutrons),
        list = N8_STABLE[protons - 1];
      tag.userData.set(`${name}-${total}`);
      state.userData.set(stable ? "Stable" : "Unstable");
      haloOk.visible = stable;
      haloNo.visible = !stable;
      marker.position.set(...at(protons, neutrons));
      chart.visible = showChart;
      nucleus.position.x = showChart ? -2.5 : 0;
      for (const l of [tag, state, model]) l.position.x = nucleus.position.x;
      S.say(
        stable
          ? `${name}-${total} is stable: it lasts for ever. ${protons} protons make it ${name}.`
          : N8_KNOWN[`${protons}-${neutrons}`] ||
              `${name}-${total} is unstable: ${neutrons < Math.min(...list) ? "too few" : "too many"} neutrons. It changes by itself, one day. Try ${list[0]} neutrons.`,
      );
    };
    S.slider("Protons", [1, 20, 6, 1], "", (v) => ((protons = v), draw()));
    S.slider("Neutrons", [0, 30, 6, 1], "", (v) => ((neutrons = v), draw()));
    S.toggle("Chart of stable ones", false, (on) => ((showChart = on), draw()));
    S.frame((dt) => S.calm || (nucleus.rotation.y += dt * 0.5));
  },
};

// the steps from uranium-238 down to lead-206, as [protons, neutrons, how it got here]
const N8_CHAIN = [
  [92, 146, ""],
  [90, 144, "a"],
  [91, 143, "b"],
  [92, 142, "b"],
  [90, 140, "a"],
  [88, 138, "a"],
  [86, 136, "a"],
  [84, 134, "a"],
  [82, 132, "a"],
  [83, 131, "b"],
  [84, 130, "b"],
  [82, 128, "a"],
  [83, 127, "b"],
  [84, 126, "b"],
  [82, 124, "a"],
];
const N8_ROWS = [
  "Lead",
  "Bismuth",
  "Polonium",
  "Astatine",
  "Radon",
  "Francium",
  "Radium",
  "Actinium",
  "Thorium",
  "Protactinium",
  "Uranium",
];

SIMS["decay-chain-walk"] = {
  title: "Walk the decay chain: uranium to lead",
  run(S) {
    const { T, scene, camera } = S,
      TILE = 0.5,
      x = (n) => (n - 135) * TILE,
      y = (z) => (z - 87) * TILE,
      tiles = N8_CHAIN.map(([z, n], i) =>
        simShape(T, new T.BoxGeometry(TILE * 0.86, TILE * 0.86, 0.12), i === 14 ? 0x4ade80 : 0x2c3b5e, [x(n), y(z), 0]),
      ),
      rods = N8_CHAIN.slice(1).map(([z, n, kind], i) => {
        const [z0, n0] = N8_CHAIN[i],
          rod = simRod(
            T,
            [x(n0), y(z0), 0.1],
            [x(n), y(z), 0.1],
            0.05,
            new T.MeshBasicMaterial({ color: kind === "a" ? 0xffd23c : 0x5cc8ff }),
          );
        scene.add(rod);
        return rod;
      }),
      marker = n8Ball(T, 0.26, 0xffffff, [0, 0, 0.2], { emissive: 0xffffff, emissiveIntensity: 0.6 }),
      glow = n8Glow(T, "255,255,255", 1.6),
      name = life4Name(S, "Protactinium-234", [0, 3.2, 0], 0.6),
      kind = life4Name(S, "Start", [0, 3.9, 0], 0.55);
    let step = 0,
      shown = 0;
    // a faint square for each place on the map, so the chain walks over a chart of all the kinds
    for (let z = 82; z <= 92; z++)
      for (let n = 124; n <= 146; n++)
        if (!N8_CHAIN.some(([a, b]) => a === z && b === n))
          scene.add(simShape(T, new T.BoxGeometry(TILE * 0.86, TILE * 0.86, 0.04), 0x1a2644, [x(n), y(z), -0.04]));
    scene.add(...tiles, marker, glow);
    N8_ROWS.forEach((r, i) => life4Name(S, r, [x(124) - 1.55 - (r.length > 9 ? 0.25 : 0), y(82 + i), 0], 0.5));
    life4Name(S, "124 neutrons", [x(124) + 0.3, y(82) - 0.65, 0], 0.5);
    life4Name(S, "146 neutrons", [x(146) - 0.4, y(82) - 0.65, 0], 0.5);
    life4Name(S, "Alpha", [x(143), y(85) - 0.1, 0], 0.5);
    life4Name(S, "Beta", [x(143), y(85) - 0.8, 0], 0.5);
    scene.add(
      simRod(
        T,
        [x(141) - 0.1, y(85) - 0.1, 0],
        [x(141.8), y(85) - 0.1, 0],
        0.06,
        new T.MeshBasicMaterial({ color: 0xffd23c }),
      ),
      simRod(
        T,
        [x(141) - 0.1, y(85) - 0.8, 0],
        [x(141.8), y(85) - 0.8, 0],
        0.06,
        new T.MeshBasicMaterial({ color: 0x5cc8ff }),
      ),
    );
    camera.position.set(0.8, 0.4, 15);
    S.orbit.target.set(0.8, 0.4, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const words = (i) => {
      const [z, , how] = N8_CHAIN[i],
        elem = N8_ROWS[z - 82];
      if (i === 0)
        return "Uranium-238 has 92 protons. It is unstable: one day it throws something out. On average that takes billions of years.";
      if (i === 14) return "Lead-206 is stable. The chain stops, 14 steps from uranium. Each step waits its own time.";
      return (
        (how === "a"
          ? "Alpha: 2 protons and 2 neutrons fly out, so 2 fewer protons."
          : "Beta: a neutron turns into a proton, so 1 more proton.") +
        (z === 88 ? " Now radium: Marie Curie found it in 1898." : ` Now it is ${elem}.`)
      );
    };
    const draw = () => {
      const [z, n, how] = N8_CHAIN[step];
      name.userData.set(`${N8_ROWS[z - 82]}-${z + n}`);
      kind.userData.set(
        step === 0 ? "Start" : step === 14 ? "Stable: the end" : how === "a" ? "Alpha: gold step" : "Beta: blue step",
      );
      rods.forEach((r, i) => (r.visible = i < step));
      tiles.forEach((t, i) =>
        t.material.color.setHex(i === 14 ? (step === 14 ? 0x4ade80 : 0x20503a) : i <= step ? 0x6d7fb0 : 0x2c3b5e),
      );
      S.say(words(step));
    };
    S.frame((dt) => {
      shown = n8Chase(S, shown, step, dt, 5);
      const a = Math.floor(shown),
        b = Math.min(14, a + 1),
        k = shown - a,
        px = simMix(x(N8_CHAIN[a][1]), x(N8_CHAIN[b][1]), k),
        py = simMix(y(N8_CHAIN[a][0]), y(N8_CHAIN[b][0]), k);
      marker.position.set(px, py, 0.2);
      glow.position.set(px, py, 0.3);
      name.position.set(px, py + 0.65, 0);
    });
    const go = S.slider("Step", [0, 14, 0, 1], "", (v) => ((step = v), draw()));
    S.buttons([
      ["Back", () => go.set(Math.max(0, step - 1))],
      ["Next step", () => go.set(Math.min(14, step + 1))],
    ]);
  },
};

// how tightly each particle is held in a nucleus of A particles (measured values, in the books' unit MeV; the line joins them)
const N8_HOLD = [
  [1, 0],
  [2, 1.11],
  [3, 2.57],
  [4, 7.07],
  [6, 5.33],
  [9, 6.46],
  [12, 7.68],
  [16, 7.98],
  [20, 8.03],
  [28, 8.45],
  [40, 8.55],
  [56, 8.79],
  [62, 8.79],
  [90, 8.71],
  [120, 8.51],
  [140, 8.38],
  [184, 7.98],
  [208, 7.87],
  [238, 7.57],
  [240, 7.56],
];
const n8Hold = (a) => {
  const i = Math.max(
      1,
      N8_HOLD.findIndex(([n]) => n >= a),
    ),
    [a0, h0] = N8_HOLD[i - 1],
    [a1, h1] = N8_HOLD[i];
  return simMix(h0, h1, simSpan(a, a0, a1));
};

SIMS["binding-hill"] = {
  title: "The hill: why joining and splitting give out energy",
  run(S) {
    const { T, scene, camera } = S,
      X0 = -5,
      X1 = 8.6,
      FLOOR = -1.6,
      BARS = [4.9, 6.6],
      px = (a) => X0 + X1 * Math.sqrt(a / 240),
      py = (a) => FLOOR + n8Hold(a) * 0.45,
      top = Array.from({ length: 140 }, (_, i) => Math.max(1, 240 * (i / 139) ** 2)),
      shape = new T.Shape(),
      marble = n8Ball(T, 0.3, 0xffffff, [0, 0, 1.2], { emissive: 0xffffff, emissiveIntensity: 0.5 }),
      mark = life4Name(S, "12 particles", [0, 0, 1.2], 0.55),
      bars = BARS.map((x) => {
        const bar = simShape(T, new T.BoxGeometry(0.8, 1, 0.12), 0x4ade80, [x, 0, 0.3]);
        scene.add(bar);
        return bar;
      }),
      verdicts = BARS.map((x) => life4Name(S, "Gives out", [x, -0.6, 0.3], 0.42)),
      numbers = BARS.map((x) => life4Name(S, "", [x, 3.1, 0], 0.42));
    let a = 12,
      showNumbers = false,
      slide;
    shape.moveTo(X0, FLOOR);
    top.forEach((t) => shape.lineTo(px(t), py(t)));
    shape.lineTo(X0 + X1, FLOOR);
    scene.add(
      simShape(T, new T.ExtrudeGeometry(shape, { depth: 1, bevelEnabled: false }), 0x2a3f6d, [0, 0, 0]),
      simTube(
        T,
        top.map((t) => [px(t), py(t), 1.02]),
        0.06,
        new T.MeshBasicMaterial({ color: 0xffd23c }),
        200,
      ),
      marble,
    );
    // the three landmarks: a gold dot on the hill, a thin line down to its name inside the hill
    [
      [4, "Helium-4"],
      [56, "Iron: the top"],
      [235, "Uranium-235"],
    ].forEach(([m, name]) => {
      scene.add(n8Ball(T, 0.12, 0xffd23c, [px(m), py(m), 1.05]));
      life4Name(S, name, [px(m) - (m > 100 ? 0.3 : 0), py(m) + 0.65, 1.05], 0.5);
    });
    life4Name(S, "If it joins", [BARS[0], 3.65, 0], 0.48);
    life4Name(S, "If it splits", [BARS[1], 3.65, 0], 0.48);
    camera.position.set(1.3, 0.6, 12.8);
    S.orbit.target.set(1.3, 0.6, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const draw = () => {
      const here = n8Hold(a),
        // how much more tightly each particle is held after joining with a twin, or after splitting in two
        gain = [n8Hold(Math.min(240, a * 2)) - here, n8Hold(Math.max(1, a / 2)) - here];
      marble.position.set(px(a), py(a) + 0.3, 1.2);
      mark.position.set(px(a), py(a) - 0.95, 1.2);
      mark.userData.set(a === 1 ? "1 particle" : `${a} particles`);
      bars.forEach((bar, i) => {
        const h = simClamp(gain[i] * 0.4, -1.4, 2.3);
        bar.visible = Math.abs(h) > 0.03;
        bar.scale.y = Math.abs(h) || 0.01;
        bar.position.y = 1.0 + h / 2;
        bar.material.color.setHex(h >= 0 ? 0x4ade80 : 0xf87171);
        verdicts[i].userData.set(gain[i] > 0.05 ? "Gives out" : gain[i] < -0.05 ? "Takes in" : "Nothing");
        numbers[i].userData.set(showNumbers ? `${gain[i] > 0.05 ? "+" : ""}${+gain[i].toFixed(1) || 0} MeV` : "");
      });
      S.say(
        a < 30
          ? "A small nucleus: joining with a twin gives out lots of energy. This is how the Sun shines."
          : a > 110
            ? "A big nucleus: splitting in two gives out energy. This is how a nuclear power station works."
            : "Near iron the hill tops out. Joining or splitting gives out almost nothing here.",
      );
    };
    simDrag(S, {
      where: () => [marble.position.x, marble.position.y],
      reach: 1.3,
      move: (x) => slide.set(Math.round(simClamp(240 * ((x - X0) / X1) ** 2, 1, 240))),
    });
    slide = S.slider("Particles in the nucleus", [1, 240, 12, 1], "", (v) => ((a = v), draw()));
    S.buttons([
      ["Join with a twin", () => slide.set(Math.min(240, a * 2))],
      ["Split in two", () => slide.set(Math.max(1, Math.round(a / 2)))],
    ]);
    S.toggle("Numbers", false, (on) => ((showNumbers = on), draw()));
  },
};

// places for n coins of width 1: a round block (hexagon rings, packed like bangles on a table), a line, or a ring
const n8CoinSpots = (n, shape) => {
  if (shape === "line") return Array.from({ length: n }, (_, i) => [i - (n - 1) / 2, 0]);
  if (shape === "ring" && n > 2)
    return Array.from({ length: n }, (_, i) => {
      const r = 0.5 / Math.sin(Math.PI / n);
      return [r * Math.cos((i / n) * 2 * Math.PI), r * Math.sin((i / n) * 2 * Math.PI)];
    });
  const all = [];
  for (let i = -5; i <= 5; i++) for (let j = -5; j <= 5; j++) all.push([i + j / 2, (j * Math.sqrt(3)) / 2]);
  return all
    .sort((p, q) => Math.hypot(...p) - Math.hypot(...q) || Math.atan2(p[1], p[0]) - Math.atan2(q[1], q[0]))
    .slice(0, n);
};

SIMS["touching-coins"] = {
  title: "Touching pairs and pushing pairs",
  run(S) {
    const { T, scene, camera } = S,
      matP = simMat(T, 0xe5484d, 0.5),
      matN = simMat(T, 0x9fb0c8, 0.5),
      coins = Array.from({ length: 61 }, () => {
        const c = new T.Mesh(new T.CylinderGeometry(0.46, 0.46, 0.2, 24), matN);
        c.rotation.x = Math.PI / 2;
        return c;
      }),
      pile = new T.Group(),
      line = (color, opacity) => {
        const geo = new T.BufferGeometry();
        geo.setAttribute("position", new T.BufferAttribute(new Float32Array(1830 * 6), 3));
        return new T.LineSegments(geo, new T.LineBasicMaterial({ color, transparent: true, opacity }));
      },
      holds = line(0xffffff, 0.9),
      pushes = line(0xff6b6b, 0.22),
      BAR_X = [1.7, 3.6, 5.5],
      bars = [0x4ade80, 0xf87171, 0xffd23c].map((color, i) => {
        const bar = simShape(T, new T.BoxGeometry(0.9, 1, 0.12), color, [BAR_X[i], 0, 0]);
        scene.add(bar);
        return bar;
      }),
      numbers = BAR_X.map((x) => life4Name(S, "0", [x, 0, 0.2], 0.5));
    let n = 19,
      share = 50,
      shape = "block";
    pile.add(...coins);
    scene.add(pile);
    pile.add(holds, pushes);
    life4Name(S, "A counting model", [3.6, 3.95, 0], 0.5);
    life4Name(S, "Holds", [BAR_X[0], -1.3, 0], 0.45);
    life4Name(S, "Pushes ÷ 5", [BAR_X[1], -1.3, 0], 0.45);
    life4Name(S, "Per piece", [BAR_X[2], -1.3, 0], 0.45);
    camera.position.set(-0.4, 0.8, 13);
    S.orbit.target.set(-0.4, 0.8, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const draw = () => {
      const spots = n8CoinSpots(n, shape),
        mid = spots.reduce((m, [x, y]) => [m[0] + x / n, m[1] + y / n], [0, 0]),
        reach = Math.max(...spots.map(([x, y]) => Math.hypot(x - mid[0], y - mid[1]))) + 0.5,
        fit = Math.min(1, 3.0 / reach),
        proton = spots.map((_, i) => Math.floor(((i + 1) * share) / 100) > Math.floor((i * share) / 100)),
        pos = (i) => [spots[i][0] - mid[0], spots[i][1] - mid[1]],
        touch = [],
        push = [];
      pile.scale.setScalar(fit);
      pile.position.set(-3.2, 1.0, 0);
      coins.forEach((c, i) => {
        c.visible = i < n;
        if (!c.visible) return;
        c.position.set(...pos(i), 0);
        c.material = proton[i] ? matP : matN;
      });
      for (let i = 0; i < n; i++)
        for (let j = i + 1; j < n; j++) {
          if (Math.hypot(spots[i][0] - spots[j][0], spots[i][1] - spots[j][1]) < 1.02) touch.push(i, j);
          if (proton[i] && proton[j]) push.push(i, j);
        }
      const fill = (obj, pairs, z) => {
        const a = obj.geometry.attributes.position;
        pairs.forEach((k, m) => a.setXYZ(m, ...pos(k), z));
        obj.geometry.setDrawRange(0, pairs.length);
        a.needsUpdate = true;
      };
      fill(holds, touch, 0.15);
      fill(pushes, push, 0.14);
      const hold = touch.length / 2,
        shove = push.length / 2,
        each = (hold - shove / 5) / n,
        vals = [hold, shove / 5, each * 25];
      bars.forEach((bar, i) => {
        const h = simClamp(vals[i] * 0.022, 0, 3.4);
        bar.scale.y = h || 0.01;
        bar.position.y = -0.8 + h / 2;
        numbers[i].position.y = -0.8 + h + 0.45;
      });
      numbers[0].userData.set(`${hold}`);
      numbers[1].userData.set(`${Math.round(shove / 5)}`);
      numbers[2].userData.set(each.toFixed(1));
      S.say(
        `${hold} touching pairs hold it. ${shove} proton pairs push, each counting a fifth.` +
          (shape !== "block"
            ? " Few coins touch, so each one is held less."
            : each < 1.3 && n > 30
              ? " The pushes win more as it grows."
              : " Try more pieces, or fewer protons."),
      );
    };
    S.slider("Pieces", [2, 61, 19, 1], "", (v) => ((n = v), draw()));
    S.slider("Protons", [0, 100, 50, 10], "%", (v) => ((share = v), draw()));
    S.buttons([
      ["Block", () => ((shape = "block"), draw())],
      ["Line", () => ((shape = "line"), draw())],
      ["Ring", () => ((shape = "ring"), draw())],
    ]);
  },
};

// a small reactor core, flat: eight columns and five rows of uranium atoms, three control rods hanging between the columns, and
// neutrons flying about. Fast neutrons seldom split an atom; slow ones (slowed by water) split it easily; a rod swallows any
// neutron that touches it. Each split frees two or three fast neutrons
const N8_RODS = [-2, 0, 2];
const n8ReactorNew = () => ({
  atoms: Array.from({ length: 40 }, (_, i) => ({ x: (i % 8) - 3.5, y: Math.floor(i / 8) - 2, spent: 0 })),
  n: [],
  time: 0,
});
const n8ReactorShoot = (st, rnd, count = 1) => {
  for (let i = 0; i < count; i++) {
    const a = rnd() * 7;
    st.n.push({ x: -3.9, y: (rnd() - 0.5) * 4, vx: Math.cos(a) * 3.4, vy: Math.sin(a) * 3.4, slow: false });
  }
};
// one short moment; rods 0 to 1 (how far they are lowered), water 0 to 1; gives how many atoms split
const n8ReactorStep = (st, dt, rods, water, rnd) => {
  let splits = 0;
  const born = [];
  st.time += dt;
  st.atoms.forEach((a) => a.spent && (a.spent = Math.max(0, a.spent - dt)));
  st.n = st.n.filter((p) => {
    const speed = p.slow ? 1.4 : 3.4,
      step = speed * dt;
    if (!p.slow && rnd() < water * 8 * dt) {
      p.slow = true;
      const k = 1.4 / 3.4;
      p.vx *= k;
      p.vy *= k;
    }
    p.x += p.vx * dt;
    p.y += p.vy * dt;
    if (Math.abs(p.x) > 4 || Math.abs(p.y) > 2.5) return false; // it left the core
    if (rnd() < water * 0.12 * dt) return false; // water soaks up a few
    for (const rx of N8_RODS) if (Math.abs(p.x - rx) < 0.14 && p.y > 2.5 - rods * 5 && rnd() < 0.9) return false;
    const atom = st.atoms.find((a) => !a.spent && Math.hypot(a.x - p.x, a.y - p.y) < 0.4);
    if (atom && rnd() < 1 - Math.exp(-(p.slow ? 6 : 0.4) * step)) {
      atom.spent = 0.4;
      splits++;
      const out = rnd() < 0.4 ? 3 : 2;
      for (let i = 0; i < out; i++) {
        const a = rnd() * 7;
        born.push({ x: atom.x, y: atom.y, vx: Math.cos(a) * 3.4, vy: Math.sin(a) * 3.4, slow: false });
      }
      return false;
    }
    return true;
  });
  st.n.push(...born);
  if (st.n.length > 160) st.n.length = 160;
  return splits;
};

SIMS["steady-chain"] = {
  title: "Keep the chain reaction steady",
  run(S) {
    const { T, scene, camera } = S,
      st = n8ReactorNew(),
      rnd = simRandom(2024),
      core = new T.Group(),
      water = simShape(T, new T.PlaneGeometry(8, 5), 0x2f7ff0, [0, 0, -0.3], { transparent: true, opacity: 0 }),
      atoms = st.atoms.map((a) => n8Ball(T, 0.2, 0x7bd88f, [a.x, a.y, 0])),
      rodMat = simMat(T, 0xd9d4c4, 0.4),
      rodMeshes = N8_RODS.map((x) => simShape(T, new T.BoxGeometry(0.2, 1, 0.3), 0xd9d4c4, [x, 0, 0])),
      bar = simShape(T, new T.BoxGeometry(6.4, 0.18, 0.3), 0x8a93a8, [0, 2.7, 0]),
      grid = new Float32Array(160 * 3),
      tint = new Float32Array(160 * 3),
      dots = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({
          size: 0.55,
          vertexColors: true,
          transparent: true,
          depthWrite: false,
          map: simFade(T, [
            [0, "rgba(255,255,255,1)"],
            [0.5, "rgba(255,255,255,1)"],
            [1, "rgba(255,255,255,0)"],
          ]),
        }),
      ),
      sheet = simSheet(T, 4.2, 2.4, 420, true),
      count = life4Name(S, "Neutrons now: 40", [4.4, 3.4, 0], 0.55),
      trend = life4Name(S, "", [4.4, 0.2, 0], 0.6),
      waterTag = life4Name(S, "Water", [-1.5, -1.45, 0], 0.5),
      history = [];
    let rods = 0.74,
      wet = 0.6,
      running = !S.calm,
      clock = 0,
      sampled = 0,
      said = "";
    rodMeshes.forEach((r) => (r.material = rodMat));
    dots.geometry.setAttribute("position", new T.BufferAttribute(grid, 3));
    dots.geometry.setAttribute("color", new T.BufferAttribute(tint, 3));
    core.add(water, ...atoms, ...rodMeshes, bar, dots);
    core.scale.setScalar(0.74);
    core.position.set(-3.3, 0.9, 0);
    sheet.mesh.position.set(4.4, 1.7, 0);
    scene.add(core, sheet.mesh);
    life4Name(S, "Uranium fuel", [-4.9, -1.45, 0], 0.5);
    life4Name(S, "Control rods", [-3.3, 3.5, 0], 0.5);
    scene.add(
      n8Ball(T, 0.14, 0xffe45c, [2.3, -0.5, 0]),
      n8Ball(T, 0.14, 0x66e0ff, [2.3, -0.95, 0]),
      n8Ball(T, 0.14, 0x4a5168, [2.3, -1.4, 0]),
    );
    life4Name(S, "Fast neutron", [4.0, -0.5, 0], 0.45);
    life4Name(S, "Slow neutron", [4.0, -0.95, 0], 0.45);
    life4Name(S, "Split atom", [3.8, -1.4, 0], 0.45);
    camera.position.set(0.4, 0.9, 12.6);
    S.orbit.target.set(0.4, 0.9, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const average = (from, to) => {
        const part = history.slice(Math.max(0, history.length - to), Math.max(0, history.length - from));
        return part.reduce((a, b) => a + b, 0) / (part.length || 1);
      },
      verdict = () => {
        const now = average(0, 16),
          before = average(16, 32);
        return !st.n.length
          ? "stopped"
          : history.length < 32
            ? "start"
            : now > before * 1.3 || st.n.length > 100
              ? "growing"
              : now < before * 0.7
                ? "fading"
                : "steady";
      };
    const SAYS = {
      start: "Neutrons fly about and split uranium atoms. Move the rods and the water, and watch the graph.",
      stopped: "Every neutron is gone: the chain has stopped. Shoot one in, or lift the rods.",
      growing:
        "More neutrons each moment: every split makes more than one new split. Lower the rods. (A power station cannot go off like a bomb.)",
      fading: "Fewer neutrons: rods and leaks eat them faster than splits make them. Lift the rods or add water.",
      steady: "Steady! Each split makes about one more split. This is how a power station runs.",
    };
    const draw = () => {
      const n = st.n.length;
      st.n.forEach((p, i) => {
        grid.set([p.x, p.y, 0.05], i * 3);
        tint.set(p.slow ? [0.4, 0.88, 1] : [1, 0.9, 0.36], i * 3);
      });
      dots.geometry.setDrawRange(0, n);
      dots.geometry.attributes.position.needsUpdate = dots.geometry.attributes.color.needsUpdate = true;
      st.atoms.forEach((a, i) => atoms[i].material.color.setHex(a.spent ? 0x4a5168 : 0x7bd88f));
      rodMeshes.forEach((r) => ((r.scale.y = Math.max(0.01, rods * 5)), (r.position.y = 2.5 - (rods * 5) / 2)));
      water.material.opacity = wet * 0.4;
      waterTag.visible = wet > 0.04;
      count.userData.set(`Neutrons now: ${n}`);
      const v = verdict();
      trend.userData.set({ start: "", stopped: "Stopped", growing: "Growing", fading: "Fading", steady: "Steady" }[v]);
      if (SAYS[v] !== said) S.say((said = SAYS[v]));
      // the graph: the last 30 seconds, count up to 160
      const g = sheet.g;
      g.clearRect(0, 0, sheet.W, sheet.H);
      g.fillStyle = "rgba(8,14,32,.75)";
      g.fillRect(0, 0, sheet.W, sheet.H);
      g.strokeStyle = "rgba(255,255,255,.25)";
      g.strokeRect(0.5, 0.5, sheet.W - 1, sheet.H - 1);
      g.strokeStyle = "#ffe45c";
      g.lineWidth = 3;
      g.beginPath();
      history.slice(-120).forEach((c, i, all) => {
        const x = sheet.W - (all.length - i) * (sheet.W / 120),
          y = sheet.H - 6 - (c / 130) * (sheet.H - 12);
        i ? g.lineTo(x, y) : g.moveTo(x, y);
      });
      g.stroke();
      sheet.done();
    };
    // time moves on by short moments
    const advance = (secs) => {
      for (let t = 0; t < secs; t += 0.025) {
        n8ReactorStep(st, 0.025, rods, wet, rnd);
        clock += 0.025;
        if (clock - sampled >= 0.25) (sampled = clock), history.push(st.n.length);
      }
      draw();
    };
    n8ReactorShoot(st, rnd, 40);
    history.push(40);
    S.slider("Rods lowered", [0, 100, 74, 2], "%", (v) => ((rods = v / 100), draw()));
    S.slider("Water", [0, 100, 60, 5], "%", (v) => ((wet = v / 100), draw()));
    S.buttons([
      ["Shoot one in", () => (n8ReactorShoot(st, rnd, 1), draw())],
      ["Next moment", () => advance(0.5)],
    ]);
    S.toggle("Running", running, (on) => (running = on));
    S.frame((dt) => running && advance(Math.min(dt, 0.1)));
  },
};

SIMS["muscle-threads"] = {
  title: "Inside a muscle: threads that slide",
  run(S) {
    const { T, scene, camera } = S,
      views = [new T.Group(), new T.Group(), new T.Group()],
      PINK = 0xff9aa9,
      HOLD = [-1.2, 0, 1.2], // the rows of thick threads
      PULL = [-1.8, -0.6, 0.6, 1.8], // the rows of thin threads, in the gaps between
      thick = HOLD.map((y) => simShape(T, new T.CylinderGeometry(0.22, 0.22, 3, 16), 0xd94f5c, [0, y, 0])),
      thin = PULL.flatMap((y) =>
        [-1, 1].map((side) => ({
          side,
          y,
          rod: simShape(T, new T.CylinderGeometry(0.1, 0.1, 2.4, 10), 0x6aa8ff, [0, y, 0]),
        })),
      ),
      walls = [-1, 1].map((side) => simShape(T, new T.BoxGeometry(0.16, 4.8, 0.5), 0xcfd6e6, [side * 3, 0, 0])),
      heads = HOLD.flatMap((y, row) =>
        [-1, 1].flatMap((half) =>
          [0, 1, 2, 3, 4].flatMap((k) =>
            [1, -1].map((up, j) => ({
              x: half * (0.35 + k * 0.25),
              y,
              up,
              half,
              phase: (row * 5 + k) * 0.37 + j * 0.5 + (half > 0 ? 0.2 : 0),
              rod: simShape(T, new T.CylinderGeometry(0.055, 0.055, 1, 8), PINK, [0, 0, 0]),
              spark: n8Ball(T, 0.09, 0xffe45c, [0, 0, 0.1], { emissive: 0xffe45c, emissiveIntensity: 1 }),
            })),
          ),
        ),
      ),
      // the whole muscle: a spindle between two bones, with a cord (tendon) at each end
      belly = simShape(T, new T.SphereGeometry(1, 28, 16), 0xc0392b, [0, 0, 0]),
      bones = [-1, 1].map((side) => simShape(T, new T.CylinderGeometry(0.5, 0.5, 3, 16), 0xf1e8d2, [side * 6, 0, 0])),
      cords = [-1, 1].map((side) => simShape(T, new T.CylinderGeometry(0.1, 0.1, 1, 8), 0xe9dfc9, [0, 0, 0])),
      stripes = simSkin(T, 16, 256, (g) => {
        for (let i = 0; i < 8; i++) {
          g.fillStyle = "#e07a86";
          g.fillRect(0, i * 32, 16, 32);
          g.fillStyle = "#8f2f3d";
          g.fillRect(0, i * 32 + 11, 16, 10);
        }
      }),
      // the fibres: seven long cells in a bundle, each striped once for every repeat of the threads
      fibres = [
        [0, 0],
        ...Array.from({ length: 6 }, (_, i) => [
          Math.cos((i * Math.PI) / 3) * 0.62,
          Math.sin((i * Math.PI) / 3) * 0.62,
        ]),
      ].map(([y, z]) => {
        const f = new T.Mesh(
          new T.CylinderGeometry(0.3, 0.3, 1, 16),
          new T.MeshStandardMaterial({ map: stripes, roughness: 0.6 }),
        );
        f.rotation.z = Math.PI / 2;
        f.position.set(0, y, z);
        return f;
      }),
      tag = [
        [life4Name(S, "Bone", [-6, 1.9, 0], 0.5), life4Name(S, "Bone", [6, 1.9, 0], 0.5)],
        [life4Name(S, "Muscle fibre", [0, 1.7, 0], 0.5)],
        [
          life4Name(S, "Thick: myosin", [0, -2.65, 0], 0.5),
          life4Name(S, "Thin: actin", [1.9, 2.9, 0], 0.5),
          life4Name(S, "Head", [-1.3, 2.9, 0], 0.5),
        ],
      ],
      extra = [
        life4Name(S, "Tendon", [0, 0, 0], 0.5),
        life4Name(S, "Muscle", [0, 0, 0], 0.5),
        life4Name(S, "Stripes: one repeat each", [0, -1.7, 0], 0.5),
        life4Name(S, "End wall", [-3.5, -2.8, 0], 0.5),
        life4Name(S, "End wall", [3.5, -2.8, 0], 0.5),
      ],
      stuck = life4Name(S, "Stuck: no energy to let go", [0, -3.3, 0], 0.5);
    let c = 0.4,
      zoom = 2,
      energy = true,
      playing = false,
      slide;
    [...thick, ...thin.map((t) => t.rod), ...bones].forEach((r) => (r.rotation.z = Math.PI / 2));
    views[1].scale.setScalar(1.35);
    // thin lines from the names to the threads they name
    const lead = (a, b) => simRod(T, a, b, 0.025, new T.MeshBasicMaterial({ color: 0xffffff }));
    views[2].add(
      lead([0, -2.4, 0.3], [0, -1.45, 0.3]),
      lead([1.9, 2.6, 0.3], [1.9, 1.9, 0.3]),
      lead([-1.3, 2.6, 0.3], [-1.3, 1.95, 0.3]),
    );
    views[0].add(belly, ...bones, ...cords);
    views[1].add(...fibres);
    views[2].add(...thick, ...thin.map((t) => t.rod), ...walls, ...heads.flatMap((h) => [h.rod, h.spark]));
    scene.add(...views);
    S.ambient.intensity = 1.3;
    camera.position.set(0, 0.2, 12.6);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const [tendonTag, muscleTag, stripeTag, wallL, wallR] = extra;
    const draw = () => {
      views.forEach((v, i) => (v.visible = i === zoom));
      tag.forEach((list, i) => list.forEach((l) => (l.visible = i === zoom)));
      // the whole muscle: shorter and fatter as it pulls
      const len = 7.5 - 2.6 * c,
        fat = 1.0 + 0.5 * c;
      belly.scale.set(len / 2, fat, fat);
      bones.forEach((b, i) => (b.position.x = (i ? 1 : -1) * (len / 2 + 1.6 + 1.5)));
      cords.forEach((cd, i) => {
        simLay(
          T,
          cd,
          new T.Vector3((i ? 1 : -1) * (len / 2), 0, 0),
          new T.Vector3((i ? 1 : -1) * (len / 2 + 1.6), 0, 0),
        );
        cd.scale.x = cd.scale.z = 1;
      });
      tag[0].forEach((l, i) => (l.position.x = (i ? 1 : -1) * (len / 2 + 3.1)));
      tendonTag.visible = zoom === 0;
      tendonTag.position.set(-(len / 2 + 0.8), -1.1, 0);
      muscleTag.visible = zoom === 0;
      muscleTag.position.set(0, fat + 0.7, 0);
      // the fibres
      fibres.forEach((f) => (f.scale.y = 7.4 - 2 * c));
      stripeTag.visible = zoom === 1;
      // the threads
      const L = 3 - 0.9 * c;
      walls.forEach((w, i) => (w.position.x = (i ? 1 : -1) * L));
      thin.forEach((t) => (t.rod.position.x = t.side * (L - 1.2)));
      for (const t of [wallL, wallR]) t.visible = zoom === 2;
      wallL.position.x = -L;
      wallR.position.x = L;
      heads.forEach((h) => {
        const frac = energy ? (c * 5 + h.phase) % 1 : 0.85,
          tilt = ((-40 + 80 * frac) * Math.PI) / 180,
          base = new T.Vector3(h.x, h.y + h.up * 0.2, 0),
          tip = base
            .clone()
            .add(new T.Vector3(Math.sin(tilt) * -h.half, Math.cos(tilt) * h.up, 0).multiplyScalar(0.55));
        simLay(T, h.rod, base, tip);
        h.rod.scale.x = h.rod.scale.z = 1;
        h.rod.material.color.setHex(energy ? PINK : 0xffb347);
        h.spark.visible = energy && frac > 0.9 && zoom === 2;
        h.spark.position.copy(tip);
      });
      stuck.visible = zoom === 2 && !energy;
      S.say(
        zoom === 0
          ? "A muscle only pulls: it gets shorter and fatter and pulls the bones together. (One straight muscle drawn; real ones curve.)"
          : zoom === 1
            ? "Zoom in: a muscle is a bundle of long cells called fibres. Their stripes squeeze closer when it pulls. (Far fewer fibres than real.)"
            : energy
              ? "Thick-thread heads grab the thin threads, bend, let go with energy (yellow), and grab again. The heads change shape; they do not walk."
              : "With no energy the heads cannot let go, so the threads stay stuck. (Far fewer threads than a real muscle.)",
      );
    };
    slide = S.slider("Contract", [0, 100, 40, 1], "%", (v) => {
      if (!energy && Math.abs(v / 100 - c) > 0.001) return slide?.set(Math.round(c * 100));
      c = v / 100;
      draw();
    });
    S.buttons([
      ["Muscle", () => ((zoom = 0), draw())],
      ["Fibres", () => ((zoom = 1), draw())],
      ["Threads", () => ((zoom = 2), draw())],
    ]);
    S.toggle("Energy", true, (on) => ((energy = on), draw()));
    if (!S.calm) S.toggle("Play", false, (on) => (playing = on));
    S.frame((dt, t) => playing && energy && slide.set(Math.round(50 + 50 * Math.sin(t * 0.9))));
  },
};

// a crab seen from above (front towards +x, her sides along y), made of ellipsoids and rods; `mat` colours all of it
const n8Crab = (T, mat) => {
  const g = new T.Group(),
    part = (geo, at, scale = [1, 1, 1]) => {
      const m = new T.Mesh(geo, mat);
      m.position.set(...at);
      m.scale.set(...scale);
      g.add(m);
      return m;
    },
    ball = new T.SphereGeometry(1, 20, 14);
  part(ball, [0, 0, 0], [1.5, 1.1, 0.4]);
  for (const side of [-1, 1]) {
    part(ball, [1.2, side * 0.45, 0.3], [0.12, 0.12, 0.12]); // an eye
    g.add(simRod(T, [0.8, side * 0.7, 0], [1.5, side * 1.3, 0], 0.11, mat)); // arm
    part(ball, [1.85, side * 1.45, 0], [0.4, 0.22, 0.14]); // claw
    for (let i = 0; i < 3; i++) {
      const x = -0.7 + i * 0.5;
      g.add(simRod(T, [x, side * 0.9, 0], [x - 0.1 - i * 0.1, side * 1.7, 0.2], 0.08, mat));
      g.add(simRod(T, [x - 0.1 - i * 0.1, side * 1.7, 0.2], [x - 0.5 - i * 0.12, side * 2.3, -0.1], 0.07, mat));
    }
  }
  return g;
};

SIMS["three-skeletons"] = {
  title: "Three kinds of skeleton",
  run(S) {
    const { T, scene, camera } = S,
      shell = simMat(T, 0xe0703a, 0.5, { transparent: true }),
      soft = simMat(T, 0xf3b6a5, 0.6),
      oldCrab = n8Crab(T, shell),
      newCrab = n8Crab(T, soft),
      animals = [oldCrab, newCrab],
      meatMat = simMat(T, 0xe58a96, 0.6),
      boneMat = simMat(T, 0xf6efdc, 0.5),
      fish = new T.Group(),
      worm = new T.Group(),
      N = 12,
      blocks = Array.from({ length: N }, () => new T.Mesh(new T.SphereGeometry(1, 14, 10), meatMat)),
      spine = Array.from({ length: N }, () => new T.Mesh(new T.SphereGeometry(0.12, 10, 8), boneMat)),
      ribs = Array.from({ length: 6 }, () => new T.Mesh(new T.CylinderGeometry(1, 1, 1, 6), boneMat)),
      tail = new T.Mesh(new T.SphereGeometry(1, 14, 10), simMat(T, 0xd9707e, 0.6)),
      eye = n8Ball(T, 0.12, 0x10141f, [0, 0, 0.35]),
      rings = Array.from(
        { length: 8 },
        () =>
          new T.Mesh(new T.SphereGeometry(1, 16, 12), simMat(T, 0xc9776a, 0.6, { transparent: true, opacity: 0.55 })),
      ),
      pools = rings.map(() => new T.Mesh(new T.SphereGeometry(1, 14, 10), simMat(T, 0x4aa8ff, 0.3))),
      // the slice across the body: three flat discs, outer to inner
      disc = [0, 1, 2].map((i) => simShape(T, new T.CircleGeometry(1, 40), 0xffffff, [4.9, 1.2, i * 0.02])),
      names = [
        life4Name(S, "Crab: shell outside", [-2.3, 3.4, 0], 0.6),
        life4Name(S, "New shell hardens", [0, 0, 0], 0.5),
        life4Name(S, "New shell hardens", [0, 0, 0], 0.5),
        life4Name(S, "New shell hardens", [0, 0, 0], 0.5),
      ],
      slice = [life4Name(S, "Muscle inside", [4.9, 3.15, 0], 0.5), life4Name(S, "Muscle inside", [4.9, 1.2, 0.1], 0.5)];
    let kind = 0,
      t = 0.35,
      playing = false,
      slide;
    oldCrab.scale.setScalar(0.7);
    newCrab.scale.setScalar(0.7);
    [oldCrab, newCrab, fish, worm].forEach((o) => o.position.set(-2.3, 0.9, 0));
    fish.scale.setScalar(0.9);
    scene.add(...disc);
    fish.add(...blocks, ...spine, ...ribs, tail, eye);
    worm.add(...rings, ...pools);
    scene.add(oldCrab, newCrab, fish, worm);
    life4Name(S, "Slice across", [4.9, 3.85, 0], 0.5);
    scene.add(simRod(T, [4.9, 2.55, 0], [4.9, 2.9, 0], 0.02, new T.MeshBasicMaterial({ color: 0xffffff })));
    camera.position.set(0.6, 0.8, 12.6);
    S.orbit.target.set(0.6, 0.8, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    // the three layers of the slice: [colour, size] for each animal (size 0 hides the layer)
    const LAYERS = [
        [
          [0xe0703a, 1.3],
          [0xe58a96, 1.0],
          [0, 0],
        ],
        [
          [0xe58a96, 1.3],
          [0xe58a96, 1.3],
          [0xf6efdc, 0.32],
        ],
        [
          [0xc9776a, 1.3],
          [0x4aa8ff, 0.95],
          [0, 0],
        ],
      ],
      HEAD = ["Crab: shell outside", "Fish: bones inside", "Worm: water inside"],
      // a crab grows only by climbing out of her old shell
      draw = () => {
        animals.forEach((a) => (a.visible = kind === 0));
        fish.visible = kind === 1;
        worm.visible = kind === 2;
        names[0].userData.set(HEAD[kind]);
        LAYERS[kind].forEach(([colour, size], i) => {
          disc[i].visible = size > 0;
          disc[i].scale.setScalar(size || 1);
          disc[i].material.color.setHex(colour);
        });
        const words = [
          ["Hard shell", "Muscle inside"],
          ["Muscle", "Bone"],
          ["Muscle ring", "Water"],
        ][kind];
        slice[0].userData.set(words[0]);
        slice[1].userData.set(words[1]);
        let say = "";
        if (kind === 0) {
          const out = simEase(t, 0.3, 0.8),
            harden = simSpan(t, 0.8, 1);
          newCrab.visible = t > 0.2;
          shell.opacity = t > 0.2 ? 0.65 : 1;
          newCrab.position.set(-2.3 + out * 3.3, 0.9, 0.1);
          newCrab.scale.setScalar(0.7 * (1 + 0.3 * out));
          soft.color.lerpColors(new T.Color(0xf3b6a5), new T.Color(0xe0703a), harden);
          names[1].visible = true;
          names[1].userData.set(t > 0.2 ? "Old shell" : "Hard shell");
          names[1].position.set(-2.3, 0.9 + 1.55, 0.4);
          names[2].visible = t > 0.2;
          names[2].userData.set(t > 0.8 ? "New shell hardens" : "Soft new crab");
          names[2].position.set(-2.3 + out * 3.3, 0.9 - 2.0, 0.4);
          names[3].visible = false;
          say =
            t < 0.2
              ? "A crab's shell is her skeleton, and it cannot grow. Slide on to see her moult."
              : t < 0.8
                ? "She climbs out of the old shell, soft and bigger. For a few days she hides: she cannot move well or fight."
                : "Her new shell hardens, now roomy. Hard armour is safe, but she must be soft and risky each time she grows.";
        } else if (kind === 1) {
          newCrab.visible = false;
          for (let i = 0; i < N; i++) {
            const s = i / (N - 1),
              wave = 0.55 * s ** 1.4 * Math.sin(s * 5 - t * 14),
              x = 2.6 - 5.2 * s,
              w = 0.14 + 0.7 * Math.sin(Math.PI * (s * 0.85 + 0.1)) ** 0.8;
            blocks[i].position.set(x, wave, 0);
            blocks[i].scale.set(0.34, w, 0.35);
            spine[i].position.set(x, wave, 0.38);
          }
          ribs.forEach((r, i) => {
            const b = spine[i + 1].position;
            simLay(
              T,
              r,
              new T.Vector3(b.x, b.y, 0.38),
              new T.Vector3(b.x - 0.1, b.y - blocks[i + 1].scale.y * 0.75, 0.38),
            );
            r.scale.x = r.scale.z = 0.04;
          });
          tail.position.set(-2.75, blocks[N - 1].position.y, 0);
          tail.scale.set(0.5, 0.75, 0.08);
          eye.position.set(2.55, 0.2, 0.36);
          names[1].visible = names[2].visible = names[3].visible = true;
          names[1].userData.set("Backbone");
          names[1].position.set(-2.3 + 0.5, 0.9 + 1.25, 0.4);
          names[2].userData.set("Muscle");
          names[2].position.set(-2.3 - 1.0, 0.9 - 1.0, 0.4);
          names[3].userData.set("Tail");
          names[3].position.set(-2.3 - 2.3, 0.9 + (0.2 + blocks[N - 1].position.y + 0.95) * 0.9, 0.4);
          say =
            "A fish has bones inside, with muscle packed round them. The muscle pulls the backbone into a wave, and the tail pushes the water.";
        } else {
          newCrab.visible = false;
          const long = 0.3 / (1 - t * 0.42) ** 2,
            r = 0.55 * Math.sqrt(0.3 / long),
            total = long * 8;
          rings.forEach((ring, i) => {
            const x = (i + 0.5) * long - total / 2;
            ring.position.set(x, 0, 0);
            ring.scale.set(long * 0.58, r, r);
            pools[i].position.set(x, 0, 0);
            pools[i].scale.set(long * 0.5, r * 0.7, r * 0.7);
          });
          names[1].visible = names[2].visible = true;
          names[3].visible = false;
          names[1].userData.set("Ring muscle");
          names[1].position.set(-2.3 - total / 2 + 1.2, 0.9 + r + 0.7, 0.4);
          names[2].userData.set("Water inside");
          names[2].position.set(-2.3 + 1.2, 0.9 - r - 0.7, 0.4);
          say =
            t > 0.7
              ? "Ring muscles squeeze the water, so she gets thin and long."
              : "No bones at all. Her skeleton is water inside her, held by rings of muscle. Squeeze the rings: she stretches.";
        }
        S.say(say);
      };
    S.buttons([
      ["Crab", () => ((kind = 0), slide.set(35))],
      ["Fish", () => ((kind = 1), slide.set(35))],
      ["Earthworm", () => ((kind = 2), slide.set(35))],
    ]);
    slide = S.slider("Move it", [0, 100, 35, 1], "%", (v) => ((t = v / 100), draw()));
    if (!S.calm) S.toggle("Play", false, (on) => (playing = on));
    S.frame((dt, now) => playing && kind !== 0 && slide.set(Math.round(50 + 50 * Math.sin(now * 1.3))));
  },
};

SIMS["nucleus-size"] = {
  title: "How small is the nucleus?",
  run(S) {
    const { T, scene, camera } = S,
      R = 3,
      cloud = n8Ball(T, R, 0x6ab7ff, [0, 1.3, 0], { transparent: true, opacity: 0.22, depthWrite: false }),
      core = n8Ball(T, 1, 0xffd23c, [0, 1.3, 0], { emissive: 0xffa21a, emissiveIntensity: 0.6 }),
      dot = n8Glow(T, "255,210,60", 0.5),
      tag = life4Name(S, "Nucleus: 1 times bigger", [0, 0, 0], 0.5);
    dot.position.set(0, 1.3, 0.1);
    scene.add(cloud, core, dot);
    life4Name(S, "Atom: a cloud of electrons", [0, 4.7, 0], 0.5);
    camera.position.set(0, 1.3, 13);
    S.orbit.target.set(0, 1.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    // the nucleus is about a hundred thousand times smaller across than its atom; the slider is the power of ten
    S.slider("Make the nucleus bigger", [0, 5, 0, 0.1], "", (p) => {
      const times = Math.round(10 ** p),
        r = (R * times) / 100000;
      core.scale.setScalar(Math.max(r, 0.001));
      dot.visible = r < 0.15;
      tag.userData.set(times === 1 ? "Nucleus: real size" : `Nucleus: ${times.toLocaleString("en-IN")} times bigger`);
      tag.position.set(0, 1.3 - Math.max(r, 0.2) - 0.65, 0);
      S.say(
        r < 0.05
          ? "A nucleus is about 100,000 times smaller than its atom: like a grain of sand in a big cricket stadium. It is only a dot here. Make it bigger!"
          : r < R * 0.9
            ? "Still much smaller than the atom, even at this size. The rest of the atom is a thin cloud of electrons."
            : "Now it fills the atom: that is 100,000 times bigger than real. Almost all of an atom is empty space.",
      );
    });
  },
};

// 100 carbon-14 atoms. Each has its own place in the line of who changes first (the line is mixed up, so it looks like
// chance); half are left after each 5,730 years, so the atoms only ever change one way as time goes on
const N8_CHANCE = (() => {
  const rnd = simRandom(14),
    line = Array.from({ length: 100 }, (_, i) => (i + 0.5) / 100);
  for (let i = 99; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [line[i], line[j]] = [line[j], line[i]];
  }
  return line;
})();
const N8_HALF = 5730;

SIMS["carbon-clock"] = {
  title: "The carbon-14 clock",
  run(S) {
    const { T, scene, camera } = S,
      LINE = 0.55,
      white = new T.MeshBasicMaterial({ color: 0xffffff }),
      dots = N8_CHANCE.map((_, i) =>
        n8Ball(T, 0.12, 0x4aa8ff, [-5.2 + (i % 10) * 0.3, 4.1 - Math.floor(i / 10) * 0.3, 0]),
      ),
      X = (age) => -5.6 + (age / 30000) * 11.6,
      marker = n8Ball(T, 0.2, 0xffd23c, [0, LINE, 0], { emissive: 0xffa21a, emissiveIntensity: 0.6 }),
      ageTag = life4Name(S, "30,000 years", [0, LINE + 0.6, 0], 0.5),
      leftTag = life4Name(S, "100 of 100 are carbon-14", [1.6, 3.5, 0], 0.55);
    scene.add(...dots, marker, simRod(T, [X(0), LINE, 0], [X(30000), LINE, 0], 0.04, white));
    for (let k = 0; k <= 5; k++)
      scene.add(simRod(T, [X(k * N8_HALF), LINE - 0.15, 0], [X(k * N8_HALF), LINE + 0.15, 0], 0.03, white));
    scene.add(n8Ball(T, 0.12, 0x4aa8ff, [-0.75, 2.5, 0]), n8Ball(T, 0.12, 0x39425c, [-0.75, 2.05, 0]));
    life4Name(S, "A piece of wood", [-3.7, 4.85, 0], 0.5);
    life4Name(S, "Still carbon-14", [1.0, 2.5, 0], 0.5);
    life4Name(S, "Changed to nitrogen", [1.4, 2.05, 0], 0.5);
    life4Name(S, "Ashoka", [X(2300), LINE - 0.55, 0], 0.5);
    life4Name(S, "Harappan towns", [X(4500) + 0.5, LINE - 1.1, 0], 0.5);
    life4Name(S, "Ice age ends", [X(11700), LINE - 0.55, 0], 0.5);
    life4Name(S, "Ticks: 5,730 years", [X(25500), LINE - 0.55, 0], 0.5);
    camera.position.set(0.4, 1.8, 13);
    S.orbit.target.set(0.4, 1.8, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    S.slider("Age of the wood", [0, 30000, 5730, 10], " years", (age) => {
      const keep = 0.5 ** (age / N8_HALF);
      let left = 0;
      dots.forEach((d, i) => {
        const same = N8_CHANCE[i] < keep;
        left += same;
        d.material.color.setHex(same ? 0x4aa8ff : 0x39425c);
      });
      marker.position.x = X(age);
      ageTag.position.x = simClamp(X(age), -4.5, 5.2);
      ageTag.userData.set(`${Math.round(age).toLocaleString("en-IN")} years`);
      leftTag.userData.set(`${left} of 100 are carbon-14`);
      S.say(
        age < 100
          ? "A living tree takes in carbon-14 from the air. When it is cut, no more comes in, and the carbon-14 slowly changes to nitrogen."
          : left < 8
            ? "Almost none left to count. The clock works to about 50,000 years, and only for things that were once alive."
            : `${left} of 100 are still carbon-14. Half is gone after every 5,730 years: count what is left to read the age.`,
      );
    });
  },
};
