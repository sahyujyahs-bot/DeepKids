/* 3D scenes about animals, plants, sorting living beings and what life is (list: app/content/3d_sims/MASTER.md).
   Engine and the way a scene is written: 12-sim-engine.js. Small pieces shared by the scenes in this file start with `nat`. */
const natMesh = (T, geo, color, pos, scale, opacity) => lifeMesh(T, geo, lifeMat(T, color, opacity), pos, scale);
const natBall = (T, r, color, pos, scale, opacity) =>
  natMesh(T, new T.SphereGeometry(r, 20, 14), color, pos, scale, opacity);
// a round bar between two points
const natRod = (T, a, b, r, color) => {
  const va = new T.Vector3(...a),
    vb = new T.Vector3(...b),
    m = new T.Mesh(new T.CylinderGeometry(r, r, va.distanceTo(vb), 8), lifeMat(T, color));
  m.position.copy(va).add(vb).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), vb.sub(va).normalize());
  return m;
};
// the same "chance" numbers every time, so Start again gives the same picture
const natRandom = (seed) => () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;
const natMix = (a, b, t) => a + (b - a) * Math.max(0, Math.min(1, t));
// a row of buttons where one is chosen: natChoice(S, ["A", "B"], 0, (i) => …) gives pick(i)
const natChoice = (S, names, start, fn) => {
  const pick = (i) => {
      elfChosen(bts, i);
      fn(i);
    },
    bts = S.buttons(names.map((n, i) => [n, () => pick(i)]));
  pick(start);
  return pick;
};
// a Play button that moves a slider from lo to hi and round again; for a child who asked for less motion it steps instead
const natPlay = (S, slider, [lo, hi], seconds, now) => {
  let on = false;
  S.buttons([
    [
      S.calm ? "Next step ▶" : "▶ Play",
      (bt) => {
        if (S.calm) return slider.set(now() >= hi ? lo : Math.min(hi, now() + (hi - lo) / 8));
        on = !on;
        bt.textContent = on ? "⏸ Pause" : "▶ Play";
      },
    ],
  ]);
  S.frame((dt) => on && slider.set(now() >= hi ? lo : Math.min(hi, now() + (dt * (hi - lo)) / seconds)));
};
// the hour in a child's words: 15 gives "3 in the afternoon"
const natHour = (h) => {
  const n = Math.round(h) % 24;
  return n === 0
    ? "Midnight"
    : n === 12
      ? "Noon"
      : `${n % 12} ${n < 5 ? "at night" : n < 12 ? "in the morning" : n < 17 ? "in the afternoon" : n < 20 ? "in the evening" : "at night"}`;
};
// a flat floor
const natFloor = (T, color, [w, d], [x, y, z]) => natMesh(T, new T.BoxGeometry(w, 0.2, d), color, [x, y - 0.1, z]);
// a simple bird looking along +x, feet at y = 0: { g, head, wings, tail }
const natBird = (T, { body = 0x1d1f24, collar, beak = 0x2a2a2a, size = 1 }) => {
  const g = new T.Group(),
    head = new T.Group(),
    wings = [1, -1].map((s) => natBall(T, 0.42, body, [-0.05, 0.98, s * 0.42], [1.2, 0.5, 0.25])),
    tail = natMesh(T, new T.BoxGeometry(0.8, 0.07, 0.32), body, [-1, 0.85, 0]),
    bill = natMesh(T, new T.ConeGeometry(0.1, 0.42, 10), beak, [0.62, 0.1, 0]);
  bill.rotation.z = -Math.PI / 2;
  head.add(natBall(T, 0.3, body, [0.22, 0.14, 0]), bill);
  for (const s of [1, -1]) head.add(natBall(T, 0.05, 0xffffff, [0.36, 0.22, s * 0.22]));
  head.position.set(0.55, 1.12, 0);
  tail.rotation.z = 0.2;
  g.add(natBall(T, 0.5, body, [0, 0.9, 0], [1.5, 1, 1]), head, tail, ...wings);
  if (collar) g.add(natBall(T, 0.34, collar, [0.5, 1.08, 0], [1, 1.1, 1.05]));
  for (const s of [1, -1]) g.add(natRod(T, [0.1, 0.5, s * 0.16], [0.1, 0, s * 0.16], 0.035, 0x8a6a3a));
  g.scale.setScalar(size);
  return { g, head, wings, tail };
};

