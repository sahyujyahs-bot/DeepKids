/* 3D scenes about plasma, atoms and the inside of the atom (list: app/content/3d_sims/batch09.md). Engine and the way a
   scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name and life4Lift (12-sims-life4.js),
   waveColour (12-sims-waves.js), colourSrgb (12-sims-colour.js), earthSkin and onEarth (12-sims-seasons.js), ELEMENTS
   (12-sims-atoms.js). Every top-level name here starts with n27. */

// frames the view: what the scene shows is centred on height cy, seen from d away (it may be about d wide and half of d
// tall), from a little above (`up`, 0 level to 1 overhead). Call it after the name tags are made, since it sizes them
const n27View = (S, d, cy, up = 0.12) => {
  S.camera.position.set(0, cy + d * up, d * Math.sqrt(1 - up * up));
  S.orbit.target.set(0, cy, 0);
  S.orbit.minDistance = d * 0.5;
  S.orbit.maxDistance = d * 1.5;
  life4Lift(S);
};
// new words on a name tag, with the letters kept the same size however long the words are
const n27Write = (tag, words) => {
  const wide = (text) => Math.max(1, text.length / 12.5);
  tag.scale.multiplyScalar(wide(words) / wide(tag.userData.text));
  tag.userData.set(words);
};
const n27Ball = (T, r, color, at, extra) => simShape(T, new T.SphereGeometry(r, 20, 14), color, at, extra);
// many round dots drawn at once: put their places in `pos` (x, y, z each), then done(); show(k) draws only the first k
const n27Dots = (T, n, color, size) => {
  const pos = new Float32Array(n * 3),
    geo = new T.BufferGeometry(),
    pts = new T.Points(
      geo,
      new T.PointsMaterial({
        color,
        size,
        map: simFade(T, [
          [0, "#fff"],
          [0.55, "#fff"],
          [0.7, "rgba(255,255,255,0)"],
        ]),
        transparent: true,
        depthWrite: false,
      }),
    );
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  pts.frustumCulled = false;
  return { pts, pos, show: (k) => geo.setDrawRange(0, k), done: () => (geo.attributes.position.needsUpdate = true) };
};
// a thin ring lying flat on the picture (facing the child)
const n27Ring = (T, r, color, thick = 0.025) =>
  new T.Mesh(new T.TorusGeometry(r, thick, 8, 64), new T.MeshBasicMaterial({ color }));
// a colour of light as paint for a drawing
const n27Paint = (nm, k = 1) =>
  `rgb(${waveColour(nm)
    .map((c) => Math.round(255 * simClamp(c * k)))
    .join(",")})`;
// a count in Indian words: 1,500 · 12 lakh · 15,000 crore (two figures kept)
const n27Count = (n) => {
  const round = (v) => {
    const p = 10 ** Math.max(0, Math.floor(Math.log10(v)) - 1);
    return (Math.round(v / p) * p).toLocaleString("en-IN");
  };
  return n < 1e5 ? round(n) : n < 1e7 ? `${round(n / 1e5)} lakh` : `${round(n / 1e7)} crore`;
};