/* ---------- How animals learn: the crow and the tube ---------- */
const CROW_TUBE = { r: 0.5, h: 3.1, start: 1.3, reach: 2.4, stone: 0.22 };
SIMS["crow-tube"] = {
  title: "The crow and the tube of water",
  run(S) {
    const { T, scene, camera } = S,
      C = CROW_TUBE,
      area = Math.PI * C.r * C.r,
      stoneRise = ((4 / 3) * Math.PI * C.stone ** 3) / area, // how far one sunk stone lifts the water
      corkRise = stoneRise * 0.24, // a floating cork only pushes aside water as heavy as the cork
      glass = new T.Mesh(
        new T.CylinderGeometry(C.r + 0.04, C.r + 0.04, C.h, 32, 1, true),
        new T.MeshStandardMaterial({ color: 0xcfe8ff, transparent: true, opacity: 0.22, side: T.DoubleSide }),
      ),
      water = natMesh(T, new T.CylinderGeometry(C.r, C.r, 1, 32), 0x3b8fe0, [0, 0, 0], [1, 1, 1], 0.6),
      sand = natMesh(T, new T.CylinderGeometry(C.r, C.r, C.start, 32), 0xd9b56c, [0, C.start / 2, 0]),
      float = new T.Group(),
      line = natMesh(T, new T.TorusGeometry(C.r + 0.07, 0.025, 8, 40), 0xffffff, [0, C.reach, 0]),
      things = [],
      crow = natBird(T, { collar: 0x7c8086, size: 0.95 }),
      perch = natMesh(T, new T.BoxGeometry(1.5, C.reach + 0.55, 1.2), 0x8a6a48, [1.75, (C.reach + 0.55) / 2, 0]);
    glass.position.y = C.h / 2;
    line.rotation.x = Math.PI / 2;
    float.add(
      natMesh(T, new T.CylinderGeometry(0.16, 0.16, 0.1, 16), 0xc9a26b, [0, 0, 0]),
      natMesh(T, new T.CapsuleGeometry(0.05, 0.22, 4, 8), 0xff8f9c, [0, 0.1, 0]),
    );
    float.children[1].rotation.z = Math.PI / 2;
    crow.g.position.set(1.45, C.reach + 0.55, 0);
    crow.g.rotation.y = Math.PI;
    for (let i = 0; i < 24; i++) {
      const m = natMesh(T, new T.SphereGeometry(C.stone, 7, 5), 0x8d9096, [0, 0, 0]);
      things.push(m);
      scene.add(m);
    }
    scene.add(natFloor(T, 0x5d7f56, [7, 4], [0.5, 0, 0]), glass, water, sand, float, line, crow.g, perch);
    S.label("Her beak reaches here", [-1.9, C.reach + 0.3, 0], 0.55);
    S.label("House crow", [1.6, C.reach + 2.2, 0], 0.6);
    const worm = S.label("Worm on a float", [-1.8, C.start, 0], 0.5);
    camera.position.set(-0.6, 2.9, 8.2);
    S.orbit.target.set(0.3, 1.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    let n = 6,
      kind = 0;
    const draw = () => {
      const top = C.start + (kind === 0 ? n * stoneRise : kind === 1 ? n * corkRise : 0),
        got = top >= C.reach;
      water.visible = kind < 2;
      sand.visible = kind === 2;
      water.scale.y = top;
      water.position.y = top / 2;
      things.forEach((m, i) => {
        const layer = Math.floor(i / 3),
          a = (i % 3) * 2.094 + layer * 1.047,
          // stones sink to the bottom (or lie on the sand); corks float in a heap on the water
          y =
            kind === 0
              ? C.stone + layer * 0.3
              : kind === 1
                ? top + 0.05 + layer * 0.3
                : C.start + C.stone + layer * 0.3;
        m.visible = i < n && y < C.h;
        m.position.set(Math.cos(a) * 0.26, y, Math.sin(a) * 0.26);
        m.material.color.set(kind === 1 ? 0xcaa06a : 0x8d9096);
      });
      float.position.set(0, kind === 2 ? C.start + 0.05 : top + 0.02, 0);
      worm.position.y = float.position.y - 0.3;
      crow.head.rotation.z = got ? -1.1 : -0.35;
      const tail = got ? "The worm is high enough. She can reach!" : "The worm is still too low for her beak.";
      S.say(
        kind === 0
          ? `${n} stones in. A stone sinks and pushes water out of its way, so the water rises. ${tail} Rooks and crows have done this in real tests. Do they understand why it works? Scientists still argue about that.`
          : kind === 1
            ? `${n} corks in${n > 12 ? ": the tube is full of corks" : ""}. A cork floats. A floating thing pushes aside only a little water, so the water hardly rises. ${tail} In tests, crows mostly chose things that sink.`
            : `${n} stones on sand. Sand cannot flow up round the stones the way water does, so nothing rises. ${tail} In tests, crows chose the tube of water over a tube of sand.`,
      );
    };
    S.slider("How many dropped in", [0, 24, 6, 1], "", (v) => {
      n = v;
      draw();
    });
    natChoice(S, ["Stones", "Light corks", "Stones on sand"], 0, (i) => {
      kind = i;
      draw();
    });
  },
};

/* ---------- Born knowing: turtle hatchlings and the lights ---------- */
SIMS["turtle-run"] = {
  title: "Which way to the sea?",
  run(S) {
    const { T, scene, camera } = S,
      STEPS = 120,
      LAMP = [4.6, 0, -1.2],
      rnd = natRandom(41),
      babies = [],
      lampLight = new T.PointLight(0xffd27a, 0, 14, 1.2),
      glow = new T.Mesh(
        new T.PlaneGeometry(4.6, 3),
        new T.MeshBasicMaterial({ color: 0xbfd4ff, transparent: true, opacity: 0.4 }),
      ),
      bulb = new T.Mesh(new T.SphereGeometry(0.22, 16, 12), new T.MeshBasicMaterial({ color: 0xffd27a })),
      hood = natMesh(T, new T.ConeGeometry(0.5, 0.45, 16, 1, true), 0x2c2f38, [LAMP[0], 2.75, LAMP[2]]);
    S.ambient.intensity = 0.55;
    S.sun.intensity = 0.7;
    S.sun.color.set(0xa9c4ff);
    S.sun.position.set(-8, 6, 0);
    glow.position.set(-5.8, 0.02, 0);
    glow.rotation.x = -Math.PI / 2; // moonlight lying on the water
    bulb.position.set(LAMP[0], 2.5, LAMP[2]);
    lampLight.position.copy(bulb.position);
    hood.material.side = T.DoubleSide;
    scene.add(
      natFloor(T, 0xcdb98a, [7.6, 7], [0.3, 0, 0]),
      natFloor(T, 0x1d417a, [5, 7], [-6, -0.04, 0]),
      natFloor(T, 0x3c4a34, [2.2, 7], [5.6, 0.12, 0]),
      natBall(T, 0.45, 0xf3f1e4, [-7.4, 2.6, -3]),
      natRod(T, [LAMP[0], 0, LAMP[2]], [LAMP[0], 2.5, LAMP[2]], 0.06, 0x555a66),
      natBall(T, 0.45, 0xb9a57a, [1.6, -0.05, 0.2], [1, 0.25, 1]),
      glow,
      bulb,
      lampLight,
      hood,
    );
    for (let i = 0; i < 12; i++) {
      const g = new T.Group(),
        shell = 0x3d4a3e;
      g.scale.setScalar(1.7);
      g.add(natBall(T, 0.16, shell, [0, 0.08, 0], [1.25, 0.5, 1]), natBall(T, 0.07, 0x55624f, [0.22, 0.09, 0]));
      for (const [fx, fz] of [
        [0.1, 0.2],
        [0.1, -0.2],
        [-0.14, 0.15],
        [-0.14, -0.15],
      ])
        g.add(natBall(T, 0.09, 0x55624f, [fx, 0.04, fz], [0.7, 0.2, 1.3]));
      scene.add(g);
      babies.push({
        g,
        z0: (rnd() - 0.5) * 1.2,
        x0: 1.6 + (rnd() - 0.5) * 0.6,
        pull: 0.45 + rnd() * 1.1,
        wob: rnd() * 6,
        path: [],
      });
    }
    S.label("Sea", [-5.4, 0.5, 2.4], 0.7);
    S.label("Bright sea sky", [-5.9, 1.6, -3], 0.6);
    S.label("Nest", [1.6, 0.7, 0.4], 0.55);
    S.label("Street lamp", [LAMP[0], 3.5, LAMP[2]], 0.6);
    camera.position.set(-0.7, 9.6, 12);
    S.orbit.target.set(-0.7, 0, 0.8);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = 1.45;
    let lamp = 7,
      shade = false,
      time = 7;
    // every hatchling turns to where the low light is brightest: the sky over the sea pulls one way, the lamp the other
    const walk = () => {
      const power = (lamp / 10) * (shade ? 0.12 : 1) * 1.5;
      for (const b of babies) {
        let [x, z] = [b.x0, b.z0],
          done = "";
        b.path = [];
        for (let s = 0; s <= STEPS; s++) {
          b.path.push([x, z, done]);
          if (done) continue;
          const lx = LAMP[0] - x,
            lz = LAMP[2] - z,
            d = Math.hypot(lx, lz),
            w = (power * b.pull) / (1 + (d / 4.5) ** 2),
            dx = -1 + (w * lx) / d + Math.sin(s * 0.3 + b.wob) * 0.35,
            dz = (w * lz) / d + Math.cos(s * 0.23 + b.wob) * 0.35,
            len = Math.hypot(dx, dz) || 1;
          x += (dx / len) * 0.075;
          z = Math.max(-3.2, Math.min(3.2, z + (dz / len) * 0.075));
          if (x < -3.6) done = "sea";
          else if (d < 0.6 + b.pull * 0.5 || x > 4) done = "lamp";
        }
        b.end = b.path[STEPS][2];
      }
    };
    const draw = () => {
      const s = Math.round((time / 10) * STEPS);
      let sea = 0,
        lost = 0;
      for (const b of babies) {
        const [x, z, done] = b.path[s],
          [px, pz] = b.path[Math.max(0, s - 3)];
        b.g.position.set(x, 0, z);
        if (s > 2 && (x !== px || z !== pz)) b.g.rotation.y = Math.atan2(-(z - pz), x - px);
        else if (s <= 2) b.g.rotation.y = Math.PI;
        b.g.visible = done !== "sea";
        if (done === "sea") sea++;
        if (done === "lamp") lost++;
      }
      lampLight.intensity = lamp * (shade ? 1.2 : 3);
      bulb.material.color.setScalar(1).multiplyScalar(0.25 + lamp * 0.075);
      bulb.material.color.b *= 0.5;
      hood.visible = shade;
      const lampSays =
        lamp === 0
          ? "The lamp is off."
          : shade
            ? "The lamp has a hood, so its light falls on the road and not on the beach."
            : `The lamp is on (${lamp} out of 10).`;
      S.say(
        `${lampSays} After ${time} minutes: ${sea} of 12 hatchlings are in the sea and ${lost} went to the lamp. A hatchling is born knowing to crawl to the brightest low light. On a dark beach that is the sky over the sea. (She uses other clues too, like the slope of the sand. Olive ridley turtles nest on Odisha's beaches.)`,
      );
    };
    S.slider("Street lamp", [0, 10, 7, 1], "", (v) => {
      lamp = v;
      walk();
      draw();
    });
    const clock = S.slider("Minutes since hatching", [0, 10, 7, 0.25], "", (v) => {
      time = v;
      draw();
    });
    S.toggle("Hood on the lamp", false, (on) => {
      shade = on;
      walk();
      draw();
    });
    natPlay(S, clock, [0, 10], 9, () => time);
  },
};

/* ---------- Finding food and staying alive: hide the caterpillar ---------- */
const HIDE_PLACES = [
  { name: "On green leaves", base: [74, 150, 58], word: "green leaves" },
  { name: "On brown bark", base: [124, 86, 52], word: "brown bark" },
];
const HIDE_YELLOW = [185, 177, 60]; // the colour half way along the slider
// a picture of many leaves (or flakes of bark) in shades near one colour
const hideGround = (T, [r, g, b]) => {
  const c = document.createElement("canvas"),
    x = c.getContext("2d"),
    rnd = natRandom(7);
  c.width = c.height = 512;
  x.fillStyle = `rgb(${r * 0.8},${g * 0.8},${b * 0.8})`;
  x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 260; i++) {
    const k = 0.72 + rnd() * 0.5;
    x.fillStyle = `rgb(${r * k},${g * k},${b * k})`;
    x.beginPath();
    x.ellipse(rnd() * 512, rnd() * 512, 26 + rnd() * 30, 9 + rnd() * 10, rnd() * Math.PI, 0, 2 * Math.PI);
    x.fill();
  }
  return new T.CanvasTexture(c);
};
SIMS["hide-the-caterpillar"] = {
  title: "Hide the caterpillar",
  run(S) {
    const { T, scene, camera } = S,
      rnd = natRandom(19),
      skin = new T.MeshStandardMaterial({ roughness: 0.8 }),
      floor = new T.Mesh(new T.PlaneGeometry(9, 6.6), new T.MeshStandardMaterial({ roughness: 1 })),
      maps = HIDE_PLACES.map((p) => hideGround(T, p.base)),
      bird = natBird(T, { body: 0x6a4a2c, beak: 0xe0a030, size: 0.8 }),
      cats = [],
      order = [3, 8, 0, 6, 1, 9, 4, 7, 2, 5]; // who is spotted first, second, third…
    floor.rotation.x = -Math.PI / 2;
    bird.g.position.set(-4.2, 0, -2.6);
    bird.g.rotation.y = -0.6;
    scene.add(floor, bird.g);
    for (let i = 0; i < 10; i++) {
      const g = new T.Group(),
        ring = natMesh(T, new T.TorusGeometry(0.55, 0.035, 8, 32), 0xffffff, [0, 0.05, 0]),
        segs = [];
      for (let k = 0; k < 6; k++) {
        const m = new T.Mesh(new T.SphereGeometry(0.11, 12, 8), skin);
        m.position.set((k - 2.5) * 0.15, 0.1, 0);
        segs.push(m);
        g.add(m);
      }
      ring.rotation.x = Math.PI / 2;
      g.add(ring);
      g.position.set(-3.4 + (i % 5) * 1.7 + (rnd() - 0.5) * 0.9, 0, (i < 5 ? -1.5 : 1.4) + (rnd() - 0.5) * 1.6);
      g.rotation.y = rnd() * Math.PI;
      scene.add(g);
      cats.push({ segs, ring, luck: (order[i] + 0.5) / 10, wave: rnd() * 6 });
    }
    S.label("Bird", [-4.2, 1.9, -2.6], 0.6);
    camera.position.set(0, 9.2, 5.2);
    S.orbit.target.set(0, 0, 0.1);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = 1.3;
    let hue = 3,
      place = 0,
      moving = false;
    const draw = () => {
      const [from, to] = hue <= 5 ? [HIDE_PLACES[0].base, HIDE_YELLOW] : [HIDE_YELLOW, HIDE_PLACES[1].base],
        col = from.map((c, i) => natMix(c, to[i], (hue <= 5 ? hue : hue - 5) / 5)),
        gap = Math.hypot(...col.map((c, i) => c - HIDE_PLACES[place].base[i])) / 110, // how different the two colours are
        seen = Math.min(1, 0.1 + gap * 0.95 + (moving ? 0.35 : 0)),
        found = cats.filter((c) => (c.ring.visible = c.luck < seen)).length;
      skin.color.setRGB(col[0] / 255, col[1] / 255, col[2] / 255, T.SRGBColorSpace);
      floor.material.map = maps[place];
      floor.material.needsUpdate = true;
      S.say(
        `The bird looked for one minute and found ${found} of 10 caterpillars (ringed). ${
          found <= 3
            ? "Their colour matches the " + HIDE_PLACES[place].word + ", so they are hard to see. That is camouflage."
            : found >= 8
              ? "Their colour stands out against the " + HIDE_PLACES[place].word + "."
              : "Some match well enough to be missed."
        }${moving ? " Wriggling gives a caterpillar away, even with the right colour." : ""} Hiding needs three things together: the body, the place and the eyes that look.`,
      );
    };
    S.slider("Caterpillar colour: green to brown", [0, 10, 3, 1], "", (v) => {
      hue = v;
      draw();
    });
    natChoice(
      S,
      HIDE_PLACES.map((p) => p.name),
      0,
      (i) => {
        place = i;
        draw();
      },
    );
    S.toggle("Caterpillars wriggle", false, (on) => {
      moving = on;
      draw();
    });
    S.frame((dt, t) => {
      for (const c of cats)
        c.segs.forEach((m, k) => (m.position.z = moving && !S.calm ? Math.sin(t * 5 + k * 0.9 + c.wave) * 0.07 : 0));
    });
  },
};

/* ---------- Animal minds: brains side by side ---------- */
// brains as balls with the same volume as the real brain; 1 unit is about 1 cm. Weights: elephant about 5 kg, human
// about 1.35 kg, house crow about 10 g, honeybee about 1 mg.
const BRAINS = [
  { name: "Elephant", x: 0, r: 10.6, zoom: 0, col: 0xe6a6a0, grams: "about 5 kilograms" },
  { name: "Human", x: 19, r: 6.9, zoom: 14, col: 0xeab0a6, grams: "about 1.3 kilograms" },
  { name: "Crow", x: 28, r: 1.34, zoom: 52, col: 0xe2a59c, grams: "about 10 grams" },
  { name: "Bee", x: 30.2, r: 0.062, zoom: 100, col: 0xe8c58a, grams: "about 1 milligram" },
];
SIMS["brain-line-up"] = {
  title: "Brain line-up: is bigger cleverer?",
  run(S) {
    const { T, scene, camera } = S,
      names = BRAINS.map((b) => {
        const g = new T.Group();
        // two halves side by side, with a groove between
        for (const s of [1, -1]) g.add(natBall(T, b.r, b.col, [0, 0, s * b.r * 0.32], [1.05, 0.9, 0.66]));
        g.position.set(b.x, b.r * 0.9, 0);
        scene.add(g);
        return S.label(b.name, [b.x, b.r * 1.9 + b.r * 0.35, 0], Math.max(0.045, b.r * 0.42));
      }),
      seed = natBall(T, 0.15, 0xf0e2c0, [30.55, 0.05, 0], [1, 0.33, 0.6]),
      seedName = S.label("Sesame seed", [30.62, 0.2, 0], 0.045);
    scene.add(natFloor(T, 0x39465f, [60, 30], [14, 0, 0]), seed);
    S.orbit.enableZoom = false;
    let zoom = 0,
      numbers = false;
    const at = () => BRAINS.reduce((a, b) => (Math.abs(b.zoom - zoom) < Math.abs(a.zoom - zoom) ? b : a));
    const draw = () => {
      const t = zoom / 100,
        dist = 62 * (0.75 / 62) ** t,
        tx = t < 0.5 ? natMix(13, 28, t * 2) : natMix(28, 30.3, (t - 0.5) * 2),
        ty = natMix(7, 0.08, t ** 0.5),
        dir = camera.position.clone().sub(S.orbit.target).normalize();
      if (!Number.isFinite(dir.x) || dir.lengthSq() < 0.5) dir.set(0, 0.25, 1).normalize();
      S.orbit.target.set(tx, ty, 0);
      camera.position.copy(S.orbit.target).addScaledVector(dir, dist);
      S.orbit.minDistance = S.orbit.maxDistance = dist;
      camera.near = dist / 50;
      camera.updateProjectionMatrix();
      names.forEach((n, i) => (n.visible = dist > BRAINS[i].r * 1.6 && dist < BRAINS[i].r * 90));
      seedName.visible = dist < 3;
      const b = at(),
        w = numbers ? ` (${b.grams})` : "";
      S.say(
        (b.name === "Elephant"
          ? `The elephant's brain${w} is the biggest here, far bigger than a human's. If bigger always meant cleverer, elephants would beat us at everything. Elephants do remember far-off water and know themselves in a mirror.`
          : b.name === "Human"
            ? `A human brain${w} is smaller than an elephant's or a whale's. Zoom in to find the crow and the bee.`
            : b.name === "Crow"
              ? `A crow's brain${w} would sit on a spoon. Yet some crows make hooked tools from twigs. A crow's nerve cells are small and packed tightly, so a great many fit in.`
              : `A honeybee's brain${w} is smaller than a sesame seed. Yet bees learn colours, smells and the time of day, and tell each other where the flowers are.`) +
          " The balls are true in size to each other, not in shape.",
      );
    };
    camera.position.set(13, 22, 66);
    S.orbit.target.set(13, 7, 0);
    const slider = S.slider("Zoom in", [0, 100, 0, 1], "", (v) => {
      zoom = v;
      draw();
    });
    S.buttons(BRAINS.map((b) => [b.name, () => slider.set(b.zoom)]));
    S.toggle("Show weights", false, (on) => {
      numbers = on;
      draw();
    });
  },
};