// ---- Gas to plasma ----------------------------------------------------------------------------------------------------
// the share of hydrogen atoms that have lost their electron at this heat (°C) and crowding (1 = thin), after Meghnad Saha:
// about half at 10,000 °C in a thin gas, hardly any at the Sun's surface
const n27Ionised = (hot, crowd) => {
  const k = (hot + 273) / 10273,
    x = (0.5 * k ** 1.5 * Math.exp(-15.78 * (1 / k - 1))) / crowd;
  return (-x + Math.sqrt(x * x + 4 * x)) / 2;
};
SIMS["gas-to-plasma"] = {
  title: "From gas to plasma, bit by bit",
  run(S) {
    const { T, scene } = S,
      N = 24,
      rnd = simRandom(11),
      box = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(1, 1, 1)),
        new T.LineBasicMaterial({ color: 0x9fb6d8 }),
      ),
      whole = simMat(T, 0xffb04a, 0.5),
      bare = simMat(T, 0xff5fa2, 0.4, { emissive: 0xff2f7a, emissiveIntensity: 0.9 }),
      atoms = Array.from({ length: N }, () => {
        const a = {
          home: [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5],
          away: [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5],
          ph: rnd() * 6.28,
          core: new T.Mesh(new T.SphereGeometry(0.17, 16, 12), whole),
          haze: n27Ball(T, 0.36, 0x6fd3ff, [0, 0, 0], { transparent: true, opacity: 0.35, depthWrite: false }),
          el: n27Ball(T, 0.09, 0x6fd3ff, [0, 0, 0], { emissive: 0x2f9fff }),
        };
        scene.add(a.core, a.haze, a.el);
        return a;
      }),
      atomTag = life4Name(S, "whole atom", [0, 0, 0], 0.55),
      ionTag = life4Name(S, "ion (plus)", [0, 0, 0], 0.55),
      elTag = life4Name(S, "free electron", [0, 0, 0], 0.55),
      count = life4Name(S, "lost an electron: 24 of 24", [0, 3.15, 0], 0.55);
    life4Name(S, "hydrogen in a box", [0, -2.95, 0], 0.5);
    scene.add(box);
    n27View(S, 13, 0);
    let hot = 9000,
      crowd = 1,
      time = 0;
    const draw = () => {
      const side = 4.2 / crowd ** 0.2, // drawn less squeezed than the count says, so the atoms can still be told apart
        lost = Math.round(n27Ionised(hot, crowd) * N),
        shake = 0.1 + 0.25 * (hot / 20000),
        at = (p, ph, far, quick) =>
          p.map((v, i) => v * side * 0.82 + far * Math.sin(time * quick * (1 + i * 0.3) + ph + i * 2));
      box.scale.setScalar(side);
      atoms.forEach((a, i) => {
        const free = i < lost;
        a.core.position.set(...at(a.home, a.ph, shake, 2));
        a.core.material = free ? bare : whole;
        a.haze.visible = !free;
        a.haze.position.copy(a.core.position);
        a.el.visible = free;
        a.el.position.set(...at(a.away, a.ph * 2, shake * 1.6, 5));
      });
      const beside = (tag, from, show, lift) => {
        tag.visible = show;
        tag.position.copy(from).y += lift;
      };
      beside(atomTag, atoms[N - 1].core.position, lost < N, 0.6);
      beside(ionTag, atoms[0].core.position, lost > 0, -0.5);
      beside(elTag, atoms[0].el.position, lost > 0, 0.45);
      n27Write(count, `lost an electron: ${lost} of ${N}`);
      S.say(
        `At ${hot.toLocaleString("en-IN")} °C, ${lost} of ${N} atoms have lost an electron. ${
          crowd > 1
            ? "Squeezed close, ions catch electrons back sooner: Meghnad Saha's rule, 1920."
            : lost === 0
              ? "Still a plain gas."
              : lost < N / 2
                ? "A gas with some plasma in it: there is no sharp line between the two."
                : "Mostly ions and free electrons now: a plasma."
        }`,
      );
    };
    S.slider("Heat", [3000, 20000, 9000, 500], " °C", (v) => ((hot = v), draw()));
    S.slider("Squeeze", [1, 10, 1, 1], "×", (v) => ((crowd = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

// ---- Reading a star by its dark lines ---------------------------------------------------------------------------------
// the dark lines in a star's rainbow: [gas, its lines (nm), the heat at which they are darkest (°C), how wide that band of
// heat is, where its name sits under the strip (nm)]
const N27_STAR_LINES = [
  ["hydrogen", [656, 486, 434, 410], 9500, 0.2, 656],
  ["helium", [447, 471, 502], 22000, 0.2, 480],
  ["calcium", [393, 397], 5200, 0.22, 400],
  ["sodium", [589], 3600, 0.16, 580],
];
const n27LineDark = (hot, best, band) => Math.exp(-((Math.log10(hot / best) / band) ** 2));
// the colour a star of this heat looks: [red, green, blue]
const n27StarColour = (hot) => {
  const steps = [
      [3000, 1, 0.5, 0.25],
      [5800, 1, 0.93, 0.78],
      [10000, 0.82, 0.88, 1],
      [30000, 0.55, 0.68, 1],
    ],
    i = Math.max(
      1,
      steps.findIndex((s) => s[0] >= hot),
    ),
    k = simSpan(hot, steps[i - 1][0], steps[i][0]);
  return [1, 2, 3].map((c) => simMix(steps[i - 1][c], steps[i][c], k));
};
SIMS["star-line-detective"] = {
  title: "Read a star by its dark lines",
  run(S) {
    const { T, scene } = S,
      star = new T.Mesh(new T.SphereGeometry(0.95, 32, 20), new T.MeshBasicMaterial()),
      strip = simSheet(T, 8, 1.3, 1024, true),
      across = (nm) => ((nm - 385) / 315) * 8 - 4,
      names = N27_STAR_LINES.map(([gas, , , , nm]) => life4Name(S, gas, [across(nm), -0.75, 0], 0.55)),
      kind = life4Name(S, "very hot blue star", [1.6, 2.6, 0], 0.58),
      inside = new T.Group(),
      insideTags = [
        ["hydrogen 73%", -1.1, 0x7fc8ff, 5.84],
        ["helium 25%", 2.9, 0xffd166, 2],
        ["rest 2%", 4.95, 0xff8a5c, 0.16],
      ].map(([words, x, color, wide], i, all) => {
        const left = -4 + all.slice(0, i).reduce((sum, part) => sum + part[3], 0);
        inside.add(simShape(T, new T.BoxGeometry(wide, 0.45, 0.2), color, [left + wide / 2, -2.45, 0]));
        return life4Name(S, words, [x, i === 2 ? -2.45 : -1.85, 0], 0.5);
      });
    simAt(star, -2.2, 2.6, 0);
    simAt(strip.mesh, 0, 0.5, 0);
    scene.add(star, strip.mesh, inside);
    life4Name(S, "star", [-3.9, 2.6, 0], 0.55);
    life4Name(S, "the star's rainbow", [0, 1.45, 0], 0.5);
    n27View(S, 13.5, 0.4, 0.04);
    let hot = 5500,
      open = false;
    const draw = () => {
      const { g, W, H } = strip;
      for (let x = 0; x < W; x++) {
        g.fillStyle = n27Paint(385 + (x / W) * 315);
        g.fillRect(x, 0, 1, H);
      }
      N27_STAR_LINES.forEach(([, lines, best, band], i) => {
        const dark = n27LineDark(hot, best, band);
        g.fillStyle = `rgba(0,0,0,${dark * 0.95})`;
        for (const nm of lines) g.fillRect(((nm - 385) / 315) * W - 5, 0, 10, H);
        names[i].visible = dark > 0.3;
      });
      strip.done();
      star.material.color.copy(colourSrgb(T, n27StarColour(hot)));
      const type =
        hot < 4500
          ? ["cool red star", "sodium and calcium lines are dark. Hydrogen is there, too cool to show"]
          : hot < 7500
            ? ["star like the Sun", "calcium lines are dark and hydrogen lines are faint"]
            : hot < 13000
              ? ["hot white star", "hydrogen's lines are at their darkest"]
              : ["very hot blue star", "helium shows. Hydrogen has lost its electrons, so its lines fade"];
      n27Write(kind, type[0]);
      inside.visible = open;
      for (const tag of insideTags) tag.visible = open;
      S.say(
        open
          ? "The lines change with heat, but the stuff inside hardly does. With Saha's rule, Cecilia Payne found in 1925 that stars are nearly all hydrogen and helium."
          : `A ${type[0]}: ${type[1]}. Meghnad Saha (1920): the lines tell the heat.`,
      );
    };
    S.slider("Star's heat", [3000, 30000, 5500, 500], " °C", (v) => ((hot = v), draw()));
    S.toggle("What is inside", false, (on) => ((open = on), draw()));
  },
};

// ---- The Sun's wind and the aurora ring -------------------------------------------------------------------------------
const N27_MAGNET_POLE = [80.7, -72.7]; // where the Earth's magnet points out in the north: latitude, longitude
SIMS["aurora-ring"] = {
  title: "The Sun's wind and the aurora ring",
  run(S) {
    const { T, scene } = S,
      R = 1.35,
      HOME = [1.3, 0.2, 0],
      rnd = simRandom(3),
      earth = new T.Group(),
      pole = onEarth(T, ...N27_MAGNET_POLE, 1),
      ring = new T.Mesh(
        new T.TorusGeometry(1, 0.045, 10, 72),
        new T.MeshBasicMaterial({ color: 0x5dff9a, transparent: true, opacity: 0.95 }),
      ),
      ladakh = n27Ball(T, 0.06, 0xffe14d, onEarth(T, 32.8, 79, R * 1.01).toArray(), { emissive: 0xffe14d }),
      red = n27Ball(T, 0.11, 0xff4040, onEarth(T, 37, 79, R * 1.05).toArray(), { emissive: 0xff2020 }),
      poleDot = n27Ball(
        T,
        0.05,
        0xffffff,
        pole
          .clone()
          .multiplyScalar(R * 1.01)
          .toArray(),
        { emissive: 0xffffff },
      ),
      bubble = new T.Mesh(
        new T.LatheGeometry(
          Array.from({ length: 24 }, (_, i) => new T.Vector2(Math.sqrt(2 * (i / 23) * 3.6), (i / 23) * 3.6)),
          40,
        ),
        new T.MeshBasicMaterial({
          color: 0x7fb6ff,
          transparent: true,
          opacity: 0.13,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ),
      WIND = 170,
      wind = n27Dots(T, WIND, 0xffd98a, 0.2),
      seeds = Array.from({ length: WIND }, () => [rnd(), (rnd() - 0.5) * 7, (rnd() - 0.5) * 5]),
      arrow = simArrow(S, 0xffd98a, 0.05),
      tags = {
        ring: life4Name(S, "aurora ring", [0, 0, 0], 0.55),
        ladakh: life4Name(S, "Ladakh: red glow", [0, 0, 0], 0.45),
        pole: life4Name(S, "magnet pole", [0, 0, 0], 0.45),
        bubble: life4Name(S, "magnetic bubble", [0, 0, 0], 0.55),
      };
    earth.add(
      new T.Mesh(new T.SphereGeometry(R, 48, 32), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      ring,
      ladakh,
      red,
      poleDot,
    );
    ring.quaternion.setFromUnitVectors(new T.Vector3(0, 0, 1), pole);
    earth.position.set(...HOME);
    earth.rotation.set(0.75, -2.0, 0); // India turned to the night side, the north tipped towards the child
    bubble.rotation.z = -Math.PI / 2;
    scene.add(earth, bubble, wind.pts);
    arrow.set(-5.6, 2.75, 0, 1.6, 0, 0);
    life4Name(S, "Sun's wind", [-4.6, 3.2, 0], 0.55);
    life4Name(S, "Earth", [HOME[0] + 2.1, HOME[1] - 1.7, 0], 0.5);
    life4Name(S, "not to scale", [4.4, 3.2, 0], 0.42);
    n27View(S, 12.5, 0.3, 0.1);
    let gust = 2,
      time = 0;
    const world = (local, lift) => earth.localToWorld(local.clone().multiplyScalar(lift));
    const draw = () => {
      const nose = simMix(3.1, 2.0, (gust - 1) / 4), // how far in front of the Earth the bubble's nose is
        wide = simMix(20, 42, ((gust - 1) / 4) ** 1.5) * DEG, // how far from the magnet pole the ring sits
        shown = Math.round(simMix(50, WIND, (gust - 1) / 4));
      bubble.scale.setScalar(nose);
      bubble.position.set(HOME[0] - nose, HOME[1], 0);
      ring.scale.set(Math.sin(wide) * R * 1.03, Math.sin(wide) * R * 1.03, 1);
      ring.position.copy(pole).multiplyScalar(Math.cos(wide) * R * 1.03);
      red.visible = gust >= 4.5;
      seeds.forEach(([start, y, z], i) => {
        const x = -7 + ((start + time * 0.05 * (1 + gust * 0.5)) % 1) * 14,
          along = x - (HOME[0] - nose),
          keep = along > 0 ? Math.sqrt(2 * along * nose) : 0, // the bubble's edge here: the wind cannot come nearer
          out = Math.hypot(y - HOME[1], z) || 1,
          push = Math.max(1, (keep + 0.08) / out);
        wind.pos.set([x, HOME[1] + (y - HOME[1]) * push, z * push], i * 3);
      });
      wind.show(shown);
      wind.done();
      earth.updateMatrixWorld();
      tags.ring.position.copy(world(pole, R + 1.0));
      tags.pole.position.copy(world(pole, R + 0.45));
      tags.ladakh.position.copy(world(onEarth(T, 32.8, 79, 1), R + 0.1)).add(new T.Vector3(0.75, -0.3, 0.3));
      n27Write(tags.ladakh, red.visible ? "Ladakh: red glow" : "Ladakh");
      tags.bubble.position.set(HOME[0] - nose + 0.2, HOME[1] - nose * 1.15, 0);
      S.say(
        gust >= 4.5
          ? "A great storm: the ring swells towards India. In May 2024 Ladakh saw only its high red tops, low in the north."
          : gust > 2.5
            ? "A stronger wind squashes the Earth's magnetic bubble, and the aurora ring grows wider."
            : "The Sun's wind of charged bits flows round Earth's magnetic bubble. Some is steered down to a glowing ring round the magnet pole.",
      );
    };
    S.slider("Sun's wind", [1, 5, 2, 0.5], "", (v) => ((gust = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

// ---- A magnetic bottle for plasma -------------------------------------------------------------------------------------
SIMS["magnet-bottle"] = {
  title: "A ring of magnets to hold plasma",
  run(S) {
    const { T, scene } = S,
      BIG = 2.7, // from the middle of the ring to the middle of its tube
      WALL = 0.95, // from the middle of the tube to its wall
      N = 420,
      rnd = simRandom(8),
      on = (turn, out, round, lift = 0) => [
        (BIG + out * Math.cos(round)) * Math.cos(turn),
        out * Math.sin(round) + lift,
        (BIG + out * Math.cos(round)) * Math.sin(turn),
      ],
      wall = new T.Mesh(
        new T.TorusGeometry(BIG, WALL, 20, 64, Math.PI * 1.45),
        simMat(T, 0x8fa3c2, 0.4, { transparent: true, opacity: 0.3, side: T.DoubleSide, depthWrite: false }),
      ),
      coilMat = simMat(T, 0xd98a3c, 0.35, { metalness: 0.5 }),
      plasma = n27Dots(T, N, 0xff7ad9, 0.16),
      bits = Array.from({ length: N }, () => [rnd() * 6.283, Math.sqrt(rnd()), rnd() * 6.283]),
      line = (twist) =>
        simTube(
          T,
          Array.from({ length: 97 }, (_, i) => on((i / 96) * 6.283, 0.5, twist * (i / 96) * 6.283)),
          0.035,
          new T.MeshBasicMaterial({ color: 0x9be7ff }),
          240,
        ),
      lines = [line(0), line(4)],
      status = life4Name(S, "touching the wall", [0, 3.2, 0], 0.58);
    wall.rotation.x = Math.PI / 2;
    wall.rotation.z = -Math.PI * 0.225; // the open part faces the child
    for (let i = 0; i < 12; i++) {
      const turn = (i / 12) * 6.283 + 0.26,
        coil = new T.Mesh(new T.TorusGeometry(WALL + 0.16, 0.07, 8, 36), coilMat);
      coil.position.set(BIG * Math.cos(turn), 0, BIG * Math.sin(turn));
      coil.rotation.y = -turn;
      scene.add(coil);
    }
    scene.add(wall, plasma.pts, ...lines);
    life4Name(S, "magnet coil", [-3.9, 1.6, 0], 0.5);
    life4Name(S, "wall", [3.9, 1.3, -1], 0.5);
    life4Name(S, "plasma", [0, 0.35, BIG], 0.45);
    const lineTag = life4Name(S, "field line", [0, 1.15, -BIG], 0.5);
    n27View(S, 12.5, 0.5, 0.42);
    let strong = 8,
      twisted = true,
      time = 0;
    const draw = () => {
      const fat = simMix(1.25, 0.42, (strong - 1) / 9),
        drift = twisted ? 0 : 0.55;
      let touching = 0;
      bits.forEach(([turn, out, round], i) => {
        const go = turn + time * 0.8,
          far = Math.min(out * fat, WALL - 0.04),
          p = on(go, far, round + (twisted ? 4 * go : 0)),
          high = Math.min(drift, Math.sqrt(Math.max(0, (WALL - 0.04) ** 2 - (far * Math.cos(round)) ** 2)));
        if (out * fat > WALL - 0.04 || (drift && high < drift + 0.01 && far * Math.sin(round) + drift > high))
          touching++;
        p[1] = twisted ? p[1] : Math.min(p[1] + drift, high);
        plasma.pos.set(p, i * 3);
      });
      plasma.done();
      lines[0].visible = !twisted;
      lines[1].visible = twisted;
      n27Write(lineTag, twisted ? "twisted field" : "plain field");
      const held = touching < N * 0.03;
      n27Write(status, held ? "held off the wall" : "touching the wall");
      S.say(
        !twisted
          ? "In a plain ring field the charges drift up into the wall. Twisting the field, like the stripes of a rope, cures this."
          : held
            ? "Strong twisted magnets hold plasma at 15 crore °C off the wall. No machine has made electricity this way yet."
            : "The magnets are too weak: the plasma spreads, touches the wall and cools at once.",
      );
    };
    S.slider("Magnets", [1, 10, 8, 1], "", (v) => ((strong = v), draw()));
    S.toggle("Twist the field", true, (yes) => ((twisted = yes), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

// ---- Radio waves and the plasma layer in the sky ----------------------------------------------------------------------
SIMS["radio-sky-bounce"] = {
  title: "Radio that bounces off the sky",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(21),
      MAST = [-4.4, -1.3],
      TOP = [0, 1.75],
      TOWN = [4.4, -2.1],
      OUT = [2.4, 3.6],
      N = 150,
      wave = n27Dots(T, N, 0xfff3a0, 0.24),
      LAYER = 320,
      layer = n27Dots(T, LAYER, 0x8fdcff, 0.17),
      sun = n27Ball(T, 0.45, 0xffd34d, [-4.6, 3.3, -1], { emissive: 0xffc21a }),
      sunTag = life4Name(S, "Sun", [-4.6, 2.5, -1], 0.5),
      result = life4Name(S, "gone to space", [0, 0, 0], 0.55),
      limitTag = life4Name(S, "bounces below 20", [3.3, 0.85, 0], 0.5);
    for (let i = 0; i < LAYER; i++) layer.pos.set([(rnd() - 0.5) * 11, 1.3 + rnd() * 0.9, (rnd() - 0.5) * 2], i * 3);
    layer.done();
    scene.add(
      simShape(T, new T.BoxGeometry(11.5, 0.3, 2.4), 0x4f8a4a, [0, -2.45, 0]),
      simRod(T, [MAST[0], -2.3, 0], [MAST[0], MAST[1], 0], 0.06, simMat(T, 0xd0d6e2, 0.4)),
      simShape(T, new T.BoxGeometry(0.6, 0.5, 0.6), 0xe8d3a8, [TOWN[0], -2.05, 0]),
      simShape(T, new T.ConeGeometry(0.55, 0.4, 4), 0xb5533c, [TOWN[0], -1.6, 0]),
      wave.pts,
      layer.pts,
      sun,
    );
    life4Name(S, "radio mast", [MAST[0] + 0.5, -2.95, 1.2], 0.5);
    life4Name(S, "far town", [TOWN[0] - 0.4, -2.95, 1.2], 0.5);
    life4Name(S, "plasma layer", [-1.9, 2.6, 0], 0.55);
    life4Name(S, "space", [0.3, 3.4, 0], 0.5);
    n27View(S, 13, 0.4, 0.03);
    let swing = 8,
      night = false,
      time = 0;
    const draw = () => {
      const limit = night ? 9 : 20,
        back = swing < limit,
        end = back ? TOWN : OUT,
        up = Math.hypot(TOP[0] - MAST[0], TOP[1] - MAST[1]),
        whole = up + Math.hypot(end[0] - TOP[0], end[1] - TOP[1]),
        ripple = simClamp(9 / swing, 0.3, 2.6);
      for (let i = 0; i < N; i++) {
        const s = (i / N) * whole,
          [a, b, k] = s < up ? [MAST, TOP, s / up] : [TOP, end, (s - up) / (whole - up)],
          len = Math.hypot(b[0] - a[0], b[1] - a[1]),
          side = 0.17 * Math.sin((s / ripple) * 6.283 - time * 5);
        wave.pos.set(
          [
            simMix(a[0], b[0], k) - ((b[1] - a[1]) / len) * side,
            simMix(a[1], b[1], k) + ((b[0] - a[0]) / len) * side,
            0,
          ],
          i * 3,
        );
      }
      wave.done();
      layer.show(night ? 110 : LAYER);
      sun.visible = sunTag.visible = !night;
      S.ambient.intensity = night ? 0.5 : 1.1;
      result.position.set(back ? TOWN[0] - 0.6 : OUT[0] + 1.2, back ? -0.9 : 3.0, 0);
      n27Write(result, back ? "heard here" : "gone to space");
      n27Write(limitTag, `bounces below ${limit} MHz`);
      S.say(
        back
          ? `The layer's loose electrons keep up with this slow wave and send it back to a far town. ${
              night
                ? "At night the layer thins and its limit drops."
                : "Sisir Kumar Mitra's team in Calcutta studied this layer."
            }`
          : `This wave swings too fast for the electrons to follow, so it goes out to space, like the waves sent to satellites. ${
              night ? "The thin night layer lets more waves out." : ""
            }`,
      );
    };
    S.slider("Wave swings", [2, 40, 8, 1], " MHz", (v) => ((swing = v), draw()));
    S.toggle("Night", false, (yes) => ((night = yes), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

// ---- A tube light: plasma that is cool to touch -----------------------------------------------------------------------
SIMS["tube-light-glow"] = {
  title: "A tube light: plasma you can touch",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(17),
      HALF = 4.2,
      ATOMS = 14,
      ELS = 26,
      TAIL = 5,
      cold = simMat(T, 0x8f9fb8, 0.6),
      lit = simMat(T, 0xc9a6ff, 0.3, { emissive: 0xa070ff, emissiveIntensity: 1.6 }),
      atoms = Array.from({ length: ATOMS }, (_, i) => {
        const ball = new T.Mesh(new T.SphereGeometry(0.2, 16, 12), cold);
        scene.add(
          simAt(ball, -HALF + 0.6 + ((i + 0.5) / ATOMS) * (2 * HALF - 1.2), (rnd() - 0.5) * 1.1, (rnd() - 0.5) * 0.9),
        );
        return ball;
      }),
      els = n27Dots(T, ELS * TAIL, 0x39c8ff, 0.27),
      seeds = Array.from({ length: ELS }, () => [rnd(), (rnd() - 0.5) * 1.3, (rnd() - 0.5) * 1.1]),
      glow = new T.Mesh(
        new T.CylinderGeometry(1.02, 1.02, 2 * HALF, 32, 1, true).rotateZ(Math.PI / 2),
        new T.MeshBasicMaterial({
          color: 0xffffff,
          transparent: true,
          opacity: 0,
          depthWrite: false,
          side: T.DoubleSide,
        }),
      ),
      elTag = life4Name(S, "electrons: as if 11,000 °C", [0, 2.6, 0], 0.5),
      hitTag = life4Name(S, "hit: gives light", [0, 0, 0], 0.5);
    life4Name(S, "gas atoms: 40 °C", [0, -1.75, 0], 0.55);
    scene.add(
      new T.Mesh(
        new T.CylinderGeometry(1, 1, 2 * HALF, 32, 1, true).rotateZ(Math.PI / 2),
        simMat(T, 0xcfe3ff, 0.2, { transparent: true, opacity: 0.22, side: T.DoubleSide, depthWrite: false }),
      ),
      glow,
      els.pts,
    );
    for (const side of [-1, 1])
      scene.add(
        simShape(
          T,
          new T.CylinderGeometry(1.03, 1.03, 0.35, 32).rotateZ(Math.PI / 2),
          0xb9c2d0,
          [side * (HALF + 0.17), 0, 0],
          {
            metalness: 0.6,
          },
        ),
      );
    life4Name(S, "minus end", [-HALF, 1.55, 0], 0.5);
    life4Name(S, "plus end", [HALF, 1.55, 0], 0.5);
    life4Name(S, "glass tube", [3.0, -1.45, 1], 0.45);
    const fast = life4Name(S, "electron", [0, 0, 0], 0.5);
    n27View(S, 12.5, 0.5, 0.1);
    let push = 6,
      time = 0;
    const draw = () => {
      const shine = Math.round(simSpan(push, 3, 10) * ATOMS);
      atoms.forEach((ball, i) => (ball.material = (i * 5) % ATOMS < shine ? lit : cold));
      seeds.forEach(([start, y, z], i) => {
        const x = -HALF + 0.3 + ((start + time * 0.03 * push) % 1) * (2 * HALF - 0.6);
        for (let k = 0; k < TAIL; k++) els.pos.set([x - k * 0.035 * push, y, z], (i * TAIL + k) * 3);
        if (!i) fast.position.set(x, y + 0.45, z);
      });
      els.done();
      glow.material.opacity = (shine / ATOMS) * 0.3;
      const glowing = atoms.find((ball) => ball.material === lit);
      hitTag.visible = !!glowing;
      if (glowing) hitTag.position.copy(glowing.position).y -= 0.5;
      n27Write(
        elTag,
        push ? `electrons: as if ${(push * 1100).toLocaleString("en-IN")} °C` : "electrons: hardly moving",
      );
      S.say(
        shine
          ? "Fast electrons hit mercury atoms, which give out light. The heavy atoms stay cool: a plasma inside glass you can touch."
          : "A weak push: the electrons drift, and their hits are too soft to make an atom give out light.",
      );
    };
    S.slider("Electric push", [0, 10, 6, 1], "", (v) => ((push = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

// ---- Cutting paper down to an atom ------------------------------------------------------------------------------------
// the halving ladder: [cuts, the thing about that long, its length in mm]
const N27_LADDER = [
  [0, "a thali", 240],
  [8, "a mustard seed", 1],
  [12, "a hair's width", 0.06],
  [15, "a blood cell", 0.007],
  [18, "a bacterium", 0.001],
  [21, "a virus", 0.0001],
  [27, "DNA's width", 0.000002],
  [31, "one atom", 0.0000001],
  [45, "an atom's centre", 0.000000000007],
];
// a length in words a child can read: 24 cm · 0.9 mm · 1 mm ÷ 140
const n27Length = (mm) =>
  mm >= 10 ? `${+(mm / 10).toPrecision(2)} cm` : mm >= 0.1 ? `${+mm.toPrecision(2)} mm` : `1 mm ÷ ${n27Count(1 / mm)}`;
// the things on the ladder, each drawn about 1.6 across
const n27LadderThings = (T) => {
  const things = N27_LADDER.map(() => new T.Group()),
    ball = (i, r, color, at, extra) => things[i].add(n27Ball(T, r, color, at, extra)),
    rnd = simRandom(4);
  things[0].add(
    simShape(T, new T.CylinderGeometry(0.85, 0.75, 0.12, 40).rotateX(1.1), 0xc9ced6, [0, 0, 0], { metalness: 0.7 }),
  );
  ball(1, 0.8, 0x6b4a2a, [0, 0, 0]);
  things[2].add(simShape(T, new T.CylinderGeometry(0.8, 0.8, 2.6, 24).rotateZ(0.5), 0x2b2320, [0, 0, 0]));
  ball(3, 0.85, 0xd8343f, [0, 0, 0]).children[0].scale.set(1, 0.32, 1);
  things[3].rotation.x = 0.9;
  things[4].add(simShape(T, new T.CapsuleGeometry(0.4, 0.9, 8, 16).rotateZ(1.2), 0x6fbf73, [0, 0, 0]));
  ball(5, 0.62, 0x9a7fd1, [0, 0, 0]);
  for (let i = 0; i < 26; i++) {
    const up = Math.acos(1 - 2 * ((i + 0.5) / 26)),
      turn = i * 2.4;
    ball(5, 0.11, 0xe7c8ff, [
      0.72 * Math.sin(up) * Math.cos(turn),
      0.72 * Math.cos(up),
      0.72 * Math.sin(up) * Math.sin(turn),
    ]);
  }
  for (const side of [0, Math.PI])
    things[6].add(
      simTube(
        T,
        Array.from({ length: 30 }, (_, i) => [
          0.7 * Math.cos(i * 0.45 + side),
          -1.3 + i * 0.09,
          0.7 * Math.sin(i * 0.45 + side),
        ]),
        0.11,
        simMat(T, side ? 0xff9f5a : 0x5ab4ff),
      ),
    );
  ball(7, 0.85, 0x6fd3ff, [0, 0, 0], { transparent: true, opacity: 0.4, depthWrite: false });
  ball(7, 0.06, 0xffb04a, [0, 0, 0]);
  for (let i = 0; i < 12; i++)
    ball(8, 0.3, i % 2 ? 0xe8663d : 0x9aa5b8, [(rnd() - 0.5) * 0.9, (rnd() - 0.5) * 0.9, (rnd() - 0.5) * 0.9]);
  return things;
};
SIMS["paper-to-atom"] = {
  title: "Cut paper in half, again and again",
  run(S) {
    const { T, scene } = S,
      LEFT = -4.3,
      STAGE = [2.6, 1.1, 0],
      rungAt = (i) => 3.2 - i * 0.72,
      things = n27LadderThings(T),
      paper = simShape(T, new T.BoxGeometry(1, 0.34, 0.05), 0xfdf6e3, [STAGE[0], -1.0, 0]),
      marker = n27Ball(T, 0.17, 0xffe14d, [LEFT, 0, 0.1], { emissive: 0xffc21a }),
      like = life4Name(S, "smaller than a mustard seed", [STAGE[0], 2.7, 0], 0.52),
      size = life4Name(S, "piece: 1 mm ÷ 15,000 crore", [STAGE[0], -1.7, 0], 0.52);
    scene.add(
      simRod(T, [LEFT, rungAt(0) + 0.2, 0], [LEFT, rungAt(8) - 0.2, 0], 0.035, simMat(T, 0x9fb6d8)),
      paper,
      marker,
    );
    N27_LADDER.forEach(([cuts, name], i) => {
      scene.add(
        simAt(things[i], ...STAGE),
        simRod(T, [LEFT - 0.2, rungAt(i), 0], [LEFT + 0.2, rungAt(i), 0], 0.035, simMat(T, 0x9fb6d8)),
      );
      life4Name(S, `${cuts}: ${name.replace(/^an? /, "")}`, [LEFT + 1.75, rungAt(i), 0], 0.5);
    });
    life4Name(S, "cuts", [LEFT + 0.3, 3.85, 0], 0.5);
    life4Name(S, "the paper piece", [STAGE[0], -0.45, 0], 0.45);
    life4Name(S, "magnified", [STAGE[0], 3.35, 0], 0.42);
    n27View(S, 13, 0.4, 0.02);
    S.slider("Cuts", [0, 45, 8, 1], "", (cuts) => {
      const i = N27_LADDER.findLastIndex((rung) => rung[0] <= cuts),
        [at, name, wide] = N27_LADDER[i],
        next = N27_LADDER[i + 1],
        mm = 240 / 2 ** cuts;
      things.forEach((thing, k) => (thing.visible = k === i));
      paper.scale.x = Math.max(0.04, 1.7 * Math.min(1, mm / wide));
      marker.position.y = next ? simMix(rungAt(i), rungAt(i + 1), (cuts - at) / (next[0] - at)) : rungAt(i);
      n27Write(like, cuts === at ? `as long as ${name}` : `smaller than ${name}`);
      n27Write(size, `piece: ${n27Length(mm)}`);
      S.say(
        cuts < 31
          ? `After ${cuts} cuts the piece is ${n27Length(mm)} long. ${
              cuts <= 8
                ? "Home scissors manage about 8 cuts. One atom needs about 31."
                : "No scissors can do this, so we go on in thought. One atom needs about 31 cuts."
            }`
          : cuts < 45
            ? "One atom long! Paper is made of atoms, so real cutting ends here. An atom's centre is smaller still: 45 cuts."
            : "45 cuts: as small as an atom's centre, the nucleus. Each picture is magnified by a different amount.",
      );
    });
  },
};

// ---- Dots that build an electron cloud --------------------------------------------------------------------------------
SIMS["electron-dot-cloud"] = {
  title: "Looks that build a cloud",
  run(S) {
    const { T, scene } = S,
      N = 1500,
      rnd = simRandom(29),
      cloud = n27Dots(T, N, 0x9fe8ff, 0.16),
      last = n27Ball(T, 0.1, 0xffe14d, [0, 0, 0], { emissive: 0xffc21a }),
      track = new T.Group(),
      lastTag = life4Name(S, "found here", [0, 0, 0], 0.5),
      trackTag = life4Name(S, "a track: false", [0, -1.75, 0], 0.55),
      thick = life4Name(S, "thick: found often", [-2.6, 2.6, 0], 0.5),
      thin = life4Name(S, "thin: seldom", [3.0, -1.2, 0], 0.5),
      looks = life4Name(S, "1500 looks", [0, 3.0, 0], 0.6);
    for (let i = 0; i < N; i++) {
      // one look at a hydrogen atom: how far out (near the centre most often), and any direction
      const far = -0.3 * Math.log(rnd() * rnd() * rnd()),
        up = Math.acos(1 - 2 * rnd()),
        turn = rnd() * 6.283;
      cloud.pos.set(
        [far * Math.sin(up) * Math.cos(turn), far * Math.cos(up), far * Math.sin(up) * Math.sin(turn)],
        i * 3,
      );
    }
    cloud.done();
    track.add(n27Ring(T, 1.3, 0xff8a5c), n27Ball(T, 0.12, 0xff8a5c, [1.3, 0, 0]));
    scene.add(cloud.pts, last, track, n27Ball(T, 0.09, 0xffb04a, [0, 0, 0], { emissive: 0xff8a00 }));
    life4Name(S, "nucleus (too big)", [0, -0.4, 0], 0.45);
    n27View(S, 10.5, 0.5, 0.05);
    let seen = 60,
      old = false;
    const draw = () => {
      cloud.show(seen);
      last.position.fromArray(cloud.pos, (seen - 1) * 3);
      lastTag.position.copy(last.position).y += 0.4;
      n27Write(looks, seen === 1 ? "1 look" : `${seen} looks`);
      track.visible = trackTag.visible = old;
      thick.visible = thin.visible = seen >= 300;
      S.say(
        old
          ? "The old picture: an electron circling like a planet. False: looks never find a track, and a circling charge would fall in."
          : seen < 5
            ? "Each look finds the electron at one spot. Look again and the spot is somewhere else."
            : seen < 300
              ? "Each dot is one look. No line joins them: the sums give no path between one look and the next."
              : "The dots build a cloud, thickest near the centre. The cloud is a map of chances, not a thing and not a track.",
      );
    };
    S.slider("Looks", [0, 40, 29, 1], "", (v) => ((seen = Math.round(N ** (v / 40))), draw()));
    S.toggle("Old track picture", false, (yes) => ((old = yes), draw()));
  },
};

// ---- A neutron turns into a proton ------------------------------------------------------------------------------------
SIMS["neutron-turns-proton"] = {
  title: "A neutron turns into a proton",
  run(S) {
    const { T, scene } = S,
      HOME = [-2.2, 0.6, 0],
      spots = [
        [-0.75, 0.6],
        [0.8, 0.45],
        [0, -0.8],
      ],
      UP = new T.Color(0xff8a3c),
      DOWN = new T.Color(0x35b8a6),
      quarks = spots.map(([x, y]) => n27Ball(T, 0.5, 0xffffff, [HOME[0] + x, HOME[1] + y, 0])),
      names = spots.map(([x, y]) => life4Name(S, "changing…", [HOME[0] + x, HOME[1] + y, 0.6], 0.48)),
      el = n27Ball(T, 0.16, 0x6fd3ff, [0, 0, 0], { emissive: 0x2f9fff }),
      ghost = n27Ball(T, 0.09, 0xffffff, [0, 0, 0], { transparent: true, opacity: 0.6 }),
      elTag = life4Name(S, "electron −1", [0, 0, 0], 0.5),
      ghostTag = life4Name(S, "antineutrino 0", [0, 0, 0], 0.5),
      whole = life4Name(S, "neutron: 0", [HOME[0], HOME[1] + 2.4, 0], 0.6),
      sum = life4Name(S, "+⅔ +⅔ −⅓ = +1", [HOME[0], HOME[1] - 2.4, 0], 0.55),
      place = life4Name(S, "inside carbon-14", [2.6, 3.3, 0], 0.5);
    scene.add(
      n27Ball(T, 1.9, 0xc9d6f2, HOME, { transparent: true, opacity: 0.22, depthWrite: false }),
      ...quarks,
      el,
      ghost,
    );
    life4Name(S, "colours: labels only", [2.7, -1.75, 0], 0.42);
    n27View(S, 12, 0.6, 0.04);
    let step = 0,
      nucleus = false;
    const draw = () => {
      const turned = simSpan(step, 3, 5),
        flown = simSpan(step, 5, 10);
      quarks.forEach((q, i) => {
        const up = i === 0 || (i === 2 && turned === 1);
        q.material.color.copy(i === 2 ? DOWN.clone().lerp(UP, turned) : i ? DOWN : UP);
        q.material.emissive.setScalar(i === 2 && turned > 0 && turned < 1 ? 0.5 : 0);
        n27Write(names[i], i === 2 && turned > 0 && turned < 1 ? "changing…" : up ? "up +⅔" : "down −⅓");
      });
      el.visible = ghost.visible = elTag.visible = ghostTag.visible = turned === 1;
      el.position.set(HOME[0] + 2.3 + flown * 3.4, HOME[1] - 0.3 - flown * 0.5, 0);
      ghost.position.set(HOME[0] + 2.3 + flown * 3.0, HOME[1] + 0.7 + flown * 0.6, 0);
      elTag.position.copy(el.position).y -= 0.5;
      ghostTag.position.copy(ghost.position).y += 0.45;
      n27Write(whole, turned === 1 ? "proton: +1" : "neutron: 0");
      n27Write(sum, turned === 1 ? "+⅔ +⅔ −⅓ = +1" : "+⅔ −⅓ −⅓ = 0");
      n27Write(place, nucleus ? (turned === 1 ? "now nitrogen-14" : "inside carbon-14") : "a lone neutron");
      S.say(
        turned === 0
          ? `A neutron is three quarks: up, down, down. Their charges add to zero. ${
              nucleus ? "" : "Alone, a neutron lasts about 15 minutes; nobody can say when one will change."
            }`
          : turned < 1
            ? "The weak force turns one down quark into an up quark. No other force can change a quark's kind."
            : `Up, up, down: now a proton. An electron and a ghostly antineutrino fly off, so the charges still add to zero. ${
                nucleus ? "One more proton: carbon has become nitrogen." : ""
              }`,
      );
    };
    S.slider("Step", [0, 10, 0, 1], "", (v) => ((step = v), draw()));
    S.toggle("In carbon-14", false, (yes) => ((nucleus = yes), draw()));
  },
};

// ---- One proton against many electrons --------------------------------------------------------------------------------
const N27_PROTON_WEIGHS = 1836; // how many electrons weigh as much as one proton
SIMS["proton-vs-electrons"] = {
  title: "One proton against 1,836 electrons",
  run(S) {
    const { T, scene } = S,
      PIVOT = 2.2,
      ARM = 3.1,
      DROP = 2.1,
      N = 2000,
      rnd = simRandom(6),
      wood = simMat(T, 0xb98a55),
      beam = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 12), wood),
      strings = [0, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1, 6), simMat(T, 0xe8e8e8))),
      pans = [0, 1].map(
        () => new T.Mesh(new T.CylinderGeometry(1.15, 0.9, 0.12, 32), simMat(T, 0xc9ced6, 0.3, { metalness: 0.6 })),
      ),
      proton = n27Ball(T, 0.5, 0xe8663d, [0, 0, 0]),
      heap = n27Dots(T, N, 0x7fe0ff, 0.075),
      spots = Array.from({ length: N }, () => {
        const out = 0.95 * Math.sqrt(rnd()),
          turn = rnd() * 6.283;
        return [out * Math.cos(turn), 0.1 + rnd() * 1.3 * (1 - out / 1), out * Math.sin(turn)];
      }).sort((a, b) => a[1] - b[1]),
      protonTag = life4Name(S, "1 proton", [0, 0, 0], 0.55),
      heapTag = life4Name(S, "2,000 electrons", [0, 0, 0], 0.55),
      verdict = life4Name(S, "proton is heavier", [0, 3.4, 0], 0.58);
    spots.forEach((p, i) => heap.pos.set(p, i * 3));
    heap.done();
    scene.add(
      simRod(T, [0, -2.2, 0], [0, PIVOT, 0], 0.09, wood),
      simShape(T, new T.CylinderGeometry(1, 1.1, 0.2, 32), 0x8a6a45, [0, -2.25, 0]),
      beam,
      ...strings,
      ...pans,
      proton,
      heap.pts,
    );
    life4Name(S, "sizes not real", [-3.4, -2.1, 0], 0.4);
    n27View(S, 12.5, 0.5, 0.08);
    S.slider("Electrons", [0, 2000, 400, 4], "", (count) => {
      const tilt = simClamp((count - N27_PROTON_WEIGHS) / N27_PROTON_WEIGHS, -1, 1) * 0.2,
        ends = [-1, 1].map(
          (side) => new T.Vector3(side * ARM * Math.cos(tilt), PIVOT - side * ARM * Math.sin(tilt), 0),
        );
      simLay(T, beam, ends[0], ends[1]);
      ends.forEach((end, i) => {
        const pan = end.clone().setY(end.y - DROP);
        simLay(T, strings[i], end, pan);
        pans[i].position.copy(pan);
      });
      proton.position.copy(pans[0].position).y += 0.55;
      heap.pts.position.copy(pans[1].position);
      heap.show(count);
      protonTag.position.copy(pans[0].position).y -= 0.6;
      heapTag.position.copy(pans[1].position).y -= 0.6;
      n27Write(heapTag, `${count.toLocaleString("en-IN")} electrons`);
      n27Write(
        verdict,
        count === N27_PROTON_WEIGHS
          ? "balanced!"
          : count < N27_PROTON_WEIGHS
            ? "proton is heavier"
            : "electrons heavier",
      );
      S.say(
        count === N27_PROTON_WEIGHS
          ? "Balanced: one proton weighs as much as 1,836 electrons. So almost all of an atom's weight is in its tiny centre."
          : count < N27_PROTON_WEIGHS
            ? `Even ${count.toLocaleString("en-IN")} electrons weigh less than one proton. If a proton weighed 60 kg, an electron would weigh 33 g, like a sparrow.`
            : "Too many: now the heap of electrons is heavier. Take some off until the beam is level.",
      );
    });
  },
};

// ---- Six pictures of the atom -----------------------------------------------------------------------------------------
// [who and when, what stayed true, the two parts named, what the picture explained and what it could not]
const N27_PICTURES = [
  [
    "Dalton, 1808",
    "kept: lumps",
    "hard ball",
    "",
    "Elements join in fixed weights, so matter comes in lumps: a hard ball with no parts. But a rubbed comb shows matter holds charge.",
  ],
  [
    "Thomson, 1904",
    "kept: electrons",
    "soft plus ball",
    "electron",
    "J. J. Thomson found the electron in 1897, so atoms have parts. His guess: electrons sitting in a soft ball of plus charge.",
  ],
  [
    "Nagaoka, 1904",
    "kept: a centre",
    "heavy centre",
    "ring",
    "Hantaro Nagaoka in Tokyo guessed a heavy centre ringed like Saturn. His sums said the rings would wobble apart, yet the centre proved real.",
  ],
  [
    "Rutherford, 1911",
    "kept: nucleus",
    "nucleus",
    "electron",
    "Geiger and Marsden saw a few particles bounce back off gold: a tiny heavy nucleus. But a circling electron should spiral into it.",
  ],
  [
    "Bohr, 1913",
    "kept: steps",
    "nucleus",
    "allowed track",
    "Glowing hydrogen gives a few exact colours. Niels Bohr allowed only certain energies, like steps. It worked for hydrogen alone.",
  ],
  [
    "Cloud, 1926",
    "today's picture",
    "nucleus",
    "cloud of chances",
    "Schrödinger's wave sums give a cloud of chances and no path. It fits every test so far, yet leaves open what an electron is.",
  ],
];
SIMS["atom-pictures"] = {
  title: "Six pictures of the atom",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(13),
      BLUE = 0x6fd3ff,
      el = (at) => n27Ball(T, 0.13, BLUE, at, { emissive: 0x2f9fff }),
      core = (r) => n27Ball(T, r, 0xffb04a, [0, 0, 0], { emissive: 0x803000 }),
      views = N27_PICTURES.map(() => new T.Group()),
      movers = [], // [the electron, how far out, how fast, the tilt of its path]
      round = (view, far, quick, tilt, start) => {
        const e = el([0, 0, 0]);
        view.add(e);
        movers.push([e, far, quick, tilt, start]);
      },
      cloud = n27Dots(T, 900, 0x9fe8ff, 0.15),
      who = life4Name(S, "Rutherford, 1911", [0, 3.2, 0], 0.6),
      kept = life4Name(S, "kept: electrons", [0, -2.4, 0], 0.5),
      partA = life4Name(S, "soft plus ball", [-2.8, 2.1, 0], 0.48),
      partB = life4Name(S, "cloud of chances", [2.8, 2.1, 0], 0.48);
    views[0].add(n27Ball(T, 1.7, 0x9aa5b8, [0, 0, 0]));
    views[1].add(n27Ball(T, 1.8, 0xff8fb0, [0, 0, 0], { transparent: true, opacity: 0.4, depthWrite: false }));
    for (let i = 0; i < 9; i++) views[1].add(el([(rnd() - 0.5) * 2, (rnd() - 0.5) * 2, (rnd() - 0.5) * 1.6]));
    views[2].add(core(0.7), n27Ring(T, 1.9, 0x8fa3c2).rotateX(1.25));
    for (let i = 0; i < 8; i++) round(views[2], 1.9, 0.6, 1.25, i * 0.785);
    views[3].add(core(0.12));
    [0.5, 1.4, 2.3].forEach((tilt, i) => {
      views[3].add(n27Ring(T, 1.3 + i * 0.35, 0x55688a, 0.012).rotateX(tilt));
      round(views[3], 1.3 + i * 0.35, 1.6 - i * 0.3, tilt, i * 2);
    });
    views[4].add(core(0.12), n27Ring(T, 0.7, 0x8fa3c2), n27Ring(T, 1.4, 0xffe14d), n27Ring(T, 2.1, 0x8fa3c2));
    round(views[4], 1.4, 1.2, 0, 0.6);
    for (let i = 0; i < 900; i++) {
      const far = -0.36 * Math.log(rnd() * rnd() * rnd()),
        up = Math.acos(1 - 2 * rnd()),
        turn = rnd() * 6.283;
      cloud.pos.set(
        [far * Math.sin(up) * Math.cos(turn), far * Math.cos(up), far * Math.sin(up) * Math.sin(turn)],
        i * 3,
      );
    }
    cloud.done();
    views[5].add(core(0.12), cloud.pts);
    scene.add(...views);
    n27View(S, 11.5, 0.4, 0.1);
    let shown = 4,
      time = 0;
    const move = () => {
      for (const [e, far, quick, tilt, start] of movers) {
        const a = start + time * quick;
        e.position.set(far * Math.cos(a), far * Math.sin(a) * Math.cos(tilt), far * Math.sin(a) * Math.sin(tilt));
      }
    };
    S.slider("Picture", [1, 6, 4, 1], "", (v) => {
      shown = v;
      const [name, stayed, a, b, story] = N27_PICTURES[shown - 1];
      views.forEach((view, i) => (view.visible = i === shown - 1));
      n27Write(who, name);
      n27Write(kept, stayed);
      n27Write(partA, a);
      partB.visible = !!b;
      n27Write(partB, b);
      S.say(story);
    });
    move();
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      move();
    });
  },
};

// ---- Energy steps and hydrogen's colour lines -------------------------------------------------------------------------
// the light hydrogen gives when its electron drops from one allowed energy to a lower one: its wavelength in nm
const n27JumpLight = (from, to) => 91.18 / (1 / to ** 2 - 1 / from ** 2);
const n27LightName = (nm) =>
  nm < 380 ? "ultraviolet" : nm < 450 ? "violet" : nm < 500 ? "blue-green" : nm < 600 ? "yellow" : "red";
SIMS["jump-colour-lines"] = {
  title: "Energy steps and colour lines",
  run(S) {
    const { T, scene } = S,
      stepAt = (n) => 2.7 - 5.0 / n ** 2, // the height of a step is its energy: true to scale
      X = [-4.6, -1.6],
      bars = [1, 2, 3, 4, 5, 6].map((n) =>
        simShape(T, new T.BoxGeometry(X[1] - X[0], 0.05, 0.3), 0x8fa3c2, [(X[0] + X[1]) / 2, stepAt(n), 0], {
          emissive: 0xffffff,
          emissiveIntensity: 0,
        }),
      ),
      el = n27Ball(T, 0.17, 0x6fd3ff, [0, 0, 0], { emissive: 0x2f9fff }),
      start = n27Ring(T, 0.2, 0x6fd3ff, 0.03),
      arrow = simArrow(S, 0xffffff, 0.06),
      light = n27Dots(T, 40, 0xffffff, 0.2),
      strip = simSheet(T, 5, 0.9, 512, true),
      lineTag = life4Name(S, "486: blue-green", [0, 0, 0], 0.55),
      fromTag = life4Name(S, "from step 6", [X[1] + 1.0, 2.35, 0], 0.48),
      elTag = life4Name(S, "electron", [0, 0, 0], 0.48);
    simAt(strip.mesh, 2.3, 0.2, 0);
    scene.add(...bars, el, start, light.pts, strip.mesh);
    life4Name(S, "step 1", [X[0] - 0.05, stepAt(1) - 0.35, 0], 0.48);
    life4Name(S, "step 2", [X[0] - 0.05, stepAt(2) - 0.35, 0], 0.48);
    life4Name(S, "steps 3 to 6", [X[0] + 0.9, 3.15, 0], 0.48);
    life4Name(S, "steps = energies", [2.3, -1.9, 0], 0.45);
    life4Name(S, "unseen", [0.4, 0.95, 0], 0.45);
    life4Name(S, "light we see", [3.0, 0.95, 0], 0.45);
    life4Name(S, "hydrogen's lines", [2.3, 1.55, 0], 0.5);
    n27View(S, 13, 0.4, 0.02);
    let from = 3,
      deep = false,
      time = 0;
    // where a colour sits on the strip, 0 to 1: the first fifth is ultraviolet, the rest runs violet to red
    const along = (nm) => (nm < 380 ? simSpan(nm, 85, 130) * 0.2 : 0.22 + simSpan(nm, 380, 700) * 0.78);
    const glide = () => {
      const to = deep ? 1 : 2,
        ends = [-3.1 + 0.3, stepAt(to), 2.3 - 2.5 + along(n27JumpLight(from, to)) * 5, 0.75];
      for (let i = 0; i < 40; i++) {
        const k = (i / 40 + time * 0.25) % 1;
        light.pos.set([simMix(ends[0], ends[2], k), simMix(ends[1], ends[3], k) + 0.12 * Math.sin(k * 40), 0], i * 3);
      }
      light.done();
    };
    const draw = () => {
      const to = deep ? 1 : 2,
        nm = n27JumpLight(from, to),
        seen = nm >= 380,
        { g, W, H } = strip,
        paint = seen ? colourSrgb(T, waveColour(nm)) : new T.Color(0xb48cff);
      g.fillStyle = "#1a1030";
      g.fillRect(0, 0, W, H);
      for (let x = W * 0.22; x < W; x++) {
        g.fillStyle = n27Paint(380 + ((x / W - 0.22) / 0.78) * 320, 0.28);
        g.fillRect(x, 0, 1, H);
      }
      for (const n of [3, 4, 5, 6]) {
        const line = n27JumpLight(n, to);
        g.fillStyle = seen ? n27Paint(line, n === from ? 1 : 0.55) : n === from ? "#e6d4ff" : "#7a5fb0";
        g.fillRect(along(line) * W - (n === from ? 5 : 2), 0, n === from ? 10 : 4, H);
      }
      strip.done();
      bars.forEach((bar, i) => (bar.material.emissiveIntensity = i + 1 === from || i + 1 === to ? 0.9 : 0));
      el.position.set(-3.1, stepAt(to) + 0.2, 0.2);
      start.position.set(-3.1, stepAt(from) + 0.2, 0.2);
      arrow.g.children.forEach((part) => part.material.color.copy(paint));
      arrow.set(-3.1, stepAt(from), 0.2, 0, stepAt(to) + 0.42 - stepAt(from), 0);
      light.pts.material.color.copy(paint);
      elTag.position.set(-1.95, stepAt(to) - 0.4, 0.2);
      n27Write(fromTag, `from step ${from}`);
      lineTag.position.set(2.3 - 2.5 + along(nm) * 5, -0.65, 0);
      n27Write(lineTag, `${Math.round(nm)}: ${n27LightName(nm)}`);
      glide();
      S.say(
        seen
          ? `A drop from step ${from} to step 2 gives one packet of ${n27LightName(nm)} light, always the same. Bigger drop, bluer light: Balmer's rule (1885), explained by Bohr's steps (1913).`
          : "A drop to step 1 is so big that the light is ultraviolet, which eyes cannot see. The electron rests only on a step, never in between.",
      );
    };
    S.slider("Drop from step", [3, 6, 3, 1], "", (v) => ((from = v), draw()));
    S.toggle("Land on step 1", false, (yes) => ((deep = yes), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      glide();
    });
  },
};

// ---- The shapes of the chance clouds ----------------------------------------------------------------------------------
// the clouds of a hydrogen atom: [name, how far out it reaches (in units of the smallest cloud), the chance at a distance,
// the largest that chance gets, the chance in a direction (x, y, z of a unit arrow; 1 at most), how big it is drawn]
const N27_CLOUDS = [
  ["a ball (1s)", 6, (r) => r * r * Math.exp(-2 * r), 0.14, () => 1, 0.8],
  ["ball in a shell (2s)", 18, (r) => r * r * (2 - r) ** 2 * Math.exp(-r), 1.55, () => 1, 0.3],
  ["a dumbbell (2p)", 18, (r) => r ** 4 * Math.exp(-r), 4.7, (x, y) => y * y, 0.36],
  ["four lobes (3d)", 34, (r) => r ** 6 * Math.exp((-2 * r) / 3), 1320, (x, y) => 4 * x * x * y * y, 0.165],
];
// places where an electron in one of these clouds would be found, in the order of the looks
const n27CloudLooks = (rnd, n, [, reach, chance, most, lean, drawn]) => {
  const spots = new Float32Array(n * 3);
  for (let i = 0; i < n; ) {
    const far = rnd() * reach;
    if (rnd() * most > chance(far)) continue;
    for (;;) {
      const up = 1 - 2 * rnd(),
        turn = rnd() * 6.283,
        flat = Math.sqrt(1 - up * up),
        [x, y, z] = [flat * Math.cos(turn), up, flat * Math.sin(turn)];
      if (rnd() > lean(x, y, z)) continue;
      spots.set([x * far * drawn, y * far * drawn, z * far * drawn], i++ * 3);
      break;
    }
  }
  return spots;
};
SIMS["orbital-shapes"] = {
  title: "Shapes of the chance clouds",
  run(S) {
    const { T, scene } = S,
      N = 1400,
      PATH = 70,
      sets = N27_CLOUDS.map((cloud, i) => n27CloudLooks(simRandom(40 + i), N, cloud)),
      dots = n27Dots(T, N, 0x9fe8ff, 0.19),
      path = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xff8a5c })),
      sheetMat = new T.MeshBasicMaterial({
        color: 0xffe14d,
        transparent: true,
        opacity: 0.16,
        side: T.DoubleSide,
        depthWrite: false,
      }),
      sheets = [0, 1].map(() => new T.Mesh(new T.CircleGeometry(3, 40), sheetMat)),
      gap = n27Ring(T, 0.6, 0xffe14d, 0.02),
      name = life4Name(S, "ball in a shell (2s)", [0, 3.15, 0], 0.55),
      never = life4Name(S, "a gap: never here", [2.9, 0, 0], 0.48),
      pathTag = life4Name(S, "a path? unknown", [0, -2.5, 0], 0.5);
    path.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(PATH * 3), 3));
    path.frustumCulled = false;
    scene.add(dots.pts, path, ...sheets, gap, n27Ball(T, 0.07, 0xffb04a, [0, 0, 0], { emissive: 0xff8a00 }));
    life4Name(S, "nucleus", [0, -0.35, 0], 0.42);
    life4Name(S, "dot: one look", [-3.3, 2.6, 0], 0.45);
    n27View(S, 11.5, 0.4, 0.16);
    let kind = 3,
      seen = 700,
      joined = false;
    const draw = () => {
      dots.pos.set(sets[kind - 1]);
      dots.done();
      dots.show(seen);
      path.geometry.attributes.position.array.set(sets[kind - 1].subarray(0, PATH * 3));
      path.geometry.attributes.position.needsUpdate = true;
      path.visible = pathTag.visible = joined;
      // the flat sheets (and, for 2s, the round gap) where the chance is nothing
      sheets[0].visible = kind > 2;
      sheets[1].visible = kind === 4;
      sheets[0].rotation.set(kind === 3 ? Math.PI / 2 : 0, kind === 4 ? Math.PI / 2 : 0, 0);
      sheets[1].rotation.set(Math.PI / 2, 0, 0);
      gap.visible = kind === 2;
      never.visible = kind > 1;
      never.position.set(kind === 2 ? 2.2 : 3.2, kind === 2 ? 0.9 : 0.3, 0);
      n27Write(never, kind === 2 ? "a gap: never here" : "never found here");
      n27Write(name, N27_CLOUDS[kind - 1][0]);
      S.say(
        joined
          ? "Joining the looks in order gives a wild zigzag, not a track. The sums tell the chances and are silent about any path."
          : `This pattern is ${N27_CLOUDS[kind - 1][0]}: a map of where the electron is likely to be found, not a thing you could photograph. Each is drawn to fit.`,
      );
    };
    S.slider("Pattern", [1, 4, 3, 1], "", (v) => ((kind = v), draw()));
    S.slider("Looks", [50, 1400, 700, 50], "", (v) => ((seen = v), draw()));
    S.toggle("Join as a path", false, (yes) => ((joined = yes), draw()));
  },
};

// ---- Filling the shells -----------------------------------------------------------------------------------------------
// what each of the first 18 atoms tends to do with electrons: the charge of its usual ion (0: shares, or is full)
const N27_ION = [0, 0, 1, 2, 0, 0, 0, -2, -1, 0, 1, 2, 3, 0, 0, -2, -1, 0];
const n27Shells = (count) =>
  [Math.min(count, 2), simClamp(count - 2, 0, 8), simClamp(count - 10, 0, 8)].filter(Boolean);
SIMS["shell-filler"] = {
  title: "Fill the shells: who gives, who takes",
  run(S) {
    const { T, scene } = S,
      RINGS = [0.85, 1.6, 2.35],
      seeds = Array.from({ length: 18 }, () => n27Ball(T, 0.14, 0x6fd3ff, [0, 0, 0], { emissive: 0x2f9fff })),
      moved = simMat(T, 0xffe14d, 0.5, { emissive: 0xffc21a }),
      plain = seeds[0].material,
      loose = [0, 1, 2].map(() => new T.Mesh(new T.SphereGeometry(0.14, 16, 12), moved)),
      core = life4Name(S, "18+", [0, 0, 0.3], 0.5),
      name = life4Name(S, "Phosphorus ion: P³⁻", [0, 3.3, 0], 0.55),
      does = life4Name(S, "took 3: minus ion", [0, -2.85, 0], 0.55),
      looseTag = life4Name(S, "given away", [3.9, 1.3, 0], 0.48);
    scene.add(n27Ball(T, 0.45, 0xffb04a, [0, 0, 0]), ...seeds, ...loose, ...RINGS.map((r) => n27Ring(T, r, 0x8fa3c2)));
    RINGS.forEach((r, i) => life4Name(S, `shell ${i + 1}`, [-r * 0.72 - 0.75, -r * 0.72 - 0.1, 0], 0.42));
    n27View(S, 12.8, 0.3, 0.02);
    let protons = 11,
      ion = false;
    const draw = () => {
      const { s, name: element } = ELEMENTS[protons - 1],
        charge = N27_ION[protons - 1],
        swap = ion ? charge : 0,
        full = n27Shells(protons),
        now = n27Shells(protons - swap),
        outer = full[full.length - 1];
      let k = 0;
      now.forEach((count, shell) => {
        for (let i = 0; i < count; i++, k++) {
          const a = (i / count) * 6.283 + shell * 0.4 + 1.57;
          seeds[k].position.set(RINGS[shell] * Math.cos(a), RINGS[shell] * Math.sin(a), 0);
          seeds[k].material = k >= protons ? moved : plain; // an electron that was taken in
        }
      });
      seeds.forEach((seed, i) => (seed.visible = i < k));
      loose.forEach((ball, i) => (simAt(ball, 3.6 + (i % 2) * 0.4, 0.8 - i * 0.32, 0).visible = i < swap));
      looseTag.visible = swap > 0;
      n27Write(core, `${protons}+`);
      n27Write(
        name,
        swap
          ? `${element} ion: ${s}${Math.abs(swap) > 1 ? "²³"[Math.abs(swap) - 2] : ""}${swap > 0 ? "⁺" : "⁻"}`
          : `${element} (${s})`,
      );
      const way =
        charge > 0
          ? `gives ${charge}`
          : charge < 0
            ? `takes ${-charge}`
            : outer === (protons > 2 ? 8 : 2)
              ? "full"
              : "shares";
      n27Write(
        does,
        swap ? (swap > 0 ? `gave ${swap}: plus ion` : `took ${-swap}: minus ion`) : `outer ${outer}: ${way}`,
      );
      S.say(
        swap
          ? `Now the outer shell is full and the counts no longer match: an ion. "Atoms want a full shell" is a shorthand: the trade pays only when two ions pull together.`
          : ion
            ? `${element} seldom makes an ion: ${way === "full" ? "the outer shell is already full" : "sharing electrons is the easier way"}. Try sodium (11) or chlorine (17).`
            : `${element}: electrons in shells of ${full.join(", ")}. With ${outer} in the outer shell, this atom mostly ${
                charge > 0
                  ? "gives electrons away"
                  : charge < 0
                    ? "takes more in"
                    : way === "shares"
                      ? "shares electrons"
                      : "joins with nobody"
              }. The rings are for counting; they are not tracks.`,
      );
    };
    S.slider("Protons", [1, 18, 11, 1], "", (v) => ((protons = v), draw()));
    S.toggle("Make an ion", false, (yes) => ((ion = yes), draw()));
  },
};

// ---- Only whole waves fit ---------------------------------------------------------------------------------------------
SIMS["held-wave-fits"] = {
  title: "Only whole waves fit",
  run(S) {
    const { T, scene } = S,
      PEGS = [-3.6, 3.6],
      STRING = 2.45,
      RING = [0, -0.5],
      R = 1.3,
      string = n27Dots(T, 160, 0xffffff, 0.2),
      laps = [n27Dots(T, 200, 0x7fe0ff, 0.2), n27Dots(T, 200, 0xff9f5a, 0.13)],
      stringTag = life4Name(S, "6.5 loops: fits the pegs", [0, 3.35, 0], 0.48),
      ringTag = life4Name(S, "cancels: not allowed", [0, -2.6, 0], 0.5),
      lapTags = [
        life4Name(S, "1st lap", [-2.9, 0.2, 0], 0.48),
        life4Name(S, "2nd lap: upside down", [3.1, 0.2, 0], 0.45),
      ];
    scene.add(
      string.pts,
      ...laps.map((lap) => lap.pts),
      n27Ring(T, R, 0x44536e, 0.015).translateX(RING[0]).translateY(RING[1]),
      n27Ball(T, 0.1, 0xffb04a, [RING[0], RING[1], 0], { emissive: 0xff8a00 }),
      ...PEGS.map((x) => simShape(T, new T.CylinderGeometry(0.1, 0.1, 0.7, 12), 0xb98a55, [x, STRING, 0])),
    );
    life4Name(S, "veena string", [-2.6, 1.7, 0], 0.48);
    life4Name(S, "peg", [PEGS[1] + 0.1, STRING - 0.6, 0], 0.42);
    life4Name(S, "electron wave", [-3.0, -1.4, 0], 0.48);
    life4Name(S, "nucleus", [RING[0], RING[1] - 0.35, 0], 0.4);
    n27View(S, 12.5, 0.45, 0.02);
    let waves = 3,
      time = 0;
    const draw = () => {
      const fits = waves % 1 === 0,
        beat = S.calm ? 1 : Math.cos(time * 3),
        tall = fits ? 0.42 * beat : 0.42;
      for (let i = 0; i < 160; i++) {
        const k = i / 159;
        string.pos.set([simMix(PEGS[0], PEGS[1], k), STRING + tall * Math.sin(waves * Math.PI * k), 0], i * 3);
      }
      string.done();
      string.pts.material.color.set(fits ? 0xffffff : 0xff6b6b);
      laps.forEach((lap, n) => {
        for (let i = 0; i < 200; i++) {
          const a = (i / 200) * 6.283,
            far = R + 0.36 * (fits ? beat : 1) * Math.sin(waves * (a + n * 6.283));
          lap.pos.set([RING[0] + far * Math.cos(a), RING[1] + far * Math.sin(a), n * 0.02], i * 3);
        }
        lap.done();
      });
      n27Write(lapTags[1], fits ? "2nd lap: on top" : "2nd lap: upside down");
      n27Write(stringTag, fits ? `${waves} loops: fits the pegs` : "end misses the peg");
      n27Write(ringTag, fits ? `fits: allowed step ${waves}` : "cancels: not allowed");
      S.say(
        fits
          ? `${waves} whole wave${waves > 1 ? "s fit" : " fits"} round the ring, so each lap lands on the last and the pattern stays: one of Bohr's steps. (A real atom's wave is held in three directions.)`
          : `${waves} waves do not fit: the second lap is upside down on the first and cancels it. So no in-between energy is allowed, as Louis de Broglie saw in 1924.`,
      );
    };
    S.slider("Waves", [1, 6, 3, 0.5], "", (v) => ((waves = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};