/* ---------- Animals around us: a burrow on a hot day ---------- */
// the ground in the sun and the air deep in a burrow through one summer day in the Thar desert, in °C. The numbers are
// made to be like real ones (sand in the sun can pass 60 °C; half a metre down the day's swing is about a degree).
const burrowGround = (h) => {
  const day = h >= 6.5 && h <= 20,
    base = day ? natMix(22, 24, (h - 6.5) / 13.5) : natMix(24, 22, ((h + 4) % 24) / 10.5);
  return base + (day ? 37 * Math.sin((Math.PI * (h - 6.5)) / 13.5) ** 1.3 : 0);
};
const burrowDeep = (h) => 31 + Math.sin((2 * Math.PI * (h - 16)) / 24);
const burrowWord = (t) => (t < 27 ? "cool" : t < 35 ? "warm" : t < 45 ? "hot" : "burning hot");
SIMS["burrow-cool"] = {
  title: "A burrow on a hot day",
  run(S) {
    const { T, scene, camera } = S,
      top = natMesh(T, new T.BoxGeometry(9, 0.16, 2.6), 0xd9c08a, [0, 0, -1.3]),
      sun = new T.Mesh(new T.SphereGeometry(0.45, 20, 14), new T.MeshBasicMaterial({ color: 0xffd23d })),
      room = natBall(T, 0.75, 0x4a3524, [1.6, -2.3, 0.02], [1.25, 0.8, 0.12]),
      gerbil = new T.Group(),
      fur = 0xc9a36a,
      hole = [-2.2, 0, 0.05],
      bend = [-0.6, -1.5, 0.05];
    gerbil.add(
      natBall(T, 0.3, fur, [0, 0.26, 0], [1.4, 0.9, 0.9]),
      natBall(T, 0.2, fur, [0.42, 0.36, 0]),
      natBall(T, 0.04, 0x111111, [0.55, 0.42, 0.14]),
      natBall(T, 0.08, 0xb98d5a, [0.36, 0.56, 0.12]),
      natBall(T, 0.08, 0xb98d5a, [0.36, 0.56, -0.12]),
      natRod(T, [-0.38, 0.2, 0], [-0.95, 0.42, 0], 0.03, 0xb98d5a),
    );
    scene.add(
      natMesh(T, new T.BoxGeometry(9, 3.6, 2.6), 0x8a6844, [0, -1.88, -1.3]),
      top,
      sun,
      room,
      natRod(T, hole, bend, 0.24, 0x4a3524),
      natRod(T, bend, [1.2, -2.2, 0.05], 0.24, 0x4a3524),
      natBall(T, 0.24, 0x4a3524, bend),
      gerbil,
    );
    const groundName = mechText(S, [1.8, 0.75, 0], 0.011, 2),
      deepName = mechText(S, [1.6, -3.25, 0.3], 0.011, 2);
    S.label("Burrow", [-0.2, -0.75, 0.3], 0.5);
    camera.position.set(0, 1.2, 11);
    S.orbit.target.set(0, -0.7, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    let hour = 14,
      numbers = false;
    const draw = () => {
      const g = burrowGround(hour),
        d = burrowDeep(hour),
        up = Math.sin((Math.PI * (hour - 6.5)) / 13.5),
        day = hour >= 6.5 && hour <= 20,
        out = day && g < 40,
        num = (t) => (numbers ? `, about ${Math.round(t)} °C` : "");
      sun.visible = day;
      sun.position.set(-4 * Math.cos((Math.PI * (hour - 6.5)) / 13.5), 0.5 + up * 2.1, -2.5);
      S.sun.position.copy(sun.position);
      S.sun.intensity = day ? 0.6 + up * 1.8 : 0.15;
      S.ambient.intensity = day ? 1.1 : 0.55;
      top.material.color.set(0xd9c08a).lerp(new T.Color(0xff5a2a), natMix(0, 1, (g - 30) / 30));
      gerbil.position.set(out ? -3.3 : 1.5, out ? 0.08 : -2.75, out ? -0.6 : 0.2);
      groundName.set(["Ground: " + burrowWord(g), ...(numbers ? [`about ${Math.round(g)} °C`] : [])]);
      deepName.set(["Burrow: " + burrowWord(d), ...(numbers ? [`about ${Math.round(d)} °C`] : [])]);
      S.say(
        `${natHour(hour)}. The open ground is ${burrowWord(g)}${num(g)}. Deep in the burrow it is ${burrowWord(d)}${num(d)}, and hardly changes all day. ${
          out
            ? "The desert gerbil is out feeding while the ground is not too hot."
            : day
              ? "The desert gerbil rests below. The soil above keeps the Sun's heat out."
              : "Night. The gerbil sleeps below, where the soil holds a little of the day's warmth."
        }${numbers ? " (The numbers are made to be like a summer day in the Thar. Test your own soil with a thermometer.)" : ""}`,
      );
    };
    const clock = S.slider("Hour of the day", [0, 24, 14, 0.5], "", (v) => {
      hour = v;
      draw();
    });
    S.toggle("Show temperatures", false, (on) => {
      numbers = on;
      draw();
    });
    natPlay(S, clock, [0, 24], 16, () => hour);
  },
};

/* ---------- How animals choose partners: the long tail ---------- */
SIMS["long-tail-flight"] = {
  title: "The cost of a long tail",
  run(S) {
    const { T, scene, camera } = S,
      male = natBird(T, { body: 0x17181c, beak: 0x9fb6c9, size: 0.9 }),
      female = natBird(T, { body: 0x9a7a4c, beak: 0xb9a27a, size: 0.6 }),
      feathers = [-0.12, -0.04, 0.04, 0.12].map((z) =>
        natMesh(T, new T.BoxGeometry(1, 0.11, 0.07), 0x17181c, [0, 0, z]),
      ),
      tufts = [],
      bars = [0x7ad36b, 0xff8a4a].map((c, i) => natMesh(T, new T.BoxGeometry(0.5, 1, 0.5), c, [3.3 + i * 1.1, 0, -1])),
      rnd = natRandom(5);
    for (const s of [1, -1]) male.g.add(natBall(T, 0.16, 0xe8452c, [0.2, 1.2, s * 0.36], [1.3, 0.6, 0.5]));
    male.tail.visible = false;
    feathers.forEach((f) => male.g.add(f));
    male.g.position.set(-0.6, 2.3, 0);
    female.g.position.set(-4.3, 0.9, 2);
    female.g.rotation.y = 0.5;
    scene.add(
      natFloor(T, 0x6f9a4a, [12, 6], [0, 0, 0]),
      male.g,
      female.g,
      natRod(T, [-4.3, 0, 2], [-4.3, 0.9, 2], 0.04, 0xb9a35a),
      ...bars,
    );
    for (let i = 0; i < 26; i++) {
      const m = natMesh(T, new T.ConeGeometry(0.09, 0.5 + rnd() * 0.5, 5), 0x9fb85a, [
        rnd() * 12 - 6,
        0.3,
        rnd() * 4.4 - 2.6,
      ]);
      tufts.push(m);
      scene.add(m);
    }
    S.label("Male widowbird", [-0.6, 4.1, 0], 0.6);
    S.label("Female", [-4.3, 2.2, 2], 0.55);
    S.label("Chosen", [3.3, -0.45, -0.4], 0.5);
    S.label("Work", [4.4, -0.45, -0.4], 0.5);
    camera.position.set(0, 3.2, 10.5);
    S.orbit.target.set(0, 1.8, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    let cm = 50;
    const draw = () => {
      const k = cm / 75; // 0 to 1: no tail to the longest tail tried
      feathers.forEach((f, i) => {
        f.scale.x = 0.2 + k * 3.6;
        // each feather hangs from the same root, a little lower than the one before, like a fan seen from the side
        f.rotation.z = 0.12 + k * 0.2 + i * 0.07;
        f.position.set(
          -0.7 - (Math.cos(f.rotation.z) * f.scale.x) / 2,
          0.88 - (Math.sin(f.rotation.z) * f.scale.x) / 2,
          f.position.z,
        );
      });
      male.g.rotation.z = k * 0.3; // a heavy tail drags: he flies tilted up, and slowly
      bars.forEach((b, i) => {
        b.scale.y = 0.3 + k * (i ? 2.6 : 2.9);
        b.position.y = b.scale.y / 2;
      });
      S.say(
        (cm < 20
          ? `A ${cm} cm tail. Flying is easy and fast, but female widowbirds seldom choose a short-tailed male.`
          : cm <= 55
            ? `A ${cm} cm tail, about what a male widowbird in Kenya really grows. He flies slowly and works hard, and a hunter can spot him. Yet females nest most with long-tailed males.`
            : `A ${cm} cm tail, longer than any real one. In 1982 Malte Andersson glued extra tail on to some males. Those males got the most new nests. But such a tail costs even more to grow and carry.`) +
          " A display is a balance between being chosen and its cost. (The two bars are a rough model, not measurements.)",
      );
    };
    const slider = S.slider("Tail length", [5, 75, 50, 5], " cm", (v) => {
      cm = v;
      draw();
    });
    S.buttons([
      ["Cut short", () => slider.set(15)],
      ["Real", () => slider.set(50)],
      ["Extra long", () => slider.set(75)],
    ]);
    S.frame((dt, t) => {
      if (S.calm) return;
      const k = cm / 75,
        flap = Math.sin(t * (9 + k * 7)) * 0.7;
      male.wings.forEach((w, i) => (w.rotation.x = (i ? 1 : -1) * flap));
      male.g.position.y = 2.3 + Math.sin(t * 2) * 0.12;
      for (const m of tufts) m.position.x = m.position.x < -6 ? 6 : m.position.x - dt * (2.6 - k * 1.7); // the grass slides by more slowly when he is slow
    });
  },
};

/* ---------- Keys and kingdoms: the hidden tree ---------- */
// four messages copied from one first message, with a few letters changed at each copying: 1 and 2 are sisters, so are
// 3 and 4 (see the Hidden Tree Test in the lesson)
const HIDDEN_MESSAGES = ["GCTAATTCAAGT", "GCTCATTCAAGG", "TATCAGTCGACT", "GATCAGACGACT"];
const HIDDEN_PAIRS = [
  [0, 1],
  [0, 2],
  [0, 3],
  [1, 2],
  [1, 3],
  [2, 3],
];
const HIDDEN_COLOURS = { A: "#3f9d55", C: "#3f7fd0", G: "#d9a520", T: "#d0503f" };
SIMS["hidden-tree"] = {
  title: "The hidden family tree",
  run(S) {
    const { T, scene, camera } = S,
      faces = {},
      rows = [],
      tree = new T.Group(),
      marks = [];
    for (const [l, col] of Object.entries(HIDDEN_COLOURS)) {
      const c = document.createElement("canvas"),
        x = c.getContext("2d");
      c.width = c.height = 64;
      x.fillStyle = col;
      x.fillRect(0, 0, 64, 64);
      x.fillStyle = "#fff";
      x.font = "700 46px sans-serif";
      x.textAlign = "center";
      x.textBaseline = "middle";
      x.fillText(l, 32, 35);
      faces[l] = new T.CanvasTexture(c);
    }
    const rowY = (i) => 3.3 - i * 1.1;
    HIDDEN_MESSAGES.forEach((msg, i) => {
      const tiles = [...msg].map((l, k) => {
        const m = new T.Mesh(
          new T.BoxGeometry(0.5, 0.5, 0.2),
          new T.MeshStandardMaterial({ map: faces[l], roughness: 0.7, transparent: true }),
        );
        m.position.set(-2.4 + k * 0.56, rowY(i), 0);
        scene.add(m);
        return m;
      });
      rows.push(tiles);
      S.label(String(i + 1), [-3.15, rowY(i), 0], 0.7);
    });
    for (let k = 0; k < 12; k++) {
      const m = natMesh(T, new T.BoxGeometry(0.56, 0.12, 0.3), 0xffffff, [-2.4 + k * 0.56, 0, 0]);
      marks.push(m);
      scene.add(m);
    }
    // the tree: sisters join close to the messages, the two pairs join further back
    const twig = (a, b) => tree.add(natRod(T, a, b, 0.05, 0xf3e6b0));
    for (const [a, b] of [
      [0, 1],
      [2, 3],
    ]) {
      twig([-3.6, rowY(a), 0], [-4.3, rowY(a), 0]);
      twig([-3.6, rowY(b), 0], [-4.3, rowY(b), 0]);
      twig([-4.3, rowY(a), 0], [-4.3, rowY(b), 0]);
      twig([-4.3, (rowY(a) + rowY(b)) / 2, 0], [-5.2, (rowY(a) + rowY(b)) / 2, 0]);
    }
    twig([-5.2, rowY(0.5), 0], [-5.2, rowY(2.5), 0]);
    twig([-5.2, rowY(1.5), 0], [-5.8, rowY(1.5), 0]);
    scene.add(tree);
    const first = S.label("Start", [-6.1, rowY(1.5) + 0.4, 0], 0.5);
    camera.position.set(-1.2, 1.8, 11.2);
    S.orbit.target.set(-1.2, 1.7, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    let pair = 1,
      shown = false;
    const draw = () => {
      const [a, b] = HIDDEN_PAIRS[pair],
        diff = [...HIDDEN_MESSAGES[a]].map((l, k) => l !== HIDDEN_MESSAGES[b][k]),
        n = diff.filter(Boolean).length;
      rows.forEach((tiles, i) =>
        tiles.forEach((m, k) => {
          m.material.opacity = i === a || i === b ? 1 : 0.25;
          m.position.z = (i === a || i === b) && diff[k] ? 0.35 : 0;
        }),
      );
      // a white bar under each letter that differs, below the lower of the two rows
      marks.forEach((m, k) => {
        m.visible = diff[k];
        m.position.y = rowY(b) - 0.36;
      });
      tree.visible = first.visible = shown;
      S.say(
        `Messages ${a + 1} and ${b + 1} differ in ${n} of 12 letters (pushed forward, with a white bar). ${
          n <= 2
            ? "So few changes: they were copied from the same message not long ago. They are sisters."
            : "So many changes: their last shared message is further back."
        } ${
          shown
            ? "The tree joins the pairs with the fewest differences first."
            : "Try all six pairs and guess who the sisters are. Then show the hidden tree."
        } Scientists read family trees of living beings from gene letters in this way, with far longer messages and cleverer counting.`,
      );
    };
    S.slider("Which pair to compare", [1, 6, 2, 1], "", (v) => {
      pair = v - 1;
      draw();
    });
    S.toggle("Show the hidden tree", false, (on) => {
      shown = on;
      draw();
    });
  },
};

/* ---------- Sorting living things: looks like, or is related to ---------- */
const LOOKS_CLUES = [
  {
    name: "Breathing",
    tags: ["Gills", "Lungs", "Lungs"],
    say: "The shark takes oxygen from water with gills. The dolphin and the hippo breathe air with lungs. The dolphin must come up to breathe.",
  },
  {
    name: "Baby food",
    tags: ["No milk", "Milk", "Milk"],
    say: "A dolphin mother and a hippo mother feed their babies milk. A shark pup finds food alone from the first day.",
  },
  {
    name: "Skeleton",
    tags: ["Bendy gristle", "Bone", "Bone"],
    say: "A shark's skeleton is gristle, bendy like your ear. The dolphin and the hippo have bone, and a dolphin's flipper hides finger bones.",
  },
];
SIMS["looks-or-family"] = {
  title: "Looks alike, or is family?",
  run(S) {
    const { T, scene, camera } = S,
      grey = 0x7f8fa3,
      shark = new T.Group(),
      dolphin = new T.Group(),
      hippo = new T.Group(),
      fin = (g, col, pos, rot, [sx, sy, sz]) => {
        const m = natMesh(T, new T.ConeGeometry(0.3, 0.7, 4), col, pos, [sx, sy, sz]);
        m.rotation.set(...rot);
        g.add(m);
      };
    // shark: tail fin stands upright and beats side to side; gill slits behind the head
    shark.add(natBall(T, 0.5, grey, [0, 0, 0], [3.2, 0.85, 0.75]), natBall(T, 0.05, 0x111111, [1.2, 0.12, 0.25]));
    fin(shark, grey, [0, 0.6, 0], [0, 0, -0.4], [1, 1, 0.25]);
    fin(shark, grey, [-1.75, 0.35, 0], [0, 0, 0.7], [1, 1.3, 0.2]);
    fin(shark, grey, [-1.7, -0.25, 0], [0, 0, 2.3], [0.8, 0.9, 0.2]);
    for (const s of [1, -1]) fin(shark, grey, [0.5, -0.25, s * 0.4], [s * 1.9, 0, -0.5], [1, 1, 0.2]);
    for (let i = 0; i < 4; i++)
      shark.add(natMesh(T, new T.BoxGeometry(0.03, 0.3, 0.02), 0x2a3340, [0.6 + i * 0.1, 0, 0.345 - i * 0.012]));
    // dolphin: tail lies flat and beats up and down; a blowhole on top
    dolphin.add(
      natBall(T, 0.5, 0x8fa3b8, [0, 0, 0], [2.8, 0.95, 0.85]),
      natBall(T, 0.16, 0x8fa3b8, [1.45, -0.05, 0], [1.9, 0.6, 0.7]),
      natBall(T, 0.05, 0x111111, [1.05, 0.1, 0.3]),
      natBall(T, 0.06, 0x222a33, [0.75, 0.42, 0]),
    );
    fin(dolphin, 0x8fa3b8, [-0.1, 0.62, 0], [0, 0, -0.5], [1, 0.9, 0.25]);
    for (const s of [1, -1]) {
      fin(dolphin, 0x8fa3b8, [-1.55, 0, s * 0.3], [s * 1.57, 0, 0.9 * s], [1, 1, 0.2]);
      fin(dolphin, 0x8fa3b8, [0.55, -0.3, s * 0.42], [s * 1.9, 0, -0.5], [0.8, 0.9, 0.2]);
    }
    // hippo: a barrel on four short legs
    hippo.add(
      natBall(T, 0.8, 0x9a8690, [0, 0.2, 0], [1.6, 1, 1]),
      natBall(T, 0.5, 0x9a8690, [1.35, 0.35, 0], [1.3, 0.95, 0.95]),
      natBall(T, 0.3, 0xa8929a, [1.85, 0.2, 0], [1, 0.9, 1.3]),
      natBall(T, 0.05, 0x111111, [1.5, 0.72, 0.3]),
      natBall(T, 0.09, 0x9a8690, [1.15, 0.85, 0.3]),
      natBall(T, 0.09, 0x9a8690, [1.15, 0.85, -0.3]),
    );
    for (const [x, z] of [
      [0.75, 0.45],
      [0.75, -0.45],
      [-0.75, 0.45],
      [-0.75, -0.45],
    ])
      hippo.add(natMesh(T, new T.CylinderGeometry(0.22, 0.22, 0.7, 12), 0x8d7a84, [x, -0.75, z]));
    const sea = natMesh(T, new T.BoxGeometry(7.2, 2.6, 3), 0x2f79c4, [-2.6, -0.2, 0], [1, 1, 1], 0.28),
      bank = natFloor(T, 0x8fae5e, [4, 3], [3.2, -1.1, 0]),
      link = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffe08a })),
      linkName = S.label("", [0, 2.6, 0], 0.6),
      beasts = [shark, dolphin, hippo],
      names = ["Shark", "Dolphin", "Hippo"].map((n) => S.label(n, [0, 0, 0], 0.6)),
      tags = [0, 1, 2].map(() => S.label("", [0, 0, 0], 0.5));
    for (const b of beasts) b.scale.setScalar(0.72);
    scene.add(sea, bank, link, natFloor(T, 0x24507f, [7.2, 3], [-2.6, -1.5, 0]), ...beasts);
    camera.position.set(0, 2.2, 11.5);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    let family = 0,
      clue = 0;
    const draw = () => {
      const xs = [natMix(-3.9, -4.3, family), natMix(-1.3, 0.2, family), 3.3],
        pair = family < 0.5 ? [0, 1] : [1, 2],
        top = 2.2;
      beasts.forEach((b, i) => {
        b.position.set(xs[i], i === 2 ? 0 : 0.1, i === 2 ? 0 : 0.2);
        names[i].position.set(xs[i], -1.75, 1.2);
        tags[i].position.set(xs[i], 1.15, 0);
        tags[i].userData.set(LOOKS_CLUES[clue].tags[i]);
      });
      link.geometry.setFromPoints(
        [
          [xs[pair[0]], 1.5],
          [xs[pair[0]], top],
          [xs[pair[1]], top],
          [xs[pair[1]], 1.5],
        ].map(([x, y]) => new T.Vector3(x, y, 0)),
      );
      linkName.position.x = (xs[pair[0]] + xs[pair[1]]) / 2;
      linkName.userData.set(family < 0.5 ? "Look alike" : "Close family");
      S.say(
        (family < 0.5
          ? "Sorted by looks, the shark and the dolphin go together: a smooth shape, fins and a life in the sea."
          : "Sorted by family, the dolphin goes with the hippo. Hippos are the closest living land relatives of dolphins and whales. Both are mammals, and the shark is a fish.") +
          ` ${LOOKS_CLUES[clue].say} A body's shape can come from where an animal lives. Who she came from tells us more.`,
      );
    };
    S.slider("From looks to family", [0, 1, 0, 0.05], "", (v) => {
      family = v;
      draw();
    });
    natChoice(
      S,
      LOOKS_CLUES.map((c) => c.name),
      0,
      (i) => {
        clue = i;
        draw();
      },
    );
  },
};

/* ---------- Five levels of life: from one crow to the biosphere ---------- */
const LEVELS_OF_LIFE = [
  {
    name: "Organism",
    say: "Organism: one living being. This is one house crow in Chennai.",
    cam: [1.6, 3.6, 3.4],
    at: [0, 3, 0],
  },
  {
    name: "Population",
    say: "Population: all the house crows of the city. They roost together and find their mates among each other.",
    cam: [0, 4.4, 10],
    at: [0, 2.2, 0],
  },
  {
    name: "Community",
    say: "Community: every kind of living being here together. Crows, mynas, squirrels, neem trees, ants, and moulds too small to see.",
    cam: [0, 5.5, 14.5],
    at: [0, 2.2, 0],
  },
  {
    name: "Ecosystem",
    say: "Ecosystem: the community together with what is not alive. Sunshine, rain, air and soil. Now we can follow where water and energy go.",
    cam: [0, 7, 19],
    at: [0, 3.4, 0],
  },
  {
    name: "Biosphere",
    say: "Biosphere: every place on Earth where anything lives. A thin skin of land, water and air (drawn far thicker than it is).",
    cam: [0, 2.5, 10.5],
    at: [0, 0, 0],
  },
];
SIMS["crow-five-levels"] = {
  title: "From one crow to the whole living Earth",
  run(S) {
    const { T, scene, camera } = S,
      town = new T.Group(),
      world = new T.Group(),
      rnd = natRandom(23),
      byLevel = [[], [], [], [], []],
      add = (level, ...objs) => objs.forEach((o) => (byLevel[level].push(o), town.add(o))),
      crow = (pos, turn, size = 0.55) => {
        const b = natBird(T, { collar: 0x7c8086, size });
        b.g.position.set(...pos);
        b.g.rotation.y = turn;
        return b.g;
      },
      tree = (x, z, h) => {
        const g = new T.Group();
        g.add(natMesh(T, new T.CylinderGeometry(0.16, 0.24, h, 10), 0x7a5a3c, [0, h / 2, 0]));
        for (const [dx, dy, dz, r] of [
          [0, 0.5, 0, 1.2],
          [0.9, 0, 0.2, 0.9],
          [-0.9, 0.1, -0.2, 0.95],
        ])
          g.add(natBall(T, r, 0x4f9a52, [dx, h + dy, dz], [1, 0.8, 1]));
        g.position.set(x, 0, z);
        return g;
      };
    // level 1: one crow on a branch of a neem tree
    add(0, crow([0, 2.45, 0.4], 0.4, 0.6), natRod(T, [-1.6, 2.4, 0.4], [1.2, 2.45, 0.4], 0.07, 0x7a5a3c));
    add(
      0,
      natMesh(T, new T.CylinderGeometry(0.16, 0.24, 4.2, 10), 0x7a5a3c, [-1.6, 2.1, 0.2]),
      natBall(T, 1.3, 0x4f9a52, [-1.7, 4.6, 0], [1.2, 0.8, 1]),
    );
    for (let i = 0; i < 9; i++)
      add(1, crow([rnd() * 9 - 4.5, i % 3 ? 0 : 1.6 + rnd() * 3, rnd() * 4 - 2.5], rnd() * 6, 0.5));
    add(2, tree(3.6, -1.6, 3), tree(-4.6, -2.2, 3.4));
    for (const [x, z] of [
      [2.2, 1.6],
      [-3.2, 1.9],
    ]) {
      const myna = natBird(T, { body: 0x5a3d28, beak: 0xf0c020, size: 0.42 }),
        squirrel = new T.Group();
      myna.g.position.set(x, 0, z);
      squirrel.add(
        natBall(T, 0.16, 0x9a8468, [0, 0.16, 0], [1.5, 1, 1]),
        natBall(T, 0.1, 0x9a8468, [0.26, 0.26, 0]),
        natBall(T, 0.14, 0xb09a7c, [-0.3, 0.36, 0], [0.8, 1.6, 0.8]),
      );
      squirrel.position.set(-x * 0.6, 0, z + 0.6);
      add(2, myna.g, squirrel);
    }
    for (let i = 0; i < 14; i++) add(2, natBall(T, 0.05, 0x111111, [0.6 + i * 0.16, 0.03, 2.4 + Math.sin(i) * 0.12]));
    const sun = new T.Mesh(new T.SphereGeometry(0.7, 20, 14), new T.MeshBasicMaterial({ color: 0xffd23d })),
      cloud = new T.Group();
    sun.position.set(-6, 8, -3);
    for (const [x, r] of [
      [0, 0.9],
      [0.9, 0.7],
      [-0.9, 0.65],
    ])
      cloud.add(natBall(T, r, 0xe8eef6, [x, 0, 0], [1, 0.7, 1]));
    for (let i = 0; i < 7; i++)
      cloud.add(natRod(T, [-1.2 + i * 0.4, -0.8, 0], [-1.3 + i * 0.4, -1.5 - (i % 2) * 0.3, 0], 0.02, 0x8fc4ff));
    cloud.position.set(5.2, 7.2, -2);
    add(3, sun, cloud, natMesh(T, new T.BoxGeometry(14, 1, 7), 0x7a5a3c, [0, -0.72, 0]));
    town.add(natFloor(T, 0x7fae62, [14, 7], [0, 0, 0]));
    const names = [
        S.label("Sun", [-6, 9.2, -3], 0.8),
        S.label("Rain", [5.2, 8.6, -2], 0.8),
        S.label("Soil", [0, -0.8, 3.6], 0.8),
      ],
      // the whole Earth, with the thin layer where life is
      globe = new T.Mesh(
        new T.SphereGeometry(3, 48, 32),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      spot = onEarth(T, 13, 80.3, 3.03),
      worldNames = [S.label("Chennai", [spot.x, spot.y + 0.45, spot.z], 0.55), S.label("Biosphere", [0, 3.75, 0], 0.7)];
    globe.rotation.y = 0;
    world.add(
      globe,
      natBall(T, 3.12, 0x9dffb0, [0, 0, 0], [1, 1, 1], 0.22),
      natBall(T, 0.07, 0xffe04a, [spot.x, spot.y, spot.z]),
    );
    world.rotation.y = -Math.atan2(spot.x, spot.z); // turn India to face the child
    worldNames[0].position.applyAxisAngle(new T.Vector3(0, 1, 0), world.rotation.y);
    scene.add(town, world);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 30;
    const draw = (level) => {
      const L = LEVELS_OF_LIFE[level];
      byLevel.forEach((objs, i) => objs.forEach((o) => (o.visible = i <= level)));
      town.visible = level < 4;
      world.visible = level === 4;
      names.forEach((n) => (n.visible = level === 3));
      worldNames.forEach((n) => (n.visible = level === 4));
      camera.position.set(...L.cam);
      S.orbit.target.set(...L.at);
      S.say(
        `${level + 1}. ${L.say} The five levels are our way of looking, and their edges are not sharp: a crow can fly to the next town.`,
      );
    };
    S.slider("Zoom out: level", [1, 5, 2, 1], "", (v) => draw(v - 1));
  },
};

/* ---------- Homes near our home: lift the stone ---------- */
SIMS["lift-the-stone"] = {
  title: "Who lives under a stone?",
  run(S) {
    const { T, scene, camera } = S,
      hinge = new T.Group(),
      stone = natMesh(T, new T.SphereGeometry(1.6, 9, 6), 0x9a9c9f, [1.6, 0.12, 0], [1, 0.22, 0.8]),
      patch = natMesh(T, new T.CylinderGeometry(1.45, 1.45, 0.05, 28), 0x3a2a1c, [0, 0.03, 0], [1, 1, 0.8]),
      worm = new T.Mesh(
        new T.TubeGeometry(
          new T.CatmullRomCurve3(
            [
              [-0.7, 0],
              [-0.3, 0.25],
              [0.1, -0.05],
              [0.5, 0.2],
              [0.8, 0],
            ].map(([x, z]) => new T.Vector3(x, 0.1, z)),
          ),
          24,
          0.09,
          8,
        ),
        lifeMat(T, 0xd98a8a),
      ),
      bugs = [0, 1, 2, 3].map(() => natBall(T, 0.15, 0x6d7078, [0, 0.1, 0], [1.4, 0.8, 1])),
      ants = [0, 1, 2, 3, 4, 5].map((i) =>
        natBall(T, i % 2 ? 0.06 : 0.055, i % 2 ? 0xf4f0e0 : 0x161616, [0, 0.06, 0], [1.5, 1, 1]),
      ),
      hole = natMesh(T, new T.CylinderGeometry(0.13, 0.13, 0.02, 14), 0x120c08, [-0.85, 0.065, -0.5]),
      feel = mechText(S, [0, 2.3, -1], 0.009, 1);
    S.gl.shadowMap.enabled = true;
    S.sun.position.set(-3, 8, 3);
    S.sun.castShadow = true;
    S.sun.shadow.mapSize.set(1024, 1024);
    Object.assign(S.sun.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 25 });
    S.sun.shadow.bias = -0.002;
    stone.castShadow = true;
    hinge.add(stone);
    hinge.position.set(-1.6, 0.08, 0);
    const ground = natFloor(T, 0xb89a68, [9, 6], [0, 0, 0]);
    for (const m of [ground, patch]) m.receiveShadow = true;
    scene.add(ground, patch, hinge, worm, hole, ...bugs, ...ants);
    for (const [x, z, c] of [
      [-3.2, 1.6, 0x7a9a3a],
      [3.4, -1.7, 0xa8813a],
      [3, 1.9, 0x8aa84a],
      [-3.5, -1.5, 0xa8813a],
    ])
      scene.add(natBall(T, 0.4, c, [x, 0.03, z], [1.5, 0.05, 0.8]));
    const names = [
      S.label("Earthworm", [2.3, 0.3, 0.6], 0.42),
      S.label("Pill bugs", [2.1, 0.3, -1], 0.42),
      S.label("Ants, eggs", [-0.6, 0.2, 1.7], 0.42),
    ];
    camera.position.set(0.5, 5.2, 5.2);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    S.orbit.maxPolarAngle = 1.4;
    const draw = (lift) => {
      const open = lift / 10,
        fear = natMix(0, 1, (lift - 5) / 5); // past half way the sun reaches them and they start to leave
      hinge.rotation.z = open * 1.35;
      patch.material.color.set(0x3a2a1c).lerp(new T.Color(0x8a6c48), fear * 0.8);
      // the worm slides down a hole; the pill bugs run to the edge that is still shaded; the ants carry the eggs down
      worm.position.set(-0.15 * fear, -0.2 * fear, -0.5 * fear);
      worm.scale.setScalar(1 - fear * 0.75);
      bugs.forEach((b, i) =>
        b.position.set(
          natMix(0.5 + (i % 2) * 0.5, -1.15 - (i % 2) * 0.12, fear),
          0.1,
          natMix(-0.7 + i * 0.12, -0.45 + i * 0.3, fear),
        ),
      );
      ants.forEach((a, i) => {
        a.position.set(natMix(-0.5 + i * 0.2, -0.85, fear), 0.06, natMix(0.75 + (i % 3) * 0.1, -0.5, fear));
        a.visible = fear < 0.5 + i * 0.09;
      });
      names.forEach((n) => (n.visible = lift >= 2 && lift < 9));
      feel.set([lift < 2 ? "Dark, damp, cool" : lift < 6 ? "Light gets in" : "Bright, drying, warming"]);
      S.say(
        lift < 2
          ? "Under a stone the ground is dark, damp and cool. The stone keeps the sun off and holds the water in the soil. Lift it to see who lives here."
          : lift < 6
            ? "An earthworm, pill bugs and ants live here. The earthworm breathes through her skin, so her skin must stay damp. Pill bugs dry out fast in the sun."
            : "Now sun and dry air reach the soil. The pill bugs hurry to the shade, the earthworm slides down a hole and the ants carry their eggs below. Look for a short while, then put the stone back gently. It is their roof.",
      );
    };
    const slider = S.slider("Lift the stone", [0, 10, 4, 1], "", draw);
    S.buttons([["Put it back gently", () => slider.set(0)]]);
  },
};

/* ---------- Why life lives where it does: near island, far island ---------- */
// how far each kind of traveller usually gets across the sea (made-up chances, to show the pattern)
const ISLAND_TRAVELLERS = [
  { name: "Fluffy seeds", reach: 3.2, how: "Fluffy seeds ride the wind" },
  { name: "Coconuts", reach: 6, how: "Coconuts float on the sea for weeks" },
  { name: "Heavy seeds", reach: 0.9, how: "Heavy seeds drop close to the parent tree" },
  { name: "Frogs", reach: 0.5, how: "Salt water harms a frog's thin skin, so frogs almost never cross the sea" },
];
SIMS["far-island"] = {
  title: "Near island, far island",
  run(S) {
    const { T, scene, camera } = S,
      SHORE = -4.4,
      NEAR = -2,
      R = 1,
      landed = lifeMat(T, 0xffe04a),
      lost = lifeMat(T, 0x9fc4e8, 0.45),
      dots = Array.from({ length: 100 }, () => new T.Mesh(new T.SphereGeometry(0.09, 8, 6), lost)),
      island = (x) => natMesh(T, new T.CylinderGeometry(R, R * 1.15, 0.3, 28), 0xd9c58a, [x, 0.05, 0]),
      far = island(0),
      palm = natMesh(T, new T.ConeGeometry(0.4, 0.9, 8), 0x4f9a52, [0, 0.8, 0]),
      farName = S.label("Far island", [0, 1.7, 0], 0.6);
    far.add(palm);
    scene.add(
      natFloor(T, 0x2f79c4, [12.4, 7], [0.8, 0, 0]),
      natMesh(T, new T.BoxGeometry(1.6, 0.5, 7), 0x8fae5e, [SHORE - 0.8, 0.15, 0]),
      island(NEAR),
      far,
      ...dots,
    );
    S.label("Mainland", [SHORE - 0.6, 1.3, -2], 0.6);
    S.label("Near island", [NEAR, 1.3, 0], 0.6);
    camera.position.set(0.6, 10.5, 10.5);
    S.orbit.target.set(0.6, 0, 0.4);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = 1.35;
    let farX = 3,
      kind = 0,
      seed = 77;
    const draw = () => {
      const rnd = natRandom(seed),
        K = ISLAND_TRAVELLERS[kind],
        count = [0, 0];
      far.position.x = farName.position.x = farX;
      for (const d of dots) {
        const far0 = -K.reach * Math.log(1 - rnd() * 0.999), // most fall short, a few go a long way
          x = SHORE + far0,
          z = (rnd() + rnd() - 1) * (0.5 + far0 * 0.22),
          on = [NEAR, farX].findIndex((c) => Math.hypot(x - c, z) < R);
        if (on >= 0) count[on]++;
        d.visible = x < 6.8;
        d.material = on >= 0 ? landed : lost;
        d.position.set(x, on >= 0 ? 0.3 : 0.12, z);
      }
      S.say(
        `${K.how}. Of 100 that set out, ${count[0]} landed on the near island and ${count[1]} on the far island (yellow dots). The rest were lost at sea. A far island gets only the best travellers, so whole groups of living beings are missing there. (The chances are made up to show the pattern.)`,
      );
    };
    S.slider("Move the far island", [0.5, 5.5, 3, 0.5], "", (v) => {
      farX = v;
      draw();
    });
    natChoice(
      S,
      ISLAND_TRAVELLERS.map((k) => k.name),
      0,
      (i) => {
        kind = i;
        draw();
      },
    );
    S.buttons([
      [
        "Send 100 more",
        () => {
          seed = (seed * 31 + 7) % 99991;
          draw();
        },
      ],
    ]);
  },
};

/* ---------- Kinds of plants: five kinds, by their stems ---------- */
const PLANT_KINDS = [
  {
    name: "All",
    x: 0,
    h: 5.4,
    say: "Three questions sort most plants. Is the stem hard and woody, or soft and green? Is there one trunk, or many stems? Can the plant stand up alone?",
  },
  {
    name: "Tree",
    x: -4.4,
    h: 4.2,
    say: "A tree, like this neem: one thick, woody trunk that stands alone, with branches high up.",
  },
  {
    name: "Shrub",
    x: -2.2,
    h: 2.2,
    say: "A shrub, like this hibiscus: many woody stems that start near the ground. Shorter than a tree.",
  },
  {
    name: "Herb",
    x: 0,
    h: 1.3,
    say: "A herb, like mint or coriander: a soft, green stem. Herbs are small and bend easily.",
  },
  {
    name: "Climber",
    x: 2.2,
    h: 2.7,
    say: "A climber, like this bean: a thin, weak stem that grows up by holding on to something else.",
  },
  {
    name: "Creeper",
    x: 4.4,
    h: 1.5,
    say: "A creeper, like this pumpkin: a thin, weak stem that spreads along the ground.",
  },
  {
    name: "Banana?",
    x: 6.8,
    h: 3.2,
    say: "A banana plant looks like a tree, but the trunk has no wood. It is leaf stalks rolled tightly together. So a banana is a giant herb. The five kinds are a handy way to sort, and some plants do not fit.",
  },
];
SIMS["five-kinds-of-plant"] = {
  title: "Five kinds of plant, sorted by their stems",
  run(S) {
    const { T, scene, camera } = S,
      WOOD = 0x7a5a3c,
      SOFT = 0x6fbf4a,
      LEAF = 0x3f8f45,
      plants = PLANT_KINDS.slice(1).map((k) => {
        const g = new T.Group();
        g.position.set(k.x, 0, 0);
        scene.add(g);
        return g;
      }),
      [treeG, shrub, herb, climber, creeper, banana] = plants,
      vine = new T.Group(),
      leaf = (g, pos, r = 0.16, col = LEAF) => g.add(natBall(T, r, col, pos, [1.4, 0.35, 0.9])),
      tube = (pts, r, col) =>
        new T.Mesh(
          new T.TubeGeometry(new T.CatmullRomCurve3(pts.map((p) => new T.Vector3(...p))), 40, r, 6),
          lifeMat(T, col),
        );
    treeG.add(natMesh(T, new T.CylinderGeometry(0.2, 0.3, 2.4, 12), WOOD, [0, 1.2, 0]));
    for (const [x, y, z, r] of [
      [0, 3, 0, 0.95],
      [0.7, 2.6, 0.2, 0.7],
      [-0.7, 2.7, -0.1, 0.75],
    ])
      treeG.add(natBall(T, r, LEAF, [x, y, z], [1, 0.85, 1]));
    for (const a of [-0.5, -0.2, 0.15, 0.45]) {
      shrub.add(natRod(T, [a * 0.3, 0, 0], [Math.sin(a) * 1.5, Math.cos(a) * 1.5, a * 0.4], 0.05, WOOD));
      shrub.add(natBall(T, 0.38, LEAF, [Math.sin(a) * 1.5, Math.cos(a) * 1.5, a * 0.4], [1, 0.8, 1]));
      shrub.add(natBall(T, 0.11, 0xe2364a, [Math.sin(a) * 1.75, Math.cos(a) * 1.6, a * 0.4 + 0.3]));
    }
    herb.add(natRod(T, [0, 0, 0], [0, 0.9, 0], 0.035, SOFT));
    for (let i = 0; i < 6; i++) leaf(herb, [i % 2 ? 0.2 : -0.2, 0.25 + i * 0.13, 0], 0.15, 0x58b04e);
    climber.add(natRod(T, [0, 0, 0], [0, 2.3, 0], 0.045, 0xb9955a), vine);
    vine.add(
      tube(
        Array.from({ length: 25 }, (_, i) => [Math.cos(i * 1.05) * 0.12, i * 0.088, Math.sin(i * 1.05) * 0.12]),
        0.028,
        SOFT,
      ),
    );
    for (let i = 0; i < 6; i++) leaf(vine, [Math.cos(i * 2.1) * 0.3, 0.4 + i * 0.32, Math.sin(i * 2.1) * 0.3]);
    creeper.add(
      tube(
        [
          [-0.9, 0.05, 0.3],
          [-0.4, 0.05, -0.2],
          [0.1, 0.05, 0.25],
          [0.6, 0.05, -0.15],
          [1, 0.05, 0.2],
        ],
        0.03,
        SOFT,
      ),
      natBall(T, 0.24, 0xe8892c, [0.75, 0.2, 0.35], [1.15, 0.8, 1.15]),
    );
    for (let i = 0; i < 5; i++) leaf(creeper, [-0.8 + i * 0.42, 0.14, i % 2 ? -0.25 : 0.3], 0.2);
    banana.add(natMesh(T, new T.CylinderGeometry(0.2, 0.26, 1.7, 12), 0x9cc46a, [0, 0.85, 0]));
    for (let i = 0; i < 5; i++) {
      const blade = natBall(
        T,
        0.5,
        0x4fa54a,
        [Math.cos(i * 1.26) * 0.75, 2 + (i % 2) * 0.15, Math.sin(i * 1.26) * 0.75],
        [1.9, 0.08, 0.55],
      );
      blade.rotation.set(0, -i * 1.26, 0.55);
      banana.add(blade);
    }
    scene.add(natFloor(T, 0x8a6844, [16, 4], [1.2, 0, 0]));
    const names = PLANT_KINDS.slice(1, 6).map((k, i) => S.label(k.name, [k.x, [4.3, 2.5, 1.5, 2.8, 0.9][i], 0], 0.62));
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 22;
    let wind = 3,
      kind = 0,
      held = true;
    const BEND = [0.008, 0.016, 0.05, 0.012, 0, 0.02], // how far each stem leans for each step of wind
      lean = (t) => {
        plants.forEach((g, i) => (g.rotation.z = -wind * BEND[i] * (1 + (S.calm ? 0 : 0.25 * Math.sin(t * 2.2 + i)))));
        // with no stick, the climber's weak stem cannot hold itself up
        vine.rotation.x = held ? 0 : 1.5;
        climber.children[0].visible = held;
      },
      draw = () => {
        const K = PLANT_KINDS[kind];
        banana.visible = kind === 6;
        names.forEach((n) => (n.visible = kind === 0));
        camera.position.set(K.x, K.h * 0.55, K.h * 2.3);
        S.orbit.target.set(K.x, K.h * 0.42, 0);
        lean(0);
        S.say(
          `${K.say}${wind > 5 && kind < 6 ? " In this wind the soft stems bend most. Wood keeps a trunk stiff." : ""}${held ? "" : " Without the stick, the bean lies on the ground: the stem cannot hold itself up."} (Brown stems are woody, green stems are soft.)`,
        );
      };
    S.slider("Wind", [0, 10, 3, 1], "", (v) => {
      wind = v;
      draw();
    });
    natChoice(
      S,
      PLANT_KINDS.map((k) => k.name),
      0,
      (i) => {
        kind = i;
        draw();
      },
    );
    S.toggle("Climber has a stick", true, (on) => {
      held = on;
      draw();
    });
    S.frame((dt, t) => lean(t));
  },
};

/* ---------- Plants near me: drops on leaves ---------- */
// how far each leaf must tip before a drop rolls, and how the drop sits (how tall it stands, how wide it spreads)
const DROP_LEAVES = [
  { name: "Lotus", x: -2.7, col: 0x3f9a58, rolls: 3, tall: 0.95, wide: 1 },
  { name: "Cabbage", x: 0, col: 0x9fcf96, rolls: 12, tall: 0.8, wide: 1.1 },
  { name: "Palak", x: 2.7, col: 0x2f7a3a, rolls: 99, tall: 0.16, wide: 2.3 },
];
SIMS["drops-on-leaves"] = {
  title: "Drops on leaves",
  run(S) {
    const { T, scene, camera } = S,
      rnd = natRandom(11),
      close = new T.Group(),
      leaves = DROP_LEAVES.map((L) => {
        const g = new T.Group(),
          drop = natBall(T, 0.27, 0x8fd0ff, [0, 0, 0], [1, 1, 1], 0.85),
          dust = Array.from({ length: 12 }, (_, i) =>
            natBall(T, 0.035, 0x6a4a2a, [
              -0.9 + (i % 6) * 0.36 + rnd() * 0.1,
              0.07,
              (i < 6 ? -0.12 : 0.14) + rnd() * 0.1,
            ]),
          );
        g.add(
          natMesh(
            T,
            new T.CylinderGeometry(1.25, 1.25, 0.08, 32),
            L.col,
            [0, 0, 0],
            [1, 1, L.name === "Palak" ? 0.7 : 0.9],
          ),
        );
        g.add(natMesh(T, new T.BoxGeometry(2.4, 0.02, 0.04), 0xd8f0c8, [0, 0.045, 0]), drop, ...dust);
        g.position.set(L.x, 1.3, 0);
        scene.add(g, natRod(T, [L.x, 0, 0], [L.x, 1.3, 0], 0.04, 0x6a8a4a));
        return { ...L, g, drop, dust, at: -0.7, tag: S.label(L.name, [L.x, 0.2, 1.4], 0.62) };
      });
    // very close: the wax bumps of a lotus leaf, with a drop resting on their tips (drawn hugely bigger than they are)
    for (let i = 0; i < 45; i++)
      close.add(
        natMesh(T, new T.ConeGeometry(0.22, 0.5, 10), 0x7fc48e, [
          ((i % 9) - 4) * 0.62,
          0.25,
          (Math.floor(i / 9) - 2) * 0.62,
        ]),
      );
    close.add(natFloor(T, 0x3f9a58, [6, 3.4], [0, 0, 0]), natBall(T, 2.4, 0x8fd0ff, [0, 2.9, 0], [1, 1, 1], 0.7));
    close.position.y = 40;
    scene.add(close, natFloor(T, 0x6f8f5a, [10, 4], [0, 0, 0]));
    const closeNames = [
      S.label("Water drop", [0, 43.6, 0], 0.6),
      S.label("Wax bumps", [-2.2, 40.9, 1.8], 0.5),
      S.label("Air", [2.3, 40.45, 1.8], 0.5),
    ];
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    let tilt = 8,
      dusty = true,
      near = false;
    const say = () =>
      S.say(
        near
          ? "Very close, a lotus leaf is covered in tiny wax bumps, far too small to see (drawn hugely bigger here). A drop sits on the tips of the bumps with air below, so the drop hardly touches the leaf."
          : `Leaves tipped ${tilt}°. ${tilt >= 3 ? "The lotus drop is a round ball and rolls off at the smallest tip." : "On the lotus the drop sits up as a round ball."} ${
              tilt >= 12
                ? "The cabbage leaf is waxy too, and now the drop rolls."
                : "The cabbage leaf is waxy too: the drop stays round, and rolls when the leaf tips more."
            } On palak the water spreads flat and wets the leaf.${dusty && tilt >= 3 ? " A rolling drop picks up dust and carries the dust away, so the leaf stays clean." : ""}`,
      );
    const place = (dt) => {
      for (const L of leaves) {
        const rolling = tilt >= L.rolls;
        // a drop that can roll speeds along the leaf and stops at the low edge; for a child who asked for less motion it is simply there
        L.at = rolling
          ? dt === null
            ? 1.1
            : Math.min(1.1, L.at + dt * (0.5 + (tilt - L.rolls) * 0.09))
          : L.at >= 1.1
            ? -0.7
            : L.at;
        L.g.rotation.z = (-tilt * Math.PI) / 180;
        L.drop.scale.set(L.wide, L.tall, L.wide);
        L.drop.position.set(L.at, 0.04 + 0.27 * L.tall, 0);
        L.dust.forEach(
          (d) => (d.visible = dusty && !(L.rolls < 99 && d.position.x < L.at - 0.05 && d.position.x > -0.75)),
        );
        L.drop.material.color.set(dusty && L.at > 0 && L.rolls < 99 ? 0x9fb4a8 : 0x8fd0ff);
      }
    };
    const view = () => {
      closeNames.forEach((n) => (n.visible = near));
      leaves.forEach((L) => (L.tag.visible = !near));
      camera.position.set(0, near ? 42.2 : 3.8, near ? 8 : 7.6);
      S.orbit.target.set(0, near ? 41.4 : 1.2, 0);
      say();
    };
    S.slider("Tip the leaves", [0, 30, 8, 1], "°", (v) => {
      tilt = v;
      place(S.calm ? null : 0);
      say();
    });
    S.buttons([
      [
        "New drops",
        () => {
          leaves.forEach((L) => (L.at = -0.7));
          place(S.calm ? null : 0);
        },
      ],
    ]);
    S.toggle("Dust on the leaves", true, (on) => {
      dusty = on;
      place(S.calm ? null : 0);
      say();
    });
    S.toggle("Look very close", false, (on) => {
      near = on;
      view();
    });
    S.frame((dt) => !S.calm && place(dt));
  },
};

/* ---------- Apes, our closest cousins: same plan, different measures ---------- */
// arm and leg lengths as a share of the body's trunk (after Adolph Schultz's measurements, rounded), and each ape's coat
const APE_MEASURES = [
  {
    name: "Human",
    arm: 1.5,
    leg: 1.7,
    fur: 0xa5724a,
    say: "A human: legs longer than arms. Long legs are good for walking far on two feet.",
  },
  {
    name: "Chimpanzee",
    arm: 1.75,
    leg: 1.3,
    fur: 0x26221f,
    say: "A chimpanzee: arms a little longer than legs. Good for climbing, and for walking on feet and knuckles.",
  },
  {
    name: "Hoolock gibbon",
    arm: 2.4,
    leg: 1.45,
    fur: 0x1b1a1a,
    say: "A hoolock gibbon, India's only ape, from the forests of the North-east: arms far longer than legs. Gibbons swing under branches, hand over hand.",
  },
];
SIMS["ape-measures"] = {
  title: "Same body plan, different measures",
  run(S) {
    const { T, scene, camera } = S,
      fur = lifeMat(T, 0x26221f),
      skin = lifeMat(T, 0xc9a07a),
      bar = () => new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 1, 10), fur),
      ball = (r, mat) => new T.Mesh(new T.SphereGeometry(r, 16, 12), mat),
      arms = [bar(), bar()],
      legs = [bar(), bar()],
      hands = [ball(0.12, skin), ball(0.12, skin)],
      feet = [ball(0.13, skin), ball(0.13, skin)],
      torso = new T.Mesh(new T.CapsuleGeometry(0.3, 0.55, 6, 14), fur),
      head = ball(0.27, fur),
      face = ball(0.17, skin),
      branch = natRod(T, [-3, 5.3, 0], [3, 5.3, 0], 0.09, 0x7a5a3c),
      ground = natFloor(T, 0x7fae62, [8, 3], [0, 0, 0]),
      tip = S.label("", [0, 0, 0], 0.62),
      noTail = S.label("No tail", [0, 0, 0], 0.5),
      // put a bar between two points of the picture
      span = (m, [ax, ay], [bx, by]) => {
        m.position.set((ax + bx) / 2, (ay + by) / 2, 0);
        m.scale.y = Math.hypot(bx - ax, by - ay);
        m.rotation.z = Math.atan2(by - ay, bx - ax) - Math.PI / 2;
      };
    face.scale.set(1, 1, 0.6);
    scene.add(...arms, ...legs, ...hands, ...feet, torso, head, face, branch, ground);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    let arm = 1.75,
      leg = 1.3,
      hang = false;
    const draw = () => {
      const feetY = hang ? 5.3 - arm - 0.95 - leg : 0,
        hip = feetY + leg,
        sh = hip + 0.95,
        who = APE_MEASURES.find((a) => Math.abs(a.arm - arm) < 0.08 && Math.abs(a.leg - leg) < 0.08),
        reach = (sh - arm - feetY) / leg, // how high up the leg the fingertips come when the ape stands
        where =
          reach > 0.9
            ? "the hip"
            : reach > 0.56
              ? "the thigh"
              : reach > 0.44
                ? "the knee"
                : reach > 0.1
                  ? "below the knee"
                  : "the ground";
      fur.color.set(who ? who.fur : 0x6a6660);
      [1, -1].forEach((s, i) => {
        // arms too long to hang straight rest their knuckles on the ground, out to the side
        const drop = Math.min(arm * 0.99, sh - 0.1),
          hand = hang ? [s * 0.4, 5.3] : [s * (0.52 + Math.sqrt(Math.max(0, arm * arm - drop * drop))), sh - drop];
        span(arms[i], [s * 0.36, sh], hand);
        hands[i].position.set(hand[0], hand[1] + (hang ? -0.05 : 0), 0);
        span(legs[i], [s * 0.16, hip], [s * 0.24, feetY + 0.1]);
        feet[i].position.set(s * 0.26, feetY + 0.1, 0.08);
      });
      torso.position.set(0, hip + 0.48, 0);
      head.position.set(0, sh + 0.42, 0);
      face.position.set(0, sh + 0.4, 0.2);
      ground.visible = !hang || feetY < 0.3;
      tip.visible = !hang;
      tip.position.set(1.7, Math.max(0.25, sh - arm), 0);
      tip.userData.set("Reach " + where);
      noTail.position.set(-1.4, hip - 0.1, 0);
      branch.visible = hang;
      camera.position.set(0, hang ? 3.2 : sh * 0.6 + 0.4, hang ? 9.4 : (sh + 0.8) * 2.15);
      S.orbit.target.set(0, hang ? 3 : sh * 0.5 + 0.3, 0);
      S.say(
        `${who ? who.say : "No living ape has exactly these measures. Try the three buttons."} ${
          hang
            ? "Hanging from a branch, long arms give a long reach to the next hold."
            : `Standing straight, the fingertips reach ${where}.`
        } The plan is the same in all apes: two arms, two legs, five fingers, no tail. Only the measures differ. Apes are our cousins, not our ancestors. (Drawn the same size to compare: a real gibbon is much smaller.)`,
      );
    };
    const armSlider = S.slider("Arm length", [1.2, 2.6, 1.75, 0.05], "", (v) => {
        arm = v;
        draw();
      }),
      legSlider = S.slider("Leg length", [1.1, 1.9, 1.3, 0.05], "", (v) => {
        leg = v;
        draw();
      });
    S.buttons(APE_MEASURES.map((a) => [a.name, () => (armSlider.set(a.arm), legSlider.set(a.leg))]));
    S.toggle("Hang from a branch", false, (on) => {
      hang = on;
      draw();
    });
  },
};

/* ---------- The edge of life: soap and the fatty coat ---------- */
// points spread evenly over a ball
const natOnBall = (i, n) => {
  const y = 1 - (2 * (i + 0.5)) / n,
    r = Math.sqrt(1 - y * y),
    a = i * 2.39996;
  return [Math.cos(a) * r, y, Math.sin(a) * r];
};
SIMS["soap-and-coat"] = {
  title: "Soap and a virus's coat of fat",
  run(S) {
    const { T, scene, camera } = S,
      FATS = 110,
      SPIKES = 14,
      SOAPS = 40,
      virus = new T.Group(),
      shell = natBall(T, 0.82, 0x8a6fd0, [0, 0, 0]),
      bare = new T.Group(),
      clump = (j) => natOnBall(j, 6).map((c) => c * 2.7),
      fats = Array.from({ length: FATS }, (_, i) => {
        const m = natBall(T, 0.13, 0xf2c94c, [0, 0, 0]);
        return {
          m,
          home: natOnBall(i, FATS).map((c) => c * 1.08),
          to: clump(i % 6).map((c, k) => c + natOnBall(i, FATS)[k] * 0.32),
          when: ((i * 37) % FATS) / FATS,
        };
      }),
      spikes = Array.from({ length: SPIKES }, (_, i) => {
        const g = new T.Group(),
          d = natOnBall(i, SPIKES);
        g.add(
          natMesh(T, new T.CylinderGeometry(0.035, 0.035, 0.4, 6), 0xe2564a, [0, 0.2, 0]),
          natBall(T, 0.09, 0xe2564a, [0, 0.44, 0]),
        );
        g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(...d));
        return {
          m: g,
          home: d.map((c) => c * 1.15),
          to: clump(i % 6).map((c, k) => c + d[k] * 0.45),
          when: ((i * 5) % SPIKES) / SPIKES,
        };
      }),
      soaps = Array.from({ length: SOAPS }, (_, i) => {
        const g = new T.Group(),
          d = natOnBall(i, SOAPS);
        // a soap molecule: a head that likes water and a tail that likes fat. The tail points at the fat.
        g.add(
          natBall(T, 0.09, 0x5ab0ff, [0, 0.3, 0]),
          natMesh(T, new T.CylinderGeometry(0.025, 0.025, 0.3, 6), 0xdfe6ee, [0, 0.13, 0]),
        );
        g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(...d));
        return { m: g, d, to: clump(i % 6).map((c, k) => c + d[k] * 0.5) };
      });
    for (let i = 0; i < 30; i++)
      bare.add(
        natBall(
          T,
          0.2,
          0x7d63c4,
          natOnBall(i, 30).map((c) => c * 0.8),
        ),
      );
    virus.add(shell, bare, ...fats.map((f) => f.m), ...spikes.map((f) => f.m), ...soaps.map((f) => f.m));
    scene.add(virus);
    const names = [
      S.label("Coat of fat", [-2, 1.55, 0], 0.5),
      S.label("Spike", [1.9, 1.6, 0], 0.5),
      S.label("Soap", [2.5, -1.2, 0], 0.5),
      S.label("Protein shell", [0, -1.75, 0], 0.5),
    ];
    camera.position.set(0, 1.2, 8.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    let soap = 3,
      coat = true;
    const lerp = (m, a, b, t) => m.position.set(natMix(a[0], b[0], t), natMix(a[1], b[1], t), natMix(a[2], b[2], t));
    const draw = () => {
      const torn = coat ? natMix(0, 1, (soap - 3) / 7) : 0, // how much of the coat has been pulled away
        gone = (when) => natMix(0, 1, (torn * 1.25 - when) * 5);
      bare.visible = !coat;
      for (const f of fats) {
        f.m.visible = coat;
        lerp(f.m, f.home, f.to, gone(f.when));
      }
      for (const f of spikes) {
        f.m.visible = coat;
        lerp(f.m, f.home, f.to, gone(f.when));
      }
      soaps.forEach((f, i) => {
        f.m.visible = i < soap * 4;
        // soap first sticks its tail into the fat; once the coat tears, soap rides off round each blob of fat
        lerp(
          f.m,
          f.d.map((c) => c * (coat ? 1.22 : 1.5)),
          f.to,
          coat ? gone(i / SOAPS) : 0,
        );
      });
      names[0].visible = names[1].visible = coat && torn < 0.5;
      names[2].visible = soap > 0;
      names[3].visible = !coat || torn > 0.9;
      S.say(
        !coat
          ? "Some viruses have no coat of fat, only a tough shell of protein. Soap cannot pull that shell apart so easily. Washing still helps: soap and running water lift these viruses off the skin and carry them down the drain."
          : soap === 0
            ? "A flu virus wears a thin coat of fat, taken from the cell that built them. The spikes that open a cell's door are held in this coat. Add soap."
            : torn < 0.3
              ? "Each soap molecule has a head that likes water and a tail that likes fat. The tails push into the virus's coat of fat."
              : torn < 0.95
                ? "The soap tails pull the fat apart, and the coat tears into small blobs. The spikes come away with the fat. Keep rubbing: this takes about twenty seconds."
                : "The coat of fat is gone, and the spikes with it. Without spikes the virus cannot get into a cell. Water washes the pieces away.",
      );
    };
    S.slider("Soap and rubbing", [0, 10, 3, 1], "", (v) => {
      soap = v;
      draw();
    });
    S.toggle("Virus has a coat of fat", true, (on) => {
      coat = on;
      draw();
    });
    S.frame((dt) => !S.calm && (virus.rotation.y += dt * 0.15));
  },
};

/* ---------- Signs of life: a plant's day, speeded up ---------- */
SIMS["plant-day"] = {
  title: "A plant's day, speeded up",
  run(S) {
    const { T, scene, camera } = S,
      plant = new T.Group(),
      stem = natMesh(T, new T.CylinderGeometry(0.05, 0.07, 1, 8), 0x6a8a3a, [0, 0, 0]),
      sun = new T.Mesh(new T.SphereGeometry(0.4, 20, 14), new T.MeshBasicMaterial({ color: 0xffd23d })),
      moon = natBall(T, 0.3, 0xe8e6d8, [3.9, 3.9, -2]),
      sky = new T.Mesh(new T.PlaneGeometry(3.2, 3.6), new T.MeshBasicMaterial({ color: 0x8cc4ea })),
      leaves = [0, 1, 2, 3, 4].map((i) => {
        const g = new T.Group(),
          side = i % 2 ? -1 : 1,
          flaps = [];
        g.add(natRod(T, [0, 0, 0], [side * 1.25, 0, 0], 0.022, 0x6a8a3a));
        for (let k = 0; k < 6; k++)
          for (const z of [1, -1]) {
            const hinge = new T.Group();
            hinge.add(natBall(T, 0.2, 0x4fa54a, [0, 0, z * 0.22], [0.45, 0.12, 1.15]));
            hinge.position.set(side * (0.25 + k * 0.19), 0, 0);
            flaps.push({ hinge, z });
            g.add(hinge);
          }
        plant.add(g);
        return { g, side, flaps };
      });
    sky.position.set(3.6, 2.9, -2.4);
    plant.add(stem);
    scene.add(
      plant,
      sun,
      moon,
      sky,
      natMesh(T, new T.CylinderGeometry(0.55, 0.4, 0.7, 20), 0xb5653a, [0, 0.35, 0]),
      natFloor(T, 0x8a7a66, [9, 4], [0.6, 0, 0]),
      natMesh(T, new T.BoxGeometry(3.5, 0.14, 0.14), 0xe8e0d0, [3.6, 1.05, -2.3]),
      natMesh(T, new T.BoxGeometry(3.5, 0.14, 0.14), 0xe8e0d0, [3.6, 4.75, -2.3]),
      natMesh(T, new T.BoxGeometry(0.14, 3.8, 0.14), 0xe8e0d0, [1.9, 2.9, -2.3]),
      natMesh(T, new T.BoxGeometry(0.14, 3.8, 0.14), 0xe8e0d0, [5.3, 2.9, -2.3]),
    );
    plant.position.y = 0.7;
    plant.scale.setScalar(1.45);
    S.label("Window", [3.6, 5.2, -2.3], 0.55);
    camera.position.set(1.5, 5.4, 8.2);
    S.orbit.target.set(1.5, 2.4, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    let hour = 10,
      day = 5;
    const draw = () => {
      // how open the leaves are: wide by day, folded at night, changing over about two hours at dawn and dusk
      const open = natMix(0, 1, (hour - 5) / 2) * natMix(1, 0, (hour - 17) / 2),
        up = Math.sin((Math.PI * (hour - 6)) / 12),
        tall = 1 + day * 0.13,
        grown = 1 + Math.floor(day / 2.4); // how many leaves have come out so far
      stem.scale.y = tall;
      stem.position.y = tall / 2;
      plant.rotation.z = -day * 0.022; // day after day the shoot leans a little more to the window's light
      leaves.forEach((L, i) => {
        L.g.visible = i < grown;
        L.g.position.y = tall * (0.3 + (0.7 * (i + 0.6)) / grown);
        L.g.rotation.z = L.side * natMix(-0.5, 0.25, open); // the whole leaf droops at night
        L.flaps.forEach((f) => (f.hinge.rotation.x = -f.z * natMix(1.35, 0, open)));
      });
      sun.visible = up > 0;
      sun.position.set(3.6 - Math.cos((Math.PI * (hour - 6)) / 12) * 1.3, 1.3 + up * 3, -2.5);
      moon.visible = up <= 0;
      sky.material.color.set(0x0c1430).lerp(new T.Color(0x8cc4ea), natMix(0, 1, up * 3 + 0.3));
      S.ambient.intensity = natMix(0.35, 1.1, up * 3 + 0.3);
      S.sun.intensity = natMix(0.2, 2, up * 3);
      S.say(
        `Day ${day}, ${natHour(hour).toLowerCase()}. ${
          open > 0.9
            ? "The leaves are spread wide to catch the light."
            : open < 0.1
              ? "The leaflets are folded together and the leaves hang down. The plant does this every night."
              : "The leaflets are slowly moving."
        } A plant moves, senses light and grows, but so slowly that we miss it. Here a whole day takes a few seconds. Watch a tamarind or a bean plant at dusk to see this for real.`,
      );
    };
    const clock = S.slider("Hour of the day", [0, 24, 10, 0.5], "", (v) => {
      hour = v;
      draw();
    });
    S.slider("Days since sprouting", [1, 10, 5, 1], "", (v) => {
      day = v;
      draw();
    });
    natPlay(S, clock, [0, 24], 12, () => hour);
  },
};
